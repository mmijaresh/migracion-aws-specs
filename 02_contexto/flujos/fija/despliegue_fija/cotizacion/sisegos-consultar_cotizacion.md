---
flow_id: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
name: "Flujo Oficial de Consultar Cotización Sisegos (CONSULTA SISEGO)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 185
permission_parent_id: 230
module_id: 2
route: "/getConsultaCotizacionInd"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_ejecucion/M_cotizaciones"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-044"
  - "HU-FIJ-309"
  - "HU-FIJ-310"
  - "HU-FIJ-311"
related_flows:
  - "bandeja_cotizacion_pin_sisego.md"
  - "cotizacion-bandeja_validacion_cotizacion_sisegos.md"
  - "sisegos.md"
child_flows:
  - "consultar_cotizacion_sisegos/subflujo_01_consulta_filtrado_cotizaciones_sisego.md"
  - "consultar_cotizacion_sisegos/subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md"
  - "consultar_cotizacion_sisegos/subflujo_03_auditoria_historial_movimientos_rechazos.md"
  - "consultar_cotizacion_sisegos/subflujo_04_descarga_expediente_tecnico_kml_zip.md"
rbac:
  authorized_profiles:
    - id: 131
      name: "TERRITORIO_INGENIERIA_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Sisegos B2B)"
    - id: 111
      name: "IMPLANTACION_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Implantación Sisegos)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial (TDP)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
      role: "Operaciones PEX / HFC (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Auditoría (TDP)"
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC - Consulta y Trazabilidad)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "High"
  labels: ["fija", "cotizacion", "consulta", "sisego"]
  child_stories:
    - "HU-FIJ-044"
    - "HU-FIJ-309"
    - "HU-FIJ-310"
    - "HU-FIJ-311"
legacy_trace:
  route: "/getConsultaCotizacionInd"
  controller: "C_consulta_cotizacion_individual"
  method: "index"
  permission_db_id: 185
  permission_parent_id: 230
  permission_name: "Consultar Cotización Sisegos"
  tables_read: ["planobra", "cotizacion_sisego", "cotizacion_analisis", "log_cotizacion_ind"]
  views: ["v_consulta_cotizacion_individual"]
last_updated: "2026-12-17"
---

# Consultar Cotización Sisegos — `CONSULTA SISEGO` (`/getConsultaCotizacionInd`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`  
> **Título Literal en Pantalla:** `CONSULTA SISEGO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso Oficial RBAC:** `ID 185` — **Consultar Cotización Sisegos** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial:** `/getConsultaCotizacionInd`  
> **Flujos Relacionados del Ciclo:** [bandeja_cotizacion_pin_sisego.md](bandeja_cotizacion_pin_sisego.md) (`COTIZACIÓN INDIVIDUAL`) | [cotizacion-bandeja_validacion_cotizacion_sisegos.md](cotizacion-bandeja_validacion_cotizacion_sisegos.md) (`CONFIRMAR COTIZACIÓN`)  
> **Naturaleza TO-BE:** Bandeja **estrictamente de consulta y trazabilidad histórica (Solo Lectura)** *(se elimina el ícono AS-IS de lápiz para actualizar EECC)*  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-044`, `HU-FIJ-309`, `HU-FIJ-310`, `HU-FIJ-311`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales y depuraciones TO-BE)

---

## 1. Actores, Objetivo y Gobernanza RBAC (Acceso Dual)

### 1.1 Actores y Naturaleza del Módulo

La consola **`CONSULTA SISEGO`** (`/getConsultaCotizacionInd`) es una bandeja **de consulta y trazabilidad histórica** diseñada para auditar de extremo a extremo todas las cotizaciones de Sisegos (pendientes, confirmadas, rechazadas o aprobadas), revisar su detalle técnico completo, descargar sus evidencias adjuntas, inspeccionar su log cronológico de estados y consultar la vista de pre-diseño en mapa (`OPTIMAL ROUTE`).

* **Roles con Acceso Dual:**
  1. **Gestor de Integratel (TDP):** Consulta transversal multizonal sobre toda la cartera histórica de cotizaciones de Sisegos desde su recepción inicial desde **Sisego Web / Web Smart** hasta su aprobación final con generación de `ITEMPLAN`.
  2. **Empresa Colaboradora (EECC):** Consulta y trazabilidad histórica acotada a las solicitudes y cotizaciones pertenecientes a su propia contrata (`eeccSession`), permitiendo auditar estados, costos, detalle técnico, documentos adjuntos y log de movimientos.

