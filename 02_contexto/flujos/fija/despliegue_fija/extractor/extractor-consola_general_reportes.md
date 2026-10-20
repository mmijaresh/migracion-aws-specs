---
flow_id: "FL-FIJ-RT-EXTRACTOR_CONSOLA_GENERAL_REPORTES"
name: "Extractor Consola General Reportes"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/extractorconsolageneralreportes"
controller: "controllers/cf_liquidacion/C_extractor.php"
view: "vf_liquidacion/v_Extractor.php"
model: "mf_liquidacion/M_extractor.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-067"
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
---

# Extractor Consola General Reportes

> **Identificador del Flujo:** `FL-FIJ-RT-EXTRACTOR_CONSOLA_GENERAL_REPORTES`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_liquidacion/C_extractor.php`  
> **Permiso ID:** `100` | **Ruta:** `/extractorconsolageneralreportes`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Extractor Consola General Reportes** (`/extractorconsolageneralreportes`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_liquidacion/C_extractor.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/extractorconsolageneralreportes` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/extractorconsolageneralreportes)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_liquidacion/C_extractor.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_liquidacion/v_Extractor.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |


## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Consola Extractor de Reportes (/extrac)"] --> B["Cargar Catalogo General de Sub-Reportes Fija"]
    B --> C["Seleccionar Modalidad de Extraccion (Online / Offline)"]

    C --> D{"Modalidad Elegida"}

    D -- "Extraccion Online (Tiempo Real / Ajax / JS Front)" --> E["Seleccionar Sub-Reporte Especifico (PO Diseno, CV, CIO, MAT, Licencias, etc.)"]
    E --> F{"Tipo de Disparo Online"}
    
    F -- "Descarga Directa (URL Controller PHP)" --> G["Ejecutar Servicio Backend de Extraccion de Datos"]
    F -- "Generacion JS Front (SheetJS / XLSX)" --> H["Consumir API REST Respuesta Backend y Desplegar Excel en Navegador"]
    
    G --> I["Generar y Descargar Archivo Excel / CSV"]
    H --> I

    D -- "Extraccion Offline (Archivos Pre-generados / Cloud)" --> J["Seleccionar Dataset Estatico (PlanObra CSV, DetallePlan, VR, MAT, MO, etc.)"]
    J --> K["Descargar Directamente Fichero Compreso / CSV desde Servidor u Object Storage Cloud"]

    I --> Z["🔴 Fin del Proceso: Descarga Completada"]
    K --> Z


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

    U->>FE: 1. Navega a /extractorconsolageneralreportes e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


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


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_liquidacion/C_extractor.php` y modelo `mf_liquidacion/M_extractor.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/extractorconsolageneralreportes)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Dominio:** Fija  
> **Módulo:** Extractor / Reportes  
> **Ruta URL:** `http://po.localhost/obra2.0/extrac`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador Principal: `obra2.0/application/controllers/cf_extractor/C_extractor.php`  
> - Vista Principal: `obra2.0/application/views/vf_extractor/v_extractor.php`  
> - Modelo SQL: `obra2.0/application/models/mf_extractor/m_extractor.php`  
> - Insumo de Pantalla Auditado: `insumos/Extractor _ PlanObra _ Movistar.html`  
> **Permisos DB:** Permiso Padre `239` / Permiso Hijo `ID_PERMISO_HIJO_EXTRACTOR` / Módulo Paquetizado

#### 9.9.1 Descripcion General del Proceso

El **Extractor General de Reportes PlanObra Fija** es el hub centralizado de business intelligence, auditoría contable y extracción masiva de datos operacionales de la plataforma. La consola ofrece una biblioteca consolidada de más de 70 reportes descargables en formatos Excel (`.xlsx`), valores separados por comas (`.csv`) y datasets comprimidos (`.zip`), estructurados en dos modalidades de acceso: **Online (Generación Dinámica en Tiempo Real)** y **Offline (Archivos Estáticos Pre-generados por Tareas Cron Batch)**.

