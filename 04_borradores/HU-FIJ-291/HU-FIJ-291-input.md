---
id: "HU-FIJ-291"
title: "Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-290"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-VR-001"
  - "RN-FIJ-VR-002"
  - "RN-FIJ-VR-003"
  - "RN-FIJ-VR-005"
legacy_reference:
  route: "/getBandejaSolicitudVr"
  permission_db_id: 128
  endpoint: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php::openModalAtencion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-291`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-291` (✅ Entregado)
* **Título de la Historia:** Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Solicitud VR (`/getBandejaSolicitudVr`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Rol Exclusivo `despliegue_soporte` (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón superior de la columna ACCIÓN de una solicitud, desplegar el modal interactivo de gestión de materiales con su tabla interna de 10 columnas, activar el despacho a Robot RPA mediante `CHECK RPA` (con marcado automático para `MODIFICAR` y manual para `ADICIONAR`/`DEVOLUCION`), ejecutar el rechazo manual con sustento mandatorio (habilitado para todo gestor) o la validación manual directa mediante la casilla `VALIDAR` (habilitada **exclusivamente** para usuarios con rol `despliegue_soporte`), y actualizar el estado general de la solicitud al completarse el 100% de movimientos dictaminados, (✅ Entregado)
* **Valor / Beneficio (Para):** Despachar ágilmente las modificaciones al robot RPA y asegurar que la aprobación manual de materiales quede estrictamente resguardada bajo los perfiles de soporte técnico senior de despliegue, garantizando control financiero estricto y trazabilidad de rechazos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Segregación Estricta de Funciones en Validación Manual (`RN-FIJ-VR-001`):**
  * **Casilla `VALIDAR`:** Exclusiva para usuarios con el rol `DESPLIEGUE_SOPORTE` (ID: 106) (`fija:vr:manual:validate`). Para cualquier otro gestor autorizado, el control permanece bloqueado y deshabilitado.
  * **Columna `RECHAZAR`:** Habilitada para cualquier gestor autorizado con acceso al módulo (`fija:vr:reject`), requiriendo ingreso de sustento técnico obligatorio.
  * **Casilla `CHECK RPA`:** Habilitada para cualquier gestor autorizado (`fija:vr:rpa:assign`).
* **Contrato de Seguridad OAuth2:**
  * **Scopes:** `fija:vr:rpa:assign`, `fija:vr:manual:validate`, `fija:vr:reject`
  * **Claims Evaluados (ABAC):** `custom:role == "DESPLIEGUE_SOPORTE"` para mutación de validación manual.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PostMapping("/api/v1/fija/gestion-vr/solicitudes/{codigo}/validar-manual")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:manual:validate')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una solicitud de cambio de materiales sobre una PTR con Vale de Reserva puede requerir atención automatizada por RPA en SAP o evaluación manual experta. Para proteger la consistencia técnica de la red fija, solo el equipo de soporte técnico senior puede validar manualmente partidas, mientras que cualquier gestor puede rechazar excesos o activar el despacho robotizado.
* **Paso previo en la operación:** El gestor localizó la solicitud en la grilla principal `/getBandejaSolicitudVr` (`HU-FIJ-290`).
* **Paso posterior en la operación:** Al completarse el 100% de las partidas de la solicitud, el sistema actualiza el estado consolidado a `ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA` (`HU-FIJ-290`), y la orden pasa a la Bandeja de Atención Solicitud VR (`HU-FIJ-215`, `HU-FIJ-216`) para auditoría externa de la contrata.
* **Regla de Cierre Consolidado al 100% (`RN-FIJ-VR-003`):**
  * El estado general permanece en `ATENCIÓN PENDIENTE` mientras exista al menos un ítem sin gestionar.
  * Recién al resolver el 100% de las partidas se actualiza la cabecera.
* 🚫 **Fuera de Alcance:** La actualización manual de `VR ROBOT` (cubierta en `HU-FIJ-292`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlGestionMateriales` | Diálogo Modal Emergente | Sí | Contenedor principal de gestión de partidas | Modal centrado con encabezado `"Itemplan: [CÓDIGO]"` y backdrop | ✅ Entregado |
| `txtBuscarRegistrosModal` | Cuadro de Texto / Input | No | Buscador rápido interno, dispara onInput / debounce 300ms | Filtra en caliente las partidas de la solicitud | ✅ Entregado |
| `cboPaginacionModal` | Selector Desplegable | Sí | Cambia tamaño de página modal, dispara onChange | Opciones: 10, 15 (defecto), Todo | ✅ Entregado |
| `tblDetalleMateriales` | Grilla DataTable Interna | Sí | Despliega partidas a gestionar | Tabla de 10 columnas operativas | ✅ Entregado |
| `chkCheckRpa` | Casilla de Selección (Checkbox) | No | Habilita procesamiento por robot RPA, dispara onChange | **Marcado automático si `MODIFICAR` (`RN-FIJ-VR-002`). Manual si `ADICIONAR`/`DEVOLUCION`** | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Muestra código PTR asociada | Columna 2: Solo lectura | ✅ Entregado |
| `lblCodigo` | Etiqueta / Texto | Sí | Código de solicitud | Columna 3: Solo lectura | ✅ Entregado |
| `lblCodigoMaterial` | Etiqueta / Texto | Sí | Código SAP del material | Columna 4: 7 dígitos SAP | ✅ Entregado |
| `lblMaterial` | Etiqueta / Texto | Sí | Denominación técnica oficial | Columna 5: Solo lectura | ✅ Entregado |
| `lblCantidad` | Etiqueta / Numérico | Sí | Cantidad sujeta a movimiento | Columna 6: Solo lectura | ✅ Entregado |
| `lblTipoSolicitud` | Etiqueta / Texto | Sí | Movimiento de la partida | Columna 7: `ADICIONAR`, `DEVOLUCION` o `MODIFICAR` | ✅ Entregado |
| `lblVr` | Etiqueta / Texto | Sí | Vale de Reserva actual | Columna 8: 7 dígitos numéricos | ✅ Entregado |
| `txtRechazar` | Cuadro de Texto Editable | No | Sustento obligatorio de rechazo, dispara onInput | **Habilitado para todo gestor.** Obligatorio si se desea rechazar el ítem | ✅ Entregado |
| `chkValidar` | Casilla de Selección (Checkbox) | No | Aprobación manual directa, dispara onChange | **Habilitado EXCLUSIVAMENTE para rol `despliegue_soporte` (`RN-FIJ-VR-001`). Bloqueado para otros** | ✅ Entregado |
| `btnAceptarGestion` | Botón de Acción Primario | Sí | Procesa asignación o dictamen, dispara onClick | Abre diálogo de confirmación respectivo | ✅ Entregado |
| `btnCerrarGestion` | Botón de Acción Secundario | Sí | Descarta y cierra modal, dispara onClick | Cierra modal retornando a la grilla principal | ✅ Entregado |
| `mdlConfirmacionAdvertencia` | Diálogo Modal Secundario | Sí | Diálogo de doble advertencia | Presenta advertencia según canal (RPA o Manual) | ✅ Entregado |
| `btnConfirmarOperacion` | Botón de Confirmación | Sí | Confirma y envía a backend, dispara onClick | Dispara transacción y cierra modales | ✅ Entregado |
| `btnCancelarOperacion` | Botón de Cancelación | Sí | Cancela y vuelve a modal de materiales, dispara onClick | Cierra diálogo de advertencia | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Toda asignación RPA, validación o rechazo persiste auditoría inmutable. | Auditoría |
| `RN-GLO-002` | Autenticación y Perfil Activo | Acceso regulado bajo Permiso DB 128. | Seguridad |
| `RN-FIJ-VR-001` | Segregación en Validación Manual | Casilla `VALIDAR` exclusiva para rol `despliegue_soporte`. Rechazo abierto a todo gestor. | SoD / Seguridad |
| `RN-FIJ-VR-002` | Activación Diferenciada de CHECK RPA | `MODIFICAR`: Auto-marcado (`RPA 100%`). `ADICIONAR`/`DEVOLUCION`: Marcado manual requerido. | Lógica Operativa |
| `RN-FIJ-VR-003` | Inmutabilidad de Estado Consolidado | Estado de solicitud permanece `ATENCIÓN PENDIENTE` hasta resolver el 100% de ítems. | Negocio / Estado |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO BE | Notificaciones formales unificadas con traza unívoca. | Calidad UI |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Advertencia:**  
  * `MSG-FIJ-VR-003`: `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se confirma que este material podrá enviar el robot."`
  * `MSG-FIJ-VR-006`: `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Aceptar: ya no podrá modificar"`
* **Mensajes de Validación de Negocio:**  
  * `MSG-FIJ-VR-009`: `"La validación manual de partidas requiere contar con el rol exclusivo de despliegue_soporte."`
  * `MSG-FIJ-VR-010`: `"Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar."`
* **Mensajes de Éxito TO BE:**  
  * `MSG-FIJ-VR-005`: `"Los materiales de la Solicitud [CODIGO_SOLICITUD] han sido asignados exitosamente al Robot RPA."`
  * `MSG-FIJ-VR-008`: `"La atención manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Comportamiento Diferenciado de `chkCheckRpa` (`RN-FIJ-VR-002`):**
  * Al renderizar la tabla interna, el sistema evalúa el `TIPO SOLICITUD`.
  * Si es `MODIFICAR`, inicializa `chkCheckRpa = true` de forma reactiva.
  * Si es `ADICIONAR` o `DEVOLUCION`, inicializa `chkCheckRpa = false`, requiriendo interacción manual del gestor.
* **Segregación Poka-Yoke en `chkValidar` (`RN-FIJ-VR-001`):**
  * El componente evalúa el token JWT del usuario. Si no contiene el claim `custom:role == "DESPLIEGUE_SOPORTE"`, establece `disabled = true` sobre la casilla `chkValidar` y renderiza un icono de candado con tooltip informativo `MSG-FIJ-VR-009`.
* **Validación Mandatoria en `txtRechazar`:**
  * Si el usuario escribe texto en `txtRechazar`, el sistema inhabilita la casilla `chkValidar` de esa fila para evitar estados mutuamente excluyentes. Si presiona guardar con la intención de rechazar pero deja `txtRechazar` vacío, bloquea emitiendo `MSG-FIJ-VR-010`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-291 @rpa @marcado_diferenciado
Escenario: Asignación automática de CHECK RPA en Modificar y manual en Adición/Devolución
  Dado que el gestor abre el modal "mdlGestionMateriales" de una solicitud con partidas mixtas
  Cuando la tabla interna "tblDetalleMateriales" finaliza su carga
  Entonces las partidas con tipo "MODIFICAR" presentan la casilla "chkCheckRpa" marcada automáticamente
  Y las partidas con tipo "ADICIONAR" o "DEVOLUCION" presentan la casilla "chkCheckRpa" desmarcada
  Y cuando el gestor marca manualmente estas últimas y confirma en "mdlConfirmacionAdvertencia"
  Entonces el sistema procesa el envío al robot emitiendo la notificación "MSG-FIJ-VR-005".

@HU-FIJ-291 @sod @validacion_manual_exclusiva
Escenario: Validación manual exclusiva para usuario con rol despliegue_soporte
  Dado que un usuario autenticado con rol "DESPLIEGUE_SOPORTE" abre el modal de gestión
  Cuando visualiza las partidas de materiales
  Entonces constata que la casilla "chkValidar" se encuentra habilitada para su interacción
  Y cuando marca la casilla sobre una partida conforme y confirma la operación
  Entonces el sistema registra la validación manual exitosa bajo la regla "RN-FIJ-VR-001".

@HU-FIJ-291 @negative @bloqueo_validacion_otros_gestores
Escenario: Bloqueo de casilla VALIDAR para gestores sin rol despliegue_soporte
  Dado que un usuario con rol "TERRITORIO_INGENIERIA_GESTOR" abre el modal de gestión
  Cuando examina la columna VALIDAR
  Entonces la casilla "chkValidar" se encuentra deshabilitada con tooltip informativo
  Impidiendo la aprobación manual no autorizada.

@HU-FIJ-291 @rechazo @sustento_obligatorio
Escenario: Rechazo manual de partida exigiendo sustento técnico obligatorio
  Dado que cualquier gestor autorizado desea rechazar una partida no conforme
  Cuando digita el sustento técnico en "txtRechazar" y confirma la operación
  Entonces el sistema registra el rechazo formal de la partida
  Pero si intenta confirmar dejando "txtRechazar" vacío
  Entonces el sistema bloquea el guardado emitiendo la advertencia "MSG-FIJ-VR-010".

@HU-FIJ-291 @consolidacion @regla_100_porciento
Escenario: Actualización de estado consolidado únicamente al completar el 100% de ítems
  Dado que una solicitud cuenta con 3 partidas de materiales y estado "ATENCIÓN PENDIENTE"
  Cuando el operador dictamina únicamente 2 de las 3 partidas
  Entonces la solicitud en la grilla principal se mantiene en "ATENCIÓN PENDIENTE"
  Y recién cuando se dictamina la tercera partida
  Entonces el sistema calcula el consolidado y actualiza la fila a "ATENCIÓN TOTAL", "ATENCIÓN PARCIAL" o "ATENCIÓN RECHAZADA".
```\n