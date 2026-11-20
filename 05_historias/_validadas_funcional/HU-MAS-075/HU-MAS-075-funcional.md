# HU-MAS-075: Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP
## Especificación Funcional

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal de Requerimiento
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Abrir un diálogo modal interactivo para categorizar o actualizar la tipología operativa de margen de un elemento PEP 1 (especialmente para aquellos identificados en estado 'SIN TIPO'), seleccionando una categoría estandarizada del catálogo corporativo,
* **Para:** Clasificar de manera formal el ámbito y política de tolerancia de los elementos PEP según los lineamientos de auditoría financiera de Telefónica e Integratel, facilitando reportes segmentados y reglas de excepción diferenciadas.

### 1.2 Propósito Estratégico y Justificación de Negocio
En la gestión presupuestaria de proyectos de capitalización (CAPEX), no todos los elementos PEP 1 deben regirse bajo idénticos umbrales ni criterios de tolerancia. Proyectos estratégicos, obras por emergencia o despliegues con acuerdos contractuales específicos requieren directivas de control financiero diferenciadas.

La tipificación operativa de margen permite asociar a cada elemento PEP una categoría formal (`ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`). Esto asegura que el área financiera mantenga un control granular sobre las bolsas con holgura autorizada, facilitando auditorías periódicas y categorizaciones fidedignas en los reportes gerenciales de inversión.

---

## 2. Alcance Operativo y Bounded Context

### 2.1 Bounded Context y Dominio
* **Dominio Funcional:** Más Despliegue (`mas_despliegue`).
* **Subdominio / Bounded Context:** Administrativo / Presupuesto y Finanzas CAPEX (`presupuesto`).
* **Módulo Operativo:** Margen PEP y Saldos SAP (`margen_pep`).
* **Flujo Maestro:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP` (Margen PEP y Monitoreo de Saldos SAP).

### 2.2 Fronteras del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance (In Scope):**
  * Diálogo modal interactivo para selección de categoría operativa de margen.
  * Catálogo homologado de tipologías: `ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`.
  * Identificación clara de elementos que aún se encuentren en estado `SIN TIPO`.
  * Validación reactiva que exige una opción válida seleccionada antes de permitir el guardado.
  * Diálogo de confirmación explícita con el mensaje oficial `MSG-MAS-CNF-075`.
  * Notificación toast de éxito y actualización del badge visual en la consola de supervisión.
* **Fuera del Alcance (Out of Scope):**
  * Modificación del importe monetario del margen de maniobra (gobernado en `HU-MAS-074`).
  * Consulta general y paginación de la grilla de saldos (gobernado en `HU-MAS-073`).
  * Creación o baja lógica de elementos PEP (atendido en `HU-MAS-049` y `HU-MAS-052`).
  * Partidas de gasto operativo OPEX.

---

## 3. Desglose Exhaustivo de Componentes de Interfaz

### 3.1 Estándar de Controles UI
La interfaz adopta la nomenclatura canónica y controles estándar:

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa | Comportamiento y Validación |
| :--- | :--- | :---: | :--- | :--- |
| `mdlTipoMargenPep` | Diálogo Modal | **Sí** | Contenedor emergente para la clasificación del margen PEP. | Bloquea backdrop; cierre mediante Cancelar o tecla Escape. |
| `frmTipoMargenPep` | Formulario Reactivo | **Sí** | Gestiona los estados y validación de la selección de categoría. | Inválido hasta que el usuario elija una opción del catálogo. |
| `lblModalTipoPep1` | Etiqueta Informativa | **Sí** | Muestra el código del elemento PEP 1 en tipificación. | Formato destacado monospace (ej. `P-2026-001`). |
| `lblModalTipoActual` | Etiqueta Informativa | **Sí** | Muestra la categoría de margen actual (ej. `SIN TIPO`). | Texto informativo en gris o color secundario. |
| `cboModalTipoMargen` | Selector Desplegable | **Sí** | Permite elegir la nueva categoría de margen para el PEP. | Opciones homologadas (`ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`). |
| `dlgConfirmarTipoMargen` | Diálogo Confirmación | **Sí** | Solicita confirmación explícita antes de enviar la actualización. | Mensaje `MSG-MAS-CNF-075` con botones "Aceptar" y "Cancelar". |
| `btnGuardarTipoMargen` | Botón Principal | **Sí** | Inicia el proceso de confirmación y guardado. | Deshabilitado si no se ha seleccionado ninguna opción válida. |
| `btnCancelarTipoMargen` | Botón Secundario | **No** | Cierra el diálogo modal sin almacenar modificaciones. | Descarta cambios y restaura la pantalla previa. |
| `lblErrorTipoRequerido` | Etiqueta de Error | **No** | Informa error si no se selecciona ninguna tipología. | Texto rojo bajo el selector (`MSG-MAS-ERR-075`). |
| `spnGuardandoTipoMargen` | Indicador de Progreso | **No** | Informa el procesamiento de persistencia asíncrona. | Spinner visual sobre el botón Guardar durante la llamada remota. |
| `tstResultadoTipoMargen` | Notificación Toast | **No** | Despliega notificaciones de éxito o advertencias del sistema. | Toast temporal en la esquina superior derecha (`MSG-MAS-SUC-075`). |

---

## 4. Reglas de Negocio Oficiales y Mensajería del Sistema

### 4.1 Catálogo de Reglas de Negocio (SSOT)
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):**  
  La tipificación de margen aplica de forma exclusiva a elementos PEP 1 de inversión de capital. Queda prohibido aplicar tipologías sobre partidas de gasto corriente OPEX.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales y Categorización de Margen):**  
  La categoría asignada (`tipo`) define el perfil operativo y la tolerancia aceptable para autorizaciones de órdenes de compra en HubLean.
* **`RN-MAS-022` (Validación de Categoría de Margen Homologada):**  
  La tipología seleccionada debe corresponder obligatoriamente a una de las categorías válidas homologadas (`ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`). Cualquier otra opción es rechazada.
* **`RN-GLO-001` (Auditoría Inmutable de Transacciones):**  
  Toda actualización en el tipo de margen registra el timestamp del servidor y el usuario ejecutor obtenido del token JWT.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):**  
  Exige perfil autorizado (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`) con permisos explícitos de escritura presupuestal.

