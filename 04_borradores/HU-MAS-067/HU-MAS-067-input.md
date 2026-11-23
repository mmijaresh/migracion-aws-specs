---
id: "HU-MAS-067"
title: "Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-065"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFase"
  permission_db_id: 319
  endpoint: "/saveTableOpexPresupuestotransferencia"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal / Live Balance Calculation)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Transactional Atomic Debit-Credit)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-067`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-FASE`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-067` (✅ Entregado)
* **Título de la Historia:** Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una Línea OPEX emisora y una Línea OPEX receptora, ingresar un importe a transferir y ejecutar la reasignación de fondos, validando en tiempo real que la línea emisora posea saldo disponible suficiente, que no se transfiera a la misma línea/fase y registrando de forma atómica el débito y crédito financiero (✅ Entregado)
* **Valor / Beneficio (Para):** Rebalancear partidas presupuestarias entre contratos de gasto corriente con holgura de fondos hacia contratos deficitarios con demanda operativa urgente, evitando bloqueos en la cotización y emisión de órdenes de compra sin alterar el techo global de gasto corporativo (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_fase:transfer`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Modal reactivo `MatDialog` con formulario `frmTransferenciaPresupuestal`. Cálculo en caliente de saldos proyectados ($\text{Saldo Emisora Proyectado} = \text{Saldo Actual} - \text{Monto}$ y $\text{Saldo Receptora Proyectado} = \text{Saldo Actual} + \text{Monto}$). Bloqueo reactivo si $\text{Línea Emisora} == \text{Línea Receptora}$ o si $\text{Monto} > \text{Saldo Disponible}$.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/lineas-fases/transferir` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:transfer')")`. Transacción declarativa `@Transactional(isolation = Isolation.SERIALIZABLE)` con bloqueo pesimista sobre la línea emisora para evitar condiciones de carrera concurrentes. Debita en emisora, acredita en receptora y persiste auditoría en `lineaopex_fase_transferencia`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante el año fiscal, surgen variaciones imprevistas en la demanda operativa de los subproyectos (por ejemplo, incrementos en averías de planta interna). Las transferencias presupuestales controladas permiten a Finanzas/GETEC redistribuir los fondos entre líneas sin requerir una ampliación de presupuesto global ante el directorio.
* **Paso previo en la operación:** Visualización de saldos en la consola de presupuestos OPEX (`HU-MAS-065`) y clic en `btnAbrirModalTransferencia`.
* **Paso posterior en la operación:** Recarga de saldos en la grilla y liberación inmediata de capacidad de cotización para los subproyectos asociados a la línea receptora.
* **Premisas de Estado:** Línea emisora con $\text{Saldo Disponible} > 0$ y diferente de la línea receptora.
* 🚫 **Fuera de Alcance:**
  * Transferencias hacia o desde fondos de inversión CAPEX.
  * Modificación directa del techo presupuestal global (atendido en `HU-MAS-066`).
  * Transferencias entre fases ya cerradas o liquidadas en ejercicios contables pasados.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `cbo`, `txt`, `lbl`, `btn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlTransferenciaPresupuestal` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para el formulario de transferencia de fondos. | Bloquea backdrop; permite descarte con tecla Escape o botón cancelar. | ✅ Entregado |