> [!IMPORTANT]
> **Depuración Mandatoria TO-BE (Eliminación de Edición de EECC):**  
> En el sistema actual (**AS-IS**) existe en la columna `ACCIÓN` un **ícono de lápiz** que permite actualizar la Empresa Colaboradora (EECC) asignada. En el **modelo objetivo (TO-BE)** este ícono **se elimina definitivamente** y queda prohibida cualquier mutación o reasignación de EECC desde esta bandeja, preservando su naturaleza estrictamente de consulta y trazabilidad histórica.

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a `/getConsultaCotizacionInd` exige el **Permiso DB `185` (`Consultar Cotización Sisegos`, Padre `230`)**, asignado a **9 perfiles activos** (8 perfiles TDP + 1 perfil EECC):

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Atribuciones (Solo Lectura TO-BE) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta histórica integral, auditoría de detalle/log, descarga de adjuntos y exportación. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:consulta_sisego:read` | Seguimiento de solicitudes desde recepción Sisego Web hasta generación de `ITEMPLAN`. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Auditoría territorial de estados, costos totales y trazabilidad de confirmación. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Soporte operativo, inspección de `LOG COTIZACIÓN` y verificación de tramas. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Supervisión ejecutiva de cartera histórica y análisis de costos por segmento/EECC. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta técnica de metrados, nodos MDF y evidencias de Planta Externa / HFC. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_sisego:read` | Soporte transversal de flujo y auditoría histórica de movimientos. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría técnica integral y verificación de trazabilidad de estados. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_sisego:read` | Consulta histórica, detalle, log y descarga de adjuntos acotada exclusivamente a su propia contrata. |

### 1.3 Matriz de Gobernanza RACI

| Actividad en el Módulo | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Plataforma Sisego Web / Web Smart |
| :--- | :---: | :---: | :---: | :---: |
| **1. Búsqueda multicriterio (10 filtros) y exportación** | **A / R** | **R** (Solo su EECC) | **R** (Consulta / Exporta) | I |
| **2. Inspección de `DETALLE COTIZACIÓN` (4 secciones)** | **R** | **R** | **R** (Solo lectura) | I |
| **3. Auditoría de `LOG COTIZACIÓN` (7 columnas)** | **R** | **R** | **R** (Bitácora histórica) | I (Origen de eventos `SISEGO WEB`) |
| **4. Descarga de documentos y vista `OPTIMAL ROUTE`** | **R** | **R** | **R** (Descarga / Mapa) | I |

---

## 2. Filtros Superiores y Estructura de la Grilla Principal (`CONSULTA SISEGO`)

### 2.1 Filtros Superiores de Búsqueda (10 Filtros Literales + Botón `"Consultar"`)

| N° | Nombre Literal del Filtro | Tipo de Control UI | Valores / Formato Exacto | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`SISEGO`** | Campo de texto libre | Código identificador del Sisego (ej. `2026-08-377607`) | Búsqueda puntual o parcial por código Sisego. |
| **2** | **`CÓDIGO COTIZACIÓN`** | Campo de texto libre | Código `CL` (ej. `CL-484223`) | Búsqueda directa por identificador de cotización. |
| **3** | **`SUB PROYECTO`** | Menú desplegable (`select`) | Catálogo de subproyectos aplicables | Filtra las cotizaciones por subproyecto. |
| **4** | **`SITUACIÓN`** | Menú desplegable con buscador interno (`select2`) | **4 opciones exactas:** `PDT COTIZACIÓN`, `PDT APROBACIÓN`, `APROBADOS`, `PDT CONFIRMACIÓN` | Acota la consulta al estado vigente de la cotización. |
| **5** | **`EECC`** | Menú desplegable (`select`) | Catálogo de Empresas Colaboradoras de Planta Fija | Filtra por contrata asignada (fijo a su empresa para usuarios EECC). |
| **6** | **`JEFATURA`** | Menú desplegable (`select`) | Catálogo de jefaturas territoriales | Filtra por demarcación territorial. |
| **7** | **`STATUS BANDEJA CONFIRMACIÓN`** | Menú desplegable (`select`) | **2 opciones exactas:** `VALIDADO`, `RECHAZADO` | Permite verificar si el Gestor de Integratel validó o rechazó la cotización en la bandeja de confirmación. |
| **8** | **`ITEMPLAN`** | Campo de texto libre | Código de ItemPlan (ej. `26-9910074112`) | Filtra por obra generada (aplica cuando el Sisego ya fue aprobado). |
| **9** | **`Fecha Inicio`** | Selector de fecha | Formato `dd/mm/aaaa` | Límite inferior del rango temporal de registro. |
| **10** | **`Fecha Fin`** | Selector de fecha | Formato `dd/mm/aaaa` | Límite superior del rango temporal de registro (debe ser $\ge$ `Fecha Inicio`). |
| **-** | **`Consultar`** | Botón de acción principal | Disparador de consulta | Ejecuta la consulta aplicando los filtros seleccionados y carga la grilla principal. |

### 2.2 Controles Utilitarios de la Grilla Principal

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real sobre las columnas visibles de la tabla.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**.
* **Botones Utilitarios de Cabecera:** **Imprimir**, **Pantalla Completa (Full Screen)** y **Exportación/Descarga** en formatos **`Excel (.xlsx)`** y **`CSV (.csv)`**.

### 2.3 Columnas Exactas de la Tabla Principal (25 Columnas — con Corrección TO-BE `"METREO"` → `"METROS"`)

| N° | Cabecera AS-IS | Cabecera Normalizada TO-BE | Tipo / Ejemplo | Descripción Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | **`ACCIÓN`** | Grupo de botones de solo lectura | Agrupa los botones operativos por fila (Descarga, Simulador `OPTIMAL ROUTE`, `DETALLE COTIZACIÓN`, `LOG COTIZACIÓN`). **En TO-BE se elimina el ícono de lápiz de edición de EECC.** |
| **2** | **`CÓDIGO`** | **`CÓDIGO`** | Alfanumérico (`CL-484223`) | Código `CL` de la solicitud de cotización. |
| **3** | **`ITEMPLAN`** | **`ITEMPLAN`** | Alfanumérico (`26-9910074112`) o vacío | Código de la obra generada tras aprobación de Web Smart. Vacío cuando aún no está aprobado. |
| **4** | **`SISEGO`** | **`SISEGO`** | Alfanumérico (`2026-08-377607`) | Código identificador del Sisego. |
| **5** | **`CLIENTE`** | **`CLIENTE`** | Texto | Nombre o razón social del cliente corporativo. |
| **6** | **`DESCRIPCIÓN`** | **`DESCRIPCIÓN`** | Texto largo | Detalle técnico de la solicitud enviado desde Web Smart. |
| **7** | **`FECHA REGISTRO`** | **`FECHA REGISTRO`** | Fecha y hora | Fecha y hora de registro inicial de la solicitud. |
| **8** | **`LON`** | **`LON`** | Decimal | Coordenada geográfica de longitud. |
| **9** | **`LAT`** | **`LAT`** | Decimal | Coordenada geográfica de latitud. |
| **10** | **`DEPARTAMENTO`** | **`DEPARTAMENTO`** | Texto | Departamento geográfico de ubicación. |
| **11** | **`SEGMENTO`** | **`SEGMENTO`** | Texto (`Empresas`) | Segmento comercial del requerimiento. |
| **12** | **`ESTADO`** | **`ESTADO`** | Estado | Estado actual de la cotización (`PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN`, `APROBADO`). |
| **13** | **`TIPO REQ.`** | **`TIPO REQ.`** | Texto | Tipo de requerimiento comercial/técnico. |
| **14** | **`EECC`** | **`EECC`** | Texto | Razón social de la Empresa Colaboradora asignada. |
| **15** | **`METREO TENDIDO AÉREO`** | **`METROS TENDIDO AÉREO`** *(Corrección TO-BE)* | Numérico | Metros de tendido aéreo cotizados (corrige errata `"METREO"` → `"METROS"`). |
| **16** | **`METREO TENDIDO SUBTERRANEO`** | **`METROS TENDIDO SUBTERRÁNEO`** *(Corrección TO-BE)* | Numérico | Metros de tendido subterráneo cotizados (corrige errata `"METREO"` → `"METROS"`). |
| **17** | **`COSTO MATERIALES`** | **`COSTO MATERIALES`** | Moneda | Importe de materiales cotizado. |
| **18** | **`COSTO MO`** | **`COSTO MO`** | Moneda | Importe de mano de obra cotizado. |
| **19** | **`COSTO DISEÑO`** | **`COSTO DISEÑO`** | Moneda | Importe de diseño cotizado. |
| **20** | **`COSTO EXPEDIENTE EIA / CIRA`** | **`COSTO EXPEDIENTE EIA / CIRA`** | Moneda | Importe de expediente ambiental/arqueológico. |
| **21** | **`COSTO ADICIONAL RURAL`** | **`COSTO ADICIONAL RURAL`** | Moneda | Importe adicional por zona rural. |
| **22** | **`COSTO TOTAL`** | **`COSTO TOTAL`** | Moneda | Sumatoria total consolidada de la cotización. |
| **23** | **`PAQUETIZADO`** | **`PAQUETIZADO`** | Indicador (`SI` / `NO`) | Señaliza si el Sisego es paquetizado o no. |
| **24** | **`USUARIO ENVÍO COTIZACIÓN`** | **`USUARIO ENVÍO COTIZACIÓN`** | Texto | Usuario responsable del envío de la cotización. |
| **25** | **`FECHA ENVÍO COTIZACIÓN`** | **`FECHA ENVÍO COTIZACIÓN`** | Fecha y hora | Fecha y hora en que se envió la cotización. |

---

## 3. Acciones Operativas, Modales y Depuración TO-BE (Columna `ACCIÓN`)

### 3.1 Acción A — Descarga de Documentos (Ícono de Descarga)
* Descarga los archivos adjuntos cargados durante la cotización individual (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), entregados en un archivo comprimido `.zip`.

### 3.2 Acción B — Simulador de Cotización (`OPTIMAL ROUTE` — Ícono de Mapa)
* Abre la vista cartográfica en Google Maps titulada **`DATOS DEL PRE-DISEÑO`** (`OPTIMAL ROUTE`), desplegando los siguientes atributos y capas geográficas:
  * **Campos de Pre-Diseño:** `ITEMPLAN`, `PROYECTO`, `CÓDIGO CL`, `CLASIFICACIÓN`, `TIPO CLIENTE`, `SUBPROYECTO`, `COORDENADA X`, `COORDENADA Y`, `CÓDIGO FACILIDAD`, `TIPO MDF`, `HILOS DISPONIBLES`, `UBICACIÓN DE CTO`.
  * **Selector de Capas Geográficas:** `SITIOS ARQUEOLÓGICOS`, `VÍAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `ÁREAS NATURALES`.
  * *Nota Operativa:* Corresponde a una vista de pre-diseño que actualmente ya no se utiliza con frecuencia en la operación diaria (referencial para evaluación de prioridad/vigencia en la migración TO-BE).

