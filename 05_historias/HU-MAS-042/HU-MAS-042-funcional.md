---
id: HU-MAS-042
title: "Especificación Funcional: Liberación Administrativa Directa de Contingencia Presupuestal CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-042 -- Especificación Funcional: Liberación Administrativa Directa de Contingencia Presupuestal CAPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Jefaturas de Proyecto y Auditores Financieros (TDP / GETEC / Finanzas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\longrightarrow$ `/liberarQuiebreAdm`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el mecanismo de excepción ejecutiva y tramitación acelerada ("fast-track") para la liberación de solicitudes de **Orden de Compra CAPEX** retenidas en la **Bandeja de Quiebres**. Diseñado para situaciones de contingencia operativa urgente, acuerdos de comités de inversión o autorizaciones expresas de las jefaturas donde la obra cuenta con respaldo gerencial de fondos, este procedimiento permite a las Jefaturas de GETEC y Supervisores Financieros autorizados liberar directamente la solicitud sin requerir el diligenciamiento de formularios modales complejos de reasignación presupuestal ni sustitución de partidas. Con esta acción, la contingencia queda formalmente levantada, se asienta la traza de auditoría administrativa y la solicitud queda disponible de forma inmediata en el circuito de atención masiva de compras.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Jefatura GETEC o Supervisor Financiero autorizado (`ROLE_ADMIN_FINANCIERO_QUIEBRES`, `ROLE_JEFATURA_GETEC`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra CAPEX en quiebre que posea visto bueno gerencial y confirmar su liberación administrativa directa en un diálogo de confirmación.
* **Para:** Levantar la contingencia presupuestal de inmediato, limpiar la condición de quiebre y transferir la solicitud al circuito de atención de compras con trazabilidad de auditoría, destrabando obras críticas con agilidad y control.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Supervisor Financiero de Quiebres** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Evaluación de contingencias urgentes, apertura del diálogo de confirmación y autorización directa de liberación. |
| **Jefatura GETEC** | `ROLE_JEFATURA_GETEC` | Atribución gerencial especial para autorizar la liberación expedita de obras estratégicas o prioritarias. |
| **Analista de Quiebres / Operador** | `ROLE_ANALISTA_GETEC` | Visualización en bandeja; no posee visibilidad ni acceso al botón de liberación directa. |
| **Auditor de Control Financiero** | `ROLE_AUDITOR_FINANCIERO` | Fiscalización y revisión de las liberaciones ejecutadas bajo atribución administrativa especial. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe contar con una sesión activa autenticada con el rol `ROLE_ADMIN_FINANCIERO_QUIEBRES` o `ROLE_JEFATURA_GETEC` y permisos específicos de liberación administrativa.
2. La solicitud de compra debe registrarse actualmente en la Bandeja de Quiebres CAPEX con estado de quiebre activo.
3. La obra asociada debe encontrarse en retención presupuestal activa.

