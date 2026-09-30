---
flow_id: FLUJO-FIJ-RUTAS
name: Flujo Oficial de Gestión de Obras de Rutas
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - GETEC / RPA / SAP ERP
  - Firmantes Digitales

child_stories:
  - "HU-FIJ-120"
---

# Flujo Oficial de Gestión de Obras de Rutas

> **Identificador del Flujo:** `FLUJO-FIJ-RUTAS`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE RUTAS (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proceso automatizado para mantenimiento y despliegue de tramos y rutas de fibra óptica. El registro del parámetro 'Cantidad de Rutas' calcula automáticamente la partida de mano de obra 23109-6 y el paquete estandarizado de 12 materiales con despacho mediante Vale de Reserva (VR).

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Nueva Obra Rutas"]
        act_reg_rutas["📋 Registro de Obra Rutas<br>(Ingreso de 'Cantidad de Rutas')"]
        act_val_liq["📋 Validación de Liquidación<br>(Bandeja Validación)"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        act_calc_auto["⚙️ Cálculo Automático de Cotización:<br>• Partida MO: 23109-6 * Cantidad<br>• 12 Materiales Estandarizados"]
        st_pdt_oc["🏷️ Estado: PDT. OC<br>(Pasa Directo sin Cotización Manual)"]
        st_en_obra["🏷️ Estado: EN OBRA<br>(OC Atendida en SAP)"]
        st_pre_liq["🏷️ Estado: PRE-LIQUIDADO"]
        st_terminado["🏷️ Estado: TERMINADO"]
        gw_check_dif{"❓ ¿Diferencia de Montos?"}
        act_sol_edicion["📋 Solicitud EDICIÓN OC"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC"]
        gw_sync_cert{"❓ ¿Firmas + Edición OK?"}
        st_en_cert["🏷️ Estado: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado: CERTIFICADO"]
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_retiro_vr["📋 Retiro de Materiales con Vale de Reserva (VR)"]
        act_ejec_ruta["📋 Tendido y Mantenimiento de Ruta en Campo"]
        act_liquidar["📋 Liquidación de Obra (POs y Evidencias)"]
    end

    subgraph sub_getec ["Actor: GETEC / SAP ERP"]
        act_crear_oc["📋 Creación OC en SAP"]
        act_editar_oc["📋 Edición OC en SAP"]
        act_certificar_oc["📋 Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_node --> act_reg_rutas
    act_reg_rutas --> act_calc_auto
    act_calc_auto --> st_pdt_oc

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_retiro_vr
    act_retiro_vr --> act_ejec_ruta
    act_ejec_ruta --> act_liquidar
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
    st_certificado --> end_node["🔴 Fin Rutas"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Rutas
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRO` | Gestor ingresa Cantidad de Rutas | `PDT. OC` | Cálculo automático de MO 23109-6 y 12 materiales (sin cotización manual) |
| 2 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Genera Cesta, OC y Monto SAP |
| 3 | `EN OBRA` | EECC gestiona Vale de Reserva | `EN OBRA` | Despacho de materiales de almacén |
| 4 | `EN OBRA` | EECC liquida POs y evidencias | `PRE-LIQUIDADO` | Envío de liquidación |
| 5 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Paso a Terminación de obra |
| 6 | `TERMINADO` | Firmas completadas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 7 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Materiales / VR):** Reserva y despacho de los 12 materiales por tramo de ruta.
- **GIS / Catastro Rutas:** Trazabilidad georreferenciada de tramos y kilometrajes.
- **AWS MSK:** Tópicos `fija.rutas.oc_creada`, `fija.rutas.vr_despachado`, `fija.rutas.certificado`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).

| `getControlTramas` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_panel_control/C_control_tramas.php` | Monitoreo y control operacional de tramas de integración (SIROPE, GIS, SAP, MSK). |
| `getDashBoardSituacion` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_presupuestal/C_dashboard_situacion.php` | Consola ejecutiva de control de estado situacional de obras por zonal y subproyecto. |
| `getDashFirmasDigitales` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_presupuestal/C_hublean_dashboardFirmasDigitales.php` | Tablero gerencial para el seguimiento de actas pendientes de firma digital CAPEX y OPEX. |
| `getDashboardVarios` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_presupuestal/C_hublean_dashboardPresupuestal.php` | Control presupuestal y trazabilidad de Solicitudes de Órdenes de Compra (SOC/OC). |
| `getDashboardValeReserva` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_presupuestal/C_hublean_dashboardValeReserva.php` | Monitoreo gerencial de Vales de Reserva (VR) de materiales solicitados y liquidados. |
| `dashboard_presupuestal` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_presupuestal/C_hublean_presupuestal_reporte.php` | Consola analítica de ejecución presupuestal CAPEX/OPEX por partidas y zonales. |
| `registrar_presupuestal` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_presupuestal/C_hublean_presupuestal_registrar.php` | Módulo de carga masiva de plantillas presupuestales y asignación de techos presupuestales. |
| `getBandejaPdtActa` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_certificacion/C_bandeja_pdt_acta.php` | Bandeja de validación y suscripción digital de Actas de Certificación CAPEX. |
| `getBandejaPdtActaOpex` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_certificacion/C_bandeja_pdt_acta_opex.php` | Bandeja de aprobación y firma electrónica de Actas de Liquidación OPEX. |
| `getAdmUsuario` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_mantenimiento/C_adm_usuario.php` | Gestión de cuentas de usuario, asignación de roles RBAC y permisos por zonal y EECC. |
| `RangoUip/main` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_mantenimiento/C_mant_rango_uip.php` | Configuración del catálogo de Rangos de Unidades de Inversión Presupuestal (UIP). |
| `PartidaXRangoUip/main` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_mantenimiento/C_mant_partida_x_rango_uip.php` | Asociación y parametrización de partidas de mano de obra y materiales a Rangos UIP. |
| `RelacionXPartidaPqt/main` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_mantenimiento/C_mant_relacion_x_partida_pqt.php` | Definición de reglas de equivalencia entre partidas paquetizadas de subproyectos PE/PI. |
| `PqtPartidasPaquetizadasXEstacion/main` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_mantenimiento/C_mant_pqt_partidas_paquetizadas_x_estacion.php` | Mantenimiento de tipos de preciario y tarifas de partidas asignadas por estación. |
| `Quiebres/CatalogNoBot` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_quiebres/C_tipificacion_robot.php` | Catálogo de motivos de quiebre operacional gestionados manualmente. |
| `Quiebres/Catalog` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_quiebres/C_tipificacion_robot.php` | Parametrización de causales y tipificaciones de quiebres automáticos procesados por bots. |
| `Porcentaje/main` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_mantenimiento/C_mant_porcentaje_mo.php` | Configuración del porcentaje límite de emisión y ampliación de Órdenes de Compra MO. |
| `getMantSubProyecto` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_pqt_mantenimiento/C_mant_subproyecto.php` | Administración del catálogo maestro de Subproyectos, tipos de planta y estaciones. |
| `support_channel` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_cap/C_hublean_cap_incidencias.php` | Tablero Kanban de atención y resolución de incidencias técnicas del sistema HubLean. |
| `getTeamBoard` | `INDEXED` | `flujos_operativos, knowledge_base` | `cf_hublean_cap/C_hublean_cap_team_board.php` | Consola de asignación y monitoreo de carga de trabajo por equipo de soporte (SP Board). |
