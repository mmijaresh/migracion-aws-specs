---
title: "Flujo de Proceso - Reporte de Evaluación de Contratas"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-268"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/repoCoti"
  controller: "cf_reportes_v/C_reporte_cotizaciones.php"
  view: "vf_reportes_v/v_reporte_cotizaciones.php"
  model: "mf_reportes_v/m_reporte_cotizaciones.php"
---

# Flujo de Proceso: Reporte de Evaluación de Contratas (SLA Cotización, Diseño, Operaciones y Expediente)

> **Ficha Técnica de Control Operacional:**  
> - **Dominio de Negocio:** Red Fija (`fija`) | **Subdominio:** Despliegue Fija (`despliegue_fija`)  
> - **Ruta HTTP Autorizada:** `/repoCoti` | **Módulo:** Reportes Operativos (`idModulo: 2`)  
> - **Identificador Permiso DB:** `325` (*Evaluación de Contratas*) | **Permiso Padre:** `239` (*Reportes*)  
> - **Componentes Legacy:** Controlador `C_reporte_cotizaciones.php` | Vista `v_reporte_cotizaciones.php` | Modelo `m_reporte_cotizaciones.php`  
> - **Entidades de Almacenamiento Relacionadas:** `planobra`, `pre_diseno`, `planobra_cluster`, `itemplan_expediente`, `proyecto`, `subproyecto`, `empresacolab`, `proyecto_sla_varios`, `forzar_dentro_sla`, `parada_reloj_itemplan_estacion`, `log_parada_reloj`, `eva_eecc_detalle_reporte`

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo Operativo
Proveer a la Jefatura de Despliegue de Red Fija, Analistas de Eficiencia Operativa y Gestores de Contratos una consola unificada de fiscalización y auditoría del cumplimiento de los Acuerdos de Nivel de Servicio (SLA) por parte de las Empresas Colaboradoras (EECC). El módulo evalúa los volúmenes de proyectos atendidos dentro de plazo contractual frente a los concluidos fuera de plazo a lo largo de las cuatro etapas del ciclo de vida del proyecto: **Cotización**, **Diseño**, **Operaciones** y **Expediente Técnico**, computando indicadores porcentuales de efectividad, tiempos de gestión neta, deducciones por tiempos muertos (paralizaciones, exceso de obra, gestión de vales de reserva y paradas de reloj) y la trazabilidad de adopción de la plataforma SIROPE.

### 1.2 Alcance del Proceso
- **Ámbito Funcional:** Fiscalización temporal del rendimiento de contratas sobre los proyectos de Red Fija (Sisegos, HFC, FTTH, Cableado de Edificios / Crecimiento Vertical, Móviles, ADSL, Obras Públicas, Transporte, Empresas, Mayorista, Llave en Mano y Venta Inmuebles).
- **Modalidades de Auditoría:**
  1. *Evaluación SLA Integral (Pestaña 1):* Medición consolidada de cumplimiento por proyecto en 17 columnas (Proyectos, Cotización, Diseño, Operaciones, Expediente) con selector condicional de deducción de tiempos muertos y descarga de desglose analítico en formato delimitado por tabulaciones (CSV/XLS).
  2. *Evaluación de Adopción SIROPE y Usabilidad (Pestaña 2):* Monitoreo de expedientes y diseños tramitados con registro de usabilidad en SIROPE frente a liquidaciones manuales, garantizando el cumplimiento de la directriz corporativa de digitalización.
- **Límites Operacionales:** El módulo es de naturaleza analítica de solo lectura (`SELECT`). No ejecuta mutaciones de estado de obra ni modificaciones presupuestales en bases de datos operativas.

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase | Analista de Gestión Fija (TDP) | Supervisor de Eficiencia Contratas | Gestor de Empresa Colaboradora | Sistema HubLean / Core Fija |
|---|:---:|:---:|:---:|:---:|
| **1. Autenticación y Verificación RBAC (Permiso DB 325)** | **A / R** | C | I | **S** |
| **2. Configuración de Parámetros de Auditoría (Contrata, Periodo y Deducciones)** | **A / R** | C | I | **S** |
| **3. Procesamiento y Agregación de Métricas SLA Multietapa** | I | C | **A** | **R** |
| **4. Fiscalización de Solicitudes de Parada de Reloj Pendientes** | **A / R** | **R** | C | **S** |
| **5. Extracción y Descarga del Dataset Detallado de Evaluación (22 Columnas)** | **A / R** | C | I | **S** |
| **6. Auditoría de Adopción de Plataforma Digital SIROPE** | **A / R** | C | I | **S** |

