---
id: HU-MAS-011
title: Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-010
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-025
  - RN-MAS-026
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora
  object_storage: Amazon S3
  event_broker: Apache Kafka (MSK)
---

# HU-MAS-011 -- Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Empresa Colaboradora / Contratista (`ROLE_EECC`) asignada a una obra en estado `EN OBRA`
* **Quiero:** Acceder a la ventana de liquidación de obra, declarar las partidas ejecutadas y cantidades reales en la PO de Mano de Obra mediante recálculo con baremo, y adjuntar el archivo contenedor de evidencias técnicas y fotográficas
* **Para:** Declarar con exactitud el costo final real de los trabajos ejecutados en campo, permitir la detección de variaciones económicas para la futura adenda de Edición de OC (`RN-MAS-006`), registrar el 100% de avance físico de la estación y transicionar automáticamente el Itemplan al estado `PRE-LIQUIDADO` para su validación por Integratel

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría Transaccional]: Registro obligatorio de usuario (`ROLE_EECC`), timestamp UTC, IP de origen, detalle de partidas modificadas, hash SHA-256 de las evidencias y cambio de estado a `PRE-LIQUIDADO`.
* `RN-GLO-002` [Control de Acceso RBAC]: Solo contratas asignadas contractualmente a la obra con rol `ROLE_EECC` y scope `mas-despliegue:obra:liquidar` pueden ajustar partidas y cargar evidencias.
* `RN-MAS-004` [Premisa de Transición a Pre-Liquidado]: El Itemplan pasa de `EN OBRA` a `PRE-LIQUIDADO` única y exclusivamente cuando se han completado satisfactoriamente la liquidación de la PO de Mano de Obra y la carga de evidencias probatorias.
* `RN-MAS-006` [Detección de Discrepancia Financiera para Edición de OC]: Si el monto final de la PO liquidada difiere del monto inicial de compra, el sistema activa la marca `flg_solicitud_edic = 1` para desencadenar la solicitud de adenda de edición.
* `RN-MAS-025` [Control de Liquidación de PO de Mano de Obra: Upsert de Partidas y Costo Positivo]: Se recalculan las filas según $\text{Total Fila} = \text{Precio} \times \text{Baremo} \times \text{Cantidad Final}$. Se exige $\text{Costo Final MO} > 0.00$ y cantidades numéricas válidas no vacías (`MSG-MAS-032`).
* `RN-MAS-026` [Requisitos de Archivo, Nomenclatura y Avance al 100% en Carga de Evidencias]: Archivos permitidos (.zip, .pdf, .docx, .xlsx) máx. 10 MB, nombrado `{itemplan}-{idEstacion}.{ext}`, avance fijado al 100%. En OPEX, exige POs de equipos previamente aprobadas (`MSG-MAS-033`, `MSG-MAS-034`).

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Rol Autorizado:** `ROLE_EECC` (Contratista asignada)
* **OAuth2 / JWT Scope:** `mas-despliegue:obra:liquidar`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Actualizar y Liquidar Partidas PO Mano de Obra
* **Ruta:** `PUT /api/v1/mas-despliegue/obras/{itemplan}/pos/{idPo}/partidas-liquidacion`
* **Request Body:**
```json
{
  "partidas": [
    {
      "codigoPartida": "MO-01-0024",
      "cantidadFinal": 3.00,
      "accion": "ACTUALIZAR"
    },
    {
      "codigoPartida": "MO-02-0010",
      "cantidadFinal": 1.00,
      "accion": "AGREGAR"
    }
  ]
}
```
* **Response 200 OK:**
```json
{
  "codigo": "MSG-MAS-SUC-005",
  "mensaje": "Partidas de PO de Mano de Obra liquidadas exitosamente.",
  "itemplan": "26-1920000015",
  "idPo": "PO-MO-88412",
  "montoInicial": 2742.14,
  "montoFinal": 3120.50,
  "requiereEdicionOc": true
}
```

#### Endpoint 2: Cargar Archivo de Evidencias de Liquidación
* **Ruta:** `POST /api/v1/mas-despliegue/obras/{itemplan}/estaciones/{idEstacion}/evidencias`
* **Consumes:** `multipart/form-data`
* **Response 200 OK:**
```json
{
  "codigo": "MSG-MAS-SUC-005",
  "mensaje": "Evidencias registradas correctamente. Avance de obra al 100%. Obra transicionó a PRE-LIQUIDADO.",
  "itemplan": "26-1920000015",
  "nuevoEstado": "PRE-LIQUIDADO",
  "porcentajeAvance": 100,
  "s3Key": "evidencias/mas-despliegue/26-1920000015-1.zip",
  "fechaRegistro": "2026-09-30T16:00:00Z"
}
```

