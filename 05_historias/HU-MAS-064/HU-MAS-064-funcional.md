# Especificación Funcional: HU-MAS-064 - Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable

## 1. Información General y Metadatos del Negocio
- **Código de Historia:** HU-MAS-064
- **Título de la Historia:** Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable
- **Dominio:** Más Despliegue (`mas_despliegue`)
- **Bounded Context:** Presupuesto y Configuración Financiera OPEX (`presupuesto`)
- **Épica Padre:** HL-134 - Configuración de Presupuestos y Enlaces Operativos OPEX
- **Módulo Operativo:** Configuración Línea OPEX - Subproyecto (`linea_opex_fase_subproyecto`)
- **Actores de Negocio:**
  - **Analista GETEC:** Operador responsable de la gestión del ciclo de vida y desvinculación de líneas presupuestarias de subproyectos móviles.
  - **Supervisor Financiero OPEX:** Validador y auditor de las bajas de vinculaciones presupuestarias operativas.
- **Flujo de Proceso Vinculado:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`)
- **Complejidad / Estimación:** Baja / 6.00 Story Points (8h Dev, 2h QA, 4h Arq = 20h Totales)
- **Estado:** Generado (`Generated`)

---

## 2. Descripción de Negocio y Alcance Operativo

### 2.1 Contexto de Negocio
En la operativa de **+Despliegue**, los subproyectos operativos (OPEX) asociados al mantenimiento y soporte de redes móviles van concluyendo sus periodos de vigencia contractual o sufren reasignaciones a nuevas líneas de gasto corriente por inicio de un nuevo año fiscal. Para evitar que los gestores continúen abriendo o cotizando órdenes de trabajo con imputación a fondos caducos o cerrados contablemente, es fundamental retirar la vigencia de dichas parametrizaciones.

Sin embargo, para garantizar la integridad de las auditorías financieras y no afectar los consumos o cierres contables de obras históricas registradas en ejercicios anteriores, se requiere una baja lógica controlada (*Soft Delete*). Dicha acción retira inmediatamente la disponibilidad de la relación para nuevas obras, registrando de forma inmutable el usuario cancelador y la fecha/hora oficial de la desvinculación.

### 2.2 Declaración de Historia de Usuario (Rol / Beneficio / Necesidad)
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** seleccionar una asignación activa en la grilla y solicitar su baja a través de un diálogo de confirmación seguro,  
**Para** retirar la vigencia de líneas presupuestarias vencidas o reestructuradas, impidiendo que futuras obras del subproyecto imputen costos sobre combinaciones contables caducas (`RN-MAS-022`), preservando inalterable la trazabilidad histórica de obras preexistentes (`RN-GLO-001`).

### 2.3 Objetivos Operativos
1. Proveer un control interactivo de desvinculación por fila (`icnAccionDesvincularFila`) visible exclusivamente para usuarios con privilegios autorizados (`RN-GLO-002`).
2. Desplegar un diálogo modal de confirmación (`mdlConfirmacionDesvinculacion`) que informe con claridad el subproyecto, la línea presupuestaria y la advertencia de impacto sobre futuras obras (`MSG-MAS-CNF-064`).
3. Ejecutar una baja lógica inmutable: deshabilitar la relación para nuevas imputaciones registrando la fecha/hora del servidor y el usuario responsable (`RN-GLO-001`).
4. Actualizar reactivamente la grilla de consulta (`HU-MAS-061`), removiendo la fila dada de baja y notificando el éxito de la operación (`MSG-MAS-SUC-064`).

---

## 3. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento Esperado | Tipo |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-010`** | **Exclusividad de Subproyectos de Naturaleza OPEX** | La desvinculación aplica exclusivamente a estructuras de financiamiento operativo corriente (OPEX), retirando la habilitación de imputación contable de gasto. | Clasificación de Dominio |
| **`RN-MAS-022`** | **Bloqueo Inmediato de Nuevas Imputaciones Presupuestales** | Al desvincularse la relación, el motor presupuestal bloquea de forma inmediata la apertura o liquidación de nuevas obras para dicho subproyecto bajo la combinación retirada, hasta que se le asigne una nueva línea activa. | Control Bloqueante / Integridad |
| **`RN-GLO-001`** | **Auditoría Inmutable de Baja Lógica** | Queda estrictamente prohibido el borrado físico destructivo. La baja debe persistir inmutablemente el usuario que ejecuta la acción, la fecha y hora oficial del servidor, y actualizar el estado a INACTIVO (`0`). | Auditoría y Trazabilidad |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | Solo usuarios autenticados con roles autorizados (`Analista GETEC` o `Supervisor Finanzas`) que posean el scope `mas_despliegue:presupuesto:subproyecto_linea:delete` pueden visualizar el icono y confirmar la desvinculación. | Seguridad y Permisos |