*Convenciones RACI:* **R:** Responsable de la ejecución | **A:** Aprobador final | **C:** Consultado | **S:** Soporte transaccional del sistema | **I:** Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Ejecución
1. El usuario debe poseer una sesión interactiva activa y contar formalmente con el **Permiso DB `325`** asignado en su matriz de perfil de usuario.
2. La Empresa Colaboradora (EECC) debe existir registrada en el catálogo maestro y mantener estado operativo habilitado.
3. Las obras analizadas deben contar con registros cronológicos consolidados en las entidades maestras de obra (`planobra`, `pre_diseno`, `planobra_cluster` o `itemplan_expediente`).
4. Para la evaluación de tiempos muertos, las solicitudes de paralización, exceso de obra o parada de reloj deben estar debidamente catalogadas con sus marcas temporales de inicio y fin.

### 2.2 Catálogo Maestro de Empresas Colaboradoras (EECC)
El filtro de contratas se alimenta dinámicamente desde el catálogo corporativo de empresas colaboradoras habilitadas para despliegue de Red Fija:

| Identificador Empresa Colaboradora | Razón Social / Denominación de Negocio | Cobertura Territorial / Macro-Zonales |
|---|---|---|
| Contrata General / Consolidada | `TODAS LAS CONTRATAS` | Alcance Nacional Consolidado |
| EECC Código 1 | `CAM PERU S.R.L.` | Lima Metropolitana y Macro-Centro |
| EECC Código 2 | `COBRA PERU S.A.` | Lima Norte, Zonal Este y Selva |
| EECC Código 3 | `EZENTIS PERU S.A.C.` | Macro-Sur, Lima Sur y Zonal Costera |
| EECC Código 4 | `LARI CONTRATISTAS S.A.C.` | Macro-Norte y Zonal Centro |
| EECC Código 5 | `COMFICA DEL PERU S.A.C.` | Zonal Lima Este y Territorio Nor-Oriente |

### 2.3 Catálogo de Proyectos Auditados y Parámetros SLA
Los proyectos evaluados en el tablero analítico se rigen por la parametrización de días calendario máximos permitidos (`proyecto_sla_varios`):

| Denominación del Proyecto | SLA Cotización (Días) | SLA Diseño (Días) | SLA Expediente (Días) |
|---|:---:|:---:|:---:|
| **Sisegos** | 3 días calendario | 5 días calendario | 7 días calendario |
| **Cableado de Edificios / Crecimiento Vertical (CV)** | No aplica | 5 días calendario | 7 días calendario |
| **HFC** | No aplica | 7 días calendario | 7 días calendario |
| **FTTH (Red Óptica al Hogar)** | No aplica | 7 días calendario | 7 días calendario |
| **Móviles** | No aplica | 5 días calendario | 7 días calendario |
| **ADSL** | No aplica | 5 días calendario | 7 días calendario |
| **Obras Públicas** | No aplica | 10 días calendario | 15 días calendario |
| **Transporte** | No aplica | 10 días calendario | 10 días calendario |
| **Empresas (B2B)** | No aplica | 7 días calendario | 7 días calendario |
| **Mayorista** | No aplica | 7 días calendario | 7 días calendario |
| **Llave en Mano** | No aplica | 7 días calendario | 7 días calendario |
| **Venta Inmuebles** | No aplica | 5 días calendario | 7 días calendario |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Pestaña 1: Evaluación SLA Multietapa (Cotización, Diseño, Operaciones y Expediente)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Gestión Fija
    participant Interfaz as Consola de Auditoría (v_reporte_cotizaciones)
    participant Orquestador as Servicio Central de Reportes (C_reporte_cotizaciones)
    participant Repositorio as Almacén de Datos Analítico (m_reporte_cotizaciones)

    Operador->>Interfaz: Seleccionar Contrata, Año, Mes y Opción de Tiempos Muertos
    Operador->>Interfaz: Accionar botón "Filtrar" (btnProceso1)
    Interfaz->>Orquestador: Transmitir parámetros de consulta temporal
    Orquestador->>Repositorio: Consultar paradas de reloj pendientes de validación
    alt Existen paradas de reloj pendientes de finalización o aprobación
        Repositorio-->>Orquestador: Retornar lista de advertencias de paradas de reloj
        Orquestador->>Interfaz: Inyectar banner de Evaluación Parcial con enlace a detalle de paradas
    end
    Orquestador->>Repositorio: Computar agregación de obras por proyecto y SLA multietapa
    Repositorio-->>Orquestador: Retornar matriz consolidada de volúmenes y porcentajes
    Orquestador->>Interfaz: Renderizar Grilla de Evaluación SLA (17 columnas) y Leyenda de Días
    Operador->>Interfaz: Accionar botón "DETALLE XLS" (btnCertiDet)
    Interfaz->>Orquestador: Solicitar extracción masiva de registros
    Orquestador->>Repositorio: Consultar dataset transaccional con deducción de tiempos muertos
    Repositorio-->>Orquestador: Retornar registros de obras evaluadas
    Orquestador->>Interfaz: Descargar archivo estructurado (detalle_evaluacion.csv)
