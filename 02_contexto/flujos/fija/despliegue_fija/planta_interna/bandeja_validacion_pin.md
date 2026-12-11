---
flow_id: "FL-FIJ-RT-BANDEJAVALIDACION"
name: "Flujo Oficial de Bandeja de Validación de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "planta_interna"
application: "HubLean / Plan Obra 2.0"
version: "2.3.0"
status: "APROBADO"
parent_flow: "planta_interna.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-252"
    - "HU-FIJ-253"
    - "HU-FIJ-254"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandejaValidacion"
  permission_db_id: 99
  permission_name: "Bandeja Validación PIN"
  controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
rbac:
  authorized_profiles:
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Redes (TDP)"
    - id: 119
      name: "DESPLIEGUE_REDES_JEFE"
      role: "Jefatura de Despliegue (TDP)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial (TDP)"
    - id: 154
      name: "CALIDAD_BUCLE_GESTOR"
      role: "Gestor de Calidad Bucle (TDP)"
    - id: 156
      name: "CALIDAD_BUCLE_GESTOR_APROBADOR"
      role: "Aprobador de Calidad Bucle (TDP)"
    - id: 155
      name: "CALIDAD_SBEFLM_GESTOR"
      role: "Gestor de Calidad SBE/FLM (TDP)"
    - id: 157
      name: "CALIDAD_SBEFLM_GESTOR_APROBADOR"
      role: "Aprobador de Calidad SBE/FLM (TDP)"
    - id: 158
      name: "CALIDAD_JEFE"
      role: "Jefatura de Calidad (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Super-Usuario (TDP)"
  forbidden_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC) - Acceso Prohibido SoD"
    - id: 107
      name: "DESPLIEGUE_REDES_CONTRATAS"
      role: "Empresa Colaboradora Redes - Acceso Prohibido SoD"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-003"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de Validación de Planta Interna (PIN) (`/bandejaValidacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Flujo Macro Maestro:** [planta_interna.md](planta_interna.md) (Hito 9.7: Validación de la Obra)  
> **Flujos Previos:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md), [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md)  
> **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_bandeja_validacion.php` (`/bandejaValidacion`, Permiso ID: 99)  
> **Permiso Oficial RBAC:** `ID 99` — **Bandeja Validación PIN** ([fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-252`, `HU-FIJ-253`, `HU-FIJ-254`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-003](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional corregida extraída de pruebas reales de producción)  

---

## 1. Identificación, Objetivo y Reglas de Negocio (AS IS vs TO BE)

### 1.1 Actor y Responsable Exclusivo del Módulo
* **Rol Responsable:** **Gestor de Integratel (TDP)**.
* **Atribución Exclusiva:** Es el **único actor facultado** para auditar el cumplimiento técnico, evaluar evidencias documentales y fotográficas, inspeccionar metrados liquidados, y resolver el dictamen de validación: **Aprobar y Terminar la obra**, o en su defecto **Rechazarla**.
* **Aislamiento Operativo (SoD):** La Empresa Colaboradora (**EECC**) **NO opera ni tiene acceso a esta bandeja de validación**. Su participación concluye con la preliquidación en campo; ante un eventual rechazo, el Itemplan retorna al estado `En Obra` y la EECC consulta la devolución en su respectiva bandeja para subsanar los trabajos en sala técnica (sin emisión de notificaciones automáticas).

### 1.2 Objetivo del Módulo
Realizar la validación técnica, documental y económica exhaustiva de las obras de **Planta Interna (PIN)** que han sido ejecutadas y preliquidadas por las empresas colaboradoras, verificando la conformidad física de las partidas y garantizando que los metrados y evidencias cumplan los estándares de calidad antes de dar por terminada la obra e iniciar el circuito financiero de órdenes de compra (OC).

### 1.3 Regla Crítica de Filtrado por Estado: Comportamiento AS IS vs Regla Objetivo TO BE

> [!IMPORTANT] Corrección de Calidad de Datos y Comportamiento de Filtrado (AS IS vs TO BE)
> * **Comportamiento Actual (AS IS):** En el sistema legacy, la grilla lista indistintamente registros pendientes en estado `Pre Liquidado` junto con registros históricos que ya fueron procesados y se encuentran en estado `Terminado`, generando ruido visual y riesgo de doble validación.
> * **Regla Objetivo Arquitectura Target (TO BE):** La bandeja debe listar y filtrar **EXCLUSIVAMENTE los registros en estado `Pre Liquidado`**, ocultando de forma automática cualquier obra que ya haya sido validada o finalizada (`Terminado`). De este modo, la bandeja opera como una cola limpia de trabajo pendiente.

