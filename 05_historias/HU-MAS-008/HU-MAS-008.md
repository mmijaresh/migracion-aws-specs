---
id: HU-MAS-008
title: Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: cotizacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-001
  - RN-MAS-013
  - RN-MAS-018
  - RN-MAS-019
  - RN-MAS-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  file_processing: Apache POI (Excel XLSX)
---

# HU-MAS-008 -- Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Empresa Colaboradora / Contratista (`ROLE_EECC`) asignada a una obra de Más Despliegue
* **Quiero:** Consultar la obra asignada en estado `REGISTRADO`, descargar el kit de partidas de Mano de Obra autorizadas por el contrato marco, ingresar las cantidades requeridas, procesar el archivo contra el catálogo contratado con cálculo por baremo y registrar formalmente la Orden de Compra (PO) de Mano de Obra
* **Para:** Formalizar la cotización económica de la obra ante Integratel, garantizar la unicidad de PO activa y transicionar el Itemplan al estado `EN APROBACIÓN` para evaluación del Gestor Integratel; y en obras hijas de OC Bolsa, promover automáticamente el Itemplan Bolsa contenedor al estado `EN APROBACIÓN` por primera y única vez

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría Transaccional]: Registro mandatorio de usuario, timestamp, IP y estado previo/nuevo al procesar y crear la PO.
* `RN-GLO-002` [Control de Acceso RBAC]: Solo usuarios autenticados con rol `ROLE_EECC` asignados contractualmente a la obra pueden cotizar.
* `RN-MAS-001` [Premisa de Estado]: El Itemplan debe encontrarse estrictamente en estado `REGISTRADO` para habilitar el registro de cotización.
* `RN-MAS-013` [OC Bolsa]: Los ítems hijos consumen el presupuesto global centralizado del contenedor bolsa.
* `RN-MAS-018` [Unicidad / Bloqueante]: Una obra solo puede tener una PO de Mano de Obra activa. Si ya existe PO activa no cancelada, se bloquea el nuevo registro. Si la PO previa está `Cancelado`, se permite emitir nueva PO.
* `RN-MAS-019` [Integridad Financiera]: Las partidas procesadas deben pertenecer al kit contratado. El cálculo es: `Total Fila = Costo × Baremo × Cantidad Ingresada`. El total de cotización es la sumatoria de todos los subtotales.
* `RN-MAS-020` [Transición Condicional / Idempotente]: Al crear PO del primer Itemplan Hijo vinculado a un Itemplan Bolsa en estado `REGISTRADO`, el sistema transiciona el Itemplan Bolsa a `EN APROBACIÓN` por única vez. Los hijos subsiguientes no vuelven a alterar el estado del contenedor.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_EECC` con scope `mas-despliegue:obras:cotizar`. La EECC solo puede cotizar obras donde su `empresaId` coincide con el `proveedorId` del Itemplan.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas/obras?estadoPlan=REGISTRADO&proveedorId={id}` → Bandeja de obras cotizables por la EECC.
  * `GET /api/v1/mas/obras/{codigoItemplan}/detalle` → Detalle del Itemplan incluyendo estado del ciclo de vida y estaciones.
  * `GET /api/v1/mas/obras/{codigoItemplan}/estacion/MOVIL/mo/partidas/exportar` → Descarga del archivo Excel `partidas.xlsx` con el kit de partidas autorizadas para el contrato marco y contrata (`Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
  * `POST /api/v1/mas/obras/{codigoItemplan}/estacion/MOVIL/mo/procesar` → Carga del archivo Excel completado (multipart/form-data, límite 50 MB). Retorna grilla de partidas validadas con subtotales y total de cotización.
  * `POST /api/v1/mas/obras/{codigoItemplan}/estacion/MOVIL/mo/crear-po` → Persiste la PO de Mano de Obra, transiciona el Itemplan a `EN APROBACIÓN` y aplica la lógica de Itemplan Bolsa (`RN-MAS-020`). Retorna `201 Created` con `codigoPO`.
* **Modelo Relacional (DDL SQL):**
  * Tabla: `pos_mano_obra` (`id`, `itemplan_id`, `codigo_po` VARCHAR(30) UNIQUE, `estado_po` VARCHAR(30) DEFAULT 'ACTIVA', `monto_total` NUMERIC(15,2), `contrato_marco_id`, `contrata_id`, `created_by`, `created_at`).
  * Tabla: `pos_mano_obra_partidas` (`id`, `po_id`, `codigo_partida`, `descripcion`, `costo` NUMERIC, `baremo` NUMERIC, `cantidad_ingresada` NUMERIC, `total_fila` NUMERIC GENERATED ALWAYS AS (`costo * baremo * cantidad_ingresada`) STORED).
  * Validación de unicidad activa: `SELECT COUNT(*) FROM pos_mano_obra WHERE itemplan_id = ? AND estado_po != 'CANCELADO'`. Si > 0, bloquear (`RN-MAS-018`).
* **Lógica de Procesamiento Excel (Apache POI):** Lectura de hoja `ValeDatos`, validación de partidas contra catálogo del contrato, cálculo por baremo, y generación del DTO de respuesta con `situacion = CONFORME` por cada partida válida.
* **Eventos Asíncronos (Kafka):**
  * Al crear PO → publica `pe.com.telefonica.mas.po.created` → notifica al Gestor Integratel para revisión.
  * Si Itemplan Bolsa transiciona → publica `pe.com.telefonica.mas.itemplan.bolsa.promoted`.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-008 @smoke @happy_path
Scenario: Cotización exitosa con cálculo por baremo e Itemplan individual
  Given el usuario ROLE_EECC accede a la pantalla "REGISTRO PO / ITEMPLAN" de la estación "MOVIL"
  And el Itemplan se encuentra en estado "REGISTRADO" sin PO activa
  When descarga "partidas.xlsx", ingresa cantidades válidas y presiona "2) Procesar Partidas"
  Then el sistema valida partidas del contrato y calcula Total Fila = Costo × Baremo × Cantidad
  When presiona "3) Crear PO"
  Then persiste la PO y transiciona el Itemplan al estado "EN APROBACIÓN"
  And publica el evento "pe.com.telefonica.mas.po.created"

@HU-MAS-008 @bolsa @happy_path
Scenario: Transición automática de Itemplan Bolsa al cotizar el primer hijo
  Given un Itemplan hijo vinculado a un Itemplan Bolsa en estado "REGISTRADO"
  When la EECC registra exitosamente la PO del primer hijo
  Then el sistema actualiza el Itemplan Bolsa a "EN APROBACIÓN"
  And emite la notificación MSG-MAS-023

@HU-MAS-008 @idempotencia
Scenario: El segundo hijo no vuelve a promover el Itemplan Bolsa
  Given el Itemplan Bolsa ya está en "EN APROBACIÓN" por cotización del primer hijo
  When se registra la PO del segundo hijo
  Then el sistema crea la PO del hijo sin alterar el estado del Itemplan Bolsa

@HU-MAS-008 @negative @unicidad
Scenario: Bloqueo por PO de Mano de Obra activa preexistente
  Given el Itemplan ya tiene una PO de Mano de Obra activa
  When la EECC intenta registrar una nueva PO
  Then el sistema bloquea la transacción con el mensaje MSG-MAS-021

@HU-MAS-008 @excepcion
Scenario: Nueva cotización permitida cuando la PO preexistente está cancelada
  Given el Itemplan tiene una PO previa en estado "Cancelado"
  When la EECC procesa un archivo válido y presiona "Crear PO"
  Then el sistema no contabiliza la PO cancelada y permite la nueva PO
```

## 5. Trazabilidad y Dependencias
* **Macroproceso en Matriz:** `HL-112: Cotización de la obra`.
* **Flujo Oficial:** `FLUJO-MAS-DESPLIEGUE` (`02_contexto/flujos/mas_despliegue/obras_despliegue.md`).
* **Prerrequisito Funcional:** `HU-MAS-001` (Registro de Obra / Estado REGISTRADO).
* **Habilitador para:** `HL-113` (Validación de cotización por Gestor Integratel).
