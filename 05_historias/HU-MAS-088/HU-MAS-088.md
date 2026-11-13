---
id: "HU-MAS-088"
title: "Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "/SolicitudOcBolsa/listar"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Filter Form / Dynamic Action Buttons)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  analysis: 8.00
  development: 10.00
  architecture: 2.00
  testing: 4.00
  total: 24.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-088

## Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-088`
* **Título:** Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** Ninguno (Consola Hub de Monitoreo)
* **Estimación:** **8.00 Story Points** (24.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas).
* **Quiero:** Consultar en una grilla tabular interactiva con paginación serverSide el inventario de solicitudes de órdenes de compra en modalidad de bolsa grupal activas (`flg_quiebre = 0`), aplicando filtros por código de solicitud, Itemplan contenedor y estado operativo, visualizando importes cotizados y liquidados por SAP, y accediendo a las acciones contextuales por fila.
* **Para:** Supervisar de forma transparente el flujo de aprobación y liquidación de bolsas presupuestarias de Planta Interna y Despliegue Móvil, identificando oportunamente cuellos de botella y habilitando la navegación hacia la atención o desvío de solicitudes.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:bandeja:read` (Permiso DB Legacy 452).
* **Claims Evaluados (ABAC):** `custom:segmento == "MAS_DESPLIEGUE"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Panel de filtros superior reactivo (`pnlFiltrosBandejaGrupal`) con búsqueda por código de solicitud, Itemplan contenedor y estado operativo.
  * Grilla paginada serverSide (`tblBandejaSolicitudesGrupal`) con 17 columnas de información contractual, presupuestaria y temporal.
  * Exclusión automática y obligatoria de solicitudes retenidas en quiebre presupuestal (`flg_quiebre = 0`).
  * Despliegue condicional de acciones por fila:
    * `btnAccionVerLog` y `btnAccionVerHijos`: Siempre habilitados para cualquier estado.
    * `btnAccionAtender` y `btnAccionEnviarQuiebre`: Habilitados exclusivamente para solicitudes en estado `PENDIENTE` (1).
  * Enrutamiento y apertura de componentes modales para auditoría de log (`HU-MAS-090`), desglose de obras hijas (`HU-MAS-089`) y desvío a quiebre (`HU-MAS-091`).
  * Indicador de progreso y estados vacíos con mensajería estándar.
