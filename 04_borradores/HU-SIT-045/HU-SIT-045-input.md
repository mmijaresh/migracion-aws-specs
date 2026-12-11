---
id: HU-SIT-045
title: "Bandeja de Gestión de Requerimientos de Alta (Consulta, Edición, Eliminación, Asociación de Código Único y Truncamiento Temprano)"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-043
  - HU-SIT-044
  - HU-SIT-063
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-023
  - RN-SIT-024
  - RN-GLO-002
  - RN-GLO-006
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-05  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó y confirmó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-045`  
  *(✅ Dato Entregado — perteneciente a la Épica Madre `HL-SIT-003`: Módulo de Búsqueda y Saneamiento B&S End-to-End).*
- **Título de la Historia:** Bandeja de Gestión de Requerimientos de Alta (Consulta, Edición, Eliminación, Asociación de Código Único y Truncamiento Temprano)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-BYS` y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 1: `Gestión de Requerimiento de Alta` $\rightarrow$ Sub-pestaña `Listado de Requerimientos de Alta`  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Planificador de Red (`Planificador`), Designador (`Designador`), Administrador (`Administrador`), Usuario con permiso de Truncamiento (`Truncar req. alta`) y Empresas Colaboradoras (Torrero / Contratista en modo consulta acotada)  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Consultar en una bandeja paginada el listado histórico y el estado vigente de todos los Requerimientos de Alta, filtrarlos por múltiples criterios, seleccionar registros pendientes o truncos para enviarlos a designación, e invocar desde el menú contextual de cada fila las acciones de consulta de detalle, edición de atributos y frecuencias, eliminación lógica en estado inicial, truncamiento temprano cuando el sitio recién fue asignado, vinculación o desvinculación manual de un Código Único del inventario maestro y auditoría del log de acciones  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Mantener el control operativo sobre la cartera de requerimientos de despliegue y reubicación, corregir parámetros de planificación antes del cierre de obra, depurar solicitudes creadas por error, cancelar oportunamente sitios inviables antes de incurrir en costos de búsqueda y asegurar la trazabilidad extremo a extremo con el inventario de Códigos Únicos  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la sub-pestaña **`LISTADO DE REQUERIMIENTOS DE ALTA`** dentro de la **Etapa 1: Gestión de Requerimiento de Alta** del flujo oficial `FLUJO-SIT-BYS` (*Ciclo de Vida de Búsqueda y Saneamiento*). Actúa como el centro de control transversal de los requerimientos originados en `HU-SIT-044` y articula seis subprocesos operativos:
  1. **Consulta Paginada, Filtrado Multicriterio y Visibilidad por Empresa:**
     - Al ingresar a la sub-pestaña **`LISTADO DE REQUERIMIENTOS DE ALTA`**, el sistema presenta la grilla paginada (10 registros por página) ordenada de forma descendente del requerimiento más reciente al más antiguo, mostrando únicamente el último seguimiento vigente de cada Requerimiento de Alta (excluyendo registros eliminados lógicamente).
     - **Visibilidad por Empresa y Permiso:** Los usuarios pertenecientes a Integratel o que posean el permiso global de visualización total (`Visualizar Todos Codigos Unicos Bs`) consultan la totalidad de requerimientos del sistema. Los usuarios pertenecientes a Empresas Colaboradoras (Torreros o Contratistas) visualizan únicamente aquellos requerimientos cuya última asignación corresponda a su propia empresa.
     - El usuario puede refinar los resultados combinando hasta cuatro filtros superiores (**`Código Req. Alta`**, **`Nombre estación`**, **`Codigo Seguimiento`** y **`Estado Req. Alta`**) y pulsando el botón **`FILTRAR`**, o limpiar cualquier filtro individual mediante su acción de borrado rápido (`×`), lo cual recarga inmediatamente la bandeja.
  2. **Selección Múltiple para Recepción y Designación de Sitio:**
     - Para los usuarios con rol **`Administrador`** o **`Designador`**, la grilla habilita una casilla de selección (`Checkbox`) en la cabecera (para marcar o desmarcar todos los registros elegibles de la página actual) y una casilla por fila únicamente en aquellos requerimientos cuyo **`Estado de req. alta`** sea **`Por asignar`**, **`Trunco en B&S`** o **`Trunco en Implementación`**.
     - Cuando existe al menos un registro seleccionado, se habilita el botón superior **`ASIGNAR SELECCIONADOS`**. Al pulsarlo, el sistema transfiere la colección de requerimientos marcados hacia la pestaña de la Etapa 2 (**`Recepción y Designación de Sitio`**, cubierta en `HU-SIT-046`).
  3. **Consulta de Detalle e Historial de Observaciones / Rechazo (`Ver detalle`):**
     - Desde el menú contextual de tres puntos (`⋮`) de cualquier fila, el **`Planificador`** selecciona la opción **`Ver detalle`**.
     - El sistema despliega un panel lateral derecho titulado **`DETALLE`** con la cabecera informativa (**`CODIGO REQ. ALTA`** y **`ESTADO REQ. ALTA`**) y todos los campos del requerimiento en modo de solo lectura.
     - Si el seguimiento cuenta con observaciones registradas en las validaciones del flujo, se visualiza el bloque **`OBSERVACIONES`** con el detalle histórico (etapa, estado de validación, observación y fecha). Si el seguimiento presenta un rechazo o truncamiento registrado, se visualiza adicionalmente el bloque **`RECHAZADO`** con la **`Fecha Rechazo`** y el **`Motivo Rechazo`**.
  4. **Edición de Requerimiento de Alta y Gestión de Frecuencias (`Editar`):**
     - Disponible para el **`Planificador`** (y **`Administrador`** con permiso de creación/edición de requerimientos `Crear Req. Alta`) siempre que el requerimiento **no** se encuentre en la etapa de alta **`Equipos/antenas instalados`** ni en los estados **`Trunco en B&S`** o **`Trunco en Implementación`**.
     - Al seleccionar **`Editar`**, se abre el panel lateral titulado **`EDITAR`** con los datos actuales precargados.
     - **Eliminación individual de Frecuencias:** Dentro del selector múltiple **`Frecuencias`**, al pulsar la acción de quitar (`×`) sobre una frecuencia ya registrada, el sistema despliega un cuadro de confirmación con el mensaje **`"Estás seguro de eliminar este item"`**. Si el usuario confirma, el sistema verifica si dicha frecuencia ya tiene celdas físicas asociadas en la etapa de Búsqueda. Si posee celdas vinculadas, bloquea la remoción mostrando la alerta **`"Celdas asociadas existentes"`**; en caso contrario, desvincula la frecuencia y notifica **`"Frecuencia eliminada correctamente."`**.
     - **Guardado de cambios:** Al pulsar **`GUARDAR`**, el sistema valida que exista al menos una frecuencia seleccionada y que se cumplan las reglas de obligatoriedad según el **`Origen de alta de sitio *`**. Si el usuario modificó el **`Origen de alta de sitio *`** (por ejemplo, de *Plan de Obras* a *Reubicación* o viceversa), el sistema actualiza automáticamente el prefijo del **`Código Req. Alta`** (`REQ-ALTA-PLAN-...` $\leftrightarrow$ `REQ-ALTA-REUB-...`), persiste las nuevas frecuencias agregadas y muestra el mensaje **`"Los datos se han guardado correctamente."`**.
  5. **Eliminación Lógica de Requerimiento en Estado Inicial (`Eliminar`) y Truncamiento Temprano (`Truncar`):**
     - **Eliminación (`Eliminar`):** Habilitada para el **`Planificador`** exclusivamente cuando el **`Estado de req. alta`** es **`Por asignar`**. Abre el panel lateral **`ELIMINAR`** mostrando la advertencia **`"¿Esta seguro que desea eliminar? esta acción no se puede revertir !"`**, un campo **`Observacion (opcional)`** y el botón **`REGISTRAR`**. Al confirmar, da de baja lógica el requerimiento y su seguimiento inicial, persiste formalmente el motivo u observación ingresada en la bitácora/auditoría del requerimiento eliminado, lo retira de todas las bandejas operativas y muestra el mensaje **`"Se elimino el requerimiento de alta con codigo: <Código Req. Alta>"`**.
     - **Truncamiento Temprano (`Truncar`):** Habilitado para usuarios con el permiso **`Truncar req. alta`** exclusivamente cuando el **`Estado de req. alta`** es **`Asignado`**. Abre el panel lateral **`RECHAZAR`** con el campo **`Motivo de rechazo(opcional)`** y el botón **`REGISTRAR`**. Al confirmar, el sistema registra el movimiento de rechazo temprano con la fecha actual y el motivo indicado, transiciona el estado del Requerimiento de Alta a **`Trunco en B&S`** y, si el requerimiento ya tenía un Código Único vinculado en el inventario maestro, actualiza el estado de requerimiento de dicho Código Único a **`Trunco en B&S`** y asegura que el sitio permanezca en estado **Inactivo** e **Inoperativo**, notificando **`"Se rechazo el requerimiento de alta con codigo: <Código Req. Alta>"`**.
  6. **Asociación / Desasociación de Código Único (`Asociar Codigo Único`) y Auditoría (`Ver Log`):**
     - **Asociar / Desasociar Código Único:** Disponible para el rol **`Administrador`** (con permiso `Asociar Codigo Unico a Req. Alta`). Abre el panel lateral **`Asociar Codigo Único`** con el selector buscable y limpiable **`Código unico`**. Si el administrador elige un Código Único del inventario maestro y pulsa **`REGISTRAR`**, el sistema verifica que dicho Código Único no esté vinculado a otro Requerimiento de Alta distinto: si ya está ocupado, rechaza la operación con el mensaje **`"El codigo unico ya tiene asociado un codigo de requerimiento de alta."`**; si está libre, lo vincula al requerimiento, marca su origen de inventario como **`busqueda-saneamiento`** y notifica **`"Actualizado correctamente."`**. Si el administrador limpia el selector (`×`) dejando el campo vacío y pulsa **`REGISTRAR`**, el sistema desvincula el Código Único actual, restablece su origen a **`frontend`** y confirma **`"Actualizado correctamente."`**.
     - **Ver Log de Acciones:** Disponible para el **`Planificador`**. Abre la ventana modal **`Log de acciones`** que lista cronológicamente los hitos de auditoría del requerimiento (**`Usuario`**, **`Fecha`** y **`Acción`** con etiquetas estandarizadas en español: `Crear` / `Creado`, `Asignar` / `Asignado` y `Truncar` / `Truncado`).

