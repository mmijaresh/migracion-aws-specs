---
id: "HU-MAS-070-funcional"
code: "HU-MAS-070"
title: "Especificación Funcional: Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad"
status: Validado_Funcional
last_updated: "2026-11-19"
version: "1.0.0"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
author: "Carlos Alvarado"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
---

# HU-MAS-070: Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad

> **Documento:** Especificación Funcional de Detalle  
> **Sistema Destino:** Plan Obra 2.1 / HubLean / Más Despliegue  
> **Módulo:** Administrativo / Presupuesto y Finanzas OPEX  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md`)  

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal (Como / Quiero / Para)
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Disponer de un diálogo modal interactivo para ingresar y registrar una nueva denominación de Línea OPEX vinculada a una fase anual operativa, validando previamente que no exista duplicidad para dicha fase,
* **Para:** Ampliar el catálogo maestro de líneas de gasto operativo corriente corporativo en Más Despliegue, habilitando nuevos conceptos para la posterior parametrización de presupuestos anuales, subproyectos móviles y partidas contractuales de empresas colaboradoras (`RN-MAS-022`).

### 1.2 Justificación de Negocio
A medida que evolucionan las necesidades operativas de la red móvil y surgen nuevos proyectos técnicos (como adecuaciones energéticas, mantenimiento de fibra o seguridad física de estaciones), es indispensable incorporar nuevos rubros de gasto en el catálogo maestro. El registro unitario interactivo ofrece un mecanismo intuitivo y asistido que previene errores humanos y garantiza que no se creen duplicados con variaciones de mayúsculas o espacios accidentales.

---

## 2. Alcance Operativo y Contexto de Uso

### 2.1 Contexto de Uso Operativo
1. **Punto de Entrada:** El analista financiero se encuentra en la consola principal de Líneas OPEX (`HU-MAS-069`) y presiona el botón principal *+ Agregar Línea OPEX* (`btnAbrirModalAddLineaOpex`).
2. **Interacción en el Modal:**
   - Se abre el diálogo modal `mdlAddLineaOpex` bloqueando el fondo.
   - El usuario escribe la denominación en `txtDescripcionLineaOpex`. El sistema recorta espacios iniciales y finales y evalúa la longitud en tiempo real (mínimo 3, máximo 100 caracteres).
   - Selecciona la fase anual en `cboFaseLineaOpex`.
   - Al pulsar *Guardar Línea OPEX* (`btnGuardarLineaOpex`), se despliega el diálogo de confirmación `dlgConfirmarRegistroLineaOpex` con el mensaje oficial `MSG-MAS-CNF-070`.
   - Tras confirmar, el sistema evalúa la unicidad. Si es válida, persiste la línea con estado activo y emite la notificación `MSG-MAS-SUC-070`.
3. **Punto de Salida:** El modal se cierra automáticamente y la grilla de la consola principal se recarga mostrando la nueva línea dada de alta.

### 2.2 Delimitación del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance:**
  - Apertura de diálogo modal interactivo y foco inicial en el campo de descripción.
  - Validación en caliente de longitud (3 a 100 caracteres) y caracteres permitidos.
  - Selección de fase anual mediante desplegable poblado con fases vigentes.
  - Control de unicidad estricto e insensible a mayúsculas/minúsculas para la fase elegida (`RN-MAS-022`).
  - Diálogo de confirmación interactivo antes de consolidar el alta.
  - Recarga automática de la consola principal tras el registro exitoso.
* 🚫 **Fuera del Alcance:**
  - Modificación de la descripción de una línea ya creada (proceso restringido por trazabilidad contable).
  - Asignación de montos monetarios o techos presupuestales (cubierto en `HU-MAS-066`).
  - Creación de combinatorias contables CECO/Cuenta (cubierto en `HU-MAS-059`).
  - Gestión de partidas de inversión CAPEX.

---

## 3. Matriz de Componentes de Interfaz y Comportamiento UI

> Todos los identificadores de control se adhieren a la nomenclatura canónica de prefijos (`mdl`, `frm`, `txt`, `cbo`, `btn`, `lbl`, `spn`, `tst`, `dlg`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
| :--- | :---: | :---: | :--- | :--- |
| `mdlAddLineaOpex` | Modal Dialog | **Sí** | Contenedor emergente del formulario de registro. | Centrado con backdrop bloqueante; tecla Escape o botón Cancelar lo cierran. |
| `frmAddLineaOpex` | Formulario Reactivo | **Sí** | Gestiona el estado de validación de los campos de entrada. | Se mantiene inválido hasta cumplir con descripción válida y fase seleccionada. |
| `txtDescripcionLineaOpex` | Cuadro de Texto | **Sí** | Captura la denominación descriptiva de la línea. Eventos `input`, `blur`. | Longitud entre 3 y 100 caracteres, trim automático. Mensaje de error reactivo si es inválido. |
| `cboFaseLineaOpex` | Selector Desplegable | **Sí** | Selecciona la fase operativa vinculada. Evento `selectionChange`. | Muestra fases activas y próximas; campo mandatorio. |
| `btnGuardarLineaOpex` | Botón Primario | **Sí** | Abre diálogo de confirmación y procesa el alta. Evento `onClick`. | Deshabilitado si el formulario es inválido o durante el guardado asíncrono. |
| `btnCancelarLineaOpex` | Botón Secundario | **No** | Cierra el modal sin guardar cambios. Evento `onClick`. | Cierra el diálogo y restablece el formulario a sus valores iniciales. |
| `dlgConfirmarRegistroLineaOpex` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita del usuario. | Mensaje `MSG-MAS-CNF-070` con opciones Aceptar y Cancelar. |
| `lblErrorDescripcionInvalida` | Etiqueta de Error | **No** | Muestra mensaje si la descripción no cumple la longitud. | Texto rojo bajo el campo: `"La descripción es obligatoria y debe tener entre 3 y 100 caracteres."` |
| `lblErrorFaseRequerida` | Etiqueta de Error | **No** | Muestra mensaje si no se selecciona fase. | Texto rojo bajo el selector desplegable. |
| `lblErrorDuplicidad` | Banner de Alerta | **No** | Alerta en el modal ante colisión de nombre y fase. | Banner rojo en cabecera del modal: `MSG-MAS-LIN-004`. Mantiene el modal abierto. |
| `spnGuardandoLineaOpex` | Indicador de Carga | **No** | Visualiza el estado de procesamiento en base de datos. | Spinner sobre el botón de guardado bloqueando acciones concurrentes. |
| `tstResultadoLineaOpex` | Notificación Toast | **No** | Feedback de confirmación en la esquina superior derecha. | Notificación emergente verde con texto `MSG-MAS-SUC-070`. |

---

## 4. Reglas de Negocio Oficiales y Mensajería de Error

### 4.1 Catálogo Oficial de Reglas Aplicables

1. **`RN-MAS-010` — Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:**
   - La nueva línea se tipifica exclusivamente como gasto operativo corriente. No se vincula a proyectos de capitalización ni elementos PEP.
2. **`RN-MAS-022` — Validación de Unicidad por Fase en Líneas OPEX:**
   - Se evalúa la unicidad sobre la tupla normalizada $\text{UPPER}(\text{TRIM}(\text{descripcion}))$ y la fase anual elegida. Si ya existe un registro con idéntica descripción para dicho año, el sistema deniega el registro con alerta `MSG-MAS-LIN-004`.
3. **`RN-GLO-001` — Auditoría Inmutable y Registro de Trazabilidad:**
   - Toda línea creada almacena de forma inalterable el identificador del usuario creador autenticado (`id_usuario_registro`), fecha/hora UTC del servidor y estado `1: ACTIVO`.
4. **`RN-GLO-002` — Prerrequisito de Autenticación y Rol Activo:**
   - Requiere sesión activa y roles autorizados (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`) con scope `mas_despliegue:presupuesto:linea_opex:create`.

