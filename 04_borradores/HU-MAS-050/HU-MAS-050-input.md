---
id: "HU-MAS-050"
title: "Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-049"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/savePepBol"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialogs / Multi-Select)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-050`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-BOLSA-PEP`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-050` (✅ Entregado)
* **Título de la Historia:** Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Registrar una nueva Bolsa Presupuestal PEP de manera interactiva a través de un diálogo modal, ingresando el código PEP 1 oficial de SAP, la fecha de programación de vencimiento y el tipo de área (Materiales, Mano de Obra o Ambos), permitiendo asociar de forma simultánea múltiples Subproyectos, Fases y Estaciones técnicas en una sola transacción (✅ Entregado)
* **Valor / Beneficio (Para):** Agilizar la creación masiva de asignaciones presupuestales sin redundancia operativa, asegurando que los elementos WBS de inversión queden debidamente formalizados y disponibles de inmediato para respaldar la cotización y contratación de obras CAPEX (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:bolsa_pep:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** El botón `btnAbrirModalRegistroBolsa` se habilita para usuarios con el scope `mas_despliegue:presupuesto:bolsa_pep:write`. Al hacer clic, abre `mdlRegistroBolsaPep` y descarga de forma asíncrona los catálogos de subproyectos, fases y estaciones.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `@Transactional` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:write')")`. Valida la no existencia de combinatorias previas en `bolsa_pep`, genera la matriz de registros cartesianos para los subproyectos/fases/estaciones seleccionados con `estado = 1`, y persiste usuario de sesión y timestamp. Retorna HTTP 403 si el usuario carece de privilegios.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando la Gerencia de Finanzas aprueba una nueva bolsa de inversión en SAP PS, el analista de presupuesto debe habilitar en HubLean qué subproyectos y estaciones técnicas tienen autorización para consumir de ese elemento PEP 1 durante el año fiscal. Este formulario interactivo permite registrar dicha autorización de manera ágil y controlada.
* **Paso previo en la operación:** Alta del elemento PEP en SAP PS y acceso a la consola de Bolsas PEP (`HU-MAS-049`).
* **Paso posterior en la operación:** Las obras que se coticen o liquiden en los subproyectos y estaciones vinculados podrán imputar contra esta bolsa PEP (`HU-MAS-010`, `HU-MAS-021`).
* **Premisas de Estado:** Los catálogos de Subproyecto, Fase y Estación deben estar activos. El código PEP 1 debe respetar el formato alfanumérico estándar de SAP.
* 🚫 **Fuera de Alcance:**
  * Modificación de montos o saldos de SAP (la bolsa referencia la disponibilidad en SAP ERP).
  * Carga masiva de bolsas desde archivos Excel (gobernada en `HU-MAS-051`).
  * Asignación de bolsas de gasto operativo OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `dtp`, `mdl`, `pnl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlRegistroBolsaPep` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor principal del formulario de registro de nueva bolsa PEP. | Apertura modal centrada con bloqueo de fondo. | ✅ Entregado |
| `lblTituloModalRegistroBolsa` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Agregar Nueva Bolsa PEP". | Texto destacado de encabezado. | ✅ Entregado |
| `txtCodigoPep1` | Cuadro de Texto / Input | **Sí** | Captura el código oficial de elemento PEP 1 en SAP. Dispara `input`, `blur`. | Alfanumérico obligatorio. Valida formato de máscara WBS (ej. `P-0000-00-0000-00000`). | ✅ Entregado |
| `cboProyectoRegistro` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona el proyecto de inversión para filtrar subproyectos. Dispara `selectionChange`. | Obligatorio. Actualiza el catálogo disponible en `cboSubproyectoMulti`. | ✅ Entregado |
| `cboSubproyectoMulti` | Selector Múltiple (MatSelect Multi) | **Sí** | Permite marcar uno o más subproyectos a asociar a la bolsa. Dispara `selectionChange`. | Obligatorio. Almacena array de identificadores seleccionados. | ✅ Entregado |
| `cboFaseMulti` | Selector Múltiple (MatSelect Multi) | **Sí** | Permite marcar una o más fases anuales aplicables. Dispara `selectionChange`. | Obligatorio. Array de IDs de fase. | ✅ Entregado |
| `cboEstacionMulti` | Selector Múltiple (MatSelect Multi) | **Sí** | Permite marcar una o más estaciones técnicas autorizadas. Dispara `selectionChange`. | Obligatorio. Array de IDs de estación. | ✅ Entregado |
| `dtpFechaProgramacion` | Selector de Fecha (MatDatepicker) | **Sí** | Define la fecha límite de vigencia de la bolsa. Dispara `dateChange`. | Obligatorio. Formato `YYYY-MM-DD`. Restricción: debe ser mayor a la fecha actual (`minDate = hoy`). | ✅ Entregado |
| `cboTipoAreaPep` | Selector Desplegable | **Sí** | Define el tipo de costo habilitado para la bolsa. Dispara `selectionChange`. | Opciones obligatorias: `1: MAT` (Materiales), `2: MO` (Mano de Obra), `3: MAT Y MO` (Ambos). | ✅ Entregado |
| `btnGuardarBolsaPep` | Botón de Acción Principal | **Sí** | Envía el formulario para persistir las combinatorias en `bolsa_pep`. Dispara `onClick`. | Deshabilitado si el formulario es inválido. Activa `spnGuardandoBolsaPep`. | ✅ Entregado |
| `btnCancelarRegistroBolsa` | Botón de Cierre / Descarte | **Sí** | Descarta la acción y cierra el modal sin persistir datos. Dispara `onClick`. | Cierra el diálogo y restablece el formulario reactivo. | ✅ Entregado |
| `spnGuardandoBolsaPep` | Indicador de Progreso | **No** | Rueda animada que indica procesamiento transaccional en el servidor. | Visible únicamente mientras la petición HTTP está activa. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La Bolsa PEP es una estructura exclusiva para financiamiento de capital (**CAPEX**) vinculada a elementos WBS de SAP PS. | Clasificación Presupuestal |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Cada registro en `bolsa_pep` autoriza la imputación presupuestaria para un subproyecto, fase y estación específicos. Al confirmarse, nace con `estado = 1` (ACTIVO). | Integridad Presupuestal |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento | La fecha de programación ingresada debe ser estrictamente futura respecto a la fecha de registro, garantizando días operativos positivos iniciales ($\text{días operativos} > 0$). | Validación Temporal |
| **Control de Duplicidad** | Unicidad de Asignación de Bolsa PEP | El sistema valida que la combinación de `(pep1, idSubProyecto, idFase, idEstacion)` no exista previamente en la tabla `bolsa_pep` con `estado = 1`. En caso de colisión, se aborta la transacción emitiendo `MSG-MAS-PEP-009`. | Integridad de Clave Única |
| `RN-GLO-001` | Auditoría Inmutable | Cada registro insertado persiste de forma indeleble el usuario de sesión (`idUsuario`), la fecha-hora actual (`NOW()`) y el estado inicial activo. | Trazabilidad y Auditoría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y scope `mas_despliegue:presupuesto:bolsa_pep:write`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-050`  
  *Texto oficial:* `"La bolsa PEP {pep1} y sus asignaciones fueron registradas exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PEP-001`: `"Su sesión ha caducado, actualizar la página."`
  * `MSG-MAS-PEP-009`: `"La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."`
  * `MSG-MAS-ERR-002`: `"Debe completar todos los campos obligatorios antes de guardar."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-050`: `"¿Está seguro de registrar la bolsa PEP {pep1} para las combinatorias seleccionadas?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`txtCodigoPep1` (Cuadro de Texto):**
  * *Función Operativa:* Captura la clave WBS del proyecto de inversión en SAP.
  * *Evento / Acción Disparadora:* `input`, `blur`.
  * *Validación y Reglas Asociadas:* Exige formato alfanumérico no vacío. Se valida en tiempo real con expresiones regulares de formato PEP SAP.
  * *Feedback Visual:* Borde en color institucional al recibir foco; resalta en rojo si se omite.
* **`cboSubproyectoMulti`, `cboFaseMulti`, `cboEstacionMulti` (Selectores Múltiples):**
  * *Función Operativa:* Permiten asociar de una sola vez la bolsa PEP a múltiples dimensiones operativas.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Validación y Reglas Asociadas:* Al enviar el formulario, el backend itera las selecciones y ejecuta un producto cartesiano:
    $$\text{Total Inserciones} = N_{\text{subproyectos}} \times N_{\text{fases}} \times N_{\text{estaciones}}$$
  * *Feedback Visual:* Chips visuales con el nombre de cada opción seleccionada y botón de borrado rápido.
* **`dtpFechaProgramacion` (Selector de Fecha):**
  * *Función Operativa:* Establece el vencimiento operativo de la bolsa.
  * *Evento / Acción Disparadora:* `dateChange`.
  * *Validación y Reglas Asociadas:* Bloquea la selección de fechas pasadas mediante la propiedad `minDate`.
  * *Feedback Visual:* Selector de calendario nativo de Angular Material.
* **`btnGuardarBolsaPep` (Botón de Acción):**
  * *Función Operativa:* Empaqueta el payload reactivo y dispara la petición POST al backend.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilitado si algún campo requerido está vacío.
  * *Feedback Visual:* Muestra spinner `spnGuardandoBolsaPep`, cierra el modal al confirmar y emite toast de éxito `MSG-MAS-SUC-050`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal centrado y espacioso (700px) con distribución en formulario de dos columnas.
* **Manejo de Estado Reactivo:** FormGroup reactivo `frmRegistroBolsaPep` con controles independientes y validadores sincrónicos (`Validators.required`).
* **Flujo de Interacción:**
  1. El analista pulsa "Agregar Bolsa" en la consola principal.
  2. Se abre `mdlRegistroBolsaPep` con los selectores cargados.
  3. Ingresa el código PEP 1 (ej. `P-2026-00-1122`), elige el proyecto, marca los subproyectos, fases y estaciones, selecciona la fecha futura y el tipo de área.
  4. Presiona "Guardar". El sistema valida que ninguna de las combinatorias esté duplicada.
  5. El backend inserta las filas en `bolsa_pep` bajo transacción atómica.
  6. El modal se cierra, la grilla principal se refresca y exhibe las nuevas bolsas activas con sus días operativos calculados.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-050 @smoke @happy_path
Escenario: Registro unitario exitoso de bolsa PEP con asignación múltiple
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:bolsa_pep:write" abre el modal de registro de bolsa
  Cuando ingresa el código PEP 1 "P-2026-01-9988"
  Y selecciona el proyecto "DESPLIEGUE FIBRA 2026"
  Y marca los subproyectos "FTTH_LIMA" y "FTTH_CALLAO"
  Y marca la fase "2026"
  Y marca las estaciones "FO" y "COAXIAL"
  Y selecciona una fecha de programación "2026-12-31" posterior a la fecha actual
  Y selecciona el tipo de área "MO"
  Y pulsa el botón "Guardar"
  Entonces el backend inserta 4 registros en "bolsa_pep" correspondientes a la combinatoria de subproyectos y estaciones
  Y asigna "estado = 1", usuario de sesión y fecha de registro
  Y cierra el modal mostrando el toast oficial "MSG-MAS-SUC-050"
  Y refresca la grilla de bolsas PEP

@HU-MAS-050 @negative @duplicity
Escenario: Rechazo de registro por combinación de bolsa PEP duplicada
  Dado que ya existe en la base de datos una bolsa activa para el PEP 1 "P-2026-01-9988", subproyecto "FTTH_LIMA", fase "2026" y estación "FO"
  Cuando el analista intenta registrar nuevamente la misma combinación
  Entonces el sistema detiene la inserción transaccional
  Y muestra la alerta oficial de duplicidad "MSG-MAS-PEP-009"
  Y mantiene el modal abierto para corrección de datos

@HU-MAS-050 @negative @validation
Escenario: Bloqueo de registro por campos obligatorios incompletos
  Dado que el usuario abre el modal de registro de bolsa
  Cuando intenta presionar el botón "Guardar" dejando el campo "txtCodigoPep1" vacío o sin seleccionar estaciones
  Entonces el sistema bloquea el envío transaccional
  Y resalta en color de advertencia los controles incompletos mostrando "MSG-MAS-ERR-002"

@HU-MAS-050 @alternative @cancel
Escenario: Cancelación del registro de bolsa PEP
  Dado que el usuario abrió el modal e ingresó datos preliminares
  Cuando presiona el botón "Cancelar" o pulsa la tecla Escape
  Entonces el diálogo modal se cierra inmediatamente
  Y no se realiza ninguna inserción en la tabla "bolsa_pep"
```
