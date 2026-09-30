---
flow_id: "FLUJO-HUB-010"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Flujo Maestro: Administracion de usuarios"
route: "getAdmUsuario"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows:
  - "./administracion_usuarios/subflujo_01_gestion_usuarios_fija.md"
  - "./administracion_usuarios/subflujo_02_gestion_perfiles.md"
  - "./administracion_usuarios/subflujo_03_log_movimientos.md"
  - "./administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md"
  - "./administracion_usuarios/subflujo_05_reporte_firmas.md"
related_stories:
  - HU-USR-001
  - HU-USR-002
  - HU-USR-003
  - HU-USR-004
  - HU-USR-005

child_stories:
  - "HU-FIJ-068"
---

# Especificación de Flujo Maestro: Administracion de usuarios

## 1. Objetivo y Alcance

### 1.1 Objetivo
Actuar como el **Orquestador Maestro Nuclear** para la administración de usuarios, perfiles de acceso RBAC, parametrización de permisos Fija/+Despliegue, carga de firmas digitales y trazabilidad de auditoría en la consola HubLean (`getAdmUsuario`). Cobertura oficial de historias de usuario `HU-USR-001`, `HU-USR-002`, `HU-USR-003`, `HU-USR-004` y `HU-USR-005`.

### 1.2 Alcance y Estructura Nuclear por Sub-Flujos Derivados y Cobertura HU
El proceso macro está atomizado en **5 Sub-Flujos Derivados** alineados con los borradores `HU-USR-001..005`:

1. **[Sub-Flujo 01: Gestión de Usuarios Fija y Modales de Registro](./administracion_usuarios/subflujo_01_gestion_usuarios_fija.md)**: `HU-USR-001` (Bandeja DataTable, Soft Delete y Firma Digital), `HU-USR-002` (Reset Credenciales) y `HU-USR-003` (Ficha Usuario Fija / +Despliegue).
2. **[Sub-Flujo 02: Parametrización de Perfiles y Matriz de Permisos](./administracion_usuarios/subflujo_02_gestion_perfiles.md)**: `HU-USR-003` (Asignación Perfil RBAC) y `HU-USR-005` (Matriz Permisos en Árbol).
3. **[Sub-Flujo 03: Historial y Audit LOG de Movimientos](./administracion_usuarios/subflujo_03_log_movimientos.md)**: `HU-USR-004` (Log Movimientos y Trazabilidad).
4. **[Sub-Flujo 04: Consulta Dinámica de Perfiles y Permisos](./administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md)**: `HU-USR-005` (Consulta Permisos Fija vs +Despliegue).
5. **[Sub-Flujo 05: Auditoría y Reporte de Firmas Digitales](./administracion_usuarios/subflujo_05_reporte_firmas.md)**: `HU-USR-001` (Descarga y Auditoría de Firmas Digitales por Contrata).

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Roles RBAC** | Responsable (R) / Aprobador (A) | Gestiona usuarios, perfiles Fija/+Despliegue, asignaciones de EECC y auditoría. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta los perfiles asignados y audita las firmas digitales registradas. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida credenciales, persiste datos en BD `usuario`/`perfil` y escribe `log_config`. |

---

## 2. Diagrama de Flujo Macro Orquestador (Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Consola de Administración de Usuarios"] --> B["Carga Inicial de Consola y Navegador Vertical (9 Pestañas)"]
    B --> C{"¿Selección de Pestaña Principal?"}
    C -- "Pestaña 1: Usuario" --> D1["[Sub-Flujo 01] Consola ADM. USUARIO FIJA y Modales"]
    C -- "Pestaña 2: Adm. Perfil" --> D2["[Sub-Flujo 02] Consola ADM. PERFIL y Matriz Permisos"]
    C -- "Pestaña 3: Log Movimientos" --> D3["[Sub-Flujo 03] Historial LOG MOVIMIENTOS"]
    C -- "Pestañas 4-7: Perfiles/Permisos" --> D4["[Sub-Flujo 04] Consulta Dinámica de Perfiles y Permisos"]
    C -- "Pestañas 8-9: Reporte Firmas" --> D5["[Sub-Flujo 05] Audit de Firmas Digitales Fija/+Despliegue"]
    
    D1 --> E1["Ver Detalle: Sub-Flujo 01 (subflujo_01_gestion_usuarios_fija.md)"]
    D2 --> E2["Ver Detalle: Sub-Flujo 02 (subflujo_02_gestion_perfiles.md)"]
    D3 --> E3["Ver Detalle: Sub-Flujo 03 (subflujo_03_log_movimientos.md)"]
    D4 --> E4["Ver Detalle: Sub-Flujo 04 (subflujo_04_consulta_perfiles_permisos.md)"]
    D5 --> E5["Ver Detalle: Sub-Flujo 05 (subflujo_05_reporte_firmas.md)"]
```

---

## 3. Matriz Orquestadora de Sub-Flujos y Componentes Físicos

| Pestaña / Módulo UI | Componente Contenedor HTML | Sub-Flujo Derivado Enlazado | Función Principal |
| :--- | :--- | :--- | :--- |
| **Pestaña 1: Usuario** | `#v-pills-home` (`#contTablaUsuario`) | [Sub-Flujo 01](./administracion_usuarios/subflujo_01_gestion_usuarios_fija.md) | Altas, bajas, cambios de clave y edición de usuarios Fija. |
| **Pestaña 2: Adm. Perfil** | `#v-pills-profile` (`#contTablaPerfilAdm`) | [Sub-Flujo 02](./administracion_usuarios/subflujo_02_gestion_perfiles.md) | Creación y parametrización de perfiles RBAC. |
| **Pestaña 3: Log Movimientos** | `#tabLog` (`#contTablaLogAdm`) | [Sub-Flujo 03](./administracion_usuarios/subflujo_03_log_movimientos.md) | Trazabilidad y auditoría Respuesta Backend de transacciones. |
| **Pestañas 4-7: Perfiles y Permisos** | `#tabPerfiles`, `#tabPermisoPorPerfiles`, etc. | [Sub-Flujo 04](./administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md) | Matrices dinámicas Fija / +Despliegue y exportación Excel. |
| **Pestañas 8-9: Reporte Firmas** | `#tabReporteFirma`, `#tabReporteFirmaDespliegue` | [Sub-Flujo 05](./administracion_usuarios/subflujo_05_reporte_firmas.md) | Auditoría visual de firmas manuscritas registradas. |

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

## 4. Auditoría y Trazabilidad Nuclear

Cada Sub-Flujo Derivado reporta sus operaciones directamente a la bitácora central `log_config`, permitiendo la auditoría puntual por cada acción ejecutada en los sub-módulos.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-068`**: Gestión Integral de Usuarios y Permisos HubLean (Estado: Draft)
