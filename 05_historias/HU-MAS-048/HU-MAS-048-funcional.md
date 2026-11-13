---
id: HU-MAS-048
title: "Especificación Funcional: Liberación Administrativa Directa de Solicitud en Quiebre OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-048 -- Especificación Funcional: Liberación Administrativa Directa de Solicitud en Quiebre OPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Jefaturas Financieras (TDP / GETEC / Contratistas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/liberarQuiebreAdmOpex`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres OPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el mecanismo de excepción ejecutiva y liberación administrativa acelerada ("fast-track") para solicitudes de **Orden de Compra OPEX** (gasto operativo) retenidas en la **Bandeja de Quiebres**. Diseñado para contingencias prioritarias o acuerdos directos con comités financieros donde el gasto cuenta con autorización gerencial en la Línea OPEX, este procedimiento faculta a las Jefaturas de GETEC y Supervisores Financieros a destrabar la solicitud directamente sin necesidad de interactuar con formularios modales de sustitución contable ni selección de cuentas, habilitándola de inmediato para la atención masiva de compras con plena trazabilidad de auditoría.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Jefatura GETEC o Supervisor Financiero autorizado (`ROLE_ADMIN_FINANCIERO_QUIEBRES`, `ROLE_JEFATURA_GETEC`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra OPEX en quiebre que posea visto bueno gerencial y confirmar su liberación administrativa directa en un diálogo de confirmación.
* **Para:** Levantar la contingencia presupuestal de inmediato, limpiar la bandera de quiebre y transferir la solicitud al circuito de atención de compras con trazabilidad de auditoría, destrabando obras críticas con agilidad y control.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Jefatura GETEC / Supervisor Financiero** | `ROLE_ADMIN_FINANCIERO_QUIEBRES`, `ROLE_JEFATURA_GETEC` | Evaluación de contingencias urgentes, clic en icono de acción directa, confirmación de la atribución especial y asunción de responsabilidad en bitácora. |
| **Analista de Finanzas / GETEC** | `ROLE_ANALISTA_FINANZAS` | Visualización del estado liberado en la bandeja de quiebres y seguimiento en reportes de auditoría. |
| **Operador de Atención Masiva** | `ROLE_OPERADOR_COMPRAS` | Recepción de la solicitud liberada en la bandeja de atención masiva de órdenes de compra OPEX. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa autenticada con nivel de atribución de supervisión o jefatura financiera.
2. La solicitud de Orden de Compra OPEX debe figurar en la bandeja de quiebres en estado pendiente con marca de contingencia presupuestal activa.
3. La obra debe contar con autorización ejecutiva para proceder sin reajuste contable en su estructura de gasto corriente.

