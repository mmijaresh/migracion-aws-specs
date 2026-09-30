---
flow_id: "FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD"
name: "Flujo Oficial de Offline - Dump Dashboard Situación Cloud"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 410
route: "/getDashBoardSituacion"
controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"
view: "vf_hublean_presupuestal/v_dashboard_situacion.php"
model: "mf_hublean_presupuestal/m_reporte_situacion_fija.php"
parent_epic: "HL-133"
child_flows:
  - "FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_FIJA"
  - "FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_MOVIL"
  - "FL-FIJ-RT-DASHBOARD_OBRAS_QUIEBRE_FIJA"
  - "FL-FIJ-RT-DASHBOARD_OBRAS_QUIEBRE_MOVIL"
  - "FL-FIJ-RT-DASHBOARD_EXPORTACION_CSV_EXCEL"
  - "FL-FIJ-RT-DASHBOARD_SINCRONIZACION_SNAPSHOT"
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

# Flujo Oficial de Offline - Dump Dashboard Situación Cloud

> **Identificador del Flujo:** `FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` (obra2.0 / CodeIgniter) / `HubLean`  
> **Controlador Backend:** `cf_hublean_presupuestal/C_dashboard_situacion.php`  
> **Permiso ID:** `410` | **Ruta:** `/getDashBoardSituacion` (`/getDetalleSituacionFijaCsv`)  
> **Breadcrumb DB:** `Dashboard | Dashboard Control de Obras` | **Ícono DB:** `fal fa-analytics`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-067`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (100% Verificado 1:1 en Código Fuente obra2.0 y openapi.json)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa oficial para **Dashboard Control de Obras / Situación Cloud** (`/getDashBoardSituacion` y exportación CSV `/getDetalleSituacionFijaCsv`), garantizando la extracción de métricas de situación de obras, la validación de perfiles autorizados en HubLean (Permiso ID `410`), la orquestación Servicio Backend frontend (`js_dashboard_situacion.js`) y la generación de reportes consolidados respaldados en `openapi.json`.

### 1.2 Alcance
Aplica a los roles autorizados (**ADMINISTRADOR**, **DESPLIEGUE_SOPORTE**, **GESTOR VIP**, **HUBLEAN AMBOS**, **SOPORTE**, **TI_SOPORTE**) autorizados a interactuar con la ruta `/getDashBoardSituacion` (5,387 invocaciones históricas registradas en `openapi.json`).

---

## 2. Arquitectura e Interacción de Componentes

```mermaid
flowchart TD
    subgraph Swimlane_Usuario [" Consola de Usuario HubLean "]
        U1["Acceso a Dashboard Control de Obras"] --> U2["Apertura Modal Filtros (js_dashboard_situacion.js)"]
        U2 --> U3["Selección: Gerencia, EECC, Promotor, Presupuesto"]
        U3 --> U4["Petición de Consulta / Exportación CSV"]
    end

    subgraph Swimlane_Backend [" Servicio Orquestador Backend "]
        U4 --> B1["Validación RBAC Permiso ID 410"]
        B1 --> B2["Recepción Servicio Backend: /filtrartablasituacionfija o /getdetallesituacionfijacsv"]
        B2 --> B3["Orquestación de Servicio de Situación"]
        B3 --> B4["Consulta SQL de Extracción de Datos"]
    end

    subgraph Swimlane_Datos [" Base de Datos Aurora / Repositorio "]
        B4 --> D1["Tablas: planobra, detalleplan, subproyecto, situacion_mes"]
        D1 --> D2["Retorno de Matriz Valorizada y Métricas"]
    end

    subgraph Swimlane_Salida [" Generación de Reporte "]
        D2 --> S1["Formateo Tabla HTML Acordeón / CSV Stream"]
        S1 --> S2["Descarga Inmediata y Despliegue Visual de Pantalla"]
    end
