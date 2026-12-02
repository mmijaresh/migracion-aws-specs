---
id: "HU-FIJ-214"
title: "Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-213"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-024"
  - "RN-FIJ-025"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / RxJS / Material Design)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Spring Data JPA / RestClient)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-02"
---

# HU-FIJ-214 — Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-214` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUI` ([gestion_vr-bandeja_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Robot RPA (`RPASAPUSER`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_CAPEX` (ID `11`, Padre `0`) |
| **Scope OAuth2** | `fija:capex:approve` |
| **Documentos Hermanos** | [HU-FIJ-214-funcional.md](HU-FIJ-214-funcional.md) \| [HU-FIJ-214-tecnica.md](HU-FIJ-214-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) acreditado o componente automatizado Robot RPA (`RPASAPUSER`),
* **Quiero:** Confirmar la asignación del Vale de Reserva validado desde el diálogo confirmatorio TO BE ("Si, Asignar VR"), ejecutando una transacción atómica que verifique la unicidad del VR, actualice la orden PO a estado "Aprobado", transicione el ItemPlan matriz a estado "En Obra", sincronice enlaces relacionales PEP-Grafo, orqueste el despacho de la Orden de Servicio a SIOM y notificación a SISEGO, registre la bitácora inmutable de auditoría y publique el evento de dominio; reflejando inmediatamente la aprobación en la consola de Detalle Itemplan (cambio de estado a "Aprobado" y mutación visual a verde esmeralda) y en la vista Detalle de la PO (exhibiendo en la pestaña PRESUPUESTO el número de VR de 7 dígitos en la columna VALE DE RESERVA),
* **Para:** Cerrar limpiamente el ciclo de certificación de materiales en proyectos CAPEX, garantizando que el expediente pase inmediatamente a ejecución física sin quiebres de interfaces ni duplicidades de reserva, cerrando automáticamente modales, removiendo reactivamente la fila en la grilla y permitiendo la auditoría inmediata en la consola de control de obra y detalle presupuestal de la orden.

### Diagrama Funcional del Flujo de Aprobación
```mermaid
flowchart TD
    Inicio(["🟢 Gestor presiona 'Si, Asignar VR' en diálogo confirmatorio"]) --> DeshabilitaBoton["Deshabilita botón y activa spinner bloqueante spnProcesandoAprobacion"]
    DeshabilitaBoton --> InvocacionREST["POST /api/v1/fija/capex/ordenes/{codigoPo}/asignar-vr"]
    InvocacionREST --> ValidaSeguridad{"¿Token válido y Scope fija:capex:approve?"}
    ValidaSeguridad -- No --> BloqueoSoD["HTTP 403 Forbidden - Regla SoD SOD-FIJ-001"]
    ValidaSeguridad -- Sí --> ValidaUnicidad{"¿VR ya existe en base de datos?"}
    ValidaUnicidad -- Sí --> ErrorColision["HTTP 409 Conflict: Toast MSG-FIJ-611 y reabre Paso 1"]
    ValidaUnicidad -- No --> TransaccionACID["Transacción ACID: PO -> Aprobado (3) + VR 7 dígitos"]
    TransaccionACID --> PaseEnObra["ItemPlan -> En Obra (4) + Sincronización PEP-Grafo"]
    PaseEnObra --> DespachoSIOM["Despacho Orden de Servicio a API SIOM y notificación SISEGO"]
    PaseEnObra --> BitacoraAudit["Inserta registro en bitácora log_planobra_po ('BANDEJA APROB')"]
    BitacoraAudit --> EventoKafka["Publica evento MSK: fija.vr.capex_aprobado"]
    EventoKafka --> CierreLimpio["Cierra modales definitivamente y remueve fila de grilla /liqui"]
    CierreLimpio --> ToastExito["Muestra notificación Toast verde de éxito MSG-FIJ-618"]
    ToastExito --> AuditoriaObra(["🟢 Inspección en Detalle Itemplan (#009688) y pestaña PRESUPUESTO"])
```

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** El código de Vale de Reserva, número de PO e Itemplan vinculados son inmutables durante y después de la aprobación. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** Exclusivo para operadores humanos autorizados de Integratel y robot RPA. Scope `fija:capex:approve`. Bloqueo a contratas (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-001` | Bloqueante | **Validación de Itemplan y Estado Operativo:** La aprobación solo procede sobre órdenes de materiales válidas en estado "Pre-aprobado" (`estado_po = 2`) pertenecientes a un ItemPlan en cualquier estado operativo no posterior a `"En Obra"` (el estado `"En Aprobación"` no es obligatorio; no confundir estado de PTR/PO con estado de ItemPlan). | N/A |
| `RN-FIJ-005` | Financiero | **Respaldo Presupuestal y Enlaces PEP 2 / Grafo:** La orden debe contar con elementos PEP 2 y Grafo SAP válidos para orquestar la imputación presupuestal. | N/A |
| `RN-FIJ-023` | Formato | **Formato y Longitud de Vale de Reserva:** El código de VR asignado debe cumplir con la máscara de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). | `MSG-FIJ-602` |
| `RN-FIJ-024` | Integración Satélite | **Integración Automática a SIOM:** Genera y despacha la Orden de Servicio hacia la API SIOM si no existe previamente, persistiendo la traza en bitácoras satélites. | `MSG-FIJ-615` |
| `RN-FIJ-025` | Auditoría | **Trazabilidad y Auditoría PO:** Inserción inmutable en bitácora histórica identificando el controlador `'BANDEJA APROB'`, usuario de sesión y marca temporal. | `MSG-FIJ-ERR-010` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-601` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente."*
* `MSG-FIJ-611` [Conflicto VR Duplicado]: *"El vale de Reserva ya se encuentra registrado."*
* `MSG-FIJ-615` [Advertencia SIOM]: *"No se puede generar OS SIOM, la EECC no pertenece al mdf asignado."*
* `MSG-FIJ-618` [Éxito Definitivo]: *"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."*
* `MSG-FIJ-ERR-010` [Error Transaccional]: *"Error al asociar Vale de Reserva. La transacción no se completó."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:capex:approve`
* **Políticas SoD y ABAC:**
  * Si el usuario pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS` u homólogos), el API Gateway bloquea la petición con HTTP 403 Forbidden (`SOD-FIJ-001`).
  * Solo los perfiles TDP autorizados y el robot `RPASAPUSER` pueden invocar la transacción de aprobación.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