### 3.3 Acción C — Modal `"DETALLE COTIZACIÓN"` (Ícono de Tablero / Documento — Solo Lectura)
Despliega la ventana modal informativa de solo lectura organizada en **4 secciones exactas (33 campos)**:

1. **`CENTRAL OTRO OPERADOR` (2 Campos):**
   * `NODO OTRO OPERADOR?`, `NODO OTRO OPERADOR`.
2. **`DATOS SISEGO` (10 Campos):**
   * `OPERADOR`, `TIPO SISEGO`, `TIPO ENLACE`, `ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DURACION`, `NOMBRE ESTUDIO`, `TIPO CLIENTE`, `CLASIFICACION`, `NOMBRE EBC`.
3. **`DATOS FORMULARIO COTIZACIÓN` (17 Campos):**
   * `NODO PRINCIPAL`, `NODO ASOCIADO`, `FACILIDADES DE RED`, `CANT. CTO`, `NOMBRE ESTACION`, `TIPO ESTACION`, `METROS TENDIDO AÉREO`, `METRO TENDIDO SUBTERRANEO`, `METRO CANALIZACION`, `CANT. CAMARAS NUEVAS`, `CANT. POSTES NUEVOS`, `CANT. POSTES APOYO`, `CANT. APERTURA CAMARA`, `REQ. SEIA`, `REQUIERE APROB. MML, MTC`, `REQUIERE APROB. INC`, `COMENTARIO`.
