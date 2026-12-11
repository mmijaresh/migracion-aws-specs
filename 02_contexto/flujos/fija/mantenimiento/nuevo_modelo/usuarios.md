---
flow_id: "FL-FIJ-RT-MUSUARIO"
name: "Flujo Oficial de Mantenimiento Legacy de Usuarios"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  epic_key: "HL-134"
  epic_name: "Gestion Integral de Identidades y Usuarios Red Fija"
  priority: "High"
  labels: ["fija", "mantenimiento", "usuarios", "rbac", "seguridad"]
  child_stories:
    - "HU-FIJ-USR-01"
    - "HU-FIJ-USR-02"
    - "HU-FIJ-USR-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mUsuario"
  permission_db_id: 34
  controller: "controllers/cf_mantenimiento/C_usuario.php"
  method: "index"
  tables_read:
    - "empresacolab"
    - "jefatura_sap"
    - "perfil"
    - "proyecto"
    - "tipo_restriccion"
    - "usuario"
    - "usuario_validador_pqt"
    - "zonal"
  tables_write:
    - "log_usuario_mantenimiento"
    - "usuario"
    - "usuario_validador_pqt"
    - "usuario_x_tipo_restriccion"
  views:
    - "vf_mantenimiento/v_usuario"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento Legacy de Usuarios (`mUsuario`)

