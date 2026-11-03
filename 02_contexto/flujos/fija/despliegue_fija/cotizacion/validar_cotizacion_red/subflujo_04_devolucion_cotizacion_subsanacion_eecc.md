---
flow_id: "FL-FIJ-SUB-042-04-DEVOLUCION-COTIZACION-SUBSANACION"
name: "Sub-Flujo de Dictamen de Devolución para Subsanación por Contrata"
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
  - "HU-FIJ-042-04"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC - PROVEEDOR)"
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
    - "HU-FIJ-042-04"
legacy_trace:
  route: "/validarCotizacion"
  controller: "C_validar_cotizacion"
  method: "index"
  permission_db_id: 115
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_validar_cotizacion"]
---

# Sub-Flujo de Dictamen de Devolución para Subsanación por Contrata (`/validarCotizacion` - Acción 3)

> **Identificador del Flujo:** `FL-FIJ-SUB-042-04-DEVOLUCION-COTIZACION-SUBSANACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso DB:** Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). | **Ruta:** `/validarCotizacion` (`accion = 3`)  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-validar_cotizacion_red.md`](../cotizacion-validar_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-042-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-VAL-03`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el circuito de retroalimentación y devolución de una propuesta económica de Red Fija a la Empresa Colaboradora cuando el Gestor de Obra de Telefónica identifica inconsistencias técnicas, omisiones de sustento documental o divergencias en los metrados que requieren subsanación por la contrata. Este subproceso asegura el registro obligatorio de observaciones cualitativas, actualiza la situación en `planobra_cotizacion` a estado devuelto (`5`), asienta el evento en la bitácora inmutable (`log_cotizacion` / `log_validacion_cotizacion`) y retorna la custodia operativa del expediente a la contrata para su reformulación en `/reCoti`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | HubLean Core / Backend |
|---|:---:|:---:|:---:|
| **1. Disparo de Devolución y Registro de Motivo** | **A / R** | - | **S** (Valida ingreso no vacío máx. 500 car.) |
| **2. Actualización Transaccional a Devuelto** | **A** | **I** (Recibe expediente devuelto) | **A / R** (Actualiza `planobra_cotizacion.estado = '5'`) |
| **3. Asiento en Bitácora y Retiro de Bandeja** | I | - | **S** (Registra log 7 y transfiere a `/reCoti`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
2. **Estado de Plan de Obra (`RN-FIJ-001`):** Itemplan en estado `Pre Registro` (estado Pendiente de Validación [ID: 8] según catálogo maestro oficial SSOT) con cotización enviada (`planobra_cotizacion.estado = '3'`: enviado para revisión).
3. **Observación Fundamentada (`RN-VAL-03`):** El operador debe ingresar obligatoriamente el motivo de devolución de máximo 500 caracteres (`MSG-FIJ-845`).

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Interacción en Consola y Captura de Motivo en Modal
1. En la fila del expediente observado en `/valCoti`, el Gestor TDP pulsa el ícono de devolución (flecha curva hacia atrás) en la columna 14 (`devolverCotizacion`).
2. El sistema despliega el diálogo modal interactivo SweetAlert:
   - Título: *"Motivo de devolucion"*
   - Instrucción: *"Ingrese el motivo de la devolucion para continuar."*
   - Requerimiento de entrada: Insertar motivo de devolución de máximo 500 caracteres (campo mandatorio).
   - Botón Primario: `[ Si, devolver! ]` (clase `btn btn-primary`).
   - Botón Secundario: Cancelar (clase `btn btn-secondary`).
3. Si el operador presiona el botón de confirmación sin texto, el validador frontend rechaza la acción con el mensaje literal: *"Debe ingresar un motivo."* (`MSG-FIJ-845`).
4. Al ingresar el texto explicativo (hasta 500 caracteres) y pulsar `[ Si, devolver! ]`, se transmite la petición asíncrona hacia `/validarCotizacion` con el código de acción operativa (`accion = 3`), el identificador del Itemplan y el motivo digitado.

### 3.2 Persistencia Transaccional y Transferencia de Custodia
1. El backend procesa los parámetros y valida la sesión del usuario (Permiso DB 115).
2. Se actualiza el registro en `planobra_cotizacion` estableciendo `estado = '5'` (`devuelta`), registrando el timestamp y usuario responsable.
3. Se inserta un asiento inmutable en la bitácora de auditoría (`log_cotizacion` con acción `7`: `DEVOLUCION DE COTIZACION`, y en `log_validacion_cotizacion`) con la justificación literal ingresada por el gestor.
4. El sistema retira el expediente de la bandeja de validación (`/valCoti`).
5. La obra se conmuta operativamente a situación `DEVUELTO` en la consola de registro (`/reCoti`), donde la contrata podrá consultar el historial de observaciones y reajustar los costos o evidencias para un nuevo despacho.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Dictamen de Devolución"]) --> ClicDevolver["Operador Acciona Control de Devolución (Columna 14)"]
    ClicDevolver --> ModalSwal["Desplegar Modal SweetAlert 'Motivo de devolucion'"]
    ModalSwal --> IngresarTexto["Operador Digita Motivo de Devolución (Máx. 500 Caracteres)"]
    
    IngresarTexto --> ValidarVacio{"¿Campo Motivo No Vacío?"}
    ValidarVacio -- "No" --> AlertaVacio["SweetAlert Bloquea: 'Debe ingresar un motivo.' (MSG-FIJ-845)"]
    AlertaVacio --> ModalSwal
    
    ValidarVacio -- "Sí" --> EnviarBackend["Transmitir Petición Asíncrona (accion = 3)"]
    EnviarBackend --> MutarCotizacion["Actualizar planobra_cotizacion (estado = '5': Devuelta)"]
    MutarCotizacion --> RegistrarLog["Insertar Asiento Inmutable en log_cotizacion (Acción 7)"]
    RegistrarLog --> TransferirCustodia["Retirar de /valCoti y Habilitar Subsanación en /reCoti"]
    TransferirCustodia --> Fin(["🔴 Fin: Obra Devuelta a Contrata para Subsanación"])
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

    Gestor->>UI: Clic en ícono de devolución (flecha curva)
    UI->>Modal: Despliega modal 'Motivo de devolucion'
    Gestor->>Modal: Inserta motivo de devolución de máximo 500 caracteres y pulsa [ Si, devolver! ]
    Modal->>Backend: Envía petición /validarCotizacion (accion=3, itemplan, motivo)
    Backend->>DB: Actualiza planobra_cotizacion a estado '5' (Devuelta)
    Backend->>Log: Inserta registro inmutable en log_cotizacion (acción 7, motivo)
    Backend-->>UI: Retorna confirmación de devolución conforme
    UI->>UI: Retira expediente de la grilla DataTables
    UI-->>Gestor: Notifica devolución exitosa
    Note over DB,EECC: El expediente retorna a /reCoti donde la EECC visualiza observaciones y subsana
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/validarCotizacion` | Envío de acción de devolución (`accion = 3`) con motivo |
| **Controlador** | PHP CodeIgniter | `C_validar_cotizacion -> validarCotizacion` | Transición de estado y coordinación de auditoría |
| **Repositorio Cotización** | Motor Transaccional | `planobra_cotizacion` | Mutación de estado a devuelta (`estado = '5'`) |
| **Bitácora Transaccional**| Modelo de Auditoría | `log_cotizacion` / `log_validacion_cotizacion` | Asiento inmutable con acción 7 y motivo de observación |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Motivo en Blanco** | `MSG-FIJ-845` | Campo de texto de devolución vacío o espacios | Control Operativo | SweetAlert bloquea confirmación | `"Debe ingresar un motivo."` |
| **Caducidad de Sesión** | `MSG-FIJ-841` | Sesión expirada al momento de confirmar | Seguridad y Accesos TI | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Falla en Persistencia** | `MSG-FIJ-086` | Error transaccional en base de datos | Soporte Técnico / Base de Datos | Emite alerta descriptiva y preserva estado previo | `"Hubo un error al procesar la devolución de la cotización."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo motivo de devolución debe registrarse inmutablemente en la bitácora del expediente (`log_cotizacion` acción 7).
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** La devolución mantiene el Itemplan en `Pre Registro` (estado Pendiente de Validación [ID: 8] según `catalogo_maestro_fija.json`), transfiriendo la custodia de la cotización a la contrata.
- **`RN-VAL-03` (Justificación Obligatoria de Observaciones):** La devolución exige el registro mandatorio del motivo (máximo 500 caracteres) y commuta `planobra_cotizacion` a estado devuelto (`estado = '5'`), habilitando la re-edición por la EECC.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Dictamen de Devolución para Subsanación por Contrata [HU-FIJ-042-04]
* **Propósito Operativo:** Proveer al Gestor de Obra de Telefónica el mecanismo de rechazo técnico parcial (devolución) para exigir subsanaciones a la contrata sin anular la obra.
* **Criterios de Entrada:** Cotización en `/valCoti`. Clic en ícono de devolución en columna 14 e ingreso de motivo en diálogo modal.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Preventiva:** Bloquea confirmaciones con motivo vacío o espacios en blanco (máx. 500 caracteres).
  - **Eje 2: Asiento Forense Inmutable:** Registra código de acción 7 y el texto de observación en `log_cotizacion` y `log_validacion_cotizacion`.
  - **Eje 3: Mutación Transaccional:** Actualiza `planobra_cotizacion` a estado `5` (`devuelta`) y transfiere la custodia del expediente a `/reCoti`.
* **Resultado y Efecto de Negocio:** Eficiencia operativa mediante ciclo de subsanación colaborativo entre Telefónica y la contrata.
* 📌 **Traza Legacy de Verificación:** Controlador `C_validar_cotizacion.php` (`validarCotizacion`), modelos `m_validar_cotizacion.php`, `planobra_cotizacion` y `log_cotizacion`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Registro de Cotizaciones (`/reCoti`):** Presenta el expediente a la contrata en situación devuelta para corrección de partidas y evidencias.
2. **Historial de Negociación:** Permite auditar el intercambio de observaciones y tiempos de respuesta de la contrata.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Devolución Exitosa con Motivo Válido
* **Dado que** el Gestor de Obra identifica inconsistencias en la cotización en `/valCoti`,
* **Cuando** hace clic en el ícono de devolución, inserta el motivo de devolución de máximo 500 caracteres y pulsa `[ Si, devolver! ]`,
* **Entonces** el sistema actualiza `planobra_cotizacion` a estado `5` (devuelta), registra la acción 7 en bitácora y retira el expediente de `/valCoti`, haciéndolo visible para corrección en `/reCoti`.

#### Escenario 2: Intento de Devolución Sin Motivo
* **Dado que** el operador abre el diálogo modal de devolución,
* **Cuando** intenta confirmar sin digitar justificación,
* **Entonces** el sistema interrumpe la operación, emite la alerta preventiva *"Debe ingresar un motivo."* (`MSG-FIJ-845`) y preserva el expediente en bandeja.
