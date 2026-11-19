---
id: "HU-FIJ-290"
title: "Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA (getBandejaSolicitudVr)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
  - "RN-FIJ-035"
legacy_reference:
  route: "/getBandejaSolicitudVr"
  permission_db_id: 128
  endpoint: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-290`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-290` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA (`getBandejaSolicitudVr`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Solicitud VR (`/getBandejaSolicitudVr`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `DESPLIEGUE_APAGADOS_GESTOR`, `DESPLIEGUE_ENERGIA_GESTOR`, `DESPLIEGUE_MOVIL_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_VERTICAL_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola `/getBandejaSolicitudVr`, filtrar por Jefatura territorial, Empresa Colaboradora, Fase (con año en curso 2026 preseleccionado), Tipo de Solicitud (Adicionar, Devolución, Modificar), Estado de Atención (Atención Parcial, Atención Pendiente, Atención Rechazada, Atención Total) o código puntual de ItemPlan, y visualizar la grilla interactiva de 21 columnas con el estado RPA (`RPA 100%` / `CHECK RPA PENDIENTE`), el contador dinámico de tiempo de atención (`HH:MM:SS`), tipos concatenados y dos botones tácticos en la columna ACCIÓN, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar, priorizar y monitorear el flujo de resolución de las solicitudes de cambio de materiales generadas por contratas sobre órdenes con Vale de Reserva asignado, supervisando la actividad del robot RPA (`RPASAPUSER`) y evitando demoras operativas en campo. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles activos con Permiso DB ID 128 (`Bandeja Solicitud VR`):
  * Gestores territoriales y funcionales: IDs `104`, `105`, `108`, `110`, `131`, `129`, `145`, `126`, `132`, `124`, `150`, `151`, `115`, `106`, `149`, `4`.
* **Segregación de Funciones Estricta (SoD):** Bloqueo perimetral a contratas colaboradoras (`SOD-FIJ-001`). Las EECC que emiten solicitudes en `getSolicitudVR` no tienen acceso ni atribuciones en este módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:read`, `fija:materiales:audit`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:jefatura` (restringe a zonales permitidas si aplica).
* **Comportamiento en Frontend (Angular 18+):** Enrutamiento regulado por `PermissionGuard` con directiva `*hasPermission="'fija:vr:read'"`. Si no cuenta con permiso, redirige emitiendo `MSG-FIJ-VR-001`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@GetMapping("/api/v1/fija/gestion-vr/bandeja-solicitudes")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que una obra cuenta con Vale de Reserva y se encuentra en ejecución, la Empresa Colaboradora puede requerir adición, devolución o modificación de materiales. Estas solicitudes se encolan en esta consola para que los gestores de Integratel auditen la procedencia y decidan el canal de atención (automático vía RPA o manual).
* **Paso previo en la operación:** La contrata generó una solicitud de cambio de materiales desde la interfaz de Solicitud VR (`HU-FIJ-219`, `HU-FIJ-220`).
* **Paso posterior en la operación:** El gestor selecciona la acción en la primera columna para abrir el modal de atención de materiales (`HU-FIJ-291`) o el modal de actualización de `VR ROBOT` (`HU-FIJ-292`).
* **Premisas de Estado:**
  * Órdenes vinculadas a PTR/PO de materiales con Vale de Reserva (VR) previo de 7 dígitos.
* 🚫 **Fuera de Alcance:** La gestión transaccional de partidas dentro del modal (cubierta en `HU-FIJ-291`) y la edición de `VR ROBOT` (cubierta en `HU-FIJ-292`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboJefatura` | Selector Desplegable (`Select2`) | No | Filtra por jefatura territorial, dispara onChange | Despliega catálogo territorial de jefaturas SAP (Arequipa, Trujillo, etc.) | ✅ Entregado |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara onChange | Despliega catálogo de contratas activas (COBRA, DOMINION, LARI, etc.) | ✅ Entregado |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por año operativo, dispara onChange | **Preselecciona por defecto la fase actual (ej. `2026`)** | ✅ Entregado |
| `cboTipoSolicitud` | Selector Desplegable (`Select2`) | No | Filtra por movimiento, dispara onChange | Opciones fijas: `Adicionar`, `Devolucion`, `Modificar` | ✅ Entregado |
| `cboEstadoAtencion` | Selector Desplegable (`Select2`) | No | Filtra por estado consolidado, dispara onChange | Opciones: `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total` | ✅ Entregado |
| `txtItemPlan` | Cuadro de Texto / Input | No | Búsqueda puntual de obra, dispara onInput / onEnter | Longitud de 13 caracteres alfanuméricos | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Dispara consulta asíncrona, dispara onClick | Ejecuta petición GET con filtros combinados y refresca `tblBandejaSolicitudVr` | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Buscador dinámico rápido, dispara onInput / debounce 300ms | Filtra en caliente en memoria cliente sobre las 21 columnas | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia filas por vista, dispara onChange | Opciones: 10, 15 (defecto), 25, 50, 100 filas | ✅ Entregado |
| `tblBandejaSolicitudVr` | Grilla DataTable | Sí | Despliega solicitudes de VR, ordenamiento reactivo | Tabla interactiva de 21 columnas con scroll horizontal y sticky header | ✅ Entregado |
| `btnGestionarMateriales` | Botón de Fila (Icono Edición Superior) | Sí | Abre modal de atención de materiales, dispara onClick | Columna 1 (ACCIÓN - Superior): Emite evento hacia `HU-FIJ-291` | ✅ Entregado |
| `btnEditarVrRobot` | Botón de Fila (Icono Herramienta Inferior) | Sí | Abre modal de edición VR ROBOT, dispara onClick | Columna 1 (ACCIÓN - Inferior): Emite evento hacia `HU-FIJ-292` | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Muestra código PTR/PO | Columna 2: Código identificador de la orden | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra código de obra (13 car.) | Columna 3: Código unívoco del proyecto en PlanObra | ✅ Entregado |
| `lblCodigo` | Etiqueta / Texto | Sí | Código correlativo de solicitud | Columna 4: Identificador numérico único de solicitud (ej. `201935988`) | ✅ Entregado |
| `lblVr` | Etiqueta / Texto | Sí | Vale de Reserva actual (7d) | Columna 5: Código numérico de 7 dígitos (`RN-FIJ-023`) | ✅ Entregado |
| `lblVrRobot` | Etiqueta / Texto | Sí | Código VR del robot RPA | Columna 6: Código numérico de 7 dígitos asignado/actualizado | ✅ Entregado |
| `lblJefatura` | Etiqueta / Texto | Sí | Demarcación territorial | Columna 7: Solo lectura (ej. `Arequipa`) | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Contratista ejecutora | Columna 8: Razón social de la EECC | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Año operativo de la fase | Columna 9: Solo lectura (ej. `2026`) | ✅ Entregado |
| `lblTipoSolicitud` | Etiqueta / Texto | Sí | Tipos de movimientos | Columna 10: Concatenados por coma si hay múltiples (`RN-FIJ-035`) | ✅ Entregado |
| `bdgEstadoRpa` | Badge Informativo | Sí | Estado de automatización bot | Columna 11: `RPA 100%` (verde) o `CHECK RPA PENDIENTE` (amarillo) | ✅ Entregado |
| `lblTiempoAtencion` | Etiqueta / Contador | Sí | Tiempo transcurrido | Columna 12: Formato dinámico `HH:MM:SS` | ✅ Entregado |
| `lblUsuarioValidacion` | Etiqueta / Texto | No | Nombre del gestor validador TDP | Columna 13: Identificador del usuario que dictaminó | ✅ Entregado |
| `lblFechaRegistro` | Etiqueta / Fecha y Hora | Sí | Marca temporal de creación | Columna 14: Formato `YYYY-MM-DD HH:MM:SS` | ✅ Entregado |
| `lblFechaAtencion` | Etiqueta / Fecha y Hora | No | Marca temporal de dictamen | Columna 15: Formato `YYYY-MM-DD HH:MM:SS` | ✅ Entregado |
| `bdgEstado` | Badge de Estado Consolidado | Sí | Estado de la solicitud | Columna 16: `ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, etc. | ✅ Entregado |
| `lblPep1` | Etiqueta / Texto | No | Elemento PEP nivel 1 | Columna 17: Solo lectura | ✅ Entregado |
| `lblPep2` | Etiqueta / Texto | No | Elemento PEP nivel 2 | Columna 18: Solo lectura presupuestal | ✅ Entregado |
| `lblGrafo` | Etiqueta / Texto | No | Grafo de operaciones SAP | Columna 19: Solo lectura | ✅ Entregado |
| `lblProyecto` | Etiqueta / Texto | Sí | Nombre del proyecto macro | Columna 20: Solo lectura | ✅ Entregado |
| `lblSubProyecto` | Etiqueta / Texto | Sí | Nombre del subproyecto | Columna 21: Solo lectura | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Inmutabilidad de códigos de ItemPlan, Solicitud y Vale de Reserva. | Integridad |
| `RN-GLO-002` | Autenticación y Perfil Activo | Acceso regulado bajo Permiso DB 128. Bloqueo total a contratas. | Seguridad / SoD |
| `RN-FIJ-023` | Formato de Vale de Reserva | Tanto `VR` como `VR ROBOT` deben cumplir con 7 dígitos numéricos. | Formato |
| `RN-FIJ-026` | Segregación SoD | Contratas que emiten solicitudes no pueden auditarlas ni resolverlas. | Seguridad |
| `RN-FIJ-027` | Determinación de Estado Consolidado | El estado consolidado refleja el dictamen agregado de todas las partidas. | Lógica de Negocio |
| `RN-FIJ-035` | Correlativo Único de Solicitud | Código correlativo numérico generado al registrarse la solicitud. | Trazabilidad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Seguridad:**  
  * `MSG-FIJ-VR-001`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR."`
* **Mensaje de Búsqueda sin Resultados:**  
  * `MSG-FIJ-VR-002`: `"No se encontraron solicitudes de Vale de Reserva coincidentes con los filtros seleccionados."`
* **Mensaje Informativo de Cierre:**  
  * `MSG-FIJ-VR-015`: `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosSolicitudVr` (Panel Superior de Filtros):**
  * *Función:* Acota por Jefatura, EECC, Fase, Tipo, Estado e ItemPlan.
  * *Comportamiento:* Preselecciona `cboFase` con el año actual (`2026`).
* **`tblBandejaSolicitudVr` (Grilla Principal de 21 Columnas):**
  * *Columna ACCIÓN (Doble Botón):*
    - Botón superior `btnGestionarMateriales` (icono de documento): Abre modal de atención y validación (`HU-FIJ-291`).
    - Botón inferior `btnEditarVrRobot` (icono de herramienta): Abre modal de actualización de `VR ROBOT` (`HU-FIJ-292`).
  * *Contador `lblTiempoAtencion`:* Timer en caliente que calcula y actualiza visualmente las horas transcurridas desde la solicitud.
  * *Badge `bdgEstadoRpa`:* Verde (`RPA 100%`) si todos los ítems están habilitados para el robot; Amarillo (`CHECK RPA PENDIENTE`) si hay partidas que requieren activación manual.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* Arquitectura modular reactiva en Angular 18+ con Signals para el manejo del dataset y timers desacoplados con `rxjs/interval`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-290 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes de VR con filtros superiores y fase actual 2026
  Dado que un Gestor TDP con Permiso DB 128 accede a "/getBandejaSolicitudVr"
  Cuando la página carga sus controles
  Entonces el selector "cboFase" preselecciona de forma automática el año actual "2026"
  Cuando el gestor selecciona la Jefatura "Arequipa" y presiona "btnConsultar"
  Entonces el sistema despliega la grilla "tblBandejaSolicitudVr" con 21 columnas
  Y presenta el contador dinámico "lblTiempoAtencion" en formato HH:MM:SS
  Y la columna "bdgEstadoRpa" refleja el estado de automatización correspondiente ("RPA 100%" o "CHECK RPA PENDIENTE").

@HU-FIJ-290 @filtering @busqueda_itemplan
Escenario: Búsqueda puntual por código de ItemPlan
  Dado que el gestor ingresa "26-7987999620" en "txtItemPlan"
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema acota el dataset y presenta únicamente las solicitudes asociadas a dicha obra
  Y despliega los botones tácticos superior e inferior en la columna ACCIÓN.

@HU-FIJ-290 @negative @security_sod
Escenario: Bloqueo perimetral para Empresas Colaboradoras (EECC)
  Dado que un usuario perteneciente a una contrata colaboradora intenta ingresar a "/getBandejaSolicitudVr"
  Cuando el sistema evalúa sus permisos
  Entonces detecta la ausencia del Permiso DB 128 y scope "fija:vr:read"
  Y emite el código HTTP 403 Forbidden y la alerta "MSG-FIJ-VR-001" bloqueando la consola.
```\n