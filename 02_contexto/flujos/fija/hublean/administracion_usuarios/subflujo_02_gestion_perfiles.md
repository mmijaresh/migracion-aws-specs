---

flow_id: "SUBFLUJO-HUB-010-02"

domain: "fija"

subdomain: "hublean"

status: "IN_REVIEW"

module: "Mantenimiento"

title: "Sub-Flujo 02: Parametrización de Perfiles y Matriz de Permisos"

route: "getAdmUsuario#v-pills-profile"

applicable_business_rules:

  - RN-GLO-001

  - RN-GLO-002

participants:

  - "Administrador de Sistema / Roles RBAC"

  - "Sistema PlanObra HubLean"

parent_flow: "administracion_usuarios.md"

child_flows: []



child_stories:

  - "HU-FIJ-070"



permission_db_id: 431

fg_modulo: 3

---



# Flujo Oficial de Negocio: Sub-Flujo 02: Parametrización de Perfiles y Matriz de Permisos



> **Identificador Único:** `SUBFLUJO-HUB-010-02`  

> **Dominio / Subdominio:** Fija / HubLean (Co-administración con Dominio +Despliegue)  

> **Ruta Principal (HTTP/REST):** `getAdmUsuario#v-pills-profile`  

> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB 431: Administracion de usuarios - Roles Autorizados: ADMINISTRADOR, AUDITORIA, SEGURIDAD)



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Gestionar la definición de perfiles de acceso RBAC (`ADM. PERFIL`) y la asignación granular de módulos/permisos tanto para el dominio **Red Fija** como para **+Despliegue** a través del modal `#modalRegistroPerfil`.



### 1.2 Componentes e Interfaz de Usuario

- **Tabla Principal**: `#contTablaPerfilAdm` (`tbAdmPerfil`).

- **Botón Agregar**: `+ Add` en cabecera de tabla (`openModalRegistrarPerfil`).

- **Modal Principal**: `#modalRegistroPerfil`.

  - Campo `PERFIL` (`#perfil` Input Text): Nombre único descriptivo del perfil.

  - Selector `PERMISOS FIJA` (`#cmbPermisos` Select2 múltiple): Selección de módulos de Red Fija (Cotización, Crecimiento Vertical, Gestión VR, Mantenimiento, Obras Públicas, Planta Interna, Reportes).

  - Selector `PERMISOS MAS DESPLIEGUE` (`#cmbPermisosMasDesp` Select2 múltiple): Selección de módulos de +Despliegue (Bandeja Obras, Certificación, Validación, Mantenimiento Subproyectos).



### 1.3 Actores y Permisos RACI



| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Roles RBAC** (Perfil RBAC Permiso 431) | Responsable (R) / Aprobador (A) | Crea nuevos perfiles, asigna permisos cross-domain y conmuta el estado de vigencia. |
| **Auditor de Seguridad** | Consultado (C) | Audita los permisos activados por cada perfil. |
| **Sistema PlanObra HubLean** | Informado (I) | Persiste perfiles en `perfil`, `perfil_permiso` y `perfil_permiso_mas_despliegue`. |



---



## 2. Diagrama de Flujo del Proceso



### 2.1 Diagrama de Flujo Operativo de Perfiles (Flowchart Nativo Mermaid)



```mermaid

flowchart TD

    A["🟢 Inicio: Pestaña 2 ADM. PERFIL"] --> B["Carga de Grilla tbAdmPerfil con Perfiles Existentes"]

    B --> C{"¿Acción Operativa Seleccionada en Grilla?"}

    C -- "Clic + Add (Nuevo Perfil)" --> D1["Desplegar Modal #modalRegistroPerfil en Modo Creación"]

    C -- "Clic Lápiz (Editar)" --> D2["Consultar Datos del Perfil y Permisos vía openModalEditarPerfil"]

    C -- "Clic Ojo (Consultar Detalle)" --> D3["Abrir Modal #modalProfile con Usuarios y Permisos Asignados"]

    

    D1 --> E1["Ingresar Nombre de Perfil en Campo #perfil (desc_perfil)"]

    E1 --> E2["Seleccionar Módulos y Permisos de Red Fija en #cmbPermisos"]

    E2 --> E3["Seleccionar Módulos y Permisos de +Despliegue en #cmbPermisosMasDesp"]

    E3 --> F1["Clic en Botón Aceptar (#btnAceptarRegistroPerfil)"]

    

    F1 --> G1{"¿Nombre de Perfil Ya Existe en BD?"}

    G1 -- "Sí" --> H1["🔴 Notificar: Ya existe un perfil registrado con el mismo nombre"]

    G1 -- "No" --> J1["Insertar Nuevo Registro en Tabla perfil y Obtener id_perfil Generado"]

    

    J1 --> J2["Persistir Permisos Fija en perfil_permiso y +Despliegue en perfil_permiso_mas_despliegue"]

    J2 --> K1["🟢 Notificar: Se registró el perfil correctamente"]

    K1 --> L1["Cerrar Modal y Recargar Grilla tbAdmPerfil"]

```



