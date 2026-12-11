---
id: HU-MAS-001
title: Registro de Obra y Creación de Itemplan en Más Despliegue
epic: Más Despliegue / Gestión de Obras Pin
domain: mas_despliegue
bounded_context: registro_obras
shared_dependencies:
  - sites_inventory
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-MAS-001
  - RN-MAS-009
  - RN-MAS-010
  - RN-MAS-011
  - RN-SIT-001
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Registro de Obra / Creación de Itemplan (HU-MAS-001)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto / Bounded Context:** `mas_despliegue` (Plan Obra 2.1 / HubLean / GESOSIS)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó explícitamente en su descripción del flujo.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, inferencias técnicas o aspectos contractuales que el funcional debe ratificar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-001`  
  *(✅ Identificado en base a la matriz operacional `HL-111` de +Despliegue).*
- **Título de la Historia:** Registro de Obra / Creación de Itemplan Dinámico  
  *(✅ Entregado: "Flujo de Negocio: Registro de Obras").*
- **Sistema Origen (Legacy):** GESOSIS / Plan de Obras (Módulo: `Registro Obra` / `Registro Obra Pin`).  
  *(✅ Entregado en el brief funcional).*
- **Módulo Funcional:** `Gestión de Obras / Registro de Obra`  
  *(✅ Módulo indicado en el borrador).*
- **Rol de Usuario (Como):** Gestor Integratel / Operador de Plan de Obras (con perfil activo en el módulo de usuarios).  
  *(⚠️ El funcional indicó "El usuario inicia sesión", se infiere rol `ROLE_GESTOR_INTEGRATEL` según `01_glosario/dominios/usuarios.md`).*
- **Acción / Necesidad (Quiero):** Registrar una nueva obra mediante un formulario dinámico con dependencias condicionales (Proyecto -> Subproyecto -> Tipo Presupuesto; Proveedor -> Contrato Marco; Código Sitio -> Ubicación y Mapa; Presupuesto OPEX/CAPEX) y guardar los datos validados.  
  *(✅ Entregado detalladamente).*
- **Valor / Beneficio (Para):** Crear formalmente el Itemplan en estado `REGISTRADO`, asignar un código correlativo único alfanumérico de 12 caracteres y habilitar el inicio del ciclo de vida de la obra hacia la fase de cotización por la EECC.  
  *(✅ Entregado: "La finalización exitosa genera un código de obra correlativo de 12 caracteres").*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El proceso de alta de obra es el disparador central del despliegue de infraestructura. Debe capturar datos contextuales, contractuales, geográficos y presupuestarios de forma dinámica y validada para evitar errores en la cotización y la emisión de órdenes de compra (OC) en SAP.
- **Paso previo en la operación (⚠️ FALTA AGREGAR POR EL FUNCIONAL):**  
  El analista no especificó la navegación previa.  
  *(Deducción lógica: El gestor inicia sesión en HubLean, ingresa al menú de navegación "+Despliegue / Obras" y hace clic en la acción "Registrar Nueva Obra").*
- **Paso posterior en la operación (✅ Entregado / Deducción según flujo oficial):**  
  Al presionar "Guardar", el sistema persiste el Itemplan y genera el código correlativo de 12 caracteres. Posteriormente, según `FLUJO-MAS-DESPLIEGUE`, la obra queda disponible en `Consulta +Despliegue` para que la EECC asignada cargue la cotización de partidas.
- **Premisa de Estado Operativo:**  
  La obra nace estrictamente en estado **`REGISTRADO`**. La fase se inicializa en el año actual (no editable). Si el código de sitio no existe en Site Inventory, se bloquea el guardado.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

El formulario se organiza en **4 secciones dinámicas**:

### Sección 1: Datos Generales

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Proyecto** | Selector múltiple / Dropdown de alto nivel | **Sí** | Permite elegir el proyecto principal. Filtra los subproyectos disponibles. | ✅ **Dato entregado.** |
| **Subproyecto** | Selector múltiple / Dropdown dependiente | **Sí** | Depende del Proyecto seleccionado. Al seleccionarse, determina automáticamente el `Tipo Presupuesto`. | ✅ **Dato entregado.** |
| **Tipo Presupuesto** | Input de solo lectura / Badge informativo | **Sí** (Sistema) | No editable. Se rellena automáticamente con "CAPEX" u "OPEX" según el subproyecto. Controla la visibilidad de la Sección 4. | ✅ **Dato entregado.** |
| **Fase** | Input de texto (Solo lectura) | **Sí** (Sistema) | Por defecto se rellena con el año actual (ej: 2026) y no es editable. | ✅ **Dato entregado.** |

### Sección 2: Contratos y Proveedor

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Contrato Padre** | Selector múltiple / Dropdown | **Sí** | Permite elegir contratos de alto nivel. | ✅ **Dato entregado.** |
| **Proveedor** | Selector múltiple / Dropdown | **Sí** | Permite elegir al proveedor / EECC asociada. | ✅ **Dato entregado.** |
| **Contrato Marco** | Selector dependiente del Proveedor | **Sí** | Filtrado por el Proveedor seleccionado. Al elegir un contrato, desencadena la carga de Vigencia y Moneda. | ✅ **Dato entregado.** |
| **Vigencia** | Campo informativo (Solo lectura) | No (Display) | Rango de fechas de validez del contrato marco (ej: "(30-01-24 al 31-12-24)"). | ✅ **Dato entregado.** |
| **Tipo Moneda** | Campo informativo (Solo lectura) | No (Display) | Muestra el tipo de moneda del contrato marco (ej: "USD", "PEN"). | ✅ **Dato entregado.** |

### Sección 3: Ubicación y Código de Sitio

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Sitio** | Input de texto con botón lupa (Búsqueda) | **Sí** | El usuario digita el código y pulsa Enter o botón lupa. Consulta a Site Inventory (`ms-sitios-inventory`). | ✅ **Dato entregado.** |
| **Coordenadas (Lat / Long)** | Campos informativos numéricos (Solo lectura) | **Sí** (Auto) | Se autocompletan al resolver el código de sitio. | ✅ **Dato entregado.** |
| **Mapa Interactivo** | Visor de mapas (Google Maps / Leaflet) | No (Display) | Se centra automáticamente en las coordenadas obtenidas del sitio con marcador visual. | ✅ **Dato entregado.** |
| **Nombre Estación** | Input / Display (Solo lectura) | **Sí** (Auto) | Autocompletado desde Site Inventory (ej: `REP_SAN_FERNANDO`). | ✅ **Dato entregado.** |
| **Departamento** | Input / Display (Solo lectura) | **Sí** (Auto) | Ubicación política de primer nivel autocompletada. | ✅ **Dato entregado.** |
| **Provincia** | Input / Display (Solo lectura) | **Sí** (Auto) | Ubicación política de segundo nivel autocompletada. | ✅ **Dato entregado.** |
| **Distrito** | Input / Display (Solo lectura) | **Sí** (Auto) | Ubicación política de tercer nivel autocompletada. | ✅ **Dato entregado.** |
| **Dirección** | Input / Display (Solo lectura) | **Sí** (Auto) | Dirección física del predio de la estación. | ✅ **Dato entregado.** |
| **Propietario Infraestructura** | Input / Display (Solo lectura) | **Sí** (Auto) | Propietario del predio/torre (ej: `TDP`, `TORRE_SUR`). | ✅ **Dato entregado.** |
| **Checkbox OC Grupal?** | Checkbox interactivo | No | Permite indicar si la obra forma parte de una orden de compra grupal consolidada. | ✅ **Dato entregado.** |
| **Ítem Plan Grupal** | Selector dependiente condicional | Condicional | Aparece y se vuelve obligatorio **únicamente** si "OC Grupal?" está marcado. Permite asociar al Itemplan Madre. | ✅ **Dato entregado.** |

### Sección 4: Detalles de la Obra y Presupuesto Dinámico

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Descripción de Obra** | Input de texto libre multilínea | **Sí** | Detalle de la obra. Validación estricta: trim automático (sin espacios al inicio ni al final) y sin caracteres especiales. | ✅ **Dato entregado.** Regex sugerido: `^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑ .,\-_/]{10,500}$`. |
| **Fecha Prev. Ejecución** | Datepicker / Selector de fecha | **Sí** | Fecha estimada de ejecución. Debe ser mayor o igual a la fecha actual. | ✅ **Dato entregado.** |
| **Requiere Hardware?** | Checkbox interactivo | No | Indica si la obra requiere equipamiento de hardware específico. | ✅ **Dato entregado.** |
| **Campos Dinámicos OPEX** | Bloque de 8 inputs | **Sí** (si OPEX) | Visible **solo si Tipo Presupuesto == OPEX**: `SISEGO`, `CECO / PEP`, `CUENTA`, `AREA FUNCIONAL`, `TIPO ESTUDIO`, `SEGMENTO`, `SERVICIO`, `VELOCIDAD`. | ✅ **Dato entregado.** |
| **Campos Dinámicos CAPEX** | Bloque de 2 inputs | **Sí** (si CAPEX) | Visible **solo si Tipo Presupuesto == CAPEX**: `PEP 1`, `PEP 2`. Oculta los campos OPEX. | ✅ **Dato entregado.** |
| **Botón GUARDAR** | Botón Primario (Submit) | **Sí** | Envía todos los datos del formulario, valida completitud y persistencia. Genera código de 12 caracteres. | ✅ **Dato entregado.** |

> 🚫 **Fuera de Alcance para esta HU:** La cotización económica y carga de partidas por la contratista (EECC), la validación y aprobación de cotización y la emisión de solicitudes de creación de Orden de Compra (OC) hacia SAP corresponden a etapas posteriores del ciclo de vida (`HL-112`, `HL-113` y `HL-114`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-001`** | **Campos Mandatorios Registro Obra** | Exige obligatoriamente: `Proyecto`, `Subproyecto`, `Fase`, `Contrato Padre`, `Proveedor`, `Contrato Marco`, `Código Sitio`, `Descripción` y `Fecha Prev. Ejecución`. | ✅ Validado en catálogo oficial (`01_glosario/reglas_negocio/mas_despliegue.md`). |
| **`RN-MAS-009`** | **Normalización y Sanitización de Descripción** | La descripción de obra aplica trim automático, longitud entre 10 y 500 caracteres y sanitización estricta sin caracteres especiales no permitidos. | ✅ Validado en catálogo oficial (`01_glosario/reglas_negocio/mas_despliegue.md`). |
| **`RN-MAS-010`** | **Imputación Presupuestaria Condicional (OPEX vs CAPEX)** | La imputación de datos contables es mutuamente excluyente: OPEX exige los 8 atributos operativos; CAPEX exige estrictamente PEP 1 y PEP 2. | ✅ Validado en catálogo oficial (`01_glosario/reglas_negocio/mas_despliegue.md`). |
| **`RN-MAS-011`** | **Asociación Jerárquica Condicional a Itemplan Grupal** | Si el checkbox `¿OC Grupal?` es marcado, el campo `Ítem Plan Grupal` es obligatorio y debe apuntar a un Itemplan Madre preexistente y activo. | ✅ Validado en catálogo oficial (`01_glosario/reglas_negocio/mas_despliegue.md`). |
| **`RN-SIT-001`** | **Formato y Existencia de Código Sitio** | El `Código Sitio` debe validar contra regex `^[A-Z]{2}\d{5}$` y existir en `ms-sitios-inventory` en estado `ACTIVO`. | ✅ Validado en catálogo transversal (`01_glosario/reglas_negocio/sites_inventory.md`). |
| **`RN-GLO-001`** | **Secuencia Inicial de Estados** | El registro exitoso inicializa el Itemplan en estado `REGISTRADO` y genera el código correlativo de 12 caracteres. | ✅ Validado en reglas globales (`01_glosario/reglas_negocio/globales.md`). |
| **`RN-GLO-002`** | **Autorización y Rol Activo** | La acción exige usuario autenticado con rol `ROLE_GESTOR_INTEGRATEL` y scope `mas-despliegue:obras:write`. | ✅ Validado en catálogo de usuarios (`01_glosario/dominios/usuarios.md`). |

