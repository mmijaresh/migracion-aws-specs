---
flow_id: "FLUJO-HUB-013"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Mantenimiento Relación por Partida Pqt"
route: "RelacionXPartidaPqt/main"
applicable_business_rules:
  - RN-FIJ-019
  - RN-GLO-003
participants:
  - "Gestor de Homologación de Partidas"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-086"
---

# Especificación de Flujo de Proceso: Mantenimiento Relación por Partida Pqt

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, homologación y control operacional de la relación entre partidas de mano de obra y los paquetes de mantenimiento por subproyecto (`RelacionXPartidaPqt/main`). Permite parametrizar qué partidas aplican a cada paquete de mantenimiento (`selectProyecto`, `selectSubproyecto`, `txtIdActividad`), garantizando el ordenamiento tarifario y la liquidación automatizada.

### 1.2 Alcance
Aplica a la consulta, vinculación, modificación e inactivación de la relación Partida-Paquete PQT en la vista física `v_mant_relacion_x_partida_pqt.php`, el controlador `C_mant_relacion_x_partida_pqt.php` y el modelo `M_relacion_x_partida_pqt.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Gestor de Homologación de Partidas** | Responsable (R) / Aprobador (A) | Selecciona el proyecto, subproyecto y paquete de actividad, asigna la partida e inicia el guardado. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la matriz de relaciones de partidas paquetizadas para la validación de obras O&M. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida no duplicidad por subproyecto y paquete, actualiza `partida_relacion_pqt` e inscribe la bitácora `log_partida_relacion_pqt`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Físico de Vinculación Partida Paquetizada (PQT)
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Relación Partida Paquetizada (RelacionXPartidaPqt/main)"] --> B["Consultar Grilla #tblRelacionXPartidaPQT (Proyecto, Subproyecto, Código Partida, Preciario, Estado)"]
    B --> C{"¿Vinculación de Partida a Paquete de Obra?"}
    
    C -- "Vincular Partida a Paquete PQT" --> D1["Desplegar Modal #modalRelacionPqt Modal de Edición #modalRegistrarRelacionXPartidaPQT"]
    C -- "Inactivar / Modificar Relación" --> D2["Seleccionar Fila en Grilla #tblRelacionXPartidaPQT y Cambiar Estado a INACTIVO"]
    C -- "Exportar Matriz Paquetizada" --> D3["Generar Archivo XLSX de Partidas Paquetizadas"]
    
    D1 --> E1["Seleccionar Proyecto (selectProyecto), Subproyecto (selectSubproyecto) y Actividad Paquete (txtIdActividad)"]
    
    E1 --> F1["Clic en Botón Guardar (#btnSaveRelacionXPartidaPQT)"]
    
    F1 --> G1{"¿Se han Seleccionado Todos los Filtros y la Partida Obligatorios?"}
    G1 -- "No" --> H1["🔴 Notificación: 'Debe seleccionar un proyecto, subproyecto, paquete de actividad y partida válidos'"]
    G1 -- "Sí" --> G2{"¿La Partida Seleccionada Ya se Encuentra Vinculada a este Paquete del Subproyecto?"}
    
    G2 -- "Sí: Registro Duplicado" --> H2["🔴 Notificación: 'La partida seleccionada ya se encuentra vinculada a este paquete de mantenimiento'"]
    G2 -- "No: Registro Válido" --> H3["Persistir Vinculación de Partida a Paquete en Tabla partida_relacion_pqt e Inscribir Bitácora log_partida_relacion_pqt"]
    
    H3 --> I1["🟢 Notificación: 'Relación de Partida Paquetizada guardada exitosamente'"]
    I1 --> J1["Cerrar Modal e Recargar Grilla Server-Side #tblRelacionXPartidaPQT"]
    
    D2 --> K1["Actualizar Estado a INACTIVO en partida_relacion_pqt e Inscribir Trazabilidad"]
    K1 --> I2["🟢 Notificación: 'Relación Partida Paquetizada inyectada a estado INACTIVO'"]
    
    D3 --> L1["🟢 Descarga de Matriz XLSX de Partidas Paquetizadas Completada"]
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectProyecto` | Desplegable (Select2) | Proyecto | Filtra y delimita los subproyectos pertenecientes a Fija o +Despliegue. |
| `selectSubproyecto` | Desplegable (Select2) | Subproyecto | Delimita el subproyecto de mantenimiento al que pertenece el paquete. |
| `txtIdActividad` | Desplegable (Select2) | Actividad Paquete | Selecciona el paquete de mantenimiento específico (`txtIdActividad`). |
| `btnSaveRelacionXPartidaPQT` | Botón de Acción | Guardar Relación PQT | Transacción de guardado previa comprobación de no duplicidad por subproyecto. |
| `tblRelacionXPartidaPQT` | Grilla DataTables | Tabla Matriz Partida PQT | Muestra el inventario consolidado de partidas vinculadas a paquetes por subproyecto. |

