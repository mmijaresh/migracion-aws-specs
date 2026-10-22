---
id: HU-FIJ-227
title: "Especificación Técnica: Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: Medium
last_updated: 2026-10-20
---

# HU-FIJ-227 — Especificación Técnica: Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_registro.php::updateConPrioridad` (Ruta `/getEditItemplanMadre`, Permiso DB `285`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se alinea a los lineamientos CoE y al estándar Target Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Reactive Forms / MatDialog / Signals | Modales interactivos desacoplados, validación reactiva de formularios, control de archivos multipart y cálculo reactivo de totalizadores con Signals. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes OAuth2, cuotas de subida multipart (hasta 50 MB) e inyección de Correlation-ID. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Security, Spring Data JPA, AWS SDK v2 para Amazon S3 y Kafka Producer. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID para persistencia en `itemplan_madre`, registro en `itemplan_madre_log` y consulta jerárquica agregada de `planobra`. |
| **Almacenamiento Documental** | Amazon Simple Storage Service (S3) | Bucket seguro para resguardo y versionado de cartas oficiales PDF con cifrado en reposo SSE-KMS. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación del evento de integración de mutación `fija.obras-publicas.itemplan-madre-actualizado.v1`. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido para Edición:** `fija:registro_itemplan_madre:edit`
* **Scope Requerido para Inspección de Hijos:** `fija:registro_itemplan_madre:read_children`
* **Scope Requerido para Análisis Económico:** `fija:analisis_economico:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Segregación de Funciones (SoD):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido el acceso con `HTTP 403 Forbidden` (`RN-FIJ-001`).

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@RestController
@RequestMapping("/api/v1/obras-publicas/itemplan-madre")
@RequiredArgsConstructor
@Validated
public class ItemplanMadreGestionController {

    private final ItemplanMadreEdicionService edicionService;
    private final ItemplanMadreConsultaService consultaService;

    @PreAuthorize("hasAuthority('fija:registro_itemplan_madre:edit')")
    @PutMapping(value = "/{codigoMadre}", consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    public ResponseEntity<ItemplanMadreActualizadoResponseDTO> actualizarItemplanMadre(
            @PathVariable @Pattern(regexp = "^M-\\d{2}-\\d{2}-\\d{3}$") String codigoMadre,
            @AuthenticationPrincipal Jwt jwt,
            @RequestPart("datos") @Valid ActualizarItemplanMadreRequestDTO request,
            @RequestPart(value = "cartaPdf", required = false) MultipartFile cartaPdf) {

        validarClaimsSegmento(jwt);
        String usuario = jwt.getClaimAsString("preferred_username");
        return ResponseEntity.ok(edicionService.actualizarItemplanMadre(codigoMadre, request, cartaPdf, usuario));
    }

    @PreAuthorize("hasAuthority('fija:registro_itemplan_madre:read_children')")
    @GetMapping("/{codigoMadre}/hijos")
    public ResponseEntity<ItemplanHijosConsolidadoResponseDTO> consultarObrasHijas(
            @PathVariable @Pattern(regexp = "^M-\\d{2}-\\d{2}-\\d{3}$") String codigoMadre,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        return ResponseEntity.ok(consultaService.obtenerObrasHijasDeMadre(codigoMadre));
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

### 3.1 Endpoint 1: Actualización de Metadatos y Reemplazo de Carta (PUT)

```http
PUT /api/v1/obras-publicas/itemplan-madre/{codigoMadre}
Authorization: Bearer <JWT>
Content-Type: multipart/form-data
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Form-Data Parts:
* `datos` *(application/json, obligatorio)*: DTO JSON con metadatos modificables.
* `cartaPdf` *(application/pdf, opcional)*: Archivo binario de carta oficial en PDF de reemplazo (máx. 40 MB).