---

## 5. Mensajería Esperada del Sistema (Catálogo Homologado)

- **Mensajes de Éxito (`MSG-MAS-SUC`):**
  * `MSG-MAS-SUC-001`: *"La obra ha sido registrada exitosamente con el código correlativo {codigo_obra} en estado REGISTRADO."*
- **Mensajes de Confirmación (`MSG-MAS-CNF`):**
  * `MSG-MAS-CNF-001`: *"¿Está seguro de que desea registrar la obra para el proyecto {proyecto} y sitio {codigo_sitio}?"*
- **Mensajes de Validación y Error (`MSG-MAS`):**
  * `MSG-MAS-001`: *"Todos los campos obligatorios del formulario Registro Obra Pin deben ser completados con valores válidos."* (Asociado a `RN-MAS-001`)
  * `MSG-MAS-009`: *"La descripción de la obra no debe contener espacios en los extremos ni caracteres especiales."* (Asociado a `RN-MAS-009`)
  * `MSG-MAS-010`: *"Debe completar la totalidad de campos obligatorios requeridos para la modalidad de presupuesto seleccionada (OPEX o CAPEX)."* (Asociado a `RN-MAS-010`)
  * `MSG-MAS-011`: *"Debe seleccionar un Ítem Plan Grupal válido y activo al marcar la opción de OC Grupal."* (Asociado a `RN-MAS-011`)
  * `MSG-MAS-012`: *"El código de sitio {codigo_sitio} no fue encontrado en Site Inventory o se encuentra inactivo."* (Asociado a `RN-SIT-001`)

