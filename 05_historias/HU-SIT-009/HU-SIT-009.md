---
id: HU-SIT-009
title: "Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue"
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
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-056
  - RN-SIT-057
  - RN-SIT-058
  - RN-SIT-059
  - RN-SIT-060
  - RN-SIT-061
  - RN-SIT-062
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-10-06
---

# HU-SIT-009 -- Entregable Unificado: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

> **Tipo de Documento:** Entregable Unificado Docs-as-Code (5 Secciones Canónicas)  
> **Audiencia:** Product Owners, Comités de Arquitectura, Gestores de Despliegue Móvil y Analistas QA  
> **Dominio:** `sites_inventory` | **Bounded Context:** `gestion_codigos_unicos`  
> **Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS)  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Implementador/Despliegue, Planning, Operaciones, Administrador) autorizados para la administración masiva de hitos de obra, P.E.S., truncos y leyendas de estación según matriz RBAC. Resto de secciones preservadas íntegramente.

---

## 1. Resumen Ejecutivo y Declaración de la Historia

### 1.1 Declaración de la Historia
**Como** Usuario autenticado con rol `Implementador` (o `Despliegue Implementador`), `Planning`, `Operaciones` o `Administrador` facultado para la administración masiva de hitos de obra, puesta en servicio (P.E.S.), truncos y leyendas de estación,  
**Quiero** Importar en bloque archivos estructurados (Excel `.xlsx` o `.csv`) para actualizar masivamente el estado de requerimiento de alta de despliegue, la Fecha Inicial de Puesta en Servicio (PES), la Fecha de Trunco y los datos de inspección técnica de múltiples códigos únicos en una única operación de lote,  
**Para** Alinear la entrada en operación comercial de las estaciones celulares con el inventario oficial, formalizar el cierre o desistimiento de proyectos de despliegue en campo, certificar la puesta en servicio ante las áreas de Operaciones y Mantenimiento, y evitar inconsistencias de sitios activos que mantengan proyectos truncos pendientes.

### 1.2 Justificación de Negocio y Beneficio
La expansión celular involucra continuas transiciones de hitos de obra entre Despliegue, Operaciones y O&M. `HU-SIT-009` formaliza la opción **"Leyenda de estación"** del selector masivo (`HU-SIT-005`):
1. **Precondición de infraestructura celular:** Solo procesa sitios con al menos una estación celular física activa (EBC o HBTS), excluyendo candidatos preliminares de B&S (`RN-SIT-056`).
2. **Coherencia terminal en puesta en servicio (PES):** Para estado 'Finalizado Implementación', la Fecha PES es obligatoria y se prohíbe Fecha Trunco previa o en archivo (`RN-SIT-057`).
3. **Coherencia terminal en proyectos truncos:** Para 'Trunco Implementación' o 'Trunco BYS', la Fecha Trunco es obligatoria, se prohíbe Fecha PES en archivo y se bloquea si el sitio ya operaba comercialmente (`RN-SIT-058`) o registraba una baja global (`RN-SIT-059`).
4. **Protección de estados en curso:** Fases preliminares (diseño, búsqueda, obras) no pueden registrar fechas terminales activas (`RN-SIT-060`).
5. **Aval de inspección técnica:** Exige tipo y fecha de inspección técnica ($1990 \le \text{fecha} \le \text{hoy}$) para respaldar cualquier modificación de ciclo de vida (`RN-SIT-061`, `RN-SIT-046`, `RN-SIT-047`).

---

## 2. Especificación Funcional Resumida

### 2.1 Matriz de Casuística y Control RBAC (`RN-SIT-055`, `RN-SIT-005`)
El selector "¿Qué vas a actualizar?" aplica denegación silenciosa: si el usuario carece del rol `Despliegue` (o `Administrador`), la opción "Leyenda de estación" no aparece en el menú desplegable.

| Casuística Funcional | Rol RBAC Requerido | Columnas de la Plantilla | Reglas Asociadas |
| :--- | :--- | :--- | :---: |
| **Leyenda de estación** | `Despliegue` | `Código Único`, `Estado de Requerimiento de Alta`, `Fecha Puesta en Servicio (PES)`, `Fecha Trunco`, `Tipo de Inspección`, `Fecha de Inspección` | `RN-SIT-056` a `RN-SIT-062` |

