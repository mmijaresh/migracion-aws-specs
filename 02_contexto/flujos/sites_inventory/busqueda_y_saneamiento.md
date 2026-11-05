---
flow_id: FLUJO-SIT-BYS
name: Flujo Oficial del Proceso de Búsqueda y Saneamiento (B&S)
domain: sites_inventory
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Planificación (Planning)
  - Despliegue
  - Torrero (Empresa Colaboradora)
  - Legal / Contratos
  - Energía (Área de Energía)
  - Gestor TDP (Integratel)
  - HubLean (Sistema Orquestador)
---

# Flujo Oficial del Proceso de Búsqueda y Saneamiento (B&S)

> **Identificador del Flujo:** `FLUJO-SIT-BYS`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE BÚSQUEDA Y SANEAMIENTO - Versión 1.0 y epica HL-SIT-003`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Describir de forma exhaustiva el ciclo de vida completo de adquisición, evaluación técnica, saneamiento legal/administrativo, suministro energético e implementación de nuevos emplazamientos de infraestructura celular y fija, desde la creación del **Requerimiento de Alta** hasta la Puesta en Servicio (**`P.E.S.`**) del sitio.

### 1.2 Alcance
Aplica transversalmente a los planes de **Plan de Obras**, **Plan Regulatorio**, **Plan Easy Macros** y **Plan de Reubicaciones**, involucrando a Planificación, Despliegue, Torreros (EECC), Legal/Contratos, Energía, Gestores TDP y la plataforma HubLean.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Planificación | Despliegue | Torrero | Legal / Contratos | Energía | Gestor TDP | HubLean |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Creación Req. Alta** | **A / R** | I | I | - | - | - | C |
| **2. Asignación de Torrero y Cod. Seguimiento** | I | **A / R** | I | - | - | - | C |
| **3. Gestión de Búsqueda (RF, FVT/TSS, Torre)** | I | C | **A / R** | - | - | C | **A (C.U.)** |
| **4. Gestión de Proyecto (Anteproyecto, Checklist)** | - | - | **A / R** | - | - | **A / R** | C |
| **5. Gestión Administrativa (FUIT, D.J., Renta)** | - | - | **A / R** | **A / R** | - | - | C |
| **6. Gestión de Entrega de Obra (LPE)** | - | - | **A / R** | - | - | **A / R** | C |
| **7. Gestión de Energía (Validación AC y DC)** | - | - | **A / R** | - | **A / R** | - | C |
| **8. Gestión de Implementación (Acta, Carta, P.E.S.)** | - | - | **A / R** | - | - | **A / R** | C |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_planning ["Fase 1: Planificación (Planning)"]
        start_node(["🟢 Inicio: Nuevo Sitio"])
        act_crear_alta["📋 Creación Req. Alta<br>(Plan Obras / Regulatorio / Easy Macros / Reubicación)"]
        st_por_asignar["🏷️ Estado: Por asignar<br>(Cod. Req. Alta Generado)"]
    end

    subgraph sub_despliegue ["Fase 2: Despliegue"]
        act_asignar_torrero["📋 Asignar Torrero y Construcción<br>(BTS / Coubicación)"]
        st_asignado["🏷️ Estado: Asignado<br>(Cod. Seguimiento: CSA/CSR-TOR-...)"]
    end

    subgraph sub_busqueda ["Fase 3: Gestión de Búsqueda (Torrero & Despliegue)"]
        act_reg_busqueda["📋 Carga RF, FVT/TSS y Datos Torre<br>(Greenfield: H.Edif=0 / Rooftop: H.Edif>0)"]
        act_val_busqueda{"❓ Validación de Búsqueda"}
        st_en_proceso_bys["🏷️ Estado: En Proceso B&S<br>(Código Único C.U. Generado)"]
        act_reg_celdas["📋 Registrar Celdas y Sectores Físicos<br>(Azimuth, Altura, Tilts)"]
    end

    subgraph sub_proyecto ["Fase 4: Gestión de Proyecto (Torrero & Gestor TDP)"]
        act_carga_anteproyecto["📋 Carga de Fotomontaje, Anteproyecto,<br>Checklist AP (*) y Póliza (*)"]
        act_val_proyecto{"❓ Validación de Anteproyecto<br>(Gestor TDP)"}
    end

    subgraph sub_administrativa ["Fase 5: Gestión Administrativa (Torrero & Legal)"]
        act_carga_licencias["📋 Carga Licencias FUIT (*) y D.J. (*)<br>(Opcional: DIA, Licencia Municipal, MTC)"]
        act_carga_renta["📋 Registro de Renta y Contratos<br>(Piso, Infraestructura, Plazos y Checklist)"]
        act_val_legal{"❓ Validación Legal y Contratos<br>(Área Legal / Contratos)"}
    end

    subgraph sub_entrega ["Fase 6: Gestión de Entrega de Obra (Torrero & Gestor TDP)"]
        act_carga_lpe["📋 Carga de Archivo LPE (*)<br>(Entrega Física de Obra)"]
        act_val_lpe{"❓ Validación LPE<br>(Gestor TDP)"}
        st_fin_bys["🏷️ Estado: Finalizado B&S"]
    end

    subgraph sub_energia ["Fase 7: Gestión de Energía (Torrero, Contrata & Energía)"]
        act_carga_ac["📋 Registro Energía AC<br>(Suministro, Tarifa y Reporte AC)"]
        act_carga_dc["📋 Registro Energía DC<br>(Rectificadores, Baterías y Reporte DC)"]
        act_val_ac{"❓ Validación AC<br>(Área Energía)"}
        act_val_dc{"❓ Validación DC<br>(Área Energía)"}
        st_inicio_imp["🏷️ Estado: En inicio de implementación<br>(Ambas Energías Validadas)"]
    end

    subgraph sub_implementacion ["Fase 8: Gestión de Implementación (Torrero & Gestor TDP)"]
        act_carga_acta["📋 Carga Acta de Aceptación (*)"]
        st_proc_imp["🏷️ Estado: En proceso de implementación"]
        act_carga_carta_inicio["📋 Carga Carta de Inicio (*)<br>(Item Plan o Fecha Inicio Instalación)"]
        act_val_carta_pes{"❓ Validación Carta de Inicio<br>y Registro de Fecha P.E.S. (*)"}
        st_fin_imp["🏷️ Estado: Finalizado Implementación<br>(Sitio Puesto en Servicio)"]
    end

    subgraph sub_truncados ["Manejo de Truncados"]
        st_trunco_bys["🛑 Estado: Trunco en B&S<br>(Rechazo en Fases 1 a 6)"]
        st_trunco_imp["🛑 Estado: Trunco Implementación<br>(Rechazo en Fases 7 a 8)"]
    end

    %% Secuencia Flujo Principal
    start_node --> act_crear_alta
    act_crear_alta --> st_por_asignar
    st_por_asignar --> act_asignar_torrero
    act_asignar_torrero --> st_asignado
    st_asignado --> act_reg_busqueda
    act_reg_busqueda --> act_val_busqueda

    act_val_busqueda -->|Aprobar| st_en_proceso_bys
    act_val_busqueda -->|Rechazar / Truncar| st_trunco_bys

    st_en_proceso_bys --> act_reg_celdas
    act_reg_celdas --> act_carga_anteproyecto
    act_carga_anteproyecto --> act_val_proyecto

    act_val_proyecto -->|Aprobar| act_carga_licencias
    act_val_proyecto -->|Rechazar / Truncar| st_trunco_bys

    act_carga_licencias --> act_carga_renta
    act_carga_renta --> act_val_legal

    act_val_legal -->|Aprobar| act_carga_lpe
    act_val_legal -->|Rechazar / Truncar| st_trunco_bys

    act_carga_lpe --> act_val_lpe
    act_val_lpe -->|Aprobar| st_fin_bys
    act_val_lpe -->|Rechazar / Truncar| st_trunco_bys

    %% Energía (Paralela)
    st_fin_bys --> act_carga_ac
    st_fin_bys --> act_carga_dc

    act_carga_ac --> act_val_ac
    act_carga_dc --> act_val_dc

    act_val_ac -->|Aprobar| st_inicio_imp
    act_val_dc -->|Aprobar| st_inicio_imp

    act_val_ac -->|Rechazar / Truncar| st_trunco_imp
    act_val_dc -->|Rechazar / Truncar| st_trunco_imp

    %% Implementación y Cierre
    st_inicio_imp --> act_carga_acta
    act_carga_acta --> st_proc_imp
    st_proc_imp --> act_carga_carta_inicio
    act_carga_carta_inicio --> act_val_carta_pes

    act_val_carta_pes -->|Aprobar con Fecha P.E.S.| st_fin_imp
    act_val_carta_pes -->|Truncar| st_trunco_imp

    st_fin_imp --> end_node(["🔴 Fin: Sitio Operativo en Inventario"])
```