---



## 3. Matriz de Componentes UI, Datos y Reglas de Negocio



### 3.1 Componentes de Interfaz y Selectores



| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#perfil` | Perfil | Input Text | Form Validation (`checkValidity`) |
| `#cmbPermisos` | Permisos Fija | Select2 Multiple | `arrayPemisos[]` en POST |
| `#cmbPermisosMasDesp` | Permisos +Despliegue | Select2 Multiple | `arrayPermisosMasDesp[]` en POST |
| `#btnAceptarRegistroPerfil` | Aceptar | Button Submit | `registrarPerfilAdm` |



### 3.2 Campos y Datos de Negocio por Operación



| Operación / Modal | Componente UI | Campos Leídos / Editables | Endpoint Backend | Impacto y Registro en BD |
| :--- | :--- | :--- | :--- | :--- |
| **Registrar Perfil** | `#modalRegistroPerfil` | `perfil`, `arrayPemisos`, `arrayPermisosMasDesp` | `registrarPerfilAdm` | Inserta en `perfil`, asocia llaves en `perfil_permiso` y `perfil_permiso_mas_despliegue`. |
| **Editar Perfil** | `#modalEditarPerfil` | `id_perfil`, `perfil`, `arrayPemisos`, `arrayPermisosMasDesp` | `actualizarPerfilAdm` | Actualiza `desc_perfil` en `perfil` y sobrescribe permisos asociados. |
| **Cambiar Estado** | `#tbAdmPerfil` | `id_perfil`, `flg_estado` (1: ACTIVO, 0: INACTIVO) | `activarDesacPerfilAdm` | Modifica `flg_estado` en `perfil` y registra evento en log. |



### 3.3 Contenedores y Alertas Operativas



| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr_success` | Alerta Flotante | Se registró el perfil correctamente | Confirma la creación o edición del perfil. |
| `toastr_error` | Notificación Error | Ya existe un perfil registrado con el mismo nombre | Alerta de duplicidad de nombre de perfil. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-PRF-001` | Intento de registrar perfil existente | Bloquear registro y notificar duplicidad | `"Ya existe un perfil registrado con el mismo nombre"` |



---



## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sin Permiso DB | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a pantalla de autenticación | Redirección automática a Login (`redirect('login')`) |
| Parámetros o filtros de formulario requeridos ausentes | `MSG-FIJ-002` | `Validation JS / Bad Request` | Operaciones / Certificación | Bloqueo preventivo en interfaz y alerta al usuario | "Debe seleccionar los criterios de búsqueda requeridos" |
| Error o interrupción por expiración de sesión | `MSG-FIJ-003` | `Session Expired` | Autenticación / Seguridad | Interrupción transaccional y recarga de página | "Se cerró la sesión, vuelva a cargar la página" |

## 5. Reglas de Negocio y Transiciones Vinculadas



| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-GLO-001` | Unicidad de Perfil | Impide la creación de dos perfiles con la misma denominación en la tabla `perfil`. | Formulario | Perfil Creado |



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Creación y Parametrización de Perfiles de Acceso RBAC
* **Propósito Operativo:** Registrar un nuevo rol o perfil de usuario y mapear sus permisos tanto para las consolas de Red Fija como de +Despliegue.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::registrarPerfilAdm()` | Modelo RAG: `m_adm_usuario->registrarPerfil`, `registrarPerfilMasDesp`, `registrarPerfilxPermiso`.

#### Capacidad 2: Modificación y Actualización de Permisos
* **Propósito Operativo:** Reconfigurar la matriz de permisos de un perfil existente y sincronizar los accesos de los usuarios asignados.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::actualizarPerfilAdm()` | Modelo RAG: `m_adm_usuario->actualizarPerfil`, `eliminarPermisoxPerfil`.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
