---
id: "HU-FIJ-219"
title: "Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-212"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-023"
  - "RN-FIJ-074"
  - "RN-FIJ-075"
status: "Validado_Funcional"
priority: "Medium"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / Reactive Forms / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Virtual Threads / JPA Specifications)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2 Reader)"
last_updated: "2026-12-02"
---

# HU-FIJ-219 — Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-219` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETSOLICITUDVR` |
| **Ruta del Flujo** | [gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md) |
| **Historias Precedentes** | `HU-USR-001` (Autenticación y Perfilamiento), `HU-FIJ-212` (Aprobación y Asignación de VR en CAPEX) |
| **Historias Consecuentes** | `HU-FIJ-220` (Gestión de Grilla de Materiales de Obra) y `HU-FIJ-221` (Validación Presupuestal y Envío de Solicitud) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Media |

### Narrativa de la Historia de Usuario
**COMO** Ingeniero Residente o Gestor de Materiales de la Empresa Colaboradora (EECC),  
**QUIERO** ingresar el código de ItemPlan asignado en la consola de Solicitud VR (sin requerir presionar ningún botón de búsqueda interactivo, ejecutando el sistema una consulta automática reactiva que valide la existencia de órdenes de materiales aprobadas con Vale de Reserva y compruebe que no existan solicitudes VR previas pendientes de validación), seleccionar la orden correspondiente en el desplegable y visualizar de inmediato los metadatos logísticos autocompletados (Vale de Reserva, EECC, Jefatura, Centro PR02 y Almacén),  
**PARA** certificar la elegibilidad operativa de la orden de trabajo, prevenir solicitudes duplicadas o concurrentes mediante bloqueo preventivo y cargar con precisión los parámetros logísticos oficiales antes de gestionar movimientos de materiales para la obra.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Panel superior `pnlCabeceraLogistica` estructurado en dos filas dentro de un contenedor responsive bajo el título `"SOLICITUD VR"`.
  - Cuadro de texto `txtItemplan` con consulta reactiva automática en segundo plano (debounce 400ms o `onBlur`/`Enter`), **sin botón de búsqueda interactivo**.
  - Validación preventiva de no concurrencia (`RN-FIJ-074`): Bloqueo inmediato mediante el modal SweetAlert `mdlAlertaBloqueoVr` con el mensaje `MSG-FIJ-641` si el ItemPlan tiene una solicitud previa en trámite en la *"Bandeja Solicitud Vale Reserva"*.
  - Filtrado estricto de PTRs elegibles (`RN-FIJ-001`, `RN-FIJ-023`): Solo son listadas en `cboPtr` las órdenes en estado `"Aprobado"` (`estado_po = 3`) que posean Vale de Reserva de exactamente 7 dígitos numéricos (ej. `2026-700100030 (FO)`).
  - Autocompletado determinístico en modo solo lectura (`readonly`):
    - `lblVr`: Código de Vale de Reserva (7 dígitos, ej. `6020036`).
    - `lblEecc`: Razón social de la contrata (ej. `DOMINION`).
    - `lblJefatura`: Jefatura territorial (ej. `AREQUIPA`).
    - `lblCentro`: Centro logístico fijo determinístico **`PR02`** (`RN-FIJ-075`).
    - `lblAlmacen`: Almacén asignado determinísticamente cruzando EECC y Jefatura bajo Centro PR02 (ej. `BD30`).
  - Despliegue automático de la grilla de materiales para la obra (`HU-FIJ-220`) tras la selección de la orden.
  - Limpieza reactiva instantánea: Al borrar el contenido de `txtItemplan`, se limpian y deshabilitan todos los campos y se oculta la grilla inferior.
  - Segregación SoD / ABAC (`RN-GLO-002`): Validación perimetral por claim `custom:eecc_id == itemplan.eecc_id` con bloqueo HTTP 403 Forbidden y mensaje `MSG-GLO-002` ante intentos de consulta de obras ajenas.
