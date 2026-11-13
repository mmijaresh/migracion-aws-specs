# Especificación Técnica: HU-MAS-067 - Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro

## 1. Identificación y Metadatos Técnicos
- **Código de Historia:** HU-MAS-067
- **Título Técnico:** Implementación de Endpoint REST Transaccional Atómico para Transferencia Presupuestal entre Líneas OPEX
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084)
- **Bounded Context:** `presupuesto` (Subdominio: Finanzas OPEX y Rebalanceo de Fondos)
- **Stack Tecnológico:** Java 21 LTS, Spring Boot 3.3.x, Spring Data JPA, Hibernate 6, PostgreSQL 16 (Amazon Aurora Serverless v2), Flyway Migration, OpenAPI 3.0 / Swagger.
- **Protocolo de Comunicación:** REST sincrónico sobre HTTPS / JSON.
- **Endpoint Principal:** `POST /presupuesto/lineas-fases/transferir`
- **Operación Legacy Equivalente:** `/saveTableOpexPresupuestotransferencia` (PHP / CodeIgniter).

---

## 2. Arquitectura de Integración y Diagrama de Secuencia E2E

### 2.1 Flujo de Ejecución Técnica E2E
El frontend (Angular 18+) envía una petición HTTP `POST` hacia `/api/v1/presupuesto/lineas-fases/transferir` con el payload JSON (`idLineaEmisora`, `idLineaReceptora`, `montoTransferir`) y token Bearer JWT. El API Gateway valida el scope `mas_despliegue:presupuesto:linea_fase:transfer`.

En el microservicio, la operación se ejecuta bajo `@Transactional(isolation = Isolation.SERIALIZABLE)`:
1. Valida que `idLineaEmisora != idLineaReceptora`. De lo contrario, lanza `SameEntityTransferException` mapeada a HTTP 422 con mensaje `MSG-MAS-LNF-003`.
2. Ejecuta un bloqueo pesimista en base de datos (`PESSIMISTIC_WRITE` / `SELECT ... FOR UPDATE`) sobre la línea emisora y receptora para evitar condiciones de carrera por transferencias concurrentes.
3. Evalúa la disponibilidad financiera:
   $$\text{saldoDisponibleEmisora} = \text{presupuestoBase} - (\text{montoReal} + \text{montoProyectado})$$
   Si $\text{montoTransferir} > \text{saldoDisponibleEmisora}$, lanza `FinancialOverdraftException` mapeada a HTTP 422 con mensaje `MSG-MAS-LNF-002`.
4. Ejecuta el débito atómico en la línea emisora y el crédito atómico en la línea receptora.
5. Inserta un registro inmutable en la tabla de bitácora `lineaopex_fase_transferencia` (`RN-GLO-001`).
6. Retorna HTTP 200 OK con los saldos actualizados de ambas líneas.

