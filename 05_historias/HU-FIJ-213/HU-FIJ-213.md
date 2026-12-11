---
id: "HU-FIJ-213"
title: "Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Directives / Material Design)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Bean Validation 3.0)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-02"
---

# HU-FIJ-213 — Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-213` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUI` ([gestion_vr-bandeja_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_CAPEX` (ID `11`, Padre `0`) |
| **Scope OAuth2** | `fija:vr:assign` |
| **Documentos Hermanos** | [HU-FIJ-213-funcional.md](HU-FIJ-213-funcional.md) \| [HU-FIJ-213-tecnica.md](HU-FIJ-213-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con atribuciones de aprobación en la Bandeja de Aprobación CAPEX (`/liqui`),
* **Quiero:** Accionar el botón superior de aprobación (ícono de círculo con check dentro) en la columna ACCIÓN de una orden en estado "Pre-Aprobado", visualizar el modal "Ingrese vale de reserva", ingresar el código numérico bajo validación reactiva estricta de exactamente 7 dígitos y pasar al diálogo confirmatorio corregido TO BE ("¿Está seguro de asignar el vale de reserva?"),
* **Para:** Garantizar la consistencia y validez del formato de la reserva emitida por SAP ERP antes de su persistencia en base de datos, erradicando la ambigüedad terminológica del sistema anterior (que referenciaba erróneamente 'grafo') y preparando los parámetros validados para la transacción atómica de aprobación y sincronización.

### Diagrama Funcional del Flujo de Captura y Confirmación
```mermaid
flowchart TD
    Inicio(["🟢 Gestor visualiza grilla /liqui con orden Pre-aprobada"]) --> ClicBoton["Clic en botón superior ACCIÓN (btnAsignarVr - Círculo con Check)"]
    ClicBoton --> AbreModal1["Abre modal Paso 1: Ingrese vale de reserva (mdlIngresoVr)"]
    AbreModal1 --> DigitaVR["Gestor digita código numérico en txtCodigoVr"]
    DigitaVR --> ClicContinuar["Clic en CONTINUAR (btnContinuarVr)"]
    ClicContinuar --> ValidaRegex{"¿Cumple patrón estricto ^[0-9]{7}$?"}
    ValidaRegex -- No --> MuestraAlerta["Muestra alerta MSG-FIJ-602: El vale de reserva debe tener 7 dígitos."]
    MuestraAlerta --> DigitaVR
    ValidaRegex -- Sí --> PreValidaBE["Pre-validación REST en backend (unicidad y estado PO)"]
    PreValidaBE --> AbreModal2["Abre diálogo confirmatorio Paso 2: ¿Está seguro de asignar el vale de reserva?"]
    AbreModal2 --> DecisionConfirm{"¿Acción del Gestor?"}
    DecisionConfirm -- Cancelar --> RetornaPaso1["btnCancelarConfirmacionVr: Cierra diálogo y reabre Paso 1 con valor intacto"]
    RetornaPaso1 --> DigitaVR
    DecisionConfirm -- "Si, Asignar VR" --> ConfirmaAsignacion["btnConfirmarAsignacionVr: Emite evento hacia HU-FIJ-214"]
    ConfirmaAsignacion --> FinExito(["🟢 Transacción atómica delegada a HU-FIJ-214"])
```

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** El código de Vale de Reserva asignado y confirmado constituye un identificador inmutable vinculado unívocamente a la orden PO. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** La invocación del modal y pre-validación de VR exige token JWT con scope `fija:vr:assign`. Bloqueo perimetral a contratas (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-023` | Formato / Bloqueante | **Formato y Longitud de Vale de Reserva:** El código de VR debe contener **exactamente 7 dígitos numéricos** (`^[0-9]{7}$`). Se rechaza cualquier valor de longitud menor o mayor a 7, así como caracteres alfanuméricos o espacios. | `MSG-FIJ-602` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-601` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente."*
* `MSG-FIJ-602` [Advertencia Formato]: *"El vale de reserva debe tener 7 dígitos."*
* `MSG-FIJ-CNF-601` [Confirmación TO BE]: *"¿Está seguro de asignar el vale de reserva?"*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:vr:assign`
* **Políticas SoD y ABAC:**
  * Si el usuario pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS` u homólogos), el API Gateway bloquea la petición con HTTP 403 Forbidden (`SOD-FIJ-001`).
  * Solo los perfiles TDP autorizados pueden acceder a la bandeja `/liqui` y accionar la captura de Vale de Reserva.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
POST /api/v1/fija/gestion-vr/capex/vr/pre-validar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
```

#### Request Body (`ValidarVrRequest`)
```json
{
  "codigoPo": "2026-881600267",
  "itemplan": "2026-030300015",
  "codigoVr": "0101013"
}
```

#### Response Body (200 OK - `ValidarVrResponse`)
```json
{
  "valido": true,
  "codigoVr": "0101013",
  "mensaje": "Vale de Reserva con formato y disponibilidad conforme.",
  "timestamp": "2026-11-30T16:45:00Z"
}
```

#### Códigos de Respuesta HTTP
* `200 OK`: Formato y disponibilidad de Vale de Reserva conformes.
* `400 Bad Request`: Formato no satisface exactamente 7 dígitos numéricos (`MSG-FIJ-602`).
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-601`).
* `403 Forbidden`: Ausencia de scope `fija:vr:assign` o acceso por contrata (`SOD-FIJ-001`).
* `409 Conflict`: Código de Vale de Reserva ya registrado previamente en otra orden (`MSG-FIJ-611`).
* `422 Unprocessable Entity`: La orden PO no se encuentra en estado "Pre-Aprobado" (`estado_po != 2`).

