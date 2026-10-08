---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Proveedores"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "Proveedores"
controller: "controllers/cf_proveedores/C_proveedores.php"
view: "views/vf_proveedores/v_proveedores.php"
model: "models/mf_proveedores/m_proveedores.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_PROVEEDORES"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 430
fg_modulo: 3
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_PROVEEDORES"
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


# Flujo Oficial de Mantenimiento de Proveedores Gubernamentales (`Proveedores`)

> **Identificador del Flujo:** `FL-FIJ-RT-PROVEEDORES`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `Proveedores` (`cf_proveedores/c_proveedores.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para **Proveedores Gubernamentales y Entidades Licenciadoras (`Proveedores`)** en Red Fija. Este catálogo registra a los Gobiernos Regionales, Municipalidades, UGELs, Redes de Salud y Entidades Públicas emisoras de licencias (identificados por su RUC institucional), vinculando su jurisdicción geográfica por Departamento, Provincia y Distrito. Su propósito principal es **sustentar los comprobantes de pago de aranceles y validar el Reembolso de Tasas Municipales** abonadas por las Empresas Colaboradoras (EECC) o la empresa durante la tramitación de permisos de obra.

### 1.2 Alcance
Catalogación de Entidades Estatales y Municipalidades por RUC, asignación geográfica de departamento/provincia/distrito, edición de datos de contacto institucional y sustento para el módulo transaccional de **Reembolsos de Licencias (`v_reembolso`)**.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Licencias / Finanzas | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Proveedores Gubernamentales (`Proveedores`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Validación de RUC para Reembolso de Licencia Municipal | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor Licencias / Administrador** | `ADMINISTRADOR` / `DESPLIEGUE_SOPORTE` (Permiso `430`) | `fija:maintenance:manage` | Administrar catálogo de proveedores gubernamentales, crear registros RUC y asignar ubicaciones |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar RUC oficial de la municipalidad/entidad para sustentar expediente de reembolso |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar consistencia de RUCs estatales en solicitudes de reembolso de tasas |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de comprobantes con el módulo de rendición de reembolso |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento de Proveedores Gubernamentales"]
        st_start(["🟢 Inicio: Acceso a Consola de Proveedores"]) --> act_filters["📋 Definir Filtros por Departamento, Provincia y Distrito"]
        act_filters --> act_action["🖱️ Ejecutar Búsqueda de Entidades Gubernamentales (#btnBuscar)"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 430"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 430?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Registros desde Tabla proveedores<br>Obtener RUC, Nombre Entidad Estatal, Departamento, Provincia y Distrito"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Entidades Gubernamentales Registradas?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Entidades Licenciadoras (#contentTable)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Proveedores para la Ubicación Seleccionada"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Crear Nueva Entidad Gubernamental o Editar RUC/Ubicación"]
        act_manage --> act_modal_reg["📝 Formular Alta de Entidad Gubernamental (#modalNuevoProveedor)"]
        act_manage --> act_modal_edit["✏️ Modificar RUC o Jurisdicción (#modalProveedor)"]
    end

    subgraph sub_output ["3. Persistencia y Vinculación con Reembolsos"]
        act_modal_reg --> act_save["💾 Guardar Registro de Entidad Estatal en Base de Datos"]
        act_modal_edit --> act_save
        act_save --> act_reembolso["🔗 Habilitar RUC Estatal para Reembolso de Tasas Municipales"]
        act_reembolso --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Proveedores Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Licencias / Administrador
    participant UI as Consola Web Mantenimiento Proveedores
    participant Backend as Controlador Backend de Proveedores
    participant Modelo as Modelo de Proveedores y Ubicación
    participant DB as Base de Datos (proveedores)

    Gestor->>UI: 1. Accede a Consola Proveedores Gubernamentales (Proveedores)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz de filtros
    Backend->>Backend: 3. Evalúa Permiso RBAC 430 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con selectores de Departamento, Provincia y Distrito
    Gestor->>UI: 5. Selecciona jurisdicción y presiona Buscar (#btnBuscar)
    UI->>Backend: 6. Transmite parámetros de ubicación (POST /proveedores/list)
    Backend->>Modelo: 7. Consultar catálogo de entidades estatales
    Modelo->>DB: 8. Consultar RUC, Nombre, Departamento, Provincia y Distrito
    DB-->>Modelo: 9. Retorna registros de municipalidades y gobiernos regionales
    Modelo-->>Backend: 10. Retorna lista de proveedores gubernamentales
    Backend-->>UI: 11. Renderiza grilla HTML en tabla (#contentTable)
    
    Gestor->>UI: 12. Registra nueva entidad estatal licenciadora (#modalNuevoProveedor)
    UI->>Backend: 13. Transmite RUC, Nombre Razón Social y ubicación geográfica
    Backend->>Modelo: 14. Registrar nueva entidad pública licenciadora
    Modelo->>DB: 15. Persistir datos en tabla proveedores
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna id_proveedor generado
    Backend-->>UI: 18. Actualiza grilla y habilita RUC para módulo de reembolso
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modalCantValorPorcentual` | Componente Modal | `VENTANA CANTVALORPORCENTUAL` | Permite gestionar la operación y captura de datos de CANTVALORPORCENTUAL. |
| Ventana Modal `#modalAlertaEliminar` | Componente Modal | `VENTANA ALERTAELIMINAR` | Permite gestionar la operación y captura de datos de ALERTAELIMINAR. |
| Ventana Modal `#modalDistrito` | Componente Modal | `VENTANA DISTRITO` | Permite gestionar la operación y captura de datos de DISTRITO. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Select Departamentos** | `#selectDepartamento` / `POST /list/provincias` | Dropdown Select2 | Filtrar entidades por departamento geográfico |
| **Select Provincias** | `#selectProvincia` / `POST /list/distritos` | Dropdown Select2 | Filtrar entidades por provincia correspondiente |
| **Select Distrito** | `#selectDistrito` | Dropdown Select2 | Filtrar el catálogo por distrito de la municipalidad/entidad |
| **Input Buscar Registros** | `.inputSearchGlobal` | Campo Búsqueda | Filtrado en tiempo real por RUC o Razón Social Institucional |
| **Boton Buscar** | `#btnBuscar` / `POST /proveedores/list` | Botón Primario | Ejecutar la búsqueda de proveedores según los filtros de ubicación |
| **Boton Nuevo Proveedor** | `#btnNuevo` / `showModalNuevoProveedor` | Botón Acción Header | Abrir modal de alta de nueva Entidad Gubernamental con RUC |

### 3.2 Campos y Columnas de la Grilla de Proveedores (`#contentTable`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`proveedores p`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **RUC** | `p.ruc` | Varchar(11) (PK) | `20397775683` / `20170137346` |
| 2 | **NOMBRE** | `p.razon_social` | Varchar(150) | `GOBIERNO REGIONAL DE LIMA - RED DE SALUD DE HUAROCHIRI` |
| 3 | **DEPARTAMENTO** | `dep.departamentoDesc` | Varchar(50) | `La Libertad` / `Lima` / `Loreto` |
| 4 | **PROVINCIA** | `prov.provinciaDesc` | Varchar(50) | `Barranca` / `Huarochiri` / `Yauyos` |
| 5 | **DISTRITO** | `dist.distritoDesc` | Varchar(50) | `Ricardo Palma` / `Bolivar` / `Iquitos` |
| 6 | **ACCION** | `openModalProveedor` | HTML Button | Botón **Editar** para modificar RUC, denominación o distrito |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta Nuevo Proveedor** | `#modalNuevoProveedor` | Registro de Entidad | Formulario para registrar RUC (11 dígitos), Nombre Razón Social y Ubicación |
| **Modal Edición Proveedor** | `#modalProveedor` | Edición de Entidad | Formulario para actualizar datos o jurisdicción de la entidad estatal |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `430` (`Mantenimiento de proveedores`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | RUC Inválido o Duplicado | El RUC no posee 11 dígitos o ya se encuentra registrado | Verificar el RUC oficial en el padrón SUNAT |
| **`MSG-003`** | Sin Permiso DB 430 | Intento de acceso sin Permiso `430` de Mantenimiento de Proveedores | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Módulo de Reembolso (`v_reembolso`)** | Integración Interna BD | Foreign Key `ruc` / `id_proveedor` | Sustentar el pago de tasas municipales y procesar el reembolso a las EECC |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.proveedorGubernamental.updated.v1` | Notificar a los módulos financieros el catálogo actualizado de RUCs de licencias |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL con JOIN | `SELECT proveedores JOIN departamento JOIN provincia JOIN distrito` | Carga de grilla de entidades gubernamentales y municipios licenciadores |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `430` y scopes JWT (`fija:maintenance:manage`) en `Proveedores`. |
| **`RN-GLO-002`** | Trazabilidad de RUC para Reembolso | Todo comprobante de pago de licencias cargado en el sistema DEBE coincidir con un RUC de Proveedor Gubernamental registrado. |
| **`RN-FIJ-001`** | Validación SUNAT de RUC Estatal | El RUC de la Entidad Gubernamental o Municipio DEBE iniciar con `20` y contar con 11 dígitos numéricos válidos. |

