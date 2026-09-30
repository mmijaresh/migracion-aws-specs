---
id: HU-SIT-009
title: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue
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
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-009 -- Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Despliegue Móvil / Gestor de Planning de Infraestructura (`ROLE_DESPLIEGUE`, `ROLE_ADMIN`)
* **Quiero:** Importar en bloque archivos estructurados (Excel `.xlsx` o CSV `.csv`) para actualizar masivamente el estado del requerimiento de alta de despliegue, la Fecha Puesta en Servicio (PES), la Fecha de Trunco y los datos de inspección técnica de múltiples códigos únicos en una única transacción de lote
* **Para:** Alinear la entrada en operación comercial de las estaciones celulares con el inventario oficial, formalizar el cierre o cancelación de proyectos de despliegue en campo, certificar la puesta en servicio ante las áreas de Operaciones y Mantenimiento, y evitar inconsistencias de sitios activos que mantengan proyectos truncos pendientes

## 2. Reglas de Negocio (RN)
* `RN-SIT-056` [Precondición de Estación Celular Física]: El Código Único a procesar debe contar con al menos una estación celular física (EBC o HBTS) registrada y activa en el inventario (`MSG-SIT-ERR-050`).
* `RN-SIT-057` [Coherencia de Estado Finalizado Implementación]: El estado `'Finalizado Implementación'` exige de forma obligatoria una Fecha Puesta en Servicio (PES) válida y prohíbe terminantemente registrar Fecha de Trunco (`MSG-SIT-ERR-051`, `MSG-SIT-ERR-054`).
* `RN-SIT-058` [Coherencia de Estados Truncos y Prohibición de PES]: Los estados `'Trunco Implementación'` o `'Trunco BYS'` exigen Fecha de Trunco obligatoria y prohíben ingresar Fecha PES (`MSG-SIT-ERR-052`, `MSG-SIT-ERR-053`).
* `RN-SIT-059` [Bloqueo de Trunco ante PES o Baja Previa]: Si el sitio ya contaba con una Fecha PES activa en el inventario o registra Fecha de Baja Global previa, se bloquea la transición a trunco para evitar sobreescritura de desmantelamientos (`MSG-SIT-ERR-055`, `MSG-SIT-ERR-056`).
* `RN-SIT-060` [Incompatibilidad de Fechas Terminales en Fases Preliminares]: En estados iniciales o en curso (Diseño, Obras), no se permite ingresar Fecha PES ni Fecha Trunco (`MSG-SIT-ERR-060`).
* `RN-SIT-061` [Inspección Técnica Mandatoria]: Toda actualización de estado de despliegue o fechas terminales exige Tipo de Inspección y Fecha de Inspección válida entre 1990 y la fecha actual (`MSG-SIT-ERR-058`, `MSG-SIT-ERR-059`).
* `RN-SIT-062` [Auditoría de Despliegue]: Toda mutación de estado de obra o hitos PES/Trunco genera traza atómica en `sitio_auditoria_log` con origen `"IMPORTACIÓN MASIVA"`.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_DESPLIEGUE`, `ROLE_ADMIN`
* **OAuth2 Scope:** `sites-inventory:masivo:estacion`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint: Validar y Procesar Leyenda de Estación
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-estacion`
* **Request Body:**
```json
{
  "casuistica": "LEYENDA_ESTACION",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estadoRequerimientoAlta": "Finalizado Implementación",
      "fechaPes": "2026-07-15",
      "fechaTrunco": null,
      "tipoInspeccion": "PUESTA EN SERVICIO",
      "fechaInspeccion": "2026-07-15"
    }
  ]
}
```
* **Response 200 OK:**
```json
{
  "idSesionCarga": "c39d8e12-44a1-4781-9b22-817290184c71",
  "total": 1,
  "conformes": 1,
  "errores": 0,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "observacion": null
    }
  ]
}
```

### 3.3 Eventos Kafka MSK
* **Topic:** `hublean.sites-inventory.sitio-despliegue-actualizado.v1`
* **Key:** `codigoUnico`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Transición exitosa a 'Finalizado Implementación' con Fecha PES
* **Dado que** un Gestor de Despliegue sube una fila para `LI07395` con estado `'Finalizado Implementación'` y fecha PES `2026-07-15`
* **Cuando** valida en el Paso 2
* **Entonces** el sistema corrobora que el sitio tiene estación física EBC, no registra fecha trunco y califica la fila como `OK`
* **Y al confirmar en el Paso 3** la fecha PES queda asentada en el inventario y se emite el evento de despliegue a Kafka.

### Escenario 2: Bloqueo de trunco sobre sitio que ya operaba comercialmente con PES previa
* **Dado que** una fila declara estado `'Trunco Implementación'` para un sitio que ya tiene fecha PES registrada en base de datos
* **Cuando** se valida en el Paso 2
* **Entonces** la fila se califica con `ERROR` indicando `MSG-SIT-ERR-055` ("No se puede marcar trunco un sitio que ya registra Puesta en Servicio previa").

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Archivo Leyenda de Estación"]) --> ValEBC{"¿Tiene estación física EBC activa?"}
    ValEBC -- No --> ErrEBC["🔴 Error MSG-SIT-ERR-050"]
    ValEBC -- Sí --> EstadoReq{"Estado Requerimiento Alta"}

    EstadoReq -- "Finalizado Implementación" --> ValPES{"¿Fecha PES presente y Trunco vacío?"}
    ValPES -- No --> ErrPES["🔴 Error MSG-SIT-ERR-051 / 054"]
    ValPES -- Sí --> ValInsp{"¿Inspección válida (1990-hoy)?"}

    EstadoReq -- "Trunco Implementación/BYS" --> ValTrunco{"¿Fecha Trunco presente y sin PES/Baja previa?"}
    ValTrunco -- No --> ErrTrunco["🔴 Error MSG-SIT-ERR-052 / 055 / 056"]
    ValTrunco -- Sí --> ValInsp

    ValInsp -- No --> ErrInsp["🔴 Error MSG-SIT-ERR-058 / 059"]
    ValInsp -- Sí --> OkRow["🟢 Fila Conforme (OK)"]
```

### Evidencias de Pantalla (Assets)
- Pantalla Carga Paso 1: ![Paso 1](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)
- Plantilla Leyenda Torre/Estación: ![Plantilla](assets/plantilla_ejemplo_actualizacion_leyenda_torre.png)
- Pantalla Validación Paso 2: ![Paso 2](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)
- Pantalla Resultados Paso 3: ![Paso 3](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)
