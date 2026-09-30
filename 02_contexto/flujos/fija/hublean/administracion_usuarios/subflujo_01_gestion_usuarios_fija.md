---
flow_id: "SUBFLUJO-HUB-010-01"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Sub-Flujo 01: Gestión de Usuarios Fija y Modales de Registro/Configuración"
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
---

# Sub-Flujo 01: Gestión de Usuarios Fija y Modales de Registro/Configuración

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir la operativa granular para la creación, actualización, habilitación/deshabilitación y cambio de credenciales de usuarios de Fija y +Despliegue a través de la Pestaña 1 (`#v-pills-home`) y sus modales emergentes asociados.

### 1.2 Componentes e Interfaz de Usuario
- **Tabla Principal**: `#contTablaUsuario` (`tbUsuario`).
- **Botón Agregar**: `+ Add` en cabecera de tabla (`fnRenderizarDataTableAdd`).
- **Modal Principal**: `#modalRegistroUsuario` con 3 sub-pestañas internas:
  1. `Sub-Pestaña 1: Usuario`: Datos filiatorios personales y firma manuscrita.
  2. `Sub-Pestaña 2: Config. Fija`: Perfiles, Proyectos, Jefaturas, Niveles, Roles y Subproyectos de Fija.
  3. `Sub-Pestaña 3: Config. Mas Despliegue`: Roles y Subproyectos para +Despliegue.

---

## 2. Diagrama de Secuencia Operativa (Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Pestaña 1 ADM. USUARIO FIJA"] --> B["Carga de Tabla tbUsuario con Usuarios Registrados"]
    B --> C{"¿Acción Seleccionada?"}
    C -- "Clic + Add (Nuevo)" --> D1["Desplegar Modal #modalRegistroUsuario en Modo Registro"]
    C -- "Clic Lápiz (Editar)" --> D2["Ejecutar Consultar Detalle de Usuario y Cargar Datos en Modal"]
    C -- "Clic Check Verde (Estado)" --> D3["Ejecutar Cambiar Estado Activo/Inactivo de Usuario"]
    C -- "Clic Llave (Clave)" --> D4["Desplegar Modal Cambio de Clave"]
    
    D1 --> E1["Navegación Sub-Pestaña 1: Usuario (DNI, Nombre, Apellidos, Email, Celular, Empresa)"]
    E1 --> E2["Navegación Sub-Pestaña 2: Config. Fija (Perfil, Proyecto, Jefatura, Nivel, Roles, Subproyecto)"]
    E2 --> E3["Sub-Pestaña 3: Config. Mas Despliegue (Roles, Subproyecto +Despliegue)"]
    E3 --> F1["Clic en Botón Aceptar (#btnAceptarRegistroUsuario)"]
    
    F1 --> G1{"¿Validación Client-side (was-validated) Correcta?"}
    G1 -- "No" --> H1["🔴 Notificar: Campos Obligatorios Incompletos"]
    G1 -- "Sí" --> G2{"¿Sesión del Usuario Operador Vigente?"}
    G2 -- "No" --> H2["🔴 Notificar: 'Culminó su sesión, cargar nuevamente la página'"]
    G2 -- "Sí" --> I1["Verificar Duplicidad de DNI / Usuario en BD (tabla usuario)"]
    
    I1 --> I2{"¿DNI o Usuario ya existe en BD?"}
    I2 -- "Sí" --> H3["🔴 Notificar: 'El DNI o Usuario ya se encuentra registrado en el sistema'"]
    I2 -- "No" --> J1["Procesar y Guardar Archivo de Firma Digital (fileFirma)"]
    
    J1 --> J2["Insertar Registro en Tabla usuario y Asignar id_usuario"]
    J2 --> J3["Persistir Parametrización Fija en usuario_perfil, usuario_proyecto, usuario_jefatura, usuario_nivel, usuario_rol y usuario_subproyecto"]
    J3 --> J4["Persistir Parametrización +Despliegue en usuario_rol_mas_despliegue y usuario_subproyecto_mas_despliegue"]
    J4 --> J5["Registrar Evento de Auditoría en Tabla log_adm_usuario (id_usuario_registro, fecha_registro, accion, detalle)"]
    J5 --> K1["🟢 Notificar: 'Se registró el usuario correctamente'"]
    K1 --> L1["Cerrar Modal #modalRegistroUsuario y Recargar Grilla tbUsuario"]

    D3 --> M1["Validar Sesión Operador y Enviar Nuevo Estado (1: Activo / 2: Inactivo)"]
    M1 --> M2["Actualizar Campo estado en Tabla usuario y Registrar Evento en log_adm_usuario"]
    M2 --> M3["🟢 Notificar: 'Se actualizó el estado del usuario correctamente' y Conmutar Check"]
```


---

## 3. Matriz de Componentes Físicos 1:1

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

---

## 4. Escenarios BDD de Comprobación Funcional

```gherkin
Característica: Registro y Actualización de Usuarios Fija
  Como Administrador del Sistema HubLean
  Quiero registrar y parametrizar un usuario en Fija y +Despliegue
  Para otorgarle permisos de gestión sobre obras y proyectos.

  Escenario: Registro exitoso de usuario con configuración Fija y +Despliegue
    Dado que el Administrador se encuentra en la Pestaña 1 "ADM. USUARIO FIJA"
    Cuando hace clic en el botón "+ Add"
    Y completa los datos personales en la Sub-Pestaña "Usuario"
    Y selecciona el perfil y proyectos en la Sub-Pestaña "Config. Fija"
    Y asigna roles y subproyectos en la Sub-Pestaña "Config. Mas Despliegue"
    Y presiona "Aceptar"
    Entonces el sistema envía los datos vía Servicio Backend multipart a registrarUsuarioAdm
    Y muestra una alerta de confirmación exitosa recargando la grilla de usuarios.
```


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-069`**: Consola de Gestión de Usuarios Fija y Roles (Estado: Draft)
