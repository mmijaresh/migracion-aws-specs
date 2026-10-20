---

flow_id: FL-FIJ-RT-MMOVILESPEPPROYECTO

parent_flow: FL-FIJ-PADRE-238

name: "Flujo Atómico - PEPS Moviles Proyecto"

domain: fija

application: HubLean

version: 1.0.0

status: IN_REVIEW

participants:

  - sub_gestor

  - sub_eecc

  - sub_quiebres

  - sub_orquestador

applicable_business_rules:

  - RN-GLO-001

  - RN-GLO-002

  - RN-FIJ-001

---



# Flujo Oficial de PEPS Moviles Proyecto (`mMovilesPepProyecto`)



> **Identificador del Flujo:** `FL-FIJ-RT-MMOVILESPEPPROYECTO`  

> **Flujo Padre:** `FL-FIJ-PADRE-238` (`Presupuesto`)  

> **Dominio:** Red Fija (`fija`)  

> **Sistema Orquestador:** HubLean (Módulo Red Fija)  

> **Cobertura de Rutas:** `mMovilesPepProyecto`  

> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Gestión funcional y procesamiento operativo para la capacidad de negocio PEPS Moviles Proyecto (mMovilesPepProyecto). Permite la administración de datos, la validación de requisitos contractuales y el avance del estado operativo de la obra.



### 1.2 Alcance

Verificación de reglas contractuales, validación de disponibilidad presupuestal (CAPEX/OPEX), auditoría de perfiles autorizados y conciliación de transacciones para el avance del Itemplan.



### 1.3 Perfiles y Permisos (RBAC SSOT)



### 1.3.1 Matriz RACI



| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Quiebres (ID 102) | Orquestador Target |

| :--- | :---: | :---: | :---: | :---: |

| Operación `mMovilesPepProyecto` (PEPS Moviles Proyecto) | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

| Supervisar / Auditar Transacción | **I** (Informed) | **A** (Accountable) | **R** (Responsible) | **C** (Consulted) |



### 1.3.2 Mapeo RBAC y Scopes JWT Target



| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |

| :--- | :---: | :--- | :--- |

| **Gestor de Obra / EECC** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Auditar, consultar y procesar la capacidad `mMovilesPepProyecto` |

| **Empresa Colaboradora (EECC)** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Acceder a la vista e interactuar según permisos asignados |

| **Gestor Quiebres** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar incidencias y trazabilidad operativa |

| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona y procesamiento de eventos |



---



## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Operación en Consola (/peps_moviles_proyecto)"]
        st_start(["🟢 Inicio: Acceso a Módulo PEPS Moviles Proyecto"]) --> act_filters["📋 Definir Filtros Zonal, Estado y Subproyecto"]
        act_filters --> act_action["🖱️ Solicitar Procesamiento de Datos de Obra (#btnProcesar)"]
    end

    subgraph sub_engine ["2. Procesamiento y Reglas de Negocio"]
        act_action --> gw_rbac{"❓ ¿Permiso DB 100 Autorizado?"}
        gw_rbac -->|Sí| act_eval["⚡ Validación Operativa en Backend<br>Verificación de Reglas RN-FIJ-001 y Estado de Obra"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Permiso Insuficiente (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Validación Operativa Conforme?"}
        gw_result -->|Aprobado| act_db["💾 Guardar Cambios en Base de Datos"]
        gw_result -->|Rechazado| act_quiebre["⚠️ Registrar Incidencia en Trazabilidad Operativa"]
    end

    subgraph sub_output ["3. Salida Operativa y Notificación"]
        act_db --> act_render["📊 Actualizar Grilla de Datos en Pantalla (#contTabla)"]
        act_quiebre --> act_alert["🔔 Mostrar Alerta Informativa de Inconsistencia"]
        act_render --> st_end(["🔴 Fin: Gestión de PEPS Moviles Proyecto Finalizada"])
        act_alert --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Gestor Autorizado
    participant UI as Vista Web de Consola
    participant Backend as Componente Orquestador Backend
    participant Modelo as Modelo Transaccional
    participant DB as Base de Datos Operacional

    Usuario->>UI: 1. Accede al Módulo de PEPS Moviles Proyecto (/peps_moviles_proyecto)
    UI->>Backend: 2. Transmite solicitud de consulta inicial
    Backend-->>UI: 3. Carga interfaz de consola con tabla y filtros

    Usuario->>UI: 4. Selecciona registro y ejecuta confirmación (#btnEjecutar)
    UI->>Backend: 5. Transmite parámetros de operación en segundo plano
    Backend->>Backend: 6. Evalúa Permiso DB 100 y validez de negocio

    alt Transacción Conforme
        Backend->>Modelo: 7a. Consultar o actualizar estado operativo
        Modelo->>DB: 8a. Registrar cambios en almacenamiento
        DB-->>Modelo: 9a. Confirmación de almacenamiento exitosa
        Modelo-->>Backend: 10a. Retorna conjunto de datos actualizado
        Backend-->>UI: 11a. Retorna confirmación de procesamiento exitoso
        UI-->>Usuario: 12a. Actualiza tabla y despliega notificación de confirmación
    else Inconsistencia / Sin Permiso
        Backend-->>UI: 11b. Retorna informe de rechazo operativo
        UI-->>Usuario: 12b. Muestra mensaje informativo de observación
    end
```

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes



### 3.1 Componentes de Interfaz y Selectores HTML/JS

- **Selectores de Formulario:** `#selectFiltro_mMovilesPepProyecto, #inputCodigo_mMovilesPepProyecto, #btnProcesar_mMovilesPepProyecto`.

- **Componentes de Vista / Scripts:** Archivos frontend `public/js/mMovilesPepProyecto.js`.



### 3.2 Componente de Mapa e Integración GIS

- **Visor Geográfico:** `Visor GIS de Geolocalización y Coordenadas de Obra`.



### 3.3 Modales y Avisos / Alertas Operativas

- **Diálogos y Alertas:** `#modalAccion_mMovilesPepProyecto, Diálogo Modal de Confirmación Operativa`.



### 3.4 Matriz de Excepciones

- `MSG-001`: Token JWT inválido o expirado.

- `MSG-002`: Clave Itemplan / Expediente no encontrado.

- `MSG-003`: Coordenadas o selectores de formulario incompletos.



---



## 4. Puntos de Integración Asíncrona y Sistemas Externos



- **Bus de Eventos (Kafka MSK):** Evento de dominio `fija.mMovilesPepProyecto.processed.v1`.

- **Sistemas Externos:** Integración con SAP ERP / FastData / Repositorio Cloud.



---



## 5. Reglas de Negocio Vinculadas



| Código RN | Nombre de la Regla | Descripción |

| :--- | :--- | :--- |

| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de scopes JWT (`fija:core:manage`) en `mMovilesPepProyecto`. |

| **`RN-GLO-002`** | Auditoría y Log Delta | Traza inmutable de auditoría para la transacción. |

| **`RN-FIJ-001`** | Invariante Obra ≡ Itemplan | Clave única de obra para correlacionar la petición. |

