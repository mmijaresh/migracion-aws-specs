---
id: HU-FIJ-228
title: "Especificación Técnica: Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-228 — Especificación Técnica: Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php::filtrarSolicitudHabPresu` (Ruta `/getSolHabiPres`, Permiso DB `406`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se alinea a los lineamientos CoE y al estándar Target Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Reactive Forms / MatTable / Signals | Renderizado reactivo de la grilla oficial de 20 columnas, paginación cliente/servidor, gestión de filtros obligatorios y consumo de URLs pre-firmadas para PDF. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes OAuth2, rate limiting (100 req/min por usuario) e inyección de Correlation-ID. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Security, Spring Data JPA con PagingAndSortingRepository y AWS SDK v2 para Amazon S3. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID optimizado con índices compuestos en `solicitud_habilitacion_presupuestal` y unión relacional con `itemplan_madre`. |
| **Almacenamiento Documental** | Amazon Simple Storage Service (S3) | Bucket documental seguro para generación de URLs pre-firmadas temporales de descarga (15 minutos). |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:habilitacion_presupuestal:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`
* **Perfiles Técnicos Autorizados:**
  * `PLANESTRATEGICA_CONTROLADOR` (ID `112`), `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Segregación de Funciones (SoD):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido el acceso con `HTTP 403 Forbidden` (`RN-FIJ-001`).

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@RestController
@RequestMapping("/api/v1/obras-publicas/habilitacion-presupuestal")
@RequiredArgsConstructor
@Validated
public class HabilitacionPresupuestalConsultaController {

    private final HabilitacionPresupuestalConsultaService consultaService;
    private final CartaS3Service cartaS3Service;

    @PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:read')")
    @GetMapping
    public ResponseEntity<HabilitacionPresupuestalPageResponseDTO> consultarSolicitudes(
            @RequestParam(name = "estado", required = true) String estado,
            @RequestParam(name = "codigoSolicitud", required = false) String codigoSolicitud,
            @RequestParam(name = "itemplanMadre", required = false) String itemplanMadre,
            @RequestParam(name = "page", defaultValue = "0") @PositiveOrZero int page,
            @RequestParam(name = "size", defaultValue = "15") @Positive int size,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);

        if (estado == null || estado.isBlank()) {
            throw new BusinessException("MSG-FIJ-677", "Debe seleccionar un Estado para consultar registros.");
        }

        EstadoSolicitudPresupuestalEnum estadoEnum;
        try {
            estadoEnum = EstadoSolicitudPresupuestalEnum.valueOf(estado.toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BusinessException("MSG-FIJ-677", "Estado presupuestal inválido: " + estado);
        }

        return ResponseEntity.ok(consultaService.consultarSolicitudesPaginadas(
                estadoEnum, codigoSolicitud, itemplanMadre, page, size));
    }

    @PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:read')")
    @GetMapping("/{id}/carta-url")
    public ResponseEntity<CartaPresignedUrlResponseDTO> obtenerUrlDescargaCarta(
            @PathVariable @Positive Long id,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        return ResponseEntity.ok(cartaS3Service.generarUrlDescargaCarta(id));
    }

