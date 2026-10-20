---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Partidas Paquetizadas"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_mantenimiento_partidas_paquetizadas.php"
view: "views/vf_mantenimiento/v_mantenimiento_partidas_paquetizadas.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_PARTIDAS_PAQUETIZADAS"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_PARTIDAS_PAQUETIZADAS"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-051
  - RN-FIJ-052
  - 
participants:
  - Gestor de Ingeniería / Administrador de Preciarios
  - Gestor GETEC / Administrador BD
  - HubLean (Sistema Orquestador)
---


# Flujo Oficial de Mantenimiento de Partidas Paquetizadas por Estación y Tipo Preciario

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-PARTIDAS-PQT`  
> **Dominio de Negocio:** `fija` (Mantenimiento de Preciarios)  
> **Sistema Orquestador:** `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-027`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-051`, `RN-FIJ-052`

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Establecer la especificación funcional y operativa oficial para el **Mantenimiento del Catálogo Maestro de Partidas Paquetizadas x Estación y Tipo Preciario**, que gobierna la matriz de equivalencias entre las partidas de baremo PQT, las estaciones técnicas (`FO`, `COAXIAL`, `DC`, `UM`), los tipos de preciario (`CELADOR`, `EMPALMADOR FO`, `EMPALMADOR COAXIAL`, `CANALIZADOR OC`, `PLANTA EXTERNA`, `PLANTA INTERNA`, `INTEGRAL`, etc.) y los módulos de aplicación operativa (`DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL`).

