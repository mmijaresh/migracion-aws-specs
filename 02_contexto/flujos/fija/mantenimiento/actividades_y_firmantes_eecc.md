---
title: "Flujo Oficial de Matriz de Actividades y Padrón de Firmantes EECC"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_actividades_y_firmantes_eecc.php"
view: "views/vf_mantenimiento/v_actividades_y_firmantes_eecc.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_ACTIVIDADES_Y_FIRMANTES_EECC"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FLUJO-FIJ-ACTIVIDADES-FIRMANTES-EECC"
version: "1.0.0"
status: "IN_REVIEW"
---


# Flujo Oficial de Matriz de Actividades y Padrón de Firmantes EECC

> **Identificador del Flujo:** `FLUJO-FIJ-ACTIVIDADES-FIRMANTES-EECC`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-009`, `HU-FIJ-010`  
> **Reglas de Negocio Asociadas:** `RN-GLO-002`, `RN-GLO-005`, `RN-FIJ-020`, `RN-FIJ-024`, `RN-FIJ-028`, `RN-FIJ-032`, `RN-FIJ-033`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir los flujos operativos especializados para:
1. La administración de la **Matriz M:N de Actividades Técnicas por Subproyecto**, gobernando qué tareas estandarizadas de campo pueden ejecutarse y liquidarse en cada tipología de subproyecto.
2. La gobernanza del **Padrón de Firmantes de Contratas (EECC)**, mediante una grilla interactiva con soporte de edición en línea (*inline*), segmentando los permisos de firma digital según el tipo de planta y ámbitos operativos (`Despliegue`, `Operaciones`, `Calidad Red`).

### 1.2 Alcance
Aplica transversalmente a los equipos de **Ingeniería**, **Seguridad y Control de Acceso**, **Gestores Integratel** y a los usuarios de las **Empresas Colaboradoras (EECC)**.

---

## 2. Diagrama de Proceso Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_actividades ["Proceso A: Matriz de Actividades Técnicas (HU-FIJ-009)"]
        start_a["🟢 Inicio: Tab ACTIVIDAD POR SUBPROYECTO"] --> sel_subp["📋 Seleccionar Subproyecto en Filtro"]
        sel_subp --> btn_nueva_act["➕ Clic NUEVO ACTIVIDAD"]
        btn_nueva_act --> form_asoc["📝 Seleccionar Actividad del Catálogo (6 tareas estándar)"]
        form_asoc --> val_dup_act{"❓ ¿Actividad ya asociada?<br>(RN-FIJ-032)"}
        val_dup_act -- "Duplicada" --> err_dup_act["⚠️ Rechazar Asociación Duplicada"]
        val_dup_act -- "No Duplicada" --> proc_guardar_act["💾 Persistir Relación M:N (MSG-FIJ-032)"]
    end

    subgraph sub_firmantes ["Proceso B: Padrón de Firmantes EECC (HU-FIJ-010)"]
        start_b["🟢 Inicio: Tab FIRMA EECC"] --> grilla_eecc["📋 Grilla con Búsqueda Reactiva de Usuarios"]
        grilla_eecc --> accion_inline{"❓ ¿Acción sobre Registro?"}
        
        accion_inline -- "Nuevo Usuario" --> btn_nuevo_firmante["➕ Clic NUEVO Firmante"]
        accion_inline -- "Editar Inline" --> btn_lapiz["✏️ Clic Lápiz (Desbloqueo Fila)"]
        
        btn_lapiz --> edicion_inline["📝 Edición Directa en Grilla:<br>- EECC (9 Contratistas)<br>- Tipo Planta (Externa/Interna)<br>- Checkboxes Ámbitos: Despliegue, Operaciones, Calidad Red<br>- Estado: ACTIVO/INACTIVO"]
        edicion_inline --> val_ambitos{"❓ ¿Tiene al menos 1 ámbito si está ACTIVO?<br>(RN-FIJ-033)"}
        
        val_ambitos -- "Sin Ámbitos" --> err_ambitos["⚠️ Bloqueo: Debe asignar mínimo 1 ámbito"]
        val_ambitos -- "Válido" --> guardar_inline["💾 Guardar Fila Inline (MSG-FIJ-033)"]
    end
```

---

## 3. Descripción Detallada de los Pasos

### 3.1 Matriz de Actividades Técnicas por Subproyecto (`HU-FIJ-009`)
- **Filtro de Subproyecto:** Selección por dropdown (ej. `ADECUACIONES MIGRACION URA SALAVERRY`).
- **Catálogo de 6 Actividades Mapeadas:**
  1. Desinstalación Cable Enlace Multipar Cobre hasta 100 pares de 50m.
  2. Desmontaje de Rack Newton.
  3. Desmontaje de Gabinete Cerrado.
  4. Retiro de Jumper Óptico x SITE.
  5. APAGADO DE EQUIPOS.
  6. TRASLADO DE TROBAS A OTRO HUB (HASTA 4 TROBAS).
- **Regla de Unicidad M:N (`RN-FIJ-032`):** Se valida que una actividad no se duplique dentro de un mismo subproyecto.

### 3.2 Padrón de Firmantes EECC y Edición Inline (`HU-FIJ-010`)
- **Modo Edición Inline:** Al presionar el botón de editar en una fila, las celdas se convierten en controles interactivos sin abrir ventanas modales.
- **Segmentación por Ámbitos (`RN-FIJ-033`):**
  - **Despliegue:** Obras de modernización e infraestructura.
  - **Operaciones:** Mantenimiento preventivo y correctivo de planta.
  - **Calidad Red:** Monitoreo y aseguramiento de enlaces.
- **Integración con Acta de Certificación:** Al momento de certificar una obra (`RN-FIJ-020`, `RN-FIJ-024`), el motor de firmas verifica contra este padrón que el firmante EECC pertenezca a la contrata asignada y cuente con el ámbito correspondiente.

---

## 4. Auditoría y Trazabilidad Transaccional (`RN-FIJ-025`)

Toda modificación al padrón de firmantes o matriz de actividades persiste un log de auditoría delta inmutable:
- **Marca Temporal:** Fecha y hora en formato estándar UTC.
- **Autor:** Usuario que realizó la edición inline o asignación.
- **Delta:** Valores de campos editados (EECC, Tipo Planta, Ámbitos).

---

## 5. Glosario y Matriz de Reglas Aplicadas

| Código Regla | Nombre de Regla de Negocio | Descripción resumida |
| :--- | :--- | :--- |
| **`RN-GLO-002`** | Autenticación y Control RBAC | Exige rol autorizado para modificar el padrón de firmantes. |
| **`RN-FIJ-032`** | Unicidad de Actividades | Impide duplicar actividades en un mismo subproyecto. |
| **`RN-FIJ-033`** | Segmentación por Ámbitos EECC | Obliga a asignar al menos 1 ámbito operativo a un firmante activo. |

