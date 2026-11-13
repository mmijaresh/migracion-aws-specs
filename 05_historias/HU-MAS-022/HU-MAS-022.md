---
id: HU-MAS-022
title: "Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories:
  - HU-MAS-023
  - HU-MAS-024
applicable_business_rules:
  - RN-MAS-003
  - RN-GLO-001
status: Generated
priority: High
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-022 -- Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Proyectos de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`), Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica (`ROLE_GETEC`)
* **Quiero:** Seleccionar el icono de inspección (lupa) sobre cualquier solicitud en la bandeja de OC CAPEX para abrir una ventana modal interactiva de dos pestañas (`DETALLE OBRA` y `DETALLE PO`), inspeccionar los datos estructurales de la obra (WBS PEP 2, estación matriz, contratista, montos presupuestales) y examinar el desglose pormenorizado de las POs asociadas, visualizando partidas de baremo, descripciones técnicas, cantidades cotizadas vs ejecutadas, costos unitarios y motivos de cancelación si existieran
* **Para:** Auditar la consistencia técnica, contractual y económica de los trabajos liquidados antes de autorizar la edición de montos ([HU-MAS-023](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-023/HU-MAS-023-input.md)) o la certificación contable ([HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md)) de la orden de compra, garantizando que ninguna partida no autorizada sea imputada contra el presupuesto de capital de la obra (`RN-MAS-003`, `RN-GLO-001`).

## 2. Reglas de Negocio (RN)
* `RN-MAS-003` [Identificador Único y Trazabilidad de Solicitud de OC]: Toda solicitud de orden de compra cuenta con un código correlativo único anual (`YYYY-MM-XXXXX`) y vincula estrictamente una única obra (Itemplan base), garantizando la integridad referencial de los metadatos y partidas de mano de obra desplegados.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional y Consulta]: Toda consulta y apertura de la ventana de auditoría técnica genera traza en los logs estructurados con la identidad del operador (`preferred_username`), código de solicitud consultado y marca de tiempo ISO 8601.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC` o `ROLE_GETEC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:read`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/capex/solicitudes/{codigoSolicitud}/detalle` → Retorna el objeto DTO `DetalleSolicitudOcCapexDTO` compuesto por los metadatos de obra (Itemplan, WBS PEP 2, Estación, Contratista, importes Web PO y SAP) y el array de líneas de partidas de POs de mano de obra con sus cantidades, precios unitarios y justificaciones de cancelación (200 OK / 400 Bad Request / 404 Not Found).
* **Modelo Relacional (DDL SQL):**
  * Consulta de solo lectura optimizada (`@Transactional(readOnly = true)`) sobre la réplica de lectura Aurora PostgreSQL.
  * Enlaces relacionales entre `solicitud_orden_compra`, `planobra`, `subproyecto`, `estacion`, `empresa_colaboradora`, `ptr_x_actividades_x_zonal` y `partidas_baremo`.
* **Frontend Angular 18+:**
  * Componente Standalone modal `DetalleSolicitudModalComponent` implementado con `MatDialog` y `MatTabsModule`.
  * Manejo reactivo de estado de carga mediante Signals (`isLoadingDetalle = signal(true)`).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-022 @smoke @happy_path
Scenario: Apertura conforme y visualización de metadatos de obra en primera pestaña
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:read" está autenticado en HubLean
  And visualiza la grilla de solicitudes en la bandeja de OC CAPEX
  When hace clic en el icono de lupa "icnVerDetalleSolicitud" de una solicitud válida ("2026-03-00012")
  Then el sistema abre el modal "mdlDetalleSolicitud" y activa el spinner "spnCargaDetalle"
  And recupera asíncronamente los datos desde el backend
  And despliega en la pestaña "tabDetalleObra" el código de Itemplan, nombre de obra, subproyecto, estación, contratista y WBS PEP 2

@HU-MAS-022 @query @detail_po
Scenario: Inspección de partidas y desglose de POs en segunda pestaña
  Given el operador tiene abierto el modal "mdlDetalleSolicitud"
  When selecciona la pestaña "tabDetallePO"
  Then el sistema renderiza la grilla "tblDetallePartidasPO"
  And lista cada partida de mano de obra con su código de baremo, descripción técnica, unidad de medida, precio unitario, cantidad cotizada y cantidad final liquidada
  And muestra el subtotal calculado en moneda nacional (S/)

@HU-MAS-022 @query @cancelled_items
Scenario: Auditoría de partidas canceladas con visualización de motivo técnico
  Given una de las POs asociadas a la solicitud registra partidas canceladas durante la liquidación técnica
  When el analista inspecciona la grilla en "tabDetallePO"
  Then dichas partidas se resaltan con badge "CANCELADA" en color rojo
  And muestran en la columna de motivo la justificación técnica de su exclusión

@HU-MAS-022 @negative @validation
Scenario: Rechazo de petición por código de solicitud inexistente en base de datos
  Given el cliente invoca el endpoint de detalle enviando un identificador de solicitud inexistente ("SOL-INVALIDA-999")
  When el backend procesa la petición
  Then retorna código HTTP 404 Not Found
  And el frontend despliega la notificación "Hoja de Gestión o Solicitud no válida." (MSG-MAS-ADM-009)

@HU-MAS-022 @alternative @close
Scenario: Cierre del modal de detalle sin impacto transaccional
  Given el analista ha culminado la auditoría visual de los datos de obra y partidas
  When pulsa el botón "btnCerrarModalDetalle" o presiona la tecla Escape
  Then el modal se cierra fluidamente
  And el foco regresa a la bandeja principal sin ejecutar mutaciones en el sistema
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 200\text{ ms}$ en $p95$ para recuperar metadatos y hasta 200 partidas de POs asociadas.
* **Manejo de Errores y Seguridad:** Respeto estricto del estándar OAuth2 con Scope `mas_despliegue:orden_compra_capex:read`. Control de solo lectura inmutable en capa de persistencia.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-003`, `RN-GLO-001`), contratos OpenAPI formalizados y componente modal especificado.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

