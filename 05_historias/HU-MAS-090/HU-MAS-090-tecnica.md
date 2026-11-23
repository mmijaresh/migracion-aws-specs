# Especificación Técnica (SDD): HU-MAS-090

## Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-090`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `seguridad`
* **Tablas Principales:** 
  * `certificacion_compras.solicitud_oc_bolsa`
  * `certificacion_compras.log_solicitud_oc_bolsa`
  * `seguridad.usuario`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(readOnly = true)` optimizado para Amazon Aurora PostgreSQL Read Replicas
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Material Dialog, OnPush Change Detection)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandeja`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Endpoint Legacy: `ItemplanBolsa/getDetalleLogSolBySolicitud`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:log:read`
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-GLO-001` (Auditoría Inmutable), `RN-GLO-002` (Autenticación y Perfilamiento)

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Móvil / Analista GETEC
    participant UI as Angular 18 (mdlLogMovimientoSolicitud)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as LogSolicitudBolsaController
    participant Svc as LogSolicitudBolsaService
    participant Repo as LogSolicitudBolsaRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Operador, DB: 1. Invocación desde Bandeja y Verificación de Token
    Operador->>UI: Pulsa 'Ver Log' (.btnAccionVerLog) en la fila de solicitud
    UI->>UI: Abre modal y activa spinner de carga asíncrona
    
    UI->>GW: GET /api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/logs
    GW->>Auth: Valida firma JWT y evalúa scope 'mas_despliegue:solicitud_oc_grupal:log:read'
    Auth-->>Ctrl: Contexto autorizado (Usuario: 'calvarado', Rol: ROLE_GESTOR_MOVIL)

    Note over Ctrl, DB: 2. Consulta de Bitácora Histórica Inmutable (@Transactional readOnly=true)
    Ctrl->>Svc: obtenerHistorialMovimientos(codigoSolicitud)
    
    rect rgb(20, 30, 45)
        Svc->>Repo: existsByCodigoSolicitud(codigoSolicitud)
        Repo->>DB: SELECT 1 FROM certificacion_compras.solicitud_oc_bolsa WHERE codigo_solicitud = :codigoSolicitud
        DB-->>Repo: true
        
        Svc->>Repo: findLogsByCodigoSolicitudOrderByFechaAsc(codigoSolicitud)
        Repo->>DB: SELECT l.id, l.tipo_movimiento, l.estado_previo, l.estado_nuevo, l.detalle, u.username, l.fecha_registro<br>FROM certificacion_compras.log_solicitud_oc_bolsa l<br>LEFT JOIN seguridad.usuario u ON l.usuario_id = u.id<br>WHERE l.codigo_solicitud = :codigoSolicitud<br>ORDER BY l.fecha_registro ASC
        DB-->>Repo: List<LogSolicitudBolsaEntity>
    end

    Note over Svc, UI: 3. Mapeo a DTO, Detección de Quiebres y Renderizado
    Svc->>Svc: Evalúa tipo_movimiento IN (4, 5) -> marca esQuiebre = true ("Situación Quiebres")
    Svc-->>Ctrl: LogMovimientoSolicitudResponse(codigoSolicitud, total, tieneQuiebres, listaMovimientos)
    Ctrl-->>GW: HTTP 200 OK (JSON estructurado)
    GW-->>UI: Retorna payload con la lista de eventos
    UI->>UI: Desactiva spinner y renderiza grilla tblLogMovimientos con badge en filas de quiebre
    UI-->>Operador: Visualización de bitácora cronológica con 7 columnas