### 1.2 Alcance
Aplica transversalmente a los **Gestores de Ingeniería**, **Administradores de Preciarios** y **Gestores GETEC** para la creación, actualización, consulta y baja de partidas paquetizadas que alimentan los motores de cotización y valorización de obras en Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor de Ingeniería | Administrador Preciarios | Gestor GETEC | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Consulta y Filtrado de Catálogo** | **A / R** | **R** | C | **C** (DataTable) |
| **2. Apertura de Modal de Asignación** | **A / R** | **R** | I | **A** (Carga Combos) |
| **3. Selección de Partida PQT, Preciario y Estación** | **A / R** | **R** | C | **C** (Validación Duplicados) |
| **4. Guardado y Persistencia Transaccional** | I | I | **A / R** | **A** (Validación RN-FIJ-051) |
| **5. Eliminación de Partida Paquetizada** | I | I | **A / R** | **A** (Control RN-FIJ-052) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane (Seguridad e Interfaz Target)
Sincroniza los actores de la matriz RACI con los perfiles oficiales del dominio Red Fija:

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Ingeniería | `ID: 92 - GESTOR DE OBRA` / `ID: 41 - GESTOR` | **A / R** | `fija:preciario:read`, `fija:preciario:write` |
| `sub_admin` | Administrador Preciarios | `ID: 1 - ADMINISTRADOR DE SISTEMA` | **R / A** | `fija:preciario:manage` |
| `sub_hublean` | HubLean (Sistema Core) | `Sistema Core` | **A (C.U.)** | `fija:preciario:validate` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor de Ingeniería / Administrador"]
        A["🟢 Inicio: Acceso a Mantenimiento Partidas PQT"]
        btn_consultar["🔍 Clic CONSULTAR / Filtrado Reactivo"]
        btn_nuevo["➕ Clic NUEVO (Apertura Modal)"]
        form_modal["📝 Seleccionar Partida PQT, Tipo Preciario, Estación y Módulo"]
        btn_guardar["💾 Clic Aceptar (Guardar Asignación)"]
        btn_eliminar["🗑️ Clic Eliminar (Modal Confirmación)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_rbac{"🔐 ¿Sesión y Permiso RBAC Válidos?<br>(RN-GLO-001)"}
        proc_grilla["📊 Cargar Consola Operativa Grilla con 7 Columnas y Acciones"]
        val_duplicado{"❓ ¿Combinación PQT+Estación+Preciario Duplicada?<br>(RN-FIJ-051)"}
        err_duplicado["⚠️ Error: Combinación Duplicada (MSG-ERR-051)"]
        proc_save["⚙️ Guardar Relación en Catálogo Maestro"]
        
        val_uso{"❓ ¿Partida en Uso por Obras Activas?<br>(RN-FIJ-052)"}
        err_uso["⚠️ Error: Eliminación Bloqueada por Uso (MSG-ERR-052)"]
        proc_delete["⚙️ Dar de Baja Partida Paquetizada x Estación"]
        
        F["🔴 Fin Operación Mantenimiento"]
    end

    start_node --> val_rbac
    val_rbac -- "No Autorizado" --> err_auth["🔴 Acceso Denegado (MSG-ERR-001)"]
    val_rbac -- "Autorizado" --> btn_consultar
    btn_consultar --> proc_grilla
    
    proc_grilla --> btn_nuevo
    btn_nuevo --> form_modal
    form_modal --> btn_guardar
    btn_guardar --> val_duplicado
    
    val_duplicado -- "Duplicado" --> err_duplicado
    err_duplicado --> form_modal
    
    val_duplicado -- "Válido" --> proc_save
    proc_save --> proc_grilla
    
    proc_grilla --> btn_eliminar
    btn_eliminar --> val_uso
    
    val_uso -- "En Uso" --> err_uso
    err_uso --> proc_grilla
    
    val_uso -- "Sin Uso" --> proc_delete
    proc_delete --> proc_grilla
    proc_grilla --> end_node
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Ingeniería / Administrador
    participant UI as Consola Partidas Paquetizadas (UI)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant BD as PostgreSQL Aurora Serverless v2

    U->>UI: 1. Accede al módulo y solicita registrar nueva partida PQT x Estación
    UI->>CORE: 2. Carga combos relacionales (Partidas PQT, Preciarios, Estaciones)
    CORE->>BD: 3. Consulta catálogos maestros en PostgreSQL
    BD-->>CORE: 4. Retorna listas de opciones activas
    CORE-->>UI: 5. Despliega modal "Partidas Paquetizadas x Estación"
    
    U->>UI: 6. Selecciona opciones y hace clic en [Aceptar]
    UI->>CORE: 7. Transmite DTO con Bearer JWT
    CORE->>CORE: 8. Valida univalencia de asignación (RN-FIJ-051)
    CORE->>BD: 9. Persiste la tupla relacional en catálogo maestro
    BD-->>CORE: 10. Confirma transacción exitosa
    CORE-->>UI: 11. Retorna HTTP 200 OK y notificación MSG-SUC-051
    UI-->>U: 12. Refresca la grilla de resultados con la nueva asignación
```

---

## 3. Matriz de Estados, Atributos de Negocio y Transiciones

### 3.1 Desglose Operativo de Módulo y Modales

1. **Filtros de Cabecera:** Búsqueda en vivo (`Buscar registros...`), selector de filas por página (`10`, `25`, `50`, `100`), botón `[CONSULTAR]` y botón `[NUEVO]`.
2. **Grilla Principal:** Muestra 7 columnas de datos (`NRO`, `CÓDIGO`, `PARTIDA`, `DESCRIPCIÓN`, `TIPO PRECIARIO`, `ESTACIÓN`, `ACCIONES`).
3. **Modal "Partidas Paquetizadas x Estación":** Formulario de captura con selectores relacionales de Partida PQT, Tipo Preciario, Estación y Radio Group de Módulos (`DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL`).
4. **Modal de Confirmación de Borrado:** Diálogo de alerta para confirmación de baja lógica de la partida.

### 3.2 Matriz de Atributos Funcionales de Interfaz por Estado
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Código Partida PQT** | Alfanumérico (15) | **Sí** | Grilla / Modal | Administrador | `RN-FIJ-001` (Formato `PQT-XXXX`) |
| **Descripción Partida** | Texto Libre (150) | **Sí** | Grilla / Modal | Administrador | Nombre descriptivo de la partida |
| **Tipo Preciario** | Dropdown Selector | **Sí** | Grilla / Modal | Administrador | Catálogo oficial de preciarios (`CELADOR`, `EMPALMADOR FO`, etc.) |
| **Estación Técnica** | Dropdown Selector | **Sí** | Grilla / Modal | Administrador | Estaciones activas del dominio Red Fija (`FO`, `COAXIAL`, `DC`, etc.) |
| **Módulo de Aplicación** | Radio Group | **Sí** | Modal | Administrador | Módulos: `DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL` |

### 3.3 Acciones UI y Eventos Disparadores por Estado
| Estado Actual | Acción / Botón Disparador UI | Actor Autorizado | Estado Destino | Evento de Dominio Publicado |
| :--- | :--- | :--- | :--- | :--- |
| `NUEVA_ASIGNACION` | Botón `[NUEVO]` | Gestor Ingeniería | `MODAL_ABIERTO` | `fija.preciario.modal_abierto` |
| `MODAL_ABIERTO` | Botón `[Aceptar]` | Gestor Ingeniería | `CATALOGO_ACTUALIZADO` | `fija.preciario.relacion_guardada` |
| `GRILLA_CARGADA` | Botón `[Eliminar]` | Gestor GETEC | `CONFIRMACION_BORRADO` | `fija.preciario.borrado_solicitado` |

### 3.4 Escenarios de Excepción y Flujos Alternativos
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar registrar combinación PQT+Estación+Preciario existente. | Bloquea guardado y emite alerta de duplicidad. | `MSG-ERR-051` |
| `EXC-02` | Intentar eliminar una partida en uso por obras en ejecución. | Deniega el borrado preservando la integridad histórica. | `MSG-ERR-052` |

---



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |


## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **Motor de Cotización y POs (HubLean Core):** Lectura síncrona del catálogo de partidas paquetizadas para calcular montos de mano de obra y materiales.
- **GETEC / SAP ERP:** Sincronización de partidas de preciario homologadas para generación de Solicitudes de OC.
- **AWS MSK (Kafka):** Publicación de eventos de dominio (`fija.preciario.relacion_guardada.v1`).

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-051`, `RN-FIJ-052`).
* Glosario de Permisos Fija: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).