- **Paso previo en la operación (✅ Entregado):**  
  El Planificador de Red crea un Requerimiento de Alta de sitio (para orígenes de Plan o Reubicación en `HU-SIT-044`, contando previamente con el Inventario Maestro de Códigos Únicos `HU-SIT-001`, el catálogo de Proyectos B&S `HU-SIT-043` y el catálogo de Frecuencias/Tecnologías `HU-SIT-063`), o el usuario navega directamente a **`Búsqueda y Saneamiento`** $\rightarrow$ Etapa 1: **`Gestión de Requerimiento de Alta`** $\rightarrow$ sub-pestaña **`LISTADO DE REQUERIMIENTOS DE ALTA`**.

- **Paso posterior en la operación (✅ Entregado):**  
  El **`Designador`** o **`Administrador`** marca las casillas de selección (`Checkbox`) de uno o varios requerimientos en estado **`Por asignar`**, **`Trunco en B&S`** o **`Trunco en Implementación`** y pulsa el botón **`ASIGNAR SELECCIONADOS`**, transfiriendo los registros seleccionados hacia la Etapa 2 (**`Recepción y Designación de Sitio`**, cubierta en `HU-SIT-046`) para asignarles empresa constructora/torrera y generar su Código de Seguimiento (`CSA-...` o `CSR-...`).

- **Premisa de Estado Operativo (✅ Entregado):**  
  - **Consulta de bandeja:** Requiere el permiso `Visualizar Codigo Unico Bs` y filtra registros según el alcance de empresa del usuario (totalidad para Integratel / `Visualizar Todos Codigos Unicos Bs`; solo asignados a su empresa para Empresas Colaboradoras).
  - **Selección para designación (`Checkbox`):** Habilitada solo para roles `Administrador` o `Designador` y únicamente en filas con estado `Por asignar`, `Trunco en B&S` o `Trunco en Implementación`.
  - **Edición (`Editar`):** Habilitada para `Planificador` (y `Administrador` con permiso `Crear Req. Alta`) solo si la etapa de alta es distinta de `Equipos/antenas instalados` y el estado no es `Trunco en B&S` ni `Trunco en Implementación`.
  - **Eliminación (`Eliminar`):** Habilitada para `Planificador` (permiso `Crear Req. Alta`) exclusivamente cuando el estado es `Por asignar`.
  - **Truncamiento temprano (`Truncar`):** Habilitado exclusivamente cuando el estado es `Asignado` y el usuario posee el permiso `Truncar req. alta`.
  - **Asociación de Código Único (`Asociar Codigo Único`):** Habilitada para el rol `Administrador` (permiso `Asociar Codigo Unico a Req. Alta`) validando relación 1 a 1 con el inventario maestro.