---

## 3. Matriz Detallada de las 8 Fases Operativas

| # Fase | Fase Operativa | Actor Responsable | Entradas Mandatorias | Actividades Clave | Salidas / Hitos | Estado Resultante |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Creación Req. Alta** | Planificación (Planning) | Origen (Plan Obras / Regulatorio / Easy Macros / Reubicación), coordenadas, altura ideal, vendor y frecuencias. | Completar formulario y cargar archivo de presentación y datos. | Código de Requerimiento de Alta generado. | `Por asignar` |
| **2** | **Recepción y Asignación** | Despliegue | Req. de Alta en estado `Por asignar`. | Designar Tipo de Construcción (`BTS`/`Coubicación`) y Razón Social de Torrero. | Código de Seguimiento generado (`CSA-TOR-...` / `CSR-TOR-...`). | `Asignado` |
| **3** | **Gestión de Búsqueda** | Torrero / Despliegue | Cod. Seguimiento asignado. | Registrar ubicación, RF, tipo de torre y archivo FVT/TSS. Al aprobar, registrar celdas y sectores. | **Código Único (C.U.)** generado en inventario. | `En Proceso B&S` |
| **4** | **Gestión de Proyecto** | Torrero / Gestor TDP | Código Único generado. | Carga obligatoria de Fotomontaje, Anteproyecto (\*), Checklist AP (\*) y Póliza (\*). | Anteproyecto técnico validado por Gestor TDP. | `En Proceso B&S` |
| **5** | **Gestión Administrativa** | Torrero / Legal | Anteproyecto validado. | Carga obligatoria de licencias FUIT (\*) y D.J. (\*); parametrización de rentas y contratos. | Contratos de piso e infraestructura validados por Legal. | `En Proceso B&S` |
| **6** | **Gestión de Entrega Obra** | Torrero / Gestor TDP | Contratos validados. | Carga de archivo de Licencia/Entrega de Obra `LPE` (\*). | Entrega física de infraestructura aprobada. | `Finalizado B&S` |
| **7** | **Gestión de Energía** | Torrero, Contrata y Energía | Archivo LPE cargado. | Carga y validación independiente de Reporte AC (suministro/potencia) y Reporte DC (banco baterías). | Energía AC y DC aprobadas al 100% de forma dual. | `En inicio de implementación` |
| **8** | **Gestión de Implementación**| Torrero / Gestor TDP | LPE y Energías aprobadas. | Carga de Acta de Aceptación (\*), Carta de Inicio (\*) y registro mandatorio de Fecha `P.E.S.`. | Sitio colocado en servicio activo en red. | `Finalizado Implementación` |

