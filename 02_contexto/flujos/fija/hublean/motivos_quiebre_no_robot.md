---
flow_id: "FLUJO-HUB-015"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Motivos Quiebre - No Robot (Gestión de Quiebres Manuales)"
route: "Quiebres/CatalogNoBot"
applicable_business_rules:
  - RN-FIJ-021
  - RN-GLO-005
participants:
  - "Coordinador de Quiebres y Excepciones"
  - "Supervisor de Obra / EECC"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-089"
---

# Especificación de Flujo de Proceso: Motivos Quiebre - No Robot (Gestión de Quiebres Manuales)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, parametrización y control del catálogo maestro de Motivos de Quiebre Manuales No Robot (`Quiebres/CatalogNoBot`). Permite definir las causas justificadas de paralización u observación de obras en campo (ej. Falta de Permisos Municipales, Rechazo de Cliente, Conflicto Social, Demora de Suministro Contrata), asignando el área responsable de la solución (`GETEC`, `Despliegue` o `Ambos`) y habilitando o restringiendo la liberación masiva en lote (`checkFlgLiberacion`).

### 1.2 Alcance y Pestañas Operativas
Aplica a la consulta, creación, modificación e inactivación de motivos de quiebre manuales en la vista física `v_mant_motivos_quiebre_no_bot.php`, el controlador `C_tipificacion_robot.php` y el modelo `M_motivo_quiebre.php`. La consola organiza el catálogo en **2 pestañas principales (`nav-tabs`)**:

1. **Pestaña Quiebres FIJA (`#motivo_fija` / Grilla `tblMotivosFija`)**:
   - Muestra el catálogo de motivos de quiebre manuales vigentes para infraestructura Fija (`db_fija`).
