---
flow_id: "FL-FIJ-RT-GETREGCVMASIVO"
name: "Flujo Oficial de Registro Itemplan Masivo CV"
domain: fija
bounded_context: crecimiento_vertical
application: Plan Obra 2.0 / HubLean
version: "2.0.0"
status: "APROBADO"
permission_db_id: 320
route: "/getRegCvMasivo"
controller: "controllers/cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php"
view: "vf_crecimiento_vertical/v_registro_itemplan_cv_masivo.php"
model: "mf_crecimiento_vertical/m_registro_itemplan_cv_masivo.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-065"
participants:
  - "GESTOR DE OBRA (ID: 92 - TDP / INTEGRATEL)"
  - "EMPRESA COLABORADORA (EECC - INFORMADO)"
  - "HUBLEAN CORE / BACKEND"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
  - "RN-FIJ-035"
  - "RN-CV-01"
  - "RN-CV-02"
  - "RN-CV-03"
---

# Flujo Oficial de Registro Itemplan Masivo CV

> **Identificador del Flujo:** `FL-FIJ-RT-GETREGCVMASIVO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `crecimiento_vertical`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php`  
> **Permiso ID:** `320` (`REGISTRO ITEMPLAN MASIVO CV`) | **Ruta:** `/getRegCvMasivo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-065`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`, `RN-FIJ-035`, `RN-CV-01`, `RN-CV-02`, `RN-CV-03`  
> **Estado:** `APROBADO (Homologado con Entorno 2.0 y Pruebas Reales de Campo)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa, funcional y técnica oficial para la capacidad de negocio **Registro Masivo de Itemplans de Crecimiento Vertical (CV)** en la ruta `/getRegCvMasivo`. Gobierna la interacción de usuario en la consola de carga masiva, la descarga del archivo plantilla oficial `modelo_registro_itemplan_masivo.xlsx`, la validación de extensiones y peso máximo (40 MB), la lectura y parsing fila por fila, el formateo automático de coordenadas bajo la máscara `(-##.#####)`, la resolución automática de la Empresa Colaboradora (EECC) mediante cruce geoespacial de latitud y longitud contra las zonas de base de datos, el monitoreo del progreso de carga (indicador circular 0% a 100%), la inserción atómica de expedientes en estado `PRE-REGISTRO` / `REGISTRADO`, la auto-inyección de partidas estándar de diseño (10001-3 / DC), y el despliegue del resultado en la grilla interactiva DataTables discriminando registros exitosos vs. filas observadas.

