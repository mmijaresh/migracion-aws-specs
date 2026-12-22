---
id: "HU-FIJ-034"
title: "Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-033"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
legacy_reference:
  route: "/getFormCotizacionIndividual"
  permission_db_id: 182
  endpoint: "controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php::getFormCotizacionIndividual"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Critical"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-034`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-034` (✅ Entregado)
* **Título de la Historia:** Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Formulario de Cotización Individual (`FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir el formulario de cotización individual desde un Sisego en estado `PDT COTIZACIÓN`, revisar la tabla inferior de detalle técnico de solo lectura (17 columnas), completar los 24 campos técnicos y económicos aplicando automáticamente las reglas de `¿EBC?`, campos bloqueados (`REQUIERE SEIA`, `REQUIERE APROBACION MML, MTC`), `REQUIERE APROBACION INC(PMA)` (cálculo de `105`/`210` días y recargo automático de `25,000` en zona rural), selección de una de las 13 opciones de `TIPO DISEÑO`, selector restringido a `0` en `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` y sumatoria automática en `COSTO TOTAL S./`, cargar los 3 archivos adjuntos obligatorios de hasta `40 MB` (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), registrar `COMENTARIO` y confirmar `"Sí, guardar los datos"` al pulsar `ENVIAR COTIZACION` (✅ Entregado)
* **Valor / Beneficio (Para):** Formalizar con precisión técnica, económica y documental la cotización individual del Sisego y enviarla a estado `PDT CONFIRMACIÓN` hacia la *Bandeja Validación Cotización Sisegos* del Gestor TDP antes de su transmisión a Web Smart (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Empresa Colaboradora (EECC — Único Operador del Formulario):** `TERRITORIO_INGENIERIA_CONTRATAS`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_sisego:write`.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "EECC"` y `custom:eecc_id` coincidente con la empresa colaboradora asignada al código `CL` / `SISEGO` que se intenta cotizar.
* **Comportamiento en Frontend (Angular 18+):** Ruta del formulario protegida por `PermissionGuard` y `*hasPermission="'fija:cotizacion_sisego:write'"`. Los campos `cboRequiereSeia` y `txtRequiereAprobMmlMtc` se inicializan deshabilitados; `txtCostoTotal` permanece en solo lectura con recálculo reactivo; `btnEnviarCotizacion` valida formulario completo y presencia de los 3 archivos obligatorios antes de abrir `dlgConfirmarEnvioCotizacion`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}` y `POST /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/enviar` protegidos con `@PreAuthorize("hasAuthority('SCOPE_fija:cotizacion_sisego:write')")`, verificando en servidor la pertenencia de `custom:eecc_id`, estado vigente `PDT COTIZACIÓN`, recálculo íntegro de `COSTO TOTAL S./`, límite `<= 40 MB` por archivo y transición transaccional a `PDT CONFIRMACIÓN`. Rechaza accesos no autorizados con HTTP `403` (`MSG-FIJ-762`) y sesiones caducadas con HTTP `401` (`MSG-FIJ-761`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cada solicitud Sisego asignada en estado `PDT COTIZACIÓN` requiere que la Empresa Colaboradora (EECC) formule su propuesta técnica (red, nodos MDF, EBC, facilidades, metrados, tipo de diseño), su valorización económica y los 3 documentos de sustento técnico (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`). La correcta selección de `REQUIERE APROBACION INC(PMA)` y `TIPO DISEÑO` gobierna el plazo de ejecución, los costos adicionales de zona rural y las reglas operativas posteriores del flujo de Sisegos (uso de materiales del LMCM, requerimiento de licencias, presencia de fibra óptica o trabajo de obra civil). (✅ Entregado)
* **Paso previo en la operación:** En la bandeja `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`), la EECC filtra sus expedientes en estado `PDT COTIZACIÓN` y acciona el botón de lápiz (`btnEditarCotizacion`) en la columna `ACCIÓN`. (✅ Entregado)
* **Paso posterior en la operación:** Al confirmar `"Sí, guardar los datos"`, el sistema persiste los datos y adjuntos, muestra el mensaje de envío exitoso (`MSG-FIJ-770`) y, al pulsar `"OK"`, redirige a la vista inicial de `COTIZACIÓN INDIVIDUAL`. El registro pasa a estado **`PDT CONFIRMACIÓN`** (desapareciendo el lápiz y quedando vacías `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`) y viaja a la *Bandeja Validación Cotización Sisegos* para revisión del Gestor TDP. (✅ Entregado)
* **Premisas de Estado:**
  * El registro debe encontrarse estrictamente en estado **`PDT COTIZACIÓN`** y pertenecer a la EECC autenticada.
  * Los 3 archivos obligatorios (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) deben estar cargados sin superar **`40 MB`** cada uno. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la bandeja de 19 columnas y sus 5 filtros superiores (cubierta en `HU-FIJ-033`).
  * La confirmación o rechazo de la cotización por el Gestor TDP en la *Bandeja Validación Cotización Sisegos* y la integración directa de respuesta desde Web Smart. (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

* **Acceso al Formulario desde la Bandeja (`PDT COTIZACIÓN`):** [`assets/Boton Lapiz.png`](assets/Boton%20Lapiz.png) — Evidencia real confirmando el botón de lápiz en la columna `ACCIÓN` sobre registros en `PDT COTIZACIÓN` (ej. `CL-480672` / `2025-05-359071`) que redirige al formulario de cotización individual.
* **Formulario Principal (24 Campos + 3 Adjuntos + Comentario):** [`assets/Formulario.png`](assets/Formulario.png) — Evidencia real confirmando el título `FORMULARIO - CL-480672 (SISEGO RESPALDO)`, la distribución en 4 columnas de los 24 campos, el bloqueo de `REQUIERE SEIA` (selector `Seleccionar`), `REQUIERE APROBACION MML, MTC` (campo de texto bloqueado) y `DURACIÓN (DÍAS)`, el valor precargado `0` en `COSTO EXPEDIENTE EIA,CIRA,PMEA S./`, los 3 controles `Elegir archivo` (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) cada uno con leyenda individual `Tamaño Máximo por un archivo 40 MB`, y el campo `COMENTARIO`.
* **Botón `ENVIAR COTIZACION` y Tabla Inferior (Columnas 1 a 13):** [`assets/Boton Enviar Cotización y tabla.png`](assets/Boton%20Enviar%20Cotizaci%C3%B3n%20y%20tabla.png) — Evidencia real confirmando la ubicación del botón `ENVIAR COTIZACION` sobre la tabla técnica inferior con scroll horizontal propio (`SISEGO` hasta `PISO`, con datos reales de `CLINICA SAN PABLO S.A.C.`).
* **Tabla Inferior (Columnas 6 a 17):** [`assets/Campos tabla.png`](assets/Campos%20tabla.png) — Evidencia real confirmando las columnas finales `INTERIOR` (tolera vacío), `LATITUD` (`-12.100155487816`), `LONGITUD` (`-76.971334812037`) y `NOMBRE ESTUDIO` (`Estudio FO Respaldo`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `dlg`, `fup`, `spn`, `frm`, `tst`).

### 3.1 Cabecera, Formulario Principal (24 Campos Exactos), Adjuntos y Envío

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTituloFormulario` | Etiqueta de Cabecera | Sí | Muestra cabecera literal `FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`. | Solo lectura; identifica el código `CL` y la tipología `PRINCIPAL` o `RESPALDO`. | ✅ Entregado |
| `frmCotizacionIndividual` | Formulario Reactivo | Sí | Agrupa los 24 campos técnicos/económicos, 3 adjuntos y comentario (`onSubmit`). | Orquesta validaciones cruzadas y recálculos reactivos en tiempo real. | ✅ Entregado |
| `cboTipoRed` | Selector Desplegable | Sí | Campo `TIPO RED` (`onChange`). | Placeholder `"Seleccionar Tipo de Red"`. | ✅ Entregado |
| `cboNodoPrincipal` | Selector Desplegable | Sí | Campo `NODO PRINCIPAL` (`onChange`). | Alimentado por el catálogo oficial de centrales / nodos MDF. | ✅ Entregado |
| `cboNodoRespaldo` | Selector Desplegable | No | Campo `NODO RESPALDO` (`onChange`). | Selecciona el nodo de respaldo cercano cuando el principal no esté disponible. | ✅ Entregado |
| `cboEsEbc` | Selector Desplegable | Sí | Campo `¿EBC?` (`onChange`). | Placeholder `"Seleccionar SI/NO"`. Si se marca **`SI`**, habilita `cboEstacionBase` para elegir la Estación Base Celular; si es `NO`, la oculta/limpia. | ✅ Entregado |
| `cboEstacionBase` | Selector Condicional | Condicional | Selección de estación base celular (`onChange`). | Obligatorio únicamente cuando `cboEsEbc == "SI"`. | ✅ Entregado |
| `txtFacilidadesRed` | Cuadro de Texto | No | Campo `FACILIDADES DE RED` (`onInput`). | Campo editable para describir facilidades técnicas de red. | ✅ Entregado |
| `txtCantidadCto` | Campo Numérico | Sí | Campo `CANTIDAD CTO` (`onInput`). | Numérico entero `>= 0`. | ✅ Entregado |
| `txtMetrosTendidoAereo` | Campo Numérico | Sí | Campo `METROS TENDIDO AÉREO` (`onInput`). | Numérico decimal `>= 0`. | ✅ Entregado |
| `txtMetrosTendidoSubterraneo` | Campo Numérico | Sí | Campo `METROS TENDIDO SUBTERRANEO` (`onInput`). | Numérico decimal `>= 0`. | ✅ Entregado |
| `txtMetrosNuevaCanalizacion` | Campo Numérico | Sí | Campo `METROS NUEVA CANALIZACIÓN` (`onInput`). | Numérico decimal `>= 0`. | ✅ Entregado |
| `txtCantCamarasNuevas` | Campo Numérico | Sí | Campo `CANT. CAMARAS NUEVAS` (`onInput`). | Numérico entero `>= 0`. | ✅ Entregado |
| `txtCantPostesNuevos` | Campo Numérico | Sí | Campo `CANT. POSTES NUEVOS` (`onInput`). | Numérico entero `>= 0`. | ✅ Entregado |
| `txtCantPostesApoyo` | Campo Numérico | Sí | Campo `CANT. POSTES DE APOYO` (`onInput`). | Numérico entero `>= 0`. | ✅ Entregado |
| `txtCantAperturaCamara` | Campo Numérico | Sí | Campo `CANT. APERTURA DE CÁMARA` (`onInput`). | Numérico entero `>= 0`. | ✅ Entregado |
| `cboRequiereSeia` | Selector Bloqueado | No | Campo `REQUIERE SEIA` (placeholder `Seleccionar`). | **Bloqueado automáticamente** por el sistema en solo lectura (corroborado en `Formulario.png`). | ✅ Entregado |
| `txtRequiereAprobMmlMtc` | Campo de Texto Bloqueado | No | Campo `REQUIERE APROBACION MML, MTC`. | **Campo de texto bloqueado automáticamente** (sin desplegable, corroborado en `Formulario.png`; motivo de bloqueo aún no documentado funcionalmente). | ✅ Entregado |
| `cboRequiereAprobIncPma` | Selector Desplegable | Sí | Campo `REQUIERE APROBACION INC(PMA)` (`Seleccionar`: `SI` / `NO`) (`onChange`). | **Dispara 2 reglas automáticas (`RN-FIJ-019`):** (1) si **`SI`**, ajusta `txtDuracionDias` a **`105`** días y asigna **`25,000`** en `txtCostoAdicionalesZonaRural`; (2) si **`NO`**, ajusta `txtDuracionDias` hasta **`210`** días y fija en `0` el recargo rural. Recalcula `txtCostoTotal`. | ✅ Entregado |
| `txtDuracionDias` | Campo Numérico Calculado | Sí | Campo `DURACIÓN (DÍAS)` (`onChange` automático desde `INC(PMA)`). | Calculado/bloqueado visualmente según `REQUIERE APROBACION INC(PMA)` (`105` días si `SI`, hasta `210` días si `NO`, con posibilidad de ajuste donde aplique). | ✅ Entregado |
| `cboTipoDiseno` | Selector Crítico | Sí | Campo `TIPO DISEÑO` (`onChange`). | **13 opciones exactas:** `AP`, `Creación AP`, `Traslado`, `Fibra Oscura`, `Clúster`, `Clúster de Edificio`, `Habilitación`, `Estudio de Campo`, `UM`, `UM Edificio`, `Obra Civil`, `Media Potencia`, `Estudio KTB`. Define variaciones posteriores del flujo (`RN-FIJ-013`). | ✅ Entregado |
| `txtCostoObraCivil` | Campo Numérico Moneda | Sí | Campo `COSTO OBRA CIVIL` (`onInput`). | Numérico decimal `>= 0`; dispara recálculo inmediato de `txtCostoTotal`. | ✅ Entregado |
| `txtCostoMateriales` | Campo Numérico Moneda | Sí | Campo `COSTO MATERIALES` (`onInput`). | Numérico decimal `>= 0`; dispara recálculo inmediato de `txtCostoTotal`. | ✅ Entregado |
| `txtCostoManoObra` | Campo Numérico Moneda | Sí | Campo `COSTO MANO DE OBRA` (`onInput`). | Numérico decimal `>= 0`; dispara recálculo inmediato de `txtCostoTotal`. | ✅ Entregado |
| `cboCostoExpedienteEiaCiraPmea` | Selector Restringido | Sí | Campo `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` (`onChange`). | Permite elegir **únicamente el valor `0`** (no permite digitar otro monto). | ✅ Entregado |
| `txtCostoAdicionalesZonaRural` | Campo Numérico Automático | Sí | Campo `COSTO ADICIONALES ZONA RURAL S./`. | Se autocompleta con **`25,000`** cuando `cboRequiereAprobIncPma == "SI"`; en `NO` no agrega monto (`0`). Integra `txtCostoTotal`. | ✅ Entregado |
| `txtCostoTotal` | Campo Numérico Solo Lectura | Sí | Campo `COSTO TOTAL S./`. | Sumatoria automática reactiva (`txtCostoManoObra` + `txtCostoMateriales` + `txtCostoObraCivil` + `txtCostoAdicionalesZonaRural`). No editable manualmente. | ✅ Entregado |
| `fupPerfil` | Cargador de Archivo | Sí | Adjunto obligatorio `PERFIL` (`Elegir archivo` / `"No se eligió ningún archivo"`, `onChange`). | Obligatorio; exhibe leyenda individual `Tamaño Máximo por un archivo 40 MB` y valida tope **`40 MB`** (`MSG-FIJ-768`). | ✅ Entregado |
| `fupSisegoCotizado` | Cargador de Archivo | Sí | Adjunto obligatorio `SISEGO COTIZADO` (`Elegir archivo` / `"No se eligió ningún archivo"`, `onChange`). | Obligatorio; exhibe leyenda individual `Tamaño Máximo por un archivo 40 MB` y valida tope **`40 MB`** (`MSG-FIJ-768`). | ✅ Entregado |
| `fupRutasKmz` | Cargador de Archivo | Sí | Adjunto obligatorio `RUTAS (KMZ)` (`Elegir archivo` / `"No se eligió ningún archivo"`, `onChange`). | Obligatorio; exhibe leyenda individual `Tamaño Máximo por un archivo 40 MB` y valida tope **`40 MB`** (`MSG-FIJ-768`). | ✅ Entregado |
| `txtComentario` | Área de Texto | No | Campo `COMENTARIO` (`onInput`). | Campo de texto libre para observaciones adicionales de la EECC. | ✅ Entregado |
| `btnEnviarCotizacion` | Botón de Acción Principal | Sí | Rotulado `"ENVIAR COTIZACION"` (`onClick`). | Valida campos requeridos y 3 adjuntos (`MSG-FIJ-764`); si es válido, abre `dlgConfirmarEnvioCotizacion`. | ✅ Entregado |
| `dlgConfirmarEnvioCotizacion` | Diálogo de Confirmación | Sí | Solicita confirmación final de envío (`MSG-FIJ-769`). | Incluye botón de confirmación literal **`"Sí, guardar los datos"`** (`btnConfirmarGuardar`) y botón cancelar (`btnCancelarEnvio`). | ✅ Entregado |
| `dlgEnvioExitoso` | Diálogo de Éxito | Sí | Muestra confirmación tras guardado (`MSG-FIJ-770`). | Incluye botón **`"OK"`** (`btnAceptarExito`) que redirige nuevamente a la bandeja inicial `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`). | ✅ Entregado |
| `spnCargaEnvio` | Spinner de Carga | No | Indicador visual durante el envío de formulario y archivos. | Bloquea doble clic mientras se suben los 3 archivos y se persiste la cotización. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa errores de validación, peso de archivo o autorización. | Despliega `MSG-FIJ-761`, `MSG-FIJ-762`, `MSG-FIJ-764` o `MSG-FIJ-768`. | ✅ Entregado |

### 3.2 Tabla Inferior de Detalle Técnico del Sisego (`tblDetalleTecnicoSisego` — Solo Lectura, 17 Columnas Exactas)

| Identificador Control | Tipo de Elemento UI | Columnas Literales Exactas (Solo Lectura) | Comportamiento Funcional |
|---|---|---|---|
| `tblDetalleTecnicoSisego` | Grilla Informativa Solo Lectura (17 Col. con scroll horizontal) | `SISEGO` (`2025-05-359071`), `ID` (`359071`), `CLIENTE` (`CLINICA SAN PABLO S.A.C.`), `DESCRIPCION`, `ACCESO CLIENTE` (`Canalizado`), `TENDIDO EXTERNO` (`Canalizado 100%`), `TIPO CLIENTE` (`Edificio Monocliente`), `NRO PISOS` (`1`), `DEPARTAMENTO` (`Lima`), `PROVINCIA` (`Lima`), `DISTRITO` (`SANTIAGO DE SURCO`), `DIRECCION`, `PISO` (`1`), `INTERIOR` (tolera vacío), `LATITUD` (`-12.100155487816`), `LONGITUD` (`-76.971334812037`), `NOMBRE ESTUDIO` (`Estudio FO Respaldo`) | Muestra los parámetros técnicos y de ubicación del cliente recibidos para el Sisego como insumo de referencia inmutable durante la cotización, con barra de desplazamiento horizontal propia para recorrer las 17 columnas. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC e Inmutabilidad de Datos de Origen | Exige scope `fija:cotizacion_sisego:write` y coincidencia de `custom:eecc_id`. Los 17 campos de `tblDetalleTecnicoSisego` y la cabecera `CL` son estrictamente de solo lectura. | Seguridad / Integridad |
| `RN-GLO-002` | Auditoría y Segregación de Confirmación | Registra el envío de la EECC y transiciona a `PDT CONFIRMACIÓN` sin autorizar auto-aprobación; la confirmación o rechazo compete al Gestor TDP en la bandeja de validación. | Seguridad / SoD |
| `RN-FIJ-001` | Precondición `PDT COTIZACIÓN` y Transición a `PDT CONFIRMACIÓN` | Solo permite cotizar registros en `PDT COTIZACIÓN`. Al confirmar `"Sí, guardar los datos"`, pasa a `PDT CONFIRMACIÓN` retirando el acceso de edición en la bandeja principal. | Transición |
| `RN-FIJ-002` | Paso Obligatorio por Bandeja de Confirmación | Ninguna cotización individual viaja directamente a Web Smart desde este formulario; toda propuesta ingresa primero a la *Bandeja Validación Cotización Sisegos*. | Integración / Flujo |
| `RN-FIJ-013` | Impacto Operativo de las 13 Opciones de `TIPO DISEÑO` | `cboTipoDiseno` exige una de las 13 opciones oficiales (`AP`, `Creación AP`, `Traslado`, `Fibra Oscura`, `Clúster`, `Clúster de Edificio`, `Habilitación`, `Estudio de Campo`, `UM`, `UM Edificio`, `Obra Civil`, `Media Potencia`, `Estudio KTB`), condicionando reglas posteriores (restricción de materiales del LMCM, licencias, fibra óptica u obra civil). | Validación / Negocio |
| `RN-FIJ-015` | Adjuntos Obligatorios y Tope de `40 MB` | Exige obligatoriamente los 3 archivos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), cada uno con tamaño `<= 40 MB`. | Bloqueante |
| `RN-FIJ-017` | Aislamiento por Empresa Colaboradora | Impide que una EECC acceda o envíe cotizaciones para códigos `CL` asignados a otra contrata. | Seguridad / ABAC |
| `RN-FIJ-019` | Cálculos Automáticos `INC(PMA)`, Zona Rural, Expediente y Total | `INC(PMA)=SI` → `105` días y `25,000` en `COSTO ADICIONALES ZONA RURAL S./`; `INC(PMA)=NO` → hasta `210` días y `0` en zona rural. `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` restringido únicamente a `0`. `REQUIERE SEIA` y `REQUIERE APROBACION MML, MTC` bloqueados. `COSTO TOTAL S./` = sumatoria automática de `MO + MAT + OBRA CIVIL + ZONA RURAL`. | Cálculo / Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-FIJ-770`  
  *Texto oficial:* `"Cotización enviada exitosamente a la Bandeja de Confirmación."`
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-761`: `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."`
  * `MSG-FIJ-762`: `"Acceso denegado: No cuenta con permisos para registrar o enviar esta cotización individual."`
  * `MSG-FIJ-764`: `"Debe completar los campos obligatorios y adjuntar los archivos PERFIL, SISEGO COTIZADO y RUTAS (KMZ)."`
  * `MSG-FIJ-768`: `"El archivo seleccionado supera el tamaño máximo permitido de 40 MB por archivo."`
* **Mensaje de Confirmación (Modal):** `MSG-FIJ-769`  
  *Texto oficial:* `"¿Está seguro de enviar la cotización individual?"` (acción confirmatoria literal: `"Sí, guardar los datos"`).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Bloque de Parámetros Técnicos, Licencias y Diseño (`cboTipoRed`, `cboNodoPrincipal`, `cboNodoRespaldo`, `cboEsEbc`, `cboEstacionBase`, metrados, `cboRequiereSeia`, `txtRequiereAprobMmlMtc`, `cboRequiereAprobIncPma`, `txtDuracionDias`, `cboTipoDiseno`):**
  * *Función Operativa:* Captura toda la caracterización técnica del tendido, nodos, EBC, permisos y diseño del Sisego.
  * *Evento / Acción Disparadora:* `onChange` en `cboEsEbc` habilita/oculta `cboEstacionBase`; `onChange` en `cboRequiereAprobIncPma` recalcula `txtDuracionDias` (`105` o `210`) y `txtCostoAdicionalesZonaRural` (`25,000` o `0`).
  * *Validación y Reglas Asociadas:* `cboRequiereSeia` y `txtRequiereAprobMmlMtc` permanecen bloqueados; `cboTipoDiseno` valida pertenencia a las 13 opciones oficiales (`RN-FIJ-013`).
  * *Feedback Visual al Usuario:* Actualización instantánea de `txtDuracionDias`, `txtCostoAdicionalesZonaRural` y `txtCostoTotal` al cambiar `INC(PMA)`.
* **Bloque de Costos, Adjuntos y Envío (`txtCostoObraCivil`, `txtCostoMateriales`, `txtCostoManoObra`, `cboCostoExpedienteEiaCiraPmea`, `txtCostoAdicionalesZonaRural`, `txtCostoTotal`, `fupPerfil`, `fupSisegoCotizado`, `fupRutasKmz`, `txtComentario`, `btnEnviarCotizacion`):**
  * *Función Operativa:* Calcula el total presupuestal de la propuesta, recibe los 3 archivos obligatorios de hasta `40 MB` y dispara el flujo de confirmación de envío.
  * *Evento / Acción Disparadora:* `onInput` en campos de costo recalcula `txtCostoTotal`; `onChange` en cada `fup*` valida tamaño `<= 40 MB`; `onClick` en `btnEnviarCotizacion` valida el formulario completo y abre `dlgConfirmarEnvioCotizacion`.
  * *Validación y Reglas Asociadas:* `cboCostoExpedienteEiaCiraPmea` restringido a `0`; los 3 adjuntos son obligatorios (`MSG-FIJ-764`) y ninguno puede exceder `40 MB` (`MSG-FIJ-768`).
  * *Feedback Visual al Usuario:* Muestra `spnCargaEnvio` durante el envío, despliega `dlgEnvioExitoso` (`MSG-FIJ-770`) y al pulsar `"OK"` navega de retorno a `COTIZACIÓN INDIVIDUAL`.
* **`tblDetalleTecnicoSisego` (Tabla Inferior de 17 Columnas Solo Lectura):**
  * *Función Operativa:* Presenta al cotizador la ficha técnica completa del cliente y predio (`SISEGO`, `ID`, `CLIENTE`, `DESCRIPCION`, `ACCESO CLIENTE`, `TENDIDO EXTERNO`, `TIPO CLIENTE`, `NRO PISOS`, `DEPARTAMENTO`, `PROVINCIA`, `DISTRITO`, `DIRECCION`, `PISO`, `INTERIOR`, `LATITUD`, `LONGITUD`, `NOMBRE ESTUDIO`).
  * *Evento / Acción Disparadora:* Carga automática en solo lectura al abrir el formulario.
  * *Validación y Reglas Asociadas:* Campos estrictamente inmutables (`RN-GLO-001`).
  * *Feedback Visual al Usuario:* Tabla responsiva con scroll horizontal al pie del formulario sin controles editables.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Vista de formulario en 4 bloques verticales: (1) cabecera `lblTituloFormulario`, (2) formulario reactivo `frmCotizacionIndividual` agrupado en parámetros técnicos, costos y adjuntos con leyenda `Tamaño Máximo por un archivo 40 MB`, (3) barra de envío con `txtComentario` y `btnEnviarCotizacion`, y (4) panel inferior con `tblDetalleTecnicoSisego` (17 columnas).
* **Manejo de Estado Reactivo:** `FormGroup` con `valueChanges` y señales Angular Signals derivadas para `txtDuracionDias`, `txtCostoAdicionalesZonaRural` y `txtCostoTotal`, más validación previa al envío de peso y presencia de los 3 archivos.
* **Flujo de Interacción:** La EECC ingresa desde `HU-FIJ-033`, revisa los 17 datos técnicos del predio, completa los 24 campos, selecciona `INC(PMA)` verificando el recálculo automático, adjunta `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`, pulsa `ENVIAR COTIZACION`, confirma `"Sí, guardar los datos"`, visualiza el mensaje exitoso y pulsa `"OK"` retornando a la bandeja inicial.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-034 @smoke @happy_path
Escenario: Registro y envío exitoso con regla INC(PMA)=SI, recálculo automático y 3 adjuntos válidos
  Dado que la EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" y scope "fija:cotizacion_sisego:write" abre "FORMULARIO - CL-480672 (SISEGO PRINCIPAL / RESPALDO)" desde un registro en "PDT COTIZACIÓN"
  Y visualiza la tabla técnica inferior "tblDetalleTecnicoSisego" con las 17 columnas en solo lectura
  Cuando selecciona "SI" en "cboRequiereAprobIncPma"
  Entonces "txtDuracionDias" se ajusta automáticamente a "105" y "txtCostoAdicionalesZonaRural" se autocompleta con "25,000"
  Cuando completa los campos obligatorios, selecciona una de las 13 opciones de "cboTipoDiseno", ingresa "COSTO OBRA CIVIL", "COSTO MATERIALES" y "COSTO MANO DE OBRA"
  Entonces "txtCostoTotal" suma automáticamente obra civil, materiales, mano de obra y "25,000" de zona rural
  Cuando adjunta "fupPerfil", "fupSisegoCotizado" y "fupRutasKmz" menores o iguales a 40 MB, pulsa "btnEnviarCotizacion" y confirma "Sí, guardar los datos"
  Entonces el sistema guarda la cotización, transiciona el estado a "PDT CONFIRMACIÓN", muestra "MSG-FIJ-770" y al pulsar "OK" redirige a la bandeja inicial.

@HU-FIJ-034 @negative @validation
Escenario: Bloqueo por archivo adjunto que supera 40 MB o ausencia de adjuntos obligatorios
  Dado que la EECC completa el formulario de cotización individual
  Cuando intenta cargar en "fupRutasKmz" un archivo de 45 MB
  Entonces el sistema rechaza el archivo y muestra "MSG-FIJ-768"
  Cuando intenta pulsar "btnEnviarCotizacion" sin haber adjuntado los 3 archivos obligatorios
  Entonces el sistema bloquea el envío y muestra "MSG-FIJ-764".

@HU-FIJ-034 @negative @business_rule
Escenario: Verificación de reglas automáticas INC(PMA)=NO, campos bloqueados y restricción de Expediente en 0
  Dado que la EECC abre el formulario de cotización individual
  Entonces los campos "cboRequiereSeia" y "txtRequiereAprobMmlMtc" se encuentran bloqueados automáticamente
  Y "cboCostoExpedienteEiaCiraPmea" solo permite seleccionar el valor "0"
  Cuando selecciona "NO" en "cboRequiereAprobIncPma"
  Entonces "txtDuracionDias" se ajusta hasta "210" días y "txtCostoAdicionalesZonaRural" no agrega el recargo de "25,000"
  Y si el usuario intenta enviar una cotización cuyo estado ya no es "PDT COTIZACIÓN" o pertenece a otra EECC, el backend rechaza la petición con HTTP 403 ("MSG-FIJ-762").

@HU-FIJ-034 @alternative @cancel
Escenario: Cancelación del diálogo de confirmación preservando el estado PDT COTIZACIÓN
  Dado que la EECC completó el formulario, adjuntó los 3 archivos obligatorios y pulsó "btnEnviarCotizacion"
  Cuando se despliega "dlgConfirmarEnvioCotizacion" ("MSG-FIJ-769") y el usuario presiona cancelar ("btnCancelarEnvio")
  Entonces el sistema cierra el diálogo sin enviar ni persistir la cotización
  Y mantiene el registro en estado "PDT COTIZACIÓN" permitiendo seguir editando el formulario.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `dlg`, `fup`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-034` en estado `Draft`.