```

#### Paso a Paso Operativo:
1. **Definición de Criterios:** El operador ingresa a la pestaña *Evaluación SLA* y selecciona:
   - *Empresa Colaboradora:* Contrata específica o consolidado general (`selectContrata`).
   - *Año Calendario:* Ejercicio anual evaluado (`selectAnio`).
   - *Mes de Evaluación:* Mes correspondiente (`selectMes`).
   - *Deducción de Tiempos Muertos:* Casilla interactiva (`chkbox1`). Si está marcada (`check = 1`), el motor deduce los días en que la obra estuvo paralizada, en bandeja de exceso, en gestión de vale de reserva o con parada de reloj activa. Si está desmarcada (`check = 2`), se computa el tiempo bruto calendario.
2. **Ejecución del Análisis:** El operador pulsa el botón *Filtrar* (`btnProceso1`). El sistema inhabilita temporalmente el control y muestra indicador visual de procesamiento.
3. **Auditoría Preventiva de Paradas de Reloj:** El sistema verifica si existen solicitudes de parada de reloj en estado pendiente de finalización o aprobación para el periodo y contrata. De detectarse, presenta una advertencia formal de *Evaluación Parcial* junto con un icono de descarga directa del reporte de paradas pendientes.
4. **Despliegue de Resultados:** Se renderiza la grilla matricial (`tableReporte`) consolidando el desempeño por proyecto en 17 columnas:
   - Bloque Cotización: *En Plazo*, *Fuera Plazo*, *Total*, *% Efectividad*.
   - Bloque Diseño: *En Plazo*, *Fuera Plazo*, *Total*, *% Efectividad*.
   - Bloque Operaciones: *En Plazo*, *Fuera Plazo*, *Total*, *% Efectividad*.
   - Bloque Expediente: *En Plazo*, *Fuera Plazo*, *Total*, *% Efectividad*.
   - Fila de Consolidado General: Sumatoria acumulada y porcentaje de efectividad ponderado.
5. **Exportación Detallada:** El operador puede pulsar el botón *DETALLE XLS* (`btnCertiDet`) para descargar el archivo estructurado de 22 columnas con el desglose a nivel de cada Itemplan.

---

### 3.2 Pestaña 2: Evaluación de Usabilidad y Adopción SIROPE

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Gestión Fija
    participant Interfaz as Consola de Auditoría (v_reporte_cotizaciones)
    participant Orquestador as Servicio Central de Reportes (C_reporte_cotizaciones)
    participant Repositorio as Almacén de Datos Analítico (m_reporte_cotizaciones)

    Operador->>Interfaz: Cambiar a Pestaña "Evaluación Usabilidad"
    Operador->>Interfaz: Seleccionar Contrata, Año y Mes
    Operador->>Interfaz: Accionar botón "Filtrar Usabilidad" (btnProceso2)
    Interfaz->>Orquestador: Transmitir parámetros de consulta de usabilidad
    Orquestador->>Repositorio: Consultar proyectos tramitados con marca SIROPE vs Fuera de Plataforma
    Repositorio-->>Orquestador: Retornar consolidado de adopción digital
    Orquestador->>Interfaz: Renderizar Grilla de Usabilidad SIROPE (5 columnas)
    Operador->>Interfaz: Accionar botón "JEFATURA XLS" o "DETALLE XLS"
    Interfaz->>Orquestador: Solicitar generación de hoja de cálculo
    Orquestador->>Interfaz: Retornar enlace para descarga de libro Excel generado
```

