---
flow_id: FLUJO-FIJ-PIN
name: Flujo Oficial de Gestión de Obras de Planta Interna (PIN)
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
route: "/bandejaCotizacion"
jira_metadata:
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Planta Interna"
  priority: "Major"
  labels: ["fija", "planta_interna", "backend", "frontend"]
legacy_trace:
  route: "/bandejaCotizacion"
  controller: "C_bandeja_cotizacion"
  method: "bandejaCotizacion"
  permission_db_id: 54
  tables_read: ["planobra", "subproyecto", "central"]
  views: ["v_bandeja_cotizacion"]
participants:
  - Gestor Integratel
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - GETEC / RPA / SAP ERP
  - Firmantes Digitales
---

# Flujo Oficial de Gestión de Obras de Planta Interna (PIN)

> **Identificador del Flujo:** `FLUJO-FIJ-PIN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE PLANTA INTERNA (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Flujo directo y ágil para obras en centrales telefónicas, salas de datos, MDF y racks. No requiere licencias municipales ni trámites de vía pública; transiciona directamente de la atención de OC a la ejecución en campo y liquidación.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        A["🟢 Inicio: Nueva Obra PIN"]
        act_reg_pin["📋 Registro de Obra Pin<br>(Módulo Alta Directa)"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_val_liq["📋 Validación de Liquidación<br>(Bandeja Validación)"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Partidas PIN"]
        act_ejec_obra["📋 Ejecución en Sala de Datos / Central"]
        act_liquidar["📋 Liquidación de POs y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ REGISTRADO"]
        st_en_aprob["🏷️ EN APROBACIÓN"]
        st_pdt_oc["🏷️ PDT. OC"]
        st_en_obra["🏷️ EN OBRA"]
        st_pre_liq["🏷️ PRE-LIQUIDADO"]
        st_terminado["🏷️ TERMINADO"]
        gw_check_dif{"❓ ¿Diferencia de Montos?"}
        act_sol_edicion["📋 Solicitud EDICIÓN OC"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC"]
        gw_sync_cert{"❓ ¿Firmas + Edición OK?"}
        st_en_cert["🏷️ EN CERTIFICACIÓN"]
        st_certificado["🏷️ CERTIFICADO"]
    end

    subgraph sub_getec ["Actor: GETEC / SAP ERP"]
        act_crear_oc["📋 Creación OC en SAP"]
        act_editar_oc["📋 Edición OC en SAP"]
        act_certificar_oc["📋 Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_node --> act_reg_pin
    act_reg_pin --> st_reg
    st_reg --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    %% Ejecución directa PIN
    st_en_obra --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_pre_liq

    st_pre_liq --> act_val_liq
    act_val_liq --> gw_val_liq

    gw_val_liq -->|Aprobar| st_terminado
    gw_val_liq -->|Rechazar| st_en_obra

    st_terminado --> gw_check_dif
    st_terminado --> act_sol_cert

    gw_check_dif -->|SI| act_sol_edicion
    gw_check_dif -->|NO| gw_sync_cert

    act_sol_edicion --> act_editar_oc
    act_editar_oc --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert --> st_en_cert
    st_en_cert --> act_certificar_oc
    act_certificar_oc --> st_certificado
    st_certificado --> F["🔴 Fin PIN"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Planta Interna (PIN)
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRADO` | EECC cotiza partidas PIN | `EN APROBACIÓN` | Carga de partidas |
| 2 | `EN APROBACIÓN` | Integratel valida cotización | `PDT. OC` | Genera código solicitud OC |
| 3 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Asigna Cesta y OC SAP |
| 4 | `EN OBRA` | EECC ejecuta y liquida | `PRE-LIQUIDADO` | Carga de POs y evidencias fotográficas |
| 5 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Genera solicitudes de edición/certificación |
| 6 | `TERMINADO` | Firmas suscritas y adenda atendida | `EN CERTIFICACIÓN` | Circuito de firmas completado |
| 7 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Proceso finalizado |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP:** Creación, edición y certificación de OC de planta interna.
- **Site Inventory:** Consulta de infraestructura física y salas de equipos.
- **AWS MSK:** Tópicos `fija.pin.registrado`, `fija.pin.oc_atendida`, `fija.pin.certificado`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).

---

## 6. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

| Código HU | Título de la Capacidad | Tipo de Capacidad | Rol Primario | Complejidad |
|:---|:---|:---:|:---:|:---:|
| `HU-FIJ-PIN-001` | Registro y Alta Directa de Expedientes PIN | Backend / UI | Gestor Integratel | Media |
| `HU-FIJ-PIN-002` | Cotización y Aprobación Económica en Central Telefónica | Backend / UI | EECC / Validador | Alta |
| `HU-FIJ-PIN-003` | Validación de Liquidación Técnica y Acta Digital PIN | Fullstack | Supervisor TDP | Alta |

---

## 7. Matriz de Excepciones y Códigos de Error (SSOT)

| Escenario Operativo | Código MSG | Causa Raíz de Negocio | Severidad | Acción de Mitigación |
|:---|:---:|:---|:---:|:---|
| **Central Telefónica No Válida** | `MSG-PIN-001` | La central ingresada no pertenece a la red de Planta Interna | Error | Restringir selección a catálogo de centrales activas |
| **OC No Aprobada en SAP** | `MSG-PIN-002` | Intento de ejecución sin Orden de Compra liberada | Bloqueante | Detener avance hasta sincronización de OC en SAP |
| **Material Excedente de Kit** | `MSG-PIN-003` | La partida solicitada supera el límite máximo permitido para PIN | Alerta | Derivar a flujo de aprobación especial OPEX |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-14 | Analista de Procesos | Levantamiento inicial de especificación y flujo de obras de planta interna. |
| `2.0.0` | 2026-11-03 | Antigravity AI / CoE | Estandarización a 8 secciones canónicas Docs-as-Code y gobernanza Poka-Yoke. |
