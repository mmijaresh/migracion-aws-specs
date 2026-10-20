---
id: HU-FIJ-239
title: "Especificación Técnica: Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Técnica: HU-FIJ-239 — Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo transaccional ACID y diagramas de interacción para la culminación del registro de obras públicas (`/getRegItemOp` y `/getRegItemOp?zona=true`), formalizando el guardado definitivo del **Itemplan Hijo** vinculado al **ItemPlan Madre** bajo la Épica Madre **HL-133** y Bounded Context **Obras Públicas**.

Este microservicio sustituye la lógica monolítica legacy de persistencia contenida en `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::createplanobraop`, migrándola hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)**. Implementa el ciclo de vida canónico de alta: **generación del código en estado `PRE-REGISTRO` y transición automática e inmediata al estado `DISEÑO`** (`RN-FIJ-OP-04`), garantizando la validación estricta de cronograma (`RN-FIJ-OP-03`) y la consistencia de contratas (`RN-FIJ-OP-01` / `RN-FIJ-OP-02`).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-obras-publicas-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Seguridad y JWT:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Trazabilidad y Métricas:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot)

```yaml
fija:
  obras-publicas:
    alta-itemplan:
      fase-activa: "2026"
      prefijo-fase: "26-"
      estado-inicial: "PRE-REGISTRO"
      estado-pase-automatico: "DISEÑO"
      max-reintentos-colision-codigo: 3
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.transaccional` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 1000 ms. (Severidad: Crítica). | Alertar en CloudWatch y activar reintentos transaccionales. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Falla en validación JWKS con AWS Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |
| `sequence.generator` | `ItemplanSequenceHealthCheck` | `UP` | Colisión en generación aleatoria > 3 reintentos. (Severidad: Alta). | Reinicializar generador con semilla basada en microsegundos. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El alta transaccional opera bajo una frontera atómica delimitada por `@Transactional(isolation = Isolation.READ_COMMITTED)`:

$$\text{Cliente Angular 18} \xrightarrow{\text{POST /itemplan-hijo}} \text{Spring Security (Write Scope)} \xrightarrow{\text{Validar Cronograma + SoD}} \text{Servicio Transaccional}$$
$$\implies \text{Insert(PRE-REGISTRO)} \xrightarrow{\text{Auto-Transition}} \text{Update(DISEÑO)} \xrightarrow{\text{Audit Log}} \text{HTTP 201 Created}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-692: Acceso denegado: No cuenta con el permiso requerido para esta acción.`
* `Validación Cronograma`: code--> `400`:message->`MSG-FIJ-701: Verificar la fecha ingresada.`
* `Validación Campos Obligatorios`: code--> `400`:message->`MSG-FIJ-704: Debe completar todos los campos obligatorios del formulario.`
* `Discrepancia Contrata Estándar`: code--> `422`:message->`MSG-FIJ-702: La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre.`
* `Alta Exitosa`: code--> `201`:message->`MSG-FIJ-703: Se ha creado con éxito el ITEMPLAN [CÓDIGO]` (Registros correctos: 1).

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Permitidos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/obras-publicas/itemplan-hijo` | `POST` | `fija:registro_itemplan_op:write` | Persiste el nuevo Itemplan Hijo, valida cronograma (`RN-FIJ-OP-03`), autogenera código y ejecuta el doble ciclo de estado `PRE-REGISTRO` $\rightarrow$ `DISEÑO` (`RN-FIJ-OP-04`). |

---

## 6. Esquema de Payloads JSON

### 6.1 Request Payload: POST /itemplan-hijo

```json
{
  "itemplanMadre": "M-26-10-016",
  "idSubproyecto": 101,
  "idCentral": 45,
  "idEmpresaColab": 8,
  "idEmpresaElectrica": 3,
  "latitud": -12.121540,
  "longitud": -77.029810,
  "nombrePlan": "M-26-10-016 - MIRAFLORES - TRAMO 01",
  "fechaInicio": "2026-10-25",
  "fase": "2026",
  "modalidadSinRestriccion": false
}
```

