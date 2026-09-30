---
id: HU-SIT-008-tecnica
title: Especificación Técnica -- Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-049
  - RN-SIT-050
  - RN-SIT-051
  - RN-SIT-052
  - RN-SIT-053
  - RN-SIT-054
  - RN-SIT-055
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-008 -- Especificación Técnica
## Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para el procesamiento, validación financiera y persistencia masiva de condiciones contractuales, cánones de arrendamiento, plazos forzosos y titularidad de infraestructura en el microservicio `ms-sites-inventory`.
El componente ejecuta validaciones aritméticas estrictas con `BigDecimal`, concilia razones sociales contra catálogos homologados, persiste contratos en PostgreSQL Aurora y notifica mutaciones a Kafka MSK.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── ContratoMasivoController
              ├── ContratoFinancialEngine
              │    ├── CanonCurrencyValidator (PEN/USD, BigDecimal > 0)
              │    ├── DateIntervalValidator (start < end, >= 1990)
              │    └── HomologacionTitularesService
              └── ContratoBatchUpdateService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora ]  [ Kafka MSK Topic ]
         - sitio_contrato_arrend hublean.sites-inventory.
         - sitio_propietario     sitio-contrato-actualizado.v1
         - sitio_auditoria_log
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/importador-masivo` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Scopes Requeridos** | `sites-inventory:masivo:[contratos|propietarios]` | RBAC para `ROLE_CONTRATOS` y `ROLE_OPERACIONES` |
| **Topic Kafka** | `hublean.sites-inventory.sitio-contrato-actualizado.v1` | Particionado por `codigoUnico`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: No se registran adendas ni contratos. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia contractual. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{ContratoMasivoController}: code--> 200:message->Validación contractual completada exitosamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece de permisos para modificar términos contractuales.`
4. `{CanonCurrencyValidator}: code--> 422:message->MSG-SIT-ERR-042: El canon mensual debe ser un monto mayor a cero para modalidades con renta.`
5. `{CanonCurrencyValidator}: code--> 422:message->MSG-SIT-ERR-043: Divisa no permitida: Solo se admiten PEN o USD.`
6. `{DateIntervalValidator}: code--> 422:message->MSG-SIT-ERR-044: La fecha de fin de contrato debe ser posterior a la fecha de inicio.`
7. `{HomologacionTitularesService}: code--> 422:message->MSG-SIT-ERR-046: La razón social no coincide con el catálogo de empresas homologadas.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Validar y Procesar Contratos y Propietarios
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-contratos`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body (Contrato de Arrendamiento)
```json
{
  "casuistica": "PROPIETARIO_PISO_CON_RENTA",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "titularPredio": "INMOBILIARIA SUR S.A.C.",
      "monedaRenta": "USD",
      "canonMensual": 1250.00,
      "fechaInicio": "2024-01-01",
      "fechaFin": "2029-12-31",
      "plazoAnios": 5,
      "diasPreaviso": 60
    }
  ]
}
```

### 6.2 Response 200 OK (Validación Exitosa)
```json
{
  "idSesionCarga": "b18c4e56-91d2-4e89-a213-4f9018274a12",
  "total": 1,
  "conformes": 1,
  "errores": 0,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "observacion": null
    }
  ]
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos** | Tabla `sitio_contrato_arrendamiento` | Inserción o actualización atómica de contrato `@Transactional`. | Inmediata (ACID) |
| **Base de Datos** | Tabla `sitio_auditoria_log` | Registro de auditoría financiera con canal `"IMPORTACIÓN MASIVA"`. | Inmediata |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-contrato-actualizado.v1` | Emisión del evento para conciliación con SAP FI/CO. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (Contratos de Arrendamiento)

```sql
-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_contrato_arrendamiento (
    id_contrato BIGSERIAL PRIMARY KEY,
    id_sitio BIGINT NOT NULL REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    modalidad_contrato VARCHAR(50) NOT NULL,
    titular_arrendador VARCHAR(150) NOT NULL,
    moneda_renta VARCHAR(3) NOT NULL CHECK (moneda_renta IN ('PEN', 'USD')),
    canon_mensual NUMERIC(12, 2) NOT NULL CHECK (canon_mensual >= 0),
    fecha_inicio DATE NOT NULL CHECK (fecha_inicio >= '1990-01-01'),
    fecha_fin DATE NOT NULL,
    plazo_anios INT NOT NULL CHECK (plazo_anios >= 0),
    dias_preaviso INT NOT NULL CHECK (dias_preaviso >= 0),
    es_via_publica BOOLEAN NOT NULL DEFAULT FALSE,
    termino_disolucion VARCHAR(100) NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_fechas_contrato CHECK (fecha_fin > fecha_inicio)
);

CREATE INDEX IF NOT EXISTS idx_contrato_sitio 
    ON sites_inventory.sitio_contrato_arrendamiento(id_sitio);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Contratos (Frontend)
    participant API as ContratoMasivoController
    participant Val as ContratoFinancialEngine
    participant Svc as ContratoBatchUpdateService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /validar-contratos {casuistica, filas}
    API->>Val: validarCanonYMoneda(canon, moneda)
    Val-->>API: Canon > 0, Moneda USD Conforme

    API->>Val: validarIntervaloFechas(inicio, fin)
    Val-->>API: Intervalo Conforme (fin > inicio)

    API->>Val: validarTitularHomologado(titular)
    Val->>DB: SELECT COUNT(*) FROM catalogo_empresas WHERE ruc_razon = ?
    DB-->>Val: 1 (Homologado OK)

    API-->>Gestor: 200 OK (Detalle con estado OK)

    Gestor->>API: POST /confirmar
    rect rgb(245, 243, 255)
        Note over Svc,DB: Batch Persist Atómico
        Svc->>DB: INSERT INTO sitio_contrato_arrendamiento (...) ON CONFLICT UPDATE
        Svc->>DB: INSERT INTO sitio_auditoria_log (canal = 'IMPORTACIÓN MASIVA')
    end

    Svc->>MSK: Publish Event (CONTRATO_ACTUALIZADO)
    Svc-->>API: 200 OK (MSG-SIT-SUC-003)
    API-->>Gestor: 200 OK
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Precisión Numérica y Financiera:**
   - Todo canon se manipula mediante `java.math.BigDecimal` con redondeo `RoundingMode.HALF_UP` a 2 decimales para evitar descalces contables.
2. **CoE Seguridad y DevSecOps:**
   - Control estricto de roles: usuarios sin rol `ROLE_CONTRATOS` no pueden alterar cláusulas de disolución ni plazos forzosos.
3. **CoE FastData & Integración:**
   - Los eventos de adendas contractuales se publican en MSK con particionado por `codigoUnico` para garantizar procesamiento en orden por sistemas de facturación ERP.

---

## 11. Quality Gates Técnicos

* [x] Restricción CHECK DDL a nivel de base de datos para divisas y coherencia de fechas.
* [x] Validación aritmética de importes con `BigDecimal`.
* [x] Auditoría integral con canal `"IMPORTACIÓN MASIVA"` en `sitio_auditoria_log`.
* [x] Publicación de evento de dominio a Kafka MSK.
