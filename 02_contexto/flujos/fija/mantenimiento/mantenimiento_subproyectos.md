---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Subproyectos"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_mantenimiento_subproyectos.php"
view: "views/vf_mantenimiento/v_mantenimiento_subproyectos.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_SUBPROYECTOS"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_SUBPROYECTOS"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-GLO-006
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-013
  - RN-FIJ-014
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-020
  - RN-FIJ-021
  - RN-FIJ-022
  - RN-FIJ-023
  - RN-FIJ-024
  - RN-FIJ-025
  - RN-FIJ-026
  - RN-FIJ-027
  - RN-FIJ-028
  - RN-FIJ-029
  - 
participants:
  - Gestor Integratel / Administrador de Red Fija (Perfil 41 / 4)
  - HubLean (Sistema Orquestador)
  - Planificador de Red Fija
  - Empresa Colaboradora (EECC)
---


# Flujo Oficial de Gestión y Mantenimiento de Subproyectos (Red Fija y MAS Despliegue)

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-SUBPROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija) y `mas_despliegue` (Más Despliegue / Móvil)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-001` a `HU-FIJ-006`  
> **Reglas Asociadas:** `RN-GLO-002`, `RN-GLO-005`, `RN-GLO-006`, `RN-FIJ-001`, `RN-FIJ-010` a `RN-FIJ-029`

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Definir el flujo operativo integral de administración del catálogo de **Subproyectos de Red Fija y MAS Despliegue (Móvil)** (`HU-FIJ-001` a `HU-FIJ-006`).

El flujo abarca:
1. **Bandeja DataTable Reactiva y Filtrado por Dominio (`HU-FIJ-001`):** Consulta relacional `Proyecto -> Subproyecto` con herramientas de exportación multiformato.
2. **Ciclo de Vida y Auditoría Bitácora Delta (`HU-FIJ-002`):** Inactivación lógica y reactivación mediante **Permiso RBAC 427**, con registro inmutable de cambios (`RN-FIJ-022`, `RN-FIJ-025`).
3. **Parametrización de Ingeniería y 28 Estaciones (`HU-FIJ-003`):** Configuración de estaciones, costo unitario de mano de obra y asignación de baremo por nivel de complejidad (`Baja`, `Media`, `Alta`), incluyendo candado transaccional para estaciones con POs activas (`RN-FIJ-027`, `RN-FIJ-028`).
4. **Motor de Banderas de Automatización (`HU-FIJ-004`):** Orquestación de las 6 banderas operativas (VR, adjudicación contrata, paquetizado, OPEX/CAPEX, RPA SAP y bypass SIROPE) (`RN-FIJ-026`, `RN-FIJ-029`).
5. **Control Presupuestal de Cupos por Fase Anual 2026+ (`HU-FIJ-005`):** Monitoreo de cuotas planificadas y bloqueo preventivo de creación de obras (`RN-FIJ-023`).
6. **Configuración de Permiso de Firma EECC (`HU-FIJ-006`):** Habilitación o exención del nivel 1 de firma contrata (`flg_permite_firma_eecc`) (`RN-FIJ-024`).
7. **Mantenimiento Kit de Materiales (`RN-FIJ-028`):** Asociación por estación con factor porcentual por defecto (80%).

*Nota de Deslinde:* La administración del Padrón de Firmantes EECC (edición inline y ámbitos) reside en [`mantenimiento_actividades_y_firmantes_eecc.md`](mantenimiento_actividades_y_firmantes_eecc.md) (`HU-FIJ-010`), mientras que la ejecución transaccional de firmas de actas reside en [`firma_digital_pdt_acta.md`](firma_digital_pdt_acta.md) (`HU-FIJ-026`).

### 1.2 Alcance
Aplica transversalmente a los **Gestores Integratel**, **Administradores de Red Fija** y **Planificadores de Red Fija**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador"]
        A["🟢 Inicio: Mantenimiento de Subproyectos"]
        act_bandeja["📋 Bandeja Central DataTable (HU-FIJ-001)<br>(Filtro Relacional Proyecto->Subproyecto, Exportaciones Multiformato)"]
        gw_operacion{"❓ Operación a Realizar"}
        
        act_inactivar["🛑 Solicitar Inactivación / Reactivación (HU-FIJ-002)"]
        act_ver_log["📜 Consultar Bitácora Delta de Cambios (HU-FIJ-002)"]
        act_configurar["⚙️ Abrir Configurador de Subproyecto"]
        
        act_tab1["📋 Tab 1: Ingeniería y Automatización<br>- Parámetros de Red & 28 Estaciones (HU-FIJ-003)<br>- 6 Banderas de Automatización (HU-FIJ-004)<br>- Cuotas por Fase Anual 2026+ (HU-FIJ-005)"]
        act_tab2["📋 Tab 2: Configuración Firma EECC<br>- Toggle Permite Firma EECC (HU-FIJ-006, RN-FIJ-024)"]
        act_guardar_sub["💾 Guardar Subproyecto"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC / JWT (RN-GLO-002)"}
        val_permiso427{"❓ ¿Cuenta con Permiso 427?<br>(Permiso Edición / Reactivación)"}
        val_est_inactivo{"❓ ¿Subproyecto en estado ACTIVO?<br>(RN-FIJ-022)"}
        val_candado_est{"❓ ¿Remueve estación con POs activas?<br>(RN-FIJ-027)"}
        
        err_permiso["🔴 Error RBAC: Sin Permiso 427 para modificar"]
        err_candado["🔴 Bloqueo Transaccional: MSG-FIJ-027<br>Estación en uso en obras activas"]
        proc_delta_log["📝 Registro Inmutable en Bitácora Delta (RN-FIJ-025)<br>(Autor, Fecha UTC, Operación, Diff de Campos)"]
        proc_auto_partidas["⚙️ Inyección Automática de Partidas por Baremado (RN-FIJ-028)"]
        proc_guardado_ok["✅ Actualización de Parámetros y Reglas de Automatización"]
        
        modal_log["📊 Despliegue Modal Historial de Cambios<br>(Fecha, Usuario, Acción, Campo, Valor Ant, Valor Nuevo)"]
        F["🔴 Fin Configuración Subproyecto"]
    end

    start_node --> val_sec
    val_sec --> act_bandeja
    
    act_bandeja --> gw_operacion
    gw_operacion -- "Inactivar / Reactivar" --> val_permiso427
    val_permiso427 -- "Sin Permiso 427" --> err_permiso
    val_permiso427 -- "Con Permiso 427" --> act_inactivar
    
    gw_operacion -- "Auditoría Log Delta" --> act_ver_log
    gw_operacion -- "Configurar Parámetros" --> val_est_inactivo
    
    val_est_inactivo -- "INACTIVO" --> err_bloqueo_edicion["⚠️ Edición Bloqueada (RN-FIJ-022)<br>Debe reactivar previamente con Permiso 427"]
    val_est_inactivo -- "ACTIVO" --> act_configurar
    
    act_configurar --> act_tab1
    act_tab1 --> act_tab2
    act_tab2 --> act_guardar_sub
    
    act_guardar_sub --> val_candado_est
    val_candado_est -- "Tiene POs Activas" --> err_candado
    err_candado --> act_tab1
    
    val_candado_est -- "Sin Conflicto" --> proc_auto_partidas
    proc_auto_partidas --> proc_delta_log
    proc_delta_log --> proc_guardado_ok
    proc_guardado_ok --> act_bandeja
    
    act_ver_log --> modal_log
    modal_log --> end_node
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Administrador de Red Fija
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión y Mantenimiento de Subproyectos (Red Fija y MAS Despliegue)
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Matriz de Estados, Atributos de Negocio y Transiciones

### 3.1 Desglose Funcional por Historia

| Módulo | Operación | Condición Funcional | Estado Resultante / Salida |
| :--- | :--- | :--- | :--- |
| **Bandeja (`HU-FIJ-001`)** | `Consultar y Exportar` | Selector relacional `Proyecto -> Subproyecto` por Dominio | DataTable reactiva (`RN-GLO-006`) con exportaciones multiformato |
| **Ciclo de Vida (`HU-FIJ-002`)** | `Inactivación / Reactivación` | Validación de **Permiso 427** y diálogo modal | Cambia a `INACTIVO` o `ACTIVO` registrando bitácora delta (`RN-FIJ-022`) |
| **Ingeniería (`HU-FIJ-003`)** | `Protección Estaciones` | Sin POs activas en ejecución | Candado transaccional `MSG-FIJ-027` si la estación tiene POs |
| **Banderas (`HU-FIJ-004`)** | `Automatización VR/OC` | Motores de adjudicación y RPA activados | Ejecución desatendida (`RN-FIJ-026`) y bypass SIROPE (`RN-FIJ-029`) |
| **Cupos (`HU-FIJ-005`)** | `Control de Fase 2026+` | `cantRegistrada < cantPlanificada` | Bloqueo preventivo en creación de obras (`RN-FIJ-023`) |
| **Firmas (`HU-FIJ-006`)** | `Configuración Firma EECC` | Toggle `flg_permite_firma_eecc` | Exime o exige la Firma Nivel 1 EECC en actas (`RN-FIJ-024`) |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SIROPE (Tramas y Baremos):** Sincronización de kits de materiales y exenciones ópticas (`RN-FIJ-029`).
- **GETEC / SAP ERP:** Lectura de bolsas presupuestales PEP y cestas de compra.
- **AWS MSK (Kafka):** Publicación de eventos de dominio (`fija.subproyecto.parametro_actualizado.v1`).

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-029`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-005`, `RN-GLO-006`).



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

