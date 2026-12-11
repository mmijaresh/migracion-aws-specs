---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Motivos Quiebre Robot"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_mantenimiento_motivos_quiebre_robot.php"
view: "views/vf_mantenimiento/v_mantenimiento_motivos_quiebre_robot.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-046
  - RN-FIJ-047
participants:
  - Gestor de Quiebres / Administrador (Perfil 102 / 4)
  - HubLean (Sistema Orquestador)
  - Bot RPA (Automatización OC/GETEC - Perfil 43)
  - GETEC / Despliegue (Perfil 97)
---


# Flujo Oficial de Mantenimiento de Motivos de Quiebre (Robot RPA y Manual NoBot)

> **Identificador del Flujo:** `FLUJO-FIJ-MOTIVOS-QUIEBRE`  
> **Dominio de Negocio:** `fija` (Red Fija / Gobernanza & Automatización RPA)  
> **Sistema Orquestador:** `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-023`, `HU-FIJ-024`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-046`, `RN-FIJ-047`  

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Parametrizar, tipificar y gobernar el catálogo maestro de causales de interrupción de obras e Itemplans (Catálogo NoRobot) y la matriz de equivalencias de excepciones de automatización (Tipificación Robot RPA), asegurando la asignación del área responsable, el control de visibilidad (`ACTIVO`/`INACTIVO`) y el destrabe automático por disponibilidad presupuestal.

### 1.2 Alcance
Aplica a los analistas de **Red Fija (Perfil 92)**, **Gestión Económica (GETEC - Perfil 97)**, **Gestor de Quiebres (Perfil 102)** y la célula de **Automatización Robot RPA (Perfil 43/64)** para la gestión de quiebres manuales y automáticos. Acceso restringido vía RBAC con permisos `436` (Robot RPA) y `437` (NoBot Manual).

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor de Quiebres / Administrador (Perfil 102 / 4)"]
        A["🟢 Inicio: Mantenimiento de Quiebres"]
        gw_modo{"❓ ¿Selección de Módulo Operativo?"}
        
        act_rpa["📋 Módulo Robot RPA (HU-FIJ-023)<br>- Carga Grilla Equivalencias Robot<br>- Registro Nomenclatura Bot vs Motivo<br>- Indicador Alcance (Itemplan / OC)"]
        act_nobot["📋 Módulo Manual NoBot (HU-FIJ-024)<br>- Carga Catálogo Motivos Manuales<br>- Descripción Causal (PEP, Acta, etc)<br>- Responsable (GETEC/Despliegue/Ambos/Ninguno)<br>- Casilla Liberación Masiva"]
        
        act_guardar["💾 Guardar Configuración"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC Permiso 436/437 (RN-GLO-002)"}
        val_estado{"❓ Estado del Motivo:<br>ACTIVO vs INACTIVO"}
        proc_audit["📝 Registro de Auditoría Delta (RN-GLO-001)"]
        proc_cat_ok["✅ Actualización de Catálogo Maestro (RN-FIJ-046, RN-FIJ-047)"]
        proc_lib_masiva["⚙️ Motor de Presupuestos:<br>Destrabe Automático en Lote (RN-FIJ-046)"]
    end

    subgraph sub_bot ["Actor: Bot RPA / GETEC (Perfil 43 / 97)"]
        act_eval_bot["📋 Evaluación Desatendida Robot:<br>Encausalamiento de Obras según Nomenclatura"]
        act_quiebre_obra["🏷️ Estado: Opción Quiebre Activa en Obras"]
        F["🔴 Fin Mantenimiento Quiebres"]
    end

    start_node --> val_sec
    val_sec --> gw_modo
    
    gw_modo -- "Módulo Robot RPA (HU-FIJ-023)" --> act_rpa
    gw_modo -- "Módulo Manual NoBot (HU-FIJ-024)" --> act_nobot
    
    act_rpa & act_nobot --> act_guardar
    act_guardar --> val_estado
    
    val_estado -- "ACTIVO" --> proc_audit
    val_estado -- "INACTIVO" --> err_oculto["⚠️ Oculto en Formularios de Campo<br>No elegible para nuevas obras"]
    
    proc_audit --> proc_cat_ok
    proc_cat_ok --> act_eval_bot
    proc_cat_ok --> act_quiebre_obra
    proc_cat_ok --> proc_lib_masiva
    
    proc_lib_masiva --> end_node
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Quiebres / Administrador
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Mantenimiento y Tipificación de Motivos de Quiebre
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Desglose de Procesos por Módulo Funcional

### 3.1 Módulo Robot RPA (`HU-FIJ-023`)
- **Matriz de Equivalencias (`RN-FIJ-047`):** Vincula la nomenclatura o expresión literal emitida por el bot de automatización de OC/GETEC con un motivo de quiebre maestro del sistema.
- **Indicador de Alcance de Excepción:** Define si la discrepancia del bot genera una interrupción bloqueante a nivel de `Itemplan` o a nivel de `Orden de Compra (OC)`.

### 3.2 Módulo Manual NoBot (`HU-FIJ-024`)

| Modo | Capacidad de Negocio | Actor Principal | Condición / Regla Aplicable | Estado Resultante / Acción Destino |
| :--- | :--- | :--- | :--- | :--- |
| **NoBot (`HU-FIJ-024`)** | Consulta Catálogo Manual | Gestor Quiebres (Perfil 102) | Requiere Permiso 437 | Carga de Catálogo NoBot con Responsables y Estados |
| **NoBot (`HU-FIJ-024`)** | Alta / Edición Motivo | Gestor / Administrador | Selección Responsable: `GETEC`, `Despliegue`, `Ambos`, `Ninguno` | Guardado en Catálogo Maestro NoBot (`RN-FIJ-046`) |
| **NoBot (`HU-FIJ-024`)** | Alternar Visibilidad | Gestor / Administrador | `ACTIVO` vs `INACTIVO` | `ACTIVO`: Visible en campo / `INACTIVO`: Oculto en formularios |
| **NoBot (`HU-FIJ-024`)** | Liberación Masiva | Motor Presupuestal / HubLean | Casilla `Liberación Masiva` = Marcada | Destrabe automático en lote ante fondos en bolsas PEP |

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

- **Bot RPA (Automatización GETEC):** Lectura desatendida de nomenclaturas para clasificación automática de excepciones.
- **Motor de Presupuestos SAP ERP:** Trazabilidad de bolsas PEP para activación del job de liberación masiva en lote.
- **AWS MSK (Eventos Kafka):** Publicación de eventos de dominio (`fija.motivo_quiebre.actualizado`).

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-046`, `RN-FIJ-047`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
* Glosario de Usuarios y RBAC: [`01_glosario/dominios/usuarios.md`](../../../01_glosario/dominios/usuarios.md) (Permisos `436` y `437`).

