---
id: HU-MAS-029
title: "Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-029 -- Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Ingenieros DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio de consulta, filtrado multicriterio y auditoría de solicitudes de Orden de Compra operativas (**OPEX**) en Más Despliegue. Ejecuta consultas paginadas optimizadas sobre réplicas de lectura de **Amazon Aurora PostgreSQL**, ensamblando dinámicamente los datos de las obras (`planobra`), la solicitud de compra (`itemplan_solicitud_orden_compra`) y la combinatoria financiera cuatridimensional (`Línea OPEX`, `CECO`, `Cuenta Contable`, `Área Funcional`) requerida por la normativa contable corporativa (`RN-MAS-024`). Adicionalmente, el microservicio implementa filtros de autorización a nivel de atributos (**ABAC**) mediante el claim de token JWT `custom:b2b_access`, asegurando el cumplimiento estricto de la política de aislamiento de promotores B2B (`RN-GLO-003`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Forms / MatTable)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|ABAC Evaluation custom:b2b_access| SecurityFilter["Spring Security Filter Chain<br>(JwtAuthenticationConverter)"]
    SecurityFilter -->|JPA Specification / Dynamic Predicates| AuroraReplica[("Amazon Aurora PostgreSQL 15+<br>(Read Replica Cluster)")]
    MS -->|Audit Event / Log Insertion| AuditTable[("log_auditoria_consultas<br>(RN-GLO-001)")]
    MS -->|Paginated Response JSON| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Arquitectura reactiva (RxJS / Signals), tabla virtual paginada (`MatTable`) y formulario reactivo (`FormGroup`). |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo con soporte para Virtual Threads (`Project Loom`) en operaciones de I/O de base de datos. |
