---
flow_id: "FL-FIJ-RT-GETSWITCHSIOM"
name: "Consola de Mantenimiento de Switch de Envío a SIOM"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-094"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getSwitchSiom"
  permission_db_id: 146
  controller: "controllers/cf_liquidacion/C_switch_siom.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Switch de Envío SIOM (`getSwitchSiom`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETSWITCHSIOM`  
> **Flujo Padre:** `FL-FIJ-PADRE-236` (Módulo SIOM)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Controlador Backend:** `controllers/cf_liquidacion/C_switch_siom.php`  
> **Permiso ID:** `146` (Switch Envio SIOM) | **Ruta:** `getSwitchSiom`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-094`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar la consola de administración y mantenimiento de datos maestros para la **Parametrización del Switch de Envío SIOM (`getSwitchSiom`)** en Red Fija. Este módulo controla la activación, vigencia temporal y conmutación del envío automático de órdenes de trabajo y solicitudes de liquidación de obra hacia la plataforma externa SIOM (Sistema de Información de Obras y Mantenimiento). La habilitación se configura de forma granular según la combinación de Subproyecto de Red Fija (ej. *JUMPEO IPTV*, *AP WIRELESS*), Empresa Colaboradora (EECC) y Jefatura Zonal (ej. *LIMA*, *AYACUCHO*, *AREQUIPA*).

### 1.2 Alcance
Configuración de parámetros de transmisión hacia SIOM, registro de fecha efectiva de inicio por contrata, filtrado dinámico multicriterio por subproyecto, EECC y jefatura, edición de fechas de conmutación en registros existentes y aseguramiento del corte de transmisión de expedientes de obra.

### 1.3 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor SIOM / Administrador | Gestor de Obra / Supervisor | Jefatura de Obra Colaboradora | HubLean (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Configuración de Switch de Envío SIOM** | **A / R** | C | I | **S** |
| **2. Consulta de Estado de Conmutación por Zonal** | C | **A** | I | **R** |
| **3. Actualización de Fecha Efectiva de Inicio** | **A / R** | C | I | **S** |
| **4. Habilitación de Integración Externa SIOM** | **A / R** | C | I | **R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Sesión
* **Autenticación Obligatoria:** El usuario debe contar con sesión activa y el Permiso DB `146` (`Switch Envio SIOM`, subordinado al módulo padre `236 - SIOM`).
* **Alcance de Perfil:** Rol Administrador o Gestor SIOM debidamente facultado para parametrizar la sincronización externa de obras.
* **Existencia de Entidades Maestras:** Requiere la previa existencia activa de Empresas Colaboradoras (EECC), Subproyectos de Red Fija y Jefaturas Zonales en los catálogos del sistema.

### 2.2 Catálogos de Dominio Involucrados

| N° | Catálogo de Dominio | Origen de Datos Maestro | Descripción / Alcance Operativo |
|:---:|:---|:---|:---|
| 01 | **Empresas Colaboradoras (EECC)** | Catálogo Maestro EECC (`empresacolab`) | Relación de contratas ejecutoras homologadas en Red Fija (ej. CAM PERU S.A., LARI). |
| 02 | **Subproyectos de Red Fija** | Catálogo Maestro Subproyectos (`subproyecto`) | Programas de despliegue y mantenimiento técnico (ej. JUMPEO IPTV, AP WIRELESS). |
| 03 | **Jefaturas Zonales** | Catálogo Maestro Centrales (`central`) | Delimitación geográfica de supervisión operativa (ej. AYACUCHO, LIMA, AREQUIPA). |
| 04 | **Conmutadores de Integración** | Registro Transaccional (`switch_siom`) | Parámetros de activación y fecha de corte para transmisión automática de expedientes. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Filtrado de Conmutadores Vigentes (Modalidad Consulta)
1. **Acceso a la Consola:** El usuario accede a la consola de administración a través de la ruta `getSwitchSiom` con Permiso DB `146`.
2. **Selección de Criterios de Búsqueda:** El operador selecciona opcionalmente filtros por Subproyecto (`#cmbSubProyectoFiltro`), Empresa Colaboradora (`#cmbEccFiltro`) y Jefatura Zonal (`#cmbJefaturaFiltro`).
3. **Ejecución de Consulta:** Al interactuar con los filtros, el sistema recupera los conmutadores configurados y despliega la grilla de resultados (`#data-table`) mostrando Subproyecto, Empresa Colaboradora, Jefatura Zonal y Fecha de Inicio.
4. **Estado Inicial sin Filtros:** Si el operador no ha seleccionado ningún filtro, la grilla permanece limpia a la espera de criterios específicos para optimizar la carga operacional.

