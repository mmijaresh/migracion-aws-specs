---
flow_id: "FL-FIJ-SUB-042-03-APROBACION-COTIZACION-OC-SAP"
name: "Sub-Flujo de Dictamen de Aprobación y Emisión de Solicitud OC SAP"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 115
permission_parent_id: 230
module_id: 2
route: "/validarCotizacion"
legacy_controller: "cf_cotizacion/C_validar_cotizacion"
legacy_view: "vf_cotizacion/v_validar_cotizacion"
legacy_model: "mf_cotizacion/m_validar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
child_stories:
  - "HU-FIJ-042-03"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "MÓDULO DE SOLICITUDES OC / SAP ERP"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-VAL-02"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "carga_masiva", "robot"]
legacy_trace:
  route: "/validarCotizacion"
  controller: "C_carga_archivo_robot"
  method: "validarCotizacion"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Dictamen de Aprobación y Emisión de Solicitud OC SAP (`/validarCotizacion` - Acción 1)

> **Identificador del Flujo:** `FL-FIJ-SUB-042-03-APROBACION-COTIZACION-OC-SAP`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso DB:** Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). | **Ruta:** `/validarCotizacion` (`accion = 1`)  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-validar_cotizacion_red.md`](../cotizacion-validar_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-042-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-VAL-02`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el circuito de aprobación formal de la propuesta económica de una obra de Red Fija por parte del Gestor Integratel de Telefónica. Este subproceso evalúa la suficiencia del importe de Mano de Obra, comprueba la inexistencia de trámites de compras previos, clasifica inequívocamente la naturaleza financiera de la obra (CAPEX vs OPEX), fiscaliza la disponibilidad de presupuesto en la estructura financiera correspondiente (Elementos PEP para CAPEX o Cuentas OPEX con Centro de Costos para OPEX), y consolida los costos autorizados en el expediente disparando de manera automatizada la Solicitud de Creación de Orden de Compra (OC) hacia SAP ERP, transicionando el Itemplan al estado operativo de compras.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Integratel (TDP - ID: 92) | Sistema SAP ERP / Compras | HubLean Core / Backend |
|---|:---:|:---:|:---:|
| **1. Disparo de Aprobación y Confirmación Modal** | **A / R** | - | **S** (Despliega diálogo irreversible) |
| **2. Clasificación Presupuestal (CAPEX vs OPEX)** | I | - | **A / R** (Evalúa `subproyecto.flg_opex`) |
| **3. Validación de Saldos (PEP o Cuenta OPEX)** | **A** | - | **S** (Valida `monto_temporal >= monto_mo`) |
| **4. Generación de Solicitud de OC y Transaccionalidad** | **A** | **I** (Recibe solicitud de compra) | **A / R** (Emite correlativo y actualiza estados) |
| **5. Asiento en Bitácora Forense** | I | - | **S** (Registra evento inmutable en log 8) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
2. **Estado de Plan de Obra (`RN-FIJ-001`):** Itemplan en estado `Pre Registro` (Estado: En Obra [3] según catálogo maestro oficial SSOT) con cotización enviada (`planobra_cotizacion.estado = '3'`: enviado para revisión).
3. **Monto Positivo (`RN-VAL-02`):** El importe de Mano de Obra (`monto_mo`) debe ser estrictamente mayor a 0.00 (`MSG-FIJ-843`).
4. **Unicidad de Solicitud:** La obra no debe contar con solicitud de creación de OC previa (`MSG-FIJ-844`).
5. **Cobertura Presupuestal Diferenciada:**
   - **Para Obras CAPEX (`flg_opex == 1` o null):** Saldo temporal en Elemento PEP suficiente (`monto_temporal >= monto_mo`), o habilitación de bandera de quiebre presupuestal (`flg_red_quiebre = 1`).
   - **Para Obras OPEX (`flg_opex == 2`):** Saldo temporal suficiente en la Cuenta OPEX asignada (`cuenta_opex_pex.monto_temporal >= monto_mo`) vinculada al subproyecto.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Interacción en Consola y Cuadro de Diálogo Irreversible
