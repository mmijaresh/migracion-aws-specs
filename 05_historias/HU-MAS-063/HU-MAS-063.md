---
id: "HU-MAS-063"
code: "HU-MAS-063"
title: "Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 12.00
qa_hours: 4.00
arch_hours: 6.00
total_hours: 30.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
  - "HU-MAS-061"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-063"
  - "MSG-MAS-CFS-004"
  - "MSG-MAS-ERR-063"
  - "MSG-MAS-CNF-063"
flow_reference: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-063: Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-063` |
| **Título** | Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Configuración de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (12h Dev, 4h QA, 6h Arq = 30h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** descargar una plantilla estructurada en formato Excel (`.xlsx`), cargar un archivo con múltiples enlaces de Subproyecto, Línea OPEX, Fase y Combinatoria Contable, previsualizar los resultados con diagnósticos automáticos de aptitud y confirmar la inserción por lotes en la base de datos,  
**Para** agilizar la parametrización masiva de líneas de financiamiento operativo al inicio de cada año fiscal o ante nuevos convenios contractuales, minimizando el esfuerzo manual y garantizando la integridad referencial sin colisiones ni duplicados (`RN-MAS-022`).

---

## 2. Especificación Funcional

### 2.1 Alcance y Componentes del Negocio
- **Disparador:** Botón *"Carga Masiva"* en la consola de gestión de enlaces Subproyecto - Línea OPEX (`HU-MAS-061`).
- **Modal de Importación en 3 Fases (`mdlImportacionSubproyectoLinea`):**
  1. **Fase 1: Descarga y Selección:**
     - Botón `btnDescargarFormatoSubproyecto`: Descarga del archivo plantilla oficial `formato_subproyecto_linea_opex.xlsx`.
     - Área `fupPlantillaSubproyectoLinea`: Zona interactiva Drag & Drop para cargar archivos `.xlsx` (peso $\le 10$ MB).
     - Botón `btnProcesarArchivoExcelSubproyecto`: Dispara el análisis y validación sin persistir cambios.
  2. **Fase 2: Previsualización y Diagnóstico:**
     - Grilla `tblPrevisualizacionLoteSubproyecto`: Despliega el diagnóstico fila por fila con 8 columnas: Nro Fila, Subproyecto, Línea OPEX, Fase, Combinatoria, Diagnóstico y Badge Estado (`APTO` en verde, `RECHAZADO` en rojo, `DUPLICADO` en ámbar).
     - Resumen general `lblResumenLoteSubproyecto`: Indicador con Total Filas, Total Aptas, Duplicadas y Erróneas.
  3. **Fase 3: Confirmación y Persistencia Batch:**
     - Diálogo de confirmación con mensaje `MSG-MAS-CNF-063`.
     - Botón `btnConfirmarImportacionSubproyecto`: Habilitado solo si existe al menos una fila en estado `APTO`; persiste únicamente las filas válidas excluyendo automáticamente filas observadas.
     - Notificación de éxito `MSG-MAS-SUC-063` y refresco de la grilla principal.

### 2.2 Diagrama de Flujo Funcional

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Modal mdlImportacionSubproyectoLinea)"]
        UI_OPEN["1. Clic en 'Carga Masiva' en HU-MAS-061"]
        UI_TEMP["2. Descarga de Plantilla Excel (Opcional)"]
        UI_UPLOAD["3. Carga y Subida de Archivo .xlsx"]
        UI_PREV["4. Visualización de Grilla de Diagnóstico y Balance"]
        UI_CONFIRM["5. Clic en 'Confirmar Importación'"]
        UI_CLOSE["6. Cierre de Modal y Notificación de Éxito"]
    end

    subgraph Core ["Motor de Negocio y Validación (+Despliegue)"]
        PARSE_XLSX["Parsing de Archivo Streaming (Apache POI)"]
        VAL_ESTRUCT{"¿Estructura y cabeceras válidas?"}
        VAL_MAESTROS{"¿Subproyecto y Línea existen en Catálogos? (RN-MAS-010)"}
        VAL_UNICIDAD{"¿Relación es única y no duplicada? (RN-MAS-022)"}
        GEN_DIAGNOSTICO["Generar resumen de diagnóstico por fila (APTO / RECHAZADO / DUPLICADO)"]
        BATCH_INSERT["Persistencia Batch en subproyecto_lineaopex_combinatoria (RN-GLO-001)"]
    end

    A --> UI_OPEN
    UI_OPEN --> UI_TEMP
    UI_TEMP --> UI_UPLOAD
    UI_UPLOAD --> PARSE_XLSX

    PARSE_XLSX --> VAL_ESTRUCT
    VAL_ESTRUCT -- "Inválido" --> UI_PREV
    VAL_ESTRUCT -- "Válido" --> VAL_MAESTROS

    VAL_MAESTROS --> VAL_UNICIDAD
    VAL_UNICIDAD --> GEN_DIAGNOSTICO
    GEN_DIAGNOSTICO --> UI_PREV

    UI_PREV --> UI_CONFIRM
    UI_CONFIRM --> BATCH_INSERT
    BATCH_INSERT --> UI_CLOSE
    UI_CLOSE --> A
```

