---
title: "Flujo Operativo de Mantenimiento de Entidad Licencias"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "mantEntidad"
controller: "controllers/cf_mantenimiento/C_bandeja_entidad.php"
view: "views/vf_mantenimiento/v_bandeja_entidad.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_ENTIDAD_LICENCIAS"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 157
fg_modulo: 4
flow_id: "FL-FIJ-MANT-ENTIDAD_LICENCIAS"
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


# Flujo Oficial de Mantenimiento de Entidad de Licencias (`mantEntidad`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENTIDAD`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `mantEntidad` (`cf_fija/C_mantEntidad.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para las **Entidades de Licencias Municipales y Estatales (`mantEntidad`)** en Red Fija. Esta capacidad gestiona el catálogo oficial de municipalidades distritales/provinciales, ministerios (MTC), entidades reguladoras (ANA, PROVIAS) y empresas de servicios públicos que emiten licencias de construcción, permisos de interferencia de vías y autorizaciones de uso de suelo para el despliegue de infraestructura de telecomunicaciones.

### 1.2 Alcance
Configuración, actualización de plazos SLA de tramitación municipal, habilitación geográfica por departamento/provincia/distrito y bajas lógicas de Entidades de Licencias. Garantiza la integridad referencial para los módulos de gestión de licencias de obra de Red Fija y la valorización de aranceles municipales.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Licencias / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento Entidad de Licencias (`mantEntidad`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Actualización de Tiempos SLA y Aranceles | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor Licencias / Administrador** | `ID: 92 - GESTOR DE OBRA` / `ADMINISTRADOR` (Permiso `157`) | `fija:maintenance:manage` | Administrar catálogo maestro de entidades, crear municipios y configurar SLA |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar entidades vigentes y plazos de emisión de licencias |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar traza de cambios y variaciones en tiempos SLA municipales |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de licencias con el módulo transaccional |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Entidad de Licencias"]
        st_start(["🟢 Inicio: Acceso a Consola Entidad de Licencias"]) --> act_filters["📋 Definir Filtros por Departamento, Provincia y Nombre Entidad"]
        act_filters --> act_action["🖱️ Ejecutar Búsqueda de Entidades Municipales (#btnBuscarEntidad)"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 157"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 157?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Entidades desde Tabla entidad JOIN departamento<br>Obtener Nombre Municipalidad, Ubicación Geográfica, SLA y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Entidades Municipales Registradas?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla de Entidades de Licencias (#contTablaEntidad)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Entidades Encontradas para la Ubicación"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Registrar Entidad o Editar SLA Municipal"]
        act_manage --> act_modal["📝 Formular Alta o Edición de Entidad Licenciadora (#modalRegEntidad)"]
    end

    subgraph sub_output ["3. Persistencia y Cierre Operativo"]
        act_modal --> act_save["💾 Guardar Registro de Entidad en Almacenamiento"]
        act_save --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Entidad Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Licencias / Administrador
    participant UI as Consola Web Entidad de Licencias
    participant Backend as Controlador Backend de Entidades
    participant Modelo as Modelo de Entidades de Licencia
    participant DB as Base de Datos (entidad JOIN departamento)

    Gestor->>UI: 1. Accede a Consola Entidad de Licencias (mantEntidad)
    UI->>Backend: 2. Petición GET para cargar interfaz y combos de ubicación
    Backend->>Backend: 3. Evalúa Permiso RBAC 157 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con filtros geográficos
    Gestor->>UI: 5. Selecciona Departamento/Provincia y presiona Buscar
    UI->>Backend: 6. Consulta entidades de la jurisdicción seleccionada
    Backend->>Modelo: 7. Ejecutar consulta de entidades municipales
    Modelo->>DB: 8. Consultar entidades, ubicación geográfica y plazos SLA
    DB-->>Modelo: 9. Retorna registros con descripción y estado activo
    Modelo-->>Backend: 10. Retorna lista de entidades de licencias
    Backend-->>UI: 11. Renderiza grilla HTML en tabla (#tblEntidad)
    
    Gestor->>UI: 12. Modifica plazo SLA o crea nueva entidad municipal (#modalRegEntidad)
    UI->>Backend: 13. Guarda cambios de entidad municipal
    Backend->>Modelo: 14. Registrar o actualizar parámetros en catálogo
    Modelo->>DB: 15. Persistir transacción en tabla entidad
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna estado actualizado de la entidad
    Backend-->>UI: 18. Actualiza grilla y despliega notificación de éxito
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#contGuardar` | Componente Modal | `VENTANA CONTGUARDAR` | Permite gestionar la operación y captura de datos de CONTGUARDAR. |
| Ventana Modal `#content` | Componente Modal | `VENTANA CONTENT` | Permite gestionar la operación y captura de datos de CONTENT. |
| Ventana Modal `#abrirModalAlertValida` | Componente Modal | `VENTANA ABRIRMODALALERTVALIDA` | Permite gestionar la operación y captura de datos de ABRIRMODALALERTVALIDA. |
| Ventana Modal `#contEdit` | Componente Modal | `VENTANA CONTEDIT` | Permite gestionar la operación y captura de datos de CONTEDIT. |
| Ventana Modal `#modalEditEntidad` | Componente Modal | `VENTANA EDITENTIDAD` | Permite gestionar la operación y captura de datos de EDITENTIDAD. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Nombre Entidad** | `#inputNombreEntidad` | Campo Texto | Filtrar entidades por nombre o municipalidad distrital/provincial |
| **Select Departamento** | `#selectDepartamentoEntidad` | Dropdown Select2 | Filtrar el catálogo por Departamento geográfico |
| **Boton Buscar Entidad** | `#btnBuscarEntidad` / `onClick` | Botón Primario | Disparar la consulta de entidades según los filtros aplicados |
| **Contenedor Tabla Grilla** | `#contTablaEntidad` / `#tblEntidad` | DataTable Dinámico | Desplegar la grilla principal con las 9 columnas de entidades de licencias |
| **Boton Registrar Entidad** | `.openModalEntidad` / `onClick` | Botón Acción Header | Abrir el modal de alta o edición de entidad licenciadora y tiempos SLA |

### 3.2 Campos y Columnas de la Grilla de Entidades (`#tblEntidad`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`entidad e`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **ID ENTIDAD** | `e.idEntidad` | Int (PK) | `104` |
| 2 | **ENTIDAD / MUNICIPALIDAD** | `e.entidadDesc` | Varchar(100) | `MUNICIPALIDAD DISTRITAL DE MIRAFLORES` |
| 3 | **DEPARTAMENTO** | `dep.departamentoDesc` | Varchar(50) | `LIMA` |
| 4 | **PROVINCIA** | `prov.provinciaDesc` | Varchar(50) | `LIMA` |
| 5 | **DISTRITO** | `dist.distritoDesc` | Varchar(50) | `MIRAFLORES` |
| 6 | **DÍAS SLA TRÁMITE** | `e.dias_sla` | Int | `30 Días Útiles` |
| 7 | **ESTADO** | `desc_estado` | Varchar(20) | `ACTIVO` (estado = 1) / `INACTIVO` (estado = 0) |
| 8 | **FECHA REGISTRO** | `e.fecha_registro` | Datetime | `2024-03-15 10:30:00` |
| 9 | **ACCIONES** | `btnAcciones` | HTML Buttons | Botones para editar entidad, actualizar SLA o cambiar estado |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta/Edición Entidad** | `#modalRegEntidad` | Registro / Edición | Formulario para ingresar Nombre, Ubicación Geográfica y Días SLA |
| **Alerta Sin Entidades** | `#alertSinEntidades` | Notificación | Informa que no existen entidades registradas para la ubicación seleccionada |
| **Alerta Permiso Insuficiente** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `157` (`Entidad de Licencias`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la consulta | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Entidad Duplicada | La municipalidad o entidad ya se encuentra registrada | Modificar el registro existente |
| **`MSG-003`** | Sin Permiso DB 157 | Intento de acceso sin Permiso `157` de Entidad de Licencias | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.entidadLicencia.updated.v1` | Notificar a módulos de gestión de licencias la actualización de SLA municipal |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL con JOIN | `SELECT entidad JOIN departamento` | Carga del catálogo maestro de entidades y municipios licenciadores |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `157` y scopes JWT (`fija:maintenance:manage`) en `mantEntidad`. |
| **`RN-GLO-002`** | Auditoría e Inmutabilidad de Trazabilidad | Todo cambio en los plazos SLA o altas de entidades genera un registro inmutable de auditoría. |
| **`RN-FIJ-001`** | Integridad Referencial de Licencias de Obra | Una licencia de obra no puede registrarse sin vincular una Entidad de Licencias válida en estado `ACTIVO`. |

