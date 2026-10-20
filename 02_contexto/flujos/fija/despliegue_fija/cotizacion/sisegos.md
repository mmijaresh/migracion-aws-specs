---
flow_id: "FL-FIJ-RT-SISEGOS"
name: "Flujo Oficial de Gestión de Obras de Sisegos"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/sisegos"
controller: "controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-045"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Gestión de Obras de Sisegos

> **Identificador del Flujo:** `FL-FIJ-RT-SISEGOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso ID:** `100` | **Ruta:** `/sisegos`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-045`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Gestión de Obras de Sisegos** (`/sisegos`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_cotizacion/C_bandeja_cotizacion_individual.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/sisegos` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/sisegos)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_cotizacion/C_bandeja_cotizacion_individual.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Carga Visual de Interfaz UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |


## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_smart ["Sistema Externo: Web SMART (B2B)"]
        start_smart["🟢 Requerimiento Comercial SMART"]
        act_envio_json["📤 Envío de Trama Respuesta Estructurada de Solicitud<br>(Datos de Cliente, Ancho Banda, Dirección)"]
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
    act_recibe_estado --> end_node["🔴 Fin Sisegos"]


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /sisegos e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Estructurada / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_cotizacion/C_bandeja_cotizacion_individual.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/sisegos)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-FIJ-SISEGOS`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE SISEGOS (Versión 1.0)`

#### 9.9.1 Objetivo y Alcance
Consola de gestión de obras y cotizaciones Sisego. Permite la filtración por subproyecto/EECC/jefatura, la actualización de la central MDF/contrata mediante `Registrar Transacción de Negocio` (parámetros: `codCotizacion`, `idCentral`, `distrito`) impactando `planobra_cluster`, la recuperación de motivos de rechazo vía `Registrar Transacción de Negocio` (`__buildCmbMotivo`), y el rechazo asíncrono vía `Registrar Transacción de Negocio` (parámetros: `codigo_cluster`, `idMotivoPlanObra`, `idMotivoSisego`, `comentario`) impactando `log_cotizacion_ind` y `log_sigoplus`.

### 9.1.1 Objetivo
Flujo de provisión de circuitos corporativos y enlaces dedicados B2B integrados bidireccionalmente con Web SMART mediante tramas Respuesta Backend, generación de código de Carta de Liquidación (CL), y validaciones obligatorias en SIROPE (Estados 3 y 4) previo a la liquidación.

### 9.1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_smart ["Sistema Externo: Web SMART (B2B)"]
        start_smart["🟢 Requerimiento Comercial SMART"]
        act_envio_json["📤 Envío de Trama Respuesta Estructurada de Solicitud<br>(Datos de Cliente, Ancho Banda, Dirección)"]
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
    act_recibe_estado --> end_node["🔴 Fin Sisegos"]
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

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

#### 9.9.3 Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `SOLICITUD COTIZACIÓN` | Web SMART envía trama Respuesta Backend | `COTIZADO` | EECC elabora propuesta técnica/económica |
| 2 | `COTIZADO` | Integratel valida y genera Código CL | `PDT. OC` | Generación de solicitud Creación OC |
| 3 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Asignación de Cesta y OC |
| 4 | `EN OBRA` | EECC ejecuta diseño, licencias, VR y valida SIROPE | `EN OBRA` | Aprobación de Estados SIROPE 3 y 4 |
| 5 | `EN OBRA` | EECC liquida con Código CL | `PRE-LIQUIDADO` | Envío de liquidación B2B |
| 6 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Pase a terminación y emisión de adendas |
| 7 | `TERMINADO` | Firmas suscritas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 8 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Notificación final a Web SMART y cierre |

#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Web SMART (API Gateway / Respuesta Backend):** Recepción de órdenes de enlace corporativo y envío asíncrono de avances.
- **SIROPE (Redes Ópticas):** Validación técnica de reflectometría, atenuación y estado de puertos (Estados 3 y 4).
- **SAP ERP:** Emisión y certificación de órdenes de compra dedicadas a clientes corporativos.
- **AWS MSK:** Tópicos `fija.sisegos.solicitud_recibida`, `fija.sisegos.sirope_validado`, `fija.sisegos.certificado`.

#### 9.9.5 Catalogación de Tipos de Estudio No Paquetizados (`PDF 01` / `PDF 03`)

### 9.5.1 Criterios de Creación de IP No Paquetizado
Para la cotización de factibilidad técnica y diseño B2B en el módulo `Nuevo Módulo / Cotización / Bandeja Cotización SISEGO`, la selección del **Tipo de Diseño / Estudio** determina si la Mano de Obra (MO) se genera empaquetada o requiere creación manual por la EECC.

### 9.5.2 Catálogo Oficial de 12 Tipos de Estudio No Paquetizados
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

### 9.5.3 Regla Operativa para EECC y Aprobación
- La EECC debe registrar manualmente en el sistema la **`PO MO`**, la **`PO Diseño`** y la **`PO Licencia`** (si amerita).
- Una vez que la EECC completa el formulario modular (Datos Principales, Metrados por tramo, Entidades/Licencias y Costos), aprueba el segmento y solicita la creación del IP para continuar con la emisión de OC en GETEC.

#### 9.9.6 Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
