---
id: "HU-FIJ-299"
title: "Apertura de Evidencia Adjunta por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-039"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
legacy_reference:
  route: "/bandejaCotizacionRed"
  permission_db_id: 432
  endpoint: "controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php::getLogCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-299`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACIONRED`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-299` (✅ Entregado)
* **Título de la Historia:** Apertura de Evidencia Adjunta por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Consulta Cotización de Red (`BANDEJA CONSULTA COTIZACION DE RED`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir desde la columna `ACCIONES` de la grilla de consulta: (1) el archivo de evidencia de cotización cargado por la EECC en los estados a partir de `COTIZADO` (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`) con verificación documental controlada que remedie el error `404` observado en pruebas, y (2) el modal de solo lectura **`Historial de acciones`** disponible en todos los estados (incluido `PDT. COTIZAR`) con sus 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) ordenadas del movimiento más reciente al más antiguo (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar los sustentos documentales cargados por la EECC y la línea de tiempo completa de derivaciones, actualizaciones, envíos, devoluciones, aprobaciones y rechazos de cada ItemPlan sin errores `404` no controlados (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP):** `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (acotado estrictamente a los ItemPlan de su propia empresa).
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_cotizacion_red:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_cotizacion_red:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (validado en servidor al entregar tanto la evidencia documental como el historial de acciones de un ItemPlan para impedir acceso cruzado entre EECC).
* **Comportamiento en Frontend (Angular 18+):** `btnVerEvidencia` se renderiza únicamente cuando `SITUACIÓN != "PDT. COTIZAR"`; `btnVerHistorial` se renderiza en todas las filas. El modal `mdlHistorialAcciones` es estrictamente de solo lectura y dispone del control de cierre `btnCerrarHistorial` (`X`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia` (resuelve objeto en repositorio documental seguro S3 / URL prefirmada verificando existencia previa) y `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` (retorna bitácora ordenada descendentemente por `FECHA`). Protegidos con `@PreAuthorize`, retornan HTTP `401` (`MSG-GLO-001`), HTTP `403` (`MSG-GLO-002`) y HTTP `404` controlado (`MSG-FIJ-078`) cuando el binario no existe en el repositorio.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Para auditar una cotización de red de Planta Fija, los gestores de Integratel y las Empresas Colaboradoras requieren consultar tanto el sustento adjunto (detalle de partidas o evidencia imagen/PDF cargado por la EECC desde estado `COTIZADO`) como el detalle cronológico de todos los movimientos (`ENVIO DE COTIZACION`, `ACTUALIZACION DE MONTO`, `DEVOLUCION DE COTIZACION`, `APROBACIÓN DE COTIZACIÓN`, `RECHAZO DE COTIZACION`). En ambiente de pruebas (dev) sobre registros en estado `COTIZADO`, la apertura directa del archivo devolvió `404 PAGINA NO ENCONTRADA!`; el modelo TO-BE remedia esta incidencia verificando la disponibilidad del archivo en el repositorio documental en la nube (S3) y emitiendo una alerta funcional controlada (`MSG-FIJ-078`) si el archivo no se encuentra disponible. (✅ Entregado)
* **Paso previo en la operación:** El operador visualiza los expedientes consultados en la grilla de 15 columnas de `BANDEJA CONSULTA COTIZACION DE RED` (`HU-FIJ-039`). (✅ Entregado)
* **Paso posterior en la operación:** Tras revisar el archivo de evidencia o auditar la bitácora en `mdlHistorialAcciones`, el usuario cierra el modal o pestaña documental y retorna a la grilla sin alterar filtros, paginación ni estado de la obra. (✅ Entregado)
* **Premisas de Estado:**
  * **`btnVerEvidencia`:** Visible únicamente en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION`; **ausente en `PDT. COTIZAR`**.
  * **`btnVerHistorial`:** Visible en **todos los estados**, incluido `PDT. COTIZAR` (donde ya existe el registro inicial `ENVIO DE COTIZACION` — `"Se cambio de cotizacion a EECC"`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La carga inicial, los 7 filtros superiores, la cascada `PROYECTO` → `SUBPROYECTO`, la corrección de `USUARIO COTIZACION` y la exportación de la grilla principal (cubiertos en `HU-FIJ-039`).
  * La carga o reemplazo de evidencias (pertenece a *Registro Cotización Red*). (✅ Entregado)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerEvidencia` | Botón de Fila (Col. `ACCIONES`) | Condicional | Botón de archivo/documento de evidencia (`onClick`). | Visible solo en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION` (oculto en `PDT. COTIZAR`). Consulta disponibilidad en repositorio documental S3; abre el archivo o emite `MSG-FIJ-078` sin mostrar página `404` sin manejo. | ✅ Entregado |
| `btnVerHistorial` | Botón de Fila (Col. `ACCIONES`) | Sí | Botón de documento/log (`onClick`). | Disponible en todos los estados (incluido `PDT. COTIZAR`). Abre `mdlHistorialAcciones` invocando la bitácora del ItemPlan. | ✅ Entregado |
| `mdlHistorialAcciones` | Ventana Modal Solo Lectura | Sí | Título literal **`Historial de acciones`**. | Bloquea backdrop mientras se consulta la bitácora; al cerrarse preserva filtros y paginación de `HU-FIJ-039`. | ✅ Entregado |
| `btnCerrarHistorial` | Botón de Cierre | Sí | Control de cierre **`X`** (`onClick`). | Cierra `mdlHistorialAcciones` retornando a la grilla sin mutaciones. | ✅ Entregado |
| `tblHistorialAcciones` | Grilla Interna (4 Col.) | Sí | Despliega la bitácora cronológica ordenada del movimiento más reciente al más antiguo. | Renderiza exactamente **4 columnas** en orden: `FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`. | ✅ Entregado |
| `lblHistFecha` | Celda Fecha/Hora | Sí | Columna `FECHA`: marca temporal exacta (`dd/mm/aaaa hh:mm:ss`). | Ordenamiento descendente por defecto (evento más reciente en la primera fila). | ✅ Entregado |
| `lblHistUsuario` | Celda Solo Lectura | Sí | Columna `USUARIO`: nombre completo del actor (Gestor TDP o usuario de la EECC). | Solo lectura; evidencia quién derivó, actualizó, envió, devolvió, aprobó o rechazó. | ✅ Entregado |
| `lblHistAccion` | Celda Solo Lectura | Sí | Columna `ACCIÓN`: tipo de movimiento (`ENVIO DE COTIZACION`, `ACTUALIZACION DE MONTO`, `DEVOLUCION DE COTIZACION`, `APROBACIÓN DE COTIZACIÓN`, `RECHAZO DE COTIZACION`). | Valor inmutable de auditoría. | ✅ Entregado |
| `lblHistComentario` | Celda Texto Descriptivo | No | Columna `COMENTARIO`: detalle o sustento del movimiento (ej. `"Se cambio de cotizacion a EECC"`, `"Se envio la cotizacion para revision"`, `"Actualización de monto MO/MAT y duración"`, motivo de devolución/rechazo). | Permite lectura multilínea completa sin truncamiento. | ✅ Entregado |
| `spnCargaAccion` | Spinner de Carga | No | Indicador mientras se recupera el historial o se valida la evidencia en S3. | Evita clics duplicados durante el vuelo HTTP. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa error al recuperar historial o evidencia no disponible. | Despliega `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-076` o `MSG-FIJ-078`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Dual de Consulta | Exige scope autorizado (`fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte`) tanto para apertura documental como para consulta de bitácora. | Seguridad / Bloqueante |
| `RN-GLO-002` | Bitácora Cronológica Inmutable Descendente | `mdlHistorialAcciones` despliega todos los movimientos históricos del ItemPlan en modo solo lectura, ordenados estrictamente del más reciente al más antiguo (`FECHA DESC`). | Auditoría |
| `RN-FIJ-015` | Visibilidad Condicional y Remediación `404` de Evidencia | `btnVerEvidencia` se oculta en `PDT. COTIZAR` y se habilita desde `COTIZADO` en adelante. En TO-BE el backend verifica la existencia física del binario en S3 antes de responder, entregando URL prefirmada o notificando `MSG-FIJ-078` sin exponer página `404` sin manejo. | Integridad / Remediación TO-BE |
| `RN-FIJ-016` | Visibilidad de Motivos de Rollback y Rechazo | Todo evento `DEVOLUCION DE COTIZACION` (rollback) o `RECHAZO DE COTIZACION` exhibe en `COMENTARIO` el sustento registrado por el Gestor TDP. | Auditoría / Negocio |
| `RN-FIJ-017` | Carácter Estrictamente de Solo Lectura | Ni la evidencia ni el historial admiten edición, carga ni eliminación desde este módulo. | Seguridad |
| `RN-FIJ-018` | Aislamiento ABAC entre Contratas | El backend valida `custom:eecc_id` del token contra el ItemPlan solicitado; una EECC no puede abrir evidencias ni historiales de expedientes asignados a otra contrata. | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
* **Mensajes de Error Operativo y Remediación Documental:**
  * `MSG-FIJ-076`: `"No se pudo obtener el historial."`
  * `MSG-FIJ-078`: `"El archivo de evidencia de cotización no se encuentra disponible en el servidor."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnVerEvidencia` (Apertura Controlada de Evidencia de Cotización):**
  * *Función Operativa:* Permite revisar el archivo de cotización/sustento (PDF, imagen o detalle de partidas) cargado por la EECC a partir del estado `COTIZADO`.
  * *Evento / Acción Disparadora:* `onClick` consulta al backend la existencia y URL prefirmada del binario en repositorio S3.
  * *Validación y Reglas Asociadas:* Oculto en `PDT. COTIZAR`; verifica `custom:eecc_id` para usuarios EECC (`RN-FIJ-018`) y remedia el `404` detectado en dev verificando existencia antes de abrir (`RN-FIJ-015`).
  * *Feedback Visual al Usuario:* Abre el archivo en nueva pestaña/visor seguro o muestra `tstNotificacionAlerta` con `MSG-FIJ-078` sin abandonar la grilla.
* **`mdlHistorialAcciones` y `tblHistorialAcciones` (Modal `"Historial de acciones"` de 4 Columnas):**
  * *Función Operativa:* Exhibe la secuencia cronológica inversa (más reciente arriba) de los eventos del ciclo de cotización (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`).
  * *Evento / Acción Disparadora:* `onClick` en `btnVerHistorial` (disponible en todos los estados) abre el modal; `onClick` en `btnCerrarHistorial` (`X`) lo cierra.
  * *Validación y Reglas Asociadas:* Solo lectura; muestra `MSG-FIJ-076` ante fallo de comunicación manteniendo la grilla principal operativa.
  * *Feedback Visual al Usuario:* Spinner `spnCargaAccion` mientras carga el listado y tabla limpia de 4 columnas con texto multilínea en `COMENTARIO`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) titulado `Historial de acciones` con botón de cierre `X` y tabla responsiva de 4 columnas sin controles de escritura; la apertura de evidencia se gestiona mediante validación previa vía servicio HTTP antes de disparar `window.open` o descarga directa.
* **Manejo de Estado Reactivo:** Angular Signals para estado de carga de historial y validación de binario, sin reinicializar el estado de filtros de `HU-FIJ-039`.
* **Flujo de Interacción:** Desde la grilla principal, el operador acciona `btnVerHistorial` (en cualquier estado) para auditar los eventos más recientes en la parte superior y cierra con `X`, o acciona `btnVerEvidencia` (en estados desde `COTIZADO`) para abrir el documento adjunto con control preventivo de disponibilidad.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-299 @smoke @happy_path
Escenario: Apertura exitosa del modal Historial de acciones ordenado descendentemente y apertura de evidencia en COTIZADO
  Dado que un usuario EECC o Gestor TDP visualiza un ItemPlan en estado "COTIZADO" en "BANDEJA CONSULTA COTIZACION DE RED"
  Cuando pulsa "btnVerHistorial" en la columna "ACCIONES"
  Entonces se despliega "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X" y las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
  Y muestra el movimiento más reciente en la primera fila superior
  Cuando pulsa "btnVerEvidencia" sobre el mismo registro cuyo archivo existe en el repositorio documental
  Entonces el sistema valida el archivo y abre la evidencia de cotización exitosamente.

@HU-FIJ-299 @negative @validation
Escenario: Remediación de incidencia 404 cuando el archivo de evidencia no existe en el repositorio documental
  Dado que un registro en estado "COTIZADO" tiene referencia documental pero el archivo no existe físicamente en el servidor S3
  Cuando el usuario acciona "btnVerEvidencia"
  Entonces el sistema intercepta la ausencia sin redirigir a una página 404 sin manejo
  Y muestra la notificación controlada "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

@HU-FIJ-299 @negative @business_rule
Escenario: Ausencia de botón de evidencia en PDT. COTIZAR y bloqueo de acceso cruzado entre EECC
  Dado que existe un ItemPlan en estado "PDT. COTIZAR" en la grilla
  Entonces la columna "ACCIONES" muestra únicamente "btnVerHistorial" y oculta "btnVerEvidencia"
  Y si un usuario EECC intenta consultar el historial o evidencia de un ItemPlan perteneciente a otra contrata
  Entonces el backend rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-299 @alternative @cancel
Escenario: Cierre del modal Historial de acciones preservando la grilla principal
  Dado que el usuario tiene abierto "mdlHistorialAcciones" sobre una búsqueda previamente filtrada
  Cuando acciona el botón de cierre "X" ("btnCerrarHistorial")
  Entonces el modal se cierra sin ejecutar cambios en servidor
  Y la grilla principal conserva exactamente los mismos filtros y página activa.
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-299` en estado `Draft`.
