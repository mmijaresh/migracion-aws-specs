---
flow_id: FLUJO-FIJ-SISEGOS
name: Flujo Oficial de Gestión de Obras de Sisegos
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
---

# Flujo Oficial de Gestión de Obras de Sisegos

> **Identificador del Flujo:** `FLUJO-FIJ-SISEGOS`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE SISEGOS (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Flujo de provisión de circuitos corporativos y enlaces dedicados B2B integrados bidireccionalmente con Web SMART mediante tramas Respuesta de Datos, generación de código de Carta de Liquidación (CL), y validaciones obligatorias en SIROPE (Estados 3 y 4) previo a la liquidación.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_smart ["Sistema Externo: Web SMART (B2B)"]
        A(["🟢 Requerimiento Comercial SMART"])
        act_envio_json["📤 Envío de Trama Estructura de Datos de Solicitud<br>(Datos de Cliente, Ancho Banda, Dirección)"]
        act_recibe_estado["📥 Recepción de Estados de Obra y CL"]
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Factibilidad Técnica"]
        act_ejec_diseno["📋 Ejecución de Diseño y Licencias"]
        act_retiro_vr["📋 Retiro con Vale de Reserva (VR)"]
        act_validar_sirope["📋 Validación en SIROPE:<br>• Estado 3: Enlace Físico Construido<br>• Estado 4: Conectividad y Potencia Óptica"]
        act_liquidar["📋 Liquidación de Obra (con Código CL)"]
    end

    subgraph sub_integratel ["Actor: Gestor Integratel"]
        act_val_cot["📋 Validación de Cotización Comercial"]
        act_reg_obra["📋 Registro de Obra y Asignación de Código CL"]
        act_val_liq["📋 Validación de Liquidación y SIROPE"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_sol_cot["🏷️ Estado: SOLICITUD DE COTIZACIÓN"]
        st_cotizado["🏷️ Estado: COTIZADO"]
        st_pdt_oc["🏷️ Estado: PDT. OC"]
        st_en_obra["🏷️ Estado: EN OBRA"]
        st_pre_liq["🏷️ Estado: PRE-LIQUIDADO"]
        st_terminado["🏷️ Estado: TERMINADO"]
        act_sol_edicion["📋 Solicitud EDICIÓN OC"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC"]
        gw_sync_cert{"❓ ¿Firmas + Edición OK?"}
        st_en_cert["🏷️ Estado: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado: CERTIFICADO"]
    end

    subgraph sub_getec ["Actor: GETEC / SAP ERP"]
        act_crear_oc["📋 Creación OC en SAP"]
        act_editar_oc["📋 Edición OC en SAP"]
        act_certificar_oc["📋 Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_smart --> act_envio_json
    act_envio_json --> st_sol_cot
    st_sol_cot --> act_cotizar
    act_cotizar --> st_cotizado
    st_cotizado --> act_val_cot
    act_val_cot --> act_reg_obra
    act_reg_obra --> st_pdt_oc

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_diseno
    act_ejec_diseno --> act_retiro_vr
    act_retiro_vr --> act_validar_sirope
    act_validar_sirope --> act_liquidar
    act_liquidar --> st_pre_liq

    st_pre_liq --> act_val_liq
    act_val_liq --> gw_val_liq

    gw_val_liq -->|Aprobar| st_terminado
    gw_val_liq -->|Rechazar| st_en_obra

    st_terminado --> act_sol_cert
    st_terminado --> act_sol_edicion
    act_sol_edicion --> act_editar_oc
    act_editar_oc --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert --> st_en_cert
    st_en_cert --> act_certificar_oc
    act_certificar_oc --> st_certificado
    st_certificado --> act_recibe_estado
    act_recibe_estado --> G(["🔴 Fin Sisegos"])
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Sisegos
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
| 1 | `SOLICITUD COTIZACIÓN` | Web SMART envía trama Respuesta de Datos | `COTIZADO` | EECC elabora propuesta técnica/económica |
| 2 | `COTIZADO` | Integratel valida y genera Código CL | `PDT. OC` | Generación de solicitud Creación OC |
| 3 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Asignación de Cesta y OC |
| 4 | `EN OBRA` | EECC ejecuta diseño, licencias, VR y valida SIROPE | `EN OBRA` | Aprobación de Estados SIROPE 3 y 4 |
| 5 | `EN OBRA` | EECC liquida con Código CL | `PRE-LIQUIDADO` | Envío de liquidación B2B |
| 6 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Pase a terminación y emisión de adendas |
| 7 | `TERMINADO` | Firmas suscritas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 8 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Notificación final a Web SMART y cierre |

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

- **Web SMART (API Gateway / Respuesta de Datos):** Recepción de órdenes de enlace corporativo y envío asíncrono de avances.
- **SIROPE (Redes Ópticas):** Validación técnica de reflectometría, atenuación y estado de puertos (Estados 3 y 4).
- **SAP ERP:** Emisión y certificación de órdenes de compra dedicadas a clientes corporativos.
- **AWS MSK:** Tópicos `fija.sisegos.solicitud_recibida`, `fija.sisegos.sirope_validado`, `fija.sisegos.certificado`.

---

## 5. Catalogación de Tipos de Estudio No Paquetizados (`PDF 01` / `PDF 03`)

### 5.1 Criterios de Creación de IP No Paquetizado
Para la cotización de factibilidad técnica y diseño B2B en el módulo `Nuevo Módulo / Cotización / Bandeja Cotización SISEGO`, la selección del **Tipo de Diseño / Estudio** determina si la Mano de Obra (MO) se genera empaquetada o requiere creación manual por la EECC.

### 5.2 Catálogo Oficial de 12 Tipos de Estudio No Paquetizados
Si el estudio se clasifica en cualquiera de los siguientes 12 tipos, el sistema **no genera automáticamente** la `PO MO PQT`:
1. **Estudio de Campo**
2. **Habilitaciones de Hilos**
3. **Traslados**
4. **Obras Civiles**
5. **Fibras Oscuras**
6. **Estudio CATV**
7. **Estudio FO Acceso Operador Principal**
8. **Estudio FO Terceros**
9. **Estudio GPON**
10. **Estudio Infraestructura**
11. **Estudio Radioenlaces**
12. **Potencia**

### 5.3 Regla Operativa para EECC y Aprobación
- La EECC debe registrar manualmente en el sistema la **`PO MO`**, la **`PO Diseño`** y la **`PO Licencia`** (si amerita).
- Una vez que la EECC completa el formulario modular (Datos Principales, Metrados por tramo, Entidades/Licencias y Costos), aprueba el segmento y solicita la creación del IP para continuar con la emisión de OC en GETEC.

---

## 6. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