```

---

## 3. Contrato de Interfaz de Programación (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Más Despliegue - Logs de Auditoría de Bolsa
  version: 1.0.0
  description: API REST para la recuperación inmutable de eventos y transiciones de solicitud grupal.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/logs:
    get:
      tags:
        - Auditoría y Logs de Solicitudes de Bolsa
      summary: Obtiene la cronología completa de movimientos de una solicitud grupal
      operationId: obtenerHistorialMovimientosSolicitud
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:log:read
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código correlativo de la solicitud de bolsa grupal
          schema:
            type: string
            pattern: '^[A-Za-z0-9\-_]{6,30}$'
            example: "SOL-BOL-2026-0001"
      responses:
        '200':
          description: Bitácora de movimientos recuperada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LogMovimientoSolicitudResponse'
        '400':
          description: Código de solicitud con formato inválido
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '404':
          description: Solicitud de bolsa no encontrada en el sistema
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de base de datos o servidor
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        bearer:
          tokenUrl: https://auth.telefonica.com.pe/oauth/token
          scopes:
            mas_despliegue:solicitud_oc_grupal:log:read: Lectura de bitácora histórica de solicitudes

  schemas:
    LogMovimientoSolicitudResponse:
      type: object
      required:
        - codigoSolicitud
        - totalMovimientos
        - tieneQuiebres
        - movimientos
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-BOL-2026-0001"
        totalMovimientos:
          type: integer
          example: 4
        tieneQuiebres:
          type: boolean
          example: true
        movimientos:
          type: array
          items:
            $ref: '#/components/schemas/LogMovimientoItemResponse'

    LogMovimientoItemResponse:
      type: object
      required:
        - numeroSecuencia
        - idLog
        - tipoMovimiento
        - tipoMovimientoDescripcion
        - esQuiebre
        - estadoAnterior
        - estadoNuevo
        - comentario
        - usuarioEjecutor
        - fechaRegistro
      properties:
        numeroSecuencia:
          type: integer
          example: 1
        idLog:
          type: integer
          format: int64
          example: 10452
        tipoMovimiento:
          type: integer
          example: 4
          description: "1=Creación, 2=Liquidación/Atención, 3=Cancelación, 4=Envío a Quiebre, 5=Liberación Quiebre"
        tipoMovimientoDescripcion:
          type: string
          example: "Envío a Quiebre"
        esQuiebre:
          type: boolean
          example: true
          description: "Indica si debe resaltarse con el distintivo Situación Quiebres"
        estadoAnterior:
          type: string
          example: "REGISTRADO"
        estadoNuevo:
          type: string
          example: "EN QUIEBRE"
        comentario:
          type: string
          example: "Saldo insuficiente en elemento PEP P-2026-FO-LIMA-01"
        usuarioEjecutor:
          type: string
          example: "CARLOS.ALVARADO"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-11-05T09:16:05Z"

    ErrorResponse:
      type: object
      required:
        - codigo
        - mensaje
        - timestamp
      properties:
        codigo:
          type: string
          example: "MSG-MAS-OCG-005"
        mensaje:
          type: string
          example: "Código correlativo de solicitud inválido o no especificado."
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T19:30:00Z"
```

---

## 4. Modelos de Dominio y DTOs (Java 21 Records)

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.time.Instant;
import java.util.List;

public record LogMovimientoSolicitudResponse(
    String codigoSolicitud,
    int totalMovimientos,
    boolean tieneQuiebres,
    List<LogMovimientoItemResponse> movimientos
) {}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.time.Instant;

public record LogMovimientoItemResponse(
    int numeroSecuencia,
    Long idLog,
    Integer tipoMovimiento,
    String tipoMovimientoDescripcion,
    boolean esQuiebre,
    String estadoAnterior,
    String estadoNuevo,
    String comentario,
    String usuarioEjecutor,
    Instant fechaRegistro
) {}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.enums;

import lombok.Getter;
import lombok.RequiredArgsConstructor;

@Getter
@RequiredArgsConstructor
public enum TipoMovimientoBolsaEnum {
    CREACION(1, "Creación de Solicitud", false),
    LIQUIDACION_ATENCION(2, "Liquidación y Atención OC", false),
    CANCELACION(3, "Cancelación de Solicitud", false),
    ENVIO_A_QUIEBRE(4, "Envío a Quiebre", true),
    LIBERACION_QUIEBRE(5, "Liberación de Quiebre", true);

    private final int codigo;
    private final String descripcion;
    private final boolean esQuiebre;

    public static TipoMovimientoBolsaEnum fromCodigo(Integer codigo) {
        if (codigo == null) return null;
        for (TipoMovimientoBolsaEnum e : values()) {
            if (e.codigo == codigo) {
                return e;
            }
        }
        return null;
    }
}
```

---

## 5. Diseño de Base de Datos y Persistencia (DDL PostgreSQL)

### 5.1 Estructura DDL de la Tabla de Bitácora

```sql
-- Esquema: certificacion_compras
CREATE TABLE IF NOT EXISTS certificacion_compras.log_solicitud_oc_bolsa (
    id BIGSERIAL PRIMARY KEY,
    solicitud_oc_bolsa_id BIGINT NOT NULL,
    codigo_solicitud VARCHAR(30) NOT NULL,
    tipo_movimiento INTEGER NOT NULL,
    estado_previo VARCHAR(30),
    estado_nuevo VARCHAR(30) NOT NULL,
    detalle TEXT,
    usuario_id BIGINT,
    usuario_registro VARCHAR(60) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_log_solicitud_bolsa 
        FOREIGN KEY (solicitud_oc_bolsa_id) 
        REFERENCES certificacion_compras.solicitud_oc_bolsa (id) 
        ON DELETE RESTRICT
);

