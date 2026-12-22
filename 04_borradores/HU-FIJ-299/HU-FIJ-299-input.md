---
id: "HU-FIJ-299"
title: "Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red"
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
status: "Validado_Funcional"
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
* **Título de la Historia:** Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Consulta Cotización de Red (`BANDEJA CONSULTA COTIZACION DE RED`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar desde la columna `ACCIONES` de la grilla de consulta: (1) la **descarga en un archivo comprimido `.zip`** de las evidencias/archivos de cotización subidos por la EECC en los estados a partir de `COTIZADO` (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`) con validación controlada de disponibilidad en S3, y (2) el modal de solo lectura **`Historial de acciones`** disponible en todos los estados (incluido `PDT. COTIZAR`) con sus 4 columnas exactas (`FECHA`, `USUARIO`, `ACCION` / `ACCIÓN`, `COMENTARIO`) ordenadas del movimiento más reciente al más antiguo y cierre `X` (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar íntegramente los archivos de sustento cargados por la EECC mediante descarga directa en `.zip` y consultar la línea de tiempo completa de derivaciones, actualizaciones, envíos, devoluciones, aprobaciones y rechazos de cada ItemPlan (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP):** `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (acotado estrictamente a los ItemPlan de su propia empresa).
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_cotizacion_red:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_cotizacion_red:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (validado en servidor al entregar tanto la evidencia documental como el historial de acciones de un ItemPlan para impedir acceso cruzado entre EECC).
* **Comportamiento en Frontend (Angular 18+):** `btnVerEvidencia` se renderiza únicamente cuando `SITUACIÓN != "PDT. COTIZAR"`; `btnVerHistorial` se renderiza en todas las filas. El modal `mdlHistorialAcciones` es estrictamente de solo lectura y dispone del control de cierre `btnCerrarHistorial` (`X`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia-zip` (empaqueta y transmite en `application/zip` los archivos subidos por la EECC desde el repositorio documental seguro S3 verificando disponibilidad previa) y `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` (retorna bitácora ordenada descendentemente por `FECHA`). Protegidos con `@PreAuthorize`, retornan HTTP `401` (`MSG-GLO-001`), HTTP `403` (`MSG-GLO-002`) y HTTP `404` controlado (`MSG-FIJ-078`) cuando no existen archivos disponibles en el repositorio.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Para auditar una cotización de red de Planta Fija, los gestores de Integratel y las Empresas Colaboradoras requieren descargar las evidencias cargadas por la EECC (disponibles desde el estado `COTIZADO`) y consultar el detalle cronológico de todos los movimientos (`ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `ENVIO DE COTIZACION`, `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`, `RECHAZO DE COTIZACION`). En producción y en el modelo objetivo **TO-BE**, la acción de evidencia descarga los archivos subidos por la contrata/EECC empaquetados en un **archivo comprimido `.zip`**. *(Aclaración sobre pruebas en ambiente `dev`: el HTTP `404` observado durante la validación en desarrollo se produjo únicamente porque el entorno `dev` no almacena/replica los archivos físicos de producción; en TO-BE, además de entregar el paquete `.zip` desde S3, se maneja controladamente cualquier ausencia excepcional de archivo mediante `MSG-FIJ-078`).* (✅ Entregado)
* **Paso previo en la operación:** El operador visualiza los expedientes consultados en la grilla de 15 columnas de `BANDEJA CONSULTA COTIZACION DE RED` (`HU-FIJ-039`). (✅ Entregado)
* **Paso posterior en la operación:** Tras descargar el archivo `.zip` de evidencias o auditar la bitácora en `mdlHistorialAcciones`, el usuario cierra el modal y retorna a la grilla sin alterar filtros, paginación ni estado de la obra. (✅ Entregado)
* **Premisas de Estado:**
  * **`btnVerEvidencia`:** Visible únicamente en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION`; **ausente en `PDT. COTIZAR`**. Descarga en `.zip` los archivos subidos por la EECC.
  * **`btnVerHistorial`:** Visible en **todos los estados**, incluido `PDT. COTIZAR` (donde ya existen los eventos iniciales como `ACTUALIZACION DE MONTO` y `ENVIO A EECC` — `"Se cambio la cotizacion a EECC."`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La carga inicial, los 7 filtros superiores, la cascada `PROYECTO` → `SUBPROYECTO`, la corrección de `USUARIO COTIZACION` y la exportación de la grilla principal (cubiertos en `HU-FIJ-039`).
  * La carga o reemplazo de evidencias (pertenece a *Registro Cotización Red*). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `Historial de acciones` | [Historial de acciones.png](assets/Historial%20de%20acciones.png) | Corrobora el título exacto `Historial de acciones`, el control de cierre `X`, las 4 columnas exactas (`FECHA`, `USUARIO`, `ACCION`, `COMENTARIO`), el orden cronológico descendente (`19/08/2026 10:54:05` arriba hasta `04/08/2026 22:06:44` abajo), los valores literales reales (`APROBACION DE COTIZACION` / `Aprobado`, `ENVIO DE COTIZACION` / `Se envio la cotizacion para revision.`, `ENVIO A EECC` / `Se cambio la cotizacion a EECC.`, `ACTUALIZACION DE MONTO` / `Actualizacion de monto MO/MAT y duracion.`) y el pie de grilla de fondo `Showing 16 to 30 of 9,545 entries`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerHistorial` | Botón de Fila (Col. `ACCIONES`) | Sí | Primera acción de fila: consulta de historial/log (`onClick`). | Disponible en todos los estados (incluido `PDT. COTIZAR`). Abre `mdlHistorialAcciones` invocando la bitácora del ItemPlan. | ✅ Entregado |
| `btnVerEvidencia` | Botón de Fila (Col. `ACCIONES`) | Condicional | Segunda acción de fila: descarga de evidencias `.zip` (`onClick`). | Visible solo en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION` (oculto en `PDT. COTIZAR`). Empaqueta y descarga en **`.zip`** los archivos subidos por la EECC desde S3; ante ausencia excepcional de archivos emite `MSG-FIJ-078` sin mostrar página `404` sin manejo. | ✅ Entregado |
| `mdlHistorialAcciones` | Ventana Modal Solo Lectura | Sí | Título literal **`Historial de acciones`**. | Bloquea backdrop mientras se consulta la bitácora; al cerrarse preserva filtros y paginación de `HU-FIJ-039`. | ✅ Entregado |
| `btnCerrarHistorial` | Botón de Cierre | Sí | Control de cierre **`X`** (`onClick`). | Cierra `mdlHistorialAcciones` retornando a la grilla sin mutaciones. | ✅ Entregado |
| `tblHistorialAcciones` | Grilla Interna (4 Col.) | Sí | Despliega la bitácora cronológica ordenada del movimiento más reciente al más antiguo. | Renderiza exactamente **4 columnas** en orden: `FECHA`, `USUARIO`, `ACCION` *(To-Be: `ACCIÓN`)*, `COMENTARIO`. | ✅ Entregado |
| `lblHistFecha` | Celda Fecha/Hora | Sí | Columna `FECHA`: marca temporal exacta (`dd/mm/aaaa hh:mm:ss`, ej. `19/08/2026 10:54:05`). | Ordenamiento descendente por defecto (evento más reciente en la primera fila). | ✅ Entregado |
| `lblHistUsuario` | Celda Solo Lectura | Sí | Columna `USUARIO`: nombre completo del actor (ej. `JEANCARLO RODRIGUEZ OTINIANO`, `GREGORIO RODRIGUEZ ZORRILLA`). | Solo lectura; evidencia quién derivó, actualizó, envió, devolvió, aprobó o rechazó. | ✅ Entregado |
| `lblHistAccion` | Celda Solo Lectura | Sí | Columna As-Is `ACCION` (To-Be: `ACCIÓN`): catálogo de movimientos (`ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `ENVIO DE COTIZACION`, `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`, `RECHAZO DE COTIZACION`). | Valor inmutable de auditoría. | ✅ Entregado |
| `lblHistComentario` | Celda Texto Descriptivo | No | Columna `COMENTARIO`: detalle o sustento del movimiento (ej. `"Aprobado"`, `"Se envio la cotizacion para revision."`, `"Se cambio la cotizacion a EECC."`, `"Actualizacion de monto MO/MAT y duracion."`, motivo de devolución/rechazo). | Permite lectura multilínea completa sin truncamiento. | ✅ Entregado |
| `spnCargaAccion` | Spinner de Carga | No | Indicador mientras se recupera el historial o se valida la evidencia en S3. | Evita clics duplicados durante el vuelo HTTP. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa error al recuperar historial o evidencia no disponible. | Despliega `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-076` o `MSG-FIJ-078`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Dual de Consulta | Exige scope autorizado (`fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte`) tanto para apertura documental como para consulta de bitácora. | Seguridad / Bloqueante |
| `RN-GLO-002` | Bitácora Cronológica Inmutable Descendente | `mdlHistorialAcciones` despliega todos los movimientos históricos del ItemPlan en modo solo lectura, ordenados estrictamente del más reciente al más antiguo (`FECHA DESC`). | Auditoría |
| `RN-FIJ-015` | Descarga de Evidencias en `.zip` por Estado y Control de Disponibilidad | `btnVerEvidencia` se oculta en `PDT. COTIZAR` y se habilita desde `COTIZADO` en adelante. En producción y TO-BE empaqueta y descarga en un archivo **`.zip`** los archivos subidos por la EECC desde S3; si excepcionalmente no existieran archivos disponibles, notifica `MSG-FIJ-078` sin exponer página `404` sin manejo. | Integridad / Documental |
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

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de columnas y eventos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnVerEvidencia` (Descarga en `.zip` de Evidencias de Cotización):**
  * *Función Operativa:* Permite descargar en un archivo comprimido **`.zip`** todos los archivos de cotización/sustento subidos por la EECC a partir del estado `COTIZADO`.
  * *Evento / Acción Disparadora:* `onClick` invoca al backend para empaquetar y descargar el archivo `.zip` desde el repositorio documental S3.
  * *Validación y Reglas Asociadas:* Oculto en `PDT. COTIZAR`; verifica `custom:eecc_id` para usuarios EECC (`RN-FIJ-018`) y valida disponibilidad antes de iniciar la descarga (`RN-FIJ-015`).
  * *Feedback Visual al Usuario:* Spinner `spnCargaAccion` mientras se genera el `.zip` y descarga directa en el navegador, o `tstNotificacionAlerta` con `MSG-FIJ-078` sin abandonar la grilla si no existen archivos disponibles.
* **`mdlHistorialAcciones` y `tblHistorialAcciones` (Modal `"Historial de acciones"` de 4 Columnas):**
  * *Función Operativa:* Exhibe la secuencia cronológica inversa (más reciente arriba) de los eventos del ciclo de cotización (`FECHA`, `USUARIO`, `ACCION` / `ACCIÓN`, `COMENTARIO`).
  * *Evento / Acción Disparadora:* `onClick` en `btnVerHistorial` (disponible en todos los estados) abre el modal; `onClick` en `btnCerrarHistorial` (`X`) lo cierra.
  * *Validación y Reglas Asociadas:* Solo lectura; muestra `MSG-FIJ-076` ante fallo de comunicación manteniendo la grilla principal operativa.
  * *Feedback Visual al Usuario:* Spinner `spnCargaAccion` mientras carga el listado y tabla limpia de 4 columnas con texto multilínea en `COMENTARIO`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) titulado `Historial de acciones` con botón de cierre `X` y tabla responsiva de 4 columnas sin controles de escritura; la descarga de evidencias en `.zip` se gestiona mediante validación previa vía servicio HTTP y streaming binario (`application/zip`).
* **Manejo de Estado Reactivo:** Angular Signals para estado de carga de historial y generación de descarga `.zip`, sin reinicializar el estado de filtros de `HU-FIJ-039`.
* **Flujo de Interacción:** Desde la grilla principal, el operador acciona `btnVerHistorial` (en cualquier estado) para auditar los eventos más recientes en la parte superior y cierra con `X`, o acciona `btnVerEvidencia` (en estados desde `COTIZADO`) para descargar el archivo `.zip` con las evidencias subidas por la EECC.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-299 @smoke @happy_path
Escenario: Apertura exitosa del modal Historial de acciones ordenado descendentemente y descarga en ZIP de evidencias en COTIZADO
  Dado que un usuario EECC o Gestor TDP visualiza un ItemPlan en estado "COTIZADO" en "BANDEJA CONSULTA COTIZACION DE RED"
  Cuando pulsa "btnVerHistorial" en la columna "ACCIONES"
  Entonces se despliega "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X" y las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
  Y muestra el movimiento más reciente en la primera fila superior
  Cuando pulsa "btnVerEvidencia" sobre el mismo registro cuyas evidencias existen en el repositorio documental
  Entonces el sistema empaqueta y descarga un archivo comprimido ".zip" con los archivos de evidencia subidos por la EECC.

@HU-FIJ-299 @negative @validation
Escenario: Manejo controlado cuando una cotización no posee archivos de evidencia disponibles en el repositorio documental
  Dado que un registro en estado "COTIZADO" tiene referencia documental pero los archivos no existen físicamente en el servidor S3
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
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-299` en estado `Draft`.
