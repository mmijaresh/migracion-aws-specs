---
id: "HU-FIJ-210"
title: "Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-209"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-025"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-02"
---

# HU-FIJ-210 — Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-210` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUIOPEX` ([gestion_vr-bandeja_aprobacion_opex.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_OPEX` (ID `296`, Padre `229`) |
| **Scopes OAuth2** | `fija:opex:approve`, `fija:vr:assign` |
| **Documentos Hermanos** | [HU-FIJ-210-funcional.md](HU-FIJ-210-funcional.md) \| [HU-FIJ-210-tecnica.md](HU-FIJ-210-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con atribuciones de aprobación financiera en la Bandeja de Aprobación OPEX (`/liquiOpex`),
* **Quiero:** Confirmar en el modal la asignación del Vale de Reserva validado (mediante el botón "Si, Asignar VR") para ejecutar de forma atómica la aprobación de la orden PTR/PO, la transición simultánea del ItemPlan matriz al estado operativo "En Obra", el débito del importe de la orden de la cuenta presupuestal OPEX y el registro inmutable en la bitácora de auditoría,
* **Para:** Garantizar la consistencia transaccional y financiera de la orden de materiales, liberar de inmediato la obra para que la contrata inicie el despliegue físico en campo y mantener la trazabilidad no repudiable del gestor autorizador.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Transición Atómica | **Inmutabilidad y Secuencia de Estados:** Conmutación atómica: (1) `estado_po` de `"Pre-aprobado"` (`2`) a `"Aprobado"` (`3`), y (2) `idEstadoPlan` a `"En Obra"` (`4`) si el ItemPlan estaba en un estado previo (si ya estaba en `"En Obra"`, lo mantiene). No confundir estado de PTR/PO con estado de ItemPlan. | `MSG-FIJ-600` |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** Exige sesión activa con scope `fija:opex:approve` y perfilamiento autorizado (Permiso DB 296). Bloqueo total para contratas EECC (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-001` | Bloqueante | **Validación Concurrente de Estados:** Verifica que la orden PTR/PO continúe en estado `Pre-aprobado` y el ItemPlan en cualquier estado operativo no posterior a `En Obra` (`En Aprobación` no es obligatorio; `Pre-Liquidado` valida automáticamente ausencia de VR/materiales pendientes) al momento del bloqueo pesimista en base de datos. | `MSG-FIJ-409` |
| `RN-FIJ-005` | Financiero | **Débito Presupuestal OPEX:** Descuenta de forma automática el importe acumulado de la orden (`costo_total`) sobre el saldo disponible de la bolsa presupuestal `cuenta_opex_pex`. | N/A |
| `RN-FIJ-023` | Integridad | **Formato Estricto de Vale de Reserva (7 Dígitos):** Persiste el código numérico de 7 dígitos en la columna `vale_reserva` de la orden de trabajo. | `MSG-FIJ-602` |
| `RN-FIJ-025` | Auditoría | **Trazabilidad Transaccional Inmutable:** Inserta un registro en `log_planobra_po` con identificador de orden, usuario gestor, estampa de tiempo y origen `'BANDEJA APROB OPEX'`. | N/A |

---

## Sección 3: Contratos de Interfaz, API y Componentes UI

### 3.1 Controles de Pantalla y Nomenclatura UI (Angular 18+)

| Control UI | Tipo | Función y Validación Reactiva |
| :--- | :--- | :--- |
| `btnConfirmarVR` | Botón Acción | Rotulado como **"Si, Asignar VR"** (en AS-IS decía "Si, Asignar Grafo"). Dispara `onClick` para iniciar la mutación atómica. |
| `spnCargaTransaccion` | Spinner | Indicador de carga activo dentro del botón mientras dura la petición HTTP. Bloquea reintentos concurrentes. |
| `tstNotificacionExito` | Toast Notificación | Muestra `MSG-FIJ-600` (*"Operación exitosa: Vale de Reserva asignado y obra transicionada a En Obra."*) durante 5 segundos. |
| `tstNotificacionError` | Toast Alerta | Muestra `MSG-FIJ-604` (*"Error al asociar Vale de Reserva. La transacción no se completó."*) ante fallas o rollbacks. |
| `tblAprobacionOpex` | Grilla DataTable | Tabla reactiva que excluye suavemente la fila procesada mediante animación fadeOut sin recargar la página. |

### 3.2 Endpoint Transaccional Backend (Spring Boot 3)
* **Método y Ruta:** `POST /api/v1/fija/gestion-vr/opex/po/{codigoPo}/asignar-vr`
* **Cabecera:** `Authorization: Bearer <JWT>` (Scope `fija:opex:approve`)
* **Request Payload:** `{ "valeReserva": "7654321" }`
* **Response 200 OK:** `{ "codigoPo": "2026-030300015", "itemplan": "26-1351322590", "estadoPo": "Aprobado", "idEstadoPlan": 4, "estadoPlan": "En Obra", "valeReserva": "7654321", "montoDebitado": 1232.00, "timestamp": "2026-11-30T14:30:00Z" }`
* **Evento Kafka Emitido:** Tópico `fija.gestion-vr.po-aprobada.v1` (key: `itemplan`).

---

## Sección 4: Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-210 @gestion_vr @transaccional @despliegue_fija
Característica: Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra

  @smoke @happy_path
  Escenario: Aprobación atómica exitosa de orden OPEX y pase a En Obra
    Dado que el Gestor TDP confirmó el diálogo con Vale de Reserva "7654321" para la orden "2026-030300015"
    Y la orden está en estado "Pre-aprobado" y el ItemPlan "26-1351322590" en cualquier estado operativo no posterior a "En Obra"
    Cuando hace clic en el botón "Si, Asignar VR" ("btnConfirmarVR")
    Entonces el backend ejecuta una transacción atómica actualizando la orden a "Aprobado" y persistiendo el VR
    Y actualiza el ItemPlan al estado "En Obra"
    Y debita el costo acumulado de la orden en la cuenta presupuestal "cuenta_opex_pex"
    Y registra la bitácora inmutable en "log_planobra_po" con origen "BANDEJA APROB OPEX"
    Y el frontend cierra las ventanas modales, muestra el Toast "MSG-FIJ-600" y retira la fila de la grilla.

  @negative @error_transaccional
  Escenario: Falla en base de datos y ejecución de rollback atómico
    Dado que se produce una falla transaccional al momento de persistir
    Cuando el gestor pulsa "Si, Asignar VR"
    Entonces el backend aborta la transacción y ejecuta rollback integral
    Y no muta los estados de la orden ni del ItemPlan
    Y el frontend muestra la notificación Toast "MSG-FIJ-604" y reactiva el botón de confirmación.

  @negative @sesion_expirada
  Escenario: Intercepción de expiración de sesión durante la confirmación
    Dado que la sesión del gestor caducó mientras mantenía el diálogo confirmatorio abierto
    Cuando hace clic en "Si, Asignar VR"
    Entonces el interceptor HTTP captura el código 401 Unauthorized
    Y redirige a la pantalla de login institucional mostrando "MSG-FIJ-601".
```

---

## Sección 5: Diagramas del Sistema, Evidencias Visuales y Trazabilidad

### 5.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo Transaccional desde Modal Confirmatorio (HU-FIJ-209)"]
        A(["🟢 Modal Confirmatorio Abierto"]) --> B["Gestor visualiza: '¿Está seguro de asignar el vale de reserva?'"]
        B --> C["Clic en botón 'Si, Asignar VR' (btnConfirmarVR)"]
        C --> D["Deshabilitar btnConfirmarVR y activar spnCargaTransaccion"]
    end

    subgraph S2 ["2. Orquestación Transaccional Atómica (Backend ACID)"]
        D --> E{"¿Token JWT válido y Scope fija:opex:approve?"}
        E -- "No" --> F["🔴 401/403: Desplegar MSG-FIJ-601 (Sesión expirada o no autorizada)"]
        E -- "Sí" --> G{"¿PO en 'Pre-aprobado' e ItemPlan no posterior a 'En Obra'?"}
        G -- "No" --> H["🔴 409 Conflict: Error de concurrencia de estado"]
        G -- "Sí" --> I["Iniciar Transacción ACID en Base de Datos"]
        I --> J["1. Actualizar PO: estado = 'Aprobado' y persistir VR de 7 dígitos"]
        J --> K["2. Si ItemPlan es previo a 'En Obra', actualizar a 'En Obra'"]
        K --> L["3. Debitar costo total de orden en cuenta presupuestal OPEX"]
        L --> M["4. Registrar bitácora inmutable en log_planobra_po"]
        M --> N{"¿Operaciones exitosas?"}
        N -- "No" --> O["Desencadenar Rollback Total (Sin cambios en base de datos)"]
        N -- "Sí" --> P["Ejecutar Commit Transaccional + Emitir Evento Kafka"]
    end

    subgraph S3 ["3. Cierre y Actualización Reactiva de Pantalla"]
        O --> Q["Mostrar Toast error MSG-FIJ-604 + Reactivar botón"]
        P --> R["Cerrar modales mdlConfirmacionVR y mdlIngresoVR"]
        R --> S["Desplegar Toast de éxito MSG-FIJ-600"]
        S --> T["Remover fila aprobada de tblAprobacionOpex con animación fadeOut"]
        T --> U(["🏁 Fin Operativo: Obra en campo En Obra"])
    end
```

### 5.2 Referencias a Evidencias Visuales Locales
* **Modal Confirmatorio:** ![Modal Confirmación](assets/Modal%20Aprobación.png)
* **Feedback y Notificaciones:** ![Mensaje de Validación](assets/Mensaje%20de%20Validación.png)

### 5.3 Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Docs-as-Code) | Generación inicial oficial del entregable unificado HU-FIJ-210 con frontmatter YAML oficial, especificación funcional y técnica desacoplada. |
| `1.0.1` | 2026-12-02 | Antigravity AI (Docs-as-Code) | Corrección quirúrgica de regla de estado del ItemPlan: admisible en cualquier estado operativo no posterior a `"En Obra"` (`"En Aprobación"` no es obligatorio). |
