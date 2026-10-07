---
id: HU-SIT-006
title: "Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios"
epic: "Operaciones Masivas y Actualización en Lote de Códigos Únicos"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-037
  - RN-SIT-038
  - RN-SIT-039
  - RN-SIT-040
  - RN-SIT-041
  - RN-SIT-042
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-10-06
---

# HU-SIT-006 -- Entregable Unificado: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

> **Tipo de Documento:** Entregable Unificado Docs-as-Code (5 Secciones Canónicas)  
> **Audiencia:** Product Owners, Comités de Arquitectura, Líderes Técnicos y Analistas QA  
> **Dominio:** `sites_inventory` | **Bounded Context:** `gestion_codigos_unicos`  
> **Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS)  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (`Operaciones`, `Reubicador`, `Desmontador`, `Regulatorio`, `Implementador`, `Administrador`) y las capacidades específicas del ciclo de vida (`Edit estado sitio`, `Edit operatividad sitio`, `Edit fecha baja sitio`, `Edit fecha trafico`, `Edit Codigo anterior`). Resto de secciones preservadas íntegramente.

---

## 1. Resumen Ejecutivo y Declaración de la Historia

### 1.1 Declaración de la Historia
**Como** Usuario autenticado con rol `Operaciones`, `Reubicador`, `Desmontador`, `Regulatorio`, `Implementador` o `Administrador` que cuente con las capacidades específicas del ciclo de vida (`Edit estado sitio`, `Edit operatividad sitio`, `Edit fecha baja sitio`, `Edit fecha trafico`, `Edit Codigo anterior`),  
**Quiero** Actualizar masivamente mediante un asistente guiado de 3 pasos los estados operativos, fechas críticas de ciclo de vida (baja, tráfico, master plan), correlaciones genealógicas de reubicaciones y nombres de estación de múltiples códigos únicos cargando archivos estructurados (`.xlsx` o `.csv`),  
**Para** Garantizar la consistencia operativa y regulatoria del inventario nacional de infraestructura celular y fija, sincronizar el cese o reactivación de tráfico, aplicar reglas de red móvil sin incurrir en ediciones manuales propensas a error y preservar la integridad de la auditoría histórica.

### 1.2 Justificación de Negocio y Beneficio
La administración del ciclo de vida de los sitios de telecomunicaciones involucra transiciones complejas entre su condición legal/administrativa (Activo/Inactivo) y su estado en el aire (Operativo/Inoperativo). `HU-SIT-006` extiende el motor base (`HU-SIT-005`) implementando las seis casuísticas semánticas de ciclo de vida del selector *"¿Qué vas a actualizar?"*:
1. **Estado y operatividad global:** Concilia administrativamente el servicio activo con la operatividad real, exigiendo fecha de baja para sitios inactivos.
2. **Fecha de baja de sitio:** Gestiona la baja formal con cascada automática de apagado de servicio y la reversión condicional mediante `'NULL'` restringida al nodo principal en familias de códigos similares.
3. **Última fecha de tráfico:** Actualiza la vigencia de tráfico de la red con desduplicación inteligente en el lote preservando la fecha más reciente (`max(fecha)`).
4. **Código anterior y reubicado:** Mapea la genealogía de sitios reubicados con estrictas validaciones anti-colisión, anti-autorreferencia y unicidad.
5. **Fecha de master plan:** Registra hitos prospectivos admitiendo identificación dual (por Código Único o por Código de Seguimiento de Búsqueda y Saneamiento).
6. **Nombre de estación:** Normaliza y asegura denominaciones irrepetibles a nivel nacional.

---

## 2. Especificación Funcional Resumida

### 2.1 Matriz de Casuísticas y Control RBAC Dinámico (`RN-SIT-005`)
La interfaz filtra dinámicamente el selector "¿Qué vas a actualizar?" mediante denegación silenciosa: si el usuario carece del rol o permiso correspondiente, la opción no se visualiza.