#### Request DTO (Java 21 Record):
```java
public record ActualizarItemplanMadreRequestDTO(
    @NotBlank(message = "El nombre de cliente es obligatorio")
    @Size(max = 255)
    String nombreCliente,

    @NotBlank(message = "El número de carta es obligatorio")
    @Size(max = 100)
    String numeroCarta,

    @NotBlank(message = "El nombre de obra madre es obligatorio")
    @Size(max = 255)
    String nombreMadre,

    @NotBlank(message = "MSG-FIJ-665")
    @Size(max = 50)
    String cui,

    @NotNull(message = "El monto referencial es obligatorio")
    @Positive(message = "El monto debe ser un valor positivo")
    BigDecimal monto,

    @NotNull(message = "La prioridad presupuestal es obligatoria")
    PrioridadEnum prioridad
) {}
```

### 3.2 Endpoint 2: Consulta Consolidada de Obras Hijas (GET)

```http
GET /api/v1/obras-publicas/itemplan-madre/{codigoMadre}/hijos
Authorization: Bearer <JWT>
Accept: application/json
```

#### Response DTOs (Java 21 Records):
```java
public record ItemplanHijosConsolidadoResponseDTO(
    String itemplanMadre,
    BigDecimal totalCostoMateriales,
    BigDecimal totalCostoManoObra,
    List<ItemplanHijoItemDTO> hijos
) {}

public record ItemplanHijoItemDTO(
    String itemplan,
    String proyecto,
    String subproyecto,
    String eecc,
    String estadoPlan,
    BigDecimal costoMateriales,
    BigDecimal costoManoObra
) {}
```

---

## 4. Matriz de Respuestas y Payloads JSON

| Código HTTP | Operación | Causa / Escenario Técnico | Mensaje Asociado | Payload de Respuesta |
| :---: | :---: | :--- | :--- | :--- |
| `200 OK` | `PUT` | Expediente madre actualizado exitosamente | `MSG-FIJ-666` | `ItemplanMadreActualizadoResponseDTO` |
| `200 OK` | `GET` | Listado de obras hijas y sumatorias obtenido | N/A | `ItemplanHijosConsolidadoResponseDTO` |
| `400 Bad Request` | `PUT` | Archivo excede 40 MB o extensión no es `.pdf` | `MSG-FIJ-664` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-664", "mensaje": "El archivo adjunto no es válido..." }` |
| `400 Bad Request` | `PUT` | Campo CUI vacío o en blanco | `MSG-FIJ-665` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-665", "mensaje": "El CUI es requerido..." }` |
| `401 Unauthorized` | Ambas | Token JWT ausente o expirado | `MSG-FIJ-691` | `{ "error": "UNAUTHORIZED", "codigo": "MSG-FIJ-691", "mensaje": "Su sesión ha expirado" }` |
| `403 Forbidden` | Ambas | Falta scope requerido o contrata excluida | `MSG-FIJ-692` | `{ "error": "FORBIDDEN", "codigo": "MSG-FIJ-692", "mensaje": "Acceso denegado" }` |
| `404 Not Found` | Ambas | Código de Itemplan Madre inexistente | N/A | `{ "error": "NOT_FOUND", "mensaje": "El Itemplan Madre no existe" }` |
| `500 Internal Error`| Ambas | Fallo en Aurora PostgreSQL o en AWS S3 | N/A | `{ "error": "INTERNAL_SERVER_ERROR", "mensaje": "Error en el procesamiento de la solicitud" }` |

#### Payload `200 OK` de Actualización (`PUT`):
```json
{
  "itemplanMadre": "M-26-10-016",
  "codigoMensaje": "MSG-FIJ-666",
  "mensaje": "El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente.",
  "nombreArchivoPdf": "Carta_M-26-10-016.pdf",
  "seActualizoPdf": true,
  "fechaActualizacion": "2026-10-19T18:15:30Z"
}
```

#### Payload `200 OK` de Obras Hijas (`GET`):
```json
{
  "itemplanMadre": "M-26-10-016",
  "totalCostoMateriales": 112100.00,
  "totalCostoManoObra": 74650.00,
  "hijos": [
    {
      "itemplan": "26-3510900001",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDADES",
      "eecc": "TECHTRONIC",
      "estadoPlan": "En Obra",
      "costoMateriales": 42500.00,
      "costoManoObra": 28300.00
    },
    {
      "itemplan": "26-3510900002",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDADES",
      "eecc": "TECHTRONIC",
      "estadoPlan": "Terminado",
      "costoMateriales": 51200.00,
      "costoManoObra": 34150.00
    },
    {
      "itemplan": "26-3510900003",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDADES",
      "eecc": "TECHTRONIC",
      "estadoPlan": "En Aprobacion",
      "costoMateriales": 18400.00,
      "costoManoObra": 12200.00
    }
  ]
}
```

