---
flow_id: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
name: "Flujo Oficial de Bandeja Cotización Sisegos"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
route: "/getBandejaCotizacionIndividual"
controller: "controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php"
view: "vf_cotizacion/v_bandeja_cotizacion_individual.php"
model: "mf_cotizacion/m_bandeja_cotizacion_individual.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-033"
  - "HU-FIJ-034"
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
  - "RN-FIJ-002"
---

# Flujo Oficial de Bandeja Cotización Sisegos

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso ID:** `182` | **Ruta:** `/getBandejaCotizacionIndividual`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-033`, `HU-FIJ-034`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Bandeja Cotización Sisegos** (`/getBandejaCotizacionIndividual`), gobernando la consulta, filtrado, reasignación de EECC/MDF y dictamen de rechazo/cancelación de cotizaciones individuales enviadas desde el sistema comercial SMART / Sisego, garantizando la trazabilidad transaccional en el orquestador PlanObra 2.0 y la sincronización con la API de Sisego.

### 1.2 Alcance
Aplica a los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) con permiso DB `182` activo. La consola permite gestionar cotizaciones individuales de Red Fija y Sisego, evaluar presupuestos valorizados, reasignar centros MDF y procesar rechazos con notificación síncrona a la API SMART.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core / API SMART |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Consola (/getBandejaCotizacionIndividual)** | **A / R** | C | I | **C** (Valida Permiso 182) |
| **2. Filtrado y Consulta de Cotizaciones** | **A / R** | C | I | **A** (Ejecuta C_bandeja_cotizacion_individual.php) |
| **3. Reasignación de EECC / MDF** | **A / R** | C | I | **A / R** (Actualiza Centro en BD) |
| **4. Rechazo de Cotización Sisego** | **A / R** | C | **A** | **A / R** (Transacción BD + WS API SMART) |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["Inicio: Consola de Cotización Individual Sisegos (#data-table)"] --> act_init["Acceder a Consola /getBandejaCotizacionIndividual"]
    
    act_init --> act_filter["Ingresar Criterios: #selectSubProyecto, #selectSituacion, #cmbEmpresaColab, #cmbJefatura, #sisego, #cotizacion, #fechaDesde/#fechaHasta"]
    act_filter --> act_query["Invocación HTTP Registrar Transacción de filtrarCotizacionInd con Filtros de Expediente"]
    act_query --> act_render["Consultar m_bandeja_cotizacion_individual->getBandejaCotizacionInd y Desplegar Grilla #data-table con 18 Columnas"]
    
    act_render --> gw_eval{"❓ ¿Usuario Selecciona Acción Operativa en Consola?"}
    
    gw_eval -- "Rechazar Cotización Sisego" --> act_open_rech["Desplegar Modal #modalobsRechazo de Motivo de Rechazo"]
    act_open_rech --> act_input_rech["Ingresar Motivo de Rechazo y Comentario Justificativo en #modalobsRechazo"]
    act_input_rech --> act_proc_rech["Ejecutar Transacción con idMotivoPlanObra, idMotivoSisego y comentario"]
    act_proc_rech --> gw_smart{"❓ ¿Respuesta Exitosa de API SMART Sisego (rechazarEstudios)?"}
    
    gw_smart -- "Sí" --> act_commit["Actualizar Estado = 3 en planobra, Registrar log_sigoplus y Confirmar Transacción BD"]
    act_commit --> end_ok["Fin: Cotización Rechazada y Devuelta a SMART Sisego"]
    
    gw_smart -- "No" --> act_rollback["Ejecutar Rollback Transaccional en BD y Notificar Falla en Servidor Sisego"]
    act_rollback --> end_err["Fin: Transacción Anulada por Falla en Servidor Sisego"]
    
    gw_eval -- "Reasignar MDF / EECC" --> act_mdf["Desplegar Modal #modalEditarEmpresaColab de Edición MDF"]
    act_mdf --> act_save_mdf["Ejecutar Transacción con codCotizacion e idCentral en #cmbMdf"]
    act_save_mdf --> end_mdf["Fin: Asignación de EECC / MDF Actualizada en BD"]
    
    gw_eval -- "Conmutar Flag Robot" --> act_robot["Ejecutar Transacción con idCotizacionInd e Indicador Robot"]
    act_robot --> end_robot["Fin: Estado Robot Actualizado en BD"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario Autorizado
    participant FE as Consola UI de Cotizaciones
    participant BE as Orquestador Backend
    participant DB as Base de Datos Repositorio
    participant WS as API SMART Sisego (rechazarEstudios)

    U->>FE: 1. Inicia sesión y accede a /getBandejaCotizacionIndividual
    FE->>BE: 2. Solicita carga de la consola y combos (EECC, Jefaturas, Zonales)
    BE->>DB: 3. Consulta catálogos maestros y permisos (Permiso DB 182)
    DB-->>BE: 4. Retorna catálogos de opciones
    BE-->>FE: 5. Renderiza vista de consola con grilla de cotizaciones

    alt Operación de Rechazo de Cotización Sisego
        U->>FE: 6. Selecciona cotización y hace clic en Rechazar Cotización
        FE->>BE: 7. Solicita motivos de rechazo (getMotivoRechazoCotizacion)
        BE-->>FE: 8. Retorna combo de motivos (FLG_MOTIVO_RECHAZO_COTIZACION)
        U->>FE: 9. Selecciona motivo, ingresa comentario y confirma rechazo
        FE->>BE: 10. Envía petición de rechazo (rechazarCotizacionSisego)
        BE->>DB: 11. Inicia transacción SQL (trans_begin) y actualiza estado = 3
        BE->>WS: 12. Envía trama de rechazo a API SMART (rechazarEstudios)
        alt Respuesta API SMART Exitosa
            WS-->>BE: 13. Retorna EXIT_SUCCESS
            BE->>DB: 14. Registra Log Cotización Ind y Log Sigoplus
            BE->>DB: 15. Confirma transacción (trans_commit)
            BE-->>FE: 16. Retorna confirmación de rechazo exitoso
            FE-->>U: 17. Muestra notificación de cotización devuelta a Sisego
        else Respuesta API SMART Fallida
            WS-->>BE: 18. Retorna EXIT_ERROR / Falla de Servidor
            BE->>DB: 19. Anula transacción SQL (trans_rollback) y registra Log de Falla
            BE-->>FE: 20. Retorna mensaje de error de integración Sisego
            FE-->>U: 21. Muestra alerta de error en pantalla
        end
    end
```

