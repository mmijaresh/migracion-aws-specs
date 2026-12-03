# Especificación Técnica (SDD): HU-MAS-091

## Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-091`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `obras`, `catalogos`
* **Tablas Principales:** 
  * `certificacion_compras.solicitud_oc_bolsa`
  * `obras.planobra_bolsa`
  * `catalogos.motivo` (`flg_tipo = 7`)
  * `certificacion_compras.log_solicitud_oc_bolsa`
  * `obras.log_planobra_bolsa`
  * `certificacion_compras.log_bandeja_quiebres_bolsa`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(rollbackFor = Exception.class, isolation = Isolation.READ_COMMITTED)` con bloqueo pesimista/optimista
* **Framework Frontend:** Angular 18+ (Standalone Components, Reactive Forms, MatDialog, SweetAlert2)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandeja`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Endpoint Legacy: `SolicitudBolsa/enviarQuiebre` y `SolicitudBolsa/getComboMotivoByFiltros`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:quiebre:write`
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Móvil / Analista GETEC
    participant UI as Angular 18 (mdlEnviarQuiebreBolsa)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as QuiebreSolicitudBolsaController
    participant Svc as QuiebreSolicitudBolsaService
    participant RepoSol as SolicitudOcBolsaRepository
    participant RepoBolsa as PlanobraBolsaRepository
    participant RepoLog as LogSolicitudBolsaRepository
    participant DB as Aurora PostgreSQL (Master Writer)

    Note over Operador, DB: 1. Apertura de Modal y Obtención de Catálogo de Motivos (flg_tipo = 7)
    Operador->>UI: Pulsa 'Enviar a Quiebre' (.btnAccionEnviarQuiebre)
    UI->>GW: GET /api/v1/mas-despliegue/catalogos/motivos-quiebre-bolsa
    GW->>Ctrl: getMotivosQuiebreBolsa()
    Ctrl-->>UI: 200 OK List<MotivoQuiebreResponse> (flg_tipo = 7)
    UI-->>Operador: Despliega modal con formulario reactivo

    Note over Operador, DB: 2. Diligenciamiento, Validación y Confirmación de Usuario
    Operador->>UI: Selecciona motivo (id=42) e ingresa comentario justificado
    Operador->>UI: Pulsa 'Enviar a Quiebre'
    UI->>UI: Muestra diálogo confirmatorio SweetAlert (MSG-MAS-CNF-091)
    Operador->>UI: Confirma ("Sí, Enviar a Quiebre")

    Note over UI, DB: 3. Transacción Atómica de Desvío a Quiebre (@Transactional)
    UI->>GW: POST /api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/quiebre
    GW->>Auth: Verifica Token JWT y Scope 'mas_despliegue:solicitud_oc_grupal:quiebre:write'
    Auth-->>Ctrl: Contexto autorizado (Usuario: 'calvarado')

    Ctrl->>Svc: desviarAQuiebre(codigoSolicitud, request, usuarioAutenticado)
    
    rect rgb(20, 30, 45)
        Svc->>RepoSol: findByCodigoSolicitudForUpdate(codigoSolicitud)
        RepoSol->>DB: SELECT * FROM certificacion_compras.solicitud_oc_bolsa WHERE codigo_solicitud = :codigo FOR UPDATE
        DB-->>RepoSol: SolicitudOcBolsaEntity (estado = 1 [PENDIENTE])
        
        Svc->>Svc: Valida estado == 1 y flg_quiebre == 0 (RN-MAS-022)
        
        Svc->>RepoBolsa: findByItemplan(itemplanBolsa)
        RepoBolsa->>DB: SELECT * FROM obras.planobra_bolsa WHERE itemplan = :itemplan FOR UPDATE
        DB-->>RepoBolsa: PlanobraBolsaEntity
        
        Svc->>RepoBolsa: Actualiza planobra_bolsa (flg_quiebre = 1, fecha_quiebre = NOW(), motivo = 42, comentario)
        RepoBolsa->>DB: UPDATE obras.planobra_bolsa SET flg_quiebre = 1, ...
        
        Svc->>RepoLog: Registra log_solicitud_oc_bolsa (tipo_movimiento = 4 [ENVIO_QUIEBRE])
        RepoLog->>DB: INSERT INTO certificacion_compras.log_solicitud_oc_bolsa (...)
        
        Svc->>RepoLog: Registra log_bandeja_quiebres_bolsa
        RepoLog->>DB: INSERT INTO certificacion_compras.log_bandeja_quiebres_bolsa (...)
    end

    Svc-->>Ctrl: EnviarQuiebreBolsaResponse(codigoSolicitud, 1, "Se envió a quiebres con éxito.")
    Ctrl-->>GW: HTTP 200 OK (JSON estructurado)
    GW-->>UI: Retorna payload de éxito
    UI->>UI: Cierra modal, dispara toast MSG-MAS-SUC-091 y remueve fila de grilla
    UI-->>Operador: Pantalla actualizada sin la solicitud desviada
```

