---
flow_id: "FL-FIJ-RT-REGGRAFCV"
name: "Flujo Oficial de Registro Gráfico CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 344
permission_parent_id: 233
module_id: 2
route: "/regGrafCV"
legacy_controller: "cf_crecimiento_vertical/C_registro_grafico_cv"
legacy_view: "vf_crecimiento_vertical/v_registro_grafico_cv"
legacy_model: "mf_crecimiento_vertical/m_registro_grafico_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-063"
participants:
  - "DIBUJANTE CAD / SUPERVISOR EECC (ID: 91 / 92)"
  - "SUPERVISOR DE DISEÑO TDP (ID: 51 / 129)"
  - "ADMINISTRADOR / SOPORTE TI (ID: 4 / 101)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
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
  route: "/regGrafCV"
  controller: "{'name': 'C_registro_grafico_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_registro_grafico_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_registro_grafico_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['filtrarTabla', 'index', 'insertIPxRegGraficoCV', 'makeHTMLTablaConsulta'], 'post_inputs': ['descEstacion', 'has_sirope', 'has_sirope_coax', 'idEstacion', 'idEstadoPlan', 'itemplan'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['excel', 'lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['ACCIÓN', 'ITEMPLAN', 'ESTADO IP', 'PROYECTO', 'SUBPROYECTO', 'EMPRESA COLAB', 'ESTACIÓN'], 'dynamic_onclick_events': ['openModalUpdate'], 'dynamic_data_attributes': ['data-estacion', 'data-estadesc', 'data-itemplan', 'data-siropecoax', 'data-siropefo']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 23:11:32'}"
  method: "regGrafCV"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_registro_grafico_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_registro_grafico_cv.php', 'encoding': 'UTF-8', 'modals': ['modalRegGrafCV'], 'forms': ['formRegGrafVC'], 'tables': ['data-table'], 'inputs': ['archivo', 'btnBuscar', 'btnSave', 'txtItemplan'], 'ajax_endpoints': ['getBandejaRegGrafCVByFiltros', 'saveIPxRegGraficoCV'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_registro_grafico_cv.md', 'updated_at': '2026-10-19 23:11:33'}]
---

# Flujo Oficial de Registro Gráfico CV (`/regGrafCV`)

> **Identificador del Flujo:** `FL-FIJ-RT-REGGRAFCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_registro_grafico_cv.php`  
> **Permiso ID:** `344` (`Registro Gráfico CV`, Padre `233` - `Crecimiento Vertical`, Módulo Paquetizado: `2`) | **Ruta:** `/regGrafCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-063`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, audita y gobierna la carga, validación previa, versionamiento y almacenamiento físico-digital de los archivos de **Registro Gráfico (planos As-Built, diagramas de empalme, rutas verticales de riser y cajas NAP de distribución)** para obras del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola `/regGrafCV`, los Dibujantes CAD de las Empresas Colaboradoras (EECC) y los Supervisores de Diseño consultan las obras en estados operativos terminales de despliegue (**En Obra [3]** y **Terminado [9]**) para las estaciones de **Fibra Óptica (Estación ID: 5)** y **Coaxial (Estación ID: 2)** con estado de diseño ejecutado (`pe.estado = '3'`). El sistema condiciona de forma obligatoria la carga documental a la existencia de un identificador de integración con **SIROPE** (`has_sirope == 1` para Fibra Óptica o `has_sirope_coax == 1` para Coaxial), bloqueando la subida ante ausencia del mismo y persistiendo la evidencia en la tabla `itemplan_registro_grafico_cv` como prerrequisito mandatorio para la liquidación final de la obra.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Dibujante CAD / Supervisor EECC (ID: 91 / 92) | Supervisor de Diseño TDP (ID: 51 / 129) | Administrador / Soporte TI (ID: 4 / 101) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Registro Gráfico (`/regGrafCV`)** | **A / R** | C | I | **S** (Valida Permiso DB 344, Padre 233, Módulo 2) |
| **2. Búsqueda y Filtrado de Obras** | **A / R** | C | I | **S** (Filtra por Itemplan, Estaciones 2/5 y Proyecto 21) |
| **3. Comprobación de Condición SIROPE (`has_sirope / has_sirope_coax`)** | C | **A** | I | **S** (Evalúa flags y habilita botón o alerta "Sin Sirope") |
| **4. Carga y Reemplazo de Archivo As-Built** | **A / R** | C | I | **S** (Crea carpetas por Itemplan/Estación, purga versión previa) |
| **5. Persistencia Transaccional de Evidencia Gráfica** | I | **A** | I | **S** (Inserta en `itemplan_registro_grafico_cv` y confirma COMMIT) |
| **6. Descarga y Verificación de Plano Registrado** | C | **A / R** | I | **S** (Provee enlace de descarga directa del plano vigente) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El operador debe poseer sesión activa y Permiso DB `344` (`Registro Gráfico CV`), asignado bajo el módulo de Crecimiento Vertical (Padre `233`, Módulo `2`).
2. **Pertenencia a Proyecto CV:** La obra (`itemplan`) debe pertenecer al proyecto Cableado de Edificios (CV, Proyecto ID: 21).
3. **Estado del Plan y Estación Apta:** El Itemplan debe encontrarse en estado **En Obra [3]** o **Terminado [9]**, con un registro en `pre_diseno` con estado completado (`pe.estado = '3'`).
4. **Validación SIROPE Mandatoria:** 
   - Para **Fibra Óptica (`idEstacion = 5`)**: Exige `has_sirope == 1`.
   - Para **Coaxial (`idEstacion = 2`)**: Exige `has_sirope_coax == 1`.
