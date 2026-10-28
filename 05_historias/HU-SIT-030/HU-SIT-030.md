---
id: HU-SIT-030
title: "Carga Masiva: Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-151
  - RN-SIT-152
  - RN-SIT-153
status: Validado_Funcional
priority: High
---

# HU-SIT-030: Carga Masiva - Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)

## Sección 1: Descripción de la Historia de Usuario y Criterios de Aceptación (BDD)

### 1.1 Narrativa de Negocio
* **Como:** Usuario Operativo / Clasificación de Infraestructura con permiso de "Edición de Celdas".
* **Quiero:** Cargar un archivo CSV para actualizar de forma masiva la categorización tipológica (Subtipo EBC: Macro, Micro, Small Cell, Indoor, DAS, etc.) en celdas existentes, validando su correspondencia con el catálogo maestro.
* **Para:** Homogeneizar la clasificación arquitectónica del parque celular para fines de reportes regulatorios, segmentación de mantenimiento y análisis de despliegue sin impactar en parámetros técnicos de radiofrecuencia.

### 1.2 Criterios de Aceptación (Escenarios BDD Gherkin)

#### Escenario 1: Validación exitosa y actualización de Subtipo EBC válido
* **Dado que** el usuario cuenta con el permiso activo de "Edición de Celdas",
* **Y** selecciona la opción "Editar celdas: Subtipo (EBC)" en el Importador Masivo,
* **Cuando** adjunta un archivo CSV con la celda `LIM-SJL-0010-L1` y el subtipo `Macro`,
* **Y** presiona el botón "Validar",
* **Entonces** el sistema verifica que la celda exista en inventario (`RN-SIT-107`),
* **Y** comprueba que `Macro` figure como registro activo en el catálogo maestro (`RN-SIT-151`),
* **Y** marca la fila con estado `OK`, habilitando el botón "Confirmar Carga",
* **Y** al confirmar la carga, persiste el subtipo EBC sin alterar los parámetros de radiofrecuencia (`RN-SIT-153`) y emite el mensaje `MSG-SIT-SUC-011`.

#### Escenario 2: Rechazo por Subtipo EBC no existente en catálogo maestro (`RN-SIT-151`)
* **Dado que** el usuario se encuentra en el Paso 2 de validación previa,
* **Cuando** procesa una fila con la celda `LIM-ATE-0022-L1` y el subtipo `MEGA_TORRE_ESPECIAL`,
* **Entonces** el sistema constata que el valor no existe en el catálogo maestro de Subtipos EBC (`RN-SIT-151`),
* **Y** marca la fila con estado `ERROR`, reportando el mensaje `MSG-SIT-ERR-108`.

#### Escenario 3: Rechazo bloqueante por intento de vaciado explícito (`RN-SIT-152`)
* **Dado que** toda celda requiere obligatoriamente una clasificación de subtipo EBC asignada,
* **Cuando** el usuario envía en la columna Subtipo (EBC) el valor literal `"null"`,
* **Entonces** el sistema rechaza la fila con estado `ERROR` bajo la regla `RN-SIT-152`,
* **Y** notifica el error oficial `MSG-SIT-ERR-109`.

#### Escenario 4: Preservación del Subtipo EBC por columna en blanco (`RN-SIT-103`)
* **Dado que** una celda posee configurado el subtipo `Micro`,
* **Cuando** el archivo CSV incluye la celda con la columna Subtipo (EBC) vacía (en blanco),
* **Entonces** el sistema no modifica ni borra el valor preexistente, preservando intacto el subtipo `Micro` en la celda (`RN-SIT-103`).

#### Escenario 5: Admisión de Subtipos EBC heterogéneos en celdas del mismo nodo físico
* **Dado que** dos celdas (`LIM-MFL-0005-U1` y `LIM-MFL-0005-L1`) pertenecen al mismo nodo físico o Código Único `LIM-0005`,
* **Cuando** en el archivo se asigna el subtipo `Micro` a la primera y `DAS` a la segunda,
* **Entonces** el sistema valida ambas filas con estado `OK` sin exigir homogeneidad intra-nodo (`RN-SIT-151`, `RN-SIT-153`).

---

## Sección 2: Diagrama de Proceso de Negocio

