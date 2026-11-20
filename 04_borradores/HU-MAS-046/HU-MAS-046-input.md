---
id: "HU-MAS-046"
title: "Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
applicable_business_rules:
  - "RN-MAS-005"
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/devolverObraQuiebreOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-046`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-046` (✅ Entregado)
* **Título de la Historia:** Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador Financiero / Supervisor Autorizado de Quiebres OPEX (✅ Entregado; *Nota Legacy:* En el sistema anterior, la opción se mostraba en la grilla pero el equipo GETEC no podía utilizarla al estar restringida por código a 2 usuarios específicos en `Cobra::usuariosPuedeHacerRollback`).
* **Acción / Necesidad (Quiero):** Ejecutar la devolución (rollback) de una obra con quiebre presupuestal OPEX insubsanable, ingresando una justificación técnica obligatoria para cancelar de forma atómica la solicitud de compra (y su solicitud hermana acoplada si existiese) y retrotraer el ciclo de vida del Itemplan al estado PRE-LIQUIDADO (✅ Entregado)
* **Valor / Beneficio (Para):** Reabrir la instancia técnica de validación de obra para que la contrata ajuste partidas de mano de obra excedentes y concilie los montos con la Línea OPEX disponible sin generar desfases contables (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ADMIN_FINANCIERO_QUIEBRES` (*Nota de migración:* Se excluye del alcance operativo general de GETEC, subsanando el antipatrón legacy donde la opción era visible en la bandeja pero inoperable al estar amarrada a 2 IDs hardcoded).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_opex:rollback`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** El botón/icono `icnAccionRollbackOpex` se muestra activo en la grilla para obras en estado `EN CERTIFICACIÓN` (`idEstadoPlan = 22`) con solicitudes de compra de tipo 2 (Edición) o 3 (Certificación). Al hacer clic, despliega `mdlDevolucionObraOpex`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `@Transactional` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:rollback')")`. Valida la justificación, actualiza las solicitudes en bloque, registra la auditoría con origen `5` en `tb_log_devoluciones_obra` y transiciona el plan de obra a `PRE-LIQUIDADO`. Retorna HTTP 403 ante accesos no autorizados.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando una obra bajo modalidad OPEX incrementa su costo liquidado y la bolsa de la fase no cuenta con saldo proyectado ni opciones de ampliación de fondos en la Línea OPEX, la obra no puede ser certificada. Finanzas ejecuta el rollback a pre-liquidación para que el gestor técnico de Integratel y la contrata acuerden la supresión o ajuste de actividades.
* **Paso previo en la operación:** Auditoría en la bandeja de quiebres OPEX (`HU-MAS-043`) determinando la inviabilidad financiera de la solicitud.
* **Paso posterior en la operación:** La obra reaparece de inmediato en la `Bandeja de Validación` (`/bandejaValida`) en estado `PRE-LIQUIDADO`, permitiendo a la contrata editar la PO de mano de obra y re-liquidar.
* **Premisas de Estado:** La obra debe encontrarse en estado `EN CERTIFICACIÓN` (`idEstadoPlan = 22`) o con bandera activa de quiebre presupuestal (`flg_presupuesto_oc IN (1,2,3)`).
* 🚫 **Fuera de Alcance:**
  * Modificación directa de cantidades o baremos en la grilla de partidas.
  * Liberación presupuestal de la orden (atendida en `HU-MAS-044`).
  * Cancelación aislada de solicitudes sin retrotraer el Itemplan (atendida en `HU-MAS-047`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `spn`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDevolucionObraOpex` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor para capturar la justificación y confirmar el rollback. | Modal centrado con foco automático en el área de texto. | ✅ Entregado |
| `lblTituloModalDevolucionOpex` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Devolver Obra OPEX a Pre-Liquidación (Rollback)". | Texto destacado con icono de advertencia en color ámbar. | ✅ Entregado |
| `lblDetalleObraDevolverOpex` | Etiqueta Informativa | **Sí** | Informa el Itemplan, código de solicitud y estado operativo actual. | Texto formateado en solo lectura. | ✅ Entregado |
| `txtComentarioDevolucionOpex` | Área de Texto (Textarea) | **Sí** | Captura la justificación formal del rollback técnico. Dispara `input`, `blur`. | Campo obligatorio, longitud mínima de 10 caracteres y máxima de 512 caracteres (`maxLength="512"`). | ✅ Entregado |
| `lblContadorCaracteresOpex` | Etiqueta Informativa Dinámica | **No** | Informa el número de caracteres ingresados vs límite (`{actual}/512`). | Actualización reactiva en tiempo real mientras el usuario tipea. | ✅ Entregado |
| `btnConfirmarDevolucionOpex` | Botón de Acción Principal | **Sí** | Ejecuta la transacción de rollback y cancelación. Dispara `onClick`. | Deshabilitado si `txtComentarioDevolucionOpex` está vacío o incompleto. Activa `spnProcesandoDevolucionOpex`. | ✅ Entregado |
| `btnCancelarDevolucionOpex` | Botón de Cierre / Descarte | **Sí** | Descarta la acción y cierra el modal sin persistir cambios. Dispara `onClick`. | Cierra el diálogo y restablece el formulario reactivo. | ✅ Entregado |
| `spnProcesandoDevolucionOpex` | Indicador de Progreso | **No** | Rueda animada de espera durante la llamada HTTP. | Visible únicamente mientras la petición está en curso. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-005` | Retorno por Rechazo de Liquidación a Estado EN OBRA | El rollback en quiebres retrotrae la obra a `PRE-LIQUIDADO` para reabrir el ajuste de partidas con la contrata. | Máquina de Estados |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica exclusivamente a obras bajo modalidad presupuestaria de gasto corriente (OPEX). | Clasificación Presupuestal |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La ejecución del rollback limpia la marca de quiebre (`flg_presupuesto_oc = NULL`), permitiendo que el Itemplan retome su gestión. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Resuelve la solicitud detenida mediante retorno al punto de liquidación de partidas. | Resolución de Excepción |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Transiciona el estado del Itemplan de forma atómica: $\text{idEstadoPlan: } 22 \text{ (EN CERTIFICACIÓN)} \longrightarrow 9 \text{ (PRE-LIQUIDADO)}$, garantizando la coherencia histórica del ciclo de vida. | Ciclo de Vida del Itemplan |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida permisos transaccionales mediante scope `mas_despliegue:quiebres_opex:rollback`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-046`  
  *Texto oficial:* `"La obra {itemplan} fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBO-008`: `"Debe Ingresar un comentario!"`
  * `MSG-MAS-QBO-009`: `"No se encontró el código de solicitud o Itemplan."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-046`: `"¿Está seguro de realizar el rollback de la obra OPEX {itemplan}? Esta acción cancelará las solicitudes activas de compra y devolverá la obra a pre-liquidación."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`txtComentarioDevolucionOpex` (Área de Texto):**
  * *Función Operativa:* Capturar la justificación técnica y financiera de la devolución.
  * *Evento / Acción Disparadora:* `input`, `blur`.
  * *Validación y Reglas Asociadas:* Validador reactivo `Validators.required` y `Validators.maxLength(512)`. Si el analista intenta confirmar con el campo vacío, se bloquea el botón y se emite la advertencia `MSG-MAS-QBO-008`.
  * *Feedback Visual:* Contador de caracteres al pie que se actualiza dinámicamente.
* **`btnConfirmarDevolucionOpex` (Botón de Acción):**
  * *Función Operativa:* Transmite la orden de rollback al endpoint `/api/v1/mas-despliegue/opex/quiebres/rollback-preliquidado`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Inicia una transacción atómica en el backend que cancela la solicitud de quiebre (`estado = 3`), cancela la solicitud hermana vinculada (si es tipo 3 cancela la edición tipo 2 y viceversa), registra en `tb_log_devoluciones_obra` con origen `5` y actualiza `idEstadoPlan = 9`.
  * *Feedback Visual:* Muestra spinner `spnProcesandoDevolucionOpex`, cierra el modal al concluir y emite toast de confirmación `MSG-MAS-SUC-046`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal emergente con diseño de advertencia preventiva (480px).
* **Flujo de Interacción:**
  1. El analista pulsa `icnAccionRollbackOpex` en la fila deseada.
  2. Aparece `mdlDevolucionObraOpex` solicitando la justificación.
  3. El usuario redacta: *"Presupuesto insuficiente en Línea OPEX. Se devuelve a contrata para recorte de partidas"*.
  4. Pulsa "Confirmar Devolución".
  5. El sistema procesa la transacción, la obra se retrotrae a `PRE-LIQUIDADO` y desaparece de la bandeja de quiebres, notificando el éxito de la operación.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-046 @smoke @happy_path
Escenario: Devolución exitosa de obra OPEX a pre-liquidado con cancelación concurrente
  Dado que la solicitud de certificación OPEX "2026-08-00543" de la obra "26-0004455667" está en quiebre no subsanable
  Y la obra registra una solicitud de edición vinculada "2026-08-00542"
  Y el analista autenticado con scope "mas_despliegue:quiebres_opex:rollback" abre el modal "mdlDevolucionObraOpex"
  Cuando ingresa la justificación "Falta de saldo proyectado en Línea OPEX de la fase. Se devuelve para re-liquidación"
  Y pulsa el botón "Confirmar Devolución"
  Entonces el sistema ejecuta la transacción atómica
  Y actualiza la solicitud activa a estado CANCELADO (estado = 3) con motivo "CANCELADO DESDE QUIEBRE"
  Y cancela concurrentemente la solicitud hermana de edición a estado CANCELADO (estado = 3)
  Y registra el log de devolución con origen 5 en "tb_log_devoluciones_obra"
  Y actualiza el Itemplan al estado PRE-LIQUIDADO (idEstadoPlan = 9) limpiando "flg_presupuesto_oc"
  Y cierra el modal emitiendo el mensaje de éxito "MSG-MAS-SUC-046"

@HU-MAS-046 @negative @validation
Escenario: Bloqueo de confirmación por omisión de justificación
  Dado que el analista abre el diálogo de devolución de obra OPEX
  Cuando intenta confirmar la acción dejando el campo "txtComentarioDevolucionOpex" vacío
  Entonces el sistema bloquea el envío transaccional
  Y muestra la alerta obligatoria "MSG-MAS-QBO-008"
  Y no aplica ningún cambio sobre el Itemplan ni sobre las solicitudes

@HU-MAS-046 @alternative @cancel
Escenario: Descarte del diálogo de devolución de obra OPEX
  Dado que el analista abrió el modal de devolución
  Cuando hace clic en el botón "Cancelar"
  Entonces el modal se cierra inmediatamente
  Y la obra permanece en su estado actual dentro de la bandeja de quiebres OPEX
```