| `frmTransferenciaPresupuestal` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones cruzadas entre emisor, receptor y monto. | Mantiene estado inválido si los campos están incompletos o violan reglas. | ✅ Entregado |
| `cboLineaEmisora` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la Línea OPEX y Fase de origen que cede presupuesto. Dispara `selectionChange`. | Filtra únicamente líneas con saldo disponible mayor a cero. | ✅ Entregado |
| `lblSaldoDisponibleEmisora` | Etiqueta Monetaria Informativa | **Sí** | Muestra el saldo disponible actual de la línea emisora seleccionada. | Formato moneda `S/ #,##0.00`; color verde si positivo. | ✅ Entregado |
| `cboLineaReceptora` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la Línea OPEX y Fase destino que recibe fondos. Dispara `selectionChange`. | Valida en caliente que sea distinta a `cboLineaEmisora`. | ✅ Entregado |
| `lblSaldoActualReceptora` | Etiqueta Monetaria Informativa | **Sí** | Muestra el saldo actual de la línea receptora antes de la transferencia. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `txtMontoTransferir` | Cuadro de Texto / Input Numérico | **Sí** | Captura el importe en Soles a transferir. Dispara `input`, `blur`. | Valida valor numérico con 2 decimales, $> 0$ y $\le \text{Saldo Disponible Emisora}$. | ✅ Entregado |
| `lblSaldoProyectadoEmisora` | Etiqueta Informativa en Modal | **Sí** | Visualiza en tiempo real el saldo remanente proyectado de la emisora. | $\text{Saldo Actual} - \text{Monto}$. Si resulta $< 0$, se resalta en rojo de advertencia. | ✅ Entregado |
| `lblSaldoProyectadoReceptora` | Etiqueta Informativa en Modal | **Sí** | Visualiza en tiempo real el saldo final proyectado de la receptora. | $\text{Saldo Actual} + \text{Monto}$; resaltado en azul de incremento. | ✅ Entregado |
| `btnConfirmarTransferencia` | Botón de Acción Principal | **Sí** | Ejecuta la transacción de rebalanceo presupuestal. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el procesamiento. | ✅ Entregado |
| `btnCancelarTransferencia` | Botón de Descarte | **No** | Cierra el modal sin ejecutar la transferencia. Dispara `onClick`. | Descarta cambios y restaura la vista. | ✅ Entregado |
| `lblErrorTransferencia` | Etiqueta de Alerta en Modal | **No** | Muestra el mensaje de bloqueo si se intenta sobregiro o misma línea. | Mensaje de advertencia en color rojo (`MSG-MAS-LNF-002` o `003`). | ✅ Entregado |
| `spnProcesandoTransferencia` | Indicador de Progreso | **No** | Visualiza el estado de transacción atómica en el backend. | Spinner integrado sobre el botón de confirmación. | ✅ Entregado |
| `tstResultadoTransferencia` | Notificación Toast | **No** | Provee feedback tras completarse la transferencia. | Despliegue temporal de éxito (`MSG-MAS-SUC-067`) o error. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La transferencia opera de forma estricta entre cuentas de gasto corriente (**OPEX**). Se prohíbe reasignar fondos hacia órdenes de inversión CAPEX. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal OPEX y Control de Sobregiro | 1. La línea emisora debe contar con saldo disponible suficiente ($\text{Saldo Disponible} \ge \text{Monto a Transferir}$).<br>2. La línea emisora y la línea receptora deben ser estrictamente distintas ($\text{idEmisora} \ne \text{idReceptora}$).<br>Si alguna condición falla, la transferencia se bloquea transaccionalmente. | Control Financiero Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Toda transferencia registra de forma inalterable el usuario responsable (`id_usuario_registro`), timestamp del servidor, línea emisora, receptora y monto transferido en el histórico de movimientos. | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:linea_fase:transfer`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-067`  
  *Texto oficial:* `"Transferencia presupuestal exitosa."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-LNF-002`: `"No existe el monto suficiente."`
  * `MSG-MAS-LNF-003`: `"No se puede transferir a la misma linea y fase."`
  * `MSG-MAS-ERR-067`: `"El monto a transferir debe ser mayor a cero y no puede superar el saldo disponible de la línea emisora."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-067`: `"¿Está seguro de transferir S/ {monto} desde la línea {linea_origen} hacia la línea {linea_destino}?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlTransferenciaPresupuestal` (Diálogo Modal):**
  * *Función Operativa:* Presenta la interfaz interactiva para configurar la cesión y recepción de fondos.
  * *Evento / Acción Disparadora:* Invocado desde `btnAbrirModalTransferencia`.
  * *Feedback Visual:* Diálogo centrado con cabecera "Transferencia Presupuestal OPEX" e icono de rebalanceo.
* **`cboLineaEmisora` y `cboLineaReceptora` (Selectores Desplegables):**
  * *Función Operativa:* Identifican la línea de origen (débito) y la línea de destino (crédito).
  * *Validación:* Obligatorias; validación cruzada que impide seleccionar el mismo registro.
  * *Feedback Visual:* Al seleccionar, muestra inmediatamente etiquetas con los saldos vigentes.
