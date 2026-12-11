---
flow_id: "FL-FIJ-RT-GETBANDEJADISENOCV"
name: "Bandeja de Diseño y Carga de Expedientes de Crecimiento Vertical"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 183
permission_parent_id: 233
module_id: 2
route: "/getBandejaDisenoCv"
legacy_controller: "cf_crecimiento_vertical/C_bandeja_diseno_cv"
legacy_view: "vf_crecimiento_vertical/v_bandeja_diseno_cv"
legacy_model: "mf_crecimiento_vertical/m_bandeja_diseno_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-049"
participants:
  - "DISEÑADOR DE PLANTA EXTERNA (ID: 92)"
  - "SUPERVISOR DE DISEÑO EECC (ID: 91)"
  - "VALIDADOR TÉCNICO PQT (ID: 51)"
  - "GESTOR DE LICENCIAS MUNICIPALES"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/getBandejaDisenoCv"
  controller: "{'name': 'C_bandeja_diseno_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_bandeja_diseno_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_bandeja_diseno_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['fechaActual', 'filtrarTablaBandejaDisenoCv', 'getTablaAnalisisEconByItemplan', 'getTablaDisenoCv', 'index', 'ingresarArchivosDisenoCv'], 'post_inputs': ['comentario', 'idEmpresaColab', 'idJefatura', 'itemplan'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['ACCIÓN', 'ITEMPLAN', 'NOMBRE PROYECTO', 'SUBPROYECTO', 'JEFATURA', 'EECC'], 'dynamic_onclick_events': ['openModalArchivo'], 'dynamic_data_attributes': ['data-itemplan']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:28:00'}"
  method: "getBandejaDisenoCv"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_bandeja_diseno_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_bandeja_diseno_cv.php', 'encoding': 'UTF-8', 'modals': ['modalDataArchivo'], 'forms': ['formFiles'], 'tables': ['data-table'], 'inputs': ['botonContinuar', 'comentario', 'expediente', 'selectEECC', 'tss'], 'ajax_endpoints': ['filtrarTablaBandejaDisenoCv', 'ingresarArchivosDisenoCv'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_bandeja_diseno_cv.md', 'updated_at': '2026-10-19 22:28:01'}]
---

# Bandeja de Diseño y Carga de Expedientes de Crecimiento Vertical (`/getBandejaDisenoCv`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJADISENOCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_bandeja_diseno_cv.php`  
> **Permiso ID:** `183` (Padre: `233`, Módulo: `2`) | **Ruta:** `/getBandejaDisenoCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-049`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Bandeja de Diseño y Carga de Expedientes de Crecimiento Vertical** (`/getBandejaDisenoCv`) norma la recepción, fiscalización técnica y registro documental de los entregables de ingeniería de detalle (Estudio Técnico de Sitio - TSS y Expediente Técnico en formato PDF) para las obras de **Cableado de Edificios (Crecimiento Vertical Modalidad Integral - Proyecto 21)** que se encuentran en estado de **Diseño (`Parámetro de Catálogo`)**.

Permite a los diseñadores de red y supervisores de empresas colaboradoras (EECC) auditar la cartera de obras asignadas, verificar el cumplimiento del candado financiero de **Orden de Compra (`flg_orden_compra == 1`)**, adjuntar la planimetría aprobada y formalizar la transición desatendida del Itemplan al estado **En Obra (`Parámetro de Catálogo (En Obra)`)**, gatillando simultáneamente la inserción por lotes de los requerimientos de licencias municipales en la tabla `itemplan_estacion_licencia_det` para las estaciones ancla configuradas (Fibra Óptica y Coaxial).

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación en plataforma con Permiso DB 183 y consulta de la cartera de obras de Crecimiento Vertical en estado de Diseño.
- **Fin del Flujo:** Carga validada de los archivos TSS y Expediente en el repositorio digital seguro, transición del Itemplan al estado En Obra (`Parámetro de Catálogo (En Obra)`), inserción de licencias de red asociadas y registro de auditoría en `log_planobra`.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Diseñador de Red / Validador EECC [ID: 92, 91]** | **X** | **X** | | | Sube los archivos de diseño validados en campo y registra comentarios técnicos. |
| **Gestor de Licencias Municipales** | | | **X** | **X** | Recibe las solicitudes de licencias generadas automáticamente tras el pase a obra. |
| **Validador Técnico PQT [ID: 51]** | | | **X** | **X** | Supervisa que la ingeniería cargada coincida con los términos presupuestales de la OC. |
| **HubLean Core / Orquestador** | | | | **X** | Valida el candado de OC, procesa transacciones atómicas y ejecuta la cascada a licencias. |

