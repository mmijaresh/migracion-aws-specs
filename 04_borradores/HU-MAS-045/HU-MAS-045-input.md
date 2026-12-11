---
id: "HU-MAS-045"
title: "Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/openModalLiberarSol"
target_architecture:
  frontend: "Angular 18+ (Subcomponent / Reactive Selection Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-045`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-045` (✅ Entregado)
* **Título de la Historia:** Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en tiempo real dentro del modal de liberación las combinatorias contables autorizadas para el Itemplan según su subproyecto y fase activa, visualizando el presupuesto y saldo proyectado disponible, y seleccionando de forma unívoca y excluyente la estructura contable de reasignación (o ingresándola manualmente si el subproyecto está tipificado como manual) (✅ Entregado)
* **Valor / Beneficio (Para):** Prevenir la imputación de gastos en líneas OPEX deficitarias o combinatorias no habilitadas por finanzas, asegurando la consistencia entre CECO, Cuenta, Área Funcional y Fase antes de confirmar la liberación (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_opex:read_combinatorias`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Subcomponente reactivo integrado dentro del modal de liberación. Al abrir el modal, dispara la petición asíncrona de consulta y renderiza la grilla interactiva o el formulario manual según la bandera del subproyecto.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint GET protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:read_combinatorias')")`. Consulta `subproyecto_lineaopex_combinatoria` filtrando por la fase activa de la obra y calcula los saldos proyectados.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Para liberar un quiebre OPEX mediante cambio de cuenta, el analista requiere conocer con precisión qué combinatorias contables tienen fondos disponibles proyectados en la fase activa del Itemplan. Esta historia provee la consulta y selección unívoca dentro del flujo de liberación.
* **Paso previo en la operación:** Clic en la acción de liberar solicitud en la bandeja principal de quiebres OPEX (`HU-MAS-043`).
* **Paso posterior en la operación:** La combinatoria seleccionada puebla el formulario principal de liberación para su confirmación y persistencia transaccional (`HU-MAS-044`).
* **Premisas de Estado:** Solicitud de compra en estado de quiebre activo. Si la solicitud es de certificación (`tipo_solicitud == 3`), el cambio de cuenta queda inhabilitado por directiva de negocio.
* 🚫 **Fuera de Alcance:**
  * Persistencia de la liberación en base de datos (gobernada en `HU-MAS-044`).
  * Parametrización o creación de nuevas combinatorias en el catálogo maestro.
  * Modificación de saldos o transferencias presupuestales entre líneas OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `chk`, `cbo`, `tbl`, `pnl`, `spn`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlCombinatoriasAutorizadas` | Panel Contenedor | **Sí** | Agrupa la grilla de combinatorias regulares o el formulario manual. | Visibilidad condicionada al radio "CAMBIAR CUENTA" del modal. | ✅ Entregado |
| `tblCombinatoriasOpex` | Grilla de Datos (MatTable) | **Condicional** | Lista las combinatorias autorizadas para el subproyecto y fase. | Visible en modo regular (`flg_reg_item_capex_opex != 2`). Despliega CECO, Cuenta, AF, Fase, Presupuesto, Disp. Proyectado, Línea OPEX y Acción. | ✅ Entregado |
| `chkSeleccionarCombinatoria` | Casilla de Verificación Excluyente | **Condicional** | Selecciona la fila contable deseada. Dispara `change`. | Comportamiento mutuamente excluyente: al marcar una casilla, desmarca automáticamente todas las demás y resalta la fila en color verde. | ✅ Entregado |
| `lblDispProyectadoFila` | Etiqueta Informativa en Fila | **Sí** | Muestra el saldo disponible proyectado de la Línea OPEX. | Formato monetario `S/ #,##0.00`. Resalta en verde si $\ge \text{Costo Requerido}$; en rojo si es deficitario. | ✅ Entregado |
| `pnlModoManualContable` | Panel Contenedor | **Condicional** | Agrupa los campos de entrada libre para subproyectos manuales. | Visible únicamente en modo manual (`flg_reg_item_capex_opex == 2`). | ✅ Entregado |
| `txtManualCeco` | Cuadro de Texto | **Condicional** | Captura el Centro de Costos contable en modo manual. Dispara `input`. | Obligatorio si el modo es manual. Alfanumérico hasta 10 caracteres. | ✅ Entregado |
| `txtManualCuenta` | Cuadro de Texto | **Condicional** | Captura la Cuenta Contable en modo manual. Dispara `input`. | Obligatorio si el modo es manual. Numérico de 10 dígitos. | ✅ Entregado |
| `txtManualAreaFuncional` | Cuadro de Texto | **Condicional** | Captura el Área Funcional en modo manual. Dispara `input`. | Obligatorio si el modo es manual. Alfanumérico hasta 10 caracteres. | ✅ Entregado |
| `cboManualLineaOpex` | Selector Desplegable | **Condicional** | Despliega el catálogo de Líneas OPEX disponibles. Dispara `selectionChange`. | Obligatorio en modo manual (`MSG-MAS-QBO-005`). | ✅ Entregado |
| `spnCargandoCombinatorias` | Indicador de Progreso | **No** | Rueda animada mientras se consultan las combinatorias al backend. | Visible durante la carga asíncrona de la grilla. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Las combinatorias listadas corresponden estrictamente a imputaciones de gasto corriente (CECO, Cuenta Contable, AF y Línea OPEX), excluyendo elementos PEP. | Clasificación Presupuestal |
| `RN-MAS-022` | Disponibilidad Presupuestal OPEX | El analista debe verificar que el `DISP. PROYECTADO` de la combinatoria seleccionada ampare el monto total de la solicitud en quiebre. | Validación Financiera |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La combinación seleccionada debe pertenecer al catálogo activo de la fase de la obra (`subproyecto_lineaopex_combinatoria`). | Integridad Referencial |
| **Regla de Bloqueo en Certificación** | Inhabilitación de Cambio de Cuenta en Certificación | Si `tipo_solicitud == 3`, el modal bloquea e inhabilita el cambio de cuenta contable, permitiendo únicamente la confirmación de fondos existentes. | Integridad de Flujo |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Mantiene la coherencia de estados de la obra. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida permisos de consulta mediante scope `mas_despliegue:quiebres_opex:read_combinatorias`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-045`  
  *Texto oficial:* `"Combinatorias autorizadas de Línea OPEX y saldos proyectados cargados exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBO-005`: `"Debe seleccionar una linea opex para guardar."`
  * `MSG-MAS-QBO-006`: `"No hay cuenta nueva a asignar."`
  * `MSG-MAS-QBO-007`: `"Solo se puede asignar una cuenta."`
* **Mensaje Informativo:**  
  * `MSG-MAS-INF-045`: `"Las solicitudes de certificación no permiten modificación de combinatoria contable."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`tblCombinatoriasOpex` (Grilla de Datos):**
  * *Función Operativa:* Presenta las combinatorias contables autorizadas para la fase y subproyecto de la obra.
  * *Evento / Acción Disparadora:* Clic en checkbox de fila.
  * *Validación y Reglas Asociadas:* Permite seleccionar una única fila. Al seleccionarse, emite un evento al formulario padre con los datos contables y colorea la fila en verde claro (`#aee4ae`).
  * *Feedback Visual:* Si el analista intenta confirmar en modo regular sin marcar una fila, el sistema detiene el avance con `MSG-MAS-QBO-006`.
* **`chkSeleccionarCombinatoria` (Checkbox Excluyente):**
  * *Función Operativa:* Marca la combinatoria elegida por el operador.
  * *Evento / Acción Disparadora:* `change`.
  * *Validación y Reglas Asociadas:* Lógica reactiva que garantiza selección unívoca (desmarca cualquier otra fila previa).
  * *Feedback Visual:* Check activo y cambio de color en la fila.
* **`pnlModoManualContable` (Panel de Entrada Libre):**
  * *Función Operativa:* Permite digitar combinatorias contables en subproyectos catalogados con registro manual (`flg_reg_item_capex_opex == 2`).
  * *Evento / Acción Disparadora:* `input` en cajas de texto y selección en combo.
  * *Validación y Reglas Asociadas:* Exige que CECO, Cuenta, AF y Línea OPEX no sean nulos.
  * *Feedback Visual:* Mensajes de error en línea en caso de campos vacíos.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Subcomponente reactivo integrado en el cuerpo del diálogo de liberación.
* **Flujo de Interacción:**
  1. El modal de liberación se abre e invoca el endpoint de combinatorias pasando el Itemplan.
  2. Si la obra es de subproyecto regular, se despliega la tabla `#tb_cuenta_opex`.
  3. El analista revisa los saldos proyectados de cada línea y marca la casilla de la combinatoria con disponibilidad presupuestal.
  4. La fila se resalta en verde y los campos del resumen contable se pueblan automáticamente.
  5. El usuario queda listo para pulsar "Aceptar" en el modal de liberación.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-045 @smoke @happy_path
Escenario: Carga y selección unívoca de combinatoria contable OPEX en modo regular
  Dado que el analista abre el modal de liberación para una solicitud de creación OPEX de un subproyecto regular
  Cuando el subcomponente consulta las combinatorias autorizadas para el Itemplan
  Entonces renderiza la grilla con las columnas CECO, Cuenta, AF, Fase, Presupuesto, Disp. Proyectado y Línea OPEX
  Y cuando el usuario marca la casilla de verificación de la fila con CECO "PE102030" y Línea "MANTENIMIENTO_FO"
  Entonces dicha fila se resalta en verde
  Y se desmarcan automáticamente las demás filas de la grilla
  Y los datos contables quedan asociados al formulario de liberación

@HU-MAS-045 @negative @no_selection
Escenario: Bloqueo por confirmar cambio de cuenta sin seleccionar ninguna combinatoria
  Dado que el usuario tiene activo el modo cambiar cuenta en un subproyecto regular
  Cuando intenta confirmar la operación sin haber marcado ningún checkbox en la grilla
  Entonces el sistema detiene el avance
  Y muestra la alerta oficial "MSG-MAS-QBO-006"

@HU-MAS-045 @business_rule @certification_lock
Escenario: Inhabilitación automática de cambio de cuenta en solicitudes de certificación
  Dado que la solicitud a liberar es de tipo Certificación (tipo_solicitud == 3)
  Cuando se despliega el modal de liberación
  Entonces la opción "CAMBIAR CUENTA" queda oculta e inhabilitada
  Y se muestra el mensaje informativo "MSG-MAS-INF-045"
  Y el sistema fuerza la modalidad "LIBERAR" para preservar la imputación contable original
```