### 4.2 Mensajería Oficial del Sistema
* `MSG-MAS-SUC-075`: *"Categoría del margen PEP actualizada exitosamente a {tipo}."*  
  *Tipo:* Notificación Toast Verde (Éxito).
* `MSG-MAS-CNF-075`: *"¿Está seguro de asignar la categoría de margen {tipo} al elemento PEP {pep1}?"*  
  *Tipo:* Diálogo Modal de Confirmación.
* `MSG-MAS-MAR-001`: *"Su sesión ha caducado, actualizar la página."*  
  *Tipo:* Alerta de Sesión (Seguridad).
* `MSG-MAS-MAR-002`: *"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."*  
  *Tipo:* Alerta de Autorización (Seguridad).
* `MSG-MAS-MAR-004`: *"Error al actualizar la categoría del margen PEP."*  
  *Tipo:* Notificación de Error Interno.
* `MSG-MAS-ERR-075`: *"Debe seleccionar una categoría de margen válida."*  
  *Tipo:* Alerta de Validación de Selección.

---

## 5. Flujo Operativo y Navegación Paso a Paso

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Disparo y Carga del Modal"]
        A(["🟢 Clic en Icono Tipo Margen (HU-MAS-073)"]) --> B{"❓ ¿Usuario con Scope Write?"}
        B -- "No" --> C["🔴 Error MSG-MAS-MAR-002"]
        B -- "Sí" --> D["Cargar Modal mdlTipoMargenPep"]
        D --> E["Exhibir PEP1 y Categoría Actual"]
    end

    subgraph Paso2 ["Paso 2: Selección y Validación"]
        E --> F["Seleccionar Nueva Categoría en cboModalTipoMargen"]
        F --> G{"❓ ¿Selección Válida?"}
        G -- "No" --> H["⚠️ Alerta MSG-MAS-ERR-075 y Bloquear Botón"]
        H --> F
        G -- "Sí" --> I["Habilitar Botón Guardar"]
    end

    subgraph Paso3 ["Paso 3: Confirmación y Persistencia"]
        I --> J["Clic en Guardar (btnGuardarTipoMargen)"]
        J --> K{"❓ ¿Confirmar en dlgConfirmarTipoMargen?"}
        K -- "No" --> L["Retornar al Modal"]
        L --> F
        K -- "Sí" --> M["Persistir Nueva Categoría en Servidor"]
        M --> N["✅ Emitir Toast MSG-MAS-SUC-075"]
        N --> O["Cerrar Modal y Actualizar Grilla HU-MAS-073"]
    end

    O --> P(["🔴 Fin: Categoría Actualizada"])