```mermaid
flowchart TD
    id_start(["🟢 Inicio"]) --> Step1["Paso 1: Carga de Archivo CSV"]
    Step1 --> OptSelect["Seleccionar Opción: Editar celdas: Subtipo (EBC)"]
    OptSelect --> TemplateDL["Descargar Plantilla Base (Celda, Subtipo EBC)"]
    TemplateDL --> UploadFile["Adjuntar Archivo CSV"]
    UploadFile --> Step2["Paso 2: Validación y Mapeo"]
    
    Step2 --> CheckCell{"¿Celda existe en inventario? (RN-SIT-107)"}
    CheckCell -- No --> ErrCell["Marcar ERROR: MSG-SIT-ERR-078"]
    CheckCell -- Sí --> CheckNull{"¿Valor es 'null'? (RN-SIT-152)"}
    
    CheckNull -- Sí --> ErrNull["Marcar ERROR: MSG-SIT-ERR-109 (Vaciado prohibido)"]
    CheckNull -- No --> CheckBlank{"¿Valor en blanco? (RN-SIT-103)"}
    
    CheckBlank -- Sí --> KeepPrev["Preservar Subtipo EBC actual en celda"]
    KeepPrev --> RowOK["Marcar OK"]
    
    CheckBlank -- No --> CheckCat{"¿Existe en Catálogo Subtipo EBC? (RN-SIT-151)"}
    CheckCat -- No --> ErrCat["Marcar ERROR: MSG-SIT-ERR-108"]
    CheckCat -- Sí --> CheckHetero["Admitir subtipo sin validar estructura física ni homogeneidad de nodo"]
    CheckHetero --> RowOK
    
    RowOK --> Step3["Paso 3: Confirmación e Importación"]
    ErrCell --> Step3Summary["Resumen de Validación (Exportable a Excel)"]
    ErrNull --> Step3Summary
    ErrCat --> Step3Summary
    
    Step3 --> PersistDB["Persistencia en Lote (JDBC Batching en Aurora)"]
    PersistDB --> NoRFRecalc["Aislamiento RF: Cero recálculo de PIRE, azimut o tilt (RN-SIT-153)"]
    NoRFRecalc --> EmitKafka["Publicar Evento cell.inventory.subtipo-ebc.updated.v1"]
    EmitKafka --> id_end(["🔴 Fin: Toast MSG-SIT-SUC-011"])
```

---

## Sección 3: Reglas de Negocio Aplicables y Mensajería

### 3.1 Catálogo de Reglas de Negocio

| Código | Nombre de la Regla | Condición Funcional y Comportamiento |
| :--- | :--- | :--- |
| **`RN-SIT-151`** | Validación Estricta de Catálogo de Subtipos EBC | El valor enviado debe coincidir con una entrada activa en el catálogo maestro (Macro, Micro, Pico, DAS, Small Cell, etc.). No valida compatibilidad con la estructura física del sitio y opera por celda admitiendo subtipos heterogéneos en un mismo nodo físico. |
| **`RN-SIT-152`** | Prohibición de Vaciado en Subtipo EBC | Toda celda requiere obligatoriamente una clasificación tipológica; se prohíbe el envío explícito de `"null"` o vaciado. |
| **`RN-SIT-153`** | Aislamiento Técnico (Subtipo EBC) | La clasificación tipológica no altera potencias, azimut, tilt, modelos de antena, sectores ni cálculos de radiofrecuencia (PIRE). |
| **`RN-SIT-107`** | Validación de Existencia de Celda | El código de celda debe existir activamente en el inventario. |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. |

### 3.2 Mensajería Oficial

| Código Mensaje | Tipo | Texto Oficial / Plantilla | Momento de Activación |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | *"La celda '{codigo_celda}' no existe en el inventario."* | Validación Paso 2: celda no localizada en base de datos (`RN-SIT-107`). |
| **`MSG-SIT-ERR-108`** | Error | *"El Subtipo EBC '{subtipo_ebc}' no existe en el catálogo maestro."* | Validación Paso 2: valor no encontrado en catálogo maestro (`RN-SIT-151`). |
| **`MSG-SIT-ERR-109`** | Error | *"Prohibido vaciar el Subtipo EBC. La celda requiere una clasificación obligatoria."* | Validación Paso 2: envío del valor `"null"` (`RN-SIT-152`). |
| **`MSG-SIT-SUC-011`** | Éxito | *"Carga procesada exitosamente. Se actualizaron {n} registros de {total} evaluados."* | Confirmación Paso 3: fin de persistencia masiva. |

---

## Sección 4: Especificación de Arquitectura de Integración y Servicios Cloud Target

### 4.1 Contratos de Integración REST / OpenAPI

* **Validación Masiva:** `POST /api/v1/celdas/masivo/subtipo-ebc/validar`
  - *Consumes:* `multipart/form-data` (archivo CSV delimitado por comas).
  - *Produces:* `application/json` (`ResumenValidacionDTO` con filas válidas y observadas).
* **Ejecución de Carga:** `POST /api/v1/celdas/masivo/subtipo-ebc/ejecutar`
  - *Consumes:* `multipart/form-data` o `application/json` con token de validación.
  - *Produces:* `application/json` (`ResumenEjecucionDTO` con conteo de actualizados y omitidos).

### 4.2 Arquitectura Cloud Target (AWS)
* **Microservicio:** `ms-cell-inventory` desplegado en Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x).
* **Base de Datos:** Amazon Aurora PostgreSQL Serverless v2.
  - Tabla principal: `tbl_celdas` (columna `subtipo_ebc VARCHAR(50) NOT NULL`).
  - Tabla de auditoría: `tbl_auditoria_celdas`.
* **Mensajería EDA:** Apache Kafka MSK emitiendo el evento `cell.inventory.subtipo-ebc.updated.v1` bajo el estándar CloudEvents v1.0.

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Dependencias del Módulo
* **Épica Madre:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Historia Base:** `HU-SIT-014` (Motor Transaccional y Asistente Wizard de Importación).
* **Dominio Compartido:** `usuarios` (Permisos RBAC: `sites:cells:write` para edición).

### 5.2 Control de Cambios

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-10-28 | IA Antigravity | Generación inicial basada en requerimiento funcional consolidado (`HU-SIT-030-input.md`). Estado: `Generated`. |
