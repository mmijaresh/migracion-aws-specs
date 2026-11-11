---
flow_id: "FL-FIJ-RT-BANDEJACOTIZACION"
name: "Flujo Oficial de Bandeja de Cotización de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "planta_interna"
application: "HubLean / Plan Obra 2.0"
version: "2.3.0"
status: "APROBADO"
parent_flow: "planta_interna.md"
downstream_flow: "bandeja_aprobacion_interna_pin.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-243"
    - "HU-FIJ-244"
    - "HU-FIJ-245"
  antecessor_stories: []
  successor_stories:
    - "HU-FIJ-240"
    - "HU-FIJ-241"
    - "HU-FIJ-242"
legacy_trace:
  route: "/bandejaCotizacion"
  permission_db_id: 96
  permission_name: "Bandeja Cotización PIN"
  controller: "controllers/cf_plantaInterna/C_bandeja_cotizacion.php"
rbac:
  authorized_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Operador EECC / Contratista Titular"
    - id: 144
      name: "TERRITORIO_INGENIERIA_PIN_GESTOR"
      role: "Gestor Titular PIN (TDP)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial (TDP)"
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Redes (TDP)"
    - id: 119
      name: "DESPLIEGUE_REDES_JEFE"
      role: "Jefatura de Despliegue (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Super-Usuario (TDP)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de Cotización de Planta Interna (PIN) (`/bandejaCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJACOTIZACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Flujo Macro Maestro:** [planta_interna.md](planta_interna.md) (Hito 9.2: Cotización de la Obra)  
> **Flujo Downstream (Validación):** [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md) (Hito 9.3: Validación de Cotización)  
> **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_bandeja_cotizacion.php` (`/bandejaCotizacion`, Permiso ID: 96)  
> **Permiso Oficial RBAC:** `ID 96` — **Bandeja Cotización PIN** ([fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-243`, `HU-FIJ-244`, `HU-FIJ-245`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-020](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional basada en pruebas reales de producción)  

---

## 1. Identificación, Objetivo y Gobernanza RBAC

### 1.1 Actores y Responsabilidades del Módulo
El presente módulo centraliza la visibilidad y gestión de la cartera de obras de Planta Interna que requieren formulación técnica y económica de presupuesto. Participan dos actores operativos complementarios:

1. **Empresa Colaboradora (EECC):**
   * Es el usuario operativo principal del módulo.
   * Utiliza la bandeja para consultar los Itemplans asignados a su contrata, auditar fechas clave de ejecución, revisar el historial transaccional de la obra a través de la columna **VER LOG** y acceder a la pantalla de detalle para ingresar y desglosar las partidas de cotización en la estación técnica **`PIN`**.
   * Filtro de seguridad mandatorio: Las contratas visualizan estrictamente los expedientes asociados a su propia razón social (`eeccSession`).

