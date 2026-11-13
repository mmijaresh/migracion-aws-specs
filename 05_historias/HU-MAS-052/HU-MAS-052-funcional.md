# HU-MAS-052 -- Especificación Funcional: Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable

> **Identificador:** `HU-MAS-052-funcional`  
> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Módulo:** Presupuesto - Gestión de Bolsas PEP  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Historia Relacionada:** [`HU-MAS-052.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-052/HU-MAS-052.md)  
> **Estado:** Generado  

---

## 1. Identificación y Control del Documento

| Atributo | Detalle |
|---|---|
| **Código de Requerimiento** | `HU-MAS-052` |
| **Nombre Funcional** | Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable |
| **Sistema / Aplicativo** | Plan Obra 2.1 / HubLean / Más Despliegue |
| **Épica Principal** | `HL-134` (Mantenimiento de Proyectos y Presupuesto) |
| **Prerrequisito Funcional** | `HU-MAS-049` (Consola y Grilla de Bolsas PEP) |
| **Responsable Funcional** | Analista GETEC / Supervisor Financiero CAPEX |
| **Fecha de Especificación** | 2026-11-11 |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Propósito Operativo
Permitir a los analistas de Gestión Técnica (GETEC) y Finanzas dar de baja de forma controlada y segura aquellas **Bolsas Presupuestales PEP** correspondientes a proyectos de inversión de capital (**CAPEX**) que hayan culminado su alcance, vencido su plazo o sido reasignadas, garantizando que no se puedan emitir nuevas órdenes de compra ni cotizaciones contra ellas.

### 2.2 Beneficios de Negocio
1. **Blindaje Presupuestal Inmediato:** Al inactivar una bolsa, el sistema impide en tiempo real que se comprometan fondos adicionales para ese subproyecto y estación técnica.
2. **Preservación Total del Histórico de Inversión (Soft Delete):** La baja es estrictamente lógica; nunca se eliminan registros del sistema, garantizando que las obras ejecutadas, liquidadas o certificadas en meses o años anteriores mantengan intacta su referencia presupuestal para auditorías contables.
3. **Trazabilidad Forense Completa:** Cada inactivación deja constancia obligatoria del usuario que tomó la decisión y el momento exacto en que se produjo la baja.
4. **Prevención de Errores Operativos:** El sistema solicita confirmación explícita mediante un diálogo modal donde se resume la combinatoria de la bolsa antes de procesar el cambio de estado.

---

## 3. Actores, Roles y Permisos en la Interfaz (OAuth2 / ABAC)

| Rol de Usuario | Permisos Funcionales | Nivel de Acceso | Condición de Negocio |
|---|---|---|---|
| **Analista GETEC** | Visualizar el icono de eliminación en filas activas, abrir modal de confirmación, confirmar la baja lógica de la bolsa. | Operativo / Baja Lógica | Requiere pertenecer al segmento Más Despliegue con atribución financiera. |
| **Supervisor Financiero CAPEX** | Inactivar bolsas presupuestales, supervisar estado del catálogo y revisar logs de cancelación. | Aprobador / Supervisor | Autorizado para retirar del servicio bolsas presupuestales del ejercicio en curso. |
| **Gestor Operativo / Compras** | Solo visualización del estado inactivo en la grilla; el icono de eliminación permanece oculto. | Consulta Restringida | No cuenta con permisos para modificar el catálogo presupuestal. |

---

## 4. Diagrama del Flujo de Interacción Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Operador en Consola de Bolsas PEP"]) --> locate_row["🔍 Localizar fila de la bolsa activa en la grilla"]
    locate_row --> check_status{"❓ ¿La bolsa está en estado ACTIVO?"}
    
    check_status -- "No (Ya está Inactiva)" --> hide_action["🔒 Icono de eliminar no visible / Inactivo"]
    hide_action --> end_blocked(["🔴 Fin: Acción no permitida"])
    
    check_status -- "Sí (Activa)" --> click_trash["👆 Clic en Icono de Eliminación (icnAccionEliminarBolsa)"]
    click_trash --> open_confirm["🪟 Desplegar Modal de Confirmación mdlConfirmarInactivacionBolsa"]
    open_confirm --> display_details["📋 Mostrar datos de la bolsa: PEP 1, Subproyecto, Estación, Fase"]
    
    display_details --> user_decision{"❓ ¿Decisión del Usuario en el Modal?"}
    
    user_decision -- "Cancelar o Presionar ESC" --> click_cancel["❌ Clic en btnCancelarInactivacionBolsa"]
    click_cancel --> close_modal_cancel["🔒 Cerrar diálogo modal"]
    close_modal_cancel --> keep_active["🟢 La bolsa permanece en estado ACTIVO sin cambios"]
    keep_active --> end_cancel(["🔴 Fin: Operación Cancelada"])
    
    user_decision -- "Confirmar Inactivación" --> click_confirm["⚠️ Clic en btnConfirmarInactivacionBolsa"]
    click_confirm --> show_spinner["⏳ Desplegar indicador de proceso spnInactivandoBolsa"]
    show_spinner --> backend_exec{"❓ ¿Procesamiento de Baja en el Servidor?"}
    
    backend_exec -- "Error (Bolsa no encontrada o concurrencia)" --> show_error["🚫 Alerta: MSG-MAS-ERR-003 Bolsa no encontrada o ya inactiva"]
    show_error --> close_modal_cancel
    
    backend_exec -- "Éxito" --> apply_soft_delete["⚡ Actualizar estado a INACTIVO / CANCELADO y registrar auditoría"]
    apply_soft_delete --> show_success["✅ Toast Verde MSG-MAS-SUC-052: Bolsa inactivada correctamente"]
    show_success --> close_modal_success["🔒 Cerrar diálogo modal"]
    close_modal_success --> update_grid["🔄 Actualizar badge de la fila a INACTIVO y ocultar icono de acción"]
    update_grid --> end_success(["🔴 Fin: Bolsa Inactivada y Bloqueada Downstream"])
```

---

## 5. Especificación Detallada de Componentes de Interfaz de Usuario (UI)

### 5.1 Icono de Inactivación en Fila (`icnAccionEliminarBolsa`)
* **Ubicación:** Primera columna de la grilla de la consola principal de Bolsas PEP ([`HU-MAS-049`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-049/HU-MAS-049.md)).
* **Representación:** Icono de papelera (`delete` / papelera roja/ámbar).
* **Visibilidad:** Visible únicamente si la fila se encuentra en estado `ACTIVO` y si el usuario autenticado posee el rol y scope de eliminación. En filas con estado `INACTIVO / CANCELADO` el icono no se renderiza.
* **Acción al Clic:** Captura los datos de la fila y levanta el diálogo modal `mdlConfirmarInactivacionBolsa`.

### 5.2 Diálogo Modal de Confirmación (`mdlConfirmarInactivacionBolsa`)
* **Dimensiones:** Diálogo modal compacto y centrado (ancho 480px) con fondo oscuro bloqueante (*static backdrop*).
* **Componentes Internos:**
  1. `lblTituloModalInactivacion`: Encabezado visual en tono de advertencia: *"Inactivar Bolsa Presupuestal PEP"*.
  2. `lblDetalleBolsaInactivar`: Tarjeta informativa de solo lectura que detalla:
     * **Código PEP 1:** Código WBS SAP (ej. `P-2026-02-4433`).
     * **Subproyecto:** Nombre descriptivo del subproyecto (ej. `FTTH_SUR`).
     * **Estación Técnica:** Nombre de la estación zonal (ej. `FO`).
     * **Fase:** Año fiscal asignado (ej. `2026`).
     * **Tipo de Área:** `MAT`, `MO` o `MAT Y MO`.
  3. `lblMensajeAdvertencia`: Texto de alerta explicativo correspondiente a `MSG-MAS-CNF-052`.

### 5.3 Botón de Confirmación (`btnConfirmarInactivacionBolsa`)
* **Etiqueta Visual:** "Confirmar Inactivación".
* **Estilo:** Botón de acción destacada en tono de peligro/advertencia (rojo o ámbar corporativo).
* **Acción al Clic:** Activa el indicador `spnInactivandoBolsa`, deshabilita los controles del diálogo y envía la solicitud de baja lógica al servidor.

### 5.4 Botón de Descarte (`btnCancelarInactivacionBolsa`)
* **Etiqueta Visual:** "Cancelar".
* **Acción al Clic:** Cierra de inmediato el diálogo modal sin enviar ninguna orden de modificación, devolviendo el foco a la grilla principal.

### 5.5 Indicador de Progreso (`spnInactivandoBolsa`)
* **Comportamiento:** Rueda animada de espera superpuesta sobre el botón de confirmación mientras se resuelve la llamada de actualización.

---

## 6. Matriz de Comportamiento Dinámico y Validaciones de Entrada

| Control / Elemento UI | Evento | Validación / Condición | Efecto / Comportamiento en Interfaz |
|---|---|---|---|
| `icnAccionEliminarBolsa` | Clic | Fila en estado `ACTIVO` y usuario con permiso `delete`. | Abre modal `mdlConfirmarInactivacionBolsa` con la información contextual de la fila. |
| `btnCancelarInactivacionBolsa` | Clic o tecla Escape | Ninguna restricción. | Cierra el diálogo modal sin modificar el estado de la bolsa. |
| `btnConfirmarInactivacionBolsa` | Clic | Valida que la bolsa siga activa en el servidor. | Deshabilita botones, muestra spinner y ejecuta la baja lógica. |
| Respuesta de éxito del servidor | Recibida | Código HTTP 200 OK. | Cierra modal, emite notificación toast verde (`MSG-MAS-SUC-052`) y actualiza la fila a estado `INACTIVO`. |
| Respuesta de error (concurrencia) | Recibida | Código HTTP 404 o 409. | Cierra modal, emite alerta flotante roja (`MSG-MAS-ERR-003`) y refresca la grilla. |

---

## 7. Reglas de Negocio Funcionales y Políticas de Operación

* **`RN-MAS-010` (Clasificación Presupuestaria CAPEX):** La baja lógica opera exclusivamente sobre estructuras presupuestales de proyectos de inversión de capital (CAPEX) de Más Despliegue.
* **`RN-MAS-013` (Bloqueo Downstream Inmediato e Irreversible):**
  * Al confirmarse la inactivación, la bolsa transita a estado `INACTIVO / CANCELADO`.
  * Toda bolsa inactiva queda inhabilitada para ser seleccionada en nuevas solicitudes de compra, cotizaciones de contratistas o quiebres presupuestales.
  * Los módulos downstream ([`HU-MAS-010`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md), [`HU-MAS-021`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)) verifican el estado en caliente; si detectan una bolsa inactiva, abortan la imputación.
* **`RN-GLO-001` (Auditoría Inmutable y Soft Delete Obligatorio):**
  * Queda terminantemente prohibido el borrado físico de registros de bolsas PEP.
  * El sistema conserva permanentemente los datos originales de la bolsa y añade:
    1. Nuevo estado: `2` (INACTIVO / CANCELADO).
    2. Fecha y hora exacta de la baja (timestamp del servidor).
    3. Identificador del usuario que autorizó y ejecutó la baja.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La acción exige sesión iniciada válida y la tenencia del permiso específico de baja presupuestal.

---

## 8. Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Literal Oficial | Contexto de Aparición |
|---|:---:|---|---|
| `MSG-MAS-SUC-052` | Éxito | `"La bolsa PEP {pep1} para el subproyecto {subproyecto} fue inactivada correctamente."` | Toast verde tras completar satisfactoriamente la baja lógica en base de datos. |
| `MSG-MAS-CNF-052` | Confirmación | `"¿Está seguro de que desea inactivar la bolsa PEP {pep1}? Esta acción impedirá que se imputen nuevas órdenes de compra sobre esta combinatoria."` | Texto principal dentro del modal de confirmación antes de proceder con la baja. |
| `MSG-MAS-ERR-003` | Error / Bloqueo | `"No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva."` | Notificación roja si la bolsa fue dada de baja por otro usuario simultáneamente. |
| `MSG-MAS-PEP-001` | Error / Sesión | `"Su sesión ha caducado, actualizar la página."` | Redirección o bloqueo si el token de autenticación expiró durante la interacción. |
| `MSG-MAS-PEP-002` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."` | Intento de ejecución por un rol no autorizado. |

---

## 9. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-MAS-052 @funcional @bdd
Característica: Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX

  Criterio 1: Baja lógica exitosa de bolsa PEP activa (Happy Path)
    Dado que el analista financiero localiza en la grilla una bolsa PEP con código "P-2026-02-4433" en estado "ACTIVO"
    Cuando hace clic en el icono de eliminación de dicha fila
    Entonces el sistema despliega el diálogo modal de confirmación "mdlConfirmarInactivacionBolsa"
    Y muestra la advertencia oficial "MSG-MAS-CNF-052" junto con los datos de subproyecto, estación y fase
    Cuando el usuario hace clic en el botón "btnConfirmarInactivacionBolsa"
    Entonces el sistema actualiza el estado de la bolsa a "INACTIVO / CANCELADO"
    Y registra el usuario de sesión y la fecha y hora de la cancelación
    Y cierra el diálogo modal emitiendo el mensaje de éxito "MSG-MAS-SUC-052"
    Y la grilla muestra la bolsa con badge inactivo ocultando el icono de eliminación

  Criterio 2: Bloqueo de imputación downstream sobre bolsa inactivada
    Dado que una bolsa PEP se encuentra en estado "INACTIVO / CANCELADO"
    Cuando un analista operativo intenta emitir una orden de compra o cotización asociada a dicha bolsa
    Entonces el sistema rechaza la operación informando que la bolsa presupuestal no se encuentra disponible

  Criterio 3: Cancelación del diálogo de confirmación
    Dado que el usuario abrió el modal de confirmación de inactivación para una bolsa activa
    Cuando hace clic en el botón "btnCancelarInactivacionBolsa" o presiona la tecla Escape
    Entonces el diálogo se cierra inmediatamente
    Y la bolsa continúa en estado "ACTIVO" sin sufrir ninguna alteración

  Criterio 4: Manejo de colisión concurrente (bolsa ya inactiva)
    Dado que un analista intenta confirmar la baja de una bolsa que fue inactivada instantes antes por otro operador
    Cuando se despacha la solicitud
    Entonces el sistema no altera los datos y emite la alerta "MSG-MAS-ERR-003"
    Y refresca la grilla principal mostrando el estado real inactivo
```

---

## 10. Matriz de Trazabilidad Funcional

| Código de Requerimiento | Componente UI | Regla de Negocio | Mensaje del Sistema | Escenario BDD |
|---|---|---|---|---|
| `HU-MAS-052-REQ-01` | `icnAccionEliminarBolsa` | `RN-GLO-002` | N/A | Criterio 1 (Acceso contextual) |
| `HU-MAS-052-REQ-02` | `mdlConfirmarInactivacionBolsa` | Políticas de Confirmación | `MSG-MAS-CNF-052` | Criterio 1 (Diálogo de advertencia) |
| `HU-MAS-052-REQ-03` | `btnConfirmarInactivacionBolsa` | `RN-GLO-001`, `RN-MAS-010` | `MSG-MAS-SUC-052` | Criterio 1 (Baja lógica y auditoría) |
| `HU-MAS-052-REQ-04` | Consola Principal / Grilla | `RN-MAS-013` | N/A | Criterio 2 (Bloqueo downstream) |
| `HU-MAS-052-REQ-05` | `btnCancelarInactivacionBolsa` | Comportamiento Descarte | N/A | Criterio 3 (Cancelación modal) |
| `HU-MAS-052-REQ-06` | Backend / Concurrencia | Integridad de Estado | `MSG-MAS-ERR-003` | Criterio 4 (Colisión concurrente) |