---

## 5. Matriz de Sincronización S3 / Kafka / BD

```mermaid
flowchart TD
    A["Frontend PUT Multipart"] --> B["API Gateway"]
    B --> C["ms-obras-publicas-fija"]
    C -->|1. Valida PDF opcional| D{"¿Nuevo PDF adjunto?"}
    D -- Sí --> E["Amazon S3: Replace PutObject en bucket-obras-publicas-cartas"]
    D -- No --> F["Mantener ruta S3 existente"]
    E --> G[("PostgreSQL Aurora: UPDATE itemplan_madre")]
    F --> G
    G --> H[("PostgreSQL Aurora: INSERT INTO itemplan_madre_log (Audit Delta)")]
    H --> I["Kafka MSK: Publicar fija.obras-publicas.itemplan-madre-actualizado.v1"]
    I --> J["Response 200 OK MSG-FIJ-666"]
```

### 5.1 Evento de Integración Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.itemplan-madre-actualizado.v1`
* **Partition Key:** `itemplanMadre`
* **Payload:**
```json
{
  "eventId": "f3b890a1-54cd-4e20-8012-78d10b9821ef",
  "eventType": "ITEMPLAN_MADRE_ACTUALIZADO",
  "timestamp": "2026-10-19T18:15:30Z",
  "version": "1.0.0",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "nombreMadre": "AMPLIACION COLECTOR NORTE",
    "monto": 185000.00,
    "cui": "2541890",
    "prioridad": "SI",
    "seActualizoPdf": true,
    "gestorUsuario": "C99812"
  }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Actualización segura de metadatos (la fecha_recepcion no se toca)
UPDATE itemplan_madre
SET nombre_cliente = :nombreCliente,
    numero_carta = :numeroCarta,
    nombre_madre = :nombreMadre,
    cui = :cui,
    monto = :monto,
    prioridad = :prioridad,
    ruta_carta_pdf = COALESCE(:nuevaRutaS3, ruta_carta_pdf),
    nombre_archivo_pdf = COALESCE(:nuevoNombrePdf, nombre_archivo_pdf),
    usuario_actualizacion = :usuario,
    fecha_actualizacion = CURRENT_TIMESTAMP
WHERE itemplan_madre = :codigoMadre;

-- Registro de bitácora inmutable de auditoría (RN-FIJ-002)
INSERT INTO itemplan_madre_log (
    itemplan_madre,
    accion,
    usuario_accion,
    fecha_accion,
    delta_json
) VALUES (
    :codigoMadre,
    'EDICION_METADATOS_CARTA',
    :usuario,
    CURRENT_TIMESTAMP,
    :deltaJson::jsonb
);

-- Consulta jerárquica de obras hijas para pago de POs de MO y Materiales (RN-FIJ-015, RN-FIJ-018)
SELECT 
    po.itemplan,
    p.proyecto_desc AS proyecto,
    sp.subproyecto_desc AS subproyecto,
    e.nombre_eecc AS eecc,
    po.estado_plan,
    COALESCE(SUM(CASE WHEN po_tipo.tipo_costo = 'MATERIALES' THEN pod.monto_total ELSE 0 END), 0.00) AS costo_materiales,
    COALESCE(SUM(CASE WHEN po_tipo.tipo_costo = 'MANO_OBRA' THEN pod.monto_total ELSE 0 END), 0.00) AS costo_mano_obra
FROM planobra po
JOIN subproyecto sp ON po.id_subproyecto = sp.id
JOIN proyecto p ON sp.id_proyecto = p.id
JOIN eecc e ON po.id_eecc = e.id
LEFT JOIN orden_compra_po pod ON pod.itemplan = po.itemplan
LEFT JOIN catalogo_tipo_po po_tipo ON pod.id_tipo_po = po_tipo.id
WHERE po.itemplan_madre = :codigoMadre
GROUP BY po.itemplan, p.proyecto_desc, sp.subproyecto_desc, e.nombre_eecc, po.estado_plan
ORDER BY po.itemplan ASC;
```

