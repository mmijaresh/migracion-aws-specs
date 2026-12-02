---
id: "HU-FIJ-292"
title: "Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT"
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
  - "RN-FIJ-023"
  - "RN-FIJ-VR-004"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
legacy_reference:
  route: "/getBandejaSolicitudVr"
  permission_db_id: 128
  endpoint: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php::updateVrRobot"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-292`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-292` (✅ Entregado)
* **Título de la Historia:** Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Solicitud VR (`/getBandejaSolicitudVr`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Especializado de Integratel (TDP) con Atribución de VR Robot (Usuarios nominales en AS-IS: `JROMERO`, `AROMANI`; o rol con scope `fija:vr:robot:update` en TO-BE) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón inferior `btnEditarVrRobot` (ícono de herramienta) en la columna ACCIÓN de una fila de la bandeja, desplegar la ventana modal emergente con encabezado contextual tricompuesto (`Itemplan, PTR, CODIGO`), capturar el nuevo código de Vale de Reserva para el robot bajo validación reactiva de exactamente 7 dígitos numéricos, confirmar la advertencia mediante el diálogo emergente con botones "SI" y "NO", y persistir el nuevo valor cerrando los modales, desplegando el diálogo de confirmación de éxito y actualizando la columna `VR ROBOT` en caliente en la grilla principal sin recargar la página. (✅ Entregado)
* **Valor / Beneficio (Para):** Rectificar o alinear oportunamente el Vale de Reserva que el robot RPA (`RPASAPUSER`) utilizará para ejecutar las transacciones en SAP, corrigiendo quiebres de sincronización automatizada y garantizando la consistencia del código bajo control estricto de seguridad. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Restricción Especial de Acceso (`RN-FIJ-079`):**
  * **Comportamiento AS-IS (Línea Base Legacy):** El botón disparador `btnEditarVrRobot` y este modal están restringidos en base de datos nominalmente a dos (2) usuarios autorizados específicos: **`JROMERO`** y **`AROMANI`**. Ningún otro usuario con Permiso 128 tiene visibilidad ni acceso a esta funcionalidad.
  * **Evolución Arquitectural TO-BE:** En la arquitectura destino Cloud, esta capacidad se gobierna bajo el scope OAuth2 granular `fija:vr:robot:update`.
  * ⚠️ **Definición de Negocio Pendiente (Integratel / TDP):** Negocio debe confirmar si en TO-BE se mantendrá la lista blanca nominal de usuarios o si se gestionará formalmente como un rol RBAC asignable a los miembros del perfil `despliegue_soporte` o soporte técnico.
* **Segregación de Funciones (SoD):** Bloqueo perimetral a contratas colaboradoras (`SOD-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:robot:update`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PutMapping("/api/v1/fija/gestion-vr/solicitudes/{codigo}/vr-robot")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:robot:update')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En ocasiones operativas, el Vale de Reserva asignado al robot RPA difiere de la reserva original o requiere actualización técnica tras una regularización o quiebre en SAP ERP. Esta acción permite al gestor autorizado sobreescribir el `VR ROBOT` para viabilizar el procesamiento del bot.
* **Paso previo en la operación:** El gestor autorizado localizó la solicitud con requerimiento de ajuste en `/getBandejaSolicitudVr` (`HU-FIJ-290`) y pulsó el botón táctico inferior de la columna ACCIÓN (`btnEditarVrRobot`).
* **Paso posterior en la operación:** El robot RPA procesa la solicitud encolada consumiendo el nuevo valor de `VR ROBOT` persistido en base de datos.
* **Premisas de Estado:**
  * La solicitud debe existir y contar con código correlativo único válido.
  * El nuevo valor digitado debe cumplir estrictamente con el formato de 7 dígitos numéricos (`RN-FIJ-023`, `RN-FIJ-VR-004`).
* 🚫 **Fuera de Alcance:** La modificación de partidas de materiales o validación manual (cubierta en `HU-FIJ-291`).

### 2.1 Evidencias Visuales Vinculadas

* **`assets/Edit VR Robot.png`:** Ventana modal de captura con encabezado contextual tricompuesto en texto rojo (`Itemplan: 23-4311811784, PTR: 2023-031300728, CODIGO: 201935466`), campo de entrada con etiqueta `VR ROBOT` y botones inferiores `Aceptar` y `Cerrar`.
* **`assets/Mensaje de validación.png`:** Diálogo emergente de advertencia y confirmación previa (SweetAlert warning con icono naranja `!`, pregunta `"Esta seguro de actualizar el vr de robot??"`, texto `"Asegurese de validar la informacion."` y botones de acción `SI` y `NO`).
* **`assets/Mensaje de confirmación.png`:** Diálogo emergente de éxito tras confirmar (SweetAlert success con icono verde de check `✓`, título `"Se actualizo codigo de robot correctamente"`, texto `"correcto"` y botón `OK`). En el fondo se aprecia el modal de edición cerrado y la grilla principal actualizada.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`, `mdl`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnEditarVrRobot` | Botón de Fila (Icono Herramienta Inferior) | Sí | Abre modal de edición de VR ROBOT, dispara onClick | Disparador en columna 1 de la grilla. Exclusivo para usuarios autorizados (`RN-FIJ-079`) | ✅ Entregado |
| `mdlEditarVrRobot` | Diálogo Modal Emergente | Sí | Contenedor principal de formulario de VR ROBOT | Modal centrado con fondo atenuado (backdrop). Cierre controlado | ✅ Entregado |
| `lblEncabezadoVrRobot` | Etiqueta / Texto | Sí | Muestra contexto de obra y solicitud | Texto destacado: `Itemplan: [ITEMPLAN], PTR: [PTR], CODIGO: [CODIGO]` (ej. `Itemplan: 23-4311811784, PTR: 2023-031300728, CODIGO: 201935466`) | ✅ Entregado |
| `lblTituloVrRobot` | Etiqueta / Texto | Sí | Etiqueta del campo de entrada | Texto: `VR ROBOT` | ✅ Entregado |
| `txtVrRobot` | Cuadro de Texto / Input Numérico | Sí | Captura código VR de 7 dígitos, dispara onInput | **Validación Reactiva (`RN-FIJ-VR-004`):** Máscara numérica de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). Bloquea letras y caracteres especiales | ✅ Entregado |
| `btnAceptarVrRobot` | Botón de Acción Primario | Sí | Procesa validación y abre confirmación, dispara onClick | Botón azul `Aceptar`. Si el valor es conforme, abre `mdlConfirmacionVrRobot`. Si es inválido, emite `MSG-FIJ-VR-011` | ✅ Entregado |
| `btnCerrarVrRobot` | Botón de Acción Secundario | Sí | Descarta y cierra modal, dispara onClick | Botón gris `Cerrar`. Cierra `mdlEditarVrRobot` sin alterar datos | ✅ Entregado |
| `mdlConfirmacionVrRobot` | Diálogo Modal Secundario (SweetAlert) | Sí | Diálogo de advertencia confirmatoria previa | Icono naranja de advertencia `!`. Título: `"Esta seguro de actualizar el vr de robot??"`. Subtítulo: `"Asegurese de validar la informacion."` | ✅ Entregado |
| `btnSiActualizarVrRobot` | Botón de Confirmación (Azul) | Sí | Confirma persistencia en backend, dispara onClick | Etiqueta: `SI`. Envía petición PUT al microservicio | ✅ Entregado |
| `btnNoActualizarVrRobot` | Botón de Cancelación (Gris) | Sí | Descarta confirmación y retorna al modal, dispara onClick | Etiqueta: `NO`. Cierra el diálogo de advertencia manteniendo abierto `mdlEditarVrRobot` | ✅ Entregado |
| `mdlExitoVrRobot` | Diálogo Modal de Éxito (SweetAlert) | Sí | Notificación de confirmación exitosa | Icono verde de check `✓`. Título: `"Se actualizo codigo de robot correctamente"`. Subtítulo: `"correcto"` | ✅ Entregado |
| `btnOkExitoVrRobot` | Botón de Cierre de Notificación (Azul) | Sí | Cierra diálogo de éxito, dispara onClick | Etiqueta: `OK`. Cierra el diálogo y finaliza el flujo | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Todo cambio sobre el campo `VR ROBOT` debe asentar un registro inmutable en la bitácora con identificador de usuario, marca temporal y valores previo y nuevo. | Auditoría / Integridad |
| `RN-GLO-002` | Segregación SoD | Acceso estrictamente reservado a gestores autorizados de Integratel (TDP). Bloqueo total a contratas colaboradoras. | Seguridad |
| `RN-FIJ-023` | Formato de Vale de Reserva | Todo código de Vale de Reserva debe cumplir con una estructura estrictamente numérica de exactamente 7 dígitos (`^[0-9]{7}$`). | Formato / Integridad |
| `RN-FIJ-VR-004` | Validación Estricta de VR ROBOT | El campo `VR ROBOT` no admite valores nulos, vacíos, alfanuméricos ni longitudes distintas a 7 dígitos numéricos. | Bloqueante / Validación |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO BE | Los mensajes del sistema deben ser gramaticalmente correctos, eliminando erratas ortográficas del legacy y asegurando una traza unívoca. | Calidad UI / UX |
| `RN-FIJ-079` | Restricción Exclusiva de Visibilidad y Ejecución | La visibilidad de `btnEditarVrRobot` y la ejecución de este modal están restringidas en el legacy AS-IS a los usuarios autorizados en base de datos (`JROMERO`, `AROMANI`), recomendándose en TO-BE el gobierno por scope `fija:vr:robot:update`. | Seguridad y Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

### 5.1 Mensajería Literal AS-IS vs. Estandarización Oficial TO-BE

| Disparador / Evento | Tipo Mensaje | Texto Literal AS IS (Evidencias) | Texto Oficial Saneado TO BE | Propósito Funcional |
|---|---|---|---|---|
| Clic en `btnAceptarVrRobot` con formato válido | Diálogo Confirmación | Título: `"Esta seguro de actualizar el vr de robot??"`; Subtítulo: `"Asegurese de validar la informacion."` | `"¿Está seguro de actualizar el VR de robot? Asegúrese de validar la información."` | Diálogo SweetAlert de advertencia previa con botones SI y NO. |
| Persistencia exitosa en backend tras pulsar `SI` | Diálogo Éxito | Título: `"Se actualizo codigo de robot correctamente"`; Subtítulo: `"correcto"` | Título: `"Se actualizó el código de robot correctamente."`; Subtítulo: `"El Vale de Reserva del Robot para la Solicitud [CODIGO_SOLICITUD] ha sido actualizado a [VR_ROBOT]."` | Diálogo SweetAlert de confirmación exitosa con botón OK. |
| Longitud distinta de 7 dígitos o caracteres inválidos | Error de Validación | N/A (Bloqueo / Validación en cliente) | `"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."` (`MSG-FIJ-VR-011`) | Alerta reactiva que bloquea el despliegue del modal de confirmación. |

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Secuencial de Interacción UI

1. **Apertura del Modal (`mdlEditarVrRobot`):**
   * El gestor autorizado hace clic en el botón inferior de la columna ACCIÓN (`btnEditarVrRobot`).
   * Se despliega el modal centrado con el encabezado dinámico: `Itemplan: [ITEMPLAN], PTR: [PTR], CODIGO: [CODIGO]`.
   * El cursor se ubica automáticamente en el campo de entrada `txtVrRobot`.
2. **Captura y Validación en Caliente (`txtVrRobot`):**
   * El campo admite únicamente dígitos numéricos (`0-9`) hasta un máximo de 7 caracteres.
   * Si el usuario intenta accionar `btnAceptarVrRobot` con un campo vacío o longitud inferior a 7 dígitos, el sistema bloquea el avance y emite `MSG-FIJ-VR-011`.
3. **Confirmación de Advertencia (`mdlConfirmacionVrRobot`):**
   * Al pulsar `btnAceptarVrRobot` con un código válido de 7 dígitos, se abre la ventana emergente SweetAlert con el icono de advertencia naranja `!`.
   * Si el gestor pulsa `btnNoActualizarVrRobot` (`NO`), se cierra el popup de advertencia y se conserva el modal `mdlEditarVrRobot` abierto con el dato digitado.
4. **Persistencia y Confirmación de Éxito (`mdlExitoVrRobot`):**
   * Si el gestor pulsa `btnSiActualizarVrRobot` (`SI`), el frontend despacha la petición `PUT /api/v1/fija/gestion-vr/solicitudes/{codigo}/vr-robot`.
   * Tras la respuesta `200 OK`, se cierra automáticamente `mdlEditarVrRobot`.
   * Se despliega el diálogo SweetAlert con check verde `✓` indicando `"Se actualizó el código de robot correctamente."`.
   * En paralelo, el componente actualiza en caliente la columna `VR ROBOT` en la fila de la grilla principal sin requerir refresco ni recarga de página.
   * Al pulsar `btnOkExitoVrRobot` (`OK`), se cierra el diálogo finalizando la operación.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-292 @smoke @happy_path
Escenario: Actualización exitosa de VR ROBOT con confirmación y diálogo de éxito
  Dado que un usuario autorizado ("JROMERO", "AROMANI" o con scope "fija:vr:robot:update") hace clic en "btnEditarVrRobot" de la solicitud "201935466"
  Cuando se despliega el modal "mdlEditarVrRobot"
  Entonces muestra el encabezado "Itemplan: 23-4311811784, PTR: 2023-031300728, CODIGO: 201935466"
  Y cuando el gestor digita el código de 7 dígitos "6124350" en "txtVrRobot" y pulsa "btnAceptarVrRobot"
  Entonces el sistema despliega el diálogo confirmatorio con icono de advertencia naranja "!"
  Y presenta la pregunta "¿Está seguro de actualizar el VR de robot? Asegúrese de validar la información." con botones "SI" y "NO"
  Cuando el gestor hace clic en el botón "SI"
  Entonces el microservicio persiste el nuevo valor en la base de datos
  Y cierra el modal de edición "mdlEditarVrRobot"
  Y despliega el diálogo de éxito con icono verde de check "✓": "Se actualizó el código de robot correctamente." con botón "OK"
  Y actualiza en caliente el valor "6124350" en la columna "VR ROBOT" de la grilla principal sin recargar la página.

@HU-FIJ-292 @negative @formato_invalido
Escenario: Bloqueo de actualización por longitud inválida o caracteres no numéricos
  Dado que el gestor se encuentra en el modal "mdlEditarVrRobot"
  Cuando ingresa un valor con longitud distinta a 7 dígitos numéricos (ej. "12345") o con caracteres alfabéticos
  Y hace clic en el botón "btnAceptarVrRobot"
  Entonces el sistema bloquea el guardado
  Y no despliega el diálogo de confirmación
  Y emite la validación oficial "MSG-FIJ-VR-011": "El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."

@HU-FIJ-292 @alternative @cancelacion_confirmacion
Escenario: Cancelación de la confirmación mediante botón NO
  Dado que el gestor se encuentra en el diálogo de advertencia "¿Está seguro de actualizar el VR de robot?"
  Cuando pulsa el botón "NO"
  Entonces el sistema cierra el diálogo de advertencia
  Y mantiene abierto el modal "mdlEditarVrRobot" conservando el valor digitado para su corrección.

@HU-FIJ-292 @security @bloqueo_no_autorizados
Escenario: Bloqueo de visualización y ejecución para usuarios sin atribución especial
  Dado que un gestor estándar con Permiso DB 128 accede a "/getBandejaSolicitudVr"
  Cuando examina la columna ACCIÓN de las solicitudes
  Entonces el botón "btnEditarVrRobot" no se renderiza en la grilla bajo la regla "RN-FIJ-079"
  Y si se intenta invocar directamente el endpoint PUT por API
  Entonces el backend responde con código HTTP 403 Forbidden por carecer del scope "fija:vr:robot:update".
```