### 1.4 Posicionamiento en el Flujo Macro de Planta Interna
Dentro de la máquina de estados gobernada en [planta_interna.md](planta_interna.md), el módulo de Bandeja de Validación PIN ejecuta el **Hito 9.7: Validación de la Obra**:

$$\text{9.6 Liquidación EECC (Pre-Liquidado)} \longrightarrow \mathbf{9.7\text{ Validación Gestor TDP (bandeja\_validacion\_pin.md)}} \longrightarrow \begin{cases} \mathbf{Aprobar:} \text{ Transiciona a TERMINADO y dispara Solicitudes OC (9.8 / 9.9)} \\ \mathbf{Rechazar:} \text{ Retorno a EN OBRA para subsanación EECC} \end{cases}$$

### 1.5 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la ruta `/bandejaValidacion` exige contar con el **Permiso DB ID `99` (`Bandeja Validación PIN`)**, reservado a **10 perfiles técnicos autorizados** de Telefónica / Integratel:

| ID Perfil | Nombre Oficial del Perfil Técnico | Área Funcional | Scope JWT Requerido | Rol Operativo en la Validación |
| :---: | :--- | :--- | :---: | :--- |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Redes:** Auditoría técnica de liquidaciones en nodos y salas de transmisión. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija | `fija:jefe:aprobador` | **Jefatura de Despliegue:** Validación ejecutiva y control de calidad en proyectos de red. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería | `fija:pin:gestor` | **Gestor Territorial:** Auditoría integral de obras PIN a nivel de demarcación zonal. |
| `154` | **`CALIDAD_BUCLE_GESTOR`** | Aseguramiento de Calidad | `fija:calidad:gestor` | **Gestor de Calidad Bucle:** Inspección técnica de partidas y metrados de planta interna. |
| `156` | **`CALIDAD_BUCLE_GESTOR_APROBADOR`** | Aseguramiento de Calidad | `fija:calidad:aprobador` | **Aprobador de Calidad Bucle:** Visto bueno normativo y validación de costos liquidados. |
| `155` | **`CALIDAD_SBEFLM_GESTOR`** | Aseguramiento de Calidad | `fija:calidad:gestor` | **Gestor de Calidad SBE/FLM:** Auditoría técnica en trabajos de adecuación y mantenimiento. |
| `157` | **`CALIDAD_SBEFLM_GESTOR_APROBADOR`** | Aseguramiento de Calidad | `fija:calidad:aprobador` | **Aprobador de Calidad SBE/FLM:** Conformidad económica final y aprobación de metrados. |
| `158` | **`CALIDAD_JEFE`** | Aseguramiento de Calidad | `fija:jefe:aprobador` | **Jefatura de Calidad:** Supervisión integral de auditorías y fiscalización de baremos. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija | `fija:admin:soporte` | **Soporte de Despliegue:** Seguimiento operativo de la cola de liquidaciones. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | `fija:admin:soporte` | **Soporte TI / Super-Usuario:** Asistencia técnica, monitoreo de transacciones y auditoría. |

