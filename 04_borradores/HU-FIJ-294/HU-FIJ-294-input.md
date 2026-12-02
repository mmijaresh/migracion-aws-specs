---
id: "HU-FIJ-294"
title: "Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-CANCELPO"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-293"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-053"
  - "RN-FIJ-054"
  - "RN-FIJ-055"
  - "RN-FIJ-081"
  - "RN-FIJ-VR-011"
  - "RN-FIJ-VR-013"
  - "RN-FIJ-VR-014"
legacy_reference:
  route: "/cancelPO"
  permission_db_id: 149
  endpoint: "controllers/cf_liquidacion/C_bandeja_cancelacion_po.php::cancelarPo"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-294`  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-294` (✅ Entregado)
* **Título de la Historia:** Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Cancelación PO (`/cancelPO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón de acción interactivo (ícono circular rojo con "X") de una orden pre-cancelada en la grilla, visualizar el diálogo modal de advertencia ("¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."), confirmar la operación pulsando el botón "Aceptar", ejecutar la transacción atómica de baja en base de datos mutando el estado a "CANCELADO", liberando el compromiso presupuestal y reservas, insertando de forma inmutable la traza en la bitácora `LOG PO` del Detalle del ItemPlan y desplegando la notificación oficial TO BE con el código explícito de la PO cancelada, (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir formalmente el ciclo de vida de anulación de materiales sin riesgo de desalineación contable ni fugas presupuestales, garantizando no repudio mediante la identificación del gestor autorizador en el historial del expediente, corrigiendo las deficiencias de codificación y ortografía del sistema legacy y removiendo reactivamente el registro de la grilla de pendientes. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 149 (`fija:po:cancel:approve`):
  * `TERRITORIO_PEX_GESTOR` (ID: 124)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
  * `ADMINISTRADOR` (ID: 4)
* **Segregación de Funciones (SoD):** Bloqueo perimetral a contratas (`SOD-FIJ-001`).
* **Principio de Operación Unidireccional (`RN-FIJ-VR-011`):** La interfaz y el backend solo proveen la función de **aprobación de cancelación**. No existe funcionalidad ni botón de rechazo o reversión a estados previos.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po:cancel:approve`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Despliegue de modal `mdlConfirmacionCancelacion` y feedback mediante notificación Toast TO BE (`tstNotificacionExito`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PostMapping("/api/v1/fija/po/{codigo_po}/aprobar-cancelacion")` con `@Transactional(rollbackFor = Exception.class)` y `@PreAuthorize("hasAuthority('SCOPE_fija:po:cancel:approve')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que el Gestor TDP ha revisado en `HU-FIJ-293` que la justificación técnica de la orden pre-cancelada es procedente, debe autorizar su baja formal. Esta acción requiere consistencia transaccional (ACID) para actualizar la orden, desafectar el presupuesto del proyecto, liberar reservas logísticas y estampar la auditoría en el expediente matriz de la obra (`RN-FIJ-054` / `RN-FIJ-VR-013`).
* **Paso previo en la operación:** El gestor localizó y auditó la orden pre-cancelada en la grilla optimizada de 13 columnas operativas de `HU-FIJ-293`.
* **Paso posterior en la operación:** La orden desaparece de la bandeja `/cancelPO`. El personal técnico y financiero visualiza la orden como "CANCELADO" en el Detalle del ItemPlan con su trazabilidad registrada en `LOG PO`.
* **Premisas de Estado:**
  * La orden debe encontrarse en estado `Pre-cancelado` al momento de confirmar la transacción.
* 🚫 **Fuera de Alcance:** La reactivación o reversión de órdenes canceladas, y la anulación de órdenes de Mano de Obra (`MO`).

### 2.1 Evidencias Visuales y Capturas del Sistema

![Mensaje de Validación](assets/Mensaje de validación.png)

* **Análisis de Evidencia Visual 1 (`Mensaje de validación.png`):**
  * La captura muestra el diálogo modal emergente que se despliega de inmediato al hacer clic en el botón de la columna `ACCIÓN` (ícono circular rojo con "X") sobre la fila de una orden en estado `Pre-cancelado`.
  * **Estructura del Diálogo Modal:**
    * Cabecera roja con título en texto blanco: `"¿Está seguro de realizar esta acción?"` y botón de cierre superior `"x"`.
    * Cuerpo del diálogo con el texto de advertencia: `"Al aceptar, se cancelará el PO."` (en el modelo TO-BE se normaliza gramaticalmente a `"Al aceptar, se cancelará la PO."`).
    * Botones de acción:
      - Botón secundario `"Cerrar"` (`btnCerrarModal`): fondo blanco con borde gris, ubicado a la izquierda. Al pulsarse, aborta la operación y cierra el diálogo sin alterar la orden.
      - Botón primario `"Aceptar"` (`btnAceptarCancelacion`): fondo verde con texto blanco, ubicado a la derecha. Al pulsarse, dispara la petición transaccional hacia el backend.

![Mensaje de Confirmación](assets/Mensaje de confirmación.png)

* **Análisis de Evidencia Visual 2 (`Mensaje de confirmación.png`):**
  * La captura exhibe el diálogo modal de respuesta desplegado por el sistema legacy tras procesar la confirmación con el botón `"Aceptar"`.
  * **Estructura del Diálogo Legacy (AS-IS):**
    * Ícono circular centrado con check verde de verificación.
    * Título: `"Success"`.
    * Mensaje descriptivo: `"Se actualiz&oacute; correctamente!!"`.
    * Control de cierre: Botón azul `"OK"`.
  * **Hallazgos Críticos de Calidad y Estandarización TO-BE (`RN-FIJ-VR-014`):**
    1. **Falta de Trazabilidad:** El mensaje legacy es genérico y no identifica qué PO ni qué ItemPlan fue cancelado, obligando al usuario a memorizar el código de la orden intervenida.
    2. **Defecto de Codificación HTML:** El texto renderiza la entidad `&oacute;` sin decodificar en lugar de la vocal tildada `"ó"`, evidenciando un error de doble escape o falta de parseo en el frontend legacy.
    3. **Puntuación Informal:** El mensaje contiene signos de exclamación dobles informales (`!!`).
    4. **Solución Objetivo (TO-BE):** Se reemplaza este diálogo modal por una notificación Toast o alerta formalizada con el mensaje estandarizado `MSG-FIJ-606`: `"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."`, garantizando redacción impecable y confirmación visual unívoca.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `mdl`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAccionCancelar` | Botón de Fila (Icono Circular Rojo con "X") | Sí | Abre diálogo modal de confirmación, dispara onClick | Columna 1 de la grilla de `HU-FIJ-293`; despliega `mdlConfirmacionCancelacion` bloqueando fondo | ✅ Entregado |
| `mdlConfirmacionCancelacion` | Diálogo Modal Emergente | Sí | Contenedor de advertencia de cancelación | Modal centrado con cabecera roja y backdrop estático (`Mensaje de validación.png`) | ✅ Entregado |
| `lblTituloConfirmacion` | Etiqueta / Texto | Sí | Título de advertencia en cabecera modal | Texto: `"¿Está seguro de realizar esta acción?"` | ✅ Entregado |
| `btnCerrarModalX` | Botón de Acción Superior | No | Cierra diálogo modal, dispara onClick | Ícono `"x"` en la esquina superior derecha de la cabecera roja | ✅ Entregado |
| `lblSubtituloConfirmacion` | Etiqueta / Texto | Sí | Subtítulo explicativo en cuerpo modal | AS-IS: `"Al aceptar, se cancelará el PO."` / TO-BE: `"Al aceptar, se cancelará la PO."` | ✅ Entregado |
| `btnCerrarModal` | Botón de Acción Secundario | Sí | Aborta operación, dispara onClick | Botón blanco `"Cerrar"`; cierra `mdlConfirmacionCancelacion` sin alterar la orden | ✅ Entregado |
| `btnAceptarCancelacion` | Botón de Acción Primario | Sí | Ejecuta transacción atómica, dispara onClick | Botón verde `"Aceptar"`; deshabilita controles, muestra spinner e invoca backend | ✅ Entregado |
| `spnCancelacion` | Spinner de Progreso | No | Indicador de espera durante la mutación | Overlay bloqueante que impide dobles envíos concurrentes | ✅ Entregado |
| `mdlExitoAsIs` | Diálogo Modal Legacy | No | Modal informativo legacy (`Mensaje de confirmación.png`) | Muestra check verde, `"Success"`, `"Se actualiz&oacute; correctamente!!"` y botón `btnOkModal` | ✅ Entregado (AS-IS) |
| `btnOkModal` | Botón de Acción Legacy | No | Cierra modal de éxito legacy, dispara onClick | Botón azul `"OK"` del modal legacy | ✅ Entregado (AS-IS) |
| `tstNotificacionExito` | Toast / Notificación Flotante | Sí | Despliega éxito TO BE con traza unívoca | Muestra `MSG-FIJ-606` con estilo verde durante 4 segundos (`RN-FIJ-VR-014`) | ✅ Entregado (TO-BE) |
| `tstNotificacionError` | Toast / Notificación Flotante | No | Despliega error transaccional | Muestra `MSG-FIJ-607` ante fallo en base de datos con rollback | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Inserción inmutable de auditoría con usuario, fecha y estados. | Auditoría |
| `RN-GLO-002` | Segregación SoD | Exclusivo para gestores autorizados de Integratel (Permiso DB 149). Bloqueo a contratas. | Seguridad |
| `RN-FIJ-001` | Inmutabilidad de Estados Liquidados | Solo aplica sobre órdenes de proyectos en curso; no liquidadas ni certificadas. | Consistencia |
| `RN-FIJ-053` | Justificación Obligatoria | Conserva el motivo y observación registrados al pre-cancelar en el historial. | Consistencia |
| `RN-FIJ-054` | Liberación de Compromiso Financiero | Desvincula `VALOR MAT` del presupuesto del proyecto y libera reservas en sistemas logísticos. | Financiero / Logístico |
| `RN-FIJ-055` | Registro de Trazabilidad y Contexto | Estampa el usuario gestor TDP autorizador en la bitácora histórica `LOG PO`. | No Repudio |
| `RN-FIJ-081` | Encolamiento Exclusivo de PO de Materiales en Pre-cancelado | Aplica exclusivamente sobre órdenes que transicionaron a `Pre-cancelado` desde el Detalle del ItemPlan. | Gobernanza de Flujo |
| `RN-FIJ-VR-011` | Flujo Unidireccional sin Rechazo | Solo admite aprobación de cancelación. No admite rechazo ni reversión en la interfaz. | Lógica Operativa |
| `RN-FIJ-VR-013` | Trazabilidad Atómica en LOG PO | Inserta asiento `CANCELADO` en la sección `LOG PO` del Detalle del ItemPlan. | Auditoría / Historial |
| `RN-FIJ-VR-014` | Estandarización TO BE | Feedback exitoso incorpora explícitamente el código de la PO y del ItemPlan cancelados. | Calidad UI / Redacción |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Advertencia Previo (Modal `mdlConfirmacionCancelacion`):**  
  * `MSG-FIJ-604`: `"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."`
* **Mensaje de Éxito Legacy (AS-IS - Con advertencia de calidad):**  
  * `MSG-FIJ-605`: `"Success / Se actualiz&oacute; correctamente!!"` (Exhibe defecto de codificación HTML y signos informales).
* **Mensaje de Éxito TO BE (Estandarizado y Formal):**  
  * `MSG-FIJ-606`: `"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."`
* **Mensaje de Error Transaccional en Base de Datos:**  
  * `MSG-FIJ-607`: `"Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios."`
* **Mensaje de Concurrencia de Estado:**  
  * `MSG-FIJ-608`: `"La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlConfirmacionCancelacion` (Modal de Advertencia Previa - `Mensaje de validación.png`):**
  * *Estructura:* Modal centrado con cabecera en rojo corporativo, título `lblTituloConfirmacion` (*"¿Está seguro de realizar esta acción?"*), botón superior `btnCerrarModalX` ("x") y cuerpo con subtítulo `lblSubtituloConfirmacion` (*"Al aceptar, se cancelará la PO."*).
  * *Botón `btnCerrarModal` ("Cerrar"):* Botón blanco con borde gris ubicado a la izquierda. Al pulsarse, aborta la operación, cierra la ventana modal y mantiene la orden intacta en la grilla.
  * *Botón `btnAceptarCancelacion` ("Aceptar"):* Botón verde ubicado a la derecha. Al pulsarse, deshabilita ambos botones, activa el indicador `spnCancelacion` y remite la solicitud POST al microservicio.
* **Superación del Modal Legacy y Feedback TO BE (`RN-FIJ-VR-014` - `Mensaje de confirmación.png`):**
  * En el modelo objetivo (TO-BE), se elimina el modal genérico con errores de codificación (`Se actualiz&oacute; correctamente!!`).
  * En su lugar, el sistema despliega la notificación Toast formal `tstNotificacionExito` con `MSG-FIJ-606`: *"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."*.
  * Cierra de manera reactiva el modal de confirmación `mdlConfirmacionCancelacion`.
  * **Remoción Reactiva de Fila:** La fila correspondiente a la PO cancelada se elimina del `DataStore` de la grilla en el cliente (`HU-FIJ-293`) sin necesidad de recargar la página completa.

### 6.2 Lógica de Transacción Backend (Genesis / Spring Boot 3)

1. **Validación Bloqueante de Estado:**
   * Verifica que la PO se encuentre en estado `Pre-cancelado` mediante consulta con bloqueo pesimista: `SELECT estado FROM po WHERE codigo_po = :po FOR UPDATE`.
   * Si la orden ya mutó a otro estado por una operación concurrente, aborta la transacción y emite `MSG-FIJ-608`.
2. **Mutación Atómica de Estado:**
   * Actualiza el registro de la PO: `UPDATE po SET estado = 'CANCELADO', fecha_cancelacion = NOW(), usuario_cancelacion = :gestor_tdp WHERE codigo_po = :po`.
3. **Liberación Presupuestal y Reservas Logísticas (`RN-FIJ-054`):**
   * Desvincula el importe económico acumulado (`VALOR MAT`) de los compromisos del proyecto y libera las reservas asociadas en los almacenes de aprovisionamiento de materiales.
4. **Inserción Inmutable en `LOG PO` del Detalle del ItemPlan (`RN-FIJ-VR-013`):**
   * Registra el hito histórico en la bitácora: `INSERT INTO log_po (codigo_po, itemplan, estado, fecha, usuario, motivo, observacion) VALUES (:po, :itemplan, 'CANCELADO', NOW(), :gestor_tdp, :motivo, :obs)`.
5. **Confirmación Transaccional:**
   * Retorna código HTTP 200 OK con payload DTO de éxito conteniendo `codigo_po` e `itemplan`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-294 @smoke @happy_path
Escenario: Aprobación transaccional exitosa de cancelación de PO con notificación formal TO BE y remoción de fila
  Dado que el Gestor TDP pulsa el botón interactivo "btnAccionCancelar" de la orden "2026-702300061" (ItemPlan "26-9938563197")
  Cuando se despliega el modal de advertencia "mdlConfirmacionCancelacion" con cabecera roja
  Y el gestor hace clic en el botón verde "btnAceptarCancelacion"
  Entonces el backend procesa la baja atómica mutando el estado de la PO a "CANCELADO"
  Y libera el compromiso presupuestal y reservas de materiales
  Y asienta automáticamente el registro inmutable en la bitácora "LOG PO" del ItemPlan con el nombre del Gestor TDP
  Y el frontend cierra el modal de confirmación
  Y presenta la notificación Toast de éxito TO BE "MSG-FIJ-606": "Operación Exitosa: Se aprobó la cancelación de la PO 2026-702300061 (ItemPlan: 26-9938563197) correctamente."
  Y remueve reactivamente la fila aprobada de la grilla sin recargar la página completa.

@HU-FIJ-294 @alternative @cancelacion_dialogo
Escenario: Descarte de la operación desde el modal de advertencia con botón Cerrar o tecla ESC
  Dado que el gestor tiene abierto el modal "mdlConfirmacionCancelacion"
  Cuando hace clic en el botón "btnCerrarModal" con texto "Cerrar", pulsa el botón "btnCerrarModalX" o presiona la tecla ESC
  Entonces el modal se cierra inmediatamente
  Y no se realiza ninguna modificación en la base de datos ni en el estado de la PO
  Y la orden se mantiene visible en la grilla en estado "Pre-cancelado".

@HU-FIJ-294 @ui_quality @correccion_ortografica_feedback
Escenario: Sustitución del modal defectuoso AS-IS por feedback formal TO BE
  Dado que el gestor confirma la cancelación de una orden pre-cancelada
  Cuando el sistema completa la actualización en base de datos
  Entonces el sistema suprime el diálogo modal legacy con errores de codificación ("Se actualiz&oacute; correctamente!!")
  Y despliega la retroalimentación estandarizada TO BE con redacción ortográfica correcta y código explícito de la PO conforme a "RN-FIJ-VR-014".

@HU-FIJ-294 @auditoria @log_po
Escenario: Trazabilidad inmutable en la bitácora LOG PO del Detalle del ItemPlan
  Dado que se aprobó la cancelación definitiva de la PO "2026-702300061"
  Cuando un usuario autorizado consulta la pestaña "LOG PO" en la consola Detalle del ItemPlan de la obra "26-9938563197"
  Entonces constata un nuevo asiento histórico con estado "CANCELADO", fecha y hora exacta del sistema, usuario gestor autorizador y los textos originales de motivo y observación.

@HU-FIJ-294 @negative @concurrencia_estado
Escenario: Bloqueo por concurrencia si la orden cambió de estado
  Dado que otro proceso o administrador alteró el estado de la PO mientras el gestor examinaba la grilla
  Cuando el gestor intenta confirmar la cancelación pulsando "btnAceptarCancelacion"
  Entonces el backend detecta que la orden ya no está en estado "Pre-cancelado"
  Y aborta la transacción retornando el mensaje "MSG-FIJ-608": "La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."
  Y el frontend refresca la grilla para sincronizar los datos reales.
```
