---
id: HU-FIJ-236
title: "Especificación Técnica: Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Técnica: HU-FIJ-236 — Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native de los servicios backend y componentes frontend correspondientes al sub-módulo de **Gestión de Obra Pública** (`/getGestionObraPublica`) en el dominio **Fija** y bounded context **Obras Públicas** (`HL-133`).

El sistema reemplaza las funciones legacy del controlador `controllers/cf_itemplan_madre/C_bandeja_consulta.php::getGestionObraPublica`, migrándolas hacia una arquitectura modular en **Spring Boot 3 (Java 21 LTS)**, base de datos **PostgreSQL 15+ en Amazon Aurora Serverless v2** y almacenamiento documental en **Amazon S3** para cartas oficiales, cotizaciones y convenios con límite estricto de **40 MB** (`RN-FIJ-019`).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-obras-publicas-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Almacenamiento Documental:** Amazon S3 (`s3-fija-obras-publicas-docs-prod`) con cifrado SSE-S3 / KMS y políticas de versionado.
* **Seguridad y Control RBAC:** Spring Security OAuth2 Resource Server con validación de scope `fija:gestion_ip_madre:write` (Permiso DB 450).
* **Trazabilidad y Observabilidad:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot)

```yaml
fija:
  obras-publicas:
    gestion:
      max-document-size-mb: 40
      allowed-content-types: "application/pdf"
      convenio-suscrito-required-for-invoice: true
aws:
  s3:
    bucket-name: "s3-fija-obras-publicas-docs-prod"
    prefix-cotizaciones: "obras_publicas/cotizaciones/"
    prefix-respuestas: "obras_publicas/respuestas/"
    prefix-cartas: "obras_publicas/cartas_oficiales/"
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.obras_publicas` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 3000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar a réplica de lectura. |
| `s3.storage.documents` | `S3HealthIndicator` | `UP` | Denegación de permisos IAM o timeout S3 > 4000 ms. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Imposibilidad de validar firma JWKS de Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El sub-módulo expone una API RESTful estructurada por recursos anidados bajo el prefijo `/api/v1/obras-publicas/gestion/{id}`:

$$\text{Cliente Angular 18} \xrightarrow{\text{PUT /respuesta-cotizacion}} \text{Spring Boot 3} \xrightarrow{\text{Compuerta 'SUSCRITO'}} \text{Aurora DB} \implies \text{Habilita Pestaña Factura}$$
$$\text{Cliente Angular 18} \xrightarrow{\text{PUT /factura}} \text{Validación: } \text{cpSinIgv} + \text{montoIgv} == \text{cpConIgv} \xrightarrow{\text{Persistencia}} \text{Recálculo Saldo}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-692: Acceso denegado: No cuenta con el permiso requerido para esta acción.`
* `Compuerta Convenio`: code--> `409`:message->`MSG-FIJ-698: La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO.`
* `Límite Documental`: code--> `400`:message->`MSG-FIJ-699: El archivo adjunto excede el límite máximo permitido de 40 MB.`
* `Transacción Conforme`: code--> `200`:message->`Operación persistida exitosamente y balance recalculado.`

---

## 5. Matriz de Endpoints y Parámetros

| Endpoint | Método | Scope Requerido | Descripción y Reglas de Negocio |
|---|:---:|---|---|
| `/api/v1/obras-publicas/gestion/{id}` | `GET` | `fija:gestion_ip_madre:write` | Obtiene el estado consolidado de las 5 pestañas, costos base y balance financiero. |
| `/api/v1/obras-publicas/gestion/{id}/carta-oficial` | `PUT` | `fija:gestion_ip_madre:write` | Actualiza la carta oficial original en S3 y base de datos (PDF $\le 40\text{ MB}$, `RN-FIJ-019`). |
| `/api/v1/obras-publicas/gestion/{id}/cotizacion` | `POST` | `fija:gestion_ip_madre:write` | Registra una nueva cotización formal con número de carta y documento PDF adjunto. |
| `/api/v1/obras-publicas/gestion/{id}/respuesta-cotizacion` | `PUT` | `fija:gestion_ip_madre:write` | Actualiza la respuesta estatal. Al marcar `SUSCRITO`, habilita la pestaña 4 (`RN-FIJ-017`). |
| `/api/v1/obras-publicas/gestion/{id}/factura` | `PUT` | `fija:gestion_ip_madre:write` | Registra comprobante contable (modo `EMITIDO` con validación estricta de IGV, `RN-FIJ-018`). |
| `/api/v1/obras-publicas/gestion/{id}/balance-economico` | `GET` | `fija:gestion_ip_madre:write` | Recalcula el saldo consolidado entre costos MO/MAT y montos facturados, emitiendo semáforo verde o rojo. |

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: GET /gestion/{id} (Consolidado de Gestión)

```json
{
  "itemplanMadre": "M-26-08-067",
  "estado": "En Certificación",
  "informacionGeneral": {
    "cui": "2498112",
    "pep": "P-26-00123-01",
    "eecc": "COBRA PERU S.A.",
    "monto": 145800.50,
    "coordenadas": { "lat": -12.0968, "lng": -77.0354 }
  },
  "cotizacion": {
    "costoDiseno": 12500.00,
    "costoLicencia": 3200.00,
    "costoManoObra": 68000.00,
    "costoMateriales": 62100.50,
    "costoTotal": 145800.50
  },
  "respuestaCotizacion": {
    "idCotizacion": 5,
    "numeroCartaCotizacion": "COT-2026-0451",
    "numeroCartaRespuesta": "OF-MSI-2026-088",
    "convenio": true,
    "estadoGestion": "SUSCRITO",
    "fechaEnvio": "2026-04-02"
  },
  "datosFacturaHabilitado": true,
  "balanceEconomico": {
    "costoTotalMat": 62100.50,
    "costoTotalMo": 68000.00,
    "costoTotalObra": 145800.50,
    "montoFacturado": 145800.50,
    "saldo": 0.00,
    "estadoSaldo": "CONFORME_VERDE"
  }
}
```

### 6.2 Request: PUT /respuesta-cotizacion (Compuerta SUSCRITO)

```json
{
  "idCotizacion": 5,
  "numeroCartaRespuesta": "OF-MSI-2026-088",
  "convenio": true,
  "estadoGestion": "SUSCRITO",
  "s3FileKey": "obras_publicas/respuestas/OF-MSI-2026-088.pdf"
}
```

### 6.3 Request: PUT /factura (Comprobante Fiscal EMITIDO - `RN-FIJ-018`)

```json
{
  "estadoFactura": "EMITIDO",
  "numeroFactura": "F001-00045231",
  "cpSinIgv": 123559.75,
  "montoIgv": 22240.75,
  "cpConIgv": 145800.50,
  "importeTotal": 145800.50,
  "modalidadDetraccionDeposito": "DETRACCION",
  "montoDetraccion": 17496.06,
  "montoDeposito": 128304.44,
  "aplicaDetraccion": true
}
```

### 6.4 Response 409 Conflict: Intento de Facturación sin Convenio (`RN-FIJ-017`)

```json
{
  "timestamp": "2026-10-19T23:30:00Z",
  "status": 409,
  "error": "Conflict",
  "code": "MSG-FIJ-698",
  "message": "La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO.",
  "path": "/api/v1/obras-publicas/gestion/M-26-08-067/factura"
}
```

---

## 7. Matriz de Sincronización e Integraciones

| Entidad / Canal | Modo | Protocolo | Propósito y Criterio de Consistencia |
|---|:---:|:---:|---|
| `Amazon S3` | Síncrono | AWS SDK v2 S3 | Almacenamiento inmutable de cartas PDF (máximo 40 MB). |
| `cotizacion_obra_madre` | Síncrono | JDBC / PostgreSQL | Registro histórico cronológico de cotizaciones formales. |
| `respuesta_cotizacion_madre` | Síncrono | JDBC / PostgreSQL | Persistencia del estado de convenio (`SUSCRITO`). |
| `factura_convenio_madre` | Síncrono | JDBC / PostgreSQL | Almacenamiento de comprobantes tributarios validados. |
| `bitacora_auditoria` | Asíncrono | `@Async` / JDBC | Auditoría inmutable de cambios de estado y montos (`RN-GLO-002`). |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Tabla de Cotizaciones de Obra Pública
CREATE TABLE IF NOT EXISTS fija_obras_publicas.cotizacion_obra_madre (
    id_cotizacion BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL REFERENCES fija_obras_publicas.itemplan_madre(itemplan_madre),
    numero_carta_cotizacion VARCHAR(100) NOT NULL,
    costo_diseno NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_licencia NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_mano_obra NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_materiales NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_total NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    s3_path_pdf VARCHAR(255) NOT NULL,
    usuario_envio VARCHAR(100) NOT NULL,
    fecha_envio TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cotizacion_ipm ON fija_obras_publicas.cotizacion_obra_madre(itemplan_madre);

-- Tabla de Respuestas de Cotización y Convenios
CREATE TABLE IF NOT EXISTS fija_obras_publicas.respuesta_cotizacion_madre (
    id_respuesta BIGSERIAL PRIMARY KEY,
    id_cotizacion BIGINT NOT NULL REFERENCES fija_obras_publicas.cotizacion_obra_madre(id_cotizacion),
    itemplan_madre VARCHAR(20) NOT NULL REFERENCES fija_obras_publicas.itemplan_madre(itemplan_madre),
    numero_carta_respuesta VARCHAR(100) NOT NULL,
    flg_convenio BOOLEAN NOT NULL DEFAULT FALSE,
    estado_gestion VARCHAR(30) NOT NULL DEFAULT 'EN GESTIÓN',
    s3_path_pdf VARCHAR(255) NOT NULL,
    usuario_registro VARCHAR(100) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    CONSTRAINT chk_estado_gestion CHECK (estado_gestion IN ('EN GESTIÓN', 'SUSCRITO', 'OBSERVADO'))
);

CREATE INDEX IF NOT EXISTS idx_respuesta_ipm ON fija_obras_publicas.respuesta_cotizacion_madre(itemplan_madre);

-- Tabla de Comprobantes de Factura y Liquidación Contable
CREATE TABLE IF NOT EXISTS fija_obras_publicas.factura_convenio_madre (
    id_factura BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL REFERENCES fija_obras_publicas.itemplan_madre(itemplan_madre),
    estado_factura VARCHAR(20) NOT NULL DEFAULT 'SOLICITADO',
    numero_factura VARCHAR(50),
    cp_sin_igv NUMERIC(14,2) DEFAULT 0.00,
    monto_igv NUMERIC(14,2) DEFAULT 0.00,
    cp_con_igv NUMERIC(14,2) DEFAULT 0.00,
    importe_total NUMERIC(14,2) DEFAULT 0.00,
    modalidad_detraccion VARCHAR(30),
    monto_detraccion NUMERIC(14,2) DEFAULT 0.00,
    monto_deposito NUMERIC(14,2) DEFAULT 0.00,
    flg_aplica_detraccion BOOLEAN DEFAULT FALSE,
    usuario_registro VARCHAR(100) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    CONSTRAINT chk_estado_factura CHECK (estado_factura IN ('SOLICITADO', 'EMITIDO'))
);

CREATE INDEX IF NOT EXISTS idx_factura_ipm ON fija_obras_publicas.factura_convenio_madre(itemplan_madre);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Frontend Angular (HubLean)
    participant Gateway as API Gateway (Kong / AWS)
    participant Backend as Backend Spring Boot 3
    participant DB as Aurora PostgreSQL
    participant S3 as Amazon S3 (Documental)

    Note over Gestor,S3: Fase 1: Actualización de Respuesta de Cotización (Compuerta)
    Gestor->>UI: En Pestaña 3, selecciona estado "SUSCRITO" y adjunta PDF
    UI->>S3: Subir PDF de Respuesta (Multipart Upload <= 40 MB)
    S3-->>UI: s3Key generado
    UI->>Gateway: PUT /api/v1/obras-publicas/gestion/{id}/respuesta-cotizacion (JSON con s3Key)
    Gateway->>Backend: Validar token JWT y scope fija:gestion_ip_madre:write
    Backend->>DB: INSERT / UPDATE respuesta_cotizacion_madre SET estado_gestion = 'SUSCRITO'
    DB-->>Backend: Confirmación de persistencia
    Backend-->>Gateway: HTTP 200 OK { estadoGestion: 'SUSCRITO', pestañaFacturaHabilitada: true }
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Desbloquea reactivamente Pestaña 4 ("DATOS DE FACTURA")

    Note over Gestor,S3: Fase 2: Registro Contable de Factura Emitida
    Gestor->>UI: Navega a Pestaña 4, selecciona "EMITIDO" y completa campos contables
    UI->>UI: Validar en cliente: cpSinIgv + montoIgv == cpConIgv
    UI->>Gateway: PUT /api/v1/obras-publicas/gestion/{id}/factura (JSON contable)
    Gateway->>Backend: Enrutar petición autenticada
    Backend->>Backend: Validar que existe convenio en estado 'SUSCRITO' (RN-FIJ-017)
    Backend->>Backend: Validar cuadre aritmético de impuestos (RN-FIJ-018)
    Backend->>DB: INSERT / UPDATE factura_convenio_madre
    DB-->>Backend: Confirmación
    Backend->>DB: Calcular balance económico consolidado
    DB-->>Backend: Resumen de costos vs facturado
    Backend-->>Gateway: HTTP 200 OK (Balance con semáforo Verde/Rojo)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Muestra balance consolidado en Pestaña 5 con semáforo de saldo
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API REST:** Rutas anidadas RESTful consistentes, DTOs tipados en camelCase y manejo unificado de excepciones con RFC 7807 (`ProblemDetail`).
* **CoE Seguridad & DevSecOps:**
  * Control estricto SoD: la Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS`) carece del scope `fija:gestion_ip_madre:write`, rechazando cualquier invocación con `HTTP 403 Forbidden`.
  * Verificación de tipo MIME y antivirus en archivos PDF subidos a Amazon S3.
* **CoE Observabilidad:**
  * Métricas Micrometer para tiempos de persistencia de facturas y volumen de almacenamiento en S3.
  * Trazabilidad distribuida con OpenTelemetry propagando `traceId` en cabeceras de respuesta.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:**
  - [x] Contratos OpenAPI definidos para las 5 pestañas de gestión.
  - [x] DDL de PostgreSQL Aurora diseñado con relaciones referenciales y constraints de estado.
  - [x] Diagrama de secuencia E2E estructurado sin sintaxis léxica ambigua.
* **DoD Técnico:**
  - [ ] Cobertura de pruebas unitarias (JUnit 5 + Mockito) $\ge 85\%$.
  - [ ] Validación de compuerta `SUSCRITO` y cuadre de IGV probada en pruebas de integración.
  - [ ] Análisis SonarQube con 0 vulnerabilidades bloqueantes o críticas.
  - [ ] Pipeline CI/CD ejecutado exitosamente con despliegue en ambiente Staging.
