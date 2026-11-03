---
flow_id: "FL-FIJ-RT-PROVEEDORES"
name: "Consola de Mantenimiento de Proveedores Gubernamentales"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Mantenimiento y Configuracion de Red Fija"
  priority: "Medium"
  labels: ["fija", "mantenimiento", "proveedores", "licencias"]
  child_stories:
    - "HU-FIJ-PROV-01"
    - "HU-FIJ-PROV-02"
    - "HU-FIJ-PROV-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "Proveedores"
  permission_db_id: 430
  controller: "controllers/cf_proveedores/C_proveedores.php"
  method: "index"
  tables_read:
    - "proveedores"
    - "departamento"
    - "provincia"
    - "distrito"
  tables_write:
    - "proveedores"
    - "departamento"
    - "provincia"
    - "distrito"
  views:
    - "vf_proveedores/v_proveedores_body"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Proveedores Gubernamentales (`Proveedores`)

> **Identificador del Flujo:** `FL-FIJ-RT-PROVEEDORES`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Controlador Backend:** `controllers/cf_proveedores/C_proveedores.php`  
> **Permiso ID:** `430` | **Ruta:** `Proveedores`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-PROV-01`, `HU-FIJ-PROV-02`, `HU-FIJ-PROV-03`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional

Proporcionar a los analistas de **Gestión de Licencias, Finanzas y Supervisores de Obra** una consola unificada de administración y mantenimiento de datos maestros para **Proveedores Gubernamentales y Entidades Licenciadoras (`Proveedores`)** en Red Fija.

Este catálogo centraliza el registro oficial de Municipalidades Provinciales, Municipalidades Distritales, Gobiernos Regionales, Direcciones Regionales de Salud, Redes de Salud y Ministerios emisores de autorizaciones de interferencia de vías y licencias de obra (identificados de forma unívoca por su RUC institucional de 11 dígitos con prefijo `20`). Asimismo, vincula a cada entidad con su jurisdicción territorial por Departamento, Provincia y Distrito.

Su función cardinal en la cadena de valor de Red Fija es:
1. **Sustentar la Validez de Comprobantes de Pago:** Validar la legitimidad fiscal de recibos y aranceles emitidos por tasas municipales abonadas por las Empresas Colaboradoras (EECC) o por la empresa durante la tramitación de permisos de obra.
2. **Habilitador del Circuito de Reembolsos de Licencias:** Actuar como catálogo maestro y precondición mandatoria para el procesamiento de reintegros en el módulo de Reembolsos de Licencias (`v_reembolso`), impidiendo desembolsos a cuentas no homologadas institucionalmente.
3. **Carga y Actualización Masiva de Jurisdicciones:** Habilitar la importación masiva de padrones geográficos y entidades gubernamentales mediante hojas de cálculo para acelerar el despliegue territorial de nuevos proyectos.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor Licencias / Administrador | Jefe de Obra EECC | Gestor de Finanzas / Liquidaciones | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Filtrado Territorial de Entidades** | **A / R** | **I** | **C** | **S** |
| **2. Alta y Actualización Individual de Proveedor Gubernamental** | **A / R** | **I** | **C** | **S** |
| **3. Carga y Procesamiento Masivo vía Hoja de Cálculo** | **A / R** | **I** | **C** | **S** |
| **4. Validación de RUC para Reembolso de Licencia Municipal** | **C** | **R** | **A** | **S** |
| **5. Homologación Geopolítica de Departamento, Provincia y Distrito** | **A / R** | **I** | **C** | **S** |

*Leyenda RACI: **R** = Responsable de ejecución, **A** = Aprobador final (Accountable), **C** = Consultado, **S** = Soporte del Sistema, **I** = Informado.*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Técnicas

* **Autenticación y Permiso RBAC Activo:** El usuario debe contar con sesión activa y poseer asignado el Permiso DB `430` (`Mantenimiento de proveedores`), correspondiente a perfiles autorizados (`ADMINISTRADOR`, `SOPORTE`, `DESPLIEGUE_SOPORTE`).
* **Padrón Geopolítico Homologado:** La base de datos debe contener la estructura territorial base de Departamentos, Provincias y Distritos del territorio nacional.
* **Validez de RUC Institucional:** Todo registro nuevo debe corresponder a una entidad pública con RUC válido de 11 dígitos iniciando con `20`, validado contra la base de datos de proveedores para evitar duplicidades.

### 2.2 Catálogos de Dominio y Parámetros Operativos

* **Catálogo Geopolítico de División Territorial:**
  - Departamentos: Catálogo de 25 departamentos a nivel nacional (`departamento`).
  - Provincias: Catálogo de provincias subordinadas a su respectivo departamento (`provincia`).
  - Distritos: Catálogo de distritos subordinados a su provincia y departamento (`distrito`).
* **Catálogo de Estados Operativos del Proveedor:**
  - `Activo [1]`: Entidad habilitada para asignación de licencias y liquidación de reembolsos.
  - `Inactivo [0]`: Entidad inhabilitada temporalmente por cese administrativo o cambio de razón social.
* **Tipología de Entidades Gubernamentales Gestionadas:**
  - `Municipalidad Distrital`: Emisora de licencias de apertura de zanja y tendido aéreo a nivel distrital.
  - `Municipalidad Provincial`: Emisora de licencias en vías metropolitanas y provinciales.
  - `Gobierno Regional`: Emisora de autorizaciones en redes viales regionales y sector salud/educación.
  - `Ministerio / Organismo Regulador`: Autorizaciones en carreteras nacionales, vías concesionadas y áreas reservadas.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola opera mediante tres modalidades de trabajo estructuradas:

### 3.1 Operativa de Búsqueda y Filtrado Territorial (Modalidad Consulta)
1. **Paso 1 (Carga de Consola):** El operador accede a la consola de proveedores gubernamentales. La grilla inicial se inicializa limpia para optimizar la respuesta del sistema.
2. **Paso 2 (Selección de Jurisdicción):** El operador selecciona de forma opcional el Departamento en el control de selección. La interfaz actualiza dinámicamente el catálogo de Provincias subordinadas. Al seleccionar una Provincia, se actualiza el catálogo de Distritos correspondientes.
3. **Paso 3 (Ejecución de Consulta):** El operador pulsa el botón **Buscar**. El sistema consulta los proveedores registrados bajo dicha demarcación geográfica y despliega la grilla con las columnas RUC, Nombre, Departamento, Provincia, Distrito y Acción de Edición.
4. **Paso 4 (Limpieza de Criterios):** El botón **Limpiar** restablece los filtros territoriales y limpia los resultados visibles para iniciar una nueva consulta.

### 3.2 Operativa en Modalidad Individual (Pestaña / Acción INDIVIDUAL)
1. **Paso 1 (Invocación de Registro o Edición):**
   - **Alta:** El operador presiona el botón **Nuevo** en la cabecera. El sistema abre la ventana modal de alta (`#modalNuevoProveedor`).
   - **Edición:** El operador hace clic en el botón **Editar** dentro de la fila de la grilla. El sistema abre la ventana modal de edición (`#modalProveedor`) precargando el RUC, Razón Social, Departamento, Provincia, Distrito y Estado.
