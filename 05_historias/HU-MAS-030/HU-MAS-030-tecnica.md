---
id: HU-MAS-030
title: "Especificación Técnica: Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-030 -- Especificación Técnica: Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Ingenieros DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio de consulta detallada para la auditoría técnica y presupuestaria en ventana modal de solicitudes de Orden de Compra OPEX en Más Despliegue. Consolida de forma atómica y en tiempo real desde la réplica de base de datos de **Amazon Aurora PostgreSQL** la información de dos subsistemas:
1. Metadatos de la obra y su combinatoria contable cuatridimensional (`Línea OPEX`, `CECO`, `Cuenta Contable` y `Área Funcional`) requerida por la norma financiera corporativa (`RN-MAS-024`).
2. Desglose analítico de las partidas de mano de obra de transporte vinculadas al Itemplan (`ptr_transporte_detalle` / `ptr_x_actividades_x_zonal`), incluyendo baremos oficiales, precios unitarios pactados, volúmenes ejecutados y subtotales monetarios.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(MatDialog mdlDetalleSolicitudOpex)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Read-Only / Parallel Virtual Threads| AuroraReplica[("Amazon Aurora PostgreSQL 15+<br>(Read Replica Cluster)")]
    AuroraReplica -->|Fetch Obra & Combinatoria Contable| MS
    AuroraReplica -->|Fetch Partidas Baremo & POs| MS
    MS -->|Audit Event Insert| AuditTable[("log_auditoria_consultas<br>(RN-GLO-001)")]
    MS -->|DetalleSolicitudOcOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Angular Material 18 | Componente modal maximizable (`MatDialog`), navegación por pestañas (`MatTabGroup`) y grilla de datos (`MatTable`). |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial con Virtual Threads (`Loom`) para concurrencia de lectura sin bloqueo de plataforma. |
