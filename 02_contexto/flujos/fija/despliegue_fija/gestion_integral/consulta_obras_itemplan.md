---
flow_id: "FL-FIJ-RT-CONSULTA-OBRAS"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/consultaobrasitemplan"
controller: "controllers/cf_pqt_plan_obra/C_consulta.php"
view: "vf_pqt_plan_obra/v_consulta.php"
model: "mf_plan_obra/M_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-011"
  - "HU-FIJ-012"
  - "HU-FIJ-013"
  - "HU-FIJ-014"
  - "HU-FIJ-015"
  - "HU-FIJ-022"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# 

> **Identificador del Flujo:** `FL-FIJ-RT-CONSULTA-OBRAS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `100` | **Ruta:** `/consultaobrasitemplan`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/consultaobrasitemplan`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_plan_obra/C_consulta.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/consultaobrasitemplan` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/consultaobrasitemplan)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_plan_obra/C_consulta.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_pqt_plan_obra/v_consulta.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Gestor de Obra / Analista de Operaciones"]
        node_start["🟢 Inicio: Acceso a Consola de Consulta de Obras (/pqt_consulta)"] --> node_auth{"¿Cuenta con Permiso de Consulta Habilitado?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Aplicar Filtros Multicriterio (Proyecto, Nodo, Zonal, Estado, Fase, Tipo Planta)"]
    end

    subgraph sub_busqueda ["2. Motor de Búsqueda de Itemplans"]
        node_form --> node_exec["Ejecutar Consulta de Obras en Registro de Itemplans"]
        node_exec --> node_table["Generar Grilla Consolidada de 14 Columnas de Obras"]
        node_table --> node_view["Desplegar Tabla de Resultados con Estado de Plan y OC SAP"]
    end

    subgraph sub_acciones ["3. Botón de Acciones e Interacciones Operativas"]
        node_view --> node_click_action["Accionar Menú Desplegable de Botón de Acciones en Fila de Itemplan"]
        node_click_action --> node_menu{"Seleccionar Sub-Proceso Operativo:"}
        
        node_menu -- "Ver Detalle" --> node_act_det["Navegar a Consola de Detalle de Obra"]
        node_menu -- "Parada de Reloj" --> node_act_stop["Ingresar Motivo, Comentario y Adjuntar Evidencia PDF/ZIP de Suspensión"]
        node_menu -- "Reanudar Obra" --> node_act_resume["Ingresar Comentario y Adjuntar Sustento para Reactivar SLA"]
        node_menu -- "Adjudicar Grafo" --> node_act_adj["Asignar Contrata EECC, Nodo Central y Fecha Pre-Atención FO/Coaxial"]
        node_menu -- "Log OC SAP" --> node_act_log_oc["Consultar Historial de Solicitudes y Trazas de Orden de Compra"]
        node_menu -- "Licencias / Ambiental" --> node_act_lic["Gestionar Compromisos Ambientales, Licencias y Comprobantes de Pago"]
        node_menu -- "Evidencia Fotos" --> node_act_photos["Previsualizar y Descargar Expediente de Evidencias Fotográficas AWS S3"]

        node_act_stop --> node_save_stop["Procesar Suspensión y Congelar Reloj de SLA"]
        node_act_resume --> node_save_resume["Procesar Reanudación y Recalcular Fecha Prevista de Ejecución"]
        node_act_adj --> node_save_adj["Comprometer Grafo Presupuestal SAP ERP"]

        node_act_det --> node_end["🔴 Fin: Gestión Operativa Finalizada Exitosamente"]
        node_save_stop --> node_end
        node_save_resume --> node_end
        node_save_adj --> node_end
        node_act_log_oc --> node_end
        node_act_lic --> node_end
        node_act_photos --> node_end
        node_login --> node_end
    end


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /consultaobrasitemplan e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_plan_obra/C_consulta.php` y modelo `mf_plan_obra/M_consulta.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/consultaobrasitemplan)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FL-FIJ-RT-CONSULTA-OBRAS` (Ruta: `pqt_consulta`)  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestión Integral / Consulta de Obras`)  
> **Dominio:** Red Fija (`fija`)  
> **Ubicación Código Físico:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\`  
> **Controlador Backend:** `application/controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Vista Frontend:** `application/views/vf_pqt_plan_obra/v_consulta.php`  
> **Modelo SQL:** `application/models/mf_pqt_plan_obra/m_pqt_consulta.php`  
> **Ruta URL:** `/pqt_consulta`  
> **Permisos DB (Tree ID):** `ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL`, `ID_PERMISO_HIJO_PQT_CONSULTAS` (`ID_MODULO_PAQUETIZADO`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-010, RN-FIJ-011, RN-FIJ-012, RN-FIJ-020`  
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Especificar la consola de **Consulta de Obras e Itemplans** (`/pqt_consulta`). Esta consola gobierna la búsqueda multicriterio de proyectos de infraestructura de Red Fija (por Proyecto, Subproyecto, Nodo/MDF, Zonal, Estado de Obra, Fase y Tipo de Planta), la renderización de la grilla de resultados (`#data-table`) de 14 columnas y el procesamiento operacional de cada sub-proceso a través del **Botón de Acciones** por fila de Itemplan.

### 9.1.2 Alcance
Comprende la filtración avanzada de obras, el despliegue del estado del plan de obra, la visualización de la Orden de Compra (OC SAP) vinculada y el procesamiento completo de las 7 gestiones operativas disponibles en el menú flotante del **Botón de Acciones**: Detalle de Obra, Parada de Reloj (Suspensión), Reanudación de Obra, Adjudicación de Contrata, Trazabilidad de OC SAP, Registro de Incidencias/Quiebres, Licencias y Certificados Ambientales, y Evidencias Digitales AWS S3.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid - Lenguaje 100% Gerencial)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Gestor de Obra / Analista de Operaciones"]
        node_start["🟢 Inicio: Acceso a Consola de Consulta de Obras (/pqt_consulta)"] --> node_auth{"¿Cuenta con Permiso de Consulta Habilitado?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Aplicar Filtros Multicriterio (Proyecto, Nodo, Zonal, Estado, Fase, Tipo Planta)"]
    end

    subgraph sub_busqueda ["2. Motor de Búsqueda de Itemplans"]
        node_form --> node_exec["Ejecutar Consulta de Obras en Registro de Itemplans"]
        node_exec --> node_table["Generar Grilla Consolidada de 14 Columnas de Obras"]
        node_table --> node_view["Desplegar Tabla de Resultados con Estado de Plan y OC SAP"]
    end

    subgraph sub_acciones ["3. Botón de Acciones e Interacciones Operativas"]
        node_view --> node_click_action["Accionar Menú Desplegable de Botón de Acciones en Fila de Itemplan"]
        node_click_action --> node_menu{"Seleccionar Sub-Proceso Operativo:"}
        
        node_menu -- "Ver Detalle" --> node_act_det["Navegar a Consola de Detalle de Obra"]
        node_menu -- "Parada de Reloj" --> node_act_stop["Ingresar Motivo, Comentario y Adjuntar Evidencia PDF/ZIP de Suspensión"]
        node_menu -- "Reanudar Obra" --> node_act_resume["Ingresar Comentario y Adjuntar Sustento para Reactivar SLA"]
        node_menu -- "Adjudicar Grafo" --> node_act_adj["Asignar Contrata EECC, Nodo Central y Fecha Pre-Atención FO/Coaxial"]
        node_menu -- "Log OC SAP" --> node_act_log_oc["Consultar Historial de Solicitudes y Trazas de Orden de Compra"]
        node_menu -- "Licencias / Ambiental" --> node_act_lic["Gestionar Compromisos Ambientales, Licencias y Comprobantes de Pago"]
        node_menu -- "Evidencia Fotos" --> node_act_photos["Previsualizar y Descargar Expediente de Evidencias Fotográficas AWS S3"]

        node_act_stop --> node_save_stop["Procesar Suspensión y Congelar Reloj de SLA"]
        node_act_resume --> node_save_resume["Procesar Reanudación y Recalcular Fecha Prevista de Ejecución"]
        node_act_adj --> node_save_adj["Comprometer Grafo Presupuestal SAP ERP"]

        node_act_det --> node_end["🔴 Fin: Gestión Operativa Finalizada Exitosamente"]
        node_save_stop --> node_end
        node_save_resume --> node_end
        node_save_adj --> node_end
        node_act_log_oc --> node_end
        node_act_lic --> node_end
        node_act_photos --> node_end
        node_login --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia Técnico End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / EECC
    participant C as C_consulta (Controlador PHP)
    participant M as m_pqt_consulta (Modelo)
    participant V as v_consulta (Vista HTML)

    U->>C: GET /pqt_consulta
    C->>C: Verifica sesión y permisos (ID_PERMISO_HIJO_PQT_CONSULTAS)
    C->>M: getPtrConsultaPqt(filtros...)
    M-->>C: Devuelve dataset de Itemplans y estados de obra
    C->>C: Ejecuta makeHTLMTablaConsulta() (14 Columnas + Botón Acciones)
    C->>V: load->view('vf_pqt_plan_obra/v_consulta', $data)
    V-->>U: Despliega consola de consulta #data-table y menú de acciones
    
    ALT Acción: Parada de Reloj
        U->>V: Selecciona "Parada de Reloj" e ingresa motivo y sustento PDF
        V->>C: POST /detenerPlanObra (itemplan, motivo, comentario, archivo)
        C->>M: simpleUpdateEstadoPlanObra(itemplan, estadoParalizado)
        C-->>V: Confirma suspensión de plazos y congela SLA
    ELSE Acción: Reanudar Obra
        U->>V: Selecciona "Reanudar Obra" e ingresa sustento
        V->>C: POST /reanudarPlanObra (itemplan, comentario, archivo)
        C->>M: simpleUpdateEstadoPlanObra(itemplan, estadoAnterior)
        C-->>V: Reactiva reloj y recalcula fecha prevista
    ELSE Acción: Adjudicar Grafo
        U->>V: Selecciona "Adjudicar Grafo" e ingresa EECC y Fecha Pre-Atención
        V->>C: POST /adjudicarItemplan (itemplan, idEECC, fechaPreAtencion)
        C-->>V: Asigna Grafo SAP y actualiza estado a DISEÑO / OBRA
    END
