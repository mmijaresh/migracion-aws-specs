---
flow_id: "FLUJO-HUB-016"
name: "Flujo Oficial de Mantenimiento Motivos de Quiebre - Robot"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.3.0"
status: "APROBADO"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-089"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "Quiebres/Catalog"
  permission_db_id: 436
  controller: "controllers/cf_quiebres/C_tipificacion_robot.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
  - "RN-FIJ-021"
  - "RN-FIJ-069"
  - "RN-FIJ-070"
  - "RN-FIJ-071"
  - "RN-FIJ-072"
---

# Flujo Oficial de Mantenimiento Motivos de Quiebre - Robot (`Quiebres/Catalog`)

> **Identificador del Flujo:** `FLUJO-HUB-016`  
> **Propósito:** Gobernar la administración, mapeo y traducción determinista de tipificaciones de error provenientes directamente de SAP ERP vía RPA (Robotic Process Automation), segmentando entre la nomenclatura técnica del robot y los motivos traducidos oficiales con aplicación exclusiva en el dominio de Red Fija (Plan Obra 2.0).  
> **Ruta Legacy de Acceso:** `Quiebres/Catalog` (Permiso DB: 436 - Motivos Quiebre - Robot, Módulo Padre 426: Mantenimiento)  
> **Dominio:** Red Fija / Quiebres Robotizados RPA (`fija`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo

Permitir a los analistas y gestores del área de **Quiebres e Incidencias** la administración y homologación del catálogo de quiebres robotizados. A diferencia de las tipificaciones manuales (No Robot), los motivos robot **no son seleccionados por los usuarios desde menús desplegables en las bandejas**, sino que son **inyectados automáticamente por el robot RPA** tras interactuar con SAP ERP y traducidos por este subsistema para su visualización amigable en la plataforma.

* **Exclusividad de Dominio Fija 2.0 (`RN-FIJ-072`):** La automatización RPA y el catálogo de quiebres robot aplican **únicamente para Red Fija (Plan Obra 2.0)**. En el dominio +Despliegue (Móvil 2.1) no existe proceso de RPA de Órdenes de Compra, por lo que la consola no cuenta con segmentación por pestañas de dominio.
* **Filtro Principal ("Selecciona el tipo de motivo"):** La interfaz se segmenta mediante un control desplegable de cabecera con dos vistas operativas:
  1. **Tipificación de Robot:** Mapea el error técnico original de SAP con su traducción correspondiente en la plataforma.
  2. **Tipificación de Motivos:** Administra los motivos traducidos (prefijo `"ROBOT - ..."`), definiendo su responsable de destrabe (`GETEC`, `DESPLIEGUE` o ambos), bandera de liberación masiva y estado (`Activo` / `Inactivo`).
* **Funcionalidades Transversales:** Ambas vistas disponen de paginación de **10 registros por página**, buscador dinámico de texto y botones globales de exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`).

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Quiebres e Incidencias | Supervisor de Obra / Coordinador | HubLean / Motor RPA (Sistema) |
|---|:---:|:---:|:---:|
| **1. Selección de Tipo de Motivo (Robot vs. Motivos Traducidos)** | **A / R** | I | **S** |
| **2. Búsqueda, Paginación (10 reg) y Exportación Global** | **A / R** | I | **S** |
| **3. Mapeo Nomenclatura Robot SAP a Motivo Traducido** | **A / R** | I | **R** |
| **4. Configuración de Indicador '¿Es un quiebre?' (Transacción Exitosa)** | **A / R** | I | **R** |
| **5. Parametrización de Motivos Traducidos ('ROBOT - ...')** | **A / R** | I | **S** |
| **6. Asignación de Co-Responsabilidad (GETEC / DESPLIEGUE) y Liberación Masiva** | **A / R** | I | **R** |
| **7. Inyección Desatendida RPA en Bandeja de Quiebres** | I | I | **A / R** |

---

## 2. Diagramas del Proceso (Mermaid)

### 2.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor de Quiebres e Incidencias"]
        A(["🟢 Inicio: Consola Motivos Quiebre - Robot (/Quiebres/Catalog)"]) --> act_cargar["📋 Carga de Consola Central (Exclusiva Red Fija 2.0)"]
        act_cargar --> sel_tipo["🔽 Filtro Principal: 'Selecciona el tipo de motivo'"]

        sel_tipo --> act_tipo_view{"❓ Opción de Filtro Seleccionada"}

        %% Rama 1: Tipificación de Robot
        act_tipo_view -- "Tipificación de Robot" --> view_robot["📋 Vista: Tipificación de Robot (Paginada 10 reg/vista)<br>Columnas: NRO, Nomenclatura Robot, Motivo, Acción"]
        view_robot --> tools_robot{"⚙️ Acciones en Vista Robot"}
        tools_robot -- "Buscador / Exportar (PDF, Excel, CSV, Copiar, Imprimir)" --> view_robot
        tools_robot -- "Crear nuevo motivo / Editar" --> mdl_robot["✏️ Modal: Tipificación de Robot"]

        mdl_robot --> form_robot["📝 Formulario Mapeo Robot:<br>1. Motivo (Desplegable traducido, ej. 'ROBOT - ERROR PRECIO UNITARIO')<br>2. ¿Es un quiebre? (Sí / No: Excepción 'Transacción exitosa')<br>3. Nomenclatura Robot (Texto libre, error original de SAP)"]
        form_robot --> btn_robot_action{"❓ Acción en Modal"}
        btn_robot_action -- "Cerrar" --> view_robot
        btn_robot_action -- "Aceptar" --> call_save_robot["💾 Enviar Guardado de Mapeo Robot"]

        %% Rama 2: Tipificación de Motivos
        act_tipo_view -- "Tipificación de Motivos" --> view_motivos["📋 Vista: Tipificación de Motivos (Paginada 10 reg/vista)<br>Columnas: NRO, Motivo, Responsable_quiebre, Liberación Masiva, Acción"]
        view_motivos --> tools_motivos{"⚙️ Acciones en Vista Motivos"}
        tools_motivos -- "Buscador / Exportar (PDF, Excel, CSV, Copiar, Imprimir)" --> view_motivos
        tools_motivos -- "Crear nuevo motivo / Editar" --> mdl_motivos["✏️ Modal: Tipificación de Motivos"]

        mdl_motivos --> form_motivos["📝 Formulario Motivo Traducido:<br>1. Descripción del motivo (ej. 'ROBOT - ...')<br>2. Estado (Radio buttons Activo / Inactivo)<br>3. Responsable de quiebre (Checkboxes GETEC y/o DESPLIEGUE)<br>4. Liberación masiva? (Checkbox único)"]
        form_motivos --> btn_motivo_action{"❓ Acción en Modal"}
        btn_motivo_action -- "Cerrar" --> view_motivos
        btn_motivo_action -- "Aceptar" --> call_save_motivo["💾 Enviar Guardado de Motivo Traducido"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Base de Datos Fija)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 436"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> sel_tipo

        call_save_robot --> proc_save_robot["💾 Persistir en tipificacion_robot_rpa_oc"]
        call_save_motivo --> proc_save_motivo["💾 Persistir en motivo (tipo_bot = 1)"]

        proc_save_robot & proc_save_motivo --> proc_audit["📝 Registro Delta en Auditoría (RN-GLO-002)"]
        proc_audit --> ok_msg["✅ Confirmación de Éxito y Refresco de Grilla Paginada"]
    end

    subgraph sub_rpa ["Consumo Downstream (Proceso Automatizado RPA Fija)"]
        ok_msg --> rpa_listener["🤖 Servicio Robot RPA en SAP ERP"]
        rpa_listener --> rpa_eval{"❓ Evaluación de Respuesta SAP"}
        rpa_eval -- "Error SAP coincide con Nomenclatura Robot" --> rpa_inject["⚡ Inyección Automática de Motivo Traducido en Bandeja de Quiebres"]
        rpa_eval -- "Transacción exitosa ('¿Es un quiebre?' = No)" --> rpa_success["✅ Solicitud Atendida sin Generar Quiebre (RN-FIJ-070)"]
        rpa_inject & rpa_success --> F(["🔴 Fin del Ciclo Operativo"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Quiebres e Incidencias
    participant UI as Consola Web (v_mant_motivos_quiebre)
    participant CTRL as Controlador C_tipificacion_robot
    participant MDL as Modelos (M_tipificacion_robot_rpa_oc / M_motivo)
    participant DB as Base de Datos PostgreSQL / MySQL (Fija)
    participant RPA as Robot RPA / SAP ERP (Downstream Fija)

    %% 1. Acceso y validación RBAC
    U->>UI: 1. Navega a /Quiebres/Catalog
    UI->>CTRL: 2. Petición GET index()
    CTRL->>CTRL: 3. Valida Permiso DB 436 (getCountPermisoByUsuarioPermiso)
    alt Sin Permiso RBAC 436
        CTRL-->>UI: Redirección forzada a /login
    else Con Permiso RBAC 436
        CTRL-->>UI: Renderiza consola exclusiva de Red Fija con combo 'Selecciona el tipo de motivo'
    end

    %% 2. Caso Vista: Tipificación de Robot
    opt Vista: Tipificación de Robot
        U->>UI: 4. Selecciona 'Tipificación de Robot' en el combo
        UI->>CTRL: 5. GET /Quiebres/Catalog/getRobotCatalog
        CTRL->>MDL: 6. M_tipificacion_robot_rpa_oc::getAll()
        MDL->>DB: 7. SELECT * FROM tipificacion_robot_rpa_oc
        DB-->>MDL: 8. Dataset de errores SAP y traducciones
        MDL-->>CTRL: 9. Registros mapeados
        CTRL-->>UI: 10. Renderiza grilla con 4 columnas (NRO, Nomenclatura Robot, Motivo, Acción)
        
        U->>UI: 11. Clic en 'Crear nuevo motivo' o 'Editar'
        UI-->>U: 12. Despliega modal con Motivo (combo), ¿Es un quiebre? (Sí/No) y Nomenclatura Robot (texto)
        U->>UI: 13. Completa campos y hace clic en 'Aceptar'
        UI->>CTRL: 14. POST /Quiebres/Catalog/saveRobot (nomenclatura, idMotivo, esQuiebre)
        CTRL->>MDL: 15. INSERT / UPDATE tipificacion_robot_rpa_oc
        MDL->>DB: 16. Transacción commit BD y log_auditoria
        DB-->>MDL: 17. Confirmado
        MDL-->>CTRL: 18. Éxito
        CTRL-->>UI: 19. Notificación de guardado y refresco de tabla
    end

    %% 3. Caso Vista: Tipificación de Motivos
    opt Vista: Tipificación de Motivos
        U->>UI: 20. Selecciona 'Tipificación de Motivos' en el combo
        UI->>CTRL: 21. GET /Quiebres/Catalog/getMotivosCatalog
        CTRL->>MDL: 22. M_motivo::getAllRobot()
        MDL->>DB: 23. SELECT * FROM motivo WHERE tipo_bot = 1
        DB-->>MDL: 24. Dataset de motivos traducidos ('ROBOT - ...')
        MDL-->>CTRL: 25. Registros de motivos
        CTRL-->>UI: 26. Renderiza grilla con 5 columnas (NRO, Motivo, Responsable, Liberación Masiva, Acción)
        
        U->>UI: 27. Clic en 'Crear nuevo motivo' o 'Editar'
        UI-->>U: 28. Despliega modal con Descripción, Estado, Checkboxes GETEC/DESPLIEGUE y Liberación Masiva
        U->>UI: 29. Completa datos y hace clic en 'Aceptar'
        UI->>CTRL: 30. POST /Quiebres/Catalog/saveMotivoRobot (payload)
        CTRL->>MDL: 31. INSERT / UPDATE motivo
        MDL->>DB: 32. Transacción commit BD y log_auditoria
        DB-->>MDL: 33. Confirmado
        MDL-->>CTRL: 34. Éxito
        CTRL-->>UI: 35. Notificación de éxito y recarga de grilla
    end

    %% 4. Inyección Downstream por Robot RPA
    opt Inyección Desatendida Downstream por Robot RPA en Red Fija
        RPA->>DB: 36. Robot ejecuta solicitud en SAP y obtiene error o respuesta
        RPA->>DB: 37. Consulta equivalencia en tipificacion_robot_rpa_oc
        alt ¿Es un quiebre? == No (Transacción Exitosa)
            RPA->>DB: 38. Actualiza solicitud como ATENDIDA en SAP (sin enviar a quiebres)
        else ¿Es un quiebre? == Sí
            RPA->>DB: 39. Inyecta solicitud en bandeja de quiebres con el Motivo Traducido ('ROBOT - ...')
            DB-->>UI: 40. La obra figura en Bandeja de Quiebres con el motivo traducido y responsable asignado
        end
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Filtro Principal de Vista ("Selecciona el tipo de motivo")

> **Nota Arquitectónica (`RN-FIJ-072`):** La consola no posee pestañas de dominio (FIJA / MÓVIL) debido a que en el entorno de +Despliegue (Móvil 2.1) no existe automatización RPA de Órdenes de Compra. El catálogo y la pantalla operan con exclusividad sobre Red Fija (Plan Obra 2.0).

| Componente UI | Identificador / Selector | Tipo Funcional | Ubicación | Comportamiento y Reglas Operativas |
|---|---|---|---|---|
| **Filtro Principal de Vista** | `#cboTipoMotivo` | Menú Desplegable (Select) | Superior Central / Cabecera | Etiqueta: *"Selecciona el tipo de motivo"*. Conmuta entre: <br>1. **`Tipificación de Robot`** <br>2. **`Tipificación de Motivos`** |

### 3.2 Herramientas Transversales de Grilla (Comunes a Ambas Vistas)

Ambas vistas cuentan de forma nativa con los siguientes controles:
* **Paginación:** Configurada obligatoriamente a **10 registros por página**.
* **Buscador de Texto:** Input libre para filtrar en tiempo real los registros coincidentes en la vista activa.
* **Barra de Exportación Global:** Botones en cabecera derecha para:
  1. **PDF:** Genera y descarga el archivo `.pdf`.
  2. **Excel:** Descarga la grilla en formato `.xlsx`.
  3. **CSV:** Exporta datos delimitados por comas `.csv`.
  4. **Copiar:** Copia los datos en el portapapeles.
  5. **Imprimir:** Abre el cuadro nativo de impresión del navegador.
* **Botón Crear nuevo motivo:** Botón verde en cabecera izquierda que abre el modal correspondiente a la vista activa.

---

### 3.3 Vista 1: "Tipificación de Robot" (Mapeo de Errores SAP)

Esta vista muestra el mapeo exacto entre las respuestas técnicas emitidas por el RPA y las traducciones inteligibles del sistema.

#### Columnas de la Tabla (Paginada a 10 registros por vista)
| Nro. | Columna de la Tabla | Tipo de Dato | Descripción Funcional y Reglas |
|:---:|---|---|---|
| 1 | **NRO** | Secuencial | Numeración correlativa de la fila en la grilla paginada. |
| 2 | **Nomenclatura Robot** | Texto libre (SAP) | Mensaje o texto literal de error retornado por SAP ERP (ej. *"El precio unitario de la web no corresponde..."*). |
| 3 | **Motivo** | Texto descriptivo | Traducción oficial que se mostrará en la plataforma (ej. *"ROBOT - ERROR PRECIO UNITARIO"*). |
| 4 | **Acción** | Botón de Acción | Botón azul **Editar** que abre el modal precargando los datos del mapeo seleccionado. |

#### Modal de Creación / Edición ("Tipificación de Robot")
Al pulsar *"Crear nuevo motivo"* o *"Editar"*, se despliega el modal con los siguientes controles:

| Campo / Control | Identificador | Tipo de Elemento | Regla Operativa y Comportamiento |
|---|---|---|---|
| **Motivo** | `#cboMotivoTraducido` | Menú Desplegable (Select) | Lista las tipificaciones traducidas registradas en el sistema (ej. *"ROBOT - ERROR PRECIO UNITARIO"*, *"ROBOT - FALTA PEP"*). |
| **¿Es un quiebre?** | `#cboEsQuiebre` | Menú Desplegable (Select) | Opciones: `Sí` o `No`. <br>• **Sí:** Configuración para la totalidad de causales de error de SAP. <br>• **No:** Reservado **exclusivamente** para el motivo *"Transacción exitosa"*, indicando que la solicitud fue atendida correctamente en SAP sin constituir un quiebre (`RN-FIJ-070`). |
| **Nomenclatura Robot** | `#txtNomenclaturaRobot` | Input de Texto Libre | Campo libre para transcribir el texto literal del error tal cual lo envía SAP. No puede ser vacío. |
| **Botón Aceptar** | `#btnAceptarRobot` | Botón Transaccional | Persiste la equivalencia en base de datos (`tipificacion_robot_rpa_oc`), cierra modal y refresca la tabla. |
| **Botón Cerrar** | `#btnCerrarRobot` | Botón de Cierre | Cancela la acción y cierra el modal sin alterar información. |

---

### 3.4 Vista 2: "Tipificación de Motivos" (Configuración de Motivos Traducidos)

Esta vista gestiona los motivos de negocio traducidos (identificados con el prefijo obligatorio `"ROBOT - ..."`).

#### Columnas de la Tabla (Paginada a 10 registros por vista)
| Nro. | Columna de la Tabla | Tipo de Dato | Descripción Funcional y Reglas |
|:---:|---|---|---|
| 1 | **NRO** | Secuencial | Numeración correlativa del registro en la grilla paginada. |
| 2 | **Motivo** | Texto descriptivo | Nombre del motivo traducido (ej. *"ROBOT - ERROR PRECIO UNITARIO"*). |
| 3 | **Responsable_quiebre** | Texto descriptivo | Área operativa responsable: `GETEC`, `DESPLIEGUE` o ambos (`RN-FIJ-068`). |
| 4 | **Liberación Masiva** | Texto / Badge | Muestra `Sí` o `No` según la habilitación de la bandera (`RN-FIJ-067`). |
| 5 | **Acción** | Botón de Acción | Botón azul **Editar** que abre el modal precargando los atributos del motivo. |

#### Modal de Creación / Edición ("Tipificación de Motivos")
Al pulsar *"Crear nuevo motivo"* o *"Editar"*, se despliega el modal:

| Campo / Control | Identificador | Tipo de Elemento | Regla Operativa y Comportamiento |
|---|---|---|---|
| **Descripción del motivo** | `#txtMotivoDesc` | Input de Texto Libre | Nombre oficial del motivo traducido. Debe iniciar con el prefijo `"ROBOT - ..."`. No puede ser vacío. |
| **Estado** | `#radActivo` / `#radInactivo` | Radio Buttons | `Activo` o `Inactivo`. Si se inhabilita, el motor RPA no podrá asociar nuevas solicitudes a este motivo. |
| **Responsable de quiebre** | `#chkRespGetec` y `#chkRespDespliegue` | Dos Casillas (Checkboxes) | Casillas independientes para `GETEC` y `DESPLIEGUE`, permitiendo marcar una o **ambas de forma simultánea** (`RN-FIJ-068`). |
| **Liberación masiva?** | `#chkFlgLiberacion` | Casilla Única (Checkbox) | Al activarse, permite que las solicitudes inyectadas con este motivo puedan procesarse en lote vía archivo exportable en la bandeja de quiebres (`RN-FIJ-067`). |
| **Botón Aceptar** | `#btnAceptarMotivo` | Botón Transaccional | Persiste los datos en la tabla `motivo` (`tipo_bot = 1`), cierra modal y refresca la grilla. |
| **Botón Cerrar** | `#btnCerrarMotivo` | Botón de Cierre | Cancela la acción sin persistir cambios. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 436 | `MSG-FIJ-001` | `hasPermiso == 0` | Seguridad / Control de Acceso | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Invocación con tabla no autorizada | `MSG-FIJ-070` | `Exception("Tabla no válida.")` | Arquitectura / Backend | Captura de excepción y bloqueo de mutación | `"Tabla no válida."` |
| Nomenclatura o Descripción Vacía | `MSG-FIJ-072` | Validación JS / Backend (`!texto`) | Calidad de Datos | Alerta preventiva modal y retención de foco | `"Debe ingresar la descripción o nomenclatura correspondiente"` |
| Configuración Incorrecta de Transacción Exitosa | `MSG-FIJ-070` | Validación de Negocio | Automatización RPA | Bloqueo si motivo = "Transacción exitosa" y ¿Es un quiebre? = Sí | `"El motivo Transacción exitosa no puede marcarse como un quiebre"` |
| Duplicidad de Nomenclatura Robot | `MSG-FIJ-073` | Error de Clave Única SQL | Integridad Referencial | Captura de error de duplicidad en base de datos | `"La nomenclatura técnica del robot ya se encuentra registrada"` |
| Cancelación en Modal | `MSG-FIJ-071` | Clic en `#btnCerrar...` | UX / Operaciones | Cierre de modal sin persistir | No emite error; mantiene la tabla inalterada |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Autorización por Rol y Permiso RBAC:** Restringe el acceso y mantenimiento del catálogo de quiebres robot a usuarios con Permiso DB 436.
* **`RN-GLO-002` - Auditoría Delta Inmutable:** Exige el registro inmutable de la traza de auditoría (usuario, timestamp y valores modificados) ante cualquier alta o edición de mapeos y motivos robot.
* **`RN-GLO-003` - Integración Asíncrona Event-Driven:** Sincroniza las actualizaciones de tipificaciones robot con el motor RPA mediante eventos de dominio.
* **`RN-FIJ-021` - Normalización y Calidad de Texto:** Limpieza de espacios (`trim`), codificación UTF-8 y preservación literal de mensajes técnicos de error de SAP.
* **`RN-FIJ-069` - Homologación Determinista de Mensajes RPA SAP a Motivos Traducidos Robot:** Todo código o texto de error retornado por los procesos de automatización RPA en SAP ERP durante la atención de solicitudes de OC debe asociarse de forma unívoca a una tipificación traducida estandarizada (con prefijo `"ROBOT - ..."`). El sistema utiliza este catálogo para traducir la nomenclatura técnica de SAP y presentar una descripción inteligible en las bandejas de seguimiento de obras.
* **`RN-FIJ-070` - Excepción Operativa para Tipificación 'Transacción Exitosa' (¿Es un quiebre? = No):** En la parametrización de la relación entre Nomenclatura Robot y Motivo, el indicador `¿Es un quiebre?` debe establecerse obligatoriamente en `No` de manera exclusiva para la respuesta de confirmación `"Transacción exitosa"`. Esto indica que la solicitud fue atendida y cerrada favorablemente en SAP sin representar una paralización de obra. Cualquier otra respuesta o error de SAP debe registrarse con `¿Es un quiebre? = Sí`.
* **`RN-FIJ-071` - Inyección Automática y Bloqueo de Selección Manual para Motivos Robot:** Los motivos de quiebre clasificados bajo la categoría Robot (`"ROBOT - ..."`) son inyectados y asignados exclusivamente por los robots de automatización RPA al detectar inconsistencias o fallas en SAP ERP. El sistema prohíbe y bloquea la selección manual de estos motivos por parte de los usuarios en los menús desplegables de las bandejas de Órdenes de Compra.
* **`RN-FIJ-072` - Exclusividad de Procesos RPA y Quiebres Robot en Red Fija (Plan Obra 2.0):** La integración y traducción de quiebres vía robots de automatización RPA en SAP ERP aplica exclusivamente para el ecosistema de Red Fija (Plan Obra 2.0). El entorno +Despliegue (Móvil 2.1) no utiliza procesos de RPA para la atención de Órdenes de Compra, prescindiendo de catálogo de quiebres robotizados y de segmentación por pestañas de dominio en este submódulo.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Acceso a Consola de Red Fija y Filtro Principal de Tipo de Motivo
* **Propósito Operativo:** Brindar acceso a la consola de quiebres robot exclusiva de Red Fija (Plan Obra 2.0) y alternar limpiamente entre las vistas de "Tipificación de Robot" y "Tipificación de Motivos".
* **Criterios de Entrada:** Selección de opción en desplegable `"Selecciona el tipo de motivo"`.
* **Lógica de Decisión:** Carga condicionada de la grilla según la entidad seleccionada en Red Fija.
* **Resultado:** Renderizado de la grilla paginada a 10 registros correspondiente.
* 📌 *Traza Legacy:* `C_tipificacion_robot::index`.

#### Capacidad 2: Gestión de la Vista 'Tipificación de Robot' (Mapeo Nomenclatura SAP vs Motivo Traducido)
* **Propósito Operativo:** Administrar la tabla de equivalencias técnicas entre los mensajes de SAP y los motivos traducidos de la plataforma.
* **Criterios de Entrada:** Vista "Tipificación de Robot" activa.
* **Lógica de Decisión:** Renderizado de columnas `NRO`, `Nomenclatura Robot`, `Motivo` y botón `Editar`.
* **Resultado:** Visualización clara de los mapeos vigentes entre errores SAP y motivos legibles.
* 📌 *Traza Legacy:* `M_tipificacion_robot_rpa_oc::getAll`.

#### Capacidad 3: Configuración del Indicador '¿Es un quiebre?' y Manejo de Transacción Exitosa
* **Propósito Operativo:** Parametrizar si un mensaje de respuesta del robot constituye un quiebre real (`Sí`) o una confirmación de éxito (`No`).
* **Criterios de Entrada:** Modal "Tipificación de Robot" abierto.
* **Lógica de Decisión:** Validación de regla `RN-FIJ-070`: solo `"Transacción exitosa"` admite `No`.
* **Resultado:** Clasificación certera que orienta al robot downstream si debe desviar la solicitud a quiebres o marcarla como atendida.
* 📌 *Traza Legacy:* Atributo `flg_quiebre` en `tipificacion_robot_rpa_oc`.

#### Capacidad 4: Gestión de la Vista 'Tipificación de Motivos' (Motivos Traducidos con Prefijo 'ROBOT - ...')
* **Propósito Operativo:** Administrar el catálogo de motivos traducidos consumidos por la plataforma.
* **Criterios de Entrada:** Vista "Tipificación de Motivos" activa.
* **Lógica de Decisión:** Renderizado de columnas `NRO`, `Motivo`, `Responsable_quiebre`, `Liberación Masiva` y botón `Editar`.
* **Resultado:** Catálogo estructurado de motivos oficiales con prefijo `"ROBOT - ..."`.
* 📌 *Traza Legacy:* `M_motivo::getAllRobot`.

#### Capacidad 5: Parametrización de Co-Responsabilidad (GETEC / DESPLIEGUE) y Liberación Masiva en Motivos Robot
* **Propósito Operativo:** Asignar áreas de resolución del quiebre y habilitar el procesamiento en bloque por archivo de liberación masiva.
* **Criterios de Entrada:** Checkboxes de GETEC, DESPLIEGUE y Liberación Masiva en modal de motivo.
* **Lógica de Decisión:** Persistencia de flags correspondientes en la tabla `motivo` (`RN-FIJ-068` y `RN-FIJ-067`).
* **Resultado:** Enrutamiento a las bandejas operativas y habilitación de destrabe masivo en downstream.
* 📌 *Traza Legacy:* Columnas de responsable y liberación en `motivo`.

#### Capacidad 6: Búsqueda Rápida, Exportación Global y Paginación a 10 Registros por Vista
* **Propósito Operativo:** Dotar a ambas vistas de herramientas de localización de datos, portabilidad y navegación estandarizada.
* **Criterios de Entrada:** Input de búsqueda, botones de exportación (PDF, Excel, CSV, Copiar, Imprimir) y selector de página.
* **Lógica de Decisión:** Paginación estricta de 10 filas por vista y filtrado reactivo sobre la grilla activa.
* **Resultado:** Descargas de reportes y visualización ordenada sin sobrecarga cognitiva.
* 📌 *Traza Legacy:* Controles Datatable Buttons y Paginador.

#### Capacidad 7: Inyección Automatizada RPA y Bloqueo de Selección Manual en Bandejas Downstream
* **Propósito Operativo:** Garantizar que los motivos de quiebre robotizados sean asignados exclusivamente por el robot RPA en Red Fija.
* **Criterios de Entrada:** Ejecución de proceso RPA sobre solicitud de OC en SAP ERP.
* **Lógica de Decisión:** El robot traduce el error mediante este catálogo y actualiza la obra en la bandeja de quiebres; las interfaces humanas bloquean estos motivos de los combos manuales (`RN-FIJ-071` y `RN-FIJ-072`).
* **Resultado:** Automatización transparente y protección de la integridad de los datos de quiebre.
* 📌 *Traza Legacy:* Inyección por backend RPA / API de integración.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las configuraciones gestionadas en este módulo alimentan directamente:
1. **Robots de Automatización RPA (SAP ERP - Red Fija):** Traducen en tiempo de ejecución las respuestas de creación o certificación de OC de SAP a motivos reconocibles por HubLean.
2. **Bandeja de Quiebres e Incidencias:** Agrupa las obras según el área responsable (`GETEC`/`DESPLIEGUE`) y habilita la liberación masiva cuando la bandera se encuentra encendida.
3. **Bandejas de Gestión de Órdenes de Compra:** Ocultan estos motivos de los menús desplegables para preservar la naturaleza robotizada del proceso.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - Mapeo Robot):** *Dado que* el gestor se encuentra en la vista "Tipificación de Robot", *cuando* pulsa "Crear nuevo motivo", selecciona el motivo traducido "ROBOT - ERROR PRECIO UNITARIO", establece "¿Es un quiebre?" en "Sí", ingresa la nomenclatura técnica "El precio unitario de la web no corresponde..." y hace clic en "Aceptar", *entonces* el sistema guarda la equivalencia en base de datos, registra la traza de auditoría, cierra el modal y muestra el registro en la grilla paginada.
* **Escenario Excepción - Transacción Exitosa:** *Dado que* el gestor registra una equivalencia para "Transacción exitosa", *cuando* selecciona dicho motivo y marca "¿Es un quiebre?" en "No", *entonces* el sistema permite el guardado reconociendo que esta respuesta de SAP representa una atención satisfactoria y no un quiebre de obra.
* **Escenario Exitoso (Tipificación de Motivos):** *Dado que* el gestor se encuentra en la vista "Tipificación de Motivos", *cuando* crea o edita un motivo ingresando la descripción "ROBOT - FALTA PEP", marca GETEC y DESPLIEGUE, activa liberación masiva y selecciona "Activo", *entonces* el motivo queda registrado con co-responsabilidad y habilitado para destrabe masivo en la bandeja de quiebres.