### 2.2 Diagrama de Secuencia Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Selecciona emisora, receptora e ingresa monto
    User->>FE: Clic en "Confirmar Transferencia"
    FE->>AGW: POST /api/v1/presupuesto/lineas-fases/transferir (Payload JSON, Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:linea_fase:transfer'
    AGW->>MS: Enruta transacción

    Note over MS,DB: Inicio de Transacción Serializable con Bloqueo Pesimista
    MS->>DB: SELECT * FROM lineaopex_fase WHERE id_linea_opex_fase IN (201, 202) FOR UPDATE
    DB-->>MS: Retorna ambas entidades bloqueadas

    MS->>MS: Valida idEmisora != idReceptora (RN-MAS-022)
    MS->>MS: Valida saldoDisponibleEmisora >= montoTransferir (RN-MAS-022)

    alt Si el saldo es insuficiente
        MS-->>FE: HTTP 422 Unprocessable Entity (MSG-MAS-LNF-002)
        FE-->>User: Despliega alerta "No existe el monto suficiente"
    else Fondos suficientes
        MS->>DB: UPDATE lineaopex_fase SET presupuesto_base = presupuesto_base - 30000 WHERE id_linea_opex_fase = 201
        MS->>DB: UPDATE lineaopex_fase SET presupuesto_base = presupuesto_base + 30000 WHERE id_linea_opex_fase = 202
        MS->>DB: INSERT INTO lineaopex_fase_transferencia (id_linea_emisora, id_linea_receptora, monto, fecha_registro, id_usuario_registro) VALUES (...)
        DB-->>MS: Confirmación de transacción
        MS-->>AGW: HTTP 200 OK (TransferenciaPresupuestoResponse)
        AGW-->>FE: HTTP 200 OK
        FE->>FE: Cierra modal, emite MSG-MAS-SUC-067 y refresca grilla
        FE-->>User: Muestra Toast de éxito
    end
```

---

## 3. Contrato de Interfaz OpenAPI 3.0

```yaml
openapi: 3.0.3
info:
  title: API de Transferencias Presupuestales OPEX
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue - Operación atómica de débito y crédito entre partidas presupuestarias anualizadas.
paths:
  /presupuesto/lineas-fases/transferir:
    post:
      summary: Transferir fondos presupuestales entre dos Líneas OPEX y Fases distintas
      operationId: transferirFondosLineaFase
      tags:
        - Presupuesto OPEX - Transferencias
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:linea_fase:transfer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/TransferenciaPresupuestoRequest'
      responses:
        '200':
          description: Transferencia completada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TransferenciaPresupuestoResponse'
        '400':
          description: Parámetros inválidos en la petición.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '422':
          description: Error financiero - Saldo insuficiente o transferencia a la misma línea (RN-MAS-022).
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    TransferenciaPresupuestoRequest:
      type: object
      required:
        - idLineaEmisora
        - idLineaReceptora
        - montoTransferir
      properties:
        idLineaEmisora:
          type: integer
          format: int64
          example: 201
          description: Identificador de la Línea OPEX Fase cedente (débito).
        idLineaReceptora:
          type: integer
          format: int64
          example: 202
          description: Identificador de la Línea OPEX Fase destino (crédito).
        montoTransferir:
          type: number
          format: double
          minimum: 0.01
          example: 30000.00
          description: Importe a rebalancear en Soles.

    TransferenciaPresupuestoResponse:
      type: object
      properties:
        idTransferencia:
          type: integer
          format: int64
          example: 8801
        idLineaEmisora:
          type: integer
          format: int64
          example: 201
        idLineaReceptora:
          type: integer
          format: int64
          example: 202
        montoTransferido:
          type: number
          format: double
          example: 30000.00
        nuevoSaldoEmisora:
          type: number
          format: double
          example: 70000.00
        nuevoSaldoReceptora:
          type: number
          format: double
          example: 50000.00
        fechaTransferencia:
          type: string
          format: date-time
          example: '2026-11-11T18:30:00Z'
        idUsuarioRegistro:
          type: string
          example: 'calvarado'
        mensaje:
          type: string
          example: 'Transferencia presupuestal exitosa.'

    ProblemDetail:
      type: object
      required:
        - type
        - title
        - status
        - detail
      properties:
        type:
          type: string
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        instance:
          type: string
```

---

## 4. Modelos de Dominio y Persistencia (DDL y JPA)

### 4.1 Script DDL Aurora PostgreSQL (`lineaopex_fase_transferencia`)
```sql
CREATE TABLE IF NOT EXISTS lineaopex_fase_transferencia (
    id_transferencia BIGSERIAL PRIMARY KEY,
    id_linea_emisora BIGINT NOT NULL,
    id_linea_receptora BIGINT NOT NULL,
    monto_transferido NUMERIC(15, 2) NOT NULL CHECK (monto_transferido > 0),
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_registro VARCHAR(50) NOT NULL,

    CONSTRAINT fk_transf_emisora FOREIGN KEY (id_linea_emisora) 
        REFERENCES lineaopex_fase (id_linea_opex_fase) ON DELETE RESTRICT,
    CONSTRAINT fk_transf_receptora FOREIGN KEY (id_linea_receptora) 
        REFERENCES lineaopex_fase (id_linea_opex_fase) ON DELETE RESTRICT,
    CONSTRAINT chk_transf_distintas CHECK (id_linea_emisora <> id_linea_receptora)
);

CREATE INDEX IF NOT EXISTS idx_transf_emisora ON lineaopex_fase_transferencia (id_linea_emisora);
CREATE INDEX IF NOT EXISTS idx_transf_receptora ON lineaopex_fase_transferencia (id_linea_receptora);
```

### 4.2 Entidad JPA Bitácora Java 21
```java
package com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity;

import jakarta.persistence.*;
import lombok.*;
import org.hibernate.annotations.CreationTimestamp;

import java.math.BigDecimal;
import java.time.Instant;

@Entity
@Table(name = "lineaopex_fase_transferencia")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class LineaOpexFaseTransferenciaEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_transferencia")
    private Long idTransferencia;

    @Column(name = "id_linea_emisora", nullable = false)
    private Long idLineaEmisora;

    @Column(name = "id_linea_receptora", nullable = false)
    private Long idLineaReceptora;

    @Column(name = "monto_transferido", nullable = false, precision = 15, scale = 2)
    private BigDecimal montoTransferido;

    @CreationTimestamp
    @Column(name = "fecha_registro", nullable = false, updatable = false)
    private Instant fechaRegistro;

    @Column(name = "id_usuario_registro", nullable = false, length = 50, updatable = false)
    private String idUsuarioRegistro;
}
```

---

## 5. Lógica de Aplicación y Servicios (Spring Boot 3 / Java 21)

### 5.1 DTOs en Java 21 Records
```java
package com.telefonica.masdespliegue.presupuesto.application.dto;