4. **`Datos Extra` (4 Campos Adicionales):**
   * `Distancia Marcada`
   * `Usa vías metropolitanas`
   * `Enviado a la bandeja de la contrata`
   * `Detalles Tipo red de diseño`
* **Control de Cierre:** Botón inferior **`"Cerrar"`**.

### 3.4 Acción D — Modal `"LOG COTIZACIÓN"` (Ícono de Historial / Log — 7 Columnas Exactas)
Despliega la trazabilidad cronológica completa de todos los hitos del expediente (solicitud recibida desde `SISEGO WEB`, confirmación/envío por el Gestor de Integratel, envío de trama a Sisego Web y recepción de respuesta con generación de `ITEMPLAN`):

| N° | Columna Exacta del Modal | Descripción / Ejemplos Reales |
| :---: | :--- | :--- |
| **1** | **`CÓDIGO`** | Código `CL` de la solicitud (ej. `CL-484223`). |
| **2** | **`ESTADO`** | Hito o estado registrado (ej. `SISEGO SOLICITA COTIZACION`, `SE ENVIO COTIZACION`). |
| **3** | **`USUARIO`** | Actor que ejecutó el movimiento (ej. `SISEGO WEB`, nombre del Gestor TDP que confirma). |
| **4** | **`FECHA`** | Marca temporal exacta del evento registrado. |
| **5** | **`USUARIO EECC`** | Usuario de la Empresa Colaboradora asociado al movimiento. |
| **6** | **`FECHA ANTERIOR`** | Marca temporal del hito inmediatamente anterior para auditoría de tiempos. |
| **7** | **`COMENTARIO`** | Observaciones, notas de envío o sustento de rechazo registrado. |

