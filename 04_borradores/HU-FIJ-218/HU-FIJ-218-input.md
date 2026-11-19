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
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-030"
  - "RN-FIJ-031"
legacy_reference:
  route: "/preAprob"
  permission_db_id: 12
  endpoint: "controllers/cf_liquidacion/C_bandeja_pre_aprob.php::updtTo01"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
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
* **Acción / Necesidad (Quiero):** Hacer clic en el botón circular con check de una orden en la grilla `/preAprob`, visualizar el modal de advertencia ("Esta seguro de actualizar el estado a Preaprobado?"), confirmar la acción presionando "Si, actualizar estado!", ejecutar la transacción atómica en backend que mute el estado de la PO a "PRE-APROBADO", dispare de forma automatizada la reasignación de PEP 2 y Grafo SAP, reserve presupuesto de materiales (`loadPresupuestoMatOnePtr`), registre la auditoría y presente el modal de éxito ("Operacion Exitosa.") con botón "OK", (✅ Entregado)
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
* **Paso posterior en la operación:** La orden transiciona a `Pre-aprobado`, adquiere PEP 2 y Grafo, satisfaciendo la triple condición de visibilidad de la Bandeja de Aprobación CAPEX (`HU-FIJ-211`), quedando lista para asignación de VR (`HU-FIJ-213`, `HU-FIJ-214`).
* **Premisas de Estado:**
  * La orden no debe encontrarse en estado `Pre-aprobado` (`2`) ni `Aprobado` (`3`).
* 🚫 **Fuera de Alcance:** La captura y validación del código VR de 7 dígitos (se ejecuta en `/liqui`) y la descarga del reporte logístico de materiales en Excel.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAccionPreAprobar` | Botón de Fila (Icono Circular con Check) | Sí | Abre modal de confirmación, dispara onClick | Despliega `mdlConfirmacionPreAprob` bloqueando interacción de fondo | ✅ Entregado |
| `mdlConfirmacionPreAprob` | Diálogo Modal Emergente (SweetAlert) | Sí | Modal de advertencia Paso 1 | Ventana modal con fondo atenuado | ✅ Entregado |
| `lblTituloAdvertencia` | Etiqueta / Texto | Sí | Título oficial de advertencia | Texto exacto: `"Esta seguro de actualizar el estado a Preaprobado?"` | ✅ Entregado |
| `lblSubtituloAdvertencia` | Etiqueta / Texto | Sí | Subtítulo oficial | Texto exacto: `"Asegurese de validar la informacion seleccionada!"` | ✅ Entregado |
| `btnCancelarPreAprob` | Botón de Acción Secundario (Blanco) | Sí | Descarta acción, dispara onClick | Cierra modal sin realizar cambios | ✅ Entregado |
| `btnConfirmarPreAprob` | Botón de Acción Primario (Azul Oscuro) | Sí | Confirma pre-aprobación, dispara onClick | Texto: `"Si, actualizar estado!"`, activa `spnPreAprobacion` | ✅ Entregado |
| `spnPreAprobacion` | Spinner de Progreso | No | Overlay de espera durante la transacción | Impide clics repetidos | ✅ Entregado |
| `mdlExitoPreAprob` | Diálogo Modal Emergente | Sí | Modal de confirmación exitosa Paso 2 | Muestra icono de check verde | ✅ Entregado |
| `lblMensajeExito` | Etiqueta / Texto | Sí | Mensaje oficial de éxito | Texto exacto: **`"Operacion Exitosa."`** (`MSG-FIJ-636`) | ✅ Entregado |
| `btnOkExito` | Botón de Acción Primario (Azul) | Sí | Cierra modal y refresca grilla, dispara onClick | Texto: **`"OK"`**, remueve reactivamente la fila en `tblBandejaPreAprob` | ✅ Entregado |
| `tstNotificacionError` | Toast / Notificación Flotante | No | Muestra error transaccional | Despliega `MSG-FIJ-634` ante falla de reasignación de grafo | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | No alteración de claves maestras durante la pre-aprobación. | Integridad |
| `RN-GLO-002` | Segregación SoD | Exclusivo para operadores autorizados de Integratel. | Seguridad |
| `RN-FIJ-005` | Verificación Presupuestal | Reserva e imputación financiera previa al pase a CAPEX. | Financiero |
| `RN-FIJ-023` | Máscara de Vale de Reserva | Prepara la orden para recibir el código de 7 dígitos en fase posterior. | Formato |
| `RN-FIJ-030` | Transición a Estado Preaprobado | Conmuta `planobra_po.estado_po = 2` y dispara recálculo de grafos. | Transición / Lógica |
| `RN-FIJ-031` | Asignación Automática de Presupuesto | Invocación mandatoria de `loadPresupuestoMatOnePtr` para reservar presupuesto. | Financiero / SAP |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Oficial:**  
  * `MSG-FIJ-636`: `"Operacion Exitosa."`
* **Mensaje de Error en Asignación de Grafo:**  
  * `MSG-FIJ-634`: `"Error al asociar Grafo"`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-631`: `"Su sesión ha caducado, actualizar la página"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlConfirmacionPreAprob` (Modal Paso 1 - Advertencia):**
  * *Textos Exactos:* Título `"Esta seguro de actualizar el estado a Preaprobado?"` y subtítulo `"Asegurese de validar la informacion seleccionada!"`.
  * *Botones:* `"Cancel"` (cierra sin alterar) y `"Si, actualizar estado!"` (inicia la mutación).