#### Paso a Paso Operativo:
1. **Selección de Modalidad:** El operador activa la pestaña *Evaluación Usabilidad* (`usa`).
2. **Parametrización:** Selecciona la contrata (`selectContrata2`), año (`selectAnio2`) y mes (`selectMes2`).
3. **Consulta de Adopción:** Al pulsar *Filtrar*, el sistema consulta las órdenes de diseño y liquidación que cuentan con registro de fecha de trámite en plataforma SIROPE (`has_sirope_fecha`, `has_sirope_diseno_fecha`, `fecha_sirope_coax_diseno`).
4. **Visualización:** Despliega la tabla con los indicadores: *Proyectos*, *Con Usabilidad*, *Sin Usabilidad*, *Total* y *% Efectividad*.
5. **Descargas Disponibles:** Dispone de botones dedicados para descargar:
   - *JEFATURA XLS:* Resumen agrupado por jefatura territorial y proyecto.
   - *DETALLE XLS:* Relación analítica con marcas de tiempo en plataforma versus fecha de liquidación técnica.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Flujograma Global de Navegación y Auditoría

```mermaid
flowchart TD
    Inicio(["Inicio: Acceso a Consola de Evaluación de Contratas (/repoCoti)"]) --> ValidarPermiso{"¿Operador cuenta con Permiso DB 325?"}
    
    ValidarPermiso -- No --> DenegarAcceso["Bloquear Acceso y Mostrar Alerta de Seguridad (MSG-GLO-002)"]
    DenegarAcceso --> FinBloqueado(["Fin: Acceso Denegado"])
    
    ValidarPermiso -- Sí --> PresentarConsola["Cargar Consola de Evaluación con Filtros y Pestañas"]
    
    PresentarConsola --> SeleccionarModalidad{"¿Modalidad Seleccionada?"}
    
    SeleccionarModalidad -- Evaluación SLA --> ConfigurarFiltrosSLA["Seleccionar Contrata, Año, Mes y Casilla de Deducción de Tiempos Muertos"]
    ConfigurarFiltrosSLA --> ValidarFiltrosSLA{"¿Campos Obligatorios Completos?"}
    ValidarFiltrosSLA -- No --> NotificarIncompletos["Mostrar Alerta: Seleccione Contrata, Año y Mes (MSG-FIJ-003)"]
    
    ValidarFiltrosSLA -- Sí --> ConsultarParadasPendientes["Verificar Solicitudes de Parada de Reloj Pendientes de Validación"]
    ConsultarParadasPendientes --> HayParadas{"¿Existen Paradas Pendientes?"}
    HayParadas -- Sí --> AdvertirEvaluacionParcial["Desplegar Banner de Evaluación Parcial y Enlace de Descarga de Paradas"]
    HayParadas -- No --> ContinuarProcesamiento["Continuar con Agregación de Métricas"]
    
    AdvertirEvaluacionParcial --> EjecutarAgregacionSLA["Computar Métricas de Cumplimiento Multietapa por Proyecto"]
    ContinuarProcesamiento --> EjecutarAgregacionSLA
    
    EjecutarAgregacionSLA --> RenderizarGrillaSLA["Renderizar Grilla de Cumplimiento (17 Columnas) y Leyenda de Parámetros"]
    
    RenderizarGrillaSLA --> AccionGrillaSLA{"¿Acción Adicional Solicitada?"}
    AccionGrillaSLA -- Descargar Detalle Parada Reloj --> GenerarExcelPR["Generar Hoja de Cálculo de Solicitudes de Parada de Reloj (getExcelRepPREC)"]
    AccionGrillaSLA -- Descargar Detalle Evaluación --> GenerarCSVDetalle["Generar Archivo Delimitado de 22 Columnas con Desglose por Itemplan (getExcelDetCotiSLA)"]
    AccionGrillaSLA -- Ninguna --> FinalizarConsultaSLA["Visualización Completa en Pantalla"]
    
    SeleccionarModalidad -- Evaluación Usabilidad --> ConfigurarFiltrosUsa["Seleccionar Contrata, Año y Mes en Pestaña Usabilidad"]
    ConfigurarFiltrosUsa --> ConsultarAdopcionSIROPE["Procesar Indicadores de Trámite en SIROPE vs Liquidación Manual"]
    ConsultarAdopcionSIROPE --> RenderizarGrillaUsa["Renderizar Grilla de Usabilidad SIROPE (5 Columnas)"]
    RenderizarGrillaUsa --> AccionUsa{"¿Descargar Hoja de Cálculo?"}
    AccionUsa -- Sí (Jefatura o Detalle) --> GenerarExcelUsa["Generar Libro Excel de Usabilidad Jefatura o Detalle"]
    AccionUsa -- No --> FinalizarConsultaUsa["Visualización Completa en Pantalla"]
    
    GenerarExcelPR --> FinExitoso(["Fin del Proceso de Auditoría"])
    GenerarCSVDetalle --> FinExitoso
    GenerarExcelUsa --> FinExitoso
    FinalizarConsultaSLA --> FinExitoso
    FinalizarConsultaUsa --> FinExitoso
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Selectores y Controles de Filtro en Pantalla

| Identificador HTML | Etiqueta en Interfaz | Tipo de Control | Valores Permitidos / Origen de Datos | Obligatoriedad |
|---|---|:---:|---|:---:|
| `selectContrata` | Empresa Colaboradora | Menú desplegable (`select`) | Catálogo maestro de contratas activas o consolidado general | Sí |
| `selectAnio` | Año | Menú desplegable (`select`) | Años fiscales habilitados (2020 a 2026) | Sí |
| `selectMes` | Mes | Menú desplegable (`select`) | Meses del ejercicio (`01` Enero a `12` Diciembre) | Sí |
| `chkbox1` | Deducción de Tiempos Muertos | Casilla de selección (`checkbox`) | Marcado: Con deducción (`1`) / Desmarcado: Tiempo bruto (`2`) | Opcional |
| `btnProceso1` | Filtrar | Botón de acción (`button`) | Ejecuta consulta analítica de evaluación SLA multietapa | Sí |
| `selectContrata2` | Empresa Colaboradora (Usabilidad) | Menú desplegable (`select`) | Catálogo maestro de contratas para usabilidad | Sí |
| `selectAnio2` | Año (Usabilidad) | Menú desplegable (`select`) | Años fiscales habilitados | Sí |
| `selectMes2` | Mes (Usabilidad) | Menú desplegable (`select`) | Meses del ejercicio | Sí |
| `btnProceso2` | Filtrar Usabilidad | Botón de acción (`button`) | Ejecuta consulta de adopción digital SIROPE | Sí |

---

### 5.2 Estructura de la Grilla de Resultados SLA Multietapa (`tableReporte`)

La grilla de evaluación SLA despliega 17 columnas distribuidas en 4 bloques de ciclo de vida más la tipología de proyecto:

| N° Columna | Encabezado en Grilla | Bloque Operacional | Descripción Funcional de la Métrica |
|:---:|---|:---:|---|
| **1** | `PROYECTOS` | Clasificación | Nombre de la línea de negocio o tipología de proyecto de Red Fija |
| **2** | `EN PLAZO` | Cotización | Volumen de cotizaciones enviadas dentro del SLA contractual de Sisegos |
| **3** | `FUERA PLAZO` | Cotización | Volumen de cotizaciones procesadas excediendo el plazo límite |
| **4** | `TOTAL` | Cotización | Sumatoria total de cotizaciones procesadas en el periodo |
| **5** | `% EFECTIVIDAD` | Cotización | Porcentaje de cumplimiento en cotización: `(En Plazo * 100) / Total` |
| **6** | `EN PLAZO` | Diseño | Diseños concluidos y aprobados dentro del plazo de adjudicación |
| **7** | `FUERA PLAZO` | Diseño | Diseños aprobados con demora superior al SLA |
| **8** | `TOTAL` | Diseño | Total de órdenes de diseño tramitadas |
| **9** | `% EFECTIVIDAD` | Diseño | Porcentaje de efectividad en la etapa de diseño |
| **10** | `EN PLAZO` | Operaciones | Obras concluidas dentro del plazo en la fase constructiva |
| **11** | `FUERA PLAZO` | Operaciones | Obras concluidas fuera de plazo en ejecución de campo |
| **12** | `TOTAL` | Operaciones | Volumen total de obras ejecutadas en la fase operativa |
| **13** | `% EFECTIVIDAD` | Operaciones | Porcentaje de efectividad operativa en campo |
| **14** | `EN PLAZO` | Expediente | Expedientes técnicos liquidados y validados dentro del SLA |
| **15** | `FUERA PLAZO` | Expediente | Expedientes técnicos entregados o validados fuera de plazo |
| **16** | `TOTAL` | Expediente | Total de expedientes técnicos procesados en el mes |
| **17** | `% EFECTIVIDAD` | Expediente | Porcentaje de efectividad en liquidación de expedientes |

---

### 5.3 Estructura de Archivo Exportado de Desglose Analítico (22 Columnas Reales Verificadas en Código)

Al accionar el botón de exportación detallada (`btnCertiDet`), el sistema genera el archivo delimitado por tabulaciones `detalle_evaluacion.csv` con las siguientes 22 columnas físicas verificadas en la función `getExcelReporte()` del controlador:

| N° | Columna Técnica | Nombre Funcional en Exportación | Tipo de Dato | Ejemplo de Contenido |
|:---:|---|---|:---:|---|
| 1 | `proyectoDesc` | `PROYECTO` | Texto | `Sisegos` |
| 2 | `empresaColabDesc` | `EECC` | Texto | `CAM PERU S.R.L.` |
| 3 | `jefatura` | `JEFATURA` | Texto | `LIMA NORTE` |
| 4 | `itemplan` | `ITEMPLAN` | Alfanumérico (13) | `21-021120003` |
| 5 | `fecha_adjudicacion` | `FECHA_ADJUDICACION` | Fecha / Hora | `2026-03-12 10:15:00` |
| 6 | `fecha_liquidacion_diseno` | `FECHA_LIQUIDACION_DISENO` | Fecha / Hora | `2026-03-16 16:30:00` |
| 7 | `fecha_preliquidacion` | `FECHA_PRELIQUIDACION` | Fecha / Hora | `2026-04-05 09:20:00` |
| 8 | `fecha_registro_expediente` | `FECHA_REG_EXPEDIENTE` | Fecha / Hora | `2026-04-10 14:00:00` |
| 9 | `fecha_reg_coti` | `FECHA_REG_COTI` | Fecha / Hora | `2026-02-15 08:30:00` |
| 10 | `fecha_envio_coti` | `FECHA_ENVIO_COTI` | Fecha / Hora | `2026-02-18 11:45:00` |
| 11 | `total_dias` | `DIAS EN GESTION` | Entero | `25` |
| 12 | `dias_paralizados` | `TMP PARALIZADOS` | Entero | `4` |
| 13 | `dias_bandeja_exceso` | `TMP EXCESO OBRA` | Entero | `2` |
| 14 | `dias_gestion_vr` | `TMP GESTION VR` | Entero | `1` |
| 15 | `dias_parada_reloj` | `TMP PARADA RELOJ` | Entero | `3` |
| 16 | `dias_expe_rechazado` | `TMP RECHAZO EXPE` | Entero | `0` |
| 17 | `total_dias_muerto` | `DIAS MUERTO` | Entero | `10` |
| 18 | `dias_efectivos` | `DIAS EFECTIVOS` | Entero | `15` |
| 19 | `sla` | `SLA` | Entero | `7` |
| 20 | `dentro_sla` | `EN PLAZO` | Binario (`1`/`0`) | `1` |
| 21 | `fuera_sla` | `FUERA DE PLAZO` | Binario (`1`/`0`) | `0` |
| 22 | `origen` | `TIPO EVALUACION` | Texto | `DISENO` |

---

### 5.4 Estructura del Reporte de Parada de Reloj Pendientes (16 Columnas Físicas)

Cuando se descargan las paradas de reloj pendientes mediante `descargarReportePR()`, el sistema genera una hoja de cálculo con las siguientes 16 columnas verificadas en `getExcelRepPREC()`:

| N° | Columna en Hoja de Cálculo | Significado de Negocio |
|:---:|---|---|
| 1 | `ITEMPLAN` | Código único de la obra auditada |
| 2 | `PROYECTO` | Línea de negocio o proyecto macro |
| 3 | `SUBPROYECTO` | Subproyecto asignado a la obra |
| 4 | `EE.CC` | Empresa Colaboradora ejecutora |
| 5 | `ESTADO ACTUAL IP` | Estado del ciclo de vida del Itemplan |
| 6 | `IP MADRE` | Código del Itemplan Madre (en obras públicas) |
| 7 | `ESTACIÓN` | Estación operativa sobre la cual se solicitó la parada |
| 8 | `COD. SOLICITUD PR.` | Identificador único de la solicitud de parada de reloj |
| 9 | `FECHA INICIO` | Marca de tiempo en que inició la detención de cronómetro |
| 10 | `FECHA FINALIZACIÓN` | Fecha de conclusión de la afectación o pendiente |
| 11 | `MOTIVO INICIO` | Causa catalogada por la cual se detuvo el reloj operativo |
| 12 | `ESTADO SOL. PR.` | Estado administrativo de la parada (Pendiente de Validación/Aprobación) |
| 13 | `ESTADO IP MOMENTO REG. PR.` | Estado de la obra al momento de generar la detención |
| 14 | `USU. REG. PR.` | Nombre del usuario que registró la solicitud |
| 15 | `FECHA REG. PR.` | Fecha y hora en que se asentó la solicitud |
| 16 | `COMENTARIO FINALIZACIÓN` | Sustento técnico y justificación de cierre de la parada |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario caducada o credenciales ausentes | `MSG-GLO-001` | `ERR_SESSION_TIMEOUT` | Seguridad y Accesos | Redirección inmediata a pantalla de autenticación centralizada. | *"Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente."* |
| Operador no cuenta con el Permiso DB `325` en su perfil | `MSG-GLO-002` | `ERR_UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Bloqueo preventivo de ejecución y registro del evento de auditoría. | *"No cuenta con los privilegios requeridos para consultar el Reporte de Evaluación de Contratas."* |
| Omisión de campos obligatorios en el panel de filtros | `MSG-FIJ-001` | `VAL_MISSING_FILTERS` | Operaciones Fija | Detención de solicitud AJAX y despliegue de notificación de advertencia. | *"Seleccione Contrata, Año y Mes."* |
| Falla de comunicación o consulta analítica en base de datos | `MSG-FIJ-002` | `EXIT_ERROR_TABLA` | Operaciones Fija / TI | Captura controlada de la excepción y liberación del indicador de carga. | *"Hubo un error al filtrar los datos."* |
| Inconsistencia o falla al generar archivo de exportación detallada | `MSG-FIJ-003` | `EXIT_ERROR_EXPORT` | Operaciones Fija / TI | Cierre de flujo de descarga y despliegue de alerta flotante informativa. | *"Aviso: Ocurrió un error al procesar el archivo de exportación detallada."* |
| Detección de paradas de reloj pendientes de regularización | `MSG-FIJ-004` | `WARN_PARADA_RELOJ_PDT` | Eficiencia Operativa | Presentación de mensaje destacado indicando que el cálculo es preliminar. | *"EVALUACION PARCIAL, se encontró solicitudes de parada de reloj pendientes de Finalización y Aprobación."* |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
- **Permiso de Ejecución:** Identificador de Permiso DB `325` (*Evaluación de Contratas*), jerárquicamente dependiente del Permiso Padre `239` (*Reportes*) en el Módulo `2`.
- **Validación Estricta:** Comprobación obligatoria en cabecera contra la lista de permisos de sesión (`permisosArbol`). Todo acceso sin token o sin privilegio asignado es interceptado y redirigido.
- **Perfiles Autorizados:** Exclusivo para Jefaturas de Despliegue Fija, Analistas de Eficiencia Operativa, Control de Gestión TDP y Auditores de Contratas.