* **Control de Cierre:** Botón inferior **`"Cerrar"`**.

### 3.5 Acción E — Depuración AS-IS vs. TO-BE: Eliminación de "Actualizar EECC" (Ícono de Lápiz)

| Aspecto | Comportamiento Actual (AS-IS) | Regla Objetivo (TO-BE) |
| :--- | :--- | :--- |
| **Control UI en `ACCIÓN`** | Existe un ícono de lápiz para editar y reasignar la Empresa Colaboradora (EECC). | **Eliminado definitivamente.** No se renderiza el ícono ni se expone endpoint de actualización de EECC en este módulo. |
| **Justificación Funcional** | Funcionalidad en desuso que rompe la segregación de una bandeja histórica de consulta. | Garantiza que `CONSULTA SISEGO` sea un módulo 100% de solo lectura y trazabilidad histórica auditable. |

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo Operativo de Consulta y Auditoría Histórica

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Dual (Gestor TDP y EECC) en CONSULTA SISEGO"]
        Start(["🟢 Inicio: Usuario accede a /getConsultaCotizacionInd"]) --> Auth{"¿Sesión activa y Permiso DB 185?"}
        Auth -- "No" --> Deny["🔴 Bloqueo de Acceso: MSG-FIJ-852"]
        Auth -- "Sí" --> Scope{"¿Usuario pertenece a EECC?"}
        Scope -- "Sí" --> LockEECC["Aislar consulta exclusivamente a EECC en sesión"]
        Scope -- "No (Gestor TDP)" --> AllScope["Habilitar consulta multizonal / todas las EECC"]
        LockEECC --> Filters["Aplicar hasta 10 filtros: SISEGO, CÓDIGO COTIZACIÓN, SUB PROYECTO, SITUACIÓN (4), EECC, JEFATURA, STATUS BANDEJA CONFIRMACIÓN (VALIDADO/RECHAZADO), ITEMPLAN, Fecha Inicio/Fin"]
        AllScope --> Filters
        Filters --> ValDates{"¿Fecha Inicio <= Fecha Fin (si aplica)?"}
        ValDates -- "No" --> ErrDate["Mostrar alerta de rango de fechas inválido: MSG-FIJ-854"]
        ErrDate --> Filters
        ValDates -- "Sí" --> Consultar["Accionar botón Consultar"]
    end

    subgraph S2 ["2. Grilla de 25 Columnas y Acciones Solo Lectura (TO-BE sin Lápiz EECC)"]
        Consultar --> HasData{"¿Existen registros coincidentes?"}
        HasData -- "No" --> Empty["Mostrar aviso vacío: MSG-FIJ-853"]
        HasData -- "Sí" --> Grid["Desplegar Grilla de 25 Columnas (METROS corregido | 15 Registros | Buscar registros | Imprimir/Full Screen/Excel/CSV)"]
        Grid --> Act{"¿Acción seleccionada en columna ACCIÓN?"}
        Act -- "Descargar Documentos" --> Zip["Descargar adjuntos en .zip (PERFIL, SISEGO COTIZADO, KMZ)"]
        Act -- "Simulador OPTIMAL ROUTE" --> Map["Abrir vista mapa Google DATOS DEL PRE-DISEÑO (capas geográficas)"]
        Act -- "DETALLE COTIZACIÓN" --> Det["Abrir modal solo lectura (4 secciones: CENTRAL OTRO OPERADOR, DATOS SISEGO, DATOS FORMULARIO COTIZACIÓN, Datos Extra) -> Cerrar"]
        Act -- "LOG COTIZACIÓN" --> Log["Abrir modal trazabilidad cronológica (7 columnas: CÓDIGO, ESTADO, USUARIO, FECHA, USUARIO EECC, FECHA ANTERIOR, COMENTARIO) -> Cerrar"]
        Zip --> Grid
        Map --> Grid
        Det --> Grid
        Log --> Grid
    end