2. **Gestor de Integratel (TDP):**
   * Rol de supervisión, auditoría y seguimiento transversal.
   * Cuenta con visibilidad a nivel nacional o multizonal para monitorear el avance del portafolio en fase de cotización, fiscalizar plazos de formulación técnica por contrata y auditar bitácoras antes de la fase de aprobación.

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo maestro de seguridad y perfiles [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la ruta `/bandejaCotizacion` exige contar con el **Permiso DB ID `96` (`Bandeja Cotización PIN`)**, asignado a un universo cerrado de **9 perfiles técnicos activos**:

| ID Perfil | Nombre Oficial del Perfil Técnico | Actor / Área Funcional | Scope JWT Requerido | Rol Operativo y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :--- |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresa Colaboradora (EECC) | `fija:eecc:operador` | **Operador EECC Titular:** Consulta sus obras asignadas, audita fechas, abre historial y accede a cotizar la estación PIN. |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Gestor de Red TDP (PIN) | `fija:pin:gestor` | **Gestor Titular PIN:** Monitoreo transversal de la cartera PIN en formulación económica previa a aprobación. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Gestor de Red TDP (Territorio) | `fija:pin:gestor` | **Gestor Territorial:** Seguimiento de proyectos de planta interna en ámbito zonal. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Gestor de Red TDP (Redes) | `fija:redes:gestor` | **Gestor de Redes:** Supervisión de adecuaciones técnicas en centrales y cabeceras ópticas. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Jefatura TDP | `fija:jefe:aprobador` | **Jefatura de Despliegue:** Auditoría ejecutiva de avance y cumplimiento de plazos de cotización. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Jefatura TDP | `fija:jefe:aprobador` | **Jefatura de Ingeniería:** Fiscalización de compromisos contractuales de las contratas. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Soporte Técnico TDP | `fija:admin:soporte` | **Soporte de Ingeniería:** Monitoreo operativo y asistencia técnica en incidencias de cotización. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Técnico TDP | `fija:admin:soporte` | **Soporte de Despliegue:** Soporte operativo de flujo y seguimiento al ciclo de vida de obras. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD TDP | `fija:admin:soporte` | **Soporte TI / Super-Usuario:** Asistencia transversal ante contingencias, auditoría de logs y trazabilidad. |

> [!NOTE]
> **Segregación de Funciones (SoD) en el Ecosistema PIN:** A diferencia de la [Bandeja de Aprobación PIN](bandeja_aprobacion_interna_pin.md) (donde las contratas tienen prohibición absoluta de acceso para evitar auto-aprobaciones), en esta **Bandeja de Cotización** el perfil `127` (`TERRITORIO_INGENIERIA_CONTRATAS`) es el actor fundamental de formulación técnica, manteniendo restringido su alcance a la carga de datos sin capacidades de dictamen aprobatorio sobre solicitudes de OC.

### 1.3 Objetivo del Módulo
Centralizar, controlar y agilizar la relación de obras de Planta Interna asignadas a las empresas colaboradoras, permitiendo consultar su estatus operativo, fechas programadas de ejecución, evidencias adjuntas, trazabilidad histórica en bitácoras y acceder al detalle técnico de la estación **`PIN`** para el registro de cotizaciones de Mano de Obra (MO) y Materiales (MAT).

### 1.4 Posicionamiento en el Flujo Macro de Planta Interna
En el marco del ciclo de vida integral normado en [planta_interna.md](planta_interna.md), el presente módulo implementa el **Hito 9.2: Cotización de la Obra**:

$$\text{9.1 Registro de Obra PIN} \longrightarrow \mathbf{9.2\text{ Cotización de Obra (bandeja\_cotizacion\_pin.md)}} \longrightarrow \text{9.3 Validación Gestor TDP (bandeja\_aprobacion\_interna\_pin.md)}$$

Si una cotización es rechazada en el Hito 9.3 por el Gestor TDP, el **Itemplan conserva el estado `DISEÑO` (`ID 2`)** y su cotización/PTR rechazada retorna automáticamente habilitada para edición en esta bandeja de cotización para que la EECC ajuste las partidas observadas y vuelva a someter la cotización a revisión.

---

## 2. Filtros Superiores de Búsqueda y Herramientas de Grilla

La cabecera superior del módulo dispone de controles selectivos y herramientas interactivas que optimizan la localización de expedientes:

### 2.1 Catálogo de Filtros Superiores de Búsqueda

| Filtro / Control | Tipo de Control UI | Valores y Origen de Datos | Función Operativa y Comportamiento |
| :--- | :--- | :--- | :--- |
| **SUB PROYECTO** | Menú desplegable (`select`) | Catálogo maestro de subproyectos PIN (ej. `APAGADOS 2026`, `OBRAS CAPEX CT CERCADO REDES IP`, etc.). | Delimita las obras según la línea de inversión o programa técnico de planta interna. |
| **ZONAL** | Menú desplegable (`select`) | Demarcaciones zonales operativas (ej. `LIMA ESTE`, `LIMA OESTE`, `AREQUIPA`, etc.). | Filtra los expedientes según la región geográfica de la central o sala técnica. |
| **MES PREVISTO EJECUCIÓN** | Menú desplegable (`select`) | 12 meses del año: `ENERO` a `DICIEMBRE`. | Filtra las obras según el mes calendario programado para el inicio de trabajos. |
| **USUARIO** | Menú desplegable (`select`) | Catálogo de usuarios del sistema pertenecientes a los roles de gestión y supervisión. | Filtra los registros según el usuario creador o responsable asignado de la obra. |

### 2.2 Controles Utilitarios de la Grilla

* **Buscador Rápido ("Buscar registros..."):** Campo de texto reactivo en cabecera de tabla que filtra instantáneamente los registros mostrados por coincidencia parcial en cualquiera de las columnas (Itemplan, Proyecto, Subproyecto, Nombre, MDF/Nodo, Zonal, EECC).
* **Paginación Fija Configurable ("15 Registros"):** Selector de paginación establecido por defecto en **15 registros por vista**, con controles de avance, retroceso y visualización del rango activo (ej. *"Mostrando 1 a 15 de N registros"*).
* **Botón Imprimir:** Genera una vista de impresión limpia y estructurada de la tabla filtrada.
* **Botón Pantalla Completa (Full Screen):** Expande la grilla al área completa del monitor para auditorías masivas de cartera.
* **Botones de Exportación / Descarga:** Permite la exportación del set de datos tabular a formatos **Excel (.xlsx)** y **CSV (.csv)** con integridad de metadatos.

---

## 3. Estructura de la Tabla Principal

La grilla despliega el universo de obras en estado de cotización asignadas a las empresas colaboradoras. Conforme a las evidencias extraídas de pruebas de producción, la grilla está estructurada de la siguiente manera:

* **Columna Inicial de Evidencia (Sin cabecera en As-Is / To-Be: "Evidencia"):**  
  En el sistema legado esta primera columna aparece en blanco (sin texto de encabezado). En la arquitectura To-Be se formaliza con la cabecera **`Evidencia`**. Su propósito es mostrar el enlace o ícono de descarga del archivo de sustento técnico adjuntado de manera voluntaria durante el alta de la obra en [registro_individual_planta_interna.md](registro_individual_planta_interna.md). Dado que la carga de dicho archivo es opcional, en los Itemplans sin archivo esta celda se presenta vacía, mientras que en aquellos con archivo cargado se renderiza el botón/ícono directo de descarga.
* **11 Columnas con Cabecera Formal + Columna Final de Log:**

| N° Col. | Cabecera Oficial | Tipo de Dato | Formato Visual / Comportamiento | Función Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| **0** | **[Evidencia]** *(En blanco As-Is)* | Componente UI / Enlace | Ícono de archivo o celda vacía | Muestra el archivo de sustento técnico preliminar cargado en el alta de obra. Si no se adjuntó archivo, permanece vacía. |
| **1** | **ITEMPLAN** | Alfanumérico (10 car.) | Enlace clickeable en texto (ej. `26-9913427334`). | Identificador unívoco del plan de obra. Al pulsar sobre el enlace, navega a la consola de Detalle de Obra (`/detalleIP?item=...`) para cotizar la estación PIN. |
| **2** | **PROYECTO** | Texto | Etiqueta estándar (ej. `APAGADOS 2026`). | Denominación del macro-proyecto de infraestructura fija. |
| **3** | **SUBPROYECTO** | Texto | Texto descriptivo (ej. `OBRAS CAPEX CT CERCADO REDES IP`). | Línea técnica de inversión a la que pertenece la obra. |
| **4** | **NOMBRE** | Texto | Nombre del plan concatenado (ej. `VILLA EL SALVADOR - MIRAFLORES - VSU0-VILLA EL SALVADOR`). | Cadena resultante de la concatenación de Central + Lugar generada en el registro de la obra. |
| **5** | **MDF/NODO** | Texto | Código y nombre de central (ej. `VSU0-VILLA EL SALVADOR`). | Identificación técnica de la central telefónica o MDF donde se ejecuta el trabajo. |
| **6** | **ZONAL** | Texto | Demarcación territorial (ej. `LIMA ESTE`). | Zona geográfica operativa asociada a la central técnica. |
| **7** | **EECC** | Texto | Razón social de la contrata (ej. `DOMINION`). | Empresa colaboradora asignada para la formulación económica y ejecución física. |
| **8** | **FEC. INICIO** | Fecha (`DD/MM/YYYY`) | Fecha formal de arranque (ej. `17/08/2026`). | Fecha programada para el inicio de trabajos registrada en el alta de obra. |
| **9** | **FEC. PREV. EJECUCION** | Fecha (`DD/MM/YYYY`) | Fecha límite programada (ej. `15/11/2026`). | Compromiso temporal para la culminación de actividades y liquidación de obra. |
| **10** | **ESTADO** | Texto / Badge | Denominación operativa (ej. `Pre Diseño`, o `Diseño` con cotización rechazada). | Estado operativo del Itemplan en la máquina de estados canónica de Planta Interna (`PRE-DISEÑO` [ID `1`] o `DISEÑO` [ID `2`]). |
| **11** | **ADELANTO FEC** | Texto | Indicador afirmativo/negativo (`NO` / `SI`). | Señaliza si la obra cuenta con una solicitud registrada de adelanto de fecha de ejecución. |
| **12** | **VER LOG** | Componente UI / Ícono | Botón con **ícono de lupa**. | Abre la ventana modal interactiva de auditoría y trazabilidad histórica estructurada en 2 pestañas ("DETALLE IP" y "PLAN DE OBRA"). |

---

## 4. Acciones Operativas y Navegación desde la Grilla

Desde la tabla principal se habilitan tres interacciones operativas fundamentales:

### 4.1 Consulta y Descarga de Archivo de Sustento (Columna "Evidencia")
* Al pulsar sobre el ícono de documento presente en la primera columna, el sistema descarga directamente el archivo técnico de sustento subido en el registro inicial ([registro_individual_planta_interna.md](registro_individual_planta_interna.md)).
* Si la obra fue registrada sin adjunto opcional, la celda se muestra limpia sin controles interactivos.

### 4.2 Consulta de Trazabilidad y Auditoría (Ícono de Lupa en columna VER LOG)

Al hacer clic sobre el botón con **ícono de lupa** en la columna **VER LOG**, el sistema despliega una ventana modal interactiva con la cabecera:
$$\mathbf{\text{ITEMPLAN: [CÓDIGO\_ITEMPLAN]}}$$

La ventana modal se encuentra estructurada internamente de forma estricta en **dos pestañas (tabs)** temáticas:

#### Tab 1: "DETALLE IP"
Muestra el tablero resumen con las 5 fechas críticas operativas extraídas de producción (`Detalle IP.png`):
* **FECHA DE CREACION:** Estampa temporal de registro inicial del expediente en la plataforma (ej. `2024-04-25`).
* **FECHA DE INICIO:** Fecha formal programada para el inicio físico de los trabajos de Planta Interna (ej. `2024-04-26`).
* **FECHA PREV. EJEC.:** Fecha límite programada para la culminación de actividades (ej. `2024-05-26`).
* **FECHA TERMINO:** Fecha efectiva de cierre físico de actividades (se muestra `-` si la obra continúa abierta o en cotización).
* **FECHA PRE LIQUIDACION:** Fecha registrada al enviar la obra a preliquidación tras culminar trabajos de campo (se muestra `-` si aún no preliquida).

#### Tab 2: "PLAN DE OBRA"
Despliega la bitácora transaccional e histórica de movimientos registrados sobre la obra (`log_planobra`), estructurada en una tabla cronológica:
* **ACCIÓN:** Identificador del hito ejecutado (ej. `CREACION`, `COTIZACION`, `RECHAZO_COTIZACION`, `APROBACION_COTIZACION`).
* **USUARIO:** Código o identificador de cuenta del operador del sistema que realizó la intervención.
* **FECHA REGISTRO:** Fecha y hora exacta de la transacción persistida.
* **OBSERVACIONES:** Detalle textual con las justificaciones técnicas, notas de replanteo o motivos de observación emitidos.

> [!IMPORTANT]
> **Aclaración Arquitectural sobre Evidencias:**  
> En el modal de log **NO existe pestaña de "Evidencia"**. Los documentos de sustento cargados al registrar la obra se gestionan exclusivamente desde la primera columna (**Evidencia**) de la grilla principal.

* **Control de Cierre:** Botón `"x"` ubicado en la esquina superior derecha del modal para retornar a la grilla principal sin modificar el contexto ni los filtros activos.

### 4.3 Acceso al Detalle y Cotización del Itemplan (Clic en Código ITEMPLAN)

Al hacer clic sobre el código del Itemplan renderizado en enlace de texto (columna **ITEMPLAN**), el sistema redirige al usuario hacia la pantalla especializada de gestión integral de la obra:
$$\mathbf{\text{DETALLE ITEMPLAN: [CÓDIGO\_ITEMPLAN]}} \quad \text{(Ruta: } \texttt{/detalleIP?item=[CÓDIGO\_ITEMPLAN]}\text{)}$$

Esta pantalla comprende dos secciones centrales para la contratista:

#### A. Barra Visual de Progresión de la PTR / Estación PIN (Detalle Itemplan)
Muestra una línea de tiempo o *stepper* operativo propio de la **PTR / estación técnica** dentro de `/detalleIP` (distinto de los 7 estados macro del Itemplan):

$$\text{No Aprobado} \longrightarrow \text{Aprobado} \longrightarrow \text{Pendiente de Validación} \longrightarrow \text{Liquidado} \longrightarrow \text{Certificado}$$

#### B. Sección de Estaciones Técnicas y Cotización PIN
1. **Tarjeta de la Estación Planta Interna:** Identificada con la etiqueta destacada **`PIN`**.
2. **Botón Técnico Interactivo (`act_PIN`):** Botón de acción para la actividad de Planta Interna.
3. **Flujo de Ingreso y Formulación de Partidas:**
   * Al accionar el botón `act_PIN`, la contrata accede al formulario de cotización técnica.
   * La EECC registra el desglose de partidas de **Mano de Obra (MO)** (actividad, precio unitario, baremo, cantidad) y **Materiales (MAT)** (kit de materiales y metrado).
   * Al confirmar la cotización, los montos totales se consolidan, el **Itemplan transiciona al estado canónico `DISEÑO` (`ID 2`)** (con cotización/PTR en subestado interno *Pendiente de evaluación*) y pasa automáticamente a la cola de la **Bandeja de Aprobación PIN** ([`bandeja_aprobacion_interna_pin.md`](bandeja_aprobacion_interna_pin.md)) para la evaluación resolutiva del Gestor TDP.

---

## 5. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 5.1 Diagrama de Flujo Operativo de la Bandeja de Cotización (Flowchart Mermaid)

```mermaid
flowchart TD
    subgraph EECC_TDP ["1. Actores: Empresa Colaboradora (EECC) y Gestor TDP"]
        A(["🟢 Inicio: Acceso a Bandeja de Cotización PIN"])
        view_bandeja["🖥️ Ingresar a Bandeja de Cotización (/bandejaCotizacion)"]
        apply_filters["🎛️ Aplicar Filtros: Subproyecto, Zonal, Mes Previsto o Usuario"]
        quick_search["🔍 Usar Buscador Rápido ('Buscar registros...')"]
        view_table["📋 Visualizar Tabla Principal (Columna Evidencia + 11 Col. + VER LOG | 15 Reg.)"]
        dec_nav{"¿Acción a realizar en la grilla?"}
    end

    subgraph Evidencia_Action ["2. Descarga de Evidencia Preliminar"]
        btn_evid["📎 Clic en Archivo (Columna 'Evidencia')"]
        download_evid["💾 Descargar Sustento Técnico de Alta (S3)"]
    end

    subgraph Modal_Audit ["3. Auditoría y Trazabilidad (Modal 2 Tabs)"]
        btn_lupa["🔍 Clic en Ícono de Lupa (Columna VER LOG)"]
        open_modal["🪟 Desplegar Modal: ITEMPLAN [CÓDIGO]"]
        tab_ip["📅 Tab 'DETALLE IP': Fechas de Creación, Prevista, Terminado, Validación"]
        tab_plan["📜 Tab 'PLAN DE OBRA': Bitácora (Acción, Usuario, Fecha, Observaciones)"]
        close_x["✖️ Clic en 'x' -> Retorno a Grilla"]
    end

    subgraph Detalle_PIN ["4. Detalle de Obra y Cotización de Estación PIN"]
        btn_itemplan["🔗 Clic en Código ITEMPLAN (Enlace Texto)"]
        nav_detalle["🚀 Redirección a Detalle Itemplan (/detalleIP?item=...)"]
        bar_states["📊 Stepper PTR/Estación: No Aprobado → Aprobado → Pendiente Val. → Liquidado → Certificado"]
        card_pin["🏢 Tarjeta de Estación Técnica 'PIN'"]
        btn_act_pin["⚙️ Clic en Botón Interactivo 'act_PIN'"]
        form_cot["📝 Registrar Partidas de Mano de Obra (MO) y Materiales (MAT)"]
        send_cot["📤 Confirmar y Enviar Cotización"]
        fin_bandeja(["🔴 Fin: Expediente enviado a Bandeja de Aprobación PIN"])
    end

    A --> view_bandeja
    view_bandeja --> apply_filters
    apply_filters --> view_table
    quick_search --> view_table
    view_table --> dec_nav

    dec_nav -->|Descargar Archivo de Alta| btn_evid
    btn_evid --> download_evid

    dec_nav -->|Auditar Trazabilidad| btn_lupa
    btn_lupa --> open_modal
    open_modal --> tab_ip
    open_modal --> tab_plan
    tab_ip --> close_x
    tab_plan --> close_x
    close_x --> view_table

    dec_nav -->|Cotizar Partidas| btn_itemplan
    btn_itemplan --> nav_detalle
    nav_detalle --> bar_states
    bar_states --> card_pin
    card_pin --> btn_act_pin
    btn_act_pin --> form_cot
    form_cot --> send_cot
    send_cot --> fin_bandeja
```

### 5.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Bandeja Cotización UI (/bandejaCotizacion)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PostgreSQL)
    participant S3 as Repositorio S3 Documental
    participant DetUI as Detalle Itemplan UI (/detalleIP)
    actor Gestor as Gestor Integratel (TDP)

    Note over EECC,UI: 1. Consulta y Filtrado de Obras Asignadas
    EECC->>UI: Ingresa a Bandeja de Cotización PIN
    UI->>Core: GET /api/v1/fija/planta-interna/cotizaciones?eecc={eeccSession}&filtros...
    Core->>DB: Consultar obras asignadas a la EECC en estado de cotización
    DB-->>Core: Retorna lista paginada (15 registros por página)
    Core-->>UI: Devuelve set de datos estructurado (Evidencia, Itemplan, Fechas, VER LOG)
    UI-->>EECC: Despliega tabla con columna Evidencia, Itemplan y botón lupa en VER LOG

    opt Descarga de Evidencia Inicial de Alta
        EECC->>UI: Clic en enlace de archivo en columna "Evidencia"
        UI->>Core: GET /api/v1/fija/planta-interna/obras/{itemplan}/archivo-alta
        Core->>S3: Obtener URL firmada de descarga
        S3-->>Core: URL de descarga temporal
        Core-->>UI: 200 OK con URL
        UI-->>EECC: Inicia descarga del archivo de sustento técnico
    end

    opt Consulta de Trazabilidad en Modal 2 Tabs
        EECC->>UI: Clic en ícono de lupa (columna VER LOG)
        UI->>Core: GET /api/v1/fija/planta-interna/obras/{itemplan}/trazabilidad
        Core->>DB: Consultar fechas IP e historial log_planobra
        DB-->>Core: Retorna fechas y bitácora
        Core-->>UI: Devuelve objeto con 2 colecciones (detalleIp, planObra)
        UI-->>EECC: Despliega modal interactivo con tabs: DETALLE IP y PLAN DE OBRA
        EECC->>UI: Clic en "x" -> Cierra modal y regresa a tabla
    end

    Note over EECC,DetUI: 2. Navegación a Detalle de Obra y Cotización PIN
    EECC->>UI: Clic en código ITEMPLAN (enlace de texto)
    UI->>DetUI: Redirige a /detalleIP?item={itemplan}
    DetUI->>Core: GET /api/v1/fija/planta-interna/obras/{itemplan}/detalle-completo
    Core->>DB: Obtener barra de progresión de estados y estaciones técnicas
    DB-->>Core: Retorna estados de obra y estación PIN activa
    Core-->>DetUI: Devuelve detalle de obra y metadata de estación PIN
    DetUI-->>EECC: Renderiza barra de progresión y tarjeta "PIN" con botón "act_PIN"

    EECC->>DetUI: Clic en botón "act_PIN"
    DetUI-->>EECC: Abre formulario de ingreso de partidas MO y MAT
    EECC->>DetUI: Completa metrados, baremos y kits, pulsa "Enviar Cotización"
    DetUI->>Core: POST /api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/cotizar
    Core->>DB: Persistir partidas cotizadas y actualizar Itemplan a estado DISEÑO (ID 2)
    Core->>DB: Registrar bitácora en log_planobra
    DB-->>Core: Confirmación transaccional
    Core-->>DetUI: Confirmación de envío exitoso (MSG-FIJ-726)
    DetUI-->>EECC: Alerta de cotización enviada a evaluación

    Note over Core,Gestor: El expediente ingresa automáticamente a la Bandeja de Aprobación PIN
    Gestor->>Core: Consulta Bandeja Aprobación PIN (/aprobInterna)
    Core-->>Gestor: El Itemplan aparece listo para dictamen de aprobación o rechazo
```

---

## 6. Reglas de Negocio Vinculadas y Matriz de Transiciones

### 6.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC y Segregación de Roles):** El acceso a la Bandeja de Cotización exige contar con el **Permiso DB ID `96` (`Bandeja Cotización PIN`)**. Permite interacción de la contrata (`TERRITORIO_INGENIERIA_CONTRATAS` [127]) y de los perfiles de supervisión y gestión de Integratel TDP ([144, 145, 110, 119, 132, 126, 106, 149]).
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad y Auditoría Transaccional):** Toda consulta de historial en el modal refleja estrictamente los eventos históricos persistidos en `log_planobra`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Itemplan y Estado Operativo):** La bandeja lista exclusivamente expedientes de Planta Interna en estado `PRE-DISEÑO` (`ID 1`) pendientes de cotización inicial, o en estado `DISEÑO` (`ID 2`) cuya cotización/PTR fue rechazada en la Bandeja de Aprobación PIN y requiere re-cotización.
* **[RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md) (Flujo Directo de Planta Interna PIN):** Las obras de Planta Interna no requieren permisos municipales de vía pública; una vez cotizadas y validadas, avanzan directamente a la solicitud de creación de OC.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Aislamiento Territorial y Seguridad por Contrata):** Si el usuario autenticado pertenece a una EECC, la consulta filtra mandatoriamente las obras asignadas a su empresa (`eeccSession`).
* **[RN-FIJ-020](../../../../../01_glosario/reglas_negocio/fija.md) (Enlace Bidireccional con Detalle de Obra):** El código del Itemplan en la grilla actúa como enlace directo hacia la consola unificada `/detalleIP?item=...`, garantizando la continuidad operativa sin pérdida de contexto.

### 6.2 Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento | Estado Destino | Entidad Afectada | Efecto Operativo |
| :--- | :--- | :--- | :--- | :--- |
| **ALTA DE OBRA** | Gestor TDP registra Itemplan en `regindPI` | **`PRE-DISEÑO` (`ID 1`)** | `planobra` | Ingresa a la cola visible de la Bandeja de Cotización PIN para la EECC asignada. |
| **`PRE-DISEÑO` (`ID 1`)** *(o `DISEÑO` con cotización rechazada)* | EECC ingresa a `/detalleIP` y envía partidas vía `act_PIN` | **`DISEÑO` (`ID 2`)** *(cotización/PTR: Pendiente de evaluación)* | `planobra` / `ptr_planta_interna` | La cotización queda registrada para evaluación del Gestor TDP y pasa a la cola de la [Bandeja de Aprobación PIN](bandeja_aprobacion_interna_pin.md). |
| **`DISEÑO` (`ID 2`)** *(cotización/PTR en evaluación)* | Gestor TDP rechaza cotización en `/aprobInterna` | **`DISEÑO` (`ID 2`)** *(subestado: Cotización/PTR rechazada editable)* | `ptr_planta_interna` / `planobra` | El Itemplan conserva el estado `DISEÑO` (`ID 2`) y su cotización/PTR retorna habilitada a la Bandeja de Cotización PIN para que la EECC reajuste partidas y cantidades. |

### 6.3 Matriz SSOT de Excepciones y Mensajes Operativos

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-721` | Seguridad | *"Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada."* | Usuario de EECC sin atributo de empresa en sesión JWT. | Reautenticarse con credenciales formalmente vinculadas a una EECC autorizada. |
| `MSG-FIJ-722` | Seguridad | *"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."* | Perfil carente del permiso `Bandeja Cotización PIN`. | Solicitar asignación del perfil correspondiente en el módulo de seguridad. |
| `MSG-FIJ-723` | Validación | *"No se encontraron obras de Planta Interna que coincidan con los filtros aplicados."* | Criterios de búsqueda sin coincidencias en la cartera activa. | Ampliar el rango de filtros o validar la asignación del Itemplan con el Gestor TDP. |
| `MSG-FIJ-725` | Advertencia | *"El archivo de evidencia técnica no se encuentra disponible para descarga."* | Archivo documental no hallado en el repositorio físico. | Reintentar la descarga o solicitar la recarga de sustentos en Detalle de Obra. |
| `MSG-FIJ-726` | Éxito | *"Cotización de estación PIN enviada con éxito a la Bandeja de Aprobación."* | Partidas registradas y persistidas correctamente. | El expediente queda en cola de evaluación por el Gestor TDP. |

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario INVEST)

