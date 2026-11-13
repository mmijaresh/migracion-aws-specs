---
id: "HU-MAS-087"
title: "Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (RN-MAS-021)"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-086"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/atencionMasiva"
  permission_db_id: 452
  endpoint: "C_atencion_solicitud_oc_bolsa::procesarHijosBolsa"
target_architecture:
  frontend: "Angular 18+ (Progress Stepper / Fast-Track Audit Badge in Child Work Orders)"
  backend: "Genesis / Spring Boot 3 (Domain Service / Batch Pipeline / Kafka Events)"
status: "Generated"
priority: "High"
estimate_story_points: 6.00
estimated_hours:
  analysis: 6.00
  development: 16.00
  architecture: 4.00
  testing: 8.00
  total: 34.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-087

## Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (RN-MAS-021)

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-087`
* **Título:** Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (`RN-MAS-021`)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Despacho Automático de Obras
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** [`HU-MAS-086`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-086/HU-MAS-086.md) (Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP)
* **Estimación:** **6.00 Story Points** (34.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Sistema Orquestador HubLean (Automático) / Analista GETEC / Gestor Integratel.
* **Quiero:** Despachar y promover de forma automática y masiva hacia el estado `EN OBRA` (`idEstadoPlan = 3`) a todas las obras hijas vinculadas a una bolsa de compras cuya solicitud de Creación OC haya sido liquidada (`tipoSol = 1`), heredando la Cesta y Orden de Compra de la bolsa, generando sus correlativos de solicitud hijo e imputando la estructura financiera CAPEX (PEP 2) u OPEX (CECO, Cuenta, Área Funcional, Línea OPEX y derivación obligatoria de ID Producto si el contrato marco es TDP).
* **Para:** Eliminar por completo el cuello de botella burocrático de gestionar solicitudes de compra unitarias para cientos de obras secundarias cotizadas, acelerando drásticamente el inicio físico de construcción en campo mediante el bypass normativo del estado `PDT. OC` establecido en `RN-MAS-021`.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`, `ROLE_SISTEMA_ORQUESTADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:fast_track`.
* **Claims Evaluados (ABAC):** `custom:segmento == "MAS_DESPLIEGUE"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Invocación reactiva del motor Fast-Track inmediatamente tras el commit exitoso de la atención masiva de bolsas en modalidad Creación de OC (`HU-MAS-086`).
  * Identificación de todas las obras hijas subordinadas al `itemplan_bolsa` que se encuentren en estado `EN APROBACIÓN` (`idEstadoPlan = 2`).
  * Generación del nuevo código secuencial de solicitud hijo (`getNextCodSolicitud()`) e inserción en `solicitud_orden_compra` en estado `ATENDIDO` (`estado = 2`).
  * Imputación financiera diferenciada según `tipo_presupuesto`:
    * **Modalidad CAPEX:** Asignación del elemento `pep2` de la bolsa a cada hijo.
    * **Modalidad OPEX:** Asignación de `ceco`, `cuenta`, `area_funcional`, `idlineaopex`, y derivación obligatoria del `id_producto` desde `cuenta_x_producto` cuando el contrato marco corresponde a TDP (`id_contrato_padre = 1`).
  * Mutación directa y atómica del estado operativo del Itemplan hijo en `planobra` desde `EN APROBACIÓN` hacia `EN OBRA` (`idEstadoPlan = 3`), omitiendo la fase `PDT. OC` (`RN-MAS-021`).
  * Publicación de eventos asíncronos en Apache Kafka (`mas-despliegue.obra.fasttrack.despachada`) para observabilidad y sincronización perimetral.
  * Despliegue en frontend del panel de resultados `pnlResultadoFastTrack` con grilla de auditoría y exportación a Excel.
* **Fuera del Alcance:**
  * Obras hijas vinculadas a bolsas en modalidades de Edición o Anulación (Fast-Track aplica exclusivamente a Creación de OC).
  * Obras que no cuenten con cotización de Mano de Obra aprobada.
  * Emisión de solicitudes de compra unitarias para obras no asociadas a bolsas grupales.

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional OPEX vs CAPEX | Si la bolsa es CAPEX (`tipo_presupuesto = 1`), imputa elemento `pep2`. Si es OPEX (`tipo_presupuesto = 2`), imputa `ceco`, `cuenta`, `area_funcional`, `idlineaopex` y deriva `id_producto` desde `cuenta_x_producto` si el contrato es TDP (`id_contrato_padre = 1`). |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras promovidas deben encontrarse estrictamente subordinadas en la relación maestro-detalle al `itemplan_bolsa` de la solicitud atendida. |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | Las obras hijas absorben la OC y Cesta de la bolsa, fijando su posición presupuestal individual en `posicion = 1`. |
| `RN-MAS-021` | Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo | Al confirmarse la atención de Creación de la bolsa, las obras hijas en `EN APROBACIÓN` heredan directamente la OC y transicionan a `EN OBRA`, omitiendo completamente la fase `PDT. OC`. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | Las obras hijas heredan la cobertura presupuestal y vigencia contractual garantizada previamente en la bolsa contenedora. |
| `RN-GLO-001` | Auditoría Inmutable del Sistema | Cada mutación de obra hija persiste `fecha_registro`, usuario y genera registros de trazabilidad en `solicitud_orden_compra` y relaciones. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo | Ejecución transaccional protegida bajo privilegios de gestión de compras de Más Despliegue. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-087 @smoke @happy_path @fast_track
Escenario: Ejecución automática exitosa del mecanismo Fast-Track para obras hijas en Creación de OC
  Dado que una solicitud de bolsa de Creación de OC fue atendida exitosamente con OC "4500998877" y Cesta "1002345"
  Y la bolsa contiene 12 obras hijas en estado "EN APROBACIÓN"
  Cuando el motor de orquestación Fast-Track procesa la bolsa mediante "RN-MAS-021"
  Entonces el sistema recupera las 12 obras hijas
  Y genera para cada una un nuevo código correlativo de solicitud hijo
  Y actualiza el maestro "planobra" de cada hijo transicionándolo directamente al estado "EN OBRA"
  Y asigna a cada hijo la OC "4500998877" y la Cesta "1002345"
  Y crea el registro en "solicitud_orden_compra" en estado "ATENDIDO"
  Y despliega en pantalla el panel "pnlResultadoFastTrack" informando "12 obras hijas promovidas exitosamente"

@HU-MAS-087 @happy_path @fast_track_capex
Escenario: Imputación estructural en obras hijas bajo financiamiento CAPEX
  Dado que la bolsa atendida corresponde a presupuesto de inversión "CAPEX"
  Cuando el motor Fast-Track promueve a las obras hijas
  Entonces el sistema imputa a cada obra hija el elemento "pep2" asociado a la bolsa según "RN-MAS-010"
  Y no exige imputación de cuentas contables OPEX

@HU-MAS-087 @happy_path @fast_track_opex_tdp
Escenario: Imputación y derivación obligatoria de ID Producto en obras hijas OPEX con contrato TDP
  Dado que la bolsa atendida opera bajo financiamiento "OPEX"
  Y el contrato marco corresponde a Telefónica del Perú ("id_contrato_padre = 1")
  Cuando el motor Fast-Track procesa a las obras hijas
  Entonces el sistema imputa "ceco", "cuenta", "area_funcional" e "idlineaopex"
  Y consulta la entidad "cuenta_x_producto" para derivar automáticamente el "id_producto"
  Y persiste el id_producto derivado en el registro de cada obra hija

@HU-MAS-087 @negative @missing_id_producto
Escenario: Detección de cuenta contable sin ID Producto asociado en contrato TDP
  Dado que una obra hija opera bajo OPEX con contrato marco TDP
  Pero la cuenta contable asignada no posee registro correspondiente en "cuenta_x_producto"
  Cuando el sistema intenta derivar el producto contable
  Entonces el motor interrumpe el procesamiento de esa obra
  Y emite la excepción con el mensaje "MSG-MAS-OCG-026" ("No se encontró el id producto asociado a la cuenta.")
  Y revierte la transición de dicha obra para evitar inconsistencias contables

@HU-MAS-087 @alternative @bypass_pdt_oc
Escenario: Verificación de omisión estricta de la fase intermedia PDT. OC
  Dado que las obras hijas se encontraban en estado "EN APROBACIÓN" (idEstadoPlan = 2)
  Cuando se ejecuta el Fast-Track tras la liquidación de la bolsa
  Entonces ninguna obra hija transiciona al estado intermedio "PDT. OC" (idEstadoPlan = 24)
  Sino que avanzan directamente hacia "EN OBRA" (idEstadoPlan = 3)
  Cumpliendo con la optimización de flujo establecida en "RN-MAS-021"
```

