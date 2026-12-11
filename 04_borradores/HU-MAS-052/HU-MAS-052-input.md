---
id: "HU-MAS-052"
title: "Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-049"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/delPepBolsa"
target_architecture:
  frontend: "Angular 18+ (Direct Action / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-052`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-BOLSA-PEP`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-052` (✅ Entregado)
* **Título de la Historia:** Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una Bolsa Presupuestal PEP activa en la grilla y ejecutar su baja lógica (Soft Delete) previa confirmación, transitando su estado a INACTIVO / CANCELADO y registrando el usuario cancelador y timestamp sin eliminar físicamente el registro (✅ Entregado)
* **Valor / Beneficio (Para):** Bloquear de forma inmediata la imputación de nuevas cotizaciones y órdenes de compra sobre bolsas agotadas o caducadas, preservando la trazabilidad histórica de obras liquidadas previamente bajo esa estructura PEP (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:bolsa_pep:delete`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** El icono `icnAccionEliminarBolsa` se renderiza exclusivamente en filas con `estado == 1` (ACTIVO) y para usuarios cuyo token contiene el scope `mas_despliegue:presupuesto:bolsa_pep:delete`. Al pulsar el icono, abre el diálogo `mdlConfirmarInactivacionBolsa`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:delete')")`. Ejecuta una actualización lógica `UPDATE bolsa_pep SET estado = 2, fecha_cancela = NOW(), usuario_cancela = :idUsuario WHERE id = :idPepBolsa`. Prohibida la sentencia SQL `DELETE`. Retorna HTTP 403 si el usuario carece del permiso.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando un subproyecto culmina su despliegue o cuando una bolsa PEP de SAP se reasigna a otro territorio, Finanzas debe retirar la disponibilidad de dicha bolsa en HubLean. Para no quebrar la integridad referencial de obras históricas que ya consumieron fondos de ese elemento PEP, se aplica una baja lógica estricta (*Soft Delete*).
* **Paso previo en la operación:** Identificación en la consola de la bolsa PEP activa que se desea deshabilitar (`HU-MAS-049`).
* **Paso posterior en la operación:** La bolsa pasa al estado `INACTIVO / CANCELADO` (`estado = 2`), su badge en la grilla cambia a color gris/rojo y el motor de validación presupuestal (`HU-MAS-010`, `HU-MAS-021`) bloquea cualquier nuevo intento de imputación contra ella.
* **Premisas de Estado:** La bolsa debe encontrarse en estado `ACTIVO` (`estado = 1`).
* 🚫 **Fuera de Alcance:**
  * Eliminación física (*Hard Delete*) de registros en base de datos.
  * Modificación de datos descriptivos de la bolsa (subproyecto, estación o PEP 1).
  * Rollback de órdenes de compra ya emitidas y atendidas en SAP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`lbl`, `btn`, `mdl`, `spn`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `icnAccionEliminarBolsa` | Icono Interactivo en Fila | **Sí** | Abre el diálogo de confirmación de baja lógica. Dispara `onClick`. | Visible solo en filas con estado `ACTIVO` para usuarios con scope delete. | ✅ Entregado |
| `mdlConfirmarInactivacionBolsa` | Diálogo Modal de Confirmación | **Sí** | Despliega la advertencia y confirmación explícita de inactivación. | Modal centrado con backdrop bloqueado. | ✅ Entregado |
| `lblTituloModalInactivacion` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Inactivar Bolsa Presupuestal PEP". | Texto destacado con icono de alerta destructiva. | ✅ Entregado |
| `lblDetalleBolsaInactivar` | Etiqueta Informativa | **Sí** | Informa el código PEP 1, Subproyecto, Estación y Fase de la bolsa. | Texto en solo lectura formateado. | ✅ Entregado |
| `btnConfirmarInactivacionBolsa` | Botón de Acción Principal | **Sí** | Dispara la actualización de baja lógica en el backend. Dispara `onClick`. | Habilitado siempre. Muestra `spnInactivandoBolsa` durante el procesamiento. | ✅ Entregado |
| `btnCancelarInactivacionBolsa` | Botón de Cierre / Descarte | **Sí** | Cancela la acción y cierra el diálogo sin alterar la bolsa. Dispara `onClick`. | Cierra el modal y preserva el estado de la bolsa. | ✅ Entregado |
| `spnInactivandoBolsa` | Indicador de Progreso | **No** | Rueda animada de espera durante la llamada HTTP. | Visible únicamente mientras se procesa la transacción. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica exclusivamente sobre bolsas de capital (**CAPEX**). | Clasificación Presupuestal |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Al confirmarse la inactivación, la bolsa pasa a `estado = 2` (INACTIVO / CANCELADO). Ninguna obra o solicitud futura podrá imputar fondos contra ella. | Bloqueante / Gobernanza Presupuestal |
| `RN-GLO-001` | Auditoría Inmutable (Soft Delete Obligatorio) | Queda terminantemente prohibida la eliminación física de registros (`DELETE`). La baja se efectúa actualizando `estado = 2`, `fecha_cancela = NOW()` y `usuario_cancela = :idUsuarioSession` para garantizar trazabilidad forense perpetua. | Integridad de Datos e Inmutabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y scope `mas_despliegue:presupuesto:bolsa_pep:delete`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-052`  
  *Texto oficial:* `"La bolsa PEP {pep1} para el subproyecto {subproyecto} fue inactivada correctamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PEP-001`: `"Su sesión ha caducado, actualizar la página."`
  * `MSG-MAS-PEP-002`: `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."`
  * `MSG-MAS-ERR-003`: `"No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-052`: `"¿Está seguro de que desea inactivar la bolsa PEP {pep1}? Esta acción impedirá que se imputen nuevas órdenes de compra sobre esta combinatoria."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`icnAccionEliminarBolsa` (Icono Interactivo):**
  * *Función Operativa:* Acceso contextual por fila para gatillar la inactivación de la bolsa.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Condicionado por la directiva estructural `*hasPermission="'mas_despliegue:presupuesto:bolsa_pep:delete'"`. Se oculta automáticamente si `estado == 2`.
  * *Feedback Visual:* Ícono de papelera en color ámbar/rojo con tooltip explicativo.
* **`btnConfirmarInactivacionBolsa` (Botón de Acción):**
  * *Función Operativa:* Envía la petición al backend para ejecutar el Soft Delete de la bolsa.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Ejecuta la actualización atómica en base de datos registrando usuario y fecha actual de cancelación.
  * *Feedback Visual:* Muestra spinner `spnInactivandoBolsa`, cierra el diálogo y notifica mediante toast `MSG-MAS-SUC-052`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal de confirmación sobrio y focalizado (480px).
* **Flujo de Interacción:**
  1. El analista identifica en la grilla principal la bolsa que desea dar de baja y pulsa `icnAccionEliminarBolsa`.
  2. Aparece `mdlConfirmarInactivacionBolsa` detallando el PEP 1, subproyecto, estación y fase afectados.
  3. El usuario pulsa "Confirmar Inactivación".
  4. El backend ejecuta el Soft Delete actualizando `estado = 2` y persistiendo la marca de auditoría.
  5. El modal se cierra, la grilla se actualiza en tiempo real y la fila muestra el badge en gris/rojo con estado `INACTIVO / CANCELADO`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-052 @smoke @happy_path
Escenario: Inactivación lógica exitosa de bolsa PEP activa (Soft Delete)
  Dado que una bolsa PEP con código "P-2026-02-4433" para el subproyecto "FTTH_SUR" y estación "FO" está en estado ACTIVO (estado = 1)
  Y el analista de GETEC con scope "mas_despliegue:presupuesto:bolsa_pep:delete" pulsa el icono de eliminar en dicha fila
  Cuando confirma la acción en el diálogo "mdlConfirmarInactivacionBolsa"
  Entonces el backend actualiza la entidad "bolsa_pep" seteando "estado = 2", fecha de cancelación actual y usuario de sesión
  Y no ejecuta ninguna sentencia de borrado físico DELETE
  Y cierra el diálogo modal mostrando el mensaje de éxito "MSG-MAS-SUC-052"
  Y actualiza el badge de la fila a "INACTIVO / CANCELADO" deshabilitando futuras imputaciones de compra

@HU-MAS-052 @business_rule @downstream_block
Escenario: Bloqueo de imputación presupuestaria downstream sobre bolsa inactivada
  Dado que una bolsa PEP fue inactivada previamente (estado = 2)
  Cuando un usuario operativo intenta generar una cotización u orden de compra para dicho subproyecto y estación
  Entonces el motor de validación presupuestal ("RN-MAS-013") detecta la bolsa inactiva
  Y bloquea la transacción informando la falta de bolsa presupuestal activa

@HU-MAS-052 @alternative @cancel
Escenario: Cancelación de la confirmación de baja lógica
  Dado que el usuario abrió el modal de confirmación de inactivación
  Cuando pulsa el botón "Cancelar"
  Entonces el diálogo se cierra inmediatamente
  Y la bolsa PEP permanece en estado ACTIVO (estado = 1) sin sufrir modificaciones
```