Para la implementación desacoplada en el frontend moderno (Angular 18+) y servicios backend (Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas:

### 7.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN [`HU-FIJ-243`]
* **Propósito:** Proveer la interfaz reactiva para buscar y filtrar expedientes de Planta Interna mediante los 4 filtros superiores (Subproyecto, Zonal, Mes Previsto, Usuario), buscador rápido dinámico, paginación fija de 15 registros por vista y despliegue de la tabla con columna inicial de Evidencia, 11 columnas con cabecera y columna final VER LOG con aislamiento de contrata.
* **Alcance UI/Backend:** Componentes de cabecera, grilla con paginador de 15 registros, filtros reactivos, descarga de archivos de sustento y endpoint GET con control de seguridad por `eeccSession`.
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_cotizacion::index`, `filtrarTablaCotizacion` y `V_bandeja_cotizacion.php`.

#### Capacidad 2: Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas [`HU-FIJ-244`]
* **Propósito:** Permitir al usuario inspeccionar en ventana modal el historial transaccional de una obra pulsando el ícono de lupa en la columna VER LOG, accediendo exclusivamente a los tabs: **DETALLE IP** (fechas clave de planta interna) y **PLAN DE OBRA** (bitácora histórica de intervenciones).
* **Alcance UI/Backend:** Diálogo modal reactivo en 2 pestañas con consumo del historial de `log_planobra` y fechas operativas de la obra.
* 📌 *Traza Legacy:* Reemplaza enlaces modales generados en `makeHTLMTablaConsulta`.

#### Capacidad 3: Creación de PTR de Planta Interna y Cotización por Estación y Área [`HU-FIJ-245`]
* **Propósito:** Habilitar la transición desde el código de Itemplan hacia la consola `/detalleIP`, acceder al área técnica `MO_PIN` de la estación PIN, desplegar la interfaz de dos tablas vinculadas en "CREACION PTR DEL ITEMPLAN", seleccionar actividades del catálogo superior mediante `CHECK`, capturar cantidades con cómputo algorítmico en tiempo real de Mano de Obra y Materiales, y guardar la PTR generando su identificador único y visualizándola bajo el estado "No Aprobado" en el detalle de obra.
* **Alcance UI/Backend:** Componentes de Detalle de Itemplan, stepper de 7 estados, áreas `MAT_PIN`/`MO_PIN`, pantalla de creación de PTR con doble grilla interactiva, motor de cálculo en cliente y endpoint POST de generación de PTR.
* 📌 *Traza Legacy:* Reemplaza enlaces hacia `detalleIP`, `creacionPTR` y controladores de actividades de estación PIN.

### 7.2 Criterios de Aceptación (Formato Gherkin BDD)

```gherkin
Característica: Gestión y Cotización de Obras en Bandeja de Cotización PIN

  Escenario: Filtrado de cartera asignada a la Empresa Colaboradora y visualización de columnas
    Dado que el usuario de la EECC "DOMINION" con Permiso DB 96 accede a la Bandeja de Cotización PIN
    Cuando selecciona el Subproyecto "OBRAS CAPEX CT CERCADO REDES IP" y Zonal "LIMA ESTE"
    Entonces el sistema consulta las obras y despliega únicamente los Itemplans asignados a "DOMINION"
    Y presenta la tabla estructurada con la columna inicial de Evidencia y las columnas ITEMPLAN, PROYECTO, SUBPROYECTO, NOMBRE, MDF/NODO, ZONAL, EECC, FEC. INICIO, FEC. PREV. EJECUCION, ESTADO, ADELANTO FEC y VER LOG
    Y muestra el código del Itemplan "26-9913427334" como enlace clickeable
    Y muestra en la columna "VER LOG" un botón interactivo con ícono de lupa.

  Escenario: Inspección de trazabilidad en modal interactivo de 2 pestañas
    Dado que el operador visualiza el Itemplan "26-9913427334" en la tabla principal
    Cuando hace clic en el ícono de lupa de la columna "VER LOG"
    Entonces el sistema despliega una ventana modal con cabecera "ITEMPLAN: 26-9913427334"
    Y permite alternar exclusivamente entre las pestañas "DETALLE IP" y "PLAN DE OBRA"
    Y en "DETALLE IP" muestra las fechas de Creación, Prevista, Terminado, Validación y Cancelado
    Y en "PLAN DE OBRA" lista cronológicamente las acciones, usuarios y observaciones de auditoría
    Y al pulsar el botón "x" cierra la ventana volviendo a la tabla sin alterar los filtros.

  Escenario: Navegación al Detalle de Obra, selección de área MO_PIN y generación de PTR
    Dado que la contrata requiere formular la cotización técnica y económica de un Itemplan
    Cuando hace clic sobre el código del Itemplan "26-9913427334"
    Entonces el sistema navega a la pantalla "DETALLE ITEMPLAN" (/detalleIP)
    Y muestra la barra horizontal de 7 estados y la tarjeta técnica de la estación "PIN"
    Cuando pulsa sobre el área técnica "MO_PIN"
    Entonces el sistema abre la pantalla "CREACION PTR DEL ITEMPLAN: 26-9913427334"
    Y presenta la tabla superior de catálogo de actividades y la tabla inferior de cotización
    Cuando marca una actividad en el catálogo, ingresa cantidad y pulsa "Guardar"
    Entonces el sistema genera el código de la PTR
    Y redirige a "DETALLE ITEMPLAN" mostrando la tarjeta de la PTR bajo el estado "No Aprobado"
    Y la PTR queda encolada en la Bandeja de Aprobación PIN para el Gestor TDP.
```

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja de Cotización PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md. |
| `2.1.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Actualización y formalización integral con base en pruebas funcionales reales: formalización de roles (EECC cotizador vs Gestor TDP auditor); matriz oficial de 9 perfiles técnicos autorizados con Permiso DB 96 (`Bandeja Cotización PIN`). |
| `2.2.0` | 2026-11-06 | Antigravity AI / Analista Funcional | Corrección estructural conforme a pruebas de producción y assets reales: reemplazo de columna ACCIÓN por VER LOG con ícono de lupa; corrección de Tab 1 a "DETALLE IP" y eliminación definitiva de Tab 3 "EVIDENCIA"; reestructuración completa de las columnas de la tabla principal incorporando la columna inicial "Evidencia" (archivo opcional de registro inicial), columnas MDF/NODO y ADELANTO FEC, y sincronización de historias hijas. |
| `2.3.0` | 2026-11-11 | Antigravity AI / Analista Funcional | Alineación canónica de estados con `planta_interna.md`: uso exclusivo de los estados de Itemplan `PRE-DISEÑO` (`1`) y `DISEÑO` (`2`) en cotización y rechazo (reemplazando denominaciones inexistentes `PRE REGISTRO`, `DISEÑO / COTIZADO`, `RECHAZADO EN APROBACIÓN` y `RE-COTIZAR`) y aclaración del stepper operativo de la PTR/Estación en `/detalleIP`. |
