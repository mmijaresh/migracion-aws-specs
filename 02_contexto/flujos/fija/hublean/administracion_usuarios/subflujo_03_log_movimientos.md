---
flow_id: "SUBFLUJO-HUB-010-03"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Sub-Flujo 03: Historial y Audit LOG de Movimientos de Configuración"
route: "getAdmUsuario#tabLog"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []

child_stories:
  - "HU-FIJ-071"
---

# Sub-Flujo 03: Historial y Audit LOG de Movimientos de Configuración

## 1. Objetivo y Alcance

### 1.1 Objetivo
Documentar la consulta de auditoría y trazabilidad en la Pestaña 3 (`#tabLog`), donde se registran en tiempo real todos los eventos de creación, modificación, cambio de clave e inactivación de usuarios y perfiles.

### 1.2 Componentes e Interfaz de Usuario
- **Tabla Principal**: `#contTablaLogAdm` (`tbAdmLog`).
- **Controlador / Método Backend**: `cf_hublean_mantenimiento/C_adm_usuario.php` -> `tablaLogAdm`.
- **Columnas de Auditoría**: Usuario operador executante (`desc_usuario`), Fecha/Hora (`fecha_registro`), Acción ejecutada (`CREACIÓN`, `EDICIÓN`, `CAMBIO_CLAVE`, `INACTIVACIÓN`), Módulo afectado y detalle de payload en la bitácora `log_adm_usuario`.

---

## 2. Diagrama de Secuencia Operativa (Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Selección Pestaña 3 LOG MOVIMIENTOS"] --> B["Carga de Vista #tabLog y Contenedor #contTablaLogAdm"]
    B --> C["Consultar Bitácora de Auditoría log_adm_usuario vía Método tablaLogAdm"]
    C --> D["Cargar Grilla de Historial de Movimientos #tbAdmLog con Trazabilidad de Operador y Evento"]
    D --> E["Visualización de Grilla Audit con Filtros y Exportación Excel"]
```


---

## 3. Matriz de Componentes Físicos 1:1

| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#contTablaLogAdm` | Contenedor Tabla Log | Div Wrapper | Carga de grilla audit |

| `#tbAdmLog` | Tabla Log Movimientos | DataTable JS | Invocación `fnRenderizarDataTable` |

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / Bitácora)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `fecha_registro` | Fecha y hora exacta | Marca de tiempo oficial de la transacción. |
| 2 | `desc_usuario` | Usuario Operador | Identificador del usuario que ejecutó la acción. |
| 3 | `modulo` | Módulo afectado | Área del sistema donde ocurrió la modificación. |
| 4 | `evento` | Acción ejecutada | Tipo de evento (`CREACIÓN`, `EDICIÓN`, `INACTIVACIÓN`, `CAMBIO_CLAVE`). |
| 5 | `detalle` | Payload de auditoría | Valores anteriores y nuevos registrados en `log_adm_usuario`. |

---


## 4. Escenarios BDD de Comprobación Funcional

```gherkin
Característica: Auditoría de Movimientos y Registro de Bitácora
  Como Auditor de Seguridad / Administrador
  Quiero consultar la bitácora de LOG MOVIMIENTOS
  Para verificar qué operador modificó los permisos o perfiles de la plataforma.

  Escenario: Consulta de historial de cambios
    Dado que el Administrador hace clic en la Pestaña 3 "Log Movimientos"
    Cuando la vista renderiza la tabla "tbAdmLog"
    Entonces se muestran las transacciones con marca de tiempo, usuario ejecutante y detalle del cambio.
```


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-071`**: Auditoría de Log de Movimientos de Usuarios (Estado: Draft)