* **Fuera del Alcance:**
  * Gestión de solicitudes en quiebre presupuestal (atendido en Bandeja de Quiebres Grupales).
  * Desglose modal de partidas de obras hijas (atendido en `HU-MAS-089`).
  * Desvío a quiebre presupuestal (atendido en `HU-MAS-091`).
  * Consulta de solicitudes individuales de obras fuera de bolsas grupales.

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional OPEX vs CAPEX | La grilla refleja la condición presupuestaria inmutable de la bolsa (CAPEX con PEPs o OPEX con CECO/Líneas). |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Cada registro desplegado representa una solicitud de bolsa asociada a un Itemplan contenedor activo. |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La bolsa consolida los costos de mano de obra de sus obras hijas bajo un único techo de compra. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | La consulta expone el estado de los contratos marco y la correspondencia entre costo cotizado y costo SAP. |
| `RN-GLO-001` | Auditoría Inmutable del Sistema | Las consultas respetan la trazabilidad de usuarios y fechas de creación y atención registradas. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:bandeja:read` (Permiso DB 452). |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-088 @smoke @happy_path
Escenario: Consulta general exitosa de la bandeja de solicitudes de bolsa
  Dado que el gestor de red móvil con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_grupal:bandeja:read" está autenticado
  Cuando accede a la ruta "/solicitudes-oc-grupal/bandeja"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblBandejaSolicitudesGrupal" con las solicitudes activas
  Y filtra automáticamente para excluir solicitudes con quiebre presupuestal (flg_quiebre = 0)
  Y muestra las columnas SOLICITUD, TRANSACCIÓN, PROVEEDOR, # IP INDIVIDUALES, COSTO TOTAL, ESTADO y ACCIÓN

@HU-MAS-088 @happy_path @conditional_actions
Escenario: Habilitación condicional de botones de acción según el estado de la solicitud
  Dado que la grilla muestra una solicitud en estado "PENDIENTE" y otra solicitud en estado "ATENDIDO"
  Entonces en la fila de la solicitud "PENDIENTE" se muestran activos los botones "Atender" y "Enviar a Quiebre"
  Y en la fila de la solicitud "ATENDIDO" los botones "Atender" y "Enviar a Quiebre" permanecen ocultos o deshabilitados
  Y los botones "Ver Log" y "Ver Hijos" se encuentran disponibles en ambas filas

@HU-MAS-088 @happy_path @filter
Escenario: Filtrado dinámico por código de Itemplan Grupal contenedor
  Dado que la bandeja contiene múltiples registros de diferentes bolsas
  Cuando el operador ingresa "26-0110900001" en "txtIpBolsaFiltro"
  Y presiona el botón "btnBuscarSolicitudesGrupal"
  Entonces la grilla se actualiza mostrando únicamente las solicitudes vinculadas a dicho Itemplan contenedor
  Y el conteo de paginación se sincroniza con los resultados coincidentes

@HU-MAS-088 @negative @empty_results
Escenario: Búsqueda sin coincidencias en catálogo de solicitudes
  Dado que el operador ingresa un criterio inexistente "SOL-BOL-9999" en "txtCodigoSolicitudFiltro"
  Cuando presiona el botón "btnBuscarSolicitudesGrupal"
  Entonces la grilla muestra un estado vacío con el mensaje "MSG-MAS-ERR-088"
  Y el paginador indica "0 de 0 registros"

@HU-MAS-088 @negative @security @rbac
Escenario: Bloqueo de acceso por carencia del permiso DB 452
  Dado que un usuario autenticado carece del scope "mas_despliegue:solicitud_oc_grupal:bandeja:read"
  Cuando intenta navegar directamente a la URL de la bandeja grupal
  Entonces el sistema bloquea la visualización con código HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-OCG-002"
  Y redirige la sesión hacia la página de inicio
```

---

## 4. Especificación Técnica y Contratos de Integración

