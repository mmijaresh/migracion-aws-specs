---
flow_id: "FL-FIJ-RT-GETREGCVINTEGRALMASIVO"
name: "Flujo Oficial de Registro Masivo Itemplan CV Integral"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-233"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-065"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getRegCvIntegralMasivo"
  permission_db_id: 398
  controller: "cf_crecimiento_vertical/C_reg_itemplan_cv_integral_masivo"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getRegCvIntegralMasivo.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
  - "RN-FIJ-035"
  - "RN-FIJ-038"
---

# Flujo Oficial de Registro Masivo Itemplan CV Integral (`/getRegCvIntegralMasivo`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETREGCVINTEGRALMASIVO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PADRE-233`](../crecimiento_vertical/crecimiento_vertical.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_crecimiento_vertical/C_reg_itemplan_cv_integral_masivo.php`  
> **Permiso DB:** `Permiso DB 398: "Registro Masivo Integral"` (Módulo: `2 - Red Fija`, Menú Padre: `237 - Gestion Integral`). Perfiles autorizados: `ADMINISTRADOR`, `VALD MAN PLANTA`, `SOPORTE`, `GESTOR DE OBRA`  
> **Ruta Endpoint:** `/getRegCvIntegralMasivo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-065`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`, `RN-FIJ-035`, `RN-FIJ-038`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna la carga, validación geográfica, determinación de central de red y generación masiva de expedientes de obra (`itemplan`) para proyectos de **Cableado de Edificios (Crecimiento Vertical - CV Integral, Proyecto ID: 21)**. A través de la consola unificada `/getRegCvIntegralMasivo`, los gestores de obra y administradores importan archivos tabulares estructurados en formato Excel conteniendo los datos técnicos y de localización de las obras, disparando la resolución espacial automática de la Central telefónica MDF más cercana a partir de las coordenadas geográficas (latitud/longitud), la determinación determinística de la Zonal, la asignación de la Empresa Colaboradora (EECC) adjudicataria, el cálculo del estado operacional inicial (Pre-Diseño para subproyectos de verticalización y Pre-Registro para el resto), y la persistencia transaccional en lote en el repositorio maestro de obras (`planobra`), garantizando la trazabilidad integral de despliegue sin captura manual obra por obra.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra (GESTOR DE OBRA) | Jefe de Obra EECC (JEFE DE OBRA EECC) | Validador PQT (VALIDADOR PQT) | Administrador / Soporte (ADMINISTRADOR / SOPORTE) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Registro Masivo CV** | **A / R** | C | I | **A** | **S** (Valida Permiso DB 398, Padre 237, Módulo 2) |
| **2. Carga y Lectura de Plantilla Excel** | **A / R** | C | I | I | **S** (Parsea estructura tabular del archivo Excel) |
| **3. Validación Geográfica y Espacial de Coordenadas** | **A / R** | C | I | I | **S** (Resuelve Central MDF cercana y geocercado WGS84) |
| **4. Asignación de Zonal, EECC y Estado Operativo** | C | C | **A** | I | **S** (Deriva Zonal, Contratista y Estado Pre-Diseño / Pre-Registro) |
| **5. Persistencia Transaccional en Lote de Obras** | **A / R** | C | **A** | **A** | **S** (Inyecta registros en `planobra` y `planobra_cotizacion`) |
| **6. Auditoría y Trazabilidad Operativa** | I | I | I | **A** | **S** (Registra bitácora en grilla de resultados y log operativo) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 398** (`Registro Masivo Integral`), vinculado al menú padre `237` (`Gestion Integral`), en el Módulo Paquetizado (`2`). Perfiles SSOT autorizados: `ADMINISTRADOR (4)`, `VALD MAN PLANTA (77)`, `SOPORTE (101)`, `GESTOR DE OBRA (92)`.
2. **Plantilla Oficial Diligenciada:** El archivo debe ceñirse a la estructura canónica de 8 columnas requeridas en formato `.xls` o `.xlsx`, sin fórmulas aritméticas ni funciones de hoja de cálculo en las celdas de coordenadas.
3. **Catálogo de Proyectos y Subproyectos Válidos:** El nombre del proyecto macro debe corresponder a Cableado de Edificios (`CABLEADO DE EDIFICIOS (CV)`, Proyecto ID: 21), y el subproyecto debe existir formalmente en el catálogo maestro (`subproyecto`).
4. **Coordenadas Geográficas Válidas (WGS84):** La longitud y latitud deben ser valores numéricos decimales correspondientes a territorio peruano dentro del radio de cobertura de una Central MDF inventariada.

### 2.2 Estructura del Archivo Origen y Mapeo Canónico de Campos (8 Columnas Obligatorias)
| Posición | Columna en Archivo Excel | Campo Destino en Base de Datos | Tipo de Dato | Transformación y Regla Operativa Aplicada |
|:---:|---|---|---|---|
| 01 | `PROYECTO` | `planobra.idProyecto` | VARCHAR(100) | Resuelve el ID del proyecto mediante catálogo (`CABLEADO DE EDIFICIOS (CV)`, ID: 21). Campo obligatorio. |
| 02 | `SUBPROYECTO` | `planobra.idSubProyecto` | VARCHAR(100) | Resuelve el ID unívoco de subproyecto en `subproyecto`. Campo obligatorio. |
| 03 | `LONGITUD` | `planobra.coordX` | DECIMAL(11,6) | Coordenada X en grados decimales WGS84. Prohibido el uso de fórmulas Excel. |
| 04 | `LATITUD` | `planobra.coordY` | DECIMAL(11,6) | Coordenada Y en grados decimales WGS84. Prohibido el uso de fórmulas Excel. |
| 05 | `INDICADOR` | `planobra.indicador` | VARCHAR(100) | Código de indicador operativo o comercial de la obra. Campo obligatorio. |
| 06 | `NOMBRE PROYECTO` | `planobra.nombreProyecto` | VARCHAR(255) | Glosa descriptiva del plan o edificio a registrar. Se almacena en mayúsculas sostenidas. |
| 07 | `FECHA INICIO` | `planobra.fechaInicio` | DATE | Fecha estimada de inicio de trabajos. Convertida desde formato numérico serial Excel a YYYY-MM-DD. |
| 08 | `REQ COTIZACION` | `planobra.flg_cotiza_red` | VARCHAR(2) | Valores admitidos estrictamente: `SI` (asigna bandera 1) o `NO` (asigna bandera 2). |

### 2.3 Catálogos de Dominio Asociados

#### 2.3.1 Subproyectos de Crecimiento Vertical (Proyecto ID: 21)
| ID Subproyecto | Denominación Oficial de Subproyecto | Tipo Subproyecto | Plazo SLA | Impacto en Estado Inicial de Obra |
|:---:|---|:---:|:---:|---|
| `663` | CABLEADO DE EDIFICIOS RESIDENCIAL - INTEGRAL | Edificaciones (2) | 60 días | Transiciona de inmediato a `PRE-DISEÑO` (Estado ID: 2) |
| `665` | CABLEADO DE EDIFICIOS RESIDENCIAL OVERLAY - INTEGRAL | Edificaciones (2) | 60 días | Transiciona de inmediato a `PRE-DISEÑO` (Estado ID: 2) |
| `670` | MEGAPROYECTOS INTEGRAL | Edificaciones (2) | 60 días | Transiciona de inmediato a `PRE-DISEÑO` (Estado ID: 2) |
| `671` | MEGAPROYECTOS OVERLAY INTEGRAL | Edificaciones (2) | 60 días | Transiciona de inmediato a `PRE-DISEÑO` (Estado ID: 2) |
| `693` | CABLEADO DE EDIFICIO CTO EXPRESS | Edificaciones (2) | 60 días | Transiciona de inmediato a `PRE-DISEÑO` (Estado ID: 2) |
| `703` | CABLEADO DE EDIFICIO CTO EXPRESS - 2 CTO | Edificaciones (2) | 60 días | Transiciona de inmediato a `PRE-DISEÑO` (Estado ID: 2) |

#### 2.3.2 Catálogo Maestro de 28 Estaciones Técnicas de Red Fija
El alta masiva de expedientes de infraestructura y obras en Red Fija interactúa con el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido y empalmes) |
| 06 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 07 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 08 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 09 | `INST. TROBA` | Instalación de Trobadas HFC |
| 10 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 11 | `PIN` | Planta Interna (Salas MDF / Core) |
| 12 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 13 | `UM` | Última Milla de cliente final |
| 14 | `AT. CLIENTE` | Atención técnica y acometida |
| 15 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 16 | `FO_DIST` | Fibra Óptica Distribuidora |
| 17 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 19 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 20 | `LICENCIA` | Gestiones municipales y permisos viales |
| 21 | `ADICIONALES_EXTRA` | Obras complementarias no estandarizadas |
| 22 | `MANTENIMIENTO` | Mantenimiento preventivo y correctivo |
| 23 | `RUTA COAX` | Canalización y tendido coaxial |
| 24 | `TRANSPORTE` | Enlaces de alta capacidad / Backhaul |
| 25 | `POSTE` | Izado y mantenimiento de posteado |
| 26 | `INFRAESTRUCTURA` | Obras civiles, cámaras y canalizaciones |
| 27 | `SIN TAPA` | Regularización de buzones sin tapa |
| 28 | `TAPA DAÑADA` | Sustitución de tapas de buzón deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga Masiva de Obras CV Integral (Pestaña tab_registro)
1. **Paso 1 (Contextualización y Descarga):** El gestor operativo ingresa a la consola `/getRegCvIntegralMasivo`. Visualiza las instrucciones normativas de formato y descarga el archivo modelo de carga masiva (`modelo_registro_itemplan_masivo_integral.xlsx`).
2. **Paso 2 (Adjuntar Plantilla Diligenciada):** El usuario selecciona su archivo local a través del control `#fileExcelKit` (admitiendo extensiones `.xls` o `.xlsx`).
3. **Paso 3 (Disparo de Envío y Procesamiento Masivo):** Al accionar el botón de envío (`#import`), el indicador de progreso circular (`#contProgres` / `.easy-pie-tab2`) se activa actualizando el estado de avance porcentual.
4. **Paso 4 (Lectura y Reglas Bloqueantes Fila a Fila):**
   - El sistema analiza cada fila a partir de la fila 2.
   - Resuelve el `idProyecto` a partir del texto de la columna Proyecto. Si no existe o está en blanco, marca observación: `"DEBE INGRESAR EL PROYECTO."`.
   - Resuelve el `idSubProyecto` a partir de la descripción. Si no existe, marca observación: `"VERIFICAR QUE ESTE BIEN ESCRITO EL SUBPROYECTO."`.
   - Valida que las coordenadas de Longitud y Latitud sean valores numéricos y no contengan fórmulas de Excel. En caso de inconsistencia, marca: `"DEBE INGRESAR LA LONGITUD VALIDO2."` o `"DEBE INGRESAR LA LATITUD VALIDO."`.
   - Invoca el motor de cálculo espacial geográfico para ubicar la Central MDF más próxima en base a las coordenadas (`_getCentralCercana`), recuperando Zonal, Central y EECC. Si no encuentra nodo, marca: `"ERROR INTERNO, CENTRAL NO ENCONTRADO."` o `"VERIFICAR QUE ESTE BIEN ESCRITO LA ZONAL."`.
   - Valida que Indicador y Nombre de Plan no se encuentren vacíos.
   - Comprueba que el campo Requiere Cotización contenga estrictamente `SI` o `NO`.
