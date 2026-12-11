---
flow_id: "FL-FIJ-RT-EXTRACTOR_CONSOLA_GENERAL_REPORTES"
name: "Extractor Consola General Reportes"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-067"
  antecessor_stories:
    - "HU-USR-001"
    - "HU-FIJ-001"
  successor_stories: []
legacy_trace:
  route: "/extractorconsolageneralreportes"
  permission_db_id: 100
  controller: "controllers/cf_liquidacion/C_extractor.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Extractor Consola General Reportes (`/extractorconsolageneralreportes`)

> **Identificador del Flujo:** `FL-FIJ-RT-EXTRACTOR_CONSOLA_GENERAL_REPORTES`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_liquidacion/C_extractor.php`  
> **Permiso ID:** `100` | **Ruta:** `/extractorconsolageneralreportes`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-067`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer una consola unificada de extracción, filtrado multicriterio y exportación de reportes operativos (en modalidades Online y Offline) para la gestión del despliegue de obras en Red Fija, permitiendo a los gestores operativos auditar el estado del Itemplan, órdenes de compra, liquidación y certificaciones.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola y Validación de Permiso** | **A / R** | C | I | **S** |
| **2. Aplicación de Filtros y Selección de Modalidad** | **A / R** | C | I | **S** |
| **3. Extracción de Datos y Generación de Archivo (CSV / Excel)** | I | C | **A** | **R** |
| **4. Descarga y Notificación de Estado** | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Acceso
1. El usuario debe poseer una sesión activa y autenticada en la plataforma bajo `RN-GLO-002`.
2. El perfil del usuario debe contar con el permiso asignado en la matriz RBAC para el módulo de Extractor de Reportes (Permiso ID: 100).
3. Conexión operativa con el repositorio de datos de PlanObra y almacenamiento de archivos de reportes.

### 2.2 Catálogos de Reportes y Modalidades
| N° | Tipo de Reporte | Modalidad | Formato de Salida | Alcance Operativo |
|:---:|:---|:---:|:---:|:---|
| 01 | Reporte General de Obras (PlanObra) | Offline | CSV / ZIP | Snapshot consolidado de obras activas e historial |
| 02 | Detalle de Materiales y Mano de Obra | Offline | CSV | Auditoría de partidas de PO Materiales y PO MO |
| 03 | Reporte de Certificaciones y Liquidación | Online | XLSX / Excel | Métricas de avance de liquidación administrativa y certificación |
| 04 | Seguimiento de Solicitudes OC y Quiebres | Online | XLSX / Excel | Trazabilidad de solicitudes de orden de compra y aprobaciones |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Online (Descarga en Tiempo Real)
1. **Paso 1 (Contextualización y Filtros):** El usuario ingresa a la consola y define los filtros requeridos (Zonal, Jefatura, Empresa Colaboradora, Rango de Fechas o Estado de Obra).
2. **Paso 2 (Disparo de Extracción):** Selecciona el sub-reporte deseado y acciona el botón de generación en línea.
3. **Paso 3 (Compilación y Entrega):** El servicio backend procesa los registros coincidentes y retorna el dataset binario estructurado para descarga directa en el navegador.

