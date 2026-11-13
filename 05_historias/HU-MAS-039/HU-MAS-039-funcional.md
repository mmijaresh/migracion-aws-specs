---
id: HU-MAS-039
title: "Especificación Funcional: Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-039 -- Especificación Funcional: Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Auditores Técnicos (TDP / GETEC / Contratistas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\rightarrow$ `/reguEviQuiebrePinMasDespliegue`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso de subsanación documental y carga interactiva de sustentos probatorios para solicitudes de certificación de **Orden de Compra CAPEX** retenidas en la Bandeja de Quiebres por incumplimiento de evidencias técnicas o fotográficas (motivo 103 *"Sin Evidencias Fotográficas"* y motivo 114 *"Regularización de Evidencias"*). Permite a los Analistas de GETEC y Gestores de Integratel seleccionar la obra observada, adjuntar el paquete digital de pruebas en formato comprimido (`.zip` o `.rar`, de hasta 10 MB conforme a `RN-GLO-006`) y transferirlo al repositorio cloud institucional. Al completarse la carga, se levanta la observación documental y se habilita la solicitud para su posterior liberación presupuestal (`RN-MAS-004`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista de GETEC o Gestor de Integratel (`ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`).
* **Quiero:** Seleccionar una solicitud de certificación detenida por quiebre documental (motivos 103 o 114) y cargar el paquete comprimido con el informe fotográfico y técnico de pruebas para transferirlo de forma segura al repositorio en la nube.
* **Para:** Subsanar el incumplimiento probatorio del expediente técnico de la obra (`RN-MAS-004`), registrar la trazabilidad documental inmutable (`RN-GLO-001`) y habilitar la solicitud para su posterior liberación financiera y pago a empresas colaboradoras (`RN-GLO-002`, `RN-GLO-006`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista GETEC** | `ROLE_ANALISTA_GETEC` | Revisión de requisitos documentales, apertura del modal de regularización y validación del expediente cargado. |
| **Gestor Integratel** | `ROLE_GESTOR_INTEGRATEL` | Carga operativa de expedientes fotográficos y protocolos técnicos subsanados por las contratas. |
| **Supervisor Financiero** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Supervisión de auditorías documentales y visado de liquidaciones regularizadas. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y autenticada con permisos de regularización de evidencias en la Bandeja de Quiebres CAPEX.
2. La solicitud seleccionada debe encontrarse en estado de quiebre activo y registrar un motivo de excepción documental (motivo 103 o 114).

### 3.2 Disparadores
* El usuario hace clic sobre el icono de regularización documental `icnAccionRegularizarEvi` en la fila de una solicitud observada dentro de la grilla de quiebres CAPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Regularización"]
        start_node(["🟢 Inicio: Clic en icnAccionRegularizarEvi"]) --> open_modal["🪟 Abrir Diálogo Modal mdlRegularizarEvidencia"]
        open_modal --> show_summary["📋 Mostrar Detalle: Obra, Solicitud y Motivo de Quiebre"]
    end

    subgraph S2 ["2. Selección y Validación de Archivo"]
        show_summary --> select_file["📁 Usuario selecciona archivo en fupArchivoEvidencia"]
        select_file --> check_ext{"¿Extensión .zip o .rar?"}
        check_ext -- "No" --> err_ext["⚠️ Alerta: 'Solo puede cargar archivos de tipo .zip!!'"]
        check_ext -- "Sí" --> check_size{"¿Tamaño <= 10 MB (RN-GLO-006)?"}
        check_size -- "No" --> err_size["⚠️ Alerta: 'Supera el límite máximo de 10 MB'"]
        check_size -- "Sí" --> enable_save["✅ Habilitar Botón btnGuardarEvidencia"]
    end

    subgraph S3 ["3. Transferencia y Desbloqueo"]
        enable_save --> click_save["👆 Clic en btnGuardarEvidencia"]
        click_save --> show_spn["⏳ Activar Indicador de Carga spnCargaEvidencia"]
        show_spn --> transfer_cloud["☁️ Transferir Archivo al Repositorio Cloud"]
        transfer_cloud --> update_status["📝 Registrar Evidencia y Marcar Condición de Regularizada"]
        update_status --> audit_log["🔒 Registrar Traza Inmutable de Auditoría"]
        audit_log --> show_toast["🔔 Mostrar Notificación: Regularización Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Grilla y Habilitar Acción de Liberar"]
        refresh_grid --> end_node(["🔴 Fin: Expediente Regularizado"])
        err_ext --> select_file
        err_size --> select_file
    end
```

---

## 5. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Selección de Solicitud y Apertura de Modal
* **Acción:** En la bandeja de quiebres CAPEX, el operador localiza una solicitud de certificación que presente el icono `icnAccionRegularizarEvi` habilitado (motivos 103 o 114) y pulsa sobre él.
* **Comportamiento UI:** Se despliega el diálogo modal interactivo `mdlRegularizarEvidencia`. El encabezado presenta los datos de la obra (`lblDetalleObraEvidencia`), incluyendo código de obra (Itemplan), código de solicitud y descripción del motivo de quiebre.

### Paso 2: Selección y Validación Reactiva del Expediente
* **Acción:** El usuario utiliza el componente de carga `fupArchivoEvidencia` (mediante botón de exploración o arrastrar y soltar) para adjuntar el paquete de pruebas.
* **Validaciones Inmediatas en Interfaz:**
  1. **Validación de Extensión (`RN-GLO-006`):** Solo se admiten archivos con terminación `.zip` o `.rar`. Ante cualquier otra extensión, se bloquea la acción con el mensaje: *"Solo puede cargar archivos de tipo .zip!!"* (`MSG-MAS-QBR-005`).
  2. **Validación de Tamaño (`RN-GLO-006`):** El peso máximo individual del archivo comprimido no debe superar los **10 MB**. Si se rebasa, el sistema despliega: *"El archivo seleccionado supera el límite máximo permitido de 10 MB."* (`MSG-GLO-ERR-006`) y resalta el control en color de advertencia.
* **Estado de Confirmación:** Si el archivo es válido, se presenta su nombre y tamaño en `lblNombreArchivoSeleccionado` y se habilita el botón `btnGuardarEvidencia`.

### Paso 3: Transferencia al Almacenamiento Cloud y Habilitación Operativa
* **Acción:** El operador pulsa `btnGuardarEvidencia`.
* **Procesamiento del Sistema:**
  1. Se activa el indicador de progreso `spnCargaEvidencia` con el mensaje informativo de subida.
  2. El archivo se transfiere de forma segura al repositorio cloud institucional bajo el prefijo unívoco de la obra (`RN-MAS-026`).
  3. Se registra el expediente en el catálogo documental y se activa la marca de evidencia regularizada.
  4. Se muestra la notificación flotante: *"El archivo de evidencias para la obra {itemplan} fue transferido y regularizado exitosamente."* (`MSG-MAS-SUC-039`).
  5. El modal se cierra automáticamente y la grilla se refresca: la fila ahora exhibe habilitado el icono de liberación de fondos `icnAccionLiberar` para completar el ciclo de certificación.

---

## 6. Catálogo de Componentes de Interfaz

| Identificador Componente | Tipo de Control | Ubicación / Contexto | Descripción Funcional y Comportamiento |
|---|---|---|---|
| `mdlRegularizarEvidencia` | Diálogo Modal Emergente | Capa modal (overlay) | Contenedor principal para la carga y validación de evidencias. |
| `lblTituloModalEvidencia` | Etiqueta de encabezado | Cabecera del diálogo | Muestra: *"Regularizar Evidencias de Quiebre CAPEX"*. |
| `lblDetalleObraEvidencia` | Etiqueta informativa | Cuerpo del diálogo | Despliega Itemplan, código de solicitud y motivo de quiebre documental. |
| `fupArchivoEvidencia` | Cargador de archivos (Dropzone) | Cuerpo del diálogo | Control drag-and-drop y explorador con filtro `.zip, .rar` y límite 10 MB. |
| `lblNombreArchivoSeleccionado` | Etiqueta de feedback | Bajo `fupArchivoEvidencia` | Muestra el nombre y tamaño formateado del archivo adjunto. |
| `btnGuardarEvidencia` | Botón primario de acción | Pie del diálogo | Dispara la subida y persistencia. Muestra spinner durante el envío. |
| `btnCancelarEvidencia` | Botón secundario de descarte | Pie del diálogo | Cierra el modal sin transferir datos. |
| `spnCargaEvidencia` | Indicador de progreso | Botón de acción | Visible durante la transferencia del archivo. |

---

## 7. Matriz de Mensajes y Notificaciones al Usuario

| Código de Mensaje | Evento Disparador | Tipo de Mensaje | Texto Literal Desplegado en Interfaz |
|---|---|---|---|
| `MSG-MAS-SUC-039` | Carga y transferencia exitosa del paquete de evidencias | Éxito (Verde) | *"El archivo de evidencias para la obra {itemplan} fue transferido y regularizado exitosamente."* |
| `MSG-MAS-QBR-005` | Selección de archivo con formato no permitido | Validación (Ámbar) | *"Solo puede cargar archivos de tipo .zip!!"* |
| `MSG-MAS-QBR-006` | Intento de presionar guardar sin haber adjuntado archivo | Validación (Ámbar) | *"Debe seleccionar un archivo para procesar data!!"* |
| `MSG-GLO-ERR-006` | Archivo supera el límite de tamaño permitido | Validación (Ámbar) | *"El archivo seleccionado supera el límite máximo permitido de 10 MB."* |
| `MSG-MAS-QBR-010` | Error en la persistencia o transferencia de la evidencia | Error (Rojo) | *"No se guardó la evidencia, verificar."* |

---

## 8. Reglas de Negocio Funcionales Vinculadas

* **`RN-MAS-004` (Requisitos Integrales de Liquidación de Obra):** Exige respaldo documental y fotográfico verificado para autorizar certificaciones de obra.
* **`RN-MAS-010` (Imputación Condicional y Excluyente OPEX vs CAPEX):** Aplica exclusivamente a expedientes de inversión CAPEX en proyectos de despliegue.
* **`RN-MAS-026` (Estándar de Almacenamiento y Nomenclatura):** El archivo se cataloga en la estructura segura de almacenamiento vinculada unívocamente al Itemplan.
* **`RN-GLO-006` (Estándar de Archivos y Límites de Carga):** Formatos estrictos `.zip` o `.rar` y tamaño máximo no superior a **10 MB**.
* **`RN-GLO-001` y `RN-GLO-002`:** Integridad en el ciclo de vida del Itemplan y control de seguridad RBAC/JWT.

---

## 9. Escenarios de Aceptación BDD (Gherkin)

### Escenario 1: Carga Exitosa de Expediente Comprimido (Happy Path)
* **Dado que** la solicitud de certificación de la obra `"2601004589"` está detenida por quiebre documental (motivo 114),
* **Y** el analista abre el modal `mdlRegularizarEvidencia`,
* **Cuando** selecciona un archivo válido `"informe_pruebas_obra.zip"` de tamaño 4.5 MB,
* **Y** presiona el botón `btnGuardarEvidencia`,
* **Entonces** el sistema transfiere el archivo al repositorio cloud,
* **Y** actualiza la condición de la obra a evidencia regularizada,
* **Y** muestra la notificación oficial `MSG-MAS-SUC-039`: *"El archivo de evidencias para la obra 2601004589 fue transferido y regularizado exitosamente."*,
* **Y** habilita la acción de liberación presupuestal `icnAccionLiberar` en la fila correspondiente.

### Escenario 2: Rechazo por Extensión No Permitida
* **Dado que** el usuario intenta regularizar el quiebre documental,
* **Cuando** selecciona un archivo con extensión `.pdf` o `.docx`,
* **Entonces** el sistema bloquea inmediatamente la selección en el cliente,
* **Y** muestra el mensaje `MSG-MAS-QBR-005`: *"Solo puede cargar archivos de tipo .zip!!"*,
* **Y** mantiene deshabilitado el botón `btnGuardarEvidencia`.

### Escenario 3: Rechazo por Exceder 10 MB de Peso
* **Dado que** el operador selecciona un archivo `.zip` cuyo tamaño es de 14 MB,
* **Cuando** el control reactivo evalúa el peso del archivo,
* **Entonces** el sistema aplica la regla `RN-GLO-006`,
* **Y** despliega la alerta `MSG-GLO-ERR-006`: *"El archivo seleccionado supera el límite máximo permitido de 10 MB."*.

---

## 10. Consideraciones de Usabilidad y Accesibilidad

1. **Área Dropzone Intuitiva:** El componente de carga permite arrastrar y soltar el archivo directamente desde el explorador del sistema operativo o hacer clic para abrir la ventana de diálogo local.
2. **Pre-validación en Cliente:** La verificación de extensión y tamaño se ejecuta de forma síncrona en el navegador antes de iniciar cualquier transferencia de red, evitando consumos innecesarios de ancho de banda.
3. **Indicador de Progreso Visual:** Durante la subida a la nube, se despliega una barra de progreso porcentual y un spinner animado para dar certeza del avance de la transferencia.
4. **Cierre Seguro:** Se soporta cancelación rápida mediante tecla `Escape` o botón cancelar, limpiando la memoria del archivo seleccionado.

