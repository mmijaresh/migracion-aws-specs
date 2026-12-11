---
flow_id: "FL-FIJ-SUB-REPDIAGPEPSISEGO"
name: "Lote 20: Diagnóstico y Conciliación PEP Sisego"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-RT-RELOADALLREPORT"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-FIJ-255"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/repDiagPEPSisego"
  permission_db_id: 280
  controller: "cf_tranferencias/C_tranferencia_wu/generarReporteDiagnosticoPep"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repDiagPEPSisego.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 20: Diagnóstico y Conciliación PEP Sisego (`/repDiagPEPSisego`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-REPDIAGPEPSISEGO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Control Presupuestal y Conciliación SISEGO)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_wu.php` -> `generarReporteDiagnosticoPep()`  
> **Ruta Endpoint AJAX:** `/repDiagPEPSisego` | **Progreso en Pipeline:** `95%`  
> **Dataset Físico Relacionado:** `PATH_FILE_REPORTE_DIAGNOSTICO_PEP` (Diagnóstico PEP SISEGO TSV)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/repDiagPEPSisego` conforma el **Lote 20 (95%)** del pipeline secuencial de refresco off-line orquestado desde la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en ejecutar de forma atómica y asíncrona la extracción diagnóstica de consistencia presupuestal entre PlanObra, SISEGO y SAP mediante `getDataReporteDiagnosticoPep()`, cruzando por Itemplan los elementos PEP 1 y PEP 2, montos temporales disponibles, grafos, solicitudes de OC, estado de paralización, motivos de quiebre y contingencias de Vales de Reserva, volcando el reporte tabulado en el archivo físico del servidor (`PATH_FILE_REPORTE_DIAGNOSTICO_PEP`) y notificando a la consola web para avanzar la barra de progreso al 95%.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de permisos de Red Fija para el Permiso ID `280` (*Actualizar Reportes OFF LINE*):

