---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REVERSION_LICENCIA"
name: "Flujo Oficial de Reversión de Licencia"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "pqt_reversionLic"
  permission_db_id: 348
  controller: "cf_pqt_plan_obra/C_reversion_licencia.php"
  legacy_view: "vf_pqt_plan_obra/v_reversion_licencia.php"
  legacy_model: "mf_pqt_plan_obra/m_reversion_licencia.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_pqt_reversionLic.md"
  rag_collection: "code_docs_fija"
participants:
  - "TERRITORIO_INGENIERIA_GESTOR [ID: 145]"
  - "TERRITORIO_INGENIERIA_SOPORTE [ID: 126]"
  - "TERRITORIO_INGENIERIA_JEFE [ID: 132]"
  - "PLANACCESOS_TRANSPORTE_GESTOR [ID: 146]"
  - "TI_SOPORTE [ID: 149]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Reversión de Licencia (`pqt_reversionLic`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REVERSION_LICENCIA`  
> **Flujo Orquestador Padre:** [`consulta_obras_itemplan.md`](./consulta_obras_itemplan.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_pqt_plan_obra/C_reversion_licencia.php`  
> **Vista de Interfaz:** `vf_pqt_plan_obra/v_reversion_licencia.php`  
> **Modelo Transaccional:** `mf_pqt_plan_obra/m_reversion_licencia.php`  
> **Permiso DB:** Permiso DB 348 (`Reversión Licencia`), Menú Padre: `237 - Gestión Integral`, Módulo: `2 - Red Fija`. Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR [ID: 145]`, `TERRITORIO_INGENIERIA_SOPORTE [ID: 126]`, `TERRITORIO_INGENIERIA_JEFE [ID: 132]`, `PLANACCESOS_TRANSPORTE_GESTOR [ID: 146]`, `TI_SOPORTE [ID: 149]`  
> **Ruta Endpoint:** `pqt_reversionLic`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** RN-GLO-001, RN-GLO-002, RN-FIJ-001  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, gobernar y auditar el procedimiento operacional de **Reversión de Licencia de Itemplan** en obras de Red Fija, accesible mediante la ruta `pqt_reversionLic`. Esta consola permite a los perfiles de ingeniería y supervisión consultar planes de obra en estados operativos elegibles (`En Obra [3]`, `Pre Liquidado [9]`, `En Aprobación [20]`), evaluar si las estaciones técnicas vinculadas cuentan con licencia municipal registrada o aprobada, ejecutar la reversión controlada de la licencia (restituyendo el estado de la estación técnica a fase previa y liberando la obligatoriedad de la licencia) y auditar la trazabilidad histórica de reversiones registradas por usuario, estación y estampa cronológica.

### 1.2 Matriz RACI de Responsabilidades
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Hito | TERRITORIO_INGENIERIA_GESTOR [ID: 145] | TERRITORIO_INGENIERIA_JEFE [ID: 132] | TERRITORIO_INGENIERIA_SOPORTE [ID: 126] | TI_SOPORTE [ID: 149] | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Validación de Permiso** | **A / R** | C | C | I | **S** (Valida Permiso DB 348, Menú Padre 237, Módulo 2) |
| **2. Búsqueda y Filtrado de Obra por Itemplan** | **A / R** | C | C | I | **S** (Consulta registros en planobra y pre_diseno) |
| **3. Carga y Selección de Estación a Revertir** | **A / R** | C | I | I | **S** (Despliega estaciones con licencia en modalRevertLic) |
| **4. Ejecución Transaccional de Reversión** | **R** | **A** | C | I | **S** (Actualiza estado, desmarca licencia y persiste auditoría) |
| **5. Consulta de Historial y Log de Auditoría** | **A / R** | C | C | I | **S** (Renderiza tabla histórica en modalLog) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Reglas Bloqueantes
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 348** (`Reversión Licencia`), asignado al menú padre `237` (`Gestión Integral`) en el módulo de Red Fija (`2`). Perfiles SSOT habilitados: `TERRITORIO_INGENIERIA_GESTOR [ID: 145]`, `TERRITORIO_INGENIERIA_SOPORTE [ID: 126]`, `TERRITORIO_INGENIERIA_JEFE [ID: 132]`, `PLANACCESOS_TRANSPORTE_GESTOR [ID: 146]`, `TI_SOPORTE [ID: 149]`.
2. **Itemplan Válido Registrado:** El código de obra ingresado debe contar con 13 caracteres alfanuméricos y existir formalmente en `planobra`.
3. **Estado de Obra Elegible:** La obra debe encontrarse en uno de los estados autorizados para gestión de licencias: `En Obra [3]`, `Pre Liquidado [9]` o `En Aprobación [20]`.
4. **Estación Técnica con Licencia Activa:** El Itemplan debe contar con estaciones técnicas registradas en `pre_diseno` con licencia asociada (`idEstacion IN (2, 5)` para tecnología Coaxial o Fibra Óptica, o estación `LICENCIA [20]`) aptas para reversión.

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas de Red Fija
A continuación se tabula el Catálogo Maestro de 28 Estaciones de Red Fija conforme al estándar SSOT del sistema, gobernado de manera especializada por la estación técnica `LICENCIA` (`ID: 20`) y las estaciones vinculadas a diseño y despliegue de infraestructura:

| ID Estación | Descripción Estación | Rol y Alcance Operativo en Red Fija |
|:---:|---|---|
| `1` | DISEÑO | Levantamiento técnico inicial, ingeniería básica y planos constructivos de red. |
| `2` | COAXIAL | Infraestructura física y tendido de cable coaxial en planta externa. |
| `3` | OC COAXIAL | Obras civiles asociadas a canalización y postería para red coaxial. |
| `4` | FUENTE | Instalación y balanceo de fuentes de poder y respaldo de energía. |
| `5` | FO | Despliegue de cable de fibra óptica para distribución y alimentación. |
| `6` | OC FO | Canalizaciones subterráneas, zanjado y cámaras para tendido de fibra óptica. |
| `7` | ENERGIA | Acometidas eléctricas, tableros de protección y sistemas de energía de red. |
| `8` | MULTIPAR | Red de telefonía convencional basada en cables de pares de cobre. |
| `9` | INST. TROBA | Montaje electromecánico de nodos ópticos y trobas en campo. |
| `10` | INTEGRACION TROBA | Pruebas de encendido, calibración de señal e integración de troba a la red. |
| `11` | PIN | Despliegue técnico y equipamiento en Planta Interna / Centrales telefónicas. |
| `12` | PART. OPTICA | Instalación de divisores ópticos pasivos (splitters) y derivadores de señal. |
| `13` | UM | Construcción de última milla y conexiones de enlace directo a clientes. |
| `14` | AT. CLIENTE | Habilitación de infraestructura para entrega final y soporte a usuarios. |
| `15` | FO_ALIM | Red troncal de alimentación primaria de fibra óptica desde la central. |
| `16` | FO_DIST | Red secundaria de dispersión y distribución capilar de fibra óptica. |
| `17` | ODF | Bastidores y distribuidores generales de fibra óptica en estaciones cabecera. |
| `18` | RETIRO_CABLE | Desmantelamiento y desmontaje de cables en desuso o reordenamiento aéreo. |
| `19` | RUTA FO | Fiscalización y trazado de ruta de tendido de fibra en vía pública. |
| `20` | LICENCIA | **Estación Eje de este Proceso:** Gestión de permisos municipales, pago de aranceles, fiscalización de licencias y trámite de reversión administrativa. |
| `21` | ADICIONALES_EXTRA | Trabajos técnicos no tipificados ejecutados bajo requerimiento justificado. |
| `22` | MANTENIMIENTO | Acciones correctivas y preventivas sobre infraestructura ya operativa. |
| `23` | RUTA COAX | Verificación de trayectoria y postación para cableado coaxial. |
| `24` | TRANSPORTE | Enlaces troncales de transporte y transmisión de alta capacidad. |
| `25` | POSTE | Habilitación, plantado y reforzamiento de postes de soporte aéreo. |
| `26` | INFRAESTRUCTURA | Cámaras subterráneas, ductos maestros y canalizaciones compartidas. |
| `27` | SIN TAPA | Mantenimiento preventivo por sustitución de tapas en cámaras de registro. |
| `28` | TAPA DAÑADA | Reparación urgente de cámaras públicas por rotura o deterioro de tapas. |

### 2.3 Catálogo de Estados de Obra Relacionados
* **En Obra [ID: 3]:** Expediente en ejecución física de infraestructura civil y tendido de red.
* **Pre Liquidado [ID: 9]:** Obra culminada en campo pendiente de liquidación formal técnica y económica.
* **En Aprobación [ID: 20]:** Obra con expedientes en proceso de validación por la supervisión de red.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Reversión y Auditoría de Licencias
La interfaz opera bajo una modalidad única de consulta, reversión y trazabilidad histórica estructurada en las siguientes fases operativas:

1. **Paso 1 (Filtrado y Búsqueda Operativa de Obra):**  
   El operador accede a la consola `pqt_reversionLic`. Ingresa el código unívoco de Itemplan en `#txtItemplan` y de forma opcional selecciona el estado de la obra en `#selectEstadoIP`. Al accionar el botón de búsqueda `#btnBuscar`, el sistema consulta las obras que coinciden con los criterios y renderiza la grilla de resultados en el contenedor `#contTabla` (`#data-table`).
2. **Paso 2 (Evaluación de Elegibilidad de Reversión):**  
   En la grilla principal, el sistema evalúa para cada registro la existencia de reversiones previas registradas en el historial de reversión:
   - Si no registra reversión previa (`flg_revertir = 1`), se presenta el botón de acción **Revertir Licencia** (`zmdi-replay`).
   - Si registra reversión previa o auditoría histórica (`flg_revertir = 2`), se presenta el botón de acción **Ver Log** (`zmdi-eye`).
3. **Paso 3 (Apertura de Ventana de Reversión y Selección de Estación):**  
   Al pulsar el botón Revertir Licencia, el sistema abre la ventana emergente `#modalRevertLic`. El sistema consulta las estaciones de la obra que tienen licencia registrada y carga dinámicamente el selector `#selectEstacion`. El usuario selecciona la estación técnica a revertir y confirma la operación mediante el botón `#btnRevertir`.
4. **Paso 4 (Procesamiento Transaccional y Confirmación):**  
   El sistema ejecuta la transacción atómica de reversión:
   - Actualiza la estación técnica: si se encontraba en estado `Aprobado [2]`, conmuta al estado `6` y desmarca la obligatoriedad de la licencia asignando valor nulo al indicador de requerimiento de licencia.
   - Registra la entrada de auditoría en la bitácora de reversión de licencias con el usuario auditor, estampa cronológica, Itemplan y código de estación.
   - Registra el movimiento en el control de estados del Itemplan con la descripción oficial `"REVERSION DE LICENCIA"`.
   - Confirma la transacción, notifica el mensaje de éxito en pantalla y refresca reactivamente la grilla de resultados.
5. **Paso 5 (Auditoría y Consulta de Historial en Modal):**  
   Al presionar el botón Ver Log, se abre la ventana emergente `#modalLog`, renderizando el historial en `#table_log` con tres columnas informativas: Estación técnica revertida, Nombre completo del usuario de registro y Fecha cronológica del evento.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Reversión de Licencia"] --> B["Ingresar Código de Itemplan y Filtro Opcional de Estado"]
    B --> C["Ejecutar Consulta de Itemplan"]
    C --> D["Desplegar Grilla de Resultados de Reversión"]

    D --> E{"Evaluar Indicador de Reversión (flg_revertir)"}

    E -- "flg_revertir = 1 (Apto para Revertir)" --> F["Hacer Clic en Botón Revertir Licencia"]
    F --> G["Abrir Modal Seleccionar Estación a Revertir"]
    G --> H["Cargar Opciones de Estaciones Aprobadas por Revertir"]
    H --> I["Seleccionar Estación y Confirmar Reversión"]
    
    I --> J["Iniciar Transacción en Repositorio de Datos"]
    J --> K{"¿Estación en Estado 2 (Aprobado)?"}
    
    K -- "Sí" --> L["Actualizar Estación a Estado 6 y desmarcar Licencia"]
    K -- "No" --> M["Actualizar Parámetros de Estación"]
    
    L --> N["Registrar Entrada en Historial de Reversión"]
    M --> N
    
    N --> O["Registrar Movimiento de Control con Descripción REVERSION DE LICENCIA"]
    O --> P["Confirmar Persistencia de Transacción"]
    P --> Q["Refrescar Grilla de Resultados y Desplegar Mensaje Exitoso"]
    Q --> Z["🔴 Fin del Proceso"]

    E -- "flg_revertir = 2 (Revertido o Auditado)" --> R["Hacer Clic en Botón Ver Log Auditoría"]
    R --> S["Abrir Modal Tabla Log Reversión"]
    S --> T["Visualizar Historial: Estación, Usuario Registro y Fecha Registro"]
    T --> Z
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Territorio Ingeniería Gestor [ID: 145]
    participant FE as Consola Frontend (v_reversion_licencia.php)
    participant BE as Controlador Orquestador (C_reversion_licencia.php)
    participant DB as Repositorio Base de Datos PlanObra

    U->>FE: 1. Ingresa a consola pqt_reversionLic y define filtros de búsqueda
    FE->>BE: 2. Solicita consulta de obras por Itemplan y estado (filtrarTabla)
    BE->>DB: 3. Consulta registros de obra y elegibilidad en planobra y pre_diseno
    DB-->>BE: 4. Retorna obras y estado de reversión
    BE-->>FE: 5. Renderiza grilla de resultados con acciones operativas
    U->>FE: 6. Selecciona Revertir Licencia en obra elegible
    FE->>BE: 7. Solicita estaciones de la obra con licencia registrada
    BE-->>FE: 8. Retorna opciones para selector de estación
    U->>FE: 9. Selecciona estación y confirma reversión
    FE->>BE: 10. Envía solicitud de reversión por Itemplan y estación
    BE->>DB: 11. Ejecuta actualización de pre-diseño y registra logs de auditoría
    DB-->>BE: 12. Confirma transacción exitosa
    BE-->>FE: 13. Notifica reversión exitosa y refresca grilla de resultados
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#txtItemplan` | Input Alfanumérico | Código unívoco del plan de obra (13 caracteres) | Campo obligatorio para la búsqueda puntual de la obra a revertir. |
| `#selectEstadoIP` | Dropdown Select | Catálogo de Estados del Plan (`En Obra [3]`, `Pre Liquidado [9]`, `En Aprobación [20]`) | Filtro complementario opcional para acotar el universo de búsqueda. |
| `#btnBuscar` | Botón de Acción | Disparador de consulta tabular | Valida el ingreso del código de Itemplan y renderiza la grilla de obras. |
| `#contTabla` | Contenedor Dinámico | Registros de obras encontradas (`#data-table`) | Grilla con columnas: ACCIÓN, ITEMPLAN, ESTADO IP, NOMBRE, PROYECTO, SUBPROYECTO, EECC. |
| `#modalRevertLic` | Ventana Modal | Diálogo de selección de estación | Modal emergente con selector dinámico de estaciones y botón de confirmación. |
| `#selectEstacion` | Dropdown Select | Estaciones técnicas de la obra con licencia asociada | Permite al operador escoger qué estación técnica será objeto de la reversión. |
| `#btnRevertir` | Botón de Acción | Disparador transaccional de reversión | Invoca la actualización atómica de estación, logs de reversión y control de obra. |
| `#modalLog` | Ventana Modal | Diálogo de trazabilidad y auditoría | Muestra el histórico cronológico de reversiones registradas para el Itemplan. |
| `#contTablaLog` | Contenedor Dinámico | Registros históricos de reversión (`#table_log`) | Grilla con columnas: ESTACIÓN, USUARIO REGISTRO, FECHA REGISTRO. |

- **Selectores de Formulario y Grillas:** `#txtItemplan, #btnBuscar, #selectEstacion, #btnRevertir, #data-table, #table_log`.
- **Componentes de Vista / Scripts:** Archivos frontend `public/jquery.numeric/jquery.numeric-min.js` | Endpoints asociados: `/pqt_reversionLic -> index()`, `/getItemplanForReverLicByFiltros -> filtrarTabla()`, `/getEstaByIPRevertLic -> getEstacionesByIP()`, `/revertirLicenciaByIP -> updatePreDisenoForReverLic()`, `/getLogRevertLicByIP -> getLogRevertLicByIP()`.
- **Diálogos y Alertas:** `#modalLog, #modalRevertLic`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Consulta sin ingresar código de Itemplan | `MSG-FIJ-001` | `Debe ingresar el itemplan para filtrar!!` | Validación de Formulario | Cancelación de búsqueda | Debe ingresar el itemplan para filtrar!! |
| Carga de estaciones sin remitir código de obra | `MSG-FIJ-002` | `Hubo un error al recibir el itemplan` | Control de Interfaz | Cancelación de carga de estaciones | Hubo un error al recibir el itemplan |
| Reversión sin remitir código de Itemplan | `MSG-FIJ-003` | `Hubo un error al recibir el itemplan!!` | Validación de Formulario | Cancelación de reversión | Hubo un error al recibir el itemplan!! |
| Reversión sin seleccionar estación técnica | `MSG-FIJ-004` | `Hubo un error al recibir la estación!!` | Validación de Formulario | Cancelación de reversión | Hubo un error al recibir la estación!! |
| Sesión de usuario caducada en reversión | `MSG-GLO-002` | `Su sesión ha expirado, ingrese nuevamente!!` | Seguridad y Control de Acceso | Cancelación de operación | Su sesión ha expirado, ingrese nuevamente!! |
| Estación técnica no encontrada en pre-diseño | `MSG-FIJ-005` | `Hubo un error al traer la información de la estación!!` | Integridad de Datos | Cancelación de reversión | Hubo un error al traer la información de la estación!! |
| Consulta de log sin remitir código de obra | `MSG-FIJ-006` | `Hubo un error al recibir el itemplan!!` | Control de Interfaz | Cancelación de consulta de auditoría | Hubo un error al recibir el itemplan!! |
| Error al actualizar datos de estación en base de datos | `MSG-FIJ-007` | `Hubo un error al actualizar la tabla pre_diseno!!` | Integridad de Persistencia | Reversión de transacción (Rollback) | Hubo un error al actualizar la tabla pre_diseno!! |
| Error al insertar registro en bitácora de reversión | `MSG-FIJ-008` | `Error al insertar en la tabla log_reversion_licencia` | Integridad de Persistencia | Reversión de transacción (Rollback) | Error al insertar en la tabla log_reversion_licencia |
| Error al insertar registro en control de Itemplan | `MSG-FIJ-009` | `Error al insertar en la tabla control_estado_itemplan` | Integridad de Persistencia | Reversión de transacción (Rollback) | Error al insertar en la tabla control_estado_itemplan |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** La gestión de licencias y su posterior reversión exige que la obra se encuentre en un estado de avance técnico coherente (`En Obra [3]`, `Pre Liquidado [9]` o `En Aprobación [20]`) registrado en el catálogo central de estados.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso a la consola y la confirmación de la reversión exige sesión autenticada y Permiso DB `348` (`Reversión Licencia`) bajo el menú `237` en el módulo de Red Fija (`2`).
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda operación de reversión de licencia se realiza sobre un Itemplan preexistente, activo y verificado en los inventarios centrales de Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta, Reversión de Licencia y Auditoría de Estaciones de Obra (`HU-FIJ-001`)
* **Propósito Operativo:** Proveer una consola centralizada para la búsqueda de planes de obra por Itemplan y estado, la selección de estaciones técnicas con licencia activa y la ejecución atómica de la reversión administrativa de licencia restituyendo el estado operativo de la estación y registrando la auditoría completa.
* **Criterios de Entrada:**
  - Usuario autenticado con sesión válida y Permiso DB `348` (`Reversión Licencia`).
  - Código de Itemplan ingresado en `#txtItemplan` correspondiente a una obra en estado elegible (`En Obra [3]`, `Pre Liquidado [9]`, `En Aprobación [20]`).
  - Estación técnica seleccionada en `#selectEstacion` dentro de `#modalRevertLic`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado y Evaluación de Elegibilidad:** Valida que el campo Itemplan no esté vacío y consulta las obras en los estados permitidos. Si la obra ya cuenta con registros en el historial de reversiones, despliega la acción de visualización de log; de lo contrario, habilita la opción de reversión.
  - **Eje 2: Carga Reactiva de Estaciones Técnicas:** Consulta las estaciones de la obra con licencia vinculada y alimenta dinámicamente las opciones de `#selectEstacion`.
  - **Eje 3: Ejecución Transaccional Atómica:** Inicia la transacción en el repositorio, valida la sesión activa del operador, verifica el estado de la estación técnica, actualiza el estado a `6` y desmarca el requerimiento de licencia, inserta la entrada en `log_reversion_licencia` con el usuario y fecha, e inserta el movimiento en `control_estado_itemplan` con el texto `"REVERSION DE LICENCIA"`.
  - **Eje 4: Confirmación y Auditoría Histórica:** Si las operaciones son exitosas, confirma la transacción, despliega el mensaje `"Se revirtió correctamente la licencia!!"` y refresca la grilla de resultados. Permite consultar el detalle histórico mediante `#modalLog`.
* **Resultado y Efecto de Negocio:** Restitución formal de la estación técnica a una fase previa sin licencia municipal obligatoria, desbloqueando la continuidad operativa del expediente y asegurando la trazabilidad de auditoría.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `filtrarTabla()`, `getEstacionesByIP()`, `updatePreDisenoForReverLic()`, `getLogRevertLicByIP()`, `makeHTMLTablaConsulta()` y `makeHTMLTBLOG()` en `cf_pqt_plan_obra/C_reversion_licencia.php`, modelo `mf_pqt_plan_obra/m_reversion_licencia.php` y vista `vf_pqt_plan_obra/v_reversion_licencia.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Licencias y Expedientes:** Al revertirse la licencia, la estación técnica deja de exigir trámite municipal obligatorio, permitiendo la continuación de las actividades constructivas o el reingreso del expediente para subsanación.
2. **Control de Estado de Itemplan:** La inserción en la bitácora de control actualiza la hoja de ruta de la obra, permitiendo a los gestores de supervisión territorial auditar los motivos y fechas en que la licencia fue anulada.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario Exitoso (Happy Path) - Reversión Conforme de Licencia en Estación Técnica
* **Dado que** el Territorio Ingeniería Gestor [ID: 145] ha filtrado y localizado una obra elegible mediante su código de Itemplan,
* **Cuando** pulsa el botón Revertir Licencia, selecciona en la ventana modal la estación técnica aprobada y confirma la reversión,
* **Entonces** el sistema actualiza la estación técnica, desmarca la obligatoriedad de la licencia, inserta los registros de auditoría en la bitácora histórica y de control de Itemplan, despliega el mensaje de confirmación exitosa y actualiza la grilla de resultados.

#### Escenario de Excepción - Intento de Reversión sin Seleccionar Estación
* **Dado que** el operador ha abierto la ventana modal de reversión de licencia,
* **Cuando** presiona el botón de confirmación sin haber seleccionado una estación técnica en la lista desplegable,
* **Entonces** el sistema interrumpe el procesamiento transaccional, revierte cualquier cambio pendiente y notifica en pantalla `"Hubo un error al recibir la estación!!"`.
