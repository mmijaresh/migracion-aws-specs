---
id: HU-FIJ-226
title: "Especificación Funcional: Registro y Alta de Itemplan Madre con y sin Restricción de Zona"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-016
  - RN-FIJ-017
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-226 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-226`  
> **Título:** Registro y Alta de Itemplan Madre con y sin Restricción de Zona  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-225` (Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Registrar y dar de alta un nuevo expediente de Itemplan Madre correspondiente al proyecto Obras Públicas, obligando a la georreferenciación cartográfica en Google Maps sin tipeo manual de coordenadas, adjuntando la carta oficial en formato PDF de hasta 40 MB, resolviendo la asignación de Empresa Colaboradora de forma automática por central (MDF) o mediante selección manual libre según la modalidad de acceso, y recibiendo la confirmación mediante un pop-up modal interactivo con check verde que despliega el código generado (`M-AA-MM-XXX`),
* **Para:** Viabilizar la apertura administrativa y presupuestal de macroproyectos de infraestructura pública, garantizar la precisión geográfica de las obras, resguardar la documentación digital oficial y habilitar la posterior vinculación de tramos de obra física hijas.

---

## 2. Contexto Operativo y Alcance de Negocio

La apertura formal de un proyecto de Obra Pública requiere la creación de un expediente matriz denominado **Itemplan Madre** (`M-AA-MM-XXX`). Este expediente centraliza la documentación legal remitida por las entidades públicas (Ministerios, Gobiernos Regionales, Municipalidades, Concesionarias viales), financia el diseño pericial de ingeniería y define la demarcación territorial de intervención.

El alta de obra se gestiona bajo dos modalidades operativas según la ruta invocada desde la bandeja principal (`HU-FIJ-225`):
1. **Modalidad Estándar (`/getItemplanMadre`):** Accedida mediante el botón *"Nuevo ItemPlan Madre"*. Aplica restricción territorial estricta; el Gestor ubica el proyecto en el mapa interactivo y el sistema autocompleta la Empresa Colaboradora (EECC) responsable de la central técnica (MDF) correspondiente, manteniéndola bloqueada.
2. **Modalidad Sin Restricción de Zona (`/getItemplanMadre?zona=true`):** Accedida mediante el botón *"Nuevo ItemPlan Madre (Sin Rest. Zona)"*. Permite al Gestor TDP elegir libremente cualquier contrata activa del catálogo mediante una lista desplegable, sin importar el nodo o central detectado en el mapa.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Despliegue de los formularios de alta en sus dos modalidades (`/getItemplanMadre` y `/getItemplanMadre?zona=true`).
  * Inmutabilidad de los campos `PROYECTO` (fijado en `OBRAS PUBLICAS`) y `FASE` (bloqueado en `2026`).
  * Captura obligatoria de datos generales: subproyecto, nombre descriptivo, monto referencial, prioridad, CUI, nombre del cliente y número de carta.
  * Carga obligatoria del documento digital de la carta oficial en formato `.pdf` con validación estricta de hasta 40 MB (`RN-FIJ-019`).
  * Georreferenciación cartográfica obligatoria sobre Google Maps: obtención interactiva de coordenadas X e Y, departamento, provincia y distrito, prohibiendo el tipeo manual (`RN-FIJ-016`).
  * Asignación dinámica de EECC según la modalidad de acceso (`RN-FIJ-017`): bloqueada por MDF en modo estándar o editable en selector desplegable en modo sin restricción.
  * Generación y asignación del código canónico `M-AA-MM-XXX` en estado inicial `Registrado` (`RN-FIJ-020`).
  * Despliegue del pop-up modal interactivo de confirmación con check verde (`MSG-FIJ-667`) y botón de retorno hacia la bandeja `/banIMadre`.
  * Restricción y exclusión de acceso a contratistas colaboradoras (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * Modificación posterior de la fecha de recepción de la carta (campo inmutable).
  * Edición de metadatos o actualización de la carta una vez creada (gestionado en `HU-FIJ-227`).
  * Creación y liquidación de Itemplans Hijos vinculados para mano de obra y materiales (gestionado en `HU-FIJ-237` y flujos de ejecución).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`frm`, `txt`, `cbo`, `dtp`, `fup`, `pnl`, `btn`, `mdl`, `lbl`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `frmAltaItemMadre` | Formulario Reactivo | Sí | Contenedor principal de captura de datos del expediente macro. | Gestiona la reactividad, el estado de envío y las validaciones globales. |
| `txtProyecto` | Cuadro de Texto | Sí | Muestra el proyecto corporativo. | **Bloqueado para edición (solo lectura).** Fijado inmutablemente en `OBRAS PUBLICAS` (`RN-FIJ-020`). |
| `cboSubproyecto` | Selector Desplegable | Sí | Selecciona el subproyecto específico de Obra Pública. Evento `onChange`. | Catálogo dependiente: `MUNICIPALIDADES`, `GOBIERNOS REGIONALES`, `INTERFERENCIAS`, etc. Requerido (`MSG-FIJ-670`). |
| `txtNombre` | Cuadro de Texto | Sí | Denominación o nombre descriptivo de la obra pública. Evento `onInput`. | Entrada alfanumérica requerida (`MSG-FIJ-670`). Límite de 250 caracteres. |
| `txtMonto` | Cuadro de Texto / Moneda | Sí | Presupuesto monetario referencial base del expediente. Evento `onInput`. | Valor numérico positivo en soles con máscara de dos decimales. Requerido (`MSG-FIJ-670`). |
| `cboPrioridad` | Selector Desplegable | Sí | Prioridad presupuestal para reserva PEP. Evento `onChange`. | Opciones: `SI` y `NO`. Valor predeterminado: `NO`. |
| `fupCartaPdf` | Selector de Archivo | Sí | Carga obligatoria del documento oficial en PDF. Evento `onChange`. | **Regla RN-FIJ-019:** Exclusivo archivos `.pdf` con tamaño máximo de **40 MB**. Si no es PDF o excede 40 MB emite `MSG-FIJ-664`. Si está vacío emite `MSG-FIJ-669`. |
| `pnlMapa` | Componente Google Maps | Sí | Mapa interactivo para georreferenciación satelital. Evento `onClick` en mapa. | **Regla RN-FIJ-016: Sin tipeo manual.** Al hacer clic, coloca chincheta interactiva y autocompleta coordenadas y ubigeo (`MSG-FIJ-668`). |
| `txtCoordX` | Cuadro de Texto | Sí | Longitud geográfica derivada de la marcación en mapa. | **Bloqueado para edición directa.** Se autocompleta reactivamente desde el mapa. |
| `txtCoordY` | Cuadro de Texto | Sí | Latitud geográfica derivada de la marcación en mapa. | **Bloqueado para edición directa.** Se autocompleta reactivamente desde el mapa. |
| `txtDepartamento` | Cuadro de Texto | Sí | Departamento político resuelto por geocodificación. | **Bloqueado para edición directa.** Autocompletado reactivo. |
| `txtProvincia` | Cuadro de Texto | Sí | Provincia política resuelta por geocodificación. | **Bloqueado para edición directa.** Autocompletado reactivo. |
| `txtDistrito` | Cuadro de Texto | Sí | Distrito político resuelto por geocodificación. | **Bloqueado para edición directa.** Autocompletado reactivo. |
| `txtEecc` | Cuadro de Texto | Condicional | Muestra la EECC asignada por la central del mapa. | **Exclusivo en modo estándar (`/getItemplanMadre`).** Bloqueado para edición; se autocompleta según el nodo MDF (`RN-FIJ-017`). |
| `cboEecc` | Selector Desplegable | Condicional | Catálogo interactivo de selección libre de contratas. | **Exclusivo en modo sin restricción (`/getItemplanMadre?zona=true`).** Habilitado para elección manual libre del Gestor (`RN-FIJ-017`). |
| `dtpFechaRecepcion` | Selector de Fecha | Sí | Fecha formal de recepción de la solicitud o carta. | Datepicker interactivo. No admite fechas futuras. |
| `txtNombreCliente` | Cuadro de Texto | Sí | Nombre de la entidad pública mandante o solicitante. | Entrada de texto requerida. Sanitización automática de espacios. |
| `txtNumeroCarta` | Cuadro de Texto | Sí | Número de oficio o expediente oficial de la carta. | Entrada alfanumérica requerida. |
| `txtFase` | Cuadro de Texto | Sí | Año fiscal del registro. | **Bloqueado para edición.** Fijado inmutablemente en el año actual (`2026`) (`RN-FIJ-020`). |
| `txtCui` | Cuadro de Texto | Sí | Código Único de Inversión del Estado Peruano. | Entrada alfanumérica requerida. Si está vacío emite advertencia `MSG-FIJ-665`. |
| `btnRegistrar` | Botón Primario | Sí | Valida campos y confirma la creación del expediente. Evento `onClick`. | Botón transaccional. Ejecuta validaciones reactivas y activa indicador de carga. |
| `btnCancelar` | Botón Secundario | Sí | Cancela el registro y descarta cambios. Evento `onClick`. | Cierra el formulario y retorna a la bandeja `/banIMadre`. |
| `mdlConfirmacionExito` | Diálogo Modal | No | Pop-up modal de confirmación con check verde. | Se despliega tras la respuesta exitosa del servidor. Bloquea el fondo. |
| `lblMensajeExito` | Etiqueta en Modal | No | Texto oficial con el código generado (`MSG-FIJ-667`). | Muestra: `"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"`. |
| `btnOkPopup` | Botón Primario en Modal | Sí | Cierra el pop-up y consuma la redirección. Evento `onClick`. | Redirige al Gestor de vuelta a la bandeja principal `/banIMadre`. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con perfiles oficiales autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente se emite `HTTP 403 Forbidden`.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** La solicitud de alta exige token Bearer JWT íntegro y vigente con claims de segmento Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso DB `285` gobierna los formularios de alta. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido el acceso a la creación de expedientes madre bajo política de Segregación de Funciones (SoD).
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Toda alta de Itemplan Madre registra inmutablemente: fecha/hora oficial UTC, usuario del Gestor TDP creador, coordenadas geográficas, EECC asignada y hash documental del archivo PDF en la bitácora de auditoría.
* **`RN-FIJ-016` (Georreferenciación Cartográfica Obligatoria sin Tipeo Manual):** Prohibido el ingreso o tipeo manual de coordenadas en el formulario de alta. El Gestor debe hacer clic directamente sobre Google Maps, derivando automáticamente coordenadas X/Y y ubigeo territorial. Si el usuario intenta guardar sin marcar el mapa, se bloquea la transacción emitiendo `MSG-FIJ-668`.
* **`RN-FIJ-017` (Régimen de Asignación de EECC por Parámetro de Zona):**
  * *En ruta estándar (`/getItemplanMadre`):* La EECC queda bloqueada y se autocompleta según la central técnica (MDF) que cubre las coordenadas georreferenciadas en el mapa.
  * *En ruta sin restricción (`/getItemplanMadre?zona=true`):* El campo EECC se habilita como lista desplegable interactiva, permitiendo al Gestor TDP elegir libremente cualquier contrata activa del catálogo sin importar la ubicación geográfica marcada.
* **`RN-FIJ-019` (Integridad y Restricciones Documentales de Cartas PDF):** La carga de la carta oficial en PDF es un requisito obligatorio (`MSG-FIJ-669`). El archivo debe ser un binario `.pdf` válido con un tamaño máximo permitido de **40 MB** (`MSG-FIJ-664`), almacenado de forma segura en el repositorio documental S3.
* **`RN-FIJ-020` (Parámetros Fijos y Nomenclatura Canónica):** En el formulario, el campo `PROYECTO` está fijado e inmutable en `OBRAS PUBLICAS` y la `FASE` se bloquea en el año fiscal en curso (`2026`). El código de Itemplan Madre generado responde estrictamente a la estructura canónica `M-AA-MM-XXX`, con estado inicial `Registrado`.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-664` | Bloqueante | *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."* | El usuario intenta cargar un archivo con formato distinto a PDF o con peso superior a 40 MB. |
| `MSG-FIJ-665` | Bloqueante | *"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."* | Intento de presionar "Registrar" con el campo `txtCui` vacío. |
| `MSG-FIJ-667` | Éxito | *"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"* | Confirmación exitosa de alta de obra; desplegado en pop-up modal interactivo con check verde. |
| `MSG-FIJ-668` | Bloqueante | *"Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."* | Intento de presionar "Registrar" sin haber hecho clic en Google Maps para georreferenciar la obra. |
| `MSG-FIJ-669` | Bloqueante | *"La carga de la Carta Oficial en formato PDF es obligatoria para dar de alta el Itemplan Madre."* | Intento de registrar un nuevo expediente sin adjuntar el archivo PDF de la carta. |
| `MSG-FIJ-670` | Bloqueante | *"El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."* | Omisión de subproyecto, denominación o presupuesto al intentar guardar. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT durante el llenado del formulario de alta. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso de un perfil no autorizado o contratista excluida (EECC). |

---

## 5. Flujo Operativo Funcional

El siguiente diagrama modela el proceso de alta, validación de componentes y resolución de EECC:

```mermaid
flowchart TD
    Start(["🟢 Inicio: Clic en 'Nuevo ItemPlan Madre' desde /banIMadre"]) --> EvalRoute{"¿Modalidad de acceso seleccionada?"}
    
    EvalRoute -- "Estándar" --> LoadFormStd["Cargar /getItemplanMadre: EECC bloqueada por MDF"]
    EvalRoute -- "Sin Rest. Zona" --> LoadFormSinZona["Cargar /getItemplanMadre?zona=true: EECC libre desplegable"]
    
    LoadFormStd --> RenderFixed["Mostrar PROYECTO fijo 'OBRAS PUBLICAS' y FASE '2026'"]
    LoadFormSinZona --> RenderFixed
    
    RenderFixed --> FillGeneralData["Gestor completa datos: Subproyecto, Nombre, Monto, CUI, Cliente, Carta"]
    FillGeneralData --> UploadPDF["Adjuntar archivo de Carta Oficial en fupCartaPdf"]
    
    UploadPDF --> ValidatePDF{"¿Es archivo PDF y tamaño <= 40 MB? (RN-FIJ-019)"}
    ValidatePDF -- No --> AlertPDF["Alerta MSG-FIJ-664: Archivo no válido o mayor a 40 MB"]
    AlertPDF --> UploadPDF
    
    ValidatePDF -- Sí --> InteractMap["Gestor hace clic sobre Google Maps (pnlMapa)"]
    InteractMap --> AutoCoords["Autocompletar reactivamente Coordenadas X/Y y Ubigeo (RN-FIJ-016)"]
    
    AutoCoords --> CheckModeEECC{"¿Modalidad de ruta activa?"}
    CheckModeEECC -- "Estándar" --> ResolveMDF["Resolver central técnica MDF y autocompletar EECC bloqueada (RN-FIJ-017)"]
    CheckModeEECC -- "Sin Restricción" --> SelectManualEECC["Gestor selecciona EECC manualmente desde cboEecc (RN-FIJ-017)"]
    
    ResolveMDF --> ClickSave["Gestor hace clic en botón 'Registrar'"]
    SelectManualEECC --> ClickSave
    
    ClickSave --> ValidateFields{"¿Todos los campos obligatorios completos?"}
    ValidateFields -- "Falta CUI" --> AlertCUI["Alerta MSG-FIJ-665: CUI requerido"]
    ValidateFields -- "Sin punto en mapa" --> AlertMap["Alerta MSG-FIJ-668: Debe ubicar proyecto en mapa"]
    ValidateFields -- "Sin PDF" --> AlertNoPDF["Alerta MSG-FIJ-669: Carta PDF obligatoria"]
    ValidateFields -- "Falta Subp/Nombre/Monto" --> AlertGeneral["Alerta MSG-FIJ-670: Campos requeridos"]
    
    AlertCUI --> FillGeneralData
    AlertMap --> InteractMap
    AlertNoPDF --> UploadPDF
    AlertGeneral --> FillGeneralData
    
    ValidateFields -- Sí --> ProcessCreation["Persistir expediente en BD y subir carta PDF a S3 (RN-FIJ-002)"]
    ProcessCreation --> GenerateCode["Generar código canónico M-AA-MM-XXX en estado Registrado (RN-FIJ-020)"]
    GenerateCode --> ShowSuccessPopup["Desplegar pop-up modal con check verde y MSG-FIJ-667"]
    
    ShowSuccessPopup --> ClickOkPopup["Gestor hace clic en 'OK' del pop-up modal"]
    ClickOkPopup --> RedirectBan["Redirigir automáticamente a bandeja /banIMadre"]
    RedirectBan --> EndFlow(["🟢 Fin: Expediente creado y visible en grilla"])
```

---

## 6. Prototipos de Pantalla y Estados UI (To-Be)

### 6.1 Formulario de Registro de Itemplan Madre (`/getItemplanMadre`)

```text
+--------------------------------------------------------------------------------------------------------------------+
|  REGISTRO ITEMPLAN MADRE                                                                                           |
+--------------------------------------------------------------------------------------------------------------------+
|  [ DATOS GENERALES DE LA OBRA ]                       |  [ GEORREFERENCIACIÓN Y CONTRATISTA ]                      |
|                                                       |                                                            |
|  PROYECTO:      [ OBRAS PUBLICAS                 (X)] |  UBICACIÓN EN MAPA: (Haga clic para fijar punto)           |
|  FASE:          [ 2026                           (X)] |  +------------------------------------------------------+  |
|  SUBPROYECTO:   [ MUNICIPALIDADES                 v ] |  | [ - ] [ + ]                    Google Maps Satelital   |  |
|  NOMBRE OBRA:   [ MEJORAMIENTO AV BRASIL            ] |  |                ( * ) Chincheta fijada                |  |
|  MONTO (S/):    [ 150,000.00                        ] |  |                                                      |  |
|  PRIORIDAD:     [ SI                              v ] |  +------------------------------------------------------+  |
|  CUI:           [ 2541890                           ] |  COORDENADA X:  [ -77.04285140                      (X)] |  |
|  NOMBRE CLIENTE:[ MUNICIPALIDAD METROPOLITANA LIMA  ] |  COORDENADA Y:  [ -12.08332150                      (X)] |  |
|  NÚMERO CARTA:  [ OF-2026-MML-001                   ] |  DEPARTAMENTO:  [ LIMA                              (X)] |  |
|  FEC. RECEPCION:[ 15/02/2026                      [v]]|  PROVINCIA:     [ LIMA                              (X)] |  |
|                                                       |  DISTRITO:      [ JESUS MARIA                       (X)] |  |
|  SUBIR CARTA (PDF): (*)                               |  EMPRESA COLABORADORA:                                     |  |
|  [ Seleccionar archivo ] Carta_MML_Oficio.pdf (12 MB) |  • Modo Estándar: [ TECHTRONIC (Central Magdalena)  (X)] |  |
|  [OK] Archivo PDF validado correctamente              |  • Modo Sin Zona: [ TECHTRONIC                       v ] |  |
+--------------------------------------------------------------------------------------------------------------------+
|                                                          [ Cancelar ]                   [ Registrar ]              |
+--------------------------------------------------------------------------------------------------------------------+
  Leyenda: (X) = Campo bloqueado de solo lectura (autocompletado).
```

### 6.2 Pop-up Modal Interactivo de Confirmación (`mdlConfirmacionExito`)

```text
+--------------------------------------------------------------------------+
|                                                                          |
|                                 ( V )                                    |
|                          [ CHECK VERDE ANIMADO ]                         |
|                                                                          |
|                     ¡REGISTRO DE EXPEDIENTE EXITOSO!                     |
|                                                                          |
|            Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016          |
|                                                                          |
|      El expediente ha sido registrado y la carta oficial PDF resguardada |
|      en el repositorio documental.                                       |
|                                                                          |
|                                [ OK ]                                    |
|                                                                          |
+--------------------------------------------------------------------------+
```

---

## 7. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Alta Estándar con Autocompletado por MDF
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Usuario autenticado con Permiso DB 285 en `/getItemplanMadre`.
* **Paso a Paso:**
  1. El Gestor ingresa los datos generales del proyecto y adjunta el archivo PDF de 12 MB.
  2. En el mapa interactivo, hace clic sobre la avenida Brasil (Jesús María).
  3. El sistema autocompleta coordenadas, distrito y bloquea el campo de EECC asignando `TECHTRONIC` por la central de cobertura.
  4. Presiona el botón `btnRegistrar`.
  5. El sistema valida la integridad de los datos, genera el código canónico `M-26-10-016` y guarda la carta en S3.
  6. Se despliega el pop-up modal con check verde: *"Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016"*.
  7. El Gestor presiona `btnOkPopup` y retorna a la bandeja `/banIMadre`.

### Caso de Uso 2: Alta Sin Restricción de Zona con Selección Libre de EECC
* **Actor:** Jefe de Ingeniería TDP (`ID 132`) o Soporte TI (`ID 149`).
* **Paso a Paso:**
  1. El Gestor accede a `/getItemplanMadre?zona=true`.
  2. Completa los metadatos y ubica la obra en el mapa.
  3. Constata que el campo de Empresa Colaboradora está activo como menú desplegable.
  4. Selecciona manualmente la contrata `COBRA PERU` por decisión estratégica.
  5. Presiona `btnRegistrar` y el expediente se crea asignado a dicha contrata.

### Caso de Uso 3: Bloqueo por Omitir Georreferenciación en Mapa
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El Gestor completa el formulario y adjunta el PDF pero olvida hacer clic en el mapa.
  2. Presiona `btnRegistrar`.
  3. El sistema intercepta el envío y emite la alerta `MSG-FIJ-668`: *"Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."*.
  4. El formulario permanece abierto resaltando el mapa para la acción del usuario.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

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
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema bloquea la persistencia
  Y emite el mensaje oficial "MSG-FIJ-670": "El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."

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

## 9. Matriz de Trazabilidad y Dependencias

| Elemento | Relación | Detalle y Código Asociado |
| :--- | :---: | :--- |
| **Épica Madre** | Contenedor | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Historia Antecesora** | Prerrequisito | `HU-FIJ-225` (Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre) |
| **Historia Sucesora** | Continuidad | `HU-FIJ-227` (Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos) |
| **Flujo de Negocio** | Origen | `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md)) |
| **Glosario del Dominio** | SSOT | [fija.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/fija.md) |
| **Reglas de Negocio** | SSOT | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-019`, `RN-FIJ-020` |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

1. **Gate 1: Bloqueo Estricto de Coordenadas Manuales:** El formulario impide cualquier ingreso directo por teclado en coordenadas, forzando la marcación satelital en Google Maps (`RN-FIJ-016`).
2. **Gate 2: Dinamismo de EECC según Modalidad de Ruta:** Si la URL carece de `?zona=true`, la contrata permanece bloqueada y autocompletada por la central; si incluye `?zona=true`, el control se transmuta a selector desplegable interactivo (`RN-FIJ-017`).
3. **Gate 3: Control Documental de Cartas:** Exige obligatoriamente el adjunto en formato PDF de hasta 40 MB, impidiendo el registro ante extensiones inválidas o ausencia de documento (`RN-FIJ-019`).
4. **Gate 4: Feedback Visual Inmediato:** Tras la persistencia, se despliega el pop-up modal interactivo con check verde mostrando el código canónico generado (`MSG-FIJ-667`), con retorno automático a `/banIMadre`.