---

## 6. Evidencias Visuales y Referencias As-Is / To-Be

### Referencia Visual 01: Formulario As-Is (GESOSIS / Plan Obra 2.1)
* **Archivo local:** [`assets/registro_obra_as_is.png`](assets/registro_obra_as_is.png) ⚠️ **[PENDIENTE ADJUNTAR POR EL FUNCIONAL]**
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional:** Pantalla modular de captura en GESOSIS organizada en 4 bloques: Datos Generales, Contratos, Ubicación Geográfica con mapa incrustado y Detalles de Presupuesto. *(Archivo físico pendiente de depositar en subcarpeta assets/)*.

### Referencia Visual 02: Mockup To-Be Propuesto (HubLean)
* **Archivo local:** [`assets/mockup_registro_obra_tobe.png`](assets/mockup_registro_obra_tobe.png) ⚠️ **[PENDIENTE ADJUNTAR POR EL FUNCIONAL]**
* **Tipo de Referencia:** `[Prototipo Futuro - To-Be]`
* **Descripción Funcional:** Formulario reactivo en Angular 17+ con diseño limpio, inputs con autocompletado en tiempo real, mapa dinámico centrado reactivamente y acordeón/sección condicional de presupuesto que conmuta automáticamente entre pestañas OPEX y CAPEX. *(Archivo físico pendiente de depositar en subcarpeta assets/)*.

---

## 7. Referencias Documentales y Trazabilidad

- **Sistema Legacy:** GESOSIS / Plan Obra 2.1
- **Proceso Operativo en Matriz:** `HL-111` / `PO-001` (`02_contexto/matriz_procesos_operaciones.csv`)
- **Flujo Oficial BPMN:** `FLUJO-MAS-DESPLIEGUE` (`02_contexto/flujos/mas_despliegue/obras_despliegue.md`)
- **Bounded Context Target:** `ms-obras-mas-despliegue` (Spring Boot 3 / AWS)
