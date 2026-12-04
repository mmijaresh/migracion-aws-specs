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
  - "RN-FIJ-078"
  - "RN-FIJ-079"
legacy_reference:
  route: "/getBandejaSolicitudVr"
  permission_db_id: 128
  endpoint: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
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
* **Acción / Necesidad (Quiero):** Acceder a la consola `/getBandejaSolicitudVr`, **aplicar obligatoriamente al menos un (1) filtro de búsqueda** (`Jefatura`, `EECC`, `Fase`, `Tipo de Solicitud`, `Estado de Atención` o `ItemPlan`) para habilitar la consulta sin sobrecargar el motor de base de datos (`RN-FIJ-078`), y visualizar la grilla interactiva de 21 columnas con el estado RPA (`RPA 100%` / `CHECK RPA PENDIENTE`), el contador dinámico de tiempo de atención (`HH:MM:SS`), tipos concatenados y **los controles de acción en fila condicionados por perfil y autorización de usuario (`RN-FIJ-079`)**:
  - Para usuarios generales autorizados: Un único botón superior `btnGestionarMateriales` (ícono de edición) para auditar partidas (`HU-FIJ-291`).
  - Para usuarios especiales autorizados (`JROMERO` y `AROMANI` en AS-IS / rol administrador VR Robot en TO-BE): Dos botones en fila, incorporando el botón inferior `btnEditarVrRobot` (ícono de herramienta) para actualizar el VR del robot RPA (`HU-FIJ-292`). (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar, priorizar y monitorear el flujo de resolución de las solicitudes de cambio de materiales generadas por contratas sobre órdenes con Vale de Reserva asignado, supervisando la actividad del robot RPA (`RPASAPUSER`), evitando demoras operativas en campo y garantizando la segregación de privilegios sobre la reasignación de VR de automatización. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles activos con Permiso DB ID 128 (`Bandeja Solicitud VR`):
  * Gestores territoriales y funcionales: IDs `104`, `105`, `108`, `110`, `131`, `129`, `145`, `126`, `132`, `124`, `150`, `151`, `115`, `106`, `149`, `4`.
* **Segregación de Funciones Estricta (SoD):** Bloqueo perimetral a contratas colaboradoras (`SOD-FIJ-001`). Las EECC que emiten solicitudes en `getSolicitudVR` no tienen acceso ni atribuciones en este módulo.
* **Restricción Especial para Edición de VR ROBOT (`RN-FIJ-079`):**
  * **Comportamiento AS-IS (Línea Base Legacy):** El botón inferior `btnEditarVrRobot` no se visualiza por el simple hecho de pertenecer a un perfil de soporte o tener el Permiso 128; requiere tener el usuario registrado explícitamente en base de datos. Actualmente en producción, los **únicos dos (2) usuarios autorizados son `JROMERO` y `AROMANI`**. Cualquier otro usuario con Permiso 128 visualiza únicamente el botón `btnGestionarMateriales`.
  * **Recomendación Arquitectural Cloud TO-BE:** En el arquetipo destino Spring Boot 3 / Angular 18+, cablear nombres de usuario nominales (*hardcoding*) en base de datos es un antipatrón frente a los lineamientos del CoE de Seguridad. Se recomienda sustituir la validación nominal por un scope/permiso RBAC granular (`fija:vr:robot:update` o `ROLE_VR_ROBOT_ADMIN`).
  * ⚠️ **Definición de Negocio Pendiente (TDP / Integratel):** Negocio debe confirmar formalmente si en el TO-BE se preservará la restricción nominal exclusiva para `JROMERO` y `AROMANI`, o si se migrará a un rol RBAC formal asignable a los integrantes del perfil `despliegue_soporte`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:read`, `fija:materiales:audit` (y adicionalmente `fija:vr:robot:update` para el botón inferior).
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:jefatura` (restringe a zonales permitidas si aplica).
* **Comportamiento en Frontend (Angular 18+):** Enrutamiento regulado por `PermissionGuard` con directiva `*hasPermission="'fija:vr:read'"`. Renderizado del botón `btnEditarVrRobot` condicionado a `*hasPermission="'fija:vr:robot:update'"` o verificación de usuario autorizado.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@GetMapping("/api/v1/fija/gestion-vr/bandeja-solicitudes")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que una obra cuenta con Vale de Reserva y se encuentra en ejecución, la Empresa Colaboradora puede requerir adición, devolución o modificación de materiales. Estas solicitudes se encolan en esta consola para que los gestores de Integratel auditen la procedencia y decidan el canal de atención (automático vía RPA o manual).
* **Paso previo en la operación:** La contrata generó una solicitud de cambio de materiales desde la interfaz de Solicitud VR (`HU-FIJ-219`, `HU-FIJ-220`).
* **Paso posterior en la operación:** El gestor selecciona la acción en la primera columna para abrir el modal de atención de materiales (`HU-FIJ-291`) o el modal de actualización de `VR ROBOT` (`HU-FIJ-292`).
* **Premisas de Estado:**
  * Órdenes vinculadas a PTR/PO de materiales con Vale de Reserva (VR) previo de 7 dígitos.
* 🚫 **Fuera de Alcance:** La gestión transaccional de partidas dentro del modal (cubierta en `HU-FIJ-291`) y la edición de `VR ROBOT` (cubierta en `HU-FIJ-292`).

### 2.1 Evidencias Visuales Vinculadas

* **`assets/Filtros.png`:** Cabecera de filtros y grilla inicial vacía (`No data available in table`) al cargar la consola o presionar `CONSULTAR` sin criterios aplicados.
* **`assets/Grilla principal.png`:** Grilla principal para usuario estándar (con filtro `Atencion Pendiente` aplicado); la columna `ACCIÓN` contiene **un solo botón táctico** (`btnGestionarMateriales`).
* **`assets/Grilla principal - usuario especial.png`:** Grilla principal para usuario especial autorizado (`JROMERO` / `AROMANI`), donde la columna `ACCIÓN` despliega **los dos botones tácticos** (`btnGestionarMateriales` y `btnEditarVrRobot`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboJefatura` | Selector Desplegable (`Select2`) | No | Filtra por jefatura territorial, dispara onChange | Despliega catálogo territorial de jefaturas SAP (Arequipa, Trujillo, etc.) | ✅ Entregado |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara onChange | Despliega catálogo de contratas activas (COBRA, DOMINION, LARI, etc.) | ✅ Entregado |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por año operativo, dispara onChange | Permite seleccionar cualquier año operativo del catálogo (2021 a 2026+) | ✅ Entregado |
| `cboTipoSolicitud` | Selector Desplegable (`Select2`) | No | Filtra por movimiento, dispara onChange | Opciones fijas: `Adicionar`, `Devolucion`, `Modificar` | ✅ Entregado |
| `cboEstadoAtencion` | Selector Desplegable (`Select2`) | No | Filtra por estado consolidado, dispara onChange | Opciones: `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total` | ✅ Entregado |
| `txtItemPlan` | Cuadro de Texto / Input | No | Búsqueda puntual de obra, dispara onInput / onEnter | Longitud de 13 caracteres alfanuméricos | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Dispara consulta asíncrona, dispara onClick | **Regla Obligatoria (`RN-FIJ-078`):** Exige que el usuario aplique al menos un (1) filtro (`cboJefatura`, `cboEecc`, `cboFase`, `cboTipoSolicitud`, `cboEstadoAtencion` o `txtItemPlan`). Si se presiona sin filtros, no ejecuta consulta y mantiene la grilla vacía (`No data available in table`) | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Buscador dinámico rápido, dispara onInput / debounce 300ms | Filtra en caliente en memoria cliente sobre las 21 columnas | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia filas por vista, dispara onChange | Opciones: 10, 15 (defecto), 25, 50, 100 filas | ✅ Entregado |
| `tblBandejaSolicitudVr` | Grilla DataTable | Sí | Despliega solicitudes de VR, ordenamiento reactivo | Tabla interactiva de 21 columnas con scroll horizontal y sticky header | ✅ Entregado |
| `btnGestionarMateriales` | Botón de Fila (Icono Edición Superior) | Sí | Abre modal de atención de materiales, dispara onClick | Columna 1 (ACCIÓN - Superior): Habilitado para todos los usuarios con Permiso 128. Emite evento hacia `HU-FIJ-291` | ✅ Entregado |
| `btnEditarVrRobot` | Botón de Fila (Icono Herramienta Inferior) | No | Abre modal de edición VR ROBOT, dispara onClick | Columna 1 (ACCIÓN - Inferior): **Restringido a usuario especial autorizado (`RN-FIJ-079`)**. En AS-IS exclusivo para `JROMERO` y `AROMANI`. Emite evento hacia `HU-FIJ-292` | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Muestra código PTR/PO | Columna 2: Código identificador de la orden | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra código de obra (13 car.) | Columna 3: Código unívoco del proyecto en PlanObra | ✅ Entregado |
| `lblCodigo` | Etiqueta / Texto | Sí | Código correlativo de solicitud | Columna 4: Identificador numérico único de solicitud (ej. `201935988`) | ✅ Entregado |
| `lblVr` | Etiqueta / Texto | Sí | Vale de Reserva actual (7d) | Columna 5: Código numérico de 7 dígitos (`RN-FIJ-023`) | ✅ Entregado |
| `lblVrRobot` | Etiqueta / Texto | Sí | Código VR del robot RPA | Columna 6: Código numérico de 7 dígitos asignado/actualizado | ✅ Entregado |
| `lblJefatura` | Etiqueta / Texto | Sí | Demarcación territorial | Columna 7: Solo lectura (ej. `Arequipa`) | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Contratista ejecutora | Columna 8: Razón social de la EECC | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Año operativo de la fase | Columna 9: Solo lectura (ej. `2025`) | ✅ Entregado |
| `lblTipoSolicitud` | Etiqueta / Texto | Sí | Tipos de movimientos | Columna 10: Concatenados por coma si hay múltiples (`RN-FIJ-035`) | ✅ Entregado |
| `bdgEstadoRpa` | Badge Informativo | Sí | Estado de automatización bot | Columna 11: `RPA 100%` o `CHECK RPA PENDIENTE` | ✅ Entregado |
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
| `RN-FIJ-078` | Obligatoriedad de Criterio de Filtrado en Consulta | Para ejecutar la consulta, el usuario debe aplicar obligatoriamente al menos un (1) filtro. Si se presiona CONSULTAR sin filtros, no se traen datos (`No data available in table`), protegiendo la base de datos de consultas masivas. | Rendimiento / Control Preventivo |
| `RN-FIJ-079` | Restricción Exclusiva de Visibilidad para Edición VR ROBOT | La visualización y acción del botón inferior `btnEditarVrRobot` está restringida en el AS-IS a usuarios autorizados nominales en base de datos (`JROMERO` y `AROMANI`). En TO-BE se propone gobernar bajo scope RBAC (`fija:vr:robot:update`), sujeto a confirmación de negocio. | Seguridad / Autorización Especial |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Seguridad:**  
  * `MSG-FIJ-VR-001`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR."`
* **Mensaje de Búsqueda sin Resultados:**  
  * `MSG-FIJ-VR-002`: `"No se encontraron solicitudes de Vale de Reserva coincidentes con los filtros seleccionados."`
* **Mensaje Informativo de Cierre:**  
  * `MSG-FIJ-VR-015`: `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."`
* **Comportamiento Preventivo de Grilla Vacía (`RN-FIJ-078`):**  
  * Al ingresar a la pantalla o pulsar `CONSULTAR` sin filtros seleccionados, la tabla no ejecuta peticiones masivas y permanece en estado inicial: `"No data available in table"`.

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosSolicitudVr` (Panel Superior de Filtros):**
  * *Función:* Permite acotar por Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención e ItemPlan.
  * *Comportamiento de Validación Reactiva (`RN-FIJ-078`):* El botón `btnConsultar` evalúa la presencia de al menos un filtro con valor válido. Si todos los controles permanecen en estado inicial vacío, el sistema no ejecuta la consulta al microservicio y la grilla se mantiene con la leyenda `No data available in table`.
* **`tblBandejaSolicitudVr` (Grilla Principal de 21 Columnas):**
  * *Columna ACCIÓN (Comportamiento Condicional `RN-FIJ-079`):*
    - **Para usuario estándar:** Se renderiza únicamente el botón superior `btnGestionarMateriales` (icono de documento/edición), el cual abre el modal de atención y validación de materiales (`HU-FIJ-291`). Ver evidencia `assets/Grilla principal.png`.
    - **Para usuario especial autorizado (`JROMERO` / `AROMANI` en AS-IS, `fija:vr:robot:update` en TO-BE):** Se renderizan simultáneamente los dos botones tácticos en la misma celda: el botón superior `btnGestionarMateriales` y el botón inferior `btnEditarVrRobot` (icono de herramienta/cuatro cuadrados), el cual abre el modal de actualización de `VR ROBOT` (`HU-FIJ-292`). Ver evidencia `assets/Grilla principal - usuario especial.png`.
  * *Contador `lblTiempoAtencion`:* Timer en caliente que calcula y actualiza visualmente las horas transcurridas desde la solicitud en formato `HH:MM:SS`.
  * *Badge `bdgEstadoRpa`:* Estado de automatización bot (`RPA 100%` o `CHECK RPA PENDIENTE`).

### 6.2 Gobernanza de Seguridad y Definición de Negocio para `btnEditarVrRobot`

1. **Hallazgo AS-IS (Línea Base):** En la solución PHP legacy, la visibilidad de `btnEditarVrRobot` está cableada en base de datos vinculada a los usuarios específicos `JROMERO` y `AROMANI`. Ningún otro usuario, aun teniendo el permiso de la bandeja (ID 128) o el perfil `despliegue_soporte`, puede visualizar este botón.
2. **Recomendación Arquitectural TO-BE:** En el arquetipo destino Cloud (Spring Boot 3 / Angular 18+), la práctica estándar de arquitectura CoE Seguridad consiste en eliminar listas nominales cableadas y gestionar el privilegio mediante un scope OAuth2 granular (ej. `fija:vr:robot:update`).
3. **Decisión de Negocio Pendiente:** Se deja formalmente documentado para la aprobación de Integratel / TDP:
   - *Opción A (Conservadora):* Mantener una tabla de parámetros en base de datos con los nombres de usuario autorizados nominalmente (`JROMERO`, `AROMANI`).
   - *Opción B (Evolutiva / Recomendada):* Asignar el scope `fija:vr:robot:update` a través del módulo de gestión de usuarios y roles RBAC a cualquier gestor autorizado de soporte técnico.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-290 @validation @filtro_obligatorio
Escenario: Bloqueo de consulta por omisión de filtros de búsqueda (RN-FIJ-078)
  Dado que un Gestor TDP con Permiso DB 128 accede a "/getBandejaSolicitudVr"
  Cuando la página carga sus controles con los filtros vacíos
  Y el gestor presiona el botón "btnConsultar" sin seleccionar Jefatura, EECC, Fase, Tipo, Estado ni ItemPlan
  Entonces el sistema bloquea la ejecución de la consulta al backend
  Y la grilla "tblBandejaSolicitudVr" permanece vacía mostrando "No data available in table".

@HU-FIJ-290 @happy_path @filtrado_exitoso
Escenario: Consulta exitosa aplicando al menos un filtro de búsqueda
  Dado que el gestor se encuentra en "/getBandejaSolicitudVr"
  Cuando selecciona el Estado de Atención "Atencion Pendiente" en "cboEstadoAtencion"
  Y presiona el botón "btnConsultar"
  Entonces el sistema ejecuta la consulta y despliega las solicitudes coincidentes en "tblBandejaSolicitudVr"
  Y presenta las 21 columnas con sus correspondientes datos, tiempos de atención y estados RPA.

@HU-FIJ-290 @security @usuario_estandar
Escenario: Renderizado de grilla para usuario estándar (un solo botón en columna ACCIÓN)
  Dado que un gestor estándar con Permiso DB 128 pero sin autorización especial de VR Robot consulta la bandeja
  Cuando se renderizan las filas de solicitudes en "tblBandejaSolicitudVr"
  Entonces en la columna ACCIÓN se visualiza únicamente el botón superior "btnGestionarMateriales"
  Y el botón inferior "btnEditarVrRobot" permanece oculto y no accesible en el DOM.

@HU-FIJ-290 @security @usuario_especial
Escenario: Renderizado de grilla para usuario especial autorizado (dos botones en columna ACCIÓN - RN-FIJ-079)
  Dado que el usuario autenticado es un gestor autorizado ("JROMERO", "AROMANI" en AS-IS o usuario con scope "fija:vr:robot:update" en TO-BE)
  Cuando consulta y se renderizan las solicitudes en "tblBandejaSolicitudVr"
  Entonces en la columna ACCIÓN se despliegan simultáneamente los dos botones tácticos:
    | Posición | Identificador Control | Acción Operativa |
    | Superior | btnGestionarMateriales | Abre modal de atención y validación de materiales |
    | Inferior | btnEditarVrRobot | Abre modal de actualización de VR ROBOT |

@HU-FIJ-290 @filtering @busqueda_itemplan
Escenario: Búsqueda puntual por código de ItemPlan
  Dado que el gestor ingresa "26-7987999620" en "txtItemPlan"
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema acota el dataset y presenta únicamente las solicitudes asociadas a dicha obra.

@HU-FIJ-290 @negative @security_sod
Escenario: Bloqueo perimetral para Empresas Colaboradoras (EECC)
  Dado que un usuario perteneciente a una contrata colaboradora intenta ingresar a "/getBandejaSolicitudVr"
  Cuando el sistema evalúa sus permisos
  Entonces detecta la ausencia del Permiso DB 128 y scope "fija:vr:read"
  Y emite el código HTTP 403 Forbidden y la alerta "MSG-FIJ-VR-001" bloqueando la consola.
```
