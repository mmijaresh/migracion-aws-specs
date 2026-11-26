---
id: "HU-MAS-044"
title: "Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
  - "HU-MAS-045"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/liberarSolicitudOpexRobotRPADespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialogs)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-044`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-044` (✅ Entregado)
* **Título de la Historia:** Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una solicitud en quiebre presupuestal OPEX y dictaminar su liberación, eligiendo si se mantiene la imputación existente o si se reasigna una nueva combinatoria autorizada (CECO, Cuenta Contable, Área Funcional y Línea OPEX) con saldo proyectado, resolviendo automáticamente el producto contable homólogo en contratos SBE y limpiando la bandera de quiebre (✅ Entregado)
* **Valor / Beneficio (Para):** Restablecer la continuidad operativa de la compra corriente en SAP ERP, asegurar la correcta imputación en el centro de costos operativo y evitar inconsistencias en la facturación de servicios a contratistas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_opex:liberar`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** El botón/icono `icnAccionLiberarOpex` abre el modal de liberación `#modalLiberarSol`. Al confirmar, valida la combinatoria seleccionada y envía el payload reactivo.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `@Transactional` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:liberar')")`. Valida la combinatoria, resuelve el mapeo `cuenta_x_producto` para contratos SBE, actualiza la solicitud, setea `flg_presupuesto_oc = NULL` y `flg_liberacion = 1`, y registra la trazabilidad histórica. Retorna HTTP 403 ante llamadas no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos con financiamiento OPEX, la disponibilidad se controla por bolsa/fase y combinatoria contable. Cuando una obra quiebra por saldo insuficiente en su línea de gasto, Finanzas evalúa si se inyectaron fondos corrientes o si debe imputarse a otra combinatoria contable habilitada para el subproyecto.
* **Paso previo en la operación:** Consulta de la solicitud en la bandeja de quiebres OPEX (`HU-MAS-043`) e inspección de combinatorias en el modal (`HU-MAS-045`).
* **Paso posterior en la operación:** La solicitud liberada pasa de inmediato a la consola de atención masiva OPEX (`/upMasiOcMenOpex`) para la asignación de Cestas y OCs emitidas por SAP.
* **Premisas de Estado:** Solicitud en estado de quiebre activo (`flg_presupuesto_oc IN (1,2,3)`). En solicitudes de certificación (`tipo_solicitud == 3`), la opción de cambio de cuenta se encuentra restringida por regla de negocio, admitiendo únicamente "SOLO LIBERAR".
* 🚫 **Fuera de Alcance:**
  * Imputación de proyectos CAPEX o elementos PEP (atendida en `HU-MAS-038`).
  * Cancelación de la solicitud (atendida en `HU-MAS-047`).
  * Devolución técnica de la obra a pre-liquidación (atendida en `HU-MAS-046`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `rdo`, `mdl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlLiberarSolicitudOpex` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor principal del formulario de dictamen de liberación OPEX. | Apertura modal centrada con bloqueo de fondo. | ✅ Entregado |
| `lblTituloModalLiberarOpex` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Liberar Solicitud de Quiebre OPEX". | Texto estático destacado. | ✅ Entregado |
| `lblDetalleItemplanSolicitudOpex` | Etiqueta Informativa | **Sí** | Informa el código de Itemplan, código de solicitud y tipo de transacción. | Texto en solo lectura formateado. | ✅ Entregado |
| `rdoModalidadLiberarOpex` | Grupo de Radio Buttons | **Sí** | Permite seleccionar entre cambiar de cuenta o solo liberar fondos. Dispara `change`. | Opciones: `rdoOpcionCambiarCuentaOpex` (valor `'S'`) y `rdoOpcionSoloLiberarOpex` (valor `'P'`). | ✅ Entregado |
| `rdoOpcionCambiarCuentaOpex` | Radio Button Individual | **No** | Etiqueta: "CAMBIAR CUENTA". Habilita la selección/ingreso de nueva combinatoria. | Oculto o deshabilitado si la solicitud es de certificación (`tipo_solicitud == 3`). | ✅ Entregado |
| `rdoOpcionSoloLiberarOpex` | Radio Button Individual | **No** | Etiqueta: "LIBERAR". Dictamina liberación manteniendo la combinatoria actual. | Habilitado siempre. Marcado por defecto en certificaciones. | ✅ Entregado |
| `pnlCuentaContableOpex` | Panel Contenedor Condicional | **No** | Agrupa la visualización de la combinatoria seleccionada desde el subcomponente. | Visible únicamente si `rdoOpcionCambiarCuentaOpex` está seleccionado. | ✅ Entregado |
| `btnAceptarLiberarOpex` | Botón de Acción Principal | **Sí** | Confirma el dictamen y dispara la mutación transaccional al backend. Dispara `onClick`. | Habilitado solo si el formulario cumple validaciones. Muestra `spnProcesandoLiberacionOpex`. | ✅ Entregado |
| `btnCancelarLiberarOpex` | Botón de Cierre / Descarte | **Sí** | Descarta la acción y cierra el modal sin persistir cambios. Dispara `onClick`. | Cierra el modal y restablece el estado reactivo. | ✅ Entregado |
| `spnProcesandoLiberacionOpex` | Indicador de Progreso | **No** | Rueda animada de espera dentro del botón aceptar. | Visible únicamente mientras la llamada HTTP está activa. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-003` | Datos Mandatorios para Atención de Creación de OC | La liberación habilita la solicitud para su atención en SAP mediante la conciliación de Cesta, Orden de Compra y Monto SAP. | Integridad de Datos |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La reasignación opera sobre combinatorias contables: `CECO`, `Cuenta Contable`, `Área Funcional` e `idLineaOpex`. Prohibida la captura de elementos PEP. | Integridad Contable |
| `RN-MAS-022` | Disponibilidad Presupuestal OPEX | Toda combinatoria contable asignada debe contar con saldo disponible proyectado suficiente (`disponible_proyectado >= costo_requerido`). | Validación Financiera |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La liberación actualiza de forma atómica: `planobra.flg_presupuesto_oc = NULL`, `planobra.flg_liberacion = 1`, limpiando la condición de quiebre. | Transición de Estado |
| **Regla de Vinculación SBE** | Mapeo Automático de Producto Contable SBE | Si el contrato padre de la obra es **SBE** (`id_contrato_padre = 1`), el sistema consulta obligatoriamente `cuenta_x_producto` para resolver el `id_producto` asociado a la nueva cuenta. Si no existe homólogo, la transacción se interrumpe emitiendo `MSG-MAS-QBO-010`. | Integración Contable / SBE |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Registra la trazabilidad en `log_bandeja_quiebre` con tipo `'LIBERADO'` y la combinatoria asignada. | Auditoría de Excepción |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Mantiene la coherencia de estados de la obra sin regresiones arbitrarias. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige token de sesión válido con scope `mas_despliegue:quiebres_opex:liberar`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-044`  
  *Texto oficial:* `"La solicitud {codigoSolicitud} de la obra {itemplan} ha sido liberada exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBO-003`: `"Debe seleccionar una acción para guardar."`
  * `MSG-MAS-QBO-004`: `"Debe ingresar una cuenta, CECO y área funcional para guardar."`
  * `MSG-MAS-QBO-008`: `"No se encontró el código de solicitud o Itemplan."`
  * `MSG-MAS-QBO-010`: `"No se encontró el id producto asociado a la cuenta."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-044`: `"¿Está seguro de proceder con la liberación de la solicitud OPEX {codigoSolicitud} bajo la modalidad seleccionada?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`rdoModalidadLiberarOpex` (Grupo de Radio Buttons):**
  * *Función Operativa:* Determina la estrategia de resolución (mantener fondos o cambiar imputación).
  * *Evento / Acción Disparadora:* `change`.
  * *Validación y Reglas Asociadas:* Si la solicitud es de certificación (`tipo_solicitud == 3`), el radio "CAMBIAR CUENTA" se oculta automáticamente forzando la opción "LIBERAR".
  * *Feedback Visual:* Si se selecciona `'S'`, expande el contenedor de combinatoria; si se selecciona `'P'`, lo colapsa.
* **`btnAceptarLiberarOpex` (Botón de Acción):**
  * *Función Operativa:* Empaqueta el payload `{itemplan, codigoSolicitud, accion, newCeco, newCuenta, newAreaFuncional, newIdLineaOpex}` y lo envía mediante POST al backend.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilitado si opción `'S'` fue seleccionada y los datos contables están incompletos.
  * *Feedback Visual:* Muestra spinner `spnProcesandoLiberacionOpex`, bloquea el modal y emite toast de confirmación `MSG-MAS-SUC-044`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal centrado (650px) estructurado en dos bloques: cabecera descriptiva de la obra y selector de acción con el subcomponente de combinatoria contable.
* **Flujo de Interacción:**
  1. El analista pulsa `icnAccionLiberarOpex` en la grilla principal.
  2. El modal se abre y carga las opciones disponibles.
  3. Si la solicitud es de creación/edición, el usuario puede marcar "CAMBIAR CUENTA" y elegir la combinatoria en el subcomponente (`HU-MAS-045`), o marcar "LIBERAR".
  4. Presiona "Aceptar"; el backend valida la transacción y resuelve el mapeo SBE si aplica.
  5. El modal se cierra, la grilla se actualiza y la fila desaparece de la lista de quiebres activos.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-044 @smoke @happy_path
Escenario: Liberación exitosa de solicitud OPEX con reasignación de combinatoria contable
  Dado que la solicitud "2026-07-00321" de la obra "26-0003322114" está en quiebre OPEX por falta de saldo en Línea OPEX
  Y el analista autenticado con scope "mas_despliegue:quiebres_opex:liberar" abre el modal de liberación
  Cuando selecciona la opción "CAMBIAR CUENTA"
  Y asocia la combinatoria válida con CECO "PE102030", Cuenta "6220101000", AF "1001" y Línea OPEX "MANTENIMIENTO_FO"
  Y presiona el botón "Aceptar"
  Entonces el backend actualiza la solicitud de compra con la nueva estructura contable
  Y limpia la bandera "flg_presupuesto_oc = NULL" y setea "flg_liberacion = 1" en el plan de obra
  Y registra la traza de auditoría con tipo "LIBERADO"
  Y cierra el modal emitiendo la notificación de éxito "MSG-MAS-SUC-044"

@HU-MAS-044 @happy_path @sbe_mapping
Escenario: Resolución automática de id_producto para obra con contrato padre SBE
  Dado que la obra pertenece al contrato padre SBE (id_contrato_padre = 1)
  Cuando el analista confirma el cambio de cuenta contable a "6220103000"
  Entonces el backend consulta la tabla "cuenta_x_producto"
  Y obtiene el código de producto homólogo "5000045046" asignándolo a la solicitud
  Y completa la transacción exitosamente

@HU-MAS-044 @negative @sbe_mapping_error
Escenario: Bloqueo de liberación en contrato SBE por cuenta sin producto homólogo
  Dado que la obra pertenece a un contrato padre SBE
  Cuando el analista ingresa una cuenta contable que no existe en el catálogo maestro "cuenta_x_producto"
  Entonces el sistema interrumpe la transacción en base de datos
  Y retorna el mensaje de error "MSG-MAS-QBO-010" impidiendo la liberación

@HU-MAS-044 @alternative @cancel
Escenario: Cancelación de la acción de liberación en el modal
  Dado que el analista abrió el modal de liberación OPEX
  Cuando pulsa el botón "Cancelar"
  Entonces el diálogo modal se cierra sin persistir cambios en base de datos
```
