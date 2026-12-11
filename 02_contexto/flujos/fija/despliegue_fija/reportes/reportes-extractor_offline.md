---
flow_id: "FL-FIJ-RT-RELOAD_ALL_REPORT"
name: "Flujo Oficial de Actualización de Reportes Offline"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-231"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-260"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/reloadAllReport"
  permission_db_id: 280
  controller: "cf_tranferencias/C_tranferencia_wu_reload_reports.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_reloadAllReport.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Actualización de Reportes Offline (`/reloadAllReport`)

> **Identificador del Flujo:** `FL-FIJ-RT-RELOAD_ALL_REPORT`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PADRE-231`](../maestro_despliegue_fija.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_wu_reload_reports.php`  
> **Permiso DB:** `Permiso DB 280: "Actualizar Reportes OFF LINE"` (Módulo: `2 - Red Fija`, Menú Padre: `231 - Reportes`). Perfiles autorizados: `ADMINISTRADOR (4)`, `CAP (45)`, `SOPORTE (101)`  
> **Ruta Endpoint:** `/reloadAllReport`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-260`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador C_tranferencia_wu_reload_reports.php, vista v_tranferencia_wu_reload_reports.php y controlador backend C_carga_archivo_robot_reload.php)*

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, orquesta y gobierna la ejecución por lotes y regeneración periódica de los repositorios y datasets de reportes offline para la plataforma Plan Obra 2.0 (Red Fija). Debido a la alta concurrencia operativa y la densa volumetría de transacciones diarias en despliegue de infraestructura fija, la extracción analítica directa sobre las tablas operacionales en tiempo real generaría contención de recursos. Por consiguiente, a través de la consola unificada `/reloadAllReport`, los administradores y analistas de soporte técnico disparan la secuencia de 21 fases operativas automatizadas: ingesta de archivos maestros FTP (postes, acometidas, CTO externo/interno, cableado PKP, cámaras, ductos, CTO construido SIROPE, órdenes de trabajo OT, UIP FTTH y predios verticales), consolidación de detalles de obras, liquidación acumulada de mano de obra y materiales (incluyendo proyectos PangeaCo), reportes de diagnóstico PEP SISEGO y actualización masiva de reservas de cotización, garantizando la consistencia y disponibilidad ininterrumpida de información para la toma de decisiones gerenciales.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Administrador de Sistema (ADMINISTRADOR) | Analista de Soporte Técnico (SOPORTE) | Gestor de Control y Calidad (CAP) | Gestor de Obra / Consulta (GESTOR_OBRA) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Actualización Offline** | **A / R** | R | C | I | **S** (Valida Permiso DB 280, Menú Padre 231) |
| **2. Disparo de Secuencia Orquestada (21 Fases)** | **A / R** | R | C | I | **S** (Inicia ejecución batch asíncrona) |
| **3. Procesamiento e Ingesta de Archivos FTP** | C | C | I | I | **S** (Parsea e inyecta archivos de infraestructura externa) |
| **4. Regeneración de Datasets Agregados y PO** | C | C | I | I | **S** (Calcula saldos MO/MAT y reservas de cotización) |
| **5. Monitoreo Visual del Progreso y Diagnóstico** | R | **A / R** | C | I | **S** (Actualiza medidor circular y grilla de auditoría) |
| **6. Cierre Transaccional y Refresco de Datos** | **A / R** | R | C | I | **S** (Emite alerta de éxito y consolida bitácora WU) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El operador debe poseer sesión activa y contar con el **Permiso DB ID: 280** (`Actualizar Reportes OFF LINE`), dependiente del menú padre `231` en el Módulo Paquetizado Red Fija (`2`). Perfiles SSOT habilitados: `ADMINISTRADOR (4)`, `CAP (45)`, `SOPORTE (101)`.
2. **Ventana Operativa y Restricción de Concurrencia:** La ejecución del proceso demanda una ventana estimada de 20 a 30 minutos. Los operadores deben abstenerse de realizar modificaciones transaccionales concurrentes sobre obras mientras la actualización se encuentre en progreso.
3. **Disponibilidad de Archivos Maestros en Servidor:** Los archivos CSV/TXT generados por robots y extracciones nocturnas deben estar depositados en los directorios asignados del servidor (carpetas de insumos SIROPE, OT y FTTH) con peso superior a cero bytes.
4. **Catálogos y Tablas Base Operativas:** Disponibilidad íntegra de las tablas maestras de obras (`planobra`), órdenes de pedido (`planobra_po`), detalle de partidas (`planobra_po_detalle_partida`) y configuración de proyectos de Red Fija.

### 2.2 Secuencia Oficial de las 21 Fases de Actualización de Reportes
| Fase | Endpoint / Acción | Catálogo / Objeto Procesado | Porcentaje (%) | Descripción y Efecto de Negocio |
|:---:|---|---|:---:|---|
| 01 | `procesarFilePostes` | Insumo FTP Postes Tipo OT | 1% | Lectura e ingesta del archivo de postes de infraestructura externa. |
| 02 | `subirArchivoAcometida` | Insumo FTP Acometida | 5% | Carga y parseo de cables y conteo de acometidas por orden de trabajo. |
| 03 | `subirArchivoCtoExterno` | Insumo FTP CTO Externo | 10% | Registro de cajas terminales ópticas en postes y trazado exterior. |
| 04 | `subirArchivoCtoDentro` | Insumo FTP CTO Interno | 15% | Carga de registros de cajas terminales ópticas en interiores de predios. |
| 05 | `subirArchivoCableadoPkp` | Insumo FTP Cableado PKP | 20% | Procesamiento de metrajes y tendidos de cableado paquetizado. |
| 06 | `procesarFileCamaras` | Insumo FTP Cámaras Subterráneas | 25% | Ingesta de cámaras y canalizaciones subterráneas de red. |
| 07 | `procesarFileDuctos` | Insumo FTP Ductería | 30% | Carga de ocupación de ductos y canalizaciones físicas de planta externa. |
| 08 | `procesarFileCtoConstruido` | Insumo CTO Construido SIROPE | 35% | Conciliación de cajas terminales ópticas certificadas en SIROPE. |
| 09 | `procesarFileOT` | Insumo Maestro de OT | 40% | Carga de estados de órdenes de trabajo de campo por proyecto. |
| 10 | `procesarFileUips` | Insumo UIP FTTH | 45% | Conciliación de unidades inmobiliarias potenciales FTTH. |
| 11 | `cargaEdificio` | Insumo CTO Edificios | 50% | Ingesta de cajas terminales en predios verticales y condominios. |
| 12 | `up7` | Consolidación Fase 1 Archivos | 55% | Cierre de carga de archivos maestros y depuración de temporales. |
| 13 | `up9` | Detalle Plan Agregado | 60% | Regeneración del archivo analítico consolidado de detalle de obras. |
| 14 | `up10` | Lote de Extracción 1 | 65% | Agrupación analítica de obras en diseño y licencias. |
| 15 | `up20` | Lote de Extracción 2 | 70% | Agrupación analítica de obras en construcción y certificación. |
| 16 | `cargaMo` | Saldos Mano de Obra (MO) | 75% | Consolidación y cómputo de importes valorizados de mano de obra. |
| 17 | `cargaMat` | Saldos de Materiales (MAT) | 80% | Consolidación y cómputo de consumos valorizados de materiales de red. |
| 18 | `cargaMatPan` | Materiales PangeaCo | 85% | Carga y cómputo de inventarios de materiales para obras PangeaCo. |
| 19 | `getCargaMoPangeaco` | Mano de Obra PangeaCo | 90% | Liquidación analítica de mano de obra en proyectos compartidos PangeaCo. |
| 20 | `repDiagPEPSisego` | Diagnóstico PEP SISEGO | 95% | Auditoría y cruce de coherencia entre bolsas PEP y códigos SISEGO. |
| 21 | `updateReservas` | Reservas de Cotización | 100% | Actualización masiva de reservas presupuestales en cotizaciones activas. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Actualización de Reportes Offline
1. **Paso 1 (Acceso a la Consola Operativa):** El analista autenticado con Permiso DB `280` ingresa a `/reloadAllReport`. El sistema verifica credenciales y renderiza la consola central con el indicador de progreso circular en 0% (`#valuePie`) y las instrucciones operativas.
2. **Paso 2 (Disparo de la Regeneración Masiva):** El usuario hace clic en el botón `#btnGenerarArchivos` ("Actualizar Reportes").
3. **Paso 3 (Bloqueo Preventivo y Arranque):** El sistema deshabilita las acciones concurrentes, activa el monitor circular `#contProgres` y despacha secuencialmente las llamadas asíncronas de las 21 fases operativas.
4. **Paso 4 (Ejecución y Monitoreo de Fases 1 a 11):** El orquestador ejecuta la ingesta de archivos FTP de postes, acometidas, cajas ópticas, cableados, ductos, cámaras, OT, UIP y predios verticales. En cada fase completada, actualiza la aguja de porcentaje en pantalla y añade una fila informativa a la grilla de auditoría `#tablaMensajesAcciones`.
5. **Paso 5 (Consolidación y Liquidación de Fases 12 a 21):** El motor procede con el recálculo analítico de detalle de planes, cómputo de importes de mano de obra y materiales, datasets PangeaCo, cruce PEP SISEGO y reservas presupuestales.
6. **Paso 6 (Cierre Transaccional y Notificación):** Al alcanzar el 100%, el sistema asienta la bitácora transaccional, despliega un cuadro de diálogo confirmando la transferencia exitosa y reinicia la vista para reflejar el estado actualizado.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio: Acceso y Validación de Seguridad"]
        node_start(["🟢 Inicio: Acceso a Consola de Reportes Offline"]) --> node_auth{"❓ ¿Sesión y Permiso DB 280 válidos?"}
        node_auth -- "No" --> node_err_auth["🔴 Bloqueo de Acceso (MSG-GLO-001)"]
        node_auth -- "Sí" --> node_ui["Cargar Consola de Actualización (/reloadAllReport)"]
    end

    subgraph ORQUESTACION["Fase 1: Disparo y Monitoreo Secuencial"]
        node_ui --> node_click["Operador hace clic en Actualizar Reportes (#btnGenerarArchivos)"]
        node_click --> node_lock["Bloquear Interfaz y Habilitar Medidor de Progreso (#contProgres)"]
        node_lock --> node_seq_ftp["Ejecutar Secuencia de Ingesta FTP: Postes, Acometidas, CTO y Cámaras (Fases 1 a 11)"]
        node_seq_ftp --> node_audit_step["Registrar Avance en Tabla de Auditoría (#tablaMensajesAcciones)"]
    end

    subgraph CONSOLIDACION["Fase 2: Consolidación y Recálculo Analítico"]
        node_audit_step --> node_calc_po["Regenerar Datasets de Obras y Saldos MO / MAT (Fases 12 a 17)"]
        node_calc_po --> node_pangeaco["Procesar Indicadores de Materiales y MO PangeaCo (Fases 18 y 19)"]
        node_pangeaco --> node_pep_res["Generar Diagnóstico PEP SISEGO y Actualizar Reservas (Fases 20 y 21)"]
        node_pep_res --> node_eval_res{"❓ ¿Todas las fases concluyeron sin error?"}
        node_eval_res -- "No" --> node_err_proc["Resaltar Error Operativo en Pantalla (MSG-FIJ-ERR-001)"]
        node_eval_res -- "Sí" --> node_log_wu["Asentar Bitácora de Auditoría en Repositorio de Transferencias"]
    end

    subgraph FIN["Cierre del Proceso"]
        node_log_wu --> node_swal["Desplegar Cuadro de Diálogo Exitoso (MSG-FIJ-INF-001)"]
        node_swal --> node_end(["🔴 Fin: Repositorios Offline Actualizados"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor OP as Analista de Soporte / Administrador (ADMINISTRADOR / SOPORTE)
    participant UI as Consola Web (/reloadAllReport)
    participant BE as Orquestador de Transferencias (C_tranferencia_wu_reload_reports)
    participant BKR as Controlador de Carga Robot (C_carga_archivo_robot_reload)
    participant BKP as Controlador de Carga PO (C_carga_po)
    participant DB as Base de Datos Transaccional

    OP->>UI: 1. Accede a /reloadAllReport y pulsa Actualizar Reportes (#btnGenerarArchivos)
    UI->>UI: 2. Inicia animación de progreso circular (#contProgres) en 1%
    UI->>BKR: 3. Solicita ejecución de fase 1 (procesarFilePostes)
    BKR->>DB: 4. Lee archivo de postes e inyecta registros en base de datos
    DB-->>BKR: 5. Retorna confirmación de carga de postes
    BKR-->>UI: 6. Responde éxito (error: 0) y mensaje de fase
    UI->>UI: 7. Actualiza indicador visual a 1% y agrega fila en #tablaMensajesAcciones
    
    UI->>BKR: 8. Despacha progresivamente fases 2 a 11 (Acometidas, CTOs, Ductos, Cámaras, OT, UIP, Edificios)
    BKR->>DB: 9. Procesa e indexa estructuras de planta externa
    DB-->>BKR: 10. Confirma inserción de lotes
    BKR-->>UI: 11. Notifica avance secuencial (hasta 50%)
    
    UI->>BE: 12. Ejecuta consolidación de obras (up7, up9, up10, up20)
    BE->>DB: 13. Regenera tablas analíticas de detalle de planes
    DB-->>BE: 14. Confirma actualización de detalleplan
    BE-->>UI: 15. Notifica avance (hasta 70%)
    
    UI->>BKP: 16. Despacha liquidación de MO y Materiales Fija y PangeaCo (cargaMo, cargaMat, cargaMatPan, getCargaMoPangeaco)
    BKP->>DB: 17. Consolida montos valorizados
    DB-->>BKP: 18. Retorna saldos liquidados
    BKP-->>UI: 19. Actualiza avance a 90%
    
    UI->>BE: 20. Ejecuta reporte diagnóstico PEP SISEGO (repDiagPEPSisego)
    BE-->>UI: 21. Retorna confirmación (95%)
    
    UI->>BKR: 22. Ejecuta actualización final de reservas de cotización (updateReservas)
    BKR->>DB: 23. Inyecta reservas actualizadas y asienta bitácora de auditoría
    DB-->>BKR: 24. Confirma transacción definitiva
    BKR-->>UI: 25. Responde finalización exitosa (100%)
    UI-->>OP: 26. Despliega cuadro de diálogo confirmando transferencia exitosa
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#btnGenerarArchivos` | Botón de Acción Principal | Función orquestadora `generarArchivosCSV2()` | Dispara la secuencia asíncrona de 21 fases operativas para regeneración de reportes offline. |
| `#contProgres` | Contenedor Visual | Animación Circular EasyPieChart | Aloja el medidor circular interactivo que grafica el porcentaje de avance de 0% a 100%. |
| `#valuePie` | Etiqueta / Contador | Valor porcentual entero (0 - 100) | Muestra el valor numérico exacto de avance de la tarea en curso. |
| `#respuesta` | Contenedor Informativo | Notificaciones del proceso | Despliega la glosa descriptiva de la fase activa con conteo de pasos (`actual / total`). |
| `#tablaMensajesAcciones` | Tabla Dinámica | Mensajes y respuestas del servidor | Registra el histórico de cada fase ejecutada con columnas: `Mensaje` y `Detalle`. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección a login | La sesión ha expirado, recargue la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 280 para Actualizar Reportes OFF LINE |
| **Archivo maestro FTP no encontrado** | `MSG-FIJ-001` | `FILE_NOT_FOUND` | Integración / Almacenamiento | Interrupción de fase | Archivo no encontrado en el servidor para procesar |
| **Archivo origen corrupto o vacío** | `MSG-FIJ-002` | `EMPTY_FILE` | Integridad de Datos | Notificación en grilla | El archivo cargado no contiene registros para procesar |
| **Falla en procesamiento de registros** | `MSG-FIJ-003` | `PROCESSING_ERROR` | Motor Transaccional | Detención de secuencia | Error al procesar datos del archivo en el sistema |
| **Falla en comunicación de red** | `MSG-FIJ-ERR-001` | `AJAX_COMMUNICATION_ERROR` | Conectividad y Red | Notificación en pantalla | Error en la solicitud AJAX |
| **Finalización exitosa del proceso** | `MSG-FIJ-INF-001` | `SUCCESS_RELOAD` | Soporte Técnico / Operaciones | Cuadro de diálogo modal | Se realizó correctamente la transferencia de WU |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Auditoría Transaccional Obligatoria):** Todo proceso masivo de regeneración de reportes debe asentar fecha, usuario y resultado en la bitácora transaccional de transferencias.
* **`RN-GLO-002` (Control de Sesión y Autenticación Activa):** Requiere sesión activa y Permiso DB `280` (`Actualizar Reportes OFF LINE`) dependiente del menú padre `231` en el Módulo `2` (Red Fija).
* **`RN-FIJ-001` (Validación de Integridad y Consistencia de Obras Fija):** Las liquidaciones y reportes agregados consolidan exclusivamente registros con consistencia estructural en `planobra`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación Asíncrona y Regeneración Masiva de Reportes Offline (`HU-FIJ-260`)
* **Propósito Operativo:** Proveer una consola centralizada de orquestación y monitoreo para ejecutar secuencialmente las 21 fases de ingesta de archivos maestros FTP, cálculo agregado de órdenes de pedido de mano de obra y materiales, liquidación de indicadores PangeaCo, conciliación PEP SISEGO y actualización masiva de reservas presupuestales, garantizando la disponibilidad de datasets analíticos sin degradar el rendimiento transaccional de la base de datos principal.
* **Criterios de Entrada:** Usuario con sesión vigente y Permiso DB `280` (`ADMINISTRADOR`, `CAP`, `SOPORTE`). Presencia física de los archivos de extracción en los repositorios designados del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Ingesta y Validación Secuencial de Archivos Maestros FTP:** Al pulsar `#btnGenerarArchivos`, despacha en orden determinista las primeras 11 fases (postes, acometidas, CTO externo, CTO interno, cableado PKP, cámaras, ductos, CTO construido SIROPE, OT, UIP y predios verticales). Inspecciona el tamaño del archivo (`filesize > 0`), extrae las variables del último archivo por patrón cronológico y vuelca la información en las tablas maestras correspondientes.
  - **Eje 2: Agregación Analítica de Detalle de Planes y Saldos Económicos:** En las fases 12 a 17, el sistema ejecuta la consolidación de tablas agregadas de obras, actualiza la distribución presupuestal de detalle de planes y computa los montos valorizados de mano de obra (`cargaMo`) y materiales (`cargaMat`).
  - **Eje 3: Liquidación de Proyectos PangeaCo, Auditoría PEP SISEGO y Cierre:** En las fases 18 a 21, procesa los inventarios de materiales y mano de obra para despliegues PangeaCo, genera el informe de conciliación de bolsas presupuestales PEP contra códigos SISEGO y actualiza masivamente las reservas de cotización activas. Cada fase exitosa añade un registro a `#tablaMensajesAcciones` e incrementa la barra circular `#contProgres`. Tras culminar la fase 21, emite el cuadro modal `MSG-FIJ-INF-001` y asienta el log de auditoría.
* **Resultado y Efecto de Negocio:** Actualización íntegra de los repositorios de consulta analítica y reportería gerencial, eliminando bloqueos en tablas operacionales y asegurando la sincronización diaria de costos de obra y avances físicos.
* 📌 *Traza Legacy de Verificación:* Controlador `cf_tranferencias/C_tranferencia_wu_reload_reports.php`, vista `vf_tranferencias/v_tranferencia_wu_reload_reports.php`, métodos `procesarArchivoPostes()`, `subirArchivoAcometida()`, `subirArchivoCtoExterno()`, `subirArchivoCtoDentro()`, `subirArchivoCableadoPkp()`, `procesarArchivoCamaras()`, `subirArchivoDuctos()`, `subirArchivoCotizaSiropeCto()`, `subirArchivoUipsFTTH()` e `insertReservasCotizacion()` en `cf_cotizacion/C_carga_archivo_robot_reload.php`, y métodos en `cf_carga_offline/C_carga_po.php` y `cf_tranferencias/C_tranferencia_wu.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola General de Reportes Fija (`/consolaReportes`):** Los tableros de control y filtros multicriterio consumen los datasets offline regenerados para graficar métricas de avance y ejecución presupuestal.
2. **Extractor de Datos Operacionales (`/extractorReportes`):** Permite descargas de grandes volúmenes de datos consolidados sin impactar el rendimiento transaccional.
3. **Módulo de Auditoría Financiera y Certificación:** Dispone de los importes acumulados de mano de obra y materiales para validaciones cruzadas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Ejecución Completa y Secuencial de las 21 Fases (Happy Path)
* **Dado que** un Administrador (`ADMINISTRADOR`) con Permiso DB `280` accede a `/reloadAllReport`,
* **Cuando** hace clic en el botón `"Actualizar Reportes"`,
* **Entonces** el sistema inicia la ejecución en segundo plano, actualiza de manera incremental el medidor circular `#contProgres` desde 1% hasta 100%, añade las 21 entradas correspondientes en `#tablaMensajesAcciones`, culmina con el mensaje de confirmación `"Se realizó correctamente la transferencia de WU"` (`MSG-FIJ-INF-001`) y registra la auditoría transaccional.

#### Escenario 2: Interrupción por Archivo Maestro No Encontrado
* **Dado que** uno de los archivos FTP requeridos en la fase 3 (CTO Externo) no existe en el repositorio del servidor,
* **Cuando** el orquestador intenta procesar dicha fase,
* **Entonces** el sistema captura la excepción, detiene la secuencia para prevenir inconsistencias en cascada, despliega el detalle de la falla en la fila correspondiente de `#tablaMensajesAcciones` y notifica al operador para su verificación con el área de infraestructura.

#### Escenario 3: Bloqueo de Acceso por Permiso Insuficiente
* **Dado que** un usuario sin Permiso DB `280` intenta navegar directamente a la URL `/reloadAllReport`,
* **Cuando** la petición es evaluada por el controlador,
* **Entonces** el sistema deniega el acceso de forma inmediata y redirige a la pantalla de autenticación formal conforme a la regla `RN-GLO-002`.