### 7.2 Transaccionalidad y Gobernanza de Datos
- **Aislamiento de Consulta (Read-Only):** El módulo opera exclusivamente con consultas `SELECT` sobre tablas maestras y vistas analíticas. No realiza operaciones de inserción, actualización ni borrado sobre las tablas operativas de la obra.
- **Gobernanza de Tiempos Muertos:** La deducción de tiempos de parada de reloj, paralizaciones y excedentes responde a políticas auditables donde cada deducción cuenta con su identificador transaccional, usuario solicitante y aprobación registrada en `log_parada_reloj`.
- **Integridad de Exportaciones:** El motor de extracción implementa aislamiento transaccional controlado de base de datos durante la lectura de paradas de reloj para garantizar consistencia en la instantánea de datos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Evaluación de SLA y Cumplimiento Multietapa de Contratas [HU-FIJ-268]

##### 1. Propósito Operativo
Proveer la consola interactiva de reportería y fiscalización de Acuerdos de Nivel de Servicio (SLA) para cuantificar la efectividad de las Empresas Colaboradoras en las fases de Cotización, Diseño, Operaciones y Expediente, calculando deducciones por tiempos muertos y emitiendo el extracto analítico por Itemplan.

##### 2. Criterios de Entrada
- Usuario autenticado con sesión activa y asignación del Permiso DB `325`.
- Invocación de ruta `/repoCoti` enviando parámetros válidos de contrata, año y mes.