> **Identificador del Flujo:** `FL-FIJ-RT-MUSUARIO`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_usuario.php`  
> **Permiso ID:** `34` | **Ruta:** `mUsuario`  
> **Épica Madre:** `HL-134` | **Historias Hijas:** `HU-FIJ-USR-01, HU-FIJ-USR-02, HU-FIJ-USR-03`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Proporcionar la consola de administración y mantenimiento de datos maestros para la **Nómina de Usuarios (`mUsuario`)** en Red Fija. Esta consola gestiona las cuentas de usuario de personal interno de Telefónica y Empresas Colaboradoras (EECC), sus datos personales (nombres, documento nacional de identidad, correo corporativo, credenciales de acceso), perfiles operativos asignados, vinculación a contratas, zonales operativas, firma digital y parametrización de validadores de certificación.

> ℹ️ **Nota de Coexistencia y Migración (Legacy vs. Target HubLean):**  
> El módulo `mUsuario` (Permiso DB `34`) opera como la consola legacy de administración de usuarios en PlanObra 2.0. En la evolución del sistema, coexiste con `getAdmUsuario` (Permiso DB `431`), mientras que en la arquitectura target HubLean (AWS Spring Boot 3) la gestión de identidades migra centralizadamente hacia **Keycloak IAM / OAuth2 OIDC** mediante Scopes JWT (`fija:admin:users`, `fija:core:view`).

### 1.2 Alcance
Abarca la consulta consolidada de la nómina de usuarios en grilla interactiva, activación y desactivación lógica de cuentas en el catálogo maestro, actualización integral de datos personales, asignación de perfiles operativos, asignación de empresa colaboradora y zonales, carga de firma digital, configuración de niveles de validación por jefatura y proyecto, y registro inmutable en la bitácora de auditoría.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Administrador / Soporte TI | Gestor de Obra / Supervisor | Jefe de Obra EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Filtrado de Nómina de Usuarios** | **A / R** | C | I | **S** |
| **2. Modificación de Perfiles, EECC y Zonales** | **A / R** | C | I | **S** |
| **3. Parametrización de Niveles de Validación** | **A / R** | I | I | **S** |
| **4. Activación y Desactivación Lógica de Cuentas** | **A / R** | I | I | **S** |
| **5. Auditoría Transaccional en Bitácora Delta** | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Operación
* **Autenticación Obligatoria:** El usuario debe contar con sesión activa y tener asignado el Permiso DB `34` (`Usuarios`) bajo el árbol de permisos de Nuevo Modelo.
* **Integridad de Documento de Identidad:** El Documento Nacional de Identidad (DNI) ingresado debe ser numérico de 8 dígitos y único en toda la nómina registrada.
* **Catálogos Base Habilitados:** Deben existir empresas colaboradoras activas, perfiles de seguridad definidos, zonales geográficas y jefaturas técnicas parametrizadas en el sistema.

### 2.2 Catálogos de Dominio Asociados

* **Catálogo de Empresas Colaboradoras (`empresacolab`):**
  - Entidades contratistas habilitadas para asignación a usuarios de contrata (excluyendo registros internos reservados).
* **Catálogo de Perfiles Operativos (`perfil`):**
  - Perfiles de acceso asignables a usuarios (ej. `ADMINISTRADOR`, `TI_SOPORTE`, `GESTOR DE OBRA`, `JEFE DE OBRA EECC`). Los usuarios sin rol administrador no pueden autoasignar ni remover el perfil de administrador.
* **Catálogo de Zonales Geográficas (`zonal`):**
  - Zonales territoriales operativas habilitadas para asignación de cobertura del usuario.
* **Catálogo de Jefaturas Técnicas (`jefatura_sap`):**
  - Jefaturas zonales y departamentales para asignación de roles validadores en certificación.
* **Catálogo de Tipos de Restricción (`tipo_restriccion`):**
  - Restricciones operativas aplicables al usuario (acceso restringido por proyecto, tipo de obra o estación).
* **Catálogo de Estados Operacionales de Cuenta:**
  - `ACTIVO [1]`: Cuenta de usuario habilitada para iniciar sesión y operar en la plataforma.
  - `INACTIVO [0]`: Cuenta de usuario desactivada lógicamente, inhabilitada para el acceso al sistema.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola opera mediante tres modalidades de trabajo estructuradas:

### 3.1 Operativa de Consulta y Navegación de Nómina de Usuarios (Modalidad Consulta)
1. **Paso 1 (Acceso a la Consola):** El operador autorizado accede a la ruta `mUsuario`. El sistema verifica el Permiso DB `34`.
2. **Paso 2 (Carga de Catálogos y Nómina):** El sistema recupera la nómina consolidada de usuarios activos e inactivos (excluyendo identificadores de cuentas maestras reservadas), resolviendo los nombres de perfiles asociados, empresa colaboradora y enlace a firma digital.
3. **Paso 3 (Filtrado Reactivo):** El operador puede utilizar la barra de búsqueda interactiva de la tabla para filtrar por nombre de usuario, apellidos, DNI, correo electrónico, perfil o empresa colaboradora.
4. **Paso 4 (Acciones en Grilla):** Desde cada fila de la grilla `#data-table`, el operador puede abrir el modal de edición de datos, alternar el estado operativo mediante activación o desactivación rápida, o visualizar la evidencia de firma digital registrada.

### 3.2 Operativa de Edición Integral de Usuario (Modalidad Edición Modal)
1. **Paso 1 (Invocación de Formulario Modal):** El operador hace clic en el botón de edición de un usuario en `#data-table`. El sistema solicita la información detallada del usuario y abre el formulario modal `#modal-large` cargando los valores vigentes en cada campo y pestaña.
2. **Paso 2 (Captura de Datos Personales y Credenciales):** El operador actualiza nombres, apellido paterno, apellido materno, DNI, correo corporativo y, de requerirse, una nueva contraseña de acceso.
3. **Paso 3 (Asignación de Perfil, Contrata y Zonales):** El operador selecciona el perfil o perfiles asignados, la empresa colaboradora correspondiente, las zonales autorizadas y la bandera de acceso directo a módulos externos. Si el usuario logueado no es administrador, el sistema mantiene protegido el perfil de administrador sin permitir su alteración.
4. **Paso 4 (Configuración de Validación de Certificación y Restricciones):** En caso de configurar al usuario como validador de certificación, el operador selecciona los proyectos asignados, jefaturas técnicas y nivel de validación requerido. Asimismo, selecciona las restricciones operativas aplicables.
5. **Paso 5 (Carga de Firma Digital y Confirmación):** El operador puede adjuntar un archivo de imagen con la firma digital del usuario. Al presionar el botón de modificación, el sistema registra la bitácora inmutable en el log de auditoría, persiste los cambios en la base de datos y refresca la grilla de usuarios confirmando el éxito de la operación.