### Diagrama de Flujo Operativo (Mermaid)

```mermaid
flowchart TD
    Start(["🟢 Ingreso a Sub-pestaña:<br>Listado de Requerimientos de Alta"]) --> LoadGrid["Cargar bandeja paginada (10 filas)<br>con el último seguimiento vigente por Req. Alta<br>según alcance de empresa del usuario"]

    LoadGrid --> UserAction{"¿Acción del usuario<br>en la bandeja?"}

    %% Rama 1: Filtros
    UserAction -- "Filtrar / Limpiar filtro" --> ApplyFilter["Aplicar filtros: Código Req. Alta,<br>Nombre estación, Código Seguimiento,<br>Estado Req. Alta"]
    ApplyFilter --> LoadGrid

    %% Rama 2: Selección Múltiple para Designación
    UserAction -- "Marcar Checkboxes<br>(Rol: Designador / Administrador)" --> CheckEligible{"¿Estado es Por asignar,<br>Trunco en B&S o<br>Trunco en Implementación?"}
    CheckEligible -- "Sí" --> EnableBatchBtn["Habilitar botón superior<br>ASIGNAR SELECCIONADOS"]
    EnableBatchBtn --> GoToStage2(["👉 Redirigir a Etapa 2:<br>Recepción y Designación de Sitio (HU-SIT-046)"])

    %% Rama 3: Menú contextual Ver Detalle
    UserAction -- "Menú (⋮) -> Ver detalle" --> OpenDetail["Abrir panel lateral DETALLE<br>(Todos los campos en solo lectura +<br>Bloques Observaciones / Rechazado)"]
    OpenDetail --> EndFlow(["🔴 Fin de consulta"])

    %% Rama 4: Menú contextual Editar
    UserAction -- "Menú (⋮) -> Editar<br>(Estado != Trunco y Etapa != Equipos instalados)" --> OpenEdit["Abrir panel lateral EDITAR<br>con datos y frecuencias precargadas"]
    OpenEdit --> EditAction{"¿Acción en<br>panel EDITAR?"}
    EditAction -- "Quitar chip de Frecuencia (×)" --> ConfirmDelFreq{"Modal: ¿Estás seguro de<br>eliminar este item?"}
    ConfirmDelFreq -- "Confirmar" --> HasCells{"¿La frecuencia tiene<br>celdas físicas asociadas?"}
    HasCells -- "Sí" --> BlockDelFreq["Bloquear eliminación:<br>'Celdas asociadas existentes'"] --> OpenEdit
    HasCells -- "No" --> DoDelFreq["Eliminar frecuencia:<br>'Frecuencia eliminada correctamente.'"] --> OpenEdit
    EditAction -- "Pulsar GUARDAR" --> ValEdit{"¿Cumple campos obligatorios<br>y al menos 1 frecuencia?"}
    ValEdit -- "No" --> ErrEdit["Mostrar alerta de validación<br>correspondiente"] --> OpenEdit
    ValEdit -- "Sí" --> SaveEdit["Actualizar Req. Alta, ajustar prefijo<br>si cambió Origen y guardar nuevas frecuencias:<br>'Los datos se han guardado correctamente.'"] --> LoadGrid

    %% Rama 5: Menú contextual Eliminar
    UserAction -- "Menú (⋮) -> Eliminar<br>(Solo en estado 'Por asignar')" --> OpenDelete["Abrir panel lateral ELIMINAR<br>con campo Observacion (opcional)"]
    OpenDelete --> DoDelete["Confirmar REGISTRAR:<br>Baja lógica de Req. Alta y seguimiento inicial<br>+ persistir observación en bitácora<br>'Se elimino el requerimiento de alta con codigo: ...'"] --> LoadGrid

    %% Rama 6: Menú contextual Truncar
    UserAction -- "Menú (⋮) -> Truncar<br>(Solo en estado 'Asignado')" --> OpenTruncate["Abrir panel lateral RECHAZAR<br>con campo Motivo de rechazo(opcional)"]
    OpenTruncate --> DoTruncate["Confirmar REGISTRAR:<br>Cambiar estado a 'Trunco en B&S',<br>registrar motivo/fecha y actualizar Código Único<br>'Se rechazo el requerimiento de alta con codigo: ...'"] --> LoadGrid

    %% Rama 7: Menú contextual Asociar Código Único
    UserAction -- "Menú (⋮) -> Asociar Codigo Único<br>(Rol: Administrador)" --> OpenAssoc["Abrir panel lateral Asociar Codigo Único<br>con selector buscable y limpiable"]
    OpenAssoc --> HasCUSelected{"¿Seleccionó un<br>Código Único o limpió?"}
    HasCUSelected -- "Seleccionó Código Único" --> CheckCUFree{"¿Código Único ya está<br>asociado a otro Req. Alta?"}
    CheckCUFree -- "Sí" --> ErrCUUsed["Bloquear asociación:<br>'El codigo unico ya tiene asociado un<br>codigo de requerimiento de alta.'"] --> OpenAssoc
    CheckCUFree -- "No" --> SaveAssoc["Vincular Código Único al Req. Alta<br>(origen: busqueda-saneamiento):<br>'Actualizado correctamente.'"] --> LoadGrid
    HasCUSelected -- "Limpió selector (vacío)" --> SaveDisassoc["Desvincular Código Único del Req. Alta<br>(origen: frontend):<br>'Actualizado correctamente.'"] --> LoadGrid

    %% Rama 8: Menú contextual Ver Log
    UserAction -- "Menú (⋮) -> Ver Log" --> OpenLog["Abrir modal 'Log de acciones'<br>(Usuario, Fecha, Acción)"]
    OpenLog --> EndFlow
```

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1. Barra Superior de Filtros y Acciones Masivas

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **`Código Req. Alta`** | Caja de texto con acción de limpieza (`×`) | No | Permite búsqueda por coincidencia parcial sobre el código del Requerimiento de Alta (Ej: `REQ-ALTA-PLAN-2026&11-1135`). Al pulsar el icono `×`, limpia el texto y recarga automáticamente la bandeja en la página 1. | ✅ Dato entregado. |
| **`Nombre estación`** | Caja de texto con acción de limpieza (`×`) | No | Permite búsqueda por coincidencia parcial sobre el nombre de estación planning (Ej: `LUNA_LUMINOSA`). Al pulsar el icono `×`, limpia el texto y recarga automáticamente la bandeja en la página 1. | ✅ Dato entregado. |
| **`Codigo Seguimiento`** | Caja de texto con acción de limpieza (`×`) | No | Permite búsqueda por coincidencia parcial sobre el código de seguimiento (Ej: `CSA-TOR-COLO-2026&10-539-6`). Al pulsar el icono `×`, limpia el texto y recarga automáticamente la bandeja en la página 1. | ✅ Dato entregado. |
| **`Estado Req. Alta`** | Lista desplegable con acción de limpieza (`×`) | No | Selección simple alimentada del catálogo de 9 estados: `Por asignar`, `Asignado`, `En Proceso B&S`, `Finalizado B&S`, `En Proceso de Implementación`, `Finalizado Implementación`, `Trunco en B&S`, `Trunco en Implementación`, `En inicio de implementación`. Permite limpiar con `×`. | ✅ Dato entregado. |
| **`FILTRAR`** | Botón Primario (Submit de consulta) | No | Ejecuta la consulta paginada combinando los cuatro filtros anteriores y reinicia el paginador a la página 1. | ✅ Dato entregado. |
| **`ASIGNAR SELECCIONADOS`** | Botón de Acción Masiva | Condicional | Permanece deshabilitado por defecto. Se habilita al marcar al menos un registro elegible en la grilla y, al pulsarlo, redirige a la Etapa 2 (`Recepción y Designación de Sitio` — `HU-SIT-046`) precargando los requerimientos seleccionados. | ✅ Dato entregado. |

