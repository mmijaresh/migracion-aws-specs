---
id: HU-FIJ-225
title: "Especificación Funcional: Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-225 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-225`  
> **Título:** Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** Ninguno (Capacidad inicial e independiente)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Consultar y filtrar el catálogo consolidado de expedientes macro de Itemplan Madre del proyecto Obras Públicas, visualizando su grilla oficial de 17 columnas con controles de paginación a 15 filas, búsqueda reactiva, exportación, acceso a las modalidades de alta y descarga directa de cartas oficiales en formato PDF desde la primera columna de la grilla,
* **Para:** Centralizar la auditoría técnica y administrativa de las obras públicas macro, supervisar la asignación de EECCs, elementos PEP, órdenes de compra y obras hijas vinculadas, garantizando una consulta eficiente previa al registro o edición de expedientes.

---

## 2. Contexto Operativo y Alcance de Negocio

El subproyecto de Obras Públicas administra intervenciones viales complejas, interferencias con entidades gubernamentales (MTC, ATU, Municipalidades, Gobiernos Regionales) y megaproyectos de expansión urbana. Para gobernar estos proyectos de gran envergadura, el sistema establece el concepto de **Itemplan Madre** (`M-AA-MM-XXX`), el cual actúa como paraguas administrativo y financiero.

La Bandeja de Registro de Itemplan Madre (`/banIMadre`) constituye la consola central de supervisión y gestión. Desde esta pantalla, el Gestor de Integratel puede inspeccionar la totalidad de expedientes registrados, filtrar por código, verificar qué empresa colaboradora está a cargo, revisar el código PEP y orden de compra, auditar el volumen de obras hijas asociadas, descargar la carta oficial de solicitud en formato PDF y navegar hacia los procesos de alta o edición de metadatos.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Despliegue de la consola principal `/banIMadre` con controles de cabecera y búsqueda por código canónico de Itemplan Madre.
  * Renderizado reactivo de la grilla principal con las 17 columnas oficiales estructuradas.
  * Paginador integrado configurado con valor predeterminado de 15 registros por página.
  * Buscador rápido cliente para filtrado dinámico en memoria sobre las 17 columnas de la grilla.
  * Herramientas utilitarias: botón de impresión optimizada, conmutador de pantalla completa y descarga de reportes.
  * Botones de navegación hacia las modalidades de registro de alta: alta estándar (`btnNuevoItemMadre`) y alta sin restricción de zona (`btnNuevoItemMadreSinZona`).
  * Columna de acciones con descarga directa de la carta oficial en PDF (`icnDescargarPdf`) y enlaces de navegación hacia edición de carta e inspección de hijos.
  * Notificación informativa `MSG-FIJ-663` en caso de que el expediente carezca de documento PDF adjunto.
  * Restricción estricta de acceso: exclusión total de empresas colaboradoras contratistas (EECC) bajo regla de segregación SoD (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * Formulario y procesamiento de alta de Itemplan Madre (cubierto en `HU-FIJ-226`).
  * Diálogo modal de edición de metadatos y reemplazo de PDF de cartas (cubierto en `HU-FIJ-227`).
  * Diálogo modal de desglose y auditoría de costos de obras hijas (cubierto en `HU-FIJ-227`).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`txt`, `btn`, `tbl`, `icn`, `bdg`, `cbo`, `spn`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `txtItemplanMadre` | Cuadro de Texto | No | Captura código de Itemplan Madre para búsqueda focalizada. Dispara `onKeyUp.enter` o clic en `btnConsultar`. | Formato canónico `M-AA-MM-XXX`. Si se ingresa un valor sintácticamente inválido, bloquea el envío y emite `MSG-FIJ-661`. |
| `btnConsultar` | Botón Primario | Sí | Dispara la búsqueda en el servidor. Evento `onClick`. | Activa el spinner de carga `spnCarga`. Si `txtItemplanMadre` está vacío, consulta el universo completo de obras según la jurisdicción del usuario. |
| `btnNuevoItemMadre` | Botón de Acción | Sí | Redirige al formulario de alta estándar (`/getItemplanMadre`). Evento `onClick`. | Navega hacia la pantalla de alta donde la EECC se autocompleta por la georreferenciación en mapa (cobertura MDF). |
| `btnNuevoItemMadreSinZona` | Botón de Acción | Sí | Redirige al formulario de alta sin restricción (`/getItemplanMadre?zona=true`). Evento `onClick`. | Navega hacia la pantalla de alta donde la EECC se selecciona libremente desde un menú desplegable. |
| `txtBuscar` | Cuadro de Texto | No | Filtrado reactivo en caliente del lado cliente. Evento `onInput`. | Filtra instantáneamente la grilla visible sin llamadas al servidor, evaluando cualquier coincidencia en las 17 columnas. |
| `cboPaginacion` | Selector Desplegable | Sí | Control del número de registros por página. Evento `onChange`. | Opciones: 15, 25, 50 y 100 filas. Fijo en `15 Filas` por defecto. |
| `btnImprimir` | Botón Utilitario | No | Genera vista para impresión física. Evento `onClick`. | Abre el diálogo nativo de impresión del navegador bajo estilos de impresión. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la vista a pantalla completa. Evento `onClick`. | Conmuta modo fullscreen reactivo sobre el contenedor principal de la grilla. |
| `btnDescargar` | Botón Utilitario | No | Exporta los datos a formato tabular (Excel/CSV). Evento `onClick`. | Descarga el conjunto de registros visibles con sus 17 columnas de datos. |
| `tblItemplanMadre` | Grilla DataTable | Sí | Presenta el catálogo de expedientes madre en 17 columnas oficiales. | Grilla reactiva con ordenamiento por cabecera de columna, filas alternadas y estados de carga. |
| `icnDescargarPdf` | Ícono en Fila | Sí | Inicia la descarga del PDF de la carta oficial adjunta. Evento `onClick`. | **Regla RN-FIJ-019:** Valida si el registro posee archivo PDF. Si no posee, emite `MSG-FIJ-663`. Si posee, descarga el archivo `Carta_[ITEMPLAN_MADRE].pdf`. |
| `icnEditarCarta` | Ícono en Fila | Sí | Abre el modal de edición de metadatos de la carta. Evento `onClick`. | Dispara la apertura del diálogo modal de actualización (delegado a `HU-FIJ-227`). |
| `icnVerHijos` | Ícono en Fila | Sí | Abre el modal de inspección de obras hijas. Evento `onClick`. | Dispara la apertura del diálogo modal de desglose de Itemplan Hijos (delegado a `HU-FIJ-227`). |
| `bdgPrioridad` | Badge de Estado | No | Indicador visual de prioridad presupuestal. | Resaltado condicional: `SI` o `NO`. |
| `bdgEstado` | Badge de Estado | No | Indicador del ciclo de vida del expediente. | Muestra el estado operativo (`Registrado`, `Diseño`, `Terminado`, etc.). |
| `spnCarga` | Spinner de Progreso | No | Indicador visual de petición asíncrona. | Se muestra activo mientras se recuperan los datos desde el servidor. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con credenciales vigentes y perfil habilitado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente se emite `HTTP 403 Forbidden`.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** Toda petición debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso DB `285` gobierna la pantalla. Las empresas colaboradoras contratistas (`TERRITORIO_INGENIERIA_CONTRATAS`, ID `127`) tienen prohibido el acceso a la bandeja `/banIMadre` bajo la política de Segregación de Funciones (SoD). El módulo es operado de forma exclusiva por gestores TDP/Integratel.
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Toda consulta, filtro y descarga de archivos PDF debe registrarse inmutablemente en bitácora: usuario del Gestor TDP, dirección IP, fecha/hora oficial UTC y código del expediente consultado.
* **`RN-FIJ-019` (Integridad y Restricciones de Cartas PDF):** La descarga de cartas oficiales se realiza exclusivamente desde el repositorio documental seguro. Si el expediente consultado carece de documento digital adjunto, el sistema suspende la descarga y despliega la notificación `MSG-FIJ-663`.
* **`RN-FIJ-020` (Parámetros Fijos y Nomenclatura Canónica):** En la grilla, la columna `PROYECTO` muestra inmutablemente el valor `OBRAS PUBLICAS`. Los códigos de Itemplan Madre deben cumplir estrictamente la estructura canónica `M-AA-MM-XXX`.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-661` | Advertencia | *"El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."* | El usuario ingresa un código con caracteres inválidos o formato no conforme en el campo `txtItemplanMadre`. |
| `MSG-FIJ-662` | Informativo | *"No se encontraron expedientes de Itemplan Madre para el código consultado."* | La búsqueda en base de datos no retorna registros coincidentes para el criterio de búsqueda. |
| `MSG-FIJ-663` | Advertencia | *"SIN PDF PARA DESCARGAR"* | El Gestor TDP hace clic en el ícono de descarga de carta PDF en un expediente que no tiene archivo adjunto. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT durante la permanencia en la bandeja. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso de un perfil no autorizado o contratista excluida (EECC). |

---

## 5. Flujo Operativo Funcional

El siguiente diagrama modela la lógica de navegación y consulta en la bandeja principal de registros:

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor de Integratel accede a /banIMadre"]) --> AuthCheck{"¿Usuario posee Permiso DB 285?"}
    
    AuthCheck -- No --> DenyAccess["Mostrar alerta MSG-FIJ-692: Acceso denegado"]
    DenyAccess --> EndDenied(["🔴 Fin: Acceso denegado"])
    
    AuthCheck -- Sí --> LoadGrid["Cargar bandeja principal y consultar expedientes"]
    LoadGrid --> RenderGrid["Renderizar grilla de 17 columnas con paginación a 15 filas"]
    
    RenderGrid --> ActionChoice{"¿Qué acción ejecuta el Gestor TDP?"}
    
    ActionChoice -- "Buscar por código específico" --> InputCode["Ingresar código en txtItemplanMadre"]
    InputCode --> ValidateFormat{"¿Formato canónico válido? (RN-FIJ-020)"}
    
    ValidateFormat -- No --> AlertInvalid["Mostrar alerta MSG-FIJ-661: Formato inválido"]
    AlertInvalid --> InputCode
    
    ValidateFormat -- Sí --> ExecuteFilter["Clic en btnConsultar o Enter"]
    ExecuteFilter --> QueryData{"¿Existen registros coincidentes?"}
    
    QueryData -- No --> EmptyResult["Mostrar mensaje MSG-FIJ-662: No se encontraron expedientes"]
    EmptyResult --> RenderGrid
    
    QueryData -- Sí --> UpdateGrid["Actualizar grilla con el expediente filtrado"]
    UpdateGrid --> ActionChoice
    
    ActionChoice -- "Descargar carta PDF" --> ClickPdf["Clic en icnDescargarPdf de la fila"]
    ClickPdf --> CheckHasPdf{"¿Expediente cuenta con PDF adjunto? (RN-FIJ-019)"}
    
    CheckHasPdf -- No --> AlertNoPdf["Mostrar alerta MSG-FIJ-663: SIN PDF PARA DESCARGAR"]
    AlertNoPdf --> ActionChoice
    
    CheckHasPdf -- Sí --> DownloadFile["Descargar archivo Carta_M-AA-MM-XXX.pdf"]
    DownloadFile --> AuditLog["Registrar evento de auditoría en bitácora (RN-FIJ-002)"]
    AuditLog --> ActionChoice
    
    ActionChoice -- "Alta Estándar" --> NavAltaStd["Clic en btnNuevoItemMadre"]
    NavAltaStd --> GoAltaStd["Navegar a /getItemplanMadre (HU-FIJ-226)"]
    GoAltaStd --> EndFlow(["🟢 Fin: Redirección a formulario"])
    
    ActionChoice -- "Alta Sin Restricción Zona" --> NavAltaSinZona["Clic en btnNuevoItemMadreSinZona"]
    NavAltaSinZona --> GoAltaSinZona["Navegar a /getItemplanMadre?zona=true (HU-FIJ-226)"]
    GoAltaSinZona --> EndFlow
```

---

## 6. Prototipos de Pantalla y Estados UI (To-Be)

### 6.1 Bandeja Principal de Registros de Itemplan Madre (`tblItemplanMadre`)

```text
+----------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA DE REGISTRO ITEMPLAN MADRE                                                                                                                 |
+----------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                                    |
|  ITEMPLAN MADRE: [ M-26-10-016       ]   [ CONSULTAR ]   [ + Nuevo ItemPlan Madre ]   [ + Nuevo ItemPlan Madre (Sin Rest. Zona) ]                  |
|                                                                                                                                                    |
|  Buscar registros: [                    ]          Mostrar: [ 15 Filas v ]               [ Imprimir ]  [ Pantalla Completa ]  [ Descargar Excel ]  |
+----------------------------------------------------------------------------------------------------------------------------------------------------+
| ACCIONES | ITEMPLAN MADRE | CUI     | HIJOS | NOMBRE PLAN                | PEP         | PROYECTO       | SUB PROYECTO | PRIORIDAD | MONTO (S/) | ...
+----------+----------------+---------+-------+----------------------------+-------------+----------------+--------------+-----------+------------+-----
| [v][E][H]| M-26-10-016    | 2498120 |   4   | REUBICACION REDES J. PRADO | P/26/1001/01| OBRAS PUBLICAS | MUNICIPALID. | [ SI ]    | 450,000.00 | ...
| [v][E][H]| M-26-10-017    | 2498121 |   2   | INTERFERENCIA METRO LINEA 2| P/26/1002/01| OBRAS PUBLICAS | GOBIERNOS R. | [ NO ]    | 180,000.00 | ...
| [v][E][H]| M-26-10-018    | 2498122 |   6   | EXPANSION FIBRA VILLA SALV.| P/26/1003/01| OBRAS PUBLICAS | MUNICIPALID. | [ SI ]    | 890,500.00 | ...
+----------------------------------------------------------------------------------------------------------------------------------------------------+
| Mostrando 1 a 3 de 3 registros                                                                          Página [ < ]  1  [ > ]                     |
+----------------------------------------------------------------------------------------------------------------------------------------------------+
  Leyenda de Acciones en Fila:
  [v] = Descargar PDF de Carta Oficial (icnDescargarPdf)
  [E] = Editar metadatos de la carta (icnEditarCarta - HU-FIJ-227)
  [H] = Ver Itemplan Hijos asociados (icnVerHijos - HU-FIJ-227)
```

### 6.2 Estado de Alerta por Expediente sin PDF (`MSG-FIJ-663`)

```text
+--------------------------------------------------------------------------+
|  [!] Advertencia: SIN PDF PARA DESCARGAR (MSG-FIJ-663)                   |
|  El expediente M-26-10-019 no cuenta con carta oficial adjunta.          |
+--------------------------------------------------------------------------+
```

---

## 7. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Consulta General y Paginación
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Usuario autenticado con Permiso DB 285.
* **Paso a Paso:**
  1. El Gestor accede a la ruta `/banIMadre`.
  2. El sistema recupera automáticamente el listado de obras públicas asignadas a su demarcación.
  3. La grilla presenta las 17 columnas con formato estandarizado y 15 filas por página.
  4. El usuario interactúa con el paginador para examinar registros posteriores.

### Caso de Uso 2: Búsqueda Focalizada por Código Canónico
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. En el campo `txtItemplanMadre`, el Gestor digita `M-26-10-016`.
  2. Presiona el botón `btnConsultar` o la tecla Enter.
  3. El sistema valida la sintaxis y consulta la base de datos.
  4. La grilla se refresca exhibiendo de forma exclusiva el expediente coincidente con su indicador de obras hijas.

### Caso de Uso 3: Descarga de Carta Oficial en PDF
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. En la primera columna de la grilla, el Gestor presiona el ícono `icnDescargarPdf`.
  2. El sistema verifica que el expediente tenga un documento PDF asociado.
  3. Solicita la descarga segura y el navegador guarda localmente el archivo `Carta_M-26-10-016.pdf`.
  4. El acceso queda registrado en la bitácora de auditoría.

### Caso de Uso 4: Intento de Descarga en Registro sin PDF
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El Gestor presiona `icnDescargarPdf` sobre un registro histórico que no posee carta digitalizada.
  2. El sistema detecta la ausencia del archivo.
  3. Se detiene el proceso y se emite la advertencia `MSG-FIJ-663`: *"SIN PDF PARA DESCARGAR"*.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-225 @smoke @happy_path
Escenario: Carga inicial exitosa de la bandeja principal con grilla de 17 columnas
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 285 y scope "fija:registro_itemplan_madre:read"
  Cuando navega a la ruta de la bandeja "/banIMadre"
  Entonces el sistema consulta al microservicio backend y renderiza la grilla de datos
  Y despliega las 17 columnas oficiales: Acciones, ITEMPLAN MADRE, CUI, ITEMPLAN HIJOS, NOMBRE PLAN, PEP, PROYECTO, SUB PROYECTO, PRIORIDAD, MONTO, SOLICITUD, ORDEN DE COMPRA, EECC, ENCARGADO, NÚMERO DE CARTA, FECHA DE RECEPCIÓN y ESTADO
  Y la columna PROYECTO muestra el valor fijo "OBRAS PUBLICAS"
  Y el paginador se inicializa con el valor predeterminado de 15 filas por página
  Y se visualizan los botones de alta "Nuevo ItemPlan Madre" y "Nuevo ItemPlan Madre (Sin Rest. Zona)"

@HU-FIJ-225 @happy_path @filter
Escenario: Filtrado exitoso por código canónico de Itemplan Madre
  Dado que el Gestor de Integratel se encuentra en la bandeja "/banIMadre"
  Cuando ingresa el código canónico "M-26-10-016" en el campo "txtItemplanMadre" y presiona "btnConsultar"
  Entonces el sistema ejecuta la consulta filtrada en base de datos
  Y renderiza únicamente el registro correspondiente al expediente "M-26-10-016"
  Y muestra la cantidad exacta de obras hijas vinculadas en el badge correspondiente

@HU-FIJ-225 @happy_path @download_pdf
Escenario: Descarga exitosa de carta oficial en PDF desde la grilla
  Dado que un expediente de la grilla cuenta con una carta PDF cargada previamente
  Cuando el Gestor presiona el ícono "icnDescargarPdf" en la columna Acciones
  Entonces el sistema solicita la descarga segura del documento almacenado en S3
  Y el navegador descarga el archivo oficial con la denominación "Carta_M-26-10-016.pdf"

@HU-FIJ-225 @negative @no_pdf
Escenario: Advertencia al intentar descargar carta de expediente sin PDF adjunto
  Dado que un expediente de la grilla no cuenta con archivo PDF de carta asociado
  Cuando el Gestor presiona el ícono "icnDescargarPdf" de dicha fila
  Entonces el sistema interrumpe la solicitud de descarga
  Y despliega la notificación de advertencia oficial "MSG-FIJ-663": "SIN PDF PARA DESCARGAR"

@HU-FIJ-225 @negative @validation
Escenario: Validación de sintaxis en el código de Itemplan Madre
  Dado que el Gestor ingresa un valor con formato no canónico como "ITEM-999" en "txtItemplanMadre"
  Cuando presiona el botón "btnConsultar" o pulsa Enter
  Entonces el sistema bloquea la ejecución de la consulta al servidor
  Y despliega la notificación de advertencia "MSG-FIJ-661": "El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."

@HU-FIJ-225 @negative @not_found
Escenario: Búsqueda sin registros coincidentes en base de datos
  Dado que el Gestor consulta un código de Itemplan Madre canónico válido "M-26-12-999" que no existe en el sistema
  Cuando presiona el botón "btnConsultar"
  Entonces el microservicio retorna una respuesta vacía
  Y la grilla muestra el mensaje informativo "MSG-FIJ-662": "No se encontraron expedientes de Itemplan Madre para el código consultado."

@HU-FIJ-225 @security @forbidden
Escenario: Bloqueo de acceso por exclusión de perfil de Contratista (EECC)
  Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a la ruta "/banIMadre"
  Cuando el sistema evalúa los permisos de acceso del usuario
  Entonces deniega el acceso aplicando la política de Segregación de Funciones (SoD) y RN-FIJ-001
  Y retorna el error HTTP 403 Forbidden impidiendo la visualización de la bandeja
```

---

## 9. Matriz de Trazabilidad y Dependencias

| Elemento | Relación | Detalle y Código Asociado |
| :--- | :---: | :--- |
| **Épica Madre** | Contenedor | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Historia Hija 2** | Sucesora | `HU-FIJ-226` (Registro y Alta de Itemplan Madre con / sin Restricción de Zona) |
| **Historia Hija 3** | Sucesora | `HU-FIJ-227` (Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos) |
| **Flujo de Negocio** | Origen | `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md)) |
| **Glosario del Dominio** | SSOT | [fija.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/fija.md) |
| **Reglas de Negocio** | SSOT | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-019`, `RN-FIJ-020` |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

1. **Gate 1: Estricto Cumplimiento de las 17 Columnas Oficiales:** La grilla renderiza la totalidad de columnas requeridas en el orden formal establecido, mostrando `OBRAS PUBLICAS` inmutablemente en la columna Proyecto.
2. **Gate 2: Validación Reactiva de Nomenclatura Canónica:** El campo de filtro no permite caracteres extraños y restringe la búsqueda al formato canónico `M-AA-MM-XXX`, emitiendo `MSG-FIJ-661` ante sintaxis no conforme.
3. **Gate 3: Control Seguro de Cartas PDF:** La acción de descarga valida la existencia de la carta en el repositorio documental emitiendo `MSG-FIJ-663` en caso de ausencia, o descargando el archivo sin exponer rutas internas del servidor.
4. **Gate 4: Segregación SoD:** Las contratas colaboradoras tienen vedado el acceso a la consola, asegurando que la gestión macro permanezca bajo control exclusivo del Gestor TDP.
