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
legacy_reference:
  route: "/getBandejaSolicitudVr"
  permission_db_id: 128
  endpoint: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php::updateVrRobot"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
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
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón inferior de la columna ACCIÓN (ícono de herramienta / configuración) de una solicitud, desplegar la ventana modal emergente con encabezado contextual (`Itemplan, PTR, CODIGO`), capturar el nuevo código numérico de Vale de Reserva para el robot bajo validación reactiva de exactamente 7 dígitos numéricos, confirmar la advertencia con botones "SI" y "NO", y persistir el nuevo valor actualizando la columna `VR ROBOT` en caliente en la grilla principal, (✅ Entregado)
* **Valor / Beneficio (Para):** Rectificar o alinear manualmente el Vale de Reserva que el robot RPA utilizará para ejecutar las transacciones en SAP, corrigiendo quiebres de sincronización automatizada y garantizando la consistencia del código sin recargas de página completas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 128 y atribución técnica de actualización de robot (`fija:vr:robot:update`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
  * `ADMINISTRADOR` (ID: 4)
* **Segregación de Funciones (SoD):** Bloqueo total a contratistas (`SOD-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:robot:update`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal `mdlEditarVrRobot` con máscara reactiva de entrada.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PutMapping("/api/v1/fija/gestion-vr/solicitudes/{codigo}/vr-robot")` bajo `@PreAuthorize("hasAuthority('SCOPE_fija:vr:robot:update')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En ocasiones, el Vale de Reserva asignado al robot RPA difiere de la reserva original o requiere actualización técnica tras una regularización en SAP ERP. Esta acción permite a los gestores especializados de Integratel sobreescribir el `VR ROBOT` para destrabar el procesamiento del bot.
* **Paso previo en la operación:** El gestor identificó una solicitud con quiebre o necesidad de ajuste en `HU-FIJ-290`.
* **Paso posterior en la operación:** El robot RPA procesa la solicitud consumiendo el nuevo valor de `VR ROBOT` actualizado en base de datos.
* **Premisas de Estado:**
  * La solicitud debe existir y contar con código correlativo válido.
  * El nuevo valor debe satisfacer estrictamente `^[0-9]{7}$`.
* 🚫 **Fuera de Alcance:** La modificación de materiales y partidas (cubierta en `HU-FIJ-291`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnEditarVrRobot` | Botón de Fila (Icono Herramienta Inferior) | Sí | Abre modal de edición de VR ROBOT, dispara onClick | Captura `codigo_solicitud`, `itemplan`, `ptr`, abre `mdlEditarVrRobot` | ✅ Entregado |
| `mdlEditarVrRobot` | Diálogo Modal Emergente | Sí | Contenedor de formulario de edición de VR ROBOT | Modal centrado con backdrop estático | ✅ Entregado |
| `lblEncabezadoVrRobot` | Etiqueta / Texto | Sí | Muestra contexto de obra | Texto: `"Itemplan: [ITEMPLAN], PTR: [PTR], CODIGO: [CODIGO]"` | ✅ Entregado |
| `txtVrRobot` | Cuadro de Texto / Input Numérico | Sí | Captura código VR de 7 dígitos, dispara onInput | Máscara numérica reactiva `^[0-9]{7}$`, max length 7 | ✅ Entregado |
| `btnAceptarVrRobot` | Botón de Acción Primario | Sí | Valida formato y abre diálogo confirmación, dispara onClick | Si es válido abre `mdlConfirmacionVrRobot`. Si no, muestra `MSG-FIJ-VR-011` | ✅ Entregado |
| `btnCerrarVrRobot` | Botón de Acción Secundario | Sí | Descarta y cierra modal, dispara onClick | Cierra `mdlEditarVrRobot` sin alterar datos | ✅ Entregado |
| `mdlConfirmacionVrRobot` | Diálogo Pop-up Confirmatorio | Sí | Diálogo de doble confirmación | Muestra pregunta oficial con botones "SI" y "NO" | ✅ Entregado |
| `lblMensajeConfirmacionVrRobot` | Etiqueta / Texto | Sí | Texto oficial confirmatorio | `"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."` | ✅ Entregado |
| `btnSiActualizarVrRobot` | Botón de Confirmación (Azul) | Sí | Persiste en backend y actualiza grilla, dispara onClick | Envía petición PUT, cierra modales y actualiza celda en grilla | ✅ Entregado |
| `btnNoActualizarVrRobot` | Botón de Rechazo (Blanco) | Sí | Cancela confirmación y retorna al modal, dispara onClick | Cierra `mdlConfirmacionVrRobot` retornando a `mdlEditarVrRobot` | ✅ Entregado |
| `tstNotificacionExito` | Toast / Notificación Flotante | Sí | Notificación de éxito TO BE | Muestra `MSG-FIJ-VR-013` durante 4 segundos | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Todo cambio de `VR ROBOT` persiste traza con usuario, fecha y valores anterior/nuevo. | Auditoría |
| `RN-GLO-002` | Segregación SoD | Exclusivo para operadores técnicos autorizados de Integratel. | Seguridad |
| `RN-FIJ-023` | Formato de Vale de Reserva | Expresión regular obligatoria de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). | Formato |
| `RN-FIJ-VR-004` | Validación Estricta de VR ROBOT | No admite valores nulos, vacíos, alfanuméricos ni longitud distinta de 7 dígitos. | Bloqueante / Validación |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO BE | Notificación unificada detallando código de solicitud y nuevo valor. | Calidad UI |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Validación de Formato:**  
  * `MSG-FIJ-VR-011`: `"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."`
* **Mensaje de Confirmación Oficial:**  
  * `MSG-FIJ-VR-012`: `"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."`
* **Mensaje de Éxito TO BE:**  
  * `MSG-FIJ-VR-013`: `"El Vale de Reserva del Robot para la Solicitud [CODIGO_SOLICITUD] ha sido actualizado a [VR_ROBOT]."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtVrRobot` (Campo de Entrada):**
  * *Función Operativa:* Captura el nuevo código numérico con directiva reactiva que bloquea caracteres no numéricos y limita la longitud a 7 caracteres.
  * *Validación en Cliente:* Si el usuario tipea menos de 7 dígitos o intenta guardar vacío, resalta el campo con borde rojo y emite `MSG-FIJ-VR-011` sin desplegar el diálogo de confirmación.
* **`mdlConfirmacionVrRobot` (Doble Confirmación):**
  * *Pregunta Oficial:* `"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."` (`MSG-FIJ-VR-012`).
  * *Botón `"SI"`:* Persiste en backend vía PUT, cierra ambos modales, actualiza en caliente la columna `VR ROBOT` de la fila en `tblBandejaSolicitudVr` y presenta la notificación Toast `MSG-FIJ-VR-013`.
  * *Botón `"NO"`:* Cierra el diálogo confirmatorio y mantiene abierto `mdlEditarVrRobot` permitiendo rectificar el número ingresado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-292 @smoke @happy_path
Escenario: Actualización exitosa de VR ROBOT con 7 dígitos numéricos y refresco en caliente
  Dado que el gestor hace clic en el botón inferior "btnEditarVrRobot" de la solicitud "201935988"
  Cuando se despliega el modal "mdlEditarVrRobot" con el encabezado correspondiente
  Y el gestor digita el código numérico "6023037" en "txtVrRobot" y pulsa "btnAceptarVrRobot"
  Entonces el sistema valida que el valor cumple con la máscara de exactamente 7 dígitos numéricos
  Y despliega el diálogo confirmatorio "mdlConfirmacionVrRobot" con la pregunta oficial
  Cuando el gestor hace clic en "btnSiActualizarVrRobot" ("SI")
  Entonces el backend persiste el nuevo valor en la base de datos
  Y cierra ambos modales
  Y actualiza en caliente la columna "lblVrRobot" de la fila con el valor "6023037" sin recargar la página
  Y despliega la notificación Toast de éxito "MSG-FIJ-VR-013".

@HU-FIJ-292 @negative @formato_invalido
Escenario: Bloqueo de actualización por longitud inválida o caracteres no numéricos
  Dado que el gestor se encuentra en el modal "mdlEditarVrRobot"
  Cuando ingresa "12345" (5 dígitos) o intenta ingresar caracteres alfabéticos
  Y hace clic en "btnAceptarVrRobot"
  Entonces el sistema bloquea el avance
  Y no despliega el diálogo de confirmación
  Y resalta el campo en estado de error mostrando el mensaje "MSG-FIJ-VR-011": "El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."

@HU-FIJ-292 @alternative @descarte_confirmacion
Escenario: Cancelación de la confirmación mediante botón NO
  Dado que el gestor se encuentra en el diálogo de confirmación "mdlConfirmacionVrRobot"
  Cuando pulsa el botón "btnNoActualizarVrRobot" ("NO")
  Entonces el sistema cierra el diálogo confirmatorio
  Y mantiene abierto el modal "mdlEditarVrRobot" conservando el valor digitado para su corrección.
```\n