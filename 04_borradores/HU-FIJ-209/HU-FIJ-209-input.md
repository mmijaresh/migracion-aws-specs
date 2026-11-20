---
id: "HU-FIJ-209"
title: "Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-207"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
legacy_reference:
  route: "/liquiOpex"
  permission_db_id: 296
  endpoint: "views/vf_gestion_vr/v_bandeja_aprobacion_opex.php::#modalAsignarGrafo"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-209`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-209` (✅ Entregado)
* **Título de la Historia:** Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación OPEX (`/liquiOpex`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados con Permiso DB ID 296) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón superior de la columna ACCIÓN (icono de aprobación/lápiz) para desplegar el modal "Ingrese vale de reserva", capturar el código del Vale de Reserva validando de forma estricta y reactiva que contenga exactamente 7 dígitos numéricos, y habilitar el modal confirmatorio corregido TO BE ("¿Está seguro de asignar el vale de reserva?"), (✅ Entregado)
* **Valor / Beneficio (Para):** Prevenir errores de digitación de vales de reserva en órdenes OPEX, erradicar la terminología anacrónica ("grafo") en los mensajes de confirmación y asegurar que solo se envíen códigos con formato homologado hacia la persistencia transaccional. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 296 (`fija:opex:approve`, `fija:vr:assign`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_PEX_GESTOR` (ID: 124)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
* **Segregación de Funciones (SoD):** Bloqueo total para perfiles de contratas (EECC). La aprobación de vales de reserva es privativa del cliente mandante TDP.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:opex:approve`, `fija:vr:assign`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** El botón de apertura modal `btnAbrirAsignarVR` solo es visible y operable si el usuario dispone de los scopes requeridos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En los proyectos OPEX, el Vale de Reserva (VR) es el identificador logístico y presupuestal de 7 dígitos emitido por el área de almacenes o sistemas corporativos que habilita la entrega de materiales a la contrata. Para asegurar la integridad de la orden, este código debe validarse contra una máscara estricta de 7 caracteres numéricos.
* **Paso previo en la operación:** El gestor auditó la orden en la grilla (`HU-FIJ-207`) y revisó las cantidades en el archivo de materiales (`HU-FIJ-208`).
* **Paso posterior en la operación:** Al confirmar el diálogo modal, se dispara la transacción atómica de aprobación y pase a obra (`HU-FIJ-210`).
* **Premisas de Estado:** La orden seleccionada debe encontrarse estrictamente en estado `Pre-aprobado` (`estado_po = 2`). Las órdenes en estado `Registrado` (`estado_po = 1`) deben pre-aprobarse previamente.
* 🚫 **Fuera de Alcance:** La persistencia final en base de datos y la mutación de estado de la obra (cubierta en `HU-FIJ-210`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAbrirAsignarVR` | Botón Interactivo en Fila | Sí | Abre el modal de captura, dispara onClick | Captura identificadores de la fila y despliega `mdlIngresoVR` | ✅ Entregado |
| `mdlIngresoVR` | Ventana Modal Emergente | Sí | Contenedor de formulario de captura de VR | Diálogo emergente modalizado con backdrop estático | ✅ Entregado |
| `txtValeReserva` | Cuadro de Texto / Input | Sí | Captura el código VR, dispara onInput / onBlur | Validación reactiva: regex `^[0-9]{7}$`, max 7 car., solo números | ✅ Entregado |
| `btnContinuarVR` | Botón de Acción | Sí | Valida el formato y abre confirmación, onClick | Habilitado solo si `txtValeReserva` tiene exactamente 7 dígitos numéricos | ✅ Entregado |
| `btnCancelarVR` | Botón de Acción | No | Descarta la operación, dispara onClick | Cierra `mdlIngresoVR`, resetea el formulario y retorna a la grilla | ✅ Entregado |
| `mdlConfirmacionVR` | Ventana Modal de Alerta | Sí | Diálogo confirmatorio de seguridad TO BE | Muestra texto: *"¿Está seguro de asignar el vale de reserva?"* | ✅ Entregado |
| `btnConfirmarVR` | Botón de Acción | Sí | Botón de confirmación final en modal. En AS-IS dice "Si, Asignar Grafo"; en TO-BE debe decir "Si, Asignar VR". Dispara onClick | Pasa el control a `HU-FIJ-210` para la ejecución transaccional | ✅ Entregado |
| `btnDescartarConfirmacion` | Botón de Acción | No | Retorna al paso 1, dispara onClick | Cierra `mdlConfirmacionVR` y mantiene abierto `mdlIngresoVR` para edición | ✅ Entregado |
| `lblAlertaFormatoVR` | Mensaje de Validación | No | Muestra advertencia si el formato no cumple | Texto reactivo: *"El vale de reserva debe tener 7 dígitos."* (`MSG-FIJ-602`) | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | El código de VR capturado queda asociado unívocamente a la orden y no puede reasignarse a otra PTR. | Integridad |
| `RN-GLO-002` | Autenticación y Autorización RBAC | La captura del VR solo procede bajo credenciales activas del Gestor TDP. | Bloqueante |
| `RN-FIJ-023` | Formato Estricto de Vale de Reserva de 7 Dígitos | El código debe cumplir estrictamente con la expresión regular `^[0-9]{7}$`. No se admiten letras, espacios ni longitudes diferentes a 7. | Bloqueante / Formato |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-601`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-FIJ-602`: `"El vale de reserva debe tener 7 dígitos."`
* **Mensaje de Confirmación TO BE:**  
  * `MSG-FIJ-CNF-001`: `"¿Está seguro de asignar el vale de reserva?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlIngresoVR` (Modal "Ingrese vale de reserva"):**
  * *Función Operativa:* Captura el valor del VR. Dispone de un título claro, texto de ayuda con ejemplo (*"ejm: 0000000"*) y foco automático en el campo de texto.
* **`txtValeReserva` (Input de Vale de Reserva):**
  * *Función Operativa:* Recibe el código de 7 dígitos.
  * *Validación Reactiva:* Angular `Validators.compose([Validators.required, Validators.pattern('^[0-9]{7}$'), Validators.maxLength(7)])`. Si el usuario digita letras o símbolos, el evento `onKeyPress` intercepta y cancela la entrada de caracteres no numéricos.
* **`btnContinuarVR` (Botón CONTINUAR):**
  * *Comportamiento:* Si el campo es válido, oculta temporalmente `mdlIngresoVR` y despliega `mdlConfirmacionVR`. Si no es válido, emite la alerta `MSG-FIJ-602` y resalta el borde en rojo.
* **`mdlConfirmacionVR` (Modal Confirmatorio TO BE):**
  * *Corrección Poka-Yoke:* Erradica la etiqueta As-Is *"¿Está seguro de asignar al grafo?"* con el botón *"Si, Asignar Grafo"*, y presenta el texto homologado: **"¿Está seguro de asignar el vale de reserva?"** con los botones **"Si, Asignar VR"** (`btnConfirmarVR`) y **"Cancelar"** (`btnDescartarConfirmacion`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Flujo en 2 Pasos Seguros:** La interacción garantiza doble verificación visual: ingreso asistido con máscara y confirmación explícita previa a la llamada mutacional de backend.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-209 @smoke @happy_path
Escenario: Apertura de modal e ingreso conforme de Vale de Reserva de 7 dígitos
  Dado que el Gestor TDP localiza una PTR OPEX en la grilla "/liquiOpex"
  Cuando hace clic en el botón superior "btnAbrirAsignarVR"
  Entonces el sistema despliega el modal "mdlIngresoVR" con el título "Ingrese vale de reserva"
  Y cuando el gestor ingresa "6543210" en "txtValeReserva" y presiona "btnContinuarVR"
  Entonces el sistema valida el formato de 7 dígitos
  Y despliega el diálogo confirmatorio "mdlConfirmacionVR" con la pregunta "¿Está seguro de asignar el vale de reserva?" y el botón de acción "Si, Asignar VR".

@HU-FIJ-209 @negative @validation_length
Escenario: Bloqueo por ingreso de Vale de Reserva con menos de 7 dígitos
  Dado que el gestor tiene abierto el modal "mdlIngresoVR"
  Cuando ingresa "12345" (5 dígitos) en "txtValeReserva" y pulsa "btnContinuarVR"
  Entonces el sistema bloquea el paso de confirmación
  Y muestra el mensaje de advertencia "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
  Y mantiene el modal abierto permitiendo la corrección del dato.

@HU-FIJ-209 @negative @validation_non_numeric
Escenario: Bloqueo de ingreso de caracteres alfanuméricos
  Dado que el gestor interactúa con el campo "txtValeReserva"
  Cuando intenta tipear caracteres alfabéticos como "VR12345"
  Entonces el control bloquea el ingreso de caracteres no numéricos impidiendo la captura de letras.

@HU-FIJ-209 @alternative @cancel_step1
Escenario: Cancelación de la captura en el primer paso
  Dado que el gestor abrió el modal "mdlIngresoVR"
  Cuando hace clic en el botón "btnCancelarVR"
  Entonces el sistema cierra la ventana modal descartando el texto digitado y retornando a la grilla sin cambios.

@HU-FIJ-209 @alternative @cancel_step2
Escenario: Descarte en el diálogo confirmatorio (Paso 2)
  Dado que el gestor visualiza el diálogo confirmatorio "mdlConfirmacionVR"
  Cuando presiona el botón "Cancelar" ("btnDescartarConfirmacion")
  Entonces el sistema retorna al modal de captura "mdlIngresoVR" preservando el código digitado para su rectificación.
```