2. **Pestaña Quiebres MÓVIL (`#motivo_movil` / Grilla `tblMotivosMovil`)**:
   - Muestra el catálogo de motivos de quiebre manuales vigentes para proyectos de Transporte y Móvil (`db_transporte`).

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Coordinador de Quiebres y Excepciones** | Responsable (R) / Aprobador (A) | Define la descripción del quiebre, asigna el área responsable de la solución y activa el flag de liberación masiva. |
| **Supervisor de Obra / EECC** | Consultado (C) | Selecciona el motivo de quiebre correspondiente durante el rechazo de obras en bandeja. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida no duplicidad, actualiza `motivo_quiebre` e inscribe la bitácora `log_motivo_quiebre`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Físico de Gestión de Motivos de Quiebre Manuales (No Robot)
```mermaid
flowchart TD
    A["🟢 Inicio: Consola Motivos de Quiebre No Robot (Quiebres/CatalogNoBot)"] --> B["Carga Inicial de Consola y Pestañas Nav-Tabs (#motivo_fija-tab / #motivo_movil-tab)"]
    B --> C{"¿Selección de Dominio Operativo?"}
    
    C -- "Pestaña FIJA (#motivo_fija-tab)" --> D1["Activar Pestaña FIJA y Cargar Tabla #tblMotivosFija"]
    C -- "Pestaña MOVIL (#motivo_movil-tab)" --> D2["Activar Pestaña MOVIL y Cargar Tabla #tblMotivosMovil"]
    
    D1 --> E1{"¿Acción Requerida en Pestaña FIJA?"}
    D2 --> E2{"¿Acción Requerida en Pestaña MOVIL?"}
    
    E1 -- "Crear Nuevo Motivo FIJA" --> F1["Clic en Botón 'Crear nuevo motivo' y Abrir Modal #mdlNuevoMotivo"]
    E1 -- "Editar Motivo FIJA" --> F2["Clic en Botón 'Editar' y Abrir Modal #mdlNuevoMotivo con Datos FIJA"]
    E1 -- "Exportar Matriz FIJA" --> F3["Usar Barra DataTables (PDF, Excel, CSV, Copiar, Imprimir)"]
    
    E2 -- "Crear Nuevo Motivo MOVIL" --> F4["Clic en Botón 'Crear nuevo motivo' y Abrir Modal #mdlNuevoMotivo"]
    E2 -- "Editar Motivo MOVIL" --> F5["Clic en Botón 'Editar' y Abrir Modal #mdlNuevoMotivo con Datos MOVIL"]
    E2 -- "Exportar Matriz MOVIL" --> F6["Usar Barra DataTables (PDF, Excel, CSV, Copiar, Imprimir)"]
    
    F1 --> G1["Completar Formulario: Descripción del motivo, Estado (Activo/Inactivo), Responsable (GETEC/DESPLIEGUE/DESP-GETEC) y LIBERACIÓN MASIVA?"]
    F4 --> G1
    F2 --> G1
    F5 --> G1
    
    G1 --> H1["Clic en Botón Aceptar (#btnGuardarMotivo)"]
    
    H1 --> I1{"¿Descripción del Motivo Ingresada y Válida?"}
    I1 -- "No" --> J1["🔴 Notificación Toastr: 'Debe ingresar la descripción del motivo'"]
    I1 -- "Sí" --> I2{"¿Persistencia en BD Exitosa (m_motivo->insert)?"}
    
    I2 -- "No: Error SQL" --> J2["🔴 Notificación Toastr: 'Ocurrió un error al registrar el motivo'"]
    I2 -- "Sí" --> J3["Persistir Registro y Guardar Trazabilidad en Bitácora"]
    
    J3 --> K1["🟢 Notificación Toastr: 'Motivo de quiebre registrado correctamente'"]
    K1 --> L1["Cerrar Modal #mdlNuevoMotivo y Recargar Tabla Activa (#tblMotivosFija / #tblMotivosMovil)"]
    
    F3 --> N1["🟢 Archivo de Matriz de Motivos Exportado"]
    F6 --> N1
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#motivo_fija-tab` | Pestaña Nav-Tab | FIJA | Activa el contenedor de motivos de quiebre para Red Fija (`#motivo_fija`). |
| `#motivo_movil-tab` | Pestaña Nav-Tab | MOVIL | Activa el contenedor de motivos de quiebre para Red Móvil / Transporte (`#motivo_movil`). |
| `btnConsultarFija` / `btnConsultarMovil` | Botón de Acción (Azul) | Consultar | Ejecuta la consulta server-side para actualizar la grilla del dominio seleccionado. |
| `spaceBtnFija` / `spaceBtnMovil` | Botón de Acción (Teal) | Crear nuevo motivo | Despliega el modal `#mdlNuevoMotivo` para registrar un nuevo motivo de quiebre. |
| `#tblMotivosFija` | Grilla DataTables | Tabla FIJA | Renderiza el catálogo de motivos Fija (`idMotivo`, `Descripción`, `Estado`, `Liberación Masiva`, `Responsable de quiebre`, `Acción`). |
| `#tblMotivosMovil` | Grilla DataTables | Tabla MOVIL | Renderiza el catálogo de motivos Móvil (`idMotivo`, `Descripción`, `Estado`, `Liberación Masiva`, `Responsable de quiebre`, `Acción`). |
| Toolbar DataTables | Barra de Botones | PDF, Excel, CSV, Copiar, Imprimir | Exportación directa de la matriz visible en la pestaña activa a múltiples formatos. |
| `#mdlNuevoMotivo` | Formulario Modal | Nuevo Motivo | Modal interactivo para creación o modificación de motivos de quiebre manuales. |
| `#motivo_motivoDesc` | Campo de Texto (Input) | Descripción del motivo | Texto explicativo del motivo de quiebre registrado. |
| `#cmbEstado` | Desplegable de Selección | Estado | Define la condición del motivo (`Activo` / `Inactivo`). |
| `responsable_quiebre` | Casillas de Selección / Radio | GETEC, DESPLIEGUE, DESP/GETEC | Asigna la gerencia responsable del quiebre y de la subsanación. |
| `#checkLiberacion` | Casilla de Verificación (Checkbox) | LIBERACIÓN MASIVA? | Define si la incidencia permite la liberación masiva automática por robot (`Si` / `No`). |