> [!CAUTION] Prohibición Expresa para Contratistas (Segregation of Duties - SoD)
> Los perfiles de empresas colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_REDES_CONTRATAS` [107]) tienen **estrictamente denegado** el acceso al permiso `99`. Quien liquida en campo jamás puede validar ni auto-aprobarse la conformidad técnica de su propia obra.

---

## 2. Filtros Superiores de Búsqueda y Controles de Grilla

La cabecera superior del módulo permite localizar expedientes y acotar la cola de trabajo:

### 2.1 Catálogo de Filtros Superiores

| Filtro / Control | Tipo de Control UI | Origen de Datos | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **ITEMPLAN** | Campo de texto libre (`input text`) | Alfanumérico (10 car.) | Permite ingresar directamente el código unívoco del Itemplan a consultar. |
| **SUBPROYECTO** | Menú desplegable (`select`) | Maestro de subproyectos activos de PIN | Filtra las obras según la línea técnica específica de Planta Interna. |
| **Botón "Filtrar"** | Botón de Acción Primaria | Evento de búsqueda | Ejecuta la consulta backend aplicando los criterios combinados y refrescando la grilla. |

### 2.2 Controles Utilitarios de la Grilla

* **Buscador Rápido Interno ("Buscar registros..."):** Barra de texto interactiva que filtra reactivamente en tiempo real sobre las 13 columnas de la grilla.
* **Selector de Paginación Fija Configurable ("15 Registros"):** Configurado por defecto para desplegar **15 registros por vista**, con opciones configurables de **30**, **45** o **Todo**.
* **Botones Utilitarios de Cabecera:**
  * **Pantalla Completa (Full Screen):** Maximiza el área de trabajo para auditorías exhaustivas.
  * **Botón Imprimir:** Genera vista formateada para impresión o resguardo documental.
  * **Botones de Descarga:** Exportación completa del set de datos en formatos **Excel (.xlsx)** y **CSV**.

---

## 3. Estructura de la Tabla Principal (13 Columnas)

La grilla consolida la información técnica, cronológica y económica de las obras pendientes de validación. Cuenta estrictamente con **13 columnas operativas**:

| N° | Columna | Tipo de Dato | Formato Visual / Comportamiento | Función Operativa y Semántica de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ACCIÓN** | Componente UI | 4 botones operativos interactivos | Despliega los botones de acción inmediata: (1) **Detalle `$`**, (2) **Evidencia (Carpeta)**, (3) **Aprobar (Check)** y (4) **Rechazar (Tacho)**. |
| **2** | **ITEMPLAN** | Alfanumérico (10 car.) | Enlace en **texto rojo** clickeable | Código identificador de la obra. Conduce a la vista integral de detalle conservando contexto. |
| **3** | **SUBPROYECTO** | Texto | Texto descriptivo | Línea técnica de inversión o subproyecto de Planta Interna. |
| **4** | **INDICADOR** | Texto | Identificador del nodo | Nombre o código identificador del local o nodo donde se ejecutaron los trabajos. |
| **5** | **ESTADO** | Texto / Badge | Etiqueta estándar | En la arquitectura **TO BE** muestra exclusivamente **`Pre Liquidado`**. |
| **6** | **CENTRAL** | Texto | Denominación de central | Central telefónica o sala técnica donde se realizó la intervención física. |
| **7** | **F. PRELIQUIDACIÓN** | Fecha (`YYYY-MM-DD`) | Fecha formal de envío | Momento cronológico en que la contrata completó la preliquidación de obra. |
| **8** | **F. VALIDACIÓN** | Fecha (`YYYY-MM-DD`) | Fecha de registro | Fecha efectiva en que el Gestor TDP evalúa y resuelve el expediente. |
| **9** | **F. FIN PREV** | Fecha (`YYYY-MM-DD`) | Fecha límite programada | Fecha fin prevista de ejecución técnica comprometida para la obra. |
| **10** | **COMPROMISO** | Fecha (`YYYY-MM-DD`) | Fecha de compromiso | Hito temporal acordado contractualmente para la entrega de entregables. |
| **11** | **F. INICIO PREV** | Fecha (`YYYY-MM-DD`) | Fecha de inicio | Fecha programada originalmente para el arranque de trabajos en sitio. |
| **12** | **EMPRESA COLABORADORA** | Texto | Razón social | Nombre de la contratista (EECC) responsable de la ejecución técnica. |
| **13** | **JEFATURA** | Texto | Denominación organizacional | Jefatura técnica de Integratel/TDP responsable del seguimiento territorial. |

---

## 4. Matriz de Acciones Operativas y Modales (Columna ACCIÓN)

La columna **ACCIÓN** provee los cuatro disparadores operativos para auditar y dictaminar la obra:

```mermaid
flowchart TD
    start_col["📋 Columna ACCIÓN: 4 Botones Operativos"] --> opt_actions{"¿Qué botón acciona el Gestor TDP?"}

    opt_actions -->|"1. Ícono Dólar '$'"| modal_ptr["💵 Modal 'AUDITORÍA DE PARTIDAS PTR' (As-Is: 'EDITAR PTR'):<br>Código PTR, Total Liquidado y Botón 'Ver Partidas'"]
    modal_ptr --> modal_partidas["📊 Tabla 'PTRs Asociadas' (Solo Lectura):<br>Partidas, Baremos, Cantidad Inicial y Final (Amarillo), Costos"]
    modal_partidas --> close_partidas["Botón 'Aceptar' -> Retorno a Grilla"]

    opt_actions -->|"2. Ícono Carpeta"| modal_evid["📁 Modal 'Evidencias':<br>Nro, Estación PIN, Enlaces 'Descargar Evidencia'"]
    modal_evid --> close_evid["Botón 'x' -> Retorno a Grilla"]

    opt_actions -->|"3. Ícono Check"| modal_conf_aprob["✅ Modal Confirmación Aprobación:<br>'¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra.'"]
    modal_conf_aprob --> dec_aprob{"¿Confirmación?"}
    dec_aprob -->|"Cerrar"| cancel_aprob["Cancelar sin cambios"]
    dec_aprob -->|"Aceptar"| act_terminar["🏁 Transición a Estado 'Terminado'"]
    act_terminar --> check_var{"¿Hubo variación entre Cotización y Liquidación?"}
    check_var -->|"SÍ (Con Variación)"| gen_dual["⚙️ Genera Automáticamente:<br>1. Solicitud EDICIÓN OC<br>2. Solicitud CERTIFICACIÓN OC"]
    check_var -->|"NO (Sin Variación)"| gen_cert["⚙️ Genera Automáticamente:<br>Solicitud CERTIFICACIÓN OC"]

    opt_actions -->|"4. Ícono Tacho"| modal_conf_rech["🗑️ Modal Advertencia Rechazo:<br>'¿Está seguro de realizar esta operación? Asegúrese de validar la información'"]
    dec_rech{"¿Confirmación?"}
    modal_conf_rech --> dec_rech
    dec_rech -->|"NO"| cancel_rech["Cancelar sin cambios"]
    dec_rech -->|"SÍ"| act_rechazar["↩️ Devolución Inmediata:<br>Obra transiciona al estado 'En Obra'"]
    act_rechazar --> notif_eecc["⚠️ EECC obligada a rehacer trabajos y reliquidar"]
