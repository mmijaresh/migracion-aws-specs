---
title: "Flujo Operativo de Mantenimiento de Materiales"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "mantMaterial"
controller: "controllers/cf_mantenimiento/C_bandeja_material.php"
view: "views/vf_mantenimiento/v_bandeja_material.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MATERIALES"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 153
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MATERIALES"
version: "1.0.0"
status: "IN_REVIEW"
---




# Flujo Oficial de Mantenimiento de Materiales (`mantMaterial`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTMATERIAL`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `mantMaterial` (`cf_mantenimiento/c_bandeja_material.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para **Materiales e Insumos de Planta Externa/Interna (`mantMaterial`)** en Red Fija. Esta capacidad gestiona el catálogo oficial de códigos de materiales SAP (`codigoMaterial`), descripciones de insumos, costos unitarios en Soles (`costoMat`), Unidades de Medida SAP (`descUDM`), estados de operabilidad y su tipología de red (`BUCLE` / `NO BUCLE`).

### 1.2 Alcance y Proceso de Ajuste de Materiales
Configuración, actualización de valores unitarios y altas de insumos en la base de datos Aurora PostgreSQL. Este catálogo constituye el insumo fundamental para la **Valorización y Ajuste de Materiales de Obra**, utilizado en el cierre y liquidación de Itemplans para auditar consumos, devoluciones y sobrantes de inventario contra SAP MM.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor de Materiales / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Materiales (`mantMaterial`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Valorización y Ajuste de Materiales de Obra | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor de Materiales / Administrador** | `ADMINISTRADOR` / `DESPLIEGUE_SOPORTE` (Permiso `153`) | `fija:maintenance:manage` | Administrar catálogo maestro de materiales, modificar precios y unidades de medida |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar catálogo de materiales y valores para liquidación y ajuste de obra |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar desviaciones de costo y consumos anómalos en expedientes de materiales |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de listas de materiales con SAP MM |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento de Materiales"]
        st_start(["🟢 Inicio: Acceso a Consola Mantenimiento de Materiales"]) --> act_filters["📋 Filtrar Registros por Código o Descripción de Insumo"]
        act_filters --> act_action["🖱️ Consultar Catálogo Maestro de Materiales"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 153"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 153?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Materiales desde Tabla material<br>Obtener Código SAP, Descripción, Costo Unitario, Tipo Bucle/No Bucle y UDM"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Materiales Registrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Materiales SAP (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Materiales Encontrados"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Registrar Nuevo Material o Editar Parámetros"]
        act_manage --> act_modal["📝 Formular Alta o Edición de Material (#modalRegMaterial)"]
    end

    subgraph sub_output ["3. Persistencia y Aplicación en Ajuste de Obra"]
        act_modal --> act_save["💾 Guardar Material en Base de Datos (POST /updatematerial o /regmaterial)"]
        act_save --> act_ajuste["🔗 Actualizar Matriz de Precios para Ajuste y Liquidación de Materiales de Obra"]
        act_ajuste --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Materiales Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Materiales / Administrador
    participant UI as Consola Web Mantenimiento de Materiales
    participant Backend as Controlador Backend de Materiales
    participant Modelo as Modelo de Materiales SAP
    participant DB as Base de Datos (material)

    Gestor->>UI: 1. Accede a Consola Mantenimiento de Materiales (mantMaterial)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 153 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con grilla de materiales
    Gestor->>UI: 5. Selecciona material y hace clic en Editar (#btnEditMaterial)
    UI->>Backend: 6. Consulta detalle de material (POST /getdetmatedit)
    Backend->>Modelo: 7. Obtener parámetros del material por codigoMaterial
    Modelo->>DB: 8. Consultar datos de costo, tipo y unidad de medida por código de material
    DB-->>Modelo: 9. Retorna datos de costo, tipo y unidad de medida
    Modelo-->>Backend: 10. Retorna parámetros de material
    Backend-->>UI: 11. Carga modal de edición (#modalRegMaterial)
    
    Gestor->>UI: 12. Modifica costo unitario o UDM y confirma guardado
    UI->>Backend: 13. Transmite datos actualizados (POST /updatematerial)
    Backend->>Modelo: 14. Actualizar costo, UDM y estado en base de datos
    Modelo->>DB: 15. Persistir transacción en tabla material
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de actualización
    Backend-->>UI: 18. Actualiza grilla y aplica nuevos costos para ajuste de obra
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#contEdit` | Componente Modal | `VENTANA CONTEDIT` | Permite gestionar la operación y captura de datos de CONTEDIT. |
| Ventana Modal `#content` | Componente Modal | `VENTANA CONTENT` | Permite gestionar la operación y captura de datos de CONTENT. |
| Ventana Modal `#modalEditMaterial` | Componente Modal | `VENTANA EDITMATERIAL` | Permite gestionar la operación y captura de datos de EDITMATERIAL. |
| Ventana Modal `#contGuardar` | Componente Modal | `VENTANA CONTGUARDAR` | Permite gestionar la operación y captura de datos de CONTGUARDAR. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Buscar Registros** | `.inputSearchGlobal` | Campo Búsqueda | Filtrar materiales en tiempo real por código SAP o descripción |
| **Boton Registrar Material** | `#btnNuevoMaterial` / `openModalRegMaterial()` | Botón Acción Header | Desplegar el modal de registro de nuevo material SAP |
| **Input Código Material** | `#descripCod` | Campo Texto | Registrar el código de material SAP (ej. `100`, `10009`, `10122`) |
| **Input Descripción Material**| `#descripMat` | Campo Texto | Registrar la descripción del insumo (ej. *PROTECTOR PARA POSTE DE CONCRETO*) |
| **Input Costo Unitario (S/)** | `#costoMat` | Campo Numérico | Registrar el costo monetario del insumo para liquidación y ajuste de obra |
| **Select Tipología Red** | `#tipoMaterial` | Dropdown Select | Clasificar el insumo como `BUCLE` o `NO BUCLE` |
| **Select Unidad de Medida** | `#unidadMedida` / `POST /getcmbudm` | Dropdown Select2 | Definir la unidad de medida SAP (`descUDM`: UN, METRO, JUEGO) |

### 3.2 Campos y Columnas de la Grilla de Materiales (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`material m`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **#** | `row_num` | Int | `1`, `2`, `3` |
| 2 | **CODIGO** | `m.codigo_material` | Varchar(20) (PK) | `100` / `10009` / `10072` |
| 3 | **MATERIAL** | `m.descrip_material` | Varchar(150) | `PROTECTOR PARA POSTE DE CONCRETO` |
| 4 | **COSTO** | `m.costo_material` | Decimal(10,2) | `246.41` / `2.22` / `1.63` (Soles) |
| 5 | **ESTADO** | `desc_estado` | Varchar(20) | `Activo` (1) / `Inactivo` (0) |
| 6 | **TIPO** | `m.tipo_material` | Varchar(20) | `BUCLE` / `NO BUCLE` |
| 7 | **UDM** | `m.unidad_medida` | Varchar(10) | `UN` / `METRO` / `JUEGO` |
| 8 | **ACCIÓN** | `openModalRegMaterial` | HTML Button | Botón **Editar** (Lápiz) para modificar costos o UDM |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Registro/Edición Material** | `#modalRegMaterial` | Registro / Edición | Formulario con Código, Descripción, Costo, Tipo Bucle/No Bucle y UDM |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `153` (`Materiales`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Código Material Duplicado | El código SAP ya se encuentra registrado en el catálogo | Modificar el código o editar el insumo existente |
| **`MSG-003`** | Sin Permiso DB 153 | Intento de acceso sin Permiso `153` de Materiales | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Módulo de Ajuste y Liquidación** | Integración Interna BD | Foreign Key `codigo_material` | Valorización monetaria de insumos en liquidaciones de obra y devoluciones |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.materialSap.updated.v1` | Notificar a SAP MM la actualización de costos unitarios y catálogo maestro |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM material` | Carga del catálogo de materiales y unidades de medida |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `153` y scopes JWT (`fija:maintenance:manage`) en `mantMaterial`. |
| **`RN-GLO-002`** | Trazabilidad de Costos en Ajustes | Todo cambio en el costo unitario de un material genera un log inmutable de auditoría para no alterar liquidaciones retroactivas. |
| **`RN-FIJ-001`** | Conciliación de Materiales con SAP MM | Todo material consumido o liquidado en un Itemplan DEBE coincidir con un Código SAP activo y tener asignada una UDM homologada. |
