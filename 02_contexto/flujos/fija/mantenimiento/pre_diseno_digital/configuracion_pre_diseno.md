---
title: "Flujo Operativo de Mantenimiento de Configuracion Pre Diseno"
domain: "fija"
subdomain: "mantenimiento/pre_diseno_digital"
route: "getPreDisenoDigitalMantenimiento"
controller: "controllers/cf_pre_diseno_digital/C_pre_diseno_mantenimiento.php"
view: "views/vf_pre_diseno_digital/v_pre_diseno_mantenimiento.php"
model: "models/mf_pre_diseno_digital/m_pre_diseno_mantenimiento.php"
rbac_permission: "ID_PERMISO_HIJO_CONFIGURACION_PRE_DISENO"
parent_flow: "02_contexto/flujos/fija/mantenimiento/pre_diseno_digital.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 376
fg_modulo: 4
flow_id: "FL-FIJ-MANT-CONFIGURACION_PRE_DISENO"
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


# Flujo Oficial de Configuración Pre-diseño Digital (`getPreDisenoDigitalMantenimiento`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETPREDISENODIGITALMANTENIMIENTO`  
> **Flujo Padre:** `FL-FIJ-PADRE-375` (`Pre-Diseño Digital`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `getPreDisenoDigitalMantenimiento` (`cf_pre_diseno_digital/c_pre_diseno_mantenimiento.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-002`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para la **Matriz de Políticas de Pre-diseño Digital y Motor de Cotización Automática SISEGO (`getPreDisenoDigitalMantenimiento`)** en Red Fija. Este módulo define las reglas operativas, ponderaciones y cantidades de corte (*TIENE O USA POSTES EXISTENTES*, *CANALIZACIONES EXISTENTES*, *CRUZA CON VIAS METROPOLITANAS*, *DISTRITOS RESTRICTIVOS CABLE AÉREO*, *ÁREAS NATURALES PROTEGIDAS SERNANP*, *RESTOS ARQUEOLÓGICOS*) que utiliza el motor inteligente para calcular automáticamente presupuestos y viabilidad técnica de solicitudes de clientes B2B / SISEGO.

### 1.2 Alcance
Catalogación de políticas de licencias y obra civil por proyecto (*SISEGOS*), configuración de escenarios de factibilidad, asignación de umbrales y ponderaciones (`cantidad`), edición de reglas de cálculo automático y sincronización con el motor de cotización B2B.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Analista Pre-diseño / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Configuración de Políticas de Pre-diseño Digital (`getPreDisenoDigitalMantenimiento`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Evaluación de Cotización Automática SISEGO | **I** (Informed) | **A** (Accountable) | **C** (Consulted) | **R** (Responsible) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Analista Pre-diseño** | `ADMINISTRADOR` / `TI_SOPORTE` (Permiso `376`) | `fija:maintenance:manage` | Administrar el catálogo de políticas de pre-diseño, modificar ponderaciones y agregar reglas |
| **Gestor de Obra / Supervisor** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Consultar las políticas vigentes y verificar los umbrales de cotización para SISEGO |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar requerimientos de licencias derivados de la matriz de pre-diseño |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Ejecución asíncrona de reglas del motor de cotización automática SISEGO |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Pre-diseño Digital"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento Pre-diseño Digital"]) --> act_filters["📋 Filtrar Políticas por Proyecto (SISEGOS)"]
        act_filters --> act_action["🖱️ Consultar Grilla de Políticas y Ponderaciones"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 376"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 376?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Matriz desde Tabla pre_diseno_matriz_licencia<br>Obtener Política, Proyecto SISEGOS, Escenario y Ponderación"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Políticas Configuradas?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla de Políticas y Cantidades (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Políticas Encontradas"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Agregar Política o Editar Ponderación"]
        act_manage --> act_modal_reg["📝 Formular Alta de Nueva Política (#modalRegistrarPolitica)"]
        act_manage --> act_modal_edit["✏️ Modificar Ponderación / Umbral de Cotización (#modalEditPolitica)"]
    end

    subgraph sub_output ["3. Persistencia y Alimentación del Motor de Cotización"]
        act_modal_reg --> act_save["💾 Guardar Modificación en Base de Datos"]
        act_modal_edit --> act_save
        act_save --> act_motor["🔗 Actualizar Parámetros del Motor de Cotización Automática SISEGO"]
        act_motor --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Pre-diseño Digital Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista de Pre-diseño / Administrador
    participant UI as Consola Web Mantenimiento Pre-diseño
    participant Backend as Controlador Backend de Pre-diseño
    participant Modelo as Modelo Matriz Licencias
    participant DB as Base de Datos (pre_diseno_matriz_licencia)

    Analista->>UI: 1. Accede a Mantenimiento Pre-diseño Digital (getPreDisenoDigitalMantenimiento)
    UI->>Backend: 2. Petición GET para cargar la consola principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 376 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con la grilla de políticas SISEGO
    Analista->>UI: 5. Selecciona filtro de Proyecto (SISEGOS) o hace clic en Editar en una regla
    UI->>Backend: 6. Obtener datos de la regla y ponderación seleccionada
    Backend->>Modelo: 7. Consultar política por identificador y escenario
    Modelo->>DB: 8. Obtener registro de política, escenario y cantidad
    DB-->>Modelo: 9. Retorna entidad de matriz de licencia
    Modelo-->>Backend: 10. Retorna conjunto de datos
    Backend-->>UI: 11. Despliega modal de edición de ponderación (#modalEditPolitica)
    
    Analista->>UI: 12. Modifica el valor de Ponderación / Cantidad y confirma
    UI->>Backend: 13. Transmite actualización de parámetro de cotización
    Backend->>Modelo: 14. Actualizar umbral en la matriz de licencias
    Modelo->>DB: 15. Persistir transacción en base de datos
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de guardado
    Backend-->>UI: 18. Actualiza grilla de políticas y notifica actualización al motor SISEGO
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Select Proyecto Filtro** | `#cmbProyectoFiltro` | Dropdown Select | Filtrar la grilla de políticas por proyecto de infraestructura (*SISEGOS*) |
| **Botón Agregar Política** | `#btnAgregarPolitica` / `getModalRegPolit` | Botón Acción Header | Abrir modal para vincular una nueva política de pre-diseño a un escenario |
| **Input Política Desc** | `#inputPolitica` | Campo Texto | Describir la regla técnica o restricción de obra civil |
| **Select Escenario** | `#cmbEscenario` | Dropdown Select | Seleccionar el escenario de evaluación de pre-diseño |
| **Input Ponderación / Cantidad** | `#cantidadEdit` | Campo Numérico | Definir la ponderación o umbral utilizado por el motor de cotización automática |

### 3.2 Campos y Columnas de la Grilla de Políticas (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`pre_diseno_matriz_licencia ma`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **NRO** | `row_num` | Autonumérico | `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8` |
| 2 | **POLITICA** | `po.politica_desc` | Varchar(200) | `TIENE O USA POSTES EXISTENTES` / `CRUZA CON VIAS METROPOLITANAS` / `SE UBICA EN DISTRITOS RESTRICTIVOS (CABLE AÉREO NO PERMITIDO)` |
| 3 | **PROYECTO** | `pro.proyectoDesc` | Varchar(50) | `SISEGOS` |
| 4 | **CANTIDAD** | `ma.cantidad` | Integer | `1`, `2`, `3`, `4`, `7`, `9`, `8`, `10` (Ponderación / Umbral de Cotización) |
| 5 | **ACCION** | `id_politica` | HTML Button | Botón **Editar** (amarillo) para abrir modal de edición de ponderación |

### 3.3 Catálogo Oficial de Políticas de Pre-diseño SISEGO

| N° | Denominación de la Política de Pre-diseño | Escenario de Cotización | Ponderación Típica | Impacto en Cotización Automática SISEGO |
| :---: | :--- | :--- | :---: | :--- |
| 1 | **TIENE O USA POSTES EXISTENTES** | Infraestructura Aérea | 1 | Uso de infraestructura existente sin necesidad de nuevo poste |
| 2 | **TIENE O USA CANALIZACIONES Y CR EXISTENTES** | Infraestructura Subterránea | 2 | Uso de canalización existente sin rotura de vía |
| 3 | **NECESITA OBRA CIVIL: POSTES PROYECTADOS** | Obra Civil Aérea | 3 | Requiere instalación de nuevos postes y permisos municipales |
| 4 | **NECESITA OBRA CIVIL: CANALIZACIONES Y CÁMARAS PROYECTADAS** | Obra Civil Subterránea | 4 | Requiere zanjado, cámaras de inspección y canalizaciones |
| 5 | **CRUZA CON VIAS METROPOLITANAS** | Licencias Especiales | 7 | Aplica permisos de cruce vial de alta complejidad y mayor costo |
| 6 | **SE UBICA EN DISTRITOS RESTRICTIVOS (CABLE AÉREO NO PERMITIDO)** | Restricción Municipal | 9 | Obliga canalización subterránea por ordenanza distrital |
| 7 | **SE UBICA DENTRO DE AREAS NATURALES PROTEGIDAS SERNANP (ZA)** | Restricción Ambiental | 8 | Requiere evaluación de impacto ambiental SERNANP |
| 8 | **OBRA CIVIL SE UBICA A MENOS DE 5 METROS DE RESTOS ARQUEOLÓGICOS** | Restricción Arqueológica | 10 | Requiere monitoreo arqueológico mandatorio (CIRA) |

### 3.4 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Registrar Política** | `#modalRegistrarPolitica` | Asignación de Regla | Formulario con Descripción de Política, Escenario, Proyecto y Ponderación |
| **Modal Editar Ponderación** | `#modalEditPolitica` | Edición de Ponderación | Campo de texto para modificar la cantidad/ponderación de la política |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso si el usuario no cuenta con Permiso DB `376` (`Configuración Pre-diseño`) |

### 3.5 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la configuración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Regla Duplicada | La política seleccionada ya está configurada en ese escenario | Modificar la ponderación de la regla existente |
| **`MSG-003`** | Sin Permiso DB 376 | Intento de acceso sin Permiso `376` de Configuración Pre-diseño | Solicitar asignación de perfil al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Motor de Cotización Automática SISEGO** | Consulta Interna SQL / API | Query `pre_diseno_matriz_licencia` | Evaluar las políticas de factibilidad y calcular presupuestos automáticos B2B |
| **Módulo de Estudio de Campo / GIS** | Integración Geográfica | Servicio REST GIS | Validar cruces viales, distritos restrictivos y polígonos SERNANP |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.preDisenoPolitica.updated.v1` | Notificar a sistemas de cotización las actualizaciones de reglas y ponderaciones |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `376` y scopes JWT (`fija:maintenance:manage`) en `getPreDisenoDigitalMantenimiento`. |
| **`RN-GLO-002`** | Inmutabilidad de Ponderaciones en Cotizaciones Activas | Toda modificación de ponderación aplica para nuevas cotizaciones SISEGO sin afectar presupuestos emitidos. |
| **`RN-FIJ-001`** | Evaluación Mandatoria de Distritos Restrictivos | Si una obra se ubica en distrito restrictivo, el motor DEBE aplicar ponderación de cable subterráneo mandatorio. |
| **`RN-FIJ-002`** | Trazabilidad Arqueológica y Ambiental | Todo proyecto cercano a restos arqueológicos (<5m) o área SERNANP DEBE exigir partida de monitoreo especializado. |

