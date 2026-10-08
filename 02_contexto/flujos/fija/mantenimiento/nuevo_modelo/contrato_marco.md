---
title: "Flujo Operativo de Mantenimiento de Contrato Marco"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "getMantContratoMarco"
controller: "controllers/cf_pqt_mantenimiento/C_mant_contrato_marco.php"
view: "views/vf_pqt_mantenimiento/v_mant_contrato_marco.php"
model: "models/mf_pqt_mantenimiento/m_mant_contrato_marco.php"
rbac_permission: "ID_PERMISO_HIJO_CONTRATO_MARCO"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 434
fg_modulo: 4
flow_id: "FL-FIJ-MANT-CONTRATO_MARCO"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
participants:
  - sub_gestor
  - sub_eecc
  - sub_quiebres
  - sub_orquestador
---


# Flujo Oficial de Contrato Marco (`getMantContratoMarco`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETMANTCONTRATOMARCO`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `getMantContratoMarco` (`cf_pqt_mantenimiento/c_mant_contrato_marco.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para los **Contratos Marco (`getMantContratoMarco`)** en Red Fija. Este módulo gestiona los acuerdos marco vigentes entre Telefónica y las Empresas Colaboradoras (EECC), vinculando las condiciones contractuales, vigencias temporales, tipos de moneda, proveedores adjudicados y el catálogo de productos/servicios amparados por cada contrato marco.