### 2.2 Reglas de Negocio Centrales
* **`RN-SIT-056` (Precondición de Estación Celular Activa):** El sitio debe contar con al menos una estación EBC/HBTS en inventario (`MSG-SIT-ERR-050`) y no pertenecer a BYS (`MSG-SIT-ERR-014`).
* **`RN-SIT-057` (Finalizado Implementación):** Exige Fecha PES válida $\ge 01/01/1990$ (`MSG-SIT-ERR-051`, `MSG-SIT-ERR-057`) y prohíbe Fecha Trunco en archivo (`MSG-SIT-ERR-052`) o previa en inventario (`MSG-SIT-ERR-054`).
* **`RN-SIT-058` (Trunco de Implementación o BYS):** Exige Fecha Trunco válida (`MSG-SIT-ERR-056`), prohíbe Fecha PES en archivo (`MSG-SIT-ERR-052`) y bloquea si el sitio ya tenía Fecha PES registrada en inventario (`MSG-SIT-ERR-053`).
* **`RN-SIT-059` (Precedencia de Baja de Sitio Global):** Si el sitio tiene fecha de baja global registrada, se prohíbe transicionar a estado Trunco (`MSG-SIT-ERR-055`).
* **`RN-SIT-060` (Restricción de Hitos en Estados en Curso):** Fases intermedias (Por asignar, Asignado, En proceso B&S, etc.) no admiten Fecha PES ni Fecha Trunco activas (`MSG-SIT-ERR-060`).
* **`RN-SIT-061` (Inspección Técnica Condicional):** Tipo de inspección en catálogo (`Gabinete`, `Campo`, `MSG-SIT-ERR-059`) y fecha de inspección entre 1990 y la fecha actual (`MSG-SIT-ERR-058`, `MSG-SIT-ERR-040`).
* **`RN-SIT-035` / `RN-SIT-036` (Tolerancia a Fallos y Auditoría):** Persistencia exclusiva de registros `OK`. Inserción atómica en la bitácora con origen `"IMPORTACIÓN MASIVA"` y en la tabla de inspecciones (`RN-SIT-047`).

---

## 3. Especificación Técnica Resumida