##### 3. Lógica de Decisión y Reglas de Negocio
- **Validación de Identidad y Permisos:** Comprobar credenciales de sesión activa (`RN-GLO-001`, `RN-GLO-002`).
- **Validación de Itemplan y Estados Operativos:** Verificar la existencia y trazabilidad de los proyectos evaluados (`RN-FIJ-001`).
- **Motor de Tiempos Muertos y Paradas de Reloj:** Evaluar las solicitudes de parada de reloj activas o pendientes (`RN-FIJ-004`). Si el parámetro `check` es igual a `1`, descontar los días de parada de reloj, paralización y exceso del tiempo total transcurrido; si es `2`, calcular la duración calendario neta.
- **Agregación Multietapa:** Distribuir las obras por tipología de proyecto y computar volúmenes dentro y fuera de plazo según la tabla de parámetros de SLA (`proyecto_sla_varios`).
- **Cálculo de Efectividad Porcentual:** Determinar la eficiencia por etapa mediante la fórmula:  
  $$\% \text{ Efectividad} = \frac{\text{Volumen En Plazo} \times 100}{\text{Volumen Total}}$$

##### 4. Resultado y Efecto de Negocio
- Presentación en pantalla de la matriz de evaluación en 17 columnas con subtotales por etapa y totales generales.
- Advertencia visual en caso de existir paradas de reloj pendientes de resolución.
- Generación de archivos descargables para conciliación financiera y penalizaciones contractuales.

