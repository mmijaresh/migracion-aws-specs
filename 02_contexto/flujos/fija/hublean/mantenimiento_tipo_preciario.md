---
flow_id: "FLUJO-HUB-014"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Mantenimiento Partidas Paquetizadas por Estación (Tipo Preciario)"
route: "PqtPartidasPaquetizadasXEstacion/main"
applicable_business_rules:
  - RN-FIJ-020
  - RN-GLO-004
participants:
  - "Administrador de Preciarios y Estaciones"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-088"
---

# Especificación de Flujo de Proceso: Mantenimiento Partidas Paquetizadas por Estación (Tipo Preciario)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, homologación y control operacional del catálogo de Partidas Paquetizadas asignadas por Estación Técnica y Tipo de Preciario (`PqtPartidasPaquetizadasXEstacion/main`). Permite vincular partidas de mano de obra a estaciones específicas (ej. FO, Coax, Central, OSP) y asignar banderas de actividad operativa (`checkDiseno`, `checkLicencia`, `checkTendido`, `checkFuente`, `checkIntegral`) para la liquidación automatizada de obras paquetizadas.

### 1.2 Alcance
Aplica a la consulta, vinculación, modificación e inactivación de partidas paquetizadas por estación en la vista física `v_mant_pqt_partidas_paquetizadas_x_estacion.php`, el controlador `C_mant_pqt_partidas_paquetizadas_x_estacion.php` y el modelo `M_pqt_partidas_paquetizadas_x_estacion.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Preciarios y Estaciones** | Responsable (R) / Aprobador (A) | Selecciona el proyecto, subproyecto, estación y partida, asigna el tipo de preciario y marca actividades. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la matriz de partidas paquetizadas por estación para la validación de expedientes de obra. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida no duplicidad por estación, actualiza `pqt_partidas_paquetizadas_x_estacion` e inscribe `log_pqt_partidas_paquetizadas_x_estacion`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Físico de Partidas Paquetizadas por Estación
```mermaid
flowchart TD
    A["🟢 Inicio: Consola Partidas Paquetizadas por Estación (PqtPartidasPaquetizadasXEstacion/main)"] --> B["Consultar Grilla #tblPqtPartidas (Proyecto, Subproyecto, Estación, Partida, Tipo Preciario, Banderas Actividad)"]
    B --> C{"¿Gestión sobre Preciario de Baremación?"}
    
    C -- "Vincular Partida a Estación" --> D1["Desplegar Modal #modalTipoPreciario Modal de Edición #modalRegistrarPqtPartidas"]
    C -- "Editar Banderas de Actividad" --> D2["Seleccionar Fila en Grilla #tblPqtPartidas y Modificar Actividades en Modal"]
    C -- "Exportar Matriz Preciario-Estación" --> D3["Generar Archivo XLSX de Partidas Paquetizadas por Estación"]
    
    D1 --> E1["Seleccionar Proyecto (selectProyecto), Subproyecto (selectSubproyecto), Estación (cmbEstacion), Partida (cmbPartida) y Tipo Preciario (cmbTipoPreciario)"]
    E1 --> E2["Marcar Casillas de Actividad Operativa:
    - Diseños / Ingeniería: checkDiseno
    - Permisos Municipales / Licencias: checkLicencia
    - Tendido de Cable FO/Coax: checkTendido
    - Energización / Fuentes: checkFuente
    - Obra Integral: checkIntegral"]
    
    D2 --> E3["Modificar Tipo Preciario (cmbTipoPreciario) o Casillas de Actividad (checkDiseno, checkTendido, etc.)"]
    
    E2 --> F1["Clic en Botón Guardar (#btnSavePqtPartidas)"]
    E3 --> F1
    
    F1 --> G1{"¿Se han Seleccionado Todos los Campos Desplegables Obligatorios?"}
    G1 -- "No" --> H1["🔴 Notificación: 'Debe seleccionar un proyecto, subproyecto, estación, partida y tipo de preciario válidos'"]
    G1 -- "Sí" --> G2{"¿La Partida Seleccionada Ya se Encuentra Vinculada a esta Estación en el Subproyecto?"}
    
    G2 -- "Sí: Registro Duplicado" --> H2["🔴 Notificación: 'La partida seleccionada ya se encuentra vinculada a esta estación técnica en el subproyecto'"]
    G2 -- "No: Registro Válido" --> H3["Persistir Vinculación en Tabla pqt_partidas_paquetizadas_x_estacion e Inscribir Bitácora log_pqt_partidas_paquetizadas_x_estacion"]
    
    H3 --> I1["🟢 Notificación: 'Partida paquetizada vinculada a la estación técnica guardada exitosamente'"]
    I1 --> J1["Cerrar Modal e Recargar Grilla Server-Side #tblPqtPartidas"]
    D3 --> K1["🟢 Descarga de Matriz XLSX Partidas Paquetizadas por Estación Completada"]
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectProyecto` | Desplegable (Select2) | Proyecto | Filtra subproyectos pertenecientes a Fija o +Despliegue. |
| `selectSubproyecto` | Desplegable (Select2) | Subproyecto | Delimita el subproyecto de mantenimiento. |
| `cmbEstacion` | Desplegable (Select2) | Estación Técnica | Selecciona la estación física (`FO`, `Coax`, `Central`, `OSP`). |
| `cmbPartida` | Desplegable (Select2) | Partida de Mano de Obra | Selecciona la partida de mano de obra a vincular. |
| `cmbTipoPreciario` | Desplegable (Select2) | Tipo Preciario | Asigna el cuadro tarifario o preciario aplicable. |
| `checkDiseno` | Casilla de Verificación | Actividad Diseño | Activa la partida para etapas de ingeniería y diseño. |
| `checkLicencia` | Casilla de Verificación | Actividad Licencias | Activa la partida para permisos y licencias municipales. |
| `checkTendido` | Casilla de Verificación | Actividad Tendido | Activa la partida para tendido de cable de fibra o coaxial. |
| `checkFuente` | Casilla de Verificación | Actividad Fuente | Activa la partida para obras de energización y fuentes. |
| `checkIntegral` | Casilla de Verificación | Actividad Obra Integral | Define si la partida abarca la ejecución de obra integral. |
| `btnSavePqtPartidas` | Botón de Acción | Guardar Vinculación | Transacción de alta o edición previa comprobación de no duplicidad. |
| `tblPqtPartidas` | Grilla DataTables | Tabla Matriz Partidas Estación | Muestra el inventario consolidado de partidas paquetizadas por estación. |

### 3.2 Campos y Datos de Negocio (Grilla Físicamente Asociada)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `proyecto` | PROYECTO | Texto | Nombre del proyecto macro. |
| `subproyecto` | SUBPROYECTO | Texto | Nombre del subproyecto de mantenimiento. |
| `estacion` | ESTACIÓN | Texto | Estación técnica vinculada (`FO`, `Coax`, `Central`). |
| `codigo_partida` | CÓDIGO PARTIDA | Alfanumérico | Código único de la partida de mano de obra. |
| `tipo_preciario` | TIPO PRECIARIO | Texto | Nombre del preciario tarifario asignado. |
| `actividades` | ACTIVIDADES | Texto / Flags | Indicadores de actividades (`Diseño`, `Licencia`, `Tendido`, `Fuente`, `Integral`). |
| `estado` | ESTADO | Texto | Estado operacional del registro (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | UI Controls | Botón `Editar` para modificar las banderas de actividad o preciario. |

### 3.3 Estructura de Campos Exportados en Excel (`exportarPqtPartidasXEstacion`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `PROYECTO` | Nombre del proyecto macro | `proyecto.proyectoDesc` |
| `SUBPROYECTO` | Nombre del subproyecto | `subproyecto.subProyectoDesc` |
| `ESTACIÓN` | Estación técnica vinculada | `estacion.estacionDesc` |
| `CODIGO_PARTIDA` | Código único de la partida | `partida.codigo` |
| `TIPO_PRECIARIO` | Preciario tarifario asignado | `tipo_preciario.descripcion` |
| `ACTIVIDADES` | Banderas activas de la partida | `pqt_partidas_paquetizadas_x_estacion.flg_...` |
| `ESTADO` | Estado del registro (`ACTIVO`/`INACTIVO`) | `pqt_partidas_paquetizadas_x_estacion.estado` |

---

## 4. Puntos de Integración Asíncrona

- **Cascada de Estaciones por Subproyecto:** Carga asíncrona de estaciones habilitadas al seleccionar `selectSubproyecto`.
- **Validación de No Duplicidad por Estación:** Comprobación en `M_pqt_partidas_paquetizadas_x_estacion` asegurando que una partida no se duplique en la misma estación del subproyecto.
- **Bitácora de Auditoría:** Inserción automática en `log_pqt_partidas_paquetizadas_x_estacion` registrando `id_usuario`, timestamp y banderas modificadas.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-020` | Homologación Partida-Estación | Toda partida paquetizada debe estar vinculada obligatoriamente a una estación técnica y tipo de preciario válido. | REGISTRO NUEVO | REGISTRADO |
| `RN-GLO-004` | Integridad de Actividades Paquetizadas | Al menos una bandera de actividad (`checkDiseno`, `checkTendido`, etc.) debe estar activa para habilitar la liquidación. | VALIDANDO | ACTIVADO |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_hublean_mantenimiento/C_mant_pqt_partidas_paquetizadas_x_estacion.php`
- **Vista Físicamente Asociada:** `application/views/vf_hublean_mantenimiento/v_mant_pqt_partidas_paquetizadas_x_estacion.php`
- **Modelos SQL Asociados:** `application/models/mf_partida/M_pqt_partidas_paquetizadas_x_estacion.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `getAll()`
- **Propósito:** Retorna los datos paginados para la grilla `#tblPqtPartidas`.

#### Método Físico: `create()`
- **Propósito:** Valida `selectProyecto`, `selectSubproyecto`, `cmbEstacion`, `cmbPartida` y `cmbTipoPreciario`, comprueba la no duplicidad e inscribe las banderas de actividad en `pqt_partidas_paquetizadas_x_estacion` y `log_pqt_partidas_paquetizadas_x_estacion`.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-088`**: Gestión de Preciario y Tarifario de Baremación (Estado: Draft)