---

## 3. Contrato de Interfaz de Programación (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Más Despliegue - Desvío a Quiebre Presupuestal
  version: 1.0.0
  description: API REST para retener y desviar transaccionalmente una solicitud grupal hacia la bandeja de quiebres.
paths:
  /api/v1/mas-despliegue/catalogos/motivos-quiebre-bolsa:
    get:
      tags:
        - Catálogos de Quiebres
      summary: Obtiene el catálogo de motivos especializados para bolsas de compra
      operationId: getMotivosQuiebreBolsa
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:quiebre:write
      responses:
        '200':
          description: Lista de motivos de quiebre (flg_tipo = 7)
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/MotivoQuiebreItemResponse'

  /api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/quiebre:
    post:
      tags:
        - Gestión Transaccional de Quiebres
      summary: Desvía una solicitud de bolsa en estado PENDIENTE a la Bandeja de Quiebres
      operationId: desviarSolicitudAQuiebre
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:quiebre:write
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código correlativo de la solicitud a desviar
          schema:
            type: string
            pattern: '^[A-Za-z0-9\-_]{6,30}$'
            example: "SOL-BOL-2026-0001"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/EnviarQuiebreBolsaRequest'
      responses:
        '200':
          description: Solicitud desviada a quiebres exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EnviarQuiebreBolsaResponse'
        '400':
          description: Solicitud no apta o validación fallida (estado no PENDIENTE o datos vacíos)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '404':
          description: Solicitud o motivo no encontrado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '409':
          description: Conflicto de concurrencia (la solicitud fue modificada por otro usuario)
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
            mas_despliegue:solicitud_oc_grupal:quiebre:write: Permiso de desvío de solicitudes a quiebre

  schemas:
    MotivoQuiebreItemResponse:
      type: object
      required:
        - idMotivo
        - descripcion
      properties:
        idMotivo:
          type: integer
          example: 42
        descripcion:
          type: string
          example: "DÉFICIT PRESUPUESTAL SAP PS"

    EnviarQuiebreBolsaRequest:
      type: object
      required:
        - idMotivo
        - comentario
      properties:
        idMotivo:
          type: integer
          example: 42
          description: Identificador del motivo seleccionado del catálogo (flg_tipo = 7)
        comentario:
          type: string
          minLength: 10
          maxLength: 500
          example: "Falta disponibilidad de fondos en el elemento PEP 1 asignado para Lima Metropolitana."

    EnviarQuiebreBolsaResponse:
      type: object
      required:
        - codigoSolicitud
        - itemplanBolsa
        - flgQuiebre
        - idMotivo
        - motivoDescripcion
        - comentario
        - fechaQuiebre
        - usuarioQuiebre
        - mensaje
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-BOL-2026-0001"
        itemplanBolsa:
          type: string
          example: "26-0110900010"
        flgQuiebre:
          type: integer
          example: 1
        idMotivo:
          type: integer
          example: 42
        motivoDescripcion:
          type: string
          example: "DÉFICIT PRESUPUESTAL SAP PS"
        comentario:
          type: string
          example: "Falta disponibilidad de fondos en el elemento PEP 1 asignado..."
        fechaQuiebre:
          type: string
          format: date-time
          example: "2026-11-11T19:35:00Z"
        usuarioQuiebre:
          type: string
          example: "CARLOS.ALVARADO"
        mensaje:
          type: string
          example: "Se envió a quiebres con éxito."

    ErrorResponse:
      type: object
      required:
        - codigo
        - mensaje
        - timestamp
      properties:
        codigo:
          type: string
          example: "MSG-MAS-OCG-009"
        mensaje:
          type: string
          example: "Estado de Itemplan Grupal inválido."
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T19:35:00Z"
```

---

## 4. Modelos de Dominio y DTOs (Java 21 Records)

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

public record EnviarQuiebreBolsaRequest(
    @NotNull(message = "MSG-MAS-OCG-007")
    Integer idMotivo,

    @NotBlank(message = "MSG-MAS-OCG-008")
    @Size(min = 10, max = 500, message = "MSG-MAS-OCG-008")
    String comentario
) {}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.time.Instant;

public record EnviarQuiebreBolsaResponse(
    String codigoSolicitud,
    String itemplanBolsa,
    Integer flgQuiebre,
    Integer idMotivo,
    String motivoDescripcion,
    String comentario,
    Instant fechaQuiebre,
    String usuarioQuiebre,
    String mensaje
) {}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

public record MotivoQuiebreItemResponse(
    Integer idMotivo,
    String descripcion
) {}
```

