---
id: HU-SIT-032
title: "Carga Masiva: Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-145
  - RN-SIT-157
  - RN-SIT-158
  - RN-SIT-159
  - RN-SIT-160
status: Validado_Funcional
priority: High
---

# HU-SIT-032: Carga Masiva - Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena

## Sección 1: Descripción de la Historia de Usuario y Criterios de Aceptación (BDD)

### 1.1 Narrativa de Negocio
* **Como:** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Creación de Frecuencias".
* **Quiero:** Cargar un archivo CSV estructurado para dar de alta masivamente rangos de frecuencia operativa (inferior y superior), aperturas de haz (horizontal y vertical) y rangos de ganancia (mínima y máxima) asociados a modelos de antena existentes.
* **Para:** Poblar y mantener la base de conocimiento técnico y maestros de radiofrecuencia que utiliza el backend para calcular automáticamente la ganancia, apertura de haz y PIRE durante el alta y edición de celdas en toda la plataforma.

### 1.2 Criterios de Aceptación (Escenarios BDD Gherkin)

#### Escenario 1: Alta exitosa de rangos de frecuencia para modelo de antena existente
* **Dado que** el usuario cuenta con el permiso activo de "Creación de Frecuencias" (`RN-SIT-157`),
* **Y** selecciona la opción "Crear frecuencias" en el asistente del Importador Masivo,
* **Cuando** adjunta un archivo CSV con las 7 columnas técnicas requeridas para el modelo `APXVLL19P-C`:
  | Modelo Antena | Frecuencia Inferior | Frecuencia Superior | Ancho Haz Vertical | Ancho Haz Horizontal | Ganancia Mínima | Ganancia Máxima |
  | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
  | `APXVLL19P-C` | `1710.00` | `2170.00` | `6.50` | `65.00` | `17.20` | `18.50` |
* **Y** presiona el botón "Validar",
* **Entonces** el sistema valida que el modelo de antena exista en el catálogo maestro (`RN-SIT-145`),
* **Y** verifica que la frecuencia inferior sea estrictamente menor a la frecuencia superior (`RN-SIT-158`),
* **Y** valida que la ganancia mínima sea menor o igual a la ganancia máxima (`RN-SIT-159`),
* **Y** marca la fila con estado `OK`, habilitando el botón "Confirmar e importar",
* **Y** al confirmar en el Paso 3, persiste el registro en el maestro de radiofrecuencia (`RN-SIT-160`) y emite el mensaje `MSG-SIT-SUC-011`.

#### Escenario 2: Rechazo por modelo de antena no catalogado (`RN-SIT-145`)
* **Dado que** el usuario procesa un archivo CSV en el Paso 2 de verificación,
* **Cuando** una fila contiene el modelo de antena `ANT-INEXISTENTE-MODEL-X`,
* **Entonces** el sistema comprueba que no figura en el catálogo maestro de modelos de antena,
* **Y** marca la fila con estado `ERROR`, reportando el mensaje oficial `MSG-SIT-ERR-070`.

#### Escenario 3: Rechazo por inconsistencia lógica en frecuencias (`Frecuencia Inferior >= Frecuencia Superior`) (`RN-SIT-158`)
* **Dado que** el usuario se encuentra en el Paso 2 de validación preliminar,
* **Cuando** en el archivo CSV se ingresa `Frecuencia Inferior = 2170.00` y `Frecuencia Superior = 1710.00`,
* **Entonces** el sistema detecta la inconsistencia de rangos (`Frecuencia Inferior >= Frecuencia Superior`),
* **Y** marca la fila con estado `ERROR`, emitiendo el mensaje `MSG-SIT-ERR-112`.

#### Escenario 4: Admisión de magnitudes negativas dentro del rango [-9999.99 a 9999.99] (`RN-SIT-158`, `RN-SIT-159`)
* **Dado que** ciertos parámetros técnicos experimentales o atenuaciones operan con magnitudes negativas,
* **Cuando** se ingresa un rango con valores numéricos negativos dentro de `[-9999.99 a 9999.99]` (ej. `Frecuencia Inferior = -100.00` y `Frecuencia Superior = 50.00`),
* **Entonces** el sistema admite la fila como válida (`OK`) sin restringir a valores estrictamente positivos (`RN-SIT-158`).

