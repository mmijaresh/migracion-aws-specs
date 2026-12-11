---
flow_id: "FL-FIJ-SUB-CARGAMAT"
name: "Lote 17: Consolidación de Materiales Ordinarios (MAT)"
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
  route: "/cargaMat"
  permission_db_id: N/A
  controller: "cf_carga_offline/C_carga_po/cargaMat"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargaMat.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 17: Consolidación de Materiales Ordinarios (MAT) (`/cargaMat`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-CARGAMAT`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Logística y Materiales)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_carga_offline/C_carga_po.php` -> `cargaMat()`  
> **Ruta Endpoint AJAX:** `/cargaMat` | **Progreso en Pipeline:** `80%`  
> **Dataset Físico Relacionado:** `PATH_FILE_UPLOAD_MAT` (Materiales TSV/CSV)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/cargaMat` conforma el **Lote 17 (80%)** del pipeline secuencial de refresco off-line orquestado desde la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en ejecutar de forma atómica y asíncrona la extracción y consolidación de materiales de órdenes de compra (PO) a través de la consulta especializada `getDetallePropuestaObraMaterial()`, cruzando las cantidades solicitadas, contabilizadas y pendientes de contabilizar (`SAP MAF`), costos de material, datos de Vale de Reserva, imputaciones PEP 1 / PEP 2 y aprobación técnica, volcando el consolidado tabulado en el archivo físico del servidor (`PATH_FILE_UPLOAD_MAT`) y notificando el estado a la consola para avanzar la barra de progreso al 80%.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | Logística / Materiales |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Extracción MAT (Paso 80%)** | **A / R** | C | **S** | I |
| **2. Consulta getDetallePropuestaObraMaterial()** | I | I | **A / R** | I |
| **3. Generación y Volcado hacia PATH_FILE_UPLOAD_MAT** | I | I | **A / R** | **S** |
| **4. Validación de Cardinalidad y Control de Errores** | I | I | **A / R** | I |
| **5. Respuesta JSON y Notificación al Pipeline** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere credenciales activas del usuario (`idPersonaSession`).
2. **Precedencia en Pipeline:** Conclusión exitosa de los lotes 01 al 16 (específicamente `/cargaMo` al 75%).
3. **Disponibilidad de Datos:** Existencia de registros de POs de Materiales en `planobra_po`, `planobra_po_detalle_mat` y tablas maestras de materiales.
4. **Permisos en Filesystem:** Permisos de escritura y espacio suficiente para crear y sobreescribir el descriptor configurado bajo la constante `PATH_FILE_UPLOAD_MAT`.

### 2.2 Estructura del Archivo Consolidado de Materiales (`PATH_FILE_UPLOAD_MAT`)
El archivo generado por `cargaMat()` se delimita mediante tabulaciones (`\t`) y contiene 21 columnas estructuradas:

| Posición | Columna en Archivo TSV | Campo / Origen de Datos | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `tb1.itemplan` | VARCHAR(13) | Código único de la obra en PlanObra. |
| 02 | `ESTADO PLAN` | `tb1.estadoPlanDesc` | VARCHAR(50) | Estado administrativo/operativo del Itemplan. |
| 03 | `CODIGO PO` | `tb1.codigo_po` | VARCHAR(30) | Código unívoco de la Orden de Pedido de Materiales. |
| 04 | `ESTADO PO` | `tb1.estado_po` | VARCHAR(50) | Estado de la PO en el flujo de aprobación logístico. |
| 05 | `CODIGO MATERIAL` | `tb1.codigo_material` | VARCHAR(30) | Código de catálogo del ítem de material. |
| 06 | `DESCRIPCION MATERIAL`| `tb1.descrip_material` | VARCHAR(255) | Denominación técnica estandarizada del material. |
| 07 | `CANTIDAD INGRESADA` | `tb1.cantidad_ingreso` | DECIMAL(10,2) | Cantidad física solicitada/ingresada por la EECC. |
| 08 | `CANTIDAD FINAL` | `tb1.cantidad_final` | DECIMAL(10,2) | Cantidad neta aprobada tras validación técnica. |
| 09 | `AREA` | `tb1.area` | VARCHAR(50) | Área técnica asociada a la estación (`tipoArea = 'MAT'`). |
| 10 | `VALE DE RESERVA` | `tb1.vale_reserva` | VARCHAR(30) | Código de Vale de Reserva asociado a la orden. |
| 11 | `PEP 1` | `tb1.pep1` | VARCHAR(30) | Elemento PEP principal de imputación financiera. |
| 12 | `PEP 2` | `tb1.pep2` | VARCHAR(30) | Elemento PEP secundario para materiales. |
| 13 | `CANTIDAD SOLICITADA` | `ROUND(maf.ctd_nec, 2)` | DECIMAL(10,2) | Cantidad de necesidad reportada en SAP MAF. |
| 14 | `CANTIDAD PDT CONTA.` | `ROUND(maf.ctd_dif, 2)` | DECIMAL(10,2) | Cantidad con diferencia pendiente de contabilización. |
| 15 | `CANTIDAD CONTABILIZADA.`| `ROUND(maf.ctd_red, 2)` | DECIMAL(10,2) | Cantidad formalmente contabilizada en SAP. |
| 16 | `COSTO CONTABILIZADO.` | `ROUND(maf.ctd_red * tb1.costo_material, 2)` | DECIMAL(12,2) | Importe económico contabilizado en almacén. |
| 17 | `COSTO PDT CONTABILIZADO.`| `ROUND(maf.ctd_dif * tb1.costo_material, 2)` | DECIMAL(12,2) | Importe económico pendiente de regularizar. |
| 18 | `COSTO MATERIAL.` | `tb1.costo_material` | DECIMAL(12,2) | Costo unitario homologado del material. |
| 19 | `EECC REG.` | `tb1.empresaColabDesc` | VARCHAR(100) | Empresa colaboradora responsable de la orden. |
| 20 | `USUARIO APROB.` | `tb1.usuario_aprob` | VARCHAR(50) | Usuario técnico que autorizó la propuesta. |
| 21 | `FECHA APROB.` | `tb1.fecha_aprob` | DATETIME / VARCHAR | Fecha y hora en que se aprobó la PO de material. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 17
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/cargaMat` como el paso índice `16` del pipeline (`i = 16`).
2. **Paso 2 (Validación de Sesión):** Se verifica la presencia del usuario autenticado en sesión (`$idUsuario = $this->session->userdata('idPersonaSession')`).
3. **Paso 3 (Extracción de Propuestas de Materiales):** Se invoca `$this->m_extractor->getDetallePropuestaObraMaterial()`, ejecutando la consulta que cruza órdenes `planobra_po`, detalle de materiales `planobra_po_detalle_mat` y datos de contabilización SAP MAF.
4. **Paso 4 (Validación de Cardinalidad y Volcado a Filesystem):**
   - Si existen registros (`count($detalleplan->result()) > 0`), se abre `PATH_FILE_UPLOAD_MAT` en modo `"w"`, se escribe la cabecera tabulada de 21 columnas y se vuelcan las tuplas formateadas con `utf8_decode()`.
   - Si no hay registros (`count == 0`), se lanza la excepción controlada `"no hay data en la carga"`, retornando `{error: 1}` y deteniendo el avance del pipeline.
5. **Paso 5 (Cierre de Archivo):** Concluido el volcado de tuplas, se cierra el stream con `fclose($file)`.
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: null}` serializado en JSON. La consola web actualiza el EasyPieChart al 80%, inserta la fila de confirmación en `#tablaMensajesAcciones` y dispara el Lote 18 (`/cargaPangeacoMat`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 17 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 17"]
        A["Recibir Invocación POST /cargaMat"] --> B["Validar idPersonaSession"]
    end

    subgraph EXTRACT_MAT["Extracción de Propuestas de Materiales"]
        B --> C["Invocar m_extractor->getDetallePropuestaObraMaterial()"]
        C --> D["Cruzar POs, Detalle Materiales y MAF SAP"]
        D --> E{"¿Existen Registros de Materiales?"}
    end

    subgraph WRITE_FS["Generación de Archivo y Persistencia"]
        E -- "Sí" --> F["Abrir fopen PATH_FILE_UPLOAD_MAT en modo 'w'"]
        F --> G["Escribir Cabecera TSV de 21 Columnas"]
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

    subgraph FIN["Cierre del Lote 17"]
        J --> M["Retornar JSON al Frontend"]
        L --> M
        M --> N["UI Incrementa Barra de Progreso a 80%"]
        N --> O["Disparar Lote 18: /cargaPangeacoMat"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_po (cargaMat)
    participant Extractor as M_extractor
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_MAT)

    UI->>Ctrl: POST /cargaMat (Disparo Lote 17 - 80%)
    activate Ctrl
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Extractor: getDetallePropuestaObraMaterial()
    Extractor->>BD: Query POs de Materiales + MAF SAP
    BD-->>Extractor: Retorna dataset de Materiales
    Extractor-->>Ctrl: Registros consolidados de Materiales

    alt Dataset con Registros (count > 0)
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_MAT, "w")
        Ctrl->>FS: Escribir cabecera TSV (21 columnas) y filas codificadas
        Ctrl->>FS: fclose()
        Ctrl-->>UI: Retorna JSON {error: 0, msj: null}
        UI->>UI: Actualiza EasyPieChart a 80% y registra fila de éxito
    else Dataset Vacío (count == 0)
        Ctrl-->>UI: Retorna JSON {error: 1, msj: "no hay data en la carga"}
        UI->>UI: Detiene pipeline en 80% y muestra alerta en bitácora
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`80%`) | Se actualiza automáticamente tras la respuesta positiva de `/cargaMat`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`17`), Nombre de Acción (`cargaMat`), Archivo (`PATH_FILE_UPLOAD_MAT`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Dataset MAT Vacío** | `MSG-FIJ-CARGAMAT-001` | Excepción `no hay data en la carga` | Logística / Materiales | Interrupción del pipeline batch | "no hay data en la carga" |
| **Error en Escritura de Archivo** | `MSG-FIJ-CARGAMAT-002` | Error en `fopen()` / `fputcsv()` | Infraestructura / Servidor | Detención y reporte | "Error al generar archivo de Materiales" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar cargaMat." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de extracción masiva de materiales debe quedar registrado en las bitácoras del sistema con usuario, fecha, hora y resultado de ejecución.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de consolidación batch puede ejecutarse sin sesión válida y autenticada en el servidor.
* **RN-FIJ-001 (Consistencia de Datos Consolidados de Materiales y Saldos MAF):** Las órdenes de compra de Materiales deben conciliar las cantidades ingresadas contra las aprobadas (`cantidad_final`), calculando la valorización contra el costo unitario de catálogo (`costo_material`) y reflejando las cantidades contabilizadas versus pendientes de regularizar en SAP MAF.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Consolidación Asíncrona de Materiales Ordinarios (`HU-FIJ-255`)
* **Propósito Operativo:** Ejecutar la extracción y conciliación consolidada de materiales asociados a órdenes de compra (PO) de Planta Externa, exportando el reporte tabulado al sistema de archivos para consumo logístico.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/cargaMat` con sesión activa.
  - Conclusión exitosa de los lotes previos del pipeline (Lotes 01 al 16 / progreso al 75%).
* **Lógica de Decisión y Reglas de Negocio:**
  - Invocar `getDetallePropuestaObraMaterial()` cruzando POs de materiales y conciliación SAP MAF.
  - Validar existencia de datos (`count > 0`); si no hay registros, lanzar excepción y abortar.
  - Volcar en `PATH_FILE_UPLOAD_MAT` respetando la estructura canónica de 21 columnas tabuladas.
  - Retornar `{error: 0}` y permitir que el frontend avance la barra de progreso al 80%.
* **Resultado y Efecto de Negocio:**
  - Archivo físico de Materiales generado y disponible para liquidación y auditoría logística.
  - Progreso global del pipeline incrementado al 80%.
* 📌 *Traza Legacy de Verificación:* Método `cargaMat()` en `C_carga_po.php`, y consulta `getDetallePropuestaObraMaterial()` en `M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo generado por `/cargaMat` es consumido directamente por los analistas de logística, liquidación de materiales con empresas colaboradoras (EECC) y por el siguiente paso del pipeline (`/cargaPangeacoMat` - Lote 18).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existen órdenes de compra de Materiales registradas en `planobra_po`,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 16 y ejecuta `/cargaMat`,  
  *entonces* se ejecuta `getDetallePropuestaObraMaterial()`, se crea y sobrescribe el archivo `PATH_FILE_UPLOAD_MAT` con 21 columnas tabuladas, y el sistema retorna `{error: 0}` avanzando el progreso al 80%.

* **Escenario de Excepción (Sin Registros de Materiales):**  
  *Dado que* la consulta de materiales retorna 0 filas,  
  *cuando* se ejecuta `/cargaMat`,  
  *entonces* el sistema captura la excepción "no hay data en la carga", aborta la secuencia, devuelve `{error: 1}` y detiene el avance del pipeline informando la alerta en la bitácora.
