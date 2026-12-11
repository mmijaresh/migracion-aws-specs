---
id: "HU-FIJ-226"
title: "Registro y Alta de Itemplan Madre con y sin Restricción de Zona"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADRE"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-225"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
legacy_reference:
  route: "/getItemplanMadre"
  permission_db_id: 285
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_registro.php::validaRegistroItemplanMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-226`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-226` (✅ Entregado)
* **Título de la Historia:** Registro y Alta de Itemplan Madre con y sin Restricción de Zona (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Formulario de Registro de Itemplan Madre (`/getItemplanMadre` y `/getItemplanMadre?zona=true`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Registrar y dar de alta un nuevo expediente de Itemplan Madre correspondiente al proyecto Obras Públicas, obligando a la georreferenciación cartográfica en Google Maps sin tipeo manual de coordenadas, adjuntando la carta oficial en formato PDF de hasta 40 MB, resolviendo la asignación de Empresa Colaboradora de forma automática por central (MDF) o mediante selección manual libre según la modalidad de acceso, y recibiendo la confirmación mediante un pop-up modal interactivo con check verde que despliega el código generado (`M-AA-MM-XXX`), (✅ Entregado)
* **Valor / Beneficio (Para):** Viabilizar la apertura administrativa y presupuestal de macroproyectos de infraestructura pública, garantizar la precisión geográfica de las obras, resguardar la documentación digital oficial y habilitar la posterior vinculación de tramos de obra física hijas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Alta en modalidad estándar con restricción de zona.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Alta estándar con restricción territorial.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Alta en ambas modalidades (estándar y sin restricción de zona).
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte de despliegue nacional con acceso a ambas modalidades.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico con acceso a ambas modalidades.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las contratas colaboradoras no pueden ingresar al formulario de alta de Itemplan Madre (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido Estándar:** `fija:registro_itemplan_madre:write`
  * **Scope Requerido Sin Restricción de Zona:** `fija:registro_itemplan_madre:unrestricted_zone`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`. Si la ruta contiene `?zona=true`, el backend verifica que el usuario cuente con el claim o scope de excepción zonal.
* **Comportamiento en Frontend (Angular 18+):** Control de acceso a las rutas `/getItemplanMadre` y `/getItemplanMadre?zona=true` mediante directiva `*hasPermission="'fija:registro_itemplan_madre:write'"`. La habilitación del selector libre de EECC se condiciona a la presencia del parámetro de URL y al permiso de excepción.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `POST /api/v1/obras-publicas/itemplan-madre` resguardado con `@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:write')")`. Retorna `HTTP 403 Forbidden` si la identidad no cuenta con privilegios suficientes.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda obra de interferencia vial o proyecto del Estado requiere la apertura formal de un expediente macro denominado Itemplan Madre. Este expediente consolida el presupuesto de diseño del proyecto de alta ingeniería y sirve como contenedor de los tramos físicos ejecutados por las contratas (`RN-FIJ-018`).
* **Paso previo en la operación:** El Gestor de Integratel se encuentra en la bandeja principal `/banIMadre` y presiona el botón `btnNuevoItemMadre` o `btnNuevoItemMadreSinZona` (`HU-FIJ-225`).
* **Paso posterior en la operación:** Tras completarse el registro, el sistema muestra el pop-up modal con check verde; al presionar `btnOkPopup`, el usuario retorna a `/banIMadre` donde el nuevo Itemplan Madre ya es visible para auditoría, gestión de cartas o inspección de hijos (`HU-FIJ-227`).
* **Premisas de Estado:** El formulario inicia con el campo `PROYECTO` bloqueado en `OBRAS PUBLICAS` y la `FASE` bloqueada en el año en curso (`2026`) (`RN-FIJ-020`). Es indispensable la marcación geográfica en mapa y la carta en PDF para proceder con la persistencia.
* 🚫 **Fuera de Alcance:** La modificación posterior de la fecha de recepción (campo inmutable de por vida), la tramitación directa de órdenes de compra en SAP (atendida por el robot de compras en flujos posteriores), y la imputación de partidas de obra física civil (delegadas a los Itemplan Hijos).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`frm`, `txt`, `lbl`, `btn`, `cbo`, `dtp`, `fup`, `pnl`, `mdl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmAltaItemMadre` | Formulario Reactivo | Sí | Contenedor `FormGroup` que agrupa todos los controles de captura de datos del expediente. | Controla el estado general de validación (`valid`, `pristine`, `touched`). | ✅ Entregado |
| `txtProyecto` | Cuadro de Texto | Sí | Muestra el proyecto corporativo. | **Bloqueado para edición (solo lectura).** Fijado inmutablemente con el valor `OBRAS PUBLICAS` (`RN-FIJ-020`). | ✅ Entregado |
| `cboSubproyecto` | Selector Desplegable | Sí | Despliega catálogo de subproyectos autorizados para Obras Públicas. Evento `onChange`. | Carga asíncrona de subproyectos (ej: `MUNICIPALIDADES`, `GOBIERNOS REGIONALES`, `INTERFERENCIAS`). | ✅ Entregado |
| `txtNombre` | Cuadro de Texto | Sí | Captura la denominación o nombre descriptivo de la obra pública. Evento `onInput`. | Validación alfanumérica requerida. Dispara advertencia reactiva si se omite (`MSG-FIJ-670`). | ✅ Entregado |
| `txtMonto` | Cuadro de Texto / Numérico | Sí | Captura el presupuesto monetario referencial base de la obra madre. Evento `onInput`. | Entrada numérica con decimales, máscara monetaria reactiva. Requerido (`MSG-FIJ-670`). | ✅ Entregado |
| `cboPrioridad` | Selector Desplegable | Sí | Define si la obra tiene prioridad presupuestal para reserva PEP. Evento `onChange`. | Opciones disponibles: `SI` y `NO`. Valor predeterminado en `NO`. | ✅ Entregado |
| `fupCartaPdf` | Selector de Archivos | Sí | Carga obligatoria del documento de solicitud oficial de la entidad pública. Evento `onChange`. | **Exclusivamente archivos `.pdf` con tamaño máximo de 40 MB** (`RN-FIJ-019`). Si no es PDF o excede 40 MB emite `MSG-FIJ-664`. Si está vacío emite `MSG-FIJ-669`. | ✅ Entregado |
| `pnlMapa` | Componente Cartográfico | Sí | Mapa interactivo Google Maps para georreferenciación obligatoria. Evento `onClick` sobre el mapa. | **Sin tipeo manual de coordenadas.** Al hacer clic, coloca chincheta interactiva y dispara resolución de geocodificación (`RN-FIJ-016`). | ✅ Entregado |
| `txtCoordX` | Cuadro de Texto | Sí | Muestra la coordenada de Longitud (X) resuelta. | **Bloqueado para edición directa.** Autocompletado reactivamente desde el evento del mapa. | ✅ Entregado |
| `txtCoordY` | Cuadro de Texto | Sí | Muestra la coordenada de Latitud (Y) resuelta. | **Bloqueado para edición directa.** Autocompletado reactivamente desde el evento del mapa. | ✅ Entregado |
| `txtDepartamento` | Cuadro de Texto | Sí | Muestra el Departamento político derivado de la cartografía. | **Bloqueado para edición directa.** Autocompletado reactivo desde el mapa. | ✅ Entregado |
| `txtProvincia` | Cuadro de Texto | Sí | Muestra la Provincia política derivada de la cartografía. | **Bloqueado para edición directa.** Autocompletado reactivo desde el mapa. | ✅ Entregado |
| `txtDistrito` | Cuadro de Texto | Sí | Muestra el Distrito político derivado de la cartografía. | **Bloqueado para edición directa.** Autocompletado reactivo desde el mapa. | ✅ Entregado |
| `txtEecc` | Cuadro de Texto | Condicional | Muestra la Empresa Colaboradora resuelta automáticamente por MDF/central. | **Visible y bloqueado exclusivamente en modo estándar (`/getItemplanMadre`).** Se autocompleta con la contrata del nodo (`RN-FIJ-017`). | ✅ Entregado |
| `cboEecc` | Selector Desplegable | Condicional | Selector interactivo de Empresa Colaboradora con catálogo de EECC activas. | **Visible y habilitado exclusivamente en modo sin restricción (`/getItemplanMadre?zona=true`).** Permite selección manual libre por el Gestor (`RN-FIJ-017`). | ✅ Entregado |
| `dtpFechaRecepcion` | Selector de Fecha | Sí | Selector de calendario interactivo para la fecha formal de recepción de la solicitud. | Selección de fecha mediante datepicker. No permite fechas futuras. | ✅ Entregado |
| `txtNombreCliente` | Cuadro de Texto | Sí | Captura el nombre de la entidad solicitante (Ministerio, Municipalidad, GORE). | Entrada de texto requerida. Sanitización automática de espacios en blanco. | ✅ Entregado |
| `txtNumeroCarta` | Cuadro de Texto | Sí | Captura el número formal de oficio o expediente remitido por la entidad. | Entrada alfanumérica requerida. | ✅ Entregado |
| `txtFase` | Cuadro de Texto | Sí | Identifica el año fiscal en curso. | **Bloqueado para edición.** Fijado de forma inmutable en el año actual (`2026`) (`RN-FIJ-020`). | ✅ Entregado |
| `txtCui` | Cuadro de Texto | Sí | Captura el Código Único de Inversión emitido por el Estado Peruano. | Entrada alfanumérica requerida. Si está vacío al intentar guardar, emite alerta `MSG-FIJ-665`. | ✅ Entregado |
| `btnRegistrar` | Botón Primario | Sí | Ejecuta las validaciones reactivas y dispara el guardado en backend. Evento `onClick`. | Botón submit. Muestra spinner de progreso `spnGuardar` durante la persistencia. | ✅ Entregado |
| `btnCancelar` | Botón Secundario | Sí | Cancela la operación de alta y descarta los datos ingresados. Evento `onClick`. | Cierra el formulario y redirige al usuario a la bandeja principal `/banIMadre`. | ✅ Entregado |
| `mdlConfirmacionExito` | Diálogo Modal | No | Pop-up modal interactivo con check verde que confirma la creación del expediente. | Se despliega tras recibir respuesta HTTP 201 exitosa del backend. Bloquea backdrop. | ✅ Entregado |
| `lblMensajeExito` | Etiqueta de Texto | No | Despliega el texto de confirmación oficial con el código generado (`MSG-FIJ-667`). | Texto: `"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"` (ej: `M-26-10-016`). | ✅ Entregado |
| `btnOkPopup` | Botón Primario en Modal | Sí | Cierra el pop-up de confirmación y consuma la redirección. Evento `onClick`. | Redirecciona automáticamente a la bandeja principal `/banIMadre`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`. El Gestor de Integratel es responsable exclusivo; las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Toda alta genera registro inmutable en auditoría con marca temporal, usuario creador y datos del expediente. | Auditoría / Trazabilidad |
| `RN-FIJ-016` | Georreferenciación Cartográfica Obligatoria sin Tipeo Manual | En el formulario de alta, el sistema no permite tipeo manual de coordenadas. El Gestor debe hacer clic directamente sobre Google Maps, derivando coordenadas X/Y y demarcación territorial (`MSG-FIJ-668`). | Cartografía / Bloqueante |
| `RN-FIJ-017` | Régimen de Asignación de EECC por Parámetro de Zona | En ruta estándar `/getItemplanMadre`, la EECC queda bloqueada y se autocompleta según el MDF que cubre las coordenadas. En ruta sin restricción `/getItemplanMadre?zona=true`, la EECC se habilita como menú desplegable para selección libre. | Lógica de Negocio / Dinámica |
| `RN-FIJ-019` | Integridad y Restricciones de Cartas PDF | La carga de la carta en PDF es obligatoria (`MSG-FIJ-669`). El archivo debe ser un binario `.pdf` válido con un tamaño máximo permitido de 40 MB (`MSG-FIJ-664`), almacenado en el repositorio documental S3. | Integridad Documental |
| `RN-FIJ-020` | Parámetros Fijos y Nomenclatura Canónica | El campo `PROYECTO` está fijado e inmutable en `OBRAS PUBLICAS` y la `FASE` se bloquea en el año en curso (`2026`). El código de Itemplan Madre generado responde estrictamente a la estructura canónica `M-AA-MM-XXX`. | Integridad de Datos |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**  
  * `MSG-FIJ-667`: `"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"`  
    *(Disparador: Confirmación de persistencia exitosa en backend; desplegado en pop-up modal con check verde).*
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-664`: `"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."`  
    *(Disparador: Archivo adjunto con extensión diferente a `.pdf` o tamaño superior a 40 MB).*
  * `MSG-FIJ-665`: `"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."`  
    *(Disparador: Intento de registrar con el campo `txtCui` vacío).*
  * `MSG-FIJ-668`: `"Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."`  
    *(Disparador: Intento de presionar `Registrar` sin haber marcado el punto en Google Maps).*
  * `MSG-FIJ-669`: `"La carga de la Carta Oficial en formato PDF es obligatoria para dar de alta el Itemplan Madre."`  
    *(Disparador: Intento de registrar sin haber adjuntado el archivo de carta oficial).*
  * `MSG-FIJ-670`: `"El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."`  
    *(Disparador: Omisión de subproyecto, denominación o presupuesto al intentar guardar).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlMapa` (Componente de Georreferenciación Cartográfica Google Maps):**
  * *Función Operativa:* Permite al Gestor posicionar geográficamente la obra pública de forma satelital, garantizando que las coordenadas y la jurisdicción territorial se deriven con precisión milimétrica (`RN-FIJ-016`).
  * *Evento / Acción Disparadora:* Evento `mapClick(event)`. Captura Latitud y Longitud del clic.
  * *Validación y Reglas Asociadas:* Prohíbe terminantemente la edición manual de inputs de coordenadas. Al registrar el clic, invoca el servicio de Reverse Geocoding para autocompletar Departamento, Provincia y Distrito, y consulta la central técnica (MDF) de cobertura.
  * *Feedback Visual al Usuario:* Posicionamiento inmediato de chincheta roja interactiva y actualización reactiva de los campos bloqueados de coordenadas y ubigeo.

* **`fupCartaPdf` (Control de Carga de Archivo de Carta Oficial):**
  * *Función Operativa:* Captura el documento PDF oficial remitido por la entidad pública (oficio, convenio, carta de interferencia).
  * *Evento / Acción Disparadora:* Evento `onFileSelected(event)`.
  * *Validación y Reglas Asociadas:* Valida tipo MIME estricto (`application/pdf`) y tamaño `<= 41,943,040 bytes` (40 MB) (`RN-FIJ-019`). Si el archivo excede el tamaño o no es PDF, limpia el control y emite la alerta `MSG-FIJ-664`.
  * *Feedback Visual al Usuario:* Muestra nombre del archivo cargado, tamaño formateado (ej: `14.2 MB`) y badge de validación con check verde.

* **`txtEecc` / `cboEecc` (Controles de Empresa Colaboradora según Ruta):**
  * *Función Operativa:* Asignar la contratista técnica responsable del expediente macro (`RN-FIJ-017`).
  * *Comportamiento Diferenciado por URL:*
    * **En `/getItemplanMadre` (estándar):** Se renderiza `txtEecc` en modo bloqueado (solo lectura). Al hacer clic en el mapa, el sistema consulta el polígono central del MDF y autocompleta el nombre de la contrata titular (ej: `TECHTRONIC`).
    * **En `/getItemplanMadre?zona=true` (sin restricción):** Se renderiza `cboEecc` habilitado como selector desplegable interactivo. El Gestor puede seleccionar libremente cualquier contrata activa del catálogo sin importar la central detectada en el mapa.
  * *Feedback Visual al Usuario:* En modo estándar, etiqueta informativa *"Contrata asignada automáticamente por central MDF"*; en modo sin restricción, badge *"Modalidad Libre Territorial habilitada"*.

* **`btnRegistrar` (Botón Primario de Envío Transaccional):**
  * *Función Operativa:* Valida la integridad del formulario reactivo, empaqueta la información en formato Multipart FormData y despacha la petición `POST` al microservicio.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Verifica cumplimiento de `MSG-FIJ-665` (CUI), `MSG-FIJ-668` (mapa), `MSG-FIJ-669` (PDF) y `MSG-FIJ-670` (requeridos). Si todo es conforme, desactiva el botón y muestra el spinner `spnGuardar`.
  * *Feedback Visual al Usuario:* Botón con estado loading y despliegue del modal de confirmación al recibir respuesta exitosa.

* **`mdlConfirmacionExito` (Pop-up Modal de Confirmación de Alta):**
  * *Función Operativa:* Desplegar la confirmación oficial del alta exitosa mostrando el código canónico generado para el nuevo expediente (`RN-FIJ-020`).
  * *Evento / Acción Disparadora:* Respuesta HTTP 201 Created desde el microservicio backend.
  * *Validación y Reglas Asociadas:* Contiene icono interactivo animado de check verde y texto oficial `MSG-FIJ-667`: `"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"`.
  * *Feedback Visual al Usuario:* Ventana emergente centrada con efecto backdrop bloqueante y botón primario `btnOkPopup` para retornar a `/banIMadre`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Formulario estructurado en panel de dos columnas: a la izquierda, tarjeta con metadatos del proyecto (`pnlDatosGenerales`: subproyecto, nombre, monto, prioridad, CUI, cliente, carta y PDF); a la derecha, tarjeta cartográfica (`pnlCartografia`: mapa interactivo Google Maps, inputs de coordenadas, ubigeo y control de EECC).
* **Manejo de Estado Reactivo:** Implementado mediante `FormGroup` y **Angular Signals**:
  * `coordenadasSignal`: Almacena el par `{ lat, lng }` obtenido del clic en el mapa.
  * `eeccModoSignal`: Define reactivamente si el campo EECC opera en modo bloqueado o desplegable libre evaluando la presencia del query parameter `zona=true`.
  * `archivoPdfSignal`: Mantiene el blob del documento validado y su estado de carga.
  * `submittingSignal`: Previene envíos duplicados bloqueando los botones durante la llamada a red.
* **Flujo de Interacción:**
  1. El Gestor ingresa al formulario desde `/banIMadre`. Los campos `PROYECTO` (`OBRAS PUBLICAS`) y `FASE` (`2026`) se cargan inmutables.
  2. Completa los datos generales, CUI, número de carta y adjunta la carta oficial en PDF.
  3. Hace clic sobre la posición de la obra en el mapa interactivo. Los datos territoriales se autocompletan automáticamente.
  4. Si está en modo estándar, la EECC se autocompleta por la central del mapa; si está en modo `?zona=true`, elige la EECC del desplegable.
  5. Presiona `btnRegistrar`. El backend genera el código canónico `M-AA-MM-XXX` y almacena el PDF en S3.
  6. Se despliega el pop-up modal con check verde. Al presionar `btnOkPopup`, el usuario retorna a `/banIMadre`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-226 @smoke @happy_path
Escenario: Alta exitosa de Itemplan Madre estándar con georreferenciación y autocompletado de EECC por MDF
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" accede a la ruta estándar "/getItemplanMadre"
  Y el formulario presenta los campos "txtProyecto" en "OBRAS PUBLICAS" y "txtFase" en "2026" bloqueados
  Cuando selecciona el subproyecto "MUNICIPALIDADES", ingresa el nombre "MEJORAMIENTO AV BRASIL", monto "150000.00", prioridad "SI", CUI "2541890", cliente "MUNICIPALIDAD DE LIMA" y número de carta "OF-2026-001"
  Y adjunta un archivo PDF válido de 12 MB en "fupCartaPdf"
  Y hace clic sobre el mapa interactivo "pnlMapa" en un punto geográfico de Lima
  Entonces el sistema autocompleta las coordenadas X/Y y el ubigeo sin permitir edición manual
  Y el campo "txtEecc" se muestra bloqueado autocompletando automáticamente la contrata "TECHTRONIC" asignada al MDF de la central
  Cuando presiona el botón "btnRegistrar"
  Entonces el microservicio persiste el registro generando el código canónico "M-26-10-016"
  Y almacena el archivo PDF en el repositorio documental S3
  Y despliega el pop-up modal "mdlConfirmacionExito" con check verde mostrando el mensaje oficial "MSG-FIJ-667": "Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016"
  Cuando el usuario presiona el botón "btnOkPopup"
  Entonces el sistema redirige automáticamente a la bandeja principal "/banIMadre"

@HU-FIJ-226 @happy_path @sin_restriccion_zona
Escenario: Alta exitosa de Itemplan Madre sin restricción de zona con selección manual libre de EECC
  Dado que el Gestor con perfil "TERRITORIO_INGENIERIA_JEFE" accede a la ruta "/getItemplanMadre?zona=true"
  Cuando completa los campos requeridos y marca un punto en el mapa interactivo "pnlMapa"
  Entonces el sistema autocompleta las coordenadas y demarcación política
  Y habilita el campo de Empresa Colaboradora como menú desplegable interactivo "cboEecc"
  Cuando el Gestor selecciona manualmente una contrata distinta del catálogo de EECC activas (ej: "COBRA PERU")
  Y presiona el botón "btnRegistrar"
  Entonces el sistema procesa el alta asignando la contrata seleccionada manualmente
  Y despliega el pop-up modal de éxito con el código canónico generado

@HU-FIJ-226 @negative @validation_map
Escenario: Bloqueo de registro por omitir la marcación en el mapa interactivo
  Dado que el Gestor completa todos los campos del formulario pero no hace clic en el mapa interactivo
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema bloquea el envío transaccional
  Y despliega la alerta de validación oficial "MSG-FIJ-668": "Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."

@HU-FIJ-226 @negative @validation_pdf_required
Escenario: Bloqueo de registro por omitir la carga obligatoria de la carta en PDF
  Dado que el Gestor completó los metadatos y ubicó el proyecto en el mapa pero no adjuntó archivo en "fupCartaPdf"
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema bloquea la transacción
  Y despliega la notificación de bloqueo oficial "MSG-FIJ-669": "La carga de la Carta Oficial en formato PDF es obligatoria para dar de alta el Itemplan Madre."

@HU-FIJ-226 @negative @validation_pdf_size
Escenario: Error al adjuntar archivo no PDF o con tamaño superior a 40 MB
  Dado que el Gestor intenta cargar un archivo con extensión ".docx" o un archivo PDF de 52 MB en "fupCartaPdf"
  Cuando el componente evalúa el archivo seleccionado
  Entonces rechaza el documento y limpia el control
  Y despliega la notificación de error oficial "MSG-FIJ-664": "El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."

@HU-FIJ-226 @negative @validation_cui
Escenario: Bloqueo de registro por omisión del Código Único de Inversión (CUI)
  Dado que el Gestor deja el campo "txtCui" vacío
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema resalta el control en rojo
  Y despliega la alerta bloqueante oficial "MSG-FIJ-665": "El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."

@HU-FIJ-226 @negative @validation_required
Escenario: Bloqueo por campos requeridos incompletos
  Dado que el Gestor omite el Subproyecto, el Nombre de la Obra o el Monto
  When presiona el botón "btnRegistrar"
  Then el sistema bloquea la persistencia
  And emite el mensaje oficial "MSG-FIJ-670": "El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."

@HU-FIJ-226 @alternative @cancel
Escenario: Cancelación de la operación de alta y descarte de cambios
  Dado que el Gestor se encuentra completando el formulario de alta
  Cuando presiona el botón secundario "btnCancelar"
  Entonces el sistema descarta los datos ingresados sin persistir información
  Y redirige de inmediato a la bandeja principal "/banIMadre"

@HU-FIJ-226 @security @forbidden
Escenario: Bloqueo de acceso por intento de ingreso de usuario de Contratista (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/getItemplanMadre"
  Cuando el enrutador evalúa los privilegios del token JWT
  Entonces deniega el acceso con error HTTP 403 Forbidden y redirige a la vista principal
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:registro_itemplan_madre:write`, etc.) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-664`, `MSG-FIJ-665`, `MSG-FIJ-667`, `MSG-FIJ-668`, `MSG-FIJ-669`, `MSG-FIJ-670`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`frm`, `txt`, `lbl`, `btn`, `cbo`, `dtp`, `fup`, `pnl`, `mdl`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@sin_restriccion_zona`, `@validation_map`, `@validation_pdf_required`, `@validation_pdf_size`, `@validation_cui`, `@validation_required`, `@cancel` y `@forbidden`.
