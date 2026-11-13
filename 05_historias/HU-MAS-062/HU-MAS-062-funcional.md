# Especificación Funcional: HU-MAS-062 - Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable

## 1. Información General y Metadatos del Negocio
- **Código de Historia:** HU-MAS-062
- **Título de la Historia:** Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable
- **Dominio:** Más Despliegue (`mas_despliegue`)
- **Bounded Context:** Presupuesto y Configuración Financiera OPEX (`presupuesto`)
- **Épica Padre:** HL-134 - Configuración de Presupuestos y Enlaces Operativos OPEX
- **Módulo Operativo:** Configuración Línea OPEX - Subproyecto (`linea_opex_fase_subproyecto`)
- **Actores de Negocio:**
  - **Analista GETEC:** Responsable de formular y vincular subproyectos a líneas presupuestales y sus imputaciones contables.
  - **Supervisor de Finanzas:** Validador y auditor de las combinatorias contables asignadas a cada subproyecto.
- **Flujo de Proceso Vinculado:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`)
- **Complejidad / Estimación:** Media / 8.00 Story Points (10h Dev, 2h QA, 4h Arq = 24h Totales)
- **Estado:** Generado (`Generated`)

---

## 2. Descripción de Negocio y Alcance Operativo

### 2.1 Contexto de Negocio
Dentro del ecosistema operativo de **+Despliegue**, los proyectos y subproyectos de tipo operativo (OPEX) requieren estar formalmente vinculados a una **Línea OPEX Fase** y a una **Combinatoria Contable** válida (Cuenta Contable, Centro de Costos, Elemento PEP, etc.). Esta parametrización es indispensable para que los sistemas de compras y finanzas puedan generar pedidos, reservas de materiales y solicitudes de órdenes de compra con imputación financiera correcta y sin rechazos en el ERP corporativo.

Actualmente, cuando se apertura un nuevo subproyecto o se reasigna una línea de presupuesto, el usuario requiere asociar unitariamente dicha relación desde una ventana modal asistida e intuitiva, asegurando que no se registren combinaciones duplicadas y que solo se utilicen subproyectos y combinatorias previamente validadas y activas.

### 2.2 Declaración de Historia de Usuario (Rol / Beneficio / Necesidad)
**Como** Analista GETEC o Supervisor de Finanzas de la Unidad de Gestión Operativa,  
**Quiero** disponer de un formulario modal interactivo que me permita seleccionar un Subproyecto OPEX, asociarlo a una Línea OPEX Fase y vincularle una Combinatoria Contable oficial,  
**Para** garantizar la correcta imputación presupuestaria y contable de los gastos de obras y servicios operativos, evitando imputaciones duplicadas o inconsistencias de conciliación financiera.

### 2.3 Objetivos Operativos
1. Proveer un formulario emergente modal asistido (`mdlAsignarSubproyectoLinea`) invocado desde la barra de acciones de la consola de consulta (`HU-MAS-061`).
2. Implementar listas desplegables filtradas y con autocompletado para:
   - **Subproyecto:** Lista de subproyectos OPEX habilitados.
   - **Línea OPEX Fase:** Lista de líneas presupuestarias activas para la fase operativa.
   - **Combinatoria Contable:** Catálogo de combinatorias vigentes (CECO, Cuenta, PEP, etc.).
3. Ejecutar validación preventiva de unicidad (`RN-MAS-022`): rechazar inmediatamente cualquier intento de registrar una tripleta idéntica ya existente en el sistema.
4. Auditar automáticamente el registro registrando el usuario operador, fecha/hora oficial y estado inicial Activo (`RN-GLO-001`).

---

## 3. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento Esperado | Tipo |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-022`** | **Unicidad de la Relación Subproyecto - Línea OPEX - Combinatoria** | No se permite la duplicidad de la relación funcional entre un Subproyecto, una Línea OPEX Fase y una Combinatoria Contable. Si la tripleta `(Subproyecto, Línea OPEX Fase, Combinatoria)` ya existe en estado activo, el sistema debe rechazar el registro emitiendo el mensaje de conflicto `MSG-MAS-CFS-002`. | Restricción / Integridad |
| **`RN-MAS-010`** | **Subproyectos Exclusivos de Naturaleza OPEX** | El selector de subproyectos solo debe listar y admitir subproyectos clasificados con tipo de gasto operativo (OPEX). Quedan excluidos subproyectos estrictamente de inversión de capital (CAPEX). | Filtrado de Dominio |
| **`RN-MAS-011`** | **Vigencia y Estado Activo de Componentes** | Tanto la Línea OPEX Fase como la Combinatoria Contable seleccionadas deben encontrarse en estado ACTIVO (`Activo = 1`). Componentes inactivos o caducados no deben ser seleccionables. | Validación de Estado |
| **`RN-GLO-001`** | **Auditoría Transaccional Obligatoria** | Toda asignación debe persistir de forma inmutable el identificador del usuario autenticado que realiza la operación, la fecha y hora exacta del servidor (`timestamp`), y registrarse con estado inicial ACTIVO. | Auditoría y Trazabilidad |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | Solo usuarios con roles autorizados (`Analista GETEC` o `Supervisor Finanzas`) y credenciales vigentes pueden ejecutar la acción de asignación unitaria. | Seguridad / Autorización |

