# Especificación Técnica: HU-MAS-064 - Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable

## 1. Identificación y Metadatos Técnicos
- **Código de Historia:** HU-MAS-064
- **Título Técnico:** Implementación de Endpoint REST DELETE para Baja Lógica de Enlaces Subproyecto - Línea OPEX
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084)
- **Bounded Context:** `presupuesto` (Subdominio: Finanzas OPEX y Enlaces de Subproyecto)
- **Stack Tecnológico:** Java 21 LTS, Spring Boot 3.3.x, Spring Data JPA, Hibernate 6, PostgreSQL 16 (Amazon Aurora Serverless v2), Flyway Migration, OpenAPI 3.0.
- **Protocolo de Comunicación:** REST sincrónico sobre HTTPS.
- **Endpoint Principal:** `DELETE /presupuesto/subproyectos-lineas/{idAsignacion}`
- **Operación Legacy Equivalente:** `/getLineaOpexFaseSubproyecto/delete` (PHP / CodeIgniter).

---

## 2. Arquitectura de Integración y Diagrama de Secuencia E2E

### 2.1 Flujo de Ejecución Técnica E2E
El frontend (Angular 18+) invoca una petición HTTP `DELETE` hacia el microservicio pasando el identificador de la asignación en la URL (`idAsignacion`) con token Bearer JWT. El API Gateway / Security Filter valida el scope `mas_despliegue:presupuesto:subproyecto_linea:delete`. El microservicio verifica la existencia de la relación en estado activo (`estado = 1`), ejecuta la baja lógica (*Soft Delete*) actualizando `estado = 0`, el timestamp de modificación y el identificador del usuario que cancela (`RN-GLO-001`). Tras la actualización, se retorna un payload HTTP 200 OK estructurado y la señal reactiva del frontend remueve la fila sin recargar la página.

