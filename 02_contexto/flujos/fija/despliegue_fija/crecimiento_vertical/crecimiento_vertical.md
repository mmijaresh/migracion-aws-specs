---
flow_id: "FL-FIJ-RT-CRECIMIENTO_VERTICAL"
name: "Flujo Oficial de Gestión de Obras de Cableado de Edificios"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/crecimientovertical"
controller: "controllers/cf_crecimiento_vertical/C_crecimiento_vertical.php"
view: "vf_crecimiento_vertical/v_crecimiento_vertical.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-066"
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

# Flujo Oficial de Gestión de Obras de Cableado de Edificios

> **Identificador del Flujo:** `FL-FIJ-RT-CRECIMIENTO_VERTICAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_crecimiento_vertical.php`  
> **Permiso ID:** `100` | **Ruta:** `/crecimientovertical`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Gestión de Obras de Cableado de Edificios** (`/crecimientovertical`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_crecimiento_vertical.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/crecimientovertical` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/crecimientovertical)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_crecimiento_vertical.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_crecimiento_vertical.php) |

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
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Edificio Viabilizado"]
        act_reg_edif["📋 Registro de Obra Edificios<br>(Carga Masiva CV y PO Diseño Media/Baja)"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_val_liq["📋 Validación de Liquidación"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_diseno_vertical["📋 Diseño Vertical y Permisos de Junta de Propietarios<br>(Partidas 10001-3 / DC)"]
        act_cotizar["📋 Cotización de Partidas Verticales (Baremo)"]
        act_ejec_vertical["📋 Cableado y Verticalización (MDU)"]
        act_liquidar["📋 Liquidación de Obra y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ REGISTRADO"]
        st_en_aprob["🏷️ EN APROBACIÓN"]
        st_pdt_oc["🏷️ PDT. OC"]
        st_en_obra["🏷️ EN OBRA"]
        st_pre_liq["🏷️ PRE-LIQUIDADO"]
        st_terminado["🏷️ TERMINADO"]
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

    start_node --> act_reg_edif
    act_reg_edif --> st_reg
    st_reg --> act_diseno_vertical
    act_diseno_vertical --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_vertical
    act_ejec_vertical --> act_liquidar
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
    st_certificado --> end_node["🔴 Fin Cableado Edificios"]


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

    U->>FE: 1. Navega a /crecimientovertical e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_crecimiento_vertical.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/crecimientovertical)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-FIJ-EDIFICIOS` (Flujo Macro Maestro)  
> **Dominio de Negocio:** `fija` (Red Fija / Crecimiento Vertical)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos Fija)  
> **Certeza Global Físico-Lógica Macro:** `22.2%` (4 de 18 subflujos atómicos auditados 100% en código PHP: `/cargarCoordXY`, `/banDevCv`, `/banEditCV`, `/bandejaIPMCV`. 14 subflujos pendientes de inspección física).

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Proceso de verticalización de fibra óptica al interior de edificios y condominios residenciales/comerciales. Integra la carga de formatos masivos de Código de Viabilidad (CV) y PO de diseño Media/Baja con partidas estándar (10001-3 / DC) previas a la ejecución de obra.

### 9.1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

