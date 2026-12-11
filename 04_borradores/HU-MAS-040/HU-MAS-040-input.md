---
id: "HU-MAS-040"
title: "Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
applicable_business_rules:
  - "RN-MAS-005"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/devolverObraQuiebreCapex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-040`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-040` (✅ Entregado)
* **Título de la Historia:** Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador Financiero / Supervisor Autorizado de Quiebres CAPEX (✅ Entregado; *Nota Legacy:* En el sistema anterior, la opción se mostraba en la grilla pero el equipo GETEC no podía utilizarla al estar restringida por código a 2 usuarios específicos).
* **Acción / Necesidad (Quiero):** Dictaminar la devolución (rollback) de una obra con quiebre presupuestal insubsanable, ingresando una justificación técnica obligatoria para cancelar atómicamente la solicitud activa (y su solicitud hermana de edición/certificación si existiese) y retrotraer el ciclo de vida del Itemplan al estado PRE-LIQUIDADO (✅ Entregado)
* **Valor / Beneficio (Para):** Reabrir la instancia técnica de liquidación en la bandeja de validación para que la contrata ajuste baremos, corrija partidas excesivas y regularice los montos sin dejar expedientes huérfanos ni inconsistencias en SAP ERP (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ADMIN_FINANCIERO_QUIEBRES` (*Nota de migración:* Se excluye del alcance operativo general de GETEC, subsanando el antipatrón legacy donde la opción era visible pero inoperable al estar amarrada a 2 IDs hardcoded).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_capex:rollback`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** El botón/icono `icnAccionRollback` se muestra habilitado en la grilla para obras en estado `EN CERTIFICACIÓN` (`idEstadoPlan = 22`) con solicitudes de compra de tipo 2 (Edición) o 3 (Certificación). Al hacer clic, despliega `mdlDevolucionObra`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `@Transactional` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_capex:rollback')")`. Valida la presencia de la justificación, actualiza las solicitudes en bloque, persiste la auditoría en la tabla de devoluciones y revierte el estado macro del plan de obra. Retorna HTTP 403 ante usuarios no autorizados.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En ocasiones, el incremento de costos liquidado por la EECC no cuenta con viabilidad de ampliación presupuestal en SAP ni con bolsas PEP alternativas. Para no bloquear indefinidamente la obra ni permitir certificaciones no financiadas, Finanzas ejecuta el rollback de obra hacia la etapa de pre-liquidación, permitiendo al gestor técnico y a la contrata renegociar las partidas declaradas.
* **Paso previo en la operación:** Auditoría de la solicitud en la bandeja de quiebres (`HU-MAS-037`) determinando que el quiebre no puede ser liberado económicamente.
* **Paso posterior en la operación:** La obra reaparece de inmediato en la `Bandeja de Validación` (`/bandejaValida`) en estado `PRE-LIQUIDADO`, permitiendo a la EECC volver a editar las partidas de mano de obra (`PO MO`) y generar una liquidación ajustada al presupuesto disponible.
* **Premisas de Estado:** La obra debe encontrarse en estado `EN CERTIFICACIÓN` (`idEstadoPlan = 22`) o con bandera activa de quiebre presupuestal (`flg_presupuesto_oc IN (1,2)`).
* 🚫 **Fuera de Alcance:**
  * Modificación directa de cantidades o precios en la grilla de partidas (se realiza en la bandeja de validación técnica).
  * Liberación de la solicitud o reasignación de PEP (atendida en `HU-MAS-038`).
  * Cancelación aislada de solicitudes sin retrotraer el estado del Itemplan (atendida en `HU-MAS-041`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDevolucionObra` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor para capturar la justificación y confirmar el rollback. | Modal centrado con foco automático en el área de texto. | ✅ Entregado |
| `lblTituloModalDevolucion` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Devolver Obra a Pre-Liquidación (Rollback)". | Texto destacado con icono de advertencia. | ✅ Entregado |
| `lblDetalleObraDevolver` | Etiqueta Informativa | **Sí** | Muestra el Itemplan, código de solicitud y estado operativo actual. | Texto formateado en solo lectura. | ✅ Entregado |
| `txtComentarioDevolucion` | Área de Texto (Textarea) | **Sí** | Captura la justificación formal del rollback técnico. Dispara `input`, `blur`. | Campo obligatorio, longitud mínima de 10 caracteres y máxima de 512 caracteres (`maxLength="512"`). | ✅ Entregado |
| `lblContadorCaracteres` | Etiqueta Informativa Dinámica | **No** | Informa el número de caracteres ingresados vs límite (`{actual}/512`). | Actualización reactiva en tiempo real mientras el usuario tipea. | ✅ Entregado |
| `btnConfirmarDevolucion` | Botón de Acción Principal | **Sí** | Ejecuta la transacción de rollback y cancelación. Dispara `onClick`. | Deshabilitado si `txtComentarioDevolucion` está vacío o incompleto. Activa `spnProcesandoDevolucion`. | ✅ Entregado |
| `btnCancelarDevolucion` | Botón de Cierre / Descarte | **Sí** | Descarta la acción y cierra el modal sin alterar datos. Dispara `onClick`. | Cierra el diálogo y restablece el formulario reactivo. | ✅ Entregado |
| `spnProcesandoDevolucion` | Indicador de Progreso | **No** | Rueda animada que indica procesamiento transaccional en backend. | Visible únicamente mientras la petición HTTP está activa. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-005` | Retorno por Rechazo de Liquidación a Estado EN OBRA | Complementa el circuito de rechazo: el rollback en quiebres retrotrae la obra a `PRE-LIQUIDADO` para reabrir la revisión de partidas. | Máquina de Estados |
| `RN-MAS-008` | Sincronización Obligatoria entre Edición de OC y Firmas para Certificar | Al cancelarse las solicitudes vinculadas por rollback, cualquier trámite de edición o certificación en curso queda desestimado sincronizadamente. | Integridad de Flujo |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica a obras CAPEX asociadas a estructuras de capital. | Clasificación Presupuestal |
| `RN-MAS-024` | Unicidad de Orden de Compra y Ausencia de Quiebres | La ejecución del rollback limpia la marca de quiebre (`flg_presupuesto_oc = NULL`), permitiendo que el Itemplan retome su gestión. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Resuelve la solicitud detenida mediante retorno al punto de liquidación de partidas. | Resolución de Excepción |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Transiciona el estado del Itemplan de forma atómica: $\text{idEstadoPlan: } 22 \text{ (EN CERTIFICACIÓN)} \longrightarrow 9 \text{ (PRE-LIQUIDADO)}$, garantizando la coherencia histórica del ciclo de vida. | Ciclo de Vida del Itemplan |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida permisos transaccionales mediante scope `mas_despliegue:quiebres_capex:rollback`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-040`  
  *Texto oficial:* `"La obra {itemplan} fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBR-007`: `"Debe Ingresar un comentario!"`
  * `MSG-MAS-QBR-008`: `"No se encontró el código de solicitud o Itemplan."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-040`: `"¿Está seguro de realizar el rollback de la obra {itemplan}? Esta acción cancelará las solicitudes activas de compra y devolverá la obra a pre-liquidación."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`txtComentarioDevolucion` (Área de Texto):**
  * *Función Operativa:* Capturar la justificación técnica y financiera del motivo de devolución.
  * *Evento / Acción Disparadora:* `input`, `blur`.
  * *Validación y Reglas Asociadas:* Validador reactivo `Validators.required` y `Validators.maxLength(512)`. Si el analista intenta confirmar con el campo vacío, se bloquea el botón y se emite la advertencia `MSG-MAS-QBR-007`.
  * *Feedback Visual:* Contador de caracteres al pie del campo que se actualiza dinámicamente y se resalta en amarillo al alcanzar 500 caracteres.
* **`btnConfirmarDevolucion` (Botón de Acción):**
  * *Función Operativa:* Transmite la orden de rollback al endpoint `/api/v1/mas-despliegue/capex/quiebres/rollback-preliquidado`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Inicia una transacción atómica en el backend que cancela la solicitud de quiebre (`estado = 3`), cancela la solicitud hermana (si es tipo 3 cancela la edición tipo 2 y viceversa), registra en `tb_log_devoluciones_obra` y actualiza `idEstadoPlan = 9`.
  * *Feedback Visual:* Muestra spinner `spnProcesandoDevolucion`, cierra el modal al concluir y emite toast de confirmación `MSG-MAS-SUC-040`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal emergente con diseño de alerta preventiva (bordes redondeados, encabezado en tono ámbar y descripción clara del impacto operativo).
* **Manejo de Estado Reactivo:** FormGroup `frmDevolucionObra` gestionando el control reactivo del comentario.
* **Flujo de Interacción:**
  1. El analista pulsa el icono de rollback `icnAccionRollback` en la fila deseada.
  2. Aparece `mdlDevolucionObra` solicitando la justificación.
  3. El usuario redacta: *"Presupuesto insuficiente en PEP 1. Contrata debe reducir partidas de mano de obra excedentes"*.
  4. Pulsa "Confirmar Devolución".
  5. El sistema procesa la transacción, la obra se retrotrae a `PRE-LIQUIDADO` y desaparece de la bandeja de quiebres, notificando el éxito de la operación.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-040 @smoke @happy_path
Escenario: Devolución exitosa de obra a pre-liquidado con cancelación concurrente de solicitudes
  Dado que la solicitud de certificación "2026-04-00998" de la obra "26-0008877665" está en quiebre presupuestal
  Y la obra registra una solicitud de edición vinculada "2026-04-00997"
  Y el analista autenticado con scope "mas_despliegue:quiebres_capex:rollback" abre el modal "mdlDevolucionObra"
  Cuando ingresa la justificación "Falta de saldo en bolsa CAPEX. Se devuelve para ajuste de partidas por la EECC"
  Y pulsa el botón "Confirmar Devolución"
  Entonces el sistema ejecuta la transacción atómica
  Y actualiza la solicitud activa a estado CANCELADO (estado = 3) con motivo "CANCELADO DESDE QUIEBRE"
  Y cancela concurrentemente la solicitud hermana de edición a estado CANCELADO (estado = 3)
  Y registra el log de devolución en "tb_log_devoluciones_obra"
  Y actualiza el Itemplan al estado PRE-LIQUIDADO (idEstadoPlan = 9) limpiando "flg_presupuesto_oc"
  Y cierra el modal emitiendo el mensaje de éxito "MSG-MAS-SUC-040"

@HU-MAS-040 @negative @validation
Escenario: Bloqueo de confirmación por omisión de justificación
  Dado que el analista abre el diálogo de devolución de obra
  Cuando intenta confirmar la acción dejando el campo "txtComentarioDevolucion" vacío
  Entonces el sistema bloquea el envío transaccional
  Y muestra la alerta obligatoria "MSG-MAS-QBR-007"
  Y no aplica ningún cambio sobre el Itemplan ni sobre las solicitudes

@HU-MAS-040 @alternative @cancel
Escenario: Descarte del diálogo de devolución de obra
  Dado que el analista abrió el modal de devolución
  Cuando hace clic en el botón "Cancelar" o en la cruz de cierre
  Entonces el modal se cierra inmediatamente
  Y la obra permanece en su estado actual dentro de la bandeja de quiebres
```