```

---

### 4.1 Consulta de Partidas Liquidadas (Ícono de Dólar "$")
* **Activación:** Clic sobre el ícono de dólar (**`$`**).
* **Modal Inicial ("AUDITORÍA DE PARTIDAS PTR" / As-Is: "EDITAR PTR"):**
  * Despliega la cabecera con el **Código de PTR/PO**, el **TOTAL** (monto acumulado liquidado de la orden) y el botón de acción **"Ver Partidas"** (en el As-Is rotulado de forma confusa como *"editar"*).
* **Directiva Poka-Yoke To-Be (Erradicación del Término "EDITAR"):**
  > [!IMPORTANT] Erradicación de la Palabra "EDITAR" en To-Be (Comportamiento Estrictamente de Solo Lectura)
  > En la arquitectura To-Be **debe desaparecer por completo la palabra "EDITAR"** tanto del título de la cabecera (se renombra a **`AUDITORÍA DE PARTIDAS PTR`**) como de la etiqueta del botón de acción (se renombra a **`Ver Partidas`** o **`Consultar`**). La funcionalidad es **estrictamente de consulta y fiscalización técnica/económica pasiva**, sin mutaciones ni cambios en base de datos. Mantener el término "EDITAR" induce a grave confusión operativa al hacer creer erróneamente al gestor que puede modificar datos en una obra ya preliquidada.
* **Despliegue de la Tabla "PTRs Asociadas":**
  Presenta el desglose analítico de las partidas y actividades preliquidadas por la contrata con las siguientes columnas:
  * `ACTIVIDAD`, `PRECIO`, `BAREMO`, `CANTIDAD INICIAL`, `CANTIDAD FINAL` (estas dos últimas destacadas visualmente en color amarillo sólido para cotejar variaciones de metrado respecto a la cotización inicial), `COSTO MO`, `PRECIO KIT`, `COSTO MAT` y `TOTAL`.
* **Cierre:** Botón **"Aceptar"** que cierra la vista de partidas y regresa a la grilla principal.

---

### 4.2 Consulta y Descarga de Sustentos (Ícono de Carpeta)
* **Activación:** Clic sobre el ícono de **carpeta documental**.
* **Modal "Evidencias":**
  Despliega la grilla de verificación de entregables técnicos estructurada en tres columnas:
  * **NRO:** Número correlativo de evidencia.
  * **ESTACIÓN:** Estación técnica correspondiente (ej. **`PIN`**).
  * **EVIDENCIA:** Enlaces interactivos clickeables para la descarga local de archivos de sustento (ej. *"Descargar Evidencia 1"*, *"Descargar Evidencia 2"*), correspondientes a los informes de reflectometría, pruebas de enlace, perfiles y panel fotográfico adjuntados por la EECC durante la preliquidación.
* **Cierre:** Botón superior **"x"** para cerrar la ventana modal.

---

### 4.3 Aprobación y Finalización de Obra (Ícono de Check)
* **Activación:** Clic sobre el ícono de **Check** (Aprobación).
* **Modal de Confirmación:**
  * Despliega el diálogo interactivo con el mensaje normativo:
    > *"¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra."*
  * Controles: Botón **"Cerrar"** (cancela la operación) y botón azul **"Aceptar"** (confirma la finalización).
* **Reglas de Negocio al Presionar "Aceptar":**
  1. **Transición Canónica de Estado:** El Itemplan transiciona de forma inmediata e irreversible del estado `Pre Liquidado` al estado **`Terminado`**.
  2. **Disparo Automático de Solicitudes de Orden de Compra (OC):**
     * **Escenario con Variación de Costos:** Si el monto final liquidado difiere del monto cotizado originalmente en la creación de la OC, el sistema genera automáticamente **TANTO la Solicitud de EDICIÓN OC COMO la Solicitud de CERTIFICACIÓN OC** en estado `PENDIENTE`.
     * **Escenario sin Variación de Costos:** Si el monto liquidado coincide con el presupuesto cotizado, el sistema genera directamente la **Solicitud de CERTIFICACIÓN OC** por el importe económico final validado.
  3. **Trazabilidad:** Se registra la validación conforme en `log_planobra` y se remueve el registro de la bandeja To-Be.

---

### 4.4 Rechazo y Devolución a Campo (Ícono de Tacho de Basura)
* **Activación:** Clic sobre el ícono de **Tacho de Basura** (Rechazo).
* **Modal de Advertencia:**
  * Despliega la ventana emergente con el mensaje de advertencia:
    > *"¿Está seguro de realizar esta operación? Asegúrese de validar la información"*
  * Controles: Botón **"NO"** (cancela la acción sin alterar el registro) y botón azul **"SÍ"** (confirma el rechazo).
* **Reglas de Negocio al Presionar "SÍ":**
  1. **Rechazo de Preliquidación:** La preliquidación técnica presentada por la contrata queda invalidada.
  2. **Reversión Inmediata a Estado "En Obra":** El Itemplan es devuelto automáticamente al estado **`En Obra`**.
  3. **Obligación de Subsanación en Campo:** La Empresa Colaboradora (EECC) queda obligada a corregir los trabajos físicos observados, subsanar las evidencias fotográficas o ajustar metrados en campo, debiendo rehacer el flujo de liquidación manual y de gestión hasta que el Itemplan vuelva al estado `Pre Liquidado` para reingresar a esta bandeja.
  4. **Trazabilidad:** Se registra el rechazo en `log_planobra` preservando el motivo y fecha de devolución.

---

## 5. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 5.1 Diagrama de Secuencia E2E de Validación PIN (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Bandeja Validación PIN (/bandejaValidacion)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PostgreSQL)
    participant RPA as ROBOTOC / SAP ERP
    actor EECC as Empresa Colaboradora (EECC)

    Note over Gestor,UI: 1. Consulta y Selección de Expedientes Pre-Liquidados
    Gestor->>UI: Ingresa a bandeja y pulsa "Filtrar"
    UI->>Core: GET /api/v1/fija/planta-interna/validaciones?estado=PreLiquidado
    Core->>DB: Consultar obras en estado Pre-Liquidado (idEstadoPlan = 9)
    DB-->>Core: Retorna registros Pre-Liquidados (13 columnas)
    Core-->>UI: Devuelve set de datos
    UI-->>Gestor: Despliega grilla con los 4 botones de acción

    opt Auditoría de Partidas y Sustentos
        Gestor->>UI: Clic en ícono "$" (Auditoría de Partidas PTR)
        UI-->>Gestor: Abre modal "AUDITORÍA DE PARTIDAS PTR" y muestra botón "Ver Partidas"
        Gestor->>UI: Clic en botón "Ver Partidas"
        UI->>Core: GET /api/v1/fija/planta-interna/validaciones/{itemplan}/partidas
        Core->>DB: Consultar partidas, baremos y cantidades inicial/final
        DB-->>Core: Retorna partidas detalladas
        Core-->>UI: Devuelve desglose (solo lectura con cantidades en amarillo)
        UI-->>Gestor: Presenta tabla "PTRs Asociadas", pulsa "Aceptar"

        Gestor->>UI: Clic en ícono Carpeta (Evidencias)
        UI->>Core: GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias
        Core-->>UI: Retorna lista de archivos y enlaces de descarga
        UI-->>Gestor: Despliega modal con enlaces "Descargar Evidencia N"
    end

    Note over Gestor,UI: 2. Dictamen de Validación: Aprobación o Rechazo
    alt Caso A: Dictamen APROBAR (Ícono Check)
        Gestor->>UI: Clic en ícono Check
        UI-->>Gestor: Abre modal "¿Está seguro de realizar esta acción?..."
        Gestor->>UI: Pulsa botón azul "Aceptar"
        UI->>Core: POST /api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar
        Core->>DB: Actualizar Itemplan a estado TERMINADO
        alt Si hubo variación de costos (Cotizado vs Liquidado)
            Core->>DB: Generar Solicitud EDICIÓN OC (PENDIENTE)
            Core->>DB: Generar Solicitud CERTIFICACIÓN OC (EN ESPERA ACTA)
        else Si no hubo variación de costos
            Core->>DB: Generar Solicitud CERTIFICACIÓN OC (EN ESPERA ACTA)
        end
        Core->>DB: Registrar bitácora en log_planobra
        DB-->>Core: Transacción confirmada
        Core-->>UI: Confirmación de aprobación (MSG-FIJ-752)
        UI-->>Gestor: Muestra éxito y remueve registro de la bandeja
        Note over Core,RPA: Las solicitudes de OC quedan listas para atención en SAP

    else Caso B: Dictamen RECHAZAR (Ícono Tacho)
        Gestor->>UI: Clic en ícono Tacho
        UI-->>Gestor: Abre pop-up de advertencia "¿Está seguro de realizar esta operación?..."
        Gestor->>UI: Pulsa botón azul "SÍ"
        UI->>Core: POST /api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar
        Core->>DB: Revertir Itemplan a estado EN OBRA
        Core->>DB: Registrar motivo de rechazo en log_planobra
        DB-->>Core: Transacción confirmada
        Core-->>UI: Confirmación de rechazo (MSG-FIJ-753)
        UI-->>Gestor: Registro devuelto y removido de la bandeja
        Note over Core,EECC: Sin notificaciones automáticas: la EECC consulta el retorno a EN OBRA en su bandeja de consulta
    end
```