| **Persistencia / Consultas** | Spring Data JPA + Hibernate 6.5 / Criteria API | Construcción dinámica de predicados relacionales (Specification Pattern) inyectando restricciones de seguridad ABAC. |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ | Instancia de solo lectura (`Read Replica`) con índices compuestos para optimizar tiempos de respuesta ($< 50\text{ ms}$). |
| **Control de Acceso** | Spring Security 6.3 + OAuth2 Resource Server | Validación criptográfica de tokens RSA-256 emitidos por el proveedor de identidad de Telefónica. |
| **Auditoría Transaccional** | Amazon Aurora PostgreSQL (`log_auditoria_consultas`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de consultas y accesos a datos financieros. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:read`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue Móvil.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra y Certificación.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:b2b_access in ["ALL_EXCEPT_B2B", "ONLY_B2B", "UNRESTRICTED"]` (`RN-GLO-003`)

### 2.2 Directivas de Seguridad en Backend
```java
@RestController
@RequestMapping("/api/v1/mas-despliegue/orden-compra/opex")
@RequiredArgsConstructor
@Validated
public class SolicitudOcOpexConsultaController {

    private final SolicitudOcOpexConsultaService consultaService;

    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:read')")
    @PostMapping(value = "/consultar", produces = MediaType.APPLICATION_JSON_VALUE)
    public ResponseEntity<Page<SolicitudOcOpexResponseDto>> consultarSolicitudes(
            @AuthenticationPrincipal Jwt jwt,
            @RequestBody @Valid ConsultaOcOpexRequestDto requestDto,
            @PageableDefault(size = 20, sort = "fechaCreacion", direction = Sort.Direction.DESC) Pageable pageable,
            HttpServletRequest request) {
        
        String b2bAccess = jwt.getClaimAsString("custom:b2b_access");
        String username = jwt.getClaimAsString("preferred_username");
        String clientIp = request.getRemoteAddr();

        return ResponseEntity.ok(consultaService.consultarSolicitudesOpex(requestDto, b2bAccess, username, clientIp, pageable));
    }
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos (Lectura)** | `db.readReplica` | Liveness / Readiness | Conexión activa a réplica Aurora PostgreSQL ($< 30\text{ ms}$). | Conmutación temporal hacia réplica secundaria o master. |
| **Pool de Conexiones HikariCP** | `hikaricp.readPool` | Readiness | Disponibilidad de conexiones inactivas $> 15\%$. | Alerta CloudWatch y auto-escalado horizontal de tareas ECS. |
| **Validación de Claims Token** | `security.jwtValidator` | Readiness | Clave pública del IdP accesible y en caché local. | Alerta crítica de seguridad y rechazo preventivo con HTTP 401. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Carencia de Scope Requerido en Token JWT:**  
  `{FiltroSeguridadOAuth2}: code--> 403:message-> "No cuenta con el scope mas_despliegue:orden_compra_opex:read."`
* **Expiración de Sesión de Usuario:**  
  `{ValidadorTokenJwt}: code--> 401:message-> "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."`
* **Parámetros de Filtrado Inválidos:**  
  `{ManejadorExcepcionesGlobal}: code--> 400:message-> "Los parámetros de búsqueda ingresados contienen formatos no permitidos."`
* **Búsqueda sin Registros Coincidentes:**  
  `{ServicioConsultaOpex}: code--> 200:content-> [] (Page vacía):message-> "No se encontraron solicitudes de Orden de Compra para los criterios ingresados."`
* **Error de Conectividad con la Base de Datos:**  
  `{PoolConexionesAurora}: code--> 500:message-> "Ocurrió un error al consultar las solicitudes de Orden de Compra. Intente nuevamente."`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Consulta y Supervisión de Solicitudes de OC OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para la consulta multicriterio, auditoría de imputación contable y gobernanza B2B de órdenes de compra de gasto corriente.
paths:
  /api/v1/mas-despliegue/orden-compra/opex/consultar:
    post:
      summary: Consulta paginada y filtrada de solicitudes de OC OPEX
      operationId: consultarSolicitudesOpex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_opex:read"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConsultaOcOpexRequestDto'
      parameters:
        - name: page
          in: query
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          required: false
          schema:
            type: integer
            default: 20
        - name: sort
          in: query
          required: false
          schema:
            type: string
            default: "fechaCreacion,desc"
      responses:
        '200':
          description: Resultado paginado de solicitudes OPEX con combinatoria contable
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageSolicitudOcOpexResponseDto'
        '400':
          description: Parámetros de consulta con formato incorrecto
        '401':
          description: Token de autenticación expirado o inválido (MSG-MAS-OPE-001)
        '403':
          description: Acceso no autorizado por falta de scope o permisos ABAC
        '500':
          description: Error interno del servidor en la réplica de base de datos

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
    ConsultaOcOpexRequestDto:
      type: object
      properties:
        estado:
          type: integer
          description: ID del estado de la solicitud (1: PENDIENTE, 2: ATENDIDO, 3: CANCELADO, 4: EN ESPERA EDICIÓN, 5: EN ESPERA ACTA)
          example: 1
        idPromotores:
          type: array
          items:
            type: integer
          description: Lista de IDs de promotores seleccionados
          example: [2, 5]
        idGerencia:
          type: integer
          description: ID de la gerencia responsable
          example: 3
        codigoSolicitud:
          type: string
          pattern: '^20\d{2}-\d{2}-\d{5}$'
          description: Código correlativo de la solicitud
          example: "2026-03-00045"
        itemplan:
          type: string
          pattern: '^\d{2}-\d{8,12}$'
          description: Código de obra Itemplan
          example: "26-4220000002"

    PageSolicitudOcOpexResponseDto:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SolicitudOcOpexResponseDto'
        totalElements:
          type: integer
          example: 45
        totalPages:
          type: integer
          example: 3
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 20

    SolicitudOcOpexResponseDto:
      type: object
      required:
        - idSolicitud
        - codigoSolicitud
        - fechaCreacion
        - itemplan
        - tipoTransaccion
        - idEstado
        - estadoDescripcion
        - nombreGerencia
        - nombrePromotor
        - proyecto
        - subproyecto
        - contratista
        - montoManoObra
        - lineaOpex
        - ceco
        - cuentaContable
        - areaFuncional
      properties:
        idSolicitud:
          type: integer
          example: 1045
        codigoSolicitud:
          type: string
          example: "2026-03-00045"
        fechaCreacion:
          type: string
          format: date-time
          example: "2026-11-10T09:15:00Z"
        itemplan:
          type: string
          example: "26-4220000002"
        tipoTransaccion:
          type: string
          enum: [CREACION_OC, EDICION_OC, CERTIFICACION_OC, ANULACION_POS_OC]
          example: "CREACION_OC"
        idEstado:
          type: integer
          example: 1
        estadoDescripcion:
          type: string
          example: "PENDIENTE"
        nombreGerencia:
          type: string
          example: "GERENCIA DESPLIEGUE MOVIL"
        nombrePromotor:
          type: string
          example: "PROMOTOR LIMA CENTRO"
        proyecto:
          type: string
          example: "TRANSPORTE MOVIL"
        subproyecto:
          type: string
          example: "AMPLIACION 5G"
        contratista:
          type: string
          example: "COBRA PERU S.A."
        cestaSap:
          type: string
          example: "CES-889123"
        ordenCompra:
          type: string
          example: "4500982341"
        montoManoObra:
          type: number
          format: double
          example: 14500.00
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
        codigoCertificacion:
          type: string
          nullable: true
          example: null
        gestor:
          type: string
          example: "JUAN PEREZ"
        usuarioValidador:
          type: string
          nullable: true
          example: null
        fechaValidacion:
          type: string
          format: date-time
          nullable: true
          example: null
```

---

## 6. Modelado de Datos y Consultas SQL (Amazon Aurora PostgreSQL)

```sql
-- Consultas y Definición de Tablas para Bandeja de Solicitudes de OC OPEX

-- 1. Tabla de Solicitudes de Orden de Compra OPEX en Más Despliegue
CREATE TABLE IF NOT EXISTS itemplan_solicitud_orden_compra (
    id_solicitud SERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(20) NOT NULL UNIQUE,
    itemplan VARCHAR(20) NOT NULL REFERENCES planobra(itemplan),
    tipo_solicitud INT NOT NULL CHECK (tipo_solicitud IN (1, 2, 3, 4)), -- 1: Creación, 2: Edición, 3: Certificación, 4: Anulación
    id_estado INT NOT NULL DEFAULT 1 CHECK (id_estado IN (1, 2, 3, 4, 5)), -- 1: Pendiente, 2: Atendido, 3: Cancelado, 4: En Espera Edición, 5: En Espera Acta
    tipo_presupuesto VARCHAR(10) NOT NULL DEFAULT 'OPEX' CHECK (tipo_presupuesto IN ('CAPEX', 'OPEX')),
    cesta_sap VARCHAR(30),
    orden_compra VARCHAR(30),
    posicion_oc VARCHAR(10),
    monto_solicitud NUMERIC(14, 2) NOT NULL,
    codigo_certificacion VARCHAR(50),
    id_linea_opex INT REFERENCES config_linea_opex(id_linea_opex),
    ceco VARCHAR(20) NOT NULL,
    cuenta_contable VARCHAR(20) NOT NULL,
    area_funcional VARCHAR(20) NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    usuario_validador VARCHAR(50),
    fecha_validacion TIMESTAMP WITH TIME ZONE,
    comentario_rechazo TEXT
);

CREATE INDEX IF NOT EXISTS idx_sol_oc_opex_busqueda 
    ON itemplan_solicitud_orden_compra (tipo_presupuesto, id_estado, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_sol_oc_opex_itemplan 
    ON itemplan_solicitud_orden_compra (itemplan);

-- 2. Consulta Relacional Optimizada para la Grilla OPEX
SELECT 
    soc.id_solicitud,
    soc.codigo_solicitud,
    soc.fecha_registro AS fecha_creacion,
    soc.itemplan,
    CASE soc.tipo_solicitud
        WHEN 1 THEN 'CREACION_OC'
        WHEN 2 THEN 'EDICION_OC'
        WHEN 3 THEN 'CERTIFICACION_OC'
        WHEN 4 THEN 'ANULACION_POS_OC'
    END AS tipo_transaccion,
    soc.id_estado,
    eso.descripcion_estado AS estado_descripcion,
    ger.nombre_gerencia,
    pro.nombre_promotor,
    pro.es_b2b AS promotor_b2b,
    py.nombre_proyecto AS proyecto,
    sp.nombre_subproyecto AS subproyecto,
    ec.razon_social AS contratista,
    soc.cesta_sap,
    soc.orden_compra,
    soc.monto_solicitud AS monto_mano_obra,
    clo.nombre_linea_opex AS linea_opex,
    soc.ceco,
    soc.cuenta_contable,
    soc.area_funcional,
    soc.codigo_certificacion,
    po.usuario_gestor AS gestor,
    soc.usuario_validador,
    soc.fecha_validacion
FROM itemplan_solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
JOIN proyecto py ON sp.id_proyecto = py.id_proyecto
JOIN empresa_colaboradora ec ON po.id_empresa_colaboradora = ec.id_empresa_colaboradora
JOIN promotor pro ON po.id_promotor = pro.id_promotor
LEFT JOIN gerencia ger ON po.id_gerencia = ger.id_gerencia
LEFT JOIN estado_solicitud_oc eso ON soc.id_estado = eso.id_estado
LEFT JOIN config_linea_opex clo ON soc.id_linea_opex = clo.id_linea_opex
WHERE soc.tipo_presupuesto = 'OPEX'
  AND (:id_estado IS NULL OR soc.id_estado = :id_estado)
  AND (:id_gerencia IS NULL OR po.id_gerencia = :id_gerencia)
  AND (:codigo_solicitud IS NULL OR soc.codigo_solicitud = :codigo_solicitud)
  AND (:itemplan IS NULL OR soc.itemplan = :itemplan)
  -- Inyección de Gobernanza B2B (RN-GLO-003):
  AND (
      (:b2b_access = 'UNRESTRICTED') OR
      (:b2b_access = 'ONLY_B2B' AND pro.es_b2b = TRUE) OR
      (:b2b_access = 'ALL_EXCEPT_B2B' AND pro.es_b2b = FALSE)
  )
ORDER BY soc.fecha_registro DESC
LIMIT :limit OFFSET :offset;

-- 3. Registro inmutable de auditoría de consultas y accesos a datos financieros (RN-GLO-001)
INSERT INTO log_auditoria_consultas (
    id_log_consulta,
    modulo,
    criterios_filtro,
    usuario_consulta,
    ip_origen,
    fecha_consulta
) VALUES (
    gen_random_uuid(),
    'BANDEJA_OC_OPEX',
    :filtros_json::jsonb,
    :usuario_ejecutor,
    :ip_origen,
    NOW()
);
```

---

## 7. Arquitectura de Implementación del Servicio Backend (Specification Pattern)

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class SolicitudOcOpexConsultaServiceImpl implements SolicitudOcOpexConsultaService {

    private final SolicitudOcOpexRepository opexRepository;
    private final AuditoriaConsultasRepository auditoriaRepository;

    @Override
    @Transactional(readOnly = true)
    public Page<SolicitudOcOpexResponseDto> consultarSolicitudesOpex(
            ConsultaOcOpexRequestDto filtros,
            String b2bAccess,
            String username,
            String clientIp,
            Pageable pageable) {

        // 1. Construcción dinámica de especificación con predicados JPA
        Specification<SolicitudOcOpexEntity> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            // Modalidad presupuestal fija OPEX
            predicates.add(cb.equal(root.get("tipoPresupuesto"), "OPEX"));

            if (filtros.getEstado() != null) {
                predicates.add(cb.equal(root.get("idEstado"), filtros.getEstado()));
            }

            if (StringUtils.hasText(filtros.getCodigoSolicitud())) {
                predicates.add(cb.equal(root.get("codigoSolicitud"), filtros.getCodigoSolicitud().trim()));
            }

            if (StringUtils.hasText(filtros.getItemplan())) {
                predicates.add(cb.equal(root.get("itemplan"), filtros.getItemplan().trim()));
            }

            // Gobernanza de Acceso B2B (RN-GLO-003)
            Join<Object, Object> joinPlanobra = root.join("planobra");
            Join<Object, Object> joinPromotor = joinPlanobra.join("promotor");

            if ("ONLY_B2B".equalsIgnoreCase(b2bAccess)) {
                predicates.add(cb.isTrue(joinPromotor.get("esB2b")));
            } else if ("ALL_EXCEPT_B2B".equalsIgnoreCase(b2bAccess)) {
                predicates.add(cb.isFalse(joinPromotor.get("esB2b")));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };

        // 2. Ejecución paginada sobre réplica Aurora
        Page<SolicitudOcOpexEntity> entidades = opexRepository.findAll(spec, pageable);

        // 3. Registro inmutable de auditoría transaccional (RN-GLO-001)
        auditoriaRepository.registrarConsulta("BANDEJA_OC_OPEX", filtros.toJsonString(), username, clientIp);

        // 4. Mapeo a DTO enriquecido con las 4 dimensiones contables (RN-MAS-024)
        return entidades.map(this::mapearADto);
    }

    private SolicitudOcOpexResponseDto mapearADto(SolicitudOcOpexEntity entity) {
        return SolicitudOcOpexResponseDto.builder()
                .idSolicitud(entity.getIdSolicitud())
                .codigoSolicitud(entity.getCodigoSolicitud())
                .fechaCreacion(entity.getFechaRegistro())
                .itemplan(entity.getItemplan())
                .tipoTransaccion(entity.getTipoSolicitud().name())
                .idEstado(entity.getIdEstado())
                .estadoDescripcion(entity.getEstado().getDescripcion())
                .nombreGerencia(entity.getPlanobra().getGerencia().getNombre())
                .nombrePromotor(entity.getPlanobra().getPromotor().getNombre())
                .proyecto(entity.getPlanobra().getSubproyecto().getProyecto().getNombre())
                .subproyecto(entity.getPlanobra().getSubproyecto().getNombre())
                .contratista(entity.getPlanobra().getEmpresaColaboradora().getRazonSocial())
                .cestaSap(entity.getCestaSap())
                .ordenCompra(entity.getOrdenCompra())
                .montoManoObra(entity.getMontoSolicitud())
                .lineaOpex(entity.getLineaOpex() != null ? entity.getLineaOpex().getNombre() : "NO ASIGNADA")
                .ceco(entity.getCeco())
                .cuentaContable(entity.getCuentaContable())
                .areaFuncional(entity.getAreaFuncional())
                .codigoCertificacion(entity.getCodigoCertificacion())
                .gestor(entity.getPlanobra().getUsuarioGestor())
                .usuarioValidador(entity.getUsuarioValidador())
                .fechaValidacion(entity.getFechaValidacion())
                .build();
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor / Admin OC / GETEC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant Auth as Validador OAuth2 / ABAC
    participant DB as Aurora PostgreSQL (Replica)

    Note over Usuario,DB: Fase 1: Carga de Consola y Evaluación de Gobernanza B2B (RN-GLO-003)
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/opex/catalogos (JWT)
    APIGW->>MS: Forward request con claims de seguridad
    MS->>Auth: Validar Scope mas_despliegue:orden_compra_opex:read y claim custom:b2b_access
    Auth-->>MS: Perfil evaluado (ej. ONLY_B2B / ALL_EXCEPT_B2B)
    MS->>DB: Consultar catálogo de promotores filtrando según regla B2B
    DB-->>MS: Lista de promotores autorizados
    MS-->>APIGW: 200 OK con estados, gerencias y promotores
    APIGW-->>Usuario: Renderizar interfaz con cboPromotores configurado

    Note over Usuario,DB: Fase 2: Consulta Paginada con Combinatoria Contable (RN-MAS-024)
    Usuario->>APIGW: POST /api/v1/mas-despliegue/orden-compra/opex/consultar (Filtros JSON)
    APIGW->>MS: Validar scope mas_despliegue:orden_compra_opex:read
    MS->>DB: SELECT solicitudes con JOIN a planobra, subproyecto y combinatoria contable OPEX
    DB-->>MS: Dataset paginado de solicitudes
    MS->>DB: INSERT INTO log_auditoria_consultas (RN-GLO-001)
    MS-->>APIGW: 200 OK Page<SolicitudOcOpexResponseDto>
    APIGW-->>Usuario: Renderizar tblSolicitudesOcOpex con badges y acciones
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Consulta General Conforme con Combinatoria Contable OPEX (Happy Path)** | `SolicitudOcOpexConsultaServiceImpl` | Invocación de `findAll(spec, pageable)` con filtros estándar | HTTP 200 OK, payload con campos `lineaOpex`, `ceco`, `cuentaContable` y `areaFuncional` (`RN-MAS-024`). |
| **E2: Restricción de Visibilidad por Rol B2B Exclusivo** | `SolicitudOcOpexConsultaServiceImpl` | Inyección de predicado `cb.isTrue(joinPromotor.get("esB2b"))` | La consulta retorna únicamente registros vinculados a promotores B2B (`RN-GLO-003`). |
| **E3: Exclusión de Promotor B2B para Usuarios Estándar** | `SolicitudOcOpexConsultaServiceImpl` | Inyección de predicado `cb.isFalse(joinPromotor.get("esB2b"))` | Se excluyen de forma preventiva las solicitudes de promotores B2B en el resultado SQL (`RN-GLO-003`). |
| **E4: Búsqueda Específica por Código de Solicitud o Itemplan** | `SolicitudOcOpexConsultaServiceImpl` | Predicado exacto `cb.equal(root.get("itemplan"), ...)` | Retorno inmediato de la fila única correspondiente en tiempo $< 30\text{ ms}$. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.opex.consultas.count` (Tag: `estado`, `resultado=[EXITO|EMPTY|ERROR]`).
  * `mas_despliegue.oc.opex.consultas.duracion.seconds` (Timer).
  * `mas_despliegue.oc.opex.b2b.consultas.count` (Tag: `b2b_access=[ONLY_B2B|ALL_EXCEPT_B2B|UNRESTRICTED]`).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T18:45:00.210Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.SolicitudOcOpexConsultaServiceImpl",
    "message": "Consulta de solicitudes OPEX ejecutada exitosamente",
    "traceId": "7d91f42018a14de8b1e4599a0e0e9876",
    "spanId": "00c345ff0ca981d2",
    "registrosRetornados": 20,
    "totalRegistros": 45,
    "b2bAccess": "ALL_EXCEPT_B2B",
    "usuario": "GESTOR_DESPLIEGUE_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Los parámetros de búsqueda ingresados contienen formatos no permitidos."` | Código de solicitud o Itemplan con formato regex inválido. |
| **401 Unauthorized** | `InvalidBearerTokenException` | `"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."` | Token JWT expirado, firma inválida o proveedor IdP inalcanzable (`MSG-MAS-OPE-001`). |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_opex:read."` | El usuario carece del scope OAuth2 o rol RBAC correspondiente. |
| **500 Internal Server Error** | `DataAccessException` / `CannotAcquireLockException` | `"Ocurrió un error al consultar las solicitudes de Orden de Compra. Intente nuevamente."` | Falla de conexión a la réplica de base de datos Aurora PostgreSQL o saturación del pool de conexiones. |

