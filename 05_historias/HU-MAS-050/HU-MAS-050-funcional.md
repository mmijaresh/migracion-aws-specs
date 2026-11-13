---
id: HU-MAS-050
title: "Especificación Funcional: Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-050 -- Especificación Funcional: Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Presupuesto (TDP / GETEC / Integratel).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy de Referencia:** `/getBoPep` (Permiso: `320`) $\longrightarrow$ `/savePepBol`  
> **Sistema Target:** Consola Unificada de Gestión Presupuestal CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el diálogo modal interactivo para la captura, validación y formalización de nuevas **Bolsas Presupuestales PEP** vinculadas a inversiones de capital (**CAPEX**) en Más Despliegue. Cuando el área financiera aprueba un nuevo elemento WBS de inversión en el ERP corporativo (SAP PS), el analista de presupuesto debe habilitar de inmediato qué proyectos, subproyectos y estaciones técnicas tienen autorización para consumir de dicho fondo durante el ejercicio anual. La funcionalidad permite asociar de forma simultánea múltiples subproyectos, fases y estaciones a un mismo elemento PEP 1 en un solo acto operativo, garantizando la consistencia presupuestaria y evitando la carga repetitiva de registros individuales.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC / Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Registrar una nueva Bolsa Presupuestal PEP de manera interactiva a través de un diálogo modal, ingresando el código PEP 1 oficial de SAP, la fecha límite de vigencia y el tipo de área, asociando simultáneamente múltiples Subproyectos, Fases y Estaciones técnicas.
* **Para:** Formalizar de forma ágil y masiva los elementos WBS de inversión de SAP, asegurando la disponibilidad presupuestal inmediata para respaldar la cotización y contratación de obras CAPEX sin redundancia operativa.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista GETEC (Finanzas)** | `ROLE_ANALISTA_GETEC` | Apertura del diálogo modal, ingreso de códigos PEP 1 de SAP, selección múltiple de combinatorias y confirmación del registro. |
| **Supervisor Financiero CAPEX** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Autorización y auditoría de bolsas registradas, control de vigencias y resolución de excepciones presupuestales. |
| **Gestor Técnico de Obra** | `ROLE_GESTOR_OBRAS` | Consulta de bolsas dadas de alta para su imputación en obras en curso. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer sesión activa autenticada con perfil autorizado de finanzas y permisos de escritura en bolsas presupuestales.
2. El elemento PEP 1 debe existir previamente en el sistema ERP corporativo (SAP PS) como estructura WBS de inversión CAPEX.
3. Los catálogos de Macroproyectos, Subproyectos, Fases anuales y Estaciones técnicas deben encontrarse activos y disponibles.