5. **Formato de Archivo Válido:** Archivo plano As-Built digitalizado en formato CAD/PDF (`.dwg`, `.pdf`, `.zip`).

### 2.2 Catálogos de Dominio Asociados

#### 2.2.1 Catálogo Maestro de Estaciones Operativas Específicas de Crecimiento Vertical
| ID Estación | Denominación Estación | Flag SIROPE Requerido | Tipo de Documentación Gráfica Requerida |
|:---:|---|:---:|---|
| `2` | COAXIAL | `has_sirope_coax == 1` | Planos de distribución coaxial, diagramas de derivadores (splitters/taps) y montantes |
| `5` | FIBRA ÓPTICA (FO) | `has_sirope == 1` | Planos As-Built de tendido vertical de fibra, cajas NAP, empalmes y fusiones en riser |

#### 2.2.2 Estados del Plan Habilitados para Carga Gráfica
| ID Estado Plan | Código Estado | Significado en Negocio | Relevancia Operativa |
|:---:|---|---|---|
| `3` | `EN OBRA` | Despliegue físico en ejecución | Permite la carga temprana de planos de construcción conforme avanza el tendido |
| `9` | `TERMINADO` | Obra física culminada por la EECC | Carga obligatoria del As-Built definitivo previo a la liquidación final |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Bandeja de Consulta y Actualización de Registro Gráfico CV