-- Índices de Rendimiento para Búsqueda Cronológica
CREATE INDEX IF NOT EXISTS idx_log_sol_bolsa_codigo 
    ON certificacion_compras.log_solicitud_oc_bolsa (codigo_solicitud, fecha_registro ASC);

CREATE INDEX IF NOT EXISTS idx_log_sol_bolsa_fecha 
    ON certificacion_compras.log_solicitud_oc_bolsa (fecha_registro);

-- Política de Inmutabilidad Estricta (RN-GLO-001)
-- Regla de base de datos para impedir UPDATE o DELETE
CREATE OR REPLACE RULE no_update_log_solicitud_bolsa AS 
    ON UPDATE TO certificacion_compras.log_solicitud_oc_bolsa DO INSTEAD NOTHING;

CREATE OR REPLACE RULE no_delete_log_solicitud_bolsa AS 
    ON DELETE TO certificacion_compras.log_solicitud_oc_bolsa DO INSTEAD NOTHING;
```

---

## 6. Lógica de Servicio e Integración de Datos

```java
package pe.com.telefonica.masdespliegue.certificacion.service.impl;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import pe.com.telefonica.masdespliegue.certificacion.dto.*;
import pe.com.telefonica.masdespliegue.certificacion.enums.TipoMovimientoBolsaEnum;
import pe.com.telefonica.masdespliegue.certificacion.exception.RecursoNoEncontradoException;
import pe.com.telefonica.masdespliegue.certificacion.model.LogSolicitudBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.repository.LogSolicitudBolsaRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import pe.com.telefonica.masdespliegue.certificacion.service.LogSolicitudBolsaService;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

@Slf4j
@Service
@RequiredArgsConstructor
public class LogSolicitudBolsaServiceImpl implements LogSolicitudBolsaService {

    private final SolicitudOcBolsaRepository solicitudRepository;
    private final LogSolicitudBolsaRepository logRepository;

    @Override
    @Transactional(readOnly = true)
    public LogMovimientoSolicitudResponse obtenerHistorialMovimientos(String codigoSolicitud) {
        log.info("Consultando historial de auditoría para la solicitud grupal: {}", codigoSolicitud);

        if (!solicitudRepository.existsByCodigoSolicitud(codigoSolicitud)) {
            log.warn("Solicitud de bolsa no encontrada en el sistema: {}", codigoSolicitud);
            throw new RecursoNoEncontradoException("MSG-MAS-OCG-005", "Solicitud no encontrada: " + codigoSolicitud);
        }

        List<LogSolicitudBolsaEntity> entidades = logRepository.findByCodigoSolicitudOrderByFechaRegistroAsc(codigoSolicitud);

        AtomicInteger sec = new AtomicInteger(1);
        boolean[] tieneQuiebres = {false};

        List<LogMovimientoItemResponse> items = entidades.stream().map(e -> {
            TipoMovimientoBolsaEnum tipoEnum = TipoMovimientoBolsaEnum.fromCodigo(e.getTipoMovimiento());
            boolean esQuiebre = tipoEnum != null && tipoEnum.isEsQuiebre();
            if (esQuiebre) {
                tieneQuiebres[0] = true;
            }

            String descTipo = tipoEnum != null ? tipoEnum.getDescripcion() : "Movimiento Desconocido (" + e.getTipoMovimiento() + ")";

            return new LogMovimientoItemResponse(
                sec.getAndIncrement(),
                e.getId(),
                e.getTipoMovimiento(),
                descTipo,
                esQuiebre,
                e.getEstadoPrevio() != null ? e.getEstadoPrevio() : "-",
                e.getEstadoNuevo(),
                e.getDetalle() != null ? e.getDetalle() : "",
                e.getUsuarioRegistro(),
                e.getFechaRegistro()
            );
        }).toList();

        return new LogMovimientoSolicitudResponse(
            codigoSolicitud,
            items.size(),
            tieneQuiebres[0],
            items
        );
    }
}
```

---

## 7. Pruebas Unitarias Automatizadas (JUnit 5 / Mockito)

```java
package pe.com.telefonica.masdespliegue.certificacion.service;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import pe.com.telefonica.masdespliegue.certificacion.dto.LogMovimientoSolicitudResponse;
import pe.com.telefonica.masdespliegue.certificacion.exception.RecursoNoEncontradoException;
import pe.com.telefonica.masdespliegue.certificacion.model.LogSolicitudBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.repository.LogSolicitudBolsaRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import pe.com.telefonica.masdespliegue.certificacion.service.impl.LogSolicitudBolsaServiceImpl;