### 3.2 Disparadores
* El usuario hace clic sobre el botón **Agregar Bolsa** (`btnAbrirModalRegistroBolsa`) ubicado en la barra de acciones superior de la consola de bolsas PEP.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura y Configuración"]
        start_node(["🟢 Inicio: Clic en Agregar Bolsa"]) --> open_modal["🪟 Desplegar Modal mdlRegistroBolsaPep"]
        open_modal --> load_catalogs["📋 Cargar Catálogos: Macroproyectos, Fases y Estaciones"]
        load_catalogs --> input_pep["✍️ Ingresar txtCodigoPep1 (Formato WBS SAP)"]
        input_pep --> select_proy["🎯 Seleccionar Macroproyecto cboProyectoRegistro"]
        select_proy --> filter_subproy["🔄 Filtrar Subproyectos Dependientes en cboSubproyectoMulti"]
    end

    subgraph S2 ["2. Selección Múltiple y Parámetros"]
        filter_subproy --> pick_dimensions["☑️ Marcar Subproyectos, Fases y Estaciones"]
        pick_dimensions --> pick_date["📅 Seleccionar dtpFechaProgramacion (Fecha Futura Obligatoria)"]
        pick_date --> pick_type["🏷️ Seleccionar cboTipoAreaPep (Materiales, Mano de Obra o Ambos)"]
    end

    subgraph S3 ["3. Validación y Decisión"]
        pick_type --> click_save["👆 Clic en btnGuardarBolsaPep"]
        click_save --> val_fields{"¿Campos Obligatorios Completos?"}
        val_fields -- "No" --> alert_fields["⚠️ Alerta MSG-MAS-ERR-002: Complete todos los campos"]
        alert_fields --> pick_dimensions
        val_fields -- "Sí" --> check_duplicity{"¿Existe Duplicidad en alguna Combinatoria?"}
        check_duplicity -- "Sí" --> alert_dup["🚫 Alerta MSG-MAS-PEP-009: Combinatoria ya registrada"]
        alert_dup --> pick_dimensions
        val_fields -- "Cancelar" --> cancel_action["❌ Clic en Cancelar o Cerrar"]
        cancel_action --> end_cancel(["🔴 Fin: Modal Cerrado sin Inserciones"])
    end

    subgraph S4 ["4. Persistencia Transaccional y Cierre"]
        check_duplicity -- "No" --> confirm_dialog["❓ Confirmación MSG-MAS-CNF-050"]
        confirm_dialog --> execute_persist["⚡ Generar Producto Cartesiano y Persistir Registros"]
        execute_persist --> emit_success["🎉 Emitir Toast MSG-MAS-SUC-050"]
        emit_success --> refresh_parent["🔄 Refrescar Grilla Principal de Bolsas PEP"]
        refresh_parent --> end_node(["🔴 Fin: Bolsas Activas y Disponibles para OC"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Apertura del Modal y Carga de Catálogos
1. El usuario pulsa el botón `btnAbrirModalRegistroBolsa` desde la consola principal.
2. El sistema abre el modal centrado `mdlRegistroBolsaPep` y descarga de forma asíncrona los catálogos vigentes de proyectos, fases y estaciones.
3. El foco se posiciona automáticamente en el campo de texto `txtCodigoPep1`.

### Paso 2: Captura del Código PEP y Dimensión de Proyecto
1. El analista digita el código PEP 1 oficial de SAP (ej. `P-2026-01-9988`). El sistema valida la máscara alfanumérica.
2. Selecciona el macroproyecto de inversión en `cboProyectoRegistro`.
3. El sistema actualiza en tiempo real las opciones disponibles en el selector múltiple `cboSubproyectoMulti`.

### Paso 3: Selección Múltiple Simultánea
1. El analista marca uno o más subproyectos en `cboSubproyectoMulti`.
2. Marca una o más fases anuales en `cboFaseMulti`.
3. Marca una o más estaciones técnicas autorizadas en `cboEstacionMulti`.
4. El sistema exhibe chips interactivos por cada opción marcada, permitiendo su eliminación unitaria.

### Paso 4: Definición de Vigencia y Tipo de Imputación
1. En `dtpFechaProgramacion`, el usuario selecciona la fecha proyectada de vencimiento de la bolsa. El control bloquea fechas pasadas o iguales a la actual.
2. En `cboTipoAreaPep`, selecciona si la bolsa financiará `Materiales (MAT)`, `Mano de Obra (MO)` o `Materiales y Mano de Obra (MAT Y MO)`.

### Paso 5: Confirmación y Persistencia Integral
1. El usuario hace clic en `btnGuardarBolsaPep`.
2. El sistema verifica que ninguna de las combinaciones resultantes del producto cartesiano exista previamente activa en el catálogo de bolsas.
3. Si existe colisión, se detiene la operación y se muestra la alerta `MSG-MAS-PEP-009`.
4. Si las combinatorias son válidas, se solicita la confirmación `MSG-MAS-CNF-050` y se ejecuta la inserción atómica en el servidor.
5. El diálogo se cierra, se despliega la notificación de éxito `MSG-MAS-SUC-050` y la grilla principal se refresca mostrando las nuevas bolsas operativas.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** La Bolsa PEP es una estructura exclusiva para financiamiento de capital (**CAPEX**) vinculada a elementos WBS de SAP PS.
* **`RN-MAS-013` -- Gobernanza de Bolsas Presupuestales PEP:** Cada registro autoriza la imputación presupuestaria para un subproyecto, fase y estación específicos. Al confirmarse, nace con estado operativo **ACTIVO**.
* **`RN-MAS-016` -- Control de Días Operativos y Vencimiento:** La fecha de programación ingresada debe ser estrictamente futura respecto a la fecha actual, garantizando días operativos positivos iniciales ($\text{días operativos} > 0$).
* **Regla de Unicidad y Prevención de Duplicidad:** Se valida que la combinación de elemento PEP 1, Subproyecto, Fase y Estación no exista previamente activa. Ante cualquier coincidencia, el sistema aborta la transacción emitiendo `MSG-MAS-PEP-009`.
* **`RN-GLO-001` -- Auditoría Inmutable:** Cada registro generado persiste de forma inalterable el usuario creador y la marca de tiempo de la transacción.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Requiere sesión activa y permisos explícitos de escritura en presupuesto.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-050` | Éxito | `"La bolsa PEP {pep1} y sus asignaciones fueron registradas exitosamente."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-PEP-001` | Error / Sesión | `"Su sesión ha caducado, actualizar la página."` | Redirección inmediata a login. |
| `MSG-MAS-PEP-009` | Error / Negocio | `"La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."` | Banner rojo en cabecera del modal bloqueando el guardado. |
| `MSG-MAS-ERR-002` | Validación | `"Debe completar todos los campos obligatorios antes de guardar."` | Resaltado en rojo de los controles vacíos y mensaje informativo. |
| `MSG-MAS-CNF-050` | Confirmación | `"¿Está seguro de registrar la bolsa PEP {pep1} para las combinatorias seleccionadas?"` | Diálogo modal de confirmación con botones 'Aceptar' y 'Cancelar'. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`mdlRegistroBolsaPep` (Diálogo Modal Emergente):**
  * *Estructura:* Diálogo modal responsivo de 700px con distribución en dos columnas y cabecera institucional.
* **`txtCodigoPep1` (Entrada de Texto):**
  * *Comportamiento:* Entrada alfanumérica con validación de máscara WBS y obligatoriedad de captura.
* **`cboProyectoRegistro` (Selector de Macroproyecto):**
  * *Comportamiento:* Menú desplegable con buscador interno para filtrar el universo de subproyectos.
* **`cboSubproyectoMulti`, `cboFaseMulti`, `cboEstacionMulti` (Selectores Múltiples):**
  * *Comportamiento:* Menús multiselección con casillas de verificación, opción "Seleccionar todos" y visualización de chips.
* **`dtpFechaProgramacion` (Selector de Fecha Límite):**
  * *Comportamiento:* Selector de calendario nativo con restricción de selección mínima (`minDate = hoy + 1 día`).
* **`cboTipoAreaPep` (Selector de Tipo de Costo):**
  * *Comportamiento:* Opciones de lista: `Materiales (MAT)`, `Mano de Obra (MO)` y `Materiales y Mano de Obra (MAT Y MO)`.
* **`btnGuardarBolsaPep` (Botón de Aprobación):**
  * *Comportamiento:* Botón primario de envío transaccional. Permanece deshabilitado si existen campos incompletos.
* **`btnCancelarRegistroBolsa` (Botón de Descarte):**
  * *Comportamiento:* Botón secundario que descarta el formulario y cierra el diálogo sin persistir datos.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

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

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Consola de Bolsas PEP (HU-MAS-049)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-049/HU-MAS-049.md) — Consola desde donde se activa el modal de alta.
* **Módulo Sucesivo:** [`Importación Masiva Excel de Bolsas PEP (HU-MAS-051)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-051/HU-MAS-051.md) — Alternativa de carga por lotes para altas masivas no interactivas.
* **Módulo Sucesivo:** [`Inactivación Lógica de Bolsa PEP (HU-MAS-052)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-052/HU-MAS-052.md) — Acción para dar de baja las bolsas creadas.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md).