import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.time.Instant;

public final class TransferenciaPresupuestoDto {

    public record TransferenciaPresupuestoRequest(
        @NotNull(message = "idLineaEmisora es obligatorio") Long idLineaEmisora,
        @NotNull(message = "idLineaReceptora es obligatorio") Long idLineaReceptora,
        @NotNull(message = "montoTransferir es obligatorio")
        @DecimalMin(value = "0.01", message = "El monto debe ser mayor a cero")
        BigDecimal montoTransferir
    ) {}

    public record TransferenciaPresupuestoResponse(
        Long idTransferencia,
        Long idLineaEmisora,
        Long idLineaReceptora,
        BigDecimal montoTransferido,
        BigDecimal nuevoSaldoEmisora,
        BigDecimal nuevoSaldoReceptora,
        Instant fechaTransferencia,
        String idUsuarioRegistro,
        String mensaje
    ) {}
}
```

### 5.2 Servicio con Bloqueo Pesimista y Transacción Atómica
```java
package com.telefonica.masdespliegue.presupuesto.application.service.impl;

import com.telefonica.masdespliegue.common.exception.EntityNotFoundException;
import com.telefonica.masdespliegue.common.exception.FinancialOverdraftException;
import com.telefonica.masdespliegue.common.exception.SameEntityTransferException;
import com.telefonica.masdespliegue.presupuesto.application.dto.TransferenciaPresupuestoDto.*;
import com.telefonica.masdespliegue.presupuesto.application.service.TransferenciaPresupuestoService;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity.LineaOpexFaseEntity;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity.LineaOpexFaseTransferenciaEntity;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.LineaOpexFaseRepository;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.LineaOpexFaseTransferenciaRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class TransferenciaPresupuestoServiceImpl implements TransferenciaPresupuestoService {

    private final LineaOpexFaseRepository lineaFaseRepository;
    private final LineaOpexFaseTransferenciaRepository transferenciaRepository;

    @Override
    @Transactional(isolation = Isolation.SERIALIZABLE)
    public TransferenciaPresupuestoResponse ejecutarTransferencia(
            TransferenciaPresupuestoRequest request, 
            String idUsuarioSesion) {

        log.info("Iniciando transferencia de S/ {} desde Línea {} hacia Línea {} por usuario: {}",
                request.montoTransferir(), request.idLineaEmisora(), request.idLineaReceptora(), idUsuarioSesion);

        // 1. Regla RN-MAS-022: Validación de Exclusión Mutua
        if (request.idLineaEmisora().equals(request.idLineaReceptora())) {
            log.warn("Intento de transferir a la misma línea: {}", request.idLineaEmisora());
            throw new SameEntityTransferException("No se puede transferir a la misma linea y fase.");
        }

        // 2. Adquirir entidades con bloqueo pesimista de escritura
        LineaOpexFaseEntity emisora = lineaFaseRepository.findByIdWithLock(request.idLineaEmisora())
                .filter(e -> e.getEstado() == 1)
                .orElseThrow(() -> new EntityNotFoundException("La línea emisora no existe o está inactiva."));

        LineaOpexFaseEntity receptora = lineaFaseRepository.findByIdWithLock(request.idLineaReceptora())
                .filter(e -> e.getEstado() == 1)
                .orElseThrow(() -> new EntityNotFoundException("La línea receptora no existe o está inactiva."));

        // 3. Regla RN-MAS-022: Control de Sobregiro en la Emisora
        BigDecimal disponibleEmisora = emisora.getPresupuestoBase().subtract(
                emisora.getMontoReal().add(emisora.getMontoProyectado())
        );

        if (request.montoTransferir().compareTo(disponibleEmisora) > 0) {
            log.warn("Saldo insuficiente en emisora. Disponible: {}, Requerido: {}",
                    disponibleEmisora, request.montoTransferir());
            throw new FinancialOverdraftException("No existe el monto suficiente.");
        }

        // 4. Débito y Crédito Atómicos
        emisora.setPresupuestoBase(emisora.getPresupuestoBase().subtract(request.montoTransferir()));
        emisora.setIdUsuarioModificacion(idUsuarioSesion);

        receptora.setPresupuestoBase(receptora.getPresupuestoBase().add(request.montoTransferir()));
        receptora.setIdUsuarioModificacion(idUsuarioSesion);

        lineaFaseRepository.save(emisora);
        lineaFaseRepository.save(receptora);

        // 5. Auditoría Inmutable en Bitácora (RN-GLO-001)
        LineaOpexFaseTransferenciaEntity bitacora = LineaOpexFaseTransferenciaEntity.builder()
                .idLineaEmisora(emisora.getIdLineaOpexFase())
                .idLineaReceptora(receptora.getIdLineaOpexFase())
                .montoTransferido(request.montoTransferir())
                .idUsuarioRegistro(idUsuarioSesion)
                .build();

        LineaOpexFaseTransferenciaEntity guardado = transferenciaRepository.save(bitacora);

        BigDecimal nuevoSaldoEmisora = disponibleEmisora.subtract(request.montoTransferir());
        BigDecimal nuevoSaldoReceptora = receptora.getPresupuestoBase().subtract(
                receptora.getMontoReal().add(receptora.getMontoProyectado())
        );

        log.info("Transferencia id: {} completada con éxito", guardado.getIdTransferencia());

        return new TransferenciaPresupuestoResponse(
                guardado.getIdTransferencia(),
                guardado.getIdLineaEmisora(),
                guardado.getIdLineaReceptora(),
                guardado.getMontoTransferido(),
                nuevoSaldoEmisora,
                nuevoSaldoReceptora,
                guardado.getFechaRegistro(),
                idUsuarioSesion,
                "Transferencia presupuestal exitosa."
        );
    }
}
```

---

## 6. Seguridad, Autenticación y Autorización (OAuth2 / RBAC)
- **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:transfer')")
  ```