### 3.2. Columnas de la Grilla Paginada (`LISTADO DE REQUERIMIENTOS DE ALTA`)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Columna 1: Control de Fila (`Checkbox` + Menú `⋮` + Indicador)** | Casilla de verificación + Menú contextual (`⋮`) + Indicador circular con tooltip | Automático | - **`Checkbox`:** Visible en cabecera y filas solo para roles `Administrador` o `Designador`; a nivel de fila solo se muestra si el estado es `Por asignar`, `Trunco en B&S` o `Trunco en Implementación`.<br>- **Menú (`⋮`):** Despliega acciones según rol y estado (ver 3.3).<br>- **Indicador:** Si es origen `Reubicación` en movimiento inicial sin etapa de alta, muestra indicador circular con tooltip del estado de validación. | ✅ Dato entregado. |
| **Columna 2: `Código Req. Alta`** | Texto en celda (Solo lectura) | **Sí** | Identificador único de negocio del requerimiento (`REQ-ALTA-PLAN-AAAA&MM-ID` o `REQ-ALTA-REUB-AAAA&MM-ID`). | ✅ Dato entregado. |
| **Columna 3: `Nombre de Estación`** | Texto en celda (Solo lectura) | **Sí** | Nombre de planificación asignado a la estación en mayúsculas (Ej: `COMIDA_TRADICIONAL`, `LUNA_LUMINOSA`). | ✅ Dato entregado. |
| **Columna 4: `Tipo de estación`** | Texto en celda (Solo lectura) | **Sí** | Tipo de estación radioeléctrica configurada en el requerimiento (`EBC`, `HBTS`). | ✅ Dato entregado. |
| **Columna 5: `Latitud Probable`** | Texto numérico en celda (Solo lectura) | **Sí** | Coordenada geográfica de latitud probable en formato decimal con signo (Ej: `-12.654654`). | ✅ Dato entregado. |
| **Columna 6: `Longitud Probable`** | Texto numérico en celda (Solo lectura) | **Sí** | Coordenada geográfica de longitud probable en formato decimal con signo (Ej: `-12.456456`). | ✅ Dato entregado (Etiqueta visual corregida y confirmada como `Longitud Probable`). |
| **Columna 7: `Cod. Seguimiento`** | Texto en celda (Solo lectura) | Condicional | Vacío cuando el requerimiento está en estado `Por asignar`. Muestra el código del último seguimiento (`CSA-...` o `CSR-...`) una vez asignado en Etapa 2 (`HU-SIT-046`). | ✅ Dato entregado. |
| **Columna 8: `Estado de req. alta`** | Texto en celda (Solo lectura) | **Sí** | Estado operativo vigente del último seguimiento del requerimiento (`Por asignar`, `Asignado`, `En Proceso B&S`, `Finalizado B&S`, `Trunco en B&S`, etc.). | ✅ Dato entregado. |
| **Columna 9: `Etapa de alta`** | Texto en celda (Solo lectura) | Condicional | Vacío cuando el estado es `Por asignar`. Muestra la etapa actual del flujo B&S a partir de su asignación (`Gestion Busqueda`, `Gestion Proyecto`, `Gestion Administrativa`, etc.). | ✅ Dato entregado. |
| **Columna 10: `Fecha creación`** | Texto fecha/hora en celda (Solo lectura) | **Sí** | Marca de tiempo de creación del registro en formato `AAAA-MM-DD HH:mm:ss`. | ✅ Dato entregado. |
| **Columna 11: `Usuario creación`** | Texto en celda (Solo lectura) | **Sí** | Apellidos y nombres del usuario creador del requerimiento (Ej: `SOPORTE SOPORTE`, `GONZALES ARANA`). | ✅ Dato entregado. |
| **Paginador Inferior** | Controles Anterior (`←`) / Siguiente (`→`) + Leyenda | Automático | Paginación de 10 registros por página con leyenda `Página X de Y de un total de Z`. | ✅ Dato entregado. |