### 1.4 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | DISEÑADOR EECC | VALIDADOR PQT | GESTOR LICENCIAS | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso y Filtrado de Bandeja (/getBandejaDisenoCv)** | **A / R** | - | - | **C** (Valida Permiso DB 183) |
| **2. Evaluación del Candado de Orden de Compra** | - | **C** | - | **A / R** (Evalúa flg_orden_compra) |
| **3. Carga de Entregables (TSS y Expediente PDF)** | **A / R** | **C** | - | **A** (Valida formato y extensión) |
| **4. Transición a \"En Obra\" y Disparo de Licencias** | **R** | I | **I** | **A / R** (Transiciona a 3 e inserta licencias) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** Sesión corporativa activa y posesión del `ID_PERMISO_HIJO = 183` (`Bandeja CV Diseño`, dependiente del módulo padre `233 - C. Vertical / Módulo Paquetizado`).
2. **Estado de Obra y Modalidad (`RN-FIJ-001`):** El Itemplan debe encontrarse en estado **Diseño (`Parámetro de Catálogo`)** y corresponder a la tipología de Crecimiento Vertical Modalidad Integral (`idTipoSubProyecto = 2`).
3. **Candado de Orden de Compra (`RN-FIJ-016`):** Para obras registradas con posterioridad al 15 de marzo de 2020, es requisito bloqueante que cuenten con una Orden de Compra válida (`po.orden_compra IS NOT NULL`), activando la bandera operativa `flg_orden_compra = 1`.

### 2.2 Catálogo de Entregables Requeridos de Diseño
| Entregable Documental | Formato | Restricción Técnica | Significado Operativo |
|:---|:---:|:---|:---|
| **Estudio Técnico de Sitio (TSS)** | `.pdf` | Obligatorio, no vacío | Levantamiento físico del inmueble, montantes, ducterías y viabilidad de acometida. |
| **Expediente Técnico de Diseño** | `.pdf` | Obligatorio, no vacío | Memoria descriptiva de ingeniería, planos de cableado vertical y distribución de cajas CTO. |

### 2.3 Catálogo de Estaciones Ancla para Licencias de Red CV
| ID Estación | Nemotécnico | Descripción Técnica | Comportamiento en Cascada Operativa |
|:---:|:---|:---|:---|
| **5** | `FO` | Fibra Óptica | Genera solicitud de licencia municipal en `itemplan_estacion_licencia_det` con entidad 2. |
| **2** | `COAXIAL` | Red Coaxial HFC | Genera solicitud de licencia municipal en `itemplan_estacion_licencia_det` con entidad 2. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola opera como una bandeja interactiva monomodal con filtrado dinámico en tiempo real y modal de carga de entregables técnicos:

### 3.1 Fase 1: Consulta y Filtrado Multicriterio de Obras en Diseño
1. **Paso 1 (Acceso e Inicialización):** Al navegar a `/getBandejaDisenoCv`, el controlador inicializa los selectores `#cmbEmpresaColab` y `#cmbJefatura`, cargando en `#contTabla` la grilla consolidada de obras en diseño (`Parámetro de Catálogo`).
2. **Paso 2 (Aplicación de Filtros Reactivos):** El operador puede seleccionar una contratista específica en `#cmbEmpresaColab` o una jurisdicción en `#cmbJefatura`. El evento `onchange` invoca la función JavaScript `filtrarTabla()`, transmitiendo la consulta de filtrado dinámico para refrescar `#contTabla` sin recargar la página.
3. **Paso 3 (Evaluación del Candado de Orden de Compra):** En cada fila renderizada:
   - Si `flg_orden_compra == 1`, se visualiza en la columna *ACCIÓN* el icono interactivo `.zmdi-file-plus` habilitado para subir la ingeniería.
   - Si `flg_orden_compra == 0`, la celda de acción se despliega vacía, impidiendo la apertura del formulario de recepción.