| **Persistencia / Consultas** | Spring Data JPA + Hibernate 6.5 / JDBC Template | Proyecciones optimizadas de solo lectura (`@Transactional(readOnly = true)`) sobre réplicas Aurora PostgreSQL. |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ | Índices sobre `(itemplan, codigo_solicitud)` para latencias de consulta $< 25\text{ ms}$. |
| **Seguridad** | Spring Security 6.3 + OAuth2 Resource Server | Validación de tokens JWT y evaluación de scopes corporativos. |
| **Auditoría Transaccional** | Amazon Aurora PostgreSQL (`log_auditoria_consultas`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de aperturas de auditoría. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:read`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Despliegue Móvil.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra y Certificación.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`

### 2.2 Directivas de Seguridad en Backend
```java
@RestController
@RequestMapping("/api/v1/mas-despliegue/orden-compra/opex/solicitud")
@RequiredArgsConstructor
@Validated
public class DetalleSolicitudOcOpexController {

    private final DetalleSolicitudOcOpexService detalleService;

    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:read')")
    @GetMapping(value = "/{codigoSolicitud}/detalle", produces = MediaType.APPLICATION_JSON_VALUE)
    public ResponseEntity<DetalleSolicitudOcOpexResponseDto> obtenerDetalleSolicitud(
            @AuthenticationPrincipal Jwt jwt,
            @PathVariable("codigoSolicitud") @Pattern(regexp = "^20\\d{2}-\\d{2}-\\d{5}$") String codigoSolicitud,
            HttpServletRequest request) {
        
        String username = jwt.getClaimAsString("preferred_username");
        String clientIp = request.getRemoteAddr();

        return ResponseEntity.ok(detalleService.obtenerDetalleSolicitud(codigoSolicitud, username, clientIp));
    }
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos (Lectura)** | `db.readReplica` | Liveness / Readiness | Conexión activa a réplica Aurora PostgreSQL ($< 30\text{ ms}$). | Conmutación temporal hacia réplica secundaria o master. |
| **Pool de Conexiones HikariCP** | `hikaricp.readPool` | Readiness | Conexiones inactivas disponibles $> 15\%$. | Alerta CloudWatch y escalado horizontal de contenedores. |
| **Tiempo de Respuesta I/O** | `http.server.requests` | Performance | Latencia P95 $< 100\text{ ms}$ en endpoint de detalle. | Alerta en Datadog / CloudWatch y optimización de índices. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Código de Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "Hoja de Gestión o Solicitud no válida."`
* **Solicitud Huérfana sin Obra Itemplan Asociada:**  
  `{ValidadorIntegridad}: code--> 500:message-> "Error interno: la solicitud no cuenta con Itemplan asociado."`
* **Acceso No Autorizado por Carencia de Scope:**  
  `{FiltroSeguridadOAuth2}: code--> 403:message-> "No cuenta con el scope mas_despliegue:orden_compra_opex:read."`
* **Error de Conectividad con la Base de Datos:**  
  `{PoolConexionesAurora}: code--> 500:message-> "Ocurrió un error al consultar el detalle de la solicitud. Intente nuevamente."`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Detalle y Auditoría de Solicitudes de OC OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para la consulta en ventana modal de metadatos de obra, combinatoria contable OPEX y partidas de mano de obra de transporte.
paths:
  /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/detalle:
    get:
      summary: Obtiene el detalle de obra, combinatoria contable y partidas PO de una solicitud OPEX
      operationId: obtenerDetalleSolicitud
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_opex:read"]
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código correlativo unívoco de la solicitud
          schema:
            type: string
            pattern: '^20\d{2}-\d{2}-\d{5}$'
            example: "2026-03-00045"
      responses:
        '200':
          description: Detalle consolidado de obra y desglose de partidas de PO
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DetalleSolicitudOcOpexResponseDto'
        '400':
          description: Formato de código de solicitud no válido
        '403':
          description: Acceso no autorizado por falta de scope o permisos RBAC
        '404':
          description: Solicitud no encontrada (MSG-MAS-OPE-002)
        '500':
          description: Error interno o solicitud sin Itemplan asociado (MSG-MAS-ADM-007)

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_opex:read: Permiso para consultar solicitudes de OC OPEX en Más Despliegue
  schemas:
    DetalleSolicitudOcOpexResponseDto:
      type: object
      required:
        - detalleObra
        - partidasPo
      properties:
        detalleObra:
          $ref: '#/components/schemas/DetalleObraOpexDto'
        partidasPo:
          type: array
          items:
            $ref: '#/components/schemas/PartidaPoOpexDto'

    DetalleObraOpexDto:
      type: object
      required:
        - itemplan
        - nombreObra
        - subproyecto
        - zonal
        - contratista
        - lineaOpex
        - ceco
        - cuentaContable
        - areaFuncional
        - importeTotal
      properties:
        itemplan:
          type: string
          example: "26-4220000002"
        nombreObra:
          type: string
          example: "AMPLIACION NODO 5G SAN ISIDRO"
        subproyecto:
          type: string
          example: "AMPLIACION 5G"
        zonal:
          type: string
          example: "LIMA"
        contratista:
          type: string
          example: "COBRA PERU S.A."
        contratoPadre:
          type: string
          nullable: true
          example: "CT-2024-0012"
        lineaOpex:
          type: string
          example: "LINEA MOVIL CORE 2026"
        ceco:
          type: string
          example: "PE10203040"
        cuentaContable:
          type: string
          example: "63210001"
        areaFuncional:
          type: string
          example: "AF_TRANSPORTE"
        importeTotal:
          type: number
          format: double
          example: 14500.00

    PartidaPoOpexDto:
      type: object
      required:
        - codigoPo
        - codigoPartida
        - descripcionPartida
        - baremo
        - precioUnitario
        - cantidadInicial
        - cantidadFinal
        - subtotal
      properties:
        codigoPo:
          type: string
          example: "PO-2026-TR-001"
        codigoPartida:
          type: string
          example: "MO-TR-0044"
        descripcionPartida:
          type: string
          example: "Tendido de Fibra Óptica Autosoportada 24 FO"
        baremo:
          type: number
          format: double
          example: 1.25
        precioUnitario:
          type: number
          format: double
          example: 120.00
        cantidadInicial:
          type: number
          format: double
          example: 100.00
        cantidadFinal:
          type: number
          format: double
          example: 115.00
        subtotal:
          type: number
          format: double
          example: 13800.00
```

---

## 6. Modelado de Datos y Consultas SQL (Amazon Aurora PostgreSQL)

```sql
-- Consultas Relacionales de Solo Lectura para el Modal de Detalle OPEX

-- 1. Consulta de Metadatos de Obra y Combinatoria Contable OPEX (RN-MAS-024)
SELECT 
    po.itemplan,
    po.nombre_obra,
    sp.nombre_subproyecto AS subproyecto,
    zo.nombre_zonal AS zonal,
    ec.razon_social AS contratista,
    po.contrato_padre,
    clo.nombre_linea_opex AS linea_opex,
    soc.ceco,
    soc.cuenta_contable,
    soc.area_funcional,
    soc.monto_solicitud AS importe_total
FROM itemplan_solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
JOIN zonal zo ON po.id_zonal = zo.id_zonal
JOIN empresa_colaboradora ec ON po.id_empresa_colaboradora = ec.id_empresa_colaboradora
LEFT JOIN config_linea_opex clo ON soc.id_linea_opex = clo.id_linea_opex
WHERE soc.codigo_solicitud = :codigo_solicitud
  AND soc.tipo_presupuesto = 'OPEX';

-- 2. Consulta de Partidas de Mano de Obra de Transporte y Baremos (RN-MAS-003)
SELECT 
    ptd.ptr AS codigo_po,
    pb.codigo_partida,
    pb.descripcion_partida,
    pb.baremo,
    ptd.precio AS precio_unitario,
    ptd.cantidad_inicial,
    ptd.cantidad_final,
    (ptd.precio * ptd.cantidad_final) AS subtotal
FROM ptr_transporte_detalle ptd
JOIN partidas_baremo pb ON ptd.id_partida = pb.id_partida
JOIN planobra po ON ptd.itemplan = po.itemplan
JOIN itemplan_solicitud_orden_compra soc ON po.itemplan = soc.itemplan
WHERE soc.codigo_solicitud = :codigo_solicitud
ORDER BY ptd.ptr ASC, pb.codigo_partida ASC;

-- 3. Registro inmutable de auditoría transaccional de lectura (RN-GLO-001)
INSERT INTO log_auditoria_consultas (
    id_log_consulta,
    modulo,
    criterios_filtro,
    usuario_consulta,
    ip_origen,
    fecha_consulta
) VALUES (
    gen_random_uuid(),
    'MODAL_DETALLE_OC_OPEX',
    json_build_object('codigoSolicitud', :codigo_solicitud)::jsonb,
    :usuario_ejecutor,
    :ip_origen,
    NOW()
);
```

---

## 7. Arquitectura de Implementación del Servicio Backend

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class DetalleSolicitudOcOpexServiceImpl implements DetalleSolicitudOcOpexService {

    private final SolicitudOcOpexRepository opexRepository;
    private final PartidaTransporteRepository partidaRepository;
    private final AuditoriaConsultasRepository auditoriaRepository;

    @Override
    @Transactional(readOnly = true)
    public DetalleSolicitudOcOpexResponseDto obtenerDetalleSolicitud(
            String codigoSolicitud, String username, String clientIp) {

        // 1. Obtener metadatos de obra y combinatoria contable OPEX
        SolicitudOcOpexEntity solicitud = opexRepository.findByCodigoSolicitudAndTipoPresupuesto(codigoSolicitud, "OPEX")
                .orElseThrow(() -> new SolicitudNotFoundException("Hoja de Gestión o Solicitud no válida: " + codigoSolicitud));

        PlanobraEntity obra = solicitud.getPlanobra();
        if (obra == null) {
            throw new SolicitudSinObraException("Error interno: la solicitud no cuenta con Itemplan asociado.");
        }

        DetalleObraOpexDto detalleObra = DetalleObraOpexDto.builder()
                .itemplan(obra.getItemplan())
                .nombreObra(obra.getNombreObra())
                .subproyecto(obra.getSubproyecto().getNombre())
                .zonal(obra.getZonal().getNombre())
                .contratista(obra.getEmpresaColaboradora().getRazonSocial())
                .contratoPadre(obra.getContratoPadre())
                .lineaOpex(solicitud.getLineaOpex() != null ? solicitud.getLineaOpex().getNombre() : "NO ASIGNADA")
                .ceco(solicitud.getCeco())
                .cuentaContable(solicitud.getCuentaContable())
                .areaFuncional(solicitud.getAreaFuncional())
                .importeTotal(solicitud.getMontoSolicitud())
                .build();

        // 2. Obtener desglose de partidas de PO de mano de obra
        List<PartidaTransporteEntity> partidas = partidaRepository.buscarPartidasPorItemplan(obra.getItemplan());

        List<PartidaPoOpexDto> partidasDto = partidas.stream().map(p -> PartidaPoOpexDto.builder()
                .codigoPo(p.getPtr())
                .codigoPartida(p.getPartidaBaremo().getCodigoPartida())
                .descripcionPartida(p.getPartidaBaremo().getDescripcion())
                .baremo(p.getPartidaBaremo().getBaremo())
                .precioUnitario(p.getPrecio())
                .cantidadInicial(p.getCantidadInicial())
                .cantidadFinal(p.getCantidadFinal())
                .subtotal(p.getPrecio().multiply(BigDecimal.valueOf(p.getCantidadFinal())))
                .build()
        ).collect(Collectors.toList());

        // 3. Registrar auditoría transaccional de consulta (RN-GLO-001)
        auditoriaRepository.registrarConsulta("MODAL_DETALLE_OC_OPEX", codigoSolicitud, username, clientIp);

        return DetalleSolicitudOcOpexResponseDto.builder()
                .detalleObra(detalleObra)
                .partidasPo(partidasDto)
                .build();
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor / Admin OC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Replica)

    Note over Usuario,DB: Fase 1: Petición de Detalle Modal y Validación de Seguridad
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/opex/solicitud/{id}/detalle (JWT)
    APIGW->>MS: Forward request con claims validados (Scope read)
    MS->>DB: Consultar metadatos de obra y combinatoria contable OPEX (RN-MAS-024)
    alt Solicitud no encontrada
        DB-->>MS: Fila no encontrada
        MS-->>APIGW: 404 Not Found (MSG-MAS-OPE-002)
        APIGW-->>Usuario: 404 Alerta "Hoja de Gestión o Solicitud no válida."
    else Solicitud Encontrada
        DB-->>MS: Registro maestro de obra y combinatoria contable
        MS->>DB: Consultar partidas de mano de obra de transporte vinculadas al Itemplan
        DB-->>MS: Lista de partidas valorizadas (Baremos, cantidades y precios)
        MS->>DB: INSERT INTO log_auditoria_consultas (RN-GLO-001)
        MS-->>APIGW: 200 OK DetalleSolicitudOcOpexResponseDto
        APIGW-->>Usuario: Renderizar mdlDetalleSolicitudOpex con pestañas tabDetalleObra y tabDetallePO
    end
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Apertura Conforme y Auditoría de Obra y Combinatoria OPEX (Happy Path)** | `DetalleSolicitudOcOpexServiceImpl` | `findByCodigoSolicitudAndTipoPresupuesto` | Retorna objeto `detalleObra` con HTTP 200 conteniendo Línea OPEX, CECO, Cuenta y AF (`RN-MAS-024`). |
| **E2: Inspección de Partidas de Transporte en Segunda Pestaña** | `DetalleSolicitudOcOpexServiceImpl` | `buscarPartidasPorItemplan` | Retorna lista `partidasPo` con baremos, precios y cantidades cotizadas vs finales. |
| **E3: Bloqueo por Identificador de Solicitud Inválido** | `DetalleSolicitudOcOpexController` | Captura de `SolicitudNotFoundException` | Respuesta HTTP 404 Not Found con mensaje literal `MSG-MAS-OPE-002`. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.opex.detalle.consultas.count` (Tag: `resultado=[EXITO|NOT_FOUND|ERROR]`).
  * `mas_despliegue.oc.opex.detalle.duracion.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T18:55:00.120Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.DetalleSolicitudOcOpexServiceImpl",
    "message": "Detalle de solicitud OPEX consultado exitosamente",
    "traceId": "8e12a43018a14de8b1e4599a0e0e4321",
    "spanId": "00b456aa0ca981d2",
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "26-4220000002",
    "partidasRetornadas": 8,
    "usuario": "GESTOR_DESPLIEGUE_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Formato de solicitud no válido."` | El parámetro `codigoSolicitud` no cumple con la expresión regular `^20\d{2}-\d{2}-\d{5}$`. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_opex:read."` | El usuario carece del scope OAuth2 o perfil RBAC necesario. |
| **404 Not Found** | `SolicitudNotFoundException` | `"Hoja de Gestión o Solicitud no válida."` | El código de solicitud no existe en la base de datos de Más Despliegue (`MSG-MAS-OPE-002`). |
| **500 Internal Server Error** | `SolicitudSinObraException` | `"Error interno: la solicitud no cuenta con Itemplan asociado."` | La solicitud huérfana carece de referencia válida hacia `planobra` (`MSG-MAS-ADM-007`). |

