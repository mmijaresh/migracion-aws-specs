---
flow_id: "FL-FIJ-RT-MANTENTIDAD"
name: "Flujo Oficial de Mantenimiento de Entidad de Licencias"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-080"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mantEntidad"
  permission_db_id: 157
  controller: "controllers/cf_mantenimiento/C_bandeja_entidad.php"
  view: "views/vf_mantenimiento/v_bandeja_entidad.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Entidad de Licencias (`mantEntidad`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENTIDAD`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_bandeja_entidad.php`  
> **Permiso ID:** `157` | **Ruta:** `mantEntidad`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-080`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar a los analistas de **Gestión de Obras y Administración de Licencias** una consola centralizada de administración y mantenimiento de datos maestros para las **Entidades de Licencias Municipales y Gubernamentales (`mantEntidad`)** en Red Fija. Esta consola permite gestionar el catálogo oficial de municipalidades distritales, provinciales y organismos reguladores que emiten autorizaciones de uso de suelo, permisos de interferencia de vías y licencias de construcción para el despliegue de infraestructura de telecomunicaciones, garantizando la integridad referencial frente a las estaciones de licencia de obra.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor Licencias / Administrador | Jefe de Obra EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta y Exploración de Entidades de Licencias** | **A / R** | I | **S** |
| **2. Registro y Alta de Nueva Entidad de Licencias** | **A / R** | I | **R** |
| **3. Actualización de Denominación de Entidad** | **A / R** | I | **R** |
| **4. Baja o Eliminación Controlada de Entidad sin Obras** | **A / R** | I | **R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Técnicas
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `157` (`Entidad de Licencias`, con módulo padre `241` - Nuevo Modelo) habilitado en su perfil de acceso.
* **Integridad Referencial de Dominio:** Toda entidad licenciadora creada en este catálogo maestro queda disponible como insumo obligatorio para la gestión de licencias en la estación técnica de Licencias de los proyectos de Planta Externa.

### 2.2 Catálogos de Dominio
* **Catálogo de Estados Operativos:** `ACTIVO [1]`, `INACTIVO [0]`.
* **Ámbitos Jurisdiccionales de Licencias:**
  - Municipalidades Provinciales y Distritales.
  - Ministerios y Organismos Estatales Reguladores de Vías e Infraestructura.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Visualización del Maestro de Entidades
1. **Acceso a la Consola:** El usuario accede mediante la ruta `mantEntidad`. El sistema valida la sesión y el Permiso DB `157`.
2. **Carga y Despliegue de Grilla:** El sistema recupera el listado completo de entidades registradas en el catálogo maestro y renderiza la tabla interactiva `#data-table` con el correlativo, denominación de la entidad, fecha de registro y botones de acción.

### 3.2 Modalidad de Alta de Nueva Entidad Licenciadora
1. **Apertura de Formulario de Registro:** El operador pulsa el botón de registro de entidad, abriendo la ventana modal `#modalRegEntidad`.
2. **Ingreso y Validación de Datos:** El usuario ingresa la descripción de la nueva entidad en el campo `#descripEnt` dentro del formulario `#formRegEnt`.
3. **Persistencia y Registro de Auditoría:** Al pulsar el botón `#btnSaveEnt`, el sistema valida la no duplicidad de la denominación, realiza la inserción en el catálogo y genera la traza correspondiente en la bitácora de auditoría.

### 3.3 Modalidad de Edición y Actualización de Entidad
1. **Apertura de Formulario de Edición:** El usuario selecciona la acción de edición sobre una fila de la grilla, desplegando el modal `#modalEditEntidad`.
2. **Carga y Modificación de Parámetros:** El sistema precarga los datos actuales en el control `#descripEntEdit` dentro del formulario `#formEditEnt`.
3. **Confirmación de Cambios:** Al accionar `#btnSaveEdit`, el sistema actualiza la descripción y genera la entrada histórica de modificación con fecha y usuario en la bitácora.

