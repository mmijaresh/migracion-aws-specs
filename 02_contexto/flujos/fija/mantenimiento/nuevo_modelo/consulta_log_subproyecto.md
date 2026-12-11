---
flow_id: "FL-FIJ-RT-GETLOGSUBPROYECTO"
name: "Consola de Auditoría y Consulta de Log de Subproyectos"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1cp /home/carlo/Proyectos/gestion_ia_globalr-main/02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md /home/carlo/Proyectos/gestion_ia_globalr-main-alt/02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-133"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getLogSubProyecto"
  permission_db_id: 369
  controller: "controllers/cf_mantenimiento/C_bandeja_log_subproyecto.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Consulta Log SubProyecto (`getLogSubProyecto`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETLOGSUBPROYECTO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_bandeja_log_subproyecto.php`  
> **Vista de Interfaz:** `views/vf_mantenimiento/v_bandeja_log_subproyecto.php`  
> **Modelo de Datos:** `models/mf_utils/m_utils.php`  
> **Permiso ID:** `369` (Consulta Log SubProyecto) | **Ruta:** `getLogSubProyecto`  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Subproyectos) | **Historias Hijas:** `HU-FIJ-133`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar la consola unificada de auditoría forense, trazabilidad histórica y consulta de bitácora sobre modificaciones y eventos parametrizados en los Subproyectos de Red Fija (`getLogSubProyecto`).

La solución permite a los administradores e inspectores de quiebres consultar la bitácora cronológica inmutable de transacciones operadas sobre los subproyectos del sistema maestro, auditando la fecha/hora exacta del suceso, la denominación oficial del subproyecto afectado, la actividad tipificada (`REGISTRO` o `ACTUALIZO`) y el usuario institucional responsable del cambio.

### 1.2 Alcance
El alcance operativo comprende:
1. **Verificación de Seguridad y Sesión RBAC:** Validación restrictiva de autenticación institucional y posesión del Permiso DB `369` en el árbol de permisos de mantenimiento del usuario.
2. **Extracción y Carga de Bitácora Histórica:** Recuperación de transacciones registradas en la tabla de bitácora (`log_subproyecto`), consolidando subproyectos vigentes y usuarios ejecutores.
3. **Presentación Tabular de Auditoría:** Despliegue estructurado de los eventos históricos en grilla interactiva, asegurando ordenamiento descendente cronológico por fecha de registro.
4. **Consulta Focalizada o Consolidada:** Capacidad de auditoría global o filtrada por subproyecto específico mediante el modelo unificado de utilitarios.

### 1.3 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Administrador del Sistema [Perfil ADMINISTRADOR] | Gestor de Red Fija [Perfil GESTOR DE OBRA] | HubLean (Sistema Orquestador) |
| :--- | :---: | :---: | :---: |
| **1. Inicialización de Consola y Control de Acceso** | **A / R** | I | **S** (Valida Sesión y Permisos) |
| **2. Recuperación de Bitácora Histórica de Subproyectos** | **A / R** | I | **R** (Ejecuta Consulta SQL Indexada) |
| **3. Despliegue de Grilla Tabular de Auditoría** | **A / R** | I | **R** (Renderiza Registros Cronológicos) |
| **4. Inspección de Cambios de Subproyecto** | **A / R** | I | **C** (Presenta Trazabilidad de Auditoría) |

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en la consola `getLogSubProyecto`, deben cumplirse obligatoriamente las siguientes precondiciones de negocio y del sistema:

1. **Sesión Activa y Permisos RBAC:** El usuario debe autenticarse activamente y contar con el Permiso DB `369` (`Consulta Log SubProyecto`, Módulo Mantenimiento ID: 4, Permiso Padre ID: 241 `Nuevo Modelo`), habilitado para el perfil `ADMINISTRADOR`.
2. **Catálogo Maestro de Subproyectos:** Los subproyectos auditados deben encontrarse tipificados en el catálogo maestro (`subproyecto`), vinculados a sus respectivos proyectos de Red Fija.
3. **Inmutabilidad de Registros de Bitácora:** Los registros de la tabla `log_subproyecto` se generan mediante disparadores transaccionales ante cada alta o actualización, siendo estrictamente inmutables (solo lectura en esta consola).

