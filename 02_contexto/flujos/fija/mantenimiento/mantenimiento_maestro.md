---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Maestro"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_mantenimiento_maestro.php"
view: "views/vf_mantenimiento/v_mantenimiento_maestro.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_MAESTRO"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_MAESTRO"
version: "1.0.0"
status: "IN_REVIEW" 
module_id: MOD-FIJ-MANTENIMIENTO-MAESTROS
domains:
  - fija
application: Plan de Obras 2.0 / HubLean
type: Configuration & Master Data Management
routes:
  - getKitPlantaExterna
  - mantPartidas
  - regActSubPI
  - mantPreciario
  - getPreciario2019
  - mantProyEstPart
  - mantPartSubProy
  - regVREECC
  - EstacionArea
  - changeecmas
  - pqt_mcentral
  - getLogSubProyecto
  - getMantContratoMarco
  - mantEntidad
  - mantAlmacen
  - Proveedores
  - mantJefatura
  - getMantenimientoMotivoSiom
  - mantMaterial
  - Reembolso/Motivos
  - mpermiperfil
  - pqt_mproyecto
  - mUsuario
  - getPreDisenoDigitalMantenimiento
  - getSwitchSiom
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-REP-002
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
  - RN-FIJ-030
  - RN-FIJ-031
  - RN-FIJ-032
  - RN-FIJ-033
---


# Módulo de Mantenimiento de Maestros y Configuración: Red Fija (HubLean)

> **Identificador del Módulo:** `MOD-FIJ-MANTENIMIENTO-MAESTROS`  
> **Aplicación:** Plan de Obras 2.0 / HubLean  
> **Dominio:** `fija` (Red Fija)  
> **Tipo de Módulo:** Gestión de Catálogos Maestros, Gobernanza y Configuración Transaccional  
> **Cobertura de Historias de Usuario:** `HU-FIJ-001` a `HU-FIJ-010`  
> **Reglas Aplicables:** `RN-GLO-002`, `RN-GLO-005`, `RN-REP-002`, `RN-FIJ-001`, `RN-FIJ-010` a `RN-FIJ-033`

---

## 1. Alcance y Propósito del Módulo

El **Módulo de Mantenimiento de Maestros de Red Fija** constituye el núcleo de parametrización operativa, técnica, presupuestal y de gobernanza de HubLean. Gobierna la definición estructural de **Proyectos**, **Subproyectos**, **Actividades Técnicas por Subproyecto** y el **Padrón de Firmantes de Contratas (EECC)**, asegurando que toda obra de telecomunicaciones se ejecute bajo parámetros estandarizados de ingeniería, control de cupos anuales y circuitos de firmas digitales auditables.

```mermaid
flowchart TD
    subgraph MP ["1. Mantenimiento de Proyectos (HU-FIJ-007..008)"]
        P1["Proyecto Matriz"] --> P2["Tipo Central: MDF, NODO, EBC"]
        P1 --> P3["Tipo Label: CENTRAL, TROBA"]
        P1 --> P4["Gerencias Institucionales (10)"]
        P1 --> P5["Inspección Subproyectos x Fase"]
    end

    subgraph MS ["2. Mantenimiento de Subproyectos (HU-FIJ-001..006)"]
        S1["Subproyecto"] --> S2["Bandeja DataTable & Exportaciones (HU-FIJ-001)"]
        S1 --> S3["Ciclo de Vida: ACTIVO / INACTIVO & Log Delta (HU-FIJ-002)"]
        S1 --> S4["Ingeniería: Complejidad, SLA & 28 Estaciones (HU-FIJ-003)"]
        S1 --> S5["6 Banderas Automatización: VR, RPA, SIROPE (HU-FIJ-004)"]
        S1 --> S6["Control Cupos x Fase Anual: 2017-2026+ (HU-FIJ-005)"]
        S1 --> S7["Gobernanza Firmas Acta: Nivel 1..4 & Bypass EECC (HU-FIJ-006)"]
    end

    subgraph MA ["3. Matriz de Actividades Técnicas (HU-FIJ-009)"]
        A1["Subproyecto Activo"] --> A2["Asociación M:N de Actividades de Campo"]
    end

    subgraph PF ["4. Padrón de Firmantes EECC (HU-FIJ-010)"]
        F1["Firmante Contrata"] --> F2["Edición Inline: Tipo Planta & Ámbitos"]
        F2 --> F3["Despliegue | Operaciones | Calidad Red"]
    end

    MP --> MS
    MS --> MA
    MS --> PF
```

---

## 2. Mapa Integral de Historias y Reglas de Negocio Asociadas

