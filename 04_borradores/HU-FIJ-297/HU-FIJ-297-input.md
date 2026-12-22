---
id: "HU-FIJ-297"
title: "Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
legacy_reference:
  route: "/getBandejaValidCotizacion"
  permission_db_id: 187
  endpoint: "controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php::getDetalleCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-297`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-297` (✅ Entregado)
* **Título de la Historia:** Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Validación Cotización Sisegos (`CONFIRMAR COTIZACIÓN`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Inspeccionar desde la columna `ACCIÓN` de `CONFIRMAR COTIZACIÓN` el modal de solo lectura `"DETALLE COTIZACIÓN"` estructurado en sus 3 secciones exactas (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO` y `DATOS FORMULARIO COTIZACIÓN`, totalizando 29 campos) con botón `"Cerrar"`, así como descargar en un único archivo comprimido `.zip` todos los documentos adjuntos cargados por la EECC (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`) (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar íntegramente los parámetros técnicos, metrados, declaraciones de permisos y sustentos documentales remitidos por la EECC antes de confirmar la cotización hacia Web Smart o devolverla con observaciones (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Exclusión Mandatoria (`SOD-FIJ-001`):** Acceso denegado a perfiles EECC.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_sisego:validate` (o `fija:admin:soporte` para soporte TI).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Los controles `btnVerDetalle` y `btnDescargarZip` se habilitan exclusivamente bajo `*hasPermission="'fija:cotizacion_sisego:validate'"`. El modal `mdlDetalleCotizacion` renderiza sus 29 atributos estrictamente en modo solo lectura sin ningún control de edición.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/detalle` y `GET /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/adjuntos-zip` protegidos con `@PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') and authentication.token.claims['custom:tipo_actor'] == 'TDP'")`. Retorna HTTP `401` (`MSG-FIJ-791`) ante sesión expirada, HTTP `403` (`MSG-FIJ-792`) ante acceso no autorizado y HTTP `404` controlado (`MSG-FIJ-855`) si no existen archivos disponibles para empaquetar.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Antes de enviar una cotización individual a la plataforma externa **Web Smart** (`sisego web`), el Gestor TDP debe contrastar los datos técnicos del Sisego (operador, acceso, duración, clasificación, EBC), la posible intervención de otro operador y la totalidad de los metrados/permisos declarados por la EECC en el formulario de cotización, revisando además los 3 documentos de sustento (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`). (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP visualiza los expedientes en estado `PDT CONFIRMACIÓN` dentro de la grilla de 12 columnas de `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037`). (✅ Entregado)
* **Paso posterior en la operación:** Tras auditar el detalle técnico y los documentos descargados en `.zip`, el Gestor TDP cierra el modal sin alterar la grilla y procede a emitir su dictamen (Confirmar hacia Web Smart o Rechazar con observación como rollback a `PDT COTIZACIÓN`) en `HU-FIJ-298`. (✅ Entregado)
* **Premisas de Estado:**
  * El expediente existe en `CONFIRMAR COTIZACIÓN` con su código `CL` válido.
  * Todos los 29 campos del modal `DETALLE COTIZACIÓN` son de estricta solo lectura (`RN-GLO-001`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La carga inicial, filtros superiores y exportación de la grilla principal (cubierta en `HU-FIJ-037`).
  * La confirmación hacia Web Smart o rechazo con rollback a `PDT COTIZACIÓN` (cubierta en `HU-FIJ-298`).
  * La edición o reemplazo de campos técnicos o archivos adjuntos desde esta bandeja. (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `DETALLE COTIZACIÓN` | [Detalle cotización.png](assets/Detalle%20cotizaci%C3%B3n.png) | Corrobora la estructura exacta en 3 paneles seccionales (`CENTRAL OTRO OPERADOR` con 2 campos, `DATOS SISEGO` con 10 campos y `DATOS FORMULARIO COTIZACIÓN` con 17 campos — 29 atributos de solo lectura), los literales reales (`TIPO DISEÑO`, `NODO RESPALDO`, `NOMBRE ESTACIÓN / CÓDIGO UNICO`, `METRO TENDIDO AÉREO`, `REQUIERE SEIA`, `REQUIERE APROB. MML MTC`, `REQUIERE APROB. INC.`, `COMENTARIO`), la tolerancia a atributos vacíos (`NODO OTRO OPERADOR`, `OPERADOR`, `COMENTARIO`) y el disparador `btnVerDetalle` en la columna `ACCIÓN`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `mdl`, `pnl`, `spn`, `tst`).

### 3.1 Controles Disparadores y Modal `"DETALLE COTIZACIÓN"` (3 Secciones / 29 Campos Exactos)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerDetalle` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de consulta de detalle en fila de la grilla (`onClick`). | Invoca consulta del expediente por `CÓDIGO` y abre `mdlDetalleCotizacion`. | ✅ Entregado |
| `btnDescargarZip` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de descarga documental en fila de la grilla (`onClick`). | Solicita empaquetado `.zip` de `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` mostrando `spnDescargaZip`; dispara descarga directa o notifica `MSG-FIJ-855`. | ✅ Entregado |
| `mdlDetalleCotizacion` | Ventana Modal Solo Lectura | Sí | Título literal **`DETALLE COTIZACIÓN`**. Organizado en 3 paneles seccionales con desplazamiento vertical. | Bloquea backdrop mientras se consulta; al cerrar conserva intactos filtros y página activa de `HU-FIJ-037`. | ✅ Entregado |
| `pnlCentralOtroOperador` | Panel Seccional (Sección 1) | Sí | Encabezado **`CENTRAL OTRO OPERADOR`** (2 campos solo lectura en 2 columnas). | Contiene: `lblNodoOtroOperadorFlag` (`NODO OTRO OPERADOR?`, ej. `NO`) y `lblNodoOtroOperador` (`NODO OTRO OPERADOR`, vacío cuando no aplica). | ✅ Entregado |
| `pnlDatosSisego` | Panel Seccional (Sección 2) | Sí | Encabezado **`DATOS SISEGO`** (10 campos solo lectura en grilla de 3 columnas). | Contiene: `lblOperador` (`OPERADOR`, opcional/vacío), `lblTipoDiseno` (`TIPO DISEÑO`, ej. `CREACIÓN NAP`), `lblTipoEnlace` (`TIPO ENLACE`, ej. `TDP - CLIENTE`), `lblAccesoCliente` (`ACCESO CLIENTE`, ej. `AEREO`), `lblTendidoExterno` (`TENDIDO EXTERNO`, ej. `MIXTO`), `lblDuracion` (`DURACIÓN`, ej. `75`), `lblNombreEstudio` (`NOMBRE ESTUDIO`, ej. `ESTUDIO FO PRINCIPAL`), `lblTipoCliente` (`TIPO CLIENTE`, ej. `EDIFICIO MONOCLIENTE`), `lblClasificacion` (`CLASIFICACIÓN`, ej. `ESTUDIO ESPECIAL GRIS`) y `lblNombreEbc` (`NOMBRE EBC`, ej. `VALLECITO_AREQUIPA`). | ✅ Entregado |
| `pnlDatosFormularioCotizacion` | Panel Seccional (Sección 3) | Sí | Encabezado **`DATOS FORMULARIO COTIZACIÓN`** (17 campos solo lectura en grilla de 2 columnas). | Contiene: `lblNodoPrincipal` (`NODO PRINCIPAL`, ej. `ARAR-AREQUIPA PRX`), `lblNodoRespaldo` (`NODO RESPALDO`, ej. `ARAR-AREQUIPA PRX`), `lblFacilidadesRed` (`FACILIDADES DE RED`, ej. `AR00259`), `lblCantCto` (`CANT. CTO`, ej. `1`), `lblNombreEstacionCodigoUnico` (`NOMBRE ESTACIÓN / CÓDIGO UNICO`, ej. `VALLECITO - AR00259`; en To-Be normalizar tilde a `CÓDIGO ÚNICO`), `lblTipoEstacion` (`TIPO ESTACIÓN`, ej. `EBC`), `lblMetroTendidoAereo` (`METRO TENDIDO AÉREO`, ej. `700`), `lblMetroTendidoSubterraneo` (`METRO TENDIDO SUBTERRANEO`, ej. `500`), `lblMetroCanalizacion` (`METRO CANALIZACIÓN`, ej. `0`), `lblCantCamarasNuevas` (`CANT. CÁMARAS NUEVAS`, ej. `0`), `lblCantPostesNuevos` (`CANT. POSTES NUEVOS`, ej. `3`), `lblCantPostesApoyo` (`CANT. POSTES APOYO`, ej. `0`), `lblCantAperturaCamara` (`CANT. APERTURA CÁMARA`, ej. `5`), `lblRequiereSeia` (`REQUIERE SEIA`, ej. `SI`), `lblRequiereAprobMmlMtc` (`REQUIERE APROB. MML MTC`, ej. `SI`), `lblRequiereAprobInc` (`REQUIERE APROB. INC.`, ej. `NO`) y `lblComentario` (`COMENTARIO`; en As-Is aparece con punto adicional `COMENTARIO.:`, normalizar a `COMENTARIO` en To-Be). | ✅ Entregado |
| `btnCerrarDetalle` | Botón de Cierre | Sí | Rotulado **`"Cerrar"`** (`onClick`). | Cierra `mdlDetalleCotizacion` y retorna a la grilla sin emitir peticiones de escritura ni alterar filtros. | ✅ Entregado |
| `spnDescargaZip` | Spinner de Carga | No | Indicador de empaquetado/descarga del `.zip` o carga de detalle. | Previene clics duplicados mientras se genera el archivo comprimido. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa falta de adjuntos disponibles o errores de acceso. | Despliega `MSG-FIJ-791`, `MSG-FIJ-792` o `MSG-FIJ-855`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC e Inmutabilidad de `DETALLE COTIZACIÓN` | El modal `mdlDetalleCotizacion` exige autenticación TDP (`fija:cotizacion_sisego:validate`) y renderiza sus 29 campos estrictamente en modo solo lectura; cualquier dato vacío se exhibe sin errores de interfaz. | Seguridad / Integridad |
| `RN-GLO-002` | Exclusión SoD de Contratistas (`SOD-FIJ-001`) | Ningún perfil EECC puede invocar la lectura del detalle ni la descarga `.zip` en la bandeja de validación. | Seguridad / SoD |
| `RN-FIJ-015` | Empaquetado Documental Íntegro en `.zip` | La descarga documental desde `btnDescargarZip` debe incluir de forma íntegra los 3 adjuntos cargados por la EECC (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`) en un único paquete `.zip`, notificando de forma controlada si el archivo no existe en el repositorio (`MSG-FIJ-855`). | Integridad / Negocio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-791`: `"Su sesión ha caducado. Ingrese nuevamente para continuar."`
  * `MSG-FIJ-792`: `"Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos."`
* **Mensaje de Error Documental:**
  * `MSG-FIJ-855`: `"No se encontraron archivos adjuntos disponibles para descargar en esta cotización."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de campos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlDetalleCotizacion` (`pnlCentralOtroOperador`, `pnlDatosSisego`, `pnlDatosFormularioCotizacion`, `btnCerrarDetalle`):**
  * *Función Operativa:* Despliega en una única ventana modal de solo lectura las 3 secciones estructuradas con los 29 parámetros técnicos y de formulario necesarios para auditar la cotización.
  * *Evento / Acción Disparadora:* `onClick` en `btnVerDetalle` abre el modal y consulta los datos por código `CL`; `onClick` en `btnCerrarDetalle` (o tecla `Escape`) lo cierra limpiamente.
  * *Validación y Reglas Asociadas:* Ningún campo admite edición; tolera atributos opcionales vacíos (ej. `NODO OTRO OPERADOR`, `OPERADOR`, `NOMBRE EBC` o `COMENTARIO`) mostrándolos vacíos o con guion informativo. En To-Be normalizar las etiquetas menores de As-Is (`NOMBRE ESTACIÓN / CÓDIGO UNICO` -> `NOMBRE ESTACIÓN / CÓDIGO ÚNICO` y `COMENTARIO.:` -> `COMENTARIO`).
  * *Feedback Visual al Usuario:* Encabezados claros por sección (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO`, `DATOS FORMULARIO COTIZACIÓN`), scroll interno vertical en pantallas compactas y retorno limpio a la grilla.
* **`btnDescargarZip` (Descarga de Documentos Adjuntos `.zip`):**
  * *Función Operativa:* Descarga en formato `.zip` los archivos `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` almacenados en el repositorio documental para la cotización seleccionada.
  * *Evento / Acción Disparadora:* `onClick` dispara la descarga binaria (`application/zip`) identificada con el código `CL` del Sisego.
  * *Validación y Reglas Asociadas:* Verifica existencia de los adjuntos en almacenamiento antes de emitir el flujo binario (`RN-FIJ-015`).
  * *Feedback Visual al Usuario:* Spinner `spnDescargaZip` mientras se prepara el paquete; ante ausencia de adjuntos despliega `tstNotificacionAlerta` con `MSG-FIJ-855`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) con 3 tarjetas/secciones apiladas verticalmente (`CENTRAL OTRO OPERADOR` en 2 columnas, `DATOS SISEGO` en 3 columnas y `DATOS FORMULARIO COTIZACIÓN` en 2 columnas) con desplazamiento vertical interno y botón de cierre `"Cerrar"` al pie.
* **Manejo de Estado Reactivo:** Señales Angular Signals para controlar carga del detalle (`spnDescargaZip`) y renderizado seguro de campos nulos sin recargar el estado de la tabla padre (`HU-FIJ-037`).
* **Flujo de Interacción:** El Gestor TDP pulsa `btnVerDetalle` para revisar los 29 campos en `mdlDetalleCotizacion`, pulsa `"Cerrar"`, y pulsa `btnDescargarZip` para descargar localmente el paquete `.zip` y auditar los 3 sustentos técnicos antes de pasar al dictamen (`HU-FIJ-298`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-297 @smoke @happy_path
Escenario: Visualización de los 29 campos en DETALLE COTIZACIÓN y descarga exitosa del paquete ZIP
  Dado que el Gestor TDP con scope "fija:cotizacion_sisego:validate" visualiza la cotización "CL-441180" en "CONFIRMAR COTIZACIÓN"
  Cuando pulsa "btnVerDetalle" en la columna "ACCIÓN"
  Entonces se abre "mdlDetalleCotizacion" en modo solo lectura con las 3 secciones exactas: "CENTRAL OTRO OPERADOR" (2 campos), "DATOS SISEGO" (10 campos) y "DATOS FORMULARIO COTIZACIÓN" (17 campos)
  Cuando pulsa "btnDescargarZip" en la columna "ACCIÓN"
  Entonces el sistema descarga un archivo comprimido ".zip" que contiene "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)".

@HU-FIJ-297 @negative @validation
Escenario: Notificación controlada cuando la cotización no posee archivos adjuntos disponibles para descarga ZIP
  Dado que el Gestor TDP selecciona una cotización cuyos archivos no están disponibles en el repositorio documental
  Cuando pulsa "btnDescargarZip"
  Entonces el sistema mantiene la grilla activa sin errores no controlados
  Y despliega el mensaje informativo "MSG-FIJ-855": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."

@HU-FIJ-297 @negative @business_rule
Escenario: Bloqueo de descarga documental y consulta de detalle para perfil EECC (SOD-FIJ-001)
  Dado que un usuario EECC intenta invocar directamente el endpoint de detalle o descarga ZIP de la bandeja de validación
  Cuando el servidor evalúa el token OAuth2 y el claim "custom:tipo_actor"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-792".

@HU-FIJ-297 @alternative @cancel
Escenario: Cierre del modal DETALLE COTIZACIÓN preservando filtros y paginación de la grilla
  Dado que el Gestor TDP tiene abierto "mdlDetalleCotizacion" sobre una grilla previamente filtrada
  Cuando pulsa el botón "Cerrar" ("btnCerrarDetalle")
  Entonces el modal se cierra sin ejecutar cambios en servidor
  Y la grilla mantiene exactamente los mismos filtros activos y la página actual.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `mdl`, `pnl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-297` en estado `Draft`.