| N° | Catálogo de Dominio | Fuente de Datos / Maestro | Alcance Operativo |
| :---: | :--- | :--- | :--- |
| 01 | **Catálogo de Subproyectos** | Maestro `subproyecto` | Códigos y descripciones formales de subproyectos de Red Fija |
| 02 | **Bitácora de Auditoría** | Tabla `log_subproyecto` | Historial de transacciones, actividades y fechas de ejecución |
| 03 | **Catálogo de Usuarios** | Maestro `usuario` | Identificación institucional y nombre del ejecutor del cambio |
| 04 | **Tipología de Actividad** | Parámetro `actividad` | Clasificación semántica del evento (`REGISTRO` / `ACTUALIZO`) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga Inicial y Consulta General de Auditoría
1. **Acceso a la Consola:** El usuario accede a la ruta `getLogSubProyecto`. El sistema evalúa la sesión activa y verifica la presencia del Permiso DB `369` en el árbol de permisos del usuario.
2. **Recuperación Automática de Bitácora:** El sistema consulta el historial consolidado de transacciones sobre subproyectos a través del modelo de utilitarios (`getLogSubProyecto`), extrayendo la descripción del subproyecto, la marca temporal, la actividad normalizada y el nombre del usuario.
3. **Presentación de la Grilla de Auditoría:** El sistema renderiza la tabla interactiva `#data-table` desplegando el consolidado de modificaciones ordenado cronológicamente de forma descendente.

### 3.2 Consulta Focalizada por Subproyecto
1. **Invocación Parametrizada:** Cuando el sistema orquestador o la consulta operativa recibe un identificador de subproyecto específico, ejecuta la búsqueda filtrada en la bitácora.
2. **Filtrado Atómico:** La consulta evalúa los registros asociados al subproyecto solicitado respetando la condición de coincidencia exacta.
3. **Despliegue del Historial Focalizado:** La grilla se refresca presentando exclusivamente la trazabilidad de modificaciones del subproyecto seleccionado.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_acceso ["1. Acceso y Validación de Gobernanza"]
        st_inicio(["Inicio: Acceso a Consola getLogSubProyecto"]) --> act_valida_sesion["Validar Sesión Activa del Usuario"]
        act_valida_sesion --> gw_permiso{"¿Usuario cuenta con Permiso DB 369?"}
        gw_permiso -->|No| act_bloqueo["Redirigir a Inicio de Sesión o Bloquear Acceso"]
        gw_permiso -->|Sí| act_recupera_log["Consultar Bitácora en log_subproyecto, subproyecto y usuario"]
        act_recupera_log --> act_despliega_grilla["Renderizar Consola con Grilla Tabular de Auditoría"]
    end

    subgraph sub_auditoria ["2. Inspección y Análisis de Trazabilidad"]
        act_despliega_grilla --> act_inspecciona["Inspeccionar Registros de Actividad, Fecha y Usuario Responsable"]
        act_inspecciona --> gw_filtro{"¿Requiere Análisis Focalizado por Subproyecto?"}
        gw_filtro -->|Sí| act_consulta_focalizada["Ejecutar Consulta Parametrizada por Subproyecto"]
        act_consulta_focalizada --> act_actualiza_vista["Actualizar Registros en Grilla Tabular"]
        gw_filtro -->|No| act_cierre_consulta["Finalizar Revisión de Trazabilidad General"]
    end

    subgraph sub_cierre ["3. Cierre de Auditoría"]
        act_actualiza_vista --> st_fin(["Fin: Auditoría de Subproyecto Concluida"])
        act_cierre_consulta --> st_fin
        act_bloqueo --> st_fin
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Administrador / Auditor de Red Fija
    participant UI as Consola Web getLogSubProyecto
    participant Backend as Orquestador Backend
    participant BD as Base de Datos PostgreSQL

    Auditor->>UI: 1. Accede a Consola Consulta Log SubProyecto
    UI->>Backend: 2. Solicita inicialización de consola de auditoría
    Backend->>Backend: 3. Valida sesión institucional y Permiso DB 369
    
    alt Sesión Inválida o Permiso Insuficiente
        Backend-->>UI: 4a. Redirige a inicio de sesión seguro
    else Autorización Conforme
        Backend->>BD: 4b. Consulta historial de bitácora en log_subproyecto
        BD-->>Backend: 5b. Retorna registros con subproyecto, fecha, actividad y usuario
        Backend->>Backend: 6b. Normaliza actividades (REGISTRO / ACTUALIZO)
        Backend-->>UI: 7b. Renderiza grilla de auditoría #data-table
        UI-->>Auditor: 8b. Despliega bitácora histórica ordenada cronológicamente
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Auditoría de Subproyectos (`#data-table`)