* **`txtMontoTransferir` (Input Numérico):**
  * *Función Operativa:* Captura el importe financiero a reasignar.
  * *Validación:* Valor numérico $> 0$ y menor o igual al saldo disponible de la emisora.
  * *Feedback Visual:* Actualiza en tiempo real las etiquetas de saldo proyectado (`lblSaldoProyectadoEmisora` y `lblSaldoProyectadoReceptora`).
* **`btnConfirmarTransferencia` (Botón de Acción):**
  * *Función Operativa:* Envía el payload transaccional `{ idLineaEmisora, idLineaReceptora, monto }` al backend.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Feedback Visual:* Activa `spnProcesandoTransferencia` y bloquea dobles clics.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal con distribución visual en 2 columnas (Origen / Emisor vs Destino / Receptor) y panel central para el ingreso del monto y previsualización de balances proyectados.
* **Manejo de Estado Reactivo:** Formulario reactivo con validador personalizado `transferBalanceValidator`. Uso de Signals computadas para recalcular los saldos en caliente.
* **Flujo de Interacción:**
  1. El analista pulsa "Transferencia" en la consola principal de presupuestos.
  2. Se abre `mdlTransferenciaPresupuestal`. El usuario selecciona la línea emisora; el sistema muestra su saldo disponible.
  3. El usuario selecciona la línea receptora. Si elige la misma, el sistema resalta error con `MSG-MAS-LNF-003`.
  4. Ingresa el monto a transferir. El sistema proyecta los nuevos saldos resultantes para ambas líneas.
  5. El botón `btnConfirmarTransferencia` se activa reactivamente.
  6. Al confirmar, el backend ejecuta la transacción atómica (débito y crédito concurrentes).
  7. El modal se cierra, se despliega el toast `MSG-MAS-SUC-067` y la grilla principal actualiza de inmediato los saldos de ambas líneas.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-067 @smoke @happy_path
Escenario: Transferencia presupuestal exitosa entre dos líneas OPEX distintas
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:transfer" está autenticado
  Y la línea emisora "MANTENIMIENTO PIN 2026" cuenta con un saldo disponible de S/ 100,000.00
  Y la línea receptora "ADECUACIONES MÓVIL 2026" cuenta con un saldo disponible de S/ 20,000.00
  Cuando abre el modal de transferencia, selecciona ambas líneas e ingresa un monto de S/ 30,000.00
  Y presiona el botón "btnConfirmarTransferencia"
  Entonces el sistema ejecuta la transferencia transaccional atómica
  Y debita S/ 30,000.00 en la línea emisora y acredita S/ 30,000.00 en la receptora
  Y cierra el modal de transferencia
  Y despliega la confirmación oficial "MSG-MAS-SUC-067"
  Y actualiza la grilla mostrando los saldos recalculados (Emisora: S/ 70,000.00, Receptora: S/ 50,000.00)

@HU-MAS-067 @negative @business_rule
Escenario: Bloqueo de transferencia por saldo insuficiente en la línea emisora
  Dado que la línea emisora cuenta con un saldo disponible de S/ 15,000.00
  Cuando el usuario intenta transferir un monto de S/ 25,000.00
  Entonces el sistema bloquea la operación con código HTTP 422 Unprocessable Entity
  Y despliega la alerta oficial "MSG-MAS-LNF-002": "No existe el monto suficiente."
  Y no realiza ningún débito ni crédito en la base de datos

@HU-MAS-067 @negative @validation
Escenario: Bloqueo de transferencia hacia la misma línea y fase
  Dado que el usuario selecciona la línea "MANTENIMIENTO PIN 2026" como emisora
  Cuando intenta seleccionar exactamente la misma línea "MANTENIMIENTO PIN 2026" como receptora
  Entonces el sistema valida la regla de exclusión mutua
  Y muestra la alerta oficial "MSG-MAS-LNF-003": "No se puede transferir a la misma linea y fase."
  Y mantiene inactivo el botón "btnConfirmarTransferencia"

@HU-MAS-067 @alternative @cancel
Escenario: Cancelación de la transferencia y preservación de saldos
  Dado que el usuario seleccionó líneas e ingresó un monto en el modal
  Cuando hace clic en "btnCancelarTransferencia"
  Entonces el modal se cierra sin enviar datos al backend
  Y los saldos de ambas líneas permanecen inalterados
```
