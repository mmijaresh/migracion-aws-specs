---
flow_id: "FL-FIJ-RT-REPSISEGOSV"
name: "Consola Estadística y Reporte de Sisegos Ejecutados por Región"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Reportes de Sisegos"
  priority: "Major"
  labels: ["fija", "reportes", "sisego", "ejecutados"]
  child_stories:
    - "HU-FIJ-REP-SIS-01"
    - "HU-FIJ-REP-SIS-02"
legacy_trace:
  route: "/repSisegosV"
  permission_db_id: 239
  controller: "cf_reportes_v/C_reporte_sisego_ejecutados.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repSisegosV.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-REP-001"
---

# Consola Estadística y Reporte de Sisegos Ejecutados por Región (`/repSisegosV`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPSISEGOSV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_reportes_v/C_reporte_sisego_ejecutados.php`  
> **Permiso ID:** `239` (`Reportes`, Pestaña Sisegos) | **Ruta:** `/repSisegosV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-REP-SIS-01`, `HU-FIJ-REP-SIS-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-REP-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer a la Dirección de Operaciones y Gestores Territoriales de Red Fija una consola analítica y estadística para el seguimiento cuantitativo y volumétrico de solicitudes de cotización e infraestructura Sisego. El módulo consolida las obras por regiones territoriales (Lima, Norte, Sur, Centro, Oriente) y estados operativos (Aprobados, En Ejecución, Paralizados, Terminados, Truncos, Cancelados), permitiendo realizar análisis comparativos y descargar informes en hoja de cálculo.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Territorial (TDP) | Supervisor de Ingeniería | Coordinador de Operaciones | HubLean Core (Sistema Orquestador) |
|---|---|---|---|---|
| Consulta estadística multidimensional por región | **R** (Responsable) | **C** (Consultado) | **I** (Informado) | **A** (Ejecutor) |
| Filtrado por subproyecto y período temporal | **R** (Responsable) | **C** (Consultado) | **I** (Informado) | **A** (Servidor de Datos) |
| Inspección detallada de obras terminadas | **A** (Auditor) | **I** (Informado) | **C** (Consultado) | **R** (Generador) |
| Exportación de indicadores a hoja de cálculo | **R** (Ejecutor) | **I** (Destinatario) | **I** (Informado) | **A** (Servidor de Archivos) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** Disponer de una sesión activa en el sistema corporativo.
2. **Asignación de Permiso:** Contar con el Permiso ID `239` habilitado en el árbol de seguridad del perfil operativo.
3. **Existencia de Obras Sisego:** Obras registradas con vinculación a solicitudes de cotización Sisego y zonales territoriales.

### 2.2 Catálogos de Dominio Utilizados
- **Regiones Territoriales:** Agrupaciones zonales (Lima, Norte, Sur, Centro, Oriente).
- **Estados Operativos del Plan:** Terminado [ID: 4], Pre Liquidado [ID: 9], En Obra [ID: 3], Trunco [ID: 10], Cancelado [ID: 6].
- **Subproyectos de Red Fija:** Líneas de despliegue corporativas y mayoristas (B2B [ID: 13], Red Privada Virtual, etc.).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Consolidación Regional
1. **Acceso al Tablero:** El operador accede desde la pestaña Sisegos del panel principal.
2. **Aplicación de Filtros:** Se configuran parámetros por año, mes, región geográfica y subproyecto.
3. **Consolidación de Métricas:** El sistema agrupa el conteo de obras según su estado operativo y región territorial.
4. **Despliegue Gráfico y Tabular:** Se renderizan gráficos estadísticos y tablas comparativas de cumplimiento.

### 3.2 Modal de Detalle de Terminados
1. **Activación de Modal:** El usuario acciona el enlace de detalle sobre el indicador de obras terminadas.
2. **Extracción Granular:** Se consultan los expedientes culminados con sus fechas de liquidación y costos finales.
3. **Descarga en Hoja de Cálculo:** Se habilita la opción de descargar el listado de obras terminadas para control de calidad.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Territorial TDP
    participant UI as Consola Web (v_reporte_sisego_ejecutados)
    participant Ctrl as Controlador (C_reporte_sisego_ejecutados)
    participant Model as Modelo (m_reporte_sisego_ejecutados)
    participant Repositorio as Almacen de Datos Transaccional

    Operador->>UI: Accede a ruta /repSisegosV
    UI->>Ctrl: Iniciar vista y validar permisos RBAC
    Ctrl->>Model: Consultar volumen de obras Sisego por region
    Model->>Repositorio: Consultar conteos agrupados por zonal y estado
    Repositorio-->>Model: Retorna matriz de obras y totales regionales
    Model-->>Ctrl: Registros consolidados
    Ctrl-->>UI: Renderizar vista estadistica con graficos y grilla
    UI-->>Operador: Visualizar indicadores ejecutivos por region
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola
| Componente UI | Identificador DOM | Tipo de Control | Catálogo / Datos | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Región** | `#selectRegion` | Dropdown Select | Regiones Geográficas | Permite filtrar por Lima, Norte, Sur, Centro u Oriente. |
| **Selector de Subproyecto** | `#selectSubproyecto` | Dropdown Select | Subproyectos Fija | Filtro opcional por línea técnica de negocio. |
| **Botón Filtrar** | `#btnFiltrarSisego` | Botón Primario | Disparador de Consulta | Actualiza la matriz de métricas y gráficos estadísticos. |
| **Grilla Regional** | `#tblSisegoRegional` | Grilla Dinámica | Conteo por Estado | Visualiza el resumen consolidado de obras por región y estado del plan. |