### 3.3 Modelo Relacional Impactado (PostgreSQL Aurora)
* `po_mano_obra_detalle`: Actualización de `cantidad_final`, `costo_final` e inserción de nuevas partidas.
* `po_mano_obra`: Actualización de `costo_final_mo`, `estado = 'LIQUIDADO'`, `flg_discrepancia_oc`.
* `obra_evidencia`: Inserción de metadatos de archivo, ruta S3, hash SHA-256 y usuario carga.
* `itemplan`: Actualización de `estado_plan = 'PRE-LIQUIDADO'` y `porcentaje_avance = 100`.

### 3.4 Eventos Kafka (Apache Kafka MSK)
* **Topic:** `hublean.mas-despliegue.obra-preliquidada.v1`
* **Payload:**
```json
{
  "eventId": "f1a2b3c4-5d6e-7f8a-9b0c-1d2e3f4a5b6c",
  "eventType": "OBRA_PRELIQUIDADA",
  "timestamp": "2026-09-30T16:00:00Z",
  "payload": {
    "itemplan": "26-1920000015",
    "nuevoEstado": "PRE-LIQUIDADO",
    "montoInicial": 2742.14,
    "montoFinal": 3120.50,
    "requiereEdicion": true,
    "eeccUsuario": "contratista.supervisor"
  }
}
```

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @liquidacion_obras
Característica: Liquidación de Obra, Ajuste de Partidas PO MO y Carga de Evidencias

  @smoke @happy_path
  Escenario: Liquidación completa de partidas y evidencias avanzando a estado PRE-LIQUIDADO
    Dado que la Empresa Colaboradora consulta una obra en estado "EN OBRA"
    Cuando liquida la PO de Mano de Obra con cantidades mayores a cero y costo final positivo
    Y adjunta un archivo ZIP de evidencias fotográficas de 6 MB con nomenclatura válida
    Entonces el avance físico se actualiza al 100%
    Y el Itemplan transiciona automáticamente al estado "PRE-LIQUIDADO"
    Y se publica el evento de obra pre-liquidada en Kafka

  @happy_path @deteccion_edicion_oc
  Escenario: Detección automática de discrepancia de montos para Edición de OC
    Dado que el monto inicial de la OC fue de S/ 2,742.14
    Cuando la contrata declara partidas ejecutadas sumando un monto final de S/ 3,120.50
    Entonces el sistema registra la marca de discrepancia de Orden de Compra
    Y alerta que la obra requerirá solicitud de Edición de OC en la validación

  @negative @costo_cero
  Escenario: Bloqueo de liquidación si el costo final de la PO es menor o igual a cero
    Dado que las cantidades finales ingresadas resultan en un total de S/ 0.00
    Cuando la contrata pulsa "Liquidar PO"
    Entonces el sistema bloquea la transacción y emite el mensaje "MSG-MAS-032"

  @negative @evidencia_invalida
  Escenario: Rechazo de evidencia por exceso de tamaño o formato no permitido
    Dado que el archivo adjuntado pesa 14 MB o tiene extensión ".exe"
    Cuando la contrata intenta guardar las evidencias
    Entonces el sistema rechaza el archivo con el mensaje "MSG-MAS-033"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Almacenamiento Seguro S3:** Carga mediante multipart upload cifrado en reposo (SSE-S3 o SSE-KMS) con validación de hash SHA-256.
* **Integridad Transaccional:** La transición a `PRE-LIQUIDADO` es gobernada atómicamente; no se transiciona si falla la subida a S3 o la persistencia de partidas.

### 5.2 Definition of Ready (DoR)
* [x] Insumo funcional auditado en `04_borradores/HU-MAS-011/HU-MAS-011-input.md`.
* [x] Diagrama de máquina de estados validado en `obras_despliegue.md`.
* [x] Reglas `RN-MAS-025` y `RN-MAS-026` homologadas.

### 5.3 Definition of Done (DoD)
* [ ] Pruebas unitarias de cálculo de baremo con cobertura $\ge 85\%$.
* [ ] Pruebas de integración con Amazon S3 y base de datos verificadas.