### 3.4 Modalidad de Baja o Eliminación Controlada
1. **Solicitud de Eliminación:** El operador pulsa la acción de eliminación en la fila deseada.
2. **Validación de Integridad Referencial:** El sistema valida que la entidad no se encuentre asociada a ningún detalle de estación de licencia en obras existentes.
3. **Eliminación y Refresco:** Si no existen vínculos con obras, se ejecuta la eliminación física del registro y se refresca automáticamente la grilla. Si existen obras asociadas, se bloquea la operación y se notifica al usuario.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Gestor de Licencias / Administrador"]
        A(["🟢 Inicio: Consola Entidades de Licencias"]) --> act_cargar["📋 Acceder a Consola Mantenimiento de Entidad"]
        act_cargar --> act_decision{"❓ Seleccionar Operación"}
        
        act_decision -- "Consultar Catálogo" --> act_grid["📊 Explorar Registros en Grilla Principal (#data-table)"]
        act_decision -- "Registrar Nueva Entidad" --> act_open_reg["📝 Desplegar Formulario de Alta (#modalRegEntidad)"]
        act_decision -- "Modificar Entidad" --> act_open_edit["✏️ Desplegar Formulario de Edición (#modalEditEntidad)"]
        act_decision -- "Eliminar Entidad" --> act_confirm_del["🗑️ Confirmar Solicitud de Eliminación"]

        act_open_reg --> act_input_reg["✍️ Ingresar Nombre de Entidad (#descripEnt)"]
        act_input_reg --> act_save_reg["💾 Pulsar Guardar Entidad (#btnSaveEnt)"]

        act_open_edit --> act_input_edit["✍️ Actualizar Descripción (#descripEntEdit)"]
        act_input_edit --> act_save_edit["💾 Pulsar Actualizar (#btnSaveEdit)"]
    end

    subgraph sub_sistema ["Actor: HubLean (Backend & Servicios de Mantenimiento)"]
        act_cargar --> val_rbac{"🔐 Validación de Permiso RBAC 157"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Pantalla de Login"]
        val_rbac -- "Autorizado" --> proc_load["📊 Recuperar Entidades Registradas y Renderizar Grilla"]
        proc_load --> act_grid

        act_save_reg --> val_dup{"❓ ¿Existe Entidad con Misma Denominación?"}
        val_dup -- "Duplicada" --> err_dup["⚠️ Notificar Duplicidad de Entidad"]
        val_dup -- "Única" --> proc_ins["💾 Insertar Registro y Generar Log de Auditoría"]
        proc_ins --> ok_reg["✅ Confirmar Alta y Recargar Grilla"]

        act_save_edit --> proc_upd["💾 Actualizar Denominación y Generar Log de Modificación"]
        proc_upd --> ok_edit["✅ Confirmar Modificación y Recargar Grilla"]

        act_confirm_del --> val_rel{"❓ ¿Entidad Vinculada a Estación de Licencia?"}
        val_rel -- "Asociada a Obra" --> err_rel["⚠️ Bloquear Eliminación: Entidad Asociada a Obra"]
        val_rel -- "Sin Vinculación" --> proc_del["🗑️ Eliminar Registro de Entidad"]
        proc_del --> ok_del["✅ Confirmar Eliminación y Recargar Grilla"]
    end

    subgraph sub_cierre ["Cierre Operativo"]
        ok_reg & ok_edit & ok_del & err_auth & err_dup & err_rel --> F(["🔴 Fin de la Operación"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Licencias
    participant UI as Consola Web (v_bandeja_entidad)
    participant Ctrl as Controlador Backend de Entidades
    participant Modelo as Servicio de Datos (m_utils)
    participant DB as Repositorio Base de Datos

    Gestor->>UI: 1. Accede a consola de entidades de licencias
    UI->>Ctrl: 2. Solicitar carga de vista inicial de mantenimiento
    Ctrl->>Ctrl: 3. Verificar sesión y Permiso DB 157
    alt Sin Permiso RBAC 157
        Ctrl-->>UI: Redirección forzada a inicio de sesión
    else Con Permiso RBAC 157
        Ctrl->>Modelo: 4. Consultar listado completo de entidades
        Modelo->>DB: 5. Recuperar registros de entidades de licencias
        DB-->>Modelo: 6. Listado de entidades registradas
        Modelo-->>Ctrl: 7. Datos de entidades
        Ctrl-->>UI: 8. Renderizar tabla de entidades (#data-table)
    end

    alt Registro de Nueva Entidad
        Gestor->>UI: 9. Abre formulario de alta e ingresa descripción
        UI->>Ctrl: 10. Enviar solicitud de registro de entidad
        Ctrl->>Modelo: 11. Validar existencia previa de denominación
        Modelo->>DB: 12. Consultar conteo de entidades por nombre
        DB-->>Modelo: 13. Retornar cantidad existente
        alt Denominación ya existe
            Modelo-->>Ctrl: Coincidencia detectada
            Ctrl-->>UI: Notificar error: ya existe esta entidad
        else Denominación no existe
            Ctrl->>Modelo: 14. Registrar entidad en catálogo maestro
            Modelo->>DB: 15. Guardar nuevo registro y bitácora de auditoría
            DB-->>Modelo: 16. Confirmación de inserción
            Modelo-->>Ctrl: Registro exitoso
            Ctrl-->>UI: Confirmar alta exitosa y actualizar tabla
        end
    else Eliminación Controlada de Entidad
        Gestor->>UI: 17. Solicita eliminar entidad seleccionada
        UI->>Ctrl: 18. Enviar solicitud de eliminación de entidad
        Ctrl->>Modelo: 19. Verificar asociaciones activas en licencias de obra
        Modelo->>DB: 20. Consultar presencia en detalle de estación de licencia
        DB-->>Modelo: 21. Retornar cantidad de obras asociadas
        alt Entidad asociada a obras
            Modelo-->>Ctrl: Existen vínculos con obras
            Ctrl-->>UI: Bloquear acción: entidad asociada a itemplan-estacion
        else Entidad sin vínculos
            Ctrl->>Modelo: 22. Ejecutar eliminación del registro
            Modelo->>DB: 23. Eliminar registro de entidad
            DB-->>Modelo: 24. Confirmación de eliminación
            Modelo-->>Ctrl: Eliminación completada
            Ctrl-->>UI: Confirmar eliminación y refrescar tabla
        end
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#data-table` | Grilla DataTable | Tabla de Entidades de Licencias | Muestra el catálogo con correlativo, denominación, fecha de registro y acciones de fila. |
| `#formRegEnt` | Formulario Modal | Formulario de Alta de Entidad | Contenedor de captura para el registro de una nueva entidad licenciadora. |
| `#descripEnt` | Campo Texto Input | Denominación de Nueva Entidad | Campo obligatorio en alta. Se almacena en mayúsculas y valida duplicidad. |
| `#btnSaveEnt` | Botón Acción | Invocación de Guardado de Entidad | Dispara la validación de campos y el registro de la nueva entidad. |
| `#formEditEnt` | Formulario Modal | Formulario de Edición de Entidad | Contenedor de captura para la modificación de la entidad seleccionada. |
| `#descripEntEdit` | Campo Texto Input | Denominación a Modificar | Campo obligatorio en edición. Carga la descripción actual para su ajuste. |
| `#btnSaveEdit` | Botón Acción | Invocación de Actualización | Dispara la persistencia de cambios de la entidad seleccionada. |
| `#modalRegEntidad` | Ventana Modal | Contenedor Modal de Alta | Diálogo modal que aloja el formulario de creación de entidad. |
| `#modalEditEntidad` | Ventana Modal | Contenedor Modal de Edición | Diálogo modal que aloja el formulario de modificación de entidad. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 157 o sesión vencida | `MSG-FIJ-001` | `hasPermiso == false` | Control de Accesos / Seguridad | Redirección forzada al login | "Su sesion ha experiado, ingrese nuevamente!!" |
| Intento de registro sin ingresar descripción | `MSG-FIJ-002` | `descEntidad == null` | Gestión de Licencias | Bloqueo en validación y notificación Toast | "Debe ingresar una descripcion para registrar la entidad!!" |
| Intento de registro con denominación existente | `MSG-FIJ-003` | `flgExistEnt > 0` | Gestión de Licencias | Bloqueo transaccional y alerta Toast | "Ya existe esta entidad, ingrese otra por favor!!" |
| Error al recuperar datos de entidad para modificar | `MSG-FIJ-004` | `idEntidad == null` | Soporte Funcional | Alerta de notificación al usuario | "Hubo un error al traer los datos a actualizar, intentelo de nuevo!!" |
| Error al recibir identificador para consulta o eliminación | `MSG-FIJ-005` | Identificador no recibido | Soporte Funcional | Alerta de notificación al usuario | "Hubo un error en recibir los datos!!" |
| Intento de eliminar entidad vinculada a obras | `MSG-FIJ-006` | `flgExisteEntidad > 0` | Gestión de Licencias | Bloqueo transaccional de eliminación | "No puede eliminar una entidad que ha sido acosiada a itemplan-estacion" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 - Autorización y Control de Acceso RBAC:** El mantenimiento y configuración del catálogo de entidades de licencias está restringido a usuarios con el Permiso DB `157` (`Entidad de Licencias`).
* **RN-GLO-002 - Auditoría e Inmutabilidad de Trazabilidad:** Todo registro de alta o modificación de una entidad genera un registro inmutable en la bitácora de auditoría con la estampa de tiempo y el usuario que ejecutó la acción.
* **RN-FIJ-001 - Integridad Referencial de Licencias de Obra:** Queda estrictamente prohibida la eliminación física o desvinculación de una entidad de licencias que se encuentre asociada a una obra en ejecución o liquidada en el detalle de la estación de licencias.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Administración y Mantenimiento del Catálogo de Entidades de Licencias [HU-FIJ-080]
* **Propósito Operativo:** Administrar el ciclo de vida completo de las entidades de licencias municipales y gubernamentales para Red Fija, incluyendo la consulta en grilla, registro de nuevas entidades con control de no duplicidad, edición de denominaciones con auditoría histórica y eliminación condicionada a la ausencia de obras asociadas.
* **Criterios de Entrada:** Sesión activa con Permiso DB `157`. Parámetros de formulario `#descripEnt`, `#descripEntEdit` e identificador de entidad seleccionado.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación estricta de autorización RBAC sobre el Permiso DB `157` (`RN-GLO-001`).
  - Validación de unicidad de denominación de entidad previo a la persistencia del alta.
  - Registro de auditoría delta en bitácora para eventos de inserción y modificación (`RN-GLO-002`).
  - Validación de integridad referencial: bloqueo absoluto de eliminación si el conteo de obras asociadas en la estación de licencias es mayor a cero (`RN-FIJ-001`).
* **Resultado y Efecto de Negocio:** Catálogo maestro de entidades de licencias homologado, consistente y auditable para el aprovisionamiento de licencias de obra en Red Fija.
* 📌 *Traza Legacy de Verificación:* Controlador `controllers/cf_mantenimiento/C_bandeja_entidad.php` (`index`, `registrarEntidad`, `updateEntidad`, `getDetalleEntidad`, `deleteEntidad`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las entidades de licencias administradas en este módulo alimentan directamente la estación técnica de Licencias en los proyectos de Planta Externa, donde se gestionan los expedientes de permisos municipales, tiempos de tramitación y resoluciones administrativas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario Exitoso 1 (Happy Path - Alta de Entidad):**
  * **Dado que** el gestor de licencias cuenta con una sesión válida y Permiso DB `157`,
  * **Cuando** ingresa una descripción única en `#descripEnt` y pulsa `#btnSaveEnt`,
  * **Entonces** el sistema registra la entidad en el catálogo maestro, inserta la traza de auditoría y actualiza la grilla `#data-table` mostrando el nuevo registro.

* **Escenario Exitoso 2 (Happy Path - Modificación de Entidad):**
  * **Dado que** el usuario selecciona una entidad existente y abre `#modalEditEntidad`,
  * **Cuando** actualiza la denominación en `#descripEntEdit` y confirma con `#btnSaveEdit`,
  * **Entonces** el sistema actualiza el registro, persiste la bitácora de modificación y refresca la tabla.

* **Escenario de Bloqueo 1 (Duplicidad en Registro):**
  * **Dado que** se ingresa una denominación que ya se encuentra registrada en el sistema,
  * **Cuando** el usuario intenta guardar el formulario de registro,
  * **Entonces** el sistema bloquea la transacción y notifica el mensaje catalogado `MSG-FIJ-003`: `"Ya existe esta entidad, ingrese otra por favor!!"`.

* **Escenario de Bloqueo 2 (Eliminación Denegada por Vínculo con Obras):**
  * **Dado que** se solicita la eliminación de una entidad que cuenta con expedientes de obra vinculados en la estación de licencias,
  * **Cuando** el sistema evalúa la condición de integridad referencial,
  * **Entonces** interrumpe la eliminación y despliega el mensaje catalogado `MSG-FIJ-006`: `"No puede eliminar una entidad que ha sido acosiada a itemplan-estacion"`.
