---
id: "HU-FIJ-253"
title: "Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-252"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandejaValidacion"
  permission_db_id: 99
  endpoint: "controllers/cf_plantaInterna/C_bandeja_validacion.php::getDetallePartidasVal"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-253`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-253` (✅ Entregado)
* **Título de la Historia:** Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Validación PIN (`/bandejaValidacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_GESTOR` [145], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `CALIDAD_JEFE` [158], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el ícono de dólar "$" para abrir el modal visual "EDITAR PTR" y auditar en modo solo lectura la tabla "PTRs Asociadas" (con cantidades iniciales y finales resaltadas en amarillo), y hacer clic en el ícono de carpeta para desplegar el modal "Evidencias" y descargar los informes técnicos y protocolos fotográficos adjuntados por la contrata, (✅ Entregado)
* **Valor / Beneficio (Para):** Constatar la conformidad física de las labores ejecutadas en sala técnica, fiscalizar las variaciones de metrados y respaldar con evidencia documental la procedencia de la liquidación antes de dictaminar la obra. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles técnicos de supervisión y calidad TDP con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_JEFE` (ID `158`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_pin:read` (Permiso DB ID `99`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Los botones interactivos de auditoría ("$" y carpeta) están condicionados a la presencia del scope.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/planta-interna/validaciones/{itemplan}/partidas` y `GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias` asegurados con `@PreAuthorize("hasAuthority('fija:validacion_pin:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La aprobación de una obra liquidada compromete recursos presupuestales para las solicitudes de Edición y Certificación de OC. Conforme a `RN-FIJ-019`, el gestor debe fiscalizar analíticamente los metrados finales preliquidados y corroborar la existencia de pruebas reflectométricas y fotografías de la instalación.
* **Paso previo en la operación:** El gestor localiza la obra preliquidada en la grilla principal (`HU-FIJ-252`).
* **Paso posterior en la operación:** Una vez auditadas las partidas y evidencias, el gestor procede a emitir el dictamen de validación: Aprobación o Rechazo (`HU-FIJ-254`).
* **Premisas de Estado:** La obra debe encontrarse en estado `Pre Liquidado`.
* 🚫 **Fuera de Alcance:** La modificación de partidas (la vista es estrictamente de solo lectura a pesar del nombre legacy del botón) y el dictamen resolutivo de aprobación/rechazo (atendido en `HU-FIJ-254`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `tbl`, `bdg`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAuditarPartidas` | Botón de Ícono ("$") | Sí | Botón en columna ACCIÓN. Dispara `onClick`. | Abre el diálogo modal `mdlEditarPtr` para la auditoría de partidas. | ✅ Entregado |
| `mdlEditarPtr` | Modal Emergente | Sí | Modal de consulta de orden y partidas. | Muestra cabecera con código de PTR, TOTAL liquidado y botón "EDITAR". | ✅ Entregado |
| `lblCodigoPtr` | Etiqueta Informativa | Sí | Muestra el código de la PTR/PO evaluada. | Solo lectura. Identificador unívoco de la orden. | ✅ Entregado |
| `lblTotalLiquidado` | Etiqueta Numérica | Sí | Muestra el importe total liquidado de la orden. | Formato moneda nacional (`S/ #,##0.00`). | ✅ Entregado |
| `btnVerPartidas` | Botón de Acción ("EDITAR") | Sí | Botón rojo dentro del modal inicial. Dispara `onClick`. | **Comportamiento Read-Only:** Despliega la tabla analítica "PTRs Asociadas" en modo estrictamente de solo lectura. | ✅ Entregado |
| `tblPartidasValidadas` | Grilla DataTable | Sí | Tabla "PTRs Asociadas" al interior del modal. | Columnas: ACCIÓN, ACTIVIDAD, PRECIO, BAREMO, CANTIDAD INICIAL, CANTIDAD FINAL, COSTO MO, PRECIO KIT, COSTO MAT, COSTO TOTAL. | ✅ Entregado |
| `bdgCantidadFinal` | Insignia / Resaltado | Sí | Resaltado visual en color amarillo de CANTIDAD INICIAL y CANTIDAD FINAL. | Permite identificar al instante variaciones de metrado respecto a la cotización inicial. | ✅ Entregado |
| `btnAceptarPartidas` | Botón de Acción | Sí | Cierra la vista de partidas y regresa a la grilla. Dispara `onClick`. | Cierra `mdlEditarPtr` sin aplicar mutaciones. | ✅ Entregado |
| `btnVerEvidencias` | Botón de Ícono (Carpeta) | Sí | Botón en columna ACCIÓN. Dispara `onClick`. | Abre el modal interactivo `mdlEvidencias`. | ✅ Entregado |
| `mdlEvidencias` | Modal Emergente | Sí | Modal para la inspección y descarga de entregables técnicos. | Grilla de 3 columnas: NRO, ESTACIÓN, EVIDENCIA. | ✅ Entregado |
| `tblEvidenciasEntregables` | Grilla DataTable | Sí | Tabla de archivos dentro de `mdlEvidencias`. | Lista los protocolos reflectométricos, pruebas de enlace y panel fotográfico. | ✅ Entregado |
| `btnDescargarEvidencia` | Enlace / Botón | Sí | Enlaces interactivos "Descargar Evidencia N". Dispara `onClick`. | Descarga local del archivo de sustento desde el repositorio documental. | ✅ Entregado |
| `btnCerrarModalEvidencias` | Botón de Ícono ("x") | Sí | Botón en cabecera superior derecha. Dispara `onClick`. | Cierra `mdlEvidencias` retornando el foco a la grilla principal. | ✅ Entregado |
| `spnCargaAuditoria` | Spinner de Progreso | No | Indicador durante la descarga de partidas o evidencias. | Se activa mientras el microservicio compila los datos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Roles | Auditoría reservada a perfiles técnicos TDP autorizados (Permiso DB 99). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La visualización de partidas y descarga de evidencias se registran en los logs de auditoría pasiva. | Trazabilidad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Las partidas y evidencias consultadas pertenecen a obras en estado `Pre Liquidado`. | Integridad de Datos |
| `RN-FIJ-019` | Auditoría de Metrados y Evidencias Obligatorias | Es condición mandatoria auditar las partidas y confirmar la existencia de pruebas reflectométricas y fotos antes de validar. | Regla de Validación Técnica |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Consulta:**
  * `MSG-FIJ-754`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Falta de permiso).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).
  * `MSG-FIJ-725`: `"El archivo de evidencia técnica no se encuentra disponible para descarga."` (Evidencia física no hallada).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnAuditarPartidas` y `mdlEditarPtr` (Modal "$"):**
  * *Función Operativa:* Permitir la auditoría financiera granular de la orden preliquidada.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono "$".
  * *Validación y Reglas Asociadas:* Despliega la cabecera con código de PTR y monto total. Al pulsar el botón rojo `btnVerPartidas` ("EDITAR"), abre la tabla `tblPartidasValidadas` en modo estrictamente de solo lectura.
  * *Feedback Visual al Usuario:* Las columnas `CANTIDAD INICIAL` y `CANTIDAD FINAL` se renderizan con sombreado amarillo destacado (`bdgCantidadFinal`) para evidenciar cualquier incremento o decremento de metrado introducido en campo.

* **`btnVerEvidencias` y `mdlEvidencias` (Modal Carpeta):**
  * *Función Operativa:* Verificar los protocolos técnicos y sustentos fotográficos de la instalación física.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de carpeta.
  * *Validación y Reglas Asociadas:* Lista los entregables vinculados a la estación PIN. Al pulsar `btnDescargarEvidencia`, el sistema genera una URL de descarga segura.
  * *Feedback Visual al Usuario:* Modal limpio con enlaces de descarga directa identificados por número correlativo.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales emergentes `MatDialog` con fondos bloqueantes y botones de cierre claros.
* **Manejo de Estado Reactivo:** Datos de auditoría cargados asíncronamente mediante servicios especializados `ValidacionPinService` y vinculados a Angular Signals.
* **Flujo de Interacción:**
  1. El gestor hace clic en el ícono "$" de una fila preliquidada.
  2. Revisa el código PTR y pulsa el botón rojo "EDITAR".
  3. Se despliega la tabla "PTRs Asociadas" en modo solo lectura; el gestor audita las cantidades destacadas en amarillo y presiona "Aceptar".
  4. Hace clic en el ícono de carpeta y abre `mdlEvidencias`.
  5. Descarga y verifica el informe de reflectometría y el panel fotográfico.
  6. Cierra el modal con "x" y queda habilitado para resolver el dictamen de validación (`HU-FIJ-254`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-253 @smoke @happy_path
Escenario: Auditoría visual de partidas en modal EDITAR PTR (Solo Lectura)
  Dado que el gestor visualiza una obra en estado Pre Liquidado en la grilla
  Cuando hace clic en el ícono de dólar "$" y posteriormente pulsa el botón rojo "btnVerPartidas"
  Entonces el sistema abre la vista "tblPartidasValidadas" en modo estrictamente de solo lectura
  Y resalta visualmente en color amarillo las columnas "CANTIDAD INICIAL" y "CANTIDAD FINAL"
  Y no permite editar ni modificar ningún campo numérico ni tarifario
  Y al hacer clic en "btnAceptarPartidas" el diálogo se cierra retornando a la grilla principal.

@HU-FIJ-253 @happy_path @evidencias
Escenario: Consulta y descarga exitosa de evidencias de preliquidación
  Dado que el gestor pulsa el ícono de carpeta en la columna ACCIÓN
  Cuando se despliega el modal "mdlEvidencias"
  Entonces lista los entregables técnicos de la estación "PIN"
  Y al hacer clic en el enlace "btnDescargarEvidencia" descarga localmente el archivo técnico de respaldo.

@HU-FIJ-253 @negative @missing_file
Escenario: Alerta visual ante archivo de evidencia no hallado
  Dado que el gestor hace clic en descargar un entregable no existente en el repositorio
  Cuando el servidor responde HTTP 404
  Entonces el frontend captura la excepción y muestra el toast "MSG-FIJ-725" sin cerrar el modal.
```\n