| Actividad Operativa / Fase | Operador Batch (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | HubLean Core (Spring Boot / CodeIgniter) | Control Gestión / CAP (ID: 45 CAP) |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Diagnóstico PEP (Paso 95%)** | **A / R** | C | **S** | I |
| **2. Consulta getDataReporteDiagnosticoPep()** | I | I | **A / R** | I |
| **3. Generación y Volcado hacia PATH_FILE_REPORTE_DIAGNOSTICO_PEP** | I | I | **A / R** | **S** |
| **4. Validación de Cardinalidad y Control de Errores** | I | I | **A / R** | I |
| **5. Respuesta JSON y Notificación al Pipeline** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere autenticación activa del usuario (`idPersonaSession`).
2. **Precedencia en Pipeline:** Conclusión exitosa de los lotes 01 al 19 (específicamente `/getCargaMoPangeaco` al 90%).
3. **Consistencia de Tablas Base:** Integridad en las tablas `planobra`, `subproyecto`, `empresacolab`, `fase`, `estadoplan`, `paralizacion`, `motivo`, `sap_detalle` y `sisego_pep2_grafo`.
4. **Permisos en Filesystem:** Permisos de escritura y espacio suficiente para sobreescribir el descriptor configurado bajo la constante `PATH_FILE_REPORTE_DIAGNOSTICO_PEP`.

### 2.2 Estructura del Archivo Diagnóstico PEP Sisego (`PATH_FILE_REPORTE_DIAGNOSTICO_PEP`)
El archivo generado por `generarReporteDiagnosticoPep()` utiliza tabulaciones (`\t`) como delimitador y consta de 19 columnas estructuradas:

| Posición | Columna en Archivo TSV | Campo / Origen de Datos | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | `SUBPROYECTO` | `row->subProyectoDesc` | VARCHAR(100) | Denominación del subproyecto de red fija. |
| 02 | `ITEMPLAN` | `row->itemplan` | VARCHAR(13) | Código alfanumérico único de la obra en PlanObra. |
| 03 | `INDIDCADOR` | `row->indicador` | VARCHAR(100) | Identificador troba o código de enlace SISEGO. |
| 04 | `EECC` | `row->empresaColabDesc` | VARCHAR(100) | Empresa colaboradora contratista asignada. |
| 05 | `ESTADO PLAN` | `row->estadoPlanDesc` | VARCHAR(50) | Estado administrativo y operativo del Itemplan. |
| 06 | `FASE` | `row->faseDesc` | VARCHAR(50) | Año presupuestal o fase de inversión de la obra. |
| 07 | `PARALIZADO` | `row->paralizado` | VARCHAR(10) | Indicador binario ('SI' / 'NO') de paralización. |
| 08 | `MOTIVO PARALIZADO`| `row->motivoDesc` | VARCHAR(150) | Motivo justificado del quiebre o detención de obra. |
| 09 | `COSTO UNITARIO MO` | `row->costo_unitario_mo_format` | VARCHAR(30) | Importe formateado de Mano de Obra. |
| 10 | `COSTO UNITARIO MAT`| `row->costo_unitario_mat_format`| VARCHAR(30) | Importe formateado de Materiales. |
| 11 | `COSTO TOTAL` | `row->total_format` | VARCHAR(30) | Costo global presupuestal del Itemplan. |
| 12 | `PEP1` | `row->pep1` | VARCHAR(30) | Código de elemento PEP principal asignado. |
| 13 | `PEP2` | `row->pep2` | VARCHAR(30) | Código de elemento PEP secundario imputado. |
| 14 | `DISPONIBLE PEP` | `row->monto_temporal` | DECIMAL(12,2) | Saldo financiero temporal disponible en SAP Toro. |
| 15 | `GRAFO` | `row->grafo` | VARCHAR(30) | Grafo de orden asignado en sistemas de red. |
| 16 | `SOLICITUD OC` | `row->solicitud_oc` | VARCHAR(30) | Número de solicitud de Orden de Compra tramitada. |
| 17 | `SITUACION` | `row->situacion` | VARCHAR(50) | Situación operativa del diagnóstico de presupuesto. |
| 18 | `ORDEN COMPRA` | `row->con_oc` | VARCHAR(10) | Bandera de existencia de OC en SAP ('SI' / 'NO'). |
| 19 | `VALE RESERVA` | `row->con_vr` | VARCHAR(10) | Bandera de asignación de Vale de Reserva ('SI' / 'NO'). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 20
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/repDiagPEPSisego` como el paso índice `19` del pipeline (`i = 19`).
2. **Paso 2 (Validación de Sesión):** Se comprueba la autenticación del usuario mediante `$this->session->userdata('idPersonaSession')`.
3. **Paso 3 (Extracción de Diagnóstico PEP):** Se invoca `$this->m_extractor->getDataReporteDiagnosticoPep()`, ejecutando la consulta multidimensional que cruza obras, presupuestos PEP, solicitudes de OC y estados de paralización.
4. **Paso 4 (Validación de Cardinalidad y Volcado a Filesystem):**
   - Si existen registros (`count($detalleplan->result()) > 0`), se abre `PATH_FILE_REPORTE_DIAGNOSTICO_PEP` en modo `"w"`, se escribe la cabecera tabulada de 19 columnas y se recorre cada fila escribiendo el registro formateado con `utf8_decode()`.
   - Si no hay registros (`count == 0`), se lanza la excepción controlada `"no hay data en la carga"`, retornando `{error: 1}` y deteniendo el avance del pipeline.
5. **Paso 5 (Cierre de Stream de Archivo):** Concluido el volcado de tuplas, se cierra el descriptor mediante `fclose($file)`.
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: null}` serializado en JSON. La consola web actualiza el EasyPieChart al 95%, inserta la fila de confirmación en `#tablaMensajesAcciones` y dispara el Lote 21 de cierre (`/updateReservas`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 20 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 20"]
        A["Recibir Invocación POST /repDiagPEPSisego"] --> B["Validar idPersonaSession"]
    end

    subgraph EXTRACT_DIAG["Extracción Diagnóstica PEP Sisego"]
        B --> C["Invocar m_extractor->getDataReporteDiagnosticoPep()"]
        C --> D["Cruzar Itemplan, PEPs, OCs, Paralizaciones y SAP"]
        D --> E{"¿Existen Registros Diagnóstico?"}
    end

    subgraph WRITE_FS["Generación de Archivo y Persistencia"]
        E -- "Sí" --> F["Abrir fopen PATH_FILE_REPORTE_DIAGNOSTICO_PEP en modo 'w'"]
        F --> G["Escribir Cabecera TSV de 19 Columnas"]
        G --> H["Iterar Registros y Escribir con utf8_decode()"]
        H --> I["Cerrar Descriptor fclose()"]
        I --> J["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Excepciones y Detención"]
        E -- "No" --> K["Capturar Excepción 'no hay data en la carga'"]
        C -.->|Error SQL| K
        F -.->|Error IO| K
        K --> L["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 20"]
        J --> M["Retornar JSON al Frontend"]
        L --> M
        M --> N["UI Incrementa Barra de Progreso a 95%"]
        N --> O["Disparar Lote 21: /updateReservas"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_tranferencia_wu (generarReporteDiagnosticoPep)
    participant Extractor as M_extractor
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_REPORTE_DIAGNOSTICO_PEP)

    UI->>Ctrl: POST /repDiagPEPSisego (Disparo Lote 20 - 95%)
    activate Ctrl
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Extractor: getDataReporteDiagnosticoPep()
    Extractor->>BD: Query Consolidada PEP Sisego (Planobra + SAP + Sisego)
    BD-->>Extractor: Retorna dataset de Diagnóstico
    Extractor-->>Ctrl: Registros consolidados de Diagnóstico PEP

    alt Dataset con Registros (count > 0)
        Ctrl->>FS: fopen(PATH_FILE_REPORTE_DIAGNOSTICO_PEP, "w")
        Ctrl->>FS: Escribir cabecera TSV (19 columnas) y filas codificadas
        Ctrl->>FS: fclose()
        Ctrl-->>UI: Retorna JSON {error: 0, msj: null}
        UI->>UI: Actualiza EasyPieChart a 95% y registra fila de éxito
    else Dataset Vacío (count == 0)
        Ctrl-->>UI: Retorna JSON {error: 1, msj: "no hay data en la carga"}
        UI->>UI: Detiene pipeline en 95% y muestra alerta en bitácora
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`95%`) | Se actualiza automáticamente tras la respuesta positiva de `/repDiagPEPSisego`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`20`), Nombre de Acción (`generarReporteDiagnosticoPep`), Archivo (`PATH_FILE_REPORTE_DIAGNOSTICO_PEP`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Dataset Diagnóstico Vacío** | `MSG-FIJ-REPDIAG-001` | Excepción `no hay data en la carga` | Control Financiero / CAP | Interrupción del pipeline batch | "no hay data en la carga" |
| **Error en Escritura de Archivo** | `MSG-FIJ-REPDIAG-002` | Error en `fopen()` / `fputcsv()` | Infraestructura / Servidor | Detención y reporte | "Error al generar archivo de Diagnóstico PEP Sisego" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar repDiagPEPSisego." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de diagnóstico presupuestal debe generar trazabilidad de volcado y disponibilidad en los registros del servidor.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de conciliación presupuestal batch puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Imputaciones PEP Sisego y Saldos SAP Toro):** El reporte debe conciliar las imputaciones PEP1 y PEP2 de PlanObra contra los saldos temporales de SAP (`sap_detalle`) y los grafos de SISEGO (`sisego_pep2_grafo`), exponiendo el estado real de órdenes de compra tramitadas y vales de reserva asociados para evitar descalces presupuestales.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Diagnóstico Integral de PEP Sisego (`HU-FIJ-255`)
* **Propósito Operativo:** Generar el reporte consolidado de consistencia presupuestal cruzando PlanObra, SISEGO y SAP Toro para detectar descalces en PEPs, disponibilidad de fondos y órdenes de compra de obras de Planta Externa.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/repDiagPEPSisego` con sesión activa.
  - Conclusión exitosa de los lotes previos del pipeline (Lotes 01 al 19 / progreso al 90%).
* **Lógica de Decisión y Reglas de Negocio:**
  - Invocar `getDataReporteDiagnosticoPep()`.
  - Validar existencia de datos (`count > 0`); si no hay registros, lanzar excepción y abortar.
  - Volcar en `PATH_FILE_REPORTE_DIAGNOSTICO_PEP` con estructura canónica de 19 columnas tabuladas.
  - Retornar `{error: 0}` y permitir que el frontend avance la barra de progreso al 95%.
* **Resultado y Efecto de Negocio:**
  - Archivo físico de Diagnóstico PEP disponible para auditores de control presupuestal y CAPEX.
  - Progreso global del pipeline incrementado al 95%.
* 📌 *Traza Legacy de Verificación:* Método `generarReporteDiagnosticoPep()` en `C_tranferencia_wu.php`, y consulta `getDataReporteDiagnosticoPep()` en `M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este reporte es consumido por los comités de control de inversiones CAPEX, gestores de SISEGO y por el último paso del pipeline (`/updateReservas` - Lote 21 al 100%).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existen registros consistentes de PEPs y obras en PlanObra,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 19 y ejecuta `/repDiagPEPSisego`,  
  *entonces* se ejecuta `getDataReporteDiagnosticoPep()`, se crea el archivo `PATH_FILE_REPORTE_DIAGNOSTICO_PEP` con 19 columnas tabuladas y el sistema retorna `{error: 0}` avanzando el progreso al 95%.

* **Escenario de Excepción (Sin Registros de Diagnóstico):**  
  *Dado que* la consulta diagnóstica retorna 0 filas,  
  *cuando* se ejecuta `/repDiagPEPSisego`,  
  *entonces* el sistema captura la excepción "no hay data en la carga", aborta la secuencia, devuelve `{error: 1}` y detiene el avance del pipeline informando la alerta en la bitácora de la consola.