### 6.2 Response 201 Created: POST /itemplan-hijo (`MSG-FIJ-703`)

```json
{
  "itemplan": "26-1549101018",
  "itemplanMadre": "M-26-10-016",
  "estado": "DISEÑO",
  "estadoAnterior": "PRE-REGISTRO",
  "status": "OK",
  "count": 1,
  "message": "Se ha creado con éxito el ITEMPLAN 26-1549101018"
}
```

### 6.3 Response 400 Bad Request: Fecha Retroactiva (`MSG-FIJ-701`)

```json
{
  "timestamp": "2026-10-20T00:20:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-FIJ-701",
  "message": "Verificar la fecha ingresada",
  "details": {
    "fechaIngresada": "2026-10-15",
    "fechaActualSistema": "2026-10-20",
    "regla": "RN-FIJ-OP-03"
  },
  "path": "/api/v1/obras-publicas/itemplan-hijo"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Modo | Protocolo | Propósito |
|---|:---:|:---:|---|
| `planobra` | Síncrono | JDBC / PostgreSQL | Inserción inicial en `PRE-REGISTRO` y transición a `DISEÑO`. |
| `planobra_detalle` | Síncrono | JDBC / PostgreSQL | Almacenamiento de coordenadas, empresa eléctrica y fecha prevista. |
| `trazabilidad_obra` | Síncrono | JDBC / PostgreSQL | Auditoría inmutable de estados y usuario creador. |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Tabla Principal de Obras de Red Fija (PlanObra)
CREATE TABLE IF NOT EXISTS fija_obras_publicas.planobra (
    itemplan VARCHAR(20) PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL REFERENCES fija_obras_publicas.itemplan_madre(itemplan_madre),
    id_subproyecto INT NOT NULL REFERENCES fija_catalogo.subproyecto(id_subproyecto),
    id_central INT NOT NULL REFERENCES fija_catalogo.central(id_central),
    id_empresa_colab INT NOT NULL REFERENCES fija_catalogo.empresa_colaboradora(id_empresa_colab),
    id_empresa_electrica INT NOT NULL REFERENCES fija_catalogo.empresa_electrica(id_empresa_electrica),
    nombre_plan VARCHAR(250) NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_prevista_ejecucion DATE NOT NULL,
    fase VARCHAR(10) NOT NULL,
    estado VARCHAR(30) NOT NULL DEFAULT 'PRE-REGISTRO',
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_cronograma_no_retroactivo CHECK (fecha_inicio >= CURRENT_DATE)
);

-- Tabla de Detalle Geoespacial de la Obra
CREATE TABLE IF NOT EXISTS fija_obras_publicas.planobra_detalle_geo (
    itemplan VARCHAR(20) PRIMARY KEY REFERENCES fija_obras_publicas.planobra(itemplan) ON DELETE CASCADE,
    latitud NUMERIC(10, 6) NOT NULL,
    longitud NUMERIC(10, 6) NOT NULL,
    jefatura VARCHAR(100),
    zonal VARCHAR(50)
);

-- Tabla de Trazabilidad y Auditoría de Estados
CREATE TABLE IF NOT EXISTS fija_auditoria.trazabilidad_obra (
    id_trazabilidad SERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL,
    estado_anterior VARCHAR(30),
    estado_nuevo VARCHAR(30) NOT NULL,
    id_usuario VARCHAR(50) NOT NULL,
    comentario TEXT,
    fecha_transicion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices de Rendimiento
CREATE INDEX IF NOT EXISTS idx_planobra_madre ON fija_obras_publicas.planobra(itemplan_madre);
CREATE INDEX IF NOT EXISTS idx_planobra_estado ON fija_obras_publicas.planobra(estado);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Formulario Angular 18+
    participant Gateway as API Gateway (Kong / AWS)
    participant Core as Backend Spring Boot 3
    participant DB as Aurora PostgreSQL

    Note over Gestor,DB: Fase 1: Solicitud de Guardado Transaccional
    Gestor->>UI: Clic en botón azul "Guardar Datos"
    UI->>UI: Validar campos obligatorios y formato de fecha
    UI->>Gateway: POST /api/v1/obras-publicas/itemplan-hijo (Payload)
    Gateway->>Core: Validar JWT (Scope fija:registro_itemplan_op:write)

    Note over Core: Fase 2: Validaciones de Negocio Bloqueantes
    Core->>Core: Validar fechaInicio >= fechaActual (RN-FIJ-OP-03)
    alt Fecha Retroactiva
        Core-->>Gateway: HTTP 400 Bad Request (MSG-FIJ-701)
        Gateway-->>UI: HTTP 400 Bad Request
        UI-->>Gestor: Despliega Alerta: "Verificar la fecha ingresada"
    end

    alt Modalidad Estándar
        Core->>Core: Validar EECC Hijo == EECC Madre (RN-FIJ-OP-01)
        alt Discrepancia de Contrata
            Core-->>Gateway: HTTP 422 Unprocessable Entity (MSG-FIJ-702)
            Gateway-->>UI: HTTP 422 Unprocessable Entity
            UI-->>Gestor: Despliega Alerta: "La EECC del Itemplan hijo debe ser igual..."
        end
    end

    Note over Core,DB: Fase 3: Doble Transacción y Pase a DISEÑO (RN-FIJ-OP-04)
    Core->>Core: Autogenerar Código Canónico: [FASE]-[10 DÍGITOS] (ej: 26-1549101018)
    Core->>DB: INSERT INTO planobra VALUES (..., estado='PRE-REGISTRO')
    Core->>DB: UPDATE planobra SET estado='DISEÑO' WHERE itemplan='26-1549101018'
    Core->>DB: INSERT INTO trazabilidad_obra VALUES ('PRE-REGISTRO' -> 'DISEÑO')
    DB-->>Core: Transacción Confirmada (Commit ACID)

    Core-->>Gateway: HTTP 201 Created: { itemplan: "26-1549101018", status: "OK", count: 1 }
    Gateway-->>UI: HTTP 201 Created

    Note over UI,Gestor: Fase 4: Notificación Modal Exitosa
    UI-->>Gestor: Desplegar Modal con Check Verde (MSG-FIJ-703):<br>"Se ha creado con éxito el ITEMPLAN 26-1549101018"<br>"Registros correctos: 1"
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API:**
  * Uso de verbo HTTP POST con recurso en singular kebab-case (`/itemplan-hijo`).
  * Respuestas normalizadas con ProblemDetail (RFC 7807) para errores 400 y 422.
* **CoE Seguridad & DevSecOps:**
  * Anotación `@PreAuthorize("hasAuthority('fija:registro_itemplan_op:write')")` que bloquea peticiones de perfiles SoD excluidos (`TERRITORIO_INGENIERIA_CONTRATAS`).
  * Restricción a nivel de base de datos (`CHECK (fecha_inicio >= CURRENT_DATE)`) como defensa en profundidad.
* **CoE Observabilidad:**
  * Métrica Micrometer `counter("obras_publicas.itemplan_hijo.creados", "fase", "2026", "subproyecto", "MTC")`.
  * Logs estructurados JSON con campos `traceId`, `itemplan`, `itemplanMadre` y `usuario`.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:**
  - [x] Contrato OpenAPI 3.0 definido para persistencia del hijo y doble estado.
  - [x] Modelo DDL relacional y de auditoría documentado para Aurora PostgreSQL.
  - [x] Diagrama de secuencia E2E estructurado con sintaxis nativa poka-yoke.
* **DoD Técnico:**
  - [ ] Cobertura de pruebas unitarias y de integración transaccional $\ge 85\%$.
  - [ ] Validación de unicidad de código ante pruebas de estrés con colisión concurrente nula.
  - [ ] Análisis SonarQube con 0 vulnerabilidades bloqueantes o críticas.
  - [ ] Despliegue validado en ambiente Staging con paso automático a `DISEÑO`.