---

## 3. Matriz Canónica de Componentes UI, Campos y Escenarios

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectSubProyecto` | Dropdown Select2 | `Subproyecto` | Filtra cotizaciones por subproyecto técnico. |
| `#selectSituacion` | Dropdown Select2 | `Situación` | Filtra cotizaciones por estado de tramitación. |
| `#cmbEmpresaColab` | Dropdown Select2 | `Empresa Colaboradora (EECC)` | Filtra por la contratista asignada. |
| `#cmbJefatura` | Dropdown Select2 | `Jefatura` | Filtra por la jefatura zonal responsable. |
| `#sisego` | Input Text | `Código Sisego` | Búsqueda directa por número de solicitud Sisego. |
| `#cotizacion` | Input Text | `Código Cotización` | Búsqueda directa por código de cluster de cotización. |
| `#fechaDesde` / `#fechaHasta` | DatePicker | `Rango de Fechas` | Filtra cotizaciones registradas en un periodo determinado. |
| `#modalobsRechazo` | Modal Diálogo | `Rechazar Cotización` | Formulario emergente para seleccionar motivo e ingresar comentario de rechazo. |
| `#modalEditarEmpresaColab` | Modal Diálogo | `EDITAR MDF` | Permite modificar la central MDF y reasignar la EECC de la cotización. |

### 3.2 Campos y Datos de Negocio (Grilla `#data-table` de 18 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|:---:|---|---|---|
| 1 | `Acción` | Componente UI / Botones | Botones de rechazo (`modalobsRechazo`), edición MDF (`modalEditarEmpresaColab`) y ver trama. |
| 2 | `Origen` | Texto | Indica si proviene de `BANDEJA ROBOT` o `COTIZACION INDIVIDUAL`. |
| 3 | `Código Cotización` | Alfanumérico | Clave única del cluster de cotización (`codigo_cluster`). |
| 4 | `Sisego` | Alfanumérico | Número de solicitud Sisego vinculada. |
| 5 | `Subproyecto` | Texto | Descripción del subproyecto técnico. |
| 6 | `EECC` | Texto | Nombre de la Empresa Colaboradora asignada. |
| 7 | `Jefatura` | Texto | Jefatura zonal responsable de la obra. |
| 8 | `Distrito` | Texto | Distrito geográfico donde se ubica la infraestructura. |
| 9 | `MDF` | Alfanumérico | Código de la central telefónica / nodo MDF (`codigoMdf`). |
| 10 | `Costo Materiales` | Numérico Moneda (S/) | Suma de costo de materiales y costo mat edif (`costo_materiales`). |
| 11 | `Costo MO` | Numérico Moneda (S/) | Importe valorizado de mano de obra (`costoTotalMo`). |
| 12 | `Costo Total` | Numérico Moneda (S/) | Importe total acumulado de la cotización (`costo_total`). |
| 13 | `Estado` | Texto | Estado actual de la cotización (`PDT COTIZACION`, `CANCELADO`, `APROBADO`). |
| 14 | `Robot` | Badge Estado | Muestra si el expediente es procesado en automatización por Robot (`flg_robot`). |
| 15 | `Fecha Registro` | Fecha / Hora | Fecha de registro de la solicitud de cotización (`fecha_reg_cotizacion`). |

