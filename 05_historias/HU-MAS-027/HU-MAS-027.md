---
id: HU-MAS-027
title: "Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories: []
applicable_business_rules:
  - RN-MAS-008
  - RN-GLO-001
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  reporting: OpenPDF / JasperReports Engine
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-027 -- Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Proyectos de Despliegue (`ROLE_GESTOR_DESPLIEGUE`), Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`), Analista de Gestión Económica (`ROLE_GETEC`) o Empresa Colaboradora (`ROLE_EECC`)
* **Quiero:** Seleccionar la acción de visualización y descarga de acta (icono PDF) en la fila de una solicitud de certificación de OC CAPEX, invocar el generador documental para obtener el archivo PDF oficial del Acta de Certificación consolidada conteniendo la liquidación de partidas de mano de obra, montos valorizados y el estampado gráfico y digital de las firmas de los 4 niveles jerárquicos, visualizándolo en un visor interactivo integrado o descargándolo localmente
* **Para:** Disponer del soporte probatorio legal, técnico y financiero indispensable para la auditoría de gasto de capital (`RN-MAS-008`), permitiendo a la empresa colaboradora tramitar el cobro de sus valorizaciones y sustentando la conformidad de obra ante los entes de control corporativo y fiscal (`RN-GLO-001`).

## 2. Reglas de Negocio (RN)
* `RN-MAS-008` [Sincronización de Firmas en el Acta de Certificación]: El documento PDF del Acta debe estampar de forma fidedigna e inalterable los 4 niveles jerárquicos de firma digital (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP), incluyendo nombres completos, cargos, marcas temporales ISO 8601 y sellos criptográficos de validación.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional y Consulta Documental]: Toda generación, consulta o descarga del archivo PDF del acta genera un registro inmutable en los logs de auditoría estructurados con la identidad del operador (`preferred_username`), código de solicitud, marca de tiempo y dirección IP de origen.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC` o `ROLE_EECC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:read_documents`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/capex/solicitud/{codigoSolicitud}/acta-pdf` → Genera y transmite el stream binario del documento en formato `application/pdf` con cabecera `Content-Disposition: inline; filename="Acta_Certificacion_{codigoSolicitud}.pdf"` (200 OK / 400 Bad Request / 403 Forbidden / 404 Not Found / 500 Internal Server Error).
* **Modelo Relacional (DDL SQL):**
  * Consulta optimizada de solo lectura (`@Transactional(readOnly = true)`) sobre la réplica de lectura de Amazon Aurora PostgreSQL.
  * Consolidación de datos entre `solicitud_orden_compra`, `planobra`, `subproyecto`, `empresa_colaboradora`, `ptr_x_actividades_x_zonal` y `detalle_obra_firmas`.
  * Inserción de traza de auditoría en `log_auditoria_descargas`.
* **Motor de Generación Documental:**
  * Compilación en memoria mediante OpenPDF / JasperReports Engine con plantilla precompilada (`.jasper`), asegurando bajo overhead de CPU y recolección eficiente en memoria heap.
* **Frontend Angular 18+:**
  * Componente modal interactivo `VisorActaPdfModalComponent` (`MatDialog` extra-large) integrando visor PDF basado en Blob URL segura y sanitizada (`DomSanitizer`).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-027 @smoke @happy_path
Scenario: Generación, visualización en visor modal y descarga exitosa del Acta de Certificación en PDF
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:read_documents" visualiza la bandeja de OC CAPEX
  And la solicitud de certificación "2026-03-00089" cuenta con el Acta de Certificación firmada
  When pulsa el botón "icnDescargarActaPdf"
  Then el sistema activa el indicador de carga "spnGenerandoPdf"
  And el backend compila el reporte PDF con partidas liquidadas, montos y las 4 firmas digitales
  And el frontend abre el modal "mdlVisorActaPdf" renderizando el documento en "pnlVisorPdf"
  And al hacer clic en "btnDescargarPdfLocal", el navegador descarga el archivo "Acta_Certificacion_2026-03-00089.pdf" en el disco local

@HU-MAS-027 @negative @forbidden_access
Scenario: Denegación de acceso por carencia del scope read_documents
  Given un usuario autenticado sin el scope "mas_despliegue:orden_compra_capex:read_documents"
  When intenta consultar el endpoint binario del acta PDF
  Then el backend rechaza la petición con código HTTP 403 Forbidden
  And el sistema no transmite ningún flujo de datos del documento

@HU-MAS-027 @negative @not_found
Scenario: Solicitud o datos de acta no encontrados en base de datos
  Given una petición enviada con un identificador de solicitud inexistente ("SOL-INVALIDA-999")
  When el backend ejecuta la consulta
  Then responde con código HTTP 404 Not Found
  And el frontend despliega la notificación "Hoja de Gestión o Solicitud no válida." (MSG-MAS-ADM-009)

@HU-MAS-027 @negative @generation_failure
Scenario: Manejo de error controlado ante fallo imprevisto del motor de reportes
  Given una falla técnica en la compilación del reporte en servidor
  When el motor de reportes lanza una excepción de generación
  Then el backend retorna código HTTP 500 Internal Server Error
  And el frontend captura el error, cierra el spinner y muestra la notificación "Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente." (MSG-MAS-ADM-013)
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de compilación y transmisión del documento PDF $< 800\text{ ms}$ en $p95$ para actas de hasta 10 páginas con firmas digitales estampadas.
* **Consumo de Memoria:** Generación por streaming binario sin almacenamiento persistente en disco del servidor.
* **Seguridad y Auditoría:** Scope OAuth2 `mas_despliegue:orden_compra_capex:read_documents` y registro inmutable de descarga en bitácora estructurada conforme a DevSecOps.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-008`, `RN-GLO-001`), contrato OpenAPI documentado y plantilla de reporte compilada.
* **DoD Checklist:** Pruebas unitarias de compilación documental con cobertura $\ge 85\%$, pruebas BDD automatizadas en verde, escaneo estático SonarQube sin observaciones y visores interactivos HTML verificados.