2. **Paso 2 (Captura y Validación de Datos):**
   - El operador ingresa o actualiza el RUC de 11 dígitos, la Razón Social de la entidad estatal y la jurisdicción geográfica correspondiente.
   - En el caso de alta, el sistema verifica que el RUC no exista previamente en el catálogo. Si ya existe, se bloquea la operación informando la duplicidad.
3. **Paso 3 (Confirmación y Persistencia):**
   - El operador confirma el guardado. El sistema valida la integridad de los datos, persiste el registro en la tabla de proveedores y actualiza la grilla de resultados.

### 3.3 Operativa en Modalidad Masiva (Carga y Validación de Archivo)
1. **Paso 1 (Preparación del Archivo de Carga):** El operador prepara una hoja de cálculo con la estructura obligatoria de columnas: `RUC`, `ENTIDAD`, `DEPARTAMENTO`, `PROVINCIA`, `DISTRITO`.
2. **Paso 2 (Procesamiento del Archivo):** El operador carga el archivo en el sistema. El motor de ingesta analiza el archivo en servidor temporal, lee las filas y extrae los RUCs.
3. **Paso 3 (Detección de Duplicados y Validación Geopolítica):**
   - El sistema contrasta la lista de RUCs contra la base de datos de proveedores para filtrar aquellos que ya se encuentran registrados.
   - Para los registros nuevos, realiza la homologación de nombres de Departamento, Provincia y Distrito. Si se detecta una nueva demarcación no registrada en el catálogo, el sistema la aprovisiona automáticamente.