* **`mdlExitoPreAprob` (Modal Paso 2 - Confirmación de Éxito):**
  * *Icono y Mensaje:* Check verde destacado y texto `"Operacion Exitosa."`.
  * *Botón `"OK"`:* Al presionarse, cierra definitivamente el modal y **remueve reactivamente la fila** de `tblBandejaPreAprob`.
* **Habilitación Downstream en Bandeja CAPEX (`/liqui`):**
  * Al recibir la confirmación de asignación de PEP 2 y Grafo SAP, la orden satisface automáticamente la **Triple Condición Simultánea de Visibilidad** (`po.pep2 IS NOT NULL`, `po.grafo IS NOT NULL`, `estado_po = 'Pre'`), quedando inmediatamente listada en `/liqui` para que el Gestor TDP le asigne el Vale de Reserva de 7 dígitos.

### 6.2 Lógica de Transacción Backend (Genesis / Spring Boot 3)

1. **Mutación de Estado:** `UPDATE planobra_po SET estado_po = 2 WHERE id_ptr = :id_ptr` (para Web Unificada: `UPDATE web_unificada_det SET estado = '01'`).
2. **Reasignación de PEP y Grafo:** Invocación del servicio SAP / motor de grafos para asociar `pep2` y `grafo` a la orden.
3. **Reserva Presupuestal:** Invocación de `loadPresupuestoMatOnePtr` para imputar el gasto de materiales en el balance presupuestal.
4. **Auditoría:** `INSERT INTO log_planobra_po (id_ptr, itemplan, idUsuario, fecha_registro, idEstadoPo, controlador) VALUES (:id_ptr, :itemplan, :user, NOW(), 2, 'BANDEJA PRE APROB')`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-218 @smoke @happy_path
Escenario: Pre-aprobación exitosa de PO, reasignación de PEP 2/Grafo y habilitación downstream
  Dado que el Gestor TDP hace clic en el botón circular con check de la orden "2020-011301193"
  Cuando se despliega el modal de advertencia con título "Esta seguro de actualizar el estado a Preaprobado?"
  Y el gestor presiona el botón "Si, actualizar estado!"
  Entonces el sistema ejecuta la transacción atómica en el backend
  Y actualiza el estado de la PO a "PRE-APROBADO" (estado_po = 2)
  Y reasigna automáticamente el Elemento PEP 2 y el Grafo SAP
  Y ejecuta la reserva presupuestal mediante "loadPresupuestoMatOnePtr"
  Y estampa la bitácora en "log_planobra_po"
  Y despliega la modal con check verde y mensaje "Operacion Exitosa."
  Y al pulsar "OK" se cierra el modal y se remueve la fila de la grilla "/preAprob"
  Y la orden queda automáticamente habilitada en la Bandeja de Aprobación CAPEX ("/liqui").

@HU-FIJ-218 @alternative @cancelacion_modal
Escenario: Cancelación de la pre-aprobación sin mutación de estado
  Dado que el gestor tiene abierto el modal "mdlConfirmacionPreAprob"
  Cuando hace clic en el botón "Cancel" o presiona la tecla ESC
  Entonces el modal se cierra de inmediato
  Y la orden permanece en su estado original sin alteraciones en base de datos.

@HU-FIJ-218 @negative @error_grafo
Escenario: Manejo de falla en la asignación de Grafo SAP
  Dado que ocurre un quiebre de comunicación con el motor de grafos SAP al confirmar la pre-aprobación
  Cuando el backend procesa la solicitud
  Entonces se ejecuta el rollback atómico de la transacción
  Y preserva el estado original de la orden
  Y emite el mensaje de error "MSG-FIJ-634": "Error al asociar Grafo".
```\n