#### Escenario 5: Tolerancia a solapamiento (*overlapping*) y duplicidad técnica (`RN-SIT-158`, `RN-SIT-160`)
* **Dado que** un modelo de antena ya cuenta con el rango `1710.00 - 2170.00` registrado,
* **Cuando** el usuario procesa un nuevo archivo con exactamente los mismos valores para dicho modelo o con un rango solapado (`1800.00 - 2100.00`),
* **Entonces** el sistema valida la fila con estado `OK` sin emitir alertas ni bloqueos por duplicidad (`RN-SIT-158`, `RN-SIT-160`), procediendo con su inserción en el maestro técnico.

---

## Sección 2: Diagrama de Proceso de Negocio

```mermaid
flowchart TD
    id_start(["🟢 Inicio"]) --> Step1["Paso 1: Carga de Archivo CSV"]
    Step1 --> OptSelect["Seleccionar Opción: Crear frecuencias"]
    OptSelect --> RBACCheck{"¿Usuario posee permiso Creación de Frecuencias? (RN-SIT-157)"}
    
    RBACCheck -- No --> ErrRBAC["Bloquear opción en UI / HTTP 403 (MSG-SIT-ERR-110)"]
    RBACCheck -- Sí --> TemplateDL["Descargar Plantilla Base (7 Columnas Técnicas)"]
    
    TemplateDL --> UploadFile["Adjuntar Archivo CSV delimitado por comas"]
    UploadFile --> Step2["Paso 2: Validación y Mapeo Dinámico"]
    
    Step2 --> MapCols["Mapear 7 selectores: Modelo Antena, Frec Inf, Frec Sup, Haz Vert, Haz Horiz, Gan Min, Gan Max"]
    MapCols --> CheckAnt{"¿Modelo Antena existe en catálogo maestro? (RN-SIT-145)"}
    
    CheckAnt -- No --> ErrAnt["Marcar ERROR: MSG-SIT-ERR-070"]
    CheckAnt -- Sí --> CheckRangeNum{"¿Valores numéricos dentro de [-9999.99 a 9999.99]? (RN-SIT-158)"}
    
    CheckRangeNum -- No --> ErrNum["Marcar ERROR: MSG-SIT-ERR-113"]
    CheckRangeNum -- Sí --> CheckFrec{"¿Frecuencia Inferior < Frecuencia Superior? (RN-SIT-158)"}
    
    CheckFrec -- No --> ErrFrec["Marcar ERROR: MSG-SIT-ERR-112"]
    CheckFrec -- Sí --> CheckGan{"¿Ganancia Mínima <= Ganancia Máxima? (RN-SIT-159)"}
    
    CheckGan -- No --> ErrGan["Marcar ERROR: MSG-SIT-ERR-112"]
    CheckGan -- Sí --> AllowOverlap["Admitir solapamiento y duplicidad técnica (RN-SIT-158, RN-SIT-160)"]
    AllowOverlap --> RowOK["Marcar fila OK"]
    
    RowOK --> Step3["Paso 3: Confirmación e Importación Definitiva"]
    ErrAnt --> Step3Summary["Resumen de Validación (Exportable a Excel)"]
    ErrNum --> Step3Summary
    ErrFrec --> Step3Summary
    ErrGan --> Step3Summary
    
    Step3 --> PersistDB["Persistencia en tbl_maestro_frecuencias_antena (JDBC Batching)"]
    PersistDB --> FeedCalc["Alimentar motor de cálculo de PIRE y azimut (RN-SIT-160)"]
    FeedCalc --> EmitKafka["Publicar Evento antenna.frequencies.registered.v1"]
    EmitKafka --> id_end(["🔴 Fin: Grilla final CREADO + Toast MSG-SIT-SUC-011"])
```

---

## Sección 3: Reglas de Negocio Aplicables y Mensajería

### 3.1 Catálogo de Reglas de Negocio

