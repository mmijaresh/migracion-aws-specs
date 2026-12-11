---
flow_id: "FL-FIJ-RT-CARGARCOORDXY"
name: "Carga y Actualización Masiva de Coordenadas XY"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 349
permission_parent_id: 233
module_id: 2
route: "/cargarCoordXY"
legacy_controller: "cf_tranferencias/C_cargar_archivo_coordenada"
legacy_view: "vf_tranferencias/v_cargar_archivo_coordenada"
legacy_model: "mf_tranferencias/M_tranferencia_coordenada"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-047"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "ADMINISTRADOR [Perfil Administrador]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-035"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "carga_masiva"]
legacy_trace:
  route: "/cargarCoordXY"
  controller: "{'name': 'C_cargar_archivo_coordenada.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_tranferencias_C_cargar_archivo_coordenada_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_tranferencias/C_cargar_archivo_coordenada.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['index', 'makeHTMLBodyTable', 'procesarCoordenada', 'updateCoordenada'], 'post_inputs': ['object'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['excel', 'lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': [], 'dynamic_onclick_events': [], 'dynamic_data_attributes': []}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:23:36'}"
  method: "cargarCoordXY"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_tranferencias/v_cargar_archivo_coordenada', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_tranferencias/v_cargar_archivo_coordenada.php', 'encoding': 'UTF-8', 'modals': [], 'forms': ['formSubirArchivo'], 'tables': ['data-table'], 'inputs': ['archivo', 'btnProcesar', 'btnUpdate'], 'ajax_endpoints': ['actualizarCoordenada', 'procesarCoodenada'], 'doc_md_path': 'views/view_vf_tranferencias_v_cargar_archivo_coordenada.md', 'updated_at': '2026-10-19 22:23:38'}]
---

# Carga y Actualización Masiva de Coordenadas XY (`/cargarCoordXY`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGARCOORDXY`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_tranferencias/C_cargar_archivo_coordenada.php`  
> **Permiso ID:** `349` (Padre: `233`, Módulo: `2`) | **Ruta:** `/cargarCoordXY`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-047`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-035`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Carga y Actualización Masiva de Coordenadas XY** (`/cargarCoordXY`) norma la ingesta, validación geoespacial y persistencia transaccional por lotes de las coordenadas geográficas de precisión (Longitud X y Latitud Y bajo estándar WGS84) para las obras de infraestructura de **Crecimiento Vertical (Cableado de Edificios - Proyecto 21)** y **Obra Pública (Proyecto 4)**.

Permite a los gestores de obra y administradores cartográficos cargar planillas Excel estructuradas, someter los registros a prevalidaciones automáticas de pertenencia de proyecto y geocercado (*Bounding Box* de la República del Perú), previsualizar el dictamen en una grilla interactiva con semáforos de calidad y, tras confirmación formal, ejecutar la actualización masiva en el repositorio maestro `planobra` resolviendo simultáneamente la central telefónica técnica más cercana mediante el algoritmo de cálculo de proximidad cartográfica.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación en plataforma con Permiso DB 349 y selección del archivo Excel oficial conteniendo los códigos Itemplan y sus coordenadas cartográficas.
- **Fin del Flujo:** Actualización atómica en base de datos (`planobra`) con las coordenadas validadas, central técnica asociada (`idCentral` / `idCentralPqt`), registro del usuario auditor (`usu_upd`) y emisión de notificación de éxito operacional.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor de Obra / Administrador [Perfil Administrador] [ID: 92]** | **X** | **X** | | | Prepara la planilla Excel, audita las inconsistencias en la grilla previa y confirma la actualización. |
| **HubLean Core / Orquestador** | | | | **X** | Valida perfiles RBAC, ejecuta el motor de parseo, comprueba geocercado y aplica la mutación por lotes. |
| **Motor de Georreferenciación** | | | **X** | | Calcula la distancia mínima para asignar la central telefónica o nodo paquetizado más próximo. |

