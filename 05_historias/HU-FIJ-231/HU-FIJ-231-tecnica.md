---
id: HU-FIJ-231
title: "Especificación Técnica: Carga Automática y Consulta de ItemPlan Madre para Validación Técnica"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-231 — Especificación Técnica: Carga Automática y Consulta de ItemPlan Madre para Validación Técnica

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_validacion.php::getTbItemsMadre` (Ruta `/banIMadreVali`, Permiso DB `299`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se diseña siguiendo los lineamientos de gobernanza del CoE Cloud y el arquetipo oficial Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Signals / Angular Material Table | Componente reactivo desacoplado con carga inicial automática (autoLoad), filtrado en caliente sobre 14 columnas y paginador configurable. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes OAuth2, inyección de Correlation-ID y políticas de rate limiting. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Data JPA, transaccionalidad `@Transactional(readOnly = true)` y paginación optimizada con Spring Pageable. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional con índices compuestos para optimizar el JOIN entre `itemplan_madre` e `itemplan_hijo` con condiciones de estado. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Registro de eventos de auditoría y telemetría de accesos al módulo de validación técnica. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:validacion_itemplan_madre:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`)
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`)
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`)
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`)
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`)
* **Perfiles Excluidos por Segregación de Funciones (SoD):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido terminantemente con retorno `HTTP 403 Forbidden` (`RN-FIJ-001`).

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@RestController
@RequestMapping("/api/v1/obras-publicas/validacion-itemplan-madre")
@RequiredArgsConstructor
@Validated
public class ValidacionItemplanMadreConsultaController {

    private final ValidacionItemplanMadreConsultaService consultaService;

    @PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:read')")
    @GetMapping
    public ResponseEntity<PagedResponse<ItemplanMadreValidacionDTO>> consultarItemsMadreParaValidacion(
            @RequestParam(required = false) 
            @Pattern(regexp = "^(M-\\d{2}-\\d{2}-\\d{3,4})?$", message = "El código Itemplan Madre debe cumplir el formato M-AA-MM-XXX") 
            String itemplanMadre,
            @PageableDefault(size = 15, sort = "fechaRecepcion", direction = Sort.Direction.DESC) 
            Pageable pageable,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        return ResponseEntity.ok(consultaService.obtenerItemsMadreParaValidacion(itemplanMadre, pageable));
    }

