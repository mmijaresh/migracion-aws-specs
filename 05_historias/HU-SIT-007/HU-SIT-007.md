---
id: HU-SIT-007
title: "Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario"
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
  - RN-SIT-027
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-043
  - RN-SIT-044
  - RN-SIT-045
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-048
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-10-06
---

# HU-SIT-007 -- Entregable Unificado: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

> **Tipo de Documento:** Entregable Unificado Docs-as-Code (5 Secciones Canónicas)  
> **Audiencia:** Product Owners, Comités de Arquitectura, Líderes Técnicos y Analistas QA  
> **Dominio:** `sites_inventory` | **Bounded Context:** `gestion_codigos_unicos`  
> **Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS)  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Operaciones, Administrador) autorizados para actualización masiva de georreferenciación y cumplimiento regulatorio según matriz RBAC. Resto de secciones preservadas íntegramente.

---

## 1. Resumen Ejecutivo y Declaración de la Historia

### 1.1 Declaración de la Historia
**Como** Usuario autenticado con rol `Operaciones` o `Administrador` autorizado para la actualización masiva de georreferenciación, parámetros de ubicación y cumplimiento regulatorio,  
**Quiero** Actualizar en bloque las coordenadas geográficas (latitud y longitud en WGS84 decimal), dirección física, altitud (m.s.n.m.), estructura político-administrativa (departamento, provincia, distrito y centro poblado) y la condición regulatoria de proximidad a centros penitenciarios de múltiples códigos únicos mediante plantillas Excel (`.xlsx`) o CSV (`.csv`),  
**Para** Garantizar la georreferenciación exacta del parque de infraestructura celular, evitar inconsistencias en el ubigeo nacional, automatizar la asignación de centros poblados por proximidad espacial, salvaguardar la bitácora técnica de inspecciones y cumplir rigurosamente con las normativas sectoriales del MTC y el INPE sobre estaciones en áreas de influencia penitenciaria, sin requerir edición manual registro a registro.

### 1.2 Justificación de Negocio y Beneficio
La precisión de la información geográfica y el cumplimiento normativo en recintos carcelarios son aspectos críticos para la red de telecomunicaciones. `HU-SIT-007` formaliza dos casuísticas clave del importador masivo (`HU-SIT-005`):
1. **Leyenda de ubicación:** Permite actualizar de forma simultánea coordenadas WGS84, altitud y jerarquía territorial en cascada (departamento $\rightarrow$ provincia $\rightarrow$ distrito $\rightarrow$ centro poblado). Además, incorpora un mecanismo de fallback inteligente que calcula y asigna el centro poblado automáticamente por proximidad espacial si la columna viene vacía, registrando además la bitácora técnica de inspección.
2. **Alrededor penitenciarios:** Clasifica masivamente las estaciones ubicadas en zonas de exclusión penitenciaria (INPE/MTC), permitiendo regular la potencia de transmisión y los protocolos de fiscalización.

---

## 2. Especificación Funcional Resumida

### 2.1 Matriz de Casuísticas y Control RBAC (`RN-SIT-005`)
El selector "¿Qué vas a actualizar?" aplica denegación silenciosa: si el usuario carece del rol `Operaciones`, las opciones no se muestran.

| Casuística Funcional | Rol Requerido | Columnas Obligatorias / Clave | Reglas Asociadas |
| :--- | :--- | :--- | :---: |
| **1. Leyenda de ubicación** | Rol: `Operaciones` / Permiso: `Edit Leyenda ubicacion` | `Codigo Unico`, `latitud`, `longitud`, `departamento`, `provincia`, `ditrito` (opcionales: `direccion`, `msnm`, `centro_poblado`, `tipo_inspeccion`, `fecha_inspeccion`) | `RN-SIT-043` a `047` |
| **2. Alrededor penitenciarios** | Rol: `Operaciones` | `Codigo Unico`, `alrededor_penitenciarios` ('SI' / 'NO') | `RN-SIT-048` |

### 2.2 Reglas de Negocio Centrales
* **`RN-SIT-043` (Coordenadas WGS84 y Altitud):** Latitud y Longitud exigen formato decimal con signo y punto (`/^-?\d+\.\d+$/`). Se prohíben comas y grados sexagesimales (`MSG-SIT-ERR-032` a `035`). Altitud `msnm` debe ser numérica $\ge 0$ (`MSG-SIT-ERR-036`).
* **`RN-SIT-044` (Jerarquía Territorial en Cascada):** Departamento debe existir en catálogo oficial. Provincia debe pertenecer al departamento (`MSG-SIT-ERR-037`). Distrito a la provincia (`MSG-SIT-ERR-038`). Centro poblado al distrito (`MSG-SIT-ERR-039`).
* **`RN-SIT-045` (Fallback Espacial de Centro Poblado):** Si `centro_poblado` viene vacío pero se suministran coordenadas válidas y distrito, el sistema calcula por proximidad espacial y asigna automáticamente el centro poblado sin emitir error.
* **`RN-SIT-046` (Rango Temporal de Inspección):** Fecha de inspección debe situarse entre `01/01/1990` y la fecha actual. No admite fechas futuras (`MSG-SIT-ERR-040`).
* **`RN-SIT-047` (Bitácora de Inspección):** Registra atómicamente una fila en la tabla de inspecciones con `fuente = 'actualizacion_masiva_codigos_unicos'`.
* **`RN-SIT-048` (Calificación Penitenciaria):** Flag 'SI' / 'NO' normalizado a booleano en la ficha técnica del sitio.
* **`RN-SIT-035` / `RN-SIT-036` (Tolerancia a Fallos y Auditoría):** Persistencia exclusiva de registros con estado `OK`. Bitácora inmutable con origen `"IMPORTACIÓN MASIVA"`.