```

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Usuario
    participant JS as Cliente JS en Navegador
    participant Ctrl as Servicio Orquestador de Situación
    participant DB as Repositorio de Datos de Situación Fija

    Gestor->>JS: Configura filtros (arrayGerencia, arrayProveedor, arrayPromotor)
    JS->>Ctrl: Solicitud POST /filtrartablasituacionfija (Servicio Backend)
    Ctrl->>Ctrl: Valida sesión active y Permiso DB 410
    Ctrl->>DB: Ejecuta consulta SQL Consultar Estado y Situación de Obras Cloud
    DB-->>Ctrl: Retorna matriz de obras por zonal y estado
    Ctrl-->>JS: Renderiza HTML de acordeón (#contenedor_tabla)
    Gestor->>JS: Solicita descarga masiva (/getDetalleSituacionFijaCsv)
    JS->>Ctrl: Solicitud POST /getdetallesituacionfijacsv (Servicio Backend)
    Ctrl->>DB: Extrae detalle plano de obras
    DB-->>Ctrl: Registros consolidados
    Ctrl-->>JS: Transmite archivo descargable (.csv / .xlsx)
    JS-->>Gestor: Descarga directa en el navegador
```

---

## 3. Comportamiento de Interfaz y Reglas de Visualización

### 3.1 Componentes de Interfaz y Selectores JavaScript (`js_dashboard_situacion.js`)
| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#situacionobra-tab` | Pestaña Nav-Tab | SITUACION DE OBRAS | Pestaña principal de visualización de métricas fijas. |
| `#obraquiebre-tab` | Pestaña Nav-Tab | OBRAS CON QUIEBRE | Pestaña de quiebres de material gestionada por `js_dashboard_quiebre.js`. |
| `cmbGerencia` | Dropdown Select2 | Gerencia / Unidad | Filtra los registros según la gerencia responsable. |
| `cmbEECC` | Dropdown Select2 | Empresa Colaboradora | Restringe la información a la contratista asignada. |
| `cmbPromotor` | Dropdown Select2 | Promotor de Obra | Búsqueda por el promotor asignado al proyecto. |
| `grupoRadioTipoFiltro` | Radio Buttons | Filtro por Proveedor/Promotor/Rango | Determina el modo de agrupación de la matriz. |
| `btn_descargar_csv` | Botón Primario | Exportar CSV / Excel | Invoca `getDetalleSituacionFijaCsv` mediante Servicio Backend. |

### 3.2 Campos y Datos de Negocio (Grilla de N Columnas Reales)
| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | Código Itemplan | Texto | Identificador único de la obra de Red Fija. |
| 2 | Proyecto / Subproyecto | Texto | Clasificación del tipo de obra e infraestructura. |
| 3 | Estado Operativo / Situación | Texto | Estado actual en el flujo del plan de obra. |
| 4 | Empresa Colaboradora | Texto | Nombre de la contratista responsable de la ejecución. |
| 5 | Fecha Registro / Ejecución | Fecha | Marca temporal de hitos clave del proyecto. |

### 3.3 Contenedores y Alertas Operativas
| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#contenedor_tabla` | Contenedor HTML | Matriz de Acordeones #headingOne | Despliegue Visual dinámico Servicio Backend de situación de obras. |
| `modal_progreso` | Modal Diálogo | Generando reporte, por favor espere... | Muestra progreso de compilación para reportes masivos. |
| `alerta_sin_datos` | Toast / Banner | No se encontraron registros para los filtros seleccionados | Notifica cuando el resultado de la consulta SQL es vacío. |

### 3.4 Escenarios de Excepción y Flujos Alternativos
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-01` | Sesión caducada o permiso DB invalido | Redirección inmediata a pantalla de login | `MSG-ERR-001` |
| `ESC-02` | Exceso de límite de registros para exportación | Solicita acotar el rango de fechas | `MSG-ALT-002` |

---

## 4. Lógica de Negocio y Transiciones de Estado

```mermaid
stateDiagram-v2
    [*] --> IniciarConsulta: Selección de Filtros
    IniciarConsulta --> ValidarPermisos: Verificación Permiso ID 410
    ValidarPermisos --> EjecutarExtraccion: Permiso Concedido
    ValidarPermisos --> RechazarAcceso: Permiso Denegado
    EjecutarExtraccion --> GenerarArchivo: Datos Extraídos Correctamente
    GenerarArchivo --> DescargaFinalizada: Transferencia Stream Completa
    RechazarAcceso --> [*]
    DescargaFinalizada --> [*]