4. **Paso 4 (Inserción y Confirmación de Lote):**
   - Los registros validados y libres de inconsistencias son persistidos en el catálogo oficial de proveedores.
   - El sistema reporta el resumen de la carga: cantidad de entidades incorporadas, registros omitidos por duplicidad y errores detectados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_filtros ["1. Consola y Filtrado Territorial"]
        st_start(["🟢 Inicio: Acceso a Consola de Proveedores"]) --> act_cargar["📋 Cargar Consola con Catálogo Geopolítico Base"]
        act_cargar --> act_filtros["🗺️ Seleccionar Departamento, Provincia y Distrito"]
        act_filtros --> act_buscar["🔍 Ejecutar Búsqueda de Proveedores"]
        act_filtros --> act_limpiar["🔄 Limpiar Filtros y Grilla"]
        act_limpiar --> act_filtros
    end

    subgraph sub_evaluacion ["2. Procesamiento de Consulta y Despliegue"]
        act_buscar --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 430?"}
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Acceso Denegado por Seguridad"]
        gw_rbac -->|Sí| act_recuperar["⚡ Consultar Catálogo de Proveedores en Base de Datos"]
        
        act_recuperar --> gw_hay_datos{"❓ ¿Existen registros coincidentes?"}
        gw_hay_datos -->|No| act_alerta_vacia["🔔 Notificar Sin Proveedores para la Jurisdicción"]
        gw_hay_datos -->|Sí| act_grilla["📊 Desplegar Grilla de Entidades Licenciadoras"]
    end

    subgraph sub_transaccional ["3. Modalidades Transaccionales"]
        act_grilla --> gw_modalidad{"⚙️ Seleccionar Acción Operativa"}
        
        gw_modalidad -->|Alta Individual| act_modal_nuevo["📝 Abrir Formulario de Nueva Entidad (#modalNuevoProveedor)"]
        act_modal_nuevo --> val_ruc_nuevo{"❓ ¿RUC cuenta con 11 dígitos y no existe?"}
        val_ruc_nuevo -->|No| err_ruc_nuevo["⚠️ Notificar RUC Duplicado o Inválido"]
        val_ruc_nuevo -->|Sí| act_guardar_nuevo["💾 Registrar Nueva Entidad Gubernamental"]
        
        gw_modalidad -->|Edición Individual| act_modal_edit["✏️ Abrir Formulario de Edición (#modalProveedor)"]
        act_modal_edit --> act_guardar_edit["💾 Actualizar Datos y Jurisdicción de Entidad"]
        
        gw_modalidad -->|Carga Masiva| act_cargar_archivo["📁 Cargar Hoja de Cálculo con Padrón de Entidades"]
        act_cargar_archivo --> act_validar_archivo["⚡ Validar Duplicidad de RUC y Homologar Ubicación"]
        act_validar_archivo --> act_guardar_masivo["💾 Persistir Lote de Entidades Gubernamentales"]
    end

    subgraph sub_cierre ["4. Cierre y Disponibilidad Operativa"]
        act_guardar_nuevo --> act_refresh["🔄 Actualizar Grilla y Habilitar Entidad para Reembolso"]
        act_guardar_edit --> act_refresh
        act_guardar_masivo --> act_refresh
        act_refresh --> st_fin(["🟢 Fin: Catálogo de Proveedores Actualizado"])
        act_alerta_vacia --> st_fin
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Licencias / Administrador
    participant UI as Consola Web Mantenimiento Proveedores
    participant Backend as Controlador de Proveedores (Genesis)
    participant Modelo as Servicio de Dominio Proveedores
    participant DB as Base de Datos Aurora PostgreSQL

    Gestor->>UI: 1. Ingresa a la consola de proveedores gubernamentales
    UI->>Backend: 2. Solicita catálogos de departamentos, provincias y distritos
    Backend->>Backend: 3. Valida credenciales de sesión y Permiso RBAC 430
    Backend->>Modelo: 4. Consultar listado geopolítico base
    Modelo->>DB: 5. Recuperar departamentos, provincias y distritos
    DB-->>Modelo: 6. Retorna registros territoriales
    Modelo-->>Backend: 7. Entrega catálogos geopolíticos
    Backend-->>UI: 8. Renderiza consola con controles de filtrado preparados

    alt Modalidad Consulta de Proveedores
        Gestor->>UI: 9. Selecciona departamento, provincia, distrito y pulsa Buscar
        UI->>Backend: 10. Envía parámetros de jurisdicción territorial
        Backend->>Modelo: 11. Ejecutar consulta de proveedores filtrada
        Modelo->>DB: 12. Consultar entidades gubernamentales activas
        DB-->>Modelo: 13. Retorna lista de municipalidades y entidades
        Modelo-->>Backend: 14. Entrega estructura de proveedores
        Backend-->>UI: 15. Despliega grilla con resultados y botón Editar
    else Modalidad Alta Individual de Proveedor
        Gestor->>UI: 16. Pulsa botón Nuevo y completa formulario modal
        UI->>Backend: 17. Envía RUC, Razón Social, Jurisdicción y Estado
        Backend->>Modelo: 18. Verificar existencia previa por RUC
        Modelo->>DB: 19. Consultar proveedor por RUC
        DB-->>Modelo: 20. Confirma no existencia de RUC
        Backend->>Modelo: 21. Registrar nuevo proveedor gubernamental
        Modelo->>DB: 22. Insertar registro en tabla de proveedores
        DB-->>Modelo: 23. Confirmación de almacenamiento exitoso
        Modelo-->>Backend: 24. Retorna estado de operación conforme
        Backend-->>UI: 25. Cierra modal y refresca grilla de resultados
    else Modalidad Carga Masiva de Entidades
        Gestor->>UI: 26. Selecciona y sube archivo con padrón de proveedores
        UI->>Backend: 27. Envía archivo de datos para procesamiento
        Backend->>Backend: 28. Analiza filas, valida RUCs y detecta duplicados
        Backend->>Modelo: 29. Homologar jurisdicción territorial y persistir lote
        Modelo->>DB: 30. Insertar entidades no duplicadas en base de datos
        DB-->>Modelo: 31. Confirma inserción masiva
        Modelo-->>Backend: 32. Retorna balance de carga
        Backend-->>UI: 33. Despliega resumen de carga y actualiza consola
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#data-table` | Grilla DataTable | Tabla de Proveedores Gubernamentales | Muestra columnas RUC, Nombre, Departamento, Provincia, Distrito y Acción de Edición con paginación y ordenamiento. |
| `#contentTable` | Contenedor Dinámico | Contenedor de la Grilla | Aloja la tabla interactiva renderizada tras ejecutar la consulta territorial. |
| `#selectDepartamento` | Selector Desplegable | Catálogo de Departamentos (`departamento`) | Permite filtrar por departamento. Al seleccionar, actualiza las opciones del selector de provincias. |
| `#selectProvincia` | Selector Desplegable | Catálogo de Provincias (`provincia`) | Depende del departamento seleccionado. Permite seleccionar la provincia geográfica. |
| `#selectDistrito` | Selector Desplegable | Catálogo de Distritos (`distrito`) | Depende de la provincia y departamento seleccionados. Permite delimitar el distrito de la entidad. |
| `#btnBuscar` | Botón Primario | Disparador de Búsqueda | Ejecuta la consulta de entidades gubernamentales según los filtros seleccionados. |
| `#btnNuevo` | Botón Acción | Apertura de Alta Individual | Abre la ventana modal `#modalNuevoProveedor` para registrar una nueva entidad licenciadora. |
| `#btnLimpiar` | Botón Secundario | Limpieza de Consola | Restablece los filtros de selección territorial y vacía los resultados de la grilla. |
| `#modalNuevoProveedor` | Ventana Modal | Formulario de Alta Individual | Contenedor modal para la captura de RUC, Razón Social, Departamento, Provincia y Distrito de la nueva entidad. |
| `#modalProveedor` | Ventana Modal | Formulario de Edición Individual | Contenedor modal para modificar la denominación, RUC o jurisdicción de la entidad seleccionada en grilla. |
| `#modalDistrito` | Ventana Modal | Gestión Geopolítica Territorial | Diálogo modal auxiliar para homologación y registro de nuevas demarcaciones geopolíticas. |
| `#showModalNuevoProveedor` | Control Disparador | Disparador de Apertura Modal | Habilita la apertura interactiva del formulario de alta. |
| `#showModalProveedor` | Control Disparador | Disparador de Apertura Modal | Habilita la apertura interactiva del formulario de edición para el registro seleccionado. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 430 o sesión expirada | `MSG-FIJ-001` | `usernameSession == null` | Control de Accesos / Seguridad | Redirección forzada al login | "Su sesión ha expirado, ingrese nuevamente al sistema" |
| Intento de registro con RUC duplicado en alta | `MSG-FIJ-002` | `obtenerProveedorByRuc != null` | Gestión de Licencias / Operaciones | Bloqueo transaccional de registro | "El RUC ingresado ya se encuentra registrado en el catálogo de proveedores" |
| Formato de RUC inválido (longitud o caracteres) | `MSG-FIJ-003` | Validación de Formato RUC | Gestión de Licencias / Calidad | Bloqueo en formulario modal | "El RUC debe contar con 11 dígitos numéricos válidos iniciando con 20" |
| Inconsistencia de datos en actualización de proveedor | `MSG-FIJ-004` | `updateProveedor == false` | Soporte Funcional / Sistemas | Notificación de error en transacción | "Hubo un error al actualizar los datos del proveedor, inténtelo de nuevo" |
| Registro masivo con demarcación territorial faltante | `MSG-FIJ-005` | `idDepartamento/Provincia/Distrito vacío` | Operaciones / Planificación | Notificación de alerta por fila | "La entidad presenta campos de ubicación geográfica incompletos en el archivo" |
| Parámetros vacíos en consulta territorial | `MSG-FIJ-006` | Consulta sin registros coincidentes | Gestión de Licencias / Operaciones | Notificación informativa en grilla | "No se encontraron proveedores gubernamentales registrados para la ubicación seleccionada" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 - Autorización y Control de Acceso RBAC:** El acceso a la consola de administración de proveedores gubernamentales y la ejecución de operaciones de alta, edición y carga masiva está estrictamente restringido a usuarios con el Permiso DB `430` (`Mantenimiento de proveedores`).
* **RN-GLO-002 - Auditoría y Trazabilidad de Cambios:** Toda modificación, alta individual o inserción masiva en el catálogo de proveedores gubernamentales debe quedar registrada con marca temporal, identificador del usuario responsable y detalle de valores modificados.
* **RN-FIJ-001 - Unicidad y Validez Fiscal de Proveedores de Licencias:** Cada entidad licenciadora debe identificarse mediante un RUC único de 11 dígitos con prefijo `20` correspondiente a personas jurídicas de derecho público y entidades gubernamentales peruanas, garantizando consistencia absoluta para el módulo de reembolsos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Territorial de Proveedores Gubernamentales [HU-FIJ-PROV-01]
* **Propósito Operativo:** Permitir a los analistas de licencias consultar y auditar el catálogo de entidades gubernamentales y municipalidades registradas en el sistema mediante filtros territoriales jerárquicos (Departamento, Provincia, Distrito) y visualización en grilla interactiva.
* **Criterios de Entrada:** Usuario con sesión válida y Permiso DB `430`. Parámetros opcionales de filtrado: Departamento, Provincia y Distrito.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación de sesión y autorización RBAC sobre Permiso DB `430` (`RN-GLO-001`).
  - Actualización reactiva en cascada de los selectores geopolíticos: la selección de Departamento habilita y filtra las Provincias dependientes; la selección de Provincia delimita los Distritos correspondientes.
  - Al pulsar Buscar, si existen registros coincidentes, se genera la tabla interactiva `#data-table` con las columnas RUC, Nombre, Departamento, Provincia, Distrito y Acción de Edición.
  - Si no existen registros para la demarcación solicitada, se despliega la notificación informativa `MSG-FIJ-006`.