    private void validarClaimsSegmento(Jwt jwt) {
        String segmento = jwt.getClaimAsString("custom:segmento");
        if (!"FIJA".equalsIgnoreCase(segmento)) {
            throw new AccessDeniedException("Segmento de red no autorizado para esta operación");
        }
    }
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Endpoint: Consulta de ItemPlan Madre para Validación (GET)

```http
GET /api/v1/obras-publicas/validacion-itemplan-madre?itemplanMadre=M-26-10-016&page=0&size=15&sort=fechaRecepcion,desc
Authorization: Bearer <JWT>
Accept: application/json
X-Correlation-ID: 7a8b9c0d-1234-5678-9abc-def012345678
```

#### OpenAPI 3.0 YAML Definition:
```yaml
paths:
  /api/v1/obras-publicas/validacion-itemplan-madre:
    get:
      summary: Consulta paginada de ItemPlan Madre pendientes de validación técnica
      description: Recupera de forma automática u opcionalmente filtrada por código maestro todos aquellos ItemPlan Madre en fase de diseño cuyos hijos se encuentran en estado 'Diseño Ejecutado'.
      operationId: consultarItemsMadreParaValidacion
      security:
        - OAuth2Bearer:
            - fija:validacion_itemplan_madre:read
      parameters:
        - name: itemplanMadre
          in: query
          required: false
          description: Código canónico del Itemplan Madre para búsqueda puntual (ej. M-26-10-016)
          schema:
            type: string
            pattern: '^M-\d{2}-\d{2}-\d{3,4}$'
        - name: page
          in: query
          required: false
          description: Número de página (base 0)
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          required: false
          description: Cantidad de registros por página
          schema:
            type: integer
            default: 15
        - name: sort
          in: query
          required: false
          description: Criterio de ordenamiento (campo,asc|desc)
          schema:
            type: string
            default: 'fechaRecepcion,desc'
        - name: X-Correlation-ID
          in: header
          required: false
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: Colección paginada de expedientes macro recuperada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PagedResponseItemplanMadreValidacionDTO'
        '400':
          description: Formato inválido en parámetro de búsqueda o paginación
        '403':
          description: Acceso denegado por falta de scope o perfil no autorizado (MSG-FIJ-692)
        '500':
          description: Error interno del servidor al consultar la base de datos (MSG-FIJ-681)
```

---

## 4. DTOs y Modelos de Transferencia (Java 21 Records)

```java
package com.telefonica.fija.obraspublicas.dto;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;

public final class ValidacionItemplanMadreDTOs {

    private ValidacionItemplanMadreDTOs() {}

    public record PagedResponse<T>(
        List<T> content,
        int page,
        int size,
        long totalElements,
        int totalPages,
        boolean last
    ) {}

    public record ItemplanMadreValidacionDTO(
        String itemplanMadre,
        Integer itemplanHijos,
        String nombre,
        String proyecto,
        String subProyecto,
        String prioridad,
        BigDecimal monto,
        String solicitud,
        String ordenCompra,
        String eecc,
        String encargado,
        String numeroCarta,
        LocalDate fechaRecepcion
    ) {}
}
```

---

## 5. Capa de Servicios y Lógica Transaccional (Spring Boot 3 / Read-Only)

```java
package com.telefonica.fija.obraspublicas.service;

import com.telefonica.fija.obraspublicas.dto.ValidacionItemplanMadreDTOs.*;
import com.telefonica.fija.obraspublicas.repository.ItemplanMadreValidacionRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@RequiredArgsConstructor
@Slf4j
public class ValidacionItemplanMadreConsultaService {

    private final ItemplanMadreValidacionRepository validacionRepository;

    @Transactional(readOnly = true)
    public PagedResponse<ItemplanMadreValidacionDTO> obtenerItemsMadreParaValidacion(String itemplanMadre, Pageable pageable) {
        log.info("Consultando ItemPlan Madre para validación técnica. Filtro itemplanMadre={}, Pageable={}", 
                itemplanMadre, pageable);

        Page<ItemplanMadreValidacionDTO> page = validacionRepository.buscarItemsMadreParaValidacion(itemplanMadre, pageable);

        return new PagedResponse<>(
                page.getContent(),
                page.getNumber(),
                page.getSize(),
                page.getTotalElements(),
                page.getTotalPages(),
                page.isLast()
        );
    }
}
```

---

## 6. Modelo de Datos PostgreSQL Aurora Serverless v2

### 6.1 Repositorio Spring Data JPA con Consulta Nativa

```sql
SELECT 
    im.itemplan_madre AS itemplanMadre,
    COUNT(ih.itemplan) AS itemplanHijos,
    im.nombre_proyecto AS nombre,
    'OBRAS PUBLICAS' AS proyecto,
    sp.subproyecto_desc AS subProyecto,
    CASE WHEN im.flg_prioridad = 1 THEN 'SI' ELSE 'NO' END AS prioridad,
    im.monto_presupuestal AS monto,
    shp.codigo_solicitud AS solicitud,
    socm.codigo_oc AS ordenCompra,
    e.empresa_colab_desc AS eecc,
    u.nombre_completo AS encargado,
    im.numero_carta AS numeroCarta,
    im.fecha_recepcion AS fechaRecepcion
FROM itemplan_madre im
INNER JOIN subproyecto sp ON im.id_subproyecto = sp.id_subproyecto
LEFT JOIN empresa_colaboradora e ON im.id_empresa_colab = e.id_empresa_colab
LEFT JOIN usuario u ON im.id_usuario_responsable = u.id_usuario
LEFT JOIN solicitud_habilitacion_presupuestal shp ON im.itemplan_madre = shp.itemplan_madre
LEFT JOIN solicitud_orden_compra_madre socm ON im.itemplan_madre = socm.itemplan_madre
INNER JOIN itemplan_hijo ih ON im.itemplan_madre = ih.itemplan_madre
WHERE im.estado = 'En Diseño'
  AND ih.estado = 'Diseño Ejecutado'
  AND (:itemplanMadre IS NULL OR im.itemplan_madre = :itemplanMadre)
GROUP BY 
    im.itemplan_madre, im.nombre_proyecto, sp.subproyecto_desc, 
    im.flg_prioridad, im.monto_presupuestal, shp.codigo_solicitud, 
    socm.codigo_oc, e.empresa_colab_desc, u.nombre_completo, 
    im.numero_carta, im.fecha_recepcion
ORDER BY im.fecha_recepcion DESC;
```

### 6.2 Índices Estratégicos de Alta Concurrencia

```sql
-- Índice compuesto para acelerar el filtro de estado y join de hijos en diseño ejecutado
CREATE INDEX IF NOT EXISTS idx_ih_madre_estado 
    ON itemplan_hijo (itemplan_madre, estado) 
    WHERE estado = 'Diseño Ejecutado';

-- Índice para acelerar el escaneo de obras madre en fase de diseño
CREATE INDEX IF NOT EXISTS idx_im_estado_fecha 
    ON itemplan_madre (estado, fecha_recepcion DESC) 
    WHERE estado = 'En Diseño';

-- Índice único en itemplan_madre
CREATE UNIQUE INDEX IF NOT EXISTS idx_im_codigo_pk 
    ON itemplan_madre (itemplan_madre);
```

---

## 7. Eventos de Dominio e Integración Asíncrona (Apache Kafka MSK)

* **Topic Name:** `fija.obras-publicas.validacion-itemplan-madre-consultas.v1`
* **Tipo:** Telemetría y Auditoría de Acceso (FastData)
* **Message Key:** `itemplanMadre` (o `GLOBAL` en consulta general)
* **Payload JSON Schema:**
```json
{
  "eventId": "e8a9b0c1-2345-6789-abcd-ef0123456789",
  "eventType": "BandejaValidacionConsultadaEvent",
  "timestamp": "2026-10-19T22:30:00Z",
  "data": {
    "usuario": "JESUS.SALAZAR",
    "filtroItemplanMadre": "M-26-10-016",
    "registrosRetornados": 1,
    "tiempoEjecucionMs": 85
  }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Integratel)
    participant UI as Frontend (Angular 18)
    participant GW as API Gateway (AWS)
    participant Ctrl as ValidacionItemplanMadreCtrl
    participant Svc as ValidacionItemplanMadreSvc
    participant Repo as ItemplanMadreValiRepo
    participant DB as Aurora PostgreSQL

    Gestor->>UI: Accede a ruta /banIMadreVali
    UI->>UI: Activar spinner spnCarga y preparar autoLoad
    UI->>GW: GET /api/v1/obras-publicas/validacion-itemplan-madre?page=0&size=15
    GW->>GW: Validar token Bearer JWT y scope fija:validacion_itemplan_madre:read
    GW->>Ctrl: Forward request con Correlation-ID
    Ctrl->>Svc: obtenerItemsMadreParaValidacion(null, Pageable[page=0, size=15])
    
    rect rgb(240, 245, 255)
        Note over Svc,DB: Consulta @Transactional(readOnly = true)
        Svc->>Repo: buscarItemsMadreParaValidacion(null, pageable)
        Repo->>DB: Ejecutar SELECT con JOIN itemplan_hijo (estado = 'Diseño Ejecutado')
        DB-->>Repo: ResultSet paginado (15 registros)
        Repo-->>Svc: Page<ItemplanMadreValidacionDTO>
    end

    Svc-->>Ctrl: PagedResponse<ItemplanMadreValidacionDTO>
    Ctrl-->>GW: HTTP 200 OK + JSON payload
    GW-->>UI: HTTP 200 OK
    UI->>UI: Renderizar tblItemplanMadreVali con 14 columnas oficiales
    UI-->>Gestor: Exhibe grilla poblada con ícono de organigrama en Columna 1
    
    opt Filtrado puntual por código
        Gestor->>UI: Ingresa "M-26-10-016" en txtItemplanMadre y clic en Consultar
        UI->>GW: GET /api/v1/.../validacion-itemplan-madre?itemplanMadre=M-26-10-016
        GW->>Ctrl: Forward con parámetro itemplanMadre
        Ctrl->>DB: Consulta con filtro exacto
        DB-->>UI: Retorna expediente específico "M-26-10-016"
        UI-->>Gestor: Grilla actualizada con 1 registro
    end

    opt Apertura de modal de evaluación
        Gestor->>UI: Clic en icnVerHijos en Columna 1
        UI->>UI: Capturar código y disparar modal #modalItemplanHijos
        Note over UI: Transición a HU-FIJ-232 (Evaluación por Frentes)
    end
```

---

## 9. Estrategia de Pruebas Automatizadas

1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   * Cobertura de métodos en `ValidacionItemplanMadreConsultaService` $\ge 85\%$.
   * Validación del mapeo correcto de las 14 columnas a DTO.
2. **Pruebas de Integración (@SpringBootTest + Testcontainers):**
   * Verificación del comportamiento de la consulta nativa ante combinaciones de estados de hijos (`Diseño Ejecutado` vs `En Diseño` vs `Validado`).
   * Validación de que obras con hijos en estados distintos a `Diseño Ejecutado` queden excluidas.
3. **Pruebas de Seguridad y Scopes:**
   * Invocación anónima -> `HTTP 401 Unauthorized`.
   * Petición sin scope `fija:validacion_itemplan_madre:read` -> `HTTP 403 Forbidden`.
   * Petición con perfil de contrata `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) -> `HTTP 403 Forbidden` (`RN-FIJ-001`).

---

## 10. Consideraciones No Funcionales (NFR), CoE y Observabilidad

* **Latencia y SLA:** Tiempo de respuesta $\le 300$ ms en P95 gracias a los índices parciales.
* **Trazabilidad Distribuida:** Propagación de `X-Correlation-ID` en logs y encabezados HTTP.
* **Métricas Prometheus:** Métrica `fija_validacion_itemplan_madre_consultas_total` con tags de resultado y latencia.

---

## 11. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Arquitecto CoE | Especificación técnica cloud target oficial generada según directivas Docs-as-Code para la microhistoria `HU-FIJ-231`. |