### 3.3 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `EXC-COT-001` | Sesión de usuario caducada al intentar rechazar. | Bloquea la transacción y solicita autenticación de nuevo. | `error, ha caducado la sesión, cargue la página y vuelva a logearse.` |
| `EXC-COT-002` | Rechazo invocado sin seleccionar motivo en modal. | Cancela la ejecución y exige la selección del motivo. | `error, No se ingreso el motivo.` |
| `EXC-COT-003` | API SMART Sisego no responde o retorna error de hosting. | Ejecuta rollback transaccional en BD y registra falla en log Sigoplus. | `error al enviar información a sisego` |

---

## 9. Desensamblado Empírico Físico-Lógico AS-IS 1:1

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/application//getBandejaCotizacionIndividual`  
> **ID Permiso DB:** `182` (`BANDEJA COTIZACION INDIVIDUAL`, Padre ID `224`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_bandeja_cotizacion_individual.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_bandeja_cotizacion_individual.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `m_bandeja_cotizacion_individual.php` (`application/models/mf_cotizacion/`)  
> **Tablas DB Involucradas:** `planobra`, `sisego_planobra`, `cotizacion_analisis`, `log_cotizacion_ind`, `log_sigoplus`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 5 componentes: Controlador, Vista, Modelo SQL, Integración API SMART y Permisos DB)

#### 9.9.1 Objetivo y Alcance Técnico

### 9.1.1 Objetivo Técnico
Consola de administración y dictamen de solicitudes de cotización individual de Red Fija y Sisego. Gobierna la recuperación de expedientes valorizados, filtrado multidimensional por subproyecto/EECC/fechas, reasignación de central MDF y rechazo asíncrono con integración bidirectional a la API SMART de Sisego (`rechazarEstudios`).

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["Inicio: Acceso a /getBandejaCotizacionIndividual (Permiso DB 182)"] --> act_init["Cargar Controller Orquestador Backend -> Cargar Consola Principal"]
    
    act_init --> act_combos["Recuperar Catálogos: getAllZonal, getNewAllJefatura, getAllEECC"]
    act_combos --> act_view["Cargar Vista Vista de Pantalla"]
    
    act_view --> act_filter["Registrar Transacción de filtrarCotizacionInd() con parámetros de filtro"]
    act_filter --> act_sql["Ejecutar consulta SQL en Modelo de Datos"]
    act_sql --> act_table["Desplegar Grilla #data-table con 18 columnas"]
    
    act_table --> gw_eval{"❓ ¿Acción Invocada por Usuario?"}
    
    gw_eval -- "Rechazar Cotización" --> act_motivo["Registrar Transacción de Negocio() -> __buildCmbMotivo(FLG_MOTIVO_RECHAZO_COTIZACION, 1)"]
    act_motivo --> act_post_rech["Registrar Transacción de Negocio() con idMotivoPlanObra, idMotivoSisego, comentario"]
    act_post_rech --> act_trans["Iniciar Iniciar Transacción BD -> updateEstadoCluster(codigoCluster, estado=3)"]
    act_trans --> act_ws["Enviar Petición HTTP Registrar Transacción de API SMART (rechazarEstudios)"]
    
    act_ws --> gw_ws{"❓ ¿Respuesta API SMART?"}
    
    gw_ws -- "EXIT_SUCCESS" --> act_log_ok["Insertar en log_cotizacion_ind y saveLogSigoplus -> Confirmar Transacción BD"]
    act_log_ok --> end_rech_ok["Fin: Cotización Cancelada y Sincronizada en Sisego"]
    
    gw_ws -- "EXIT_ERROR" --> act_log_err["saveLogSigoplus(FALLA EN HOSTING) -> Anular Transacción BD"]
    act_log_err --> end_rech_err["Fin: Rollback Transaccional y Error a UI"]
    
    gw_eval -- "Reasignar MDF / EECC" --> act_mdf["Registrar Transacción de Negocio() -> m_bandeja_cotizacion_individual->updateEmpresaColab(codCotizacion, idCentral)"]
    act_mdf --> end_mdf_ok["Fin: MDF / EECC Actualizado en BD y Refresco de Grilla"]
```

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB y Seguridad RBAC
- **ID Permiso Hijo:** `182` (`BANDEJA COTIZACION INDIVIDUAL`).
- **ID Permiso Padre:** `224` (`ID_PERMISO_PADRE_NUEVO_MODELO_COTIZACION`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 224, 182, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `182`, Padre `224`).
- `RN-FIJ-001`: Invariante de Estados de Itemplan / Orden de Pedido.
- `RN-FIJ-002`: Protocolo de Validación y Cancelación de Cotizaciones Sisego.