| Casuística Funcional | Rol / Permiso RBAC Requerido | Columnas Obligatorias / Clave | Regla Primaria |
| :--- | :--- | :--- | :---: |
| **1. Estado y operatividad global** | Rol: `Operaciones` | `Codigo Unico`, `Estado Global`, `Operatividad Global`, `fecha baja sitio` | `RN-SIT-037` |
| **2. Fecha de baja de sitio** | Permiso: `Edit fecha baja sitio` | `Codigo Unico`, `fecha baja sitio` (Fecha o `'NULL'`) | `RN-SIT-038` / `039` |
| **3. Última fecha de tráfico** | Permiso: `Edit fecha trafico` | `Codigo Unico`, `Última fecha tráfico` (Fecha o `'NULL'`) | `RN-SIT-040` |
| **4. Código anterior y reubicado** | Rol: `Reubicador` | `Codigo Unico`, `Codigo Anterior`, `Codigo Reubicado` | `RN-SIT-041` |
| **5. Fecha de master plan** | Rol: `Despliegue` | `Codigo Unico` (o Seguimiento BYS), `fecha master plan` | `RN-SIT-042` |
| **6. Nombre de estación** | Permiso: `Edit Nombre estacion` | `Codigo Unico`, `nombre estacion` | `RN-SIT-006` |

### 2.2 Reglas de Negocio Centrales
* **`RN-SIT-037` (Consistencia Estado/Operatividad):** Un sitio inactivo (`0`) exige operatividad inoperativa (`0`) (`MSG-SIT-ERR-022`) y fecha de baja obligatoria (`MSG-SIT-ERR-020`). Un sitio activo (`1`) exige fecha de baja vacía en template (`MSG-SIT-ERR-020`) y en sistema (`MSG-SIT-ERR-021`). En Capa Móvil exige requerimiento trunco o finalizado (`MSG-SIT-ERR-019`).
* **`RN-SIT-038` (Reversión Condicional de Baja):** Revertir baja con `'NULL'` se prohíbe si el código fue reubicado (`MSG-SIT-ERR-024`). Si tiene códigos similares, solo el código principal (`parent=true`) puede revertir la baja (`MSG-SIT-ERR-023`).
* **`RN-SIT-039` (Cascada Automática de Baja):** Asignar fecha de baja conmuta atómicamente el Estado Global a `0` y la Operatividad a `0`.
* **`RN-SIT-040` (Desduplicación Inteligente de Tráfico):** Si el mismo código viene repetido en el archivo, se toma determinísticamente `max(fecha)`. Procesa en bloques de 500 filas. Recalcula reactivamente el badge de tráfico ($\le 90$ días = verde).
* **`RN-SIT-041` (Anti-Colisión en Reubicaciones):** Prohíbe autorreferencia (`MSG-SIT-ERR-027` / `MSG-SIT-ERR-030`), repetición en columna (`MSG-SIT-ERR-026` / `MSG-SIT-ERR-029`) y reutilización de códigos ya enlazados (`MSG-SIT-ERR-025` / `MSG-SIT-ERR-028`). Excluye sitios BYS (`MSG-SIT-ERR-014`).
* **`RN-SIT-042` (Identificación Dual Master Plan):** Permite Código Único o Código de Seguimiento BYS (`MSG-SIT-ERR-031` si no existe). Admite fechas futuras $\ge 01/01/1990$.
* **`RN-SIT-035` / `RN-SIT-036` (Tolerancia a Fallos y Auditoría):** Persistencia exclusiva de registros con estado `OK`. Filas con error se omiten. Cada sitio modificado registra log atómico con origen `"IMPORTACIÓN MASIVA"`.

---

## 3. Especificación Técnica Resumida

### 3.1 Arquitectura de Implementación
* **Microservicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Aurora PostgreSQL 16 Multi-AZ / ElastiCache Redis / Apache Kafka MSK).
* **Desacoplamiento Validación / Ejecución:** El Paso 2 valida fila por fila y guarda el estado en `sitio_importacion_filas` vinculado a un `sessionImportId` (UUID). El Paso 3 ejecuta exclusivamente las filas `OK` en chunks transaccionales de 100 registros.