| Columna | Etiqueta UI | Tipo de Control | Origen de Datos / Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Correlativo** | `#` | Texto Numérico | Índice secuencial de filas desplegadas en pantalla. |
| **Subproyecto** | `SUBPROYECTO` | Texto Descriptivo | Descripción oficial del subproyecto (`subproyecto.subProyectoDesc`). |
| **Fecha de Registro** | `FECHA` | Texto Fecha / Hora | Marca temporal de la transacción (`log_subproyecto.fecha_registro`). |
| **Tipo de Actividad** | `ACTIVIDAD` | Texto Clasificador | Actividad ejecutada normalizada (`REGISTRO` ante insert, `ACTUALIZO` ante update). |
| **Usuario Responsable** | `USUARIO` | Texto Descriptivo | Nombre completo o identificador del usuario ejecutor (`usuario.nombre`). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sesión inactiva o expirada | `MSG-FIJ-001` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Cierre de transacción y redirección | "Su sesión ha expirado, ingrese nuevamente al sistema." |
| Permisos RBAC insuficientes | `MSG-FIJ-002` | `ERR_UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Bloqueo preventivo y redirección | "No cuenta con el Permiso 369 para consultar la bitácora de subproyectos." |
| Subproyecto no encontrado en bitácora | `MSG-FIJ-003` | `WARN_NO_RECORDS_FOUND` | Mantenimiento y Calidad | Despliegue de grilla sin datos | "No se encontraron registros de auditoría para el criterio seleccionado." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Control de Acceso Basado en Roles y Permisos):** El acceso a la consola de auditoría de subproyectos requiere la validación estricta y previa de autenticación de usuario y tenencia del Permiso DB `369` (`Consulta Log SubProyecto`) dentro del módulo de mantenimiento de Red Fija.
* **RN-GLO-002 (Auditoría e Inmutabilidad de Trazabilidad):** Toda entrada en la tabla `log_subproyecto` constituye un registro de auditoría estricto de solo lectura. Queda prohibida la modificación, sobreescritura o eliminación de filas de bitácora desde la consola funcional.
* **RN-FIJ-001 (Normalización de Eventos de Subproyecto):** Las transacciones capturadas en bitácora deben presentarse semánticamente categorizadas: eventos de inserción se traducen como `REGISTRO` y modificaciones como `ACTUALIZO`, reflejando la denominación del subproyecto y el operador responsable.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Auditoría de Bitácora de Subproyectos [HU-FIJ-133]
* **Propósito Operativo:** Proveer la consola de inspección histórica de cambios y parametrizaciones efectuadas sobre los subproyectos de Red Fija, garantizando la trazabilidad institucional de usuarios, fechas y actividades.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `369` (`Consulta Log SubProyecto`), opcionalmente identificador de subproyecto a filtrar.
* **Lógica de Decisión y Reglas de Negocio:** Validación de privilegios de acceso, extracción ordenada descendente por marca temporal desde `log_subproyecto` vinculando las tablas `subproyecto` y `usuario`, y traducción semántica de los códigos de actividad a terminología de negocio (`REGISTRO` / `ACTUALIZO`).
* **Resultado y Efecto de Negocio:** Despliegue de la bitácora transparente e inmutable en grilla tabular `#data-table` para auditoría y control de gobernanza.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_mantenimiento/C_bandeja_log_subproyecto.php` (`index`, `makeHTLMTablaConsulta`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Auditoría de Gobernanza y Quiebres:** Permite esclarecer disputas o inconsistencias operativas detectando el momento exacto y el responsable de cualquier alteración en la configuración de subproyectos.
* **Seguimiento Contractual de Red Fija:** Brinda respaldo auditable ante revisiones técnicas de entidades regulatorias o auditorías internas del despliegue de infraestructura.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Consulta Exitosa de Bitácora):**
  - *Dado que* un Administrador con Permiso DB `369` accede a la ruta `getLogSubProyecto`.
  - *Cuando* el sistema valida la autorización y consulta la base de datos.
  - *Entonces* se despliega la grilla `#data-table` conteniendo el correlativo, subproyecto, fecha, actividad y usuario responsable ordenados cronológicamente de forma descendente.
* **Escenario 2 (Control Preventivo - Acceso no Autorizado):**
  - *Dado que* un usuario sin Permiso DB `369` o con sesión vencida intenta ingresar a `getLogSubProyecto`.
  - *Cuando* la plataforma evalúa las credenciales en el inicio de la petición.
  - *Entonces* se bloquea el despliegue del componente y se redirige al inicio de sesión bajo la respuesta de control `MSG-FIJ-002`.