### 3.3. Acciones del Menú Contextual (`⋮`) por Fila

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Opción `Ver detalle`** | Ítem de menú contextual (`⋮`) | N/A | Visible para el rol **`Planificador`** en cualquier estado y etapa. Abre el panel lateral derecho **`DETALLE`** en modo solo lectura. | ✅ Dato entregado. |
| **Opción `Editar`** | Ítem de menú contextual (`⋮`) | N/A | Visible para **`Planificador`** (y permitido en servidor para **`Administrador`** con permiso `Crear Req. Alta`) cuando la **`Etapa de alta`** es distinta de `Equipos/antenas instalados` y el **`Estado de req. alta`** no es `Trunco en B&S` ni `Trunco en Implementación`. Abre el panel lateral **`EDITAR`**. | ✅ Dato entregado. |
| **Opción `Truncar`** | Ítem de menú contextual (`⋮`) | N/A | Visible exclusivamente cuando el **`Estado de req. alta`** es **`Asignado`** y el usuario posee el permiso **`Truncar req. alta`**. Abre el panel lateral **`RECHAZAR`**. | ✅ Dato entregado. |
| **Opción `Eliminar`** | Ítem de menú contextual (`⋮`) | N/A | Visible para **`Planificador`** (permiso `Crear Req. Alta`) exclusivamente cuando el **`Estado de req. alta`** es **`Por asignar`**. Abre el panel lateral **`ELIMINAR`**. | ✅ Dato entregado. |
| **Opción `Ver Log`** | Ítem de menú contextual (`⋮`) | N/A | Visible para **`Planificador`** en cualquier estado y etapa. Abre el diálogo modal centrado **`Log de acciones`**. | ✅ Dato entregado. |
| **Opción `Asociar Codigo Único`** | Ítem de menú contextual (`⋮`) | N/A | Visible para **`Administrador`** (permiso `Asociar Codigo Unico a Req. Alta`) en cualquier estado. Abre el panel lateral **`Asociar Codigo Único`**. | ✅ Dato entregado. |

### 3.4. Matriz de Campos de los Paneles Laterales (Drawers) y Modal

#### A. Panel Lateral `DETALLE` y Panel Lateral `EDITAR`

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **`CODIGO REQ. ALTA`** | Recuadro informativo en cabecera | Solo lectura | Muestra el código actual del requerimiento (Ej: `REQ-ALTA-PLAN-2026&11-1133`) en la esquina superior izquierda del panel. | ✅ Dato entregado. |
| **`ESTADO REQ. ALTA`** | Recuadro informativo en cabecera | Solo lectura | Muestra el estado actual del requerimiento (Ej: `Por asignar`) en la esquina superior derecha del panel. | ✅ Dato entregado. |
| **`Origen de alta de sitio *`** | Lista desplegable | **Sí** (en `EDITAR`) | Catálogo activo de orígenes (`Plan de Obras`, `Reubicación`, `Plan regulatorio`, `Plan Easy Macro`, etc.). Si en modo `EDITAR` cambia entre `Reubicación` y otro origen, regenera el prefijo del código (`REQ-ALTA-REUB-...` $\leftrightarrow$ `REQ-ALTA-PLAN-...`). | ✅ Dato entregado. |
| **`Año Proyecto`** | Lista desplegable | Condicional | Años asociados al origen seleccionado. Obligatorio únicamente cuando el origen es **`Plan de Obras`** o **`Plan regulatorio`** (no obligatorio para **`Plan Easy Macro`** ni **`Reubicación`**). | ✅ Dato entregado y confirmado por el funcional. |
| **`Nombre Proyecto **`** | Lista desplegable | Condicional | Proyectos activos filtrados por Origen y Año. Visible cuando el origen es distinto de `Plan regulatorio`. Obligatorio únicamente cuando el origen es **`Plan de Obras`** (no obligatorio para **`Plan Easy Macro`** ni **`Reubicación`**). | ✅ Dato entregado y confirmado por el funcional. |
| **`Código unico (Anterior)`** | Selector buscable asíncrono + tooltip | Condicional | Visible y obligatorio solo si `Origen de alta de sitio *` = `Reubicación`. Incluye icono informativo con tooltip `"Escriba o seleccione un código único"`. | ✅ Dato entregado. |
| **`Motivo de reubicación *`** | Lista desplegable | Condicional | Visible y obligatorio solo si `Origen de alta de sitio *` = `Reubicación` (`Problemas con el Propietario`, `Problemas con el Entorno social`, `Problemas Legales`, `Optimización de Renta`, `Colapso de infraestructura`, `Otros`). | ✅ Dato entregado. |
| **`Argumento de reubicación`** | Caja de texto | No | Visible solo si `Origen de alta de sitio *` = `Reubicación`. Permite ingresar texto libre. | ✅ Dato entregado. |
| **`Tipo de estacion *`** | Lista desplegable | **Sí** (en `EDITAR`) | Valores: `EBC`, `HBTS`. Si es `EBC`, muestra el campo `Subtipo`. Si es `HBTS`, muestra el campo `Código unico (Banda Base)`. | ✅ Dato entregado. |
| **`Subtipo`** | Lista desplegable | No | Visible solo si `Tipo de estacion *` = `EBC` (`MACRO-CELDA`, `MICRO-CELDA`, `PICO-CELDA`, `FEMTO-CELDA`). | ✅ Dato entregado. |
| **`Código unico (Banda Base)`** | Selector buscable asíncrono | No | Visible solo si `Tipo de estacion *` = `HBTS`. Busca Códigos Únicos en el inventario maestro. | ✅ Dato entregado. |
| **`Nombre estación *`** | Caja de texto | **Sí** (en `EDITAR`) | Precarga el nombre de estación planning (Ej: `LUNA_LUMINOSA`) y permite su edición manual. | ✅ Dato entregado. |
| **`Latitud probable *`** | Caja de texto numérica | **Sí** (en `EDITAR`) | Coordenada decimal en rango `[-90, 90]`. | ✅ Dato entregado. |
| **`Longitud probable *`** | Caja de texto numérica | **Sí** (en `EDITAR`) | Coordenada decimal en rango `[-180, 180]`. | ✅ Dato entregado. |
| **`Altura ideal *`** | Caja de texto numérica | No (en validación de edición) | Número entero positivo (metros). | ✅ Dato entregado. |
| **`Radio (m) **`** | Caja de texto numérica | No (en validación de edición) | Número entero positivo (metros). | ✅ Dato entregado. |
| **`Proveedor (Vendor) de Equipamiento RF`** | Lista desplegable limpiable (`×`) | No | Catálogo de empresas tipo Vendor RF (Ej: `NOKIA SOLUTIONS AND NETWORKS PERU S.A.`, `HUAWEI DEL PERU SAC`). | ✅ Dato entregado. |
| **`Frecuencias`** | Selector múltiple de etiquetas con eliminación individual (`×`) | **Sí** (mínimo 1 en `EDITAR`) | Catálogo de Tecnologías - Frecuencias (Ej: `GSM - 850`, `LTE - 700`). En modo `EDITAR`, al pulsar `×` sobre un chip abre el modal `"Estás seguro de eliminar este item"` y verifica en servidor que no posea celdas físicas asociadas antes de eliminarlo. | ✅ Dato entregado. |
| **Bloque `OBSERVACIONES`** | Lista histórica de tarjetas | Solo lectura | Visible únicamente en modo `DETALLE` cuando el seguimiento registra observaciones en sus movimientos (Fecha, Etapa de alta, Estado de validación y Observación). | ✅ Dato entregado. |
| **Bloque `RECHAZADO`** | Bloque informativo | Solo lectura | Visible únicamente en modo `DETALLE` cuando el seguimiento registra datos de rechazo/truncamiento (`Fecha Rechazo` y `Motivo Rechazo`). | ✅ Dato entregado. |
| **Botón `GUARDAR`** | Botón Primario (Submit) | **Sí** (en `EDITAR`) | Visible únicamente en modo `EDITAR`. Ejecuta las validaciones de obligatoriedad y guarda los cambios del requerimiento. | ✅ Dato entregado. |

