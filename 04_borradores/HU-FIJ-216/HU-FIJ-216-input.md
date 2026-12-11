---
id: "HU-FIJ-216"
title: "Modal de Consulta y Auditoría Granular de Materiales por Solicitud de VR"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-215"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
legacy_reference:
  route: "/getBandejaAtencionSolicitud"
  permission_db_id: 129
  endpoint: "controllers/cf_liquidacion/C_bandeja_atencion_solicitud_vr.php::getDetalleAtencionSolicitud"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-216`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-216` (✅ Entregado)
* **Título de la Historia:** Modal de Consulta y Auditoría Granular de Materiales por Solicitud de VR (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Atención Solicitud VR (`/getBandejaAtencionSolicitud`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`, `CAP`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón de acción de una solicitud en la grilla principal (ícono de herramienta en columna ACCIÓN), abrir la ventana modal interactiva "CONSULTA" con el subtítulo dinámico del ItemPlan y examinar la tabla interna de 9 columnas que detalla el código de la PO/PTR, el código de la solicitud de VR (`CÓDIGO`), el código SAP y descripción del material, las cantidades solicitadas y finales, el tipo de movimiento, el sustento técnico de rechazo en la columna DESCRIPCIÓN y el veredicto individual (VALIDADO, PENDIENTE, RECHAZADO), (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar minuciosamente partida por partida la resolución tomada sobre cada material, permitiendo a la contrata conocer la justificación formal ante ítems denegados y a Integratel validar la consistencia de los metrados aprobados sin alterar datos de la orden. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Mismos perfiles autorizados con Permiso DB ID 129 (`fija:materiales:read`):
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID: 127)
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
  * `ADMINISTRADOR` (ID: 4)
  * `CAP` (ID: 45)
* **Segregación de Tenencia:** La consulta backend del detalle valida que si el usuario es contratista, la solicitud pertenezca a su `idEmpresaColabSession`.
* **Naturaleza Estrictamente Read-Only:** El modal no expone inputs editables, botones de guardar, validar ni rechazar. Su función es 100% de inspección y auditoría.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:materiales:read`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura modal con backdrop estático y teclado bloqueante.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint GET `/api/v1/fija/gestion-vr/atencion-solicitudes/{codigo_solicitud}/materiales` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:materiales:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una solicitud de Vale de Reserva puede agrupar múltiples materiales y operaciones distintas (ej. agregar un tipo de cable y devolver otro). Para comprender por qué una solicitud resultó con `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA`, el usuario necesita una vista granular donde cada partida muestre su estado individual y la justificación explícita ingresada por el validador.
* **Paso previo en la operación:** El operador identificó la solicitud en la grilla principal `/getBandejaAtencionSolicitud` (`HU-FIJ-215`).
* **Paso posterior en la operación:** El operador revisa las partidas, utiliza utilitarios de exportación o impresión si lo requiere y cierra el modal retornando a la grilla principal.
* **Premisas de Estado:**
  * Los registros de materiales provienen de `solicitud_vale_reserva_detalle`.
  * Todo ítem en estado `RECHAZADO` debe contener en `DESCRIPCIÓN` el sustento obligatorio registrado por el validador (`RN-FIJ-027`).
* 🚫 **Fuera de Alcance:** La modificación de cantidades, la alteración del veredicto del material y la gestión de aprobación en SAP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlConsultaDetalle` | Diálogo Modal Emergente | Sí | Contenedor principal de consulta de materiales | Modal centrado con fondo atenuado y scroll interno independiente | ✅ Entregado |
| `lblTituloModal` | Etiqueta / Texto | Sí | Título estático de cabecera | Muestra texto fijo: **`"CONSULTA"`** | ✅ Entregado |
| `lblSubtituloItemplan` | Etiqueta / Texto | Sí | Subtítulo dinámico con código de obra | Formato: **`"Itemplan: [CÓDIGO_ITEMPLAN]"`** (ej. `Itemplan: 26-9425212545`) | ✅ Entregado |
| `txtBuscarRegistrosModal` | Cuadro de Texto / Input | No | Buscador rápido interno, dispara onInput / debounce 300ms | Filtra partidas de materiales en memoria cliente en tiempo real | ✅ Entregado |
| `cboPaginacionModal` | Selector Desplegable | Sí | Cambia filas visibles, dispara onChange | Opciones: 15 (defecto), 30, 45, Todo | ✅ Entregado |
| `btnPrintModal` | Botón de Acción | No | Imprime grilla interna, dispara onClick | Abre diálogo de impresión del navegador enfocado en el contenido modal | ✅ Entregado |
| `btnFullScreenModal` | Botón de Acción | No | Maximiza modal, dispara onClick | Alterna tamaño completo del modal en pantalla | ✅ Entregado |
| `btnExportExcelModal` | Botón de Acción | No | Exporta detalle a Excel, dispara onClick | Genera y descarga archivo `.xlsx` con las partidas visibles | ✅ Entregado |
| `btnExportCsvModal` | Botón de Acción | No | Exporta detalle a CSV, dispara onClick | Genera y descarga archivo `.csv` con las partidas | ✅ Entregado |
| `tblDetalleMateriales` | Grilla DataTable Interna | Sí | Despliega partidas de la solicitud, ordenamiento reactivo | Tabla interactiva de 9 columnas en solo lectura (`assets/Consulta.png`) | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Código de la PO/PTR | Columna 1: Código correlativo de la orden asociada (ej. `2026-1951300004`) | ✅ Entregado |
| `lblCodigo` | Etiqueta / Texto | Sí | Código de la Solicitud de VR | Columna 2: Identificador correlativo unívoco de la solicitud de Vale de Reserva (ej. `201936016`, corroborado en `assets/Consulta.png`) | ✅ Entregado |
| `lblCodigoMaterial` | Etiqueta / Texto | Sí | Código SAP del material | Columna 3: Identificador técnico de catálogo SAP (ej. `10402530107`) | ✅ Entregado |
| `lblMaterial` | Etiqueta / Texto | Sí | Descripción técnica del material | Columna 4: Nombre descriptivo normalizado del material (ej. `cable f.opt.monomodo kp 32 fibras`) | ✅ Entregado |
| `lblCantidadSolicitada` | Etiqueta / Numérico | Sí | Volumen registrado inicialmente en la solicitud | Columna 5: Unidades físicas solicitadas (ej. `450`, `1`) | ✅ Entregado |
| `lblCantidadFinal` | Etiqueta / Numérico | Sí | Volumen resultante tras la atención/evaluación | Columna 6: Unidades físicas autorizadas o resultantes (ej. `1200`, `1`) | ✅ Entregado |
| `lblTipoSolicitud` | Etiqueta / Texto | Sí | Movimiento de la partida en la orden | Columna 7: `ADICIONAR`, `DEVOLUCION`, `MODIFICAR` | ✅ Entregado |
| `lblDescripcion` | Etiqueta / Área de Texto | Sí | Motivo de rechazo o sustento de auditoría | Columna 8: Sustento formal del validador para ítems rechazados (`RN-FIJ-027`) | ✅ Entregado |
| `bdgValidado` | Badge de Veredicto Individual | Sí | Veredicto individual del material | Columna 9: Badges distintivos (`VALIDADO`, `PENDIENTE`, `RECHAZADO`) | ✅ Entregado |
| `btnCerrarModal` | Botón de Acción Secundario | Sí | Cierra ventana modal, dispara onClick | Cierra `mdlConsultaDetalle` y retorna a la grilla principal sin cambios | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | No alteración de códigos de PTR, material ni solicitud en modal. | Integridad |
| `RN-GLO-002` | Segregación SoD | Modal de lectura pura. Cero capacidad de edición o mutación. | Seguridad |
| `RN-FIJ-026` | Veredicto Individual de Material | Cada ítem refleja de forma determinística `VALIDADO`, `PENDIENTE` o `RECHAZADO`. | Consistencia |
| `RN-FIJ-027` | Trazabilidad y Sustento de Rechazo | Si el ítem es `RECHAZADO`, la columna `DESCRIPCIÓN` exhibe obligatoriamente el motivo del validador. | Auditoría |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Error al Cargar Detalle:**  
  * `MSG-FIJ-626`: `"Error al cargar el detalle de materiales de la solicitud."`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-621`: `"Su sesión ha caducado, actualizar la página"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlConsultaDetalle` (Ventana Modal "CONSULTA"):**
  * *Estructura Visual:* Encabezado con título principal `"CONSULTA"` y subtítulo destacado `"Itemplan: [CÓDIGO_ITEMPLAN]"`.
  * *Barra de Controles Interna:* Integra buscador reactivo `txtBuscarRegistrosModal`, selector `cboPaginacionModal` y utilitarios `btnPrintModal`, `btnFullScreenModal`, `btnExportExcelModal`, `btnExportCsvModal`.
* **`tblDetalleMateriales` (Tabla de 9 Columnas - Corroborada en `assets/Consulta.png`):**
  * *Estructura de Columnas:*
    1. `PTR`: Código correlativo de la orden de trabajo asociada (`lblPtr`, ej. `2026-1951300004`).
    2. `CÓDIGO`: Identificador correlativo unívoco de la solicitud de Vale de Reserva (`lblCodigo`, ej. `201936016`).
    3. `CÓDIGO MATERIAL`: Código maestro homologado SAP del material (`lblCodigoMaterial`, ej. `10402530107`).
    4. `MATERIAL`: Denominación técnica normalizada del material (`lblMaterial`, ej. `cable f.opt.monomodo kp 32 fibras`).
    5. `CANTIDAD SOLICITUD`: Unidades físicas formuladas en la solicitud (`lblCantidadSolicitada`, ej. `450`).
    6. `CANTIDAD FINAL`: Unidades físicas aprobadas tras la evaluación (`lblCantidadFinal`, ej. `1200`).
    7. `TIPO SOLICITUD`: Tipología de movimiento de materiales (`lblTipoSolicitud`: `ADICIONAR`, `DEVOLUCION`, `MODIFICAR`).
    8. `DESCRIPCIÓN`: Área de texto en solo lectura (`lblDescripcion`). Cuando un ítem fue denegado por el validador, expone de forma íntegra el sustento técnico registrado (ej. `"Excede metrado de ingeniería aprobado"`).
    9. `VALIDADO`: Badge distintivo de veredicto individual (`bdgValidado`: `VALIDADO`, `PENDIENTE`, `RECHAZADO`).
* **`btnCerrarModal` (Botón Inferior "Cerrar"):**
  * *Función:* Descarta el modal, libera la memoria de la colección secundaria y restablece el foco sobre la grilla principal.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* Apertura fluida mediante `MatDialog` o modal accesible en Angular 18+. Soporta navegación por teclado (tecla `ESC` dispara el cierre seguro).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-216 @smoke @happy_path
Escenario: Apertura exitosa de modal CONSULTA con desglose de 9 columnas de materiales
  Dado que el usuario localiza una solicitud en la grilla principal "/getBandejaAtencionSolicitud"
  Cuando hace clic en el botón "btnConsultarDetalle" de la columna ACCIÓN
  Entonces el sistema despliega la ventana modal "mdlConsultaDetalle"
  Y exhibe en la cabecera el título "CONSULTA" y el subtítulo dinámico "Itemplan: [CÓDIGO_ITEMPLAN]"
  Y carga en la tabla "tblDetalleMateriales" exactamente las 9 columnas oficiales:
    | Columna | Control UI |
    | PTR | lblPtr |
    | CÓDIGO | lblCodigo |
    | CÓDIGO MATERIAL | lblCodigoMaterial |
    | MATERIAL | lblMaterial |
    | CANTIDAD SOLICITUD | lblCantidadSolicitada |
    | CANTIDAD FINAL | lblCantidadFinal |
    | TIPO SOLICITUD | lblTipoSolicitud |
    | DESCRIPCIÓN | lblDescripcion |
    | VALIDADO | bdgValidado |

@HU-FIJ-216 @auditoria @motivo_rechazo
Escenario: Auditoría y visualización del sustento técnico para ítems rechazados
  Dado que el modal despliega partidas pertenecientes a una solicitud con atención parcial o rechazada
  Cuando el usuario identifica una partida con badge "RECHAZADO" en la columna "VALIDADO"
  Entonces el campo "lblDescripcion" exhibe de forma visible el motivo técnico de rechazo ingresado por el validador
  Permitiendo a la contrata e Integratel conocer el sustento formal de la denegación.

@HU-FIJ-216 @alternative @cierre_limpio
Escenario: Cierre limpio del modal sin alteraciones de estado
  Dado que el usuario ha culminado de auditar las partidas dentro del modal
  Cuando hace clic en el botón "btnCerrarModal" o presiona la tecla ESC
  Entonces el sistema cierra la ventana emergente
  Y retorna el foco a la grilla principal preservando la posición y filtros seleccionados.

@HU-FIJ-216 @negative @error_carga
Escenario: Manejo de error al consultar partidas de la solicitud
  Dado que ocurre una interrupción de conectividad al solicitar el detalle de materiales al backend
  Cuando el sistema procesa la respuesta
  Entonces emite la notificación Toast de error "MSG-FIJ-626": "Error al cargar el detalle de materiales de la solicitud."
  Y mantiene la estabilidad de la bandeja principal.
```\n