---

## 4. Diagrama de Flujo de Negocio (Swimlanes Operativos)

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Consola y Modal)"]
        UI_BTN["1. Clic en 'Asignar Subproyecto' en Consola HU-MAS-061"]
        UI_MODAL["2. Apertura del Modal 'mdlAsignarSubproyectoLinea'"]
        UI_SELECT["3. Selección de Subproyecto, Línea OPEX y Combinatoria"]
        UI_SAVE["4. Clic en 'Guardar Asignación'"]
        UI_ERR["5a. Despliegue de Alerta de Validación / Duplicidad"]
        UI_OK["5b. Despliegue de Notificación de Éxito y Cierre de Modal"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_REQ{"¿Campos mandatorios completos?"}
        VAL_OPEX{"¿Subproyecto es de tipo OPEX? (RN-MAS-010)"}
        VAL_DUP{"¿Combinación ya existe? (RN-MAS-022)"}
        REG_SAVE["Persistir asignación con estado ACTIVO y Auditoría (RN-GLO-001)"]
        NOTIF_LISTA["Actualizar y refrescar grilla principal en HU-MAS-061"]
    end

    A --> UI_BTN
    UI_BTN --> UI_MODAL
    UI_MODAL --> UI_SELECT
    UI_SELECT --> UI_SAVE
    UI_SAVE --> VAL_REQ

    VAL_REQ -- "No" --> UI_ERR
    VAL_REQ -- "Sí" --> VAL_OPEX

    VAL_OPEX -- "No" --> UI_ERR
    VAL_OPEX -- "Sí" --> VAL_DUP

    VAL_DUP -- "Existe duplicado" --> UI_ERR
    VAL_DUP -- "No existe (Válido)" --> REG_SAVE

    REG_SAVE --> NOTIF_LISTA
    NOTIF_LISTA --> UI_OK
    UI_OK --> A
```

---

## 5. Diseño y Comportamiento de la Interfaz de Usuario (UI/UX)

### 5.1 Estructura del Modal Asistido (`mdlAsignarSubproyectoLinea`)
El formulario se despliega como un diálogo modal centrado con bloqueo de fondo (*backdrop overlay*) y las siguientes secciones:

1. **Cabecera del Modal:**
   - Título: *"Nueva Asignación de Subproyecto a Línea OPEX y Combinatoria Contable"*.
   - Botón de cierre superior derecho (`✕`).
   - Subtítulo descriptivo: *"Seleccione los parámetros financieros para vincular el subproyecto operativo a su imputación contable."*
2. **Cuerpo del Formulario (Campos Mandatorios):**
   - **Campo 1: Subproyecto OPEX (`cboSubproyecto`):**
     - Etiqueta: `Subproyecto (*)`
     - Control: Lista desplegable con buscador reactivo integrado (*Searchable Select / Autocomplete*).
     - Placeholder: *"Escriba o seleccione el subproyecto..."*
     - Restricción: Muestra únicamente subproyectos de tipo gasto OPEX (`RN-MAS-010`).
   - **Campo 2: Línea OPEX Fase (`cboLineaOpexFase`):**
     - Etiqueta: `Línea OPEX Fase (*)`
     - Control: Selector desplegable con agrupación por fase operativa vigente.
     - Placeholder: *"Seleccione la Línea OPEX..."*
     - Restricción: Solo líneas operativas con estado ACTIVO (`RN-MAS-011`).
   - **Campo 3: Combinatoria Contable OPEX (`cboCombinatoriaContable`):**
     - Etiqueta: `Combinatoria Contable (*)`
     - Control: Selector desplegable con búsqueda dinámica que visualiza el resumen de imputación: `[Cuenta Contable] - [Centro de Costo] - [Elemento PEP]`.
     - Placeholder: *"Seleccione la combinatoria contable oficial..."*
     - Restricción: Solo combinatorias activas del catálogo (`HU-MAS-058` / `RN-MAS-011`).
3. **Pie del Modal (Barra de Acciones):**
   - **Botón 'Cancelar':** Cierra el modal sin guardar cambios, previa confirmación si hay campos editados.
   - **Botón 'Guardar Asignación':** Acción principal; valida campos requeridos, ejecuta el envío y bloquea los controles mientras dura el procesamiento (*Spinner de carga*).

### 5.2 Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Oficial / Plantilla | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-MAS-SUC-062`** | Éxito | *"La asignación del Subproyecto a la Línea OPEX y Combinatoria Contable se registró exitosamente."* | Registro creado y persistido satisfactoriamente. |
| **`MSG-MAS-CFS-002`** | Conflicto / Alerta | *"El subproyecto ya se encuentra asociado a esta línea y combinatoria contable."* | Se intentó registrar una combinación idéntica existente (`RN-MAS-022`). |
| **`MSG-MAS-VAL-001`** | Advertencia | *"Por favor complete todos los campos obligatorios del formulario antes de continuar."* | Uno o más selectores obligatorios se encuentran sin selección. |
| **`MSG-MAS-ERR-062`** | Error Crítico | *"Ocurrió un error inesperado al registrar la asignación. Intente nuevamente o contacte al soporte técnico."* | Falla de conexión o error de procesamiento del servidor. |

---

## 6. Escenarios de Aceptación Funcional (Formato BDD / Gherkin)

### Escenario 1: Asignación unitaria exitosa de subproyecto, línea y combinatoria (Camino Feliz)
- **Dado que** el Analista GETEC se encuentra autenticado con perfil operativo en la consola de presupuestos,
- **Y** hace clic en el botón *"Asignar Subproyecto"* de la consola principal,
- **Cuando** se abre el modal *"Nueva Asignación de Subproyecto a Línea OPEX y Combinatoria Contable"*,
- **Y** selecciona el Subproyecto OPEX *"SUB-MANT-FO-2024"*,
- **Y** selecciona la Línea OPEX Fase *"Mantenimiento Preventivo Red Fibra - Fase 2"*,
- **Y** selecciona la Combinatoria Contable *"CTA-651010 - CECO-LIM-NTE - PEP-MANT-001"*,
- **Y** presiona el botón *"Guardar Asignación"*,
- **Entonces** el sistema valida que todos los campos obligatorios estén completos,
- **Y** comprueba que no existe una asignación previa para dicha combinación (`RN-MAS-022`),
- **Y** persiste la nueva relación con estado ACTIVO y datos de auditoría (`RN-GLO-001`),
- **Y** muestra el mensaje de éxito `MSG-MAS-SUC-062`: *"La asignación del Subproyecto a la Línea OPEX y Combinatoria Contable se registró exitosamente."*,
- **Y** cierra el modal actualizando automáticamente la grilla de consulta de `HU-MAS-061`.

### Escenario 2: Rechazo por intento de registro de relación duplicada (`RN-MAS-022`)
- **Dado que** ya existe en el sistema una asignación activa entre el Subproyecto *"SUB-MANT-FO-2024"*, la Línea *"Mantenimiento Preventivo Red Fibra - Fase 2"* y la Combinatoria *"CTA-651010 - CECO-LIM-NTE - PEP-MANT-001"*,
- **Cuando** el usuario intenta guardar exactamente la misma combinación en el modal,
- **Entonces** el sistema detecta la colisión de clave lógica de negocio,
- **Y** detiene el guardado sin alterar la base de datos,
- **Y** mantiene el modal abierto resaltando los campos en conflicto,
- **Y** emite la alerta `MSG-MAS-CFS-002`: *"El subproyecto ya se encuentra asociado a esta línea y combinatoria contable."*.

### Escenario 3: Validación de campos obligatorios incompletos
- **Dado que** el usuario ha abierto el modal de asignación unitaria,
- **Cuando** selecciona únicamente el Subproyecto y la Línea OPEX, dejando vacía la Combinatoria Contable,
- **Y** hace clic en *"Guardar Asignación"*,
- **Entonces** el sistema resalta el selector de Combinatoria Contable con borde rojo de advertencia,
- **Y** no envía la solicitud al servidor,
- **Y** presenta el mensaje de validación `MSG-MAS-VAL-001`: *"Por favor complete todos los campos obligatorios del formulario antes de continuar."*.

---

## 7. Dependencias y Trazabilidad de Negocio
- **Historias Prerrequisito:**
  - `HU-MAS-058`: Catálogo y consulta de Combinatorias Contables OPEX (provee las combinatorias activas).
  - `HU-MAS-061`: Consola de consulta de asignaciones Subproyecto - Línea OPEX (pantalla anfitriona que invoca este modal).
- **Historias Sucesoras / Vinculadas:**
  - `HU-MAS-063`: Edición y actualización de la asignación Subproyecto - Línea OPEX / Combinatoria.
  - `HU-MAS-064`: Desactivación / baja lógica de la asignación unitaria.
- **Microservicio Asignado:** `ms-obras-mas-despliegue` (Módulo Finanzas y Presupuesto).

---

## 8. Controles de Seguridad y Auditoría Operativa
1. **Verificación de Sesión y Perfiles:** La invocación del formulario y su procesamiento están protegidos por el control RBAC corporativo; usuarios no autorizados no tendrán acceso al disparador de apertura ni a la ejecución transaccional.
2. **Registro de Auditoría de Usuario:** Toda inserción almacena el usuario de sesión, marca de tiempo del servidor y canal de captura (Web Consola).
3. **Inmutabilidad de Relaciones Históricas:** En caso de que se requiera modificar una asignación existente, se gestiona mediante versiones o desvinculación formal, asegurando que los consumos pasados mantengan su trazabilidad financiera original.

