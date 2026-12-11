---
flow_id: "FL-FIJ-SUB-042-05-RECHAZO-DEFINITIVO-CANCELACION"
name: "Sub-Flujo de Rechazo Definitivo y Cancelación Terminal de Obra"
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
  - "HU-FIJ-042-05"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC - INFORMADO)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-03"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-042-05"
legacy_trace:
  route: "/validarCotizacion"
  controller: "C_validar_cotizacion"
  method: "index"
  permission_db_id: 115
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_validar_cotizacion"]
---

# Sub-Flujo de Rechazo Definitivo y Cancelación Terminal de Obra (`/validarCotizacion` - Acción 2)

> **Identificador del Flujo:** `FL-FIJ-SUB-042-05-RECHAZO-DEFINITIVO-CANCELACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso DB:** Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). | **Ruta:** `/validarCotizacion` (`accion = 2`)  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-validar_cotizacion_red.md`](../cotizacion-validar_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-042-05`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-VAL-03`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento de desestimación técnica y financiera definitiva de un requerimiento de Red Fija cuando la obra resulta técnica, regulatoria o comercialmente inviable. Este subproceso permite al Gestor Integratel de Telefónica registrar una justificación mandatoria en un diálogo modal, conmutar el estado del expediente en el maestro de obras (`planobra.idEstadoPlan`) al estado canónico terminal `Cancelado` (`6` según catálogo maestro SSOT), actualizar el registro en `planobra_cotizacion` a situación `rechazada` (`6`), asentar el evento en la bitácora inmutable (`log_cotizacion` / `log_validacion_cotizacion`) y culminar de manera irreversible el ciclo de vida del Itemplan, retirándolo de las consolas operativas activas.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Integratel (TDP - ID: 92) | Empresa Colaboradora (EECC) | HubLean Core / Backend |
|---|:---:|:---:|:---:|
| **1. Disparo de Rechazo y Captura de Justificación** | **A / R** | - | **S** (Valida ingreso no vacío máx. 500 car.) |
| **2. Mutación Transaccional a Cancelado** | **A** | **I** (Notificado de cancelación) | **A / R** (Conmuta `planobra.estado Rechazado/Cancelado [ID: 6]` y `planobra_cotizacion.estado = '6'`) |
| **3. Cierre de Ciclo de Vida y Asiento en Bitácora** | I | - | **S** (Registra log 6 y purga de bandejas activas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
2. **Estado de Plan de Obra (`RN-FIJ-001`):** Itemplan en estado inicial `Pre Registro` (estado Pendiente de Validación [ID: 8] según catálogo maestro oficial SSOT) con cotización enviada por la contrata (`planobra_cotizacion.estado = '3'`: enviado para revisión).
3. **Justificación Técnica Obligatoria (`RN-VAL-03`):** El gestor debe insertar obligatoriamente el motivo de rechazo de máximo 500 caracteres; no se admiten campos vacíos ni únicamente con espacios (`MSG-FIJ-845`).

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Interacción en Consola y Captura de Justificación en Modal
1. En la fila del expediente en `/valCoti`, el Gestor TDP pulsa el ícono de rechazo (círculo con equis) en la columna 14 (`rechazarCotizacion`).
2. El sistema despliega el diálogo modal interactivo SweetAlert:
   - Título: *"Motivo de rechazo"*
   - Instrucción: *"Ingrese el motivo del rechazo para continuar."*
   - Requerimiento de entrada: Insertar motivo de rechazo de máximo 500 caracteres (campo mandatorio).
   - Botón Primario: `[ Si, rechazar! ]` (clase `btn btn-primary`).
   - Botón Secundario: Cancelar (clase `btn btn-secondary`).
3. Si el operador presiona el botón de confirmación sin haber ingresado texto, el validador frontend bloquea la operación emitiendo el mensaje literal: *"Debe ingresar un motivo."* (`MSG-FIJ-845`).
4. Al ingresar la justificación técnica (hasta 500 caracteres) y pulsar `[ Si, rechazar! ]`, se transmite la petición asíncrona hacia `/validarCotizacion` con el código resolutivo de rechazo (`accion = 2`), el identificador del Itemplan y el texto fundamentado.

### 3.2 Persistencia Transaccional y Cierre de Obra en Backend
1. El backend procesa los parámetros y valida los privilegios del operador (Permiso DB 115).
2. Se actualiza el registro en `planobra_cotizacion` fijando `estado = '6'` (`rechazada`) y registrando la fecha y usuario de dictamen.
3. Se actualiza el maestro de obras conmutando el estado general en `planobra.idEstadoPlan` al valor `6` (`Cancelado` según `catalogo_maestro_fija.json`), fijando fecha y usuario de cancelación.
4. Se inserta un asiento inmutable en la bitácora de auditoría (`log_cotizacion` con acción `6`: `RECHAZO DE COTIZACION`, y en `log_validacion_cotizacion`) guardando el motivo de rechazo ingresado literalmente.
5. Se confirma la transacción definitiva en base de datos (`commit`).
6. El sistema retira el expediente de la bandeja `/valCoti` y culmina de forma irreversible cualquier trámite operativo o presupuestal vinculado a la obra.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Dictamen de Rechazo Definitivo"]) --> ClicRechazar["Operador Acciona Control de Rechazo (Columna 14)"]
    ClicRechazar --> ModalSwal["Desplegar Modal SweetAlert 'Motivo de rechazo'"]
    ModalSwal --> IngresarTexto["Operador Digita Motivo de Rechazo (Máx. 500 Caracteres)"]
    
    IngresarTexto --> ValidarVacio{"¿Campo Motivo No Vacío?"}
    ValidarVacio -- "No" --> AlertaVacio["SweetAlert Bloquea: 'Debe ingresar un motivo.' (MSG-FIJ-845)"]
    AlertaVacio --> ModalSwal
    
    ValidarVacio -- "Sí" --> EnviarBackend["Transmitir Petición Asíncrona (accion = 2)"]
    EnviarBackend --> MutarCotizacion["Actualizar planobra_cotizacion (estado = '6': Rechazada)"]
    MutarCotizacion --> ConmutarPlanObra["Conmutar planobra.estado Rechazado/Cancelado [ID: 6] (Cancelado)"]
    ConmutarPlanObra --> RegistrarLog["Insertar Asiento Inmutable en log_cotizacion (Acción 6)"]
    RegistrarLog --> PurgarBandeja["Retirar Definitivamente Itemplan de Consola /valCoti"]
    PurgarBandeja --> Fin(["🔴 Fin: Obra Cancelada Terminalmente sin Tramitación Posterior"])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel TDP Perfil Gestor de Cotizaciones / TDP [92]
    participant UI as Consola Web (/valCoti)
    participant Modal as Diálogo Modal SweetAlert
    participant Backend as Controlador C_validar_cotizacion
    participant DB as Modelo m_validar_cotizacion
    participant Log as Bitácora log_cotizacion
    actor EECC as Empresa Colaboradora (EECC)

    Gestor->>UI: Clic en ícono de rechazo (círculo con equis)
    UI->>Modal: Despliega modal 'Motivo de rechazo'
    Gestor->>Modal: Inserta motivo de rechazo de máximo 500 caracteres y pulsa [ Si, rechazar! ]
    Modal->>Backend: Envía petición /validarCotizacion (accion=2, itemplan, motivo)
    Backend->>DB: Actualiza planobra_cotizacion a estado '6' (Rechazada)
    Backend->>DB: Conmuta planobra.idEstadoPlan a 6 (Cancelado)
    Backend->>Log: Inserta registro inmutable en log_cotizacion (acción 6, motivo)
    Backend-->>UI: Retorna confirmación de cancelación definitiva
    UI->>UI: Retira expediente de la grilla DataTables
    UI-->>Gestor: Notifica cancelación terminal exitosa
    Note over DB,EECC: La obra queda cancelada inmutablemente (estado Rechazado/Cancelado [ID: 6]) y cesa toda tramitación
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/validarCotizacion` | Envío de acción resolutiva de rechazo (`accion = 2`) con motivo |
| **Controlador** | PHP CodeIgniter | `C_validar_cotizacion -> validarCotizacion` | Cancelación de obra y coordinación de auditoría |
| **Repositorio Cotización** | Motor Transaccional | `planobra_cotizacion` | Actualización de situación a rechazada (`estado = '6'`) |
| **Maestro de Obras** | Motor Transaccional | `planobra` | Conmutación de estado a cancelado (estado Rechazado/Cancelado [ID: 6] según catálogo SSOT) |
| **Bitácora Transaccional**| Modelo de Auditoría | `log_cotizacion` / `log_validacion_cotizacion` | Asiento inmutable con acción 6 y motivo de rechazo |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Justificación en Blanco** | `MSG-FIJ-845` | Campo de motivo de rechazo vacío o espacios | Control Operativo | SweetAlert bloquea confirmación | `"Debe ingresar un motivo."` |
| **Caducidad de Sesión** | `MSG-FIJ-841` | Sesión inactiva al momento de confirmar rechazo | Seguridad y Accesos TI | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Error Transaccional** | `MSG-FIJ-086` | Falla en persistencia de cancelación en base de datos | Soporte Técnico / Base de Datos | Emite alerta descriptiva y preserva estado previo | `"Hubo un error al procesar el rechazo de la cotización."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo motivo de rechazo técnico debe registrarse inmutablemente en la bitácora del expediente (`log_cotizacion` acción 6).
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** El estado `Cancelado` (estado Rechazado/Cancelado [ID: 6] según `catalogo_maestro_fija.json`) es terminal e irreversible en el ciclo de vida del Itemplan.
- **`RN-VAL-03` (Rechazo Definitivo y Cancelación de Obra):** El rechazo exige el ingreso obligatorio de justificación técnica (máximo 500 caracteres), actualiza `planobra_cotizacion` a rechazada (`estado = '6'`) y conmuta el Itemplan a cancelado (estado Rechazado/Cancelado [ID: 6]), culminando definitivamente el proceso.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Rechazo Definitivo y Cancelación Terminal de Obra [HU-FIJ-042-05]
* **Propósito Operativo:** Permitir al Gestor Integratel desestimar y cancelar definitivamente una obra de Red Fija técnica o comercialmente inviable, asegurando el cese de compromisos contractuales y el archivo inmutable del expediente.
* **Criterios de Entrada:** Cotización en `/valCoti`. Clic en ícono de rechazo e ingreso de justificación en diálogo modal.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Preventiva:** Bloquea confirmaciones con motivo vacío o espacios en blanco (máx. 500 caracteres).
  - **Eje 2: Asiento Forense Inmutable:** Registra código de acción 6 y el motivo literal en `log_cotizacion` y `log_validacion_cotizacion`.
  - **Eje 3: Conmutación Terminal SSOT:** Conmuta `planobra.idEstadoPlan` a `6` (`Cancelado` según catálogo maestro) y actualiza `planobra_cotizacion` a estado `6` (`rechazada`), retirando la obra de todas las bandejas operativas activas.
* **Resultado y Efecto de Negocio:** Cierre definitivo de requerimientos inviables y saneamiento de cartera de obras en Red Fija.
* 📌 **Traza Legacy de Verificación:** Controlador `C_validar_cotizacion.php` (`validarCotizacion`), modelos `m_validar_cotizacion.php`, `planobra_cotizacion` y `log_cotizacion`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Cartera General de Obras:** Archiva el expediente en estado cancelado (estado Rechazado/Cancelado [ID: 6]) sin posibilidad de reactivación.
2. **Historial de Auditoría:** Permite a la contrata e interesados consultar el motivo de cancelación dictaminado por Telefónica.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Cancelación Exitosa de Obra por Inviabilidad Técnica
* **Dado que** una obra cotizada resulta inviable técnica o comercialmente,
* **Cuando** el Gestor TDP acciona el botón de rechazo, inserta el motivo de rechazo de máximo 500 caracteres en el modal y pulsa `[ Si, rechazar! ]`,
* **Entonces** el sistema actualiza `planobra_cotizacion` a estado `6` (rechazada), conmuta el estado de la obra a `Cancelado` (`planobra.estado Rechazado/Cancelado [ID: 6]`), asienta el log con acción 6 y retira el expediente de la consola.

#### Escenario 2: Intento de Rechazo Sin Justificación
* **Dado que** el operador abre el modal de rechazo en `/valCoti`,
* **Cuando** omite digitar texto y presiona `[ Si, rechazar! ]`,
* **Entonces** el diálogo SweetAlert bloquea la operación emitiendo la notificación preventiva *"Debe ingresar un motivo."* (`MSG-FIJ-845`).