---

## 6. Reglas de Negocio Vinculadas y Matriz de Transiciones

### 6.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC y Segregación de Roles):** El acceso a la Bandeja de Validación PIN está restringido estrictamente a los 10 perfiles autorizados de Integratel/TDP con Permiso DB ID `99`. Las empresas colaboradoras (EECC) tienen acceso denegado (SoD).
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad y Auditoría Transaccional):** Toda aprobación o rechazo registra de forma inmutable la estampa de tiempo, usuario gestor, montos validados y estado resultante en `log_planobra`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Itemplan y Estado Operativo):** La bandeja en arquitectura To-Be procesa exclusivamente obras cuyo estado operativo en base de datos corresponda estrictamente a `Pre Liquidado`.
* **[RN-FIJ-003](../../../../../01_glosario/reglas_negocio/fija.md) (Verificación de Variación y Disparo de Solicitudes OC):**
  * Si $\text{Monto Liquidado} \neq \text{Monto Cotizado Inicial}$, el sistema genera automáticamente **Solicitud de Edición OC** y **Solicitud de Certificación OC**.
  * Si $\text{Monto Liquidado} = \text{Monto Cotizado Inicial}$, el sistema genera únicamente **Solicitud de Certificación OC**.
* **[RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md) (Flujo Directo PIN):** La validación no requiere permisos municipales; tras la aprobación transiciona a `Terminado` y activa de inmediato el circuito de OC y firmas digitales de certificación.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Auditoría de Metrados y Evidencias Obligatorias):** Es condición mandatoria para la aprobación que el gestor audite las partidas en el modal visual y confirme la existencia de los protocolos de prueba e informes técnicos adjuntos.