POST /api/v1/fija/capex/ordenes/{codigoPo}/asignar-vr
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
```

#### Request Body (`AsignarVrCapexRequest`)
```json
{
  "itemplan": "2026-030300015",
  "codigoVr": "0101013"
}
```

#### Response Body (200 OK - `AsignarVrCapexResponse`)
```json
{
  "transaccionId": "tx-capex-7719283-2026",
  "codigoPo": "2026-881600267",
  "itemplan": "2026-030300015",
  "estadoPo": "Aprobado",
  "idEstadoPo": 3,
  "estadoPlan": "En Obra",
  "idEstadoPlan": 4,
  "valeReserva": "0101013",
  "osSiom": "OS-2026-991823",
  "notificacionSisego": "ENVIADA",
  "mensaje": "Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente.",
  "timestamp": "2026-11-30T17:00:00Z"
}
```

#### Códigos de Respuesta HTTP
* `200 OK`: Transacción ACID exitosa. PO aprobada, ItemPlan en obra y orden despachada a SIOM.
* `400 Bad Request`: Formato de VR no conforme (`MSG-FIJ-602`).
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-601`).
* `403 Forbidden`: Ausencia de scope `fija:capex:approve` o acceso por contrata (`SOD-FIJ-001`).
* `404 Not Found`: Código de PO o Itemplan no encontrado.
* `409 Conflict`: Vale de Reserva ya registrado previamente en otra orden (`MSG-FIJ-611`).
* `422 Unprocessable Entity`: Orden PO no se encuentra en estado `Pre-aprobado` (`estado_po != 2`).
* `500 Internal Server Error`: Falla transaccional en base de datos (`MSG-FIJ-ERR-010`).

### 3.3 Evento Kafka de Dominio (AWS MSK)
* **Topic:** `fija.vr.capex_aprobado`
* **Payload:** Incluye `transaccionId`, `codigoPo`, `itemplan`, `valeReserva`, `usuario` y marca temporal ISO-8601 para consumo por el lago de datos y sistemas analíticos.

---

## Sección 4: Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-214 @smoke @happy_path
Escenario: Aprobación transaccional exitosa de orden CAPEX con cierre limpio y remoción de fila
  Dado que el Gestor de Integratel ha confirmado la asignación del VR "0101013" para la orden "2026-881600267"
  Cuando el sistema ejecuta la transacción de aprobación en el backend
  Entonces verifica la unicidad y disponibilidad del código de Vale de Reserva
  Y actualiza la orden "2026-881600267" al estado "Aprobado" (código 3) asociando el VR "0101013"
  Y actualiza el ItemPlan matriz al estado "En Obra" (código 4)
  Y sincroniza las tablas relacionales de PEP 2 y Grafo
  Y orquesta el despacho de la Orden de Servicio a la API SIOM registrando la traza
  Y asienta el registro inmutable de auditoría en la bitácora con controlador "BANDEJA APROB"
  Y emite el evento de dominio a Kafka "fija.vr.capex_aprobado"
  Y en el frontend cierra automáticamente y de forma definitiva todos los modales abiertos
  Y presenta la notificación Toast de éxito "MSG-FIJ-618"
  Y remueve reactivamente la fila aprobada de la grilla "/liqui" sin recargar la página.