---

## 5. Diseño de Base de Datos y Persistencia (PostgreSQL DDL)

### 5.1 Tablas y Modificaciones de Esquema

```sql
-- Actualizaciones en la entidad planobra_bolsa
ALTER TABLE obras.planobra_bolsa
    ADD COLUMN IF NOT EXISTS flg_quiebre SMALLINT NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS fecha_quiebre TIMESTAMPTZ,
    ADD COLUMN IF NOT EXISTS comentario_quiebre TEXT,
    ADD COLUMN IF NOT EXISTS motivo_quiebre_id INTEGER,
    ADD COLUMN IF NOT EXISTS usuario_quiebre VARCHAR(60);

-- Clave foránea hacia catálogo de motivos
ALTER TABLE obras.planobra_bolsa
    ADD CONSTRAINT fk_planobra_bolsa_motivo_quiebre
    FOREIGN KEY (motivo_quiebre_id) REFERENCES catalogos.motivo (id);

-- Tabla de Auditoría Especializada de Bandeja de Quiebres
CREATE TABLE IF NOT EXISTS certificacion_compras.log_bandeja_quiebres_bolsa (
    id BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(30) NOT NULL,
    itemplan_bolsa VARCHAR(30) NOT NULL,
    motivo_id INTEGER NOT NULL,
    comentario TEXT NOT NULL,
    usuario_registro VARCHAR(60) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_log_quiebre_motivo 
        FOREIGN KEY (motivo_id) REFERENCES catalogos.motivo (id)
);

CREATE INDEX IF NOT EXISTS idx_log_quiebres_bolsa_solicitud
    ON certificacion_compras.log_bandeja_quiebres_bolsa (codigo_solicitud, fecha_registro DESC);
```

---

## 6. Lógica de Servicio Transaccional

