---
id: HU-FIJ-231
title: "Especificación Funcional: Carga Automática y Consulta de ItemPlan Madre para Validación Técnica"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-231 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-231`  
> **Título:** Carga Automática y Consulta de ItemPlan Madre para Validación Técnica  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI` ([bandeja_validacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** Ninguno (Punto de entrada de evaluación técnica para obras públicas macro)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Acceder a la bandeja de validación técnica `/banIMadreVali` para visualizar automáticamente todos los ItemPlan Madre que se encuentran en fase de diseño con hijos en estado "Diseño Ejecutado", disponiendo de filtro puntual por código maestro (`M-AA-MM-XXX`), paginación a 15 filas, controles utilitarios y acceso al modal de evaluación mediante el ícono de organigrama `Ver ItemPlan Hijos`,
* **Para:** Identificar de forma inmediata y proactiva las obras públicas macro que requieren dictamen técnico de viabilidad constructiva e ingeniería, agilizando el flujo de trabajo previo al compromiso de órdenes de compra.

---

## 2. Contexto Operativo y Alcance de Negocio

En el ciclo de vida de los proyectos de Obras Públicas, la fase de validación técnica es el control de calidad donde Telefónica y su equipo de ingeniería certifican que los diseños de campo elaborados por las contratas colaboradoras son viables, seguros y cumplen con la normativa técnica antes de generar compromisos contractuales u órdenes de compra de obra.

La bandeja `/banIMadreVali` actúa como la consola centralizada de trabajo para este proceso. A diferencia de las bandejas que requieren selección manual obligatoria de filtros para mostrar datos, esta bandeja ejecuta una **carga inicial automática (autoLoad)** al ingresar, recuperando de inmediato todas aquellas obras macro que se encuentran en fase de diseño y cuyos expedientes hijos han completado el diseño físico de campo ("Diseño Ejecutado").

Desde esta pantalla, el Gestor de Integratel visualiza una grilla estandarizada de 14 columnas con toda la información clave del expediente macro y puede accionar el ícono de organigrama `Ver ItemPlan Hijos` en la primera columna para iniciar la evaluación técnica bipartita por frentes (`HU-FIJ-232`).

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Acceso seguro a la ruta `/banIMadreVali` gobernado por perfiles autorizados y scope de lectura.
  * Carga inicial automática de expedientes macro en fase de diseño con obras hijas en "Diseño Ejecutado".
  * Despliegue de la grilla de datos estructurada en 14 columnas oficiales.
  * Columna 1 con ícono de organigrama `icnVerHijos` ("Ver ItemPlan Hijos") para apertura del modal de evaluación.
  * Campo de búsqueda puntual por código canónico de ItemPlan Madre (`txtItemplanMadre`) y botón de consulta (`btnConsultar`).
  * Buscador rápido del lado cliente (`txtBuscar`) para filtrado instantáneo en caliente sobre las 14 columnas.
  * Paginador reactivo predeterminado a 15 filas con selectores de tamaño de página (15, 25, 50, 100).
  * Botones utilitarios de impresión, pantalla completa y exportación estructurada.
  * Exclusión total y bloqueo de acceso a empresas colaboradoras contratistas (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * La emisión de dictámenes de Aprobación o Rechazo por frentes de Diseño y Operación (delegado a `HU-FIJ-232`).
  * La gestión de subsanación de observaciones por parte de contratas en la bandeja de observaciones (`banIMadreObs`).
  * El cierre formal de validación y generación automática dual de Solicitudes de Orden de Compra ante SAP ERP (delegado a `HU-FIJ-233`).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`txt`, `btn`, `tbl`, `icn`, `bdg`, `cbo`, `pnl`, `spn`).

### 3.1 Matriz de Componentes y Controles UI

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `pnlFiltroCabecera` | Panel / Contenedor | Sí | Agrupa los controles de búsqueda focalizada superior. | Contenedor responsivo superior. |
| `txtItemplanMadre` | Cuadro de Texto | No | Captura el código canónico de la obra macro (`M-AA-MM-XXX`). Evento `onKeyUp.enter` o clic en consultar. | Alfanumérico opcional. Si está vacío al consultar, recupera la totalidad de pendientes. |
| `btnConsultar` | Botón Primario | Sí | Dispara la búsqueda filtrada en servidor. Evento `onClick`. | Activa spinner de carga `spnCarga` y refresca reactivamente la grilla. |
| `txtBuscar` | Cuadro de Texto | No | Filtrado en tiempo real sobre los datos visibles en cliente. Evento `onInput`. | Filtra reactivamente en memoria del navegador sin peticiones HTTP adicionales. |
| `cboPaginacion` | Selector Desplegable | Sí | Control del número de filas visibles por página. Evento `onChange`. | Fijo por defecto en 15 filas. Opciones: 15, 25, 50 y 100 registros. |
| `btnImprimir` | Botón Utilitario | No | Genera vista optimizada para impresión física o PDF. Evento `onClick`. | Invoca el diálogo nativo de impresión del navegador con estilos optimizados. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Amplía el contenedor de la grilla a pantalla completa para facilitar la lectura. |
| `btnDescargar` | Botón Utilitario | No | Exporta los registros cargados a formato estructurado Excel/CSV. Evento `onClick`. | Descarga local del archivo con las 14 columnas completas. |
| `tblItemplanMadreVali` | Grilla DataTable | Sí | Despliega los expedientes macro en sus 14 columnas oficiales. | Carga automática inicial. Permite ordenamiento por columnas y badges visuales. |
| `icnVerHijos` | Ícono de Acción | Sí | Ubicado en la Columna 1 ("Acciones"). Dispara la apertura del modal de evaluación de hijos. Evento `onClick`. | Transmite el código del Itemplan Madre y abre el modal especializado (`HU-FIJ-232`). |
| `bdgPrioridad` | Badge de Estado | Sí | Exhibe la criticidad institucional de la obra pública macro. | Muestra condicionalmente `SI` o `NO` con distinción semántica de color. |
| `spnCarga` | Spinner de Progreso | No | Indicador visual de comunicación asíncrona con el servidor. | Visible durante la carga inicial y el refresco de consultas. |

### 3.2 Columnas Oficiales de la Grilla Principal (14 Columnas)

| N° | Columna | Formato / Tipo | Descripción Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | **Acciones** | Ícono de Organigrama | Ícono interactivo `Ver ItemPlan Hijos` (`icnVerHijos`) que abre el modal de evaluación. |
| **2** | **`ITEMPLAN MADRE`** | Alfanumérico | Código identificador único del expediente maestro (`M-AA-MM-XXX`). |
| **3** | **`ITEMPLAN HIJOS`** | Numérico Entero | Cantidad total de tramos o proyectos hijos vinculados. |
| **4** | **`NOMBRE`** | Texto | Denominación formal descriptiva del proyecto de obra pública. |
| **5** | **`PROYECTO`** | Texto Fijo | Inmutablemente `OBRAS PUBLICAS` (`RN-FIJ-020`). |
| **6** | **`SUB PROYECTO`** | Texto | Tipología específica (ej: `MUNICIPALIDADES`, `INTERFERENCIAS`, `LINEA 2`). |
| **7** | **`PRIORIDAD`** | Badge (`SI` / `NO`) | Indicador de alta prioridad institucional. |
| **8** | **`MONTO`** | Moneda (`S/`) | Presupuesto referencial total asignado a la obra macro. |
| **9** | **`SOLICITUD`** | Alfanumérico | Código de la solicitud de habilitación presupuestal asociada. |
| **10** | **`ORDEN DE COMPRA`** | Alfanumérico | Número de la Orden de Compra previa o principal registrada (si aplica). |
| **11** | **`EECC`** | Texto | Empresa Colaboradora (contratista) asignada a la ejecución. |
| **12** | **`ENCARGADO`** | Texto | Supervisor técnico o Gestor TDP responsable del proyecto. |
| **13** | **`NÚMERO DE CARTA`** | Texto | Número del oficio o documento remitido por la entidad pública solicitante. |
| **14** | **`FECHA DE RECEPCIÓN`** | Fecha (`DD/MM/YYYY`) | Fecha formal en que se recepcionó el expediente en la compañía. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con credenciales vigentes y perfiles oficiales autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente, el sistema bloquea el acceso emitiendo error de autorización.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** Toda petición de consulta exige portar token de autenticación íntegro y vigente con claims de red Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso oficial `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299` gobierna el módulo. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso a la bandeja evaluadora `/banIMadreVali` bajo política de segregación de funciones (SoD). Su circuito de subsanación se realiza exclusivamente en `banIMadreObs`.
* **`RN-FIJ-002` (Trazabilidad y Auditoría de Acceso):** Toda consulta y acceso al módulo registra en la bitácora inmutable de auditoría el usuario consultante, marca temporal oficial UTC y filtros aplicados.
* **`RN-FIJ-015` (Condición de Ingreso Automática a la Bandeja):** La bandeja lista automáticamente al cargar la pantalla aquellos ItemPlan Madre en fase de diseño cuyos Itemplan hijos se encuentran en estado `Diseño Ejecutado`.
* **`RN-FIJ-016` (Persistencia en Bandeja ante Rechazos):** Un ItemPlan Madre no se retira de la bandeja si recibe un dictamen de rechazo en Diseño u Operación en sus tramos hijos; permanece visible para permitir reevaluaciones tras la subsanación de la EECC.
* **`RN-FIJ-020` (Parámetros Fijos y Nomenclatura Canónica):** La columna `PROYECTO` muestra inmutablemente el valor literal `OBRAS PUBLICAS` y el código maestro cumple la estructura canónica `M-AA-MM-XXX`.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Operador |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-681` | Error | *"Hubo problemas al mostrar datos solicitados"* | Falla de conexión o error interno del servidor al consultar la bandeja de validación. | Reintentar la consulta o contactar a soporte si el problema persiste. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración o invalidez de las credenciales de sesión activa. | Reautenticarse en el portal corporativo. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso sin contar con el perfil o scope autorizado. | Solicitar atribuciones al Administrador del Dominio. |

---

## 5. Diagrama de Flujo de Proceso y Transiciones (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor de Integratel accede a /banIMadreVali"]) --> CheckPermiso{"¿Cuenta con Permiso 299 y scope fija:read?"}
    
    CheckPermiso -- No --> DenyAccess["🔴 Mostrar Error 403 y Redireccionar a Inicio (MSG-FIJ-692)"]
    DenyAccess --> EndDeny(["🔴 Fin: Acceso Denegado"])
    
    CheckPermiso -- Sí --> AutoQuery["Ejecutar consulta automática inicial al backend (autoLoad)"]
    AutoQuery --> QueryResult{"¿Respuesta HTTP 200 exitosa?"}
    
    QueryResult -- No --> ShowError681["🔴 Mostrar Alerta de Error: 'Hubo problemas al mostrar datos...' (MSG-FIJ-681)"]
    ShowError681 --> EndError(["🔴 Fin: Error de Consulta"])
    
    QueryResult -- Sí --> RenderGrid["Renderizar Grilla tblItemplanMadreVali con 14 columnas oficiales"]
    RenderGrid --> DisplayRows["Mostrar ItemPlan Madre en fase de diseño con hijos en 'Diseño Ejecutado'"]
    DisplayRows --> PageSetup["Aplicar paginación fija a 15 registros por página"]
    
    PageSetup --> UserAction{"¿Qué acción realiza el Gestor en la bandeja?"}
    
    %% Acción 1: Búsqueda focalizada
    UserAction -- "Ingresar código en txtItemplanMadre y presionar Consultar" --> ExecuteFilter["Filtrar en backend por coincidencia exacta de código"]
    ExecuteFilter --> RenderGrid
    
    %% Acción 2: Filtrado rápido en cliente
    UserAction -- "Escribir en txtBuscar" --> ClientSearch["Filtrar instantáneamente en caliente sobre columnas visibles"]
    ClientSearch --> UserAction
    
    %% Acción 3: Controles utilitarios
    UserAction -- "Clic en Imprimir / Fullscreen / Descargar" --> ExecUtil["Disparar utilidad seleccionada (Print CSS / Pantalla completa / Excel)"]
    ExecUtil --> UserAction
    
    %% Acción 4: Abrir evaluación de hijos
    UserAction -- "Clic en ícono de organigrama icnVerHijos en Columna 1" --> OpenModalHijos["Capturar código de Itemplan Madre y abrir modal de evaluación"]
    OpenModalHijos --> DelegateHU232["🟢 Transición hacia HU-FIJ-232: Evaluación Bipartita por Frentes"]
    DelegateHU232 --> EndFlow(["🟢 Fin de Acción de Consulta"])
```

---

## 6. Mockups Estructurados y Especificación de Experiencia de Usuario (UI/UX)

```text
+--------------------------------------------------------------------------------------------------------------------+
|  HUBLEAN > OBRAS PÚBLICAS > BANDEJA DE VALIDACIÓN DE ITEMPLAN MADRE                                               |
+--------------------------------------------------------------------------------------------------------------------+
|                                                                                                                    |
|  [ Panel de Filtros Superiores ]                                                                                   |
|  ITEMPLAN MADRE: [ M-26-10-016                ]    [ CONSULTAR ]                                                   |
|                                                                                                                    |
|  ----------------------------------------------------------------------------------------------------------------  |
|  Mostrar [ 15 Filas |v]   [ Imprimir ] [ Pantalla Completa ] [ Descargar ]        Buscar: [                      ]  |
|  ----------------------------------------------------------------------------------------------------------------  |
|                                                                                                                    |
|  +----+--------------+-------+--------------------+----------------+---------------+-----------+--------+--------+ |
|  |Acc | ITEMPLAN MAD | HIJOS | NOMBRE             | PROYECTO       | SUB PROYECTO  | PRIORIDAD | MONTO  | ...    | |
|  +----+--------------+-------+--------------------+----------------+---------------+-----------+--------+--------+ |
|  | [o]| M-26-10-016  |   3   | AV. JAVIER PRADO   | OBRAS PUBLICAS | INTERFERENCIA | [  SI  ]  | S/ 150K| ...    | |
|  | [o]| M-26-10-022  |   1   | BYPASS FAUCETT     | OBRAS PUBLICAS | MUNICIPALIDAD | [  NO  ]  | S/  80K| ...    | |
|  | [o]| M-26-10-025  |   4   | LINEA 2 METRO T-1  | OBRAS PUBLICAS | METRO LIMA    | [  SI  ]  | S/ 320K| ...    | |
|  +----+--------------+-------+--------------------+----------------+---------------+-----------+--------+--------+ |
|  Mostrando 1 a 3 de 3 registros                                             [Primero] [Anterior] [1] [Siguiente]   |
+--------------------------------------------------------------------------------------------------------------------+
Leyenda de Acciones: [o] = Ícono de Organigrama "Ver ItemPlan Hijos" (Abre modal de evaluación HU-FIJ-232)
```

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-231 @smoke @happy_path @auto_load
Característica: Carga Automática y Consulta de ItemPlan Madre para Validación Técnica

  Escenario: Carga inicial automática de expedientes pendientes de validación técnica
    Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 299 y scope "fija:validacion_itemplan_madre:read"
    Cuando accede a la ruta de la bandeja "/banIMadreVali"
    Entonces el sistema ejecuta la consulta automática inicial sin requerir interacción previa del usuario
    Y renderiza la grilla de datos mostrando los ItemPlan Madre en fase de diseño con hijos en estado "Diseño Ejecutado"
    Y la tabla despliega sus 14 columnas oficiales: Acciones, ITEMPLAN MADRE, ITEMPLAN HIJOS, NOMBRE, PROYECTO, SUB PROYECTO, PRIORIDAD, MONTO, SOLICITUD, ORDEN DE COMPRA, EECC, ENCARGADO, NÚMERO DE CARTA y FECHA DE RECEPCIÓN
    Y la primera columna muestra el ícono interactivo de organigrama "Ver ItemPlan Hijos"
    Y el paginador fija la visualización en 15 registros por página

  @happy_path @filter
  Escenario: Filtrado puntual por código canónico de ItemPlan Madre
    Dado que el Gestor se encuentra en la bandeja "/banIMadreVali"
    Cuando ingresa el código "M-26-10-016" en el campo "txtItemplanMadre" y presiona el botón "btnConsultar"
    Entonces el microservicio backend retorna exclusivamente el expediente coincidente
    Y la grilla actualiza sus filas mostrando únicamente la obra "M-26-10-016" con su conteo de hijos y metadatos asociados

  @happy_path @open_modal_hijos
  Escenario: Apertura del modal de hijos mediante ícono de organigrama
    Dado que el Gestor visualiza un expediente en la grilla principal
    Cuando presiona el ícono de organigrama "icnVerHijos" en la columna Acciones
    Entonces el sistema captura el código de la obra madre
    Y abre el diálogo modal "mdlItemplanHijos" ("ITEMPLAN HIJOS DEL ITEMPLAN MADRE") para iniciar la evaluación técnica

  @negative @error_consulta
  Escenario: Manejo de error ante fallo de comunicación con el backend
    Dado que ocurre una indisponibilidad temporal en el microservicio backend al consultar la bandeja
    Cuando el componente intenta cargar la grilla
    Entonces el sistema captura la excepción
    Y despliega la alerta de error oficial "MSG-FIJ-681": "Hubo problemas al mostrar datos solicitados"

  @security @forbidden
  Escenario: Bloqueo de acceso por segregación de funciones a Empresa Colaboradora (EECC)
    Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/banIMadreVali"
    Cuando el interceptor de seguridad evalúa los permisos del token JWT
    Entonces deniega el acceso aplicando la política SoD y RN-FIJ-001
    Y retorna el error HTTP 403 Forbidden impidiendo la visualización de la bandeja evaluadora
```

---

## 8. Casos Extremos, Manejo de Errores y Validaciones

1. **Bandeja sin expedientes en evaluación:** Si no existen obras macro con hijos en "Diseño Ejecutado", la grilla despliega un estado vacío informativo (*"No se encontraron obras pendientes de validación técnica"*), sin arrojar errores.
2. **Latencia prolongada en consulta SQL:** El cliente frontend aplica timeout reactivo de 8 segundos. Si la consulta supera este umbral, cancela la petición y presenta la notificación `MSG-FIJ-681` invitando a reintentar.
3. **Paginación dinámica y retención de filtros:** Al alternar el selector de páginas o cambiar la cantidad de filas (ej: a 50 filas), el componente preserva el filtro aplicado en `txtItemplanMadre`.
4. **Resguardo de caracteres especiales en búsqueda:** El input `txtItemplanMadre` sanitiza espacios en blanco innecesarios y convierte caracteres a mayúsculas automáticamente antes de enviar la petición.

---

## 9. Matriz de Trazabilidad Funcional y Dependencias

| Capacidad Operativa | Historia / Módulo | Dependencia / Interacción |
| :--- | :--- | :--- |
| **Alta y Tramos Hijos** | `HU-FIJ-226` / `HU-FIJ-227` | Origen de los datos. Registra la obra macro y crea los tramos hijos que derivan a diseño de campo. |
| **Bandeja de Validación** | `HU-FIJ-231` | **(Historia Actual)** Consola de consulta y carga automática de expedientes con hijos en "Diseño Ejecutado". |
| **Evaluación por Frentes** | `HU-FIJ-232` | Desplegada desde `icnVerHijos`. Realiza la evaluación técnica en Diseño y Operación. |
| **Cierre y Emisión Dual OC** | `HU-FIJ-233` | Cierre al alcanzar el 100% de aprobación y disparo de Solicitudes de OC ante SAP ERP. |

---

## 10. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Analista Funcional CoE | Versión oficial detallada de especificación funcional para la microhistoria `HU-FIJ-231` según estándar Docs-as-Code. |
