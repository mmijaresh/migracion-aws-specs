---
id: "HU-MAS-048"
title: "Liberación Administrativa Directa de Solicitud en Quiebre OPEX"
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
  endpoint: "/liberarQuiebreAdmOpex"
target_architecture:
  frontend: "Angular 18+ (Direct Action / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-048`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-048` (✅ Entregado)
* **Título de la Historia:** Liberación Administrativa Directa de Solicitud en Quiebre OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Jefatura / Supervisor Financiero GETEC (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ejecutar una liberación directa y acelerada de una solicitud de Orden de Compra OPEX en quiebre presupuestal mediante una atribución de supervisión especial, asentando la auditoría con tipo administrativo y limpiando la bandera de quiebre de la obra sin exigir formularios modales (✅ Entregado)
* **Valor / Beneficio (Para):** Destrabar con agilidad contingencias presupuestales urgentes o autorizadas verbalmente por comités de inversión, garantizando que el expediente pase de inmediato a la atención masiva de compras (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ADMIN_FINANCIERO_QUIEBRES`, `ROLE_JEFATURA_GETEC`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_opex:liberar_admin`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:nivel_atribucion == "SUPERVISOR"`
* **Comportamiento en Frontend (Angular 18+):** El botón/icono `icnAccionLiberarAdmOpex` se muestra visible en la grilla únicamente para usuarios cuyo token JWT contenga el scope `mas_despliegue:quiebres_opex:liberar_admin` mediante directiva estructural `*hasPermission`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:liberar_admin')")`. Sustituye la validación legacy por listas de IDs de usuario hardcodeados (`Cobra::usuariosLiberarQuiebreAdm`) por la comprobación dinámica del scope JWT. Ejecuta la liberación atómica en Aurora PostgreSQL y retorna HTTP 403 ante llamadas no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En escenarios de contingencia operativa o priorización ejecutiva donde una obra cuenta con visto bueno presupuestal gerencial para gasto corriente, los supervisores financieros requieren un mecanismo "fast-track" para levantar la contingencia presupuestal sin reconfigurar datos de entrada manuales.
* **Paso previo en la operación:** Identificación en la bandeja de quiebres OPEX de la solicitud a ser liberada por el supervisor (`HU-MAS-043`).
* **Paso posterior en la operación:** La solicitud transiciona inmediatamente a estado habilitado y queda disponible en la bandeja de atención masiva OPEX (`/upMasiOcMenOpex`).
* **Premisas de Estado:** La solicitud debe encontrarse en estado de quiebre activo (`flg_presupuesto_oc IN (1,2,3)`).
* 🚫 **Fuera de Alcance:**
  * Reasignación manual de cuenta contable o CECO (gestionada en `HU-MAS-044`).
  * Cancelación de la solicitud (gestionada en `HU-MAS-047`).
  * Devolución de obra a pre-liquidación (gestionada en `HU-MAS-046`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`lbl`, `btn`, `mdl`, `spn`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `icnAccionLiberarAdmOpex` | Icono Interactivo en Fila | **Sí** | Abre la confirmación de liberación administrativa directa. Dispara `onClick`. | Visible únicamente si el usuario posee scope `mas_despliegue:quiebres_opex:liberar_admin`. | ✅ Entregado |
| `mdlConfirmarLiberacionAdminOpex` | Diálogo Modal de Confirmación | **Sí** | Despliega la confirmación explícita de liberación por atribución especial. | Modal centrado con backdrop estático. | ✅ Entregado |
| `lblTituloModalLiberarAdminOpex` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Liberación Administrativa Directa OPEX". | Texto destacado con icono de autorización especial. | ✅ Entregado |
| `lblMensajeConfirmacionAdminOpex` | Etiqueta Informativa | **Sí** | Muestra el texto de confirmación detallando Itemplan y código de solicitud. | Texto solo lectura formateado. | ✅ Entregado |
| `btnEjecutarLiberacionAdminOpex` | Botón de Acción Principal | **Sí** | Confirma y dispara la liberación administrativa al backend. Dispara `onClick`. | Habilitado siempre. Muestra `spnLiberandoAdminOpex` durante el procesamiento. | ✅ Entregado |
| `btnCancelarLiberarAdminOpex` | Botón de Cierre / Descarte | **Sí** | Cancela la acción sin alterar datos. Dispara `onClick`. | Cierra el diálogo y preserva el estado de la solicitud. | ✅ Entregado |
| `spnLiberandoAdminOpex` | Indicador de Progreso | **No** | Rueda animada de espera durante la llamada HTTP. | Visible únicamente mientras se procesa la transacción. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica exclusivamente a solicitudes OPEX. | Clasificación Presupuestal |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La liberación administrativa limpia de forma atómica la bandera `flg_presupuesto_oc = NULL`, setea `flg_liberacion = 1` y registra al supervisor responsable y la fecha-hora de atención. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Registra la auditoría en `log_bandeja_quiebre` con tipo `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y comentario `'ADMINISTRATIVO'`. | Auditoría de Excepción |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Mantiene la coherencia de estados de la obra sin regresiones arbitrarias. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige token válido con scope `mas_despliegue:quiebres_opex:liberar_admin`. Erradica el acoplamiento a IDs de usuario legacy. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-048`  
  *Texto oficial:* `"La solicitud {codigoSolicitud} de la obra {itemplan} fue liberada administrativamente con éxito."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBO-009`: `"No se encontró el código de solicitud o Itemplan."`
  * `MSG-MAS-QBR-009`: `"Acción no autorizada: requiere privilegios de supervisión financiera."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-048`: `"¿Está seguro de que desea ejecutar la liberación administrativa directa para la solicitud OPEX {codigoSolicitud}? Esta acción quedará registrada bajo su responsabilidad en la bitácora financiera."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`icnAccionLiberarAdmOpex` (Icono Interactivo):**
  * *Función Operativa:* Acceso directo para supervisores financieros desde la fila de la grilla.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Condicionado por la directiva estructural `*hasPermission="'mas_despliegue:quiebres_opex:liberar_admin'"`.
  * *Feedback Visual:* Ícono de rayo o escudo con tooltip "Liberación Administrativa Directa OPEX".
* **`btnEjecutarLiberacionAdminOpex` (Botón de Acción):**
  * *Función Operativa:* Envía el payload `{itemplan, codigoSolicitud}` al endpoint `/api/v1/mas-despliegue/opex/quiebres/liberar-administrativo`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Ejecuta la liberación directa, actualiza `planobra.flg_presupuesto_oc = NULL`, `planobra.flg_liberacion = 1`, registra traza con comentario `'ADMINISTRATIVO'` e inserta marca de auditoría.
  * *Feedback Visual:* Muestra spinner `spnLiberandoAdminOpex`, cierra el modal y notifica mediante toast `MSG-MAS-SUC-048`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cuadro de diálogo de confirmación ágil y seguro (450px) con botón de ejecución resaltado en tono azul institucional.
* **Flujo de Interacción:**
  1. El supervisor financiero identifica la solicitud prioritaria en la grilla y pulsa `icnAccionLiberarAdmOpex`.
  2. Aparece `mdlConfirmarLiberacionAdminOpex` solicitando la confirmación de la atribución especial.
  3. El supervisor pulsa "Ejecutar Liberación".
  4. El sistema ejecuta la liberación en milisegundos, limpia la contingencia y refresca la bandeja.
  5. La solicitud queda lista para la atención de OC OPEX.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-048 @smoke @happy_path
Escenario: Liberación administrativa directa exitosa por supervisor autorizado en OPEX
  Dado que una solicitud de creación de OC OPEX "2026-10-00199" de la obra "26-0005566778" está en quiebre presupuestal
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_opex:liberar_admin"
  Cuando pulsa sobre el icono de liberación administrativa directa y confirma la operación en el diálogo
  Entonces el sistema ejecuta la liberación sin exigir formulario de cambio de combinatoria
  Y actualiza la obra limpiando la bandera "flg_presupuesto_oc = NULL" y seteando "flg_liberacion = 1"
  Y asienta la traza de auditoría en "log_bandeja_quiebre" con tipo "LIBERADO" y comentario "ADMINISTRATIVO"
  Y cierra el diálogo desplegando la notificación "MSG-MAS-SUC-048"
  Y remueve el registro de la bandeja de quiebres OPEX

@HU-MAS-048 @security @unauthorized
Escenario: Bloqueo de liberación administrativa OPEX para usuario sin scope autorizado
  Dado que un usuario sin el scope "mas_despliegue:quiebres_opex:liberar_admin" intenta invocar el endpoint de liberación directa
  Cuando el backend procesa la petición
  Entonces responde con estado HTTP 403 Forbidden
  Y emite el mensaje de rechazo oficial "MSG-MAS-QBR-009"
  Y no aplica ninguna modificación en base de datos

@HU-MAS-048 @alternative @cancel
Escenario: Cancelación de la confirmación de liberación administrativa OPEX
  Dado que el supervisor abrió el diálogo de confirmación de liberación directa
  Cuando hace clic en el botón "Cancelar"
  Entonces el diálogo se cierra inmediatamente
  Y la solicitud permanece intacta en estado de quiebre dentro de la bandeja OPEX
```