### 3.2 Fase 2: Carga de Entregables de Ingeniería y Pase a \"En Obra\"
1. **Paso 1 (Apertura del Modal de Archivos):** El operador hace clic en el icono `.zmdi-file-plus` de la fila correspondiente. Se invoca `openModalArchivo()`, capturando el Itemplan en `itemplanGlobal`, reseteando el validador y abriendo la ventana modal `#modalDataArchivo`.
2. **Paso 2 (Adjunto de TSS, Expediente y Comentarios):**
   - Se adjunta el archivo del Estudio Técnico de Sitio en `#tss` (`accept=".pdf"`).
   - Se adjunta el Expediente Técnico de Diseño en `#expediente` (`accept=".pdf"`).
   - Se ingresa un comentario descriptivo u observaciones técnicas en el campo `#comentario`.
3. **Paso 3 (Validación en Cliente y Confirmación SweetAlert2):** La librería *BootstrapValidator* verifica que ambos archivos hayan sido cargados. Al pulsar `#botonContinuar` (*"Aceptar"*), se despliega el diálogo modal de confirmación (*"¿Está seguro de realizar esta acción?"*).
4. **Paso 4 (Procesamiento y Transacción Atómica Backend):** Al confirmar:
   - El cliente envía la transmisión formal de entregables de diseño.
   - El servidor crea el directorio de destino seguro si no existe.
   - Mueve y renombra de forma segura los archivos físicos en disco (`ubic_tss_cv` y `ubic_exped_cv`).
   - Actualiza la tabla `planobra` asignando las rutas de los archivos, el comentario, el usuario auditor (`usu_upd`), la fecha actual (`fecha_upd`) y transiciona el estado a **En Obra (`Parámetro de Catálogo (En Obra)`)**.
   - Inserta la bitácora transaccional en `log_planobra` (actividad *"actualizar Integral"*, estado destino 3).
   - Consulta las estaciones ancla del Itemplan para Fibra Óptica (`5`) y Coaxial (`2`).
   - Inserta por lotes en `itemplan_estacion_licencia_det` las licencias asociadas a dichas estaciones con entidad 2 y bandera `flg_validado = 0`.
5. **Paso 5 (Confirmación y Actualización de Pantalla):** Al recibir confirmación exitosa, se despliega una alerta SweetAlert2 indicando *"Se ingresó correctamente"* con el código de Itemplan, y se recarga automáticamente la bandeja, desapareciendo la obra de la cola de diseño.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_CONSULTA["Fase 1: Consulta y Filtros de Bandeja"]
        A["🟢 Inicio: Acceso a Consola (/getBandejaDisenoCv)"] --> B["Validar Sesión y Permiso RBAC (DB 183)"]
        B --> C["Renderizar Grilla de Obras en Diseño (Parámetro de Catálogo)"]
        C --> D["Operador aplica filtros por EECC o Jefatura"]
        D --> E["Filtrar obras por criterios seleccionados"]
        E --> F["Actualizar Grilla #data-table"]
    end

    subgraph SUB_EVALUACION["Fase 2: Evaluación de Candado de OC"]
        F --> G{"❓ ¿La obra cuenta con Orden de Compra (flg_orden_compra == 1)?"}
        G -- No --> H["Bloqueo: Ocultar Icono de Acción (Obra sin OC asignada)"]
        G -- Sí --> I["Desplegar Icono .zmdi-file-plus en Columna ACCIÓN"]
        I --> J["Operador acciona openModalArchivo(itemplan)"]
    end

    subgraph SUB_CARGA["Fase 3: Carga de Entregables y Transacción"]
        J --> K["Abrir Modal #modalDataArchivo"]
        K --> L["Adjuntar TSS (PDF) + Expediente (PDF) + Comentarios"]
        L --> M["Confirmar Acción en SweetAlert2"]
        M --> N["Almacenar Archivos en Repositorio de Documentos CV"]
        N --> O["Actualizar planobra: Parámetro de Catálogo (En Obra) (EN OBRA) + Rutas PDF"]
        O --> P["Registrar Bitácora en log_planobra (actividad: actualizar Integral)"]
        P --> Q["Consultar Estaciones Anclas (FO: 5 / Coaxial: 2)"]
        Q --> R["Insertar Registros de Licencias en itemplan_estacion_licencia_det"]
        R --> S["Consolidar Cambios en Base de Datos y Recargar Bandeja"]
    end

    H --> T["🔴 Fin del Proceso"]
    S --> T
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Disenador as Diseñador FO / Validador EECC
    participant UI as Consola Web (/getBandejaDisenoCv)
    participant Ctr as Servidor de Aplicaciones HubLean
    participant DB as Base de Datos MySQL

    Disenador->>UI: 1. Ingresa a la ruta /getBandejaDisenoCv
    UI->>Ctr: 2. Solicitar carga de bandeja y filtros
    Ctr->>DB: 3. Consultar dataset de obras en diseño (flg_orden_compra evaluado)
    DB-->>Ctr: 4. Retornar obras elegibles
    Ctr-->>UI: 5. Renderizar interfaz con tabla #data-table
    
    Disenador->>UI: 6. Selecciona icono de acción sobre Itemplan con OC
    UI->>Disenador: 7. Desplegar modal #modalDataArchivo
    Disenador->>UI: 8. Adjunta TSS.pdf, Expediente.pdf y envía formulario
    
    UI->>Ctr: 9. Enviar entregables TSS y Expediente Técnico en PDF
    Ctr->>Ctr: 10. Almacena archivos en repositorio digital de diseño
    Ctr->>DB: 11. Actualizar planobra a estado EN OBRA (3) y registrar bitácora
    Ctr->>DB: 12. Consultar estaciones ancla configuradas (FO: 5, Coaxial: 2)
    Ctr->>DB: 13. Insertar licencias municipales en itemplan_estacion_licencia_det
    DB-->>Ctr: 14. Confirmar actualización atómica de estado y licencias
    Ctr-->>UI: 15. Retornar confirmación de pase a obra exitoso
    UI-->>Disenador: 16. Notifica éxito (SweetAlert2) y recarga grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Contratista** | `#cmbEmpresaColab` | Dropdown Select2 | Catálogo `empresacolab` | Evento `onchange="filtrarTabla()"`; excluye contratas 5, 6 y 12. |
