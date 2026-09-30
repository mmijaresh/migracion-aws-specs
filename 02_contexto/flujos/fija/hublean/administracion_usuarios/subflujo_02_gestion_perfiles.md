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
---

# Sub-Flujo 02: Parametrización de Perfiles y Matriz de Permisos

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestionar la definición de perfiles de acceso (`ADM. PERFIL`) y la asignación granular de módulos/permisos tanto para el dominio Red Fija como para +Despliegue a través del modal `#modalRegistroPerfil`.

### 1.2 Componentes e Interfaz de Usuario
- **Tabla Principal**: `#contTablaPerfilAdm` (`tbAdmPerfil`).
- **Botón Agregar**: `+ Add` en cabecera de tabla (`openModalRegistrarPerfil`).
- **Modal Principal**: `#modalRegistroPerfil`.
  - Campo `PERFIL` (`#perfil` Input Text): Nombre único descriptivo del perfil.
  - Selector `PERMISOS FIJA` (`#cmbPermisos` Select2 múltiple): Selección de módulos de Red Fija (Cotización, Crecimiento Vertical, Gestión VR, Mantenimiento, Obras Públicas, Planta Interna, Reportes).
  - Selector `PERMISOS MAS DESPLIEGUE` (`#cmbPermisosMasDesp` Select2 múltiple): Selección de módulos de +Despliegue (Bandeja Obras, Certificación, Validación, Mantenimiento Subproyectos).

---

## 2. Diagrama de Secuencia Operativa (Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Pestaña 2 ADM. PERFIL"] --> B["Carga de Grilla tbAdmPerfil con Perfiles Existentes"]
    B --> C{"❓ ¿Acción Operativa Seleccionada en Grilla?"}
    C -- "Clic + Add (Nuevo Perfil)" --> D1["Desplegar Modal #modalRegistroPerfil en Modo Creación"]
    C -- "Clic Lápiz (Editar)" --> D2["Consultar Datos del Perfil y Permisos vía openModalEditarPerfil"]
    C -- "Clic Ojo (Consultar Detalle)" --> D3["Abrir Modal #modalProfile con Usuarios y Permisos Asignados"]
    
    D1 --> E1["Ingresar Nombre de Perfil en Campo #perfil (desc_perfil)"]
    E1 --> E2["Seleccionar Módulos y Permisos de Red Fija en #cmbPermisos (arrayPemisos)"]
    E2 --> E3["Seleccionar Módulos y Permisos de +Despliegue en #cmbPermisosMasDesp (arrayPermisosMasDesp)"]
    E3 --> F1["Clic en Botón Aceptar (#btnAceptarRegistroPerfil)"]
    
    F1 --> G1{"❓ ¿Validación de Formulario UI Correcta?"}
    G1 -- "No" --> H1["🔴 Notificar: Nombre de Perfil u Opciones Obligatorias Faltantes"]
    G1 -- "Sí" --> G2{"❓ ¿Sesión de Administrador Vigente?"}
    G2 -- "No" --> H2["🔴 Notificar: 'Culminó su sesión, cargar nuevamente la página.'"]
    G2 -- "Sí" --> I1["Consultar Duplicidad de Nombre en BD vía getPerfilByDesc"]
    
    I1 --> I2{"❓ ¿Nombre de Perfil Ya Existe en BD?"}
    I2 -- "Sí" --> H3["🔴 Notificar: 'Ya existe un perfil registrado con el mismo nombre, verificar.'"]
    I2 -- "No" --> J1["Insertar Nuevo Registro en Tabla perfil con desc_perfil y Obtener id_perfil Generado"]
    
    J1 --> J2["Persistir Relación de Permisos Fija en perfil_permiso y +Despliegue en perfil_permiso_mas_despliegue"]
    J2 --> J3["Guardar Evento Audit en Tabla log_adm_usuario (id_usuario_registro, fecha_registro, accion, detalle)"]
    J3 --> K1["🟢 Notificar: 'Se registró el perfil correctamente'"]

    K1 --> L1["Cerrar Modal #modalRegistroPerfil y Recargar Grilla tbAdmPerfil vía tablaPerfil"]
```

---

## 3. Matriz Canónica de Componentes y Datos de Interfaz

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
| **Registrar Perfil** | `#modalRegistroPerfil` | `perfil` (`#perfil`), `arrayPemisos` (`#cmbPermisos`), `arrayPermisosMasDesp` (`#cmbPermisosMasDesp`) | `registrarPerfilAdm` | Inserta en `perfil`, asocia llaves en `perfil_permiso` y `perfil_permiso_mas_despliegue`, y guarda auditoría en `log_adm_usuario`. |
| **Editar Perfil** | `#modalEditarPerfil` | `id_perfil`, `perfil`, `arrayPemisos`, `arrayPermisosMasDesp` | `actualizarPerfilAdm` | Actualiza `desc_perfil` en `perfil` y sobrescribe permisos en `perfil_permiso` y `perfil_permiso_mas_despliegue`. |
| **Cambiar Estado** | `#tbAdmPerfil` | `id_perfil`, `flg_estado` (1: ACTIVO, 0: INACTIVO) | `activarDesacPerfilAdm` | Modifica `flg_estado` en `perfil` y registra evento en bitácora audit. |

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `perfil` | INSERT / UPDATE | `id_perfil`, `desc_perfil`, `flg_estado`, `fecha_registro`, `id_usuario_registro` | Registro maestro del perfil RBAC. |
| `perfil_permiso` | INSERT / DELETE | `id_perfil`, `id_permiso` | Mapeo de permisos asignados para el dominio Red Fija. |
| `perfil_permiso_mas_despliegue` | INSERT / DELETE | `id_perfil`, `id_permiso` | Mapeo de permisos asignados para el dominio +Despliegue. |
| `log_adm_usuario` | INSERT | `id_usuario_registro`, `fecha_registro`, `accion`, `detalle` | Registro de auditoría del evento de configuración de perfil. |

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../01_glosario/reglas_negocio/globales.md):** Unicidad de Nombre de Perfil por Dominio.
- **[`RN-GLO-002`](../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo para Cambios de Gobernanza.

---

## 4. Escenarios BDD de Comprobación Funcional

```gherkin
Característica: Parametrización de Perfiles de Acceso HubLean
  Como Administrador del Sistema
  Quiero crear y modificar perfiles con asignación de permisos cross-domain
  Para controlar las acciones permitidas por rol en Fija y +Despliegue.

  Escenario: Creación exitosa de perfil con permisos Fija y +Despliegue
    Dado que el Administrador está en la Pestaña 2 "ADM. PERFIL"
    Cuando hace clic en "+ Add"
    Y escribe "SUPERVISOR_CALIDAD_2026" en el campo "PERFIL"
    Y selecciona los permisos correspondientes en "PERMISOS FIJA" y "PERMISOS MAS DESPLIEGUE"
    Y hace clic en "Aceptar"
    Entonces el sistema envía la solicitud a registrarPerfilAdm
    Y actualiza la grilla de perfiles registrando la acción en el Log.
```


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-070`**: Administración de Perfiles y Matriz de Permisos (Estado: Draft)