### 2.2 Diagrama de Secuencia Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Clic en icono icnAccionDesvincularFila (id: 4501)
    FE->>FE: Despliega modal de confirmación con MSG-MAS-CNF-064
    User->>FE: Clic en btnConfirmarDesvinculacion
    FE->>AGW: DELETE /api/v1/presupuesto/subproyectos-lineas/4501 (Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:subproyecto_linea:delete'
    AGW->>MS: Enruta petición con usuario propagado en headers

    MS->>DB: SELECT * FROM subproyecto_lineaopex_combinatoria WHERE id_asignacion = 4501 AND estado = 1
    DB-->>MS: Retorna entidad activa

    alt Si el registro no existe o ya está inactivo
        MS-->>FE: HTTP 404 Not Found (RFC 7807)
        FE-->>User: Despliega alerta de entidad no encontrada
    else Registro activo encontrado
        MS->>DB: UPDATE subproyecto_lineaopex_combinatoria SET estado = 0, fecha_modificacion = NOW(), id_usuario_modificacion = :user WHERE id_asignacion = 4501
        DB-->>MS: Confirmación de actualización (1 fila afectada)
        MS-->>AGW: HTTP 200 OK (DesvinculacionSubproyectoResponse)
        AGW-->>FE: HTTP 200 OK
        FE->>FE: Cierra modal, emite MSG-MAS-SUC-064 y remueve fila de la grilla
        FE-->>User: Despliega Toast oficial de éxito
    end
```

---

## 3. Contratos de Interfaz OpenAPI 3.0

```yaml
openapi: 3.0.3
info:
  title: API de Desvinculación de Enlaces Subproyecto - Línea OPEX
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue - Operación para baja lógica controlada de relaciones presupuestarias.
paths:
  /presupuesto/subproyectos-lineas/{idAsignacion}:
    delete:
      summary: Desvincular lógicamente un Subproyecto de su Línea OPEX y Combinatoria Contable
      operationId: desvincularSubproyectoLinea
      tags:
        - Presupuesto OPEX
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:subproyecto_linea:delete
      parameters:
        - name: idAsignacion
          in: path
          required: true
          description: Identificador numérico de la asignación a desvincular.
          schema:
            type: integer
            format: int64
            example: 4501
      responses:
        '200':
          description: Desvinculación lógica completada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DesvinculacionSubproyectoResponse'
        '404':
          description: Asignación no encontrada o ya inactiva.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '500':
          description: Error interno del servidor al procesar la desvinculación.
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
    DesvinculacionSubproyectoResponse:
      type: object
      properties:
        idAsignacion:
          type: integer
          format: int64
          example: 4501
        estado:
          type: integer
          example: 0
          description: Estado actualizado (0 = Inactivo).
        mensaje:
          type: string
          example: 'Enlace de subproyecto desvinculado exitosamente.'
        fechaDesvinculacion:
          type: string
          format: date-time
          example: '2026-11-11T17:50:00Z'
        idUsuarioCancela:
          type: string
          example: 'calvarado'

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
          example: 'https://api.telefonica.com/errors/not-found'
        title:
          type: string
          example: 'Not Found'
        status:
          type: integer
          example: 404
        detail:
          type: string
          example: 'La asignación especificada no existe o ya se encuentra inactiva.'
        instance:
          type: string
          example: '/api/v1/presupuesto/subproyectos-lineas/4501'
```

---

## 4. Modelos de Dominio y Persistencia (DDL y JPA)

### 4.1 Sentencia SQL de Actualización Lógica (Aurora PostgreSQL)
```sql
-- Actualización atómica con verificación de estado activo
UPDATE subproyecto_lineaopex_combinatoria
SET estado = 0,
    fecha_modificacion = CURRENT_TIMESTAMP,
    id_usuario_modificacion = :idUsuarioSesion
WHERE id_asignacion = :idAsignacion
  AND estado = 1;
```

> **Nota sobre el Índice Único:** Como el índice único condicional está definido como:
> ```sql
> CREATE UNIQUE INDEX uq_subproyecto_linea_comb_activo
>     ON subproyecto_lineaopex_combinatoria (id_subproyecto, id_linea_opex_fase, id_combinatoria)
>     WHERE estado = 1;
> ```
> Al pasar `estado` a `0`, la clave única se libera automáticamente, permitiendo que en el futuro el subproyecto pueda ser vuelto a vincular a la misma línea si el negocio así lo requiere, manteniendo intacto el registro histórico previo.

---

## 5. Lógica de Aplicación y Servicios (Spring Boot 3 / Java 21)

### 5.1 DTOs en Java 21 Records
```java
package com.telefonica.masdespliegue.presupuesto.application.dto;

import java.time.Instant;

public final class DesvinculacionSubproyectoDto {

    public record DesvinculacionSubproyectoResponse(
        Long idAsignacion,
        Integer estado,
        String mensaje,
        Instant fechaDesvinculacion,
        String idUsuarioCancela
    ) {}
}
```

### 5.2 Capa de Servicio e Implementación de Reglas
```java
package com.telefonica.masdespliegue.presupuesto.application.service.impl;

import com.telefonica.masdespliegue.common.exception.EntityNotFoundException;
import com.telefonica.masdespliegue.presupuesto.application.dto.DesvinculacionSubproyectoDto.*;
import com.telefonica.masdespliegue.presupuesto.application.service.DesvinculacionSubproyectoService;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity.SubproyectoLineaOpexCombinatoriaEntity;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.SubproyectoLineaOpexCombinatoriaRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class DesvinculacionSubproyectoServiceImpl implements DesvinculacionSubproyectoService {

    private final SubproyectoLineaOpexCombinatoriaRepository repository;

    @Override
    @Transactional
    public DesvinculacionSubproyectoResponse desvincularSubproyecto(Long idAsignacion, String idUsuarioSesion) {
        log.info("Iniciando desvinculación de asignación id: {} por usuario: {}", idAsignacion, idUsuarioSesion);

        SubproyectoLineaOpexCombinatoriaEntity entity = repository.findByIdAsignacionAndEstado(idAsignacion, 1)
                .orElseThrow(() -> {
                    log.warn("Asignación id: {} no encontrada o ya inactiva", idAsignacion);
                    return new EntityNotFoundException("La asignación especificada no existe o ya se encuentra inactiva.");
                });

        Instant ahora = Instant.now();
        entity.setEstado(0);
        entity.setFechaModificacion(ahora);
        entity.setIdUsuarioModificacion(idUsuarioSesion);

        repository.save(entity);

        log.info("Asignación id: {} desvinculada exitosamente (Soft Delete)", idAsignacion);

        return new DesvinculacionSubproyectoResponse(
                entity.getIdAsignacion(),
                entity.getEstado(),
                "Enlace de subproyecto desvinculado exitosamente.",
                ahora,
                idUsuarioSesion
        );
    }
}
```

---

## 6. Seguridad, Autenticación y Autorización (OAuth2 / RBAC)
- **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:subproyecto_linea:delete')")
  ```
- **Auditoría Transaccional:** El usuario cancelador se extrae del token OAuth2 autenticado y se persiste en `id_usuario_modificacion` sin posibilidad de manipulación manual.

---

## 7. Lineamientos CoE y Arquitectura Empresarial
- **Gobierno API:**
  - Método estándar HTTP `DELETE` con identificador en el path.
  - Retorno HTTP 200 con payload informativo y marcas de tiempo UTC.
- **CoE Observabilidad:**
  - Registro de métrica Micrometer: `counter("presupuesto.subproyecto_linea.desvinculaciones", "resultado", "exito")`.
  - Logging estructurado con `traceId` propagado hacia Amazon CloudWatch / X-Ray.
- **CoE Seguridad & Resiliencia:**
  - Garantía de Soft Delete para trazabilidad financiera y regulatoria.

---

## 8. Estrategia de Pruebas Unitarias y de Integración
1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   - Comprobación de cambio de estado a 0 y guardado con fecha y usuario de modificación.
   - Validación de lanzamiento de `EntityNotFoundException` para asignaciones inexistentes o previamente inactivadas.
2. **Pruebas de Integración (Testcontainers PostgreSQL):**
   - Validación de la ejecución del UPDATE y comprobación de liberación del índice único condicional `uq_subproyecto_linea_comb_activo`.

---

## 9. Matriz de Trazabilidad Técnica

| Componente Técnico | Identificador / Ubicación | Propósito / Regla de Negocio Satisfecha |
| :--- | :--- | :--- |
| **Endpoint REST** | `DELETE /presupuesto/subproyectos-lineas/{idAsignacion}` | Operación de baja lógica expuesta a la consola. |
| **Controlador** | `DesvinculacionSubproyectoController` | Exposición OpenAPI y control de scopes RBAC (`RN-GLO-002`). |
| **Servicio** | `DesvinculacionSubproyectoServiceImpl` | Orquestación de la baja lógica inmutable (`RN-GLO-001`, `RN-MAS-022`). |
| **Repositorio** | `SubproyectoLineaOpexCombinatoriaRepository` | Consulta por ID y estado activo, y guardado de entidad. |
| **Base de Datos** | `subproyecto_lineaopex_combinatoria` | Tabla física en Aurora PostgreSQL. |

---

## 10. Plan de Despliegue y Rollback
- **Estrategia:** Despliegue continuo Canary / Rolling Update mediante pipeline GitLab CI/CD.
- **Rollback:** Reversión transparente del servicio sin impacto en bases de datos.

