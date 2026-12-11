---
id: "HU-MAS-038"
title: "Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/liberarSolicitudRobotRPA"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialogs)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-038`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-038` (✅ Entregado)
* **Título de la Historia:** Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una solicitud en quiebre presupuestal y dictaminar su liberación, pudiendo mantener la estructura PEP original tras una ampliación de fondos en SAP o reasignar una nueva PEP 1 con saldo disponible (autoderivando su PEP 2 base correlativa), limpiando la marca de quiebre y sincronizando solicitudes de certificación vinculadas (✅ Entregado)
* **Valor / Beneficio (Para):** Restablecer la continuidad operativa de la orden de compra en el ERP SAP, garantizar la correcta imputación financiera del gasto de capital y promover automáticamente los expedientes de certificación detenidos para no retrasar el pago a contratistas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_capex:liberar`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** El icono interactivo `icnAccionLiberar` se habilita para solicitudes con bandera activa (`flg_presupuesto_oc == 1` o con evidencia regularizada). Al pulsarlo, abre el diálogo modal `mdlLiberarSolicitud`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_capex:liberar')")`. Ejecuta todas las mutaciones dentro de una transacción atómica `@Transactional`. Retorna HTTP 403 ante credenciales no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando una obra quiebra por insuficiencia de fondos en el elemento PEP asignado originalmente, Finanzas evalúa si se inyectó presupuesto en SAP (permitiendo liberar manteniendo la PEP actual) o si se requiere reasignar la obra a una bolsa/proyecto de inversión diferente con saldo disponible (cambio de PEP 1).
* **Paso previo en la operación:** Identificación y selección de la solicitud en quiebre en la grilla principal (`HU-MAS-037`).
* **Paso posterior en la operación:** La solicitud liberada pasa de inmediato a la cola de atención masiva de compras (`/upMasiOcMen`) para sincronización de Cestas y OCs emitidas por SAP. Si existían solicitudes de edición vinculadas a una certificación en espera, esta última se promueve al estado `PENDIENTE` para continuar su circuito (`RN-MAS-008`).
* **Premisas de Estado:** La solicitud debe encontrarse en estado de quiebre activo (`flg_presupuesto_oc IN (1,2)`). En caso de quiebre documental previo, la evidencia técnica debe encontrarse previamente subsanada (`flg_regu_evi_quiebre = 1`).
* 🚫 **Fuera de Alcance:**
  * Carga física de archivos de sustento (atendida en `HU-MAS-039`).
  * Cancelación o anulación de la solicitud (atendida en `HU-MAS-041`).
  * Devolución técnica de la obra a pre-liquidación (atendida en `HU-MAS-040`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlLiberarSolicitud` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor principal del formulario de dictamen de liberación. | Apertura modal centrada con bloqueo de fondo (backdrop estático). | ✅ Entregado |
| `lblTituloModalLiberar` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Liberar Solicitud de Quiebre Presupuestal". | Texto estático de alta visibilidad. | ✅ Entregado |
| `lblDetalleItemplanSolicitud` | Etiqueta Informativa | **Sí** | Muestra el código de Itemplan y el código de solicitud a liberar. | Texto formateado en solo lectura. | ✅ Entregado |
| `rdoModalidadLiberar` | Grupo de Radio Buttons | **Sí** | Permite elegir entre cambiar de PEP o solo liberar fondos. Dispara `change`. | Dos opciones exclusivas: `rdoOpcionCambiarPep` (valor `'S'`) y `rdoOpcionSoloLiberar` (valor `'P'`). | ✅ Entregado |
| `rdoOpcionCambiarPep` | Radio Button Individual | **No** | Etiqueta: "CAMBIAR PEP". Habilita el contenedor de ingreso de PEP 1. | Si se marca, muestra `pnlNuevaPep1` y establece validación obligatoria sobre `txtNuevaPep1`. | ✅ Entregado |
| `rdoOpcionSoloLiberar` | Radio Button Individual | **No** | Etiqueta: "LIBERAR". Dictamina liberación manteniendo PEP actual. | Si se marca, oculta `pnlNuevaPep1`, limpia el campo `txtNuevaPep1` y remueve validadores. | ✅ Entregado |
| `pnlNuevaPep1` | Panel Contenedor Condicional | **No** | Contiene el cuadro de texto para ingresar la nueva PEP 1. | Visible únicamente si `rdoOpcionCambiarPep` está seleccionado. | ✅ Entregado |
| `txtNuevaPep1` | Cuadro de Texto con Máscara | **Condicional** | Captura el código de la nueva estructura PEP 1. Dispara `input`, `blur`. | Obligatorio si opción es `'S'`. Aplica máscara estricta `P-0000-00-0000-00000`. | ✅ Entregado |
| `btnAceptarLiberar` | Botón de Acción Principal | **Sí** | Confirma el dictamen y dispara la petición de liberación. Dispara `onClick`. | Habilitado solo si el formulario es válido. Muestra `spnProcesandoLiberacion` durante la ejecución. | ✅ Entregado |
| `btnCancelarLiberar` | Botón de Cierre / Descarte | **Sí** | Cierra el diálogo modal sin persistir cambios. Dispara `onClick`. | Cierra el modal y restablece el formulario reactivo. | ✅ Entregado |
| `spnProcesandoLiberacion` | Indicador de Progreso | **No** | Rueda animada de espera dentro del botón de aceptar. | Visible únicamente mientras la petición HTTP está activa. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-008` | Sincronización Obligatoria entre Edición de OC y Firmas para Certificar | Si la obra registra solicitudes de edición concurrentes (`countSolEdicionByItemplan > 0`), al dictaminar la liberación de la solicitud de quiebre el sistema promueve de forma atómica la solicitud de certificación acoplada hacia el estado `PENDIENTE` (`estado = 1`), desbloqueando la continuidad de la certificación. | Sincronización Transaccional |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La reasignación de imputación en este flujo opera exclusivamente sobre códigos `PEP 1` y deriva automáticamente el sub-elemento `PEP 2` base (`newPep1-001`). Prohibida la entrada de CECOs. | Integridad Estructural |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal PEP 1 | Al reasignar una nueva PEP 1, el analista debe verificar que el balance disponible en SAP ERP ampare el costo requerido de la solicitud. | Validación Financiera |
| `RN-MAS-024` | Unicidad de Orden de Compra y Ausencia de Quiebres | La ejecución exitosa de la liberación limpia la marca de quiebre de la obra (`flg_presupuesto_oc = NULL`), registrando el usuario y fecha-hora de liberación. | Transición de Estado |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | La liberación no altera el estado macro de la obra si se encuentra en `EN OBRA` o `TERMINADO`, pero rehabilita la solicitud de compra para su tramitación normal. | Consistencia de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida permisos de mutación mediante scope `mas_despliegue:quiebres_capex:liberar`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-038`  
  *Texto oficial:* `"La solicitud {codigoSolicitud} de la obra {itemplan} ha sido liberada exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBR-003`: `"Debe seleccionar una acción para guardar."`
  * `MSG-MAS-QBR-004`: `"Debe ingresar una pep1 para guardar."`
  * `MSG-MAS-QBR-008`: `"No se encontró el código de solicitud o Itemplan."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-038`: `"¿Está seguro de proceder con la liberación de la solicitud {codigoSolicitud} bajo la modalidad seleccionada?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`rdoModalidadLiberar` (Grupo de Radio Buttons):**
  * *Función Operativa:* Permite al analista determinar la estrategia financiera de liberación.
  * *Evento / Acción Disparadora:* `change`.
  * *Validación y Reglas Asociadas:* Si el analista pulsa "Aceptar" sin marcar ninguna opción, el sistema detiene el avance y despliega `MSG-MAS-QBR-003`.
  * *Feedback Visual:* Si se selecciona `'S'`, despliega con animación fluida el panel `pnlNuevaPep1`. Si se selecciona `'P'`, contrae dicho panel.
* **`txtNuevaPep1` (Cuadro de Texto con Máscara):**
  * *Función Operativa:* Captura el código formal de la nueva PEP 1 en SAP.
  * *Evento / Acción Disparadora:* `input`, `blur`.
  * *Validación y Reglas Asociadas:* Aplica la directiva de máscara `data-mask="P-0000-00-0000-00000"`. Si está vacía o incompleta al guardar con opción `'S'`, muestra mensaje de error `MSG-MAS-QBR-004`.
  * *Feedback Visual:* Borde en color de advertencia y mensaje de ayuda bajo el input.
* **`btnAceptarLiberar` (Botón de Acción):**
  * *Función Operativa:* Empaqueta el payload `{itemplan, codigoSolicitud, accion, newPep1}` y ejecuta la petición POST al backend.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilitado si opción `'S'` fue marcada y el campo PEP 1 es inválido.
  * *Feedback Visual:* Muestra spinner `spnProcesandoLiberacion`, bloquea controles del modal y al responder cierra el modal emitiendo toast `MSG-MAS-SUC-038`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal centrado de ancho medio (550px) sobre la consola de quiebres.
* **Manejo de Estado Reactivo:** FormGroup reactivo `frmLiberarSolicitud` con validadores dinámicos condicionales agregados mediante `setValidators` / `clearValidators` sobre el control `txtNuevaPep1`.
* **Flujo de Interacción:**
  1. El usuario hace clic en `icnAccionLiberar` de una fila específica.
  2. Se abre el diálogo modal exhibiendo los datos identificadores de la obra y solicitud.
  3. El usuario marca "CAMBIAR PEP" e ingresa la nueva PEP 1, o marca "LIBERAR".
  4. Pulsa "Aceptar"; el sistema valida y ejecuta la liberación atómica en base de datos.
  5. El modal se cierra, la grilla se actualiza y la fila liberada desaparece de la lista de quiebres.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-038 @smoke @happy_path
Escenario: Liberación exitosa de solicitud con reasignación de PEP 1
  Dado que la solicitud "2026-03-00124" de la obra "26-0001234567" está en quiebre por falta de fondos en PEP 1
  Y el analista autenticado con scope "mas_despliegue:quiebres_capex:liberar" abre el modal de liberación
  Cuando selecciona la opción "CAMBIAR PEP"
  E ingresa la nueva PEP 1 válida "P-2026-01-1002-00001"
  Y presiona el botón "Aceptar"
  Entonces el backend actualiza la PEP 1 a "P-2026-01-1002-00001" y autoderiva la PEP 2 como "P-2026-01-1002-00001-001"
  Y limpia la bandera "flg_presupuesto_oc" de la obra
  Y registra la traza de auditoría con tipo "LIBERAR Y CAMBIAR PEP"
  Y cierra el modal mostrando el toast oficial "MSG-MAS-SUC-038"

@HU-MAS-038 @happy_path @sync_certificacion
Escenario: Liberación de edición de OC que promueve solicitud de certificación acoplada
  Dado que una obra en quiebre registra una solicitud de edición y cuenta con una solicitud de certificación vinculada
  Cuando el analista dictamina la liberación de la solicitud de quiebre
  Entonces el sistema ejecuta la regla "RN-MAS-008"
  Y actualiza automáticamente el estado de la solicitud de certificación a "PENDIENTE" (estado = 1)
  Y registra la promoción en la bitácora histórica

@HU-MAS-038 @negative @validation
Escenario: Intento de liberación con opción cambiar PEP dejando el campo vacío
  Dado que el analista selecciona la opción "CAMBIAR PEP" en el modal de liberación
  Cuando intenta confirmar la operación sin ingresar datos en el campo "txtNuevaPep1"
  Entonces el sistema detiene el envío transaccional
  Y muestra la alerta oficial "MSG-MAS-QBR-004"
  Y mantiene el modal abierto en espera de corrección

@HU-MAS-038 @alternative @cancel
Escenario: Cancelación de la acción de liberación en el modal
  Dado que el analista abrió el modal de liberación e ingresó valores tentativos
  Cuando presiona el botón "Cancelar" o pulsa la tecla Escape
  Entonces el diálogo modal se cierra de inmediato
  Y no se aplica ninguna modificación en base de datos ni en el estado de la solicitud
```
