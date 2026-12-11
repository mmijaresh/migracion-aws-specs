---
id: "HU-MAS-047"
title: "Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX"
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
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/cancelarSolicitudQuiebreDespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Confirmation Dialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-047`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-047` (✅ Entregado)
* **Título de la Historia:** Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Supervisor de Finanzas / Administrador de Quiebres OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Desestimar y anular de forma unitaria una solicitud de Orden de Compra OPEX en quiebre que haya quedado obsoleta, duplicada o improcedente, transitándola al estado CANCELADO y liberando la marca de quiebre de la obra sin alterar el estado macro del Itemplan (✅ Entregado)
* **Valor / Beneficio (Para):** Depurar la bandeja de contingencias operativas inviables de forma controlada y segura, asegurando la auditoría de baja y evitando bloqueos artificiales en el plan de obra (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_opex:cancelar_solicitud`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:nivel_atribucion == "SUPERVISOR"`
* **Comportamiento en Frontend (Angular 18+):** Control visual restringido mediante directiva estructural `*hasPermission="'mas_despliegue:quiebres_opex:cancelar_solicitud'"`. Al activarse, despliega el diálogo de confirmación `mdlConfirmarCancelacionOpex`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:cancelar_solicitud')")`. Ejecuta la cancelación de la solicitud y limpia `flg_presupuesto_oc` en una única transacción atómica.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el ciclo de atención de compras corrientes, pueden suscitarse solicitudes en quiebre que quedan descartadas por duplicidades o errores de cotización. El sistema provee un mecanismo formal de baja controlada bajo perfil supervisor para depurar estos casos.
* **Nota Operativa de Evolución:** En el sistema legacy, el botón en la grilla fue suprimido mediante ticket `#20240424-000003` para prevenir cancelaciones indiscriminadas por operadores generales. En la arquitectura To-Be, la capacidad se expone de forma gobernada bajo scope RBAC restrictivo y confirmación en dos pasos.
* **Paso previo en la operación:** Identificación en la grilla de la solicitud improcedente por el supervisor financiero (`HU-MAS-043`).
* **Paso posterior en la operación:** La solicitud cancelada pasa al estado `CANCELADO` (`estado = 3`), la obra queda liberada de la marca de quiebre y el registro se remueve de la bandeja activa.
* **Premisas de Estado:** La solicitud debe encontrarse en estado de quiebre presupuestal activo (`flg_presupuesto_oc IN (1,2,3)`).
* 🚫 **Fuera de Alcance:**
  * Retrotraer el estado macro del Itemplan a pre-liquidación (atendida en `HU-MAS-046`).
  * Reasignación de combinatoria contable (atendida en `HU-MAS-044`).
  * Liquidación de partidas de obra.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `spn`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlConfirmarCancelacionOpex` | Diálogo Modal de Confirmación | **Sí** | Despliega la confirmación de desestimación formal de la solicitud. | Diálogo modal centrado con backdrop bloqueado. | ✅ Entregado |
| `lblTituloModalCancelacionOpex` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Cancelar Solicitud en Quiebre OPEX". | Texto destacado con icono de alerta de baja. | ✅ Entregado |
| `lblDetalleSolicitudCancelarOpex` | Etiqueta Informativa | **Sí** | Informa el código de solicitud, Itemplan y tipo de transacción. | Solo lectura formateado. | ✅ Entregado |
| `txtJustificacionCancelacionOpex` | Área de Texto (Textarea) | **No** | Permite ingresar un motivo o referencia de la cancelación administrativa. Dispara `input`. | Longitud máxima de 250 caracteres. | ✅ Entregado |
| `btnConfirmarCancelacionOpex` | Botón de Acción Principal | **Sí** | Confirma la anulación de la solicitud en base de datos. Dispara `onClick`. | Habilitado siempre. Muestra `spnCancelandoSolicitudOpex` durante el envío. | ✅ Entregado |
| `btnCancelarModalCancelacionOpex` | Botón de Cierre / Descarte | **Sí** | Descarta la baja de la solicitud. Dispara `onClick`. | Cierra el diálogo sin aplicar modificaciones. | ✅ Entregado |
| `spnCancelandoSolicitudOpex` | Indicador de Progreso | **No** | Rueda animada de espera durante la transacción HTTP. | Visible únicamente mientras se procesa la cancelación. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica a solicitudes de gasto operativo (OPEX) en quiebre. | Clasificación Presupuestal |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La cancelación unitaria de la solicitud limpia la bandera `flg_presupuesto_oc = NULL` de la obra, permitiendo que el plan de obra no quede bloqueado indefinidamente. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | La solicitud desestimada transiciona atómicamente al estado `CANCELADO` (`estado = 3`), registrando la traza con tipo `'LIBERADO POR CANCELAR SOLICITUD'`. | Transición Atómica |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | La cancelación no retrotrae el estado macro del Itemplan (preserva su estado operativo previo). | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Requiere scope supervisor `mas_despliegue:quiebres_opex:cancelar_solicitud`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-047`  
  *Texto oficial:* `"La solicitud {codigoSolicitud} ha sido cancelada exitosamente y la obra {itemplan} fue liberada de la contingencia OPEX."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBO-009`: `"No se encontró el código de solicitud o Itemplan."`
  * `MSG-MAS-QBR-009`: `"Acción no autorizada: requiere privilegios de supervisión financiera."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-047`: `"¿Está seguro de que desea cancelar definitivamente la solicitud OPEX {codigoSolicitud}? Esta acción dará de baja la solicitud de compra sin opción a reversión."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnConfirmarCancelacionOpex` (Botón de Acción):**
  * *Función Operativa:* Transmite la orden de anulación al endpoint `/api/v1/mas-despliegue/opex/quiebres/cancelar-solicitud`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Inicia una transacción atómica que actualiza la solicitud a estado `3` (CANCELADO), asienta la auditoría con tipo `'LIBERADO POR CANCELAR SOLICITUD'` y limpia `flg_presupuesto_oc = NULL` en `planobra`.
  * *Feedback Visual:* Muestra spinner `spnCancelandoSolicitudOpex`, cierra el diálogo y emite toast de confirmación `MSG-MAS-SUC-047`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal de confirmación sobrio y focalizado (480px).
* **Flujo de Interacción:**
  1. El supervisor financiero hace clic en la acción de cancelar solicitud para un registro OPEX específico.
  2. El sistema despliega `mdlConfirmarCancelacionOpex` mostrando los datos de la solicitud.
  3. El supervisor puede ingresar opcionalmente una justificación breve y pulsa "Confirmar Cancelación".
  4. El backend efectúa la baja transaccional, actualiza la auditoría y retorna código exitoso.
  5. La fila desaparece de la bandeja de quiebres activos.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-047 @smoke @happy_path
Escenario: Cancelación unitaria exitosa de solicitud en quiebre OPEX por supervisor financiero
  Dado que una solicitud de creación de OC OPEX "2026-09-00213" está en quiebre y resulta improcedente
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_opex:cancelar_solicitud"
  Cuando abre el diálogo de confirmación y confirma la cancelación
  Entonces el sistema actualiza la solicitud al estado CANCELADO (estado = 3)
  Y limpia la bandera de quiebre "flg_presupuesto_oc = NULL" del Itemplan
  Y registra la traza de auditoría con tipo "LIBERADO POR CANCELAR SOLICITUD"
  Y remueve el registro de la bandeja de quiebres mostrando el mensaje "MSG-MAS-SUC-047"

@HU-MAS-047 @security @unauthorized
Escenario: Intento de cancelación por usuario sin privilegios de supervisión financiera
  Dado que un analista sin el scope "mas_despliegue:quiebres_opex:cancelar_solicitud" intenta disparar la cancelación
  Cuando el endpoint procesa la llamada
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-QBR-009" impidiendo la modificación de la solicitud

@HU-MAS-047 @alternative @cancel
Escenario: Descarte del diálogo de cancelación OPEX
  Dado que el supervisor abrió el modal de confirmación de cancelación
  Cuando pulsa el botón "Cancelar"
  Entonces el modal se cierra sin aplicar ningún cambio sobre la solicitud ni sobre la obra
```