### 9.1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa (Gobernanza y Responsabilidad Transversal)
Define la distribución de responsabilidades en cada hito de verticalización de edificios (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa de Cableado Edificios | Gestor Integratel | Jefe Obra EECC | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Carga Masiva CV & PO Diseño** | **A / R** | I | - | - | **C** (Auto-Carga) |
| **2. Diseño Vertical & Cotización Baremo** | I | **A / R** | - | - | **C** (Validación Partidas) |
| **3. Aprobación Cotización Vertical** | **A / R** | I | - | - | **C** (Sol. OC) |
| **4. Creación OC en SAP ERP** | I | I | **A / R** | - | **A** (Estado EN OBRA) |
| **5. Cableado Montantes & Liquidación** | I | **A / R** | - | - | **C** (Pre-Liquidación) |
| **6. Aprobación Liquidación Obra** | **A / R** | I | - | - | **A** (Estado TERMINADO) |
| **7. Proceso de Firma Digital de Actas** | I | R (Firma N1) | - | **A / R** (Firmas N2-N4) | **A** (Sincronización) |
| **8. Certificación Contable en SAP** | I | I | **A / R** | - | **A** (Estado CERTIFICADO) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane (Seguridad e Interfaz Target)
Sincroniza los actores de la matriz RACI con los perfiles oficiales del dominio Red Fija (`gics_sisego_db`):

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_integratel` | Gestor Integratel | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:edificios:create`, `approve` |
| `sub_eecc` | Jefe de Obra EECC | `ID: 91 - JEFE DE OBRA EECC` | **R** | `fija:edificios:execute`, `sign` |
| `sub_getec` | Gestor GETEC | `ID: 97 - GESTOR GETEC` | **A** | `fija:oc:manage`, `certify` |
| `sub_firmantes` | Aprobadores TDP | `ID: 8 - APROBADORES` | **A / R** | `fija:liquidacion:sign` |

#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Edificio Viabilizado"]
        act_reg_edif["📋 Registro de Obra Edificios<br>(Carga Masiva CV y PO Diseño Media/Baja)"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_val_liq["📋 Validación de Liquidación"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_diseno_vertical["📋 Diseño Vertical y Permisos de Junta de Propietarios<br>(Partidas 10001-3 / DC)"]
        act_cotizar["📋 Cotización de Partidas Verticales (Baremo)"]
        act_ejec_vertical["📋 Cableado y Verticalización (MDU)"]
        act_liquidar["📋 Liquidación de Obra y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ REGISTRADO"]
        st_en_aprob["🏷️ EN APROBACIÓN"]
        st_pdt_oc["🏷️ PDT. OC"]
        st_en_obra["🏷️ EN OBRA"]
        st_pre_liq["🏷️ PRE-LIQUIDADO"]
        st_terminado["🏷️ TERMINADO"]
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

    start_node --> act_reg_edif
    act_reg_edif --> st_reg
    st_reg --> act_diseno_vertical
    act_diseno_vertical --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_vertical
    act_ejec_vertical --> act_liquidar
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
    st_certificado --> end_node["🔴 Fin Cableado Edificios"]
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Cableado de Edificios
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

#### 9.9.3 Matriz de Estados, Atributos de Negocio y Transiciones

### 9.3.1 Matriz de Estados y Transiciones Operativas
| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRO` | Carga masiva CV y PO diseño | `REGISTRADO` | Parametrización de partidas 10001-3 / DC (`RN-FIJ-016`) |
| 2 | `REGISTRADO` | EECC elabora diseño y cotiza | `EN APROBACIÓN` | Carga de cotización de verticalización |
| 3 | `EN APROBACIÓN` | Integratel valida cotización | `PDT. OC` | Generación de solicitud Creación OC |
| 4 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Asignación de Cesta y OC |
| 5 | `EN OBRA` | EECC cablea montantes y liquida | `PRE-LIQUIDADO` | Envío de liquidación y As-Built |
| 6 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Paso a Terminación de obra |
| 7 | `TERMINADO` | Firmas completadas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 8 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable |

### 9.3.2 Matriz de Atributos Funcionales de Interfaz por Estado
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Código de Viabilidad (CV)** | Alfanumérico (15) | **Sí** | `REGISTRADO` | Gestor Integratel | `RN-FIJ-016` (Carga masiva CV) |
| **Partidas MDU (10001-3 / DC)** | Catálogo Seleccionable | **Sí** | `REGISTRADO` / `EN APROBACIÓN` | EECC | Baremo oficial de verticalización |
| **Planos Montantes (As-Built)** | PDF / DWG | **Sí** | `PRE-LIQUIDADO` | EECC | Obligatorio para aprobar liquidación |
| **Firmas Digitales (N1 a N4)** | Token Criptográfico | **Sí** | `TERMINADO` | Aprobadores TDP & EECC | `RN-GLO-002` (Secuencia jerárquica) |

### 9.3.3 Acciones UI y Eventos Disparadores por Estado
| Estado Actual | Acción / Botón Disparador UI | Actor Autorizado | Estado Destino | Evento de Dominio Publicado |
| :--- | :--- | :--- | :--- | :--- |
| `REGISTRO` | Botón `[Carga Masiva CV]` | Gestor Integratel | `REGISTRADO` | `fija.edificios.cv_cargado` |
| `REGISTRADO` | Botón `[Enviar Cotización Vertical]` | Jefe EECC | `EN APROBACIÓN` | `fija.edificios.cotizacion_enviada` |
| `EN APROBACIÓN` | Botón `[Aprobar Cotización]` | Gestor Integratel | `PDT. OC` | `fija.edificios.cotizacion_aprobada` |
| `TERMINADO` | Botón `[Firmar Acta Edificio]` | Firmantes TDP | `EN CERTIFICACIÓN` | `fija.edificios.firmas_completadas` |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Partida MDU no homologada en el catálogo Baremo. | Rechaza carga masiva y marca línea inválida. | `MSG-FIJ-016A` |
| `EXC-02` | Falta de permiso de Junta de Propietarios adjunto. | Detiene pase a `PDT. OC`. | `MSG-FIJ-016B` |
| `EXC-03` | Rechazo de cotización por costo excesivo MO. | Retorna obra a estado `REGISTRADO` para ajuste. | `MSG-FIJ-016C` |

#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Catastro Inmobiliario / GIS:** Validación de códigos de edificio y montantes internas.
- **SAP ERP:** Emisión de órdenes de compra para verticalización FTTH.
- **AWS MSK:** Tópicos `fija.edificios.cv_cargado`, `fija.edificios.oc_atendida`, `fija.edificios.certificado`.

#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).