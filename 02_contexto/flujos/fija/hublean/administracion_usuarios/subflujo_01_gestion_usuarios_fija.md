---

flow_id: "SUBFLUJO-HUB-010-01"

domain: "fija"

subdomain: "hublean"

status: "IN_REVIEW"

module: "Mantenimiento"

title: "Sub-Flujo 01: Gestión de Usuarios y Credenciales"

route: "getAdmUsuario#v-pills-home"

applicable_business_rules:

  - RN-GLO-001

  - RN-GLO-002

participants:

  - "Administrador de Sistema / Roles RBAC"

  - "Sistema PlanObra HubLean"

parent_flow: "administracion_usuarios.md"

child_flows: []



child_stories:

  - "HU-FIJ-069"



permission_db_id: 431

fg_modulo: 3

---



# Flujo Oficial de Negocio: Sub-Flujo 01: Gestión de Usuarios y Credenciales



> **Identificador Único:** `SUBFLUJO-HUB-010-01`  

> **Dominio / Subdominio:** Fija / HubLean (Co-administración con Dominio +Despliegue)  

> **Ruta Principal (HTTP/REST):** `getAdmUsuario#v-pills-home`  

> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB 431: Administracion de usuarios - Roles Autorizados: ADMINISTRADOR, AUDITORIA, SEGURIDAD)



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Definir la operativa granular para la creación, actualización, habilitación/deshabilitación, firma manuscrita y cambio de credenciales de usuarios de **Red Fija** y **+Despliegue** a través de la Pestaña 1 (`#v-pills-home`) y sus modales emergentes asociados.



### 1.2 Componentes e Interfaz de Usuario Multi-Dominio

- **Tabla Principal Fija**: `#contTablaUsuario` (`tbUsuario`).

- **Tabla Principal +Despliegue**: `#contTablaUsuarioMasDesp` (`tbUsuarioMasDesp`).

- **Botón Agregar**: `+ Add` en cabecera de tabla (`openModalRegistrarUsuario`).

- **Modal Principal**: `#modalRegistroUsuario` con 3 sub-pestañas internas:

  1. `Sub-Pestaña 1: Usuario`: Datos filiatorios personales, DNI, correo y firma manuscrita (`fileFirma`).

  2. `Sub-Pestaña 2: Config. Fija`: Perfiles, Proyectos, Jefaturas, Niveles, Roles y Subproyectos de Red Fija.

  3. `Sub-Pestaña 3: Config. Mas Despliegue`: Roles y Subproyectos para +Despliegue.



### 1.3 Actores y Permisos RACI



| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Roles RBAC** (Perfil RBAC Permiso 431) | Responsable (R) / Aprobador (A) | Registra nuevos usuarios, edita cuentas en Fija y +Despliegue y conmuta el estado activo/inactivo. |
| **Supervisor de Obra / EECC** | Consultado (C) | Revisa las asignaciones de cuentas y verifica las firmas digitales registradas. |
| **Sistema PlanObra HubLean** | Informado (I) | Persiste credenciales en `usuario`, replica firmas a `obra2.1` y registra auditoría en `log_adm_configuracion`. |



---



## 2. Diagrama de Flujo del Proceso



### 2.1 Flujo Operacional de Gestión de Cuentas (Flowchart Nativo Mermaid)



```mermaid

flowchart TD

    A["🟢 Inicio: Pestaña 1 ADM. USUARIO (Fija / +Despliegue)"] --> B["Carga de Grillas tbUsuario (Fija) y tbUsuarioMasDesp (+Despliegue)"]

    B --> C{"¿Acción Seleccionada por el Administrador?"}

    C -- "Clic + Add (Nuevo)" --> D1["Desplegar Modal #modalRegistroUsuario en Modo Registro"]

    C -- "Clic Lápiz (Editar)" --> D2["Consultar Detalle de Usuario e Inyectar Datos en Modal"]

    C -- "Clic Estado (Activar/Inactivar)" --> D3["Ejecutar Conmutación de Estado (1: Activo / 0: Inactivo)"]

    C -- "Clic Llave (Cambiar Clave)" --> D4["Desplegar Modal #modalChangePassword"]

    

    D1 --> E1["Completar Datos Personales y Subir Firma Manuscrita (fileFirma)"]

    E1 --> E2["Configurar Roles y Subproyectos de Red Fija (Sub-Pestaña 2)"]

    E2 --> E3["Configurar Roles y Subproyectos de +Despliegue (Sub-Pestaña 3)"]

    E3 --> F1["Presionar Botón Aceptar (#btnAceptarRegistroUsuario)"]

    

    F1 --> G1{"¿DNI o Usuario Duplicado en BD?"}

    G1 -- "Sí (Existe)" --> H1["🔴 Notificar: El DNI o Usuario ya se encuentra registrado en el sistema"]

    G1 -- "No (Válido)" --> J1["Procesar Archivo de Firma y Replicar a Servidores Fija y +Despliegue"]

    

    J1 --> J2["Persistir Cuentas en BD usuario y Tablas Relacionales (usuario_x_rol, usuario_x_subproyecto)"]

    J2 --> K1["🟢 Notificar: Se registró el usuario correctamente"]

    

    D3 --> M1["Actualizar Campo estado en Tabla usuario y Registrar Evento en Log"]

    M1 --> K2["🟢 Notificar: Se actualizó el estado del usuario correctamente"]

```