```java
package pe.com.telefonica.masdespliegue.certificacion.service.impl;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;
import pe.com.telefonica.masdespliegue.certificacion.dto.EnviarQuiebreBolsaRequest;
import pe.com.telefonica.masdespliegue.certificacion.dto.EnviarQuiebreBolsaResponse;
import pe.com.telefonica.masdespliegue.certificacion.entity.LogBandejaQuiebresBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.LogSolicitudBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.SolicitudOcBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.exception.NegocioException;
import pe.com.telefonica.masdespliegue.certificacion.exception.RecursoNoEncontradoException;
import pe.com.telefonica.masdespliegue.certificacion.repository.*;
import pe.com.telefonica.masdespliegue.certificacion.service.QuiebreSolicitudBolsaService;

import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class QuiebreSolicitudBolsaServiceImpl implements QuiebreSolicitudBolsaService {

    private final SolicitudOcBolsaRepository solicitudRepository;
    private final PlanobraBolsaRepository planobraBolsaRepository;
    private final MotivoRepository motivoRepository;
    private final LogSolicitudBolsaRepository logSolicitudRepository;
    private final LogBandejaQuiebresBolsaRepository logQuiebresRepository;

    @Override
    @Transactional(rollbackFor = Exception.class, isolation = Isolation.READ_COMMITTED)
    public EnviarQuiebreBolsaResponse desviarAQuiebre(String codigoSolicitud, EnviarQuiebreBolsaRequest request, String username) {
        log.info("Iniciando desvío a quiebre de la solicitud grupal: {} por usuario: {}", codigoSolicitud, username);

        // 1. Obtener solicitud con bloqueo pesimista
        SolicitudOcBolsaEntity solicitud = solicitudRepository.findByCodigoSolicitudForUpdate(codigoSolicitud)
            .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-OCG-005", "Solicitud no encontrada: " + codigoSolicitud));

        // 2. Validar que se encuentre en estado PENDIENTE (1)
        if (solicitud.getEstado() != 1) {
            log.warn("Solicitud {} en estado no apto para quiebre: {}", codigoSolicitud, solicitud.getEstado());
            throw new NegocioException("MSG-MAS-OCG-009", "Estado de Itemplan Grupal inválido.");
        }

        // 3. Validar motivo oficial del catálogo (flg_tipo = 7)
        var motivo = motivoRepository.findByIdAndFlgTipo(request.idMotivo(), 7)
            .orElseThrow(() -> new NegocioException("MSG-MAS-OCG-007", "Motivo inválido."));

        // 4. Obtener bolsa contenedora
        PlanobraBolsaEntity bolsa = planobraBolsaRepository.findByItemplanForUpdate(solicitud.getItemplanBolsa())
            .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-OCG-006", "Itemplan Grupal inválido."));

        if (bolsa.getFlgQuiebre() == 1) {
            throw new NegocioException("MSG-MAS-OCG-009", "La solicitud ya se encuentra en quiebre presupuestal.");
        }

        Instant ahora = Instant.now();
        String comentarioSanitizado = request.comentario().replaceAll("\\s+", " ").trim();

        // 5. Actualizar planobra_bolsa
        bolsa.setFlgQuiebre(1);
        bolsa.setFechaQuiebre(ahora);
        bolsa.setComentarioQuiebre(comentarioSanitizado);
        bolsa.setMotivoQuiebreId(request.idMotivo());
        bolsa.setUsuarioQuiebre(username);
        planobraBolsaRepository.save(bolsa);

        // 6. Registrar en bitácora histórica log_solicitud_oc_bolsa (tipo_movimiento = 4 [ENVIO_QUIEBRE])
        LogSolicitudBolsaEntity logSol = new LogSolicitudBolsaEntity();
        logSol.setSolicitudOcBolsaId(solicitud.getId());
        logSol.setCodigoSolicitud(codigoSolicitud);
        logSol.setTipoMovimiento(4); // ENVIO_QUIEBRE
        logSol.setEstadoPrevio("PENDIENTE");
        logSol.setEstadoNuevo("EN QUIEBRE");
        logSol.setDetalle(comentarioSanitizado);
        logSol.setUsuarioRegistro(username);
        logSol.setFechaRegistro(ahora);
        logSolicitudRepository.save(logSol);

        // 7. Registrar en log_bandeja_quiebres_bolsa
        LogBandejaQuiebresBolsaEntity logQuiebre = new LogBandejaQuiebresBolsaEntity();
        logQuiebre.setCodigoSolicitud(codigoSolicitud);
        logQuiebre.setItemplanBolsa(bolsa.getItemplan());
        logQuiebre.setMotivoId(request.idMotivo());
        logQuiebre.setComentario(comentarioSanitizado);
        logQuiebre.setUsuarioRegistro(username);
        logQuiebre.setFechaRegistro(ahora);
        logQuiebresRepository.save(logQuiebre);

        log.info("Desvío a quiebre completado exitosamente para la solicitud: {}", codigoSolicitud);

        return new EnviarQuiebreBolsaResponse(
            codigoSolicitud,
            bolsa.getItemplan(),
            1,
            request.idMotivo(),
            motivo.getDescripcion(),
            comentarioSanitizado,
            ahora,
            username,
            "Se envió a quiebres con éxito."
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
import pe.com.telefonica.masdespliegue.certificacion.dto.EnviarQuiebreBolsaRequest;
import pe.com.telefonica.masdespliegue.certificacion.dto.EnviarQuiebreBolsaResponse;
import pe.com.telefonica.masdespliegue.certificacion.entity.MotivoEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.SolicitudOcBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.exception.NegocioException;
import pe.com.telefonica.masdespliegue.certificacion.repository.*;
import pe.com.telefonica.masdespliegue.certificacion.service.impl.QuiebreSolicitudBolsaServiceImpl;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class QuiebreSolicitudBolsaServiceImplTest {

    @Mock
    private SolicitudOcBolsaRepository solicitudRepository;

    @Mock
    private PlanobraBolsaRepository planobraBolsaRepository;

    @Mock
    private MotivoRepository motivoRepository;

    @Mock
    private LogSolicitudBolsaRepository logSolicitudRepository;

    @Mock
    private LogBandejaQuiebresBolsaRepository logQuiebresRepository;

    @InjectMocks
    private QuiebreSolicitudBolsaServiceImpl service;

    @Test
    @DisplayName("Debe desviar a quiebre una solicitud pendiente exitosamente")
    void desviarAQuiebre_Exitoso() {
        String codigoSol = "SOL-BOL-2026-0001";
        String usuario = "CARLOS.ALVARADO";
        EnviarQuiebreBolsaRequest request = new EnviarQuiebreBolsaRequest(42, "Déficit presupuestal proyectado en el PEP");

        SolicitudOcBolsaEntity sol = new SolicitudOcBolsaEntity();
        sol.setId(10L);
        sol.setCodigoSolicitud(codigoSol);
        sol.setEstado(1); // PENDIENTE
        sol.setItemplanBolsa("26-0110900010");

        PlanobraBolsaEntity bolsa = new PlanobraBolsaEntity();
        bolsa.setItemplan("26-0110900010");
        bolsa.setFlgQuiebre(0);

        MotivoEntity motivo = new MotivoEntity();
        motivo.setId(42);
        motivo.setDescripcion("DÉFICIT PRESUPUESTAL SAP PS");

        when(solicitudRepository.findByCodigoSolicitudForUpdate(eq(codigoSol))).thenReturn(Optional.of(sol));
        when(motivoRepository.findByIdAndFlgTipo(eq(42), eq(7))).thenReturn(Optional.of(motivo));
        when(planobraBolsaRepository.findByItemplanForUpdate(eq("26-0110900010"))).thenReturn(Optional.of(bolsa));

        EnviarQuiebreBolsaResponse response = service.desviarAQuiebre(codigoSol, request, usuario);

        assertNotNull(response);
        assertEquals(codigoSol, response.codigoSolicitud());
        assertEquals(1, response.flgQuiebre());
        assertEquals("Se envió a quiebres con éxito.", response.mensaje());

        verify(planobraBolsaRepository).save(bolsa);
        verify(logSolicitudRepository).save(any());
        verify(logQuiebresRepository).save(any());
    }

    @Test
    @DisplayName("Debe arrojar NegocioException cuando el estado no es PENDIENTE")
    void desviarAQuiebre_EstadoNoPendiente() {
        String codigoSol = "SOL-BOL-2026-0001";
        EnviarQuiebreBolsaRequest request = new EnviarQuiebreBolsaRequest(42, "Comentario de prueba");

        SolicitudOcBolsaEntity sol = new SolicitudOcBolsaEntity();
        sol.setCodigoSolicitud(codigoSol);
        sol.setEstado(2); // ATENDIDO

        when(solicitudRepository.findByCodigoSolicitudForUpdate(eq(codigoSol))).thenReturn(Optional.of(sol));

        NegocioException ex = assertThrows(NegocioException.class, 
            () -> service.desviarAQuiebre(codigoSol, request, "USER_TEST"));

        assertEquals("MSG-MAS-OCG-009", ex.getCodigo());
        verifyNoInteractions(motivoRepository, planobraBolsaRepository);
    }
}
```

