---
flow_id: "FLUJO-HUB-015"
name: "Flujo Oficial de Mantenimiento Motivos de Quiebre - No Robot"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.3.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-088"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "Quiebres/CatalogNoBot"
  permission_db_id: 437
  controller: "controllers/cf_quiebres/C_tipificacion_robot.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
  - "RN-FIJ-021"
  - "RN-FIJ-066"
  - "RN-FIJ-067"
  - "RN-FIJ-068"
---

# Flujo Oficial de Mantenimiento Motivos de Quiebre - No Robot (`Quiebres/CatalogNoBot`)

> **Identificador del Flujo:** `FLUJO-HUB-015`  
> **Propósito:** Gobernar la administración y parametrización del catálogo maestro de tipificaciones y motivos de quiebre manuales/operacionales (No Robot) para los dominios de Red Fija (2.0) y Móvil (2.1), definiendo áreas responsables, habilitación de liberación masiva y control de visibilidad según estado activo/inactivo en las bandejas de Órdenes de Compra.  
> **Ruta Legacy de Acceso:** `Quiebres/CatalogNoBot` (Permiso DB: 437 - Motivos Quiebre - No Robot, Módulo Padre 426: Mantenimiento)  
> **Dominio:** Red Fija / Quiebres Operacionales (`fija`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo

Permitir a los gestores y analistas de **Quiebres e Incidencias** la administración centralizada de las causales y motivos de quiebre no robotizados. El módulo provee las tipificaciones oficiales que utilizan los gestores en las bandejas de Órdenes de Compra (OC) para desviar solicitudes de Item Plan con incidencias hacia la bandeja de quiebres.

El módulo opera de manera homogénea bajo dos pestañas de dominio principales:
* **FIJA:** Catálogo correspondiente al entorno Fija 2.0.
* **MÓVIL:** Catálogo correspondiente al entorno Móvil 2.1 (+Despliegue).

Ambas pestañas comparten exactamente la misma estructura visual, controles de paginación (10 registros por vista), herramientas de exportación, buscador dinámico y opciones para crear y editar motivos mediante modal emergente.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Quiebres e Incidencias | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Navegación por Pestañas de Dominio (FIJA / MÓVIL)** | **A / R** | I | **S** |
| **2. Consulta Paginada y Búsqueda de Motivos ("Consultar")** | **A / R** | I | **S** |
| **3. Exportación y Utilidades de Grilla (PDF, Excel, CSV, Copiar, Imprimir)** | **A / R** | I | **S** |
| **4. Alta de Nuevo Motivo (Modal "Nuevo Motivo")** | **A / R** | I | **S** |
| **5. Edición y Actualización de Motivo (Modal "Editar Motivo")** | **A / R** | I | **S** |
| **6. Asignación de Co-Responsabilidad (GETEC / DESPLIEGUE)** | **A / R** | I | **R** |
| **7. Habilitación de Liberación Masiva y Control de Estado (Activo/Inactivo)** | **A / R** | I | **R / S** |

---

## 2. Diagramas del Proceso (Mermaid)

### 2.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor de Quiebres e Incidencias"]
        A(["🟢 Inicio: Consola Motivos Quiebre No Robot"]) --> act_cargar["📋 Carga de Consola Central (/Quiebres/CatalogNoBot)"]
        act_cargar --> act_tabs{"📊 Selección de Pestaña de Dominio"}

        %% Pestañas de Dominio
        act_tabs -- "Pestaña FIJA (Fija 2.0)" --> tab_fija["📋 Grilla Motivos Red Fija (#tblMotivosFija)"]
        act_tabs -- "Pestaña MÓVIL (Móvil 2.1)" --> tab_movil["📋 Grilla Motivos Red Móvil (#tblMotivosMovil)"]

        tab_fija & tab_movil --> act_grid_view["📄 Visualización de Tabla Paginada (10 registros por vista)<br>Columnas: NRO, Descripción, Estado, Liberación Masiva, Responsable, Acción"]

        act_grid_view --> act_tools{"⚙️ Acciones Generales en Consola"}

        %% Búsqueda
        act_tools -- "Filtrar por Texto" --> act_search["🔍 Ingresar Criterio en Input y clic en 'Consultar'"]
        act_search --> act_grid_view

        %% Exportación
        act_tools -- "Exportar Información" --> act_export{"📤 Selección de Utilidad"}
        act_export -- "PDF / Excel / CSV" --> act_download["💾 Descarga de Archivo"]
        act_export -- "Copiar / Imprimir" --> act_copy_print["📋 Portapapeles o Impresión Nativa"]

        %% Alta de Motivo
        act_tools -- "Botón Verde 'Crear nuevo motivo'" --> modal_nuevo["🟩 Apertura Modal Emergente: 'Nuevo Motivo'"]

        %% Edición por Fila
        act_tools -- "Botón Azul 'Editar' en Fila" --> modal_editar["🟦 Apertura Modal Emergente: 'Editar Motivo'"]

        %% Formulario del Modal
        modal_nuevo & modal_editar --> form_modal["📝 Formulario Modal de Motivo:<br>1. Descripción del motivo (Texto libre alfanumérico)<br>2. Responsable de quiebre (Checkboxes GETEC y/o DESPLIEGUE)<br>3. Liberación masiva? (Checkbox único)<br>4. Estado (Radio buttons Activo / Inactivo)"]

        form_modal --> act_modal_action{"❓ Acción en Modal"}
        act_modal_action -- "Botón Cerrar" --> act_cancel["❌ Cancelar Acción y Cerrar Modal sin Cambios"]
        act_modal_action -- "Botón Aceptar" --> val_frontend{"❓ ¿Descripción no vacía?"}

        val_frontend -- "No" --> err_desc["⚠️ Alerta: 'Debe ingresar la descripción del motivo'"]
        val_frontend -- "Sí" --> act_guardar["💾 Enviar Petición POST /Quiebres/CatalogNoBot/save"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Persistencia)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 437"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_load["📊 Carga Inicial de Registros vía M_motivo::getAll"]
        proc_load --> act_grid_view

        act_guardar --> proc_save["💾 Invocación M_motivo::insert (Transacción BD)"]
        proc_save --> proc_audit["📝 Registro Delta en Log de Auditoría (RN-GLO-002)"]
        proc_audit --> ok_msg["✅ Confirmación de Guardado Exitoso"]
        ok_msg --> refresh_grid["🔄 Refresco Automático de la Tabla de Motivos"]
    end

    subgraph sub_downstream ["Consumo Downstream (Bandejas de Órdenes de Compra y Quiebres)"]
        refresh_grid --> impact_oc{"⚙️ Impacto Operativo según Parámetros"}
        impact_oc -- "Estado Inactivo (RN-FIJ-066)" --> oc_hide["🚫 Ocultar Motivo de Desplegables en Bandejas de OC"]
        impact_oc -- "Liberación Masiva Activa (RN-FIJ-067)" --> quiebre_masivo["⚡ Habilitar Procesamiento en Lote vía Archivo Exportable"]
        oc_hide & quiebre_masivo --> F(["🔴 Fin de Ciclo Operativo"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Quiebres e Incidencias
    participant UI as Consola Web (v_mant_motivos_quiebre_no_bot)
    participant CTRL as Controlador C_tipificacion_robot
    participant MDL as Modelo M_motivo
    participant DB as Base de Datos (motivo, log_auditoria)

    %% 1. Acceso y validación RBAC
    U->>UI: 1. Navega a /Quiebres/CatalogNoBot
    UI->>CTRL: 2. Petición GET QuiebresNoBot()
    CTRL->>CTRL: 3. Valida Permiso DB 437 (getCountPermisoByUsuarioPermiso)
    alt Sin Permiso RBAC 437
        CTRL-->>UI: Redirección automática a /login
    else Con Permiso RBAC 437
        CTRL->>MDL: 4. M_motivo::getAll('fija') y M_motivo::getAll('movil')
        MDL->>DB: 5. SELECT * FROM motivo WHERE tipo_bot = 0
        DB-->>MDL: 6. Catálogo de motivos no robot
        MDL-->>CTRL: 7. Dataset empaquetado
        CTRL-->>UI: 8. Renderiza vista con pestañas FIJA y MÓVIL (tablas paginadas de 10 registros)
    end

    %% 2. Búsqueda con botón Consultar
    opt Búsqueda Rápida de Motivos
        U->>UI: 9. Ingresa término en buscador y presiona botón 'Consultar'
        UI->>UI: 10. Filtra en tiempo real la grilla por coincidencia en Descripción
        UI-->>U: 11. Muestra registros filtrados manteniendo paginación
    end

    %% 3. Alta de Nuevo Motivo
    opt Registro de Nuevo Motivo
        U->>UI: 12. Clic en botón verde 'Crear nuevo motivo'
        UI-->>U: 13. Despliega modal 'Nuevo Motivo' con formulario vacío
        U->>UI: 14. Ingresa Descripción, marca Responsables (GETEC/DESPLIEGUE), Liberación Masiva y Estado
        U->>UI: 15. Clic en botón 'Aceptar'
        UI->>CTRL: 16. POST /Quiebres/CatalogNoBot/save (payload con motivoDesc, resp_getec, resp_desp, flg_liberacion, estado, dominio)
        CTRL->>MDL: 17. M_motivo::insert(datos)
        MDL->>DB: 18. INSERT INTO motivo (...) VALUES (...)
        DB-->>MDL: 19. ID generado exitosamente
        MDL->>DB: 20. INSERT log_auditoria (RN-GLO-002)
        MDL-->>CTRL: 21. Confirmación de guardado
        CTRL-->>UI: 22. Responde JSON { error: 0, mensaje: 'Guardado con éxito' }
        UI-->>U: 23. Muestra notificación de éxito, cierra modal y refresca la tabla
    end

    %% 4. Edición de Motivo Existente
    opt Edición de Motivo Existente
        U->>UI: 24. Clic en botón azul 'Editar' en una fila específica
        UI->>CTRL: 25. POST /Quiebres/CatalogNoBot/ask (idMotivo)
        CTRL->>MDL: 26. M_motivo::getById(idMotivo)
        MDL->>DB: 27. SELECT * FROM motivo WHERE idMotivo = ?
        DB-->>MDL: 28. Datos del motivo
        MDL-->>CTRL: 29. Registro empaquetado
        CTRL-->>UI: 30. Responde JSON con datos para edición
        UI-->>U: 31. Despliega modal 'Editar Motivo' precargado con los datos
        U->>UI: 32. Modifica parámetros (ej. conmuta Estado a Inactivo) y clic en 'Aceptar'
        UI->>CTRL: 33. POST /Quiebres/CatalogNoBot/save (payload con idMotivo)
        CTRL->>MDL: 34. M_motivo::update(datos, idMotivo)
        MDL->>DB: 35. UPDATE motivo SET ... WHERE idMotivo = ?
        DB-->>MDL: 36. Actualización confirmada
        MDL-->>CTRL: 37. Transacción commit exitoso
        CTRL-->>UI: 38. Notificación JSON de actualización exitosa
        UI-->>U: 39. Cierra modal y refresca grilla con nuevo estado
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Pestañas de Dominio

| Componente UI | Identificador / Selector | Tipo Funcional | Ubicación | Comportamiento y Reglas Operativas |
|---|---|---|---|---|
| **Pestaña FIJA** | `#tabFija` | Tab de Navegación | Superior de la Vista (Activa) | Administra los motivos de quiebre aplicables a Red Fija (Plan Obra 2.0). |
| **Pestaña MÓVIL** | `#tabMovil` | Tab de Navegación | Superior de la Vista | Administra los motivos de quiebre aplicables a Red Móvil (Móvil 2.1 / +Despliegue). Comparte exactamente la misma estructura y funcionalidad que Fija. |

### 3.2 Herramientas de Cabecera y Utilidades de Grilla

| Componente UI | Identificador / Selector | Tipo Funcional | Ubicación | Comportamiento y Reglas Operativas |
|---|---|---|---|---|
| **Crear nuevo motivo** | `#btnNuevoMotivo` | Botón Primario (Verde) | Cabecera Izquierda / Superior | Abre el modal emergente en modo creación con el título `"Nuevo Motivo"`. |
| **Buscador de Texto** | `#txtBuscarMotivo` | Campo de Texto | Superior de la Tabla | Permite ingresar términos para filtrar el catálogo de motivos. |
| **Botón Consultar** | `#btnConsultar` | Botón de Acción | Al lado del campo buscador | Ejecuta el filtrado inmediato sobre la grilla según la descripción ingresada. |
| **Exportar PDF** | `#btnExportPdf` | Botón de Utilidad | Cabecera Derecha | Genera y descarga el archivo `.pdf` con los motivos de la vista actual. |
| **Exportar Excel** | `#btnExportExcel` | Botón de Utilidad | Cabecera Derecha | Exporta los registros a hoja de cálculo `.xlsx`. |
| **Exportar CSV** | `#btnExportCsv` | Botón de Utilidad | Cabecera Derecha | Genera archivo delimitado por comas `.csv`. |
| **Copiar Registros** | `#btnCopyData` | Botón de Utilidad | Cabecera Derecha | Copia los datos tabulares al portapapeles del sistema operativo. |
| **Imprimir Vista** | `#btnPrintTable` | Botón de Utilidad | Cabecera Derecha | Lanza el diálogo nativo de impresión del navegador. |

### 3.3 Tabla Principal de Registros (Grilla Paginada a 10 por Vista)

La tabla carga el catálogo de motivos existentes y se presenta con paginación de **10 registros por vista**, organizada en el siguiente orden secuencial de **6 columnas**:

| Nro. | Columna de la Tabla | Tipo de Dato / Control | Descripción Funcional y Comportamiento |
|:---:|---|---|---|
| 1 | **NRO** | Secuencial | Numeración correlativa del registro en la grilla paginada. |
| 2 | **Descripción** | Texto descriptivo | Detalle textual y alfanumérico de la causal de quiebre (ej. *"Falta de presupuesto en subproyecto"*). |
| 3 | **Estado** | Etiqueta / Badge | Muestra si el motivo está `Activo` o `Inactivo` (`RN-FIJ-066`). |
| 4 | **Liberación Masiva** | Texto / Badge | Indica `Sí` o `No` según la habilitación de la bandera (`RN-FIJ-067`). |
| 5 | **Responsable de quiebre** | Texto descriptivo | Indica el área responsable del destrabe: `GETEC`, `DESPLIEGUE` o ambos (`RN-FIJ-068`). |
| 6 | **Acción** | Botón de Acción (Azul) | Botón denominado **Editar**. Abre el modal emergente en modo edición cargando los datos del registro seleccionado. |

### 3.4 Modal de Creación / Edición de Motivos ("Nuevo Motivo" / "Editar Motivo")

Al pulsar el botón verde *"Crear nuevo motivo"* o el botón azul *"Editar"* de una fila, se despliega la ventana modal emergente con los siguientes campos y controles:

| Campo / Control | Identificador / Selector | Tipo de Elemento | Regla Operativa y Comportamiento |
|---|---|---|---|
| **Descripción del motivo** | `#txtMotivoDesc` | Input de Texto Libre | Campo alfanumérico obligatorio para detallar la causal de quiebre (`RN-FIJ-021`). No puede ser vacío. |
| **Responsable de quiebre** | `#chkRespGetec` y `#chkRespDespliegue` | Dos Casillas de Verificación (Checkboxes) | Permiten seleccionar de forma independiente: <br>• Casilla **GETEC** <br>• Casilla **DESPLIEGUE** <br>Permite marcar una o **ambas casillas de forma simultánea** (`RN-FIJ-068`). |
| **Liberación masiva?** | `#chkFlgLiberacion` | Casilla de Verificación Única (Checkbox) | Al activarse, permite que desde la bandeja de quiebres las solicitudes asociadas a este motivo se procesen mediante el archivo exportable de liberación masiva (`RN-FIJ-067`). |
| **Estado** | `#radActivo` / `#radInactivo` | Botones de Selección (Radio Buttons) | Opciones excluyentes: <br>• **Activo:** Disponible en las bandejas operativas. <br>• **Inactivo:** Deja de mostrarse en las listas desplegables de las bandejas de los gestores (`RN-FIJ-066`). |
| **Botón Aceptar** | `#btnAceptarModal` | Botón Transaccional | Valida los campos, persiste los datos en base de datos, cierra el modal y refresca la tabla. |
| **Botón Cerrar** | `#btnCerrarModal` | Botón de Cierre | Cancela la operación y cierra el modal sin alterar ni guardar información. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 437 | `MSG-FIJ-001` | `hasPermiso == 0` | Seguridad / Control de Acceso | Redirección forzada al módulo de autenticación | Redirección automática a Login (`redirect('login')`) |
| Descripción vacía al intentar guardar | `MSG-FIJ-069` | Validación JS / Backend (`!motivoDesc`) | Calidad de Datos / Mantenimiento | Bloqueo preventivo de guardado y retención del foco en el input | `"Debe ingresar la descripción del motivo"` |
| Invocación con tabla no autorizada | `MSG-FIJ-070` | `Exception("Tabla no válida.")` | Arquitectura / Backend | Captura de excepción y detención de la mutación en BD | `"Tabla no válida."` |
| Cancelación de formulario modal | `MSG-FIJ-071` | Evento Clic `#btnCerrarModal` | UX / Operaciones | Cierre de modal sin ejecutar transacciones | No emite error; mantiene la tabla inalterada |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Autorización por Rol y Permiso RBAC:** Restringe el acceso y mantenimiento del catálogo de motivos No Robot a usuarios con Permiso DB 437.
* **`RN-GLO-002` - Auditoría Delta Inmutable:** Exige el registro inmutable de la traza de auditoría (usuario, marca de tiempo y delta de atributos modificados) ante cualquier creación o edición de motivo.
* **`RN-GLO-003` - Integración y Notificación Transaccional:** Dispara la actualización de catálogos en tiempo real para las consolas operativas dependientes.
* **`RN-FIJ-021` - Normalización y Calidad de Texto en Motivos:** Aplica recorte automático de espacios en blanco (`trim`), codificación UTF-8 y restricción de caracteres especiales no permitidos en la descripción del motivo.
* **`RN-FIJ-066` - Gobierno y Visibilidad de Motivos de Quiebre No Robot según Estado (Activo / Inactivo):** Los motivos registrados en estado `INACTIVO` quedan excluidos automáticamente de las listas desplegables en las bandejas de Órdenes de Compra (Fija 2.0 y Móvil 2.1). Esta restricción impide que los gestores asignen causales inhabilitadas a nuevas solicitudes de Itemplan al enviarlas a la bandeja de quiebres.
* **`RN-FIJ-067` - Habilitación de Liberación Masiva en Quiebres No Robot:** Al marcarse la casilla de verificación de liberación masiva (`flg_liberacion_masiva = 1`), las solicitudes de Itemplan retenidas bajo esta tipificación se habilitan para su procesamiento y destrabe desatendido por lote mediante archivo exportable en la bandeja de quiebres.
* **`RN-FIJ-068` - Co-Responsabilidad en Quiebres No Robot (GETEC y DESPLIEGUE):** La responsabilidad se parametriza mediante casillas independientes para `GETEC` y `DESPLIEGUE`, permitiendo la asignación individual o simultánea (co-responsabilidad) para enrutar el expediente hacia las bandejas de gestión pertinentes.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Navegación por Pestañas de Dominio (FIJA / MÓVIL) y Renderizado Paginado
* **Propósito Operativo:** Segmentar la parametrización de motivos de quiebre manuales entre Red Fija (2.0) y Red Móvil (2.1), visualizando la tabla paginada a 10 registros por vista.
* **Criterios de Entrada:** Selección de pestaña `FIJA` o `MÓVIL` tras validar Permiso DB 437.
* **Lógica de Decisión:** Recuperación de registros mediante `M_motivo::getAll` según el dominio seleccionado y renderizado de las 6 columnas estándar.
* **Resultado:** Visualización ordenada del catálogo paginado de motivos según el dominio.
* 📌 *Traza Legacy:* `C_tipificacion_robot::QuiebresNoBot`.

#### Capacidad 2: Búsqueda y Filtrado Rápido con Botón "Consultar"
* **Propósito Operativo:** Filtrar la tabla de motivos en tiempo real mediante un término de búsqueda.
* **Criterios de Entrada:** Texto ingresado en el input de búsqueda y clic en el botón "Consultar".
* **Lógica de Decisión:** Evaluación por coincidencia parcial en la columna Descripción sobre el dataset del dominio activo.
* **Resultado:** Tabla filtrada con los registros coincidentes, manteniendo la paginación a 10 registros.
* 📌 *Traza Legacy:* Función JS de filtrado sobre Datatable.

#### Capacidad 3: Exportación y Utilidades de Grilla (PDF, Excel, CSV, Copiar, Imprimir)
* **Propósito Operativo:** Facilitar la descarga, copia y portabilidad de los motivos de quiebre en pantalla.
* **Criterios de Entrada:** Clic en cualquiera de los 5 botones de utilidades de la cabecera derecha.
* **Lógica de Decisión:** Disparo de los plugins de exportación sobre la información visible/filtrada en la grilla.
* **Resultado:** Generación de archivo `.pdf`, `.xlsx`, `.csv`, copia al portapapeles o impresión nativa.
* 📌 *Traza Legacy:* Botones Datatable Buttons (HTML5 export).

#### Capacidad 4: Registro de Nuevo Motivo de Quiebre (Modal "Nuevo Motivo")
* **Propósito Operativo:** Crear una nueva causal de quiebre no robot en el sistema.
* **Criterios de Entrada:** Clic en el botón verde "Crear nuevo motivo" y completitud de formulario en modal.
* **Lógica de Decisión:** Validación de descripción obligatoria (`MSG-FIJ-069`), captura de checkboxes de responsable (`GETEC`/`DESPLIEGUE`), checkbox de liberación masiva y radio buttons de estado. Envío POST a `/Quiebres/CatalogNoBot/save`.
* **Resultado:** Inserción en la tabla `motivo`, registro de auditoría (`RN-GLO-002`), confirmación de éxito y refresco de grilla.
* 📌 *Traza Legacy:* `C_tipificacion_robot::save` con inserción.

#### Capacidad 5: Edición y Actualización de Motivo Existente (Modal "Editar Motivo")
* **Propósito Operativo:** Modificar los parámetros de una causal previamente registrada.
* **Criterios de Entrada:** Clic en el botón azul "Editar" de una fila de la tabla.
* **Lógica de Decisión:** Consulta de datos vía `M_motivo::getById(idMotivo)`, precarga del modal "Editar Motivo", modificación de campos y confirmación con botón "Aceptar".
* **Resultado:** Actualización atómica en la tabla `motivo`, registro delta en auditoría y refresco de grilla.
* 📌 *Traza Legacy:* `C_tipificacion_robot::ask` y `C_tipificacion_robot::save` con actualización.

#### Capacidad 6: Control de Visibilidad y Estado Activo/Inactivo en Bandejas Downstream
* **Propósito Operativo:** Inhabilitar causales obsoletas sin comprometer la integridad histórica.
* **Criterios de Entrada:** Selección del radio button "Inactivo" en el modal de motivo.
* **Lógica de Decisión:** Al persistir con estado `INACTIVO`, el backend y frontend excluyen el motivo de los desplegables de quiebre en las bandejas de gestión de Órdenes de Compra (`RN-FIJ-066`).
* **Resultado:** Motivo oculto para nuevos registros de quiebre pero preservado para auditoría de obras históricas.
* 📌 *Traza Legacy:* Filtro `estado = 'ACTIVO'` en consultas de bandejas de OC.

#### Capacidad 7: Parametrización de Liberación Masiva y Co-Responsabilidad (GETEC / DESPLIEGUE)
* **Propósito Operativo:** Configurar si el motivo califica para destrabe masivo y delimitar los responsables operativos.
* **Criterios de Entrada:** Selección de checkboxes de área responsable y casilla de liberación masiva.
* **Lógica de Decisión:** Persistencia de flags correspondientes (`flg_liberacion_masiva`, flags de área). Si la liberación masiva está activa, habilita el procesamiento por lote desde la bandeja de quiebres (`RN-FIJ-067` y `RN-FIJ-068`).
* **Resultado:** Enrutamiento efectivo y habilitación de destrabe masivo en downstream.
* 📌 *Traza Legacy:* Atributos `flg_liberacion` y flags de responsable en tabla `motivo`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las tipificaciones configuradas en este módulo alimentan directamente:
1. **Bandejas de Gestión de Órdenes de Compra:** Al enviar una obra a quiebre, los gestores seleccionan únicamente entre los motivos activos parametrizados en este módulo.
2. **Bandeja de Quiebres e Incidencias:** Organiza las obras según el área responsable asignada (`GETEC`, `DESPLIEGUE` o ambos) y habilita la descarga y carga del archivo de liberación masiva para aquellos motivos con la bandera activa.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - Creación de Motivo):** *Dado que* el gestor se encuentra en la pestaña FIJA y pulsa "Crear nuevo motivo", *cuando* ingresa la descripción, marca los checkboxes de GETEC y DESPLIEGUE, activa la liberación masiva, selecciona el estado "Activo" y presiona "Aceptar", *entonces* el sistema guarda el motivo en base de datos, registra la traza de auditoría, cierra el modal y presenta el nuevo registro en la grilla paginada.
* **Escenario de Bloqueo por Descripción Vacía:** *Dado que* el usuario tiene abierto el modal "Nuevo Motivo", *cuando* presiona "Aceptar" con el campo de descripción vacío, *entonces* el sistema bloquea el envío y emite la alerta `"Debe ingresar la descripción del motivo"`.
* **Escenario de Inactivación y Exclusión en Bandejas de OC:** *Dado que* un motivo existente se encuentra activo, *cuando* el gestor pulsa "Editar", selecciona el radio button "Inactivo" y guarda los cambios, *entonces* el motivo muestra el estado "Inactivo" en la tabla y deja de figurar como opción elegible en las listas desplegables de las bandejas de Órdenes de Compra.