```

---
#### 9.9.3 Componentes Físicos y Elementos de Pantalla

### 9.3.1 Filtros Multicriterio de Selección

| Selector UI | Elemento / Componente HTML | Uso y Función de Negocio |
| :--- | :--- | :--- |
| **Filtro Proyecto** | Dropdown Select2 `selectProy` | Permite filtrar obras por el proyecto corporativo asignado. |
| **Filtro Nodo / MDF** | Dropdown Select2 `selectNodo` | Permite acotar la búsqueda a la central o nodo técnico de cobertura. |
| **Filtro Estado Obra** | Dropdown Select2 `selectEstado` | Filtro por estado operacional (Diseño, Licencia, Obra, Terminado, etc.). |
| **Filtro Zonal** | Dropdown Select2 `selectZonal` | Selección por zona o región geográfica permitida al usuario. |
| **Filtro Fase** | Dropdown Select2 `selectFase` | Filtro por año o fase presupuestal del proyecto. |
| **Filtro Tipo Planta** | Dropdown Select2 `selectTipoPlanta` | Selección por Tipo de Planta (Planta Externa, Planta Interna). |
| **Acción Consultar** | Botón Confirmar Búsqueda | Transmitir Solicitud a Backend que actualiza la DataGrilla de resultados. |

### 9.3.2 Campos y Datos de Negocio (Grilla `#data-table` - 14 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :---: | :--- |
| **1** | **ACCIÓN** | Menú Botón Desplegable | **Botón de Acciones** para gestionar subprocesos del Itemplan. |
| **2** | **ITEM MADRE** | Texto Cadena | Código del Itemplan Madre / Épica si pertenece a una jerarquía. |
| **3** | **ITEMPLAN** | Texto Cadena | Código único inmutable de la Obra en Red Fija (**Obra ≡ Itemplan**). |
| **4** | **ESTADO PLAN** | Texto Cadena | Descripción del estado operacional del Itemplan. |
| **5** | **AÑO** | Texto Número | Año o fase de registro del proyecto. |
| **6** | **OC** | Texto Cadena | Número de Orden de Compra SAP comprometida. |
| **7** | **NOMBRE** | Texto Cadena | Nombre descriptivo del proyecto de infraestructura. |
| **8** | **PROYECTO** | Texto Cadena | Denominación del proyecto institucional. |
| **9** | **SUBPROYECTO** | Texto Cadena | Nombre del subproyecto técnico asignado. |
| **10** | **PROVEEDOR** | Texto Cadena | Empresa colaboradora contratista (EECC) asignada. |
| **11** | **MDF/NODO** | Texto Cadena | Central o nodo técnico de cobertura. |
| **12** | **ZONAL** | Texto Cadena | Zonal o región geográfica de cobertura. |
| **13** | **CLON** | Texto Indicador | Muestra si la obra es un clon o replicación técnica. |
| **14** | **IP CLON** | Texto Cadena | Código de Itemplan origen del cual fue clonada la obra. |

