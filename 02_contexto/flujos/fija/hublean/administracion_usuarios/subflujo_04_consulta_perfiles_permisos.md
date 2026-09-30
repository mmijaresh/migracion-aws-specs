---
flow_id: "SUBFLUJO-HUB-010-04"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Sub-Flujo 04: Consulta Dinámica de Perfiles y Matriz de Permisos (Pestañas 4 a 7)"
route: "getAdmUsuario#tabPerfiles"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []

child_stories:
  - "HU-FIJ-072"
---

# Sub-Flujo 04: Consulta Dinámica de Perfiles y Matriz de Permisos (Pestañas 4 a 7)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Especificar el comportamiento de las Pestañas 4 a 7 de la consola de administración de usuarios, encargadas de consultar en tiempo real la distribución de perfiles y permisos para los dominios Fija y +Despliegue mediante `getUsers(flg_fija)`.

### 1.2 Alcance por Pestañas
1. **Pestaña 4: Perfiles Por Usuario Fija (`#tabPerfiles`)**: Dispara `Consultar Usuarios Activos` $\rightarrow$ Muestra `#contTnblProfile` (`tbProfile`) y habilita `downloadUniqueReport()`.
2. **Pestaña 5: Permisos Por Perfil Fija (`#tabPermisoPorPerfiles`)**: Dispara `Consultar Usuarios Activos` $\rightarrow$ Muestra `#contTnblPermmisionXProfile` (`tbPermmisionXProfile`) y habilita `downloadUniqueReport()`.
3. **Pestaña 6: Perfiles (+ despliegue) (`#tabPerfilesDespliegue`)**: Dispara `Consultar Todos los Usuarios Registrados` $\rightarrow$ Muestra `#contTnblProfileDespliegue` (`tbProfileDespliegue`) y habilita `downloadUniqueReport()`.
4. **Pestaña 7: Permisos Por Perfil (+ despliegue) (`#tabPermisoPorPerfilesDespliegue`)**: Dispara `Consultar Todos los Usuarios Registrados` $\rightarrow$ Muestra `#contTnblPermmisionXProfileDespliegue` (`tbPermmisionXProfileDespliegue`).

---

## 2. Diagrama de Secuencia Operativa (Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Selección de Pestañas 4, 5, 6 o 7"] --> B{"❓ ¿Pestaña Seleccionada?"}
    B -- "Pestaña 4 (Perfiles Fija)" --> C1["Consultar Usuarios Activos y Cargar Grilla #contTnblProfile"]
    B -- "Pestaña 5 (Permisos Fija)" --> C2["Consultar Usuarios Activos y Cargar Grilla #contTnblPermmisionXProfile"]
    B -- "Pestaña 6 (Perfiles +Despliegue)" --> C3["Consultar Todos los Usuarios Registrados y Cargar Grilla #contTnblProfileDespliegue"]
    B -- "Pestaña 7 (Permisos +Despliegue)" --> C4["Consultar Todos los Usuarios Registrados y Cargar Grilla #contTnblPermmisionXProfileDespliegue"]
    
    C1 --> D["Botón Exportar: Generar Archivo Excel de Perfiles y Permisos"]
    C2 --> D
    C3 --> D
    C4 --> E["Visualización Dinámica de Matriz de Permisos"]
```


---

## 3. Matriz de Componentes Físicos 1:1

| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#contTnblProfile` | Tabla Perfiles Fija | Div Wrapper | Invocación `Consultar Usuarios Activos` |
| `#contTnblPermmisionXProfile` | Tabla Permisos Fija | Div Wrapper | Invocación `Consultar Usuarios Activos` |
| `#contTnblProfileDespliegue` | Tabla Perfiles +Despliegue | Div Wrapper | Invocación `Consultar Todos los Usuarios Registrados` |
| `#contTnblPermmisionXProfileDespliegue` | Tabla Permisos +Despliegue | Div Wrapper | Invocación `Consultar Todos los Usuarios Registrados` |
| `downloadUniqueReport()` | Exportar Matriz Excel de Perfiles y Permisos | Función JS | Exportación Excel (`getUsersToExcel`) |

### 3.1 Estructura de Campos Exportados en Excel (`downloadUniqueReport`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `USUARIO` | Nombre de usuario / Login ID | `u.username` |
| `NOMBRE_COMPLETO` | Nombres y Apellidos del Usuario | `u.nombre`, `u.apellido_paterno`, `u.apellido_materno` |
| `DOCUMENTO_DNI` | DNI o Carnet de Extranjería | `u.dni` |
| `ESTADO` | Estado operativo (ACTIVO / INACTIVO) | `u.flg_estado` |
| `EMPRESA_COLAB` | Empresa Colaboradora (EECC) | `e.empresa` |
| `PERFIL` | Perfil o lista de perfiles asignados | `p.perfil` |
| `PROYECTOS_PERMISOS` | Detalle de Proyectos y Permisos activados | `u_proj.proyecto`, `p_perm.permiso` |


---

## 4. Escenarios BDD de Comprobación Funcional

```gherkin
Característica: Consulta Dinámica de Perfiles y Permisos Cross-Domain
  Como Administrador del Sistema
  Quiero inspeccionar las matrices de perfiles y permisos asignados en Fija y +Despliegue
  Para validar que la cobertura RBAC coincida con la estructura organizacional.

  Escenario: Consulta y descarga de matriz de permisos de Fija
    Dado que el Administrador hace clic en la Pestaña 5 "Permisos Por Perfil (Fija)"
    Cuando el sistema dispara automáticamente la función Consultar Usuarios Activos
    Entonces se genera la tabla dinámica con los módulos activados por perfil
    Y al hacer clic en "Exportar Matriz Excel" se descarga la matriz en formato Excel.
```


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-072`**: Consulta Dinámica de Perfiles y Árbol de Permisos (Estado: Draft)