### 5.2 Estructura de Campos Exportados (Hoja de Cálculo)
| Nº | Columna | Tipo de Dato | Descripción Operativa de Negocio |
|:---:|:---|:---:|:---|
| 1 | `REGION` | Texto | Región geográfica territorial asignada. |
| 2 | `ZONAL` | Texto | Jefatura zonal responsable de la supervisión. |
| 3 | `SUBPROYECTO` | Texto | Denominación del subproyecto técnico. |
| 4 | `APROBADOS` | Numérico | Cantidad de requerimientos Sisego aprobados. |
| 5 | `EN EJECUCION` | Numérico | Cantidad de obras en proceso constructivo en campo. |
| 6 | `PARALIZADOS` | Numérico | Cantidad de obras suspendidas temporalmente. |
| 7 | `TERMINADOS` | Numérico | Cantidad de obras concluidas formalmente. |
| 8 | `TOTAL REGIONAL` | Numérico | Sumatoria global de solicitudes por región. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o expirada | `MSG-FIJ-001` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al formulario de autenticación | "Sesión caducada. Por favor inicie sesión nuevamente." |
| Usuario sin Permiso DB 239 asignado | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad / Gobernanza RBAC | Denegación de acceso y redirección a login | "Acceso denegado: No cuenta con permisos para acceder a esta opción." |
| Parámetros de consulta sin resultados coincidentes | `MSG-FIJ-003` | `NO_DATA_FOUND` | Gestión Territorial | Muestra notificación informativa de registros vacíos | "No se encontraron registros para los criterios seleccionados." |
| Error en generación de informe en hoja de cálculo | `MSG-FIJ-004` | `EXPORT_ERROR` | Soporte Técnico / TI | Interrumpe descarga y muestra notificación visual | "Error al generar archivo de reporte estadístico de Sisego." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo acceso a la consola y consumo de sus servicios estadísticos debe registrar marca temporal y usuario en la bitácora del sistema.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión de permisos en el árbol de seguridad.
* **RN-FIJ-REP-001 (Consolidación Regional de Sisegos):** La agrupación de solicitudes debe respetar la jerarquía territorial de zonales hacia sus correspondientes regiones oficiales para el balance de cargas de trabajo.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Estadística y Tablero Regional de Sisegos [HU-FIJ-REP-SIS-01]
* **Propósito Operativo:** Proveer una visión consolidada del estado de avance y volumetría de obras Sisego por regiones territoriales.
* **Criterios de Entrada:** Selección voluntaria de parámetros de región, subproyecto y año en el formulario de filtros.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Consolidar conteos volumétricos de obras por estado de madurez técnica (Aprobadas, En Obra, Paralizadas, Terminadas).
  - Renderizar la grilla analítica con sumatorias acumuladas y distribución porcentual.
* **Resultado y Efecto de Negocio:** Visibilidad ejecutiva de la eficiencia operativa y capacidad de atención de requerimientos Sisego por región.
* 📌 *Traza Legacy de Verificación:* Endpoint `/repSisegosV` (método `index()`) en `controllers/cf_reportes_v/C_reporte_sisego_ejecutados.php`.

#### Capacidad 2: Extracción y Descarga de Detalle Estadístico en Hoja de Cálculo [HU-FIJ-REP-SIS-02]
* **Propósito Operativo:** Generar informes estructurados en hoja de cálculo con el desglose pormenorizado de indicadores regionales para comités de operaciones.
* **Criterios de Entrada:** Clic sobre el disparador de exportación tras aplicar los filtros de consulta.
* **Lógica de Decisión y Reglas de Negocio:**
  - Compilar la relación de métricas regionales y obras individuales asociadas.
  - Formatear el archivo de hoja de cálculo con las 8 columnas oficiales de trazabilidad.
  - Entregar el archivo binario generado para guardado en el navegador del operador.
* **Resultado y Efecto de Negocio:** Disponibilidad de datos consolidados para análisis de tendencias y planificación de capacidades de Red Fija.
* 📌 *Traza Legacy de Verificación:* Métodos de exportación en `controllers/cf_reportes_v/C_reporte_sisego_ejecutados.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités Ejecutivos de Operaciones:** Evaluación de tiempos de atención y capacidad de respuesta zonal en solicitudes Sisego.
2. **Planificación de Infraestructura:** Asignación presupuestal y de recursos contratistas en regiones con mayor demanda acumulada.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa del Tablero Estadístico Regional (Happy Path)
* **Dado que** un Gestor Territorial con Permiso DB `239` accede a la ruta `/repSisegosV`,
* **Cuando** el sistema carga la pantalla principal,
* **Entonces** se visualiza la matriz analítica consolidando las obras Sisego por región geográfica y estado del plan con sus totales acumulados.

#### Escenario 2: Exportación de Indicadores a Hoja de Cálculo
* **Dado que** el operador visualiza métricas activas en pantalla,
* **Cuando** acciona el botón de descarga en hoja de cálculo,
* **Entonces** el sistema genera y descarga un archivo estructurado con las 8 columnas oficiales de resumen territorial.