### 3.3 Operativa de Activación y Desactivación Rápida de Cuenta (Modalidad Estado)
1. **Paso 1 (Selección de Acción):** En la grilla `#data-table`, el operador presiona el icono de desactivación (para cuentas activas) o activación (para cuentas inactivas).
2. **Paso 2 (Confirmación Modal):** El sistema abre la ventana modal de confirmación `#eliminar` indicando el cambio de estado solicitado.
3. **Paso 3 (Persistencia de Estado):** Al confirmar, el sistema ejecuta la actualización del estado operacional de la cuenta (`ACTIVO [1]` o `INACTIVO [0]`), actualiza la grilla y emite la notificación correspondiente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_consola ["1. Consola y Navegación de Nómina de Usuarios"]
        st_start(["🟢 Inicio: Acceso a Consola de Usuarios"]) --> act_cargar["📋 Cargar Consola y Catálogos Maestros de Seguridad"]
        act_cargar --> act_filtro["🔍 Filtrar Nómina de Usuarios por Nombre, DNI, Correo o Perfil"]
        act_filtro --> act_seleccion{"❓ Seleccionar Acción Operativa en Grilla"}
    end

    subgraph sub_evaluacion ["2. Procesamiento de Negocio y Control RBAC"]
        act_cargar --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 34?"}
        gw_rbac -->|No| st_denegado["🔴 Bloqueo: Redirección por Acceso Denegado"]
        gw_rbac -->|Sí| act_nomina["📊 Desplegar Grilla Consolidada de Usuarios (#data-table)"]
        act_nomina --> act_seleccion
        
        act_seleccion -->|Editar Cuenta| act_recup_datos["⚡ Consultar Ficha Integral de Usuario"]
        act_recup_datos --> act_abrir_modal["📝 Desplegar Modal de Edición de Usuario (#modal-large)"]
        
        act_seleccion -->|Desactivar Cuenta| act_modal_desac["🛑 Abrir Modal de Confirmación de Desactivación (#eliminar)"]
        act_seleccion -->|Activar Cuenta| act_modal_act["🟢 Abrir Modal de Confirmación de Activación (#eliminar)"]
    end

    subgraph sub_edicion ["3. Captura y Parametrización en Modal"]
        act_abrir_modal --> inp_personales["👤 Actualizar Datos Personales, DNI y Correo Corporativo"]
        inp_personales --> inp_perfil["🔑 Asignar Perfiles Operativos, Contrata EECC y Zonales"]
        inp_perfil --> inp_certificacion["🛡️ Parametrizar Proyectos, Jefaturas y Niveles de Validación"]
        inp_certificacion --> inp_firma["✍️ Adjuntar Archivo de Firma Digital (Opcional)"]
        inp_firma --> act_guardar["💾 Confirmar Modificación de Usuario (#refresh)"]
    end

    subgraph sub_persistencia ["4. Validación, Auditoría y Persistencia Transaccional"]
        act_guardar --> val_certi{"❓ ¿Datos de Validación de Certificación Completos?"}
        val_certi -->|Incompletos| err_certi["⚠️ Bloqueo: Ingrese Jefatura, Proyecto y Nivel de Validación"]
        val_certi -->|Completos| proc_audit["📝 Generar Registro Inmutable en Bitácora de Auditoría"]
        
        proc_audit --> proc_save["💾 Persistir Modificaciones en Catálogo de Usuarios"]
        proc_save --> proc_refresh["🔄 Actualizar Grilla y Notificar Modificación Exitosa"]
        
        act_modal_desac --> proc_desac["🔄 Actualizar Estado de Cuenta a Inactivo en Catálogo"]
        proc_desac --> proc_refresh
        
        act_modal_act --> proc_act["🔄 Actualizar Estado de Cuenta a Activo en Catálogo"]
        proc_act --> proc_refresh
        
        proc_refresh --> st_fin(["🔴 Fin: Operación de Usuario Concluida"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte TI
    participant UI as Consola Web (v_usuario)
    participant Backend as Controlador C_usuario
    participant Modelo as Modelo m_usuario
    participant DB as Base de Datos Aurora

    Admin->>UI: 1. Navega a ruta mUsuario
    UI->>Backend: 2. Solicitud de apertura y renderizado de consola
    Backend->>Backend: 3. Evalúa sesión activa y Permiso RBAC 34
    alt Sin Permiso RBAC 34 o Sesión Expirada
        Backend-->>UI: 4. Redirige a pantalla de inicio de sesión
    else Con Permiso RBAC 34
        Backend->>Modelo: 5. Consultar nómina de usuarios, perfiles, contratas y zonales
        Modelo->>DB: 6. Recuperar usuarios y catálogos de soporte
        DB-->>Modelo: 7. Retorna conjunto de registros
        Modelo-->>Backend: 8. Entrega nómina y listas maestras
        Backend-->>UI: 9. Renderiza vista con grilla interactiva (#data-table)
    end

    alt Modalidad Edición de Usuario
        Admin->>UI: 10. Pulsa icono de edición en fila de usuario
        UI->>Backend: 11. Solicitar ficha detallada de usuario por identificador
        Backend->>Modelo: 12. Consultar usuario, validación de certificación y restricciones
        Modelo->>DB: 13. Recuperar datos personales, perfil, contrata, proyectos y niveles
        DB-->>Modelo: 14. Retorna ficha de datos
        Modelo-->>Backend: 15. Entrega estructura de usuario
        Backend-->>UI: 16. Abre ventana modal (#modal-large) y precarga información

        Admin->>UI: 17. Modifica datos, asignaciones o validadores y pulsa Modificar (#refresh)
        UI->>Backend: 18. Envía formulario con datos personales, perfiles, niveles y archivo de firma
        Backend->>Backend: 19. Evalúa consistencia de datos de validación de certificación
        Backend->>Modelo: 20. Insertar registro en bitácora de auditoría de usuarios
        Modelo->>DB: 21. Almacenar evento de auditoría
        DB-->>Modelo: 22. Confirma registro de auditoría
        Backend->>Modelo: 23. Actualizar niveles de validación, restricciones y datos de usuario
        Modelo->>DB: 24. Persistir modificaciones de usuario y dependencias
        DB-->>Modelo: 25. Confirma actualización exitosa
        Modelo-->>Backend: 26. Retorna confirmación de almacenamiento
        Backend-->>UI: 27. Cierra modal, refresca grilla de usuarios y notifica éxito
    else Modalidad Desactivación o Activación de Cuenta
        Admin->>UI: 28. Pulsa icono de cambio de estado en fila de usuario
        UI->>Backend: 29. Transmite solicitud de actualización de estado de cuenta
        Backend->>Modelo: 30. Actualizar indicador de estado en catálogo de usuarios
        Modelo->>DB: 31. Persistir cambio de estado operativo (Activo / Inactivo)
        DB-->>Modelo: 32. Confirma actualización de estado
        Modelo-->>Backend: 33. Retorna confirmación de estado
        Backend-->>UI: 34. Actualiza fila en grilla y confirma operación al usuario
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#data-table` | Grilla DataTable | Nómina de Usuarios Registrados | Tabla consolidada que presenta: Usuario, Nombres, Ape. Paterno, Ape. Materno, DNI, Estado Usuario, Emp. Colab, Perfil, Firma y Acciones. |
| `#modal-large` | Ventana Modal | Formulario de Edición de Usuario | Contenedor modal para modificar datos personales, perfiles operativos, empresa colaboradora, zonales y parámetros de validación. |
| `#eliminar` | Ventana Modal | Confirmación de Cambio de Estado | Ventana modal de advertencia para confirmar la activación o desactivación de la cuenta de usuario. |
| `#formActualizarUsuario` | Formulario Web | Captura de Información de Cuenta | Formulario que recopila las entradas de datos personales, credenciales, perfiles y selectores del usuario. |
| `#nombres` | Campo de Texto | Entrada Alfanumérica de Nombres | Nombres del usuario. Campo obligatorio. |
| `#paterno` | Campo de Texto | Entrada de Apellido Paterno | Apellido paterno del usuario. Campo obligatorio. |
| `#materno` | Campo de Texto | Entrada de Apellido Materno | Apellido materno del usuario. Campo complementario. |
| `#dni` | Campo de Texto | Documento Nacional de Identidad | Cadena numérica de 8 dígitos representativa del documento de identidad. Obligatorio y no duplicado. |
| `#email` | Campo de Texto | Correo Electrónico Corporativo | Dirección de correo electrónico corporativo con formato válido estándar. Obligatorio. |
| `#user` | Campo de Texto | Identificador de Cuenta de Acceso | Nombre de usuario unívoco para inicio de sesión en la plataforma. Obligatorio e irrepetible. |
| `#pass` | Campo Contraseña | Clave de Acceso al Sistema | Contraseña cifrada de acceso. Permite actualización de credenciales. |
| `#empresa` | Selector Desplegable | Catálogo de Empresas Colaboradoras (`empresacolab`) | Asignación de la Empresa Colaboradora perteneciente o asociada al usuario. |
| `#perfil` | Selector Desplegable Múltiple | Catálogo de Perfiles Operativos (`perfil`) | Selección de perfiles de acceso asignados al usuario. Protegido contra modificación no autorizada de perfil de administrador. |
| `#zonas` | Selector Desplegable Múltiple | Catálogo de Zonales Geográficas (`zonal`) | Zonales operativas autorizadas para la gestión y visibilidad del usuario. |
| `#cmbProyectoEdit` | Selector Desplegable Múltiple | Catálogo de Proyectos (`proyecto`) | Proyectos asignados para atribuciones de validación técnica de certificación. |
| `#cmbJefatura` | Selector Desplegable Múltiple | Catálogo de Jefaturas (`jefatura_sap`) | Jefaturas técnicas asociadas a las atribuciones de validación. |
| `#cmbNivel` | Selector Desplegable Múltiple | Niveles de Validación de Certificación | Niveles de aprobación técnica asignados al usuario validador. |
| `#cmbRestriccion` | Selector Desplegable Múltiple | Catálogo de Restricciones (`tipo_restriccion`) | Restricciones operativas asignadas a la cuenta. |
| `#accesoSinFix` | Casilla de Selección (Checkbox) | Bandera de Acceso Externo | Habilita el acceso directo a la consola de liquidación sin validación de fijación. |
| `#fileFirma` | Selector de Archivo (Upload) | Carga de Archivo Gráfico | Permite adjuntar la firma digital del usuario en formato de imagen para suscripción de actas. |
| `#refresh` | Botón Primario | Disparador de Modificación | Valida la coherencia de campos del formulario y transmite la actualización transaccional al backend. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 34 o sesión expirada | `MSG-FIJ-001` | `usernameSession == null` | Control de Accesos / Seguridad | Redirección forzada al login | "Su sesión ha expirado, ingrese nuevamente al sistema" |
| Parámetros incompletos en configuración de validación | `MSG-FIJ-002` | `Debe ingresar los datos completos de validacion certificacion.` | Ingeniería / Certificación | Bloqueo preventivo de guardado | "Debe ingresar los datos completos de validacion certificacion." |
| Falla al cargar archivo de imagen de firma digital | `MSG-FIJ-003` | `Hubo un problema con la carga del archivo 1 al servidor, comuniquese con el administrador.` | Soporte Funcional / Sistemas | Notificación de alerta y rechazo de carga | "Hubo un problema con la carga del archivo 1 al servidor, comuniquese con el administrador." |
| Error al registrar en bitácora de auditoría | `MSG-FIJ-004` | `log error` | Infraestructura / Seguridad | Reversión transaccional inmediata | "log error" |
| Documento Nacional de Identidad o Usuario ya registrado | `MSG-FIJ-005` | `Duplicate User or DNI Record` | Administración de Usuarios / TI | Bloqueo de persistencia por duplicidad | "El Documento Nacional de Identidad o nombre de usuario ingresado ya se encuentra registrado en el sistema" |
| Identificador de usuario inexistente o inválido para consulta | `MSG-FIJ-006` | `idUsuario null or not found` | Soporte Funcional / Sistemas | Notificación de advertencia en pantalla | "No se encontró el registro de usuario solicitado" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | El acceso a la consola de administración de usuarios y la ejecución de modificaciones maestras está estrictamente restringido a usuarios que cuenten con el Permiso DB `34` (`Usuarios`). | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Trazabilidad y Auditoría Transaccional | Toda modificación de datos personales, credenciales, perfiles, asignaciones de contrata o niveles de validación genera obligatoriamente un registro inmutable en la bitácora de auditoría (`log_usuario_mantenimiento`), capturando autor, fecha y datos modificados. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-001` | Unicidad de Identidad y Cuenta de Acceso | El Documento Nacional de Identidad (DNI) y el nombre de usuario de acceso deben ser únicos e irrepetibles en todo el catálogo maestro de usuarios de la plataforma. | REGISTRO NUEVO | VALIDADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado de Nómina General de Usuarios [HU-FIJ-USR-01]
* **Propósito Operativo:** Permitir a los administradores de sistemas y soporte TI consultar, explorar y auditar la nómina consolidada de cuentas de usuario en Red Fija, visualizando su estado de cuenta, empresa colaboradora asociada, perfiles de seguridad asignados y firma digital registrada.
* **Criterios de Entrada:** Sesión activa con Permiso DB `34`. Criterios opcionales de búsqueda en tiempo real mediante la grilla interactiva.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación de credenciales de usuario y comprobación de autorización RBAC sobre Permiso DB `34` (`RN-GLO-001`). Si el usuario no cuenta con privilegios, el sistema deniega el acceso y redirige a la pantalla de inicio de sesión (`MSG-FIJ-001`).
  - Recuperación de la lista consolidada de usuarios desde la base de datos, excluyendo cuentas maestras reservadas del sistema.
  - Resolución dinámica de nombres de perfil asociados a cada usuario mediante cruce con el catálogo de perfiles.
  - Despliegue de grilla interactiva `#data-table` con opciones de búsqueda, ordenamiento y visualización de firma digital.
* **Resultado y Efecto de Negocio:** Visualización transparente del estado de las cuentas operativas de la plataforma, facilitando la supervisión y control de accesos de personal propio y contratas.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `makeHTLMTUsuario()` y `getPerfilesByIdArray()` en `controllers/cf_mantenimiento/C_usuario.php`.

#### Capacidad 2: Modificación Integral de Datos de Usuario, Perfiles y Asignaciones [HU-FIJ-USR-02]
* **Propósito Operativo:** Proveer la interfaz para la actualización de datos personales, credenciales de acceso, asignación de perfiles operativos, empresa colaboradora, zonales territoriales, archivo de firma digital y niveles de validación técnica de certificación.
* **Criterios de Entrada:** Identificador de usuario seleccionado en grilla. Formulario modal `#modal-large` con datos personales, perfiles, contrata, zonales, proyecto, jefatura y nivel de validación completados.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `34` para ejecución de modificaciones (`RN-GLO-001`).
  - Protección de perfil de administrador: si el usuario operador no es administrador, no se permite otorgar ni retirar el perfil de administrador de ninguna cuenta.
  - Validación de consistencia en parámetros de validación de certificación: si se ingresa jefatura, se exige proyecto y nivel de validación completos; de lo contrario, se bloquea la operación con `MSG-FIJ-002`.
  - En caso de adjuntar archivo de firma digital, se valida el formato y se transfiere al repositorio de imágenes del sistema (`MSG-FIJ-003`).
  - Registro obligatorio e inmutable del evento de modificación en la bitácora de auditoría (`RN-GLO-002`, `MSG-FIJ-004`).
  - Almacenamiento seguro de modificaciones en el catálogo de usuarios, actualización de tablas de relaciones de validación y refresco dinámico de la grilla de nómina.
* **Resultado y Efecto de Negocio:** Cuentas de usuario debidamente configuradas con sus perfiles de seguridad, atribuciones territoriales y de certificación vigentes, garantizando el cumplimiento de políticas de control de acceso.
* 📌 *Traza Legacy de Verificación:* Métodos `getInforUsuarioById()` y `updateUser()` en `controllers/cf_mantenimiento/C_usuario.php`.

#### Capacidad 3: Gestión de Estado Operacional de Cuenta (Activación y Desactivación) [HU-FIJ-USR-03]
* **Propósito Operativo:** Permitir al administrador suspender o reactivar de manera controlada el acceso de una cuenta de usuario al sistema sin eliminar físicamente el registro histórico de la base de datos.
* **Criterios de Entrada:** Identificador del usuario seleccionado en la grilla y confirmación de la acción en la ventana modal `#eliminar`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Comprobación de privilegios de administración con Permiso DB `34` (`RN-GLO-001`).
  - En solicitud de desactivación, el sistema actualiza el estado operativo de la cuenta a `INACTIVO [0]`, inhabilitando el inicio de sesión del usuario en la plataforma.
  - En solicitud de activación, el sistema actualiza el estado operativo de la cuenta a `ACTIVO [1]`, restituyendo los privilegios de acceso del usuario.
  - Registro del cambio de estado y actualización visual inmediata de la fila correspondiente en la grilla de usuarios.
* **Resultado y Efecto de Negocio:** Control ágil y seguro del ciclo de vida de las cuentas de usuario, previniendo accesos indebidos de personal desvinculado o con contratos concluidos.
* 📌 *Traza Legacy de Verificación:* Métodos `updatedesac()` y `updateactiv()` en `controllers/cf_mantenimiento/C_usuario.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las cuentas de usuario y perfiles administrados en esta consola alimentan de forma directa los mecanismos de autenticación y autorización en todos los módulos de Red Fija (liquidación de obra, certificación, adjudicación de contratas y suscripción de actas mediante firma digital). En la arquitectura target, estas identidades se sincronizan hacia el directorio corporativo Keycloak IAM.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el administrador cuenta con sesión activa y Permiso DB `34`, *cuando* selecciona un usuario en `#data-table`, modifica su correo corporativo y asignación de contrata y presiona Modificar (#refresh), *entonces* el sistema registra la auditoría inmutable, persiste los cambios en la base de datos, actualiza la grilla y confirma la operación exitosa.
* **Escenario de Bloqueo por Datos Incompletos:** *Dado que* el operador asigna una jefatura para validación técnica de certificación pero omite seleccionar el proyecto o nivel de validación correspondiente, *cuando* presiona Modificar, *entonces* el sistema detiene la transacción, emite la alerta `MSG-FIJ-002` en pantalla y mantiene los datos previos sin alterar la base de datos.
* **Escenario de Desactivación Controlada de Cuenta:** *Dado que* el usuario se encuentra en estado `ACTIVO [1]`, *cuando* el administrador presiona el icono de desactivación y confirma la operación en el modal `#eliminar`, *entonces* el sistema actualiza el estado a `INACTIVO [0]` y refresca la fila impidiendo accesos posteriores.