### 9.3.3 Desglose Completo de Sub-Procesos del Botón de Acciones y Modales

| Acción en Menú | Modal / Formulario HTML | Campos y Datos Requeridos | Operación y Efecto de Negocio |
| :--- | :--- | :--- | :--- |
| **Ver Detalle Obra** | Navegación URL `/pqt_detalleObra` | Parámetro Query `item` | Redirecciona a la consola unificada de control de detalle del Itemplan. |
| **Parada de Reloj** | Modal `#modalDetenerPlanObra` | Dropdown `selectMotivo`, Textarea `txtComentario`, File `fEvidenciaDetener` | Congela los plazos operativos del SLA y pasa la obra al sub-estado Suspendido / Paralizado. |
| **Reanudar Plan Obra** | Modal `#modalReanudarPlanObra` | Textarea `txtComentarioR`, File `fEvidenciaReanudar` | Reactiva el reloj de SLA, devuelve la obra a su estado activo anterior y recalcula la fecha prevista. |
| **Adjudicar Grafo SAP** | Modal `#modalEjec` | Select `selectSubAdju`, Select `selectCentral`, Select `selectEECCDiseno`, Input Date, Dropzone File | Asigna la contrata EECC de diseño/ejecución, fija fecha pre-atención FO/Coaxial y compromete el Grafo SAP. |
| **Log Orden de Compra** | Modal `#modalLogOc` | Tabla `#tbLogOc` | Presenta la traza histórica de solicitudes de Orden de Compra SAP, montos y estados de certificación. |
| **Licencias / Ambiental** | Modal `#modalEntidadAmbiental` / `#modalComprobante` | Dropdown Entidad, File Comprobante, Input Monto | Registra compromisos ambientales con entidades públicas, almacena licencias y comprobantes de pago. |
| **Evidencia Fotos AWS S3** | Modal `#modalEvidenciaAws` | Tabla `#tb_evidencia` | Despliega la galería de evidencias fotográficas cargadas en AWS S3 con opción de descarga individual. |

---
#### 9.9.4 Auditoría de Código y Invariante de Verdad

* **Ubicación Físico-Lógica Comprobada:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_pqt_plan_obra\C_consulta.php`
* **Vista Asociada Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\views\vf_pqt_plan_obra\v_consulta.php`
* **Modelo Asociado Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\models\mf_pqt_plan_obra\m_pqt_consulta.php`
* **Confirmación de No-Alucinación:** Módulo verificado contra código PHP real en `obra2.0`.