### 1.2 Alcance
Aplica exclusivamente al perfil autorizado (**ID: 92 - GESTOR DE OBRA / INTEGRATEL TDP**) en el ecosistema Plan Obra 2.0 / Red Fija, siendo el único actor facultado para cargar y procesar archivos de alta masiva de Crecimiento Vertical en la ruta `/getRegCvMasivo`. La **Empresa Colaboradora (EECC)** actúa como actor informado / receptor del código de `Itemplan` generado, el cual queda disponible en estado `PRE-REGISTRO` para que la contratista proceda posteriormente con la fase de cotización de obra en los módulos correspondientes.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/dominios/usuarios.md`](../../../../01_glosario/dominios/usuarios.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | EMPRESA COLABORADORA (EECC) | HubLean Core / Backend |
| :--- | :---: | :---: | :---: |
| **1. Acceso a la Consola (/getRegCvMasivo)** | **A / R** | - | **C** (Valida Permiso DB 320) |
| **2. Descarga de Plantilla (modelo_registro_itemplan_masivo.xlsx)** | **R** | - | **A** (Provee endpoint de descarga) |
| **3. Carga y Procesamiento de Archivo Excel (<= 40 MB)** | **A / R** | - | **A / R** (Parsea y Geocodifica) |
| **4. Validación de 7 Campos Obligatorios y Tipología** | I | - | **A / R** (Aplica RN-CV-01, 02, 03) |
| **5. Persistencia Transaccional e Inyección Partidas** | I | **I** (Receptor de Itemplan para cotización posterior) | **A / R** (Commit en BD y Log) |
| **6. Visualización de Resultados en Grilla (Happy Path / Error)** | **A / R** | - | **A / R** (Retorna JSON y tabla) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:cv:upload` |
| `sub_eecc` | Empresa Colaboradora | `EECC (Contratista Asignada)` | **I** | `fija:cv:quote` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:create` |

---

## 2. Navegación y Componentes UI de la Consola (Ruta: obra2.0/getRegCvMasivo)

### 2.1 Jerarquía de Navegación y Menú Lateral
- **Categoría en Menú Lateral:** `C. Vertical`
- **Opción / Submenú:** `Registro Masivo CV`
- **Ruta HTTP Relativa:** `/obra2.0/getRegCvMasivo`
- **Condición de Acceso:** Requiere sesión activa con Permiso DB `320` (`REGISTRO ITEMPLAN MASIVO CV`) asociado al perfil del usuario.

### 2.2 Panel Superior: Parámetros e Instrucciones de Carga de Archivo
El panel superior organiza los controles para la parametrización e ingesta masiva del archivo de datos:

1. **Instrucciones Literales en Vista:**
   - `"La estructura del archivo debe estar en formato .xls o .xlsx(Excel)."`
   - `"Puede descargar un ejemplo de la estructura. Aquí"`: Hipervínculo directo que descarga el artefacto oficial `modelo_registro_itemplan_masivo.xlsx`.
   - `"Hacer clic en el botón aceptar y esperar a que llegue al 100%."`
   - **Alerta Técnica Informativa:** `"IMPORTANTE! Se realiza formateo de los campos de latitud y longitud (-##.#####)"`.

2. **Componentes Interactivos de Carga:**
   - **Input File:** Componente `Elegir archivo` asociado al selector `#file`. Acepta exclusivamente extensiones `.xls` y `.xlsx`.
   - **Restricción de Tamaño:** Etiqueta explícita en pantalla: `"Tamaño Máximo por un archivo 40 MB"`. Si el archivo excede este límite, el cliente bloquea la subida de forma preventiva.
   - **Botón de Acción:** Botón `Aceptar`. Dispara la transmisión asíncrona Multipart vía AJAX hacia el backend, deshabilitando el botón mientras dura el procesamiento.
   - **Indicador de Progreso Circular:** Gráfico radial dinámico que inicia en `0%` al presionar `Aceptar`, monitorea el avance del procesamiento en el servidor y finaliza en `100%` al renderizar la grilla de resultados.

### 2.3 Panel Inferior: Grilla DataTables de Resultados
El panel inferior presenta la retroalimentación detallada del procesamiento fila por fila:

1. **Controles de Tabla:**
   - **Buscador Reactivo:** Campo `Buscar registros...` para filtrado en tiempo real sobre cualquier columna de la grilla.
   - **Selector de Paginación:** Menú desplegable con opción por defecto `15 Registros` (opciones: 15, 30, 50, 100).
   - **Botones de Utilidad y Exportación:**
     * `Imprimir`: Abre la vista de impresión optimizada para la tabla.
     * `Pantalla completa`: Expande el contenedor de la grilla al área total del navegador.
     * `Descargar`: Exporta los registros mostrados a formato Excel / CSV.

2. **Columnas Exactas de la Grilla de Resultados (7 Columnas):**

| Nro. Columna | Nombre de Columna en Grilla | Tipo de Dato | Origen / Campo BD | Descripción de Contenido |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `NRO` | Numérico | Correlativo | Número de fila procesada en la grilla (1, 2, 3...). |
| **2** | `ITEMPLAN` | Alfanumérico | `planobra.itemplan` | Código único de obra generado en caso exitoso (ej: `26-6610200259`). Queda vacío si la fila tuvo error. |
| **3** | `SUBPROYECTO` | Texto | `subproyecto.subProyectoDesc` | Nombre descriptivo del subproyecto (leído de la columna `Subproyecto` del Excel). |
| **4** | `EECC` | Texto | `empresacolab.empresaColabDesc` | Empresa Colaboradora asignada automáticamente por cruce de coordenadas o leída del Excel. |
| **5** | `NOMBRE PROYECTO` | Texto | `planobra.nombreProyecto` | Denominación del edificio o proyecto registrada en el archivo. |
| **6** | `FECHA REGISTRO` | Timestamp | `planobra.fecha_registro` | Marca temporal del servidor en formato estandarizado `YYYY-MM-DD HH:MM:SS`. |
| **7** | `OBSERVACIÓN` | Texto | Mensaje de Salida | Resultado del procesamiento: `REGISTRO CORRECTO` en éxito, o mensaje de error literal en excepción. |

