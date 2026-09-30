---
id: HU-SIT-008
title: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios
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
  - RN-SIT-049
  - RN-SIT-050
  - RN-SIT-051
  - RN-SIT-052
  - RN-SIT-053
  - RN-SIT-054
  - RN-SIT-055
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-008 -- Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Contratos y Arrendamientos / Gestor de Operaciones de Infraestructura (`ROLE_CONTRATOS`, `ROLE_OPERACIONES`, `ROLE_ADMIN`)
* **Quiero:** Importar en lote archivos estructurados (Excel `.xlsx` o CSV `.csv`) para actualizar las condiciones de arrendamiento, cánones de renta, plazos contractuales, razones sociales de propietarios y régimen de tenencia física de múltiples sitios en una sola operación
* **Para:** Mantener al día la información económica, legal e inmobiliaria de los sitios celulares, asegurar la correcta imputación de costos de renta, evitar contingencias contractuales por vencimiento de plazos forzosos o preavisos y garantizar la trazabilidad inmutable de los convenios de infraestructura en todo el inventario activo

## 2. Reglas de Negocio (RN)
* `RN-SIT-049` [Coherencia y Rango Temporal de Fechas Contractuales]: La fecha de inicio debe ser posterior o igual a 1990 y la fecha de fin de contrato debe ser estrictamente posterior a la de inicio (`MSG-SIT-ERR-044`, `MSG-SIT-ERR-045`).
* `RN-SIT-050` [Validación de Cánones y Divisas Oficiales]: Para modalidades con renta, el canon mensual debe ser mayor a cero y la moneda debe ser exclusivamente `PEN` (Soles) o `USD` (Dólares Americanos) (`MSG-SIT-ERR-042`, `MSG-SIT-ERR-043`).
* `RN-SIT-051` [Validación Numérica de Plazos y Preavisos]: El plazo contractual en años y el periodo de preaviso de rescisión en días deben ser números enteros mayores o iguales a cero (`MSG-SIT-ERR-041`).
* `RN-SIT-052` [Homologación Estricta de Razones Sociales de Terceros]: Las razones sociales de titulares de predio, torre, energía y contenedores deben coincidir de forma idéntica con el catálogo oficial de empresas homologadas (`MSG-SIT-ERR-046`).
* `RN-SIT-053` [Validación de Términos de Disolución y Penalidad]: Los términos de disolución y penalidad deben corresponder a opciones formalizadas en el catálogo corporativo (`MSG-SIT-ERR-047`).
* `RN-SIT-054` [Régimen de Instalación en Vía Pública]: Si el campo vía pública se marca `'SI'`, no se admite canon de arrendamiento a privados, debiendo constar el título de habilitación municipal correspondiente.
* `RN-SIT-055` [Auditoría Económica y Trazabilidad]: Toda alteración de canon, divisa o titular genera registro atómico en `sitio_auditoria_log` etiquetado como `"IMPORTACIÓN MASIVA"`.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_CONTRATOS` (opción 10), `ROLE_OPERACIONES` (opciones 1 a 9), `ROLE_ADMIN`
* **OAuth2 Scopes:**
  - `sites-inventory:masivo:contratos`
  - `sites-inventory:masivo:propietarios`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint: Validar y Procesar Contratos y Propietarios
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-contratos`
* **Request Body:**
```json
{
  "casuistica": "PROPIETARIO_PISO_CON_RENTA",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "titularPredio": "INMOBILIARIA SUR S.A.C.",
      "monedaRenta": "USD",
      "canonMensual": 1250.00,
      "fechaInicio": "2024-01-01",
      "fechaFin": "2029-12-31",
      "plazoAnios": 5,
      "diasPreaviso": 60
    }
  ]
}
```
* **Response 200 OK:**
```json
{
  "idSesionCarga": "b18c4e56-91d2-4e89-a213-4f9018274a12",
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
* **Topic:** `hublean.sites-inventory.sitio-contrato-actualizado.v1`
* **Key:** `codigoUnico`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Rechazo de modalidad con renta que declare canon cero o negativo
* **Dado que** el usuario procesa una plantilla de "Propietario de piso con renta"
* **Cuando** una fila contiene canon `0.00` o negativo
* **Entonces** el sistema marca la fila con `ERROR` indicando `MSG-SIT-ERR-042` ("El canon mensual debe ser un monto mayor a cero").

### Escenario 2: Rechazo por fecha de fin anterior o igual a fecha de inicio
* **Dado que** una fila de contrato especifica fecha de inicio `2026-01-01` y fecha de fin `2025-12-31`
* **Cuando** se ejecuta la validación del Paso 2
* **Entonces** la fila se rechaza con mensaje `MSG-SIT-ERR-044` ("La fecha de fin debe ser posterior a la fecha de inicio").

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Archivo Contratos / Propietarios"]) --> Modalidad{"¿Modalidad con o sin renta?"}

    Modalidad -- "Con Renta" --> ValCanon{"¿Canon > 0 y divisa PEN/USD?"}
    ValCanon -- No --> ErrCanon["🔴 Error MSG-SIT-ERR-042 / 043"]
    ValCanon -- Sí --> ValFechas{"¿Fecha Fin > Inicio y desde 1990?"}

    Modalidad -- "Sin Renta / Vía Pública" --> ValTercero{"¿Razón social homologada?"}
    ValTercero -- No --> ErrTercero["🔴 Error MSG-SIT-ERR-046"]
    ValTercero -- Sí --> ValFechas

    ValFechas -- No --> ErrFechas["🔴 Error MSG-SIT-ERR-044 / 045"]
    ValFechas -- Sí --> OkRow["🟢 Fila Conforme (OK)"]
```

### Evidencias de Pantalla (Assets)
- Pantalla Carga Paso 1: ![Paso 1](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)
- Pantalla Validación Paso 2: ![Paso 2](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)
- Pantalla Resultados Paso 3: ![Paso 3](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)