| Código | Nombre de la Regla | Condición Funcional y Comportamiento |
| :--- | :--- | :--- |
| **`RN-SIT-157`** | Control de Permisos (Creación de Frecuencias) | Exige que el usuario cuente con el permiso de backend `sites:frequencies:create` ("Creación de Frecuencias"). De no poseerlo, la opción no se visualiza y la API deniega con HTTP 403 (`MSG-SIT-ERR-110`). |
| **`RN-SIT-145`** | Validación Estricta de Catálogo de Modelos de Antena | El modelo de antena debe coincidir activamente con una entrada vigente del catálogo maestro. Si no coincide, rechazo con `MSG-SIT-ERR-070`. |
| **`RN-SIT-158`** | Consistencia Lógica de Frecuencias (Inf < Sup) y Rango Numérico | Valida que `Frecuencia Inferior < Frecuencia Superior`. Admite magnitudes numéricas negativas en el rango `[-9999.99 a 9999.99]`. Tolera el solapamiento (*overlapping*) y la duplicidad de registros para un mismo modelo sin bloqueos de unicidad. |
| **`RN-SIT-159`** | Consistencia Lógica de Ganancias (Min <= Max) | Si se informa el valor opcional de `Ganancia Mínima`, este debe ser menor o igual a `Ganancia Máxima`. Admite negativos en el rango `[-9999.99 a 9999.99]`. De incumplirse, rechazo con `MSG-SIT-ERR-112`. |
| **`RN-SIT-160`** | Impacto en Motor de Cálculos (Maestro Técnico) | Los rangos registrados alimentan el motor de cálculo automático de ganancias, aperturas de haz y balance de enlace PIRE en celdas. |

### 3.2 Mensajería Oficial

| Código Mensaje | Tipo | Texto Oficial / Plantilla | Momento de Activación |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-070`** | Error | *"El modelo de antena '{modelo_antena}' no existe en el catálogo maestro."* | Validación Paso 2: modelo no encontrado en catálogo maestro (`RN-SIT-145`). |
| **`MSG-SIT-ERR-111`** | Error | *"El campo '{campo}' es obligatorio y no puede quedar vacío."* | Validación Paso 2: columna mandatoria vacía. |
| **`MSG-SIT-ERR-112`** | Error | *"Inconsistencia lógica de rango: El valor inferior ({val_inf}) debe ser menor que el valor superior ({val_sup})."* | Validación Paso 2: `Frecuencia Inferior >= Superior` o `Ganancia Mínima > Máxima` (`RN-SIT-158`, `RN-SIT-159`). |
| **`MSG-SIT-ERR-113`** | Error | *"Valor numérico fuera del rango técnico permitido [-9999.99 a 9999.99]."* | Validación Paso 2: magnitud numérica fuera de límites (`RN-SIT-158`). |
| **`MSG-SIT-SUC-011`** | Éxito | *"Carga procesada exitosamente. Se crearon {n} rangos de frecuencia de {total} evaluados."* | Confirmación Paso 3: fin de persistencia masiva. |

---

## Sección 4: Especificación de Arquitectura de Integración y Servicios Cloud Target

### 4.1 Contratos de Integración REST / OpenAPI

* **Validación Masiva de Frecuencias:** `POST /api/v1/antenas/masivo/frecuencias/validar`
  - *Consumes:* `multipart/form-data` (archivo CSV con 7 columnas técnicas).
  - *Produces:* `application/json` (`ResumenValidacionDTO` con filas `OK` y `ERROR`).
* **Ejecución de Alta Masiva:** `POST /api/v1/antenas/masivo/frecuencias/ejecutar`
  - *Consumes:* `multipart/form-data` o `application/json` con token de validación.
  - *Produces:* `application/json` (`ResumenEjecucionDTO` con conteo de creados y omitidos).

### 4.2 Arquitectura Cloud Target (AWS)
* **Microservicio:** `ms-cell-inventory` / módulo técnico de antenas desplegado en Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x).
* **Base de Datos:** Amazon Aurora PostgreSQL Serverless v2.
  - Tabla principal: `tbl_maestro_frecuencias_antena` (almacena rangos de frecuencias, anchos de haz y ganancias).
  - Tabla de auditoría: `tbl_auditoria_frecuencias_antena`.
* **Mensajería EDA:** Apache Kafka MSK emitiendo el evento `antenna.frequencies.registered.v1` bajo el estándar CloudEvents v1.0.

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Dependencias del Módulo
* **Épica Madre:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Historia Base:** `HU-SIT-014` (Motor Transaccional y Asistente Wizard de Importación Masiva).
* **Dominio Compartido:** `usuarios` (Permiso RBAC: `sites:frequencies:create`).
* **Módulo Consumidor:** Cálculos de PIRE y balance de potencia en edición y alta de celdas (`RN-SIT-101`, `RN-SIT-143`, `RN-SIT-160`).

### 5.2 Control de Cambios

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-10-28 | IA Antigravity | Generación inicial basada en requerimiento funcional consolidado (`HU-SIT-032-input.md`). Incorpora tolerancia a solapamiento (`RN-SIT-158`, `RN-SIT-160`), magnitudes negativas y validación de consistencias lógicas. Estado: `Generated`. |