##### 5. Traza Legacy de Verificación
- **Controlador:** `cf_reportes_v/C_reporte_cotizaciones.php` (métodos `filtrarReporte`, `getExcelReporte`, `getExcelRepPREC`).
- **Vista:** `vf_reportes_v/v_reporte_cotizaciones.php` (tablas `tableReporte`, `tabla_subte`).
- **Modelo:** `mf_reportes_v/m_reporte_cotizaciones.php` (métodos `getNivelAltoEvaluacionContratas`, `getDetalleReporteExcelEvaluacionContratas`, `getDataObrasWithParadaRelojPdtVal`).

---

### 8.2 Escenarios de Comportamiento BDD (Gherkin)

#### Escenario 1: Consulta exitosa de evaluación SLA con deducción de tiempos muertos
```gherkin
Dado que el Analista de Gestión Fija cuenta con una sesión válida y Permiso DB 325
Y se encuentra en la pestaña "Evaluación SLA" de la ruta "/repoCoti"
Cuando selecciona la contrata "CAM PERU S.R.L.", el año "2026" y el mes "03"
Y mantiene marcada la casilla "Deducción de Tiempos Muertos"
Y acciona el botón "Filtrar"
Entonces el sistema valida que no existan paradas de reloj pendientes de regularización
Y procesa los volúmenes de obra descontando los días muertos aprobados
Y renderiza la tabla "tableReporte" con las 17 columnas de evaluación multietapa
Y presenta el porcentaje de efectividad ponderado para Cotización, Diseño, Operaciones y Expediente.
```

#### Escenario 2: Detección y advertencia de solicitudes de parada de reloj pendientes
```gherkin
Dado que el Gestor de Contratos ingresa al módulo de Evaluación de Contratas
Cuando ejecuta la búsqueda para una contrata y periodo que posee solicitudes de parada de reloj en estado pendiente
Entonces el sistema despliega el banner de notificación: "EVALUACION PARCIAL, se encontró solicitudes de parada de reloj pendientes de Finalización y Aprobación."
Y muestra el enlace interactivo para descargar el listado detallado de paradas de reloj
Y permite la descarga del archivo de 16 columnas con la información de los Itemplans afectados.
```

#### Escenario 3: Exportación analítica completa por Itemplan
```gherkin
Dado que el usuario visualiza los resultados de la evaluación en pantalla
Cuando acciona el botón "DETALLE XLS"
Entonces el sistema invoca el servicio de extracción transaccional
Y genera el archivo delimitado por tabulaciones "detalle_evaluacion.csv"
Y verifica que el archivo contenga exactamente las 22 columnas analíticas incluyendo desglose de tiempos muertos, días efectivos y clasificación dentro o fuera de SLA.
```