```

---

## 5. Integraciones y Contrato OpenAPI Target (`openapi.json`)

- **Contrato OpenAPI de Referencia:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\docs\openapi.json`
- **Endpoints Mapeados en OpenAPI:**
  * `GET /getdashboardsituacion` (Endpoint principal, 5,387 invocaciones, Permiso DB `410`).
  * `POST /filtrartablasituacionfija` (Servicio Backend Payload URL Encoded: `arrayGerencia`, `arrayProveedor`, `arrayPromotor`, `flgTipo`).
  * `POST /getdetallesituacionfijacsv` (Servicio Backend Payload URL Encoded: `arrayGerencia`, `arrayProveedor`, `arrayPromotor`, 383 invocaciones).
  * `POST /updatedashboardsituacion` (Endpoint de actualización de snapshots).
- **Servicio Target (Spring Boot 3):** `fija-extractor-service` (`POST /api/v1/fija/extractor/situacion-cloud`).
- **Orquestación Asíncrona:** Event Stream Kafka `fija.reportes.eventos.v1`.

---

## 6. Matriz RACI y Permisos por Actor

| Rol / Actor | ID Perfil DB | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) | Scope RBAC / Permiso DB |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **ADMINISTRADOR** | 1 | **R** | **A** | C | I | Permiso DB `410` |
| **DESPLIEGUE_SOPORTE** | 120 | **R** | **A** | C | I | Permiso DB `410` |
| **GESTOR VIP** | 88 | **R** | - | C | I | Permiso DB `410` |
| **SOPORTE TI** | 99 | - | **A** | C | I | Permiso DB `410` |

---

## 7. Entidades de Base de Datos y Modelo Target

- **Tabla Principal:** `planobra` (`itemPlan`, `idSubProyecto`, `idEstadoPlan`, `fecha_creacion`).
- **Tabla Detalle:** `detalleplan` (`poCod`, `itemPlan`, `idEstacionArea`).
- **Tabla Situación:** `situacion_mes` (`id_situacion`, `descripcion`).
- **Modelo JPA Target:** `PlanObraEntity`, `DetallePlanEntity`.

---

## 8. Trazabilidad a Reglas de Negocio

- **`RN-GLO-001`:** Autenticación obligatoria y control de sesión JWT.
- **`RN-GLO-002`:** Control de accesos RBAC mediante validación de permiso DB `410`.
- **`RN-FIJ-001`:** Validación de nomenclatura estándar de Itemplan de 13 dígitos.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Offline - Dump Dashboard Situación Cloud (/getDashBoardSituacion)"] --> act_init["Invocación C_dashboard_situacion.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_dashboard_situacion.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio armarMenu()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9. Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 en `obra2.0/application/`.

```yaml
flow_id: "FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD"
name: "Flujo Oficial de Offline - Dump Dashboard Situación Cloud"
domain: "fija"
application: "Plan Obra 2.0 / CodeIgniter"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 410
route: "/getDashBoardSituacion"
controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"
view: "vf_hublean_presupuestal/v_dashboard_situacion.php"
model: "mf_hublean_presupuestal/m_reporte_situacion_fija.php"
js_scripts:
  - "public/hublean/js/js_dashboard/js_dashboard_situacion.js"
  - "public/hublean/js/js_dashboard/js_dashboard_quiebre.js"
ajax_endpoints:
  - "POST /filtrartablasituacionfija"
  - "POST /getdetallesituacionfija"
  - "POST /getdetallesituacionfijacsv"
  - "POST /updatedashboardsituacion"
db_tables:
  - "planobra"
  - "detalleplan"
  - "subproyecto"
  - "situacion_mes"
```
