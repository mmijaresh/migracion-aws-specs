---
flow_id: FLUJO-FIJ-OBRA-PUBLICA
name: Flujo Oficial de Gestión de Obras de Obra Pública
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
participants:
  - Gestor Integratel
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - GETEC / RPA / SAP ERP
  - Firmantes Digitales
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-010
  - RN-FIJ-018
---

# Flujo Oficial de Gestión de Obras de Obra Pública

> **Identificador del Flujo:** `FLUJO-FIJ-OBRA-PUBLICA`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE OBRA PUBLICA (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Flujo de alta complejidad para interferencias y reubicaciones por megaproyectos viales del Estado (Metro, autopistas, puentes). Implementa estructura DESACOPLADA: el Itemplan Madre financia exclusivamente los expedientes de diseño de alta ingeniería (partidas 11000-0, 11001-9, 11002-7), mientras que los Itemplans Hijos ejecutan y liquidan las partidas físicas de obra (MO y MAT) en los tramos afectados.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_madre ["Itemplan Madre: Financiamiento de Diseño de Alta Complejidad"]
        start_op["🟢 Requerimiento Obra Pública / MTC"]
        act_reg_madre["📋 Registro Itemplan Madre (Diseño)"]
        act_cot_diseno["📋 Cotización de Partidas de Diseño:<br>• 11000-0: Elaboración de Expediente Técnico<br>• 11001-9: Estudio de Suelos y Topografía<br>• 11002-7: Permisos Especiales de Vía"]
        st_madre_oc["🏷️ Madre: PDT. OC (OC de Diseño)"]
        act_getec_oc_diseno["📋 GETEC: Creación OC de Diseño"]
        st_madre_obra["🏷️ Madre: EN OBRA (Elaboración de Ingeniería)"]
        act_aprobar_diseno["📋 Aprobación de Expediente por MTC / Entidad Pública"]
        st_madre_cert["🏷️ Madre: CERTIFICADO (Liquidación de Diseño)"]
    end

    subgraph sub_hijos ["Itemplans Hijos: Ejecución Física de Obra (Tramos 1..N)"]
        act_crear_hijos["📋 Generación de Itemplans Hijos por Tramo Físico"]
        act_cot_obra["📋 Cotización de Partidas Físicas (MO y MAT)"]
        st_hijo_oc["🏷️ Hijos: PDT. OC (OCs de Obra Física)"]
        act_getec_oc_obra["📋 GETEC: Creación OCs de Obra"]
        st_hijo_obra["🏷️ Hijos: EN OBRA (Tendido y Reubicación)"]
        act_liquidar_hijo["📋 Liquidación Física por Tramo"]
        st_hijo_terminado["🏷️ Hijos: TERMINADO"]
        act_cert_hijo["📋 Certificación de Obra Física"]
        st_hijo_cert["🏷️ Hijos: CERTIFICADO"]
    end

    %% Secuencia Desacoplada
    start_op --> act_reg_madre
    act_reg_madre --> act_cot_diseno
    act_cot_diseno --> st_madre_oc
    st_madre_oc --> act_getec_oc_diseno
    act_getec_oc_diseno --> st_madre_obra
    st_madre_obra --> act_aprobar_diseno
    act_aprobar_diseno --> st_madre_cert

    %% Disparo de Obras Hijas tras Aprobación del Diseño
    act_aprobar_diseno -.->|Expediente Aprobado habilita Obras Físicas| act_crear_hijos
    act_crear_hijos --> act_cot_obra
    act_cot_obra --> st_hijo_oc
    st_hijo_oc --> act_getec_oc_obra
    act_getec_oc_obra --> st_hijo_obra
    st_hijo_obra --> act_liquidar_hijo
    act_liquidar_hijo --> st_hijo_terminado
    st_hijo_terminado --> act_cert_hijo
    act_cert_hijo --> st_hijo_cert
    st_hijo_cert --> F["🔴 Fin Obra Pública"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Obra Pública
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Matriz de Estados y Transiciones Operativas

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `MADRE: REGISTRADO` | Gestor registra Madre e imputa partidas 11000-0/1/2 | `MADRE: PDT. OC` | Cotización de diseño de ingeniería (`RN-FIJ-018`) |
| 2 | `MADRE: EN OBRA` | Consultora elabora planos y MTC aprueba | `MADRE: CERTIFICADO` | Aprobación formal del expediente de interferencia |
| 3 | `EXPEDIENTE APROBADO` | Disparo de Itemplans Hijos por tramo | `HIJOS: PDT. OC` | Cotización de obras físicas de desvío y tendido |
| 4 | `HIJOS: EN OBRA` | EECC ejecuta reubicación en vía | `HIJOS: PRE-LIQUIDADO` | Liquidación de partidas MO y MAT |
| 5 | `HIJOS: TERMINADO` | Firmas y validación por tramo | `HIJOS: CERTIFICADO` | Certificación independiente de obras físicas |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **Ministerio de Transportes (MTC) / Concesionarios Viales:** Aprobación de expedientes de interferencia.
- **GETEC / SAP ERP:** Imputación presupuestal diferenciada (Madre = Capex Diseño, Hijos = Capex Obra Civil).
- **AWS MSK:** Tópicos `fija.obra_publica.diseno_aprobado`, `fija.obra_publica.hijo_creado`, `fija.obra_publica.certificado`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).

---

## 6. Procedimiento de Clonación de IP Hijo (`PDF 21` / `Cartilla OO.PP`)

### 6.1 Objetivo y Condiciones
Permite a los Gestores TDP de Obras Públicas disgregar un `Itemplan Hijo` en dos cuando se requiere particionar los trabajos en curso en un determinado tramo.
- **Condición de Estado:** La opción **"Clonar IP"** está disponible únicamente mientras el IP Hijo se encuentra entre los estados **`Diseño`** u **`Obras`**.

### 6.2 Parámetros de la Encuesta de Clonación
1. **`¿REQUIERE DE OT DE SIROPE?`**:
   - **Marcado:** El IP Hijo mantiene la validación de la OT Sirope en Datos Permanentes para continuar su flujo.
   - **Desmarcado:** No requiere dicha validación.
2. **`¿SOLO OBRA CIVIL?`**:
   - **Marcado:** En el IP Hijo se ejecutan únicamente los trabajos de Obra Civil (`PO MO OC`), conservando sus POs. Las demás POs de las estaciones trabajadas que no contengan obra civil migran al **`IP CLON`**.
   - **Selección Manual:** Permite desmarcar POs específicas para derivarlas al `IP CLON` mientras las seleccionadas permanecen en el Hijo.

### 6.3 Consulta y Trazabilidad de Clonación
En la grilla de `Gestión Obra`, el sistema identifica la relación mediante:
- Campo **`ITEM CLONADO`**: Permite buscar el IP clon mediante el código del IP Hijo.
- Columna **`CLON`**: Indicador boolean de obra clonada.
- Columna **`IP CLONADO`**: Muestra el código de origen desde el cual se originó la partición.

---

## 7. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