```

### 4.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor TDP / Empresa Colaboradora (EECC)
    participant UI as Consola CONSULTA SISEGO (/getConsultaCotizacionInd)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PlanObra / Cotización / Logs)
    participant Storage as Repositorio Documental (S3)

    Note over User,DB: 1. Consulta Multicriterio (10 Filtros)
    User->>UI: Ingresa criterios (SISEGO, CÓDIGO COTIZACIÓN, SITUACIÓN, STATUS BANDEJA CONFIRMACIÓN, ITEMPLAN, Fechas) y pulsa Consultar
    UI->>Core: GET /api/v1/fija/cotizaciones-sisego/consulta (Permiso DB 185 + ABAC EECC)
    Core->>DB: SELECT histórico de cotizaciones (25 columnas, LEFT JOIN planobra)
    DB-->>Core: Dataset paginado (15 registros por defecto)
    Core-->>UI: Renderiza grilla de 25 columnas (TO-BE sin botón de editar EECC)

    opt 2A. Modal DETALLE COTIZACIÓN (4 Secciones)
        User->>UI: Clic en ícono de tablero/documento
        UI->>Core: GET detalle completo (33 campos en 4 secciones incluyendo Datos Extra)
        Core->>DB: Consulta detalle y atributos adicionales de diseño
        Core-->>UI: Muestra modal DETALLE COTIZACIÓN -> botón Cerrar
    end

    opt 2B. Modal LOG COTIZACIÓN (7 Columnas)
        User->>UI: Clic en ícono de historial/log
        UI->>Core: GET log cronológico de estados
        Core->>DB: SELECT log_cotizacion_ind ORDER BY fecha ASC
        Core-->>UI: Muestra modal LOG COTIZACIÓN (SISEGO WEB -> Gestor -> Aprobación/ItemPlan)
    end

    opt 2C. Descarga de Documentos (.zip) o Simulador OPTIMAL ROUTE
        User->>UI: Clic en Descargar Documentos
        UI->>Core: GET paquete ZIP
        Core->>Storage: Recupera PERFIL, SISEGO COTIZADO y KMZ
        Core-->>UI: Entrega archivo .zip
    end
```

---

## 5. Reglas de Negocio Vinculadas y Matriz de Mensajes (SSOT)

### 5.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control RBAC e Inmutabilidad Histórica):** El acceso exige Permiso DB `185` (Padre `230`). Toda información consultada (grilla de 25 columnas, 4 secciones de `DETALLE COTIZACIÓN` y 7 columnas de `LOG COTIZACIÓN`) es estrictamente de solo lectura.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Depuración TO-BE — Prohibición de Mutación de EECC):** Se elimina el ícono AS-IS de lápiz para actualizar EECC; el módulo opera estrictamente como consola de consulta y auditoría sin mutaciones de estado ni de titularidad.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Consistencia de Estados e `ITEMPLAN`):** La columna `ITEMPLAN` permanece vacía mientras la cotización no haya sido aprobada por Web Smart (`PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN`), poblándose al alcanzar el estado `APROBADO`.
* **[RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md) (Trazabilidad Completa de Eventos `SISEGO WEB`):** El modal `LOG COTIZACIÓN` expone el historial completo de eventos desde `SISEGO SOLICITA COTIZACION` (`SISEGO WEB`), envío y confirmación del gestor hasta la generación de `ITEMPLAN`.
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Integridad de Evidencias Adjuntas):** La descarga documental entrega íntegros los archivos asociados (`PERFIL`, `SISEGO COTIZADO`, `KMZ`) en formato `.zip`.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Aislamiento por Empresa Colaboradora):** En sesiones de EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127]), la consulta, descarga y apertura de modales quedan restringidas exclusivamente a los registros de su propia contrata.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Desglose Económico Transparente y Homologación de Etiquetas):** La grilla exhibe individualmente `COSTO MATERIALES`, `COSTO MO`, `COSTO DISEÑO`, `COSTO EXPEDIENTE EIA / CIRA`, `COSTO ADICIONAL RURAL` y `COSTO TOTAL`, corrigiendo en TO-BE las etiquetas `"METREO"` a `"METROS"`.

