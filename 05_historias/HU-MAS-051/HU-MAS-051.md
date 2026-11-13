---
id: HU-MAS-051
title: "Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel"
epic: "Más Despliegue / Módulo Administrativo (Presupuesto)"
domain: mas_despliegue
bounded_context: presupuesto
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-049"
successor_stories:
  - "HU-MAS-010"
  - "HU-MAS-021"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/presupuesto/importBolsaPep"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / File Uploader / Batch Validation Table)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Apache POI / Aurora PostgreSQL"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-051 -- Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy:** `/getBoPep` (Permiso DB: `320`) $\longrightarrow$ `/presupuesto/importBolsaPep`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente batch de importación y procesamiento masivo de **Bolsas Presupuestales PEP** para proyectos de inversión de capital (**CAPEX**) en Más Despliegue mediante la carga de archivos de hoja de cálculo Excel (`.xlsx` / `.xls`). Provee un mecanismo ágil, robusto y automatizado para que el área de Finanzas y Control Presupuestal incorpore de manera simultánea cientos de combinatorias WBS al inicio de cada ejercicio fiscal o ciclo de inversión:
1. Permite la descarga en caliente de la plantilla estructurada oficial (`formato_import_bolsa_pep.xlsx`) con las columnas y formatos canónicos requeridos por el backend.
2. Implementa un motor de parsing con Apache POI que valida exhaustivamente fila por fila la consistencia de catálogos maestros (`Subproyecto`, `Fase`, `Estación` y `Tipo de PEP`).
3. Valida la integridad temporal de la fecha de programación, exigiendo formato `YYYY-MM-DD` y vigencia estrictamente posterior a la fecha actual ($\text{días operativos} > 0$) conforme a `RN-MAS-016`.
4. Garantiza la **atomicidad transaccional del lote (All-or-Nothing)**: si una sola fila presenta inconsistencias de catálogo, formato o duplicidad (`MSG-MAS-PEP-009`), se aborta el commit de base de datos y se retorna la grilla de errores `tblResultadoValidacionBatch` indicando la fila y causa exacta.
5. Tras validar el 100% de los registros, ejecuta la inserción masiva en `bolsa_pep` con `estado = 1` (ACTIVO), emite el mensaje de éxito `MSG-MAS-SUC-051` y refresca la consola principal de bolsas PEP ([`HU-MAS-049`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-049/HU-MAS-049.md)).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC / Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Cargar un archivo Excel estructurado con múltiples asignaciones presupuestales PEP y procesarlo de manera masiva, recibiendo feedback fila por fila de cualquier inconsistencia o la confirmación de inserción atómica de todo el lote.
* **Para:** Alimentar ágilmente el sistema con cientos de elementos PEP provenientes de SAP PS sin incurrir en tareas manuales repetitivas, garantizando la integridad de catálogos y habilitando de inmediato la emisión de órdenes de compra.

### 1.3 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2 / OIDC:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:bolsa_pep:import`
  * **Claims Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Aislamiento de Bounded Context:** La importación aplica estrictamente a bolsas de inversión CAPEX de Más Despliegue. Quedan excluidas imputaciones OPEX y bolsas de otros dominios.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-MAS-051 @presupuesto @import_batch @smoke @happy_path