### 2.3 Reglas de Negocio Vinculadas
- **`RN-MAS-010` (Exclusividad Subproyectos OPEX):** Los subproyectos indicados en el archivo deben existir y pertenecer al catálogo operativo OPEX. De no existir o ser de tipo CAPEX, la fila es clasificada como `RECHAZADO` con diagnóstico `MSG-MAS-CFS-004`.
- **`RN-MAS-022` (Unicidad de Enlaces):** Si la relación `(Subproyecto, Línea OPEX Fase, Combinatoria)` ya existe activa, se clasifica como `DUPLICADO` y se excluye de la inserción batch.
- **`RN-GLO-001` (Auditoría Transaccional):** Toda fila importada se persiste con `estado = 1`, registrando el usuario operador autenticado y la fecha/hora del servidor.
- **`RN-GLO-002` (Control RBAC):** Requiere sesión activa y posesión del scope `mas_despliegue:presupuesto:subproyecto_linea:import`.

---

## 3. Especificación Técnica y Arquitectura de Integración

### 3.1 Contratos de Interfaz REST OpenAPI 3.0
1. **Descarga de Plantilla Excel:**
   - `GET /presupuesto/subproyectos-lineas/plantilla`
   - Retorna archivo binario `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`.
2. **Validación y Previsualización del Archivo:**
   - `POST /presupuesto/subproyectos-lineas/validar-excel` (`multipart/form-data`)
   - Recibe el archivo `.xlsx` y retorna el listado de diagnósticos por fila con contadores de balance.
3. **Confirmación de Inserción Batch:**
   - `POST /presupuesto/subproyectos-lineas/importar` (`application/json`)
   - Recibe el identificador del lote validado o lista de filas aptas confirmadas y ejecuta la persistencia atómica por lotes.

### 3.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Carga archivo .xlsx en fupPlantillaSubproyectoLinea
    User->>FE: Clic en btnProcesarArchivoExcelSubproyecto
    FE->>AGW: POST /api/v1/presupuesto/subproyectos-lineas/validar-excel (Multipart FormData, Bearer JWT)
    AGW->>AGW: Valida scope 'mas_despliegue:presupuesto:subproyecto_linea:import'
    AGW->>MS: Enruta archivo para procesamiento

    MS->>MS: Parsea hoja Excel vía Apache POI Streaming
    MS->>DB: Consulta catálogos (subproyecto, linea_opex_fase, combinatoria_contable_opex)
    DB-->>MS: Retorna entidades activas
    MS->>DB: Verifica relaciones existentes para detectar duplicados (RN-MAS-022)
    DB-->>MS: Retorna coincidencias

    MS->>MS: Genera diagnóstico fila por fila (APTO, RECHAZADO, DUPLICADO)
    MS-->>AGW: HTTP 200 OK (ResumenValidacionLoteResponse)
    AGW-->>FE: HTTP 200 OK
    FE->>FE: Renderiza tblPrevisualizacionLoteSubproyecto y resumen de balance

    User->>FE: Revisa diagnóstico y pulsa btnConfirmarImportacionSubproyecto
    FE->>AGW: POST /api/v1/presupuesto/subproyectos-lineas/importar (Payload Lote Aprobado)
    AGW->>MS: Ejecuta persistencia batch

    MS->>DB: INSERT INTO subproyecto_lineaopex_combinatoria VALUES (...) [JDBC Batch]
    DB-->>MS: Confirmación de N filas insertadas
    MS-->>AGW: HTTP 201 Created (MSG-MAS-SUC-063)
    AGW-->>FE: HTTP 201 Created
    FE->>FE: Cierra modal y actualiza grilla HU-MAS-061
    FE-->>User: Despliega Toast de confirmación oficial