---



## 3. Matriz de Componentes UI, Datos y Reglas de Negocio



### 3.1 Componentes de Interfaz y Selectores de Pantalla



| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#dni` | DNI / Documento | Input Text | Form Validation (`checkValidity`) |
| `#nombre` | Nombres | Input Text | Form Validation (`checkValidity`) |
| `#apellidoP` | Apellido Paterno | Input Text | Form Validation (`checkValidity`) |
| `#apellidoM` | Apellido Materno | Input Text | Form Validation (`checkValidity`) |
| `#correo` | Correo Electrónico | Input Email | Form Validation (`checkValidity`) |
| `#celular` | Celular | Input Text | Form Validation (`checkValidity`) |
| `#cmbEmpresaColab` | Empresa Colaboradora | Select (Single) | Populate EECC catálogo |
| `#cmbPerfil` | Perfil Fija | Select2 Multiple | `cmbPerfil[]` en POST |
| `#cmbProyecto` | Proyecto Fija | Select2 Multiple | `cmbProyecto[]` en POST |
| `#cmbJefatura` | Jefatura Fija | Select2 Multiple | `cmbJefatura[]` en POST |
| `#cmbNivel` | Nivel Fija | Select2 Multiple | `cmbNivel[]` en POST |
| `#cmbRol` | Rol Fija | Select2 Multiple | `cmbRol[]` en POST |
| `#cmbSubProyecto` | SubProyecto Fija | Select2 Multiple | `cmbSubProyecto[]` en POST |
| `#cmbPerfilMasDesp` | Perfil +Despliegue | Select2 Multiple | `cmbPerfilMasDesp[]` en POST |
| `#cmbRolMasDesp` | Rol +Despliegue | Select2 Multiple | `cmbRolMasDesp[]` en POST |
| `#cmbSubProyectoMasDes` | SubProyecto +Despliegue | Select2 Multiple | `cmbSubProyectoMasDes[]` en POST |



### 3.2 Campos y Datos de Negocio (Atributos Operacionales)



| Atributo | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `usuario` | Username / Login | Alfanumérico | Código identificador único del usuario para acceso a la plataforma. |
| `dni` | Documento de Identidad | Numérico (8) | DNI del operador, validado contra duplicidad en BD. |
| `firma` | Firma Manuscrita | Imagen / File | Archivo gráfico de firma digitalizada para estampar en actas de aprobación. |
| `estado` | Estado de la Cuenta | Numérico (1 / 0) | Estado operacional (1: ACTIVO, 0: INACTIVO). |



### 3.3 Contenedores y Alertas Operativas



| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr_success` | Alerta Flotante | Se registró el usuario correctamente | Notifica la culminación exitosa del registro o actualización. |
| `toastr_error` | Notificación Error | El DNI o Usuario ya se encuentra registrado | Informa sobre violaciones de unicidad en la base de datos. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-USR-001` | Intento de registrar DNI existente | Bloquear registro y notificar duplicidad | `"El DNI o Usuario ya se encuentra registrado en el sistema"` |
| `ESC-USR-002` | Fallo de réplica de firma a `obra2.1` | Alerta de error de copia de archivo | `"La firma se subió a obra2.0 pero falló la copia a obra2.1."` |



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
| `RN-GLO-001` | Unicidad de Usuario y DNI | Exige que no existan dos registros activos con el mismo número de DNI o login. | Formulario | Registrado |
| `RN-GLO-002` | Gobernanza RBAC Fija / +Despliegue | Requiere parametrizar de forma independiente los permisos de Fija y +Despliegue. | Pendiente | Activo |



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Registro y Alta de Usuario con Configuración Cross-Domain (Fija y +Despliegue)
* **Propósito Operativo:** Inyectar una nueva cuenta de usuario en la base de datos central, cargando sus datos personales y asignando sus roles/proyectos para Fija y +Despliegue.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::registrarUsuarioAdm()` | Modelo RAG: `m_adm_usuario->registrarUsuarioAdm`, `registrarUsuarioAdmMasDesp`, `register_user_api_sitesinventory`.

#### Capacidad 2: Actualización de Perfiles y Firma Manuscrita
* **Propósito Operativo:** Modificar la ficha técnica del usuario, reemplazar su archivo de firma digital y actualizar sus asignaciones de roles.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::actualizarUsuarioAdm()` | Modelo RAG: `m_adm_usuario->actualizarUsuarioByIdUsuarioMasDesp`, `eliminarUsuarioxRol`.

#### Capacidad 3: Conmutación de Estado Activo/Inactivo (Soft Delete)
* **Propósito Operativo:** Activar o deshabilitar una cuenta de usuario sin borrar su historial transaccional de firmas o bitácoras.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::activarDesacUsuarioAdm()` | Modelo RAG: `m_utils->actualizarUsuarioByIdUsuario`.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