* **Resultado y Efecto de Negocio:** Despliegue de entidades licenciadoras homologadas en grilla para control operativo de jurisdicciones.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `getDepartamentos()`, `getProvincias()`, `getDistritos()` y `listaProveedores()` en `controllers/cf_proveedores/C_proveedores.php`.

#### Capacidad 2: Administración y Mantenimiento Individual de Entidades Gubernamentales [HU-FIJ-PROV-02]
* **Propósito Operativo:** Proveer las ventanas modales de alta y modificación individual para registrar nuevas entidades públicas licenciadoras o actualizar la razón social, RUC y jurisdicción geográfica de entidades existentes.
* **Criterios de Entrada:** Formulario modal `#modalNuevoProveedor` o `#modalProveedor` con los campos: RUC (11 dígitos), Razón Social institucional, Departamento, Provincia, Distrito y Estado.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación de formato: el RUC debe ser estrictamente numérico, de 11 caracteres e iniciar con `20` (`RN-FIJ-001`, `MSG-FIJ-003`).
  - Validación de no duplicidad: en alta, se valida que el RUC no exista previamente en la tabla de proveedores. Si existe, se rechaza la operación con `MSG-FIJ-002`.
  - En edición, se recupera el registro por su identificador primario, se aplican los cambios solicitados y se persiste la actualización (`MSG-FIJ-004`).
  - Registro de auditoría con usuario y fecha de modificación (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Registro o actualización de la entidad gubernamental en la base de datos y refresco automático de la grilla de proveedores.
* 📌 *Traza Legacy de Verificación:* Métodos `nuevoProveedor()`, `actualizarProveedor()` y `saveGeopolitical()` en `controllers/cf_proveedores/C_proveedores.php`.

#### Capacidad 3: Carga y Procesamiento Masivo de Padrones de Proveedores [HU-FIJ-PROV-03]
* **Propósito Operativo:** Facilitar la importación en lote de padrones de entidades gubernamentales, municipalidades y sus correspondientes jurisdicciones a partir de archivos de hoja de cálculo estructurados.
* **Criterios de Entrada:** Archivo de hoja de cálculo con cabecera obligatoria conteniendo las columnas: `RUC`, `ENTIDAD`, `DEPARTAMENTO`, `PROVINCIA`, `DISTRITO`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Extracción y lectura de filas ignorando cabeceras y líneas en blanco.
  - Validación de unicidad de RUC en lote y confrontación contra la base de datos existente para descartar registros ya matriculados.
  - Homologación geopolítica automática: resolución de identificadores de Departamento, Provincia y Distrito mediante coincidencias de texto. Si una demarcación no existe en catálogo, se aprovisiona en la tabla geopolítica correspondiente.
  - Persistencia de registros nuevos validados y cálculo de balance de carga (registros exitosos, omitidos por duplicidad y filas con error).
* **Resultado y Efecto de Negocio:** Incorporación masiva y ágil de entidades licenciadoras al catálogo maestro sin intervención manual registro a registro.
* 📌 *Traza Legacy de Verificación:* Métodos `uploadProveedores()` y `saveMasivo()` en `controllers/cf_proveedores/C_proveedores.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los proveedores gubernamentales dados de alta y homologados en este módulo son consumidos directamente por:
- **Módulo de Reembolsos de Licencias (`v_reembolso`):** Valida que el RUC emisor de los comprobantes de pago de aranceles corresponda a una entidad oficial registrada, autorizando la procedencia del reintegro financiero a las empresas colaboradoras.
- **Estación Técnica de Licencias en Obras de Red Fija:** Asigna la entidad pública responsable de otorgar los permisos de apertura de vía o tendido aéreo para el Itemplan en ejecución.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario Exitoso 1 (Happy Path - Consulta Territorial):**
  * **Dado que** el gestor de licencias cuenta con sesión activa y Permiso DB `430`,
  * **Cuando** selecciona un Departamento en el formulario y presiona el botón Buscar,
  * **Entonces** el sistema consulta la base de datos y despliega en `#data-table` la lista de entidades gubernamentales con su RUC, Razón Social, Departamento, Provincia, Distrito y botón de edición.

* **Escenario Exitoso 2 (Happy Path - Alta Individual de Entidad):**
  * **Dado que** el operador abre el diálogo `#modalNuevoProveedor`,
  * **Cuando** ingresa un RUC válido no existente (`20397775683`), la Razón Social y selecciona la jurisdicción territorial completa, pulsando guardar,
  * **Entonces** el sistema valida la no duplicidad, persiste el proveedor en la base de datos, actualiza la grilla y habilita la entidad para tramitación de licencias y reembolsos.

* **Escenario Exitoso 3 (Happy Path - Carga Masiva en Lote):**
  * **Dado que** el administrador cuenta con un archivo de hoja de cálculo con la lista de municipalidades provinciales,
  * **Cuando** sube el archivo al motor de carga masiva,
  * **Entonces** el sistema identifica los RUCs no registrados, homologa la ubicación geográfica, inserta las entidades en base de datos y devuelve el balance de registros incorporados satisfactoriamente.

* **Escenario de Bloqueo 1 (RUC Duplicado en Registro Individual):**
  * **Dado que** el operador intenta registrar una entidad con un RUC que ya existe en el catálogo,
  * **Cuando** confirma el formulario de alta,
  * **Entonces** el sistema interrumpe la transacción y despliega la notificación `MSG-FIJ-002`: `"El RUC ingresado ya se encuentra registrado en el catálogo de proveedores"`.

* **Escenario de Bloqueo 2 (Acceso no Autorizado):**
  * **Dado que** un usuario no posee el Permiso DB `430` asignado a su perfil,
  * **Cuando** intenta acceder a la ruta `Proveedores`,
  * **Entonces** el sistema bloquea el acceso y redirige a la pantalla de autenticación emitiendo el mensaje `MSG-FIJ-001`: `"Su sesión ha expirado, ingrese nuevamente al sistema"`.