### 5.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad de sesión activa | `MSG-FIJ-851` | Sesión expirada | Redirige al login bloqueando consultas o descargas. | `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."` |
| Perfil sin Permiso DB `185` o intento cruzado EECC | `MSG-FIJ-852` | Acceso no autorizado | Bloquea vista o consulta con HTTP `403`. | `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."` |
| Consulta sin resultados coincidentes | `MSG-FIJ-853` | `DATA_NOT_FOUND` | Limpia la grilla desplegando estado vacío informativo. | `"No se encontraron cotizaciones de Sisegos que coincidan con los filtros seleccionados."` |
| Rango de fechas inconsistente (`Fecha Inicio` > `Fecha Fin`) | `MSG-FIJ-854` | `VAL_DATE_RANGE` | Bloquea la consulta y alerta sobre el rango de fechas. | `"La Fecha Inicio no puede ser mayor a la Fecha Fin."` |
| Documentos adjuntos no disponibles para descarga `.zip` | `MSG-FIJ-855` | `FILE_NOT_FOUND` | Mantiene la grilla activa informando ausencia de adjuntos. | `"No se encontraron archivos adjuntos disponibles para descargar en esta cotización."` |
| Error técnico en exportación o consulta de detalle/log | `MSG-FIJ-856` | `QUERY_EXPORT_ERROR` | Notifica la incidencia preservando los filtros activos. | `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."` |

---

## 6. Desglose Operacional y Desacoplamiento (Base para Historias de Usuario INVEST)

### 6.1 Catálogo de Capacidades Operativas Nucleares

#### Capacidad 1: Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas y Exportación en `CONSULTA SISEGO` [`HU-FIJ-044`]
* **Propósito Operativo:** Permitir a Gestores TDP y EECC (con aislamiento por contrata) consultar el historial integral de cotizaciones mediante los 10 filtros literales (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN` [`PDT COTIZACIÓN`, `PDT APROBACIÓN`, `APROBADOS`, `PDT CONFIRMACIÓN`], `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN` [`VALIDADO`, `RECHAZADO`], `ITEMPLAN`, `Fecha Inicio` y `Fecha Fin` `dd/mm/aaaa`) y el botón `Consultar`, desplegando la grilla de 25 columnas con corrección TO-BE `"METROS TENDIDO AÉREO"` / `"METROS TENDIDO SUBTERRÁNEO"`, eliminación definitiva del ícono de lápiz de edición de EECC, buscador `"Buscar registros..."`, paginador (`15`, `30`, `45`, `Todo`), Imprimir, Pantalla Completa y exportación `Excel`/`CSV`.

#### Capacidad 2: Inspección de Ficha Técnica Ampliada en Modal `"DETALLE COTIZACIÓN"` (4 Secciones / 33 Campos) [`HU-FIJ-309`]
* **Propósito Operativo:** Permitir abrir desde `ACCIÓN` el modal de solo lectura `"DETALLE COTIZACIÓN"` con las 4 secciones (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO`, `DATOS FORMULARIO COTIZACIÓN` y `Datos Extra`: `Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`) y botón `"Cerrar"`.

