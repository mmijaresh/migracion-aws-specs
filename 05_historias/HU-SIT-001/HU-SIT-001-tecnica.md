---
id: HU-SIT-001
title: HU-SIT-001 - Técnica
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-001
  - RN-GLO-002
  - RN-GLO-003
---

# HU-SIT-001 - Especificación Técnica

1. Alcance General
   - Servicio: Administrador de Documentos por `Código Único` para Sites Inventory.
   - No crear ni modificar servicios existentes; definir contratos OpenAPI y modelos de datos mínimos.

2. Datos de Legado / Conexión / Infraestructura
   - Sistemas legados: Sites Inventory (SIT-INV) para validación de `Código Único`.
   - Almacenamiento de objetos: AWS S3 (bucket de sustentos de sitio).

3. Tabla de Errores de Conectividad y Salud
   - Endpoint de salud: `/actuator/health`.
   - Errores: timeouts con S3, fallos de validación regex, fallos de autenticación.

4. Narrativa Técnica del Proceso
   - Validar token JWT y scope `site:documents:*`.
   - Validar formato `Código Único` con `RN-SIT-001` antes de cualquier búsqueda o persistencia.
   - Al subir un archivo: almacenar en S3 y guardar metadatos (docId, siteCode, filename, uploader, createdAt) en tabla `site_documents`.

5. Matriz de Endpoints y Parámetros de Entrada
   - `GET /api/v1/sites/{siteCode}/documents` - query: page, size, filter
   - `POST /api/v1/sites/{siteCode}/documents` - multipart form: file, description, observations
   - `GET /api/v1/sites/{siteCode}/documents/{docId}/download`
   - `DELETE /api/v1/sites/{siteCode}/documents/{docId}`

6. Matriz de Parámetros de Salida
   - Document DTO: `docId`, `siteCode`, `description`, `uploader`, `createdAt`, `updatedAt`, `s3Key`.

7. Payloads JSON (Ejemplos)
   - Response lista (200): `{ "items": [ {"docId":"...","siteCode":"LA00123","description":"..."} ] }`
   - Error validación (400): `{ "code":"MSG-ERR-012","message":"Código Único inválido" }`

8. Matriz de Mapeo y Sincronización
   - Insert documentos -> persistir metadatos en PostgreSQL `site_documents` y almacenar archivo en S3.
   - Transacción eventual: si falla upload a S3, rollback del registro o marcar `upload_failed`.

9. Modelo de Datos y Persistencia (PostgreSQL)
   - Tabla `site_documents` (doc_id UUID PK, site_code VARCHAR(7), description TEXT, s3_key VARCHAR, uploader VARCHAR, created_at TIMESTAMP, updated_at TIMESTAMP).

10. Diagrama de Secuencia E2E (Mermaid)
```mermaid
sequenceDiagram
  participant UI
  participant API
  participant Auth as AuthServer
  participant SIT as SiteInventory
  participant S3
  participant DB as Postgres

  UI->>API: POST /sites/LA00123/documents (file, desc)
  API->>Auth: validate JWT
  API->>SIT: validate siteCode LA00123 (RN-SIT-001)
  API->>S3: upload file
  S3-->>API: upload ok
  API->>DB: insert metadata into site_documents
  DB-->>API: insert ok
  API-->>UI: 201 Created
```

11. Quality Gates Técnicos
   - DoR: Contratos OpenAPI, DDL y RN referenciadas.
   - DoD: Tests unitarios de validators, integración con S3 en Staging, BDD en verde.