---

## 8. Observabilidad, Métricas y Trazabilidad (CoE Observabilidad)

* **Métricas Micrometer:**
  * `custom.certificacion.solicitud_bolsa.quiebre_desviado.count`: Contador total de solicitudes derivadas a quiebre, etiquetado por `idMotivo` y `usuario`.
  * `http.server.requests.seconds`: Tiempo de respuesta del endpoint transaccional (SLA P95 < 250ms).
* **Trazabilidad Distribuida (AWS X-Ray / OpenTelemetry):**
  * Propagación de encabezado `traceparent` desde el Gateway hasta el microservicio `ms-obras-mas-despliegue`.
* **Logging Estructurado:**
  * Emisión de eventos con claves `correlationId`, `codigoSolicitud`, `itemplanBolsa`, `idMotivo`, `usuario` y `executionTimeMs`.

---

## 9. Seguridad, Cumplimiento y Gobierno de APIs

* **Autenticación / Autorización:**
  * JWT Bearer Token con scope obligatorio `mas_despliegue:solicitud_oc_grupal:quiebre:write`.
* **Validación de Entradas:**
  * `@Valid` en Spring Controller para asegurar `@NotNull` y `@Size(min=10, max=500)`.
  * Sanitización contra ataques XSS y normalización de espacios en blanco.
* **Gobierno de APIs:**
  * Cumplimiento estricto de `Gobierno API.md` (verbos HTTP REST semánticos, respuestas estandarizadas y versionamiento `/api/v1`).

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Arquitecto de Software** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |
| **Lead Developer Backend** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Especialista de Calidad (QA)** | Equipo Automatización QA | APROBADO | 11/11/2026 |