### 4.2 Matriz de Mensajería Oficial (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Comportamiento en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-SUC-070` | Éxito | *"Línea OPEX registrada exitosamente."* | Toast verde en pantalla principal. Cierra el modal y refresca la grilla. |
| `MSG-MAS-CNF-070` | Confirmación | *"¿Está seguro de registrar la nueva Línea OPEX {descripcion} para la fase {fase}?"* | Diálogo emergente interactivo previo a la persistencia. |
| `MSG-MAS-LIN-004` | Error Negocio | *"La Línea OPEX ingresada ya se encuentra registrada para la fase seleccionada."* | Banner rojo en cabecera del modal. Permite corregir sin perder datos. |
| `MSG-MAS-ERR-070` | Validación | *"La descripción de la Línea OPEX es obligatoria y debe tener entre 3 y 100 caracteres."* | Mensaje de validación reactivo bajo el campo de texto. |
| `MSG-MAS-LIN-001` | Error Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Bloqueo de modal y redirección automática al login. |
| `MSG-MAS-LIN-002` | Error Permisos | *"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX."* | Alerta de bloqueo y retorno a la consola previa. |

---

## 5. Flujo Operativo y Diagrama de Navegación de Usuario

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inicialización"]
        start_node(["🟢 Inicio: Clic en + Agregar Línea OPEX"]) --> check_auth{"❓ ¿Sesión Activa y Scope create?"}
        check_auth -- "No" --> show_err_auth["🔴 Alerta MSG-MAS-LIN-001 / LIN-002"]
        show_err_auth --> close_or_redirect["🚪 Redirigir a Login"]
        check_auth -- "Sí" --> open_modal["📋 Desplegar Modal: mdlAddLineaOpex con foco en txtDescripcionLineaOpex"]
    end

    subgraph S2 ["2. Diligenciamiento y Validación Reactiva"]
        open_modal --> user_inputs["📝 Ingresar descripción y seleccionar fase anual"]
        user_inputs --> val_client{"❓ ¿Longitud 3-100 caracteres y fase seleccionada?"}
        val_client -- "No" --> show_val_err["⚠️ Mostrar error MSG-MAS-ERR-070 y deshabilitar btnGuardar"]
        show_val_err --> user_inputs
        val_client -- "Sí" --> enable_save["✅ Habilitar botón btnGuardarLineaOpex"]
    end

    subgraph S3 ["3. Confirmación y Validación de Unicidad"]
        enable_save --> click_save["👆 Clic en btnGuardarLineaOpex"]
        click_save --> show_confirm["❓ Diálogo MSG-MAS-CNF-070: Confirmar registro"]
        show_confirm -- "Cancela" --> open_modal
        show_confirm -- "Acepta" --> check_backend_uniq{"❓ ¿Existe otra línea con igual descripción y fase?"}
        check_backend_uniq -- "Sí (Colisión 409)" --> show_err_dup["🔴 Alerta MSG-MAS-LIN-004: Línea duplicada para la fase"]
        show_err_dup --> open_modal
        check_backend_uniq -- "No (Única)" --> persist_linea["⚙️ Backend: Insertar en lineaopex con estado ACTIVO"]
    end

    subgraph S4 ["4. Cierre y Actualización"]
        persist_linea --> close_modal_success["🚪 Cerrar modal mdlAddLineaOpex"]
        close_modal_success --> show_toast_success["🎉 Desplegar Toast MSG-MAS-SUC-070"]
        show_toast_success --> reload_grid["🔄 Actualizar grilla de Líneas OPEX (HU-MAS-069)"]
        reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
    end