1. En la fila del Itemplan en `/valCoti`, el Gestor TDP hace clic en el ícono de aprobación (check) en la columna 14 (`aceptarCotizacion`).
2. El sistema despliega un diálogo modal de confirmación SweetAlert:
   - Título: *"Está seguro de Aprobar la Cotizacion?"*
   - Advertencia: *"Recuerde que una vez aceptada la cotizacion no podra revertir!"*
   - Botón Primario: `[ Si, aceptar! ]` (clase `btn btn-primary`).
   - Botón Secundario: `btn btn-secondary` (cancelación de acción).
3. El operador pulsa `[ Si, aceptar! ]`, disparando la petición asíncrona hacia `/validarCotizacion` con parámetros de obra y código de acción resolutiva (`accion = 1`).

### 3.2 Lógica de Decisión Financiera: Determinación CAPEX vs OPEX
El sistema evalúa de forma determinística la clasificación presupuestal del subproyecto asociado al Itemplan (`subproyecto.flg_opex`):

| Atributo / Criterio | Flujo de Inversión CAPEX (`flg_opex == 1` o `null`) | Flujo de Gasto Operativo OPEX (`flg_opex == 2`) |
| :--- | :--- | :--- |
| **Naturaleza Contable** | Inversión de capital en activo fijo de red fija. | Gasto operacional de mantenimiento y soporte de planta externa. |
| **Origen del Indicador** | Registro en base de datos: `subproyecto.flg_opex = 1`. | Registro en base de datos: `subproyecto.flg_opex = 2`. |
| **Estructura Presupuestal** | Elementos PEP / Grafo (`itemplan_pep2_grafo`, `peps_bolsa_pep`). | Cuentas OPEX (`cuenta_opex_pex`, `subproyectoopexitemplan`). |
| **Datos Contables Requeridos**| Código de PEP y Grafo de Inversión. | CeCo (Centro de Costos), Cuenta Contable y Área Funcional. |
| **Evaluación de Cobertura** | `monto_temporal >= monto_mo` en el Elemento PEP. | `monto_temporal >= monto_mo` en la Cuenta OPEX. |
| **Mecanismo de Quiebre** | Habilitado: si no hay saldo y `flg_red_quiebre == 1`, deriva a quiebre (`idMotivo = 91`). | No aplica quiebre automático estándar; requiere saldo directo en cuenta OPEX. |
| **Procedimiento de Solicitud OC** | Inserción directa en `solicitud_orden_compra` con `tipo_solicitud = 1`. | Invocación de SP `createOCToItemplanOpexIndividual` / `createOCToItemplanOpexBanCoti`. |
| **Persistencia en Base de Datos** | Actualiza `planobra` y vincula solicitud estándar. | Actualiza `planobra`, `planobra_cotizacion` e inyecta `idCuentaOpex`. |

### 3.3 Generación de Solicitud de OC y Persistencia Transaccional
1. Habiendo superado la validación presupuestal (sea por cobertura PEP/Quiebre o por saldo en Cuenta OPEX):
   - El sistema genera el código correlativo oficial de Solicitud de Creación de OC para SAP ERP (`m_utils -> getNextCodSolicitud`).
   - Inserta la cabecera en el repositorio de compras (`solicitud_orden_compra`) con tipo de solicitud `CREACION_OC` (`1`) y estado inicial `PENDIENTE` (`1`).
   - Inserta el detalle de vinculación en `itemplan_x_solicitud_oc` y la estructura contable en `sap_detalle`.
   - Actualiza la cotización en `planobra_cotizacion` a `estado = '4'` (`aprobado`), registrando usuario y fecha de aprobación (`usua_aprueba_cotizacion`, `fecha_aprueba_cotizacion`).
   - Persiste los costos consolidados de Mano de Obra y Materiales en el maestro de obras (`planobra`), asignando el código de solicitud y estado operativo pendiente.
   - Asienta un registro inmutable en la bitácora (`log_cotizacion` con acción `8`: `APROBACION DE COTIZACION`, y `log_validacion_cotizacion`).
