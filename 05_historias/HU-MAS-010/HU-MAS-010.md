---
id: HU-MAS-010
title: Atención Masiva de Solicitudes de Orden de Compra por GETEC
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-009
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-003
  - RN-MAS-023
  - RN-MAS-024
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora
  event_broker: Apache Kafka (MSK)
  file_processing: Apache POI (Streaming XLSX)
---

# HU-MAS-010 -- Atención Masiva de Solicitudes de Orden de Compra por GETEC

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica (`ROLE_GETEC`) con perfil de Plan Estratégico y Control (`planestrategia_controlador`)
* **Quiero:** Exportar la plantilla de solicitudes de compra pendientes, cargar de forma masiva el archivo Excel completado con las Órdenes de Compra y Cestas emitidas en SAP ERP, pre-validar las filas contra tolerancias monetarias y unicidad de OC, y confirmar la asignación atómica de compras
* **Para:** Actualizar de forma masiva las compras corporativas en HubLean, evitar discrepancias financieras entre SAP y la web, transicionar los Itemplans al estado `EN OBRA` y habilitar inmediatamente a las Empresas Colaboradoras para la ejecución y liquidación en campo

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría Transaccional]: Registro obligatorio de usuario (`ROLE_GETEC`), timestamp UTC, dirección IP de origen, listado de solicitudes procesadas y cantidad total de obras transicionadas a `EN OBRA`.
* `RN-GLO-002` [Control de Acceso RBAC]: Acceso restringido exclusivamente a usuarios de Gestión Económica con rol `ROLE_GETEC` y scope `mas-despliegue:solicitud-oc:atender-masivo`.
* `RN-MAS-003` [Datos Mandatorios para Atención de Creación de OC]: Toda fila debe incluir código de solicitud existente en estado `PENDIENTE`, número de Cesta, número de Orden de Compra y Monto SAP válido ($> 0$).
* `RN-MAS-023` [Tolerancia de Costos y Exención de Moneda Extranjera]:
  - En moneda nacional (`PEN`), la diferencia absoluta entre el costo web y el costo SAP no debe superar 1.00 ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$). Si supera 1.00, se rechaza la fila con `MSG-MAS-030`.
  - En moneda extranjera (`USD`), se exime la tolerancia debido a fluctuaciones del tipo de cambio contable.
* `RN-MAS-024` [Unicidad de Orden de Compra y Control de Quiebres]: La Orden de Compra ingresada no debe estar asignada previamente a ningún otro Itemplan en el sistema, la solicitud debe encontrarse en estado `PENDIENTE` y la obra no debe registrar quiebres presupuestales activos (`MSG-MAS-031`).

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Rol Autorizado:** `ROLE_GETEC` (Perfil `planestrategia_controlador`)
* **OAuth2 / JWT Scope:** `mas-despliegue:solicitud-oc:atender-masivo`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Exportar Solicitudes Pendientes
* **Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc/formato-exportacion`
* **Produces:** `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`

#### Endpoint 2: Pre-procesar Archivo Masivo
* **Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc/pre-procesar`
* **Consumes:** `multipart/form-data` (archivo `.xlsx` máx. 50 MB)
* **Response 200 OK:**
```json
{
  "totalFilas": 25,
  "filasValidas": 23,
  "filasConError": 2,
  "detalles": [
    {
      "codigoSolicitud": "2026-06-02586",
      "cesta": "CESTA-88412",
      "ordenCompra": "4500918234",
      "costoWeb": 2742.14,
      "costoSap": 2742.14,
      "valido": true,
      "observacion": "OK"
    },
    {
      "codigoSolicitud": "2026-06-02587",
      "cesta": "CESTA-88413",
      "ordenCompra": "4500918235",
      "costoWeb": 1500.00,
      "costoSap": 1520.00,
      "valido": false,
      "observacion": "Inconsistencia en Costo SAP: Discrepancia mayor a 1.00 PEN (MSG-MAS-030)"
    }
  ]
}
```

