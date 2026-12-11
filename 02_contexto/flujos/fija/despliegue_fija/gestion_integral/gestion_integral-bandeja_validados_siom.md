---
flow_id: "FL-FIJ-RT-BANVALSIOM"
name: "Flujo Oficial de Bandeja Validados SIOM"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-237"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/banValSiom"
  permission_db_id: 213
  controller: "cf_siom_obra/C_bandeja_validados_siom.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_banValSiom.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Bandeja Validados SIOM (`/banValSiom`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANVALSIOM`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PADRE-237`](../gestion_integral.md) (Gestión Integral / Integración SIOM)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_siom_obra/C_bandeja_validados_siom.php`  
> **Vista Frontend:** `vf_siom_obra/v_bandeja_validados_siom.php`  
> **Modelo SQL:** `mf_siom_obra/m_bandeja_validados_siom.php`  
> **Permiso DB:** `Permiso DB 213: "Bandeja Validados SIOM"` (Módulo: `2 - Red Fija`, Menú Padre: `237 - Gestión Integral`). Perfiles autorizados: `ADMINISTRADOR (4)`, `TELEFONICA_DUO (16)`, `GESTOR_VIP (10)`, `DISENO (9)`, `CAP (45)`  
> **Ruta Endpoint:** `/banValSiom`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** [`RN-GLO-001`](../../../../01_glosario/reglas_negocio/globales.md), [`RN-GLO-002`](../../../../01_glosario/reglas_negocio/globales.md), [`RN-FIJ-001`](../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna el control operativo, auditoría y seguimiento de expedientes y órdenes de trabajo validadas en la plataforma externa **SIOM** para el despliegue de infraestructura en Red Fija. A través de la consola unificada `/banValSiom`, los gestores de operaciones, auditores y contratas consultan el estado de validación operativa de las órdenes SIOM, gestionan incidencias mediante marcas de observación y liberación (desobservación) con sustento auditable, descargan expedientes de diseño asociados e inspeccionan la trazabilidad histórica de eventos registrados en la plataforma SIOM para habilitar la continuidad del ciclo de liquidación y certificación de obras.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Operaciones (ADMINISTRADOR / TELEFONICA_DUO) | Gestor VIP / Diseño (GESTOR_VIP / DISENO) | Auditor Operativo (CAP) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Bandeja Validados SIOM** | **A / R** | C | I | **S** (Valida Permiso DB 213, Menú Padre 237, Módulo 2) |
| **2. Filtrado Multicriterio de Registros SIOM** | **A / R** | R | C | **S** (Ejecuta consulta multicriterio parametrizada) |
| **3. Registro de Observación Operativa** | **A / R** | R | C | **S** (Registra marca de observación y bitácora de auditoría) |
| **4. Liberación de Observación (Desobservación)** | **A / R** | R | C | **S** (Retira marca de observado y actualiza bitácora) |
| **5. Consulta de Auditoría y Log Histórico SIOM** | I | R | **A** | **S** (Recupera cronología histórica de eventos SIOM) |
| **6. Descarga de Expediente de Diseño** | R | R | I | **S** (Descarga archivo documental del expediente técnico) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 213** (`Bandeja Validados SIOM`), vinculado al menú padre `237` (`Gestión Integral`), en el Módulo Paquetizado (`2`). Perfiles SSOT autorizados: `ADMINISTRADOR (4)`, `TELEFONICA_DUO (16)`, `GESTOR_VIP (10)`, `DISENO (9)`, `CAP (45)`.
2. **Existencia de Órdenes y Obras:** El Itemplan debe encontrarse formalmente registrado en `planobra` y contar con código y registro de orden de trabajo en la tabla `siom_obra`.
3. **Estado Operacional Apto:** La obra no debe encontrarse en estado Cancelado (`idEstadoPlan != 6`).
4. **Vinculación a Catálogo Maestro de Estaciones Técnicas:** La orden SIOM analizada debe vincularse a una estación técnica válida del catálogo oficial de Red Fija.

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas (SSOT Red Fija)
El flujo opera e interactúa con el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|---|---|
| 1 | **DISEÑO** | Especializada / Complementaria |
| 2 | **COAXIAL** | Principal |
| 3 | **OC COAXIAL** | Principal |
| 4 | **FUENTE** | Especializada / Complementaria |
| 5 | **FO** | Principal |
| 6 | **OC FO** | Principal |
| 7 | **ENERGIA** | Especializada / Complementaria |
| 8 | **MULTIPAR** | Especializada / Complementaria |
| 9 | **INST. TROBA** | Especializada / Complementaria |
| 10 | **INTEGRACION TROBA** | Especializada / Complementaria |
| 11 | **PIN** | Especializada / Complementaria |
| 12 | **PART. OPTICA** | Especializada / Complementaria |
| 13 | **UM** | Especializada / Complementaria |
| 14 | **AT. CLIENTE** | Especializada / Complementaria |
| 15 | **FO_ALIM** | FO |
| 16 | **FO_DIST** | FO |
| 17 | **ODF** | Especializada / Complementaria |
| 18 | **RETIRO_CABLE** | Especializada / Complementaria |
| 19 | **RUTA FO** | Ruta |
| 20 | **LICENCIA** | Especializada / Complementaria |
| 21 | **ADICIONALES_EXTRA** | Especializada / Complementaria |
| 22 | **MANTENIMIENTO** | Especializada / Complementaria |
| 23 | **RUTA COAX** | Ruta |
| 24 | **TRANSPORTE** | Especializada / Complementaria |
| 25 | **POSTE** | Especializada / Complementaria |
| 26 | **INFRAESTRUCTURA** | Especializada / Complementaria |
| 27 | **SIN TAPA** | Especializada / Complementaria |
| 28 | **TAPA DAÑADA** | Especializada / Complementaria |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Gestión Integral de Validados SIOM
1. **Paso 1 (Acceso y Carga de Consola):** El gestor accede a la ruta `/banValSiom`. El sistema valida la sesión y los permisos de acceso. Si el usuario cuenta con el Permiso DB 213, carga la consola web inicializando los catálogos de filtros: Empresas Colaboradoras (`#cmbEcc`), Subproyectos (`#cmbSubProyecto`), Jefaturas zonales (`#cmbJefatura`), Estado SIOM (`#selectValidado`), Sincronización SIROPE (`#selectSirope`) y Situación de Observación (`#selectSituacion`).
2. **Paso 2 (Aplicación de Filtros Multicriterio):** El operador parametriza los criterios de búsqueda requeridos y hace clic en el botón de filtrado. El sistema ejecuta la consulta y renderiza la grilla dinámica `#data-table` dentro del contenedor `#contTabla`.
3. **Paso 3 (Inspección de Grilla de Validados SIOM):** La grilla despliega las órdenes con 11 columnas de información: Acciones operativas, Situación, Itemplan, Indicador, SubProyecto, Jefatura, EECC, Estación, Código SIOM, Último Estado y Fecha de Último Estado.
4. **Paso 4 (Registro de Observación en Orden SIOM):** Si un registro presenta discrepancias técnicas o documentales, el operador pulsa el botón de observación. Se abre el diálogo modal `#modalObservar`, donde selecciona el motivo estandarizado (`#selectMotivo`) e ingresa la justificación detallada en `#idComentario`. Al confirmar en `#btnSaveObs`, el sistema registra el evento en `siom_observados_log`, marca la orden como observada en `siom_obra` (`estado_observado = 1`) y refresca la grilla.
5. **Paso 5 (Liberación de Observación - Desobservar):** Para órdenes subsanadas que se encuentren en estado observado, el operador activa el botón de liberación. Se abre el diálogo modal `#modalDesObservar`, donde registra el sustento en `#idComentarioDes`. Al confirmar en `#btnSaveDesObs`, el sistema retira la marca de observación (`estado_observado = 0`), asienta el registro de tipo liberación en `siom_observados_log` y actualiza la vista.
6. **Paso 6 (Inspección de Auditoría Histórica - Log SIOM):** El operador activa la consulta histórica de la orden mediante el evento de traza. El sistema consulta la bitácora cronológica y despliega en el modal `#modalSiomLog` la tabla detallada `#contTablaSiom` con tipo de evento, fecha de registro, usuario responsable, motivo de observación y comentario registrado.
7. **Paso 7 (Descarga de Expediente de Diseño):** El usuario puede descargar directamente el archivo documental del expediente técnico de diseño asociado a la orden para su revisión fuera de línea.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio: Acceso a Consola"]
        node_start(["🟢 Inicio: Acceso a Bandeja Validados SIOM"]) --> node_auth{"❓ ¿Sesión y Permiso DB 213 válidos?"}
        node_auth -- "No" --> node_err_auth["🔴 Bloqueo de Acceso (MSG-GLO-001)"]
        node_auth -- "Sí" --> node_ui["Renderizar Consola Bandeja Validados SIOM"]
    end

    subgraph CONSULTA["Fase 1: Filtrado y Despliegue de Órdenes"]
        node_ui --> node_filtros["Operador parametriza filtros: Subproyecto, EECC, Jefatura, Estado SIOM, SIROPE y Situación"]
        node_filtros --> node_click_filtro["Clic en Botón Filtrar Registros"]
        node_click_filtro --> node_query["Consultar Órdenes SIOM en Base de Datos"]
        node_query --> node_render["Renderizar Grilla Principal de Validados SIOM (#data-table)"]
    end

    subgraph ACCIONES["Fase 2: Gestión Operativa de Incidencias"]
        node_render --> node_decision{"❓ Seleccionar Acción Operativa"}
        
        node_decision -- "Observar Orden" --> node_modal_obs["Abrir Modal Observar SIOM (#modalObservar)"]
        node_modal_obs --> node_input_obs["Ingresar Motivo de Observación y Comentario"]
        node_input_obs --> node_save_obs["Confirmar Observación (#btnSaveObs)"]
        node_save_obs --> node_tx_obs["Actualizar Marca de Observado y Guardar Bitácora"]
        node_tx_obs --> node_render

        node_decision -- "Liberar Observación" --> node_modal_des["Abrir Modal Liberar Observación (#modalDesObservar)"]
        node_modal_des --> node_input_des["Ingresar Comentario de Sustento"]
        node_input_des --> node_save_des["Confirmar Liberación (#btnSaveDesObs)"]
        node_save_des --> node_tx_des["Retirar Marca de Observado y Guardar Bitácora"]
        node_tx_des --> node_render

        node_decision -- "Consultar Historial" --> node_modal_log["Abrir Modal Historial SIOM (#modalSiomLog)"]
        node_modal_log --> node_view_log["Visualizar Cronología: Tipo, Fecha, Usuario, Motivo y Comentario"]
        node_view_log --> node_end(["🔴 Fin de Consulta Histórica"])

        node_decision -- "Descargar Expediente" --> node_download["Descargar Archivo Documental de Diseño"]
        node_download --> node_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Operaciones / Auditor
    participant UI as Consola Web (/banValSiom)
    participant BE as Controlador Backend (C_bandeja_validados_siom)
    participant MSiom as Gestor SIOM (m_bandeja_validados_siom)
    participant DB as Base de Datos

    U->>UI: 1. Selecciona parámetros de búsqueda y pulsa Filtrar
    UI->>BE: 2. Transmite solicitud de filtrado multicriterio
    BE->>MSiom: 3. Consultar órdenes validadas SIOM
    MSiom->>DB: 4. Ejecutar consulta sobre planobra, siom_obra, subproyecto, central y empresacolab
    DB-->>MSiom: 5. Retorna listado de órdenes y estados
    MSiom-->>BE: 6. Retorna conjunto de datos estructurado
    BE-->>UI: 7. Retorna HTML de grilla (#data-table)
    UI-->>U: 8. Renderiza órdenes en contenedor #contTabla

    U->>UI: 9. Selecciona orden y pulsa Observar
    UI->>U: 10. Despliega modal #modalObservar
    U->>UI: 11. Selecciona motivo (#selectMotivo), ingresa comentario y pulsa Guardar
    UI->>BE: 12. Transmite datos de observación (código SIOM, motivo, comentario)
    BE->>MSiom: 13. Iniciar transacción de registro de observación
    MSiom->>DB: 14. Insertar en siom_observados_log y actualizar siom_obra (estado_observado = 1)
    DB-->>MSiom: 15. Confirma actualización transaccional
    MSiom-->>BE: 16. Retorna confirmación de actualización exitosa
    BE-->>UI: 17. Retorna confirmación y grilla actualizada
    UI-->>U: 18. Cierra modal y refresca grilla con orden observada

    U->>UI: 19. Pulsa Ver Historial sobre una orden
    UI->>BE: 20. Solicita traza histórica de orden SIOM
    BE->>MSiom: 21. Consultar bitácora de estados
    MSiom->>DB: 22. Recuperar registros en siom_observados_log y usuario
    DB-->>MSiom: 23. Retorna cronología de auditoría
    MSiom-->>BE: 24. Retorna eventos históricos
    BE-->>UI: 25. Retorna tabla renderizada de auditoría
    UI-->>U: 26. Despliega modal #modalSiomLog con traza completa
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#cmbSubProyecto` | Selector Dropdown (`<select>`) | Catálogo oficial de subproyectos | Filtra órdenes por el subproyecto de infraestructura asignado. |
| `#cmbEcc` | Selector Dropdown (`<select>`) | Catálogo oficial de empresas colaboradoras | Filtra órdenes por la contrata o Empresa Colaboradora adjudicada. |
| `#cmbJefatura` | Selector Dropdown (`<select>`) | Catálogo oficial de jefaturas zonales | Filtra órdenes por el ámbito territorial o jefatura regional. |
| `#selectValidado` | Selector Dropdown (`<select>`) | Opciones: `VALIDANDO`, `APROBADA`, `OTROS` | Filtra órdenes por el estado operativo de validación en la plataforma SIOM. |
| `#selectSirope` | Selector Dropdown (`<select>`) | Opciones: `SI`, `NO` | Filtra órdenes según la existencia de trama registrada en el sistema SIROPE. |
| `#selectSituacion` | Selector Dropdown (`<select>`) | Opciones: `TODOS`, `PENDIENTE`, `OBSERVADO` | Filtra órdenes según su condición operativa de observación. |
| `#contTabla` | Contenedor Dinámico (`<div>`) | Grilla `#data-table` | Aloja el renderizado dinámico de la tabla principal de validados SIOM. |
| `#data-table` | Grilla Dinámica (`<table>`) | `siom_obra`, `planobra` | Despliega columnas: Situación, Itemplan, Indicador, SubProyecto, Jefatura, EECC, Estación, Código SIOM, Último Estado, Fecha Último Estado y Acciones. |
| `#modalObservar` | Diálogo Modal (`<div>`) | Formulario `#formSendObserOS` | Permite ingresar una observación sobre una orden SIOM seleccionada. |
| `#selectMotivo` | Selector Dropdown (`<select>`) | Catálogo `motivo_observacion_validacion` | Motivo tipificado de la observación; campo obligatorio validado por formulario. |
| `#idComentario` | Área de Texto (`<textarea>`) | Texto libre descriptivo | Comentario y justificación técnica de la observación; obligatorio. |
| `#btnSaveObs` | Botón Acción | Invocación backend de guardado | Guarda la observación en la bitácora y actualiza el estado de la orden. |
| `#modalDesObservar` | Diálogo Modal (`<div>`) | Formulario `#formSendDesObserOS` | Permite retirar la marca de observación ingresando la debida sustentación. |
| `#idComentarioDes` | Área de Texto (`<textarea>`) | Texto libre descriptivo | Sustento técnico de la liberación de observación; obligatorio. |
| `#btnSaveDesObs` | Botón Acción | Invocación backend de guardado | Guarda la liberación en la bitácora y desmarca la orden en base de datos. |
| `#modalSiomLog` | Diálogo Modal (`<div>`) | Contenedor `#contTablaSiom` | Despliega el registro cronológico histórico de observaciones y liberaciones. |
| `#contTablaSiom` | Contenedor Dinámico (`<div>`) | Bitácora `siom_observados_log` | Tabla de log con columnas: TIPO, FECHA, USUARIO, MOTIVO y COMENTARIO. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | La session expiro, vuelva a iniciar Sesion. |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 213 para Bandeja Validados SIOM |
| **Identificador de orden SIOM no válido** | `MSG-FIJ-213A` | `INVALID_ID_SIOM` | Integridad de Parámetros | Bloqueo de consulta histórica | ERROR idSiom No Valido |
| **Fallo en persistencia de observación** | `MSG-FIJ-213B` | `ERROR_INSERT_LOG` | Base de Datos Transaccional | Reversión de transacción | Ocurrio un error, refresque la pagina y vuelva a intentarlo |
| **Fallo en actualización de orden SIOM** | `MSG-FIJ-213C` | `ERROR_UPDATE_SIOM` | Base de Datos Transaccional | Reversión de transacción | Ocurrio un error, refresque la pagina y vuelva a intentarlo |
| **Motivo de observación no seleccionado** | `MSG-FIJ-213D` | `VALIDATION_EMPTY_MOTIVO` | Validación de Formulario | Bloqueo de envío de datos | (*) Debe seleccionar un Motivo. |
| **Comentario de observación vacío** | `MSG-FIJ-213E` | `VALIDATION_EMPTY_COMMENT` | Validación de Formulario | Bloqueo de envío de datos | (*) Debe Ingresar un comentario. |
| **Comentario de liberación vacío** | `MSG-FIJ-213F` | `VALIDATION_EMPTY_DES_COMMENT` | Validación de Formulario | Bloqueo de envío de datos | (*) Debe Ingresar un comentario. |
| **Registro exitoso de observación o liberación** | `MSG-FIJ-INF-213` | `SUCCESS_OPERATION` | Operaciones Fija | Confirmación y refresco de grilla | Se actualizo correctamente! |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **[`RN-GLO-001`](../../../../01_glosario/reglas_negocio/globales.md) (Auditoría Transaccional Obligatoria):** Todo evento de cambio en la situación operativa de una orden SIOM (observación o liberación) debe registrar traza inmutable en `siom_observados_log` consignando código SIOM, fecha, usuario responsable, motivo y comentario.
* **[`RN-GLO-002`](../../../../01_glosario/reglas_negocio/globales.md) (Control de Sesión y Autenticación Activa):** Requiere sesión activa y Permiso DB `213` (`Bandeja Validados SIOM`) vinculado al menú padre `237` en Módulo `2`.
* **[`RN-FIJ-001`](../../../../01_glosario/reglas_negocio/fija.md) (Validación de Ítem Plan y Estado Operativo):** Toda consulta y gestión sobre la orden exige la existencia de una obra válida en `planobra` en estado operativo no cancelado.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Control Operativo, Auditoría y Gestión de Incidencias en Validados SIOM (`HU-FIJ-001`)
* **Propósito Operativo:** Proveer una consola centralizada de consulta, seguimiento y gobierno de órdenes de trabajo validadas en SIOM para Red Fija, facilitando la auditoría de estados, la gestión de observaciones y liberaciones con bitácora inmutable, la consulta de expedientes de diseño y la trazabilidad histórica de eventos registrados en la plataforma SIOM.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `213` (`ADMINISTRADOR`, `TELEFONICA_DUO`, `GESTOR_VIP`, `DISENO`, `CAP`). Selección opcional de filtros por Empresa Colaboradora (`#cmbEcc`), Subproyecto (`#cmbSubProyecto`), Jefatura zonal (`#cmbJefatura`), Estado SIOM (`#selectValidado`), Sincronización SIROPE (`#selectSirope`) o Situación (`#selectSituacion`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado y Renderizado de Consola de Validados SIOM:** Evalúa los parámetros ingresados. Consulta las órdenes asociadas al Itemplan cruzando `planobra`, `siom_obra`, `subproyecto`, `central`, `empresacolab` y `estacion`. Renderiza la grilla `#data-table` con 11 columnas informativas detallando el estado de validación operativa y situación de observación.
  - **Eje 2: Gestión de Observaciones Operativas con Bitácora Inmutable:** Si una orden presenta incidencias, el operador abre el diálogo `#modalObservar`, selecciona un motivo válido de `motivo_observacion_validacion` e ingresa el comentario. El sistema inicia una transacción atómica: inserta la entrada en `siom_observados_log` (tipo 1 = OBSERVADO) y actualiza `siom_obra` (`estado_observado = 1`). Si alguna operación falla, revierte la transacción.
  - **Eje 3: Liberación de Observaciones (Desobservar):** Para registros observados subsanados, el operador activa `#modalDesObservar` e ingresa la justificación. El sistema ejecuta la transacción: inserta en `siom_observados_log` (tipo 2 = LIBERADO) y actualiza `siom_obra` (`estado_observado = 0`), refrescando la grilla.
  - **Eje 4: Auditoría y Visualización de Cronología Histórica SIOM:** Al seleccionar la acción de log para una orden, consulta las transiciones registradas en `siom_observados_log` cruzando con `usuario` y el catálogo de motivos, renderizando la cronología completa en `#modalSiomLog`.
  - **Eje 5: Descarga de Expedientes Técnicos de Diseño:** Permite recuperar y descargar el expediente documental de diseño vinculado a la obra para verificación técnica fuera de línea.
* **Resultado y Efecto de Negocio:** Control integral y transparente del proceso de validación SIOM, reduciendo discrepancias operativas y asegurando la consistencia documental antes del pase a liquidación y certificación.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `filtrarTablaSiom()`, `saveObservacionSiom()`, `saveDesObservacionSiom()` y `getDataSiom()` en `controllers/cf_siom_obra/C_bandeja_validados_siom.php`, vista `views/vf_siom_obra/v_bandeja_validados_siom.php`, script `public/js/js_siom_obra/jsBandejaValidadosSiom.js` y modelo `mf_siom_obra/m_bandeja_validados_siom.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Liquidación de Obras:** Las órdenes validadas sin observaciones pendientes avanzan a la fase de liquidación de materiales y mano de obra.
2. **Consola Detalle de Obra (`/detalleObra`):** Refleja la situación operativa y el historial de validación SIOM del Itemplan.
3. **Certificación y Facturación en SAP:** Los expedientes conformes permiten la emisión de hojas de entrada de servicios y certificación financiera.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta y Filtrado Exitoso de Órdenes Validadas SIOM (Happy Path)
* **Dado que** un Gestor de Operaciones con Permiso DB `213` accede a la consola `/banValSiom`,
* **Cuando** selecciona un Subproyecto y una Jefatura zonal y hace clic en el botón de filtrado,
* **Entonces** el sistema consulta los registros en base de datos y despliega la grilla consolidada `#data-table` con 11 columnas de información operativa con los estados SIOM actualizados.

#### Escenario 2: Registro Exitoso de Observación Operativa
* **Dado que** una orden en la grilla presenta inconsistencias técnicas,
* **Cuando** el usuario activa la opción de observar, selecciona un motivo en `#selectMotivo`, ingresa un comentario descriptivo en `#idComentario` y confirma el guardado,
* **Entonces** el sistema valida que los campos sean obligatorios, abre una transacción atómica, inserta el log en `siom_observados_log`, actualiza `estado_observado = 1` en `siom_obra`, cierra el modal `#modalObservar`, muestra el mensaje de confirmación `MSG-FIJ-INF-213` y refresca la grilla reflejando el estado observado.

#### Escenario 3: Liberación de Observación con Sustento
* **Dado que** una orden observada ha sido subsanada por la contrata,
* **Cuando** el gestor abre el modal `#modalDesObservar`, ingresa el sustento en `#idComentarioDes` y confirma el envío,
* **Entonces** el sistema inserta el registro de liberación en `siom_observados_log`, fija `estado_observado = 0` en `siom_obra`, cierra el modal y actualiza la fila a estado conforme.

#### Escenario 4: Control de Acceso por Permiso RBAC
* **Dado que** un usuario sin Permiso DB `213` intenta acceder a `/banValSiom`,
* **Cuando** la petición llega al orquestador backend,
* **Entonces** el sistema bloquea el acceso y notifica el mensaje formal `MSG-GLO-001` de acceso denegado.