```

---

## 6. Casos de Uso y Matriz de Interacciones

### 6.1 Matriz de Casos de Uso
| Caso de Uso | Disparador | Actores | Flujo Principal | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01: Apertura de Modal de Tipificación** | Clic en icono de tipo en una fila de `HU-MAS-073`. | Analista GETEC / Supervisor Finanzas | Validación de privilegios y despliegue del modal con datos del PEP. | Modal emergente visible con el PEP y su tipología actual. |
| **CU-02: Tipificación Inicial (De 'SIN TIPO' a 'ESTÁNDAR')** | Selección de opción y clic en Guardar. | Analista GETEC / Supervisor Finanzas | Validación de catálogo y confirmación explícita. | Badge azul `ESTÁNDAR` reflejado en la grilla principal. |
| **CU-03: Reclasificación a Excepción** | Cambio a `EXCEPCIÓN` y confirmación. | Analista GETEC / Supervisor Finanzas | Actualización atómica en el servidor. | Badge ámbar `EXCEPCIÓN` desplegado con éxito. |
| **CU-04: Intento de Envío Sin Selección** | Envío de formulario sin opción seleccionada. | Analista GETEC / Supervisor Finanzas | Detección de campo requerido vacío. | Alerta `MSG-MAS-ERR-075` y botón Guardar bloqueado. |
| **CU-05: Cancelación de Operación** | Clic en Cancelar o tecla Escape. | Analista GETEC / Supervisor Finanzas | Cierre del diálogo modal sin guardar. | Catálogo intacto sin modificaciones en base de datos. |

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-MAS-075 @smoke @happy_path
Escenario: Asignación exitosa de categoría de margen a elemento PEP 1
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y permisos de escritura está autenticado
  Y abrió el modal "mdlTipoMargenPep" para el PEP "P-2026-001" en estado "SIN TIPO"
  Cuando selecciona la categoría "ESTÁNDAR" en "cboModalTipoMargen"
  Y presiona el botón "btnGuardarTipoMargen"
  Y confirma la acción en el diálogo "dlgConfirmarTipoMargen"
  Entonces el sistema valida la tipología seleccionada
  Y persiste la categoría en el sistema
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-075"
  Y la consola principal actualiza la columna TIPO mostrando el badge "ESTÁNDAR"

@HU-MAS-075 @happy_path @update
Escenario: Reclasificación de tipología de margen existente
  Dado que un elemento PEP cuenta con la categoría "ESTÁNDAR"
  Cuando el analista abre el modal, selecciona la tipología "EXCEPCIÓN" y confirma el formulario
  Entonces el sistema actualiza la clasificación
  Y despliega la confirmación oficial "MSG-MAS-SUC-075"
  Y la grilla refleja el nuevo badge en color ámbar

@HU-MAS-075 @negative @validation
Escenario: Bloqueo de confirmación sin selección de categoría
  Dado que el analista tiene abierto el modal "mdlTipoMargenPep"
  Cuando no selecciona ninguna tipología del desplegable o deja la selección vacía
  Entonces el formulario permanece en estado inválido
  Y muestra el mensaje reactivo "lblErrorTipoRequerido" con el texto oficial "MSG-MAS-ERR-075"
  Y el botón "btnGuardarTipoMargen" permanece deshabilitado

@HU-MAS-075 @alternative @cancel
Escenario: Cancelación voluntaria de la tipificación de margen
  Dado que el analista seleccionó una nueva tipología en el modal
  Cuando hace clic en el botón "btnCancelarTipoMargen" o presiona la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y la categoría previa se mantiene sin cambios en el sistema
```

---

## 8. Matriz de Trazabilidad y Dependencias

| Elemento Origen | Identificador | Relación Funcional | Impacto |
| :--- | :--- | :--- | :--- |
| **Épica Padre** | `HL-134` | Marco institucional de mantenimiento presupuestal. | Agrupación estratégica. |
| **Historia Antecesora** | `HU-MAS-073` | Consola de Consulta y Supervisión de Saldos SAP por PEP. | Provee la grilla contenedora y el disparador de tipificación. |
| **Historia Hermana** | `HU-MAS-074` | Asignación y Ajuste de Margen de Maniobra por PEP. | Comparte el módulo de gestión de márgenes de maniobra. |
| **Regla de Negocio** | `RN-MAS-013` | Gobernanza de Bolsas y Categorización de Margen. | Rige las políticas de tolerancia financiera según tipología. |

---

## 9. Supuestos de Negocio y Precondiciones

1. **Preexistencia de Bolsa:** El elemento PEP 1 debe existir previamente en el catálogo de bolsas presupuestales de Más Despliegue.
2. **Catálogo Cerrado:** Las opciones de tipificación corresponden estrictamente a las cuatro categorías autorizadas por Finanzas.
3. **Auditoría Financiera:** Cada reclasificación debe ser debidamente fundamentada por el analista responsable ante revisiones de control interno.

---

## 10. Criterios de Calidad y Definición de Terminado (DoD Funcional)

* [x] Redacción 100% orientada al negocio, sin mención a tablas físicas, código SQL, JPA o DDL.
* [x] Controles UI estandarizados con nomenclatura canónica (`mdl`, `frm`, `lbl`, `cbo`, `btn`, `dlg`, `spn`, `tst`).
* [x] Escenarios BDD Gherkin que contemplan flujos felices, reclasificaciones, validaciones de selección vacía y cancelaciones.
* [x] Trazabilidad bidireccional formal con la consola de supervisión `HU-MAS-073`.
* [x] Resguardo estricto del dominio Más Despliegue (`mas_despliegue`).