2. Se confirma la operación transaccional definitiva en base de datos (`commit`).
3. El servidor notifica éxito al frontend y retira automáticamente la obra de la bandeja de validación.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Dictamen de Aprobación"]) --> ClicCheck["Operador Acciona Control de Aprobación"]
    ClicCheck --> ModalSwal["Desplegar Modal SweetAlert de Confirmación Irreversible"]
    ModalSwal --> Confirmar{"¿Confirma aprobación Si, aceptar?"}
    
    Confirmar -- "No" --> Cancelar["Cerrar Diálogo y Preservar Fila en Bandeja"]
    Confirmar -- "Sí" --> ValidarMO{"¿Monto MO > 0.00?"}
    
    ValidarMO -- "No" --> AlertaMO["Bloquear con Alerta MSG-FIJ-843"]
    ValidarMO -- "Sí" --> ValidarOC{"¿Registra Solicitud OC Previa?"}
    
    ValidarOC -- "Sí" --> AlertaOC["Bloquear con Alerta MSG-FIJ-844"]
    ValidarOC -- "No" --> EvaluarTipo{"¿Clasificación Financiera?"}
    
    EvaluarTipo -- "CAPEX (flg_opex = 1)" --> ConsultarPEP["Identificar Elemento PEP Asignado"]
    ConsultarPEP --> EvaluarSaldoPEP{"¿Saldo PEP Suficiente?"}
    EvaluarSaldoPEP -- "No / Sin Bandera Quiebre" --> BloquearFondos["Detener Aprobación: MSG-FIJ-846"]
    EvaluarSaldoPEP -- "No / Con Bandera Quiebre" --> RegistrarQuiebre["Asignar Motivo Quiebre 91"]
    EvaluarSaldoPEP -- "Sí / Saldo Conforme" --> GenerarSolicitud["Generar Código Solicitud OC CAPEX"]
    RegistrarQuiebre --> GenerarSolicitud
    
    EvaluarTipo -- "OPEX (flg_opex = 2)" --> ConsultarCuentaOpex["Identificar Cuenta OPEX (CeCo/Cuenta/Área)"]
    ConsultarCuentaOpex --> EvaluarSaldoOpex{"¿Saldo Cuenta OPEX Suficiente?"}
    EvaluarSaldoOpex -- "No" --> BloquearOpex["Detener Aprobación: Fondos OPEX Insuficientes"]
    EvaluarSaldoOpex -- "Sí" --> GenerarSolicitudOpex["Ejecutar Procedimiento Solicitud OC OPEX"]
    
    GenerarSolicitud --> MutarDB["Persistir Aprobación en planobra_cotizacion, Costos y Log 8"]
    GenerarSolicitudOpex --> MutarDB
    MutarDB --> DispararSAP["Transmitir Solicitud hacia Módulo SAP ERP"]
    DispararSAP --> RetirarBandeja["Retirar Itemplan de Consola /valCoti"]
    RetirarBandeja --> Fin(["🔴 Fin: Obra en Estado Pendiente de OC"])
    
    Cancelar --> Fin
    AlertaMO --> Fin
    AlertaOC --> Fin
    BloquearFondos --> Fin
    BloquearOpex --> Fin
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel TDP Perfil Gestor de Cotizaciones / TDP [92]
    participant UI as Consola Web (/valCoti)
    participant Modal as Diálogo SweetAlert Irreversible
    participant Backend as Controlador C_validar_cotizacion
    participant Finanzas as Módulo Financiero (PEP / Cuenta OPEX)
    participant DB as Modelo m_validar_cotizacion
    participant SAP as Módulo Solicitudes OC / SAP ERP

    Gestor->>UI: Clic en ícono de check (Aprobar)
    UI->>Modal: Despliega modal de advertencia irreversible
    Gestor->>Modal: Pulsa botón [ Si, aceptar! ]
    Modal->>Backend: Envía petición asíncrona /validarCotizacion (accion=1)
    Backend->>Backend: Valida monto_mo > 0 y ausencia de solicitud previa
    Backend->>Backend: Evalúa subproyecto.flg_opex (1=CAPEX / 2=OPEX)
    
    alt Rama CAPEX (flg_opex == 1 o null)
        Backend->>Finanzas: Consulta saldo temporal en Elemento PEP
        alt Cobertura Presupuestal PEP Exitosa
            Finanzas-->>Backend: Confirma saldo conforme (monto_temporal >= monto_mo)
            Backend->>DB: Genera código de Solicitud de OC estándar
            Backend->>SAP: Inserta registro en solicitud_orden_compra (tipo 1, estado 1)
        else Quiebre Presupuestal Habilitado
            Finanzas-->>Backend: Saldo insuficiente pero flg_red_quiebre == 1
            Backend->>DB: Asigna motivo quiebre 91 y aprueba con riesgo
            Backend->>SAP: Inserta solicitud de OC con marca de quiebre
        else Saldo Insuficiente Sin Quiebre
            Finanzas-->>Backend: Saldo insuficiente en Elemento PEP
            Backend-->>UI: Emite alerta de bloqueo financiero (MSG-FIJ-846)
        end
    else Rama OPEX (flg_opex == 2)
        Backend->>Finanzas: Consulta saldo en Cuenta OPEX (CeCo/Cuenta/Área)
        alt Cobertura Cuenta OPEX Exitosa
            Finanzas-->>Backend: Confirma saldo suficiente en bolsa OPEX
            Backend->>DB: Ejecuta procedimiento createOCToItemplanOpexIndividual
            Backend->>SAP: Registra solicitud OC OPEX con idCuentaOpex
        else Saldo Insuficiente OPEX
            Finanzas-->>Backend: Saldo insuficiente en cuenta OPEX
            Backend-->>UI: Emite alerta de fondos OPEX insuficientes
        end
    end
    
    Backend->>DB: Actualiza planobra_cotizacion a estado '4' (Aprobado)
    Backend->>DB: Persiste costos en planobra y registra bitácora (acción 8)
    Backend-->>UI: Retorna confirmación de aprobación exitosa
    UI->>UI: Retira expediente de la grilla DataTables
    UI-->>Gestor: Despliega notificación de éxito
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/validarCotizacion` | Envío de acción resolutiva de aprobación (`accion = 1`) |
| **Controlador** | PHP CodeIgniter | `C_validar_cotizacion -> validarCotizacion` | Orquestación transaccional y bifurcación presupuestal CAPEX/OPEX |
| **Repositorio Cotización** | Motor Transaccional | `planobra_cotizacion` | Actualización de cotización a aprobado (`estado = '4'`) |
| **Módulo Financiero PEP** | Modelo SQL Relacional | `m_validar_cotizacion` / `itemplan_pep2_grafo` | Validación de saldo temporal en Elemento PEP para obras CAPEX |
| **Módulo Financiero OPEX** | Modelo SQL Relacional | `cuenta_opex_pex` / `subproyectoopexitemplan` | Validación de saldo disponible en cuenta OPEX para obras OPEX |
| **Módulo SAP ERP** | Repositorio de Compras | `solicitud_orden_compra` / SP OPEX | Registro de cabecera y detalle para creación de OC (CAPEX u OPEX) |
| **Bitácora Transaccional**| Modelo de Auditoría | `log_cotizacion` / `log_validacion_cotizacion` | Asiento inmutable con acción 8 y comentario 'Aprobado' |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Mano de Obra en Cero** | `MSG-FIJ-843` | Importe de Mano de Obra igual a 0.00 | Validación Financiera | Interrumpe la aprobación y emite alerta | `"El monto de la Mano de Obra no puede Ser 0."` |
| **Solicitud de OC Previa** | `MSG-FIJ-844` | El Itemplan ya cuenta con trámite de compra en curso | Control Presupuestal | Bloquea la duplicidad de solicitudes de compra | `"ya cuenta con una solicitud de creacion."` |
| **Falta de Presupuesto PEP** | `MSG-FIJ-846` | Saldo temporal insuficiente sin bandera de quiebre en obras CAPEX | Control Presupuestal / Finanzas | Detiene la aprobación y lista PEPs sin cobertura | `"No tiene presupuesto, verificar."` |
| **Caducidad de Sesión** | `MSG-FIJ-841` | Sesión inactiva al momento de confirmar | Seguridad y Accesos TI | Redirecciona a pantalla de autenticación | `"Su sesión ha expirado, ingrese nuevamente!!"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo dictamen de aprobación asienta un registro inmutable en `log_cotizacion` (acción 8).
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** Solo cotizaciones de obras en `Pre Registro` (Estado: En Obra [3] según `catalogo_maestro_fija.json`) admiten transición formal a compras.
- **`RN-VAL-02` (Aprobación Irreversible y Disparo de Solicitud de OC):** La aprobación consolida definitivamente los importes de Mano de Obra y Materiales en el expediente de obra, actualiza `planobra_cotizacion` a aprobado (`estado = '4'`), evalúa la cobertura presupuestal según la clasificación CAPEX (`flg_opex = 1`) u OPEX (`flg_opex = 2`), emite la Solicitud de Creación de OC en SAP ERP y conmuta el estado del Itemplan a pendiente de compra.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Dictamen de Aprobación y Emisión de Solicitud OC SAP [HU-FIJ-042-03]
* **Propósito Operativo:** Brindar al Gestor Integratel de Telefónica la capacidad de aprobar formalmente la cotización de una obra de Red Fija con respaldo presupuestal (CAPEX o OPEX), asegurando la generación inmediata de la solicitud de compra ante SAP ERP.
* **Criterios de Entrada:** Cotización auditada en `/valCoti`. Clic en ícono de check y confirmación en diálogo modal SweetAlert.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Preventiva:** Verifica `monto_mo > 0` y ausencia de compras duplicadas.
  - **Eje 2: Clasificación Presupuestal CAPEX/OPEX:** Evalúa `subproyecto.flg_opex`: si es 1 valida Elemento PEP (con opción a quiebre 91); si es 2 valida Cuenta OPEX y Centro de Costos.
  - **Eje 3: Transaccionalidad Integral:** Emite correlativo oficial, genera registro en `solicitud_orden_compra` o ejecuta SP OPEX, actualiza `planobra_cotizacion` (`estado = '4'`), persiste costos en `planobra`, asienta log 8 y retira de bandeja.