#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Consola Extractor de Reportes (/extrac)"] --> B["Cargar Catalogo General de Sub-Reportes Fija"]
    B --> C["Seleccionar Modalidad de Extraccion (Online / Offline)"]

    C --> D{"Modalidad Elegida"}

    D -- "Extraccion Online (Tiempo Real / Ajax / JS Front)" --> E["Seleccionar Sub-Reporte Especifico (PO Diseno, CV, CIO, MAT, Licencias, etc.)"]
    E --> F{"Tipo de Disparo Online"}
    
    F -- "Descarga Directa (URL Controller PHP)" --> G["Ejecutar Servicio Backend de Extraccion de Datos"]
    F -- "Generacion JS Front (SheetJS / XLSX)" --> H["Consumir API REST Respuesta Backend y Desplegar Excel en Navegador"]
    
    G --> I["Generar y Descargar Archivo Excel / CSV"]
    H --> I

    D -- "Extraccion Offline (Archivos Pre-generados / Cloud)" --> J["Seleccionar Dataset Estatico (PlanObra CSV, DetallePlan, VR, MAT, MO, etc.)"]
    J --> K["Descargar Directamente Fichero Compreso / CSV desde Servidor u Object Storage Cloud"]

    I --> Z["🔴 Fin del Proceso: Descarga Completada"]
    K --> Z