    private void validarClaimsSegmento(Jwt jwt) {
        String segmento = jwt.getClaimAsString("custom:segmento");
        if (!"FIJA".equalsIgnoreCase(segmento)) {
            throw new AccessDeniedException("Segmento de red inválido");
        }
    }
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Endpoint 1: Consulta Paginada de Solicitudes Presupuestales (GET)

```http
GET /api/v1/obras-publicas/habilitacion-presupuestal?estado=PENDIENTE&codigoSolicitud=SHP-2026-10-00004&itemplanMadre=M-26-10-016&page=0&size=15
Authorization: Bearer <JWT>
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Parámetros de Consulta:
* `estado` *(String, obligatorio)*: Valores válidos: `PENDIENTE`, `GESTIONADO`, `ATENDIDO`.
* `codigoSolicitud` *(String, opcional)*: Búsqueda por coincidencia de código de solicitud.
* `itemplanMadre` *(String, opcional)*: Búsqueda exacta por código canónico `M-AA-MM-XXX`.
* `page` *(Integer, default: 0)*: Número de página.
* `size` *(Integer, default: 15)*: Registros por página.

#### DTOs de Respuesta (Java 21 Records):
```java
public record HabilitacionPresupuestalPageResponseDTO(
    List<SolicitudHabilitacionPresupuestalItemDTO> content,
    int pageNumber,
    int pageSize,
    long totalElements,
    int totalPages,
    boolean isLast
) {}

public record SolicitudHabilitacionPresupuestalItemDTO(
    Long id,
    String codigoSolicitud,
    String transaccion,
    String pep1,
    String itemplanMadre,
    String cui,
    String estadoIpMadre,
    String ordenCompra,
    LocalDate fechaEmisionOc,
    String nombreCliente,
    String subproyecto,
    BigDecimal monto,
    String numeroCarta,
    String prioridad,
    Instant fechaSolicitud,
    String estadoSolicitud,
    String usuarioSolicitud,
    String usuarioGestion,
    Instant fechaGestion,
    String usuarioAtencion,
    Instant fechaAtencion,
    String rutaCartaPdf,
    boolean tieneCartaPdf
) {}
```

### 3.2 Endpoint 2: Generación de URL Pre-firmada para Descarga de Carta (GET)

```http
GET /api/v1/obras-publicas/habilitacion-presupuestal/{id}/carta-url
Authorization: Bearer <JWT>
Accept: application/json
```

```java
public record CartaPresignedUrlResponseDTO(
    String codigoSolicitud,
    String itemplanMadre,
    String nombreArchivo,
    String presignedUrl,
    Instant expiresAt
) {}
```

---

## 4. Matriz de Respuestas y Payloads JSON

| Código HTTP | Operación | Causa / Escenario Técnico | Mensaje Asociado | Payload de Respuesta |
| :---: | :---: | :--- | :--- | :--- |
| `200 OK` | `GET` | Consulta ejecutada exitosamente con paginación | N/A | `HabilitacionPresupuestalPageResponseDTO` |
| `200 OK` | `GET URL` | Generación exitosa de URL pre-firmada S3 | N/A | `CartaPresignedUrlResponseDTO` |
| `400 Bad Request` | `GET` | Selector de estado ausente o en blanco | `MSG-FIJ-677` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-677", "mensaje": "Debe seleccionar un Estado para consultar registros." }` |
| `401 Unauthorized` | Ambas | Token JWT ausente o expirado | `MSG-FIJ-691` | `{ "error": "UNAUTHORIZED", "codigo": "MSG-FIJ-691", "mensaje": "Su sesión ha expirado" }` |
| `403 Forbidden` | Ambas | Falta scope requerido o contrata excluida | `MSG-FIJ-692` | `{ "error": "FORBIDDEN", "codigo": "MSG-FIJ-692", "mensaje": "Acceso denegado" }` |
| `404 Not Found` | `GET URL` | Solicitud inexistente o sin carta PDF asociada | N/A | `{ "error": "NOT_FOUND", "mensaje": "El expediente no posee carta oficial registrada" }` |
| `500 Internal Error`| Ambas | Fallo en base de datos PostgreSQL Aurora | N/A | `{ "error": "INTERNAL_SERVER_ERROR", "mensaje": "Error interno al consultar solicitudes" }` |

#### Payload `200 OK` de Solicitudes Paginadas:
```json
{
  "content": [
    {
      "id": 104,
      "codigoSolicitud": "SHP-2026-10-00004",
      "transaccion": "HABILITACION PEP",
      "pep1": null,
      "itemplanMadre": "M-26-10-016",
      "cui": "2541890",
      "estadoIpMadre": "Registrado",
      "ordenCompra": null,
      "fechaEmisionOc": null,
      "nombreCliente": "MUNICIPALIDAD METROPOLITANA DE LIMA",
      "subproyecto": "MUNICIPALIDADES",
      "monto": 150000.00,
      "numeroCarta": "OF-2026-MML-001",
      "prioridad": "SI",
      "fechaSolicitud": "2026-10-19T17:55:00Z",
      "estadoSolicitud": "PENDIENTE",
      "usuarioSolicitud": "C99812",
      "usuarioGestion": null,
      "fechaGestion": null,
      "usuarioAtencion": null,
      "fechaAtencion": null,
      "rutaCartaPdf": "cartas/M-26-10-016/Carta_M-26-10-016.pdf",
      "tieneCartaPdf": true
    }
  ],
  "pageNumber": 0,
  "pageSize": 15,
  "totalElements": 1,
  "totalPages": 1,
  "isLast": true
}
```

---

## 5. Matriz de Sincronización S3 / Kafka / BD

```mermaid
flowchart TD
    A["Frontend GET /habilitacion-presupuestal?estado=PENDIENTE"] --> B["API Gateway"]
    B --> C["ms-obras-publicas-fija"]
    C -->|Valida JWT y Scope| D{"¿Estado presente?"}
    D -- No --> E["Error 400 Bad Request: MSG-FIJ-677"]
    D -- Sí --> F[("PostgreSQL Aurora: Query Paginada con JOIN itemplan_madre")]
    F -->|Dataset 20 Columnas| G["Response 200 OK PageDTO"]
    G --> H["Frontend renderiza tabla y paginador"]
    H -->|Clic en Ícono PDF| I["Frontend GET /{id}/carta-url"]
    I --> J["Amazon S3: Generate Presigned GetObject URL (15 min)"]
    J --> K["Descarga directa del binario en browser"]
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Estructura de la tabla de solicitudes de habilitación presupuestal
CREATE TABLE IF NOT EXISTS solicitud_habilitacion_presupuestal (
    id BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(30) NOT NULL UNIQUE,
    id_itemplan_madre BIGINT NOT NULL REFERENCES itemplan_madre(id),
    transaccion VARCHAR(50) DEFAULT 'HABILITACION PEP' NOT NULL,
    pep1 VARCHAR(50),
    estado VARCHAR(30) DEFAULT 'PENDIENTE' NOT NULL CHECK (estado IN ('PENDIENTE', 'GESTIONADO', 'ATENDIDO')),
    comentario TEXT,
    usuario_solicitud VARCHAR(50) NOT NULL,
    fecha_solicitud TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_gestion VARCHAR(50),
    fecha_gestion TIMESTAMP WITH TIME ZONE,
    usuario_atencion VARCHAR(50),
    fecha_atencion TIMESTAMP WITH TIME ZONE
);

-- Índices de alto rendimiento para filtrado por estado y fecha
CREATE INDEX idx_shp_estado_fecha ON solicitud_habilitacion_presupuestal (estado, fecha_solicitud DESC);
CREATE INDEX idx_shp_madre ON solicitud_habilitacion_presupuestal (id_itemplan_madre);
CREATE INDEX idx_shp_codigo ON solicitud_habilitacion_presupuestal (codigo_solicitud);

-- Consulta paginada con filtrado a obras madre en estado 'Registrado' (RN-FIJ-020)
SELECT 
    shp.id AS id,
    shp.codigo_solicitud AS codigo_solicitud,
    shp.transaccion AS transaccion,
    shp.pep1 AS pep1,
    im.itemplan_madre AS itemplan_madre,
    im.cui AS cui,
    im.estado AS estado_ip_madre,
    im.orden_compra AS orden_compra,
    im.fecha_emision_oc AS fecha_emision_oc,
    im.nombre_cliente AS nombre_cliente,
    sp.subproyecto_desc AS subproyecto,
    im.monto AS monto,
    im.numero_carta AS numero_carta,
    im.prioridad AS prioridad,
    shp.fecha_solicitud AS fecha_solicitud,
    shp.estado AS estado_solicitud,
    shp.usuario_solicitud AS usuario_solicitud,
    shp.usuario_gestion AS usuario_gestion,
    shp.fecha_gestion AS fecha_gestion,
    shp.usuario_atencion AS usuario_atencion,
    shp.fecha_atencion AS fecha_atencion,
    im.ruta_carta_pdf AS ruta_carta_pdf,
    CASE WHEN im.ruta_carta_pdf IS NOT NULL THEN TRUE ELSE FALSE END AS tiene_carta_pdf
FROM solicitud_habilitacion_presupuestal shp
JOIN itemplan_madre im ON shp.id_itemplan_madre = im.id
JOIN subproyecto sp ON im.subproyecto_id = sp.id
WHERE shp.estado = :estado
  AND im.estado = 'Registrado'
  AND (:codigoSolicitud IS NULL OR shp.codigo_solicitud ILIKE :codigoSolicitud || '%')
  AND (:itemplanMadre IS NULL OR im.itemplan_madre = :itemplanMadre)
ORDER BY shp.fecha_solicitud DESC
LIMIT :limit OFFSET :offset;
```

---

## 7. Lógica de Servicio Spring Boot 3 y Transaccionalidad

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class HabilitacionPresupuestalConsultaService {

    private final SolicitudHabilitacionPresupuestalRepository repository;

    @Transactional(readOnly = true)
    public HabilitacionPresupuestalPageResponseDTO consultarSolicitudesPaginadas(
            EstadoSolicitudPresupuestalEnum estado,
            String codigoSolicitud,
            String itemplanMadre,
            int page,
            int size) {

        Pageable pageable = PageRequest.of(page, size, Sort.by(Sort.Direction.DESC, "fechaSolicitud"));

        Specification<SolicitudHabilitacionPresupuestalEntity> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();
            predicates.add(cb.equal(root.get("estado"), estado.name()));
            
            // Regla RN-FIJ-020: Solo obras madre en estado Registrado
            predicates.add(cb.equal(root.join("itemplanMadre").get("estado"), "Registrado"));

            if (codigoSolicitud != null && !codigoSolicitud.isBlank()) {
                predicates.add(cb.like(cb.lower(root.get("codigoSolicitud")), codigoSolicitud.toLowerCase().trim() + "%"));
            }

            if (itemplanMadre != null && !itemplanMadre.isBlank()) {
                predicates.add(cb.equal(root.join("itemplanMadre").get("itemplanMadre"), itemplanMadre.trim()));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };

        Page<SolicitudHabilitacionPresupuestalEntity> entityPage = repository.findAll(spec, pageable);

        List<SolicitudHabilitacionPresupuestalItemDTO> items = entityPage.getContent().stream()
                .map(this::mapearADto)
                .toList();

        return new HabilitacionPresupuestalPageResponseDTO(
                items,
                entityPage.getNumber(),
                entityPage.getSize(),
                entityPage.getTotalElements(),
                entityPage.getTotalPages(),
                entityPage.isLast()
        );
    }

    private SolicitudHabilitacionPresupuestalItemDTO mapearADto(SolicitudHabilitacionPresupuestalEntity e) {
        ItemplanMadreEntity m = e.getItemplanMadre();
        return new SolicitudHabilitacionPresupuestalItemDTO(
                e.getId(),
                e.getCodigoSolicitud(),
                e.getTransaccion(),
                e.getPep1(),
                m.getItemplanMadre(),
                m.getCui(),
                m.getEstado(),
                m.getOrdenCompra(),
                m.getFechaEmisionOc(),
                m.getNombreCliente(),
                m.getSubproyecto().getNombre(),
                m.getMonto(),
                m.getNumeroCarta(),
                m.getPrioridad(),
                e.getFechaSolicitud(),
                e.getEstado(),
                e.getUsuarioSolicitud(),
                e.getUsuarioGestion(),
                e.getFechaGestion(),
                e.getUsuarioAtencion(),
                e.getFechaAtencion(),
                m.getRutaCartaPdf(),
                m.getRutaCartaPdf() != null
        );
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / FinOps
    participant UI as Bandeja Angular 18+ (/getSolHabiPres)
    participant Gateway as AWS API Gateway
    participant Backend as ms-obras-publicas-fija
    participant DB as PostgreSQL Aurora Serverless v2
    participant S3 as Amazon S3 Bucket

    %% Carga Inicial Vacía
    Gestor->>UI: Accede a /getSolHabiPres
    UI->>UI: Inicializa vista con grilla vacía (0 registros)

    %% Intento sin Estado
    Gestor->>UI: Presiona botón "CONSULTAR" sin elegir estado
    UI-->>Gestor: Despliega alerta bloqueante MSG-FIJ-677

    %% Consulta Válida
    Gestor->>UI: Selecciona estado "PENDIENTE" y presiona "CONSULTAR"
    UI->>Gateway: GET /api/v1/obras-publicas/habilitacion-presupuestal?estado=PENDIENTE&page=0&size=15
    Gateway->>Gateway: Valida token JWT y scope fija:habilitacion_presupuestal:read
    Gateway->>Backend: Forward request con X-Correlation-ID
    Backend->>DB: Query paginada con JOIN itemplan_madre (solo estado 'Registrado')
    DB-->>Backend: Dataset de 20 columnas y totalElements
    Backend-->>Gateway: HTTP 200 OK (HabilitacionPresupuestalPageResponseDTO)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Renderiza grilla de 20 columnas con paginación a 15 filas

    %% Descarga de Carta PDF
    Gestor->>UI: Clic en ícono de descarga de carta PDF en columna SOLICITUD
    UI->>Gateway: GET /api/v1/obras-publicas/habilitacion-presupuestal/{id}/carta-url
    Gateway->>Backend: Forward request
    Backend->>S3: GeneratePresignedUrl (GetObject, 15 min expiration)
    S3-->>Backend: URL pre-firmada segura
    Backend-->>Gateway: HTTP 200 OK (CartaPresignedUrlResponseDTO)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Descarga directa del archivo PDF en el explorador
```

---

## 9. Health Checks y Observabilidad

### 9.1 Endpoint de Monitoreo
* **URL:** `GET /actuator/health`
* **Componentes:** `db` (Aurora PostgreSQL), `s3` (Bucket Cartas).

```json
{
  "status": "UP",
  "components": {
    "db": { "status": "UP", "details": { "database": "PostgreSQL" } },
    "s3": { "status": "UP", "details": { "bucket": "bucket-obras-publicas-cartas" } }
  }
}
```

### 9.2 Métricas Micrometer
* `habilitacion.presupuestal.consultas.total`: Contador de consultas discriminadas por estado (`PENDIENTE`, `GESTIONADO`, `ATENDIDO`).
* `habilitacion.presupuestal.carta.descargas.total`: Contador de descargas de cartas en PDF.

---

## 10. Consideraciones CoE Aplicables

* **Gobierno API:** Endpoint `GET` paginado según estándares CoE con parámetros `page`, `size` y ordenamiento predeterminado por `fechaSolicitud DESC`.
* **CoE Seguridad & SoD:** Exclusión explícita del perfil Contratista (ID `127`) con retorno `HTTP 403 Forbidden` (`RN-FIJ-001`).
* **CoE Observabilidad:** Inyección del Correlation-ID en cabeceras de respuesta y logs estructurados en JSON.
* **CoE FinOps:** Cero precarga inicial de datos para eliminar el 100% de consultas masivas accidentales en horas pico (`RN-FIJ-016`).

---

## 11. Quality Gates Técnicos y Matriz DoR / DoD

### 11.1 Criterios DoR (Definition of Ready)
- [x] Contrato REST OpenAPI formalizado con paginación y DTO de 20 columnas.
- [x] Índices relacionales optimizados en PostgreSQL Aurora.
- [x] Reglas `RN-FIJ-001`, `RN-FIJ-016` y `RN-FIJ-020` homologadas en SSOT.
- [x] 5 Escenarios BDD Gherkin automatizables en QA.

### 11.2 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio, servicio y controlador con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 5 escenarios BDD en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Validación de la política de cero consulta inicial sin estado.
- [ ] Certificación en ambiente de Staging por el Gestor TDP y Controlador FinOps.