```

---

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Importación masiva exitosa de lote completo (Camino Feliz)
- **Dado que** el Analista GETEC se encuentra autenticado con perfil autorizado en la consola de presupuestos,
- **Y** carga una plantilla Excel con 12 registros válidos cuyos subproyectos, líneas y combinatorias existen en catálogos y no presentan duplicidades,
- **Cuando** presiona *"Procesar Archivo"*,
- **Entonces** el sistema clasifica las 12 filas como `APTO`,
- **Y** al presionar *"Confirmar Importación"*,
- **Entonces** el microservicio inserta en bloque los 12 registros en `subproyecto_lineaopex_combinatoria` con estado ACTIVO (`RN-GLO-001`),
- **Y** cierra el modal emitiendo el mensaje `MSG-MAS-SUC-063`: *"Se importaron exitosamente 12 configuraciones de subproyecto y línea OPEX."*,
- **Y** refresca la grilla principal de consulta.

### Escenario 2: Detección y exclusión de registros duplicados (`RN-MAS-022`)
- **Dado que** el archivo Excel cargado contiene 10 registros válidos y 3 registros cuya relación ya se encuentra activa en base de datos,
- **Cuando** el sistema procesa el archivo,
- **Entonces** la grilla de previsualización marca 10 filas como `APTO` y 3 filas como `DUPLICADO` con diagnóstico *"Enlace ya registrado previamente"*,
- **Y** el botón de confirmación indica que solo se insertarán las 10 filas válidas, excluyendo las duplicadas.

### Escenario 3: Rechazo de filas por entidades inexistentes en catálogo maestro
- **Dado que** el archivo incluye filas con códigos de subproyecto o líneas inexistentes o de clasificación CAPEX (`RN-MAS-010`),
- **Cuando** se genera la previsualización,
- **Entonces** el sistema clasifica dichas filas como `RECHAZADO` y presenta el mensaje `MSG-MAS-CFS-004`: *"No existe el subproyecto o línea en el catálogo maestro."*.

---

## 5. Trazabilidad, Dependencias y Enlaces

### 5.1 Enlaces de Documentación Local
- **Especificación Funcional Detallada:** [HU-MAS-063-funcional.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-063/HU-MAS-063-funcional.md)
- **Visor Funcional Interactivo:** [HU-MAS-063-funcional.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-063/HU-MAS-063-funcional.html)
- **Especificación Técnica Detallada (SDD):** [HU-MAS-063-tecnica.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-063/HU-MAS-063-tecnica.md)
- **Visor Técnico Interactivo (SDD):** [HU-MAS-063-tecnica.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-063/HU-MAS-063-tecnica.html)

### 5.2 Dependencias del Framework HubLean
- **Historias Prerrequisito:** `HU-MAS-058` (Catálogo de Combinatorias OPEX), `HU-MAS-061` (Consola de Consulta de Enlaces).
- **Historia Complementaria:** `HU-MAS-062` (Asignación Unitaria de Enlaces).
- **Historia Posterior:** `HU-MAS-064` (Desvinculación Controlada de Enlaces).

