---
title: "Flujo Operativo de Mantenimiento de Proyecto Subproyecto P"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "pqt_mproyecto"
controller: "controllers/cf_mantenimiento/C_proyecto.php"
view: "views/vf_mantenimiento/v_proyecto.php"
model: "models/mf_mantenimiento/m_proyecto.php"
rbac_permission: "ID_PERMISO_HIJO_PROYECTO_SUBPROYECTO_P"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 198
fg_modulo: 4
flow_id: "FL-FIJ-MANT-PROYECTO_SUBPROYECTO_P"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
participants:
  - sub_gestor
  - sub_eecc
  - sub_quiebres
  - sub_orquestador
---


# Flujo Maestro de Mantenimiento Proyecto - Subproyecto P (`pqt_mproyecto`)

> **Identificador del Flujo:** `FL-FIJ-MNT-NM-PROYSP`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `pqt_mproyecto` (`cf_pqt_mantenimiento/c_proyecto.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-002`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola maestra de administración para la **Estructura Organizacional de Proyectos, Subproyectos, Actividades Operativas y Firmas Digitales EECC (`pqt_mproyecto`)** en Red Fija. Esta consola gobierna la jerarquía madre de proyectos de infraestructura (ej. *5G_2026*, *ACCESO FIJO*, *ACCESO MOVIL*, *APAGADO DE COBRE*, *APAGADO DE LOCALES*), la asignación de tipos de central (*MDF*, *NODO*), las gerencias responsables, la catalogación de actividades por subproyecto y la parametrización de firmas digitales autorizadas por Empresa Colaboradora (EECC).

### 1.2 Alcance
El alcance abarca 3 pestañas principales de gestión integrada:
1. **Pestaña PROYECTO:** Alta y modificación de proyectos maestros, vinculación de gerencias responsables, tipo de central y subproyectos derivados.
2. **Pestaña ACTIVIDAD POR SUBPROYECTO:** Parametrización de actividades de obra y partidas de liquidación asociadas a cada subproyecto paquetizado.
3. **Pestaña FIRMA EECC:** Configuración de representantes legales y firmantes autorizados por EECC para validación de actas de despliegue, operación y calidad.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Calidad / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Proyectos y Subproyectos (`pqt_mproyecto`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Parametrización de Actividades por Subproyecto | **I** (Informed) | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) |
| Registro de Firmas Digitales EECC | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Gestor Calidad** | `ADMINISTRADOR` / `CALIDAD_JEFE` (Permiso `198`) | `fija:maintenance:manage` | Administrar catálogo de proyectos, vincular subproyectos, actividades y habilitar firmantes EECC |
| **Soporte Despliegue** | `DESPLIEGUE_SOPORTE` / `ADM CAP` | `fija:core:manage` | Configurar tipos de central, gerencias y estaciones paquetizadas por proyecto |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Registrar y mantener la nómina de usuarios firmantes autorizados por su contrata |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de jerarquías de proyecto con expedientes de obras |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Proyecto - Subproyecto"]
        st_start(["🟢 Inicio: Acceso a Consola Proyecto - Subproyecto P"]) --> act_tab["📋 Navegar por Pestañas: PROYECTO | ACTIVIDAD POR SUBPROYECTO | FIRMA EECC"]
        act_tab --> act_action["🖱️ Consultar Grilla de Proyectos y Gerencias Registradas"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 198"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 198?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Jerarquía desde Tabla proyecto y subproyecto<br>Obtener Proyecto, Tipo Central MDF/NODO, Tipo Label, Gerencia y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Selección de Pestaña Operativa?"}
        gw_result -->|Pestaña 1: PROYECTO| act_p1["📊 Desplegar Grilla de Proyectos (#contTablaProyecto)<br>Permitir Nuevo Proyecto o Mant. Subproyecto"]
        gw_result -->|Pestaña 2: ACTIVIDADES| act_p2["📝 Desplegar Grilla Actividades por Subproyecto (#contTablaSubProyectoActividad)"]
        gw_result -->|Pestaña 3: FIRMA EECC| act_p3["✍️ Desplegar Formulario de Firmas Digitales EECC (#contTablaFirmaEmpresaColab)"]
        
        act_p1 --> act_save_p1["💾 Persistir Alta o Edición de Proyecto / Subproyecto"]
        act_p2 --> act_save_p2["💾 Persistir Vinculación de Actividades de Obra"]
        act_p3 --> act_save_p3["💾 Guardar Configuración de Firmantes EECC (actualizarfirmaempresacolab)"]
    end

    subgraph sub_output ["3. Persistencia y Vinculación Estructural"]
        act_save_p1 --> act_refresh["🔄 Actualizar Consola y Confirmar Operación Exitosa"]
        act_save_p2 --> act_refresh
        act_save_p3 --> act_refresh
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Proyecto - Subproyecto Finalizado"])
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Administrador
    participant UI as Consola Web Proyecto-Subproyecto
    participant Backend as Controlador Backend de Proyectos
    participant Modelo as Modelo de Proyectos y Firmas
    participant DB as Base de Datos (proyecto/subproyecto/firma)

    Gestor->>UI: 1. Accede a Consola Mantenimiento Proyecto-Subproyecto (pqt_mproyecto)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 198 y token de sesión
    
    Backend-->>UI: 4. Retorna consola con pestañas PROYECTO, ACTIVIDADES y FIRMA EECC
    Gestor->>UI: 5. Selecciona Pestaña FIRMA EECC y hace clic en Agregar Firmante
    UI->>Backend: 6. Obtener formulario de configuración de firmas EECC (getdataformfirmaempresacolab)
    Backend->>Modelo: 7. Consultar contratas, usuarios y tipos de planta
    Modelo->>DB: 8. Consultar catálogo de contratas y usuarios habilitados
    DB-->>Modelo: 9. Retorna catálogo de firmantes
    Modelo-->>Backend: 10. Retorna lista de opciones
    Backend-->>UI: 11. Despliega modal de asignación de firmas (#modalAddFirmaEmpresaColab)
    
    Gestor->>UI: 12. Selecciona EECC, Usuario y marca checks (Despliegue, Operación, Calidad)
    UI->>Backend: 13. Transmite actualización de firmas (actualizarfirmaempresacolab)
    Backend->>Modelo: 14. Validar y actualizar registro de firmante EECC
    Modelo->>DB: 15. Persistir transacción en base de datos
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de guardado
    Backend-->>UI: 18. Actualiza grilla de firmas y muestra notificación de confirmación
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modalEditFase` | Componente Modal | `VENTANA EDITFASE` | Permite gestionar la operación y captura de datos de EDITFASE. |
| Ventana Modal `#modalAddActividad` | Componente Modal | `VENTANA ADDACTIVIDAD` | Permite gestionar la operación y captura de datos de ADDACTIVIDAD. |
| Ventana Modal `#modalEditActividad` | Componente Modal | `VENTANA EDITACTIVIDAD` | Permite gestionar la operación y captura de datos de EDITACTIVIDAD. |
| Ventana Modal `#modalEditProyecto` | Componente Modal | `VENTANA EDITPROYECTO` | Permite gestionar la operación y captura de datos de EDITPROYECTO. |
| Ventana Modal `#divInfoSubProyectoFases` | Componente Modal | `VENTANA DIVINFOSUBPROYECTOFASES` | Permite gestionar la operación y captura de datos de DIVINFOSUBPROYECTOFASES. |
| Ventana Modal `#modalAddSubProyecto` | Componente Modal | `VENTANA ADDSUBPROYECTO` | Permite gestionar la operación y captura de datos de ADDSUBPROYECTO. |
| Ventana Modal `#modalInfoSubproyectosPorProyecto` | Componente Modal | `VENTANA INFOSUBPROYECTOSPORPROYECTO` | Permite gestionar la operación y captura de datos de INFOSUBPROYECTOSPORPROYECTO. |
| Ventana Modal `#modalDetallePlan` | Componente Modal | `VENTANA DETALLEPLAN` | Permite gestionar la operación y captura de datos de DETALLEPLAN. |
| Ventana Modal `#modalEditSubProyecto` | Componente Modal | `VENTANA EDITSUBPROYECTO` | Permite gestionar la operación y captura de datos de EDITSUBPROYECTO. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Pestañas Principales Header** | `#panelPro, #panelSubProActividad, #panelFirmaEmpresaColab` | Tab Navigation | Alternar entre las consolas de Proyecto, Actividades y Firmas EECC |
| **Botón Nuevo Proyecto** | `#btnNuevoProyecto` / `addNewProyecto` | Botón Acción Header | Abrir modal para registrar un nuevo Proyecto Maestro |
| **Link Mant. Subproyecto** | `#btnMantSubProyecto` / `addNewSubProyecto` | Enlace Acción Header | Abrir consola para registrar y configurar subproyectos |
| **Select Subproyecto Actividad** | `#selectSubProyecto` | Dropdown Select | Seleccionar el subproyecto para gestionar sus actividades de obra |
| **Botón Agregar Firma EECC** | `#btnAddFirmaEECC` / `openAddFirmaEmpresaColab` | Botón Acción Header | Abrir modal de asignación de firmantes autorizados por contrata |

### 3.2 Campos y Columnas de la Grilla de Proyectos (`#contTablaProyecto`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`proyecto p`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **PROYECTO** | `p.proyectoDesc` | Varchar(100) (PK) | `5G_2026` / `ACCESO FIJO` / `APAGADO DE COBRE` |
| 2 | **TIPO CENTRAL** | `tc.tipoCentralDesc` | Varchar(30) | `MDF` / `NODO` |
| 3 | **TIPO LABEL** | `tl.tipoLabelDesc` | Varchar(30) | `CENTRAL` |
| 4 | **GERENCIA** | `g.gerenciaDesc` | Varchar(150) | `GERENCIA DE DESPLIEGUE, MODERNIZACIÓN Y REPLIEGUES DE REDES` |
| 5 | **ESTADO** | `desc_estado` | Varchar(20) | `ACTIVO` (1) / `INACTIVO` (0) |
| 6 | **ACCION** | `idProyecto` | HTML Buttons | Botones **Editar** (lápiz) y **Detalle/Estaciones** (lupa) |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta/Edición Proyecto** | `#modalAddProyecto` | Registro de Proyecto | Formulario de Nombre de Proyecto, Tipo Central, Label y Gerencia |
| **Modal Asignación Firmas EECC** | `#modalAddFirmaEmpresaColab` | Configuración Firmante | Formulario con EECC, Usuario, Tipo Planta y Checks Despliegue/Operación/Calidad |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `198` (`Proyecto - Sub Proyecto P`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la configuración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Proyecto Duplicado | La denominación del proyecto maestro ya existe en el catálogo | Modificar el nombre del proyecto o editar el registro existente |
| **`MSG-003`** | Sin Permiso DB 198 | Intento de acceso sin Permiso `198` de Proyecto - Subproyecto P | Solicitar asignación de perfil autorizado al administrador |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Módulo de Registro de Obras (Itemplans)** | Integración Interna BD | Foreign Key `idSubProyecto` | Proporcionar la estructura validada de proyectos y subproyectos para la apertura de obras |
| **Módulo de Firmas Digitales y Actas** | Consulta Directa DB | Query `firma_empresa_colab` | Validar la autorización de usuarios EECC al firmar actas de devolución o recepción |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.proyectoSubproyecto.updated.v1` | Notificar a sistemas contables y de inventario las variaciones en proyectos |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `198` y scopes JWT (`fija:maintenance:manage`) en `pqt_mproyecto`. |
| **`RN-GLO-002`** | Inmutabilidad de Proyectos con Obras Activas | No se permite la inhabilitación de proyectos o subproyectos que tengan Itemplans en ejecución. |
| **`RN-FIJ-001`** | Validación de Firmantes Autorizados EECC | Toda firma digital en actas de obra DEBE corresponder a un usuario registrado activamente en `FIRMA EECC`. |
| **`RN-FIJ-002`** | Jerarquía Obligatoria Proyecto ➔ Subproyecto | Todo subproyecto DEBE pertenecer a un proyecto madre y definir su estación o fase aplicable. |