---

## 4. Diagrama de Flujo de Negocio (Swimlanes Operativos)

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Consola HU-MAS-061 y Modal)"]
        UI_ROW["1. Clic en icono 'icnAccionDesvincularFila' en grilla"]
        UI_MODAL["2. Apertura del Modal 'mdlConfirmacionDesvinculacion'"]
        UI_TEXT["3. Muestra mensaje de advertencia MSG-MAS-CNF-064"]
        UI_DEC{"¿Usuario confirma desvinculación?"}
        UI_CANCEL["4a. Clic en Cancelar: Cierre de modal sin cambios"]
        UI_CONFIRM["4b. Clic en 'Confirmar Desvinculación'"]
        UI_OK["5. Notificación Toast MSG-MAS-SUC-064 y remoción de fila"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_AUTH{"¿Usuario cuenta con permiso RBAC? (RN-GLO-002)"}
        VAL_EXIST{"¿Relación activa existe en DB?"}
        SOFT_DELETE["Actualizar estado = 0, fecha y usuario de baja (RN-GLO-001)"]
        BLOCK_FUTURAS["Bloquear futuras imputaciones para el subproyecto (RN-MAS-022)"]
    end

    A --> UI_ROW
    UI_ROW --> UI_MODAL
    UI_MODAL --> UI_TEXT
    UI_TEXT --> UI_DEC

    UI_DEC -- "No" --> UI_CANCEL
    UI_DEC -- "Sí" --> UI_CONFIRM

    UI_CONFIRM --> VAL_AUTH
    VAL_AUTH -- "Sin permisos" --> UI_OK
    VAL_AUTH -- "Autorizado" --> VAL_EXIST

    VAL_EXIST -- "Existe" --> SOFT_DELETE
    SOFT_DELETE --> BLOCK_FUTURAS
    BLOCK_FUTURAS --> UI_OK
    UI_OK --> A
```

---

## 5. Diseño y Comportamiento de la Interfaz de Usuario (UI/UX)

### 5.1 Estructura del Diálogo Modal de Confirmación (`mdlConfirmacionDesvinculacion`)
El componente se presenta como una ventana emergente de confirmación de impacto con los siguientes elementos:

1. **Icono y Encabezado:**
   - Icono de advertencia en color ámbar/rojo de seguridad.
   - Título: *"Confirmar Desvinculación de Subproyecto"*.
2. **Cuerpo del Mensaje Informativo:**
   - Etiqueta `lblMensajeConfirmacionDesvinculacion`: Despliega el texto oficial parametrizado:
     > *"¿Está seguro de desvincular el subproyecto **{subproyecto}** de la línea OPEX **{linea_opex}**? Las futuras obras de este subproyecto no podrán imputar sobre esta línea."*
   - Nota aclaratoria: *"Esta acción no alterará las órdenes de compra ni las obras registradas históricamente con anterioridad."*
3. **Barra de Acciones Inferior:**
   - **Botón `btnCancelarDesvinculacion`:** Cierra el modal sin realizar ninguna acción.
   - **Botón `btnConfirmarDesvinculacion`:** Botón destacado con estilo de advertencia (color carmesí/rojo) que envía la solicitud al backend, mostrando un spinner de carga (`spnDesvinculandoRelacion`) durante la ejecución.

### 5.2 Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Oficial / Plantilla | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-MAS-SUC-064`** | Éxito | *"Enlace de subproyecto desvinculado exitosamente."* | Baja lógica completada con éxito. |
| **`MSG-MAS-CNF-064`** | Confirmación | *"¿Está seguro de desvincular el subproyecto {subproyecto} de la línea OPEX {linea_opex}? Las futuras obras de este subproyecto no podrán imputar sobre esta línea."* | Diálogo de advertencia antes de ejecutar la acción. |
| **`MSG-MAS-CFS-003`** | Error | *"Error al desvincular el subproyecto de la línea OPEX."* | Falla de conexión o error transaccional en el servidor. |
| **`MSG-MAS-SEC-002`** | Seguridad | *"Acceso denegado: no cuenta con privilegios para desvincular subproyectos de líneas OPEX."* | Usuario sin scope autorizado intenta la operación. |

---

## 6. Escenarios de Aceptación Funcional (Formato BDD / Gherkin)

### Escenario 1: Desvinculación exitosa de un subproyecto respecto a su línea OPEX (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:delete" está autenticado en la consola,
- **Y** visualiza en la grilla la asignación del subproyecto "SUB-MANT-FO-2024" con la línea "Mantenimiento Preventivo Fibra",
- **Cuando** hace clic en el icono `icnAccionDesvincularFila` de dicha fila,
- **Y** confirma la acción en el modal `mdlConfirmacionDesvinculacion`,
- **Entonces** el sistema procesa la baja lógica en `subproyecto_lineaopex_combinatoria` (`estado = 0`),
- **Y** cierra el diálogo modal,
- **Y** muestra la notificación de éxito oficial `MSG-MAS-SUC-064`: *"Enlace de subproyecto desvinculado exitosamente."*,
- **Y** remueve reactivamente la fila de la grilla de asignaciones sin recarga completa.

### Escenario 2: Ocultamiento del control de desvinculación para usuarios sin privilegios
- **Dado que** un usuario con rol de solo lectura ingresa a la consola de enlaces de subproyecto,
- **Cuando** inspecciona las filas de la grilla `tblEnlacesSubproyectoLinea`,
- **Entonces** el icono `icnAccionDesvincularFila` no se visualiza en la columna de acciones del usuario.

### Escenario 3: Cancelación de la desvinculación y preservación de la asignación
- **Dado que** el analista abrió el modal de confirmación de desvinculación,
- **Cuando** hace clic en el botón `btnCancelarDesvinculacion`,
- **Entonces** el modal se cierra sin enviar ninguna petición al servidor,
- **Y** la asignación permanece activa en la base de datos y visible en la grilla.

### Escenario 4: Manejo de error ante fallo transaccional del servidor
- **Dado que** el analista confirma la desvinculación de una relación,
- **Pero** ocurre una indisponibilidad temporal en el servidor de base de datos,
- **Entonces** el sistema intercepta el error,
- **Y** despliega la alerta oficial `MSG-MAS-CFS-003`: *"Error al desvincular el subproyecto de la línea OPEX."*,
- **Y** mantiene la fila visible e inalterada en la grilla.

---

## 7. Dependencias y Trazabilidad de Negocio
- **Historia Prerrequisito:**
  - `HU-MAS-061`: Consola de consulta y visualización de enlaces Subproyecto - Línea OPEX (pantalla anfitriona).
- **Historias Hermanas:**
  - `HU-MAS-062`: Asignación unitaria interactiva de enlaces.
  - `HU-MAS-063`: Importación y procesamiento masivo vía Excel.
- **Microservicio Asignado:** `ms-obras-mas-despliegue` (Módulo Finanzas y Presupuesto).

---

## 8. Controles de Seguridad y Auditoría Operativa
1. **Control de Acceso Estricto (RBAC):** La acción de desvinculación se encuentra protegida a nivel de UI y a nivel de Endpoint REST con verificación de scopes OAuth2.
2. **Inmutabilidad y Soft Delete:** Ningún registro es eliminado de forma destructiva; la auditoría conserva la fecha original de alta, el usuario de creación, y registra el usuario cancelador y fecha de baja.
3. **Garantía Histórica:** Las imputaciones u órdenes de compra preexistentes generadas bajo la relación dada de baja conservan su validez contable sin alteraciones retroactivas.

