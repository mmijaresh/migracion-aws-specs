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
  - "RN-FIJ-079"
legacy_reference:
  route: "/getBandejaSolicitudVr"
  permission_db_id: 128
  endpoint: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php::openModalAtencion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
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
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Rol Exclusivo `despliegue_soporte` (usuarios autorizados nominalmente en AS-IS: `JROMERO`, `AROMANI`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón superior `btnGestionarMateriales` en la columna ACCIÓN de una solicitud de la bandeja, desplegar el modal interactivo de atención de materiales con encabezado dinámico de obra y su tabla interna de 10 columnas, activar el despacho a Robot RPA mediante el control `CHECK RPA` (habilitado con ícono interactivo para movimientos de `ADICIONAR` y `DEVOLUCION`, y omitido/no aplicable para `MODIFICAR` al operar de forma automática), registrar el rechazo manual motivado en el área de texto `RECHAZAR` (habilitada para todo gestor con acceso a la bandeja), ejecutar la validación manual directa mediante la casilla `VALIDAR` (renderizada y operable **exclusivamente** para usuarios con rol `despliegue_soporte` / usuarios especiales autorizados, permaneciendo la celda completamente vacía para usuarios estándar), confirmar las operaciones en sus diálogos modales de advertencia específicos (con franja roja de advertencia) y visualizar la retroalimentación de éxito correspondiente (diálogos SweetAlert con check verde), persistiendo los cambios y actualizando el estado general de la solicitud una vez dictaminado el 100% de las partidas. (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la segregación estricta de funciones en la aprobación manual de materiales de red fija, resguardando el control financiero y la trazabilidad de rechazos, a la vez que se viabiliza el despacho selectivo de partidas al robot RPA para su procesamiento automatizado en SAP ERP. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Segregación Estricta de Funciones en Validación Manual (`RN-FIJ-VR-001`, `RN-FIJ-079`):**
  * **Casilla `VALIDAR`:** Renderizada y habilitada de forma exclusiva para usuarios autorizados del rol `DESPLIEGUE_SOPORTE` (ID: 106) (`fija:vr:manual:validate`). En el sistema legacy AS-IS, esta autorización se encuentra vinculada nominalmente a usuarios específicos registrados en base de datos (`JROMERO` y `AROMANI`). **Para cualquier usuario estándar con Permiso 128, la celda `VALIDAR` se renderiza completamente vacía (sin casilla de selección)**, impidiendo visual y operativamente la aprobación manual directa.
  * **Columna `RECHAZAR`:** Habilitada para cualquier gestor autorizado con acceso al módulo (`fija:vr:reject`), requiriendo ingreso de sustento técnico obligatorio en el área de texto multilínea (`textarea`).
  * **Columna `CHECK RPA`:** Habilitada con control interactivo para movimientos de tipo `ADICIONAR` y `DEVOLUCION` (`fija:vr:rpa:assign`). Para movimientos de tipo `MODIFICAR`, la celda no renderiza control al encontrarse pre-automatizada al 100% para el bot.
* **Contrato de Seguridad OAuth2:**
  * **Scopes:** `fija:vr:rpa:assign`, `fija:vr:manual:validate`, `fija:vr:reject`
  * **Claims Evaluados (ABAC):** `custom:role == "DESPLIEGUE_SOPORTE"` para mutación de validación manual.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PostMapping("/api/v1/fija/gestion-vr/solicitudes/{codigo}/validar-manual")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:manual:validate')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una solicitud de cambio de materiales sobre una PTR con Vale de Reserva puede requerir atención automatizada por RPA en SAP o evaluación manual experta. Para proteger la consistencia técnica y presupuestal de la red fija, solo el personal técnico de soporte senior puede validar manualmente partidas, mientras que cualquier gestor puede rechazar excesos motivando el sustento o autorizar el despacho robotizado.
* **Paso previo en la operación:** El gestor localizó la solicitud en la grilla principal `/getBandejaSolicitudVr` (`HU-FIJ-290`) y pulsó el botón superior de la columna ACCIÓN (`btnGestionarMateriales`).
* **Paso posterior en la operación:** Al completarse el 100% de las partidas de la solicitud, el sistema actualiza el estado consolidado a `ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA` (`HU-FIJ-290`), y la orden pasa a la Bandeja de Atención Solicitud VR (`HU-FIJ-215`, `HU-FIJ-216`) para auditoría externa de la contrata.
* **Regla de Cierre Consolidado al 100% (`RN-FIJ-VR-003`):**
  * El estado general de la solicitud permanece en `ATENCIÓN PENDIENTE` mientras exista al menos un ítem sin gestionar dentro del modal.
  * Recién al resolver el 100% de las partidas se actualiza la cabecera en la grilla principal.
* 🚫 **Fuera de Alcance:** La actualización manual de `VR ROBOT` (cubierta en `HU-FIJ-292`) y la consulta multicriterio de la bandeja principal (cubierta en `HU-FIJ-290`).

### 2.1 Evidencias Visuales Vinculadas (Catálogo de 10 Assets)

#### A. Evidencias de Interfaz del Modal por Tipo de Solicitud y Perfil
* **`assets/Detalle Adicionar.png`:** Modal para solicitud tipo `ADICIONAR` visto por **usuario estándar** (ícono en `CHECK RPA`, textarea en `RECHAZAR`, columna `VALIDAR` completamente vacía).
* **`assets/Detalle Adicionar - usuario especial.png`:** Modal para `ADICIONAR` visto por **usuario especial autorizado** (`JROMERO` / `AROMANI`), desplegando la casilla interactiva `[ ]` en la columna `VALIDAR`.
* **`assets/Detalle Devolver.png`:** Modal para solicitud con 6 ítems de tipo `DEVOLUCION` visto por **usuario estándar** (ícono en `CHECK RPA`, textareas en `RECHAZAR`, columna `VALIDAR` vacía en todas las filas).
* **`assets/Detalle Devolver - usuario especial.png`:** Modal para `DEVOLUCION` visto por **usuario especial autorizado**, desplegando las casillas interactivas `[ ]` en la columna `VALIDAR` para cada una de las 6 partidas.
* **`assets/Detalle Modificar.png`:** Modal para solicitud tipo `MODIFICAR` visto por **usuario estándar** (columna `CHECK RPA` vacía/sin control interactivo, textarea en `RECHAZAR`, columna `VALIDAR` vacía).
* **`assets/Detalle Modificar - usuario especial.png`:** Modal para `MODIFICAR` visto por **usuario especial autorizado** (columna `CHECK RPA` vacía/sin control interactivo, textarea en `RECHAZAR`, casilla interactiva `[ ]` en `VALIDAR`).

#### B. Evidencias de Mensajería y Confirmación de Operaciones
* **`assets/Mensaje de validación check rpa.png`:** Diálogo modal de advertencia previa al despacho RPA. Presenta cabecera con franja roja `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`, texto `"Al aceptar, se confirmará que este material podrá enviar el robot."` y botones `Cerrar` y `Aceptar`.
* **`assets/Mensaje confirmación check rpa.png`:** Diálogo SweetAlert de éxito tras despacho RPA. Presenta icono verde de check `✓`, título `"se asigno el material: 201935466para el robot"`, texto `"correcto"` y botón `OK`.
* **`assets/Mensaje validación.png`:** Diálogo modal de advertencia previa a la validación manual. Presenta cabecera con franja roja `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`, texto `"Al validar, ya no podrá modificar"` y botones `Cerrar` y `Aceptar`.
* **`assets/Mensaje confirmación.png`:** Diálogo SweetAlert de éxito tras validación manual. Presenta icono verde de check `✓`, título `"ingreso correcto"`, texto `"correcto"` y botón `OK`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`, `mdl`).

### 3.1 Modal Principal de Atención de Materiales (`mdlGestionMateriales`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlGestionMateriales` | Diálogo Modal Emergente | Sí | Contenedor principal de gestión de partidas | Modal centrado con fondo atenuado (backdrop). Encabezado dinámico centrado: `Itemplan: [CÓDIGO_ITEMPLAN]` (ej. `Itemplan: 26-6960383674`) | ✅ Entregado |
| `txtBuscarRegistrosModal` | Cuadro de Texto / Input | No | Buscador dinámico interno, dispara onInput / debounce 300ms | Filtra en caliente sobre las filas de materiales cargadas en el modal | ✅ Entregado |
| `cboPaginacionModal` | Selector Desplegable | Sí | Cambia tamaño de página modal, dispara onChange | Opciones de visualización: 10, 15 (defecto), 25, 50 filas | ✅ Entregado |
| `tblDetalleMateriales` | Grilla DataTable Interna | Sí | Despliega partidas a gestionar | Tabla interactiva de 10 columnas operativas con paginador inferior | ✅ Entregado |
| `btnCheckRpa` | Ícono / Botón Interactivo | No | Habilita procesamiento por robot RPA, dispara onClick | **Comportamiento por Tipo (`RN-FIJ-VR-002`):** En `ADICIONAR` y `DEVOLUCION`, despliega ícono circular de check para activar el envío al bot. En `MODIFICAR`, celda vacía sin control (automatizado al 100% de origen) | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Muestra código de PTR/PO asociada | Columna 2: Código de la orden (ej. `2026-1991300067`). Solo lectura | ✅ Entregado |
| `lblCodigo` | Etiqueta / Texto | Sí | Código correlativo de solicitud | Columna 3: Identificador numérico de solicitud (ej. `201936029`). Solo lectura | ✅ Entregado |
| `lblCodigoMaterial` | Etiqueta / Texto | Sí | Código SAP del material | Columna 4: Código numérico SAP de hasta 11 dígitos (ej. `10402570070`). Solo lectura | ✅ Entregado |
| `lblMaterial` | Etiqueta / Texto | Sí | Denominación técnica oficial del material | Columna 5: Descripción técnica (ej. `troba hfc marca harmonic`). Solo lectura | ✅ Entregado |
| `lblCantidad` | Etiqueta / Numérico | Sí | Cantidad sujeta a movimiento | Columna 6: Valor numérico solicitado (ej. `1`, `32`, `0`). Solo lectura | ✅ Entregado |
| `lblTipoSolicitud` | Etiqueta / Texto | Sí | Movimiento de la partida | Columna 7: `ADICIONAR`, `DEVOLUCION` o `MODIFICAR`. Solo lectura | ✅ Entregado |
| `lblVr` | Etiqueta / Texto | Sí | Vale de Reserva actual | Columna 8: Código numérico de 7 dígitos (ej. `6123443`). Solo lectura | ✅ Entregado |
| `txtRechazar` | Cuadro de Texto Multilínea (`textarea`) | No | Sustento obligatorio de rechazo, dispara onInput | Columna 9: **Habilitado para todo gestor.** Área de texto multilínea para ingresar el motivo mandatorio de no procedencia | ✅ Entregado |
| `chkValidar` | Casilla de Selección (Checkbox) | No | Aprobación manual directa, dispara onChange | Columna 10: **Segregación SoD (`RN-FIJ-VR-001`):** Para usuario con rol `despliegue_soporte` (`JROMERO` / `AROMANI`), se renderiza casilla interactiva `[ ]`. Para usuario estándar, la celda permanece completamente vacía (sin control) | ✅ Entregado |
| `btnAceptarGestion` | Botón de Acción Primario | Sí | Procesa dictamen o asignación, dispara onClick | Botón azul `Aceptar`. Abre diálogo modal de doble advertencia según canal | ✅ Entregado |
| `btnCerrarGestion` | Botón de Acción Secundario | Sí | Descarta y cierra modal, dispara onClick | Botón gris `Cerrar`. Cierra modal retornando a la bandeja principal | ✅ Entregado |

### 3.2 Diálogos Modales de Advertencia y Confirmación (Flujo Secundario)

| Identificador Control | Tipo de Elemento | Disparador Operativo | Contenido Visual y Mensaje Literal AS IS | Opciones y Botones |
|---|---|---|---|---|
| `mdlAdvertenciaCheckRpa` | Diálogo Emergente (Franja Roja) | Clic en `btnAceptarGestion` con `CHECK RPA` activo | Cabecera roja: `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`; Texto: `"Al aceptar, se confirmará que este material podrá enviar el robot."` | Botón blanco `Cerrar` (cancela); Botón azul `Aceptar` (confirma) |
| `mdlExitoCheckRpa` | Diálogo SweetAlert Éxito | Respuesta afirmativa tras `mdlAdvertenciaCheckRpa` | Icono verde de check `✓`; Título: `"se asigno el material: [CODIGO]para el robot"`; Subtítulo: `"correcto"` | Botón azul `OK` |
| `mdlAdvertenciaValidarManual` | Diálogo Emergente (Franja Roja) | Clic en `btnAceptarGestion` con `VALIDAR` activo | Cabecera roja: `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`; Texto: `"Al validar, ya no podrá modificar"` | Botón blanco `Cerrar` (cancela); Botón azul `Aceptar` (confirma) |
| `mdlExitoValidarManual` | Diálogo SweetAlert Éxito | Respuesta afirmativa tras `mdlAdvertenciaValidarManual` | Icono verde de check `✓`; Título: `"ingreso correcto"`; Subtítulo: `"correcto"` | Botón azul `OK` |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Toda operación de asignación RPA, validación manual o rechazo persiste auditoría inmutable (usuario, timestamp, estado anterior y nuevo). | Auditoría / Trazabilidad |
| `RN-GLO-002` | Autenticación y Perfil Activo | Acceso al modal condicionado a sesión activa con Permiso DB 128. | Seguridad |
| `RN-FIJ-VR-001` | Segregación Estricta en Validación Manual | La casilla `VALIDAR` se renderiza y habilita exclusivamente para usuarios con el rol `despliegue_soporte` (usuarios autorizados nominales en AS-IS). Para otros gestores, la celda permanece completamente vacía. El rechazo manual permanece abierto a todo gestor. | Segregación de Funciones (SoD) |
| `RN-FIJ-VR-002` | Activación Diferenciada de CHECK RPA | En `ADICIONAR` y `DEVOLUCION`, se despliega el control interactivo de marcado manual. En `MODIFICAR`, la celda se presenta vacía sin control interactivo al estar automatizada al 100% por diseño del robot. | Lógica Operativa RPA |
| `RN-FIJ-VR-003` | Inmutabilidad de Estado Consolidado | El estado de la solicitud en la grilla principal permanece en `ATENCIÓN PENDIENTE` mientras existan ítems no dictaminados. El estado consolidado se calcula y actualiza únicamente al resolver el 100% de las partidas. | Integridad de Estado |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO BE | Los mensajes del sistema deben ser gramaticalmente correctos, eliminando erratas ortográficas del legacy y asegurando una traza unívoca. | Calidad UI / UX |
| `RN-FIJ-079` | Restricción de Autorización Especial | Restricción de privilegios para capacidades críticas de aprobación, alineando el renderizado de la interfaz con los permisos autorizados. | Seguridad y Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

### 5.1 Tabla Comparativa: Textos Literales AS-IS vs. Estandarización Oficial TO-BE

| Disparador / Evento | Tipo Notificación | Texto Literal AS IS (Evidencias) | Texto Oficial Saneado TO BE | Propósito Funcional |
|---|---|---|---|---|
| Clic en `Aceptar` con `CHECK RPA` activo | Advertencia Franja Roja | Cabecera: `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`; Subtítulo: `"Al aceptar, se confirmará que este material podrá enviar el robot."` | Cabecera: `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`; Subtítulo: `"Al aceptar, se confirmará que este material podrá ser procesado por el robot RPA."` (`MSG-FIJ-VR-003`) | Diálogo previo al despacho de partidas al bot RPA. Botones: `Cerrar` y `Aceptar`. |
| Confirmación exitosa de despacho RPA | SweetAlert Éxito | Título: `"se asigno el material: [CODIGO]para el robot"`; Subtítulo: `"correcto"` | Título: `"Se asignó el material de la solicitud [CODIGO_SOLICITUD] para el robot RPA exitosamente."` (`MSG-FIJ-VR-005`) | Notificación de éxito con check verde tras persistir en cola RPA. |
| Clic en `Aceptar` con `VALIDAR` activo | Advertencia Franja Roja | Cabecera: `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`; Subtítulo: `"Al validar, ya no podrá modificar"` | Cabecera: `¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`; Subtítulo: `"Al validar, ya no podrá modificar la solicitud. ¿Está seguro de continuar?"` (`MSG-FIJ-VR-006`) | Diálogo previo a registrar la aprobación manual definitiva. Botones: `Cerrar` y `Aceptar`. |
| Confirmación exitosa de validación manual | SweetAlert Éxito | Título: `"ingreso correcto"`; Subtítulo: `"correcto"` | Título: `"La atención y validación manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."` (`MSG-FIJ-VR-008`) | Notificación de éxito con check verde tras registrar aprobación manual. |
| Clic en `Aceptar` intentando rechazar con textarea vacío | Validación Negocio | N/A (Bloqueo en cliente) | `"Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar."` (`MSG-FIJ-VR-010`) | Alerta reactiva que bloquea el guardado de rechazos sin justificación. |
| Dictamen del 100% de ítems de la solicitud | Informativo Grilla | N/A (Cálculo consolidado) | `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."` (`MSG-FIJ-VR-015`) | Actualización en caliente del estado general de la fila en la grilla principal. |

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Encabezado del Modal `mdlGestionMateriales`:**
  * Presenta de manera destacada el identificador del proyecto: `Itemplan: [CÓDIGO_ITEMPLAN]`.
* **Comportamiento Diferenciado de la Columna `CHECK RPA` (`RN-FIJ-VR-002`):**
  * Para solicitudes de tipo `ADICIONAR` y `DEVOLUCION`, se renderiza un botón/ícono interactivo circular de check. Permite al gestor activar la delegación al robot RPA.
  * Para solicitudes de tipo `MODIFICAR`, la celda permanece completamente vacía (sin control), dado que estas transacciones viajan automatizadas de origen (`RPA 100%`).
* **Segregación Visual Poka-Yoke de la Columna `VALIDAR` (`RN-FIJ-VR-001`):**
  * Para usuarios generales de Integratel TDP: La columna `VALIDAR` no renderiza ninguna casilla de selección; el espacio permanece totalmente en blanco.
  * Para usuarios autorizados de soporte senior (`despliegue_soporte` / `JROMERO` / `AROMANI`): Se renderiza la casilla interactiva `[ ]`, permitiendo marcar la aprobación de las partidas conformes.
* **Comportamiento del Área de Rechazo `txtRechazar`:**
  * Componente `textarea` presente en todas las filas para cualquier gestor.
  * Si el usuario escribe texto en `txtRechazar`, se inhabilita cualquier intento de validación concurrente sobre la misma fila para evitar estados ambiguos.
  * Si se acciona el botón `btnAceptarGestion` con intención de rechazar pero con el campo vacío, se bloquea la operación emitiendo `MSG-FIJ-VR-010`.

### 6.2 Protocolos Secuenciales de Confirmación y Retroalimentación

1. **Protocolo A (Despacho RPA):**
   * El gestor hace clic en el ícono de `CHECK RPA` y pulsa `Aceptar`.
   * El sistema despliega el diálogo con franja roja `mdlAdvertenciaCheckRpa` (`¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?`).
   * Al pulsar `Aceptar`, se persiste la asignación y se abre el SweetAlert de éxito `mdlExitoCheckRpa` (`se asigno el material: [CODIGO]para el robot`).
   * Al pulsar `OK`, se cierra el diálogo.
2. **Protocolo B (Validación Manual):**
   * El usuario autorizado de soporte marca la casilla `VALIDAR` y pulsa `Aceptar`.
   * El sistema despliega el diálogo con franja roja `mdlAdvertenciaValidarManual` (`Al validar, ya no podrá modificar`).
   * Al pulsar `Aceptar`, se persiste la validación y se abre el SweetAlert de éxito `mdlExitoValidarManual` (`ingreso correcto`).
   * Al pulsar `OK`, se cierra el diálogo y se actualiza el estado general si alcanzó el 100%.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-291 @ui @carga_modal
Escenario: Apertura exitosa de modal de atención con encabezado dinámico de Itemplan
  Dado que un Gestor TDP pulsa el botón "btnGestionarMateriales" en una fila de la bandeja
  Cuando se despliega el modal "mdlGestionMateriales"
  Entonces muestra centrado el texto "Itemplan: [CÓDIGO_ITEMPLAN]"
  Y renderiza la tabla "tblDetalleMateriales" con 10 columnas operativas
  Y presenta los botones inferiores "Aceptar" y "Cerrar".

@HU-FIJ-291 @rpa @check_rpa_adicionar_devolver
Escenario: Control CHECK RPA presente en solicitudes de Adición y Devolución con confirmación SweetAlert
  Dado que el gestor abre el modal de una solicitud con tipo "ADICIONAR" o "DEVOLUCION"
  Cuando examina la columna "CHECK RPA" de las partidas
  Entonces constata la presencia del control interactivo de check en círculo
  Y cuando lo activa y pulsa "btnAceptarGestion"
  Entonces el sistema despliega el diálogo con franja roja "mdlAdvertenciaCheckRpa" con el texto "¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se confirmará que este material podrá enviar el robot."
  Cuando el gestor hace clic en "Aceptar"
  Entonces el sistema procesa el envío al robot y despliega el diálogo SweetAlert "mdlExitoCheckRpa" con check verde: "se asigno el material: [CODIGO]para el robot"
  Y al pulsar "OK" se confirma la operación.

@HU-FIJ-291 @rpa @check_rpa_modificar
Escenario: Celda CHECK RPA vacía en solicitudes de tipo Modificación
  Dado que el gestor abre el modal de una solicitud con tipo "MODIFICAR"
  Cuando examina la columna "CHECK RPA" de la partida
  Entonces constata que la celda se presenta vacía y sin control interactivo
  Al encontrarse previamente automatizada al 100% para el robot RPA.

@HU-FIJ-291 @sod @usuario_estandar_sin_validar
Escenario: Columna VALIDAR vacía para gestores estándar sin rol despliegue_soporte
  Dado que un gestor estándar con Permiso DB 128 accede al modal de atención
  Cuando visualiza las partidas en "tblDetalleMateriales"
  Entonces la columna "VALIDAR" se presenta completamente vacía en todas las filas
  Sin renderizar ninguna casilla de selección, impidiendo la aprobación manual directa.

@HU-FIJ-291 @sod @usuario_especial_con_validar
Escenario: Casilla VALIDAR visible y operable para usuario autorizado despliegue_soporte con confirmación SweetAlert
  Dado que un usuario autorizado ("JROMERO", "AROMANI" en AS-IS o rol "DESPLIEGUE_SOPORTE" en TO-BE) abre el modal
  Cuando examina la columna "VALIDAR" de las partidas
  Entonces constata la presencia de la casilla de selección interactiva "[ ]" en cada fila
  Y cuando la marca sobre una partida conforme y pulsa "btnAceptarGestion"
  Entonces el sistema despliega el diálogo con franja roja "mdlAdvertenciaValidarManual": "¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al validar, ya no podrá modificar"
  Cuando el gestor hace clic en "Aceptar"
  Entonces el sistema registra la validación manual y despliega el SweetAlert "mdlExitoValidarManual" con check verde: "ingreso correcto"
  Y al pulsar "OK" se cierra el diálogo.

@HU-FIJ-291 @rechazo @sustento_obligatorio
Escenario: Rechazo manual de partida exigiendo sustento técnico obligatorio en textarea
  Dado que cualquier gestor autorizado desea rechazar una partida
  Cuando digita el sustento técnico en "txtRechazar" y confirma la operación
  Entonces el sistema registra el rechazo formal de la partida
  Pero si intenta confirmar dejando "txtRechazar" vacío
  Entonces el sistema bloquea el guardado emitiendo la advertencia "MSG-FIJ-VR-010".

@HU-FIJ-291 @consolidacion @regla_100_porciento
Escenario: Actualización de estado consolidado únicamente al completar el 100% de ítems
  Dado que una solicitud cuenta con 6 partidas de materiales y estado "ATENCIÓN PENDIENTE"
  Cuando el operador dictamina únicamente 5 de las 6 partidas
  Entonces la solicitud en la grilla principal se mantiene invariablemente en "ATENCIÓN PENDIENTE"
  Y recién al dictaminar la sexta partida
  Entonces el sistema calcula el resultado consolidado y actualiza la cabecera a "ATENCIÓN TOTAL", "ATENCIÓN PARCIAL" o "ATENCIÓN RECHAZADA".
```