### 3.2 Campos y Datos de Negocio (Grilla Físicamente Asociada)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `proyecto` | PROYECTO | Texto | Nombre del proyecto macro al que pertenece la regla. |
| `subproyecto` | SUBPROYECTO | Texto | Nombre del subproyecto de mantenimiento. |
| `codigo_partida` | CÓDIGO PARTIDA | Alfanumérico | Código único de la partida de mano de obra vinculada. |
| `descripcion_partida` | PARTIDA | Texto | Detalle y alcance técnico de la partida. |
| `estado` | ESTADO | Texto | Estado operacional de la relación (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | UI Controls | Botón `Inactivar` para deshabilitar la partida dentro del paquete. |

### 3.3 Estructura de Campos Exportados en Excel (`exportarRelacionXPartidaPQT`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `PROYECTO` | Nombre del proyecto macro | `proyecto.proyectoDesc` |
| `SUBPROYECTO` | Nombre del subproyecto | `subproyecto.subProyectoDesc` |
| `CODIGO_PARTIDA` | Código único de la partida | `partida.codigo` |
| `DESCRIPCION_PARTIDA` | Descripción de la partida | `partida.descripcion` |
| `ESTADO` | Estado del parámetro (`ACTIVO`/`INACTIVO`) | `partida_relacion_pqt.estado` |

---

## 4. Puntos de Integración Asíncrona

- **Carga Cascadas de Subproyectos:** Invocación asíncrona a `getSubProyectos()` al cambiar la opción seleccionada en `selectProyecto`.
- **Validación de No Duplicidad por Paquete:** Comprobación en `M_relacion_x_partida_pqt` asegurando que una partida no sea asignada más de una vez al mismo paquete y subproyecto.
- **Bitácora de Auditoría:** Inserción automática en `log_partida_relacion_pqt` registrando `id_usuario`, `fecha_registro` y parámetros del paquete.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-019` | Unicidad de Partida por Paquete | Una partida de mano de obra no puede tener múltiples vinculaciones activas en el mismo paquete de mantenimiento de un subproyecto. | REGISTRO NUEVO | REGISTRADO |
| `RN-GLO-003` | Auditoría de Cambios Tarifarios | Todo cambio en la vinculación de partidas paquetizadas genera un evento de trazabilidad auditado. | ACTIVO | INACTIVO / MODIFICADO |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_hublean_mantenimiento/C_mant_relacion_x_partida_pqt.php`
- **Vista Físicamente Asociada:** `application/views/vf_hublean_mantenimiento/v_mant_relacion_x_partida_pqt.php`
- **Modelos SQL Asociados:** `application/models/mf_partida/M_relacion_x_partida_pqt.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `getAll()`
- **Propósito:** Retorna la información paginada para la grilla `#tblRelacionXPartidaPQT`.

#### Método Físico: `create()`
- **Propósito:** Valida `selectProyecto`, `selectSubproyecto`, `txtIdActividad` y la partida, verifica la no duplicidad e inscribe el registro en `partida_relacion_pqt` y `log_partida_relacion_pqt`.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-086`**: Configuración de Relación de Partidas a Paquetes (Estado: Draft)