---

## 3. Especificación Técnica Resumida

### 3.1 Arquitectura y Motor Espacial
* **Microservicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Aurora PostgreSQL 16 Multi-AZ / PostGIS habilitado para proximidad espacial / ElastiCache Redis / Apache Kafka MSK).
* **Resolución Espacial:** Motor geoespacial mediante funciones PostGIS (`ST_Distance` / `ST_MakePoint`) o cálculo euclidiano indexado en memoria en Redis para determinar el centro poblado más cercano dentro del polígono del distrito.

### 3.2 Contratos de Endpoints
* `POST /api/v1/sitios/importacion-masiva/ubicacion/validar`: Multipart con archivo, casuística y mapeo. Retorna `sessionImportId`, conteo de conformes/errores y grilla con observaciones de ubigeo o coordenadas.
* `POST /api/v1/sitios/importacion-masiva/ubicacion/ejecutar`: JSON con `sessionImportId`. Persiste en chunks de 100 registros en `sitios`, `ubicaciones_sitio`, `sitios_inspecciones` y `sitios_auditoria_log`.
* `GET /api/v1/sitios/importacion-masiva/plantillas/{entidad}` y `.../catalogos/{entidad}`: Descargas oficiales.

### 3.3 Event Streaming Asíncrono (Kafka)
* **Tópico:** `telecom.sites.eventos.v1`
* **Evento:** `ImportacionMasivaUbicacionCompletadaEvent` con identificadores y total de sitios actualizados para sincronización de mapas de cobertura y sistemas de monitoreo de red.

---

## 4. Criterios de Aceptación BDD (Gherkin)

```gherkin
Feature: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

  Background:
    Given un usuario autenticado con Rol "Operaciones"
    And se ubica en el submódulo "/uniquecodes/import-masive" en el Paso 1

  @HU-SIT-007 @smoke @happy_path
  Scenario: Actualización masiva exitosa de coordenadas y jerarquía de ubicación con fallback espacial
    Given el usuario selecciona "¿Qué vas a actualizar?" = "Leyenda de ubicación"
    When carga un archivo con 25 sitios con coordenadas válidas, departamento, provincia y distrito
    And 5 sitios tienen la columna centro_poblado vacía
    And pulsa el botón "VERIFICAR Y VALIDAR" en el Paso 2
    Then el sistema valida la jerarquía territorial (RN-SIT-044)
    And para los 5 sitios sin centro poblado ejecuta el cálculo espacial asignando el más cercano (RN-SIT-045)
    And la grilla muestra los 25 registros en estado "OK"
    When el usuario confirma la importación en el Paso 3
    Then los 25 sitios actualizan su ubicación en base de datos
    And se inserta la bitácora de inspección técnica con fuente "actualizacion_masiva_codigos_unicos" (RN-SIT-047)
    And cada sitio registra su asiento en la bitácora con origen "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se emite el toast MSG-SIT-SUC-003

  @HU-SIT-007 @validation @negative
  Scenario: Rechazo de coordenadas en formato no decimal WGS84
    Given el usuario carga una fila con latitud "-12,046374" (con coma) para el sitio "LI07395"
    When se ejecuta la validación en el Paso 2
    Then la fila es marcada con estado "ERROR"
    And la columna Observación detalla el mensaje MSG-SIT-ERR-033

  @HU-SIT-007 @validation @ubigeo
  Scenario: Rechazo de provincia no perteneciente al departamento informado
    Given el archivo contiene en una fila departamento "LIMA" y provincia "TRUJILLO"
    When se ejecuta la validación en el Paso 2
    Then la fila es marcada con estado "ERROR"
    And la observación muestra MSG-SIT-ERR-037: "No existe la provincia para ese departamento, porfavor verifique"

  @HU-SIT-007 @penitenciarios
  Scenario: Calificación regulatoria masiva de alrededor penitenciario
    Given el usuario selecciona "¿Qué vas a actualizar?" = "Alrededor penitenciarios"
    When carga un archivo con valores "SI" y "NO" para 10 sitios
    And confirma la ejecución en el Paso 3
    Then los 10 sitios actualizan su flag regulatorio y su auditoría histórica
```

---

## 5. Matriz de Trazabilidad y Firmas

| Elemento | Identificador / Detalle |
| :--- | :--- |
| **Historia Madre / Épica** | `HL-SIT-001` (Gestión Maestra de Sitios e Infraestructura) |
| **Historia Base / Motor** | `HU-SIT-005` (Motor de Importación y Actualización Masiva en 3 Pasos) |
| **Entregable Funcional Detallado** | [`HU-SIT-007-funcional.md`](HU-SIT-007-funcional.md) / [Visor HTML](HU-SIT-007-funcional.html) |
| **Entregable Técnico Detallado** | [`HU-SIT-007-tecnica.md`](HU-SIT-007-tecnica.md) / [Visor HTML](HU-SIT-007-tecnica.html) |
| **Matriz Operacional** | `02_contexto/matrices/matriz_sites_inventory.csv` (Fila 7) |
| **Lead Developer / Arquitecto** | Carlos Alvarado |
| **Estado de Calidad** | Listo para Implementación (DoR Técnico y Funcional Aprobado) |