import java.time.Instant;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class LogSolicitudBolsaServiceImplTest {

    @Mock
    private SolicitudOcBolsaRepository solicitudRepository;

    @Mock
    private LogSolicitudBolsaRepository logRepository;

    @InjectMocks
    private LogSolicitudBolsaServiceImpl service;

    @Test
    @DisplayName("Debe retornar historial cronológico y detectar badge de Situación Quiebres exitosamente")
    void obtenerHistorial_ExitosoConQuiebre() {
        String codigoSol = "SOL-BOL-2026-0001";

        when(solicitudRepository.existsByCodigoSolicitud(eq(codigoSol))).thenReturn(true);

        LogSolicitudBolsaEntity log1 = new LogSolicitudBolsaEntity();
        log1.setId(101L);
        log1.setTipoMovimiento(1);
        log1.setEstadoPrevio(null);
        log1.setEstadoNuevo("REGISTRADO");
        log1.setDetalle("Creación inicial de la bolsa");
        log1.setUsuarioRegistro("CARLOS.ALVARADO");
        log1.setFechaRegistro(Instant.parse("2026-11-05T09:15:20Z"));

        LogSolicitudBolsaEntity log2 = new LogSolicitudBolsaEntity();
        log2.setId(102L);
        log2.setTipoMovimiento(4); // Envío a Quiebre
        log2.setEstadoPrevio("REGISTRADO");
        log2.setEstadoNuevo("EN QUIEBRE");
        log2.setDetalle("Saldo insuficiente en PEP P-2026-FO-LIMA-01");
        log2.setUsuarioRegistro("SISTEMA_FASTTRACK");
        log2.setFechaRegistro(Instant.parse("2026-11-05T09:16:05Z"));

        when(logRepository.findByCodigoSolicitudOrderByFechaRegistroAsc(eq(codigoSol)))
            .thenReturn(List.of(log1, log2));

        LogMovimientoSolicitudResponse response = service.obtenerHistorialMovimientos(codigoSol);

        assertNotNull(response);
        assertEquals(codigoSol, response.codigoSolicitud());
        assertEquals(2, response.totalMovimientos());
        assertTrue(response.tieneQuiebres(), "Debe identificar que la solicitud transitó por quiebre");

        assertEquals("Creación de Solicitud", response.movimientos().get(0).tipoMovimientoDescripcion());
        assertFalse(response.movimientos().get(0).esQuiebre());

        assertEquals("Envío a Quiebre", response.movimientos().get(1).tipoMovimientoDescripcion());
        assertTrue(response.movimientos().get(1).esQuiebre(), "El movimiento 4 debe tener la bandera esQuiebre en true");
    }

    @Test
    @DisplayName("Debe arrojar RecursoNoEncontradoException cuando la solicitud no existe")
    void obtenerHistorial_SolicitudInexistente() {
        String codigoSol = "SOL-INEXISTENTE";
        when(solicitudRepository.existsByCodigoSolicitud(eq(codigoSol))).thenReturn(false);

        assertThrows(RecursoNoEncontradoException.class, () -> service.obtenerHistorialMovimientos(codigoSol));
    }
}
```

---

## 8. Observabilidad, Métricas y Trazabilidad (CoE Observabilidad)

* **Métricas de Rendimiento (Micrometer):**
  * `http.server.requests.seconds`: Tiempo de respuesta de invocación a `/api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/logs` (SLA P95 < 120ms).
  * `custom.certificacion.solicitud_bolsa.logs_consultados.count`: Contador total de auditorías ejecutadas.
* **Trazabilidad Distribuida (AWS X-Ray / OpenTelemetry):**
  * Inyección y propagación de `traceparent` (W3C standard) a través de AWS API Gateway y el microservicio `ms-obras-mas-despliegue`.
* **Logging Estructurado (JSON Formatted):**
  * Emisión de logs con atributos `correlationId`, `codigoSolicitud`, `usuario`, `tipoMovimiento` y `executionTimeMs`.

---

## 9. Seguridad, Cumplimiento y Gobierno de APIs

* **Autenticación / Autorización:**
  * Validación centralizada de JWT en API Gateway y Resource Server.
  * Verificación estricta de Scope `mas_despliegue:solicitud_oc_grupal:log:read`.
* **Protección contra Inyección y Parámetros Maliciosos:**
  * Validación de entrada con expresión regular estricta `^[A-Za-z0-9\-_]{6,30}$` en `@PathVariable`.
* **Cumplimiento de Políticas CoE:**
  * Cumple las directivas de `Gobierno API.md` (versionado semántico `/api/v1`, DTOs inmutables, respuestas estandarizadas).
  * Cumple `Lineamiento DevSecOps.md` (no exposición de credenciales, consultas parametrizadas vía JPA/Hibernate sin concatenación de strings).

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Arquitecto de Software** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |
| **Lead Developer Backend** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Especialista de Calidad (QA)** | Equipo Automatización QA | APROBADO | 11/11/2026 |