Característica: Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel

  Antecedentes:
    Dado que el usuario autenticado posee el rol "ROLE_ANALISTA_GETEC"
    Y cuenta con el scope activo "mas_despliegue:presupuesto:bolsa_pep:import"
    Y se encuentra en la consola de bolsas PEP en el diálogo modal "mdlImportacionBolsaPep"

  @happy_path
  Escenario: Carga y procesamiento exitoso de archivo Excel con lote íntegro de bolsas PEP
    Dado que el usuario selecciona el archivo "bolsas_capex_fase_2026.xlsx" mediante "fupArchivoExcelBolsaPep"
    Y el archivo contiene 75 registros con Subproyectos, Fases, Estaciones y Tipos de PEP existentes
    Y todas las fechas de programación son válidas y posteriores a la fecha del sistema
    Cuando presiona el botón "btnProcesarImportacion"
    Entonces el backend valida las 75 filas contra los catálogos en memoria
    Y ejecuta la inserción masiva en la tabla "bolsa_pep" bajo una única transacción ACID
    Y retorna el código HTTP 201 Created con el mensaje oficial "MSG-MAS-SUC-051": "El archivo fue procesado exitosamente. Se insertaron 75 nuevas bolsas PEP."
    Y el diálogo modal se cierra automáticamente
    Y la grilla de la consola principal se actualiza reflejando las 75 nuevas bolsas en estado "ACTIVO"

  @negative @catalog_validation
  Escenario: Rechazo atómico del lote por subproyecto inexistente en catálogo
    Dado que el archivo cargado contiene en la fila 18 el subproyecto "SUBP_FICTICIO_NO_EXISTE"
    Cuando presiona el botón "btnProcesarImportacion"
    Entonces el backend detiene el procesamiento sin insertar ninguna fila en la base de datos
    Y responde con código HTTP 422 Unprocessable Entity
    Y la interfaz despliega la grilla "tblResultadoValidacionBatch" señalando la fila 18 con el error "MSG-MAS-PEP-005": "No existe el subproyecto: SUBP_FICTICIO_NO_EXISTE en nuestro catalogo."
    Y el diálogo modal permanece abierto para que el usuario corrija su archivo local

  @negative @date_validation
  Escenario: Rechazo atómico por fecha de programación inválida o vencida
    Dado que el archivo cargado contiene en la fila 32 una fecha "2023-05-15" anterior a la fecha actual
    Cuando presiona el botón "btnProcesarImportacion"
    Entonces el backend rechaza el lote completo con código HTTP 422 Unprocessable Entity
    Y emite la observación correspondiente a "MSG-MAS-PEP-004": "Fecha incorrecta en la fila 32."
    Y la tabla de validación batch resalta la fila 32 indicando que la fecha debe ser estrictamente futura

  @negative @duplicity_validation
  Escenario: Rechazo por combinación de bolsa PEP ya registrada en base de datos
    Dado que la fila 45 del archivo contiene una combinación ("PEP-CAPEX-001", "SUBP_FTTH", "FASE 2026", "EST_LIMA_NORTE") activa en base de datos
    Cuando presiona el botón "btnProcesarImportacion"
    Entonces el backend aborta la transacción y responde con error de conflicto
    Y exhibe el mensaje "MSG-MAS-PEP-009": "La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."
    Y 0 registros son insertados en "bolsa_pep"

  @alternative @template_download
  Escenario: Descarga interactiva de la plantilla Excel oficial estructurada
    Dado que el usuario hace clic en el botón "btnDescargarPlantillaExcel"
    Cuando se despacha la petición al endpoint "/api/v1/presupuesto/bolsas-pep/plantilla-excel"
    Entonces el navegador inicia la descarga del archivo binario "formato_import_bolsa_pep.xlsx"
    Y el archivo contiene los encabezados canónicos: "SUBPROYECTO", "FASE", "ESTACION", "PEP1", "FECHA_PROGRAMACION", "TIPO_PEP"
```

---

## 3. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** El archivo Excel procesado debe corresponder exclusivamente a elementos PEP 1 de proyectos y subproyectos de inversión de capital (CAPEX).
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):** Toda bolsa importada se da de alta en la entidad `bolsa_pep` con `estado = 1` (ACTIVO).
* **`RN-MAS-016` (Control de Días Operativos y Vencimiento):** La columna `FECHA_PROGRAMACION` debe ser una fecha válida posterior a `CURRENT_DATE`. Toda bolsa importada debe nacer con días operativos estrictamente positivos ($D_{\text{operativos}} > 0$).
* **Validación Exhaustiva de Catálogos Maestros:** Cada fila debe satisfacer la existencia exacta en las entidades `subproyecto` (`MSG-MAS-PEP-005`), `fase` (`MSG-MAS-PEP-006`), `estacion` (`MSG-MAS-PEP-007`) y tipo de PEP (`MAT`, `MO`, `MAT Y MO`) (`MSG-MAS-PEP-008`).
* **Atomicidad Total del Lote Batch (All-or-Nothing):** Si se detecta al menos un error de validación o colisión en cualquier fila, el lote completo es rechazado y se ejecuta rollback de base de datos.
* **`RN-GLO-001` (Auditoría Inmutable):** Las inserciones persisten usuario autenticado extraído del token JWT (`usuario_registro`) y timestamp del sistema (`fecha_registro`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Requiere sesión activa y posesión del scope `mas_despliegue:presupuesto:bolsa_pep:import`.

---

## 4. Arquitectura y Especificación Técnica Resumida

### 4.1 Endpoints y Contratos REST

* **`GET /api/v1/presupuesto/bolsas-pep/plantilla-excel`:**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:import')")`
  * **Respuesta:** Binario `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` con archivo `formato_import_bolsa_pep.xlsx`.
* **`POST /api/v1/presupuesto/bolsas-pep/importar-masivo`:**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:import')")`
  * **Consumes:** `multipart/form-data` (`file`: archivo Excel, máx. 5 MB).
  * **Respuesta 201 Created:** `{"codigo": "MSG-MAS-SUC-051", "mensaje": "El archivo fue procesado exitosamente. Se insertaron 75 nuevas bolsas PEP.", "totalInsertados": 75}`
  * **Respuesta 422 Unprocessable Entity:** `{"codigo": "MSG-MAS-PEP-ERR", "mensaje": "El archivo contiene errores de validación.", "inconsistencias": [{"fila": 18, "campo": "SUBPROYECTO", "valor": "SUBP_FICTICIO", "error": "No existe el subproyecto: SUBP_FICTICIO en nuestro catalogo."}]}`

### 4.2 Modelo de Datos y Persistencia
* **Tabla Principal:** `bolsa_pep` (PostgreSQL Aurora).
* **Campos Afectados:** `id`, `pep1`, `id_subproyecto`, `id_fase`, `id_estacion`, `tipo_pep`, `fecha_programacion`, `estado`, `fecha_registro`, `usuario_registro`.
* **Restricción de Integridad:** Índice único `uq_bolsa_pep_combinatoria` sobre `(pep1, id_subproyecto, id_fase, id_estacion)` donde `estado = 1`.

