---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REEMBOLSO_LICENCIA"
name: "Gestion Integral Reembolso Licencia"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralreembolsolicencia"
controller: "controllers/cf_certificacion/C_reembolso_licencia.php"
view: "vf_certificacion/v_reembolso_licencia.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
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
# Gestion Integral Reembolso Licencia

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REEMBOLSO_LICENCIA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_certificacion/C_reembolso_licencia.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralreembolsolicencia`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Gestion Integral Reembolso Licencia** (`/gestionintegralreembolsolicencia`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_certificacion/C_reembolso_licencia.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralreembolsolicencia` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralreembolsolicencia)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_certificacion/C_reembolso_licencia.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_certificacion/v_reembolso_licencia.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Reembolso Licencia"] --> B["Cargar Filtros: Gerencia, Proyecto, Subproyecto, Estado Reembolso e Itemplan"]
    B --> C["Ejecutar Consulta de Registros de Reembolso"]
    C --> D["Desplegar Grilla Principal de Reembolsos"]

    D --> E{"Seleccionar Accion Operativa en Grilla"}

    E -- "Ver Entidades y Comprobantes" --> F["Abrir Modal Entidades y Comprobantes"]
    F --> G["Inspeccionar Proveedor, RUC, Comprobante y Montos Neto/TDP"]
    G --> H{"¿Operador Autorizado para Aprobacion/Ratificacion?"}
    
    H -- "Aprobar / Ratificar Reembolso" --> I["Otorgar Visto Bueno (Gerente / Director)"]
    I --> J["Actualizar Estado de Reembolso e Integracion Presupuestal PEP"]
    J --> D

    H -- "Rechazar Solicitud" --> K["Seleccionar Motivo de Rechazo e Ingresar Sustentacion"]
    K --> L["Registrar Rechazo en Historial Reembolso"]
    L --> D

    E -- "Descargar Detalle Excel" --> M["Generar y Exportar Matriz Consolidada de Reembolsos Consolidado Excel Consolidado Excel Consolidado Excel Consolidado Excel Consolidado Excel Excel Consolidado"]
    M --> Z["🔴 Fin del Proceso"]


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

    U->>FE: 1. Navega a /gestionintegralreembolsolicencia e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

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

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_certificacion/C_reembolso_licencia.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| `bolsa_pep` | Consultar Registros / Actualizar Registros | `id, pep1, idSubProyecto, idEstacion` | Tabla física de `gics_sisego_db` asociada al flujo |
| `sap_detalle` | Consultar Registros / Actualizar Registros | `pep1, monto_inicial, monto_temporal, monto_real` | Tabla física de `gics_sisego_db` asociada al flujo |

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralreembolsolicencia)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Dominio:** Fija  
> **Módulo:** Gestión Integral / Certificación  
> **Ruta URL:** `http://po.localhost/obra2.0/getBandejaReembolsoLicencia`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_certificacion/C_reembolso_licencia.php`  
> - Vista: `obra2.0/application/views/vf_certificacion/v_reembolso_licencia.php`  
> - Modelos: `obra2.0/application/models/mf_certificacion/m_bandeja_certi_reembolso.php`, `obra2.0/application/models/mf_reembolso/M_rel_itemplan_estacion_licencia_det_reembolso.php`  
> **Permisos DB:** Permiso Padre `ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL` / Permiso Hijo `400` / Módulo Paquetizado

---
#### 9.9.1 Descripcion General del Proceso

La **Bandeja de Reembolso de Licencia** es el componente de control financiero y liquidación presupuestal encargado de gestionar las solicitudes de reembolso de pagos de licencias municipales, permisos gubernamentales y derechos de vía asumidos por las empresas colaboradoras (EECC). Permite a los gestores de certificación, gerentes y directores auditar los expedientes de reembolso, validar comprobantes de pago (facturas, boletas, comprobantes), ratificar la aprobación presupuestal (Visto Bueno de Gerente / Director) y gestionar los estados de emisión de reembolso e integración con PEPs SAP.

---
#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Reembolso Licencia"] --> B["Cargar Filtros: Gerencia, Proyecto, Subproyecto, Estado Reembolso e Itemplan"]
    B --> C["Ejecutar Consulta de Registros de Reembolso"]
    C --> D["Desplegar Grilla Principal de Reembolsos"]

    D --> E{"Seleccionar Accion Operativa en Grilla"}

    E -- "Ver Entidades y Comprobantes" --> F["Abrir Modal Entidades y Comprobantes"]
    F --> G["Inspeccionar Proveedor, RUC, Comprobante y Montos Neto/TDP"]
    G --> H{"¿Operador Autorizado para Aprobacion/Ratificacion?"}
    
    H -- "Aprobar / Ratificar Reembolso" --> I["Otorgar Visto Bueno (Gerente / Director)"]
    I --> J["Actualizar Estado de Reembolso e Integracion Presupuestal PEP"]
    J --> D

    H -- "Rechazar Solicitud" --> K["Seleccionar Motivo de Rechazo e Ingresar Sustentacion"]
    K --> L["Registrar Rechazo en Historial Reembolso"]
    L --> D

    E -- "Descargar Detalle Excel" --> M["Generar y Exportar Matriz Consolidada de Reembolsos Consolidado Excel Consolidado Excel Consolidado Excel Consolidado Excel Consolidado Excel Excel Consolidado"]
    M --> Z["🔴 Fin del Proceso"]
```