```

---

## 6. Prototipos de Pantalla y Estados de Interfaz To-Be

### 6.1 Estado Inicial del Modal (`mdlAddLineaOpex`)
* **Cabecera:** Icono de carpeta de presupuesto, título *"Agregar Nueva Línea OPEX"* y botón de cierre en equina superior derecha.
* **Cuerpo:**
  - Campo de texto `txtDescripcionLineaOpex` con placeholder *"Ej. MANTENIMIENTO PREVENTIVO CLIMATIZACION"*, foco activo y contador de caracteres `(0/100)`.
  - Selector desplegable `cboFaseLineaOpex` con placeholder *"Seleccione la fase anual..."* y lista con años `2024`, `2025`, `2026`, `2027`.
* **Pie del Modal:** Botón *"Cancelar"* habilitado y botón *"Guardar Línea OPEX"* deshabilitado en gris.

### 6.2 Estado de Validación en Caliente
* Si el usuario escribe 2 letras y sale del campo: borde rojo reactivo y texto en color carmesí: `"La descripción es obligatoria y debe tener entre 3 y 100 caracteres."` (`MSG-MAS-ERR-070`).
* Al completar 3 o más caracteres y seleccionar una fase: los bordes se tornan verdes y el botón *"Guardar Línea OPEX"* pasa a estado activo azul.

### 6.3 Estado de Error por Duplicidad
* Si el backend responde HTTP 409: aparece un banner rojo en la parte superior del formulario con icono de advertencia y el texto `"La Línea OPEX ingresada ya se encuentra registrada para la fase seleccionada."` (`MSG-MAS-LIN-004`). Los datos ingresados se preservan para que el usuario pueda modificarlos.

---

## 7. Casos de Uso y Escenarios Operativos Detallados

### 7.1 Caso de Uso CU-01: Alta Exitosa de Nueva Línea Operativa (Happy Path)
* **Actor:** Analista GETEC.
* **Precondición:** Se aprobó la creación de un nuevo rubro de soporte técnico para el año 2026.
* **Flujo:**
  1. El analista pulsa *+ Agregar Línea OPEX* en la consola principal.
  2. Escribe *"SOPORTE Y ADECUACIONES ELECTRICAS"* en la descripción.
  3. Selecciona la fase *"2026"*.
  4. Pulsa *Guardar Línea OPEX*.
  5. Confirma en el diálogo interactivo `MSG-MAS-CNF-070`.
  6. El sistema valida la unicidad, persiste la línea con estado activo y cierra el modal.
  7. La pantalla principal muestra el toast `MSG-MAS-SUC-070` y la grilla refleja la nueva línea en primera posición.

### 7.2 Caso de Uso CU-02: Detección y Rechazo de Línea Duplicada
* **Actor:** Supervisor Financiero.
* **Escenario:** El supervisor intenta dar de alta *"Energía y Clima Lima"* para la fase 2026, existiendo previamente *"ENERGIA Y CLIMA LIMA"* para dicho año.
* **Flujo:**
  1. Diligencia los datos y pulsa guardar.
  2. Confirma en el diálogo.
  3. El sistema normaliza a mayúsculas y detecta la coincidencia exacta.
  4. Responde con código de conflicto y despliega la alerta `MSG-MAS-LIN-004`.
  5. El modal se mantiene abierto y permite al supervisor ajustar la denominación a *"ENERGIA Y CLIMA NORTE"*.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-070 @smoke @happy_path
Escenario: Registro exitoso de nueva Línea OPEX Base con confirmación
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex:create" está autenticado
  Y abrió el modal "mdlAddLineaOpex" desde la consola de consulta
  Cuando ingresa "MANTENIMIENTO PREVENTIVO ENLACES" en "txtDescripcionLineaOpex"
  Y selecciona la fase "2026" en "cboFaseLineaOpex"
  Y presiona el botón "btnGuardarLineaOpex"
  Entonces el sistema despliega el diálogo de confirmación "dlgConfirmarRegistroLineaOpex" con el mensaje "MSG-MAS-CNF-070"
  Cuando el usuario confirma la acción
  Entonces el sistema valida la no duplicidad de la línea para la fase 2026
  Y persiste el registro en la entidad "lineaopex" con estado ACTIVO
  Y cierra el modal "mdlAddLineaOpex"
  Y despliega la notificación toast de éxito "MSG-MAS-SUC-070"
  Y actualiza la grilla "tblLineasOpex" reflejando la nueva línea registrada

@HU-MAS-070 @negative @business_rule
Escenario: Bloqueo de registro por duplicidad de Línea OPEX en la misma fase
  Dado que ya existe una línea OPEX con denominación "ENERGIA Y CLIMATIZACION" registrada para la fase "2026"
  Cuando el usuario intenta registrar una nueva línea con la descripción "Energía y Climatización" para la fase "2026"
  Y confirma el registro en el diálogo
  Entonces el sistema detecta la colisión de unicidad según la regla "RN-MAS-022"
  Y rechaza la transacción respondiendo con código HTTP 409 Conflict
  Y despliega en el modal la alerta "lblErrorDuplicidad" con el mensaje oficial "MSG-MAS-LIN-004"
  Y mantiene el modal abierto con los datos ingresados para que el usuario pueda corregirlos

@HU-MAS-070 @negative @validation
Escenario: Validación de campos obligatorios y longitud mínima de descripción
  Dado que el usuario tiene abierto el modal "mdlAddLineaOpex"
  Cuando ingresa únicamente 2 caracteres en "txtDescripcionLineaOpex" o deja el campo vacío
  Entonces el formulario "frmAddLineaOpex" permanece en estado inválido
  Y muestra la alerta reactiva "lblErrorDescripcionInvalida" con el mensaje oficial "MSG-MAS-ERR-070"
  Y el botón "btnGuardarLineaOpex" se mantiene deshabilitado

@HU-MAS-070 @alternative @cancel
Escenario: Cancelación voluntaria del registro de Línea OPEX
  Dado que el usuario ingresó datos en el modal "mdlAddLineaOpex"
  Cuando hace clic en el botón "btnCancelarLineaOpex" o presiona la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y ningún cambio es persistido en la base de datos
  Y se restaura la vista de la consola principal sin alteraciones
```

---

## 9. Dependencias Funcionales y Trazabilidad de Procesos

* **Historias Antecesoras / Prerrequisitos:**
  - `HU-MAS-069`: Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base (pantalla que hospeda el botón de invocación).
* **Historias Sucesoras / Vinculadas:**
  - `HU-MAS-066`: Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase.
  - `HU-MAS-059`: Asignación Unitaria de Combinatoria Contable a Línea OPEX.
  - `HU-MAS-062`: Asignación Unitaria de Subproyecto a Línea OPEX.
* **Trazabilidad Macro:** Épica `HL-134` (Mantenimiento de Presupuestos OPEX) en `02_contexto/matrices/matriz_mas_despliegue.csv`.

---

## 10. Métricas de Éxito y Quality Gates Funcionales

1. **Integridad de Catálogos:** Cero duplicidades de denominación por fase anual en producción gracias al control algorítmico y de base de datos.
2. **Eficiencia en el Alta:** Tiempo promedio de registro completado por el operador inferior a 30 segundos.
3. **Calidad de Interacción:** 100% de cobertura en mensajes reactivos de validación y accesibilidad por teclado conforme a WCAG 2.1 AA.

