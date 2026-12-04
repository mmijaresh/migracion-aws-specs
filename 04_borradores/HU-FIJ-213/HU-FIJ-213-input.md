---
id: "HU-FIJ-213"
title: "Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
legacy_reference:
  route: "/liqui"
  permission_db_id: 11
  endpoint: "controllers/cf_liquidacion/C_liquidacion.php::openModalVR"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-213`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-213` (✅ Entregado)
* **Título de la Historia:** Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación CAPEX (`/liqui`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón superior de aprobación (ícono de círculo con check dentro) en la columna ACCIÓN de una orden en estado "Pre-Aprobado", visualizar la ventana modal "Ingrese vale de reserva", ingresar el código numérico bajo validación reactiva de exactamente 7 dígitos y pasar al diálogo confirmatorio corregido TO BE ("¿Está seguro de asignar el vale de reserva?"), (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la consistencia de formato de la reserva generada en SAP antes de persistirla en base de datos, eliminando la ambigüedad terminológica del sistema anterior (que referenciaba erróneamente 'grafo') y preparando los parámetros para la transacción atómica de aprobación. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 11 (`fija:vr:assign`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_PEX_GESTOR` (ID: 124)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
  * `ADMINISTRADOR` (ID: 4)
* **Segregación de Funciones (SoD):** Bloqueo perimetral a contratas (`SOD-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:assign`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal condicionada a perfilamiento y estado "Pre-Aprobado" (código 2) de la PO.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint de validación previa de formato y disponibilidad de VR bajo `@PreAuthorize("hasAuthority('SCOPE_fija:vr:assign')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda orden de materiales en CAPEX debe ser provista del identificador numérico de Vale de Reserva emitido por SAP ERP. Para prevenir errores humanos de digitación, la interfaz debe forzar una máscara de 7 dígitos y solicitar confirmación expresa con la terminología de negocio correcta.
* **Paso previo en la operación:** El gestor localiza la orden en la grilla `/liqui` (`HU-FIJ-211`) y realiza la auditoría de materiales en Excel (`HU-FIJ-212`).
* **Paso posterior en la operación:** Al presionar "Si, Asignar VR", se dispara la transacción atómica de aprobación y sincronización (`HU-FIJ-214`).
* **Premisas de Estado:**
  * **Estado de la PO:** La orden PO debe encontrarse **estrictamente en estado "Pre-aprobado"** (`estado_po = 2`), siendo esta la condición indispensable para figurar en la bandeja de aprobación. En esta bandeja no se listan órdenes en otros estados.
  * **Estado del ItemPlan (NO confundir con estado de PTR/PO):** A diferencia de la PO (obligatoriamente `"Pre-aprobado"`), el estado del ItemPlan asociado **no está obligado a ser `"En Aprobación"`**; puede corresponder a **cualquier estado operativo que no sea posterior a `"En Obra"`** (`Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`), ya que el estado `"Pre-Liquidado"` valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
  * **Ciclo de Vida Oficial de la PO (Mano de Obra y Materiales):** Toda PO (MO y MAT) transiciona por los 8 estados oficiales del dominio: `Registrado`, `Pre-aprobado`, `Aprobado`, `Liquidado`, `Validado`, `Certificado`, `Pre-cancelado` y `Cancelado`.
  * **Formato del Vale de Reserva:** El código de VR ingresado debe cumplir estrictamente con la expresión regular `^[0-9]{7}$`.
* 🚫 **Fuera de Alcance:** La persistencia final en base de datos, actualización de estados de obra, débito, despacho a SIOM y registro en bitácora (cubiertos en `HU-FIJ-214`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAsignarVr` | Botón de Fila (Ícono Círculo con Check / Aprobación) | Sí | Abre modal de ingreso de VR en la columna ACCIÓN (botón superior), dispara onClick | Habilitado para la PO en estado "Pre-aprobado" (código 2), abre `mdlIngresoVr`. Representado visualmente por un círculo con un check dentro (corroborado en `assets/Boton de aprobación.png`) | ✅ Entregado |
| `mdlIngresoVr` | Diálogo Modal Emergente | Sí | Contenedor Paso 1: "Ingrese vale de reserva" | Modal centrado con backdrop estático, bloquea interacción de fondo | ✅ Entregado |
| `txtCodigoVr` | Cuadro de Texto / Input Numérico | Sí | Captura código de 7 dígitos, dispara onInput / onPaste | Máscara numérica reactiva `^[0-9]{7}$`, placeholder `"ejm: 0000000"`, max length 7 | ✅ Entregado |
| `lblMensajeErrorVr` | Etiqueta de Alerta | No | Muestra advertencia de formato en tiempo real | Se muestra si el valor tiene menos de 7 dígitos al intentar avanzar | ✅ Entregado |
| `btnContinuarVr` | Botón de Acción | Sí | Valida longitud y avanza al Paso 2, dispara onClick | Si longitud != 7, bloquea y muestra `MSG-FIJ-602`. Si es válido, abre Paso 2 | ✅ Entregado |
| `btnCancelarVr` | Botón de Acción | Sí | Cancela captura y cierra modal, dispara onClick | Descarta el formulario, limpia `txtCodigoVr` y retorna a la grilla | ✅ Entregado |
| `mdlConfirmacionVr` | Diálogo Pop-up Secundario | Sí | Contenedor Paso 2: Diálogo confirmatorio TO BE | Despliega "¿Está seguro de asignar el vale de reserva?" | ✅ Entregado |
| `lblMensajeConfirmacion` | Etiqueta de Texto | Sí | Texto oficial corregido TO BE | **"¿Está seguro de asignar el vale de reserva?"** (Sustituye error legacy) | ✅ Entregado |
| `btnConfirmarAsignacionVr` / `btnConfirmarVR` | Botón de Acción Confirmatoria | Sí | Botón de confirmación transaccional. En AS-IS dice "Si, asignar grafo!" (visible en `assets/Mensaje de validación.png`); en TO-BE debe decir "Si, Asignar VR". Dispara onClick | Habilitado tras validar los 7 dígitos, pasa el control transaccional a `HU-FIJ-214` para la persistencia | ✅ Entregado |
| `btnCancelarConfirmacionVr` | Botón de Acción | Sí | Retorna al Paso 1, dispara onClick | Cierra el diálogo confirmatorio y vuelve al modal `mdlIngresoVr` | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | El código de VR asignado no puede alterarse una vez confirmado. | Integridad |
| `RN-GLO-002` | Segregación SoD | Exclusivo para operadores humanos autorizados de Integratel. | Seguridad |
| `RN-FIJ-023` | Formato y Longitud del Vale de Reserva | Exactamente 7 dígitos numéricos (`^[0-9]{7}$`). Prohibido alfanuméricos. | Bloqueante / Formato |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Advertencia de Formato:**  
  * `MSG-FIJ-602`: `"El vale de reserva debe tener 7 dígitos."`
* **Mensaje de Pregunta Confirmatoria (TO BE):**  
  * `MSG-FIJ-CNF-601`: `"¿Está seguro de asignar el vale de reserva?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnAsignarVr` (Botón de Aprobación - Círculo con Check dentro):**
  * *Ubicación y Visualización:* Ubicado en la primera celda de la columna **`ACCIÓN`** (botón superior de cada fila). Visualmente se representa mediante un **círculo con un check dentro** (✓), tal como se evidencia en `assets/Boton de aprobación.png` (se aclara formalmente que no es un icono de lápiz).
  * *Condición de Habilitación:* Habilitado únicamente cuando la orden de materiales se encuentra estrictamente en estado **"Pre-Aprobado"** (`estado_po = 2`).
  * *Evento Disparador:* `onClick`. Captura el contexto de la orden y despliega `mdlIngresoVr`.
* **`mdlIngresoVr` (Modal Paso 1 - Ingrese vale de reserva):**
  * *Título:* `"Ingrese vale de reserva"`.
  * *Campo `txtCodigoVr`:* Control reactivo con directiva de filtrado que impide teclear caracteres distintos a dígitos `[0-9]`. Longitud restringida a 7 caracteres (`maxLength="7"`).
  * *Validación al pulsar `btnContinuarVr`:* Evalúa `Validators.pattern('^[0-9]{7}$')`. Si la longitud es menor a 7 o el campo está vacío, resalta el campo con borde rojo y emite `MSG-FIJ-602` sin avanzar.
* **`mdlConfirmacionVr` (Modal Paso 2 - Diálogo Confirmatorio TO BE):**
  * *Corrección Terminológica Poka-Yoke:* El sistema anterior (visible en `assets/Mensaje de validación.png`) mostraba erróneamente *"¿Está seguro de asociar el grafo? Recuerde que luego tendrá que asignar el grafo en SAP!"* con el botón azul *"Si, asignar grafo!"*. El modelo TO BE normaliza el diálogo hacia el objeto de negocio real:
    * Título / Pregunta: **"¿Está seguro de asignar el vale de reserva?"** (`MSG-FIJ-CNF-601`).
    * Botón de Aceptación: **"Si, Asignar VR"** (`btnConfirmarAsignacionVr` / `btnConfirmarVR`), erradicando la etiqueta legacy *"Si, asignar grafo!"*.
    * Botón de Retorno: **"Cancelar"** (`btnCancelarConfirmacionVr`), el cual cierra este diálogo y mantiene abierto `mdlIngresoVr` con el valor previamente digitado para que el usuario pueda corregirlo.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* Formulario reactivo `FormGroup` con estado aislado. Transición fluida entre Paso 1 y Paso 2 mediante componentes modales desacoplados de Angular Material o Tailwind Modal, con manejo de accesibilidad (tecla ESC o botón cancelar cierran limpiamente).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-213 @smoke @happy_path
Escenario: Captura conforme de Vale de Reserva de 7 dígitos y despliegue de confirmación TO BE
  Dado que el Gestor de Integratel hace clic en el botón superior "btnAsignarVr" (ícono de círculo con check dentro) de una orden en estado "Pre-Aprobado"
  Cuando se despliega el modal "mdlIngresoVr" con título "Ingrese vale de reserva"
  Y el gestor digita el código numérico "0101013" y hace clic en "btnContinuarVr"
  Entonces el sistema valida que la cadena cumple exactamente con la máscara de 7 dígitos numéricos
  Y oculta el modal del Paso 1
  Y despliega el diálogo confirmatorio "mdlConfirmacionVr" con el texto corregido "¿Está seguro de asignar el vale de reserva?"
  Y muestra el botón de confirmación rotulado "Si, Asignar VR".

@HU-FIJ-213 @negative @validacion_formato
Escenario: Bloqueo de avance por código con longitud menor a 7 dígitos o caracteres inválidos
  Dado que el gestor se encuentra en el modal "mdlIngresoVr"
  Cuando ingresa "12345" (5 dígitos) o intenta pegar una cadena con letras como "VR01010"
  Y hace clic en el botón "btnContinuarVr"
  Entonces el sistema intercepta el evento e impide la apertura del diálogo confirmatorio
  Y resalta el campo "txtCodigoVr" en estado de error visual
  Y presenta la advertencia oficial "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
  Y mantiene el modal activo permitiendo la edición inmediata.

@HU-FIJ-213 @alternative @retorno_paso1
Escenario: Retorno al Paso 1 desde el diálogo confirmatorio para rectificación
  Dado que el gestor se encuentra en el diálogo confirmatorio del Paso 2
  Cuando hace clic en el botón "btnCancelarConfirmacionVr" ("Cancelar")
  Entonces el sistema cierra el diálogo confirmatorio
  Y reabre el modal "mdlIngresoVr" del Paso 1 conservando el valor previamente ingresado
  Permitiendo modificar el código sin tener que reiniciar todo el flujo.

@HU-FIJ-213 @alternative @cancelacion_total
Escenario: Cancelación y descarte en Paso 1 sin afectación de estado
  Dado que el gestor tiene abierto el modal "mdlIngresoVr"
  Cuando presiona el botón "btnCancelarVr" o presiona la tecla ESC
  Entonces el sistema cierra la ventana modal
  Y limpia el formulario reactivo
  Y retorna a la grilla "/liqui" manteniendo la orden en su estado "Pre-Aprobado" original.
```\n