---
#### 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Filtros de Búsqueda y Control
- **Gerencia:** Selector desplegable de gerencias operativas (`selectGerencia`).
- **Proyecto:** Selector dinámico de proyectos de reembolso (`selectProyecto`).
- **Subproyecto:** Selector en cascada según el proyecto seleccionado (`selectSubProyecto`).
- **Estado Reembolso:** Combo desplegable con estados del flujo de reembolso (Pendiente, Validado N1, Aprobado Gerente, Aprobado Director, Rechazado, Pagado).
- **Itemplan:** Búsqueda directa por código de obra.

### 3.2. Estructura de la Grilla y Consolidado de Datos (27 Campos Clave)
- **Datos de Obra:** Itemplan, Código Solicitud Reembolso, Estado Plan, Fecha Validación N1, Gerencia, Promotor, Proyecto, Subproyecto, Zonal, EECC.
- **Datos de Comprobante y Entidad:** Entidad, Distrito, Nombre de Entidad (Proveedor), RUC, Tipo Comprobante, Nro Voucher / Fecha Depósito, Fecha Emisión.
- **Montos Financieros:** Monto Total EECC, Monto TDP, Monto Neto, Detracción.
- **Aprobaciones y Trazabilidad:** Visto Bueno Gerente, Visto Bueno Director, Descarga Comprobante, Estado de Emisión, PEP1, PEP2, Presupuesto Disponible y Disponible Proyectado.

### 3.3. Modales de Gestión Operativa
- **Modal Entidades:** Muestra el detalle tabulado de entidades reguladoras o municipales vinculadas, montos desglosados y enlaces directos para la descarga de comprobantes digitalizados en repositorios adjuntos.
- **Modal Motivo Rechazo:** Permite seleccionar motivos estandarizados de rechazo (inconsistencia en voucher, RUC no habido, exceso de presupuesto, comprobante ilegible) registrando la traza en `tbl_historial_reembolso_rechazo`.
- **Descarga de Reportes:** Exportación completa del consolidado presupuestal y contable en formato Excel (`downloadReembolsoReport`).

#### 9.9.7 Desensamblado Exhaustivo de Parámetros POST, Consultas SQL y Logs de Auditoría
- **Controlador Principal Backend:** `cf_certificacion/C_reembolso_licencia.php`
- **Parámetros POST / Entrada:** `codigo_cluster` / `itemplan`, `idCentral`, `distrito`, `estado`, `observacion`, `id_usuario`.
- **Tablas BD Modificadas:** `planobra`, `planobra_cluster`, `cotizacion_validar`, `log_cotizacion_ind`, `log_sigoplus`.
- **Lógica Transaccional:** Ejecución de `$this->db->trans_begin()`, actualización atómica de banderas de estado (`estado`, `flg_validacion`), registro de trazabilidad en `log_cotizacion_ind` y emisión de logs de integración en `log_sigoplus` previo a `$this->db->trans_commit()`.
