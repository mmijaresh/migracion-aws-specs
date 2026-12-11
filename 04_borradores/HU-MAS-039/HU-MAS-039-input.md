---
id: "HU-MAS-039"
title: "Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
applicable_business_rules:
  - "RN-MAS-004"
  - "RN-MAS-010"
  - "RN-MAS-026"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-006"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/reguEviQuiebrePinMasDespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / File Uploader Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / AWS S3 Integration"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-039`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-039` (✅ Entregado)
* **Título de la Historia:** Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una solicitud de certificación de obra detenida por quiebre documental (motivos 103 o 114) y cargar el paquete comprimido con el informe fotográfico y técnico de pruebas para transferirlo de forma segura hacia el almacenamiento AWS S3 (✅ Entregado)
* **Valor / Beneficio (Para):** Subsanar el incumplimiento probatorio del expediente técnico de la obra, registrar la trazabilidad en la bitácora documental y habilitar la solicitud para su posterior liberación presupuestal y certificación contable (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_capex:regularizar_evidencia`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** El icono interactivo `icnAccionRegularizarEvi` se visualiza y habilita exclusivamente en filas de la grilla que registren motivos de quiebre documental (motivos 103 y 114) sobre solicitudes de certificación. Al hacer clic, abre `mdlRegularizarEvidencia`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint multipart protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_capex:regularizar_evidencia')")`. Valida el MIME type, delega la subida del archivo al cliente Amazon S3 mediante SDK oficial y ejecuta la actualización relacional en Aurora PostgreSQL bajo transacción atómica.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En obras en fase de liquidación y certificación, la falta de informes fotográficos, protocolos de prueba o sustentos de ejecución detiene el expediente bajo los motivos de quiebre 103 ("Falta Evidencias") y 114 ("Regularización de Evidencias"). Este componente permite cargar y asociar el expediente corregido para levantar el bloqueo.
* **Paso previo en la operación:** Identificación en la bandeja de una solicitud de certificación con motivo 103 o 114 (`HU-MAS-037`).
* **Paso posterior en la operación:** Tras la regularización exitosa, la obra queda marcada con `flg_regu_evi_quiebre = 1`, habilitándose el botón de liberación de fondos (`HU-MAS-038`) para concluir el trámite de certificación.
* **Premisas de Estado:** Solicitud de certificación de tipo 3 o transacciones asociadas que presenten quiebre documental activo.
* 🚫 **Fuera de Alcance:**
  * Liberación de fondos o cambio de PEP (atendida en `HU-MAS-038`).
  * Rollback de la obra a pre-liquidado (atendida en `HU-MAS-040`).
  * Edición o reasignación de partidas de mano de obra.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `fup`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlRegularizarEvidencia` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor de la interfaz de carga de evidencias. | Apertura modal centrada con backdrop modal bloqueado. | ✅ Entregado |
| `lblTituloModalEvidencia` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Regularizar Evidencias de Quiebre CAPEX". | Texto estático de alta legibilidad. | ✅ Entregado |
| `lblDetalleObraEvidencia` | Etiqueta Informativa | **Sí** | Despliega el Itemplan, código de solicitud y motivo de quiebre documental. | Texto en solo lectura con formato contextual. | ✅ Entregado |
| `fupArchivoEvidencia` | Cargador de Archivos (File Uploader) | **Sí** | Permite seleccionar el archivo de evidencias desde el explorador local. Dispara `change`. | Restricción estricta de extensiones `.zip` y `.rar`. Validación de tamaño máximo de 10 MB (`RN-GLO-006`). | ✅ Entregado |
| `lblNombreArchivoSeleccionado` | Etiqueta de Feedback | **No** | Muestra el nombre y peso del archivo seleccionado por el usuario. | Visible tras seleccionar un archivo válido; resalta en rojo si excede los 10 MB. | ✅ Entregado |
| `btnGuardarEvidencia` | Botón de Acción Principal | **Sí** | Dispara la transferencia a AWS S3 y la persistencia en base de datos. Dispara `onClick`. | Deshabilitado si no hay archivo o si el formato/peso no cumple las reglas. Activa `spnCargaEvidencia`. | ✅ Entregado |
| `btnCancelarEvidencia` | Botón de Cierre / Descarte | **Sí** | Cierra el diálogo y cancela la selección de archivo. Dispara `onClick`. | Cierra el modal y restablece el control file uploader. | ✅ Entregado |
| `spnCargaEvidencia` | Indicador de Progreso | **No** | Rueda animada que indica la subida del archivo al almacenamiento cloud. | Visible únicamente mientras dura la transferencia de red. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-004` | Requisitos Integrales de Liquidación de Obra | La certificación requiere sustento fotográfico y documental verificado. Esta regularización aporta las evidencias exigidas para completar el expediente de liquidación. | Integridad Documental |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La regularización se ejecuta dentro del contexto de solicitudes de compra CAPEX asociadas al plan de obra. | Clasificación Presupuestal |
| `RN-MAS-026` | Requisitos de Archivo, Nomenclatura y Avance al 100% en Carga de Evidencias | El archivo debe transferirse y catalogarse en la estructura de almacenamiento seguro `{itemplan}-{idEstacion}.{extension}` y registrarse en la tabla de evidencias de obra. | Estándar de Almacenamiento |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | La subsanación de la evidencia prepara la obra para su certificación sin alterar de forma indebida los estados previos. | Trazabilidad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida permisos de carga de archivos mediante scope `mas_despliegue:quiebres_capex:regularizar_evidencia`. | Seguridad / Autorización |
| `RN-GLO-006` | Estándar de Archivos y Límites de Carga | El archivo adjunto debe ser estrictamente de extensión `.zip` o `.rar` y no superar el peso máximo individual de **10 MB**. En caso contrario, la carga es rechazada inmediatamente. | Validación de Carga y Seguridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-039`  
  *Texto oficial:* `"El archivo de evidencias para la obra {itemplan} fue transferido y regularizado exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBR-005`: `"Solo puede cargar archivos de tipo .zip!!"`
  * `MSG-MAS-QBR-006`: `"Debe seleccionar un archivo para procesar data!!"`
  * `MSG-MAS-QBR-010`: `"No se guardó la evidencia, verificar."`
  * `MSG-GLO-ERR-006`: `"El archivo seleccionado supera el límite máximo permitido de 10 MB."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`fupArchivoEvidencia` (Cargador de Archivos):**
  * *Función Operativa:* Componente interactivo tipo "drag-and-drop" o botón de exploración para seleccionar el expediente comprimido.
  * *Evento / Acción Disparadora:* `change` o evento `drop`.
  * *Validación y Reglas Asociadas:* Valida en el cliente la extensión `.zip` o `.rar` (`MSG-MAS-QBR-005`) y el tamaño en bytes ($\le 10 \times 1024 \times 1024$ bytes). Si no cumple, resalta en rojo y bloquea `btnGuardarEvidencia`.
  * *Feedback Visual:* Ícono de carpeta/nube, nombre del archivo y barra de tamaño con estado de validez.
* **`btnGuardarEvidencia` (Botón de Acción):**
  * *Función Operativa:* Empaqueta el archivo en un objeto `FormData` y lo transmite mediante llamada multipart POST al backend.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Si el usuario presiona guardar sin archivo, dispara `MSG-MAS-QBR-006`.
  * *Feedback Visual:* Muestra spinner `spnCargaEvidencia` y texto "Subiendo a S3...". Al finalizar, cierra el modal y emite toast de éxito `MSG-MAS-SUC-039`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal compacto (500px) con área central para arrastrar y soltar archivos (dropzone).
* **Manejo de Estado Reactivo:** Control reactivo independiente `FormControl` que almacena el objeto `File`, asociado a validadores personalizados para MIME type y tamaño máximo.
* **Flujo de Interacción:**
  1. El gestor hace clic en el icono de regularización `icnAccionRegularizarEvi` en la grilla.
  2. Se abre `mdlRegularizarEvidencia` informando el Itemplan y motivo de quiebre.
  3. El usuario arrastra o selecciona su archivo `.zip`.
  4. Pulsa "Guardar"; el sistema transfiere el archivo a S3, actualiza la auditoría en base de datos y activa la bandera `flg_regu_evi_quiebre = 1`.
  5. La fila en la grilla se refresca y ahora muestra habilitado el icono de liberación de fondos `icnAccionLiberar`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-039 @smoke @happy_path
Escenario: Carga exitosa de expediente comprimido y regularización en S3
  Dado que una solicitud de certificación de la obra "26-0005544332" está detenida por quiebre documental (motivo 114)
  Y el analista autenticado abre el modal "mdlRegularizarEvidencia"
  Cuando selecciona un archivo válido "informe_pruebas_obra.zip" de tamaño 4.5 MB
  Y pulsa el botón "Guardar"
  Entonces el backend transfiere el archivo hacia el bucket seguro de AWS S3
  Y registra la URL de la evidencia en "siom_obra_evidencias"
  Y actualiza la bandera "flg_regu_evi_quiebre = 1" en el plan de obra
  Y cierra el modal mostrando el toast "MSG-MAS-SUC-039"
  Y habilita la acción de liberación presupuestal en la grilla

@HU-MAS-039 @negative @file_format
Escenario: Rechazo de archivo por formato no permitido
  Dado que el usuario intenta regularizar un quiebre documental
  Cuando selecciona un archivo con extensión no permitida como ".pdf" o ".exe"
  Entonces el sistema bloquea la carga de forma inmediata en el cliente
  Y muestra la alerta oficial "MSG-MAS-QBR-005" impidiendo la habilitación del botón guardar

@HU-MAS-039 @negative @file_size
Escenario: Rechazo de archivo por exceder el tamaño máximo de 10 MB
  Dado que el usuario selecciona un archivo comprimido ".zip" cuyo peso es de 14 MB
  Cuando el control evalúa el tamaño del archivo
  Entonces el sistema dispara la validación "RN-GLO-006"
  Y despliega la alerta "MSG-GLO-ERR-006" deshabilitando el envío al servidor

@HU-MAS-039 @alternative @cancel
Escenario: Cancelación de la carga de evidencias
  Dado que el usuario abrió el modal de evidencias y seleccionó un archivo
  Cuando pulsa "Cancelar"
  Entonces el modal se cierra sin realizar transferencias de red a AWS S3
```