### 1.4 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA | ADMINISTRADOR [Perfil Administrador] | HubLean Core | Motor Geográfico |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso y Descarga de Plantilla (/cargarCoordXY)** | **A / R** | - | **C** (Valida Permiso DB 349) | - |
| **2. Carga y Subida de Archivo Excel** | **A / R** | - | **A** (Valida extensión .xls/.xlsx) | - |
| **3. Procesamiento y Prevalidación en Memoria** | - | **C** | **A / R** (Valida Bounding Box y Proyecto) | - |
| **4. Confirmación y Persistencia Masiva** | **R** | I | **A** | **R** (Calcula central cercana y persiste en planobra) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** El usuario debe contar con sesión activa y tener concedido el `ID_PERMISO_HIJO = 349` (`Actualizacion Masiva XY`, dependiente del módulo padre `233 - C. Vertical / Módulo Paquetizado`).
2. **Formato Estructural de Archivo:** El insumo debe suministrarse exclusivamente en formato Microsoft Excel (`.xls` o `.xlsx`) con cabecera en fila 1 y tres columnas requeridas: `ITEMPLAN`, `LONGITUD`, `LATITUD`.
3. **Elegibilidad de Tipología de Proyecto (`RN-FIJ-001`):** Los Itemplans contenidos en la planilla deben pertenecer estrictamente a las tipologías autorizadas en el catálogo oficial de proyectos del sistema:
   - `Parámetro de Catálogo`: **Cableado de Edificios (Crecimiento Vertical - CV)**.
   - `Parámetro de Catálogo`: **Obra Pública (OP)**.

### 2.2 Catálogo de Proyectos Elegibles
| ID Proyecto | Código / Nombre del Proyecto | Alcance Operativo en Carga Masiva |
|:---:|:---|:---|
| **21** | `CABLEADO DE EDIFICIOS (CV)` | Obras de verticalización y acometida en edificios multifamiliares y condominios comerciales. |
| **4** | `OBRA PUBLICA` | Obras de infraestructura y desvío por interferencias viales promovidas por entidades estatales. |

### 2.3 Restricción de Bounding Box Geoespacial (Perú WGS84)
De acuerdo a la regla `RN-FIJ-035`, las coordenadas geográficas deben ubicarse dentro de los límites cartográficos de la República del Perú:
- **Longitud (Coordenada X):** Comprendida estrictamente en el intervalo `[-81.000000, -68.000000]`.
- **Latitud (Coordenada Y):** Valor numérico decimal correspondiente a latitud sur (`[-18.350000, -0.038000]`).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

El módulo opera como una consola monomodal de procesamiento por lotes con dos fases secuenciales dependientes:

### 3.1 Fase 1: Ingesta, Inspección y Prevalidación del Archivo Excel
1. **Paso 1 (Descarga de Plantilla Oficial):** El operador puede hacer clic en el hipervínculo *"Aquí"* para descargar el archivo base `download/modelos/ejemplo_coord_x_y.xlsx`, asegurando que las columnas respeten el orden: Columna A (`ITEMPLAN`), Columna B (`LONGITUD`), Columna C (`LATITUD`).
2. **Paso 2 (Selección del Archivo Local):** Mediante el control `#archivo` (`input[type="file"]`), el gestor selecciona el archivo Excel desde su estación de trabajo.
3. **Paso 3 (Procesamiento y Validación):** Al accionar el botón `#btnProcesar` (*"Procesar Data"*), se despliega una alerta modal de confirmación (*SweetAlert2*). Tras aceptar, se envía el archivo para el procesamiento y prevalidación estructural del lote.
4. **Paso 4 (Resultado de Evaluación en Grilla):** El servidor almacena temporalmente el archivo, analiza fila por fila e inyecta la grilla interactiva `#data-table` en `#contTabla`:
   - **Filas Válidas (`ok`):** Fondo blanco, estado `ok`, comentario `CABLEADO EDIFICIOS (CV)`.
   - **Filas Rechazadas (`error`):** Fondo resaltado en tono cálido (`antiquewhite`), estado `error`, especificando la causa exacta de inconsistencia (`NO ES CABLEADO EDIFICIO(CV) O OBRA PUBLICA`, `COORDENADA INVALIDA`, `COORDENADA FUERA DE RANGO` o `ITERMPLAN INVALIDO`).