### 6.2 Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento | Estado Destino | Entidad Afectada | Efecto en Procesos Downstream |
| :--- | :--- | :--- | :--- | :--- |
| **`PRE-LIQUIDADO` (`9`)** | Gestor TDP pulsa "Aceptar" en modal de Aprobación (Check) | **`TERMINADO` (`4`)** | `planobra` / `po` | La obra finaliza formalmente. Se disparan automáticamente las Solicitudes de Edición y/o Certificación OC ([Hitos 9.8 / 9.9](planta_interna.md#98-solicitud-edicion-orden-de-compra)). |
| **`PRE-LIQUIDADO` (`9`)** | Gestor TDP pulsa "SÍ" en pop-up de Rechazo (Tacho) | **`EN OBRA` (`3`)** | `planobra` / `po` | La obra revierte a ejecución. La EECC debe subsanar trabajos y rehacer la liquidación en sala técnica. |
| **Cualquiera** | Clic en "Cerrar" / "NO" en modales | Sin cambio | Ninguna | Cierra la ventana emergente sin aplicar modificaciones. |

### 6.3 Matriz SSOT de Excepciones y Mensajes Operativos

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-751` | Informativo | *"No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados."* | Criterios de búsqueda sin expedientes pendientes de validación. | Ajustar el filtro de Subproyecto o verificar el código de Itemplan. |
| `MSG-FIJ-752` | Éxito | *"La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."* | Aprobación exitosa y persistencia de solicitudes de compra. | La obra continúa hacia la atención de solicitudes y circuito de firmas. |
| `MSG-FIJ-753` | Advertencia | *"La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra."* | Dictamen de rechazo emitido por el Gestor TDP. | La contratista debe subsanar las observaciones en campo y reliquidar. |
| `MSG-FIJ-754` | Seguridad | *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."* | Intento de acceso de un perfil no autorizado o perteneciente a una EECC. | Iniciar sesión con un perfil autorizado con Permiso DB ID 99. |

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario INVEST)

Para la implementación desacoplada en el frontend moderno (Angular 18+) y microservicios backend (Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas:

### 7.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas [`HU-FIJ-252`]
* **Propósito:** Proveer la interfaz reactiva para consultar la cartera de obras de Planta Interna mediante los filtros de Itemplan y Subproyecto, buscador dinámico en grilla, paginación configurable ("15 Registros" por defecto) y aplicación estricta de la regla To-Be que lista exclusivamente obras en estado `Pre Liquidado`.
* **Alcance UI/Backend:** Cabecera con 2 filtros, grilla de 13 columnas y endpoint GET con filtro mandatorio por estado `Pre Liquidado`.
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_validacion::index`, `getBandejaValidacion` y `V_bandeja_validacion.php`.

#### Capacidad 2: Auditoría Técnica de Partidas y Descarga de Evidencias [`HU-FIJ-253`]
* **Propósito:** Permitir al Gestor TDP inspeccionar el desglose de partidas y actividades en el modal visual de solo lectura "EDITAR PTR" (con cantidades finales resaltadas en amarillo) y descargar los informes técnicos y protocolos desde el modal interactivo de "Evidencias".
* **Alcance UI/Backend:** Modales reactivos de consulta de partidas (solo lectura) y servicio de descarga de evidencias adjuntas.
* 📌 *Traza Legacy:* Reemplaza `getDetallePartidasVal` y visualizadores de documentos legacy.

#### Capacidad 3: Dictamen Resolutivo de Validación (Aprobación vs Rechazo) [`HU-FIJ-254`]
* **Propósito:** Gestionar la resolución del expediente: (1) Aprobación con pase formal a estado `Terminado` y disparo inteligente de solicitudes de OC (Edición + Certificación si hay variación de costos; o Certificación directa si no hay variación), y (2) Rechazo con reversión inmediata a estado `En Obra` para subsanación por la contrata.
* **Alcance Backend:** Transacción atómica que evalúa variaciones presupuestales, actualiza estados en `planobra`, inserta solicitudes de OC correspondientes y registra auditoría en `log_planobra`.
* 📌 *Traza Legacy:* Reemplaza `aprobarValidacionPIN` y `rechazarValidacionPIN`.

### 7.2 Criterios de Aceptación (Formato Gherkin BDD)

```gherkin
Característica: Validación y Dictamen de Obras Pre-Liquidadas de Planta Interna

  Escenario: Filtrado exclusivo de obras en estado Pre-Liquidado (Regla To-Be)
    Dado que el Gestor de Integratel con Permiso DB 99 accede a la Bandeja de Validación PIN
    Cuando pulsa el botón "Filtrar"
    Entonces el sistema consulta y despliega únicamente registros en estado "Pre Liquidado"
    Y oculta de forma automática cualquier obra que se encuentre en estado "Terminado"
    Y presenta la grilla de 13 columnas con los 4 botones de acción operativos.

  Escenario: Auditoría visual de partidas en modal sin término EDITAR (Solo Lectura)
    Dado que el Gestor visualiza una obra preliquidada en la grilla
    Cuando hace clic en el ícono de dólar "$" y posteriormente pulsa el botón de acción "Ver Partidas"
    Entonces el sistema abre el diálogo modal con el título "AUDITORÍA DE PARTIDAS PTR" sin renderizar la palabra "EDITAR"
    Y despliega la vista "PTRs Asociadas" en modo estrictamente de solo lectura
    Y resalta visualmente con fondo amarillo sólido las columnas de "CANTIDAD INICIAL" y "CANTIDAD FINAL"
    Y no permite modificar ningún valor numérico ni tarifario
    Y al presionar el botón "Aceptar" cierra la vista retornando a la grilla principal.

  Escenario: Aprobación de obra con variación de costos y disparo dual de solicitudes OC
    Dado que el Gestor verifica que los trabajos y evidencias son conformes
    Y constata que existió variación económica entre el monto cotizado original y el monto liquidado final
    Cuando pulsa el ícono de Check y confirma la operación presionando "Aceptar"
    Entonces el sistema transiciona la obra al estado "Terminado"
    Y genera automáticamente TANTO la solicitud de "EDICIÓN OC" COMO la solicitud de "CERTIFICACIÓN OC"
    Y registra la bitácora de auditoría en "log_planobra"
    Y remueve el registro de la bandeja de validación emitiendo el mensaje "MSG-FIJ-752".

  Escenario: Rechazo de preliquidación y reversión a estado En Obra
    Dado que el Gestor detecta omisión de pruebas reflectométricas o metrados no conformes
    Cuando pulsa el ícono de Tacho de Basura y confirma la operación presionando el botón "SÍ"
    Entonces el sistema revierte inmediatamente el estado de la obra a "En Obra"
    Y registra el rechazo en la bitácora "log_planobra"
    Y deja el expediente disponible para que la Empresa Colaboradora consulte la devolución en su respectiva bandeja, subsane los trabajos en campo y vuelva a liquidar (sin notificaciones automáticas)
    Y retira el expediente de la bandeja emitiendo el mensaje de advertencia "MSG-FIJ-753".
```

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja de Validación PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md. |
| `2.1.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Actualización y formalización integral con base en pruebas funcionales reales corregidas: formalización del rol exclusivo del Gestor TDP (EECC excluida bajo SoD); incorporación de la matriz oficial de 10 perfiles autorizados con Permiso DB ID 99 (`Bandeja Validación PIN`); formalización de la regla To-Be de filtrado exclusivo de obras en estado `Pre Liquidado` (ocultando obras en `Terminado`); definición de los filtros superiores y tabla de 13 columnas con paginación de 15 registros; especificación del modal "$" con comportamiento de solo lectura en el botón "EDITAR" (cantidades finales en amarillo); modal de evidencias con descarga de archivos; y modelado transicional exacto de Aprobación (pase a `Terminado` y generación automática de Edición OC + Certificación OC si hubo variación, o Certificación OC directa si no hubo variación) y Rechazo (reversión inmediata a `En Obra` para subsanación por la contrata). |
| `2.2.0` | 2026-11-09 | Antigravity AI / Analista Funcional | Directiva Poka-Yoke To-Be: Erradicación total de la palabra "EDITAR" en el modal de partidas del botón "$" (renombrado a "AUDITORÍA DE PARTIDAS PTR" y botón "Ver Partidas"), reafirmando el carácter estrictamente de consulta y fiscalización pasiva sin mutación de BD para evitar confusiones operativas. Alineación con insumos reales de HU-FIJ-253. |
| `2.3.0` | 2026-11-11 | Antigravity AI / Analista Funcional | Corrección de IDs canónicos de `estadoplan` conforme a `planta_interna.md` y catálogo SSOT: `PRE-LIQUIDADO` (`ID 9` en lugar de `5`), `TERMINADO` (`ID 4` en lugar de `6`) y `EN OBRA` (`ID 3`). |
