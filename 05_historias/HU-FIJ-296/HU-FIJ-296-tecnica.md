---
id: "HU-FIJ-296"
title: "Especificación Técnica: Visualización de Parámetros Técnicos de Trama Web Smart en Modal DATA COTIZACIÓN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-295"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-16"
---

# HU-FIJ-296 — Especificación Técnica: Visualización de Parámetros Técnicos de Trama Web Smart en Modal `DATA COTIZACIÓN`

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-planta-interna` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getCotizacionPinSisego` (Permiso DB `329`, Padre `54`, modelo `mf_plantaInterna/m_cotizacion_pin_sisego`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-16  
> **Documentos Relacionados:** [HU-FIJ-296.md](HU-FIJ-296.md) | [HU-FIJ-296-funcional.md](HU-FIJ-296-funcional.md)

---

## 1. Alcance General Técnico

Implementar el endpoint REST de lectura puntual y el componente modal Angular (`MatDialog`) para exponer los **14 parámetros técnicos** recibidos desde **Web Smart** para cualquier solicitud `codigo` (`CL-XXXXXX`), garantizando:

1. **Consulta Directa por Clave Natural `codigo_cl`:** Funciona de manera idéntica cuando `itemplan` es `NULL` (`PDT COTIZACIÓN`) o cuando ya existe `itemplan`.
2. **Protección Anti-IDOR (ABAC `RN-FIJ-017`):** Verificación en servidor de `id_empresa_colab == custom:eecc_id` para usuarios EECC antes de serializar los datos del cliente.
3. **Decodificación Estricta UTF-8 (`RN-FIJ-013`):** Fuerza `UTF-8` en conexión JDBC (`characterEncoding=UTF-8`), migración de datos históricos con mojibake y cabeceras HTTP `application/json; charset=UTF-8`, resolviendo el bug AS-IS (`Calle Ã lvarez Thomas 213` → `Calle Álvarez Thomas 213`).
4. **Cero Escrituras (`@Transactional(readOnly = true)`):** Enrutamiento exclusivo a Aurora PostgreSQL Reader.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-planta-interna` (compartido con `HU-FIJ-295`). |
| **API Gateway** | Amazon API Gateway + AWS WAF | Validación JWT OAuth2 y protección contra enumeración de códigos `CL-XXXXXX` (rate limit). |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ (Reader) | Lookup $O(\log n)$ por índice único sobre `codigo_cl`. |
| **Mensajería Kafka** | Amazon MSK | **Sin publicación de eventos** (operación 100% de lectura). |
| **Observabilidad** | OpenTelemetry + Micrometer | Métricas `fija.pin_sisego.data_cotizacion.duracion` y alertas ante picos de `403` (intentos IDOR). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Salud del proceso JVM | `503 Service Unavailable` | Reinicio automático de contenedor. |
| **Readiness** | `GET /actuator/health/readiness` | Conectividad HikariCP con Aurora Reader | `503 Service Unavailable` | Exclusión temporal del Target Group ALB. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

Contrato de trazabilidad `{Servicio}: code--> {code}:message->{message}`:

1. **Validación de Formato de Path:** `codigo` debe cumplir `^CL-[0-9]{6}$` (`HTTP 400` si formato inválido).
2. **Validación de Seguridad y Anti-IDOR:**
   * `AuthFilter: code--> MSG-FIJ-9210:message->Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja.` (`HTTP 401`)
   * `SecurityGuard: code--> MSG-FIJ-9211:message->Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO.` (`HTTP 403` cuando falta scope o `actor == EECC` intenta acceder a registro de otra contrata).
3. **Recuperación de los 14 Campos:**
   * Si no existe o falla lectura: `DataCotizacionService: code--> MSG-FIJ-9213:message->No fue posible cargar la información técnica de la cotización. Intente nuevamente.` (`HTTP 404` / `500`).
   * Si existe y autorizado: retorna `HTTP 200 OK` con `DataCotizacionPinResponse` en UTF-8 (el frontend formatea valores `null`/vacíos como `"-"`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/planta-interna/cotizaciones-sisego/{codigo}/data-cotizacion` | `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read` | Path `codigo` (`^CL-[0-9]{6}$`) | `200 OK` (`DataCotizacionPinResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Detalle Técnico de 14 Campos (`CL-341582`)

```json
{
  "codigo": "CL-341582",
  "accesoCliente": "Canalizado",
  "tendidoExterno": "Mixto",
  "departamento": "Arequipa",
  "distrito": "Arequipa",
  "interior": "213",
  "longitud": -71.5372265,
  "nroPisos": null,
  "tipoCliente": "Edificio Monocliente",
  "provincia": "Arequipa",
  "piso": null,
  "latitud": -16.4010052,
  "nombreEstudio": "ESTUDIO PLANTA INTERNA",
  "descripcion": "alta de L2L remoto - AREQUIPA - Surquillo,Lima - de 1G, la cabecera se a cotizado con otro sisego PINT AREQUIPA: CABLEADOS DESDE ODF HASTA EQUIPO METRO",
  "direccion": "Calle Álvarez Thomas 213, Arequipa, Peru"
}
```

### 6.2 Respuesta `400 Bad Request` — Código `CL` Inválido

```json
{
  "type": "https://api.integratel.pe/errors/invalid-codigo",
  "title": "Código de cotización inválido",
  "status": 400,
  "detail": "El parámetro 'codigo' debe cumplir el patrón CL-XXXXXX.",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-16T17:26:00Z"
}
```

### 6.3 Respuesta `403 Forbidden` — Bloqueo de Permiso o Anti-IDOR EECC

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO.",
  "code": "MSG-FIJ-9211",
  "timestamp": "2026-12-16T17:26:00Z"
}
```

### 6.4 Respuesta `404 Not Found` / `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/data-cotizacion-unavailable",
  "title": "Detalle Técnico No Disponible",
  "status": 404,
  "detail": "No fue posible cargar la información técnica de la cotización. Intente nuevamente.",
  "code": "MSG-FIJ-9213",
  "timestamp": "2026-12-16T17:26:00Z"
}
```

---

## 7. Matriz de Sincronización de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Integridad |
| :--- | :---: | :--- | :--- |
| **Web Smart → HubLean** | Entrada (previa) | Ingesta de trama JSON UTF-8 | Persiste atómicamente los 14 parámetros técnicos vinculados 1:1 a `codigo_cl` en `cotizacion_pin_sisego_detalle`. |
| **HubLean → Angular Modal** | Lectura síncrona | `GET /{codigo}/data-cotizacion` | Serialización UTF-8 pura; nulos preservados como `null` en JSON y formateados como `"-"` en vista. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL (`fija.cotizacion_pin_sisego_detalle`)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_pin_sisego_detalle (
    id_detalle               BIGSERIAL PRIMARY KEY,
    id_cotizacion_pin        BIGINT NOT NULL UNIQUE
        REFERENCES fija.cotizacion_pin_sisego (id_cotizacion_pin),
    codigo_cl                VARCHAR(20) NOT NULL UNIQUE,
    acceso_cliente           VARCHAR(60) NULL,              -- Ej: 'Canalizado', 'Aereo', 'Subterraneo'
    tendido_externo          VARCHAR(40) NULL,              -- Ej: 'Mixto', 'SI', 'NO'
    departamento             VARCHAR(80) NULL,
    provincia                VARCHAR(80) NULL,
    distrito                 VARCHAR(100) NULL,
    interior                 VARCHAR(40) NULL,
    piso                     VARCHAR(20) NULL,
    nro_pisos                INTEGER NULL,
    tipo_cliente             VARCHAR(100) NULL,
    nombre_estudio           VARCHAR(150) NULL,
    latitud                  NUMERIC(11, 7) NULL,
    longitud                 NUMERIC(11, 7) NULL,
    descripcion              TEXT NULL,
    direccion                TEXT NULL,
    fecha_ingesta_trama      TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_cot_pin_sisego_det_codigo_cl
    ON fija.cotizacion_pin_sisego_detalle (codigo_cl);
```

### 8.2 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    COTIZACION_PIN_SISEGO ||--|| COTIZACION_PIN_SISEGO_DETALLE : "contiene trama Web Smart (1:1)"

    COTIZACION_PIN_SISEGO {
        bigint id_cotizacion_pin PK
        varchar codigo_cl UK
        varchar itemplan
        int id_empresa_colab
        varchar estado
    }

    COTIZACION_PIN_SISEGO_DETALLE {
        bigint id_detalle PK
        bigint id_cotizacion_pin FK
        varchar codigo_cl UK
        varchar acceso_cliente
        varchar tendido_externo
        varchar departamento
        varchar provincia
        varchar distrito
        varchar interior
        varchar piso
        int nro_pisos
        varchar tipo_cliente
        varchar nombre_estudio
        numeric latitud
        numeric longitud
        text descripcion
        text direccion
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor TDP / Usuario EECC
    participant UI as Angular 18 (mdlDataCotizacion)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-planta-interna (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    User->>UI: Clic en btnVerDataCotizacion sobre fila CL-341582
    UI->>UI: Abre MatDialog mdlDataCotizacion y activa spnCargaModal
    UI->>GW: GET /api/v1/fija/planta-interna/cotizaciones-sisego/CL-341582/data-cotizacion (JWT)
    GW->>MS: Valida JWT, Scope y patrón CL-XXXXXX
    MS->>DB: SELECT cabecera + detalle WHERE codigo_cl = 'CL-341582' (readOnly = true)
    alt Usuario EECC y id_empresa_colab != custom:eecc_id
        MS-->>GW: 403 Forbidden (MSG-FIJ-9211 - Anti-IDOR)
        GW-->>UI: 403 Forbidden
        UI-->>User: Cierra modal y muestra MSG-FIJ-9211
    else Registro no hallado o error técnico
        MS-->>GW: 404/500 (MSG-FIJ-9213)
        GW-->>UI: Error
        UI-->>User: Muestra Toast MSG-FIJ-9213 preservando la grilla
    else Autorizado y Encontrado
        DB-->>MS: 14 parámetros técnicos en UTF-8
        MS-->>GW: 200 OK (DataCotizacionPinResponse)
        GW-->>UI: 200 OK (UTF-8)
        UI->>UI: Oculta spinner y renderiza 2 columnas (6+6) + DESCRIPCIÓN + DIRECCIÓN (nulos como '-')
        User->>UI: Pulsa btnCerrarModal, backdrop o ESC
        UI->>UI: Cierra modal preservando filtros y paginación en grilla
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3)

```java
public record DataCotizacionPinResponse(
        String codigo,
        String accesoCliente,
        String tendidoExterno,
        String departamento,
        String distrito,
        String interior,
        BigDecimal longitud,
        Integer nroPisos,
        String tipoCliente,
        String provincia,
        String piso,
        BigDecimal latitud,
        String nombreEstudio,
        String descripcion,
        String direccion
) {}

@Service
@RequiredArgsConstructor
public class DataCotizacionPinQueryService {

    private final CotizacionPinSisegoDetalleRepository detalleRepository;

    @Transactional(readOnly = true)
    public DataCotizacionPinResponse obtenerPorCodigo(String codigo, Jwt jwt) {
        var registro = detalleRepository.findDetalleConCabeceraByCodigoCl(codigo)
                .orElseThrow(() -> new ResourceNotFoundException("MSG-FIJ-9213"));

        if ("EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"))) {
            Long eeccClaim = jwt.getClaim("custom:eecc_id");
            if (!Objects.equals(registro.getIdEmpresaColab(), eeccClaim)) {
                throw new AccessDeniedException("MSG-FIJ-9211");
            }
        }
        return toResponse(registro);
    }
}
```

### Consideraciones de Gobierno CoE
* **CoE Seguridad:** Prevención explícita de IDOR mediante verificación de `custom:eecc_id` sobre la cabecera antes de exponer dirección y coordenadas del cliente.
* **Gobierno API:** Validación por expresión regular `^CL-[0-9]{6}$`, contrato UTF-8 y respuestas de error RFC 7807.
* **CoE Observabilidad:** Registro de métricas de latencia y conteo de respuestas `403` por usuario para detección temprana de scraping o enumeración.

---

## 11. Quality Gates Técnicos

- [x] Consulta directa por índice único `codigo_cl` funcionando incluso con `itemplan IS NULL`.
- [x] Pruebas automatizadas de aislamiento anti-IDOR verificando `403` cuando una EECC consulta un código ajeno.
- [x] Pruebas de codificación UTF-8 garantizando renderizado exacto de tildes (`Álvarez`) y `ñ` sin mojibake.
- [x] Prueba de componente Angular verificando los 14 campos de solo lectura, reemplazo de nulos por `"-"` y cierre vía `btnCerrarModal` y `ESC` sin pérdida de filtros.