### 3.2 Campos y Datos de Negocio (Grillas de Control Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `idMotivo` | idMotivo | Entero | Identificador único primario del motivo en la base de datos (`motivo.idMotivo`). |
| `motivoDesc` | Descripción | Texto | Descripción detallada del motivo de quiebre funcional u operativo. |
| `estado` | Estado | Texto | Condición del registro (`Activo` / `Inactivo`). |
| `liberacion` | Liberación Masiva | Texto | Banderola de permisos para liberación masiva (`Si` / `No`). |
| `responsable_quiebre` | Responsable de quiebre | Texto | Área gerencial asignada (GETEC / DESPLIEGUE / DESP/GETEC). |
| `accion` | Acción | Componente UI | Botón `Editar` para abrir modal `#mdlNuevoMotivo` con los datos cargados. |
### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr.success` | Notificación Toastr | Operación realizada con éxito | Confirma el registro o actualización del motivo en la base de datos. |
| `toastr.error` | Notificación Toastr | Debe ingresar la descripción del motivo | Notifica la omisión del campo requerido al guardar. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-NOBOT-001` | Intento de guardar sin ingresar descripción | Requerir el llenado de la descripción del motivo | `"Debe ingresar descripción"` |
| `ESC-NOBOT-002` | Incongruencia al procesar transacción SQL | Inscribir log de error y notificar al operador | `"Ocurrió un error al registrar"` |

### 3.5 Estructura de Campos Exportados (Barra DataTables Excel / CSV / PDF)

| Nº | Nombre de Campo / Columna | Tipo de Dato | Valor de Negocio y Regla Asociada |
| :---: | :--- | :--- | :--- |
| 1 | `idMotivo` | Entero | Identificador único del motivo de quiebre en la BD. |
| 2 | `Descripción` | Texto | Detalle descriptivo de la causa de paralización u observación. |
| 3 | `Estado` | Estado | Condición del parámetro (`Activo` / `Inactivo`). |
| 4 | `Liberación Masiva` | Booleano | Permiso para destrabe masivo en lote por robot (`Si` / `No`). |
| 5 | `Responsable de quiebre` | Texto | Gerencia asignada al destrabe (`GETEC`, `DESPLIEGUE`, `DESP/GETEC`). |

---

## 4. Puntos de Integración Asíncrona

- **Integración con Bandeja de Liberación Masiva (`v_liberacion_masiva_quiebre.php`):** Si `checkFlgLiberacion = 1`, las obras detenidas por este motivo de quiebre son visibles en la pantalla de destrabe masivo.
- **Bitácora de Trazabilidad:** Inserción automática en `log_motivo_quiebre` registrando el `id_usuario`, timestamp y área responsable asignada.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-021` | Asignación de Área Responsable | Todo motivo de quiebre manual debe pertenecer a un área responsable (`GETEC`, `Despliegue` o `Ambos`) para asignación de SLA de solución. | REGISTRO NUEVO | REGISTRADO |
| `RN-GLO-005` | Control de Destrabe Masivo | Únicamente motivos con `flg_liberacion = 1` permiten el reprocesamiento automático en lote sin requerir aprobación individual. | BLOQUEADO | LIBERABLE |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_quiebres/C_tipificacion_robot.php`
- **Vista Físicamente Asociada:** `application/views/vf_quiebres/v_mant_motivos_quiebre_no_bot.php`
- **Modelos SQL Asociados:** `application/models/mf_quiebres/M_motivo_quiebre.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `getAll()`
- **Propósito:** Retorna la información paginada para las grillas `tblMotivosFija` y `tblMotivosMovil`.

#### Método Físico: `create()`
- **Propósito:** Valida `motivo_motivoDesc`, registra el área responsable (`GETEC`, `Despliegue`, `Ambos`) y el flag de liberación masiva en `motivo_quiebre` e inscribe `log_motivo_quiebre`.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-089`**: Configuración de Motivos de Quiebre Manuales (Estado: Draft)
