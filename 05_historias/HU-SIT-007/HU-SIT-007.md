---
id: HU-SIT-007
title: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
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
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2 (con PostGIS)
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-007 -- Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Operaciones (`ROLE_OPERACIONES`) con permisos de georreferenciación y cumplimiento regulatorio
* **Quiero:** Actualizar en lote las coordenadas geográficas (latitud y longitud WGS84 decimal), dirección física, altitud (m.s.n.m.), estructura político-administrativa (departamento, provincia, distrito y centro poblado) y la condición regulatoria de proximidad a centros penitenciarios de múltiples códigos únicos mediante plantillas Excel (`.xlsx`) o CSV
* **Para:** Garantizar la georreferenciación exacta del parque de infraestructura celular, evitar inconsistencias en el ubigeo nacional, automatizar la asignación de centros poblados por proximidad espacial, salvaguardar la bitácora técnica de inspecciones y cumplir rigurosamente con las normativas sectoriales del MTC y el INPE sobre estaciones en áreas de influencia penitenciaria

## 2. Reglas de Negocio (RN)
* `RN-SIT-043` [Validación de Coordenadas WGS84 y Altitud]: Latitud y longitud deben expresarse en grados decimales con punto dentro de los límites territoriales de Perú (Lat: `[-18.5, 0.0]`, Long: `[-81.5, -68.5]`). La altitud debe ser un valor entero positivo mayor a cero (`MSG-SIT-ERR-032`, `MSG-SIT-ERR-033`).
* `RN-SIT-044` [Validación en Cascada de Estructura Territorial UBIGEO]: El departamento debe existir, la provincia pertenecer a dicho departamento y el distrito a dicha provincia (`MSG-SIT-ERR-034`).
* `RN-SIT-045` [Fallback de Georreferenciación Espacial de Centro Poblado]: Si la columna Centro Poblado viene vacía en la plantilla, el sistema ejecuta una consulta espacial PostGIS (`ST_ClosestPoint` / `ST_DWithin`) calculando el centro poblado más próximo dentro de un radio de 5 km; si excede dicho radio, se asigna como fallback el nombre del distrito cabecera.
* `RN-SIT-046` [Rango Válido de Fecha de Inspección]: La fecha de inspección técnica debe estar comprendida entre el año 1990 y la fecha actual de carga (`MSG-SIT-ERR-037`).
* `RN-SIT-047` [Persistencia Atómica de Inspección Técnica]: La actualización de leyenda de ubicación inserta obligatoriamente un registro en la tabla `sitio_inspeccion` consignando tipo de inspección, fecha, usuario y origen `'actualizacion_masiva_codigos_unicos'`.
* `RN-SIT-048` [Valores Normalizados de Alrededor Penitenciario]: El flag solo admite valores normalizados `'SI'` o `'NO'`; cualquier otro texto se rechaza con `MSG-SIT-ERR-040`.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_OPERACIONES`, `ROLE_ADMIN`
* **OAuth2 Scopes:**
  - `sites-inventory:masivo:ubicacion`
  - `sites-inventory:masivo:penitenciario`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint: Validar y Procesar Ubicación y Penitenciarios
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-ubicacion`
* **Request Body:**
```json
{
  "casuistica": "LEYENDA_UBICACION",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "direccion": "AV. JAVIER PRADO ESTE 4200",
      "departamento": "LIMA",
      "provincia": "LIMA",
      "distrito": "SANTIAGO DE SURCO",
      "centroPoblado": null,
      "latitud": -12.0864,
      "longitud": -76.9741,
      "msnm": 140,
      "tipoInspeccion": "REPLANTEO",
      "fechaInspeccion": "2026-08-10"
    }
  ]
}
```
* **Response 200 OK:**
```json
{
  "idSesionCarga": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "total": 1,
  "conformes": 1,
  "errores": 0,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "centroPobladoResuelto": "MONTERRICO (Auto-resuelto por PostGIS)",
      "observacion": null
    }
  ]
}
```

### 3.3 Eventos Kafka MSK
* **Topic:** `hublean.sites-inventory.sitio-ubicacion-actualizado.v1`
* **Key:** `codigoUnico`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Inferencia espacial de centro poblado por proximidad PostGIS
* **Dado que** el gestor sube una fila de ubicación para el código `LI07395` con centro poblado vacío
* **Cuando** se ejecuta la validación del Paso 2
* **Entonces** el motor geoespacial ubica las coordenadas en Lima y asigna automáticamente el centro poblado más próximo dentro de 5 km
* **Y** la fila se marca con estado `OK` indicando el valor inferido.

### Escenario 2: Rechazo por coordenadas fuera del territorio peruano
* **Dado que** una fila contiene latitud `15.4500` (hemisferio norte)
* **Cuando** se valida en el Paso 2
* **Entonces** la fila se marca con `ERROR` indicando `MSG-SIT-ERR-032` ("Coordenadas fuera del rango territorial de Perú").

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Archivo de Ubicación / Penitenciario"]) --> Tipo{"¿Qué casuística?"}

    Tipo -- "Leyenda de Ubicación" --> ValCoords{"¿Coordenadas Perú y msnm > 0?"}
    ValCoords -- No --> ErrCoords["🔴 Error MSG-SIT-ERR-032 / 033"]
    ValCoords -- Sí --> ValUbigeo{"¿Cascada Depto/Prov/Dist OK?"}
    ValUbigeo -- No --> ErrUbigeo["🔴 Error MSG-SIT-ERR-034"]
    ValUbigeo -- Sí --> CheckCP{"¿Centro Poblado vacío?"}
    CheckCP -- Sí --> PostGIS["Inferencia PostGIS ST_ClosestPoint (Radio 5 km)"]
    CheckCP -- No --> OkUbic["🟢 Conforme (Inspección en rango 1990-hoy)"]
    PostGIS --> OkUbic

    Tipo -- "Alrededor Penitenciario" --> ValPen{"¿Valor SI / NO?"}
    ValPen -- No --> ErrPen["🔴 Error MSG-SIT-ERR-040"]
    ValPen -- Sí --> OkPen["🟢 Conforme"]
```

### Evidencias de Pantalla (Assets)
- Pantalla Carga Paso 1: ![Paso 1](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)
- Pantalla Validación Paso 2: ![Paso 2](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)
- Pantalla Resultados Paso 3: ![Paso 3](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)