---

## 3. Estructura Canónica del Archivo Excel (`modelo_registro_itemplan_masivo.xlsx`)

El archivo descargable mediante el enlace *"Aquí"* define la estructura estándar de importación. El backend evalúa la presencia de 7 campos obligatorios para autorizar la creación del Itemplan.

### 3.1 Campos Obligatorios (7 Columnas Críticas)

| Nro. | Nombre de Columna en Excel | Tipo de Dato | Formato / Catálogo Permitido | Ejemplo de Valor | Impacto si se Omite o es Inválido |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | `Subproyecto` | Texto | Subproyecto activo de CV en BD | `EDIFICIOS BROWNFIELD 2026 - OVERLAY - BUCLE` | Bloquea la fila. Error: Subproyecto inexistente o no válido. |
| **2** | `Longitud` | Numérico / Texto | Formato estricto `-##.#####` | `-77.03652` | Bloquea la fila. Error de geocodificación o formato de coordenada. |
| **3** | `Latitud` | Numérico / Texto | Formato estricto `-##.#####` | `-12.04637` | Bloquea la fila. Error de geocodificación o formato de coordenada. |
| **4** | `Nombre Proyecto` | Texto | Texto alfanumérico no vacío | `CONDOMINIO LOS CEDROS TORRE A` | Bloquea la fila. Error: Falta ingresar nombre del proyecto. |
| **5** | `Número de departamento` | Entero | Entero mayor a 0 | `48` | Bloquea la fila. Error: Cantidad de departamentos inválida. |
| **6** | `Estado Edificio` | Texto | Catálogo de estado de la edificación | `CONSTRUIDO` / `EN CONSTRUCCIÓN` | Bloquea la fila. Error: Estado de edificio no especificado. |
| **7** | `Tipo de Proyecto` | Texto | Catálogo estricto: `FTTH`, `HFC`, `NUEVO` | `FTTH` | Bloquea la fila. Error literal: `ERROR: DEBE INDICAR EL TIPO DE PROYECTO(FTTH,HFC,NUEVO)`. |

### 3.2 Campos Opcionales del Template
Las siguientes columnas están presentes en la plantilla oficial pero no son bloqueantes para el registro:

| Nombre de Columna en Excel | Tipo de Dato | Comportamiento si se Omite |
| :--- | :--- | :--- |
| `EECC` | Texto | Si viene vacía, el sistema la calcula y asigna automáticamente por geocodificación territorial (`RN-CV-01`). Si se ingresa una contrata válida, se respeta la asignación. |
| `Número de pisos` | Entero | Se registra como metadato del edificio si se provee; no detiene la creación si está vacío. |
| `Lote` | Alfanumérico | Dato catastral secundario. Opcional. |
| `Manzana` | Alfanumérico | Dato catastral secundario. Opcional. |
| `Dirección / Observación Adicional` | Texto | Se almacena como comentario en la ficha de la obra si se proporciona. |

---