* **Resultado y Efecto de Negocio:** Formalización vinculante de costos y paso automatizado a la gestión de abastecimiento en SAP.
* 📌 **Traza Legacy de Verificación:** Controlador `C_validar_cotizacion.php` (`validarCotizacion`), modelos `m_validar_cotizacion.php`, `planobra_cotizacion`, `m_utils.php` y `log_cotizacion`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Solicitudes OC SAP:** Procesa el requerimiento para adjudicación de compras mediante ROBOTOC o gestión manual.
2. **Ciclo de Vida de Obra:** Avanza el Itemplan hacia la fase de compras y diseño técnico.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Aprobación Exitosa de Obra CAPEX con Saldo Presupuestal PEP Conforme
* **Dado que** el Gestor TDP audita una cotización clasificada como CAPEX (`flg_opex = 1`) con presupuesto suficiente en su Elemento PEP,
* **Cuando** pulsa el ícono de aprobación, confirma el modal irreversible y la obra carece de solicitudes previas,
* **Entonces** el sistema actualiza `planobra_cotizacion` a aprobado (`estado = '4'`), genera la Solicitud de Creación de OC en SAP, actualiza costos en `planobra` y retira la obra de la bandeja.

#### Escenario 2: Aprobación Exitosa de Obra OPEX con Saldo en Cuenta OPEX
* **Dado que** el Gestor TDP audita una cotización clasificada como OPEX (`flg_opex = 2`) con presupuesto disponible en su Cuenta OPEX asignada,
* **Cuando** pulsa el ícono de aprobación y confirma el modal irreversible,
* **Entonces** el sistema actualiza `planobra_cotizacion` a aprobado (`estado = '4'`), ejecuta el procedimiento de compras OPEX con imputación al Centro de Costos correspondiente, persiste costos en `planobra` y retira el expediente de la grilla.

#### Escenario 3: Bloqueo Operativo por Falta de Presupuesto
* **Dado que** una obra cotizada no dispone de saldo temporal (en Elemento PEP o Cuenta OPEX según corresponda) y no califica a quiebre presupuestal,
* **Cuando** el Gestor TDP intenta aprobar la cotización,
* **Entonces** el sistema interrumpe la transacción, emite la alerta `MSG-FIJ-846` y mantiene el expediente en bandeja para subsanación financiera.
