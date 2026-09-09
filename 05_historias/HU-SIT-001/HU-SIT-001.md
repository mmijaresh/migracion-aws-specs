---
id: HU-SIT-001
title: Gestión de Documentos por Código Único en Administrador de Documentos
epic: Sites Inventory / Document Management
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-SIT-001
  - RN-GLO-002
  - RN-GLO-003
status: DoR_Ready
priority: Medium
---

# HU-SIT-001 -- Gestión de Documentos por Código Único

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor del sistema (Gestor Integratel / Administrador de Documentos)
* **Quiero:** Poder buscar, filtrar, visualizar, descargar, crear y eliminar documentos asociados a un `Código Único` de site.
* **Para:** Mantener la trazabilidad documental por sitio y habilitar procesos de validación y auditoría.

## 2. Reglas de Negocio (RN)
* `RN-SIT-001` [Validación]: El `Código Único` debe validar formato `^[A-Z]{2}\d{5}$`.
* `RN-GLO-002` [Autorización]: Acciones críticas requieren rol activo en módulo `usuarios` (ej: `Gestor Integratel`).
* `RN-GLO-003` [Documental]: Para ciertos flujos el expediente documental es requisito; la gestión documental debe preservar metadatos (autor, fecha, descripción).

## 3. Especificación Técnica (Resumen)
* **Seguridad / Permisos:** Rol `Gestor Integratel` (mapear a `ROLE_OPS`/`ROLE_ADMIN`) y scope `site:documents:write` para creación/edición.
* **Endpoints (resumen):** `GET /api/v1/sites/{siteCode}/documents`, `POST /api/v1/sites/{siteCode}/documents`, `DELETE /api/v1/sites/{siteCode}/documents/{docId}`, `GET /api/v1/sites/{siteCode}/documents/{docId}/download`.
* **Validaciones:** Regex de `Código Único` en API y UI; tamaño máximo para archivos (10 MB) y tipos permitidos.

## 4. Criterios de Aceptación BDD (Perspectiva QA)
@HU-SIT-001 @smoke @happy_path
Scenario: Filtrar y visualizar documentos por Código Único
  Given el usuario "Gestor Integratel" está autenticado con scope "site:documents:read"
  And existe el sitio con Código Único "LA00123"
  When el usuario busca documentos para "LA00123"
  Then el sistema muestra la tabla con documentos: autor, fecha, descripción, acciones (descargar, eliminar)
  And el usuario puede descargar un documento existente

@HU-SIT-001 @negative @validation
Scenario: Rechazo por Código Único inválido
  Given el usuario autenticado
  When busca por código "LAX123" (formato inválido)
  Then el sistema retorna mensaje de validación y no realiza búsqueda

## 5. Requisitos No Funcionales y DoR/DoD
* **NFR SLA:** Respuesta de lista de documentos < 300 ms p95.
* **DoR:** Frontmatter completo, RN identificadas, roles definidos.
* **DoD:** BDD automatizados en verde, PR aprobado, visor HTML generado.