---

## 4. Especificación Técnica y Contratos de Integración

### 4.1 Endpoint REST y Contrato OpenAPI 3.0
* **Método y Ruta:** `POST /api/v1/mas-despliegue/obras-hijas/fast-track/despachar`
* **Propósito:** Invocable por el orquestador backend de atención masiva o como endpoint REST autenticado para auditoría y despacho controlado de obras hijas.
* **Payload Request (JSON):**
  ```json
  {
    "itemplanBolsa": "24-0010000001",
    "ordenCompra": "OC-4500987123",
    "cesta": "CST-2024-9981",
    "tipoPresupuesto": 1
  }
  ```
* **Payload Response (JSON - 200 OK):**
  ```json
  {
    "itemplanBolsa": "24-0010000001",
    "totalHijosPromovidos": 12,
    "codigoMensaje": "MSG-MAS-SUC-087",
    "mensaje": "Mecanismo Fast-Track ejecutado: 12 obras hijas fueron promovidas exitosamente al estado EN OBRA con su OC heredada.",
    "fechaEjecucion": "2026-11-11T19:25:00Z",
    "hijos": [
      {
        "itemplanHijo": "24-0100000101",
        "codigoSolicitudHijo": "20260010004501",
        "estadoAnterior": "EN APROBACIÓN",
        "estadoNuevo": "EN OBRA",
        "ordenCompraHeredada": "OC-4500987123",
        "cestaHeredada": "CST-2024-9981",
        "tipoFinanciamiento": "CAPEX",
        "pep2": "PEP2-001",
        "idProductoDerivado": null
      }
    ]
  }
  ```