```mermaid
flowchart TD
    subgraph UI_Fase1["Fase 1: Consulta y Filtrado de Obras"]
        A1["Acceso a /regGrafCV (Permiso 344)"] --> A2["Ingresar Itemplan en #txtItemplan"]
        A2 --> A3["Clic en Botón [Buscar] (#btnBuscar)"]
        A3 --> A4["Solicitar filtrado de obras según criterios"]
        A4 --> A5["Renderizar Grilla de Obras (#data-table)"]
    end

    subgraph UI_Fase2["Fase 2: Evaluación SIROPE y Selección de Archivo"]
        A5 --> B1{"¿Obra cuenta con SIROPE?<br>(has_sirope=1 / has_sirope_coax=1)"}
        B1 -- "No (Sin SIROPE)" --> B2["Desplegar Icono Rojo 'Sin Sirope' (Acción Inhabilitada)"]
        B1 -- "Sí (Con SIROPE)" --> B3{"¿Posee Archivo Previo Cargado?<br>(ruta_archivo != null)"}
        B3 -- "Sí" --> B4["Desplegar Botón [Descargar Archivo]"]
        B3 -- "No" --> B5["Desplegar Botón [Subir Archivo] (onclick='openModalUpdate()')"]
        B5 --> B6["Apertura de Modal #modalRegGrafCV"]
        B6 --> B7["Seleccionar Archivo As-Built en Input File"]
    end

    subgraph BE_Fase3["Fase 3: Persistencia Física y Transaccional"]
        B7 --> C1["Clic en Botón [Guardar] (#btnSave)"]
        C1 --> C2["Transmitir archivo y datos de la obra"]
        C2 --> C3["Validar Sesión, Parámetros y Archivo Adjunto"]
        C3 --> C4["Validar Flag SIROPE según idEstacion (2 o 5)"]
        C4 --> C5["Crear Estructura de Directorios: uploads/itemplan_registro_grafico_cv/{itemplan}/{descEstacion}"]
        C5 --> C6["Purgar Archivos Antiguos en Directorio (unlink)"]
        C6 --> C7["Mover Nuevo Archivo (move_uploaded_file)"]
        C7 --> C8["INSERT en itemplan_registro_grafico_cv"]
        C8 --> C9["Consolidar transacción en base de datos"]
        C9 --> C10["Refrescar Grilla #data-table con Icono de Descarga Activo"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Operador accede a Registro Gráfico CV"] --> nodo_auth{"¿Sesión y Permiso DB 344 válidos?"}
    
    nodo_auth -- "No" --> nodo_err_auth["🔴 Redirigir a Pantalla de Autenticación"]
    
    nodo_auth -- "Sí" --> nodo_render_view["Cargar Consola de Registro Gráfico CV"]
    nodo_render_view --> nodo_filtro["Operador ingresa Itemplan y hace clic en Buscar"]
    
    nodo_filtro --> nodo_cons_filter["Solicitar consulta de obras según filtro"]
    nodo_cons_filter --> nodo_cons_db["Consultar obras en estados En Obra y Terminado"]
    
    nodo_cons_db --> nodo_render_grid["Renderizar Filas en tabla con Evaluación de SIROPE"]
    
    nodo_render_grid --> nodo_eval_sirope{"¿Estación cuenta con SIROPE habilitado?"}
    
    nodo_eval_sirope -- "No" --> nodo_show_sin_sirope["Mostrar Etiqueta/Icono Rojo Sin Sirope"]
    nodo_show_sin_sirope --> nodo_end_blocked["🟡 Carga Bloqueada: La obra requiere registro de SIROPE previo"]
    
    nodo_eval_sirope -- "Sí" --> nodo_click_modal["Operador pulsa icono de Subir Archivo"]
    nodo_click_modal --> nodo_open_modal["Abrir Modal con datos de Obra y Estación"]
    nodo_open_modal --> nodo_select_file["Operador adjunta plano As-Built en formulario"]
    nodo_select_file --> nodo_click_save["Clic en Botón Guardar"]
    
    nodo_click_save --> nodo_trans_save["Transmitir solicitud de guardado de plano"]
    nodo_trans_save --> nodo_eval_be{"¿Validaciones conformes?<br>(Sesión activa, archivo presente, SIROPE válido)"}
    
    nodo_eval_be -- "No" --> nodo_err_be["Mostrar Alerta de Error en Pantalla"]
    nodo_err_be --> nodo_end_err["🟡 Corrección de Parámetros o Archivo"]
    
    nodo_eval_be -- "Sí" --> nodo_tx_start["Iniciar persistencia transaccional en base de datos"]
    nodo_tx_start --> nodo_fs_ops["Crear directorio destino y purgar versiones anteriores"]
    nodo_fs_ops --> nodo_move_file["Almacenar nuevo archivo de plano en el servidor"]
    nodo_move_file --> nodo_guarda_db["Registrar trazabilidad de archivo en registro gráfico CV"]
    nodo_guarda_db --> nodo_tx_commit["Consolidar cambios definitivamente en base de datos"]
    
    nodo_tx_commit --> nodo_refresh_ui["Actualizar Grilla en Pantalla mostrando Icono de Descarga"]
    nodo_refresh_ui --> nodo_end_ok["🔴 Fin del Proceso: Registro Gráfico Actualizado"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Dibujante CAD / Supervisor EECC (ID: 91 / 92)
    participant UI as Consola Web de Registro Gráfico
    participant BE as Orquestador Backend CV
    participant MReg as Gestor de Registro Gráfico
    participant FS as Servidor de Archivos
    participant DB as Base de Datos

    U->>UI: 1. Ingresa Itemplan y pulsa Buscar
    UI->>BE: 2. Solicitar consulta de obras según filtro
    BE->>MReg: 3. Consultar obras y estado de SIROPE
    MReg->>DB: 4. Consultar registros de obras, estaciones y archivos
    DB-->>MReg: 5. Retorna registros de obra y estado SIROPE
    MReg-->>BE: 6. Dataset de obras
    BE-->>UI: 7. Retorna listado de obras formateado
    UI-->>U: 8. Despliega grilla de obras

    U->>UI: 9. Clic en icono de Subir Archivo de la estación
    UI-->>U: 10. Despliega modal cargando obra y estación
    U->>UI: 11. Adjunta archivo de plano y pulsa Guardar
    UI->>BE: 12. Transmitir archivo y metadatos de la obra
    
    BE->>BE: 13. Verificar sesión activa y estado SIROPE por estación
    BE->>DB: 14. Iniciar persistencia atómica en base de datos
    BE->>FS: 15. Crear estructura de carpetas por obra y estación
    BE->>FS: 16. Purgar versiones anteriores y trasladar nuevo archivo
    BE->>MReg: 17. Solicitar registro de evidencia gráfica
    MReg->>DB: 18. Insertar registro de archivo gráfico de la obra
    DB-->>MReg: 19. Confirmación de inserción
    BE->>DB: 20. Consolidar cambios definitivamente en base de datos
    BE-->>UI: 21. Notificar guardado exitoso y grilla actualizada
    UI-->>U: 22. Notifica éxito y renderiza botón de descarga de plano
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola de Registro Gráfico
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#txtItemplan` | Input Text (Alfanumérico) | `Buscar por Itemplan` | Filtro de entrada para consultar el estado gráfico de una obra específica. |
| `#btnBuscar` | Botón Acción | `Buscar` | Actualiza la grilla consultando las obras según los filtros ingresados. |
| `#data-table` | Grilla Dinámica / DataTable | `Bandeja de Registro Gráfico CV` | Presenta las obras con columnas de Acción, Itemplan, Estados, Proyecto, Subproyecto, EECC y Estación. |
| `#modalRegGrafCV` | Ventana Modal Dinámica | `Actualizar Registro Gráfico` | Modal emergente donde se adjunta el plano digitalizado para el Itemplan y estación seleccionados. |
| `#archivo` | Input File (`.dwg`, `.pdf`, `.zip`) | `Seleccionar Archivo` | Control nativo para adjuntar el plano As-Built desde el equipo local. |
| `#btnSave` | Botón Acción (Primario Modal) | `Guardar` | Valida y transmite el archivo de plano As-Built y los datos de la estación para su almacenamiento definitivo. |
| `.zmdi-collection-item` | Icono Acción Grilla | `Subir Archivo` | Icono azul que invoca `openModalUpdate(this)` cuando la obra cuenta con SIROPE habilitado. |
| `.zmdi-case-download` | Icono Acción Grilla | `Descargar Archivo` | Enlace de descarga directa del plano As-Built registrado en el servidor. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión ha expirado, ingrese nuevamente!! |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |
| **Itemplan no recibido** | `MSG-FIJ-063A` | `itemplan == null` | Validación de Entrada / UI | Excepción en servidor | Hubo un error al recibir el itemplan!! |
| **Estación no especificada** | `MSG-FIJ-063B` | `idEstacion == null \|\| descEstacion == null` | Integridad de Parámetros | Excepción en servidor | Hubo un error al recibir la estación!! |
| **Falta Integración SIROPE (FO)** | `MSG-FIJ-063C` | `idEstacion == 5 && has_sirope != 1` | Control de Integración Externa | Bloqueo de subida | No puede registrar el archivo porque no tiene el estado de sirope!! |
| **Falta Integración SIROPE (Coax)** | `MSG-FIJ-063D` | `idEstacion == 2 && has_sirope_coax != 1` | Control de Integración Externa | Bloqueo de subida | No puede registrar el archivo porque no tiene el estado de sirope!! |
| **Archivo no adjuntado** | `MSG-FIJ-063E` | `Sin archivo adjunto` | Validación de Archivo | Bloqueo en servidor | Debe seleccionar un archivo para guardar!! |
| **Falla en creación de directorio** | `MSG-FIJ-063F` | `!mkdir(...)` | Infraestructura / Almacenamiento | Rollback transaccional | Hubo un error al crear la carpeta itempla_registro_grafico_cv!! |
| **Falla en traslado de archivo** | `MSG-FIJ-063G` | `!move_uploaded_file(...)` | Infraestructura / Almacenamiento | Rollback transaccional | No se pudo subir el archivo: [nombreArchivo]!! |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El registro gráfico aplica a obras que se encuentran en estado de despliegue activo (**En Obra [3]**) o de terminación física (**Terminado [9]**).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda operación de consulta o actualización exige la validación de la sesión activa y la posesión del Permiso DB `344` (Padre `233`, Módulo `2`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica restrictivamente a obras pertenecientes al proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**.
* **`RN-FIJ-010` (Hitos Secuenciales Obligatorios de Planta Externa y Registro As-Built):** La disponibilidad de planos As-Built en el servidor es un hito mandatorio previo a la liquidación final y cierre operativo de la obra.
* **`RN-FIJ-016` (Condición Obligatoria de Integración SIROPE para Registro Gráfico):** Ninguna obra de Crecimiento Vertical puede registrar planos As-Built si no cuenta con el identificador de aprobación e integración en SIROPE (`has_sirope = 1` para Fibra Óptica o `has_sirope_coax = 1` para Coaxial).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta de Obras y Carga Transaccional de Planos As-Built para Crecimiento Vertical [HU-FIJ-063]
* **Propósito Operativo:** Proveer una plataforma unificada para consultar las obras de Crecimiento Vertical (Proyecto ID: 21) en estados de despliegue (**En Obra [3]** y **Terminado [9]**), validar de manera estricta el estado de integración previa con SIROPE para las estaciones de Fibra Óptica (Estación ID: 5) y Coaxial (Estación ID: 2), y gobernar la carga, versionamiento físico y persistencia transaccional de los planos As-Built en el servidor como prerrequisito mandatorio para la liquidación final de obra.
* **Criterios de Entrada:** Usuario autenticado con rol Dibujante CAD o Supervisor EECC con Permiso DB `344`. Criterio de búsqueda por código de `itemplan` en `#txtItemplan`, formulario multipart (`FormData`) con archivo digitalizado adjunto (`.dwg`, `.pdf`, `.zip`) en `#archivo`, estación destino (`idEstacion`, `descEstacion`) y flags de validación externa (`has_sirope`, `has_sirope_coax`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta y Auditoría de Estado Gráfico y SIROPE:** Filtra las obras del Proyecto ID: 21 en estados `3` (En Obra) o `9` (Terminado) con diseño ejecutado (`pe.estado = '3'`). Evalúa la integración de SIROPE: si `idEstacion == 5` exige `has_sirope == 1`, y si `idEstacion == 2` exige `has_sirope_coax == 1`. Si la obra carece de SIROPE, bloquea la acción desplegando el icono rojo de alerta `"Sin Sirope"`. Si cuenta con SIROPE pero no posee archivo previo (`ruta_archivo == null`), renderiza el botón interactivo de subida (`.zmdi-collection-item` con llamada a `openModalUpdate()`). Si ya posee archivo vigente, despliega el botón directo de descarga (`.zmdi-case-download`).
  - **Eje 2: Carga, Versionamiento Físico y Persistencia Transaccional:** Valida la presencia de sesión de usuario (`idPersonaSession`), integridad de parámetros obligatorios (`itemplan`, `idEstacion`, `descEstacion`), cumplimiento de integración SIROPE según estación y presencia obligatoria de archivo adjunto. Inicia la persistencia atómica en base de datos. Gestiona la creación de directorios físicos en `uploads/itemplan_registro_grafico_cv/{itemplan}/{descEstacion}`. Purga cualquier archivo anterior existente en el directorio mediante `unlink()` para asegurar versión única. Traslada el nuevo fichero mediante `move_uploaded_file()`. Inserta el registro de auditoría en la tabla `itemplan_registro_grafico_cv` (`itemplan`, `idEstacion`, `id_usuario`, `fecha_registro`, `ruta_archivo`). Consolida definitivamente los cambios en base de datos y retorna la grilla actualizada con el botón de descarga habilitado.
* **Resultado y Efecto de Negocio:** Resguardo físico y digital de la memoria técnica de la red vertical construida y habilitación del hito documental para la fase de liquidación de obra.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `makeHTMLTablaConsulta()`, `filtrarTabla()` e `insertIPxRegGraficoCV()` en `controllers/cf_crecimiento_vertical/C_registro_grafico_cv.php`, vista `views/vf_crecimiento_vertical/v_registro_grafico_cv.php`, y métodos `getBandejaRegGraficoCV()` e `insertItemplanxRegistroGraficoCV()` en el modelo `models/mf_crecimiento_vertical/m_registro_grafico_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Validación de Ficha Técnica CV (`/bandejaFichaTecnicaCV`):** Los auditores técnicos consultan el plano As-Built descargable para validar la conformidad de la instalación.
2. **Liquidación Final de Obra (`/liquiMasivaPqt`):** La presencia del registro gráfico constituye un requisito bloqueante para autorizar la liquidación económica de la EECC.
3. **Consola Detalle de Obra (`/detalleObra`):** Muestra el plano registrado como evidencia documental asociada a la estación de trabajo.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Exitosa de Plano As-Built para Estación de Fibra Óptica (Happy Path)
* **Dado que** un Dibujante CAD con Permiso DB `344` consulta el Itemplan `"21-01102000005"` que se encuentra en estado **En Obra [3]** con estación de Fibra Óptica (`idEstacion = 5`) y cuenta con integración aprobada en SIROPE (`has_sirope = 1`),
* **Cuando** hace clic en el icono de subida, se abre el modal `#modalRegGrafCV`, selecciona un plano CAD `"AsBuilt_FO_Edificio.dwg"` y pulsa en `"Guardar"`,
* **Entonces** el sistema traslada el archivo al directorio correspondiente, purga versiones anteriores, inserta el registro en `itemplan_registro_grafico_cv` con el usuario en sesión y actualiza la grilla mostrando el botón de descarga del nuevo plano.

#### Escenario 2: Bloqueo de Carga Gráfica por Ausencia de Integración SIROPE
* **Dado que** una obra en estado **En Obra [3]** para la estación Coaxial (`idEstacion = 2`) registra `has_sirope_coax = 0`,
* **Cuando** el usuario visualiza la obra en la grilla `#data-table`,
* **Entonces** el sistema no renderiza el icono de carga, despliega en su lugar la etiqueta/icono rojo `"Sin Sirope"`, e impide la apertura del modal de subida.

#### Escenario 3: Rechazo de Transacción por Omisión de Archivo
* **Dado que** el operador abre el modal `#modalRegGrafCV` para un Itemplan válido pero pulsa el botón `"Guardar"` sin haber seleccionado ningún fichero,
* **Cuando** la petición POST llega al controlador backend,
* **Entonces** el sistema detecta `Sin archivo adjunto`, cancela la operación, ejecuta un ROLLBACK y emite el mensaje literal: `"Debe seleccionar un archivo para guardar!!"`.

#### Escenario 4: Descarga Directa de Plano Existente
* **Dado que** una obra ya cuenta con un plano As-Built previamente registrado en el servidor (`ruta_archivo != null`),
* **Cuando** el supervisor hace clic en el icono de descarga (`.zmdi-case-download`),
* **Entonces** el navegador inicia la descarga directa del archivo almacenado sin abrir el formulario de edición.

---