@HU-FIJ-214 @e2e @visualizacion_post_aprobacion
Escenario: Verificación de cambio de estado, color y visualización de Vale de Reserva en Detalle Itemplan y Detalle de PO
  Dado que la PO de materiales "2026-881600267" de la estación "FO" fue aprobada transaccionalmente con el Vale de Reserva "1232131"
  Cuando el usuario consulta el ItemPlan en la vista "Detalle Itemplan"
  Entonces la tarjeta de la orden de materiales "MAT_FO" se visualiza en estado "Aprobado"
  Y el fondo de la tarjeta muta al color verde esmeralda distintivo de aprobación (#009688)
  Y al hacer clic sobre la orden y acceder a la pestaña "PRESUPUESTO" en el modal de detalle
  Entonces la grilla presupuestal SAP presenta la fila correspondiente con PEP1 "P-0055-26-0048-00112", PEP2 "P-0055-26-0048-00112-001" y Grafo "400000764464"
  Y en la columna "VALE DE RESERVA" se visualiza formalmente el código de 7 dígitos "1232131"
  Y en la columna "MONTO" se exhibe el importe total asignado "231.990".

@HU-FIJ-214 @negative @vr_duplicado
Escenario: Bloqueo de aprobación por código de Vale de Reserva ya existente
  Dado que el gestor confirma la asignación de un código de VR "7654321"
  Y dicho código ya se encuentra registrado previamente en otra orden de base de datos
  Cuando el backend ejecuta la validación de no colisión
  Entonces detecta la duplicidad y revierte la transacción de manera atómica
  Y no modifica los estados de la orden ni del ItemPlan
  Y retorna el mensaje de error "MSG-FIJ-611": "El vale de Reserva ya se encuentra registrado."
  Y el frontend cierra el diálogo de confirmación manteniendo abierto el modal de captura para rectificación.

@HU-FIJ-214 @negative @error_transaccional
Escenario: Manejo de falla de infraestructura o quiebre de persistencia
  Dado que ocurre una interrupción de conectividad con la base de datos durante la confirmación
  Cuando el backend procesa la petición
  Entonces se ejecuta el rollback atómico completo de la transacción
  Y preserva el estado original "Pre-aprobado" de la orden y el estado vigente del ItemPlan
  Y notifica al operador con el mensaje "MSG-FIJ-ERR-010": "Error al asociar Vale de Reserva. La transacción no se completó."
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### Requisitos No Funcionales (NFR)
* **Tiempo de Transacción Backend:** Ejecución completa de la transacción ACID $< 800\text{ ms}$ (p95), incluyendo verificación de unicidad, actualización multientidad y llamadas satélites.
* **Resiliencia de Integraciones:** Timeout estricto de $1.5\text{ s}$ hacia la API de SIOM con fallback de registro en cola de reintentos para no bloquear la confirmación de base de datos.
* **Seguridad:** Petición HTTP asegurada bajo TLS 1.3 con validación de scope en API Gateway y segregación SoD (`SOD-FIJ-001`).

### Criterios de Aceptación de Preparación (DoR - Definition of Ready)
* [x] Insumo funcional revisado y catalogado en `04_borradores/HU-FIJ-214/HU-FIJ-214-input.md`.
* [x] Flujo de procesos y especificación de Paso 3 validado en `02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md`.
* [x] Evidencias de consola de obra y detalle de PO confirmadas en `assets/PO_MAT aprobada.png` y `assets/VR adjunto a la PO.png`.

### Criterios de Aceptación de Entrega (DoD - Definition of Done)
* [x] Suite completa generada: `HU-FIJ-214.md`, `HU-FIJ-214-funcional.md`, `HU-FIJ-214-funcional.html`, `HU-FIJ-214-tecnica.md` y `HU-FIJ-214-tecnica.html`.
* [x] Evidencias visuales copiadas localmente en `assets/`.
* [x] 100% de enlaces e imágenes verificados en rutas relativas portables.
* [x] Cero código HTML en documentos Markdown.
