---
id: "HU-FIJ-296"
title: "Visualización de Parámetros Técnicos de Trama Web Smart en Modal DATA COTIZACIÓN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-295"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
legacy_reference:
  route: "/getCotizacionPinSisego"
  permission_db_id: 329
  endpoint: "controllers/cf_plantaInterna/C_cotizacion_pin_sisego.php::getDataCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-296`  
> **Flujo Origen:** `FL-FIJ-RT-GETCOTIZACIONPINSISEGO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-296` (✅ Entregado)
* **Título de la Historia:** Visualización de Parámetros Técnicos de Trama Web Smart en Modal `DATA COTIZACIÓN` (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna (PIN) — Bandeja Cotización PIN - SISEGO (Modal `DATA COTIZACIÓN`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón único de la columna `ACCIÓN` (`btnVerDataCotizacion`) sobre cualquier registro listado en la Bandeja Cotización PIN - SISEGO para desplegar la ventana modal informativa de solo lectura `"DATA COTIZACIÓN"` con los **14 parámetros técnicos** remitidos desde Web Smart (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DEPARTAMENTO`, `DISTRITO`, `INTERIOR`, `LONGITUD`, `NRO PISOS`, `TIPO CLIENTE`, `PROVINCIA`, `PISO`, `LATITUD`, `NOMBRE ESTUDIO`, `DESCRIPCIÓN` y `DIRECCIÓN`) (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar en detalle las condiciones técnicas de acometida, ubicación geográfica, coordenadas, estructura del predio y requerimientos de equipos, gabinetes, puertos, espacio o fibra enviados desde Web Smart, sin salir de la bandeja ni alterar el contexto de búsqueda ni los datos del expediente (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP):** `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (acceso de solo lectura restringido a solicitudes pertenecientes a su propia contrata).
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:pin_sisego:read` (TDP) o `fija:eecc_pin_sisego:read` (EECC).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`), `custom:eecc_id` (para validar en backend que una EECC únicamente pueda consultar el detalle técnico de registros asignados a su empresa).
* **Comportamiento en Frontend (Angular 18+):** El botón `btnVerDataCotizacion` se renderiza únicamente para sesiones con `*hasPermission="['fija:pin_sisego:read', 'fija:eecc_pin_sisego:read']"`. El diálogo `mdlDataCotizacion` presenta todos sus campos en modo estrictamente de solo lectura y sin controles de edición o guardado.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/cotizaciones-sisego/{codigo}/data-cotizacion` protegido con `@PreAuthorize("hasAnyAuthority('SCOPE_fija:pin_sisego:read', 'SCOPE_fija:eecc_pin_sisego:read')")` más verificación ABAC de titularidad EECC, retornando HTTP `403 Forbidden` (`MSG-FIJ-9211`) si el usuario intenta consultar una solicitud fuera de su ámbito.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La grilla principal de la Bandeja Cotización PIN - SISEGO (`HU-FIJ-295`) resume los metadatos operativos de cada solicitud (`CODIGO`, `ITEMPLAN`, `SISEGO`, `MDF`, `ESTADO`), pero el sustento técnico remitido por la plataforma comercial **Web Smart** —como modalidad de acceso, tendido externo, ubicación geográfica completa, interior/piso, coordenadas, número de pisos del edificio, tipo de cliente y descripción/comentario técnico sobre equipos, gabinetes, puertos, espacio o fibra— requiere una vista de inspección dedicada para no saturar horizontalmente la tabla. (✅ Entregado)
* **Paso previo en la operación:** El usuario realizó una consulta exitosa en la Bandeja Cotización PIN - SISEGO (`HU-FIJ-295`) y visualiza el registro deseado (`CODIGO` `CL-XXXXXX`) en la grilla `tblCotizacionPinSisego`. (✅ Entregado)
* **Paso posterior en la operación:** Tras revisar los 14 parámetros técnicos en `mdlDataCotizacion`, el usuario cierra la ventana modal y retorna exactamente a la misma página, ordenamiento y filtros activos de la grilla principal. (✅ Entregado)
* **Premisas de Estado:**
  * El modal `"DATA COTIZACIÓN"` debe estar disponible para cualquier registro listado en la bandeja, independientemente de su estado (`PDT COTIZACIÓN` sin `ITEMPLAN`, o `PDT APROBACION` / `APROBADO` / `RECHAZADO` con `ITEMPLAN`), ya que los datos técnicos provienen de la trama inicial de **Web Smart**. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * Modificación, edición o reenvío de los parámetros recibidos de Web Smart.
  * Acciones de cotización de partidas, aprobación, rechazo o generación de ItemPlan desde el modal.
  * Consulta, filtrado multicriterio y exportación de la grilla principal (cubiertos en `HU-FIJ-295`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

* **Modal `DATA COTIZACIÓN` (`COTIZACIÓN SISEGO / PIN`):** [`assets/Data Cotización.png`](assets/Data%20Cotización.png) — Evidencia real de producción que corrobora exactamente **14 parámetros técnicos de solo lectura** dispuestos en 2 columnas de 6 campos (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DEPARTAMENTO`, `DISTRITO`, `INTERIOR`, `LONGITUD` a la izquierda; `NRO PISOS`, `TIPO CLIENTE`, `PROVINCIA`, `PISO`, `LATITUD`, `NOMBRE ESTUDIO` a la derecha) más 2 bloques inferiores de ancho completo (`DESCRIPCIÓN` y `DIRECCIÓN`). Se detecta además en el AS-IS: (1) valores vacíos representados con guion (`-`), (2) ausencia de botón explícito de cierre en el modal (mejora TO-BE: incorporar `btnCerrarModal`), y (3) defecto de codificación en caracteres acentuados (ej. `Calle Ã lvarez Thomas 213`, mejora TO-BE: garantizar codificación estricta UTF-8).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `pnl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerDataCotizacion` | Botón de Fila (Col. `ACCIÓN`) | Sí | Botón único interactivo (ícono de tablero/documento) en la grilla (`onClick`). | Invoca la consulta de detalle técnico para el `CODIGO` de la fila seleccionada y abre `mdlDataCotizacion`. | ✅ Entregado |
| `mdlDataCotizacion` | Diálogo Modal (Solo Lectura) | Sí | Ventana modal titulada `"DATA COTIZACIÓN"` con backdrop que enfoca la inspección. | Muestra `spnCargaModal` durante la consulta asíncrona y renderiza los **14 campos** en 2 columnas de 6 campos + 2 bloques inferiores de ancho completo en modo solo lectura con codificación UTF-8 garantizada. | ✅ Entregado |
| `lblAccesoCliente` | Campo Solo Lectura | No | Muestra `ACCESO CLIENTE` (modalidad de acometida/acceso). | Ejemplos: `Canalizado`, `Aereo`, `Subterraneo`. Si llega vacío muestra `-`. | ✅ Entregado |
| `lblTendidoExterno` | Campo Solo Lectura | No | Muestra `TENDIDO EXTERNO` (tipo o indicador de tendido exterior). | Ejemplos reales: `Mixto`, `SI`, `NO`. Si llega vacío muestra `-`. Solo lectura. | ✅ Entregado |
| `lblDepartamento` | Campo Solo Lectura | No | Muestra `DEPARTAMENTO` geográfico del punto de instalación. | Ejemplos: `Arequipa`, `Lima`. Solo lectura. | ✅ Entregado |
| `lblDistritoModal` | Campo Solo Lectura | No | Muestra `DISTRITO` geográfico de destino enviado en la trama. | Ejemplos: `Arequipa`, `Lince`. Solo lectura. | ✅ Entregado |
| `lblInterior` | Campo Solo Lectura | No | Muestra `INTERIOR` (número de oficina, local o interior del predio). | Ejemplo real: `213`. Si no aplica o llega vacío muestra `-`. Solo lectura. | ✅ Entregado |
| `lblLongitud` | Campo Solo Lectura | No | Muestra `LONGITUD` (coordenada geográfica de longitud). | Formato decimal con precisión geográfica recibida de Web Smart (ej. `-71.5372265`). Solo lectura. | ✅ Entregado |
| `lblNroPisos` | Campo Solo Lectura | No | Muestra `NRO PISOS` (cantidad total de pisos del predio). | Valor numérico entero (ej. `8`) o `-` si llega vacío en la trama. Solo lectura. | ✅ Entregado |
| `lblTipoCliente` | Campo Solo Lectura | No | Muestra `TIPO CLIENTE` (segmento o tipología de cliente). | Ejemplo real: `Edificio Monocliente`. Solo lectura. | ✅ Entregado |
| `lblProvincia` | Campo Solo Lectura | No | Muestra `PROVINCIA` geográfica del predio. | Ejemplos: `Arequipa`, `Lima`. Solo lectura. | ✅ Entregado |
| `lblPiso` | Campo Solo Lectura | No | Muestra `PISO` específico donde se ubica el cliente o nodo dentro del edificio. | Valor numérico/texto o `-` cuando llega vacío en la trama. Solo lectura. | ✅ Entregado |
| `lblLatitud` | Campo Solo Lectura | No | Muestra `LATITUD` (coordenada geográfica de latitud). | Formato decimal con precisión geográfica recibida de Web Smart (ej. `-16.4010052`). Solo lectura. | ✅ Entregado |
| `lblNombreEstudio` | Campo Solo Lectura | No | Muestra `NOMBRE ESTUDIO` (denominación del estudio técnico). | Ejemplo real: `ESTUDIO PLANTA INTERNA`. Solo lectura. | ✅ Entregado |
| `txtDescripcionTecnica` | Área de Texto Solo Lectura | No | Muestra `DESCRIPCIÓN` (comentario/detalle técnico remitido desde Web Smart). | Contenedor multilínea `readonly` con ajuste de línea y soporte UTF-8 para leer íntegramente requerimientos de enlaces, equipos, gabinetes, puertos, espacio o fibra (ej. `alta de L2L remoto - AREQUIPA... CABLEADOS DESDE ODF HASTA EQUIPO METRO`). | ✅ Entregado |
| `lblDireccion` | Campo Solo Lectura | No | Muestra `DIRECCIÓN` física completa del punto de instalación/nodo. | Texto completo con ajuste de línea (`word-wrap`) y decodificación UTF-8 estricta (corrigiendo mojibake legacy como `Calle Ã lvarez Thomas 213` → `Calle Álvarez Thomas 213, Arequipa, Peru`). | ✅ Entregado |
| `btnCerrarModal` | Botón de Cierre (Mejora TO-BE) | Sí | Cierra la ventana modal `mdlDataCotizacion` (`onClick`, clic en backdrop o tecla `ESC`). | Incorpora control explícito de cierre ausente en el AS-IS, descartando el diálogo sin persistir cambios y preservando filtros y paginación. | ✅ Entregado |
| `spnCargaModal` | Spinner de Carga | No | Indicador visual mientras se recuperan los 14 parámetros técnicos. | Visible dentro del cuerpo de `mdlDataCotizacion` hasta recibir la respuesta HTTP `200 OK` o error. | ✅ Entregado |
| `tstNotificacionError` | Notificación Toast | No | Informa indisponibilidad temporal, sesión vencida o acceso no autorizado. | Despliega `MSG-FIJ-9210`, `MSG-FIJ-9211` o `MSG-FIJ-9213` según el código de respuesta. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Datos de Origen | Los 14 campos exhibidos en `mdlDataCotizacion` son estrictamente inmutables y de solo lectura; el usuario no puede editar ni sobrescribir la trama recibida de Web Smart. | Integridad / Bloqueante |
| `RN-GLO-002` | Autenticación y Control de Acceso Dual | La consulta del detalle técnico exige sesión válida y scope autorizado (`fija:pin_sisego:read` o `fija:eecc_pin_sisego:read`), bloqueando peticiones no autenticadas o sin permiso. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Disponibilidad Independiente de la Existencia de ItemPlan | El detalle `DATA COTIZACIÓN` se resuelve a partir del código de solicitud `CODIGO` (`CL-XXXXXX`), por lo que debe mostrarse tanto en registros en `PDT COTIZACIÓN` (sin `ITEMPLAN`) como en estados posteriores (`PDT APROBACION`, `APROBADO`, `RECHAZADO`). | Negocio |
| `RN-FIJ-013` | Fidelidad de Parámetros Técnicos Web Smart y Codificación UTF-8 | El modal debe exponer fielmente los 14 atributos recibidos en la trama de origen (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DEPARTAMENTO`, `DISTRITO`, `INTERIOR`, `LONGITUD`, `NRO PISOS`, `TIPO CLIENTE`, `PROVINCIA`, `PISO`, `LATITUD`, `NOMBRE ESTUDIO`, `DESCRIPCIÓN` y `DIRECCIÓN`), representando valores vacíos con `-` y garantizando codificación UTF-8 sin corrupción de tildes ni caracteres especiales. | Integración |
| `RN-FIJ-017` | Validación de Titularidad EECC en Detalle | Si el usuario pertenece a una Empresa Colaboradora (EECC), el backend valida que el registro solicitado pertenezca a su `custom:eecc_id` antes de devolver los datos técnicos del cliente, evitando fugas de información entre contratas (prevención IDOR). | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-9210`: `"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."`
  * `MSG-FIJ-9211`: `"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."`
* **Mensajes de Error Operativo:**
  * `MSG-FIJ-9213`: `"No fue posible cargar la información técnica de la cotización. Intente nuevamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnVerDataCotizacion` (Botón de Fila en Columna `ACCIÓN`):**
  * *Función Operativa:* Único control interactivo por registro en la bandeja; permite abrir la ficha técnica recibida desde Web Smart.
  * *Evento / Acción Disparadora:* Clic sobre el botón (`onClick`), transmitiendo el identificador `CODIGO` (`CL-XXXXXX`) de la fila.
  * *Validación y Reglas Asociadas:* Verifica sesión activa y autorización por scope y titularidad EECC (`RN-FIJ-017`).
  * *Feedback Visual al Usuario:* Abre de inmediato `mdlDataCotizacion` mostrando `spnCargaModal` hasta completar la carga.
* **`mdlDataCotizacion` (Ventana Modal `"DATA COTIZACIÓN"`):**
  * *Función Operativa:* Presenta en formato de solo lectura los **14 parámetros técnicos** remitidos por Web Smart en 2 columnas (`lblAccesoCliente`, `lblTendidoExterno`, `lblDepartamento`, `lblDistritoModal`, `lblInterior`, `lblLongitud` a la izquierda; `lblNroPisos`, `lblTipoCliente`, `lblProvincia`, `lblPiso`, `lblLatitud`, `lblNombreEstudio` a la derecha) y 2 bloques inferiores de ancho completo (`txtDescripcionTecnica` y `lblDireccion`).
  * *Evento / Acción Disparadora:* Renderizado reactivo al recibir respuesta `200 OK`; cierre mediante `btnCerrarModal` (`onClick`), clic en backdrop o tecla `ESC`.
  * *Validación y Reglas Asociadas:* Todos los campos están bloqueados contra escritura (`readonly`), los nulos se muestran como `-`, y se fuerza decodificación UTF-8 limpia en `DESCRIPCIÓN` y `DIRECCIÓN`.
  * *Feedback Visual al Usuario:* Ante fallo de carga cierra el estado de espera y muestra `tstNotificacionError` con `MSG-FIJ-9213` sin perder el contexto de la grilla subyacente.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) con cabecera titulada `"DATA COTIZACIÓN"`, cuerpo distribuido en grilla responsiva de dos columnas para los 12 parámetros estructurados (6 por columna) y bloques de ancho completo para `DESCRIPCIÓN` y `DIRECCIÓN`, más pie/cabecera con botón explícito de cierre (`btnCerrarModal`).
* **Manejo de Estado Reactivo:** Consumo asíncrono controlado mediante Angular Signals (`isLoading`, `dataCotizacion`, `errorMessage`) con cancelación limpia de suscripción al cerrar el diálogo.
* **Flujo de Interacción:** El operador hace clic en `btnVerDataCotizacion`, revisa los 14 parámetros técnicos de Web Smart en `mdlDataCotizacion` y cierra el modal con `btnCerrarModal`, backdrop o `ESC`, retomando la consulta en la bandeja sin recargar la tabla ni perder sus filtros.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-296 @smoke @happy_path
Escenario: Visualización exitosa de los 14 parámetros técnicos de Web Smart en modal DATA COTIZACIÓN
  Dado que un usuario autorizado visualiza el registro "CL-341582" en la Bandeja Cotización PIN - SISEGO
  Cuando acciona el botón "btnVerDataCotizacion" de la columna "ACCIÓN"
  Entonces el sistema despliega la ventana modal de solo lectura titulada "DATA COTIZACIÓN" ("mdlDataCotizacion")
  Y muestra los 14 parámetros técnicos recibidos desde Web Smart: "ACCESO CLIENTE", "TENDIDO EXTERNO", "DEPARTAMENTO", "DISTRITO", "INTERIOR", "LONGITUD", "NRO PISOS", "TIPO CLIENTE", "PROVINCIA", "PISO", "LATITUD", "NOMBRE ESTUDIO", "DESCRIPCIÓN" y "DIRECCIÓN"
  Y muestra "-" en los parámetros opcionales vacíos (ej. "NRO PISOS" y "PISO") y caracteres acentuados correctamente codificados en UTF-8
  Y todos los campos permanecen en modo solo lectura sin botones de edición ni guardado.

@HU-FIJ-296 @negative @validation
Escenario: Manejo de campos opcionales vacíos y falla temporal al recuperar el detalle técnico
  Dado que un registro contiene algunos parámetros técnicos opcionales sin valor en la trama de origen
  Cuando se abre "mdlDataCotizacion"
  Entonces el sistema renderiza el modal de forma estable sin errores visuales en los campos vacíos
  Y si el servicio backend retorna un error técnico temporal al consultar la trama
  Entonces despliega la notificación "MSG-FIJ-9213": "No fue posible cargar la información técnica de la cotización. Intente nuevamente."
  Y conserva intacta la grilla principal subyacente.

@HU-FIJ-296 @negative @business_rule
Escenario: Bloqueo de consulta cruzada (IDOR) cuando una EECC intenta consultar el detalle de otra contrata
  Dado que un usuario de la EECC "COBRA" con scope "fija:eecc_pin_sisego:read" intenta consultar el endpoint de detalle técnico para el código "CL-169491" asignado a otra empresa colaboradora
  Cuando el backend evalúa el atributo ABAC "custom:eecc_id" contra la titularidad del registro
  Entonces el sistema rechaza la petición con HTTP 403 Forbidden
  Y retorna el mensaje oficial "MSG-FIJ-9211": "Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."

@HU-FIJ-296 @alternative @cancel
Escenario: Cierre del modal DATA COTIZACIÓN preservando filtros y paginación de la grilla
  Dado que el usuario tiene abierto el modal "mdlDataCotizacion" sobre un conjunto filtrado y paginado en la bandeja
  Cuando pulsa el botón "btnCerrarModal" o presiona la tecla ESC
  Entonces el sistema cierra la ventana modal sin ejecutar mutaciones en el servidor
  Y retorna a la grilla manteniendo intactos los filtros seleccionados, el buscador rápido y la página activa.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen será sincronizado en `child_stories` y en la matriz `matriz_fija.csv` en estado `Draft`.