### 3.1 Arquitectura de Componentes
* **Frontend:** Angular 17+ Standalone Components, Reactive Forms, PrimeNG Dropdown y FileUpload, inyección de directiva RBAC `hasRole('DESPLIEGUE')`.
* **Backend:** Microservicio `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Spring Data JPA / Apache POI Streaming / OpenCSV).
* **Persistencia:** Amazon Aurora PostgreSQL 16 Multi-AZ (`sitios`, `estaciones_celulares`, `sitio_despliegue_hitos`, `sitios_inspecciones`, `historico_codigo_unico`).

### 3.2 Contratos de Endpoints REST
* `POST /api/v1/sitios/importacion-masiva/estacion/validar`: Recibe archivo multipart, valida sintáctica y semánticamente el ciclo de vida y precondiciones de red. Retorna `sessionImportId`, conteo de conformes/errores y grilla con observaciones literales.
* `POST /api/v1/sitios/importacion-masiva/estacion/ejecutar`: Recibe `sessionImportId`. Persiste en chunks transaccionales de 100 registros únicamente las filas `OK`. Inserta inspecciones y bitácora atómica. Retorna total de actualizados (`MSG-SIT-SUC-003`).
* `GET /api/v1/sitios/importacion-masiva/plantillas/leyenda-estacion`: Descarga plantilla base Excel/CSV.
* `GET /api/v1/sitios/importacion-masiva/catalogos/leyenda-estacion`: Descarga catálogo oficial de estados de requerimiento y tipos de inspección.

### 3.3 Event Streaming Asíncrono (Kafka)
* **Tópico:** `telecom.sites.despliegue.eventos.v1`
* **Evento:** `ImportacionMasivaEstacionCompletadaEvent` con identificadores de sitios, nuevo estado de requerimiento, fecha PES/trunco y usuario para sincronización con sistemas de O&M, supervisión de red (NOC) y tableros de cobertura comercial.

---

## 4. Criterios de Aceptación BDD (Gherkin)

```gherkin
Feature: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

  Background:
    Given un usuario autenticado en la plataforma Sites Inventory
    And se ubica en el submódulo "/uniquecodes/import-masive" en el Paso 1 ("Importar archivo")

  @HU-SIT-009 @smoke @happy_path
  Scenario: Finalización masiva exitosa de implementación con Fecha PES e inspección técnica
    Given el usuario posee el Rol "Despliegue"
    When selecciona "¿Qué vas a actualizar?" = "Leyenda de estación"
    And carga un archivo con 20 sitios con estaciones celulares activas
    And cada fila especifica Estado = "Finalizado Implementación", Fecha PES válida y datos de inspección técnica
    And presiona "CONTINUAR" y luego "VERIFICAR Y VALIDAR" en el Paso 2
    Then el sistema verifica que todos los sitios cuentan con estaciones celulares activas (RN-SIT-056)
    And valida la obligatoriedad de la Fecha PES y la ausencia de Fecha Trunco (RN-SIT-057)
    And valida el tipo y rango de la fecha de inspección técnica (RN-SIT-061)
    And la grilla muestra los 20 registros con badge "OK"
    When el usuario pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN" en el Paso 3 y acepta el modal MSG-SIT-CNF-002
    Then los 20 sitios actualizan su estado a "Finalizado Implementación" y su Fecha PES
    And se insertan 20 registros atómicos en la tabla de inspecciones técnicas (RN-SIT-047)
    And se registra la traza histórica con origen "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se emite el toast de éxito MSG-SIT-SUC-003

  @HU-SIT-009 @rbac @denegacion_silenciosa
  Scenario: Denegación reactiva en selector para usuario sin rol Despliegue
    Given el usuario posee el Rol "Operaciones" (sin Rol "Despliegue")
    When despliega la lista del selector "¿Qué vas a actualizar?" en el Paso 1
    Then la opción "Leyenda de estación" NO aparece en el menú desplegable (RN-SIT-005)

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo por ausencia de estación celular física asociada al sitio
    Given el usuario carga una fila con el Código Único "LI99999" que no tiene estaciones celulares activas vinculadas
    When se ejecuta la validación en el Paso 2
    Then la fila es marcada con estado "ERROR"
    And la observación muestra MSG-SIT-ERR-050: "No existen estaciones registradas para este código único en el inventario."

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo de Finalizado Implementación con Fecha Trunco informada
    Given el usuario carga una fila con Estado = "Finalizado Implementación", Fecha PES = "15/08/2026" y Fecha Trunco = "10/08/2026"
    When se ejecuta la validación en el Paso 2
    Then la fila se clasifica como "ERROR"
    And la columna Observación detalla MSG-SIT-ERR-052: "Inconsistencia de ciclo de vida: La fecha puesta en servicio no corresponde a un estado Trunco."

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo de transición a Trunco para sitio con fecha de baja global previa
    Given el archivo contiene una fila con Estado = "Trunco Implementación" para un sitio que ya tiene Fecha de Baja de Site en inventario
    When se valida el archivo en el Paso 2
    Then la fila se clasifica como "ERROR"
    And se muestra MSG-SIT-ERR-055: "El código único tiene registrado una fecha de Baja de Site (global), por favor verifique."

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo de Fecha PES o Trunco en estados en curso
    Given el usuario carga una fila con Estado = "En proceso de implementación" y Fecha PES = "20/09/2026"
    When se ejecuta la validación en el Paso 2
    Then la fila se marca con estado "ERROR"
    And la columna Observación muestra MSG-SIT-ERR-060: "Inconsistencia de hito: No se permite registrar Fecha Puesta en Servicio ni Fecha Trunco para estados de despliegue iniciales o en curso."
```

---

## 5. Matriz de Trazabilidad y Firmas

| Elemento | Identificador / Detalle |
| :--- | :--- |
| **Historia Madre / Épica** | `HL-SIT-001` (Gestión Maestra de Sitios e Infraestructura) |
| **Historia Base / Motor** | `HU-SIT-005` (Motor de Importación y Actualización Masiva en 3 Pasos) |
| **Entregable Funcional Detallado** | [`HU-SIT-009-funcional.md`](HU-SIT-009-funcional.md) / [Visor HTML](HU-SIT-009-funcional.html) |
| **Entregable Técnico Detallado** | [`HU-SIT-009-tecnica.md`](HU-SIT-009-tecnica.md) / [Visor HTML](HU-SIT-009-tecnica.html) |
| **Matriz Operacional** | `02_contexto/matrices/matriz_sites_inventory.csv` (Fila 9) |
| **Lead Developer / Arquitecto** | Carlos Alvarado |
| **Estado de Calidad** | Listo para Implementación (DoR Técnico y Funcional Aprobado) |