---

## 7. Lógica de Servicio Spring Boot 3 y Transaccionalidad

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class ItemplanMadreEdicionService {

    private final ItemplanMadreRepository repository;
    private final ItemplanMadreLogRepository logRepository;
    private final S3Client s3Client;
    private final KafkaTemplate<String, Object> kafkaTemplate;

    @Value("${aws.s3.bucket-cartas}")
    private String bucketCartas;

    @Transactional(rollbackFor = Exception.class)
    public ItemplanMadreActualizadoResponseDTO actualizarItemplanMadre(
            String codigoMadre,
            ActualizarItemplanMadreRequestDTO request,
            MultipartFile cartaPdf,
            String usuario) {

        // 1. Verificar existencia del expediente madre
        ItemplanMadreEntity entity = repository.findByItemplanMadre(codigoMadre)
                .orElseThrow(() -> new EntityNotFoundException("El Itemplan Madre no existe: " + codigoMadre));

        // 2. Procesar reemplazo de carta PDF si fue suministrada (RN-FIJ-019)
        boolean seActualizoPdf = false;
        if (cartaPdf != null && !cartaPdf.isEmpty()) {
            validarArchivoPdf(cartaPdf);
            String keyS3 = String.format("cartas/%s/Carta_%s.pdf", codigoMadre, codigoMadre);
            subirArchivoS3(cartaPdf, keyS3);
            entity.setRutaCartaPdf(keyS3);
            entity.setNombreArchivoPdf(String.format("Carta_%s.pdf", codigoMadre));
            seActualizoPdf = true;
        }

        // 3. Mutar metadatos (fecha_recepcion permanece inmutable)
        entity.setNombreCliente(request.nombreCliente().trim());
        entity.setNumeroCarta(request.numeroCarta().trim());
        entity.setNombreMadre(request.nombreMadre().trim());
        entity.setCui(request.cui().trim());
        entity.setMonto(request.monto());
        entity.setPrioridad(request.prioridad().name());
        entity.setUsuarioActualizacion(usuario);
        entity.setFechaActualizacion(Instant.now());

        repository.save(entity);

        // 4. Registrar trazabilidad diferencial en auditoría (RN-FIJ-002)
        registrarAuditoria(codigoMadre, request, seActualizoPdf, usuario);

        // 5. Emitir evento de dominio en Kafka MSK
        publicarEventoActualizado(entity, seActualizoPdf, usuario);

        return new ItemplanMadreActualizadoResponseDTO(
                codigoMadre,
                "MSG-FIJ-666",
                "El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente.",
                entity.getNombreArchivoPdf(),
                seActualizoPdf,
                Instant.now()
        );
    }

    private void validarArchivoPdf(MultipartFile file) {
        if (!"application/pdf".equalsIgnoreCase(file.getContentType()) || file.getSize() > 41_943_040L) {
            throw new BusinessException("MSG-FIJ-664", "Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB");
        }
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Formulario Angular 18+ (Modales en /banIMadre)
    participant Gateway as AWS API Gateway
    participant Backend as ms-obras-publicas-fija
    participant DB as PostgreSQL Aurora Serverless v2
    participant S3 as Amazon S3 Bucket
    participant MSK as Apache Kafka (AWS MSK)

    %% Flujo 1: Edición de Metadatos y Reemplazo de Carta
    Note over Gestor,MSK: 1. Edición de Carta y Metadatos de Itemplan Madre
    Gestor->>UI: Clic en ícono de lápiz (icnEditarCarta)
    UI->>UI: Abre modal mdlEditarCartaMadre con lblFecRecepcion inmutable
    Gestor->>UI: Modifica CUI, Monto, Nombre y adjunta nuevo PDF
    Gestor->>UI: Clic en botón "Actualizar"
    UI->>Gateway: PUT /api/v1/obras-publicas/itemplan-madre/{codigoMadre} (Multipart)
    Gateway->>Gateway: Valida token JWT y scope fija:registro_itemplan_madre:edit
    Gateway->>Backend: Forward request con X-Correlation-ID
    Backend->>Backend: Valida CUI obligatorio (MSG-FIJ-665) y PDF <= 40 MB (MSG-FIJ-664)
    Backend->>S3: PutObject (Reemplazo de Carta_M-AA-MM-XXX.pdf)
    S3-->>Backend: S3 ETag confirmación
    Backend->>DB: UPDATE itemplan_madre & INSERT INTO itemplan_madre_log
    DB-->>Backend: Transacción confirmada
    Backend->>MSK: Publicar fija.obras-publicas.itemplan-madre-actualizado.v1
    Backend-->>Gateway: HTTP 200 OK (MSG-FIJ-666)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Cierra modal, emite toast verde MSG-FIJ-666 y refresca grilla

    %% Flujo 2: Inspección Jerárquica de Obras Hijas
    Note over Gestor,MSK: 2. Inspección Jerárquica de Obras Hijas (MO y Materiales)
    Gestor->>UI: Clic en ícono de organigrama (icnVerHijos)
    UI->>Gateway: GET /api/v1/obras-publicas/itemplan-madre/{codigoMadre}/hijos
    Gateway->>Backend: Forward request con scope fija:registro_itemplan_madre:read_children
    Backend->>DB: Consulta agregada planobra + costos PO (MO y Materiales)
    DB-->>Backend: Filas de obras hijas y sumatorias
    Backend-->>Gateway: HTTP 200 OK (ItemplanHijosConsolidadoResponseDTO)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Despliega modal mdlItemplanHijos con 7 columnas y totales acumulados
```

---

## 9. Health Checks y Observabilidad

### 9.1 Endpoint de Monitoreo
* **URL:** `GET /actuator/health`
* **Componentes:** `db` (Aurora PostgreSQL), `s3` (Bucket Cartas), `kafka` (AWS MSK).

```json
{
  "status": "UP",
  "components": {
    "db": { "status": "UP", "details": { "database": "PostgreSQL", "validationQuery": "isValid()" } },
    "s3": { "status": "UP", "details": { "bucket": "bucket-obras-publicas-cartas", "region": "us-east-1" } },
    "kafka": { "status": "UP", "details": { "clusterId": "msk-fija-prod-01" } }
  }
}
```

### 9.2 Métricas Micrometer
* `itemplan.madre.actualizados.total`: Contador de ediciones exitosas de expedientes.
* `itemplan.hijos.consulta.latency`: Latencia de la consulta agregada de obras hijas y costos.

---

## 10. Consideraciones CoE Aplicables

* **Gobierno API:** Endpoint `PUT` estructurado bajo convención OpenAPI REST multipart. Manejo centralizado de excepciones con `@RestControllerAdvice` y RFC 7807 (`ProblemDetail`).
* **CoE Seguridad & SoD:** Segregación rigurosa excluyendo perfiles de contratas colaboradoras mediante `@PreAuthorize`.
* **CoE Observabilidad:** Trazabilidad E2E con `X-Correlation-ID` propagado desde API Gateway hacia logs y eventos Kafka.
* **CoE FinOps:** Cómputo optimizado de agregaciones de órdenes de compra (MO y Materiales) indexando `planobra(itemplan_madre)` y `orden_compra_po(itemplan)`.

---

## 11. Quality Gates Técnicos y Matriz DoR / DoD

### 11.1 Criterios DoR (Definition of Ready)
- [x] Contratos OpenAPI para `PUT` (Multipart) y `GET` (Obras Hijas) documentados con Jakarta validation.
- [x] Query SQL optimizada con agrupaciones de costos de MO y Materiales.
- [x] Evento Kafka formalizado en Schema Registry.
- [x] 7 Escenarios BDD Gherkin automatizables en QA.

### 11.2 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio, servicio y validador con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 7 escenarios BDD en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Verificación de reemplazo en bucket S3 y publicación en Kafka MSK.
- [ ] Certificación en ambiente de Staging por el Gestor TDP.
