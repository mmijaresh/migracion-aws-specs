---
id: HU-SIT-002
title: "Especificación Funcional: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)"
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-002 -- Especificación Funcional: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Módulo:** Códigos Únicos (`/uniquecodes/{codigo_unico}`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se sincroniza y homologa formalmente la taxonomía del rol de usuario en la declaración funcional acorde a los roles operativos del sistema (`Operaciones`, `Administrador`, `Planning`, `Legal`, `Implementador`, `Contratista (EECC)`) y la capacidad habilitante `"Visualizar Codigo Unico"`. Resto de secciones preservadas íntegramente.

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y navegación por pestañas](#22-solución-funcional-y-navegación-por-pestañas)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Operaciones`, `Administrador`, `Planning`, `Legal`, `Implementador` o `Contratista (EECC)` que cuente con la capacidad oficial `"Visualizar Codigo Unico"`  
**Quiero** Acceder a la ficha de información detallada de una estación específica desde la grilla de Códigos Únicos mediante la acción "Ver Detalle", navegando de forma reactiva entre las pestañas de Información Básica, Torre, Propietario / Infraestructura y Actividades  
**Para** Auditar y validar los atributos técnicos maestros, especificaciones del soporte estructural, condiciones contractuales e historial de intervenciones del sitio en modo solo lectura, garantizando la integridad de la información antes de planificar intervenciones u órdenes de trabajo.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En la operación diaria de telecomunicaciones (*Sites Inventory / Plan de Obras*), los gestores de operaciones e implementación requieren auditar frecuentemente la información consolidada de un sitio registrado para verificar su condición operativa, titularidad, tipo de torre e intervenciones previas antes de emitir órdenes de trabajo, autorizar mantenimientos o gestionar regularizaciones prediales.

Para garantizar una auditoría segura y confiable:
1. El usuario autenticado localiza el sitio deseado en la grilla de Códigos Únicos y selecciona la acción "Ver Detalle" desde el menú contextual (`⋮`).
2. El sistema redirige a la vista de ficha técnica en la ruta `/uniquecodes/{codigo_unico}` cargando en memoria la información completa en modo solo lectura.
3. La interfaz organiza los datos en cuatro pestañas temáticas horizontales: **Información Básica**, **Torre**, **Propietario** y **Actividades**, permitiendo conmutar entre ellas de forma fluida y reactiva (SPA).
4. El acceso general a la ficha se encuentra gobernado por el permiso base `Visualizar Codigo Unico`. En la pestaña "Actividades", la subsección "Documentos" valida de forma complementaria la posesión del permiso `Ver Documentos`, restringiendo la visualización si el usuario carece de dicho privilegio.
5. El operador puede regresar a la grilla general en cualquier momento a través del breadcrumb o botón de retorno.

---

### 2.2 Solución funcional y navegación por pestañas

La ficha de detalle organiza la información en cuatro pestañas:

#### 2.2.1 Pestaña 1: Información Básica (Activa por defecto)
Presenta los datos generales, geográficos y estados de la estación organizados en cuatro agrupadores visuales (fieldsets):

| Campo / Control | Modo | Valor de Ejemplo (`TU00112`) | Comportamiento Funcional |
| :--- | :---: | :--- | :--- |
| **Estado Global** | Solo lectura | `ACTIVO` | Indicador semántico de condición administrativa general. |
| **Operatividad Global** | Solo lectura | `OPERATIVO` | Indicador semántico de disponibilidad técnica del servicio. |
| **Tráfico Móvil** | Solo lectura | `Verde` (Activo) | Indicador visual de tráfico cursado por la estación. |
| **Reubicación** | Solo lectura | `No` (Inactivo) | Indica si el sitio procede de una reubicación de estación. |
| **Código Único / Anterior** | Solo lectura | `TU00112` / `-` | Identificador oficial del sitio y código de origen si aplica. |
| **Nombre de Estación** | Solo lectura | `OCONA_REEM` | Denominación toponímica u operativa oficial del sitio. |
| **Tipo de estación** | Solo lectura | `EBC` | Tipología constructiva de la estación (`EBC`, `HBTS`, etc.). |
| **Fecha de Baja de Sitio** | Solo lectura | `-` | Fecha de desmontaje o retiro físico (si no aplica se muestra guion). |
| **Tipo Servicio / Propietario**| Solo lectura | `Móvil` / `TDP` | Tipología del servicio y entidad titular del servicio. |
| **Código MTC / Medio TX** | Solo lectura | `MTC-00112` / `Microondas`| Código regulatorio oficial y tecnología de transmisión. |
| **Vendor Equipo** | Solo lectura | `HUAWEI` | Fabricante del equipamiento principal de telecomunicaciones. |
| **Estado Req. Alta** | Solo lectura | `Finalizado Implementacion` | Estado en el flujo de B&S (`Por asignar`, `En Proceso B&S`, etc.). |
| **Última Fecha Tráfico** | Solo lectura | `20/04/2021` | Fecha en la que la estación comenzó a cursar tráfico. |
| **Fecha Puesta En Servicio** | Solo lectura | `15/04/2021` | Fecha hito oficial de puesta en servicio (P.E.S.). |
| **Dirección** | Solo lectura | `CALLE PRINCIPAL S/N` | Dirección física o referencia del emplazamiento. |
| **Latitud / Longitud** | Solo lectura | `-16.425120` / `-73.104580`| Coordenadas geográficas en formato decimal con punto. |
| **Departamento / Prov / Dist** | Solo lectura | `AREQUIPA` / `CAMANA` / `OCONA` | Ubicación política y territorial del sitio. |
| **Centro Poblado / Ubigeo** | Solo lectura | `OCONA` / `040201` | Localidad y código oficial de UBIGEO. |
| **Tipo de zona / M.S.N.M.** | Solo lectura | `URBANA` / `15` | Clasificación territorial y altitud sobre el nivel del mar. |
| **Alrededor penal?** | Solo lectura | `No` | Indicador si se encuentra en zona de restricción penitenciaria. |
| **Ver en Google Maps** | Enlace externo| Enlace URL | Abre en pestaña nueva la ubicación en Google Maps. |

---

#### 2.2.2 Pestaña 2: Torre (Soporte Estructural)
Muestra los atributos físicos y estructurales del soporte de antenas:

| Campo / Control | Modo | Valor de Ejemplo | Comportamiento Funcional |
| :--- | :---: | :--- | :--- |
| **Ubicación de torre** | Solo lectura | `OUTDOOR` | Entorno de emplazamiento (`INDOOR`, `OUTDOOR`). |
| **Clasificación de torre** | Solo lectura | `ROOFTOP` | Clasificación constructiva (`GREENFIELD`, `ROOFTOP`). |
| **Tipo de torre** | Solo lectura | `Autosoportada` | Tipología estructural (Monopolo, Autosoportada, etc.). |
| **Altura de torre (m)** | Solo lectura | `30.00` | Altura neta de la estructura en metros. |
| **Altura de edificio (m)** | Solo lectura | `0.00` | Altura de la edificación soporte en metros. |
| **Tipo de Mimetizado** | Solo lectura | `No Aplica` | Modalidad de integración paisajística. |
| **Mimetizado** | Solo lectura | `No` | Indicador si cuenta con mimetizado estructural. |

---

#### 2.2.3 Pestaña 3: Propietario (Infraestructura y Contratos)
Organizada en seis subsecciones contractuales y técnicas:
1. **Términos Contractuales:** Instalación en Vía Pública (`No`), Instalación Equipos por Torrero (`Sí`), Tipo de Gerencia (`B2B`).
2. **Infraestructura:** Indicativo Renta (`Con renta`), Razón Social (`TELEFONICA DEL PERU S.A.A.`), Tipo de Adquisición (`Torrero`), Tipo Plazo (`Plazo forzoso`), Plazo (`10 años`), Límite de días (`30`), Vigencia (`01/01/2020` al `31/12/2029`).
3. **Piso:** Indicativo Renta (`Con renta`), Razón Social (`TORRES UNIDAS DEL PERU S.R.L.`), Tipo de Adquisición (`Tercero`), Tipo Plazo (`Plazo forzoso`), Plazo (`5 años`), Vigencia (`15/02/2020` al `14/02/2025`).
4. **Servidumbre de Paso:** Tipo de Adquisición (`Tercero`), Tipo Plazo (`Plazo no forzoso`), Fecha inicio (`01/03/2020`).
5. **Suministro Eléctrico:** Tipo de Adquisición (`Propio`), Razón Social (`TELEFONICA DEL PERU S.A.A.`), Empresa Concesionaria (`SOCIEDAD ELÉCTRICA DEL SUR OESTE S.A.`), N° Suministro (`SUM-8834912`), Tarifa (`BT5B`), Local (`SUB-ESTACIÓN OCOÑA`), Potencia (`15.00 kW`).
6. **Espacio Adicional:** Indicativo Renta (`Con renta`), Moneda (`PEN (S/)`), Monto (`1,500.00`), Tipo Plazo (`Plazo forzoso`), Vigencia (`01/06/2020` al `31/05/2025`).

---

#### 2.2.4 Pestaña 4: Actividades (Registro Histórico y Documentos)
Estructurada en dos contenedores visuales:
1. **Registro de actividades:** Área informativa de historial de intervenciones. Si el sitio no registra actividades históricas vinculadas, despliega el estado informativo `"Sin datos registrados."` (`MSG-SIT-INF-003`).
2. **Documentos:** Contenedor de expedientes digitales. Si el usuario no cuenta con el permiso `Ver Documentos`, la sección bloquea los archivos y despliega el aviso restrictivo `"Usted no tiene permisos para ver esta sección"` (`MSG-SIT-WRN-001`).

---

### 2.3 Delimitación estricta de alcance

#### Alcance Incluido (Scope In)
1. Navegación hacia `/uniquecodes/{codigo_unico}` desde la acción "Ver Detalle" de la grilla de Códigos Únicos.
2. Presentación integral en modo solo lectura de los atributos maestros distribuidos en las 4 pestañas.
3. Conmutación reactiva y fluida entre pestañas sin recargar la página (arquitectura SPA).
4. Validación de existencia del sitio con captura de errores 404 (`MSG-SIT-ERR-004`).
5. Control de acceso granular para la subsección documental de la pestaña Actividades (`MSG-SIT-WRN-001`).
6. Enlace externo para visualización geográfica directa en Google Maps.
7. Botón y breadcrumb de retorno hacia la grilla general.

#### Alcance Excluido (Scope Out)
1. Cualquier acción de modificación, edición o guardado de campos desde la ficha (reservado para la historia de edición `HU-SIT-004`).
2. Creación, reasignación o baja de códigos únicos.
3. Alta o gestión manual de actividades u órdenes de trabajo.
4. Generación o descarga de Fichas Técnicas MTC (módulo Cell Inventory).

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código RN | Tipo de Regla | Descripción de la Regla de Negocio | Impacto Operativo |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | Bloqueante / Seguridad | **Segregación y confidencialidad por empresa:** Usuarios internos de Integratel con perfil global acceden al detalle de cualquier estación nacional. Usuarios de contratistas o proveedores externos únicamente pueden acceder a estaciones cuya titularidad de infraestructura pertenezca a su empresa. En la pestaña Actividades, la subsección Documentos valida el permiso `Ver Documentos`. | Si un contratista intenta ingresar a un sitio ajeno, el backend rechaza la petición con `HTTP 403 Forbidden` (`MSG-SIT-ERR-009`). |
| **`RN-SIT-009`** | Validación | **Validación de Existencia de Código Único en Consulta:** El código ingresado en la URL debe corresponder a un sitio existente en el inventario. | Si no existe, se muestra alerta de error `MSG-SIT-ERR-004` y se ofrece navegación de retorno a la grilla. |
| **`RN-SIT-010`** | Comportamiento UI | **Navegación Reactiva y Persistencia de Contexto por Pestañas:** El cambio entre pestañas se ejecuta de forma asíncrona sin recargar la página completa, conservando los datos en memoria. | La experiencia del usuario es fluida e inmediata al explorar las distintas secciones. |
| **`RN-SIT-011`** | Auditoría / Seguridad | **Auditoría de Acceso y Consulta de Ficha Técnica:** Todo acceso a la ficha de un sitio queda registrado en la bitácora interna de auditoría con usuario, fecha, hora, IP y código consultado. | Se mantiene la trazabilidad operativa de consultas sobre la infraestructura. |
| **`RN-GLO-002`** | Seguridad | **Prerrequisito de Autenticación y Rol Activo:** Toda llamada a la API de detalle requiere token JWT válido y roles con permisos de lectura. | Las peticiones no autenticadas o con token expirado son rechazadas con `HTTP 401 Unauthorized`. |

### Catálogo de Mensajería del Sistema

| Código MSG | Tipo de Mensaje | Texto Oficial del Mensaje | Momento de Presentación |
| :--- | :--- | :--- | :--- |
| **`MSG-SIT-INF-004`** | Informativo | *Cargando información del sitio...* | Spinner / indicador visual mientras se recupera la data del microservicio. |
| **`MSG-SIT-ERR-004`** | Error Funcional | *El sitio con Código Único {codigo_unico} no existe o no se encuentra disponible en el inventario.* | Al consultar una URL con código inexistente o no disponible. |
| **`MSG-SIT-INF-003`** | Informativo | *Sin datos registrados.* | Desplegado en la pestaña Actividades cuando no existen intervenciones históricas. |
| **`MSG-SIT-WRN-001`** | Advertencia / RBAC | *Usted no tiene permisos para ver esta sección* | Desplegado en la subsección Documentos cuando el usuario carece del permiso `Ver Documentos`. |
| **`MSG-SIT-ERR-009`** | Seguridad | *No cuenta con los permisos requeridos para consultar este sitio.* | Al intentar consultar un sitio restringido por pertenencia corporativa. |
| **`MSG-SIT-ERR-002`** | Error de Sistema | *No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.* | Ante fallas de conexión o caída del microservicio backend. |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Grilla de Códigos Únicos"]) --> ClicDetalle["Clic en menú contextual ⋮ > Seleccionar 'Ver Detalle'"]
    ClicDetalle --> NavegaURL["Frontend conmuta ruta a /uniquecodes/{codigo_unico}"]
    NavegaURL --> MuestraSpinner["Muestra indicador visual MSG-SIT-INF-004"]
    
    MuestraSpinner --> ValidaExiste{"¿Código único existe en inventario? (RN-SIT-009)"}
    ValidaExiste -- "No" --> ErrorNoExiste["Muestra alerta MSG-SIT-ERR-004 con botón 'Volver al listado'"]
    ErrorNoExiste --> FinRetorno(["🔴 Retorno a Grilla General"])
    
    ValidaExiste -- "Sí" --> ValidaSegregacion{"¿Usuario autorizado para este sitio? (RN-SIT-005)"}
    ValidaSegregacion -- "No (Contratista ajeno)" --> ErrorForbidden["Bloquea vista con error MSG-SIT-ERR-009"]
    ErrorForbidden --> FinRetorno
    
    ValidaSegregacion -- "Sí" --> CargaFicha["Carga datos en memoria y activa pestaña 1: 'Información Básica'"]
    CargaFicha --> RegistraAuditoria["Registra evento de auditoría en background (RN-SIT-011)"]
    
    CargaFicha --> NavegaTabs{"Usuario selecciona pestaña (RN-SIT-010)"}
    
    NavegaTabs -- "Información Básica" --> MuestraBasica["Muestra datos generales, ubicación, estados y coordenadas en solo lectura"]
    NavegaTabs -- "Torre" --> MuestraTorre["Muestra clasificación, tipo y altura de torre en solo lectura"]
    NavegaTabs -- "Propietario" --> MuestraPropietario["Muestra términos contractuales, piso, servidumbre y suministro en solo lectura"]
    
    NavegaTabs -- "Actividades" --> EvaluaDocs{"¿Cuenta con permiso 'Ver Documentos'? (RN-SIT-005)"}
    EvaluaDocs -- "Sí" --> MuestraActividadesConDocs["Muestra historial de actividades y lista de documentos asociados"]
    EvaluaDocs -- "No" --> MuestraActividadesSinDocs["Muestra actividades y bloquea documentos con MSG-SIT-WRN-001"]
    
    MuestraBasica --> AccionRetorno{"¿Desea volver al listado?"}
    MuestraTorre --> AccionRetorno
    MuestraPropietario --> AccionRetorno
    MuestraActividadesConDocs --> AccionRetorno
    MuestraActividadesSinDocs --> AccionRetorno
    
    AccionRetorno -- "Sí" --> ClicVolver["Clic en breadcrumb o botón 'Volver'"]
    ClicVolver --> FinRetorno
    AccionRetorno -- "No" --> NavegaTabs
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### Estado 1: Pestaña "Información Básica" Activa
* Encabezado superior con identificador del sitio, nombre de estación (`TU00112 - OCONA_REEM`), badges semánticos `ACTIVO` (verde) y `OPERATIVO` (verde).
* Pestañas horizontales visibles con indicador de foco sobre "Información Básica".
* Cuatro fieldsets estructurados con etiquetas en negrita y valores en modo solo lectura. Enlace clickable a Google Maps para verificación cartográfica.

### Estado 2: Pestaña "Torre"
* Conmutación reactiva a la vista estructural mostrando campos organizados en dos columnas: Ubicación (`OUTDOOR`), Clasificación (`ROOFTOP`), Tipo (`Autosoportada`), Alturas de torre y edificio en metros.

### Estado 3: Pestaña "Propietario"
* Visualización ordenada de las 6 secciones contractuales: Términos Contractuales, Infraestructura, Piso, Servidumbre de Paso, Suministro Eléctrico y Espacio Adicional.

### Estado 4: Pestaña "Actividades" con Restricción Documental
* Contenedor superior con mensaje informativo `Sin datos registrados.` (`MSG-SIT-INF-003`).
* Contenedor inferior de documentos con panel de advertencia en color ámbar/rojo con texto oficial: `Usted no tiene permisos para ver esta sección` (`MSG-SIT-WRN-001`).

### Estado 5: Error de Sitio No Encontrado
* Panel central de error 404 con mensaje `MSG-SIT-ERR-004` y botón destacado para retornar a `/uniquecodes/#!`.

---

## 6. Posibles Escenarios Operativos

### Escenario 1: Auditoría técnica estándar por gestor de implementación
* **Contexto:** El gestor ingresa al detalle del sitio `TU00112` para validar si la torre es Autosoportada y si cuenta con energía propia antes de emitir una orden de adecuación.
* **Resultado:** Revisa la pestaña Torre (Autosoportada, 30 m) y la pestaña Propietario (Suministro Eléctrico SEAL Propio BT5B 15 kW), confirmando la viabilidad técnica sin alterar ningún dato en base de datos.

### Escenario 2: Consulta por usuario contratista sin permiso documental
* **Contexto:** Un operador de contrata externa accede a la pestaña Actividades del sitio asignado a su empresa.
* **Resultado:** Visualiza la ausencia de intervenciones pendientes (`Sin datos registrados.`) y se le bloquea el contenedor de expedientes con el mensaje `Usted no tiene permisos para ver esta sección`, protegiendo la confidencialidad de los documentos internos.

### Escenario 3: Consulta mediante URL con código inexistente
* **Contexto:** Un usuario abre un enlace compartido con un código erróneo `/uniquecodes/TU99999`.
* **Resultado:** El sistema detecta la no existencia del registro en backend, despliega el error controlado `MSG-SIT-ERR-004` y evita pantallas en blanco o errores no capturados.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
@HU-SIT-002 @smoke @happy_path
Scenario: Acceso exitoso a la ficha de detalle de un sitio desde la grilla
  Given el usuario con permiso "Visualizar Codigo Unico" se encuentra en la grilla de Códigos Únicos
  When hace clic en la acción "Ver Detalle" de la fila correspondiente al sitio "TU00112"
  Then el sistema navega a la ruta "/uniquecodes/TU00112"
  And presenta la pestaña "Información Básica" activa por defecto mostrando Estado "ACTIVO" y Operatividad "OPERATIVO"
  And todos los campos de información general, ubicación y fechas se despliegan en modo solo lectura

@HU-SIT-002 @happy_path
Scenario: Navegación reactiva entre pestañas de detalle sin recarga de página
  Given el usuario visualiza la ficha técnica del sitio "TU00112" en la pestaña "Información Básica"
  When hace clic en la pestaña "Torre"
  Then la interfaz conmuta reactivamente a la vista estructural mostrando tipo de torre "Autosoportada" y altura "30.00" metros
  And no se produce una recarga completa del navegador (SPA)
  When hace clic en la pestaña "Propietario"
  Then visualiza las 6 subsecciones contractuales con sus razones sociales y vigencias en modo solo lectura

@HU-SIT-002 @security @validation
Scenario: Restricción de acceso a documentos en pestaña Actividades por falta de permiso
  Given el usuario autenticado cuenta con el permiso "Visualizar Codigo Unico" pero no tiene asignado el permiso "Ver Documentos"
  When navega a la pestaña "Actividades" de la ficha técnica
  Then la sección "Registro de actividades" muestra el indicador "Sin datos registrados."
  And la subsección "Documentos" bloquea el visor de archivos y muestra el mensaje de restricción "Usted no tiene permisos para ver esta sección"

@HU-SIT-002 @negative @validation
Scenario: Intento de consulta de un código único inexistente
  Given el usuario ingresa directamente por URL a "/uniquecodes/COD_INEXISTENTE"
  When el frontend solicita la información al microservicio backend
  Then el backend responde con código HTTP 404 Not Found
  And la interfaz despliega el mensaje de error controlado "MSG-SIT-ERR-004"
  And muestra un enlace de retorno seguro a la grilla general de Códigos Únicos

@HU-SIT-002 @security @negative
Scenario: Bloqueo de consulta de sitio ajeno a la empresa colaboradora
  Given un usuario de la contrata "EECC_SUR" intenta consultar el detalle del sitio "TU00112" cuyo titular es "TDP"
  When se ejecuta la petición GET al backend
  Then el servicio intercepta el identificador de empresa del token JWT
  And rechaza la solicitud retornando HTTP 403 Forbidden con el mensaje "MSG-SIT-ERR-009"
```

---

## 8. Evidencias Visuales y Referencias As-Is

### Referencia Visual 01: Grilla de Códigos Únicos con Menú Contextual ("Ver Detalle")
* **Archivo local:** [`assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png`](assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png)
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Grilla principal en `/uniquecodes/#!`. Fila 1 correspondiente al sitio `TU00112` con menú contextual desplegado y opción "Ver Detalle" seleccionada.

### Referencia Visual 02: Pestaña "Información Básica"
* **Archivo local:** [`assets/HU-SIT-002-ref02-detalle-informacion-basica.png`](assets/HU-SIT-002-ref02-detalle-informacion-basica.png)
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Ficha técnica en `/uniquecodes/TU00112` con la pestaña Información Básica activa, mostrando agrupadores de datos generales, estados y geolocalización.

### Referencia Visual 03: Pestaña "Torre"
* **Archivo local:** [`assets/HU-SIT-002-ref03-detalle-tab-torre.png`](assets/HU-SIT-002-ref03-detalle-tab-torre.png)
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Vista estructural con parámetros de tipo de torre, alturas y mimetizado en modo solo lectura.

### Referencia Visual 04: Pestaña "Propietario"
* **Archivo local:** [`assets/HU-SIT-002-ref04-detalle-tab-propietario.png`](assets/HU-SIT-002-ref04-detalle-tab-propietario.png)
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Vista de subsecciones contractuales con vigencias, razones sociales y datos de suministro eléctrico.

### Referencia Visual 05: Pestaña "Actividades"
* **Archivo local:** [`assets/HU-SIT-002-ref05-detalle-tab-actividades.png`](assets/HU-SIT-002-ref05-detalle-tab-actividades.png)
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Sitio `LI07237` en pestaña Actividades comprobando el mensaje "Sin datos registrados." en historial y "Usted no tiene permisos para ver esta sección" en el bloque Documentos.

---

## 9. Dependencias Funcionales

* **`HU-SIT-001` (Consulta y Listado de Códigos Únicos):** Pantalla de origen y punto de entrada para la acción "Ver Detalle".
* **`ms-usuarios-iam` (Seguridad y Roles RBAC):** Provisión de capacidades `Visualizar Codigo Unico` y `Ver Documentos`, así como el claim `companyId` en el token JWT.
* **`ms-document-manager` (Gestión Documental):** Integración futura para la consulta y descarga de expedientes cuando el usuario cuente con los permisos respectivos.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional
- [x] Reglas de negocio catalogadas y vinculadas formalmente al SSOT (`RN-SIT-005`, `RN-SIT-009`, `RN-SIT-010`, `RN-SIT-011`).
- [x] Mensajería oficial alineada a códigos del dominio (`MSG-SIT-INF-003`, `MSG-SIT-INF-004`, `MSG-SIT-WRN-001`, `MSG-SIT-ERR-004`, `MSG-SIT-ERR-009`, `MSG-SIT-ERR-002`).
- [x] Controles y atributos de las cuatro pestañas formalmente mapeados en modo solo lectura.
- [x] Criterios de aceptación en formato Gherkin cubriendo casos happy path, reactividad, validación 404 y seguridad RBAC.
- [x] 5 capturas de evidencia As-Is inventariadas y descritas.

### Definition of Done (DoD) Funcional
- [ ] Validación de la interfaz Angular contra los escenarios Gherkin.
- [ ] Comprobación estricta de no-edición en todos los controles de la ficha técnica.
- [ ] Verificación de bloqueo en contenedor Documentos ante usuarios sin permiso `Ver Documentos`.
- [ ] Aprobación de la especificación funcional por el Product Owner y QA Lead.
