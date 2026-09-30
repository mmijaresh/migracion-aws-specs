---
flow_id: "FL-FIJ-RT-PLANTA_INTERNA"
name: "Especificación del Proceso de Registro de Obra de Planta Interna (PIN) y Alta de Itemplan"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/plantainterna"
controller: "controllers/cf_plantaInterna/C_detalle_planta_interna.php"
view: "vf_plantaInterna/v_detalle_planta_interna.php"
model: "mf_plantaInterna/M_detalle_planta_interna.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# Especificación del Proceso de Registro de Obra de Planta Interna (PIN) y Alta de Itemplan

> **Identificador del Flujo:** `FL-FIJ-RT-PLANTA_INTERNA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_detalle_planta_interna.php`  
> **Permiso ID:** `100` | **Ruta:** `/plantainterna`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Especificación del Proceso de Registro de Obra de Planta Interna (PIN) y Alta de Itemplan** (`/plantainterna`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_detalle_planta_interna.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/plantainterna` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/plantainterna)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plantaInterna/C_detalle_planta_interna.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plantaInterna/v_detalle_planta_interna.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Formulario Registro PIN (/regindpi)"]
        act_sel_proy["1. Seleccionar Proyecto y Central Telefónica"]
        act_ajax_sub["2. Servicio Backend: Obtener Subproyectos y EECC Habilitadas<br>(/getSubProPI, /getZonalPI, /getEECCPI)"]
        act_sel_detail["3. Seleccionar Subproyecto, EECC y Fecha Inicio"]
        act_ajax_sla["4. Servicio Backend: Calcular Fecha Prevista de Ejecución<br>(/getFechaSubproPI)"]
        act_input_text["5. Ingresar Indicador, Nombre de Obra y (Opcional) Obra PE"]
        act_submit["💾 Enviar Formulario (/addPlanobraPI)"]
        end_ok["🔴 Fin: Obra Creada (Estado REGISTRADO)"]
        end_err["⚠️ Fin con Error: Notificar al Usuario"]
    end

    subgraph sub_backend ["Backend: Controlador c_planobra_pi (/addPlanobraPI)"]
        val_maint{"❓ ¿Sistema en Mantenimiento?"}
        val_req{"❓ ¿Campos Obligatorios Completos?"}
        val_dup{"❓ ¿Obra o Indicador Duplicado?"}
        calc_itemplan["⚙️ Generar Código Itemplan Único (10 Dígitos)"]
        calc_sla["⚙️ Calcular Fecha Prevista Ejecución según SLA"]
        ins_db["💾 Insertar Registro en Tabla 'planobra'"]
        log_zona["📝 Registrar Auditoría Zonal 'log_zona_planobra'"]
        resp_json["📤 Retornar Código Itemplan y Mensaje de Éxito"]
    end

    start_node --> act_sel_proy
    act_sel_proy --> act_ajax_sub
    act_ajax_sub --> act_sel_detail
    act_sel_detail --> act_ajax_sla
    act_ajax_sla --> act_input_text
    act_input_text --> act_submit

    act_submit --> val_maint
    val_maint -->|Bloqueado| end_err
    val_maint -->|Activo| val_req

    val_req -->|Incompleto| end_err
    val_req -->|Válido| val_dup

    val_dup -->|Duplicado| end_err
    val_dup -->|Único| calc_itemplan

    calc_itemplan --> calc_sla
    calc_sla --> ins_db
    ins_db --> log_zona
    log_zona --> resp_json
    resp_json --> end_ok


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /plantainterna e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plantaInterna/C_detalle_planta_interna.php` y modelo `mf_plantaInterna/M_detalle_planta_interna.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/plantainterna)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-FIJ-PIN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Transacción Atómica Backend:** `/addPlanobraPI` (`cf_plan_obra/c_planobra_pi::addplanobrapi`)  
> **Permiso de Sistema:** Permiso DB `92` (`Registro Obra PIN`) y Permiso DB `422` (`Registro Obra PIN - Sin Rest. Zona`)  
> **Ruta de Acceso Web Formulario:** `/pqt_regindpo?zona=true` (`/regindpi` / `/regindpi?zona=true`)  
> **Vista Física Integrada:** `vf_plan_obra/v_registro_individual_pi.php`

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación funcional y operacional estandarizada para el **Registro Individual y Alta de Obra de Planta Interna (PIN)** a través de la transacción atómica `/addPlanobraPI`. 

Este proceso comprende desde el ingreso del formulario web por el Gestor de Integratel, la validación de la combinación Proyecto-Central-EECC-Subproyecto, la verificación de no duplicidad, el cálculo de SLA de atención y la inserción física del registro en la base de datos, culminando con la generación del código único de `itemplan`.

> 📌 **Aclaración de Frontera Operativa:** La transacción `/addPlanobraPI` finaliza con la creación de la obra en estado inicial `REGISTRADO`. La cotización de partidas, emisión de solicitudes de Orden de Compra (OC), ejecución física y certificación **son procesos posteriores independientes** gestionados por sus correspondientes módulos y controladores en el ciclo de vida de la obra.

### 9.1.2 Alcance
Aplica al equipo de **Gestión de Red de Integratel** y **Supervisores de Planta Interna** encargados de la creación de obras en centrales telefónicas, salas de datos, nodos de fibra óptica, repartidores MDF y recintos de telecomunicaciones.

---
#### 9.9.2 Diagramas del Proceso Atómico de Registro (`addPlanobraPI`)

### 9.2.1 Diagrama de Flujo de Registro de Obra (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Formulario Registro PIN (/regindpi)"]
        act_sel_proy["1. Seleccionar Proyecto y Central Telefónica"]
        act_ajax_sub["2. Servicio Backend: Obtener Subproyectos y EECC Habilitadas<br>(/getSubProPI, /getZonalPI, /getEECCPI)"]
        act_sel_detail["3. Seleccionar Subproyecto, EECC y Fecha Inicio"]
        act_ajax_sla["4. Servicio Backend: Calcular Fecha Prevista de Ejecución<br>(/getFechaSubproPI)"]
        act_input_text["5. Ingresar Indicador, Nombre de Obra y (Opcional) Obra PE"]
        act_submit["💾 Enviar Formulario (/addPlanobraPI)"]
        end_ok["🔴 Fin: Obra Creada (Estado REGISTRADO)"]
        end_err["⚠️ Fin con Error: Notificar al Usuario"]
    end

    subgraph sub_backend ["Backend: Controlador c_planobra_pi (/addPlanobraPI)"]
        val_maint{"❓ ¿Sistema en Mantenimiento?"}
        val_req{"❓ ¿Campos Obligatorios Completos?"}
        val_dup{"❓ ¿Obra o Indicador Duplicado?"}
        calc_itemplan["⚙️ Generar Código Itemplan Único (10 Dígitos)"]
        calc_sla["⚙️ Calcular Fecha Prevista Ejecución según SLA"]
        ins_db["💾 Insertar Registro en Tabla 'planobra'"]
        log_zona["📝 Registrar Auditoría Zonal 'log_zona_planobra'"]
        resp_json["📤 Retornar Código Itemplan y Mensaje de Éxito"]
    end

    start_node --> act_sel_proy
    act_sel_proy --> act_ajax_sub
    act_ajax_sub --> act_sel_detail
    act_sel_detail --> act_ajax_sla
    act_ajax_sla --> act_input_text
    act_input_text --> act_submit

    act_submit --> val_maint
    val_maint -->|Bloqueado| end_err
    val_maint -->|Activo| val_req

    val_req -->|Incompleto| end_err
    val_req -->|Válido| val_dup

    val_dup -->|Duplicado| end_err
    val_dup -->|Único| calc_itemplan

    calc_itemplan --> calc_sla
    calc_sla --> ins_db
    ins_db --> log_zona
    log_zona --> resp_json
    resp_json --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Registro Atómico (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor Integratel
    participant UI as Formulario Web (/pqt_regindpo)
    participant CTRL as Controlador c_planobra_pi
    participant M_PI as Modelo m_planobra_pi
    participant DB as Base de Datos planobra

    G->>UI: 1. Selecciona Proyecto (selectProy) y Central (selectCentral)
    UI->>CTRL: 2. Petición Servicio Backend /getSubProPI y /getZonalPI
    CTRL->>M_PI: 3. Consulta Subproyectos y Zonal asociada a Central
    M_PI-->>CTRL: 4. Retorna listado de Subproyectos y Zonal
    CTRL-->>UI: 5. Renderiza selectores dinámicos (selectSubproy, selectZonal)

    G->>UI: 6. Selecciona Subproyecto y Fecha de Inicio (inputFechaInicio)
    UI->>CTRL: 7. Petición Servicio Backend /getFechaSubproPI (fecha + subproyecto)
    CTRL->>M_PI: 8. Consulta días de SLA en subproyecto_adjudicacion
    M_PI-->>CTRL: 9. Retorna días de atención
    CTRL-->>UI: 10. Completa Fecha Prevista de Ejecución (fechaPrevEjec)

    G->>UI: 11. Ingresa Indicador, Nombre Obra y presiona "Guardar"
    UI->>CTRL: 12. Envío de Formulario multipart a /addPlanobraPI
    CTRL->>CTRL: 13. Valida sesión, mantenimiento y no duplicidad
    CTRL->>M_PI: 14. Genera Código Itemplan e inserta en tabla 'planobra'
    M_PI->>DB: 15. Inscribir Registro INTO planobra (...)
    DB-->>M_PI: 16. Confirmación de inserción física
    CTRL->>DB: 17. Inscribir Registro INTO log_zona_planobra (...)
    CTRL-->>UI: 18. Respuesta Respuesta Backend {"error":0, "itemplan":"26-XXXXXXXXXX"}
    UI-->>G: 19. Muestra mensaje flotante con Itemplan generado
```

---
#### 9.9.3 Especificación Canónica de Pantalla y Componentes UI

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectProy` | Desplegable de Selección | Proyecto de Planta Interna | Define la macro-línea presupuestal y de inversión para la obra PIN. |
| `selectCentral` | Desplegable de Selección | Central Telefónica / Nodo | Especifica el recinto físico o central telefónica donde se realizará la instalación. |
| `selectEmpresaColab` | Desplegable de Selección | Empresa Colaboradora (EECC) | Asigna la contrata responsable de la ejecución de las partidas. |
| `inputFase` | Campo de Texto / Selección | Fase Presupuestal | Registra el año fiscal de ejecución de la obra (ej. 2026). |
| `selectSubproy` | Desplegable Dinámico | Subproyecto de Planta Interna | Determina la especialidad técnica y los días normativos de SLA. |
| `selectZonal` | Desplegable Dinámico | Zonal Operativa | Asigna automáticamente la zonal geográfica según la central. |
| `inputIndicador` | Campo de Texto | Indicador / Nombre de Sitio | Identificador único del nodo o sala dentro de la central. |
| `selectEmpresaEle` | Desplegable de Selección | Empresa Eléctrica / Contrata | Asigna la contrata responsable de instalaciones eléctricas y fuerza. |
| `inputNombrePlan` | Campo de Texto | Nombre del Plan / Obra | Denominación descriptiva de la obra (máximo 200 caracteres). |
| `inputFechaInicio` | Selector de Fecha | Fecha de Inicio Programada | Registra la fecha oficial estimada de inicio de trabajos. |
| `inputItemPlanPE` | Campo de Texto Autocompletado | Obra Planta Externa de Enlace | Enlace opcional con un Itemplan de Planta Externa matriz. |
| `inputFechaPrev` | Selector de Fecha / Bloqueado | Fecha Prevista Término (Línea Base) | Fecha límite calculada según el SLA del Subproyecto. |
| `fechaPrevEjec` | Selector de Fecha | Fecha Prevista de Ejecución | Fecha estimada de finalización ajustada según programación. |
| `file` | Selector de Archivo | Adjunto de Partidas / Archivo | Carga opcional de archivo CSV/Excel de requerimientos. |
| `zona` | Campo Oculto / Flag | Indicador Zonal | Bandera (`0`/`1`) que indica si el registro proviene del flujo zonal. |

### 9.3.2 Campos y Datos de Negocio (Formulario de Registro Obra PIN)

| Columna / Campo | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `selectProy` | Proyecto | Numérico (ID) | Código del proyecto de inversión en Planta Interna. Obligatorio. |
| `selectCentral` | Central Telefónica | Numérico (ID) | Identificador de la central telefónica de destino. Obligatorio. |
| `selectEmpresaColab` | Empresa Colaboradora | Numérico (ID) | Contrata asignada para la ejecución. Obligatorio. |
| `inputFase` | Fase Presupuestal | Numérico (Año) | Año fiscal de imputación presupuestal. Obligatorio. |
| `selectSubproy` | Subproyecto | Numérico (ID) | Tipo de trabajo técnico (Equipamiento, Energía, FO PIN). Obligatorio. |
| `selectZonal` | Zonal Operativa | Numérico (ID) | Determinado por la central telefónica elegida. Obligatorio. |
| `inputIndicador` | Indicador de Sitio | Alfanumérico | Código de sala, rack o indicador del nodo de planta interna. |
| `selectEmpresaEle` | Contrata Eléctrica | Numérico (ID) | Empresa especialista asignada para temas de fuerza. |
| `inputNombrePlan` | Nombre del Plan / Obra | Alfanumérico | Descripción corporativa de la obra. Obligatorio. |
| `inputFechaInicio` | Fecha de Inicio | Fecha (`YYYY-MM-DD`) | Fecha programada de arranque de trabajos. Obligatorio. |
| `inputItemPlanPE` | Obra PE de Enlace | Alfanumérico (Código) | Vincula la obra PIN con una obra de Planta Externa matriz. |
| `fechaPrevEjec` | Fecha Prevista Término | Fecha (`YYYY-MM-DD`) | Calculada sumando los días de SLA a la fecha de inicio. |
| `zona` | Indicador Zonal | Booleano (`0`/`1`) | Bandera que especifica si es registro individual zonal. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `textMensaje` | Notificación Flotante | *"Se registró correctamente el Itemplan: [CÓDIGO_ITEMPLAN]"* | Confirma la inserción exitosa y presenta el código de obra asignado. |
| `alertDuplicado` | Cuadro de Alerta | *"El Nombre de Plan o Indicador ingresado ya se encuentra registrado"* | Impide la creación de obras duplicadas en la misma central. |
| `alertFechaValida` | Mensaje de Error | *"La Fecha de Inicio no puede ser menor a la fecha actual"* | Garantiza la coherencia cronológica de la programación. |
| `modalBloqueoMaint` | Pantalla de Bloqueo | *"El registro de Obras PIN se encuentra temporalmente suspendido por mantenimiento"* | Bloquea la pantalla cuando el sistema está en mantenimiento. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-PIN-001` | Intentar registrar con una fecha de inicio anterior a la fecha actual | El sistema rechaza el envío y solicita ajustar la fecha de inicio | `MSG-FIJ-001` |
| `ESC-PIN-002` | La Central seleccionada no cuenta con Zonal o EECC configurada | Deshabilita el botón de guardado hasta corregir la matriz | `MSG-FIJ-002` |
| `ESC-PIN-003` | Se ingresa un código de Obra PE de Enlace inexistente | Rechaza el formulario indicando que el Itemplan PE no es válido | `MSG-FIJ-003` |
| `ESC-PIN-004` | El sistema se encuentra en modo mantenimiento (`isBloqueadoRegistroIp`) | Impide la transacción e informa al usuario sobre la ventana técnica | `MSG-FIJ-004` |

---
#### 9.9.4 Resultado del Registro y Frontera con Procesos Subsecuentes

Una vez completada la transacción `/addPlanobraPI` con éxito:
1. Se crea el registro físico en la tabla `planobra` con estado inicial `REGISTRADO` (o `PRE-DISEÑO` según configuración de subproyecto).
2. Se genera el código de `itemplan` único de 10 dígitos.
3. **Paso Siguiente en el Ciclo de Vida:** La obra queda disponible en la bandeja de la Empresa Colaboradora (EECC) asignada para la carga y cotización de partidas desglosadas (PO MAT / PO MO), lo cual se ejecuta en los módulos y controladores dedicados de cotización y atención de Solicitudes de Orden de Compra.