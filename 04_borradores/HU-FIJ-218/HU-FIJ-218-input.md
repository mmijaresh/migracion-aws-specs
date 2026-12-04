---
id: "HU-FIJ-218"
title: "Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-217"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-025"
  - "RN-FIJ-057"
legacy_reference:
  route: "/preAprob"
  permission_db_id: 12
  endpoint: "controllers/cf_liquidacion/C_bandeja_pre_aprob.php::updtTo01"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-218`  
> **Flujo Origen:** `FL-FIJ-RT-PREAPROB`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-218` (✅ Entregado)
* **Título de la Historia:** Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Pre-Aprobación (`/preAprob`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`, `GESTOR DE OBRA`, `CAP`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón circular con check de una orden en la grilla `/preAprob`, visualizar el modal de advertencia ("Esta seguro de actualizar el estado a Preaprobado?"), confirmar la acción presionando "Si, actualizar estado!", ejecutar la transacción atómica en backend que mute el estado de la PO a "PRE-APROBADO", dispare de forma automatizada la reasignación de PEP 2 y Grafo SAP, reserve presupuesto de materiales (`loadPresupuestoMatOnePtr`), registre la auditoría inmutable en el historial de estados de la PO (`ESTADO = PRE-APROBADO`, `FECHA`, `USUARIO`) y presente el modal de éxito ("Operacion Exitosa.") con botón "OK", (✅ Entregado)
* **Valor / Beneficio (Para):** Certificar y dotar a la orden de materiales de la estructura financiera y presupuestal requerida en SAP, garantizando que cumpla de inmediato la triple condición obligatoria de visibilidad para pasar aguas abajo a la Bandeja de Aprobación CAPEX (`/liqui`) donde se le asignará el Vale de Reserva. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 12 (`fija:preaprob:execute`, `fija:grafo:reassign`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
  * `ADMINISTRADOR` (ID: 4)
  * `GESTOR DE OBRA` (ID: 92)
  * `CAP` (ID: 45)
* **Segregación de Funciones (SoD):** Bloqueo total a contratas (`SOD-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:preaprob:execute`, `fija:grafo:reassign`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Despliegue secuencial de modales `mdlConfirmacionPreAprob` y `mdlExitoPreAprob`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PostMapping("/api/v1/fija/gestion-vr/pre-aprobar")` bajo `@Transactional(rollbackFor = Exception.class)` y `@PreAuthorize("hasAuthority('SCOPE_fija:preaprob:execute')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La pre-aprobación es el hito intermedio que recalcula la vinculación entre la orden de trabajo y la estructura de imputación financiera de SAP (Grafo técnico y Elemento PEP de segundo nivel). Sin este paso, las órdenes con rezago presupuestal no podrían ser atendidas en la Bandeja CAPEX.
* **Paso previo en la operación:** El gestor localizó la orden de materiales en la grilla de `HU-FIJ-217`.
* **Paso posterior en la operación:** La orden transiciona a `PRE-APROBADO`, adquiere PEP 2 y Grafo, satisfaciendo la triple condición de visibilidad de la Bandeja de Aprobación CAPEX (`HU-FIJ-211`), quedando lista para asignación de VR (`HU-FIJ-213`, `HU-FIJ-214`).
* **Premisas de Estado:**
  * La orden no debe encontrarse en estado `Pre-aprobado` (`2`), `Aprobado` (`3`), `Liquidado` ni `Cancelado`.
* 🚫 **Fuera de Alcance:** La captura y validación del código VR de 7 dígitos (se ejecuta en `/liqui`), la descarga del reporte logístico de materiales en Excel y la tramitación de órdenes de mano de obra (`MO`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAccionPreAprobar` | Botón de Fila (Icono Circular con Check) | Sí | Abre modal de confirmación, dispara onClick | Despliega `mdlConfirmacionPreAprob` bloqueando interacción de fondo | ✅ Entregado |
| `mdlConfirmacionPreAprob` | Diálogo Modal Emergente (SweetAlert) | Sí | Modal de advertencia Paso 1 | Ventana modal con fondo atenuado e icono naranja de admiración (`!`) | ✅ Entregado |
| `lblTituloAdvertencia` | Etiqueta / Texto | Sí | Título oficial de advertencia | Texto exacto: `"Esta seguro de actualizar el estado a Preaprobado?"` | ✅ Entregado |
| `lblSubtituloAdvertencia` | Etiqueta / Texto | Sí | Subtítulo oficial | Texto exacto: `"Asegurese de validar la informacion seleccionada!"` | ✅ Entregado |
| `btnCancelarPreAprob` | Botón de Acción Secundario (Blanco) | Sí | Descarta acción, dispara onClick | Cierra modal sin realizar cambios en BD | ✅ Entregado |
| `btnConfirmarPreAprob` | Botón de Acción Primario (Azul Oscuro) | Sí | Confirma pre-aprobación, dispara onClick | Texto exacto: `"Si, actualizar estado!"`, activa `spnPreAprobacion` | ✅ Entregado |
| `spnPreAprobacion` | Spinner de Progreso | No | Overlay de espera durante la transacción | Impide clics repetidos mientras procesa backend | ✅ Entregado |
| `mdlExitoPreAprob` | Diálogo Modal Emergente (SweetAlert) | Sí | Modal de confirmación exitosa Paso 2 | Muestra icono de check verde (`✓`) | ✅ Entregado |
| `lblMensajeExito` | Etiqueta / Texto | Sí | Mensaje oficial de éxito | Texto exacto: **`"Operacion Exitosa."`** (`MSG-FIJ-636`) | ✅ Entregado |
| `btnOkExito` | Botón de Acción Primario (Azul) | Sí | Cierra modal y refresca grilla, dispara onClick | Texto exacto: **`"OK"`**, remueve reactivamente la fila en `tblBandejaPreAprob` | ✅ Entregado |
| `tblHistorialEstadoPo` | Grilla / Tabla de Detalle | Sí | Historial de auditoría de estados de la PO | Visualiza el cambio de estado en la consulta de la PO | ✅ Entregado |
| `lblColEstado` | Columna de Tabla / Texto | Sí | Muestra el estado operativo registrado | Valor exacto: **`"PRE-APROBADO"`** | ✅ Entregado |
| `lblColFecha` | Columna de Tabla / Fecha | Sí | Fecha y hora de la mutación | Formato `YYYY-MM-DD HH:mm:ss` (ej. `2026-11-26 16:41:25`) | ✅ Entregado |
| `lblColUsuario` | Columna de Tabla / Texto | Sí | Usuario que ejecutó la acción | Nombre completo o identificador (ej. `"HUBLEAN SOPORTE"`) | ✅ Entregado |
| `tstNotificacionError` | Toast / Notificación Flotante | No | Muestra error transaccional | Despliega `MSG-FIJ-634` ante falla de reasignación de grafo | ✅ Entregado |

---

### 3.1 Evidencias Visuales y Corroboración con Assets

La especificación funcional de los modales y el impacto en auditoría se encuentra 100% respaldada por los activos visuales provistos:

1. **Modal de Validación / Advertencia Paso 1 (`assets/Mensaje de validación.png`):**
   * Diálogo modal SweetAlert con icono central de admiración en círculo naranja (`!`).
   * Título destacado: `"Esta seguro de actualizar el estado a Preaprobado?"`.
   * Subtítulo informativo: `"Asegurese de validar la informacion seleccionada!"`.
   * Botón primario de confirmación: `"Si, actualizar estado!"` (color azul marino `#0b4369`).
   * Botón secundario de cancelación: `"Cancel"` (color blanco con borde gris).
   * Al fondo se aprecia la grilla de `/preAprob` con el botón circular con check en la primera columna interactiva.

2. **Modal de Confirmación de Éxito Paso 2 (`assets/Mensaje de confirmación.png`):**
   * Diálogo modal SweetAlert con icono central de check en círculo verde (`✓`).
   * Texto literal de confirmación: `"Operacion Exitosa."` (finalizado con punto).
   * Botón único de confirmación: `"OK"` (color azul `#3085d6`).
   * Al pulsar `"OK"` se cierra el modal emergente y se remueve de forma reactiva la orden pre-aprobada de la grilla visible.

3. **Historial de Estados y Auditoría de la PO (`assets/Cambio de estado PO.png`):**
   * Tabla de auditoría interna de la orden con 3 columnas operativas:
     * **`ESTADO`**: Muestra formalmente el estado **`"PRE-APROBADO"`** (en mayúsculas con guion).
     * **`FECHA`**: Muestra la marca temporal exacta de ejecución (ej. `2026-11-26 16:41:25` y `2026-10-25 21:58:52`).
     * **`USUARIO`**: Muestra el nombre / identificador del gestor en sesión responsable de la operación (ej. `"HUBLEAN SOPORTE"` y `"CHRISTIAN DEIMIS GUTIERREZ"`).

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | No alteración de claves maestras (`id_ptr`, `itemplan`, códigos SAP) durante la pre-aprobación. | Integridad |
| `RN-GLO-002` | Segregación SoD | Exclusivo para operadores humanos autorizados de Integratel (TDP). Bloqueo perimetral a contratas colaboradoras. | Seguridad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden de trabajo (PO) debe encontrarse en estado susceptible de pre-aprobación y el ItemPlan matriz puede encontrarse en cualquier estado operativo no posterior a "En Obra" (no es obligatorio que esté en "En Aprobación"; al pasar a "Pre-Liquidado" el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes). | Bloqueante Funcional |
| `RN-FIJ-005` | Verificación Presupuestal de Materiales | Reserva e imputación financiera previa al pase a CAPEX mediante `loadPresupuestoMatOnePtr`. | Financiero |
| `RN-FIJ-025` | Auditoría y Trazabilidad Transaccional PO | Inserción inmutable en bitácora (`log_planobra_po`) registrando `id_ptr`, `itemplan`, estado `PRE-APROBADO` (`2`), timestamp y usuario en sesión. | Auditoría / No Repudio |
| `RN-FIJ-057` | Control de Imputación Presupuestal por Elemento PEP y Grafo | Reasignación automática obligatoria de Elemento PEP 2 y Grafo SAP para completar la estructura técnica de la orden. | Integración ERP / SAP |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Oficial:**  
  * `MSG-FIJ-636`: `"Operacion Exitosa."`
* **Mensaje de Error en Asignación de Grafo:**  
  * `MSG-FIJ-634`: `"Error al asociar Grafo"`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-631`: `"Su sesión ha caducado, actualizar la página"`
* **Mensaje de Acceso Denegado (SoD):**  
  * `MSG-FIJ-632`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlConfirmacionPreAprob` (Modal Paso 1 - Advertencia):**
  * *Disparador:* Clic en el botón circular con check (`btnAccionPreAprobar`) de la columna 1 en `tblBandejaPreAprob`.
  * *Textos Exactos (corroborados en `assets/Mensaje de validación.png`):*
    * Título: `"Esta seguro de actualizar el estado a Preaprobado?"`
    * Subtítulo: `"Asegurese de validar la informacion seleccionada!"`
  * *Botones:*
    * `"Cancel"` (blanco con borde gris): Descarta la acción, cierra el modal y no ejecuta ninguna mutación en backend.
    * `"Si, actualizar estado!"` (azul marino `#0b4369`): Inicia la transacción ACID asíncrona hacia el backend activando el indicador de espera.
* **`mdlExitoPreAprob` (Modal Paso 2 - Confirmación de Éxito):**
  * *Disparador:* Respuesta HTTP 200 OK del backend tras mutación y reasignación exitosa.
  * *Textos Exactos (corroborados en `assets/Mensaje de confirmación.png`):*
    * Mensaje: `"Operacion Exitosa."`
    * Botón: `"OK"` (azul `#3085d6`).
  * *Efecto UI:* Al hacer clic en `"OK"`, cierra definitivamente el diálogo emergente y **remueve reactivamente la fila** de `tblBandejaPreAprob` sin requerir recargar la página completa.
* **`tblHistorialEstadoPo` (Historial de Auditoría en Detalle de PO):**
  * *Efecto Visual (corroborado en `assets/Cambio de estado PO.png`):* Al consultar el detalle de la orden de trabajo intervenida, la tabla de estados exhibe una nueva fila con:
    * `ESTADO`: `"PRE-APROBADO"`.
    * `FECHA`: Timestamp exacto del servidor (formato `YYYY-MM-DD HH:mm:ss`).
    * `USUARIO`: Identificador o nombre completo del usuario operador (ej. `"HUBLEAN SOPORTE"`).
* **Habilitación Downstream en Bandeja CAPEX (`/liqui`):**
  * Al completar la pre-aprobación, la PO satisface de forma automática la **Triple Condición Simultánea de Visibilidad**:
    1. `po.pep2 IS NOT NULL`
    2. `po.grafo IS NOT NULL`
    3. `po.estado_po = 'Pre'` (o código `2`)
  * La orden se lista inmediatamente en `/liqui` para que el Gestor TDP le asigne formalmente el Vale de Reserva de 7 dígitos (`HU-FIJ-213`, `HU-FIJ-214`).

### 6.2 Lógica de Transacción Backend (Genesis / Spring Boot 3)

1. **Validación Previa:** Comprueba que la PO pertenezca a red Fija, sea de tipo material (`MAT`), no esté aprobada ni liquidada, y que el token JWT posea el scope `fija:preaprob:execute`.
2. **Mutación de Estado Atómica:** `UPDATE planobra_po SET estado_po = 2 WHERE id_ptr = :id_ptr` (para Web Unificada: `UPDATE web_unificada_det SET estado = '01'`).
3. **Reasignación de PEP y Grafo:** Invocación del servicio SAP / motor de grafos (`getGrafoOnePTR`) para asociar `pep2` y `grafo` a la orden de trabajo.
4. **Reserva Presupuestal:** Invocación de `loadPresupuestoMatOnePtr` para imputar el gasto de materiales en el balance presupuestal.
5. **Auditoría Transaccional:** `INSERT INTO log_planobra_po (id_ptr, itemplan, idUsuario, fecha_registro, idEstadoPo, controlador) VALUES (:id_ptr, :itemplan, :userId, NOW(), 2, 'BANDEJA PRE APROB')`. Esta inserción alimenta la visualización del historial corroborada en `assets/Cambio de estado PO.png`.
6. **Compromiso / Rollback:** En caso de cualquier excepción en SAP o base de datos, se ejecuta rollback total y se devuelve `MSG-FIJ-634` ("Error al asociar Grafo").

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-218 @smoke @happy_path
Escenario: Pre-aprobación exitosa de PO, reasignación de PEP 2/Grafo y habilitación downstream
  Dado que el Gestor TDP localiza la orden de materiales "2020-011301193" en la grilla "/preAprob"
  Cuando hace clic en el botón circular con check de la columna 1
  Entonces se despliega el modal emergente de advertencia "mdlConfirmacionPreAprob" con:
    | Elemento UI | Valor / Texto Visible |
    | Icono | Signo de admiración en círculo naranja |
    | Título | "Esta seguro de actualizar el estado a Preaprobado?" |
    | Subtítulo | "Asegurese de validar la informacion seleccionada!" |
    | Botón Primario | "Si, actualizar estado!" |
    | Botón Secundario | "Cancel" |
  Cuando el gestor presiona el botón "Si, actualizar estado!"
  Entonces el sistema ejecuta la transacción atómica en el backend
  Y actualiza el estado de la PO a "PRE-APROBADO" (estado_po = 2)
  Y reasigna automáticamente el Elemento PEP 2 y el Grafo SAP
  Y ejecuta la reserva presupuestal mediante "loadPresupuestoMatOnePtr"
  Y estampa la bitácora inmutable en "log_planobra_po"
  Y despliega la modal emergente con icono check verde y mensaje exacto "Operacion Exitosa."
  Y al pulsar "OK" se cierra el modal y se remueve la fila de la grilla "/preAprob"
  Y la orden queda automáticamente habilitada en la Bandeja de Aprobación CAPEX ("/liqui").

@HU-FIJ-218 @alternative @cancelacion_modal
Escenario: Cancelación de la pre-aprobación sin mutación de estado
  Dado que el gestor tiene abierto el modal "mdlConfirmacionPreAprob"
  Cuando hace clic en el botón blanco "Cancel" o presiona la tecla ESC
  Entonces el modal se cierra de inmediato
  Y la orden permanece en su estado original sin alteraciones en base de datos ni registros en bitácora.

@HU-FIJ-218 @audit @historial_estados
Escenario: Verificación de auditoría e historial de estados tras pre-aprobación
  Dado que una PO de materiales fue pre-aprobada exitosamente por el usuario "HUBLEAN SOPORTE"
  Cuando el gestor consulta el detalle de la PO en el componente de historial de estados "tblHistorialEstadoPo"
  Entonces se visualiza un nuevo registro en la grilla con:
    | Columna | Valor Mostrado |
    | ESTADO | "PRE-APROBADO" |
    | FECHA | Marca temporal exacta de la transacción (YYYY-MM-DD HH:mm:ss) |
    | USUARIO | "HUBLEAN SOPORTE" |

@HU-FIJ-218 @negative @error_grafo
Escenario: Manejo de falla en la asignación de Grafo SAP
  Dado que ocurre un quiebre de comunicación con el motor de grafos SAP al confirmar la pre-aprobación
  Cuando el backend procesa la solicitud
  Entonces se ejecuta el rollback atómico de la transacción
  Y preserva el estado original de la orden
  Y emite el mensaje de error "MSG-FIJ-634": "Error al asociar Grafo" en notificación flotante.
```