- **Fuera del Alcance:**
  - Configuración y edición de cantidades de materiales (adicionar, modificar, devolver) en la grilla (gestionada en `HU-FIJ-220`).
  - Control de exceso presupuestal y subida de archivos adjuntos de hasta 40 MB en S3 (gestionado en `HU-FIJ-221`).
  - Validación, atención o rechazo de solicitudes emitidas (gestionada en la bandeja de validación en `HU-FIJ-215` / `HU-FIJ-216`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario EECC ingresa a /getSolicitudVR"]) --> InputItemPlan["Digita código de ItemPlan en txtItemplan<br/>(Sin requerir botón de búsqueda)"]
    InputItemPlan --> CheckTenant{"¿ItemPlan pertenece a la EECC?<br/>(RN-GLO-002 / ABAC)"}
    
    CheckTenant -- No --> BlockTenant["🔴 MSG-GLO-002: Acceso Denegado<br/>Bloqueo de consulta"]
    
    CheckTenant -- Sí --> QueryBackend["Búsqueda reactiva automática en backend"]
    QueryBackend --> CheckPendingVR{"¿Tiene solicitud VR pendiente en bandeja?<br/>(RN-FIJ-074)"}
    
    CheckPendingVR -- Sí --> ShowLockModal["Desplegar Modal mdlAlertaBloqueoVr<br/>MSG-FIJ-641: TIENE SOLICITUD PENDIENTE DE VALIDACIÓN"]
    ShowLockModal --> ClickOkLock["Usuario presiona botón 'OK'"]
    ClickOkLock --> ResetFocus["Cierra modal y mantiene foco en txtItemplan<br/>Grilla deshabilitada"]
    
    CheckPendingVR -- No --> CheckPtrEligible{"¿Existen PTRs de materiales en estado 'Aprobado'<br/>con VR de 7 dígitos? (RN-FIJ-001, RN-FIJ-023)"}
    
    CheckPtrEligible -- No --> ShowNoPtr["Notificación informativa: MSG-FIJ-642<br/>cboPtr permanece inactivo"]
    
    CheckPtrEligible -- Sí --> PopulatePtr["Poblar desplegable cboPtr con órdenes elegibles<br/>ej. 2026-700100030 (FO)"]
    PopulatePtr --> SelectPtr["Usuario selecciona orden en cboPtr"]
    
    SelectPtr --> AutoComplete["Autocompletar en modo solo lectura:<br/>- lblVr = 6020036<br/>- lblEecc = DOMINION<br/>- lblJefatura = AREQUIPA<br/>- lblCentro = PR02 (RN-FIJ-075)<br/>- lblAlmacen = BD30 (RN-FIJ-075)"]
    
    AutoComplete --> EnableMaterialGrid["Desplegar grilla inferior de materiales (HU-FIJ-220)<br/>Habilitar botón 'nuevo material'"]
    EnableMaterialGrid --> EndFlow(["🟢 Cabecera Lista para Gestión de Materiales"])
```

---

## Sección 2: Criterios de Aceptación y Escenarios BDD (Gherkin)

### Escenario 1: Consulta automática de ItemPlan, selección de PTR y autocompletado logístico (Happy Path)
- **Dado que** un usuario de la Empresa Colaboradora (EECC) con Permiso ID `125` accede a la consola `/getSolicitudVR`,
- **Y** el ItemPlan `"26-7987999620"` pertenece a su contrata `"DOMINION"` y no registra solicitudes VR previas pendientes de atención,
- **Cuando** el usuario ingresa el código `"26-7987999620"` en el campo `"txtItemplan"` sin requerir pulsar ningún botón de búsqueda,
- **Entonces** el sistema ejecuta de forma automática la consulta reactiva en segundo plano,
- **Y** el selector `"cboPtr"` se habilita listando la orden de materiales aprobada `"2026-700100030 (FO)"`,
- **Cuando** el usuario selecciona la orden `"2026-700100030 (FO)"` en `"cboPtr"`,
- **Entonces** el campo `"lblVr"` se autocompleta con el Vale de Reserva `"6020036"`,
- **Y** el campo `"lblEecc"` muestra `"DOMINION"`,
- **Y** el campo `"lblJefatura"` muestra `"AREQUIPA"`,
- **Y** el campo `"lblCentro"` muestra el valor fijo `"PR02"`,
- **Y** el campo `"lblAlmacen"` muestra determinísticamente `"BD30"`,
- **Y** todos los campos autocompletados se presentan en modo solo lectura (`readonly`),
- **Y** se despliega la grilla inferior de materiales para la obra (`HU-FIJ-220`).

### Escenario 2: Bloqueo preventivo por solicitud VR previa pendiente de validación (RN-FIJ-074)
- **Dado que** el ItemPlan `"26-7987999620"` posee una solicitud previa de VR en estado no validado en la `"Bandeja Solicitud Vale Reserva"`,
- **Cuando** el usuario ingresa el código `"26-7987999620"` en `"txtItemplan"`,
- **Entonces** el sistema detecta de forma automática la existencia del trámite pendiente,
- **Y** bloquea inmediatamente la continuidad del flujo sin requerir presionar ningún botón,
- **Y** despliega la ventana modal de advertencia `"mdlAlertaBloqueoVr"` con el mensaje exacto `"MSG-FIJ-641"`: `'TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA".'`,
- **Cuando** el usuario hace clic en el botón `"btnOkAlerta"`,
- **Entonces** se cierra la ventana modal manteniendo el foco en `"txtItemplan"`,
- **Y** el selector `"cboPtr"` permanece limpio y la grilla de materiales deshabilitada.

### Escenario 3: Notificación informativa ante ItemPlan sin PTRs aprobadas con Vale de Reserva
- **Dado que** el ItemPlan `"26-1122334455"` no registra órdenes de trabajo de materiales en estado `"Aprobado"` con VR de 7 dígitos,
- **Cuando** el usuario ingresa el código `"26-1122334455"` en `"txtItemplan"`,
- **Entonces** el selector `"cboPtr"` permanece deshabilitado mostrando el texto `"Seleccionar Ptr"`,
- **Y** el sistema emite la notificación informativa `"MSG-FIJ-642"`: `"El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."`,
- **Y** los campos `"lblVr"`, `"lblEecc"`, `"lblJefatura"`, `"lblCentro"` y `"lblAlmacen"` permanecen en blanco.

### Escenario 4: Limpieza reactiva instantánea al borrar el código de ItemPlan
- **Dado que** la cabecera operativa muestra los datos logísticos de la orden `"2026-700100030 (FO)"` y su VR `"6020036"`,
- **Cuando** el usuario borra o limpia el valor del campo `"txtItemplan"`,
- **Entonces** los campos `"lblVr"`, `"lblEecc"`, `"lblJefatura"`, `"lblCentro"`, `"lblAlmacen"` y el selector `"cboPtr"` se limpian y deshabilitan de forma reactiva instantánea,
- **Y** la grilla inferior de materiales se oculta inmediatamente liberando el estado de la vista.

---

## Sección 3: Arquitectura Técnica y Contratos Cloud Target

### 3.1 Arquitectura de Implementación
- **Microservicio Target:** `fija-gestion-vr-service` desplegado en AWS ECS Fargate bajo Spring Boot 3.3.x (Java 21 LTS).
- **Endpoints REST Principales:**
  - `GET /api/v1/fija/gestion-vr/itemplans/{itemplan}/validacion-previa` (Valida solicitudes pendientes `RN-FIJ-074`).
  - `GET /api/v1/fija/gestion-vr/itemplans/{itemplan}/ptrs-aprobadas` (Recupera PTRs elegibles con VR y metadatos logísticos).
- **Persistencia:** Amazon Aurora PostgreSQL 16 (Serverless v2) con consultas read-only enrutadas a réplicas de lectura mediante proyecciones DTO inmutables (Java 21 Records).
- **Frontend SPA:** Angular 18+ Standalone Components, Reactive Forms con operador RxJS `debounceTime(400)` sobre el input y Tailwind CSS.

### 3.2 Matriz de Controles de la Cabecera Logística

| Control UI | Identificador | Tipo de Dato | Formato / Valores | Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| `txtItemplan` | Input editable | Alfanumérico | `26-7987999620` | Búsqueda reactiva automática en backend sin botón interactivo. |
| `cboPtr` | Selector | Alfanumérico | `2026-700100030 (FO)` | Órdenes en estado Aprobado con VR de 7 dígitos (`RN-FIJ-023`). |
| `lblVr` | Readonly | Numérico | `6020036` (7 dígitos) | Autocompletado inmediato al seleccionar la orden en `cboPtr`. |
| `lblEecc` | Readonly | Texto | `DOMINION` | Razón social de la Empresa Colaboradora del proyecto. |
| `lblJefatura` | Readonly | Texto | `AREQUIPA` | Demarcación territorial técnica del proyecto. |
| `lblCentro` | Readonly | Alfanumérico | **`PR02`** | Valor fijo determinístico oficial de Planta Fija (`RN-FIJ-075`). |
| `lblAlmacen` | Readonly | Alfanumérico | **`BD30`** | Deducido determinísticamente de EECC x Jefatura en PR02 (`RN-FIJ-075`). |

---

## Sección 4: Reglas de Negocio Oficiales y Mensajería

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Claves Maestras | Los códigos de ItemPlan, PTR/PO y Vale de Reserva son estrictamente inmutables durante toda la interacción de consulta y autocompletado logístico. |
| `RN-GLO-002` | Segregación de Funciones y Tenencia (ABAC) | La contrata EECC solo puede consultar y operar ItemPlans asignados a su razón social. Intento de consulta de obras ajenas genera bloqueo perimetral inmediato. |
| `RN-FIJ-001` | Validación de Itemplan y Estado Aprobado | El ItemPlan debe existir y la orden de materiales debe encontrarse formalmente en estado `"Aprobado"` (`estado_po = 3`). |
| `RN-FIJ-023` | Precondición de Vale de Reserva de 7 Dígitos | La PTR de materiales debe contar con un código de Vale de Reserva válido de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). |
| `RN-FIJ-074` | No Concurrencia de Solicitudes VR Pendientes | Si el ItemPlan o PTR registra una solicitud VR previa en estado no validado en *"Bandeja Solicitud Vale Reserva"*, se bloquea la carga desplegando `MSG-FIJ-641`. |
| `RN-FIJ-075` | Resolución Determinística de Centro y Almacén | El Centro logístico se fija mandatoriamente en `PR02`. El Almacén se deduce cruzando la contrata (EECC) y la Jefatura territorial desde el Catálogo Maestro de Almacenes. |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-641` | Bloqueo / Advertencia | **`"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN \"BANDEJA SOLICITUD VALE RESERVA\"."`** | Modal `mdlAlertaBloqueoVr` al detectar solicitud VR previa en curso (`RN-FIJ-074`). |
| `MSG-FIJ-642` | Informativo | *"El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."* | Notificación emitida cuando el ItemPlan no posee órdenes elegibles con VR. |
| `MSG-GLO-002` | Seguridad | *"Acceso no autorizado: No cuenta con permisos para operar solicitudes de Vale de Reserva sobre este ItemPlan."* | Bloqueo perimetral por violación de tenencia EECC (`RN-GLO-002`). |

---

## Sección 5: Matriz de Trazabilidad y Enlaces Relativos

### 5.1 Evidencias Visuales de Referencia (Assets Locales)
- [Filtros.png](assets/Filtros.png) — Cabecera logística de dos filas bajo el título `"SOLICITUD VR"`, corroborando la ausencia de botón de búsqueda de Itemplan.
- [Mensaje de solicitud pendiente.png](assets/Mensaje%20de%20solicitud%20pendiente.png) — Diálogo modal emergente SweetAlert con la alerta bloqueante `MSG-FIJ-641`.
- [Tabla materiales - part1.png](assets/Tabla%20materiales%20-%20part1.png) — Metadatos autocompletados (Itemplan `26-7987999620`, PTR `2026-700100030 (FO)`, VR `6020036`, DOMINION, AREQUIPA, PR02, BD30) y grilla de materiales.
- [Tabla materiales - part2.png](assets/Tabla%20materiales%20-%20part2.png) — Continuidad de la grilla de materiales y botón `"Aceptar"` en la base del formulario.

### 5.2 Documentación Relativa Vinculada
- Especificación Funcional: [HU-FIJ-219-funcional.md](HU-FIJ-219-funcional.md) | Visor: [HU-FIJ-219-funcional.html](HU-FIJ-219-funcional.html)
- Especificación Técnica: [HU-FIJ-219-tecnica.md](HU-FIJ-219-tecnica.md) | Visor: [HU-FIJ-219-tecnica.html](HU-FIJ-219-tecnica.html)
- Flujo de Negocio: [gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md)
- Historias Consecuentes: [HU-FIJ-220.md](../HU-FIJ-220/HU-FIJ-220.md) | [HU-FIJ-221.md](../HU-FIJ-221/HU-FIJ-221.md)
