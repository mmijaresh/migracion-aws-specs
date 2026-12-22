---
id: "HU-FIJ-310"
title: "Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
legacy_reference:
  route: "/getConsultaCotizacionInd"
  permission_db_id: 185
  endpoint: "controllers/cf_cotizacion/C_consulta_cotizacion_individual.php::getLogCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-310`  
> **Flujo Origen:** `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-310` (✅ Entregado)
* **Título de la Historia:** Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Consultar Cotización Sisegos (`CONSULTA SISEGO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (8 perfiles SSOT del módulo) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir desde la acción de historial/log de la columna `ACCIÓN` en `CONSULTA SISEGO` el modal de solo lectura titulado **`LOG COTIZACIÓN`** con sus **7 columnas exactas** (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EDITO`, `FECHA ANTERIOR` y `COMENTARIO`), control de cierre `X` en cabecera y botón inferior **`"Cerrar"`**, auditando todos los hitos cronológicos desde la solicitud recibida de `SISEGO WEB` hasta el envío/confirmación del gestor y la recepción de respuesta con generación de `ITEMPLAN` (✅ Entregado)
* **Valor / Beneficio (Para):** Disponer de trazabilidad cronológica completa de tiempos entre hitos (`FECHA` vs. `FECHA ANTERIOR`), actores internos/EECC y comentarios de cada transición del expediente Sisego (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Los 8 perfiles TDP y el perfil EECC `TERRITORIO_INGENIERIA_CONTRATAS` del módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_sisego:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_sisego:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (validado en servidor para usuarios EECC).
* **Comportamiento en Frontend (Angular 18+):** `mdlLogCotizacion` despliega la tabla `tblLogCotizacion` de 7 columnas estrictamente en modo solo lectura con cierre `btnCerrarLogX` (`X`) y botón `btnCerrarLog` (`"Cerrar"`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/log` protegido con `@PreAuthorize` y validación ABAC `custom:eecc_id`. Retorna HTTP `401` (`MSG-FIJ-851`) y HTTP `403` (`MSG-FIJ-852`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cada cotización de Sisego atraviesa múltiples interacciones entre la plataforma externa `SISEGO WEB`, la Empresa Colaboradora y el Gestor de Integratel (solicitud inicial, envío de cotización, edición/reasignación reflejada en `USUARIO EDITO`, confirmación/rechazo y respuesta final con `ITEMPLAN`). El modal `LOG COTIZACIÓN` consolida esa línea de tiempo en orden cronológico ascendente con marcas temporales consecutivas (`FECHA` y `FECHA ANTERIOR`) para auditoría de SLA y trazabilidad. (✅ Entregado)
* **Paso previo en la operación:** El operador localizó el registro `CL` en la grilla de 25 columnas de `CONSULTA SISEGO` (`HU-FIJ-044`). (✅ Entregado)
* **Paso posterior en la operación:** Al pulsar `"Cerrar"` o `X`, retorna a la grilla sin alterar los filtros activos ni la página visualizada. (✅ Entregado)
* **Premisas de Estado:** Disponible para cualquier registro consultado en `CONSULTA SISEGO`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta principal (`HU-FIJ-044`), el modal `DETALLE COTIZACIÓN` (`HU-FIJ-309`) y la descarga `.zip` / simulador `OPTIMAL ROUTE` (`HU-FIJ-311`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `LOG COTIZACIÓN` (7 Columnas) | [Log cotización.png](assets/Log%20cotizaci%C3%B3n.png) | Corrobora título `LOG COTIZACIÓN`, control de cierre `X` en cabecera y botón inferior `"Cerrar"`, las 7 columnas exactas (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, **`USUARIO EDITO`**, `FECHA ANTERIOR`, `COMENTARIO`), orden cronológico ascendente (`2026-11-19` -> `2026-11-23`), estados literales con tilde (`SISEGO SOLICITA COTIZACIÓN`, `SE ENVIO COTIZACIÓN`), registro final `SISEGO WEB` con `ESTADO` vacío y la visibilidad de los 4 botones de `ACCIÓN` en registros `APROBADOS` en la grilla de fondo. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerLogCotizacion` | Botón de Fila (Col. `ACCIÓN`) | Sí | Botón de historial/log (`onClick`). | Consulta la línea de tiempo por `CÓDIGO` y abre `mdlLogCotizacion`. | ✅ Entregado |
| `mdlLogCotizacion` | Ventana Modal Solo Lectura | Sí | Título literal **`LOG COTIZACIÓN`**. | Solo lectura; al cerrarse conserva intactos filtros y paginación de `HU-FIJ-044`. | ✅ Entregado |
| `tblLogCotizacion` | Grilla Interna (7 Col.) | Sí | Despliega la trazabilidad cronológica completa del expediente en orden ascendente. | Exactamente **7 columnas** en orden: `CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, **`USUARIO EDITO`**, `FECHA ANTERIOR`, `COMENTARIO`. | ✅ Entregado |
| `lblLogCodigo` | Celda Solo Lectura | Sí | Columna `CÓDIGO`: ej. `CL-387494`, `CL-484223`. | Identificador inmutable de la cotización. | ✅ Entregado |
| `lblLogEstado` | Celda Solo Lectura | No | Columna `ESTADO`: ej. `SISEGO SOLICITA COTIZACIÓN`, `SE ENVIO COTIZACIÓN`. | Hito registrado; tolera valor vacío (ej. movimiento final de respuesta `SISEGO WEB`). | ✅ Entregado |
| `lblLogUsuario` | Celda Solo Lectura | Sí | Columna `USUARIO`: ej. `SISEGO WEB` o nombre del actor (ej. `CHRISTIAN DEIMIS GUTIERREZ`). | Actor ejecutor del hito. | ✅ Entregado |
| `lblLogFecha` | Celda Fecha/Hora | Sí | Columna `FECHA`: marca temporal exacta del evento (`2026-11-19 16:53:56`). | Formato `YYYY-MM-DD HH:MM:SS`, orden cronológico ascendente. | ✅ Entregado |
| `lblLogUsuarioEdito` | Celda Solo Lectura | No | Columna literal **`USUARIO EDITO`**: usuario que editó o reasignó el registro en eventos históricos. | Permanece vacío en hitos estándar sin edición directa. | ✅ Entregado |
| `lblLogFechaAnterior` | Celda Fecha/Hora | No | Columna `FECHA ANTERIOR`: marca temporal del hito inmediatamente anterior. | Permite auditar tiempos transcurridos; tolera valor vacío. | ✅ Entregado |
| `lblLogComentario` | Celda Texto Descriptivo | No | Columna `COMENTARIO`: observaciones, notas de envío o sustento de rechazo. | Lectura multilínea en solo lectura; tolera valor vacío. | ✅ Entregado |
| `btnCerrarLogX` / `btnCerrarLog` | Botones de Cierre | Sí | Control **`X`** en cabecera y botón inferior rotulado **`"Cerrar"`** (`onClick`). | Cierran `mdlLogCotizacion` sin mutaciones. | ✅ Entregado |
| `spnCargaLog` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y aviso ante error (`MSG-FIJ-856`). | Preserva la grilla principal. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC e Inmutabilidad de Bitácora | Exige scope de consulta autorizado; los registros del log son estrictamente inmutables y de solo lectura. | Seguridad / Auditoría |
| `RN-FIJ-013` | Trazabilidad Completa desde `SISEGO WEB` hasta `ITEMPLAN` | Expone de forma secuencial la recepción desde `SISEGO WEB`, envío EECC, confirmación/rechazo del Gestor TDP y respuesta final de Web Smart. | Auditoría / Integración |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | Impide a un usuario EECC consultar el log de códigos `CL` pertenecientes a otra empresa colaboradora (`MSG-FIJ-852`). | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Error:**
  * `MSG-FIJ-851`: `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."`
  * `MSG-FIJ-852`: `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."`
  * `MSG-FIJ-856`: `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de columnas y eventos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlLogCotizacion` y `tblLogCotizacion` (`btnVerLogCotizacion`, `btnCerrarLogX`, `btnCerrarLog`):**
  * *Función Operativa:* Despliega en un diálogo modal la tabla cronológica de 7 columnas (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EDITO`, `FECHA ANTERIOR`, `COMENTARIO`).
  * *Evento / Acción Disparadora:* `onClick` en `btnVerLogCotizacion` abre el modal y consulta el log; `onClick` en `btnCerrarLogX` (`X`) o `btnCerrarLog` (`"Cerrar"`) lo cierra.
  * *Validación y Reglas Asociadas:* Validación ABAC `custom:eecc_id`; tolera valores vacíos en `ESTADO`, `USUARIO EDITO`, `FECHA ANTERIOR` o `COMENTARIO`.
  * *Feedback Visual al Usuario:* Spinner `spnCargaLog`, tabla responsiva de 7 columnas y botón `"Cerrar"` al pie.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) titulado `LOG COTIZACIÓN` con tabla de 7 columnas con scroll horizontal controlado y botón `"Cerrar"`.
* **Manejo de Estado Reactivo:** Angular Signals para estado de carga y renderizado seguro sin afectar la búsqueda activa en `HU-FIJ-044`.
* **Flujo de Interacción:** El usuario pulsa el botón de log sobre un registro `CL`, revisa la secuencia de estados y actores desde `SISEGO WEB`, y pulsa `"Cerrar"`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-310 @smoke @happy_path
Escenario: Visualización cronológica exitosa de los 7 campos en el modal LOG COTIZACIÓN
  Dado que un Gestor TDP o usuario EECC visualiza el registro "CL-387494" en "CONSULTA SISEGO"
  Cuando pulsa "btnVerLogCotizacion" en la columna "ACCIÓN"
  Entonces se abre "mdlLogCotizacion" titulado "LOG COTIZACIÓN" con las 7 columnas exactas ("CÓDIGO", "ESTADO", "USUARIO", "FECHA", "USUARIO EDITO", "FECHA ANTERIOR", "COMENTARIO")
  Y muestra los hitos en orden cronológico ascendente desde "SISEGO WEB" ("SISEGO SOLICITA COTIZACIÓN") hasta el envío y respuesta final junto con el cierre "X" y el botón "Cerrar".

@HU-FIJ-310 @negative @validation
Escenario: Notificación controlada cuando falla la recuperación del log cronológico
  Dado que ocurre una incidencia de comunicación al consultar el log de "CL-484223"
  Cuando el usuario pulsa "btnVerLogCotizacion"
  Entonces el sistema notifica "MSG-FIJ-856" sin bloquear ni limpiar la grilla principal.

@HU-FIJ-310 @negative @business_rule
Escenario: Bloqueo de consulta de log perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta consultar el log de un código "CL" perteneciente a otra contrata
  Cuando el servidor valida "custom:eecc_id"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

@HU-FIJ-310 @alternative @cancel
Escenario: Cierre del modal LOG COTIZACIÓN preservando los filtros de CONSULTA SISEGO
  Dado que el usuario tiene abierto "mdlLogCotizacion"
  Cuando acciona "btnCerrarLog" ("Cerrar")
  Entonces el modal se cierra sin ejecutar mutaciones y mantiene intactos los filtros y página vigente.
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
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-310` en estado `Draft`.
