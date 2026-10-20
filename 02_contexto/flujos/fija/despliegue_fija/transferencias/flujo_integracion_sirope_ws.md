---
flow_id: "FL-FIJ-RT-FLUJO_INTEGRACION_SIROPE_WS"
name: "Flujo Integracion Sirope Ws"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/flujointegracionsiropews"
controller: "controllers/cf_servicios/C_integracion_sirope.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_servicios/M_integracion_sirope.php"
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
# Flujo Integracion Sirope Ws

> **Identificador del Flujo:** `FL-FIJ-RT-FLUJO_INTEGRACION_SIROPE_WS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_servicios/C_integracion_sirope.php`  
> **Permiso ID:** `100` | **Ruta:** `/flujointegracionsiropews`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Integracion Sirope Ws** (`/flujointegracionsiropews`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_servicios/C_integracion_sirope.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/flujointegracionsiropews` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/flujointegracionsiropews)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_servicios/C_integracion_sirope.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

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
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Acceder a la Consola Principal del Módulo"]
    
    act_init --> act_filter["Ingresar Criterios de Selección y Filtros de Búsqueda"]
    act_filter --> act_query["Consultar Registros en Repositorio de Datos"]
    act_query --> act_render["Desplegar Grilla Tabulada de Expedientes"]
    
    act_render --> gw_eval{"❓ ¿Usuario Selecciona Acción Operativa en Consola?"}
    
    gw_eval -- "Procesar / Confirmar Solicitud" --> act_proc["Ejecutar procesarRegistro en Pantalla"]
    act_proc --> act_ok["Actualizar Estado de Tramitación y Confirmar Transacción BD"]
    act_ok --> end_ok["🔴 Transacción Completada y Registrada"]
    
    gw_eval -- "Rechazar / Observar Expediente" --> act_rej["Ingresar Motivo de Rechazo en Modal"]
    act_rej --> act_err["Registrar Notificación de Observación"]
    act_err --> end_rej["🔴 Expediente Rechazado o Devuelto"]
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

    U->>FE: 1. Navega a /flujointegracionsiropews e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_servicios/C_integracion_sirope.php` y modelo `mf_servicios/M_integracion_sirope.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

### Consultas SQL Específicas del Proceso:
```sql
Consultar Registros 
    po.itemplan, 
    po.idSubProyecto, 
    po.idEmpresaColab, 
    po.paquetizado_fg, 
    c.jefatura AS jefatura_central,
    COALESCE(jse1.idJefatura, jse2.idJefatura) AS idJefatura 
FROM planobra po 
LEFT JOIN pqt_central c ON po.idCentral = c.idCentral 
LEFT JOIN jefatura_sap jsap1 ON c.jefatura = jsap1.descripcion 
LEFT JOIN jefatura_sap_x_empresacolab jse1 
    ON jse1.idJefatura = jsap1.idJefatura AND jse1.idEmpresaColab = po.idEmpresaColab 
LEFT JOIN jefatura_sap jsap2 ON po.idZonal = jsap2.idZonal 
LEFT JOIN jefatura_sap_x_empresacolab jse2 
    ON jse2.idJefatura = jsap2.idJefatura AND jse2.idEmpresaColab = po.idEmpresaColab 
WHERE po.itemplan = ?;
```

```sql
Inscribir Registro INTO log_trama_sirope (
    itemplan,
    codigo_ot,
    trama_enviada,
    trama_recibida,
    estado_respuesta,
    fecha_registro
) VALUES (?, ?, ?, ?, ?, Fecha y Hora Actual);
```

```sql
Inscribir Registro INTO sirope_ot (
    itemplan,
    codigo_ot,
    estado_sirope,
    fecha_registro
) VALUES (?, ?, 1, Fecha y Hora Actual)
ON DUPLICATE KEY Actualizar Registros 
    estado_sirope = VALUES(estado_sirope),
    fecha_registro = Fecha y Hora Actual;
```


---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/flujointegracionsiropews)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Flujo Maestro Padre:** [`feature/flujo_solicitud_oc_atencion_global.md`](flujo_solicitud_oc_atencion_global.md)  
> **Flujo de Origen Invocador:** [`feature/flujo_solicitud_oc_capex_creacion.md`](flujo_solicitud_oc_capex_creacion.md)  
> **Identificador de Integración:** `FLUJO-FIJ-SIROPE`  
> **Modelo Principal Backend:** `application/models/mf_servicios/M_integracion_sirope.php`  
> **Controlador Inbound / WSDL:** `application/controllers/cf_servicios/c_integracion_sirope_envio_materiales.php` (`POST /sendlmcm`)  
> **Controlador de Carga Masiva:** `application/controllers/cf_sirope/c_carga_sirope.php` (`GET /upsirope`)  
> **Tablas Afines:** `log_trama_sirope`, `log_tramas_sirope_filter`, `sirope_ot`, `sirope_orden_trabajo`, `planobra_po_material_x_sirope`  
> **Dominio:** Red Fija (`fija`)  

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.1 Alcance, Propósito y Valor Operativo de la Integración SIROPE

El módulo de **Integración SIROPE (Sistema de Redes Ópticas y Planta Externa)** actúa como la plataforma central de sincronización topológica entre el orquestador **HubLean (PlanObra 2.0)** y la infraestructura óptica de **Telefónica del Perú**.

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.1.1 Funciones Principales:
1. **Alta y Creación Desatendida de OT (`operacion = 'PROJECT'`):** Emisión automática de la Orden de Trabajo (OT) de Fibra Óptica (`FO`), Coaxial (`COAX`) o Acometida (`AC`) cuando una Orden de Compra (OC) es aprobada y **ATENDIDA** en la Atención Masiva.
2. **Actualización de Topología Óptica (`operacion = 'Actualizar Registros_DATABASE'`):** Registro e inyección de infraestructura en nodos B2B y proyectos de Crecimiento Vertical (Edificios FTTH).
3. **Envío de Lista de Materiales (`POST /sendlmcm`):** Transmisión síncrona de listas de materiales (LMM) de las Pos para validación y reserva en los almacenes de planta externa.
4. **Validación de Estados de Cierre Técnico (Estados 1 al 4):** Control técnico estricto previo a la liquidación económica y certificación.

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.2 Definición Protocolar, Endpoints y Métodos de Envío

| Tipo de Tráfico | Protocolo / Formato | Endpoint Target / Método | Clase Invocadora | Descripción / Uso |
|---|---|---|---|---|
| **Outbound (HubLean $\rightarrow$ SIROPE)** | Web Service SOAP / WSDL (NuSOAP Client) | `config_item('sirope_ws_url')` (`execWs`) | `M_integracion_sirope.php` | Envío de alta de OT y actualización de topología óptica. |
| **Inbound (SIROPE $\rightarrow$ HubLean)** | WSDL NuSOAP Server / Respuesta Backend Payload | `POST /sendlmcm` | `c_integracion_sirope_envio_materiales.php` | Recepción de listas de materiales y confirmación de reserva. |
| **Carga Masiva UI** | HTTP Registrar Transacción de Negocio Excel | `GET /upsirope` (`v_carga_sirope`) | `c_carga_sirope.php` | Consola de carga manual de tramas y concialación de OTs SIROPE. |

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.3 Estrategia de Estructura de Datos (Payloads Request / Response)

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.3.1 Payload de Salida Respuesta Backend/XML (`execWs` - Alta de OT en SIROPE)

Al atender la Orden de Compra en el método `atencionSolicitudesCapexCreacion()`, HubLean despacha el siguiente payload estructural hacia SIROPE:

```json
{
  "header": {
    "sistemaOrigen": "PlanObra 2.0 (HubLean)",
    "timestamp": "2026-09-24 22:20:00",
    "usuarioOperador": "ORDEN COMPRA ATENDIDA"
  },
  "body": {
    "itemplan": "26-08-073",
    "codigoOT": "26-08-073FO",
    "fechaInicio": "2026-09-24",
    "fechaFin": "2026-10-01",
    "tipoOperacion": "PROJECT",
    "idSubProyecto": 563,
    "idEmpresaColab": 6,
    "jefatura": "LIMA NORTE",
    "idZonal": 8
  }
}
```

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.3.2 Payload de Respuesta de SIROPE (Response 200 OK)

```json
{
  "codRespuesta": "0",
  "msjRespuesta": "Orden de Trabajo (OT) creada exitosamente en el inventario SIROPE",
  "idOtSirope": "SIR-2026-99042",
  "estadoOt": "CREADO",
  "fechaRegistro": "2026-09-24 22:20:01"
}
```

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.3.3 Payload Inbound de Lista de Materiales (`POST /sendlmcm`)

```json
{
  "itemplan": "26-08-073",
  "codigoPo": "PO-2026-10293",
  "valeReserva": "VR-9902341",
  "idEstacion": 5,
  "idJefatura": 12,
  "materiales": [
    {
      "idMaterial": "5000025716",
      "tipoMaterial": "FO",
      "costoMaterial": 45.50,
      "cantidad": 120
    },
    {
      "idMaterial": "5000023732",
      "tipoMaterial": "HERRAJE",
      "costoMaterial": 15.20,
      "cantidad": 30
    }
  ]
}
```

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.4 Diagrama de Secuencia de Integración E2E (Humano Entendible)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Humano / Bot RPA
    participant AT as C_registro_oc_solicitud_masivo.php
    participant SIR as M_integracion_sirope.php
    participant WS as Web Service SIROPE (SOAP / WSDL)
    participant DB as gics_sisego_db (log_trama_sirope / sirope_ot)

    U->>AT: 1. Asigna Orden de Compra (#preLoadFile -> /saPoMoOCMas)
    AT->>AT: 2. Verifica idSubProyecto en (653, 658, 13, 693, 664, 51...)
    AT->>SIR: 3. Invoca execWs(itemplan, codigoOT, fechaInicio, fechaFin, 'PROJECT')
    SIR->>SIR: 4. Construye payload con metadata de Central y Jefatura (getDetailsItemplanSirope)
    SIR->>WS: 5. Despacha Petición HTTP WSDL/SOAP a SIROPE
    WS-->>SIR: 6. Retorna confirmación Respuesta Backend { codRespuesta: 0, idOtSirope: 'SIR-99042' }
    SIR->>DB: 7. Inyecta log inmutable en log_trama_sirope y actualiza sirope_ot (estado_sirope = 1)
    SIR-->>AT: 8. Retorna EXIT_SUCCESS y prosigue la derivación de estado de obra
```

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.5 Máquina de Estados Técnicos SIROPE (Estados 1 al 4)

Para que una obra pase a liquidación física y certificación, la OT SIROPE debe transicionar a través de los siguientes 4 estados:

| Estado SIROPE | Denominación Técnica | Descripción y Criterio de Aceptación | Bloquea Certificación |
|---|---|---|---|
| **Estado 1** | `CREADO / ASIGNADO` | OT emitida por `execWs('PROJECT')` registrada en el inventario. | 🔴 SÍ (Pendiente de Obra) |
| **Estado 2** | `EN EJECUCION` | Cuadrilla de la contrata recepciona la OT en app móvil de campo. | 🔴 SÍ (Obra en Proceso) |
| **Estado 3** | `TENSIÓN Y EMPALME` | Tendido de cable óptico y empalmes en CTO concluidos en campo. | 🟡 PARCIAL (`RN-FIJ-013`) |
| **Estado 4** | `POWER OPTIC CONFORME` | Medición de potencia óptica y reflectometría (OTDR) conforme. | 🟢 NO (Habilitado para Certificación) |

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.6 Consultas SQL Completa del Subflujo SIROPE

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.6.1 Obtención de Metadata de Itemplan, Central y Jefatura SAP
```sql
Consultar Registros 
    po.itemplan, 
    po.idSubProyecto, 
    po.idEmpresaColab, 
    po.paquetizado_fg, 
    c.jefatura AS jefatura_central,
    COALESCE(jse1.idJefatura, jse2.idJefatura) AS idJefatura 
FROM planobra po 
LEFT JOIN pqt_central c ON po.idCentral = c.idCentral 
LEFT JOIN jefatura_sap jsap1 ON c.jefatura = jsap1.descripcion 
LEFT JOIN jefatura_sap_x_empresacolab jse1 
    ON jse1.idJefatura = jsap1.idJefatura AND jse1.idEmpresaColab = po.idEmpresaColab 
LEFT JOIN jefatura_sap jsap2 ON po.idZonal = jsap2.idZonal 
LEFT JOIN jefatura_sap_x_empresacolab jse2 
    ON jse2.idJefatura = jsap2.idJefatura AND jse2.idEmpresaColab = po.idEmpresaColab 
WHERE po.itemplan = ?;
```

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.6.2 Auditoría Inmutable de Trama Enviada y Recibida (`log_trama_sirope`)
```sql
Inscribir Registro INTO log_trama_sirope (
    itemplan,
    codigo_ot,
    trama_enviada,
    trama_recibida,
    estado_respuesta,
    fecha_registro
) VALUES (?, ?, ?, ?, ?, Fecha y Hora Actual);
```

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.6.3 Actualización de Estado en la Tabla Maestro `sirope_ot`
```sql
Inscribir Registro INTO sirope_ot (
    itemplan,
    codigo_ot,
    estado_sirope,
    fecha_registro
) VALUES (?, ?, 1, Fecha y Hora Actual)
ON DUPLICATE KEY Actualizar Registros 
    estado_sirope = VALUES(estado_sirope),
    fecha_registro = Fecha y Hora Actual;
```

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.7 Manejo de Excepciones y Regla de Bypass SIROPE (`RN-FIJ-029`)

1. **Reintentos Asíncronos Desatendidos:** Si la llamada a SIROPE da timeout o `HTTP 500`, el registro se marca como `'ERROR'` en `log_trama_sirope`. El cron nocturno procesa la cola de reintentos sin interrumpir la atención de la OC en HubLean.
2. **Bypass de Excepción SIROPE (`RN-FIJ-029`):** Subproyectos especiales configurados con `flg_bypass_sirope = 1` eximen la validación de Estados 3 y 4 en SIROPE, permitiendo liquidar la obra y emitir la acta de certificación de forma inmediata.

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Integracion Sirope Ws (/flujointegracionsiropews)"] --> act_init["Invocación C_integracion_sirope.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_consulta.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio procesarRegistro()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.8 Enrutamiento y Frecuencia Relativa de Invocaciones (%)

| Endpoint Ruta | Método | Frecuencia Relativa (%) | Jerarquía Padre DB | ID Permiso BD | Módulo GESOSIS | Estado |
| :--- | :---: | :---: | :--- | :---: | :--- | :---: |
| `sendlmcm` | `POST` | 55.2 % | `N/A (Acceso Directo)` | - | Inbound Materiales SIROPE | `ACTIVO` |
| `resendsiropemn` | `POST` | 39.4 % | `N/A (Acceso Directo)` | - | Tramas SIROPE/SIOM/RPA | `ACTIVO` |
| `upsirope` | `GET` | 3.3 % | `Transferencias` | `133` | Transferencia Sirope | `ACTIVO` |
| `sendlmcm` | `GET` | 2.5 % | `N/A (Acceso Directo)` | - | Inbound Materiales SIROPE | `ACTIVO` |