### 3.2 Disparadores
* El supervisor financiero hace clic sobre el icono de acción **Liberación Administrativa Directa** (`icnAccionLiberarAdmOpex`) en la fila correspondiente de la grilla de quiebres OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Liberación Directa"]
        start_node(["🟢 Inicio: Clic en icnAccionLiberarAdmOpex"]) --> check_auth{"¿Usuario Posee Permiso Especial?"}
        check_auth -- "No" --> show_denied["🚫 Mostrar Mensaje de Bloqueo MSG-MAS-QBR-009"]
        show_denied --> end_denied(["🔴 Fin: Acción Denegada"])
        check_auth -- "Sí" --> open_dialog["🪟 Abrir Diálogo Modal mdlConfirmarLiberacionAdminOpex"]
    end

    subgraph S2 ["2. Confirmación de Atribución"]
        open_dialog --> show_summary["📋 Exhibir Itemplan, Código de Solicitud y Advertencia de Responsabilidad"]
        show_summary --> prompt_confirm{"¿Confirmar Liberación Directa?"}
        prompt_confirm -- "Cancelar" --> close_dialog["❌ Cerrar Diálogo sin Modificaciones"]
        close_dialog --> end_cancel(["🔴 Fin: Solicitud Permanece en Quiebre"])
        prompt_confirm -- "Ejecutar" --> execute_fasttrack["⚡ Procesar Liberación Directa en Backend"]
    end

    subgraph S3 ["3. Ejecución Transaccional y Cierre"]
        execute_fasttrack --> clean_flag["🧹 Limpiar Marca de Contingencia Presupuestal en la Obra"]
        clean_flag --> mark_liberated["✅ Marcar Condición de Liberado y Asentar Supervisor y Fecha"]
        mark_liberated --> log_audit["📝 Registrar Dictamen en Bitácora de Auditoría (Tipo: LIBERADO, Comentario: ADMINISTRATIVO)"]
        log_audit --> emit_success["🎉 Emitir Mensaje de Éxito MSG-MAS-SUC-048"]
        emit_success --> refresh_grid["🔄 Actualizar Bandeja y Retirar Solicitud de la Grilla"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud Habilitada para Atención Masiva OPEX"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Selección y Despliegue de Confirmación
1. El supervisor financiero identifica en la Bandeja de Quiebres OPEX la solicitud que requiere desahogo urgente.
2. Hace clic en el icono interactivo `icnAccionLiberarAdmOpex`.
3. El sistema valida las credenciales del usuario y abre el diálogo modal `mdlConfirmarLiberacionAdminOpex`.
4. El diálogo muestra el código del Itemplan, código de solicitud y la advertencia: *"¿Está seguro de que desea ejecutar la liberación administrativa directa para la solicitud OPEX {codigoSolicitud}? Esta acción quedará registrada bajo su responsabilidad en la bitácora financiera."* (`MSG-MAS-CNF-048`).

### Paso 2: Ejecución de la Acción
1. El supervisor pulsa el botón `btnEjecutarLiberacionAdminOpex`.
2. Se activa el indicador animado `spnLiberandoAdminOpex` y se inhabilitan los botones para evitar dobles envíos.
3. El sistema aplica las siguientes transformaciones de forma indivisible:
   * Remueve la marca de contingencia presupuestal de la obra.
   * Marca la condición formal de liberación de la obra asentando el usuario supervisor y el timestamp exacto.
   * Asienta el registro en la bitácora histórica de quiebres con tipificación de acción `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y observación técnica `'ADMINISTRATIVO'`.
   * Preserva el estado macro de ciclo de vida del Itemplan.

### Paso 3: Notificación y Transferencia
1. El diálogo se cierra automáticamente.
2. Se presenta una notificación toast verde de éxito con el mensaje oficial `MSG-MAS-SUC-048`.
3. La fila desaparece de la bandeja de quiebres OPEX y la solicitud queda inmediatamente visible en la bandeja de atención masiva de compras.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Aplica los lineamientos de asignación presupuestal y control financiero específicos para proyectos bajo modalidad de gasto operativo (OPEX).
* **`RN-MAS-024` -- Remoción de Marca de Excepción Presupuestal:** Establece que al liberarse la solicitud, la obra queda libre de la marca de contingencia presupuestal y marcada formalmente como liberada.
* **`RN-MAS-028` -- Bifurcación y Resolución de Solicitudes en Quiebre:** La liberación directa resuelve la contingencia registrando la traza con tipo `'LIBERADO'` y comentario oficial `'ADMINISTRATIVO'`.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados y Trazabilidad:** Mantiene la coherencia histórica del ciclo de vida de la obra y la inmutabilidad de la bitácora financiera.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige credenciales con nivel de supervisión financiera, erradicando listas fijas de usuarios.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-048` | Éxito | `"La solicitud {codigoSolicitud} de la obra {itemplan} fue liberada administrativamente con éxito."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBO-009` | Error | `"No se encontró el código de solicitud o Itemplan."` | Cuadro de diálogo modal de error crítico impidiendo el procesamiento. |
| `MSG-MAS-QBR-009` | Error / Seguridad | `"Acción no autorizada: requiere privilegios de supervisión financiera."` | Banner de error y bloqueo de acción por falta de permisos. |
| `MSG-MAS-CNF-048` | Confirmación | `"¿Está seguro de que desea ejecutar la liberación administrativa directa para la solicitud OPEX {codigoSolicitud}? Esta acción quedará registrada bajo su responsabilidad en la bitácora financiera."` | Modal de confirmación con botones 'Aceptar' y 'Cancelar'. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`icnAccionLiberarAdmOpex` (Icono Interactivo de Acción Directa):**
  * *Ubicación y Estilo:* Botón de acción rápida en la columna "ACCIÓN" de la grilla de quiebres OPEX, estilizado con icono de rayo/autorización.
  * *Control de Visibilidad:* Visible únicamente para usuarios autorizados con atribución de supervisión.
* **`mdlConfirmarLiberacionAdminOpex` (Diálogo Modal de Confirmación):**
  * *Ubicación y Estilo:* Modal centrado en pantalla con fondo oscurecido (backdrop), cabecera con icono de autorización especial y descripción del impacto operativo.
  * *Campos de Lectura:* Identificador del Itemplan y Código de Solicitud de Compra.
* **`btnEjecutarLiberacionAdminOpex` (Botón de Aprobación):**
  * *Comportamiento:* Botón primario en azul institucional. Al hacer clic, ejecuta la transacción directa y activa el spinner de espera.
* **`btnCancelarLiberarAdminOpex` (Botón de Descarte):**
  * *Comportamiento:* Botón secundario que cancela la acción y cierra el diálogo sin modificar el estado del sistema.
* **`spnLiberandoAdminOpex` (Indicador de Progreso):**
  * *Comportamiento:* Spinner superpuesto sobre el botón de confirmación mientras la solicitud se procesa en el servidor.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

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

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) — Provee la consola de quiebres sobre la cual se invoca la acción acelerada.
* **Módulo Receptor:** [`Atención Masiva de Compras OPEX (HU-MAS-016)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-016/HU-MAS-016.md) — Recibe la solicitud habilitada para atención de pedidos en SAP.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