5. **Paso 5 (Generación de Código de Obra y Persistencia en Lote):**
   - Para filas conformes, genera el código unívoco de `itemplan` asociando el correlativo de la Zonal y el Proyecto 21.
   - Evalúa el tipo de subproyecto: si corresponde a tipo 2 (Edificaciones), asigna estado `PRE-DISEÑO` (Estado ID: 2); si corresponde a otra tipología, asigna estado `PRE-REGISTRO` (Estado ID: 1).
   - Inyecta el lote de obras en `planobra` asignando fase anual activa, contratista adjudicada, indicador paquetizado y coordenadas geográficas.
   - Si requiere cotización, asienta el registro correspondiente en la tabla de cotizaciones (`planobra_cotizacion`).
6. **Paso 6 (Despliegue de Resultados y Auditoría):**
   - El indicador circular alcanza el 100%.
   - Renderiza la tabla dinámica `#data-table` dentro de `#contTablaItems` con 4 columnas consolidadas: NRO, ITEMPLAN, SUBPROYECTO y OBSERVACIÓN.
   - Si ocurrieron observaciones, el usuario visualiza el motivo exacto de rechazo por cada fila no procesada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio: Acceso a Consola de Registro Masivo"]
        node_start(["🟢 Inicio: Acceso a Registro Masivo Itemplan CV Integral"]) --> node_auth{"❓ ¿Sesión y Permiso DB 398 válidos?"}
        node_auth -- "No" --> node_err_auth["🔴 Bloqueo de Acceso (MSG-GLO-001)"]
        node_auth -- "Sí" --> node_ui["Renderizar Consola de Carga Masiva (v_registro_itemplan_cv_integral_masivo.php)"]
        node_ui --> node_download["Descargar Plantilla Excel Modelo de Carga"]
    end

    subgraph CARGA["Fase 1: Ingesta y Parseo de Plantilla"]
        node_download --> node_upload["Cargar Archivo Excel (.xls / .xlsx) en el Formulario"]
        node_upload --> node_click_proc["Hacer Clic en Procesar / Cargar Archivo (#import)"]
        node_click_proc --> node_read_excel["Lectura de Filas del Archivo mediante Motor Excel"]
        node_read_excel --> node_val_fields{"❓ ¿Campos Obligatorios de Fila Conformes?"}
        node_val_fields -- "No: Proyecto/Subproyecto inválido, Coordenadas Nulas o Fórmulas" --> node_log_err["Registrar Detalle de Error en Matriz Log Operativo"]
    end

    subgraph CALCULO["Fase 2: Georreferenciación y Resolución de Central"]
        node_val_fields -- "Sí" --> node_geo_calc["Calcular Central Más Cercana según Coordenadas (Latitud/Longitud)"]
        node_geo_calc --> node_resolve_zonal["Determinar Zonal, CentralPqt y Empresa Colaboradora (EECC)"]
        node_resolve_zonal --> node_gen_ip["Generar Código de Itemplan Único"]
        node_gen_ip --> node_eval_tipo{"❓ ¿Tipo de Subproyecto Edificaciones (Tipo 2)?"}
        node_eval_tipo -- "Sí" --> node_state_diseno["Asignar Estado Plan Pre-Diseño"]
        node_eval_tipo -- "No" --> node_state_registro["Asignar Estado Plan Pre-Registro"]
    end

    subgraph PERSISTENCIA["Fase 3: Persistencia Transaccional y Cierre"]
        node_state_diseno --> node_save_db["Registrar Itemplan en Base de Datos planobra y Trazabilidad"]
        node_state_registro --> node_save_db
        node_save_db --> node_log_err
        node_log_err --> node_check_rows{"❓ ¿Finalizó Lectura de Filas?"}
        node_check_rows -- "No" --> node_read_excel
        node_check_rows -- "Sí" --> node_render_table["Desplegar Resumen de Avances y Tabla de Consolidado / Errores (#data-table)"]
        node_render_table --> node_end(["🔴 Fin del Proceso: Carga Masiva Completada"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor de Obra (GESTOR DE OBRA)
    participant UI as Consola Web (/getRegCvIntegralMasivo)
    participant BE as Orquestador Backend (C_reg_itemplan_cv_integral_masivo)
    participant MUt as Gestor Utilidades (m_utils)
    participant DB as Base de Datos (planobra / cotizacion)

    G->>UI: 1. Adjunta plantilla Excel (#fileExcelKit) y envía formulario (#import)
    UI->>BE: 2. Transmite archivo binario para procesamiento
    BE->>MUt: 3. Resolver ID de Proyecto y Subproyecto por descripción
    MUt->>DB: 4. Consultar catálogo de proyectos y subproyectos
    DB-->>MUt: 5. Retorna identificadores resueltos
    BE->>BE: 6. Calcular Central MDF más cercana según Latitud y Longitud
    BE->>MUt: 7. Generar código correlativo único de Itemplan
    MUt->>DB: 8. Consultar último correlativo por Zonal y Proyecto
    DB-->>MUt: 9. Retorna nuevo correlativo de Itemplan
    BE->>DB: 10. Iniciar Transacción Atómica
    BE->>MUt: 11. Insertar lote de obras en planobra y cotizaciones
    MUt->>DB: 12. Inserción masiva en tabla planobra
    MUt->>DB: 13. Confirmar Transacción (COMMIT)
    BE-->>UI: 14. Retorna grilla consolidada de obras registradas y observaciones
    UI-->>G: 15. Renderiza tabla #data-table con estado de cada fila
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#fileExcelKit` | File Input (`.xlsx`, `.xls`) | Formato multipart/form-data | Permite adjuntar el archivo que contiene la nómina de obras CV Integral a registrar. Obligatorio. |
| `#import_form` | Formulario | Formulario multipart/form-data | Formulario de envío asíncrono para ingesta y validación del archivo. |
| `#import` | Botón Acción (Submit) | Endpoint `/getRegCvIntegralMasivo` | Dispara el parseo, cálculo espacial y persistencia en base de datos. |
| `#contProgres` | Widget / Progreso | Componente circular (`.easy-pie-tab2`) | Informa visualmente el avance porcentual (40%, 70%, 100%) durante la carga. |
| `#contTablaItems` | Contenedor Dinámico | Grilla de resultados | Contenedor HTML que aloja la tabla dinámica de resultados `#data-table`. |
| `#data-table` | DataTable Operativa | `planobra`, `subproyecto` | Despliega columnas: NRO, ITEMPLAN, SUBPROYECTO, OBSERVACIÓN. Permite verificar el éxito o error de cada fila. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Bloqueo de procesamiento | La sesión ha expirado, recargue la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Redirección al login | Acceso denegado: no cuenta con el Permiso DB 398 para Registro Masivo Integral |
| **Proyecto no especificado o erróneo** | `MSG-FIJ-001` | `ERR_PROYECTO_INVALID` | Ingesta de Datos | Bloqueo de fila en grilla | DEBE INGRESAR EL PROYECTO. |
| **Subproyecto inexistente o mal digitado** | `MSG-FIJ-002` | `ERR_SUBPROYECTO_INVALID` | Ingesta de Datos | Bloqueo de fila en grilla | VERIFICAR QUE ESTE BIEN ESCRITO EL SUBPROYECTO. |
| **Longitud geográfica inválida o con fórmula** | `MSG-FIJ-003` | `ERR_LONGITUD_INVALID` | Georreferenciación | Bloqueo de fila en grilla | DEBE INGRESAR LA LONGITUD VALIDO2. |
| **Latitud geográfica inválida o con fórmula** | `MSG-FIJ-004` | `ERR_LATITUD_INVALID` | Georreferenciación | Bloqueo de fila en grilla | DEBE INGRESAR LA LATITUD VALIDO. |
| **Central telefónica no encontrada por coordenadas** | `MSG-FIJ-005` | `ERR_CENTRAL_NOT_FOUND` | Cobertura de Red | Bloqueo de fila en grilla | ERROR INTERNO, CENTRAL NO ENCONTRADO. |
| **Zonal no determinada para la ubicación** | `MSG-FIJ-006` | `ERR_ZONAL_NOT_FOUND` | Cobertura Territorial | Bloqueo de fila en grilla | VERIFICAR QUE ESTE BIEN ESCRITO LA ZONAL. |
| **Indicador operativo vacío** | `MSG-FIJ-007` | `ERR_INDICADOR_EMPTY` | Integridad de Expediente | Bloqueo de fila en grilla | DEBE INGRESAR EL INDICADOR. |
| **Nombre de plan o proyecto vacío** | `MSG-FIJ-008` | `ERR_NOM_PROYECTO_EMPTY` | Integridad de Expediente | Bloqueo de fila en grilla | DEBE INGRESAR EL NOMBRE DEL PLAN. |
| **Requerimiento de cotización inválido** | `MSG-FIJ-009` | `ERR_REQ_COTIZACION_INVALID` | Parámetros Comerciales | Bloqueo de fila en grilla | DEBE INGRESAR SI O NO. |
| **Falla en transacción de base de datos** | `MSG-FIJ-010` | `ERR_DB_INSERT_BATCH` | Infraestructura / BD | Reversión transaccional | error interno en la Web PO |
| **Registro masivo satisfactorio** | `MSG-FIJ-011` | `SUCCESS_BATCH_REGISTER` | Operaciones Fija | Confirmación en pantalla | Se registraron los itemplans correctamente, si hay alguna observación verificar la tabla presente. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Auditoría Transaccional Obligatoria):** Todo proceso de creación masiva de expedientes de obra debe quedar registrado con usuario, fecha y trazabilidad auditable en el repositorio maestro de obras.
* **`RN-GLO-002` (Control de Sesión y Autenticación Activa):** Requiere sesión activa y Permiso DB `398` (`Registro Masivo Integral`) vinculado al menú padre `237` en Módulo `2`.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Toda obra creada adquiere un código unívoco de `itemplan` generado determinísticamente a partir de la zonal territorial y el identificador de proyecto.
* **`RN-FIJ-016` (Parámetros de Diseño y Carga Masiva en Cableado de Edificios / CV):** Norma la creación en lote de obras para proyectos de verticalización, resolviendo los parámetros de ingeniería según tipología.
* **`RN-FIJ-035` (Geocercado Bounding Box Perú para Coordenadas Geográficas):** Las coordenadas registradas en el archivo deben pertenecer a territorio nacional y no presentar fórmulas aritméticas ni inversiones entre latitud y longitud.
* **`RN-FIJ-038` (Control Preventivo de Cupo por Fase y Estado Inicial según Tipología):** Asigna la fase anual en curso (`ID_FASE_ANIO_CREATE_ITEMPLAN`) y bifurca el estado inicial: las obras de subproyectos tipo 2 (Edificaciones) inician en `PRE-DISEÑO` (Estado ID: 2), mientras que el resto de obras ingresan en `PRE-REGISTRO` (Estado ID: 1).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta, Validación Geográfica y Generación Masiva de Itemplans CV Integral
* **Propósito Operativo:** Permitir la importación y procesamiento en lote de expedientes de obra de cableado vertical integral a partir de una plantilla estructurada de Excel, resolviendo la Central MDF más cercana y creando automáticamente los registros en base de datos.
* **Criterios de Entrada:** Archivo Excel (`.xls` o `.xlsx`) cargado a través de `#fileExcelKit` con las 8 columnas requeridas: Proyecto, Subproyecto, Longitud, Latitud, Indicador, Nombre Proyecto, Fecha Inicio y Req Cotización.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Ingesta y Pre-validación Tabular:** Parsea el archivo fila a fila desde la fila 2. Valida la existencia del proyecto Cableado de Edificios [Proyecto ID: 21] y subproyecto. Verifica que las coordenadas no contengan fórmulas de Excel. Si alguna fila no cumple, registra la observación en la grilla y la excluye de la inserción.
  - **Eje 2: Georreferenciación y Resolución de Central:** Aplica el cálculo de distancia geográfica euclidiana/haversine para ubicar la Central MDF más cercana (`_getCentralCercana`), obteniendo Zonal, Central y EECC.
  - **Eje 3: Generación de Itemplan y Asignación de Estado:** Genera el correlativo de Itemplan único para cada registro válido. Asigna el estado `PRE-DISEÑO` para subproyectos de verticalización (tipo 2) y `PRE-REGISTRO` para los demás. Asigna la fase anual en curso.
  - **Eje 4: Persistencia Atómica en Lote:** Ejecuta la inserción masiva en `planobra` y `planobra_cotizacion` dentro de una transacción de base de datos. Si ocurre un fallo global, revierte los cambios; de lo contrario, confirma la transacción.
  - **Eje 5: Despliegue de Resultados y Auditoría:** Actualiza la barra de progreso al 100% y renderiza la grilla `#data-table` con el detalle de Itemplans generados y las observaciones encontradas.
* **Resultado y Efecto de Negocio:** Creación simultánea y controlada de múltiples expedientes de obra de verticalización con asignación espacial precisa de contrata y central telefónica, reduciendo los tiempos de tramitación inicial de semanas a minutos.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `regItemplanCvIntegralMasivo()`, `getTablaItems()` e `insertItemplan()` en `controllers/cf_crecimiento_vertical/C_reg_itemplan_cv_integral_masivo.php`, vista `views/vf_crecimiento_vertical/v_registro_itemplan_cv_integral_masivo.php` y modelos `mf_utils/m_utils.php` y `mf_crecimiento_vertical/m_crecimiento_vertical.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Diseño CV (`/bandejaCvDiseno`):** Las obras generadas en estado Pre-Diseño quedan disponibles inmediatamente para que la EECC y los diseñadores carguen los planos y metrados de verticalización.
2. **Consulta y Control de Obras (`/consultaObras`):** Los nuevos códigos de Itemplan se integran a las consultas gerenciales y operativas del sistema.
3. **Módulo de Cotización de Red (`/valCoti`):** En aquellas obras marcadas con requerimiento de cotización (`flg_cotiza_red = 1`), habilita el flujo de cotización presupuestal previa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Masiva Exitosa de Obras CV Integral (Happy Path)
* **Dado que** un Gestor de Obra (`GESTOR DE OBRA`) con Permiso DB `398` accede a la consola `/getRegCvIntegralMasivo`,
* **Cuando** adjunta una plantilla Excel con `"10"` registros válidos con coordenadas dentro del radio de centrales conocidas y hace clic en `"Aceptar"`,
* **Entonces** el sistema valida las 10 filas, calcula la central y zonal correspondiente, genera 10 códigos unívocos de Itemplan, los persiste en `planobra` con estado Pre-Diseño, muestra la barra al 100% y despliega la tabla `#data-table` con los 10 Itemplans generados sin observaciones.

#### Escenario 2: Detección y Aislamiento de Filas con Coordenadas Inválidas
* **Dado que** la plantilla cargada incluye `"8"` obras con datos correctos y `"2"` filas con coordenadas vacías o que contienen fórmulas de Excel,
* **Cuando** se procesa el archivo,
* **Entonces** el sistema persiste únicamente las 8 obras conformes y renderiza en `#data-table` las 2 filas rechazadas indicando `"DEBE INGRESAR LA LATITUD VALIDO."` o `"DEBE INGRESAR LA LONGITUD VALIDO2."`.

#### Escenario 3: Bloqueo de Acceso por Permiso RBAC Insuficiente
* **Dado que** un usuario sin Permiso DB `398` intenta navegar a `/getRegCvIntegralMasivo`,
* **Cuando** el sistema evalúa los permisos de sesión,
* **Entonces** el orquestador backend deniega el acceso y redirige al usuario a la pantalla de inicio de sesión (`login`).
