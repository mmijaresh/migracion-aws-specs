---
flow_id: FLUJO-FIJ-MANT-SUBPROYECTOS
name: Flujo Oficial de Gestión y Mantenimiento de Subproyectos Fija
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel / Administrador de Red Fija
  - HubLean (Sistema Orquestador)
  - Planificador de Red Fija
  - Empresa Colaboradora (EECC)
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
---

# Flujo Oficial de Gestión y Mantenimiento de Subproyectos Fija

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-SUBPROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-001` a `HU-FIJ-006`  
> **Reglas de Negocio Asociadas:** `RN-GLO-002`, `RN-GLO-005`, `RN-GLO-006`, `RN-FIJ-001`, `RN-FIJ-010` a `RN-FIJ-029`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir el flujo integral de gestión de **Subproyectos de Red Fija**, que gobierna la parametrización técnica de ingeniería, el control presupuestal de cupos de obra por fase anual, la orquestación de motores de automatización operativa, la gobernanza de firmas electrónicas para actas de certificación, y la administración de estados del ciclo de vida con auditoría delta de modificaciones.

### 1.2 Alcance
Aplica transversalmente a las operaciones de creación de obras, cotización de ingeniería, asignación de contratistas, liquidación y certificación en los 10 subprocesos de red fija (Planta Externa, Planta Interna, Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios, Monetización, OC Grupal y Obra Pública).

---

## 2. Diagrama de Proceso Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador"]
        start_node(["🟢 Inicio: Mantenimiento de Subproyectos"])
        act_bandeja["📋 Bandeja Central DataTable (HU-FIJ-001)<br>(Filtro Relacional Proyecto->Subproyecto, Exportaciones)"]
        gw_operacion{"❓ Operación a Realizar"}
        
        act_inactivar["🛑 Solicitar Inactivación / Reactivación (HU-FIJ-002)"]
        act_ver_log["📜 Consultar Bitácora de Cambios (HU-FIJ-002)"]
        act_configurar["⚙️ Abrir Configurador de Subproyecto"]
        
        act_tab1["📋 Tab 1: Ingeniería y Automatización<br>- Parámetros de Red & 28 Estaciones (HU-FIJ-003)<br>- 6 Banderas de Automatización (HU-FIJ-004)<br>- Cuotas por Fase Anual 2017-2026+ (HU-FIJ-005)"]
        act_tab2["📋 Tab 2: Circuito de Firmas Digitales<br>- Permite Firma Jefe EECC (HU-FIJ-006)<br>- Pool de Supervisores, Jefes y Gerentes"]
        act_guardar_sub["💾 Guardar Subproyecto"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC / JWT (RN-GLO-002)"}
        val_est_inactivo{"❓ ¿Subproyecto en estado ACTIVO?<br>(RN-FIJ-022)"}
        val_candado_est{"❓ ¿Remueve estación con POs activas?<br>(RN-FIJ-027)"}
        
        err_candado["🔴 Bloqueo Transaccional: MSG-FIJ-027<br>Estación en uso en obras activas"]
        proc_delta_log["📝 Registro Inmutable en Bitácora Delta (RN-FIJ-025)<br>(Autor, Fecha UTC, Operación, Diff de Campos)"]
        proc_auto_partidas["⚙️ Inyección Automática de Partidas<br>por Complejidad y Kit Licencias (RN-FIJ-028)"]
        proc_guardado_ok["✅ Actualización de Parámetros y Reglas de Automatización"]
        
        modal_log["📊 Despliegue Modal Historial de Cambios<br>(Fecha, Usuario, Acción, Campo, Valor Ant, Valor Nuevo)"]
    end

    start_node --> val_sec
    val_sec --> act_bandeja
    
    act_bandeja --> gw_operacion
    gw_operacion -- "Inactivar / Reactivar" --> act_inactivar
    gw_operacion -- "Auditoría" --> act_ver_log
    gw_operacion -- "Configurar" --> val_est_inactivo
    
    val_est_inactivo -- "INACTIVO" --> err_bloqueo_edicion["⚠️ Edición Bloqueada (RN-FIJ-022)<br>Debe reactivar previamente"]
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
```