- **Auditoría Transaccional:** Se registra inmutablemente el usuario del Security Context en la bitácora `lineaopex_fase_transferencia`.

---

## 7. Lineamientos CoE y Arquitectura Empresarial
- **Gobierno API:**
  - Endpoint REST orientado a acción de negocio (`/presupuesto/lineas-fases/transferir`).
  - Mapeo de errores de validación de negocio a HTTP 422 Unprocessable Entity bajo RFC 7807 (`ProblemDetail`).
- **CoE Concurrencia y Resiliencia:** Bloqueo pesimista `SELECT ... FOR UPDATE` para garantizar atomicidad e integridad ACID absoluta frente a concurrencia elevada.

---

## 8. Estrategia de Pruebas Unitarias y de Integración
1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   - Validación de lanzamiento de `SameEntityTransferException` ante emisor y receptor idénticos.
   - Validación de lanzamiento de `FinancialOverdraftException` cuando el monto solicitado excede el disponible.
   - Validación de débito y crédito matemáticos correctos.
2. **Pruebas de Integración (Testcontainers PostgreSQL):**
   - Simulación de dos hilos concurrentes transfiriendo desde la misma línea para verificar que el bloqueo pesimista serializa las transacciones y previene sobregiro.

---

## 9. Matriz de Trazabilidad Técnica

| Componente Técnico | Identificador / Ubicación | Propósito / Regla de Negocio Satisfecha |
| :--- | :--- | :--- |
| **Controlador** | `TransferenciaPresupuestoController` | Exposición REST y control RBAC (`RN-GLO-002`). |
| **Servicio** | `TransferenciaPresupuestoServiceImpl` | Orquestación atómica débito/crédito y validaciones (`RN-MAS-022`). |
| **Excepción 422** | `FinancialOverdraftException` | Mapeo HTTP 422 RFC 7807 (`MSG-MAS-LNF-002`). |
| **Excepción 422** | `SameEntityTransferException` | Mapeo HTTP 422 RFC 7807 (`MSG-MAS-LNF-003`). |
| **Bitácora DB** | `lineaopex_fase_transferencia` | Tabla inmutable de trazabilidad histórica (`RN-GLO-001`). |

---

## 10. Plan de Despliegue y Rollback
- **Estrategia:** Despliegue continuo Canary / Rolling Update mediante pipeline GitLab CI/CD.
- **Rollback:** Reversión transparente a la versión previa de la imagen Docker en Amazon ECR.