| Código HU | Bounded Context | Título Funcional | Reglas de Negocio Oficiales |
| :--- | :--- | :--- | :--- |
| **`HU-FIJ-001`** | `mantenimiento_subproyectos` | Bandeja de Gestión de Subproyectos, Filtros Relacionales y Exportación Multiformato | `RN-GLO-002`, `RN-FIJ-021`, `RN-FIJ-022`, `RN-REP-002` |
| **`HU-FIJ-002`** | `mantenimiento_subproyectos` | Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad de Cambios | `RN-GLO-002`, `RN-FIJ-021`, `RN-FIJ-022`, `RN-FIJ-025` |
| **`HU-FIJ-003`** | `mantenimiento_subproyectos` | Configuración de Parámetros de Ingeniería, Complejidad de Diseño y Catálogo de 28 Estaciones Ancla | `RN-GLO-002`, `RN-FIJ-010`, `RN-FIJ-011`, `RN-FIJ-016`, `RN-FIJ-021`, `RN-FIJ-027`, `RN-FIJ-028` |
| **`HU-FIJ-004`** | `mantenimiento_subproyectos` | Motor de Banderas de Automatización Operativa, Imputación Contable y Excepciones de Red | `RN-GLO-002`, `RN-FIJ-013`, `RN-FIJ-014`, `RN-FIJ-015`, `RN-FIJ-026`, `RN-FIJ-029` |
| **`HU-FIJ-005`** | `mantenimiento_subproyectos` | Control de Capacidad y Cupos de Obra por Fase Anual con Bloqueo Preventivo | `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-023` |
| **`HU-FIJ-006`** | `mantenimiento_subproyectos` | Gobernanza del Circuito de Firmas Digitales y Parametrización de Aprobación de Contratista | `RN-GLO-002`, `RN-GLO-005`, `RN-FIJ-020`, `RN-FIJ-024` |
| **`HU-FIJ-007`** | `mantenimiento_proyectos` | Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable | `RN-GLO-002`, `RN-FIJ-030`, `RN-FIJ-031` |
| **`HU-FIJ-008`** | `mantenimiento_proyectos` | Inspección y Trazabilidad de Subproyectos y Capacidad por Fase asociados a Proyecto | `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-031` |
| **`HU-FIJ-009`** | `mantenimiento_proyectos` | Matriz y Parametrización de Actividades Operativas por Subproyecto | `RN-GLO-002`, `RN-FIJ-028`, `RN-FIJ-032` |
| **`HU-FIJ-010`** | `padron_firmantes_eecc` | Gobernanza, Edición Inline y Padrón de Firmantes EECC con Segmentación por Ámbitos | `RN-GLO-002`, `RN-GLO-005`, `RN-FIJ-020`, `RN-FIJ-024`, `RN-FIJ-033` |

---

## 3. Arquitectura Funcional y Orquestación de Procesos

### 3.1 Ciclo de Vida y Transición de Estados de Subproyectos (`RN-FIJ-022`)
```mermaid
stateDiagram-v2
    [*] --> ACTIVO: Creación con sanitización UTF-8 (RN-FIJ-021)
    ACTIVO --> INACTIVO: Inactivación lógica confirmada (MSG-CNF-022)
    INACTIVO --> ACTIVO: Reactivación autorizada
    
    state ACTIVO {
        [*] --> Configurable
        Configurable --> EdiciónParámetros
        Configurable --> AdjudicaciónObras
    }

    state INACTIVO {
        [*] --> BloqueoEdición
        BloqueoEdición --> SoloLecturaAuditoría
    }
```

### 3.2 Circuito Jerárquico de Firmas Digitales de Certificación (`RN-FIJ-020`, `RN-FIJ-024`, `RN-GLO-005`)
```mermaid
flowchart LR
    A[\"Inicio Certificación\"] --> CheckEECC{"¿Permite Firma<br>Jefe EECC?<br>(RN-FIJ-024)"}
    
    CheckEECC -- "SÍ (Marcado)" --> N1["Nivel 1: Jefe EECC<br>(Padrón RN-FIJ-033)"]
    CheckEECC -- "NO (Desmarcado)" --> N2["Nivel 2: Supervisor TDP<br>(Pool Autorizado)"]
    
    N1 --> N2
    N2 --> N3["Nivel 3: Jefe TDP<br>(Pool Autorizado)"]
    N3 --> N4["Nivel 4: Gerente TDP<br>(Pool Autorizado)"]
    N4 --> Z[\"Acta Certificada Conforme\"]
```

### 3.3 Orquestación de Banderas de Automatización (`RN-FIJ-026`)
- **Aprobación Automática de VR:** Emisión directa de vales sin intervención de almacén.
- **Adjudicación Automática:** Asignación inteligente por matriz de capacidad zonal.
- **Paquetizado:** Agrupación y tratamiento unificado de órdenes.
- **OPEX / CAPEX:** Determinación de imputación contable (Combinatoria vs. Código PEP).
- **Robot RPA OC:** Despacho y atención desatendida de pedidos en SAP.
- **Bypass SIROPE:** Exención formal de validación de atenuación óptica (`RN-FIJ-029`).

---



## 4. Auditoría y Trazabilidad Transaccional (`RN-FIJ-025`)

Toda modificación a los parámetros de proyectos o subproyectos persiste una estructura diferencial inmutable (delta):
- **Marca Temporal:** Fecha y hora en formato estándar UTC.
- **Autor:** Identificador del usuario autenticado (RBAC).
- **Acción:** Creación, Actualización, Inactivación o Reactivación.
- **Delta de Cambios:** Registro campo por campo del valor previo y el nuevo valor aplicado.

---

## 5. Glosario y Matriz de Reglas Aplicadas

| Código Regla | Nombre de Regla de Negocio | Descripción resumida |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Principio de Integridad Transaccional | Valida que toda transacción modifique la base de datos de manera atómica. |
| **`RN-GLO-002`** | Autenticación y Control RBAC | Exige rol activo y token JWT válido para la consola de mantenimiento. |
| **`RN-FIJ-001`** | Restricción de Insumos e Itemplan | Regla de validación de catálogos y partidas asociadas a Red Fija. |
| **`RN-FIJ-021`** | Sanitización y Formatos | Estándar de formateo alfanumérico sin caracteres especiales. |
| **`RN-FIJ-022`** | Ciclo de Vida del Subproyecto | Transiciones de estado `ACTIVO` / `INACTIVO` y validaciones. |

