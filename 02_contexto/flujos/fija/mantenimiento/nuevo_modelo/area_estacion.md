---
title: "Flujo Operativo de Mantenimiento de Area Estacion"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "EstacionArea"
rbac_permission: "ID_PERMISO_HIJO_AREA_ESTACION"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 51
fg_modulo: 4
flow_id: "FL-FIJ-MANT-AREA_ESTACION"
version: "1.0.0"
status: "IN_REVIEW"
controller: "controllers/cf_areaEstacion/C_areaEstacion.php"
view: "views/vf_areaEstacion/v_areaEstacion.php"
model: "models/mf_areaEstacion/M_areaEstacion.php"
---

# Flujo Operativo de Mantenimiento de Area Estacion

> **Identificador del Flujo:** `FL-FIJ-MANT-AREA_ESTACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_areaEstacion/C_areaEstacion.php`  
> **Vista PHP Real:** `views/vf_areaEstacion/v_areaEstacion.php`  
> **Modelo SQL Real:** `models/mf_areaEstacion/M_areaEstacion.php`  
> **Ruta HTTP Acceso:** `EstacionArea`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Estación y Área** administra el modelo tripartito de configuración funcional para la estructuración de obras en Red Fija: (1) Vinculación **Estación & Área**, (2) Catálogo Maestro de **Estaciones** (ej. Coaxial, Diseño, FO, Planta Externa), y (3) Catálogo Maestro de **Áreas Técnicas** (ej. Mano de Obra, Materiales, Calibración, Diseños). Su objetivo de negocio es normar la tipificación de estaciones operativas y sus áreas presupuestales asociadas para garantizar la correcta imputación de costos en las Órdenes de Servicio (PO).

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Mantenimiento Estación"]) --> CargarVista["Cargar Consola de Mantenimiento de Estación y Área (#EstacionArea)"]
    CargarVista --> SeleccionarTab{"¿Qué catálogo o vinculación requiere administrar el operador?"}

    SeleccionarTab -->|"1. Estación & Área"| TabEstacionArea["Activar Pestaña ESTACION & AREA (#estacionArea)"]
    TabEstacionArea --> DecisionEstArea{"¿Qué acción se ejecutará?"}
    DecisionEstArea -->|"Vincular Nueva Estación & Área"| ModalRegEstArea["Desplegar Modal #modalRegistrarEstacionArea"]
    ModalRegEstArea --> GuardarEstArea["Asociar Estación y Área (createEstacionArea)"]
    GuardarEstArea --> FinRegEstArea(["🟢 Vinculación Estación & Área Registrada"])
    DecisionEstArea -->|"Editar Vinculación"| ModalEditEstArea["Desplegar Modal #modalEditarEstacionArea"]
    ModalEditEstArea --> GuardarEditEstArea["Actualizar Vinculación (editEstacionArea)"]
    GuardarEditEstArea --> FinEditEstArea(["🟢 Vinculación Estación & Área Actualizada"])

    SeleccionarTab -->|"2. Catálogo Estaciones"| TabEstacion["Activar Pestaña ESTACION (#estacion)"]
    TabEstacion --> DecisionEstacion{"¿Qué acción sobre Estaciones?"}
    DecisionEstacion -->|"Registrar Nueva Estación"| ModalRegEstacion["Desplegar Modal #modalRegistrarEstacion"]
    ModalRegEstacion --> ValidarEstacion{"¿Código de Estación Duplicado?"}
    ValidarEstacion -->|"Sí"| AlertaEstacion["Notificar Código de Estación Existente (existeCodigoEstacion)"]
    ValidarEstacion -->|"No"| GuardarEstacion["Crear Estación (createEstacion)"]
    GuardarEstacion --> FinRegEstacion(["🟢 Nueva Estación Creada"])
    DecisionEstacion -->|"Editar Estación"| ModalEditEstacion["Desplegar Modal #modalEditarEstacion"]
    ModalEditEstacion --> GuardarEditEstacion["Actualizar Estación (editEstacion)"]
    GuardarEditEstacion --> FinEditEstacion(["🟢 Estación Modificada"])

    SeleccionarTab -->|"3. Catálogo Áreas Técnicas"| TabArea["Activar Pestaña AREA (#area)"]
    TabArea --> DecisionArea{"¿Qué acción sobre Áreas?"}
    DecisionArea -->|"Registrar Nueva Área"| ModalRegArea["Desplegar Modal #modalRegistrarArea"]
    ModalRegArea --> ValidarArea{"¿Código de Área Duplicado?"}
    ValidarArea -->|"Sí"| AlertaArea["Notificar Código de Área Existente (existeCodigoArea)"]
    ValidarArea -->|"No"| GuardarArea["Crear Área Técnica (createArea)"]
    GuardarArea --> FinRegArea(["🟢 Nueva Área Creada"])
    DecisionArea -->|"Editar Área"| ModalEditArea["Desplegar Modal #modalEditarAREA"]
    ModalEditArea --> GuardarEditArea["Actualizar Área y Tipo de Área (editArea)"]
    GuardarEditArea --> FinEditArea(["🟢 Área Modificada"])
```

---

## 3. Matriz de Componentes UI y Acciones por Pestaña

### 3.1 Pestaña 1: ESTACION & AREA (`#estacionArea`)
| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Pestaña Estacion & Area | `a[href="#estacionArea"]` | `click` | Activa la grilla `#data-table` con las asignaciones vigentes de Estación y Área. |
| Botón Agregar Estacion Area | `.btnAgregarEstacionArea` | `click` | Despliega modal `#modalRegistrarEstacionArea` para asociar una Estación con un Área. |
| Tabla Estación & Área | `#data-table` | `render` | Presenta columnas: `ESTACION`, `AREA` y `Acción` (`editEstacionArea`). |
| Selector Estación (Modal Alta) | `#selectEstacion` | `change` | Selecciona la estación operativa a vincular. |
| Selector Área (Modal Alta) | `#selectArea` | `change` | Selecciona el área técnica a vincular. |
| Botón Guardar (Modal Alta) | `#formAddEstacionArea #btnSave` | `click` | Dispara `createEstacionArea` recargando la tabla `#contTablaEstacionArea`. |
| Botón Editar Registro | `onclick="editEstacionArea(this)"` | `click` | Carga datos (`getInfoEstacionArea`) y abre modal `#modalEditarEstacionArea`. |
| Selector Estación (Modal Edit) | `#selectEstacion3` | `change` | Modifica la estación asociada a la relación. |
| Selector Área (Modal Edit) | `#selectArea3` | `change` | Modifica el área asociada a la relación. |
| Botón Guardar (Modal Edit) | `#btnEditEstacionArea` | `click` | Persiste los cambios de la vinculación en la base de datos. |

### 3.2 Pestaña 2: ESTACION (`#estacion`)
| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Pestaña Estación | `a[href="#estacion"]` | `click` | Activa la grilla `#data-table2` con el catálogo maestro de Estaciones operativas. |
| Botón Agregar Estación | `.btnAgregarEstacion` | `click` | Despliega modal `#modalRegistrarEstacion` para dar de alta una nueva estación. |
| Tabla de Estaciones | `#data-table2` | `render` | Presenta columnas: `Estacion` y `Acción` (`editEstacion`). |
| Campo Nombre Estación (Alta) | `#txtEstacion` | `input` | Recibe la descripción de la nueva estación. Valida duplicidad (`existeCodigoEstacion`). |
| Botón Guardar (Modal Alta) | `#formAddEstacion #btnSave` | `click` | Crea la estación (`createEstacion`) y refresca `#contTablaEstacion`. |
| Botón Editar Estación | `onclick="editEstacion(this)"` | `click` | Carga datos (`getInfoEstacion`) y abre `#modalEditarEstacion`. |
| Campo Nombre Estación (Edit) | `#txtEstacion2` | `input` | Modifica la denominación de la estación seleccionada. |
| Botón Guardar (Modal Edit) | `#btnEditEstacion` | `click` | Actualiza la estación en la base de datos. |

### 3.3 Pestaña 3: AREA (`#area`)
| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Pestaña Área | `a[href="#area"]` | `click` | Activa la grilla `#data-table3` con las áreas técnicas y sus tipos. |
| Botón Agregar Área | `onclick="AddArea()"` | `click` | Abre modal `#modalRegistrarArea` para dar de alta un área técnica. |
| Tabla de Áreas | `#data-table3` | `render` | Presenta columnas: `Area`, `Tipo Area` y `Acción` (`editArea`). |
| Campo Nombre Área (Alta) | `#txtArea` | `input` | Recibe el código/nombre del área. Valida duplicidad (`existeCodigoArea`). |
| Selector Tipo Área (Alta) | `#selectTipoArea` | `change` | Asigna la categoría funcional del área (ej. MO, MAT, OTROS). |
| Botón Guardar (Modal Alta) | `#formAddArea #btnSave` | `click` | Crea el área (`createArea`) y recarga `#contTablaArea`. |
| Botón Editar Área | `onclick="editArea(this)"` | `click` | Carga atributos (`getInfoArea`) y despliega modal `#modalEditarAREA`. |
| Campo Nombre Área (Edit) | `#txtArea2` | `input` | Modifica el nombre del área técnica. |
| Selector Tipo Área (Edit) | `#selectTipoArea2` | `change` | Modifica la categoría funcional del área. |
| Botón Guardar (Modal Edit) | `#btnEditArea` | `click` | Actualiza el área en la base de datos. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Configuración
    participant Vista as Consola Mantenimiento Estación
    participant Orquestador as Orquestador Backend
    participant Modelo as Modelo Transaccional
    participant BD as Base de Datos Central (obra2.0)

    Operador->>Vista: Ingresa a la consola /EstacionArea
    Vista->>Orquestador: Cargar vista inicial y validar permisos RBAC ID_PERMISO_HIJO_AREA_ESTACION_CRI
    Orquestador->>Modelo: Consultar tablas de Estación-Área, Estaciones y Áreas
    Modelo->>BD: Ejecutar consultas de catálogos
    BD-->>Modelo: Retornar listas de datos
    Modelo-->>Orquestador: Entregar colecciones estructuradas
    Orquestador-->>Vista: Renderiza las 3 tablas (#data-table, #data-table2, #data-table3)

    alt Gestión en Pestaña 1: Estación & Área
        Operador->>Vista: Presiona 'AGREGAR ESTACION AREA' (#modalRegistrarEstacionArea)
        Vista-->>Operador: Muestra modal con selecciones de Estación y Área
        Operador->>Vista: Selecciona Estación, Área y presiona 'Save changes'
        Vista->>Orquestador: Transmitir vinculación (createEstacionArea)
        Orquestador->>Modelo: Registrar relación Estación-Área
        Modelo->>BD: Inserción de la vinculación
        BD-->>Modelo: Confirmar registro exitoso
        Modelo-->>Orquestador: Retornar tabla actualizada
        Orquestador-->>Vista: Refrescar grilla #contTablaEstacionArea
    end

    alt Gestión en Pestaña 3: Área Técnica
        Operador->>Vista: Presiona 'AGREGAR AREA' (#modalRegistrarArea)
        Operador->>Vista: Ingresa nombre de área, selecciona Tipo de Área y presiona 'Save changes'
        Vista->>Orquestador: Transmitir alta de área (createArea)
        Orquestador->>Modelo: Validar no duplicidad de código (existeCodigoArea)
        Modelo->>BD: Insertar nueva área técnica
        BD-->>Modelo: Confirmación de inserción
        Modelo-->>Orquestador: Retornar lista de áreas actualizada
        Orquestador-->>Vista: Cerrar modal y refrescar grilla #contTablaArea
    end
```

---

## 5. Reglas de Negocio, Validaciones y Excepciones

- **RN-FIJ-027 (Validación de Unicidad de Estación y Área):** No se permite la creación de estaciones o áreas técnicas con códigos duplicados en el catálogo central.
- **RN-FIJ-028 (Integridad de Vinculación Estación & Área):** Una relación Estación & Área registrada es inmutable en su identificador primario y no puede ser removida si existen Órdenes de Servicio (PO) activas asociadas.
- **Control de Acceso RBAC:** El acceso a la consola `/EstacionArea` requiere el permiso explícito `ID_PERMISO_HIJO_AREA_ESTACION_CRI` otorgado dentro del módulo de Mantenimiento (`ID_MODULO_MANTENIMIENTO`).