## 4. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 4.1 Diagrama de Flujo de Proceso de Negocio E2E (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_usuario ["1. Gestor de Obra (UI Consola /getRegCvMasivo)"]
        start_node(["🟢 Inicio: Acceso a Menú C. Vertical -> Registro Masivo CV"])
        act_descarga["📋 Opcional: Descargar Plantilla Oficial<br>'modelo_registro_itemplan_masivo.xlsx'"]
        act_select_file["📁 Clic en 'Elegir archivo'<br>(Selecciona .xls o .xlsx)"]
        gw_size{"❓ ¿Tamaño <= 40 MB?"}
        act_err_size["⚠️ Mostrar Alerta: Archivo excede límite de 40 MB"]
        end_err_size(["🔴 Carga Abortada"])
        act_click_aceptar["🖱️ Clic en Botón 'Aceptar'"]
        act_init_progress["🔄 Iniciar Gráfico de Progreso Circular en 0%"]
    end

    subgraph sub_frontend ["2. Frontend View (v_registro_itemplan_cv_masivo.php)"]
        act_send_ajax["📤 Envío Asíncrono Multipart (AJAX)<br>a C_registro_itemplan_cv_masivo"]
        act_poll_progress["🔄 Monitoreo y actualización dinámica<br>del porcentaje de progreso"]
        act_render_grid["📊 Gráfico llega al 100%<br>Renderizar Grilla DataTables (7 Columnas)"]
        end_flow(["🔴 Fin de Proceso Masivo"])
    end

    subgraph sub_backend ["3. Backend Orquestador (C_registro_itemplan_cv_masivo.php)"]
        act_parse_excel["📑 Leer y parsear filas del archivo Excel"]
        loop_filas["🔁 Iterar Fila por Fila del Archivo"]
        gw_val_campos{"❓ ¿Cumple los 7 Campos Obligatorios?<br>(Subproyecto, Long, Lat, Nombre, Deptos, Estado, Tipo)"}
        act_format_coords["🛠️ Formatear Coordenadas a (-##.#####)<br>(RN-CV-02)"]
        gw_val_tipo{"❓ ¿Tipo de Proyecto válido?<br>(FTTH, HFC, NUEVO)"}
        act_calc_eecc["📍 Geocodificar Lat/Long y resolver EECC<br>(RN-CV-01)"]
        act_create_ip["💾 Generar Código Itemplan Único<br>e insertar en planobra (PRE-REGISTRO)"]
        act_inject_part["⚙️ Auto-inyectar Partidas Estándar Diseño<br>10001-3 / DC (RN-FIJ-016)"]
        act_row_ok["✅ Fila Exitosa: Observación = REGISTRO CORRECTO"]
        act_row_err["⚠️ Fila Observada: Itemplan Vacío<br>Observación = ERROR: [Causal Exacta]"]
        act_build_json["📦 Consolidar Dataset JSON de Resultados"]
    end

    subgraph sub_database ["4. Base de Datos Repositorio"]
        tb_zonas[(Zonas y Áreas Geográficas)]
        tb_planobra[(planobra / itemplan)]
        tb_partidas[(itemplan_estacion_partida_ba)]
        tb_log[(log_planobra)]
    end

    %% Relaciones
    start_node --> act_descarga
    act_descarga --> act_select_file
    act_select_file --> gw_size
    gw_size -- "No (> 40 MB)" --> act_err_size
    act_err_size --> end_err_size
    gw_size -- "Sí (<= 40 MB)" --> act_click_aceptar

    act_click_aceptar --> act_init_progress
    act_init_progress --> act_send_ajax
    act_send_ajax --> act_parse_excel

    act_parse_excel --> loop_filas
    loop_filas --> gw_val_campos

    gw_val_campos -- "No (Falta Campo)" --> act_row_err
    gw_val_campos -- "Sí" --> act_format_coords

    act_format_coords --> gw_val_tipo
    gw_val_tipo -- "No Válido" --> act_row_err
    gw_val_tipo -- "Sí (FTTH/HFC/NUEVO)" --> act_calc_eecc

    act_calc_eecc -.-> tb_zonas
    act_calc_eecc --> act_create_ip

    act_create_ip -.-> tb_planobra
    act_create_ip --> act_inject_part
    act_inject_part -.-> tb_partidas
    act_inject_part -.-> tb_log
    act_inject_part --> act_row_ok
    act_row_ok --> act_notify_eecc["📬 Itemplan queda disponible en PRE-REGISTRO<br>para posterior Cotización por la EECC"]

    act_row_ok --> act_build_json
    act_row_err --> act_build_json

    act_build_json --> act_poll_progress
    act_poll_progress --> act_render_grid
    act_render_grid --> end_flow
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra (ID: 92)
    participant V as Vista UI (v_registro_itemplan_cv_masivo)
    participant C as Controller (C_registro_itemplan_cv_masivo)
    participant GEO as Motor de Geocodificación
    participant DB as Base de Datos (planobra / partidas)
    actor E as Empresa Colaboradora (EECC)

    U->>V: 1. Ingresa a C. Vertical -> Registro Masivo CV (/getRegCvMasivo)
    V->>U: 2. Despliega panel superior con instrucciones, botón descarga y alerta (-##.#####)
    opt Descarga de Plantilla
        U->>V: 3. Clic en hipervínculo "Aquí"
        V->>U: 4. Descarga modelo_registro_itemplan_masivo.xlsx
    end
    U->>V: 5. Selecciona archivo y presiona botón "Aceptar"
    V->>V: 6. Valida extensión (.xls, .xlsx) y tamaño (<= 40 MB)
    V->>V: 7. Inicia gráfico circular dinámico en 0%
    V->>C: 8. Petición POST Multipart /cargarArchivoRegistroMasivoCV
    
    loop Procesamiento Fila por Fila
        C->>C: 9. Aplica formateo estricto (-##.#####) a Latitud y Longitud
        C->>C: 10. Valida 7 campos obligatorios y catálogo Tipo de Proyecto
        alt Fila Cumple Validaciones
            opt Columna EECC Vacía
                C->>GEO: 11. Cruza Latitud y Longitud con Zonas de BD
                GEO-->>C: 12. Retorna EECC asignada (ej: TECHTRONIC)
            end
            C->>DB: 13. Inserta registro en planobra (Estado: PRE-REGISTRO)
            C->>DB: 14. Auto-inyecta partidas estándar de diseño (10001-3 / DC)
            C->>C: 15. Marca fila como REGISTRO CORRECTO con código de Itemplan
        else Fila con Inconsistencia o Dato Faltante
            C->>C: 16. Bloquea creación de Itemplan para la fila
            C->>C: 17. Marca fila con error literal (ej: ERROR: DEBE INDICAR EL TIPO DE PROYECTO...)
        end
    end

    C-->>V: 18. Retorna JSON con array de resultados y estados por fila
    V->>V: 19. Gráfico circular alcanza 100%
    V->>U: 20. Despliega grilla DataTables con 7 columnas exactas y botón de descarga
    Note over DB,E: El Itemplan creado (PRE-REGISTRO) queda disponible para que la EECC (actor informado) genere su cotización en la etapa posterior
```

---

## 5. Comportamiento de Salida: Happy Path vs. Excepciones en Grilla (SSOT)

El sistema procesa el lote de manera no bloqueante: la falla de una fila no aborta el registro de las demás filas válidas del archivo. Al finalizar el procesamiento, el gráfico circular llega siempre al `100%` y la grilla DataTables refleja el estado individual de cada registro.

### 5.1 Escenario Exitoso (Happy Path)
- **Progreso:** El gráfico circular llega al `100%`.
- **Columna `ITEMPLAN`:** Se genera e imprime el código único del Itemplan generado en formato anual (ej: `26-6610200259`, `26-6610200260`).
- **Columna `SUBPROYECTO`:** Se muestra la descripción del subproyecto provisto en el Excel (ej: `EDIFICIOS BROWNFIELD 2026 - OVERLAY - BUCLE`).
- **Columna `EECC`:** Se despliega la contratista calculada automáticamente por el motor de geocodificación (ej: `TECHTRONIC`) o la contratista especificada.
- **Columna `NOMBRE PROYECTO`:** Se muestra el nombre del proyecto inmobiliario provisto en el Excel.
- **Columna `FECHA REGISTRO`:** Se muestra la fecha y hora oficial del servidor en formato `YYYY-MM-DD HH:MM:SS`.
- **Columna `OBSERVACIÓN`:** Se imprime de manera literal y exacta el texto:
  $$\text{REGISTRO CORRECTO}$$

### 5.2 Escenario de Excepción por Omisión de Campo Obligatorio / Error de Formato
- **Progreso:** El gráfico circular llega al `100%`.
- **Columna `ITEMPLAN`:** Queda completamente vacía (no se crea la obra ni se reserva identificador en base de datos).
- **Columnas `SUBPROYECTO`, `EECC`, `NOMBRE PROYECTO`, `FECHA REGISTRO`:** Se muestran los datos que lograron ser interpretados del archivo y la EECC calculada.
- **Columna `OBSERVACIÓN`:** Se imprime el mensaje de error literal correspondiente a la validación fallida.

### 5.3 Matriz Canónica de Mensajes y Excepciones de Salida en Grilla (SSOT)

| Código | Condición Disparadora | Valor en Columna `ITEMPLAN` | Texto Literal en Columna `OBSERVACIÓN` | Acción del Sistema |
| :--- | :--- | :---: | :--- | :--- |
| `MSG-OK-01` | Todos los 7 campos obligatorios válidos, coordenadas formateadas y EECC resuelta. | `26-6610200259` | `REGISTRO CORRECTO` | Inserta obra en `planobra`, inyecta partidas de diseño y registra auditoría. |
| `MSG-ERR-01` | Columna `Tipo de Proyecto` vacía o con valor ajeno a FTTH, HFC o NUEVO. | *(Vacío)* | `ERROR: DEBE INDICAR EL TIPO DE PROYECTO(FTTH,HFC,NUEVO)` | Bloquea inserción de la fila. Conserva la lectura de los demás campos. |
| `MSG-ERR-02` | Columna `Subproyecto` vacía o no existe en el catálogo activo de CV. | *(Vacío)* | `ERROR: SUBPROYECTO NO EXISTE O NO SE ENCUENTRA ACTIVO` | Bloquea inserción de la fila. Continúa con el resto del lote. |
| `MSG-ERR-03` | Columna `Latitud` o `Longitud` vacía o con caracteres no numéricos. | *(Vacío)* | `ERROR: COORDENADAS INVALIDAS O NO DEFINIDAS` | Bloquea inserción de la fila. Imposibilita geocodificación. |
| `MSG-ERR-04` | Coordenadas fuera de cobertura de zonas operativas de contratas. | *(Vacío)* | `ERROR: NO SE ENCONTRO EECC ASOCIADA A LAS COORDENADAS` | Bloquea inserción de la fila si no se especificó EECC manual. |
| `MSG-ERR-05` | Columna `Nombre Proyecto` vacía o contiene solo espacios en blanco. | *(Vacío)* | `ERROR: DEBE INGRESAR EL NOMBRE DEL PROYECTO` | Bloquea inserción de la fila. |
| `MSG-ERR-06` | Columna `Número de departamento` vacía, igual a cero o negativa. | *(Vacío)* | `ERROR: CANTIDAD DE DEPARTAMENTOS DEBE SER MAYOR A CERO` | Bloquea inserción de la fila. |
| `MSG-ERR-07` | Columna `Estado Edificio` vacía. | *(Vacío)* | `ERROR: DEBE INDICAR EL ESTADO DEL EDIFICIO` | Bloquea inserción de la fila. |

---

## 6. Reglas de Negocio Vinculadas

### `RN-CV-01`: Asignación Automática de EECC por Geocodificación
- **Descripción:** Cuando la columna `EECC` viene vacía en el archivo Excel de importación, el sistema resuelve y asigna de forma automática y transparente la Empresa Colaboradora (ej: `TECHTRONIC`) ejecutando un cruce geoespacial de la `Latitud` y `Longitud` ingresadas contra la tabla de polígonos/zonas territoriales configuradas en la base de datos de Plan Obra 2.0. Si la fila especifica una EECC válida dentro del catálogo, el sistema respeta dicha asignación manual.
- **Tipo:** Automatización Operativa / Georreferenciación.
- **Mensaje:** `MSG-CV-001`.

### `RN-CV-02`: Validación y Formateo Automático de Coordenadas
- **Descripción:** El sistema intercepta los valores de las columnas `Latitud` y `Longitud` y aplica una función de normalización y formateo estricto bajo la máscara numérica `(-##.#####)`. Se garantiza que tanto la latitud como la longitud posean signo negativo (territorio nacional peruano), parte entera de dos dígitos y precisión de cinco decimales truncados/redondeados según el estándar cartográfico oficial.
- **Tipo:** Validación y Transformación de Entrada / Calidad de Datos.
- **Mensaje:** `MSG-CV-002`.

### `RN-CV-03`: Validación de Campos Obligatorios y Catálogo Restringido de Tipo de Proyecto
- **Descripción:** Para cada fila procesada del archivo Excel, el motor de ingesta exige la presencia simultánea de los 7 campos obligatorios: `Subproyecto`, `Longitud`, `Latitud`, `Nombre Proyecto`, `Número de departamento`, `Estado Edificio` y `Tipo de Proyecto`. Para este último campo, el sistema valida estrictamente que el valor corresponda a uno de los tres valores de catálogo autorizados: `FTTH`, `HFC` o `NUEVO`. Si se omite algún campo obligatorio o el tipo de proyecto no coincide con el catálogo, la fila particular se bloquea, no se genera Itemplan y se emite la observación de error en la grilla sin interrumpir el procesamiento del resto del lote.
- **Tipo:** Validación Bloqueante por Fila / Calidad de Catálogo.
- **Mensaje:** `MSG-ERR-01` (`ERROR: DEBE INDICAR EL TIPO DE PROYECTO(FTTH,HFC,NUEVO)`).

### `RN-GLO-001`: Control de Acceso RBAC y Permiso 320
- **Descripción:** El acceso a la consola `/getRegCvMasivo` y la invocación de su controlador backend exige la presencia activa del Permiso DB `320` (`REGISTRO ITEMPLAN MASIVO CV`, subordinado al Permiso Padre `233` - Módulo Paquetizado `2`). Si el usuario carece del permiso, se deniega la petición retornando código HTTP 403.
- **Tipo:** Seguridad y Gobernanza de Acceso.
- **Mensaje:** `MSG-GLO-001`.

### `RN-GLO-002`: Autenticación y Token JWT
- **Descripción:** Toda petición asíncrona de subida de archivo debe contener la sesión autenticada válida o token de portador JWT verificado en las cabeceras de autorización.
- **Tipo:** Autenticación.
- **Mensaje:** `MSG-GLO-002`.

### `RN-FIJ-001`: Validación de Ítem Plan y Estado Inicial
- **Descripción:** Todo nuevo Itemplan originado desde la carga masiva de Crecimiento Vertical se registra con el estado operativo inicial `PRE-REGISTRO` (o `REGISTRADO` según el ciclo de vida del subproyecto), iniciando el expediente técnico de obra.
- **Tipo:** Ciclo de Vida del Itemplan.
- **Mensaje:** `MSG-FIJ-001`.

### `RN-FIJ-016`: Parámetros de Carga Masiva y Auto-inyección de Partidas de Diseño CV
- **Descripción:** Tras la inserción exitosa del Itemplan en `planobra`, el backend auto-inyecta de forma inmediata y automática la configuración estándar de partidas de diseño (Media: partida `10001-3` / Baja: partida `DC-BAJA`) en la tabla `itemplan_estacion_partida_ba` para habilitar la etapa de diseño de la contratista.
- **Tipo:** Automatización de Ingeniería.
- **Mensaje:** `MSG-FIJ-016`.

### `RN-FIJ-035`: Geocercado Bounding Box Perú para Coordenadas Geográficas
- **Descripción:** Las coordenadas ingresadas deben ubicarse dentro de los límites territoriales del Perú: Latitud entre `-18.350000` y `-0.038000`, y Longitud entre `-81.330000` y `-68.650000`. Coordenadas fuera de dicho rango disparan la excepción `MSG-ERR-03`.
- **Tipo:** Validación Geoespacial.
- **Mensaje:** `MSG-FIJ-035`.

---

## 7. Integración Asíncrona y Sistemas Externos

- **Integración con Gestor Documental y Almacenamiento Temporal:** Los archivos Excel subidos por los usuarios se almacenan transitoriamente en el directorio seguro del servidor `/uploads/cv_masivo/` durante el ciclo de lectura, siendo depurados automáticamente tras completar la respuesta JSON hacia el cliente.
- **Sincronización con FastData / Kafka (Arquitectura Target):** Tras la persistencia de las obras creadas, se emite un evento al tópico `fija.cv.itemplan.created.v1` conteniendo el ID de lote, el código de Itemplan, la EECC adjudicada y los metadatos inmobiliarios para sincronización analítica y orquestación con sistemas corporativos.

---

## 8. Especificación Transaccional, Consultas SQL y Entidades de Base de Datos

### 8.1 Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas / Consultadas | Descripción del Impacto |
| :--- | :---: | :--- | :--- |
| `planobra` | `INSERT` | `itemplan`, `idSubProyecto`, `idEmpresaColab`, `nombreProyecto`, `fecha_registro`, `idEstadoPlan`, `longitud`, `latitud`, `cant_factor_plan`, `estado_edificio`, `tipo_proyecto` | Persistencia del registro maestro del Itemplan para las filas exitosas. |
| `subproyecto` | `SELECT` | `idSubProyecto`, `subProyectoDesc`, `estado` | Validación de existencia y vigencia del subproyecto. |
| `empresacolab` | `SELECT` | `idEmpresaColab`, `empresaColabDesc`, `estado` | Consulta de la contratista asignada por geocodificación. |
| `central` / `zonal` | `SELECT` | `idCentral`, `idZonal`, `coordenadas` | Resolución geoespacial territorial por latitud y longitud. |
| `itemplan_estacion_partida_ba` | `INSERT` | `itemplan`, `idEstacion`, `codigo_partida` | Inyección automática de partidas estándar de diseño (10001-3 / DC). |
| `log_planobra` | `INSERT` | `itemplan`, `idUsuario`, `fecha_registro`, `actividad` | Registro inmutable de auditoría para trazabilidad de la carga masiva. |

### 8.2 Consultas SQL Clave y Procedimiento de Geocodificación

```sql
-- 1. Consulta de Resolución Geoespacial de EECC por Coordenadas (RN-CV-01, RN-CV-02)
SELECT 
    c.idCentral,
    c.idZonal,
    ec.idEmpresaColab,
    ec.empresaColabDesc
FROM central c
INNER JOIN subproyecto_central sc ON sc.idCentral = c.idCentral
INNER JOIN empresacolab ec ON ec.idEmpresaColab = sc.idEmpresaColab
WHERE ST_Contains(c.geometria_zona, ST_SetSRID(ST_Point(:longitudFormateada, :latitudFormateada), 4326))
  AND sc.idSubProyecto = :idSubProyecto
LIMIT 1;

-- 2. Inserción Atómica de Obra Crecimiento Vertical (Happy Path)
INSERT INTO planobra (
    itemplan,
    idSubProyecto,
    idEmpresaColab,
    nombreProyecto,
    fecha_registro,
    idEstadoPlan,
    longitud,
    latitud,
    cant_factor_plan,
    estado_edificio,
    tipo_proyecto,
    usuario_registro
) VALUES (
    :itemplanGenerado,
    :idSubProyecto,
    :idEmpresaColabCalculada,
    :nombreProyecto,
    NOW(),
    1, -- Estado inicial: PRE-REGISTRO
    :longitud,
    :latitud,
    :numeroDepartamentos,
    :estadoEdificio,
    :tipoProyecto,
    :idUsuarioSesion
);

-- 3. Inyección Mandatoria de Partida de Diseño (RN-FIJ-016)
INSERT INTO itemplan_estacion_partida_ba (
    itemplan,
    idEstacion,
    codigo_partida,
    estado
) VALUES (
    :itemplanGenerado,
    4, -- Estación Diseño
    '10001-3', -- Partida estándar diseño CV
    'ACTIVO'
);
```

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar la correspondencia físico-lógica con el sistema legacy PlanObra 2.0 (AS-IS), garantizando que los equipos de ingeniería y arquitectura target dispongan de los identificadores exactos extraídos del código fuente de producción.

- **Ruta HTTP Real:** `http://po.localhost/obra2.0/getRegCvMasivo`
- **ID Permiso DB:** `320` (`REGISTRO ITEMPLAN MASIVO CV`, Padre ID: `233`, Módulo Paquetizado: `2`)
- **Controlador Backend:** `C_registro_itemplan_cv_masivo.php` (`application/controllers/cf_crecimiento_vertical/`)
- **Vista Física UI:** `v_registro_itemplan_cv_masivo.php` (`application/views/vf_crecimiento_vertical/`)
- **Modelo SQL Backend:** `m_registro_itemplan_cv_masivo.php` (`application/models/mf_crecimiento_vertical/`)
- **Mapeo de Funciones Legacy:**
  * `$this->lib_utils->getHTMLPermisos($permisos, 233, 320, 2)`: Valida privilegios del usuario para renderizar la pantalla.
  * `cargarArchivoRegistroMasivoCV()`: Función controladora receptora de la petición Multipart.
  * `formatearCoordenadas($coord)`: Función que ejecuta la expresión regular y formateo `(-##.#####)`.
  * `getEeccByCoordenadas($lat, $lng, $idSubProyecto)`: Función en modelo que devuelve el ID y descripción de la contratista zonal.
  * `insertarItemplanCV($data)`: Persistencia del expediente y llamada a la asignación de partidas de diseño.
- **Componentes Javascript del Cliente:**
  * Librería DataTables inicializada sobre `#tablaResultadosCV` con botones `print`, `excel` y búsqueda dinámica.
  * Plugin de carga circular `circliful` / progress bar que recibe el estado del upload y alcanza el `100%` al completar la promesa AJAX.