| **Selector de Jefatura** | `#cmbJefatura` | Dropdown Select2 | Catálogo `jefatura` | Evento `onchange="filtrarTabla()"`; filtra por demarcación territorial de Lima/Provincias. |
| **Contenedor de Grilla** | `#contTabla` | Panel Responsivo | Tabla dinámica `#data-table` | Despliega el listado de expedientes en diseño con paginación DataTables. |
| **Columna Acción** | `#data-table td:nth-child(1)` | Celda con Icono | Atributo `flg_orden_compra` | Si cuenta con OC, renderiza el botón `.zmdi-file-plus` para abrir `#modalDataArchivo`. |
| **Columna Itemplan** | `#data-table td:nth-child(2)` | Celda de Texto | `po.itemplan` | Código identificador correlativo de la obra fija. |
| **Columna Nombre Proyecto**| `#data-table td:nth-child(3)` | Celda de Texto | `po.nombreProyecto` | Denominación descriptiva de la obra de edificio. |
| **Columna Subproyecto** | `#data-table td:nth-child(4)` | Celda de Texto | `s.subProyectoDesc` | Subproyecto paquetizado integral asociado. |
| **Columna Jefatura** | `#data-table td:nth-child(5)` | Celda de Texto | `ce.jefatura` | Jurisdicción técnica del nodo o central del predio. |
| **Columna EECC** | `#data-table td:nth-child(6)` | Celda de Texto | `em.empresaColabDesc` | Empresa colaboradora adjudicada para la ejecución. |
| **Modal Carga de Archivos** | `#modalDataArchivo` | Modal Dialog | Formulario `#formFiles` | Ventana emergente modal donde se adjuntan los entregables de diseño. |
| **Input Archivo TSS** | `#tss` | Input File | Extensión `.pdf` | Obligatorio; Estudio Técnico de Sitio validado por la contrata. |
| **Input Archivo Expediente**| `#expediente` | Input File | Extensión `.pdf` | Obligatorio; Expediente de ingeniería de detalle y planos de edificio. |
| **Textarea Comentarios** | `#comentario` | Campo de Texto | Entrada libre | Justificaciones u observaciones técnicas del diseño cargado. |
| **Botón Aceptar** | `#botonContinuar` | Botón Submit (`btn-link`) | Evento submit form | Valida obligatoriedad de archivos vía BootstrapValidator y dispara SweetAlert2. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario cerrada o expirada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo transaccional y redirección a login | `"Se cerro la sesión, cargue nuevamente la página."` |
| **Falta adjuntar archivo de TSS** | `MSG-FIJ-049A` | `VAL_TSS_EMPTY` | Calidad de Entrega / EECC | Validación BootstrapValidator en cliente | `"(*) Debe ingresar TSS."` |
| **Falta adjuntar archivo de Expediente Técnico** | `MSG-FIJ-049B` | `VAL_EXP_EMPTY` | Calidad de Entrega / EECC | Validación BootstrapValidator en cliente | `"(*) Debe ingresar el expediente."` |
| **Fallo en transferencia de archivos PDF al servidor** | `MSG-FIJ-049C` | `ERR_STORAGE_UPLOAD` | Infraestructura / Soporte TI | Retorno de error con reversión | `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` |
| **Fallo transaccional al actualizar planobra** | `MSG-FIJ-049D` | `ERR_DB_UPDATE` | Base de Datos / DBA | Reversión atómica de cambios | `"Hubo un problema, comuniquese con el administrador."` |
| **Subproyecto sin estaciones ancla asignadas** | `MSG-FIJ-049E` | `ERR_CONFIG_STATIONS` | Configuración / Dominio Fija | Reversión y alerta de parametrización | `"Error al generar Licencias, no se asignaron las estaciones FO o COAXIAL al subproyecto."` |
| **Error en recepción de Itemplan para análisis** | `MSG-FIJ-001` | `VAL_ITEM_NOT_FOUND` | Calidad de Datos / Maestro | Excepción controlada | `"ND"` |
| **Fallo general de inserción reportado en cliente** | `MSG-FIJ-049F` | `ERR_GENERIC_INSERT` | Frontend / UI Handler | Notificación flotante PNotify | `"No se inserto el Plan de obra"` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja `/getBandejaDisenoCv` y a las operaciones de carga requiere contar con el Permiso DB `183` (`Bandeja CV Diseño`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda mutación de estado o carga de entregables vincula de manera inmutable el identificador de usuario (`usu_upd` / `id_usuario_reg`) en `planobra` e `itemplan_estacion_licencia_det`.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** La carga de entregables de diseño aplica exclusivamente a obras en estado **Diseño (`Parámetro de Catálogo`)** de la tipología Crecimiento Vertical Integral (`idTipoSubProyecto = 2`).
* **`RN-FIJ-016` (Parámetros de Diseño y Cascada a Obra en Crecimiento Vertical):**
  1. Para obras creadas con posterioridad al 15/03/2020, el sistema exige la asignación previa de **Orden de Compra (`flg_orden_compra == 1`)** para habilitar la carga de ingeniería.
  2. La confirmación conforme de TSS y Expediente Técnico en PDF transiciona de forma inmediata el Itemplan al estado **En Obra (`Parámetro de Catálogo (En Obra)`)**.
  3. La transición a obra dispara automáticamente la creación de expedientes de gestión de permisos en la tabla `itemplan_estacion_licencia_det` para las estaciones de Fibra Óptica (`5`) y Coaxial (`2`) configuradas en el subproyecto.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta, Validación de OC y Carga de Entregables de Diseño CV con Cascada a Obra [HU-FIJ-049]
* **Propósito Operativo:** Proveer una consola centralizada de gestión para la cartera de obras de Crecimiento Vertical (Cableado de Edificios - Modalidad Integral) en fase de diseño técnico (`Parámetro de Catálogo`), gobernando el filtrado multicriterio por contratista y demarcación territorial, la verificación bloqueante de Orden de Compra activa (`flg_orden_compra == 1`), la recepción formal de los entregables TSS y Expediente Técnico en formato PDF, la mutación desatendida del expediente hacia el estado En Obra (`Parámetro de Catálogo (En Obra)`) y la inyección automatizada de solicitudes de licencias municipales en `itemplan_estacion_licencia_det` para las estaciones de red ancla (Fibra Óptica y Coaxial).
* **Criterios de Entrada:** Usuario autenticado con rol de Diseñador de Planta Externa / Validador Técnico EECC y Permiso DB `183`. Código de Itemplan en estado Diseño (`Parámetro de Catálogo`) perteneciente a tipología Integral (`idTipoSubProyecto = 2`). Archivos físicos de TSS (`.pdf`) y Expediente Técnico (`.pdf`) debidamente suscritos por la contrata.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Filtro y Renderizado de Cartera:** Recupera las obras activas evaluando la cláusula de vigencia presupuestal: si `fecha_creacion > '2020-03-15'`, valida `po.orden_compra IS NOT NULL` asignando `flg_orden_compra = 1` (habilita botón de acción `.zmdi-file-plus`), de lo contrario `0` (bloquea la acción). Permite filtrar en tiempo real por contratista (excluyendo contratas 5, 6 y 12) y jefatura territorial.
  - **Validación de Entregables en Cliente:** Exige obligatoriedad estricta de ambos adjuntos mediante BootstrapValidator (`#tss` y `#expediente`).
  - **Persistencia Transaccional Backend:** Almacena los archivos en el repositorio digital seguro, actualiza `planobra` con `Parámetro de Catálogo (En Obra) (EN OBRA)`, `ubic_tss_cv`, `ubic_exped_cv`, `comentario_cv`, `usu_upd` y `fecha_upd`.
  - **Asentamiento en Bitácora:** Inserta el registro histórico en `log_planobra` con actividad *"actualizar Integral"*.
  - **Cascada Automatizada a Licencias:** Identifica estaciones ancla configuradas (`FO = 5` y/o `COAXIAL = 2`). Si existen, ejecuta inserción por lotes en `itemplan_estacion_licencia_det` (`idEntidad = 2`, `flg_validado = 0`). Si no cuenta con anclas, revierte la transacción.
* **Resultado y Efecto de Negocio:** Expediente formalizado en estado En Obra con repositorio documental digital asegurado, trazabilidad inmutable de auditoría y circuito de tramitación municipal de permisos iniciado.
* 📌 **Traza Legacy de Verificación:** Endpoints de diseño y carga en `controllers/cf_crecimiento_vertical/C_bandeja_diseno_cv.php`, vista `views/vf_crecimiento_vertical/v_bandeja_diseno_cv.php` y modelo `models/mf_crecimiento_vertical/m_bandeja_diseno_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Gestión de Licencias (`/bandejaLicencias`):** Las licencias insertadas en `itemplan_estacion_licencia_det` pasan a la cola de trabajo de los gestores municipales para tramitar autorizaciones de despliegue ante las alcaldías distritales.
2. **Consola de Ejecución y Vales de Reserva (`/detalleObra`, `/solicitudVR`):** Al pasar a estado `EN OBRA (3)`, el Itemplan queda habilitado para la generación de Vales de Reserva de materiales y la ejecución física del cableado vertical en el predio.
3. **Plataforma SIROPE:** La formalización del diseño y el pase a obra habilitan el registro de la topología de red en el inventario cartográfico de Telefónica.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Carga Exitosa de TSS y Expediente con Pase a En Obra (Happy Path)**
  * **Dado que** un Diseñador de Red Fija con Permiso DB `183` accede a `/getBandejaDisenoCv` y selecciona una obra con Orden de Compra (`flg_orden_compra == 1`),
  * **Cuando** adjunta los archivos `TSS_Edificio.pdf` y `Expediente_Tecnico.pdf`, ingresa un comentario y presiona *"Aceptar"*,
  * **Entonces** el sistema sube los archivos a disco, actualiza el Itemplan al estado `3 (EN OBRA)`, registra la bitácora en `log_planobra`, inserta las licencias para las estaciones de FO y Coaxial en `itemplan_estacion_licencia_det`, notifica *"Se ingresó correctamente"* y retira la obra de la bandeja de diseño.

* **Escenario 2: Bloqueo Preventivo de Carga en Obra sin Orden de Compra**
  * **Dado que** una obra creada con posterioridad al 15/03/2020 se encuentra en estado Diseño pero aún no cuenta con Orden de Compra asignada en SAP (`orden_compra IS NULL`),
  * **Cuando** la bandeja renderiza la grilla de expedientes,
  * **Entonces** la columna de acción de dicha fila se despliega vacía sin el icono `.zmdi-file-plus`, imposibilitando la apertura del modal de carga de archivos hasta que la OC sea emitida y regularizada.

* **Escenario 3: Rechazo por Falta de Archivo Obligatorio en Formulario (Flujo de Excepción)**
  * **Dado que** el operador abre el modal `#modalDataArchivo` e intenta enviar el formulario adjuntando únicamente el TSS pero omitiendo el Expediente Técnico,
  * **Cuando** hace clic en el botón de confirmación,
  * **Entonces** el validador detiene el envío, resalta el campo en rojo y muestra el mensaje `"(*) Debe ingresar el expediente."`, impidiendo el avance transaccional.

* **Escenario 4: Filtrado Reactivo por Jefatura Territorial**
  * **Dado que** la bandeja muestra la cartera nacional de obras en diseño,
  * **Cuando** el usuario selecciona en `#cmbJefatura` la opción *"LIMA CENTRO"*,
  * **Entonces** el sistema ejecuta el filtrado reactivo de obras y refresca el contenedor `#contTabla` mostrando exclusivamente las obras cuya central pertenezca a la jurisdicción seleccionada.

---