#### B. Panel Lateral `ELIMINAR`, Panel Lateral `RECHAZAR` (`Truncar`), Panel Lateral `Asociar Codigo Único` y Modal `Log de acciones`

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **[Panel `ELIMINAR`] Mensaje de Advertencia** | Texto fijo de advertencia | Solo lectura | Muestra el texto: `"¿Esta seguro que desea eliminar? esta acción no se puede revertir !"`. | ✅ Dato entregado. |
| **[Panel `ELIMINAR`] `Observacion (opcional)`** | Caja de texto | No | Permite ingresar una nota o motivo de eliminación (Ej: `Se elimina porque se creo por error.`), el cual se persiste formalmente en la bitácora / historial de auditoría del requerimiento eliminado. | ✅ Dato entregado y confirmado por el funcional. |
| **[Panel `ELIMINAR`] Botón `REGISTRAR`** | Botón Primario (Submit) | **Sí** | Ejecuta la baja lógica del Requerimiento de Alta y de su seguimiento en estado `Por asignar`, guarda la observación en la bitácora, cierra el panel y recarga la bandeja. | ✅ Dato entregado. |
| **[Panel `RECHAZAR`] `Motivo de rechazo(opcional)`** | Caja de texto | No | Permite ingresar el motivo de truncamiento temprano cuando el requerimiento está en estado `Asignado`. | ✅ Dato entregado. |
| **[Panel `RECHAZAR`] Botón `REGISTRAR`** | Botón Primario (Submit) | **Sí** | Cambia el estado del requerimiento a `Trunco en B&S`, registra la fecha y motivo de rechazo, actualiza el Código Único vinculado (si existe) a `Trunco en B&S` (`Inactivo` / `Inoperativo`) y recarga la bandeja. | ✅ Dato entregado. |
| **[Panel `Asociar Codigo Único`] `Código unico`** | Selector buscable asíncrono y limpiable (`×`) | No (vacío desasocia) | Precarga el Código Único actualmente asociado (si existe, ej: `LI07401`). Permite buscar y seleccionar un Código Único activo o limpiar la selección (`×`). | ✅ Dato entregado. |
| **[Panel `Asociar Codigo Único`] Botón `REGISTRAR`** | Botón Primario (Submit) | **Sí** | Si se seleccionó un Código Único, valida unicidad 1 a 1 y lo vincula (`busqueda-saneamiento`). Si se envió vacío, desvincula el Código Único actual (`frontend`). | ✅ Dato entregado. |
| **[Modal `Log de acciones`] Tabla (`Usuario`, `Fecha`, `Acción`) y Botón `Salir`** | Tabla informativa de 3 columnas + Botón de cierre | Solo lectura | Muestra los hitos auditados del requerimiento con fecha en formato `dd/MM/yyyy hh:mm a` y la columna `Acción` estandarizada en español (`Crear` / `Creado`, `Asignar` / `Asignado`, `Truncar` / `Truncado`). | ✅ Dato entregado y confirmado por el funcional. |