### 3.2 Fase 2: Confirmación y Transacción Masiva en Base de Datos
1. **Paso 1 (Activación del Comando de Actualización):** Si se detecta al menos un registro conforme (`count > 0`), el botón `#btnProcesar` se oculta y se habilita el botón `#btnUpdate` (*"Actualizar"*), mostrando el indicador de registros aptos en `#tituReporte`.
2. **Paso 2 (Ejecución Transaccional):** Al presionar `#btnUpdate`, el operador valida la confirmación. El frontend transmite el lote de registros válidos para la confirmación de actualización masiva.
3. **Paso 3 (Resolución de Central y Mutación de Base de Datos):** Por cada registro válido:
   - El sistema invoca el motor de trigonometría esférica `_getCentralCercana(coordX, coordY)` para identificar la central más próxima.
   - Consulta la información técnica de la obra para determinar si es paquetizada (`paquetizado_fg == 1 o 2` $\rightarrow$ actualiza `idCentralPqt`; `null` $\rightarrow$ actualiza `idCentral`).
   - Ejecuta la actualización atómica en bloque sobre `planobra`, actualizando `coordX`, `coordY`, central asignada y el identificador de usuario auditor (`usu_upd`).
4. **Paso 4 (Limpieza y Restablecimiento):** Tras recibir confirmación de éxito, el sistema notifica el resultado mediante alerta flotante (*PNotify*), vacía el arreglo en memoria, resetea el formulario y oculta la grilla de resultados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_INICIO["Fase 1: Preparación y Carga de Archivo"]
        A["🟢 Inicio: Acceso a Consola (/cargarCoordXY)"] --> B["Validar Sesión y Permiso RBAC (DB 349)"]
        B --> C["Descargar Plantilla Base (ejemplo_coord_x_y.xlsx)"]
        C --> D["Adjuntar Archivo Local (.xls / .xlsx) en #archivo"]
        D --> E["Accionar Botón #btnProcesar ('Procesar Data')"]
    end

    subgraph SUB_VALIDACION["Fase 2: Motor de Validación de Formato y Dominio"]
        E --> F{"❓ ¿Archivo adjunto válido?"}
        F -- No --> G["⚠️ Notificar: Seleccione Archivo"]
        F -- Sí --> H["Subir temporalmente y parsear filas"]
        H --> I{"❓ ¿Pasa Bounding Box Perú (-81 a -68) y Proyecto CV (21) / OP (4)?"}
        I -- No --> J["Marcar Fila como 'error' con causal específica en #data-table"]
        I -- Sí --> K["Marcar Fila como 'ok' y acumular en lote de actualización"]
    end

    subgraph SUB_TRANSACCION["Fase 3: Confirmación y Mutación en Base de Datos"]
        K --> L["Desplegar Grilla Previa y Habilitar Botón #btnUpdate"]
        L --> M["Accionar Botón #btnUpdate ('Actualizar')"]
        M --> N{"❓ ¿Existen registros válidos en memoria?"}
        N -- No --> O["⚠️ Notificar: No hay registros para actualizar"]
        N -- Sí --> P["Calcular Central Cercana por Coordenadas"]
        P --> Q["Determinar Central Común vs Central Paquetizada"]
        Q --> R["Ejecutar actualización masiva en planobra"]
        R --> S["Limpiar Buffer, Resetear Formulario y Notificar Éxito"]
    end

    S --> T["🔴 Fin de Actualización Masiva"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Administrador [Perfil Administrador]
    participant UI as Consola Web (/cargarCoordXY)
    participant Ctr as Servidor de Aplicaciones HubLean
    participant Geo as Motor Geográfico Cartográfico
    participant DB as Repositorio Base de Datos (planobra)

    Gestor->>UI: 1. Accede a /cargarCoordXY con Permiso DB 349
    UI->>Ctr: 2. Solicitar carga de interfaz y controles
    Ctr-->>UI: 3. Renderizar formulario y plantilla de ejemplo
    
    Gestor->>UI: 4. Selecciona archivo Excel y presiona #btnProcesar
    UI->>Ctr: 5. Enviar archivo Excel para análisis estructural
    Ctr->>Ctr: 6. Parsea celdas y valida tipología de proyecto por Itemplan
    Ctr->>Ctr: 7. Valida Bounding Box Perú (-81 a -68 longitud)
    Ctr-->>UI: 8. Retornar grilla de validación con registros aptos y observados
    UI-->>Gestor: 9. Muestra grilla #data-table y botón #btnUpdate ("Actualizar")

    Gestor->>UI: 10. Revisa registros válidos y presiona #btnUpdate
    UI->>Ctr: 11. Enviar lote de obras para persistencia masiva
    
    loop Por cada Itemplan válido
        Ctr->>Geo: 12. Calcular central más cercana por coordenadas XY
        Geo-->>Ctr: 13. Retornar identificador de central y tipo de red
        Ctr->>DB: 14. Actualizar coordenadas y central asignada en planobra
        DB-->>Ctr: 15. Confirmar persistencia masiva conforme
    end
    
    Ctr-->>UI: 16. Retornar confirmación de actualización exitosa
    UI-->>Gestor: 17. Notificación de éxito (PNotify), limpia grilla y resetea formulario
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Enlace Plantilla Excel** | `a[href*="ejemplo_coord_x_y.xlsx"]` | Hipervínculo Descarga | Archivo estático `download/modelos/ejemplo_coord_x_y.xlsx` | Descarga directa de la plantilla con columnas: `ITEMPLAN`, `LONGITUD`, `LATITUD`. |
| **Selector de Archivo** | `#archivo` | Input File | Sistema de archivos local | Admite extensiones `.xls` y `.xlsx`. Bloqueado durante el procesamiento. |
| **Botón Procesar** | `#btnProcesar` | Botón de Acción (`btn-success`) | Evento de procesamiento | Valida archivo adjunto, lanza modal SweetAlert2 y ejecuta validación en backend. |
| **Botón Actualizar** | `#btnUpdate` | Botón de Acción (`btn-success`) | Evento de actualización | Inicialmente oculto (`display: none`). Se activa al existir registros válidos para aplicar cambios en BD. |
| **Indicador de Carga** | `#loadGif1` / `body.loading` | Loader Visual | Componente visual | Despliega overlay modal de bloqueo de pantalla durante el análisis o transacción masiva. |
| **Título de Resumen** | `#tituReporte` | Encabezado H5 | Etiqueta informativa | Indica dinámicamente la cantidad de obras aptas para actualización (`Se muestran la cantidad registros a actualizar(N):`). |
| **Contenedor de Grilla** | `#contTabla` | Panel Responsivo | Tabla dinámica `#data-table` | Muestra la sábana de validación renderizada con paginación y búsqueda DataTables. |
| **Columna Itemplan** | `#data-table td:nth-child(2)` | Celda de Texto | Columna A de la hoja de cálculo | Código único de obra; valida que no sea nulo ni vacío en el maestro `planobra`. |
| **Columna Longitud (X)** | `#data-table td:nth-child(3)` | Celda Decimal | Columna B de la hoja de cálculo | Coordenada X WGS84; valida que sea numérica y esté en el rango `[-81.0, -68.0]`. |
| **Columna Latitud (Y)** | `#data-table td:nth-child(4)` | Celda Decimal | Columna C de la hoja de cálculo | Coordenada Y WGS84; valida que no sea nula y corresponda a latitud territorial peruana. |
| **Columna Estado** | `#data-table td:nth-child(5)` | Indicador de Estado | Atributo `ok` / `error` | Refleja si la fila califica para persistencia transaccional inmediata. |
| **Columna Comentario** | `#data-table td:nth-child(6)` | Celda Descriptiva | Causa funcional de aceptación o rechazo | Detalla si es aceptado como CV/OP o desglosa los motivos de inconsistencia encontrados. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Intento de procesar sin seleccionar archivo** | `MSG-FIJ-046A` | `FILE_UNDEFINED` | Operaciones / Gestor de Obra | Alerta JavaScript inmediata en cliente | `"Selecciones Archivo..!"` |
| **Sesión de usuario caducada en servidor** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Excepción controlada con redirección a login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Falla en transferencia de archivo al storage temporal** | `MSG-FIJ-046B` | `ERR_STORAGE_UPLOAD` | Infraestructura / Soporte TI | Retorno de error controlado | `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` |
| **El Itemplan no pertenece a Crecimiento Vertical ni Obra Pública** | `MSG-FIJ-046C` | `VAL_INVALID_PROJECT` | Validación Funcional / GIS | Fila marcada en estado `error` con fondo coloreado | `"NO ES CABLEADO EDIFICIO(CV) O OBRA PUBLICA"` |
| **Coordenada X (Longitud) fuera del rango territorial** | `MSG-FIJ-035` | `VAL_OUT_OF_BOUNDS` | Calidad de Datos / Geoespacial | Fila marcada en estado `error` | `"COORDENADA FUERA DE RANGO"` |
| **Coordenadas vacías o nulas en fila analizada** | `MSG-FIJ-046D` | `VAL_EMPTY_COORDS` | Calidad de Datos / Operaciones | Fila marcada en estado `error` | `"COORDENADA INVALIDA"` |
| **Celda de Itemplan vacía o código inexistente** | `MSG-FIJ-001` | `VAL_ITEMPLAN_NOT_FOUND` | Calidad de Datos / Maestro Obra | Fila marcada en estado `error` | `"ITERMPLAN INVALIDO"` |
| **Intento de actualizar con lote de registros vacío** | `MSG-FIJ-046E` | `VAL_BATCH_EMPTY` | Operaciones / Gestor de Obra | Bloqueo preventivo en frontend y backend | `"No hay registros para actualizar!!"` |
| **Estructura corrupta en parámetro de actualización** | `MSG-FIJ-046F` | `VAL_PAYLOAD_CORRUPT` | Integración / API REST | Rechazo transaccional | `"Hubo un error al recibir los registros a actualizar!!"` |
| **Fallo en persistencia por lotes en base de datos** | `MSG-FIJ-046G` | `ERR_DB_BATCH_FAIL` | Base de Datos / DBA | Reversión atómica de lote | `"Hubo un error al actualizar la tabla planobra"` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso al formulario y a las acciones de actualización exige sesión activa y posesión del Permiso DB `349` (`Actualizacion Masiva XY`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda transacción asocia de forma inmutable el identificador de usuario (`usu_upd`) que ejecutó la carga para garantizar la auditoría de cambios.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Las obras a actualizar deben existir en la tabla `planobra` y estar registradas en proyectos administrados por la unidad de despliegue fija.
* **`RN-FIJ-035` (Geocercado Bounding Box Perú e Inyección de Central):** Las coordenadas geográficas deben ubicarse dentro de los límites territoriales peruanos. La actualización exitosa calcula y enlaza determinísticamente la central telefónica o nodo paquetizado (`idCentral` / `idCentralPqt`) de acuerdo a la proximidad cartográfica calculada.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva, Validación Geoespacial y Actualización de Coordenadas XY [HU-FIJ-047]
* **Propósito Operativo:** Proveer un módulo integral de carga masiva por planilla Excel para validar coordenadas geográficas de precisión (Longitud X y Latitud Y bajo estándar WGS84) contra reglas de Bounding Box de Perú y tipologías de proyecto autorizadas (Cableado de Edificios CV y Obras Públicas), previsualizar el dictamen tabular con semáforos de calidad y ejecutar la persistencia transaccional en lote (`update_batch` en `planobra`) con resolución automática de la central técnica más cercana (`_getCentralCercana`).
* **Criterios de Entrada:** Archivo multipart (`.xls` / `.xlsx`) con columnas requeridas `ITEMPLAN`, `LONGITUD`, `LATITUD`. Usuario autenticado con Permiso DB 349.
* **Lógica de Decisión y Reglas de Negocio:**
  - Inspecciona el archivo fila por fila, resolviendo el proyecto asociado en el catálogo oficial de proyectos. Valida que `Parámetro de Catálogo, 21)`.
  - Comprueba que la Longitud se ubique en `[-81.000000, -68.000000]` y que la Latitud no sea vacía.
  - Renderiza grilla previa clasificando filas en `ok` (buffer de actualización) y `error` (con motivo literal).
  - Al accionar actualizar con lote no vacío, ejecuta el algoritmo de distancia mínima `_getCentralCercana(coordX, coordY)` para identificar la central más próxima.
  - Evalúa la bandera `paquetizado_fg`: si es `1` o `2`, asigna `idCentralPqt`; si es nulo, asigna `idCentral`.
  - Ejecuta la actualización atómica en bloque sobre `planobra`, actualizando coordenadas, central asignada y usuario auditor (`usu_upd`).
* **Resultado y Efecto de Negocio:** Coordenadas cartográficas y central técnica asociadas en el repositorio maestro de obras `planobra`, notificación de éxito y restablecimiento de buffers y formularios.
* 📌 *Traza Legacy de Verificación:* Endpoints de procesamiento y actualización en `controllers/cf_tranferencias/C_cargar_archivo_coordenada.php` y modelo `mf_tranferencias/M_tranferencia_coordenada.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Gestión y Agendamiento de Crecimiento Vertical (`/banEditCV`, `/agendaEdi`):** La asignación de coordenadas $XY$ habilita la visualización cartográfica del predio en el visor de Google Maps y permite asociar las cajas terminales ópticas (CTO) y acometidas de edificio.
2. **Asignación Automática de Contratista (EECC):** La resolución de la central técnica derivada de las coordenadas define la zonal y jefatura de la obra, gobernando la contrata homologada responsable de la ejecución física de acuerdo a la matriz territorial.
3. **Sincronización con SIROPE y Sistemas Externos:** La presencia de coordenadas geográficas válidas es prerrequisito obligatorio para que las interfaces WebService puedan georreferenciar el nodo de acceso y validar los Estados 3 y 4 de planta externa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Carga y Procesamiento Exitoso de Lote Válido de Crecimiento Vertical (Happy Path)**
  * **Dado que** un Gestor de Obra autenticado con Permiso DB `349` accede a `/cargarCoordXY`,
  * **Cuando** selecciona un archivo Excel conteniendo Itemplans de Crecimiento Vertical (`Parámetro de Catálogo`) con coordenadas Longitud `-77.036525` y Latitud `-12.046374` y presiona *"Procesar Data"*,
  * **Entonces** el sistema valida que las coordenadas se encuentran dentro del Bounding Box Perú, marca los registros con estado `ok` y comentario `CABLEADO EDIFICIOS (CV)`, muestra la cantidad total en `#tituReporte` y habilita el botón *"Actualizar"*.

* **Escenario 2: Confirmación y Enlace de Central Cercana en Base de Datos**
  * **Dado que** la grilla muestra registros válidos en estado `ok` acumulados en memoria,
  * **Cuando** el usuario hace clic en el botón *"Actualizar"* y confirma la acción en el diálogo SweetAlert2,
  * **Entonces** el sistema calcula la central más cercana para cada obra, actualiza en bloque las columnas `coordX`, `coordY`, `idCentral` / `idCentralPqt` y `usu_upd` en `planobra`, muestra la notificación *"Se actualizó correctamente Coordenadas !!"*, resetea el formulario y oculta la tabla.

* **Escenario 3: Rechazo Preventivo de Fila por Proyecto No Elegible (Flujo de Excepción)**
  * **Dado que** el archivo cargado incluye un Itemplan perteneciente a un proyecto de red móvil o no elegible (`idProyecto NOT IN (4, 21)`),
  * **Cuando** el backend procesa el archivo Excel,
  * **Entonces** el sistema rechaza la fila para actualización, la despliega en la grilla con fondo coloreado de advertencia y especifica en la columna comentario `NO ES CABLEADO EDIFICIO(CV) O OBRA PUBLICA`, excluyéndola del arreglo final de actualización.

* **Escenario 4: Rechazo Preventivo por Coordenadas Fuera de Rango Geográfico (Flujo de Excepción)**
  * **Dado que** una fila contiene un valor de Longitud fuera del rango peruano (por ejemplo `-55.123456`),
  * **Cuando** se ejecuta la validación del contenido,
  * **Entonces** el sistema marca la fila con estado `error` y comentario `COORDENADA FUERA DE RANGO`, evitando cualquier inyección de datos geográficos inconsistentes en la base de datos.

---
