---
flow_id: "FLUJO-HUB-012"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Mantenimiento Rango UIP de Partidas"
route: "PartidaXRangoUip/main"
applicable_business_rules:
  - RN-FIJ-017
  - RN-FIJ-018
participants:
  - "Especialista en Costos y Partidas"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-085"
---

# Especificación de Flujo de Proceso: Mantenimiento Rango UIP de Partidas

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, parametrización y control operacional del módulo Mantenimiento Rango UIP por Partidas (`PartidaXRangoUip/main`). Permite vincular y auditar la relación entre el catálogo maestro de partidas de mano de obra y los rangos de Unidades de Importe de Partida (UIP), asegurando la correcta liquidación tarifaria y control de topes económicos.

### 1.2 Alcance
Aplica a la consulta, vinculación, modificación e inactivación de la relación Partida-Rango UIP en la vista física `v_mant_partida_x_rango_uip.php`, el controlador `C_mant_partida_x_rango_uip.php` y el modelo `M_partida_x_rango_uip.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Especialista en Costos y Partidas** | Responsable (R) / Aprobador (A) | Selecciona la partida y el rango UIP, valida límites y ejecuta la vinculación o edición. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta los rangos UIP asociados a cada partida para la validación de valorizaciones. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida no duplicidad, actualiza la tabla `partida_x_rango_uip` e inscribe la bitácora `log_partida_x_rango_uip`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Físico de Vinculación y Edición Partida x Rango UIP
```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Consola Rango UIP de Partidas (PartidaXRangoUip/main)"] --> B["Consultar Grilla #tblPartidaXRangoUIP (Código Partida, Descripción, Rango UIP, Estado, Acciones)"]
    B --> C{"¿Configuración sobre Asignación de Partida UIP?"}
    
    C -- "Vincular Partida a Rango UIP" --> D1["Desplegar Modal #modalPartidaUip Modal de Edición #modalRegistrarPartidaXRangoUIP"]
    C -- "Editar Vinculación Existente" --> D2["Seleccionar Fila en Grilla #tblPartidaXRangoUIP y Cargar Datos Actuales en Modal"]
    C -- "Exportar Matriz Partida-Rango UIP" --> D3["Generar Archivo XLSX con Matriz de Partidas y Rangos UIP"]
    
    D1 --> E1["Seleccionar Código de Partida (cmbPartida) y Rango UIP Objetivo (cmbRango)"]
    D2 --> E2["Modificar Rango UIP Seleccionado (cmbRango) para la Partida Actual"]
    
    E1 --> F1["Clic en Botón Guardar (#btnSavePartidaXRangoUIP)"]
    E2 --> F1
    
    F1 --> G1{"¿Se ha Seleccionado Partida y Rango UIP Obligatorios?"}
    G1 -- "No" --> H1["🔴 Notificación: 'Debe seleccionar una partida y un rango UIP válidos'"]
    G1 -- "Sí" --> G2{"¿La Partida Seleccionada Ya se Encuentra Vinculada al Rango UIP?"}
    
    G2 -- "Sí: Registro Duplicado" --> H2["🔴 Notificación: 'La partida seleccionada ya cuenta con una vinculación activa a este rango UIP'"]
    G2 -- "No: Registro Válido" --> H3["Persistir Vinculación en Tabla partida_x_rango_uip e Inscribir Bitácora log_partida_x_rango_uip"]
    
    H3 --> I1["🟢 Notificación: 'Asociación de Partida y Rango UIP guardada con éxito'"]
    I1 --> J1["Cerrar Modal y Recargar Grilla Server-Side #tblPartidaXRangoUIP"]
    D3 --> K1["🟢 Descarga de Matriz XLSX Partida x Rango UIP Completada"]
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `cmbPartida` | Desplegable de Selección (Select2) | Partida | Muestra el catálogo de partidas de mano de obra habilitadas para vinculación. |
| `cmbRango` | Desplegable de Selección (Select2) | Rango UIP | Selecciona el nivel de rango UIP (Límite Mínimo y Máximo de UIP) a aplicar. |
| `btnSavePartidaXRangoUIP` | Botón de Acción | Guardar Vinculación | Ejecuta la transacción de guardado previa comprobación de duplicidad en `create()`. |
| `tblPartidaXRangoUIP` | Grilla DataTables | Tabla Matriz Partida x Rango UIP | Muestra las partidas vinculadas con sus rangos UIP correspondientes y estado. |

### 3.2 Campos y Datos de Negocio (Grilla Físicamente Asociada)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `codigo_partida` | CÓDIGO PARTIDA | Alfanumérico | Identificador único de la partida de mano de obra. |
| `descripcion_partida` | DESCRIPCIÓN PARTIDA | Texto | Detalle y alcance técnico de la partida. |
| `nombre_rango` | RANGO UIP | Texto | Denominación del rango UIP asignado (ej. Rango 1: 0 - 50 UIP). |
| `estado` | ESTADO | Texto | Estado de la vinculación (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | UI Controls | Botón `Editar` para abrir modal y modificar el rango asignado. |

### 3.3 Estructura de Campos Exportados en Excel (`exportarPartidaXRangoUIP`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `CODIGO_PARTIDA` | Código único de la partida | `partida.codigo` |
| `DESCRIPCIÓN_PARTIDA` | Texto descriptivo de la partida | `partida.descripcion` |
| `RANGO_UIP` | Denominación del rango UIP | `rango_uip.nombre_rango` |
| `ESTADO` | Estado del parámetro (`ACTIVO`/`INACTIVO`) | `partida_x_rango_uip.estado` |

---

## 4. Puntos de Integración Asíncrona

- **Validación de No Duplicidad:** Consulta asíncrona a `M_partida_x_rango_uip` verificando si la clave compuesta (`id_partida`, `id_rango_uip`) ya existe activa en la base de datos.
- **Bitácora de Auditoría:** Inserción en `log_partida_x_rango_uip` guardando `id_usuario`, `fecha_registro` y tramado de valores anteriores vs nuevos.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-017` | Unicidad de Vinculación Partida-Rango | Una partida de mano de obra no puede tener más de una vinculación activa con el mismo rango UIP. | REGISTRO NUEVO | REGISTRADO |
| `RN-FIJ-018` | Inactivación Auditada de Rangos | La baja de una asociación deshabilita la partida para liquidación por UIP e inscribe registro en bitácora. | ACTIVO | INACTIVO |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_hublean_mantenimiento/C_mant_partida_x_rango_uip.php`
- **Vista Físicamente Asociada:** `application/views/vf_hublean_mantenimiento/v_mant_partida_x_rango_uip.php`
- **Modelos SQL Asociados:** `application/models/mf_partida/M_partida_x_rango_uip.php`, `application/models/mf_partida/M_rango_uip.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `getAll()`
- **Propósito:** Genera el renderizado DataTables server-side para la grilla `#tblPartidaXRangoUIP`.

#### Método Físico: `create()`
- **Propósito:** Valida que `cmbPartida` y `cmbRango` contengan datos, verifica la no duplicidad e inscribe el registro en `partida_x_rango_uip` y `log_partida_x_rango_uip`.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-085`**: Mantenimiento de Partidas asociadas a Rangos UIP (Estado: Draft)