### 3.2 Disparadores
* El supervisor financiero o jefatura hace clic sobre el icono de acción **Liberación Administrativa Directa** (`icnAccionLiberarAdm`) en la fila correspondiente a la solicitud observada dentro de la grilla de quiebres.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Liberación Directa"]
        start_node(["🟢 Inicio: Clic en icnAccionLiberarAdm"]) --> check_auth{"¿Usuario con Permiso Supervisor/Jefatura?"}
        check_auth -- "No" --> show_err["🚫 Alerta MSG-MAS-QBR-009: Acción No Autorizada"]
        show_err --> end_blocked(["🔴 Fin: Operación Bloqueada"])
        check_auth -- "Sí" --> open_modal["🪟 Desplegar Diálogo Modal mdlConfirmarLiberacionAdmin"]
    end

    subgraph S2 ["2. Confirmación de Atribución"]
        open_modal --> show_summary["📋 Presentar Resumen: Obra, Solicitud y Monto Retenido"]
        show_summary --> prompt_confirm["❓ Mostrar Advertencia MSG-MAS-CNF-042 (Responsabilidad Financiera)"]
        prompt_confirm --> user_choice{"¿Decisión del Usuario?"}
        user_choice -- "Cancelar / Cerrar" --> cancel_action["❌ Cerrar Diálogo sin Modificaciones"]
        cancel_action --> end_discard(["🔴 Fin: Solicitud Permanece en Quiebre"])
        user_choice -- "Confirmar Liberación" --> execute_release["⚡ Disparar Transacción de Liberación Directa"]
    end

    subgraph S3 ["3. Procesamiento y Cierre"]
        execute_release --> clean_contingency["🧹 Remover Marca de Quiebre Presupuestal de la Obra"]
        clean_contingency --> audit_entry["📝 Registrar Traza Inmutable: Tipo LIBERADO / Comentario ADMINISTRATIVO"]
        audit_entry --> set_ready["🚀 Habilitar Solicitud para Atención Masiva de Compras"]
        set_ready --> emit_success["🎉 Emitir Mensaje de Éxito MSG-MAS-SUC-042"]
        emit_success --> refresh_view["🔄 Actualizar Grilla y Retirar Registro de la Bandeja"]
        refresh_view --> end_success(["🔴 Fin: Solicitud Derivada para Generación de OC"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Selección y Apertura del Diálogo de Liberación
1. La jefatura o supervisor financiero identifica en la Bandeja de Quiebres CAPEX una solicitud que cuenta con autorización ejecutiva para su continuidad inmediata.
2. El usuario presiona el icono de acción de liberación administrativa directa.
3. El sistema valida las atribuciones del usuario y despliega el diálogo modal de confirmación `mdlConfirmarLiberacionAdmin`.

### Paso 2: Revisión de Resumen y Advertencia
1. El modal presenta de solo lectura los datos del trámite: código de solicitud, identificador de la obra (Itemplan) e importe en contingencia.
2. Se muestra de forma destacada el mensaje preventivo `MSG-MAS-CNF-042`, notificando que la operación quedará registrada bajo la responsabilidad directa del usuario en la bitácora financiera.
3. El usuario puede cancelar el diálogo o proceder haciendo clic en `btnEjecutarLiberacionAdmin`.

### Paso 3: Confirmación y Procesamiento Sincronizado
1. Al confirmar la acción, el sistema muestra el indicador de progreso `spnLiberandoAdmin` y deshabilita los controles de la pantalla.
2. El sistema aplica las siguientes transformaciones de forma indivisible:
   * **Remoción de Contingencia:** La obra queda desvinculada de la condición de quiebre presupuestal, registrando al usuario ejecutor y la marca temporal de atención.
   * **Trazabilidad Inmutable:** Se asienta el evento en la bitácora de auditoría con la etiqueta formal de liberación y el comentario descriptivo `"ADMINISTRATIVO"`.
   * **Habilitación de Circuito de Compra:** La solicitud de compra queda desbloqueada y lista para su procesamiento en la bandeja de atención masiva de compras.
   * **Preservación del Ciclo de Vida:** El estado de la obra se mantiene sin retrocesos ni modificaciones indebidas.

### Paso 4: Notificación y Depuración de la Bandeja
1. El diálogo modal se cierra automáticamente.
2. Se muestra una notificación toast de tipo éxito con el mensaje oficial `MSG-MAS-SUC-042`.
3. La grilla de la bandeja de quiebres se actualiza en tiempo real, excluyendo la solicitud liberada.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Aplica los lineamientos de asignación presupuestal y control financiero específicos para proyectos de inversión de capital (CAPEX) en contingencia.
* **`RN-MAS-024` -- Unicidad de Orden de Compra y Ausencia de Quiebres:** Establece que la liberación administrativa directa remueve la condición de quiebre de la obra y registra formalmente al usuario y la fecha-hora de atención.
* **`RN-MAS-028` -- Bifurcación y Resolución de Solicitudes en Quiebre:** Regula la salida administrativa expedita, registrando en auditoría el tipo `"LIBERADO"` bajo el módulo `"MAS DESPLIEGUE"` y el comentario `"ADMINISTRATIVO"`.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados e Integridad de Ciclo de Vida:** Garantiza la coherencia histórica del ciclo de vida de la obra sin regresiones arbitrarias.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige estrictamente credenciales activas y privilegios de supervisión/jefatura para ejecutar la liberación directa, sustituyendo listas rígidas de identificadores heredados.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-042` | Éxito | `"La solicitud {codigoSolicitud} de la obra {itemplan} fue liberada administrativamente con éxito."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBR-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Diálogo modal de error crítico impidiendo la acción. |
| `MSG-MAS-QBR-009` | Error / Bloqueo | `"Acción no autorizada: requiere privilegios de supervisión financiera."` | Banner de advertencia y bloqueo de la acción para perfiles no calificados. |
| `MSG-MAS-CNF-042` | Confirmación | `"¿Está seguro de que desea ejecutar la liberación administrativa directa para la solicitud {codigoSolicitud}? Esta acción quedará registrada bajo su responsabilidad en la bitácora financiera."` | Mensaje destacado dentro del cuerpo del diálogo modal de confirmación. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`icnAccionLiberarAdm` (Icono de Liberación Administrativa):**
  * *Ubicación y Estilo:* Icono interactivo en la columna de acciones de la grilla, con gráfico de escudo o rayo y tooltip explicativo. Visible únicamente para usuarios autorizados.
* **`mdlConfirmarLiberacionAdmin` (Diálogo Modal de Confirmación):**
  * *Ubicación y Estilo:* Modal centrado (ancho 450px) con fondo oscurecido (backdrop), cabecera con icono azul de autorización y cuerpo con detalle formateado.
* **`lblTituloModalLiberarAdmin` (Etiqueta de Encabezado):**
  * *Texto:* *"Liberación Administrativa Directa"*. Tipografía en negrita destacada.
* **`lblMensajeConfirmacionAdmin` (Etiqueta Informativa):**
  * *Comportamiento:* Presenta el texto de confirmación `MSG-MAS-CNF-042` con el código de solicitud e identificador de la obra en negrita.
* **`btnEjecutarLiberacionAdmin` (Botón Principal de Acción):**
  * *Comportamiento:* Botón en tono azul institucional. Al presionar, muestra el spinner y dispara la llamada transaccional.
* **`btnCancelarLiberarAdmin` (Botón Secundario):**
  * *Comportamiento:* Botón secundario que descarta la operación y cierra el diálogo sin alterar ningún dato.
* **`spnLiberandoAdmin` (Indicador de Progreso):**
  * *Comportamiento:* Spinner superpuesto sobre el botón de ejecución durante el procesamiento en el servidor.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-042 @smoke @happy_path
Escenario: Liberación administrativa directa exitosa por supervisor autorizado
  Dado que una solicitud de creación de OC "2026-06-00431" de la obra "26-0009988771" está en quiebre presupuestal
  Y el usuario autenticado posee privilegios de supervisión financiera o jefatura
  Cuando pulsa sobre el icono de liberación administrativa directa y confirma la operación en el diálogo
  Entonces el sistema ejecuta la liberación sin exigir formulario de cambio de PEP
  Y actualiza la obra limpiando la marca de quiebre presupuestal
  Y asienta la traza de auditoría con tipo "LIBERADO" y comentario "ADMINISTRATIVO"
  Y cierra el diálogo desplegando la notificación "MSG-MAS-SUC-042"
  Y remueve el registro de la bandeja de quiebres

@HU-MAS-042 @security @unauthorized
Escenario: Bloqueo de liberación administrativa para usuario sin atribuciones suficientes
  Dado que un usuario sin privilegios de supervisión intenta disparar la liberación directa
  Cuando el sistema evalúa los permisos del usuario
  Entonces bloquea la operación emitiendo la alerta "MSG-MAS-QBR-009"
  Y no aplica ninguna modificación en base de datos

@HU-MAS-042 @alternative @cancel
Escenario: Cancelación de la confirmación de liberación administrativa
  Dado que el supervisor abrió el diálogo de confirmación de liberación directa
  Cuando hace clic en el botón "Cancelar"
  Entonces el diálogo se cierra inmediatamente
  Y la solicitud permanece intacta en estado de quiebre dentro de la bandeja
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Bandeja de Quiebres CAPEX (HU-MAS-037)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037.md) — Grilla principal de identificación de solicitudes en contingencia.
* **Módulo Receptor:** [`Atención Masiva de Órdenes de Compra (HU-MAS-031)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-031/HU-MAS-031.md) — Bandeja destino que recibe la solicitud habilitada para la generación de la OC en SAP.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md).