#### Endpoint 3: Confirmar Asignación Masiva
* **Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc/asignar-masivo`
* **Request Body:**
```json
{
  "solicitudes": [
    {
      "codigoSolicitud": "2026-06-02586",
      "cesta": "CESTA-88412",
      "ordenCompra": "4500918234",
      "costoSap": 2742.14
    }
  ]
}
```
* **Response 200 OK:**
```json
{
  "codigo": "MSG-MAS-SUC-004",
  "mensaje": "Se asignaron exitosamente las Órdenes de Compra a 23 obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA.",
  "totalAtendidas": 23,
  "fechaAtencion": "2026-09-30T15:30:00Z"
}
```

### 3.3 Modelo Relacional Impactado (PostgreSQL Aurora)
* `solicitud_orden_compra`: Actualización atómica de `estado_solicitud = 'ATENDIDO'`, `orden_compra_asignada`, `cesta_asignada`, `fecha_atencion`, `usuario_atencion`.
* `itemplan`: Actualización de `estado_plan = 'EN OBRA'`, `orden_compra`, `cesta_codigo`.
* `po_mano_obra`: Actualización de `orden_compra` y `costo_sap`.

### 3.4 Eventos Kafka (Apache Kafka MSK)
* **Topic:** `hublean.mas-despliegue.orden-compra-atendida.v1`
* **Clave de partición:** `itemplan`
* **Payload:**
```json
{
  "eventId": "e9c1d2e3-4f5a-6b7c-8d9e-0f1a2b3c4d5e",
  "eventType": "ORDEN_COMPRA_ATENDIDA",
  "timestamp": "2026-09-30T15:30:00Z",
  "payload": {
    "itemplan": "26-1920000015",
    "codigoSolicitud": "2026-06-02586",
    "ordenCompra": "4500918234",
    "cesta": "CESTA-88412",
    "costoSap": 2742.14,
    "nuevoEstado": "EN OBRA",
    "usuarioAtencion": "getec.operador"
  }
}
```

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @atencion_orden_compra
Característica: Atención Masiva de Solicitudes de Orden de Compra por GETEC

  @smoke @happy_path @moneda_nacional
  Escenario: Carga masiva exitosa de OCs en moneda nacional con tolerancia conforme
    Dado que el usuario GETEC procesa un archivo con solicitudes en estado "PENDIENTE"
    Y la solicitud "2026-06-02586" tiene costo web de 2742.14 y costo SAP de 2742.14 en PEN
    Y la Orden de Compra "4500918234" no está asignada a ninguna otra obra
    Cuando el usuario presiona "3) Asignar OC" y confirma la operación
    Entonces la solicitud transiciona al estado "ATENDIDO"
    Y el Itemplan vinculado transiciona de "PDT. OC" a "EN OBRA"
    Y se publica el evento en el topic de órdenes de compra atendidas

  @happy_path @moneda_extranjera
  Escenario: Carga masiva exitosa en moneda extranjera USD con exención de tolerancia
    Dado que una solicitud opera bajo contrato marco en moneda "USD"
    Y el costo SAP presenta variaciones por tipo de cambio respecto al costo web
    Cuando el usuario GETEC procesa el archivo de carga
    Entonces el sistema exime la regla de tolerancia fija de 1.00
    Y clasifica la fila como válida "OK" para asignación de compra

  @negative @tolerancia_excedida
  Escenario: Rechazo de fila por discrepancia de costo mayor a 1.00 PEN
    Dado que una solicitud en PEN tiene costo web de 1500.00 y costo SAP de 1520.00
    Cuando el sistema ejecuta el pre-procesamiento del archivo
    Entonces marca la fila con observación de inconsistencia
    Y emite el mensaje descriptivo "MSG-MAS-030" impidiendo su asignación

  @negative @oc_duplicada
  Escenario: Rechazo de fila por Orden de Compra previamente asignada en el sistema
    Dado que el número de Orden de Compra "4500111222" ya se encuentra asignado a otro Itemplan
    Cuando el sistema pre-valida el archivo cargado
    Entonces clasifica la fila como inválida con la alerta "MSG-MAS-031"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Procesamiento de Archivos:** Lectura eficiente mediante streaming (Apache POI SAX) capaz de procesar 5,000 filas en menos de 3.5 segundos con un consumo de heap menor a 150 MB.
* **Transaccionalidad en Bloque:** Ejecución por lotes (`batch size = 50`) dentro de una transacción compensatoria para evitar estados huérfanos.
* **Seguridad:** Sanitización y validación MIME type obligatoria de archivos `.xlsx` contra ejecutables o macros maliciosas.

### 5.2 Definition of Ready (DoR)
* [x] Insumo funcional auditado en `04_borradores/HU-MAS-010/HU-MAS-010-input.md`.
* [x] Flujo de procesos alineado en `02_contexto/flujos/mas_despliegue/obras_despliegue.md`.
* [x] Reglas `RN-MAS-023` y `RN-MAS-024` validadas en el glosario.

### 5.3 Definition of Done (DoD)
* [ ] Pruebas unitarias de procesamiento de archivos Excel con cobertura $\ge 85\%$.
* [ ] Pruebas de integración con Apache Kafka y PostgreSQL ejecutadas con éxito.
* [ ] Validaciones de tolerancia monetaria PEN/USD probadas con casos extremos.