```

#### 9.9.3 Catálogo General de Sub-Reportes del Extractor

### 3.1. Sub-Reportes Online Destacados (Generación Dinámica)
1. **PO Diseño (`generarCSVPOD` / `generar_excelPDiseno`):** Consolidado de Órdenes de Pedido de diseño emitidas y en elaboración.
2. **Crecimiento Vertical (`generarExcelCrecVer` / `generarExcelCrecVertical`):** Mapeo de factibilidad y avance de obras en edificación.
3. **CIO - Detalle Plan CIO (`generarCSVCIO` / `crearCSVDetallePlanCIO`):** Trazabilidad de obras del canal de Integración CIO.
4. **PO Material (`generarCSVMAT` / `crearCsvDetPoMaterial`):** Detalle de vales y partidas de materiales por Itemplan.
5. **Kits de Materiales CV (`generar_excelCvKit`):** Desglose de kits de materiales asignados a proyectos de Crecimiento Vertical.
6. **Detalle Licencias (`generarCSVLic` / `generarExcelLic`):** Auditoría de licencias municipales solicitadas y vigentes.
7. **Detalle Reembolso Licencias (`generarCSVDetalleLic` / `generarExcelDetalleLic`):** Estado de solicitudes de reembolso por gastos de licencias.
8. **SIOM Crecimiento Vertical (`generar_excelCvSiom`):** Sincronización de solicitudes SIOM en proyectos de edificación.
9. **Reporte Cotización Sisego (`generarCSVReporteCotizacion` / `generarExcelCotizacion`):** Consolidado de cotizaciones asignadas al sistema SISEGO.
10. **Sisego Crecimiento Vertical (`generar_excelCvSisego`):** Cotizaciones y factibilidades de red fija para edificación.
11. **Sisegos Paralizados (`crearCSVSisegoParalziados` / `downSiPar`):** Reporte de solicitudes Sisego congeladas o en parada de reloj.
12. **Licencias Finalización (`generar_excelLicFinalizacion`):** Cierre de expedientes de licencias concluidas.
13. **Avance Crecimiento Vertical (`getExcelAvanceCV` / `generar_excelCvAvanceCV`):** Porcentaje de avance de obra física en edificios.
14. **Certificación Crecimiento Vertical (`getExcelCertiCV` / `generar_excelCertificacionCV`):** Trazabilidad de actas de certificación de edificación.
15. **PO Validados CV (`getExcelPOvalidadosCV` / `generar_excelPOvalidadosCV`):** Órdenes de Pedido con aprobación técnica en edificación.
16. **Reporte OC Capex (`genOCOnline`):** Consolidado de Órdenes de Compra Capex activas.
17. **Itemplan Madre CV (`getExcelItemplanMadreCV` / `generar_excelItemplanMadreCV`):** Matriz de Jerarquía de Itemplans Madre e Hijos en edificación.
18. **Comparativa Sisego Nodo (`generarExcelComparativaSisegoNodo`):** Cruce de factibilidad de nodos versus solicitudes Sisego.
19. **Obras Certificadas (`getReporte1LiquiCert`):** Padrón general de obras con certificación contable aprobada.
20. **Obras Pendientes Certificación (`getReporte2pdtValPqtCert`):** Padrón de obras validadas pendientes de cierre contable.
21. **Reporte OC Robot Opex (`genOcOpexRobotOnline`):** Registro de solicitudes de OC Opex procesadas por RPA.
22. **Detalle Liquidación CV (`getCvReportEdi`):** Detalle de liquidaciones físicas en edificación.
23. **Itemplan Madre Certificado (`generar_excelItemMadreCerti`):** Proyectos Madre con certificación de liquidación completa.
24. **Itemplan Madre Resumen (`generar_excelItemMadreResumen`):** Consolidado presupuestal de Proyectos Madre.
25. **Vale de Reserva Devolución (`generar_vale_reserva_dev`):** Registro de devoluciones de Vales de Reserva a almacén.
26. **Cotización por Días (`generar_cotizacion_dias`):** Antigüedad y métricas de SLA en cotizaciones de red.
27. **Log Edición Costos Obra (`generar_log_editCostosObra`):** Trazabilidad y auditoría de ajustes manuales de presupuesto de obras.
28. **Solicitud VR Material (`generar_vr_mat`):** Solicitudes de Vales de Reserva para materiales.
29. **OT Detalle (`generar_excel_ot`):** Detalle de Órdenes de Trabajo emitidas por estación.
30. **Licencia EIA (`generar_excel_lic_eia`):** Instrumentos de Evaluación de Impacto Ambiental.
31. **PO Planta Interna (`getPoDetallePinOnline`):** Detalle de Órdenes de Pedido en Planta Interna (PIN).
32. **Reporte OC Opex (`genOcOpexOnline`):** Consolidado de Órdenes de Compra Opex registradas.
33. **Firma Digital Usuario (`generar_excelUsuarioFirma`):** Catálogo de usuarios habilitados para firma digital corporativa.
34. **Reporte Log Usuarios (`reporte-log-users`):** Traza de accesos y actividades de usuarios en la plataforma.
35. **Reporte OC Capex Detalle RPA (`getReporteOcCapexRPA`):** Log de integración automatizada RPA para Capex.
36. **Reporte OC Opex Detalle RPA (`getReporteOcOpexRPA`):** Log de integración automatizada RPA para Opex.

### 3.2. Sub-Reportes Offline (Archivos Pre-generados Batch / Cloud Storage)
1. **PlanObra CSV (`planobraCSV.csv`):** Dumpeo masivo del maestro de obras de PlanObra Fija.
2. **DetallePlan CSV (`detalleplanCSV.csv`):** Dumpeo masivo de estaciones y partidas de obras.
3. **Vale de Reserva CSV (`VRconEstadosCSV.csv`):** Dumpeo masivo de Vales de Reserva con su historial de estados.
4. **MAT CSV (`planobra_mat.csv`):** Listado consolidado de POs de material.
5. **MO CSV (`planobra_mo.csv`):** Listado consolidado de POs de mano de obra.
6. **Reporte LIC CSV (`reporte_lic.csv`):** Listado consolidado de licencias a nivel obra.
7. **Reporte LIC Detalle CSV (`reporte_lic_det.csv`):** Detalle fino de trámites de licencias municipales.
8. **Dashboard Situación Fija (`D_SITUACION_REPORTE_PLAN_DE_OBRA.xlsx`):** Matriz presupuestal y operativa alojada en Object Storage Cloud.