### 1.2 Alcance y Política Restrictiva de Acceso (RBAC)
Gestión de altas, modificaciones, vinculación de productos y bajas lógicas de Contratos Marco en la base de datos PostgreSQL/Aurora.  
> **⚠️ Control Estricto de Seguridad (Permiso DB 434):** Este módulo está restringido exclusivamente a perfiles administradores y de soporte técnico (`ADMINISTRADOR`, `SOPORTE`, `TI_SOPORTE`). Los usuarios operativos estándar (como Gestores de Obra o Jefes EECC habituales) **no poseen acceso directo** a menos que se les otorgue explícitamente el Permiso DB `434`, recibiendo un bloqueo `MSG-GLO-003` en caso de intento no autorizado.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Administrador / TI Soporte | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento Contrato Marco (`getMantContratoMarco`) | **I** (Informed) | **I** (Informed) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Asignación de Productos y Vigencias a EECC | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Soporte TI** | `ADMINISTRADOR` / `TI_SOPORTE` (Permiso `434`) | `fija:maintenance:manage` | Administrar catálogo maestro de Contratos Marco, crear contratos y asociar productos |
| **Soporte Operativo** | `SOPORTE` (Permiso `434`) | `fija:maintenance:view` | Consultar vigencias contractuales y verificar catálogo de EECC |
| **Gestor de Obra / EECC** | `ID: 92 - GESTOR DE OBRA` / `ID: 91 - JEFE EECC` | `fija:core:view` | Acceso denegado salvo concesión explícita del permiso de soporte |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización automatizada de contratos marco con SAP y BSS |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Contrato Marco"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento Contrato Marco"]) --> act_filters["📋 Filtrar Contratos por Empresa Colaboradora (#cmbEmpresaColab)"]
        act_filters --> act_action["🖱️ Ejecutar Búsqueda de Contratos Marco (#btnBuscar)"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 434"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 434?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Contratos desde Tabla contrato JOIN empresacolab<br>Obtener Número, Nombre, Proveedor, Moneda, Vigencia y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Contratos Marco Registrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla de Contratos Marco (#table-cm)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Contratos para la EECC Seleccionada"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Crear Contrato, Editar o Gestionar Productos"]
        act_manage --> act_modal_reg["📝 Registrar / Modificar Datos del Contrato (#modalRegistrarCM)"]
        act_manage --> act_modal_prod["📦 Vincular / Desvincular Productos Contractuales (#modalProductosCM)"]
    end

    subgraph sub_output ["3. Persistencia y Cierre Operativo"]
        act_modal_reg --> act_save["💾 Actualizar Registro en Base de Datos"]
        act_modal_prod --> act_save
        act_save --> act_refresh["🔄 Actualizar Tabla Grilla y Alerta de Éxito"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Contrato Marco Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte TI (Permiso 434)
    participant UI as Consola Web de Contrato Marco
    participant Backend as Controlador Backend de Contrato Marco
    participant Modelo as Modelo de Contrato Marco
    participant DB as Base de Datos (contrato JOIN empresacolab)

    Admin->>UI: 1. Accede al Módulo Contrato Marco (getMantContratoMarco)
    UI->>Backend: 2. Petición GET para cargar consola y selectores de EECC
    Backend->>Backend: 3. Evalúa Permiso RBAC 434 (Acceso exclusivo Soporte/Admin)
    
    alt Permiso 434 Autorizado
        Backend-->>UI: 4a. Retorna consola cargada con lista de EECC y tabla inicial
        Admin->>UI: 5a. Selecciona EECC en selector (#cmbEmpresaColab) y presiona Buscar
        UI->>Backend: 6a. Consulta contratos marco de la EECC
        Backend->>Modelo: 7a. Ejecutar consulta de contratos activos e inactivos
        Modelo->>DB: 8a. Consultar contratos y nombres de Empresa Colaboradora
        DB-->>Modelo: 9a. Retorna registros con fechas formateadas y estado
        Modelo-->>Backend: 10a. Retorna lista de contratos marco
        Backend-->>UI: 11a. Renderiza grilla HTML en tabla (#table-cm)
        
        Admin->>UI: 12a. Abre modal para vincular productos al contrato (#modalProductosCM)
        UI->>Backend: 13a. Guarda asociación de producto contractual
        Backend->>Modelo: 14a. Registrar relación contrato-producto en base de datos
        Modelo->>DB: 15a. Persistir cambios en almacenamiento
        DB-->>Modelo: 16a. Confirmación de almacenamiento exitosa
        Modelo-->>Backend: 17a. Retorna estado actualizado
        Backend-->>UI: 18a. Despliega confirmación de actualización exitosa
    else Sin Permiso 434
        Backend-->>UI: 4b. Retorna informe de acceso denegado (MSG-GLO-003)
        UI-->>Admin: 5b. Muestra mensaje de alerta por falta de privilegios
    end
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modalContratoMarco` | Componente Modal | `VENTANA CONTRATOMARCO` | Permite gestionar la operación y captura de datos de CONTRATOMARCO. |
| Ventana Modal `#modalLogContratoMarco` | Componente Modal | `VENTANA LOGCONTRATOMARCO` | Permite gestionar la operación y captura de datos de LOGCONTRATOMARCO. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Select Empresa Colaboradora** | `#cmbEmpresaColab` | Dropdown Select2 | Filtrar el catálogo de Contratos Marco por la EECC adjudicada |
| **Boton Buscar Contratos** | `#btnBuscar` / `onClick` | Botón Primario | Ejecutar la consulta de Contratos Marco según la EECC seleccionada |
| **Tabla Grilla de Contratos** | `#contTabla` / `#table-cm` | DataTable Dinámico | Desplegar la grilla principal con las 10 columnas de información contractual |
| **Boton Registrar Contrato** | `.openModalCM` / `onClick` | Botón Acción Header | Desplegar el modal de alta/edición de datos maestros del Contrato Marco |
| **Boton Gestionar Productos** | `.openModalProducto` / `onClick` | Botón Acción Fila | Abrir el modal de administración de productos y servicios amparados por el contrato |

### 3.2 Campos y Columnas de la Grilla de Contratos Marco (`#table-cm`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`contrato cm`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **CONTRATO MARCO** | `cm.codigo_contrato` | Varchar(45) | `CM-2024-SUR-001` |
| 2 | **NOMBRE CONTRATO** | `cm.nombre_contrato` | Varchar(100) | `Contrato Marco Mantenimiento Red Fija Zonal Sur` |
| 3 | **DESCRIPCION** | `cm.descripcion` | Text | `Mantenimiento preventivo y correctivo de planta externa` |
| 4 | **PROVEEDOR** | `ec.empresaColabDesc` | Varchar(100) | `CAM PERU S.A.` (Vía JOIN con `empresacolab`) |
| 5 | **TIPO MONEDA** | `cm.tipo_moneda` | Varchar(10) | `PEN` / `USD` |
| 6 | **VIGENCIA** | `cm.dias_vigencia` | Int | `365 Días` |
| 7 | **FEC. INICIO** | `DATE(cm.fecha_inicio)` | Date | `2024-01-01` |
| 8 | **FEC. TERMINO** | `DATE(cm.fecha_termino)` | Date | `2026-12-31` |
| 9 | **ESTADO** | `desc_estado` | Varchar(20) | `ACTIVO` (estado = 1) / `INACTIVO` (estado = 0) |
| 10 | **FEC. REGISTRO** | `cm.fecha_registro` | Datetime | `2024-01-01 08:00:00` |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta/Edición Contrato** | `#modalRegistrarCM` | Registro / Edición | Formulario para ingresar Código, Nombre, EECC, Moneda y Rango de Fechas |
| **Modal Productos del Contrato** | `#modalProductosCM` | Gestión de Productos | Lista de productos/servicios vinculados con opción de asociar nuevos o eliminar |
| **Alerta Permiso Insuficiente** | `#alertAccesoRestringido` | Restricción RBAC | Muestra mensaje de denegación cuando el usuario no cuenta con Permiso DB `434` |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Contrato Duplicado | El código de contrato marco ya se encuentra registrado | Modificar el identificador de contrato o editar el existente |
| **`MSG-003`** | Sin Permiso DB 434 | El usuario no posee perfil Administrador o TI Soporte | Solicitar habilitación de Permiso `434` al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.contratoMarco.updated.v1` | Notificar a SAP ERP y BSS la actualización de condiciones contractuales de EECC |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL con JOIN | `SELECT contrato JOIN empresacolab` | Carga de grilla de contratos marco y catálogo de productos vinculados |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC de Perfiles de Soporte | Verificación mandatoria de Permiso DB `434` y perfil de Administración/TI Soporte para acceder a `getMantContratoMarco`. |
| **`RN-GLO-002`** | Trazabilidad de Cambios Maestros | Todo cambio o baja de Contrato Marco genera un log inmutable de auditoría. |
| **`RN-FIJ-001`** | Vigencia Contractual Activa | Un Itemplan solo puede adjudicarse a una EECC que cuente con un Contrato Marco en estado `ACTIVO` y con fecha de término vigente. |

