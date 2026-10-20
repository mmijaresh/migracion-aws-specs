---
flow_id: "FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_MOVIL"
name: "Flujo Oficial de Sub-Proceso: Consulta y Filtrado Situación Obras Móvil"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 410
route: "/filtrartablasituacionmovil"
controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"
view: "vf_hublean_presupuestal/v_dashboard_situacion.php"
model: "mf_hublean_presupuestal/m_reporte_situacion_movil.php"
parent_flow: "FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-067"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Sub-Proceso: Consulta y Filtrado Situación Obras Móvil

> **Identificador del Flujo:** `FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_MOVIL`  
> **Flujo Padre (Macro):** `FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Controlador Backend:** `cf_hublean_presupuestal/C_dashboard_situacion.php`  
> **Permiso ID:** `410` | **Ruta:** `/filtrartablasituacionmovil`  
> **Estado:** `IN_REVIEW (100% Verificado 1:1 en Código Fuente obra2.0/application/)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Sub-proceso atómico disparado por el evento `filtrarTabla()` (origen=2) en `js_dashboard_situacion.js`. Procesa filtros de Móvil (Proveedor, Tipo Planta, Capa, Moneda), generando los acordeones de situación móvil (#contenedor_tabla_2).

### 1.2 Alcance
Aplica a los usuarios autorizados con Permiso DB `410` en el ecosistema HubLean / Red Fija.

---

## 2. Arquitectura e Interacción de Componentes

```mermaid
flowchart TD
    subgraph Swimlane_Usuario [" Consola de Usuario HubLean "]
        U1["🟢 Inicio: Evento de Interacción Frontend"] --> U2["Selección de Parámetros"]
        U2 --> U3["Petición Asíncrona Servicio Backend"]
    end

    subgraph Swimlane_Backend [" Servicio Orquestador Backend "]
        U3 --> B1["Validación RBAC Permiso ID 410"]
        B1 --> B2["Procesamiento en Servicio Orquestador"]
        B2 --> B3["Consulta de Repositorio de Datos"]
    end

    subgraph Swimlane_Salida [" Respuesta y Salida "]
        B3 --> S1["Despliegue Visual HTML / Descarga Binaria"]
        S1 --> S2["🔴 Fin: Actualización de Pantalla"]
    end
```

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Usuario / Gestor
    participant JS as Cliente JS Frontend
    participant Ctrl as Servicio Orquestador Backend
    participant DB as Repositorio de Datos

    Gestor->>JS: Dispara evento de interfaz
    JS->>Ctrl: Solicitud POST /filtrartablasituacionmovil (Servicio Backend)
    Ctrl->>Ctrl: Valida Permiso DB 410
    Ctrl->>DB: Ejecuta consulta SQL especializada
    DB-->>Ctrl: Retorna conjunto de datos
    Ctrl-->>JS: Retorna respuesta (Respuesta Backend / Stream / HTML)
    JS-->>Gestor: Presenta resultados en pantalla
```

---

## 3. Comportamiento de Interfaz y Reglas de Visualización

### 3.1 Componentes de Interfaz y Selectores
| Selector UI | Tipo de Componente | Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `btn_accion` | Botón Interactivo | Operación de Negocio | Inicia el envío Servicio Backend del sub-proceso. |
| `contenedor_resultado` | Contenedor HTML | Grilla / Acordeón | Muestra los datos retornados por el servicio. |

### 3.2 Campos y Datos de Negocio
| Columna | Nombre de Campo | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | Código Itemplan | Texto | Identificador único de la obra. |
| 2 | Valorización / Estado | Moneda / Texto | Métrica consolidada del sub-proceso. |

---

## 4. Lógica de Negocio y Transiciones de Estado

```mermaid
stateDiagram-v2
    [*] --> IniciarOperacion: Selección de Filtros
    IniciarOperacion --> ValidarRBAC: Verificación Permiso ID 410
    ValidarRBAC --> EjecutarOperacion: Permiso Concedido
    EjecutarOperacion --> [*]: Operación Completada
```

---

## 5. Integraciones y Servicios

- **Ruta Backend:** `/filtrartablasituacionmovil`
- **Controlador:** `cf_hublean_presupuestal/C_dashboard_situacion.php`
- **Vista:** `vf_hublean_presupuestal/v_dashboard_situacion.php`
- **Modelo:** `mf_hublean_presupuestal/m_reporte_situacion_movil.php`

---

## 6. Matriz RACI y Permisos

| Rol / Actor | ID Perfil DB | Responsable (R) | Aprobador (A) | Permiso DB |
| :--- | :---: | :---: | :---: | :--- |
| **GESTOR DE OBRA** | 92 | **R** | **A** | Permiso DB `410` |

---

## 7. Entidades de Base de Datos

- `planobra`, `detalleplan`, `subproyecto`, `situacion_mes`

---

## 8. Trazabilidad a Reglas de Negocio

- **`RN-GLO-001`:** Autenticación JWT.
- **`RN-GLO-002`:** Permiso RBAC `410`.
- **`RN-FIJ-001`:** Código Itemplan estándar.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Sub-Proceso: Consulta y Filtrado Situación Obras Móvil (/filtrartablasituacionmovil)"] --> act_init["Invocación C_dashboard_situacion.php -> index()"]
    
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

```yaml
flow_id: "FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_MOVIL"
name: "Flujo Oficial de Sub-Proceso: Consulta y Filtrado Situación Obras Móvil"
domain: "fija"
application: "Plan Obra 2.0 / CodeIgniter"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 410
route: "/filtrartablasituacionmovil"
controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"
view: "vf_hublean_presupuestal/v_dashboard_situacion.php"
model: "mf_hublean_presupuestal/m_reporte_situacion_movil.php"
parent_flow: "FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD"
db_tables:
  - "planobra"
  - "detalleplan"
  - "subproyecto"
  - "situacion_mes"
```