### 3.3 Componentes y Directivas Frontend (Angular 18+)
* **`NumericOnlyDirective`:** Directiva standalone que intercepta `keydown` y `paste`, permitiendo exclusivamente caracteres de '0' a '9' y teclas de control (`Backspace`, `Delete`, flechas de navegación).
* **`VrCaptureModalComponent`:** Modal Paso 1 con reactive form, control `codigoVr` con `Validators.pattern('^[0-9]{7}$')`, maxlength 7 y placeholder `"ejm: 0000000"`.
* **`VrConfirmModalComponent`:** Modal Paso 2 que despliega la pregunta oficial corregida TO BE `"¿Está seguro de asignar el vale de reserva?"` y el botón de acción `"Si, Asignar VR"` (`btnConfirmarAsignacionVr`), erradicando la etiqueta legacy *"Si, asignar grafo!"*.

---

## Sección 4: Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-213 @smoke @happy_path
Escenario: Captura conforme de Vale de Reserva de 7 dígitos y despliegue de confirmación TO BE
  Dado que el Gestor de Integratel visualiza una orden en estado "Pre-Aprobado" en la grilla "/liqui"
  Cuando hace clic en el botón superior "btnAsignarVr" (ícono de círculo con check dentro) de la columna ACCIÓN
  Entonces se despliega el modal "mdlIngresoVr" con título "Ingrese vale de reserva"
  Y el gestor digita el código numérico "0101013" y presiona "btnContinuarVr"
  Entonces el sistema valida que la cadena cumple exactamente con la máscara de 7 dígitos numéricos
  Y oculta el modal del Paso 1
  Y despliega el diálogo confirmatorio "mdlConfirmacionVr" con la pregunta "¿Está seguro de asignar el vale de reserva?"
  Y presenta el botón de confirmación rotulado "Si, Asignar VR".

@HU-FIJ-213 @negative @validacion_formato
Escenario: Bloqueo de avance por código con longitud menor a 7 dígitos o caracteres inválidos
  Dado que el gestor se encuentra en el modal "mdlIngresoVr"
  Cuando ingresa "12345" (5 dígitos) o intenta ingresar caracteres alfabéticos
  Y hace clic en el botón "btnContinuarVr"
  Entonces el sistema intercepta el evento e impide la apertura del diálogo confirmatorio
  Y resalta el campo "txtCodigoVr" en estado de advertencia
  Y presenta el mensaje oficial "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
  Y mantiene el modal activo permitiendo la edición inmediata del valor.

@HU-FIJ-213 @alternative @retorno_paso1
Escenario: Retorno al Paso 1 desde el diálogo confirmatorio para rectificación
  Dado que el gestor se encuentra en el diálogo confirmatorio del Paso 2
  Cuando hace clic en el botón "btnCancelarConfirmacionVr" ("Cancelar")
  Entonces el sistema cierra el diálogo confirmatorio
  Y reabre el modal "mdlIngresoVr" del Paso 1 conservando el valor previamente ingresado
  Y permite al gestor modificar el código sin tener que reiniciar todo el flujo desde la grilla.

@HU-FIJ-213 @alternative @cancelacion_total
Escenario: Cancelación y descarte en Paso 1 sin afectación de estado
  Dado que el gestor tiene abierto el modal "mdlIngresoVr"
  Cuando presiona el botón "btnCancelarVr" ("CANCELAR") o presiona la tecla ESC
  Entonces el sistema cierra la ventana modal
  Y limpia el formulario reactivo
  Y retorna a la grilla "/liqui" manteniendo la orden en su estado "Pre-Aprobado" original.

@HU-FIJ-213 @security @sod
Escenario: Bloqueo de acceso a operador sin perfil o perteneciente a contrata EECC
  Dado que un usuario perteneciente a una contrata intenta invocar el modal de asignación de VR
  Cuando el sistema evalúa los permisos del usuario
  Entonces no despliega el botón "btnAsignarVr" en la interfaz
  Y si se intenta invocar directamente el endpoint, el API Gateway responde con código HTTP 403 Forbidden.
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### Requisitos No Funcionales (NFR)
* **Tiempo de Respuesta UI:** Validación reactiva instantánea en cliente ($< 10\text{ ms}$) al teclear o pegar caracteres.
* **Latencia Pre-Validación Backend:** Tiempo de respuesta del endpoint de pre-validación $< 200\text{ ms}$ (p95).
* **Seguridad:** Descarga y pre-validación restringida estrictamente a través de HTTPS TLS 1.3 con validación de scope en API Gateway y segregación SoD (`SOD-FIJ-001`).

### Criterios de Aceptación de Preparación (DoR - Definition of Ready)
* [x] Insumo funcional revisado y catalogado en `04_borradores/HU-FIJ-213/HU-FIJ-213-input.md`.
* [x] Flujo de procesos y especificación de 2 pasos validado en `02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md`.
* [x] Evidencias visuales de botón y modales confirmadas en `assets/Boton de aprobación.png`, `assets/Mensaje de validación.png` y `assets/Mensaje de confirmación.png`.

### Criterios de Aceptación de Entrega (DoD - Definition of Done)
* [x] Suite completa generada: `HU-FIJ-213.md`, `HU-FIJ-213-funcional.md`, `HU-FIJ-213-funcional.html`, `HU-FIJ-213-tecnica.md` y `HU-FIJ-213-tecnica.html`.
* [x] Evidencias visuales copiadas localmente en `assets/`.
* [x] 100% de enlaces e imágenes verificados en rutas relativas portables.
* [x] Cero código HTML en documentos Markdown.