#### Capacidad 3: Auditoría Cronológica de Movimientos en Modal `"LOG COTIZACIÓN"` (7 Columnas) [`HU-FIJ-310`]
* **Propósito Operativo:** Permitir auditar en modal de solo lectura la línea de tiempo completa de estados y actores (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EECC`, `FECHA ANTERIOR`, `COMENTARIO`) desde la solicitud de `SISEGO WEB` hasta la confirmación del gestor y generación de `ITEMPLAN`, con botón `"Cerrar"`.

#### Capacidad 4: Descarga de Documentos Adjuntos (`.zip`) y Vista de Pre-Diseño en Mapa (`OPTIMAL ROUTE`) [`HU-FIJ-311`]
* **Propósito Operativo:** Permitir descargar en `.zip` los documentos de la cotización (`PERFIL`, `SISEGO COTIZADO`, `KMZ`) y acceder referencialmente al simulador de pre-diseño `OPTIMAL ROUTE` (`DATOS DEL PRE-DISEÑO` en Google Maps con sus 12 campos y 4 capas geográficas).

### 6.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Consulta Histórica y Trazabilidad en CONSULTA SISEGO (/getConsultaCotizacionInd)

  Escenario: Consulta multicriterio con 10 filtros, grilla de 25 columnas corregida y sin lápiz de edición EECC
    Dado que un Gestor TDP o usuario EECC con Permiso DB 185 accede a "CONSULTA SISEGO"
    Cuando selecciona "APROBADOS" en "SITUACIÓN", "VALIDADO" en "STATUS BANDEJA CONFIRMACIÓN" e ingresa rango "Fecha Inicio" y "Fecha Fin" y pulsa "Consultar"
    Entonces el sistema despliega la grilla de 25 columnas paginada en "15 Registros" por defecto
    Y presenta las cabeceras corregidas "METROS TENDIDO AÉREO" y "METROS TENDIDO SUBTERRÁNEO"
    Y no renderiza el ícono de lápiz para actualizar EECC en la columna "ACCIÓN".

  Escenario: Visualización de DETALLE COTIZACIÓN con sección Datos Extra y LOG COTIZACIÓN de 7 columnas
    Dado que el usuario visualiza el registro "CL-484223" en la grilla
    Cuando pulsa el ícono de "DETALLE COTIZACIÓN"
    Entonces se abre el modal de solo lectura con las 4 secciones ("CENTRAL OTRO OPERADOR", "DATOS SISEGO", "DATOS FORMULARIO COTIZACIÓN" y "Datos Extra") y botón "Cerrar"
    Cuando pulsa el ícono de "LOG COTIZACIÓN"
    Entonces se abre el modal con las 7 columnas ("CÓDIGO", "ESTADO", "USUARIO", "FECHA", "USUARIO EECC", "FECHA ANTERIOR", "COMENTARIO") mostrando la trazabilidad desde "SISEGO WEB".

  Escenario: Descarga de adjuntos y apertura del simulador de pre-diseño OPTIMAL ROUTE
    Dado que el usuario selecciona un registro cotizado en la grilla
    Cuando pulsa el ícono de descarga
    Entonces el sistema descarga el paquete ".zip" con los adjuntos de la cotización
    Cuando pulsa el ícono de mapa ("Simulador de Cotización")
    Entonces se despliega la vista "DATOS DEL PRE-DISEÑO" con sus campos técnicos y las 4 capas geográficas.
```

### 6.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-044`** | Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-044-input.md](../../../../../04_borradores/HU-FIJ-044/HU-FIJ-044-input.md) |
| **`HU-FIJ-309`** | Inspección de Ficha Técnica Ampliada en Modal `DETALLE COTIZACIÓN` (4 Secciones / 33 Campos con `Datos Extra`) | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-309-input.md](../../../../../04_borradores/HU-FIJ-309/HU-FIJ-309-input.md) |
| **`HU-FIJ-310`** | Auditoría Cronológica de Movimientos en Modal `LOG COTIZACIÓN` (7 Columnas) | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-310-input.md](../../../../../04_borradores/HU-FIJ-310/HU-FIJ-310-input.md) |
| **`HU-FIJ-311`** | Descarga de Documentos Adjuntos `.zip` y Vista de Pre-Diseño en Mapa `OPTIMAL ROUTE` | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-311-input.md](../../../../../04_borradores/HU-FIJ-311/HU-FIJ-311-input.md) |

---

## 7. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`. |
| `2.0.0` | 2026-12-17 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral basada en pruebas reales y depuraciones TO-BE: acceso dual TDP (8 perfiles) + EECC (`127`) alineado al SSOT del Permiso DB `185`, 10 filtros literales (`STATUS BANDEJA CONFIRMACIÓN` `VALIDADO`/`RECHAZADO` y rango `Fecha Inicio`/`Fecha Fin`), grilla de 25 columnas con corrección `"METREO"` → `"METROS"`, descarga `.zip`, simulador `OPTIMAL ROUTE`, modal `DETALLE COTIZACIÓN` con 4ª sección `"Datos Extra"`, modal `LOG COTIZACIÓN` de 7 columnas y eliminación definitiva del ícono de lápiz de actualización de EECC en TO-BE. |
