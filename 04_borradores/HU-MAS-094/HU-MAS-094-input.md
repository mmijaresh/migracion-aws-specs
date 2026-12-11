---
id: "HU-MAS-094"
title: "Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-092"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  endpoint: "/SolicitudOcBolsa/liberarQuiebre"
target_architecture:
  frontend: "Angular 18+ (SweetAlert2 / Material Confirmation Dialog / Reactive Notification Toast)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / @Transactional Service)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-094`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-094` (✅ Entregado)
* **Título de la Historia:** Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Gestor Móvil Telefónica (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ejecutar una acción interactiva de liberación confirmada sobre una solicitud de Orden de Compra Grupal en quiebre, restituyendo atómicamente la solicitud al estado `PENDIENTE` (`estado = 1`), desactivando la condición de quiebre (`flg_quiebre = 0`) en el Itemplan contenedor y registrando la auditoría inmutable de dictamen financiero. (✅ Entregado)
* **Valor / Beneficio (Para):** Reincorporar formalmente la bolsa de compras al circuito regular de atención masiva ante SAP ERP una vez solventado el déficit presupuestario o subsanado el reparo de gestión, desbloqueando la emisión de la OC matriz y el posterior inicio de obras en campo. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` (Permiso Legacy DB ID `453`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`
  * **Claims / Atributos Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`, `custom:can_liberar_quiebre == "true"`.
* **Comportamiento en Frontend (Angular 18+):**
  * El botón de acción `btnLiberarFila` se habilita en cada fila únicamente si el usuario autenticado posee el scope `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`.
  * En caso de carecer del privilegio, el botón se oculta o se renderiza deshabilitado con tooltip indicando: `"No cuenta con privilegios para liberar quiebres de bolsas."`.
* **Comportamiento en Backend (Spring Boot 3):**
  * Endpoint `POST /api/v1/solicitudes-oc-bolsa/quiebres/liberar` protegido con:
    `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre:liberar')")`.
  * Retorno de código HTTP `403 Forbidden` ante solicitudes sin privilegios.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando GETEC regulariza la asignación presupuestaria en SAP ERP (por ejemplo, ampliando el saldo del elemento PEP o habilitando cupo en la línea OPEX), la solicitud retenida en quiebre debe salir de ese estado de excepción y volver al estado operativo regular `PENDIENTE`. Esta microhistoria garantiza que dicha restitución ocurra bajo una transacción atómica irreversible (`ACID`), evitando inconsistencias entre el Itemplan Grupal y la solicitud de compra. (✅ Entregado)
* **Paso previo en la operación:** El analista financiero consultó la Bandeja de Quiebres (`HU-MAS-092`), auditó el detalle y las imputaciones de las obras hijas (`HU-MAS-093`) y verificó que los fondos están garantizados en SAP ERP. (✅ Entregado)
* **Paso posterior en la operación:** La solicitud reaparece como `PENDIENTE` en la Bandeja Regular (`HU-MAS-088`) y en la consola de Atención Masiva de Solicitudes OC Grupal (`HU-MAS-085`), quedando lista para la conciliación y emisión de OC en SAP (`HU-MAS-086`). (✅ Entregado)
* **Premisas de Estado:**
  * La solicitud debe encontrarse en estado de quiebre activo (`flg_quiebre = 1` en `planobra_bolsa`). (✅ Entregado)
  * El estado de la solicitud no debe ser cancelado ni terminado (`MSG-MAS-OCG-009`). (✅ Entregado)
  * Los códigos de solicitud e Itemplan deben existir en el sistema (`MSG-MAS-OCG-005`, `MSG-MAS-OCG-006`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La aprobación o rechazo de solicitudes en circuito regular (gobernado por `HU-MAS-088`).
  * La emisión de la OC ante SAP ERP (gobernada por `HU-MAS-086`).
  * La modificación de los montos o la exclusión de obras hijas de la bolsa.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención canónica de prefijos Java/.NET (`btn`, `dlg`, `lbl`, `txt`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnLiberarFila` | Botón Icono en Fila (`mat-icon-button`) | **Sí** | Inicia el proceso resolutivo de liberación en `(click)`. | Icono `assignment_return` en color verde con tooltip `"Liberar Quiebre de Solicitud"`. | ✅ Entregado |
| `dlgConfirmarLiberacion` | Diálogo Modal de Confirmación (`MatDialog` / SweetAlert2) | **Sí** | Ventana emergente modal de advertencia previa a la ejecución transaccional. | Modal bloqueante (`disableClose: true`) que exige decisión explícita del operador. | ✅ Entregado |
| `lblTituloDialogo` | Etiqueta Título (`h3`) | **Sí** | Encabezado informativo del diálogo de confirmación. | Texto: `"Confirmación de Liberación de Quiebre"`. | ✅ Entregado |
| `lblMensajeConfirmacion` | Etiqueta Informativa (`p`) | **Sí** | Describe el impacto operativo de la liberación de la bolsa. | Texto: `"¿Está seguro de liberar la solicitud grupal [codigo_solicitud] asociada al Itemplan [itemplan_bolsa]? La solicitud volverá a estado PENDIENTE."` | ✅ Entregado |
| `txtComentarioLiberacion` | Área de Texto (`mat-input` / textarea) | No | Permite al analista ingresar una nota opcional de justificación o ID de regularización SAP. | Máximo 250 caracteres, conteo en vivo `lblContadorCaracteres`. | ✅ Entregado |
| `btnAceptarLiberacion` | Botón Primario (`mat-flat-button`) | **Sí** | Dispara la llamada HTTP POST al backend para ejecutar la mutación transaccional en `(click)`. | Estilo verde corporativo. Muestra `spnEjecutandoLiberacion` y se deshabilita tras el primer clic. | ✅ Entregado |
| `btnCancelarLiberacion` | Botón Secundario (`mat-stroked-button`) | **Sí** | Cancela la operación y descarta el diálogo sin persistir cambios en `(click)`. | Cierra el diálogo modal y devuelve el foco interactivo a la fila de origen. | ✅ Entregado |
| `spnEjecutandoLiberacion` | Spinner de Progreso (`mat-progress-spinner`) | No | Indicador visual de espera durante el procesamiento de la transacción. | Se despliega superpuesto bloqueando la interfaz para evitar peticiones concurrentes. | ✅ Entregado |
| `tstNotificacionExito` | Notificación Toast (`MatSnackBar`) | **Sí** | Despliega el mensaje oficial tras la confirmación exitosa de la transacción. | Muestra `MSG-MAS-OCG-012` (`"La solicitud ha sido liberada exitosamente."`) con duración de 4s. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La liberación reincorpora la bolsa preservando íntegramente su configuración contable (PEP 2 en CAPEX, CECO/Cuenta/Línea en OPEX). | Integridad de Configuración |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Al liberar la bolsa, se levanta la retención sobre todas las obras hijas vinculadas, permitiendo su avance posterior coordinado. | Efecto Cascada |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Costo Mínimo | El analista dictamina la liberación bajo la premisa de que los fondos requeridos han sido asegurados financieramente en SAP ERP. | Compromiso Financiero |
| `RN-MAS-024` | Control de Quiebres en Circuitos Masivos de Compra | Al transicionar `flg_quiebre` a `0`, la solicitud queda inmediatamente habilitada para su procesamiento batch en la atención masiva de OC. | Habilitación de Cola |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Trazabilidad Inmutable | Transacción atómica: 1) `planobra_bolsa.flg_quiebre = 0`, 2) `solicitud_oc_bolsa.estado = 1 (PENDIENTE)`, `tipo_movimiento = 5 (LIBERACION_QUIEBRE)`, 3) Inserción en `log_bandeja_quiebres_bolsa` con `flg_accion = 2`. | Transaccional / Auditoría |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT | Privilegios estrictos verificados en backend con scope `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`. | Seguridad / RBAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:**
  * `MSG-MAS-OCG-012`: `"La solicitud ha sido liberada exitosamente."`
* **Mensaje de Confirmación:**
  * `MSG-MAS-OCG-016`: `"¿Está seguro de dictaminar la liberación de la solicitud de bolsa seleccionada?"`
* **Mensajes de Validación y Bloqueo:**
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-003`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."`
  * `MSG-MAS-OCG-005`: `"Solicitud Grupal inválido."`
  * `MSG-MAS-OCG-006`: `"Itemplan Grupal inválido."`
  * `MSG-MAS-OCG-009`: `"Estado de Itemplan Grupal inválido."`
  * `MSG-MAS-OCG-013`: `"Hubo un error al traer la información de la Solicitud Grupal."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`). A continuación se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnLiberarFila` (Botón Disparador en Fila):**
  * *Función Operativa:* Permitir al analista de GETEC seleccionar la bolsa retenida que ya cuenta con presupuesto regularizado y disparar el diálogo de liberación.
  * *Evento / Acción Disparadora:* `(click)` sobre la fila seleccionada.
  * *Feedback Visual:* Despliega tooltip informativo al pasar el cursor; se inhabilita si la fila ya se encuentra en procesamiento.
* **`dlgConfirmarLiberacion` (Diálogo de Confirmación Crítica):**
  * *Función Operativa:* Garantizar que la liberación presupuestal no sea ejecutada por error involuntario o accidental.
  * *Comportamiento:* Modal centrado con fondo gris traslúcido (`backdrop`). Presenta advertencia de impacto y los identificadores exactos de la solicitud e Itemplan a restituir.
* **`btnAceptarLiberacion` (Botón de Confirmación Transaccional):**
  * *Función Operativa:* Enviar la orden de ejecución HTTP al backend con payload `{ codigo_solicitud, itemplan_bolsa, comentario }`.
  * *Evento / Acción Disparadora:* `(click)` del analista en el botón "Aceptar / Liberar".
  * *Comportamiento Reactivo:* Bloquea inmediatamente el modal, oculta el texto y activa `spnEjecutandoLiberacion` para prevenir clics repetidos.
* **`tstNotificacionExito` (Notificación de Confirmación):**
  * *Función Operativa:* Confirmar visualmente al usuario la correcta finalización de la transacción.
  * *Feedback Visual:* Toast verde en la esquina superior derecha indicando `MSG-MAS-OCG-012`, acompañado del desvanecimiento y remoción automática de la fila liberada de la grilla de quiebres.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Integración en la Bandeja de Quiebres mediante diálogo desacoplado `MatDialog` y servicios de notificación `MatSnackBar`.
* **Manejo de Estado Reactivo:** Tras recibir la respuesta HTTP exitosa `{ error: 0, msj: "..." }`, el componente de la bandeja emite una señal que actualiza la lista local de solicitudes, removiendo reactivamente la fila liberada sin necesidad de recargar la página completa (`solicitudes.update(list => list.filter(s => s.codigoSolicitud !== codigoLiberado))`).
* **Flujo de Interacción:** 1) El analista localiza la bolsa regularizada en la grilla; 2) Pulsa el botón "Liberar Solicitud"; 3) Se abre el diálogo modal de confirmación con los datos de la bolsa; 4) El analista revisa los datos e ingresa un comentario opcional; 5) Hace clic en "Confirmar Liberación"; 6) El sistema ejecuta la transacción atómica, muestra notificación de éxito `MSG-MAS-OCG-012`, cierra el diálogo y la solicitud desaparece de la bandeja de quiebres, quedando disponible en la Bandeja Regular.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-094 @smoke @happy_path
Escenario: Liberación transaccional exitosa de solicitud de bolsa en quiebre
  Dado que el Analista de GETEC tiene en pantalla la solicitud en quiebre "SOL-BOLSA-2026-0045" con "flg_quiebre = 1"
  Y cuenta con el scope "mas_despliegue:solicitud_oc_grupal:quiebre:liberar"
  Cuando hace clic en "Liberar Solicitud" ("btnLiberarFila") y confirma en el diálogo interactivo pulsando "Aceptar"
  Entonces el sistema ejecuta la transacción atómica en el backend:
    | Entidad                  | Campo Mutado          | Nuevo Valor                         |
    | planobra_bolsa           | flg_quiebre           | 0                                   |
    | solicitud_oc_bolsa       | estado                | 1 (PENDIENTE)                       |
    | solicitud_oc_bolsa       | tipo_movimiento       | 5 (LIBERACION_QUIEBRE)              |
    | log_bandeja_quiebres_bolsa | flg_accion          | 2 (LIBERADO)                        |
  Y muestra la notificación de éxito oficial "MSG-MAS-OCG-012" ("La solicitud ha sido liberada exitosamente.")
  Y cierra el diálogo de confirmación y retira inmediatamente la fila de la Bandeja de Quiebres

@HU-MAS-094 @negative @validation
Escenario: Rechazo de liberación por estado inválido de Itemplan Grupal
  Dado que la solicitud seleccionada corresponde a un Itemplan Grupal en estado TERMINADO o CANCELADO
  Cuando el usuario intenta procesar la liberación transaccional
  Entonces el sistema rechaza la operación en backend mediante validación de negocio
  Y retorna el mensaje de error catalogado "MSG-MAS-OCG-009" ("Estado de Itemplan Grupal inválido.")
  Y no aplica mutaciones en base de datos preservando la auditoría

@HU-MAS-094 @negative @security
Escenario: Intento de liberación sin privilegios RBAC suficientes
  Dado que un usuario sin el scope "mas_despliegue:solicitud_oc_grupal:quiebre:liberar" intenta ejecutar la liberación
  Cuando envía la petición hacia el endpoint de backend
  Entonces el backend intercepta la invocación y responde con código HTTP 403 Forbidden
  Y el frontend despliega el mensaje "MSG-MAS-OCG-003" impidiendo la transacción

@HU-MAS-094 @alternative @cancel
Escenario: Cancelación de la confirmación de liberación
  Dado que el analista ha abierto el diálogo de confirmación de liberación
  Cuando hace clic en el botón "Cancelar" ("btnCancelarLiberacion") o fuera del modal
  Entonces el sistema descarta el diálogo sin ejecutar llamadas al servidor
  Y mantiene la solicitud intacta en la grilla con "flg_quiebre = 1"
```