### 3.2 Registro de Nuevo Conmutador de Envío (Modalidad Registro)
1. **Disparo de Formulario:** El operador pulsa el botón de registro en la cabecera de la consola (`#btnRegistrarSwitch`).
2. **Apertura de Diálogo Modal:** El sistema despliega la ventana emergente `#modalEditarSwitch` inicializando los combos desplegables para selección de Subproyecto, Empresa Colaboradora y Jefatura Zonal.
3. **Definición de Parámetros:** El usuario selecciona la combinación operativa e ingresa la Fecha Efectiva de Inicio mediante el control de calendario (`input[name="fecha"]`).
4. **Confirmación y Guardado:** El operador confirma el registro; el sistema valida la no duplicidad para la combinación elegida, persiste el registro en la matriz de conmutación y actualiza la grilla de visualización.

### 3.3 Modificación de Fecha Efectiva de Inicio (Modalidad Edición)
1. **Selección de Registro en Grilla:** El usuario pulsa el icono de edición correspondiente a una fila en la grilla `#data-table`.
2. **Carga Contextual:** El sistema abre el modal `#modalEditarSwitch` precargando los selectores con los datos actuales del registro seleccionado.
3. **Actualización de Fecha:** El operador modifica la fecha de inicio de vigencia para adelantar o postergar la transmisión de órdenes a SIOM.
4. **Persistencia:** Al confirmar, el sistema actualiza la fecha en el registro transaccional y refresca la grilla reflejando el cambio de manera inmediata.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Switch Envío SIOM"]
        st_start(["🟢 Inicio: Acceso a Consola Switch Envío SIOM"]) --> act_filters["📋 Filtrar Registros por Subproyecto, EECC y Jefatura Zonal"]
        act_filters --> act_action["🖱️ Consultar Estado de Conmutadores Configurados"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Control de Permisos"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso DB 146?"}
        gw_rbac -->|"Sí"| act_eval["⚡ Recuperar Conmutadores desde Matriz de Conmutación<br>Obtener Subproyecto, EECC, Jefatura y Fecha Efectiva de Inicio"]
        gw_rbac -->|"No"| st_denied["🔴 Bloqueo: Redirección Inmediata a Pantalla de Acceso"]
        
        act_eval --> gw_result{"❓ ¿Existen Registros de Conmutación?"}
        gw_result -->|"Sí"| act_render["📊 Desplegar Grilla con Conmutadores SIOM (#data-table)"]
        gw_result -->|"No"| act_empty["🔔 Notificar Sin Registros Encontrados"]
        
        act_render --> act_manage{"❓ Seleccionar Acción Operativa"}
        act_manage -->|"Registrar Switch"| act_modal_reg["📝 Formular Alta de Nuevo Switch (#modalEditarSwitch)"]
        act_manage -->|"Modificar Fecha"| act_modal_edit["✏️ Modificar Fecha de Inicio Vigente (#modalEditarSwitch)"]
    end

    subgraph sub_output ["3. Persistencia y Habilitación de Integración SIOM"]
        act_modal_reg --> act_save["💾 Confirmar Guardado en Registro de Conmutación"]
        act_modal_edit --> act_save
        act_save --> act_sync["🔗 Habilitar o Suspender Envío Automático de Órdenes a SIOM"]
        act_sync --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Switch Envío SIOM Finalizado"])
        act_empty --> st_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor SIOM / Administrador
    participant UI as Consola Web Switch Envío SIOM
    participant Backend as Controlador Backend de Switch SIOM
    participant Modelo as Servicio de Conmutación SIOM
    participant DB as Repositorio Base de Datos

    Gestor->>UI: 1. Accede a Consola Switch Envío SIOM (getSwitchSiom)
    UI->>Backend: 2. Petición para cargar consola principal
    Backend->>Backend: 3. Evalúa Permiso DB 146 y sesión de usuario
    
    Backend-->>UI: 4. Retorna consola cargada con filtros de subproyecto, EECC y jefatura
    Gestor->>UI: 5. Selecciona filtros o pulsa registrar nuevo switch
    UI->>Backend: 6. Solicitar apertura de formulario o consulta de datos
    Backend->>Modelo: 7. Recuperar catálogos de EECC, Jefaturas y Subproyectos
    Modelo->>DB: 8. Consultar tablas maestras de Red Fija
    DB-->>Modelo: 9. Retorna registros de catálogos
    Modelo-->>Backend: 10. Retorna opciones para formulario modal
    Backend-->>UI: 11. Despliega modal de configuración (#modalEditarSwitch)
    
    Gestor->>UI: 12. Define Subproyecto, EECC, Jefatura y Fecha de Inicio y confirma
    UI->>Backend: 13. Transmite parámetros de conmutación
    Backend->>Modelo: 14. Procesar persistencia de conmutador
    Modelo->>DB: 15. Persistir registro en matriz de conmutación
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de operación
    Backend-->>UI: 18. Actualiza grilla (#data-table) y confirma sincronización con SIOM
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|:---|:---|:---|:---|
| `#cmbSubProyectoFiltro` | Dropdown Select | Catálogo Subproyectos (`subproyecto`) | Filtra los conmutadores configurados por Subproyecto de Red Fija. |
| `#cmbEccFiltro` | Dropdown Select | Catálogo Empresas Colaboradoras (`empresacolab`) | Filtra la grilla de conmutadores por Empresa Colaboradora contratista. |
| `#cmbJefaturaFiltro` | Dropdown Select | Catálogo Centrales y Jefaturas (`central`) | Filtra los conmutadores por Jefatura Zonal (ej. AYACUCHO, LIMA). |
| `#btnRegistrarSwitch` | Botón de Acción | Disparador de Modal de Registro | Abre el modal `#modalEditarSwitch` para registrar una nueva regla de envío. |
| `#selectEECC` | Dropdown Select | Catálogo Empresas Colaboradoras (`empresacolab`) | Selección obligatoria de la Empresa Colaboradora en el modal. |
| `#contSubProyecto` | Dropdown Select | Catálogo Subproyectos (`subproyecto`) | Selección obligatoria del Subproyecto en el formulario modal. |
| `#contJefatura` | Dropdown Select | Catálogo Centrales y Jefaturas (`central`) | Selección obligatoria de la Jefatura Zonal en el formulario modal. |
| `input[name="fecha"]` | Campo Selector Fecha | Datepicker de Fecha Efectiva | Obligatorio. Define la fecha calendario a partir de la cual aplica el envío automático. |
| `#btnModalReAc` | Botón de Acción | Confirmación de Transacción | Ejecuta el guardado transaccional (alta o actualización) del switch. |
| `#data-table` | Grilla Datatable | Matriz de Conmutación (`switch_siom`) | Visualiza SubProyecto, Empresa Colaboradora, Jefatura, Fecha Inicio y acción Editar. |
| `#modalEditarSwitch` | Ventana Modal | Diálogo Emergente de Configuración | Contenedor interactivo para el registro y actualización de parámetros de envío SIOM. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Acceso sin Permiso DB 146 | `MSG-FIJ-001` | `Sin Permiso DB 146 / Redirección` | Seguridad y Accesos | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Sesión de usuario caducada | `MSG-FIJ-002` | `usernameSession == null` | Seguridad y Accesos | Redirección a inicio de sesión seguro | "Se cerró la sesión, vuelva a cargar la página" |
| Identificador de conmutador no remitido en edición | `MSG-FIJ-003` | `id null` | Mantenimiento y Liquidación | Bloqueo de actualización y notificación | "Error al procesar la actualización del switch" |
| Error en almacenamiento de conmutador | `MSG-FIJ-004` | `Error al insertar switch` | Soporte e Infraestructura | Cancelación atómica y mensaje informativo | "Error al registrar la conmutación de envío a SIOM" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio |
|:---|:---|:---|
| **`RN-GLO-001`** | Control de Acceso y Perfiles RBAC | Verificación mandatoria de Permiso DB `146` (`Switch Envio SIOM`) para acceder a la consola y operar los formularios de registro y edición. |
| **`RN-GLO-002`** | Auditoría Transaccional de Conmutación | Todo cambio de fecha efectiva o alta en la matriz de conmutación debe registrar traza de auditoría inmutable con usuario y fecha. |
| **`RN-FIJ-001`** | Validación de Fecha Efectiva de Envío SIOM | Una obra o solicitud de liquidación solo se transmite automáticamente a SIOM si la fecha actual es mayor o igual a la fecha de inicio definida en el switch configurado. |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Switch de Envío a SIOM [HU-FIJ-094]
* **Propósito Operativo:** Administrar la habilitación, consulta multicriterio, modificación de fecha efectiva y registro de parámetros de conmutación que controlan la transmisión asíncrona de expedientes y órdenes de obra hacia la plataforma externa SIOM en Red Fija.
* **Criterios de Entrada:** Sesión autenticada con Permiso DB `146`. Criterios de filtrado por Subproyecto (`#cmbSubProyectoFiltro`), EECC (`#cmbEccFiltro`) y Jefatura (`#cmbJefaturaFiltro`), o datos de formulario modal con Subproyecto, Contrata, Jefatura Zonal y Fecha Efectiva de Inicio.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación mandatoria de Permiso DB `146` (`RN-GLO-001`).
  - Validación de campos obligatorios en formulario modal (Subproyecto, Contrata, Jefatura y Fecha).
  - Persistencia de fecha efectiva a partir de la cual el motor de liquidación transmite órdenes de trabajo a la plataforma SIOM (`RN-FIJ-001`).
  - Registro de auditoría transaccional para trazabilidad de cambios de vigencia (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Parámetros de conmutación actualizados en base de datos, sincronizados en tiempo real con el orquestador de despacho de órdenes hacia SIOM y grilla operativa refrescada sin recarga completa.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_liquidacion/C_switch_siom.php` (`index`, `getTablaSwitchSiom`, `getDataEditar`, `openModalRegistro`, `registrarSwitch`, `getCmbSwitch`, `actualizarSwitch`, `filtrarTablaSwitchSiom`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los parámetros definidos en este conmutador son consumidos de forma directa por los motores de despacho de liquidación de Red Fija y por los orquestadores asíncronos hacia SIOM. Cuando una obra de Red Fija culmina su diseño o liquidación, el sistema evalúa si existe un switch activo para su Subproyecto, Empresa Colaboradora y Jefatura cuya fecha de inicio sea anterior o igual a la fecha operativa; de cumplirse, se dispara la transmisión de la orden de trabajo a SIOM.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Registro de Nuevo Switch):**
  - *Dado que* el Gestor SIOM cuenta con Permiso DB `146` y accede a la consola `getSwitchSiom`.
  - *Cuando* abre el diálogo de registro, selecciona Subproyecto, Empresa Colaboradora, Jefatura Zonal, ingresa una Fecha Efectiva válida y confirma la operación.
  - *Entonces* el sistema persiste la regla de conmutación en base de datos, actualiza la grilla `#data-table` y confirma el guardado exitoso.
* **Escenario 2 (Modificación de Fecha de Vigencia):**
  - *Dado que* el usuario visualiza los conmutadores configurados en la grilla.
  - *Cuando* pulsa editar sobre una fila, ingresa una nueva Fecha Efectiva de Inicio y confirma la transacción.
  - *Entonces* el sistema actualiza la fecha en el conmutador existente y refleja de inmediato el cambio en pantalla.
* **Escenario 3 (Control de Seguridad RBAC):**
  - *Dado que* un usuario sin Permiso DB `146` intenta ingresar a la ruta `getSwitchSiom`.
  - *Cuando* el sistema procesa la solicitud de acceso.
  - *Entonces* redirige automáticamente a la pantalla de acceso seguro (`MSG-FIJ-001`) bloqueando la visualización de la matriz.
