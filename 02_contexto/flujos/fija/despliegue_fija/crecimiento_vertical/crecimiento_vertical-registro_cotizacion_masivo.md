---
flow_id: "FL-FIJ-RT-CV_COTIZACIONES_MASIVO"
name: "Flujo Oficial de Registro Masivo Cotizaciones CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-233"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-061"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/CV/Cotizaciones/masivo"
  permission_db_id: 448
  controller: "cf_crecimiento_vertical/C_registro_itemplan_cv_masivo"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_CV_Cotizaciones_masivo.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-002"
  - "RN-FIJ-016"
  - "RN-FIJ-036B"
---

# Flujo Oficial de Registro Masivo Cotizaciones CV (`/CV/Cotizaciones/masivo`)

> **Identificador del Flujo:** `FL-FIJ-RT-CV_COTIZACIONES_MASIVO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PADRE-233`](../crecimiento_vertical.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php`  
> **Permiso DB:** `Permiso DB 448: "Registro Masivo Cot. CV"` (Módulo: `2 - Red Fija`, Menú Padre: `233 - Crecimiento Vertical`). Perfiles autorizados: `TERRITORIO_INGENIERIA_VERTICAL_GESTOR (129)`, `TERRITORIO_INGENIERIA_GESTOR (145)`, `TERRITORIO_INGENIERIA_JEFE (132)`, `TERRITORIO_INGENIERIA_SOPORTE (126)`, `OWNER (93)`, `TI_SOPORTE (149)`, `SOPORTE (101)`, `ADMINISTRADOR (4)`  
> **Ruta Endpoint:** `/CV/Cotizaciones/masivo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-061`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-002`, `RN-FIJ-016`, `RN-FIJ-036B`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna la carga, auditoría, pre-validación e inyección transaccional masiva de costos de cotización (Mano de Obra y Materiales) para obras adscritas al proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/CV/Cotizaciones/masivo`, los gestores de obra y analistas de ingeniería cargan plantillas estructuradas de cotizaciones, validan la existencia y estado operacional de los Itemplans contra la base de datos central (`planobra`), calculan y verifican los baremos aplicables por tipo de factor planificado (`pqt_baremo_x_subpro_x_partida_mo` según departamentos o bloques de verticalización), corroboran la vigencia de preciarios zonales (`pqt_preciario`) y asocian los importes económicos en `planobra_po` (Órdenes de Pedido de Mano de Obra) y `planobra_po_detalle_partida`, actualizando las banderas de cotización en `planobra` (`has_cotizacion = 1`, `flg_cotiza_red = 1`), habilitando la transición presupuestal de la obra sin intervención manual fila por fila.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Integratel Vertical (TERRITORIO_INGENIERIA_VERTICAL_GESTOR) | Gestor Territorio e Ingeniería (TERRITORIO_INGENIERIA_GESTOR) | Jefe de Territorio e Ingeniería (TERRITORIO_INGENIERIA_JEFE) | Soporte TI / Administrador (TI_SOPORTE / ADMINISTRADOR) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Cotización Masiva** | **A / R** | R | C | I | **S** (Valida Permiso DB 448, Padre 233, Módulo 2) |
| **2. Carga y Lectura de Archivo de Cotizaciones** | **A / R** | R | C | I | **S** (Parsea estructura tabular del archivo Excel) |
| **3. Pre-validación Masiva de Itemplans** | **A / R** | R | C | I | **S** (Comprueba existencia en `planobra` y estado de cotización) |
| **4. Validación de Preciarios y Baremos Paquetizados** | C | C | **A** | I | **S** (Calcula baremos y tarifas zonales vigentes) |
| **5. Persistencia Transaccional de Cotizaciones** | **A / R** | R | C | I | **S** (Inyecta registros en `planobra_po` y actualiza `planobra`) |
| **6. Auditoría y Trazabilidad Operativa** | I | I | I | **A** | **S** (Registra bitácora en `log_planobra_po`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 448** (`Registro Masivo Cot. CV`), vinculado al menú padre `233` (`Crecimiento Vertical`), en el Módulo Paquetizado (`2`). Perfiles SSOT autorizados: `TERRITORIO_INGENIERIA_VERTICAL_GESTOR (129)`, `TERRITORIO_INGENIERIA_GESTOR (145)`, `TERRITORIO_INGENIERIA_JEFE (132)`, `TERRITORIO_INGENIERIA_SOPORTE (126)`, `OWNER (93)`, `TI_SOPORTE (149)`, `SOPORTE (101)`, `ADMINISTRADOR (4)`.
2. **Obras Creadas en Sistema:** Los códigos de obra (`itemplan`) remitidos en la plantilla deben existir formalmente en la tabla `planobra` y pertenecer al proyecto Cableado de Edificios (CV, Proyecto ID: 21).
3. **Estado Operacional Apto:** Los expedientes deben encontrarse en estados que admitan cotización de red o análisis de presupuesto (`idEstadoPlan NOT IN (4, 5, 6)`).
4. **Preciarios Configurables Vigentes:** Debe existir una correlación válida entre la EECC adjudicada, la zonal geográfica de la obra y el preciario paquetizado activo en `pqt_preciario`.

### 2.2 Estructura del Archivo Origen y Mapeo Canónico de Campos
| Posición | Campo en Archivo Excel | Columna Destino BD | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `planobra.itemplan` | VARCHAR(13) | Código de la obra. Valida pertenencia a Proyecto CV (21) y estado activo. |
| 02 | `SUBPROYECTO` | `subproyecto.subProyectoDesc` | VARCHAR(100) | Tipo de despliegue vertical (Residencial, Negocios, Integral, Condominios). |
| 03 | `FACTOR_MEDICION` | `pqt_baremo.departamentos` | INT | Número de departamentos o bloques para determinar escala de baremo. |
| 04 | `COSTO_MO` | `planobra_po.costo_total` | DECIMAL(10,2) | Monto total liquidado por baremo de mano de obra y preciario zonal. |
| 05 | `OBSERVACION` | `log_planobra_po.descripcion` | VARCHAR(255) | Glosa descriptiva o justificación del lote de cotización. |

### 2.3 Catálogos de Dominio Asociados

#### 2.3.1 Subproyectos de Crecimiento Vertical (Proyecto ID: 21)
| ID Subproyecto | Nombre de Subproyecto | Modalidad de Red | Tipo Factor Medición | Lógica de Baremación |
|:---:|---|:---:|:---:|---|
| `96` | CV RESIDENCIAL | Bucle | Departamentos (1) | Baremo base hasta 10 dptos, escala 11-25 y adicional por dpto > 25 |
| `97` | CV RESIDENCIAL INTEGRAL | Integral | Departamentos (1) | Baremo integral unificado por edificio |
| `98` | CV NEGOCIOS | Bucle | Bloques / UI (1) | Baremación paquetizada comercial |
| `99` | CV NEGOCIOS INTEGRAL | Integral | Bloques / UI (1) | Baremación paquetizada integral comercial |
| `395` | CV EDIFICIOS PRIVADOS | Bucle | Departamentos (1) | Esquema baremo vertical estándar |
| `396` | CV EDIFICIOS PRIVADOS INTEGRAL | Integral | Departamentos (1) | Esquema baremo vertical integral |
| `463` | CV CONDOMINIOS | Bucle | Departamentos (1) | Esquema baremo multidomiciliario |
| `464` | CV CONDOMINIOS INTEGRAL | Integral | Departamentos (1) | Esquema baremo integral multidomiciliario |

#### 2.3.2 Estaciones y Tipos de Preciario Involucrados
| ID Estación | Descripción Estación | Código de Partida PQT | Descripción Partida / Actividad |
|:---:|---|:---:|---|
| `2` | COAXIAL | `pqe.id_tipo_partida IN (3, 4)` | Tendido y conectorización coaxial para riser vertical |
| `5` | FIBRA ÓPTICA (FO) | `pqe.id_tipo_partida IN (7, 8)` | Fusión, splitters y cajas de distribución vertical (NAP) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Carga y Registro Masivo de Cotizaciones CV
1. **Paso 1 (Contextualización y Descarga):** El gestor accede a la ruta `/CV/Cotizaciones/masivo` y descarga la plantilla oficial de carga masiva haciendo clic en `#btn_generar_ejemplo`.
2. **Paso 2 (Adjuntar Plantilla Diligenciada):** El usuario selecciona y carga el archivo Excel a través del control `#fileExcelKit`.
3. **Paso 3 (Pre-validación de Obras):** Al presionar `#btn_procesar`, el backend ejecuta la lectura del archivo, valida que los Itemplans pertenezcan al Proyecto Crecimiento Vertical (Proyecto ID: 21), verifica que no se encuentren en estados terminales (`idEstadoPlan NOT IN (4, 5, 6)`) y corrobora la vigencia de tarifas en `pqt_preciario`.
4. **Paso 4 (Pre-visualización de Resultados):** El sistema renderiza la grilla `#tablaItemPlans` dentro del contenedor `#contTablaItems`, detallando el estado de cada registro (Válido / Observado) con montos de Mano de Obra calculados.
5. **Paso 5 (Inyección Transaccional Atómica):** Tras la confirmación del usuario, el sistema inicia una transacción en base de datos:
   - Inserta las órdenes de pedido en `planobra_po` y el detalle en `planobra_po_detalle_partida`.
   - Asienta el registro en `detalleplan`.
   - Actualiza las banderas presupuestales en `planobra` (`has_cotizacion = 1`, `flg_cotiza_red = 1`).
   - Registra la trazabilidad inmutable en `log_planobra_po`.
6. **Paso 6 (Cierre y Notificación):** El sistema confirma la transacción de forma definitiva, despliega un modal con el balance del lote y habilita la descarga del comprobante de registro.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio: Acceso a Consola"]
        node_start(["🟢 Inicio: Acceso a Consola de Cotizaciones Masivas CV"]) --> node_auth{"❓ ¿Sesión y Permiso DB 448 válidos?"}
        node_auth -- "No" --> node_err_auth["🔴 Bloqueo de Acceso (MSG-GLO-001)"]
        node_auth -- "Sí" --> node_ui["Renderizar Consola Web Masiva"]
    end

    subgraph CARGA["Fase 1: Ingesta y Pre-validación"]
        node_ui --> node_upload["Gestor adjunta archivo Excel en formulario"]
        node_upload --> node_click_proc["Clic en Botón Procesar Lote"]
        node_click_proc --> node_query_db["Consultar Existencia de Obras y Catálogo CV"]
        node_query_db --> node_eval_items{"❓ ¿Existen observaciones en el lote?"}
        node_eval_items -- "Sí" --> node_render_obs["Resaltar Filas Observadas en Grilla de Resultados"]
        node_render_obs --> node_wait_user["🟡 Corrección Requerida por el Usuario en Archivo"]
    end

    subgraph PERSISTENCIA["Fase 2: Persistencia Transaccional"]
        node_eval_items -- "No" --> node_calc_baremo["Calcular Baremos y Tarifas Zonales de Mano de Obra"]
        node_calc_baremo --> node_confirm["Gestor Confirma Registro Definitivo del Lote"]
        node_confirm --> node_tx["Iniciar Transacción Atómica en Base de Datos"]
        node_tx --> node_crear_po["Crear Órdenes de Pedido y Detalle de Mano de Obra"]
        node_crear_po --> node_actualizar_plan["Actualizar Indicadores Presupuestales en Obra"]
        node_actualizar_plan --> node_bitacora["Registrar Auditoría en Bitácora Transaccional"]
        node_bitacora --> node_commit["Confirmar Transacción Definitiva"]
    end

    subgraph FIN["Cierre del Proceso"]
        node_commit --> node_success["Desplegar Confirmación de Éxito en Pantalla (MSG-FIJ-INF-001)"]
        node_success --> node_end(["🔴 Fin del Proceso: Lote de Cotizaciones Registrado"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor Integratel Vertical (TERRITORIO_INGENIERIA_VERTICAL_GESTOR)
    participant UI as Consola Web (/CV/Cotizaciones/masivo)
    participant BE as Orquestador Backend CV
    participant MCot as Gestor Cotizaciones (M_cotizacion_po)
    participant MPqt as Gestor Baremos (M_PartidasPaquetizadas)
    participant DB as Base de Datos

    G->>UI: 1. Adjunta plantilla Excel (#fileExcelKit) y pulsa Procesar (#btn_procesar)
    UI->>BE: 2. Transmite archivo para pre-validación
    BE->>MCot: 3. Validar existencia y estado de obras
    MCot->>DB: 4. Consultar Itemplans en planobra (Proyecto ID 21, idEstadoPlan)
    DB-->>MCot: 5. Retorna obras encontradas y vigentes
    BE->>MPqt: 6. Consultar baremos y preciarios zonales
    MPqt->>DB: 7. Recuperar factores en pqt_baremo y costos en pqt_preciario
    DB-->>MPqt: 8. Retorna factores y costos unitarios
    BE-->>UI: 9. Retorna balance y pre-visualización tabular
    UI-->>G: 10. Despliega grilla #tablaItemPlans con montos calculados
    
    G->>UI: 11. Confirma ejecución de registro transaccional
    UI->>BE: 12. Enviar confirmación de lote validado
    BE->>DB: 13. Abrir Transacción Atómica
    BE->>MCot: 14. Asentar órdenes de pedido y detalle
    MCot->>DB: 15. Insertar en planobra_po, planobra_po_detalle_partida y detalleplan
    BE->>MCot: 16. Actualizar banderas presupuestales de las obras
    MCot->>DB: 17. Actualizar has_cotizacion=1 y flg_cotiza_red=1 en planobra
    MCot->>DB: 18. Registrar bitácora en log_planobra_po
    BE->>DB: 19. Confirmar Transacción (COMMIT)
    BE-->>UI: 20. Responder confirmación exitosa del lote (MSG-FIJ-INF-001)
    UI-->>G: 21. Modal de éxito y refresco de consola
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#fileExcelKit` | File Input (`.xlsx`, `.xls`) | Formato multipart/form-data | Permite adjuntar el archivo que contiene la nómina de Itemplans a cotizar. |
| `#btn_generar_ejemplo` | Botón Acción | Plantilla oficial de cotización CV | Descarga el archivo Excel modelo con la estructura tabular requerida por el sistema. |
| `#btn_procesar` | Botón Acción (Submit) | Endpoint `/CV/Cotizaciones/masivo` | Dispara el análisis, cálculo de baremos y renderizado previo del lote. |
| `#contTablaItems` | Contenedor Dinámico | Grilla de resultados | Contenedor que aloja la tabla dinámica `#tablaItemPlans`. |
| `#tablaItemPlans` | DataTable Operativa | `planobra`, `pqt_preciario` | Despliega columnas: NRO, ITEMPLAN, SUBPROYECTO, EECC, NOMBRE PROYECTO, FECHA REGISTRO, OBSERVACIÓN. |
| `#contProgres` | Widget / Barra de Progreso | Temporizador / AJAX Loader | Informa el porcentaje de avance de lectura y persistencia del archivo. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Bloqueo transaccional | La sesión ha expirado, recargue la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 448 para Registro Masivo Cot. CV |
| **Archivo no adjuntado** | `MSG-FIJ-016C` | `FILE_NOT_FOUND` | Validación Frontend / Ingesta | Cancelación de operación | Debe seleccionar un archivo Excel válido para procesar |
| **Formato de plantilla inválido** | `MSG-FIJ-016D` | `INVALID_FILE_TYPE` | Integridad de Insumos | Rechazo de carga | Formato no admitido; debe adjuntar un archivo Excel válido (.xlsx, .xls) |
| **Itemplans inexistentes o no CV** | `MSG-FIJ-016E` | `ITEMPLAN_NOT_CV` | Regla Operativa de Negocio | Resaltado en grilla | Se detectaron Itemplans que no existen o no corresponden al proyecto Crecimiento Vertical |
| **Obra en estado no elegible** | `MSG-FIJ-016F` | `ITEMPLAN_TERMINAL_STATE` | Ciclo de Vida del Plan | Bloqueo por fila | El Itemplan se encuentra en estado Cancelado o Terminado y no admite cotización |
| **Preciario zonal no configurado** | `MSG-FIJ-016G` | `PRICE_LIST_NOT_FOUND` | Parametrización de Costos | Observación operativa | No se encontró preciario paquetizado vigente para la zonal y EECC de la obra |
| **Registro exitoso del lote** | `MSG-FIJ-INF-001` | `SUCCESS_BATCH` | Operaciones Fija | Confirmación en modal | Las cotizaciones fueron registradas exitosamente en el sistema |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Auditoría Transaccional Obligatoria):** Todo proceso de mutación masiva de costos y órdenes de pedido debe registrar traza inmutable en `log_planobra_po`.
* **`RN-GLO-002` (Control de Sesión y Autenticación Activa):** Requiere sesión activa y Permiso DB `448` (`Registro Masivo Cot. CV`) vinculado al menú padre `233` en Módulo `2`.
* **`RN-FIJ-002` (Cotización y Baremación de Partidas de Planta Externa / Vertical):** Los costos de Mano de Obra se calculan aplicando los baremos paquetizados según la cantidad de departamentos y partidas vigentes.
* **`RN-FIJ-016` (Inyección Masiva de Costos de Cotización en Obras CV):** Permite consolidar lotes de cotizaciones en una única transacción atómica, actualizando el análisis de costos y fijando los flags `has_cotizacion = 1` y `flg_cotiza_red = 1` en `planobra`.
* **`RN-FIJ-036B` (Consistencia y Validación Previa de Obras Paquetizadas):** No se permite la persistencia de cotizaciones en obras con estados terminales (Cancelado, Terminado) o sin correlación zonal activa en `pqt_preciario`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga, Validación Masiva y Registro Transaccional de Cotizaciones CV (`HU-FIJ-061`)
* **Propósito Operativo:** Proveer una consola unificada para la ingesta masiva, pre-validación técnica de consistencia y registro atómico de cotizaciones económicas de Mano de Obra y Materiales en proyectos de Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), automatizando la verificación de existencia de obras en `planobra`, la baremación paquetizada según factor de departamentos (`pqt_baremo_x_subpro_x_partida_mo`) y la persistencia de costos en `planobra_po`.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `448` (`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TI_SOPORTE`, `ADMINISTRADOR`). Archivo Excel (`.xlsx`, `.xls`) adjuntado en `#fileExcelKit` con columnas de identificación y parámetros de verticalización.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Ingesta Masiva y Pre-validación Tabular de Itemplans:** Parsea el archivo Excel fila por fila. Extrae los Itemplans y ejecuta la validación: verifica que pertenezcan a Crecimiento Vertical (Proyecto 21), que no se encuentren en estados terminales (`idEstadoPlan NOT IN (4, 5, 6)`) y valida su correspondencia geográfica (Zonal, Central, EECC). Renderiza la grilla `#tablaItemPlans` en `#contTablaItems` con 7 columnas informativas (NRO, ITEMPLAN, SUBPROYECTO, EECC, NOMBRE PROYECTO, FECHA REGISTRO, OBSERVACIÓN).
  - **Eje 2: Liquidación de Baremos Paquetizados y Verificación de Preciarios Zonales:** Evalúa el factor de medición planificado en departamentos: aplica baremo base hasta 10 dptos, escala de 11 a 25 dptos, o cálculo excedente por departamento adicional en el catálogo de baremos (`pqt_baremo_x_subpro_x_partida_mo`). Cruza con los costos unitarios del preciario por EECC y Zonal (`pqt_preciario`).
  - **Eje 3: Inyección Transaccional Atómica y Registro de Auditoría:** Inicia la persistencia atómica en base de datos. Inserta las órdenes de pedido y detalle en `planobra_po`, `planobra_po_detalle_partida`, `log_planobra_po` y `detalleplan`. Actualiza las banderas de cotización en `planobra` (`has_cotizacion = 1`, `flg_cotiza_red = 1`). Para subproyectos integrales, ejecuta la integración con sistemas externos y genera automáticamente la planilla de mano de obra. Registra la traza inmutable en `log_planobra_po` y confirma definitivamente la transacción.
* **Resultado y Efecto de Negocio:** Habilitación presupuestal inmediata y masiva de predios verticales, eliminando el cuello de botella de cotizaciones individuales y garantizando trazabilidad financiera auditable.
* 📌 *Traza Legacy de Verificación:* Métodos `registrarCotizacionesCvMasivo()`, `validarItemplanCotizacionMasiva()`, `regItemplanCvMasivo()`, `insertItemplan()`, `savePoMo()` y `getArrayPartidasToPO()` en `controllers/cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php`, vista `views/vf_crecimiento_vertical/v_registro_itemplan_cotizacion_cv_masivo.php` y modelos `mf_cotizacion/M_cotizacion_po.php` y `mf_pqt_terminado/m_pqt_terminado.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Cotizaciones (`/validaCotizacion`):** Los registros inyectados quedan disponibles para revisión y visto bueno por parte del área presupuestal.
2. **Generación de Solicitudes de Orden de Compra (`/solicitudOC`):** Los montos de Mano de Obra calculados alimentan las solicitudes de OC en SAP.
3. **Consola Detalle de Obra (`/detalleObra`):** Muestra el estado de cotización aprobado y el importe económico asignado al proyecto de verticalización.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga y Pre-validación Exitosa de Cotizaciones Masivas (Happy Path)
* **Dado que** un Gestor Integratel Vertical (`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`) con Permiso DB `448` accede a la consola de cotizaciones masivas,
* **Cuando** adjunta una plantilla Excel con `"15"` obras válidas del proyecto Crecimiento Vertical (Proyecto ID: 21) y hace clic en `"Procesar"`,
* **Entonces** el sistema valida que las 15 obras existen en `planobra`, calcula los baremos y costos unitarios correspondientes, despliega la grilla de pre-visualización con el 100% de filas en estado `"Válido"` y habilita la confirmación del registro.

#### Escenario 2: Detección y Aislamiento de Filas Observadas
* **Dado que** la plantilla cargada incluye `"10"` obras válidas y `"2"` Itemplans inexistentes o pertenecientes a otro proyecto,
* **Cuando** se ejecuta la validación masiva,
* **Entonces** el sistema resalta en color de advertencia las 2 filas observadas, detalla la causa específica de inconsistencia en la columna OBSERVACIÓN y mantiene bloqueado el registro de dichas filas.

#### Escenario 3: Inyección Transaccional Atómica de Cotizaciones
* **Dado que** un lote de `"20"` cotizaciones ha sido pre-validado satisfactoriamente sin ninguna observación,
* **Cuando** el usuario confirma la operación de registro masivo,
* **Entonces** el sistema abre una transacción en base de datos, inserta los 20 registros en `planobra_po` y `planobra_po_detalle_partida`, actualiza las banderas `has_cotizacion` y `flg_cotiza_red` en `planobra`, consolida los cambios y notifica el éxito mediante un modal con el resumen del lote (`MSG-FIJ-INF-001`).

#### Escenario 4: Control de Acceso por Permiso RBAC
* **Dado que** un usuario sin Permiso DB `448` intenta acceder directamente a la consola o solicitar la validación masiva,
* **Cuando** la solicitud llega al orquestador backend,
* **Entonces** el sistema intercepta la petición, bloquea la ejecución y redirige al usuario con el mensaje formal `MSG-GLO-001` de acceso denegado.