### 4.2 Evento Asíncrono Apache Kafka
* **Topic:** `mas-despliegue.obra.fasttrack.despachada`
* **Key:** `itemplanHijo`
* **Headers:** `traceId`, `source: ms-obras-mas-despliegue`, `eventType: ObraFastTrackDespachadaEvent`
* **Payload Schema (JSON Schema / Avro):**
  ```json
  {
    "eventId": "evt-77123-9981a",
    "itemplanHijo": "24-0100000101",
    "itemplanBolsa": "24-0010000001",
    "ordenCompra": "OC-4500987123",
    "cesta": "CST-2024-9981",
    "estadoAnterior": 2,
    "estadoNuevo": 3,
    "tipoPresupuesto": 1,
    "usuarioAccion": "usr_calvarado",
    "timestamp": "2026-11-11T19:25:00Z"
  }
  ```

### 4.3 DDL y Persistencia Dual PostgreSQL
* **Actualización en `obras.planobra`:**
  ```sql
  UPDATE obras.planobra
  SET id_estado_plan = 3, -- EN OBRA
      orden_compra = :ordenCompra,
      cesta = :cesta,
      fecha_modificacion = NOW()
  WHERE itemplan = :itemplanHijo
    AND id_estado_plan = 2; -- EN APROBACIÓN
  ```
* **Inserción en `certificacion_compras.solicitud_orden_compra`:**
  ```sql
  INSERT INTO certificacion_compras.solicitud_orden_compra (
      codigo_solicitud,
      tipo_solicitud,
      estado,
      orden_compra,
      cesta,
      pep2,
      ceco,
      cuenta,
      area_funcional,
      idlineaopex,
      id_producto,
      usuario_creacion,
      fecha_creacion
  ) VALUES (
      :codSolicitudHijo,
      1, -- Creación
      2, -- Atendido
      :ordenCompra,
      :cesta,
      :pep2,
      :ceco,
      :cuenta,
      :areaFuncional,
      :idlineaopex,
      :idProducto,
      :authUser,
      NOW()
  );
  ```

---

## 5. Consideraciones Técnicas, Dependencias y Matriz CoE

* **Arquitectura Orientada a Eventos:** Desacopla las notificaciones hacia módulos satélites (Fast Data, Sites Inventory) mediante Kafka, garantizando que el commit de base de datos no sufra degradación de latencia.
* **Trazabilidad y Resiliencia:** El procesamiento de cada bolsa contenedora corre bajo transacción aislada. Si falla la derivación del `id_producto` de una obra, se emite `MSG-MAS-OCG-026` y se revierte la mutación de dicha obra sin corromper el maestro de la bolsa.
* **Matriz de Cumplimiento CoE:**
  * **Fast Data / Kafka:** Eventos tipados con idempotencia garantizada por `itemplanHijo + timestamp`.
  * **API Government:** Endpoints tipados con Records inmutables Java 21 y validaciones Bean Validation.
  * **Observabilidad:** Métricas Micrometer `mas_despliegue.obras_hijas.fasttrack.promovidas` (Counter) y Timer de latencia.
  * **Seguridad:** Scope OAuth2 granular `mas_despliegue:solicitud_oc_grupal:atencion_masiva:fast_track`.