---

## 4. Reglas Especiales y Derivación a Truncados

### 4.1 Reglas de Emplazamiento de Torre (`RN-SIT-017`)
- **Greenfield (Torre en Terreno Natural):** Obligatorio registrar `Altura de Torre`, exigiendo estrictamente `Altura de Edificio = 0`.
- **Rooftop (Torre sobre Azotea/Edificación):** Obligatorio registrar tanto `Altura de Torre` como `Altura de Edificio` ($> 0$).

### 4.2 Reglas Contractuales y de Renta (`RN-SIT-018`, `RN-SIT-019`, `RN-SIT-020`)
- **Plazo de Contrato Automático:** Si el Cod. Seguimiento es `TOR-COLO`, el plazo se fija en **5 años**; si es `TOR-NUEVO` (BTS), se fija en **10 años**.
- **Instalación en Vía Pública:** Si está marcada, el `Indicativo de Renta` del piso es forzosamente `Sin renta` y el `Tipo de Adquisición` es `Tercero`.
- **Instalación de Equipos por Torrero:** Si está marcada, exige registrar `Fecha de Inicio de Instalación`; si no está marcada, exige vincular el código de `Item Plan` de Fija/Despliegue.

### 4.3 Puntos de Control de Energía e Implementación (`RN-SIT-021`, `RN-SIT-022`)
- **Independencia Dual de Energía:** Energía AC y Energía DC se gestionan en paralelo, pero ambas deben estar formalmente aprobadas para habilitar la carga de la Carta de Inicio.
- **Habilitación de Renta:** El área de Contratos no puede liquidar ni gestionar pagos de renta si el sitio no alcanza el estado `Finalizado Implementación`.

### 4.4 Manejo de Rechazos y Estados de Truncado (`RN-SIT-023`)
- **`Trunco en B&S`:** Ocurre ante la desaprobación o inviabilidad técnica/legal durante las Fases 1 a 6 (Búsqueda, Proyecto, Administrativa o Entrega de Obra).
- **`Trunco Implementación`:** Ocurre ante el rechazo durante las Fases 7 u 8 (Energía, Acta de Aceptación o Carta de Inicio).