### 4.3 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant UI as Angular 18 (mdlImportacionBolsaPep)
    participant Gateway as AWS API Gateway (OAuth2/JWT)
    participant Controller as BolsaPepImportController
    participant Parser as ExcelBatchParserService (Apache POI)
    participant CatalogService as CatalogoCacheService
    participant Service as BolsaPepService
    participant DB as Aurora PostgreSQL (bolsa_pep)

    Operador->>UI: 1. Selecciona archivo "bolsas_2026.xlsx" y pulsa "Procesar Archivo"
    UI->>UI: 2. Valida extensión (.xlsx/.xls) y tamaño (<= 5MB)
    UI->>Gateway: 3. POST /api/v1/presupuesto/bolsas-pep/importar-masivo (FormData)
    Gateway->>Gateway: 4. Valida JWT y scope "mas_despliegue:presupuesto:bolsa_pep:import"
    Gateway->>Controller: 5. Despacha MultipartFile
    Controller->>Parser: 6. parseAndValidate(file)
    Parser->>CatalogService: 7. Cargar mapas de subproyectos, fases, estaciones y tipos
    loop Por cada fila del Excel (desde fila 2)
        Parser->>Parser: 8. Validar existencia de Subproyecto, Fase, Estación y Tipo PEP
        Parser->>Parser: 9. Validar fecha_programacion > CURRENT_DATE
        Parser->>DB: 10. Validar no existencia previa en bolsa_pep (estado = 1)
    end
    alt Inconsistencias encontradas (>= 1 error)
        Parser-->>Controller: 11. Lista de inconsistencias por fila
        Controller-->>UI: 12. HTTP 422 Unprocessable Entity (Detalle de errores)
        UI->>UI: 13. Renderiza tblResultadoValidacionBatch con filas observadas
    else Lote 100% conforme
        Parser-->>Controller: 14. Lista de entidades BolsaPep validadas
        Controller->>Service: 15. saveBatchTransactional(bolsas)
        Service->>DB: 16. BEGIN TRANSACTION
        Service->>DB: 17. INSERT INTO bolsa_pep (batch de N registros)
        Service->>DB: 18. INSERT INTO auditoria_bolsa_pep (log batch)
        Service->>DB: 19. COMMIT
        Controller-->>UI: 20. HTTP 201 Created (MSG-MAS-SUC-051, total)
        UI->>UI: 21. Cierra modal y refresca grilla de bolsas PEP
        UI->>Operador: 22. Despliega toast de confirmación exitosa
    end
```

---

## 5. Matriz de Trazabilidad y Riesgos

### 5.1 Matriz de Trazabilidad
| Requerimiento Funcional | Regla de Negocio | Componente UI / Frontend | Servicio / Backend | Endpoint REST | Criterio de Aceptación |
|---|---|---|---|---|---|
| Descarga de Plantilla | Catálogo Canónico | `btnDescargarPlantillaExcel` | `BolsaPepTemplateService` | `GET /plantilla-excel` | Escenario 5 (Descarga plantilla) |
| Carga de Archivo Excel | `RN-GLO-002` | `fupArchivoExcelBolsaPep` | `BolsaPepImportController` | `POST /importar-masivo` | Escenario 1 (Carga masiva) |
| Validación de Catálogos | `RN-MAS-010`, `RN-MAS-013` | `tblResultadoValidacionBatch` | `ExcelBatchParserService` | `POST /importar-masivo` | Escenario 2 (Validación catálogo) |
| Validación de Fechas | `RN-MAS-016` | `tblResultadoValidacionBatch` | `ExcelBatchParserService` | `POST /importar-masivo` | Escenario 3 (Fecha inválida) |
| Inserción Batch Atómica | `RN-GLO-001` | `spnProcesandoImportacionBatch` | `BolsaPepService` | `POST /importar-masivo` | Escenario 1 (Inserción exitosa) |

### 5.2 Gestión de Riesgos y Mitigación
* **Riesgo 1: Consumo excesivo de memoria por archivos Excel voluminosos (OOM en microservicio).**  
  *Mitigación:* Se restringe el tamaño del archivo a 5 MB (máximo 5,000 filas por archivo) y se implementa Apache POI en modo streaming (`StreamingReader` / SAX parser) evitando cargar el DOM completo en memoria heap.
* **Riesgo 2: Bloqueos y degradación transaccional en Aurora PostgreSQL durante el batch insert.**  
  *Mitigación:* Inserción mediante `JdbcTemplate.batchUpdate` en lotes de 100 registros con nivel de aislamiento `READ_COMMITTED`.
* **Riesgo 3: Inconsistencias de concurrencia al cargar el mismo archivo por dos analistas simultáneamente.**  
  *Mitigación:* La restricción de unicidad a nivel de esquema en base de datos (`uq_bolsa_pep_combinatoria`) aborta la segunda transacción por colisión de clave única emitiendo `MSG-MAS-PEP-009`.