> 🚫 **Fuera de Alcance para esta HU:**
> - El formulario de creación inicial de Requerimientos de Alta e importación de archivos de sustento iniciales (cubierto en `HU-SIT-044`).
> - La pantalla de Recepción y Designación de Sitio donde se asigna la empresa constructora/torrera y se genera el Código de Seguimiento (cubierta en `HU-SIT-046`).
> - El registro de candidatos, validación técnica de RF/Renta y creación de celdas físicas en la Etapa 3 de Gestión de Búsqueda (cubiertos en `HU-SIT-047` y `HU-SIT-048`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeo de las reglas del catálogo `01_glosario/reglas_negocio/` y reglas específicas validadas para `HU-SIT-045`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | **Unicidad 1 a 1 en Asociación de Código Único (`RN-SIT-045-07`)** | Un Código Único del inventario maestro solo puede estar vinculado a un único Requerimiento de Alta a la vez. Si ya pertenece a otro requerimiento distinto, se bloquea la asociación con `"El codigo unico ya tiene asociado un codigo de requerimiento de alta."`. Al asociar pasa su origen a `busqueda-saneamiento`; al desasociar retorna a `frontend`. | ✅ Validado. |
| **`RN-SIT-005`** | **Obligatoriedad Condicional por Origen de Alta** | En la edición del requerimiento, si el origen es `Plan de Obras` se exige `Año Proyecto` y `Nombre Proyecto **`; si es `Plan regulatorio` se exige `Año Proyecto`; si es `Reubicación` se exige `Código unico (Anterior)` y `Motivo de reubicación *`. Para `Plan Easy Macro` no son obligatorios `Año Proyecto` ni `Nombre Proyecto **`. | ✅ Validado y confirmado por el funcional. |
| **`RN-SIT-006`** | **Integridad de Frecuencias y Protección de Celdas (`RN-SIT-045-04`)** | Todo Requerimiento de Alta debe mantener al menos una frecuencia seleccionada (`"Debes seleccionar al menos una frecuencia"`). Al intentar eliminar una frecuencia existente en `EDITAR`, el sistema verifica si tiene celdas físicas asociadas en B&S; si existen, bloquea la eliminación con `"Celdas asociadas existentes"`. | ✅ Validado. |
| **`RN-SIT-013`** / **`RN-SIT-020`** | **Truncamiento Temprano en Estado `Asignado` (`RN-SIT-045-06`)** | La acción `Truncar` solo procede cuando el requerimiento está en estado `Asignado` y el usuario posee el permiso `Truncar req. alta`. Transiciona el requerimiento a `Trunco en B&S`, guarda fecha y motivo de rechazo, y si tiene Código Único vinculado lo actualiza a `Trunco en B&S` con estado `Inactivo` e `Inoperativo`. | ✅ Validado. |
| **`RN-SIT-019`** | **Elegibilidad de Selección para Designación (`RN-SIT-045-02`)** | Solo los roles `Administrador` o `Designador` visualizan las casillas `Checkbox`, y únicamente pueden marcarse filas cuyo estado sea `Por asignar`, `Trunco en B&S` o `Trunco en Implementación` para habilitar el botón `ASIGNAR SELECCIONADOS` hacia `HU-SIT-046`. | ✅ Validado. |
| **`RN-SIT-023`** / **`RN-SIT-024`** | **Restricción de Edición y Recálculo de Prefijo (`RN-SIT-045-03`)** | El requerimiento puede editarse mientras su etapa sea distinta de `Equipos/antenas instalados` y su estado no sea `Trunco en B&S` ni `Trunco en Implementación`. Si cambia el origen entre `Reubicación` y otro plan, actualiza el prefijo `REQ-ALTA-REUB-AAAA&MM-ID` $\leftrightarrow$ `REQ-ALTA-PLAN-AAAA&MM-ID` conservando su correlativo. | ✅ Validado. |
| **`RN-GLO-002`** | **Alcance de Visibilidad por Empresa y Auditoría (`RN-SIT-045-01`)** | Requiere permiso `Visualizar Codigo Unico Bs`. Usuarios de Integratel o con permiso `Visualizar Todos Codigos Unicos Bs` ven todos los registros; Empresas Colaboradoras ven solo los asignados a su empresa. El modal `Log de acciones` audita Usuario, Fecha y Acción en español (`Crear` / `Creado`, `Asignar` / `Asignado`, `Truncar` / `Truncado`). | ✅ Validado y confirmado por el funcional. |
| **`RN-GLO-006`** | **Baja Lógica en Estado `Por asignar` y Bitácora (`RN-SIT-045-05`)** | Un Requerimiento de Alta solo puede eliminarse cuando su estado es estrictamente `Por asignar`. Aplica baja lógica tanto al requerimiento como a su seguimiento inicial y persiste formalmente el texto de `Observacion (opcional)` en la bitácora/auditoría del requerimiento eliminado. | ✅ Validado y confirmado por el funcional. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-045-03`: *"Frecuencia eliminada correctamente."* (Al eliminar exitosamente una frecuencia sin celdas asociadas en el panel `EDITAR`).
  - `MSG-SIT-045-08`: *"Los datos se han guardado correctamente."* (Al actualizar satisfactoriamente los datos del Requerimiento de Alta en el panel `EDITAR`).
  - `MSG-SIT-045-10`: *"Se elimino el requerimiento de alta con codigo: {codigo_req_alta}"* (Al confirmar la baja lógica de un Requerimiento de Alta en estado `Por asignar`).
  - `MSG-SIT-045-11`: *"Se rechazo el requerimiento de alta con codigo: {codigo_req_alta}"* (Al confirmar el truncamiento temprano de un Requerimiento de Alta en estado `Asignado`).
  - `MSG-SIT-045-13`: *"Actualizado correctamente."* (Al asociar o desasociar satisfactoriamente un Código Único en el panel `Asociar Codigo Único`).

- **Mensajes de Confirmación y Advertencia (Modal / UI):**
  - `MSG-SIT-045-01`: *"Estás seguro de eliminar este item"* (Modal de confirmación al pulsar `×` sobre un chip de frecuencia en el panel `EDITAR`).
  - `MSG-SIT-045-09`: *"¿Esta seguro que desea eliminar? esta acción no se puede revertir !"* (Texto fijo de advertencia mostrado dentro del panel lateral `ELIMINAR`).

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-045-02`: *"Celdas asociadas existentes"* (Al confirmar la eliminación de una frecuencia que ya posee celdas físicas registradas en B&S).
  - `MSG-SIT-045-04`: *"Debes seleccionar al menos una frecuencia"* (Al pulsar `GUARDAR` en `EDITAR` sin ninguna frecuencia seleccionada).
  - `MSG-SIT-045-05`: *"El Nombre Proyecto es obligatorio"* (Al pulsar `GUARDAR` en `EDITAR` con origen `Plan de Obras` sin `Nombre Proyecto **`).
  - `MSG-SIT-045-06`: *"El Año Proyecto es obligatorio"* (Al pulsar `GUARDAR` en `EDITAR` con origen `Plan de Obras` o `Plan regulatorio` sin `Año Proyecto`).
  - `MSG-SIT-045-07`: *"El nombre de estacion es obligatorio."* (Al pulsar `GUARDAR` en `EDITAR` dejando vacío el campo `Nombre estación *`).
  - `MSG-SIT-045-12`: *"El codigo unico ya tiene asociado un codigo de requerimiento de alta."* (Al intentar asociar un Código Único que ya pertenece a otro Requerimiento de Alta distinto).

- ✅ **Estado del Catálogo de Mensajes:** Todos los textos de éxito, confirmación, advertencia y error se encuentran relevados y validados.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja General `LISTADO DE REQUERIMIENTOS DE ALTA` con Filtros y Acciones Masivas
* **Archivo local:** [`assets/bandeja_listado_req_alta_filtros.jpg`](assets/bandeja_listado_req_alta_filtros.jpg)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la vista completa de la sub-pestaña `LISTADO DE REQUERIMIENTOS DE ALTA` con los cuatro filtros superiores (`Código Req. Alta`, `Nombre estación`, `Codigo Seguimiento`, `Estado Req. Alta`), el botón `FILTRAR`, el botón `ASIGNAR SELECCIONADOS`, la grilla paginada con casillas `Checkbox` en registros en estado `Por asignar` y el paginador inferior (`Página 1 de 110 de un total de 1097`).
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma distribución funcional de filtros, selección múltiple condicionada por rol/estado y paginación de 10 registros por página, corrigiendo el encabezado de la sexta columna a `Longitud Probable`.

![Bandeja Listado de Requerimientos de Alta con Filtros](assets/bandeja_listado_req_alta_filtros.jpg)

### Referencia Visual 02: Grilla Paginada con Requerimientos en Múltiples Estados y Etapas
* **Archivo local:** [`assets/listado_req_alta_busqueda_saneamiento.png`](assets/listado_req_alta_busqueda_saneamiento.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Evidencia la coexistencia de requerimientos de origen Plan (`REQ-ALTA-PLAN-...`) y Reubicación (`REQ-ALTA-REUB-...`) en estados `Por asignar`, `Asignado`, `En Proceso B&S` y `Finalizado B&S`, mostrando los códigos de seguimiento (`CSA-...` / `CSR-...`) y las etapas de alta (`Gestion Busqueda`, `Gestion Proyecto`, `Gestion Administrativa`).
* **Comportamiento esperado en el nuevo sistema:** Conservar la agrupación por el último seguimiento vigente de cada Requerimiento de Alta y el ordenamiento descendente por antigüedad.

![Listado de Requerimientos de Alta en Búsqueda y Saneamiento](assets/listado_req_alta_busqueda_saneamiento.png)

### Referencia Visual 03: Menú Contextual de Tres Puntos (`⋮`) Desplegado por Fila
* **Archivo local:** [`assets/menu_acciones_req_alta.png`](assets/menu_acciones_req_alta.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el menú flotante de acciones por fila con las opciones `Ver detalle`, `Editar`, `Truncar`, `Ver Log` y `Asociar Codigo Único`.
* **Comportamiento esperado en el nuevo sistema:** Renderizar dinámicamente cada opción del menú contextual según las reglas de rol, permiso, estado y etapa definidas en la Sección 3.3.

![Menú de Acciones por Fila en Listado de Requerimientos de Alta](assets/menu_acciones_req_alta.png)

### Referencia Visual 04: Panel Lateral `EDITAR` de Requerimiento de Alta
* **Archivo local:** [`assets/formulario_editar_req_alta.png`](assets/formulario_editar_req_alta.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral `EDITAR` para el requerimiento `REQ-ALTA-PLAN-2026&11-1133` en estado `Por asignar`, con origen `Plan Easy Macro`, `Año Proyecto` (`2029`), `Nombre Proyecto **` (`Plan 171`), `Tipo de estacion *` (`EBC`), `Subtipo` (`MACRO-CELDA`), `Nombre estación *` (`LUNA_LUMINOSA`), coordenadas probables, `Altura ideal *` (`123`), `Radio (m) **` (`213`), `Proveedor (Vendor) de Equipamiento RF` (`NOKIA SOLUTIONS AND NETWORKS PERU S.A.`), chip de frecuencia `GSM - 850` con icono `×` y botón `GUARDAR`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la edición en panel lateral con confirmación y validación de celdas asociadas al quitar frecuencias, sin exigir como obligatorios `Año Proyecto` ni `Nombre Proyecto **` cuando el origen sea `Plan Easy Macro`.

![Formulario Editar Requerimiento de Alta](assets/formulario_editar_req_alta.png)

### Referencia Visual 05: Panel Lateral `ELIMINAR` de Requerimiento de Alta en Estado `Por asignar`
* **Archivo local:** [`assets/formulario_eliminar_req_alta.png`](assets/formulario_eliminar_req_alta.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral `ELIMINAR` sobre el requerimiento `REQ-ALTA-PLAN-2026&11-1134` en estado `Por asignar`, con el mensaje `"¿Esta seguro que desea eliminar? esta acción no se puede revertir !"`, el campo `Observacion (opcional)` y el botón `REGISTRAR`.
* **Comportamiento esperado en el nuevo sistema:** Ejecutar la baja lógica del requerimiento y de su seguimiento inicial, persistiendo formalmente el texto de `Observacion (opcional)` en la bitácora/historial de auditoría del requerimiento eliminado.

![Formulario Eliminar Requerimiento de Alta](assets/formulario_eliminar_req_alta.png)

### Referencia Visual 06: Panel Lateral `Asociar Codigo Único` a Requerimiento de Alta
* **Archivo local:** [`assets/formulario_asociar_codigo_unico_req_alta.png`](assets/formulario_asociar_codigo_unico_req_alta.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral `Asociar Codigo Único` sobre el requerimiento `REQ-ALTA-PLAN-2026&11-1135` en estado `Por asignar`, con el selector buscable y limpiable `Código unico` (`LI07401`) y el botón `REGISTRAR`.
* **Comportamiento esperado en el nuevo sistema:** Permitir al `Administrador` asociar un Código Único libre del inventario maestro (validando relación 1 a 1) o desasociarlo al limpiar el selector.

![Formulario Asociar Código Único a Requerimiento de Alta](assets/formulario_asociar_codigo_unico_req_alta.png)

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (si aplica):** Módulo Web de Sites Inventory — Ruta `/search-sanitation/req-alta` (Sub-pestaña `Listado de Requerimientos de Alta`)  
- **Jira / Ticket Origen:** `HL-SIT-003` / `HU-SIT-045`  
- **Figma / UX:** Basado en paridad funcional As-Is validada mediante capturas operativas en `04_borradores/HU-SIT-045/assets/`

### Matriz de Trazabilidad Documental del Repositorio

| Artefacto Relacionado | Ruta / Referencia en el Repositorio | Relación con `HU-SIT-045` |
| :--- | :--- | :--- |
| **Matriz de Procesos del Dominio Sites Inventory** | `02_contexto/matrices/matriz_sites_inventory.csv` | Delimitación de la Épica `HL-SIT-003` y alcance de `HU-SIT-045` dentro de la Fase 1 de Búsqueda y Saneamiento. |
| **Flujo de Proceso Oficial** | `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`) | Modela la Etapa 1 (*Gestión de Requerimiento de Alta*), el truncamiento temprano hacia `Trunco en B&S` y el pase a Etapa 2 (*Recepción y Designación*). |
| **Glosario del Dominio** | `01_glosario/dominios/sites_inventory.md` | Define los conceptos de *Requerimiento de Alta*, *Código de Seguimiento*, *Código Único*, estados y roles operativos. |
| **Catálogo de Reglas de Negocio** | `01_glosario/reglas_negocio/sites_inventory.md` y `01_glosario/reglas_negocio/globales.md` | Reglas `RN-SIT-002`, `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-013`, `RN-SIT-019`, `RN-SIT-020`, `RN-SIT-023`, `RN-SIT-024`, `RN-GLO-002` y `RN-GLO-006`. |
| **Historia Predecesora Inmediata** | `04_borradores/HU-SIT-044/HU-SIT-044-input.md` | Creación del Requerimiento de Alta en estado inicial `Por asignar`. |
