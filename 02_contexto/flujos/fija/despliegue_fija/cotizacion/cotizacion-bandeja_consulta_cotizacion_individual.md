---
flow_id: "FL-FIJ-RT-CONSULTAITEMFAULTCOTI"
name: "Flujo Oficial de Bandeja Consulta Cotización Individual (Sisego/Red)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 185
route: "/consultaItemfaultCoti"
controller: "controllers/cf_cotizacion/C_consulta_cotizacion_individual.php"
view: "vf_cotizacion/v_consulta_cotizacion_individual.php"
model: "mf_ejecucion/M_cotizaciones.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-035"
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

# Flujo Oficial de Bandeja Consulta Cotización Individual (Sisego/Red)

> **Identificador del Flujo:** `FL-FIJ-RT-CONSULTAITEMFAULTCOTI`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso ID:** `185` | **Ruta:** `/consultaItemfaultCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja Consulta Cotización Individual (Sisego/Red)** (`/consultaItemfaultCoti`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_cotizacion/C_consulta_cotizacion_individual.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/consultaItemfaultCoti` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/consultaItemfaultCoti)** | **A / R** | C | I | **C** (Valida Permiso 185) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_cotizacion/C_consulta_cotizacion_individual.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Carga Visual de Interfaz UI** | I | I | I | **A / R** (Respuesta vf_cotizacion/v_consulta_cotizacion_individual.php) |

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
    start_node["Inicio: Consola Consulta Cotización Individual (/consultaItemfaultCoti - Permiso 185)"] --> act_init["Acceder a Consola /consultaItemfaultCoti"]
    
    act_init --> act_sql["Registrar Transacción de filtrarTablaConsultaCotizacion con Filtros de Expediente"]
    act_sql --> act_render["Consultar m_bandeja_cotizacion_individual y Desplegar Grilla #data-table con 25 Columnas Económicas"]
    
    act_render --> gw_action{"❓ ¿Usuario Selecciona Acción Operativa en Consola?"}
    
    gw_action -- "Ver Detalle Sisego" --> act_sisego["Consultar Datos y Desplegar Modal #modalDatosSisegos"]
    gw_action -- "Descargar Expediente ZIP" --> act_zip["Ejecutar Transacción con Archivos Versionados Perfil KML y Comprimir ZIP"]
    gw_action -- "Ver Historial Log" --> act_log["Ejecutar Transacción con codigo_cluster y Desplegar Grilla #tablaLog en Modal #modalLogCotizacion"]
    gw_action -- "Editar Costos Cotización" --> act_edit["Consultar Datos y Desplegar Modal #modalEditarCostos (Inputs: costo_materiales, costo_mat_edif, costo_mo)"]
    gw_action -- "Reasignar MDF / EECC" --> act_mdf["Consultar Datos y Desplegar Modal #modalEditarEmpresaColab"]
    
    act_sisego --> end_modal["Fin: Detalle Comercial y Técnico Sisego Desplegado en #modalDatosSisegos"]
    act_zip --> end_zip["Fin: Descarga de Archivos Formulario ZIP Concluida"]
    act_log --> end_log["Fin: Trazabilidad y Matriz de Log Renderizada en #modalLogCotizacion"]
    act_edit --> act_save_costos["Ejecutar Transacción con costo_materiales, costo_mat_edif, costo_mo"]
    act_save_costos --> end_edit["Fin: Costos Actualizados en planobra y Registro de Auditoría en log_edit_costos_obra"]
    act_mdf --> act_save_mdf["Ejecutar Transacción con codCotizacion e idCentral en #cmbMdf"]
    act_save_mdf --> end_mdf["Fin: Central MDF y EECC Actualizadas en BD"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario Autorizado
    participant FE as Consola UI de Cotizaciones
    participant BE as Orquestador Backend Cotizaciones
    participant DB as Repositorio Base de Datos
    participant EXT as Sistema Comercial SMART Sisego

    U->>FE: 1. Navega a /consultaItemfaultCoti e ingresa filtros
    FE->>BE: 2. Envía consulta de expedientes de cotización
    BE->>DB: 3. Consulta registros en planobra y sisego_planobra
    DB-->>BE: 4. Retorna cotizaciones y desglose de costos
    BE-->>FE: 5. Renderiza grilla #data-table con 25 columnas
    
    alt Operación de Edición de Costos
        U->>FE: 6. Clic en Editar Costos y modifica valores en #modalEditarCostos
        FE->>BE: 7. Envía nuevos costos (materiales, mat_edif, MO)
        BE->>DB: 8. Actualiza planobra y registra auditoría en log_edit_costos_obra
        DB-->>BE: 9. Confirma transacción
        BE-->>FE: 10. Confirmación de costos actualizados
    end
```


## 3. Matriz Canónica de Componentes UI, Campos y Escenarios

### 3.1 Componentes de Interfaz, Selectores y Modales

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectSubProyecto` | Dropdown Select2 | `Subproyecto` | Filtra cotizaciones por subproyecto (EMPRESAS, NEGOCIO, MAYORISTA). |
| `#selectSituacion` | Dropdown Select2 | `Situación` | Filtra por estado (0: PDT COTIZACIÓN, 1: PDT APROBACIÓN, 4: PDT CONFIRMACIÓN). |
| `#cmbEmpresaColab` | Dropdown Select2 | `Empresa Colaboradora (EECC)` | Filtra por la contratista asignada. |
| `#cmbJefatura` | Dropdown Select2 | `Jefatura` | Filtra por la jefatura zonal responsable. |
| `#sisego` | Input Text | `Código Sisego` | Búsqueda directa por número de solicitud comercial Sisego. |
| `#cotizacion` | Input Text | `Código Cotización` | Búsqueda directa por código de cluster de cotización. |
| `#fechaDesde` / `#fechaHasta` | DatePicker | `Rango de Fechas` | Filtra cotizaciones registradas en un periodo determinado. |
| `#modalDatosSisegos` | Modal Diálogo | `Detalle Solicitud Sisego` | Muestra Razón Social, Dirección, Jefatura/Zonal, Trazado Red, Estado Comercial y Vendedor. |
| `#modalLogCotizacion` | Modal Diálogo | `Historial de Movimientos` | Muestra la grilla `#tablaLog` con fechas, usuario, perfil, estado origen/destino, motivo y comentario. |
| `#modalEditarCostos` | Modal Diálogo | `Editar Costos Cotización` | Permite modificar `costo_materiales`, `costo_mat_edif` y `costo_mo` recalculando `costo_total`. |
| `#modalEditarEmpresaColab` | Modal Diálogo | `EDITAR MDF` | Permite modificar el nodo MDF (`#cmbMdf`) y reasignar la EECC de la cotización. |
| `#modalEditFecha` | Modal Diálogo | `Editar Fecha Registro Sisego` | Permite ajustar la fecha oficial de registro del expediente comercial. |
| `#modalDocumentosFom` | Modal Diálogo | `Documentos Adjuntos ZIP` | Descarga los archivos versionados de la cotización (Perfil, Rutas KML). |

### 3.2 Campos y Datos de Negocio por Operación y Modal

| Operación / Modal | Componente UI | Campos Leídos / Editables | Endpoint Backend | Impacto y Registro en BD |
| :--- | :--- | :--- | :--- | :--- |
| **Consultar Detalle Sisego** | `#modalDatosSisegos` | `sisego`, `tipo_solicitud`, `cliente`, `direccion`, `trazado_red`, `vendedor` | `getDataDetalleCotizacionSisego` | Consulta en `sisego_planobra` y renderiza ficha técnica. |
| **Auditar Historial Log** | `#modalLogCotizacion` | `fecha_registro`, `desc_usuario`, `desc_perfil`, `estado_origen`, `estado_destino`, `desc_motivo`, `comentario` | `getLogCotizacionInd` | Consulta `log_cotizacion_ind` y llena la grilla `#tablaLog`. |
| **Editar Costos Cotización** | `#modalEditarCostos` | `costo_materiales` (Input), `costo_mat_edif` (Input), `costo_mo` (Input), `costo_total` (Calculado) | `actualizarCostosCotiPo` | Actualiza `planobra` / `cotizacion_analisis` y registra auditoría en `log_edit_costos_obra`. |
| **Reasignar MDF / EECC** | `#modalEditarEmpresaColab` | `codCotizacion`, `idCentral` (`#cmbMdf`), `idEmpresaColab` | `updateEmpresaColab` | Actualiza el nodo central en `planobra` y la contratista `empresacolab`. |
| **Editar Fecha Registro** | `#modalEditFecha` | `fecha_registro_sisego` | `updateFechaRegistroCotiSisego` | Ajusta la fecha de creación en `sisego_planobra`. |
| **Descargar Expediente ZIP** | `#modalDocumentosFom` | `ubic_perfil`, `ubic_rutas`, `kml` | `zipArchivosForm` | Comprime archivos técnicos en ZIP y entrega enlace de descarga. |

### 3.3 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `EXC-CONS-001` | Invocación de log o costos sin `codigo_cluster`. | Bloquea la apertura del modal y emite alerta de parámetro nulo. | `error, código cluster null` |
| `EXC-CONS-002` | Invocación de edición de costos por usuario no autorizado. | Restringe la acción al perfil permitido (Perfil Admin / Gestor VR). | `Acceso Restringido: Permiso Insuficiente` |
| `EXC-CONS-003` | Invocación de descarga ZIP sin archivos versionados en servidor. | Notifica la inasistencia de archivos físicos KML / Perfil. | `No se encontraron archivos adjuntos para comprimir` |


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_cotizacion/C_consulta_cotizacion_individual.php` y modelo `mf_ejecucion/M_cotizaciones.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/consultaItemfaultCoti)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/consultaItemfaultCoti`  
> **ID Permiso DB:** `185` (`CONSULTA COTIZACION INDIVIDUAL`, Padre ID `224`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_consulta_cotizacion_individual.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_consulta_cotizacion_individual.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `M_cotizaciones.php` (`application/models/mf_ejecucion/`)  
> **Tablas DB Involucradas:** `cotizacion_analisis`, `planobra`, `sisego_planobra`, `empresacolab`, `jefatura`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Consola de consulta, análisis económico y trazabilidad de cotizaciones individuales de Red Fija / Sisego. Permite revisar los metrados aéreos y subterráneos, desglose de costos (materiales, mano de obra, diseño, expediente SEIA/MTC, adicional rural y costo total), descargar la documentación técnica adjunta (KML, perfiles, rutas) y auditar el log de aprobaciones.

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Analistas de Cotizaciones TDP**, **Supervisores de Ingeniería** y **Coordinadores EECC**. La pantalla integra:
- **Barra de Filtros:** Inputs para `Código Sisego`, `Código Cotización`, `Itemplan`, dropdowns de `Subproyecto`, `Situación`, `Jefatura` y `Empresa Colaboradora`.
- **Grilla DataTables (`#data-table`):** Muestra 25 columnas de detalle técnico y valorización económica con acciones interactivas.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["Inicio: Acceso a Consulta Cotización Individual (/consultaItemfaultCoti - Permiso 185)"] --> act_init["Acceder a Consola /consultaItemfaultCoti"]
    
    act_init --> act_sql["Registrar Transacción de filtrarTablaConsultaCotizacion con Filtros de Expediente"]
    act_sql --> act_render["Consultar m_bandeja_cotizacion_individual y Desplegar Grilla #data-table con 25 Columnas Económicas"]
    
    act_render --> gw_action{"❓ ¿Usuario Selecciona Acción Operativa en Consola?"}
    
    gw_action -- "Ver Detalle Sisego" --> act_sisego["Consultar Datos y Desplegar Modal #modalDatosSisegos"]
    gw_action -- "Descargar Expediente ZIP" --> act_zip["Ejecutar Transacción con Archivos Versionados Perfil KML y Comprimir ZIP"]
    gw_action -- "Ver Historial Log" --> act_log["Ejecutar Transacción con codigo_cluster y Desplegar Grilla #tablaLog en Modal #modalLogCotizacion"]
    gw_action -- "Editar Costos Cotización" --> act_edit["Consultar Datos y Desplegar Modal #modalEditarCostos (Inputs: costo_materiales, costo_mat_edif, costo_mo)"]
    gw_action -- "Reasignar MDF / EECC" --> act_mdf["Consultar Datos y Desplegar Modal #modalEditarEmpresaColab"]
    
    act_sisego --> end_modal["Fin: Detalle Comercial y Técnico Sisego Desplegado en #modalDatosSisegos"]
    act_zip --> end_zip["Fin: Descarga de Archivos Formulario ZIP Concluida"]
    act_log --> end_log["Fin: Trazabilidad y Matriz de Log Renderizada en #modalLogCotizacion"]
    act_edit --> act_save_costos["Ejecutar Transacción con costo_materiales, costo_mat_edif, costo_mo"]
    act_save_costos --> end_edit["Fin: Costos Actualizados en planobra y Registro de Auditoría en log_edit_costos_obra"]
    act_mdf --> act_save_mdf["Ejecutar Transacción con codCotizacion e idCentral en #cmbMdf"]
    act_save_mdf --> end_mdf["Fin: Central MDF y EECC Actualizadas en BD"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Grilla de Resultados (`#data-table` / `$tablaAnalisisEconomico`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Significado y Lógica de Negocio |
|:---:|---|---|---|
| 1 | `ACCIÓN` | `$btnCvDoc` + `$btnLog` + `$btnDetalleSisego` | Iconos interactivos: Detalle Sisego (`openModalDatosSisegos`), Descarga Docs ZIP (`zipArchivosForm`), Ver Log (`getLogCotizacionInd`), Editar Costos (`getEditarCostosCotizacion`). |
| 2 | `CÓDIGO` | `codigo_cluster` | Código único de la cotización cluster. |
| 3 | `ITEMPLAN` | `itemplan` | Código de obra asignado en PlanObra. |
| 4 | `SISEGO` | `sisego` | Código de solicitud Sisego corporativo. |
| 5 | `CLIENTE` | `cliente` | Nombre o razón social del cliente B2B. |
| 6 | `Descripción` | `descripcion` | Descripción del proyecto o enlace. |
| 7 | `Fecha Registro` | `fecha_registro` | Fecha de creación de la cotización. |
| 8-9 | `Lon / Lat` | `longitud` / `latitud` | Coordenadas geográficas WGS84. |
| 10 | `DEPARTAMENTO` | `departamento` | Departamento geográfico. |
| 11 | `SEGMENTO` | `segmento` | Segmento comercial (B2B, Gran Empresa, Pyme). |
| 12 | `ESTADO` | `estadoDesc` | Estado de la cotización (Pendiente, Aprobado, Rechazado). |
| 13 | `TIPO REQ.` | `tipo_req` | Tipo de requerimiento de red. |
| 14 | `EECC` | `empresaColabDesc` | Empresa Colaboradora asignada. |
| 15 | `METREO TENDIDO AEREO` | `metreo_aereo` | Metros lineales de tendido aéreo. |
| 16 | `METREO TENDIDO SUBTERRANEO` | `metreo_subterraneo` | Metros lineales de tendido subterráneo. |
| 17 | `COSTO MAT.` | `costo_materiales` | Importe valorizado de materiales (S/). |
| 18 | `COSTO MO` | `costo_mano_obra` | Importe valorizado de mano de obra (S/). |
| 19 | `COSTO DISEÑO` | `costo_diseno` | Importe de diseño de red (S/). |
| 20 | `COSTO EXP. SEIA` | `costo_seia` | Importe de expediente ambiental SEIA/MTC. |
| 21 | `COSTO ADICIONAL RURAL` | `costo_rural` | Costo adicional por zona rural/remota. |
| 22 | `COSTO TOTAL` | `costo_total` | Sumatoria total de la cotización (S/). |
| 23 | `PAQUETIZADO` | `paquetizado` | Indicador de paquetizado (`SI`/`NO`). |
| 24 | `USUARIO ENVIO COTIZACIÓN` | `usuario_envio` | Usuario que envió la cotización. |
| 25 | `FECHA ENVIO COTIZACIÓN` | `fecha_envio` | Fecha y hora de transmisión de la cotización. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `185` (`CONSULTA COTIZACION INDIVIDUAL`).
- **ID Permiso Padre:** `224` (`ID_PERMISO_PADRE_NUEVO_MODELO_COTIZACION`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 224, 185, 2);`

### 9.4.2 Consulta SQL (`M_cotizaciones.php` -> `getDataCotizacionIndividual`)
Obtiene el análisis económico completo cruzando Sisego, PlanObra y Cotizaciones:
```sql
Consultar Registros c.*, po.itemplan, e.empresaColabDesc, j.jefatura
  FROM cotizacion_analisis c
  LEFT JOIN planobra po ON c.itemplan = po.itemplan
  LEFT JOIN central cen ON po.idCentral = cen.idCentral
  LEFT JOIN empresacolab e ON cen.idEmpresaColab = e.idEmpresaColab
  LEFT JOIN jefatura j ON cen.idJefatura = j.idJefatura
 WHERE c.codigo_cluster = COALESCE(?, c.codigo_cluster);
```

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `185`, Padre `224`).
- `RN-FIJ-002`: Baremación y Análisis Económico de Cotizaciones Red Fija / Sisego.