---

## 3. Desglose de Procesos por Módulo Funcional

### 3.1 Bandeja Principal y Exportaciones (`HU-FIJ-001`)
- **Filtros Relacionales:** Proyecto ➔ Subproyecto con búsqueda por texto parcial.
- **Exportaciones Multiformato (`RN-GLO-006`):** Soporte oficial para PDF, Excel (.xlsx), CSV, Impresión y Portapapeles.
- **Grid con 14 Atributos Operativos:** Visualización clara de Proyecto, Subproyecto, Tipo Planta, Paquetizado, Tiempo SLA, Capa, Gerencia, Promotor, Supervisión, Jefatura, Gerencia, Estado y Acciones.

### 3.2 Ciclo de Vida, Inactivación Lógica y Auditoría Delta (`HU-FIJ-002`)
- **Inactivación Lógica (`RN-FIJ-022`):** No se borra información física para proteger el historial de Itemplans. Requiere confirmación mediante diálogo (`MSG-CNF-022`).
- **Bloqueo de Edición (`RN-FIJ-022`):** Los subproyectos en estado `INACTIVO` tienen deshabilitada y oculta la acción de edición.
- **Bitácora Delta (`RN-FIJ-025`):** Registra cada modificación con fecha UTC, usuario, tipo de operación y diferencial de valores anteriores/nuevos.

### 3.3 Parametrización de Ingeniería y Catálogo de 28 Estaciones (`HU-FIJ-003`)
- **Nivel de Complejidad y Partidas (`RN-FIJ-028`):** Asignación automática de actividades según el baremo de complejidad (Baja, Media, Alta, Sin Diseño, Genérico) y kit de licencias.
- **Candado de Protección de Estaciones (`RN-FIJ-027`):** Prohíbe desvincular estaciones si existen obras con posiciones de orden (POs) en ejecución.

### 3.4 Motor de Banderas de Automatización (`HU-FIJ-004`)
- **Orquestación de Motores (`RN-FIJ-026`):**
  1. Aprobación automática de Vale de Reserva (VR).
  2. Adjudicación desatendida de contratas.
  3. Modalidad paquetizada vs. unitaria.
  4. Financiamiento OPEX (Combinatoria) vs. CAPEX (Código PEP).
  5. Procesamiento robotizado RPA en SAP.
  6. Excepción y bypass de validación óptica en SIROPE (`RN-FIJ-029`).

### 3.5 Control Presupuestal de Cupos por Fase Anual (`HU-FIJ-005`)
- **Historial de Fases:** Lectura inmutable de cupos pasados (2017 a 2025).
- **Fase Activa (2026+):** Configuración editable de cuota planificada.
- **Bloqueo Preventivo (`RN-FIJ-023`):** Si `cantRegistrada >= cantPlanificada`, el sistema bloquea automáticamente la creación de nuevas obras para dicho subproyecto.

### 3.6 Gobernanza de Firmas Digitales de Certificación (`HU-FIJ-006`)
- **Condicionamiento de Firma EECC (`RN-FIJ-024`):** Define si el circuito de 4 niveles (`RN-FIJ-020`, `RN-GLO-005`) exige la firma del Jefe de la contrata o inicia directamente en la Supervisión interna.
- **Pool de Firmantes:** Configuración de múltiples usuarios autorizados por nivel para evitar cuellos de botella.

### 3.7 Asociación y Mantenimiento Kit de Materiales (`PDF 25` / `RN-FIJ-028`)
- **Ruta:** `Plan de Obras / MÓDULOS - PO / Mantenimiento / Certificación / Mantenimiento kit`.
- **Asociación Individual:** Selección de Subproyecto y Estación. Adición de materiales desde catálogo general a la tabla del subproyecto especificando cantidad de kit y **factor porcentual de kit (por defecto 80%)**.
- **Carga Masiva en Lote:** Plantilla Excel con dos columnas obligatorias (`id_material` y `cantidad_kit`).