### 3.2 Operativa en Modalidad Offline (Datasets Pre-generados)
1. **Paso 1 (Selección de Dataset):** El usuario consulta el catálogo de archivos consolidados periódicos (archivos CSV generados por el cron batch nocturno).
2. **Paso 2 (Descarga Directa):** Selecciona el enlace de descarga directa del paquete comprimido sin sobrecargar la base de datos transaccional en horas pico.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Fase_Inicio["1. Acceso y Validación"]
        A["🟢 Inicio: Acceso a Consola Extractor de Reportes"] --> B["Validar Sesión y Permisos del Usuario"]
        B --> C["Cargar Catálogo General de Reportes"]
    end

    subgraph Fase_Modalidad["2. Selección de Modalidad"]
        C --> D{"¿Qué modalidad de extracción solicita el usuario?"}
    end

    subgraph Fase_Online["3. Extracción en Tiempo Real (Online)"]
        D -- "Modalidad Online" --> E["Aplicar Filtros Multicriterio (Zonal, EECC, Fechas, Estado)"]
        E --> F["Ejecutar Consulta y Extracción Transaccional"]
        F --> G["Compilar Archivo Excel / CSV"]
    end

    subgraph Fase_Offline["4. Descarga de Datasets (Offline)"]
        D -- "Modalidad Offline" --> H["Consultar Datasets Pre-generados por Batch"]
        H --> I["Obtener Archivo CSV / Paquete Comprimido"]
    end

    subgraph Fase_Cierre["5. Entrega de Información"]
        G --> J["Descargar Fichero en Navegador del Usuario"]
        I --> J
        J --> K["🔴 Fin del Proceso: Reporte Descargado Exitosamente"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / Auditor
    participant UI as Consola Extractor (Frontend Angular)
    participant API as Orquestador Backend (Spring Boot)
    participant DB as Repositorio PlanObra (Aurora PostgreSQL)
    participant FS as Almacenamiento Archivos (Object Storage)

    U->>UI: 1. Ingresa a la consola y define criterios de consulta
    UI->>API: 2. Solicita extracción de reporte con parámetros
    alt Modalidad Online
        API->>DB: 3. Ejecuta consulta de extracción filtrada
        DB-->>API: 4. Retorna registros de obras y métricas
        API->>UI: 5. Transmite archivo generado (XLSX / CSV)
    else Modalidad Offline
        API->>FS: 6. Localiza archivo consolidado pre-generado
        FS-->>API: 7. Retorna paquete comprimido
        API->>UI: 8. Transmite enlace o stream de descarga
    end
    UI-->>U: 9. Notifica descarga completada en pantalla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `cbo_zonal` | Dropdown de Selección | Catálogo Zonal (`catalogo_zonal`) | Opcional; permite filtrar por territorio regional. |
| `cbo_eecc` | Dropdown de Selección | Catálogo Empresas Colaboradoras | Opcional; filtra obras asignadas a un contratista específico. |
| `txt_fecha_desde` | Selector de Fecha | Formato de fecha estándar (`YYYY-MM-DD`) | Opcional; fecha inicial de corte del reporte. |
| `txt_fecha_hasta` | Selector de Fecha | Formato de fecha estándar (`YYYY-MM-DD`) | Opcional; fecha final de corte del reporte. |
| `btn_descarga_online` | Botón de Acción | Disparador de servicio transaccional | Obligatorio; inicia la compilación y descarga del reporte. |
| `tbl_archivos_offline` | Grilla de Datos | Directorio de datasets consolidados | Muestra fecha de generación, tamaño y botón de descarga directa. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Usuario sin permisos para módulo extractor | `MSG-FIJ-101` | `ERR_UNAUTHORIZED_MODULE` | Seguridad y Accesos | Bloqueo preventivo y redirección | "No cuenta con los permisos necesarios para acceder a la consola de extracción de reportes." |
| No se encontraron registros con los filtros definidos | `MSG-FIJ-102` | `ERR_EMPTY_DATASET` | Operaciones Fija | Notificación informativa en consola | "No se encontraron registros que coincidan con los criterios de búsqueda especificados." |
| Archivo consolidado offline no disponible | `MSG-FIJ-103` | `ERR_OFFLINE_FILE_NOT_FOUND` | Soporte Técnico / TI | Notificación de alerta en modal | "El archivo consolidado seleccionado no se encuentra disponible temporalmente. Intente nuevamente más tarde." |
| Tiempo de espera agotado en reporte masivo | `MSG-FIJ-104` | `ERR_REPORT_TIMEOUT` | Infraestructura / Arquitectura | Sugerencia de acotar rango de búsqueda | "La extracción supera el límite de tiempo permitido. Por favor acote el rango de fechas o los filtros seleccionados." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md) (Secuencia Obligatoria de Estados del Itemplan):** Las métricas reportadas reflejan la máquina de estados vigente de la obra.
* **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md) (Prerrequisito de Autenticación y Rol Activo):** Validación de identidad de usuario y scopes JWT antes de procesar cualquier extracción de información.
* **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Ítem Plan y Estado Operativo):** Consistencia de identificadores y categorización de proyectos en Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción, Filtrado Multicriterio y Exportación de Métricas
* **Propósito Operativo:** Permitir la extracción en tiempo real de métricas operativas y el acceso a datasets consolidados de obras de Red Fija para auditoría y toma de decisiones.
* **Criterios de Entrada:** Parámetros de filtrado opcionales (Zonal, Contratista, Rango de Fechas) o selección de dataset offline.
* **Lógica de Decisión y Reglas de Negocio:**
  - Si el usuario solicita descarga online, el orquestador valida la cantidad de registros esperada; si supera el límite de procesamiento síncrono, orienta al uso de filtros más acotados o descarga offline.
  - Los datos exportados respetan las restricciones de visualización del perfil del operador autenticado (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Archivo estructurado (CSV o Excel) descargado exitosamente en el equipo del usuario sin alterar el estado transaccional de las obras.
* 📌 *Traza Legacy de Verificación:* Controlador `controllers/cf_liquidacion/C_extractor.php` (`/extractorconsolageneralreportes`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los reportes generados en esta consola constituyen el insumo fundamental para las reuniones de control de obras, validación de presupuestos con empresas colaboradoras y auditorías de certificación de proyectos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el Gestor de Obra cuenta con sesión activa y permiso de extractor, *cuando* selecciona los filtros de búsqueda y presiona descargar reporte, *entonces* el sistema genera y descarga el archivo con los datos consolidados correspondientes.
* **Escenario de Excepción / Bloqueo:** *Dado que* un usuario sin permisos asignados intenta acceder a `/extractorconsolageneralreportes`, *cuando* invoca la ruta, *entonces* el sistema deniega el acceso y despliega el mensaje formal `MSG-FIJ-101`.