### 3.2 Contratos de Endpoints
* `POST /api/v1/sitios/importacion-masiva/validar`: Multipart con archivo, entidad y mapeo opcional. Retorna `sessionImportId`, conteo de conformes/errores y grilla detallada.
* `POST /api/v1/sitios/importacion-masiva/ejecutar`: JSON con `sessionImportId` y `confirmadoPorUsuario: true`. Aplica transacciones parciales, auditoría y emite evento Kafka.
* `GET /api/v1/sitios/importacion-masiva/plantillas/{entidad}` y `.../catalogos/{entidad}`: Descargas de soporte.

### 3.3 Event Streaming Asíncrono (Kafka)
* **Tópico:** `telecom.sites.eventos.v1`
* **Evento:** `ImportacionMasivaCicloVidaCompletadaEvent` con payload conteniendo `sessionImportId`, `entidad`, `totalActualizados`, `totalOmitidos` y timestamp UTC.

---

## 4. Criterios de Aceptación BDD (Gherkin)

```gherkin
Feature: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

  Background:
    Given un usuario autenticado con roles y permisos específicos para ciclo de vida de sitios
    And se ubica en el módulo "/uniquecodes/import-masive" en el Paso 1

  @HU-SIT-006 @smoke @happy_path
  Scenario: Actualización masiva de Estado y Operatividad con consistencia y cascada
    Given el usuario con rol "Operaciones" selecciona "¿Qué vas a actualizar?" = "Estado y operatividad global"
    When carga un archivo con 20 registros donde 18 cumplen las reglas y 2 violan consistencia
    And avanza al Paso 2 y ejecuta la validación
    Then la grilla muestra 18 filas en estado "OK" y 2 en estado "ERROR"
    When el usuario confirma la ejecución en el Paso 3
    Then se actualizan atómicamente los 18 sitios válidos y se omiten los 2 erróneos
    And cada sitio válido registra auditoría con origen "IMPORTACIÓN MASIVA"
    And se emite el mensaje MSG-SIT-SUC-003

  @HU-SIT-006 @validation @negative
  Scenario: Rechazo de reversión de baja para código no principal en códigos similares
    Given el usuario selecciona "Fecha de baja de sitio" y carga una fila con fecha "NULL" para el sitio "LI00045"
    When el sitio "LI00045" posee códigos similares pero no es el código principal (parent=false)
    Then en el Paso 2 la fila se marca con estado "ERROR"
    And la columna Observación detalla el mensaje MSG-SIT-ERR-023

  @HU-SIT-006 @deduplication
  Scenario: Desduplicación heurística de registros repetidos en última fecha de tráfico
    Given el archivo de "Última fecha de tráfico" contiene el código "LI07395" en 3 filas con fechas distintas
    When se ejecuta la validación en el Paso 2
    Then el sistema selecciona determinísticamente la fecha más reciente (max(fecha))
    And consolida un único registro en estado "OK" para el código "LI07395"

  @HU-SIT-006 @anticollision
  Scenario: Restricción anti-colisión en vinculación de código anterior repetido
    Given el archivo de "Código anterior y reubicado" presenta el mismo "Codigo Anterior" en dos filas distintas
    When se procesa la validación en el Paso 2
    Then ambas filas son marcadas con estado "ERROR"
    And muestran la observación MSG-SIT-ERR-026: "Codigo unico anterior repetido en la columna"
```

---

## 5. Matriz de Trazabilidad y Firmas

| Elemento | Identificador / Detalle |
| :--- | :--- |
| **Historia Madre / Épica** | `HL-SIT-001` (Gestión Maestra de Sitios e Infraestructura) |
| **Historia Base / Motor** | `HU-SIT-005` (Motor de Importación y Actualización Masiva en 3 Pasos) |
| **Entregable Funcional Detallado** | [`HU-SIT-006-funcional.md`](HU-SIT-006-funcional.md) / [Visor HTML](HU-SIT-006-funcional.html) |
| **Entregable Técnico Detallado** | [`HU-SIT-006-tecnica.md`](HU-SIT-006-tecnica.md) / [Visor HTML](HU-SIT-006-tecnica.html) |
| **Matriz Operacional** | `02_contexto/matrices/matriz_sites_inventory.csv` (Fila 6) |
| **Lead Developer / Arquitecto** | Carlos Alvarado |
| **Estado de Calidad** | Listo para Implementación (DoR Técnico y Funcional Aprobado) |