### 4.1 Endpoint REST y Contrato OpenAPI 3.0
* **Método y Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc-grupal/listar`
* **Propósito:** Consulta paginada serverSide con filtrado multicriterio de solicitudes de bolsa activas (`flg_quiebre = 0`).
* **Payload Request (JSON):**
  ```json
  {
    "codigoSolicitud": "20240010000001",
    "itemplanBolsa": "24-0010000001",
    "estadoSolicitud": 1,
    "page": 0,
    "size": 10,
    "sortBy": "fechaCreacion",
    "sortDirection": "DESC"
  }
  ```
* **Payload Response (JSON - 200 OK):**
  ```json
  {
    "content": [
      {
        "id": 10452,
        "codigoSolicitud": "20240010000001",
        "itemplanBolsa": "24-0010000001",
        "tipoSolicitud": 1,
        "tipoTransaccionDescripcion": "CREACIÓN DE OC",
        "proveedor": "COBRA PERU S.A.",
        "contratoMarco": "CM-2024-TDP-001",
        "hijosAprobados": 12,
        "totalHijos": 12,
        "costoTotalSolicitud": 48500.000,
        "costoSap": null,
        "cestaSap": null,
        "ordenCompraSap": null,
        "estado": 1,
        "estadoDescripcion": "PENDIENTE",
        "tipoPresupuesto": 1,
        "tipoPresupuestoDescripcion": "CAPEX",
        "gestorEmisor": "Carlos Alvarado",
        "fechaCreacion": "2026-11-10T14:30:00Z",
        "validadorGetec": null,
        "fechaValidacion": null,
        "permiteAtender": true,
        "permiteQuiebre": true
      }
    ],
    "pageNumber": 0,
    "pageSize": 10,
    "totalElements": 1,
    "totalPages": 1,
    "last": true
  }
  ```

### 4.2 Query SQL Optimizada (Aurora PostgreSQL)
```sql
SELECT 
    s.id,
    s.codigo_solicitud,
    s.itemplan_bolsa,
    s.tipo_solicitud,
    CASE s.tipo_solicitud 
        WHEN 1 THEN 'CREACIÓN DE OC'
        WHEN 2 THEN 'EDICIÓN DE OC'
        WHEN 4 THEN 'ANULACIÓN DE OC'
        ELSE 'OTRO'
    END AS tipo_transaccion_descripcion,
    prov.razon_social AS proveedor,
    cm.codigo_contrato AS contrato_marco,
    COUNT(CASE WHEN h.id_estado_plan = 2 THEN 1 END) AS hijos_aprobados,
    COUNT(h.itemplan) AS total_hijos,
    s.costo_web AS costo_total_solicitud,
    s.costo_sap,
    s.cesta AS cesta_sap,
    s.orden_compra AS orden_compra_sap,
    s.estado,
    CASE s.estado
        WHEN 1 THEN 'PENDIENTE'
        WHEN 2 THEN 'ATENDIDO'
        WHEN 3 THEN 'CANCELADO'
        WHEN 4 THEN 'EN QUIEBRE'
        ELSE 'DESCONOCIDO'
    END AS estado_descripcion,
    b.tipo_presupuesto,
    CASE b.tipo_presupuesto WHEN 1 THEN 'CAPEX' ELSE 'OPEX' END AS tipo_presupuesto_descripcion,
    u_crea.nombre_completo AS gestor_emisor,
    s.fecha_creacion,
    u_val.nombre_completo AS validador_getec,
    s.fecha_atencion AS fecha_validacion
FROM certificacion_compras.solicitud_oc_bolsa s
INNER JOIN obras.planobra_bolsa b ON s.itemplan_bolsa = b.itemplan
LEFT JOIN catalogos.proveedor prov ON b.id_proveedor = prov.id
LEFT JOIN catalogos.contrato_marco cm ON b.id_contrato_marco = cm.id
LEFT JOIN obras.planobra h ON h.itemplan_padre = b.itemplan
LEFT JOIN seguridad.usuario u_crea ON s.usuario_creacion_id = u_crea.id
LEFT JOIN seguridad.usuario u_val ON s.usuario_atencion_id = u_val.id
WHERE s.flg_quiebre = 0
  AND (:codigoSolicitud IS NULL OR s.codigo_solicitud ILIKE CONCAT('%', :codigoSolicitud, '%'))
  AND (:itemplanBolsa IS NULL OR s.itemplan_bolsa ILIKE CONCAT('%', :itemplanBolsa, '%'))
  AND (:estadoSolicitud IS NULL OR s.estado = :estadoSolicitud)
GROUP BY s.id, b.itemplan, prov.razon_social, cm.codigo_contrato, u_crea.nombre_completo, u_val.nombre_completo
ORDER BY s.fecha_creacion DESC
LIMIT :limit OFFSET :offset;
```

---

## 5. Consideraciones Técnicas, Dependencias y Matriz CoE

* **Paginación Eficiente y No Bloqueante:** Implementación de `@Transactional(readOnly = true)` con índices en `(flg_quiebre, estado, fecha_creacion DESC)` para optimizar búsquedas masivas.
* **Seguridad y Control de Acceso:** Uso de Spring Security con validación de scope `mas_despliegue:solicitud_oc_grupal:bandeja:read`.
* **Matriz de Cumplimiento CoE:**
  * **API Government:** Contrato OpenAPI 3.0 estándar, DTOs inmutables en records Java 21.
  * **Observabilidad:** Métrica Micrometer `mas_despliegue.bandeja_oc_grupal.consultas` (Counter) y Timer de latencia.
  * **DevSecOps:** Sanitización de parámetros de búsqueda para prevención de inyección SQL.

