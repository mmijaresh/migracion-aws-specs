---
id: HU-FIJ-223
title: "Especificación Técnica: Inspección de Hijos y Habilitación Condicional de Edición"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-223 — Especificación Técnica: Inspección de Hijos y Habilitación Condicional de Edición

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_observacion.php::lstItemplanHijoObs`

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica se apega a los lineamientos CoE y al estándar Target Spring Boot AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Modal** | Angular 18+ / Angular Material `MatDialog` | Componente modal reactivo con Signals para renderizado de la grilla de 10 columnas y cálculo de totales. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación criptográfica de tokens JWT Bearer y enrutamiento hacia la VPC privada. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio hexagonal con Spring Security, Spring Data JPA y manejo de excepciones `@RestControllerAdvice`. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Consultas relacionales optimizadas con índices B-Tree sobre llaves foráneas y condiciones de rechazo. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Registro de eventos de auditoría para inspección técnica de expedientes observados. |
| **Observabilidad** | OpenTelemetry / AWS CloudWatch / Micrometer | Métricas de latencia de consulta modal, tasa de errores HTTP y trazabilidad distribuida W3C. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope para Carga de Hijos Observados:** `fija:observacion_itemplan_madre:read`
* **Scope para Redirección a Análisis Económico:** `fija:analisis_economico:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300`

### 2.2 Validación de Permisos y Segregación por Contrata (ABAC)

```java
@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:read')")
public ItemplanMadreHijosObsResponseDTO obtenerHijosObservados(
        @AuthenticationPrincipal Jwt jwt,
        String itemplanMadre) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido en token JWT");
    }

    Long eeccId = null;
    String userRole = jwt.getClaimAsString("custom:role");
    if ("TERRITORIO_INGENIERIA_CONTRATAS".equals(userRole)) {
        eeccId = jwt.getClaim("custom:eecc_id");
        if (eeccId == null) {
            throw new AccessDeniedException("Usuario contrata carece de claim eecc_id");
        }
    }

    return itemplanMadreService.listarHijosObservados(itemplanMadre, eeccId);
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Definición del Endpoint de Consulta de Hijos

```http
GET /api/v1/obras-publicas/itemplan-madre/{itemplanMadre}/hijos-observados
```

#### Path Parameter:
* `itemplanMadre` *(String, obligatorio)*: Código canónico de la obra madre con patrón `^M-[0-9]{2}-[0-9]{2}-[0-9]{3}$`.

#### Cabeceras HTTP:
* `Authorization: Bearer <token_jwt>` *(obligatorio)*
* `X-Correlation-ID: <uuid>` *(opcional, autogenerado si no se envía)*

### 3.2 Respuestas HTTP Oficiales

#### Respuesta Exitosa: `200 OK`
```json
{
  "itemplanMadre": "M-26-10-016",
  "nombreMadre": "REUBICACION DE REDES AV JAVIER PRADO",
  "hijos": [
    {
      "itemplan": "26-1549101018",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MTC",
      "eecc": "DOMINION PERU S.A.C.",
      "estado": "Diseño Ejecutado",
      "costoMo": 12500.00,
      "costoMat": 8900.50,
      "costoTotal": 21400.50,
      "rechazadoDiseno": true,
      "rechazadoOperacion": false,
      "observacionDiseno": "Metrado de canalización excede perfil autorizado",
      "observacionOperacion": null
    },
    {
      "itemplan": "26-1549101019",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MTC",
      "eecc": "DOMINION PERU S.A.C.",
      "estado": "Diseño Ejecutado",
      "costoMo": 9800.00,
      "costoMat": 15400.00,
      "costoTotal": 25200.00,
      "rechazadoDiseno": false,
      "rechazadoOperacion": true,
      "observacionDiseno": null,
      "observacionOperacion": "Interferencia con red matriz de gas natural sin permiso de cruce"
    }
  ],
  "totales": {
    "totalMo": 22300.00,
    "totalMat": 24300.50,
    "granTotal": 46600.50
  }
}
```

#### Respuesta de Recurso No Encontrado: `404 Not Found`
```json
{
  "timestamp": "2026-10-19T17:15:00Z",
  "status": 404,
  "error": "Not Found",
  "errorCode": "MSG-FIJ-653",
  "message": "No se encontraron obras hijas para el ItemPlan Madre especificado.",
  "path": "/api/v1/obras-publicas/itemplan-madre/M-26-10-999/hijos-observados"
}
```

---

## 4. DTOs y Modelos de Datos en Java 21

```java
package com.telefonica.fija.obraspublicas.dto;

import java.math.BigDecimal;
import java.util.List;

public record ItemplanMadreHijosObsResponseDTO(
    String itemplanMadre,
    String nombreMadre,
    List<ItemplanHijoObsDTO> hijos,
    TotalesEconomicosDTO totales
) {}

public record ItemplanHijoObsDTO(
    String itemplan,
    String proyecto,
    String subproyecto,
    String eecc,
    String estado,
    BigDecimal costoMo,
    BigDecimal costoMat,
    BigDecimal costoTotal,
    boolean rechazadoDiseno,
    boolean rechazadoOperacion,
    String observacionDiseno,
    String observacionOperacion
) {}

public record TotalesEconomicosDTO(
    BigDecimal totalMo,
    BigDecimal totalMat,
    BigDecimal granTotal
) {}
```

---

## 5. Modelo Relacional (DDL PostgreSQL Aurora) y Consulta SQL

### 5.1 Tablas Relacionales e Índices

```sql
-- Estructura relacional entre ItemPlan Madre, PlanObra e Historial de Validación
CREATE TABLE IF NOT EXISTS planobra (
    itemplan VARCHAR(20) PRIMARY KEY,
    id_madre BIGINT NOT NULL REFERENCES itemplan_madre(id),
    nombre_plan VARCHAR(255) NOT NULL,
    subproyecto_id BIGINT NOT NULL,
    eecc_id BIGINT NOT NULL,
    estado VARCHAR(30) NOT NULL DEFAULT 'DISEÑO EJECUTADO',
    costo_mo NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    costo_mat NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE
);

CREATE TABLE IF NOT EXISTS itemplan_vali_madre (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL REFERENCES planobra(itemplan),
    itemplan_madre VARCHAR(20) NOT NULL,
    estado_di VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE', -- 'APROBAR', 'RECHAZAR', 'PENDIENTE'
    estado_ope VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE', -- 'APROBAR', 'RECHAZAR', 'PENDIENTE'
    subsanado BOOLEAN NOT NULL DEFAULT FALSE,
    comentario_di TEXT,
    comentario_ope TEXT,
    usuario_valida_di VARCHAR(80),
    usuario_valida_ope VARCHAR(80),
    fecha_valida TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_planobra_madre ON planobra(id_madre);
CREATE INDEX IF NOT EXISTS idx_planobra_eecc ON planobra(eecc_id);
CREATE INDEX IF NOT EXISTS idx_ivm_itemplan ON itemplan_vali_madre(itemplan);
```

### 5.2 Consulta SQL de Hijos y Banderas de Rechazo (`RN-FIJ-017`)

```sql
SELECT 
    p.itemplan,
    p.proyecto,
    sp.nombre_subproyecto AS subproyecto,
    e.nombre_eecc AS eecc,
    p.estado,
    p.costo_mo,
    p.costo_mat,
    (p.costo_mo + p.costo_mat) AS costo_total,
    CASE WHEN v.estado_di = 'RECHAZAR' AND v.subsanado = FALSE THEN TRUE ELSE FALSE END AS rechazado_diseno,
    CASE WHEN v.estado_ope = 'RECHAZAR' AND v.subsanado = FALSE THEN TRUE ELSE FALSE END AS rechazado_operacion,
    v.comentario_di AS observacion_diseno,
    v.comentario_ope AS observacion_operacion
FROM planobra p
INNER JOIN itemplan_madre m ON m.id = p.id_madre
INNER JOIN subproyecto sp ON sp.id = p.subproyecto_id
INNER JOIN eecc e ON e.id = p.eecc_id
LEFT JOIN itemplan_vali_madre v ON v.itemplan = p.itemplan
WHERE m.itemplan_madre = :itemplanMadre
  AND (:eeccId IS NULL OR p.eecc_id = :eeccId)
ORDER BY p.itemplan ASC;
```

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador (EECC o Gestor TDP)
    participant UI as Angular SPA (banIMadreObs)
    participant Modal as MatDialog (#modalItemplanHijosObs)
    participant GW as AWS API Gateway
    participant MS as Core ms-obras-publicas
    participant DB as Aurora PostgreSQL

    Usuario->>UI: Clic en flecha circular 'Ver hijo de Itemplan Madre'
    UI->>GW: GET /api/v1/obras-publicas/itemplan-madre/M-26-10-016/hijos-observados
    Note over UI,GW: Cabecera Authorization: Bearer JWT
    GW->>GW: Validar firma criptográfica y expiración JWT
    GW->>MS: Enrutar con claims inyectados
    
    MS->>MS: Validar scope 'fija:observacion_itemplan_madre:read' y permiso 300
    alt Usuario Contrata (EECC)
        MS->>MS: Filtrar por claim custom:eecc_id
    else Gestor TDP / Soporte
        MS->>MS: Consulta global de hijos
    end

    MS->>DB: Consultar tramos, costos MO/MAT y banderas de rechazo en validación
    DB-->>MS: Retorna lista de tramos e historial de rechazos
    MS->>MS: Computar totales matemáticos acumulados (MO, MAT, Gran Total)
    MS-->>GW: 200 OK con ItemplanMadreHijosObsResponseDTO
    GW-->>UI: Payload JSON estructurado
    
    UI->>Modal: Inicializa y abre diálogo modal con grilla de 10 columnas
    Modal->>Modal: Evalúa banderas booleanas 'rechazadoDiseno' y 'rechazadoOperacion'
    Note over Modal: Habilita lápiz ÚNICAMENTE en la columna rechazada (RN-FIJ-017)
    Modal-->>Usuario: Renderiza modal interactivo con totales al pie

    opt Clic en Lápiz Habilitado
        Usuario->>Modal: Clic en lápiz de Diseño u Operación
        Modal->>UI: Abre modal de sustento (#modalObs - HU-FIJ-224)
    end

    opt Clic en Botón de Análisis Económico ($)
        Usuario->>Modal: Clic en botón '$'
        Modal->>Modal: Evaluar scope 'fija:analisis_economico:read' (RN-FIJ-020)
        alt Autorizado
            Modal->>UI: Redirige a /getAnalisisEconomico?itemplan=[codigo]
        else Denegado
            Modal-->>Usuario: Alerta de permiso requerido MSG-FIJ-692
        end
    end
```

---

## 7. Eventos Asíncronos y Trazabilidad (Apache Kafka)

Al consultar el desglose de obras hijas, el microservicio emite un evento de auditoría hacia el tópico corporativo:

* **Tópico Kafka:** `telecom.fija.obraspublicas.trazabilidad.v1`
* **Key:** Código del Itemplan Madre consultado
* **Payload JSON:**

```json
{
  "eventId": "f81a7b32-9c44-42b1-b921-884102ba0034",
  "eventType": "com.telefonica.fija.obraspublicas.inspeccion_hijos_observados",
  "timestamp": "2026-10-19T17:15:30Z",
  "userId": "JPEREZG",
  "userRole": "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR",
  "itemplanMadre": "M-26-10-016",
  "totalHijosRecuperados": 2,
  "granTotalEconomico": 46600.50
}
```

---

## 8. Observabilidad, Métricas CoE y Health Checks

### 8.1 Métricas Micrometer / Prometheus
* `obras_publicas.hijos_observados.query.time`: Tiempo de respuesta de la consulta SQL de tramos observados.
* `obras_publicas.hijos_observados.count`: Cantidad de obras hijas recuperadas por expediente madre.
* `obras_publicas.analisis_economico.click.count`: Frecuencia de clics en el botón `$` discriminado por estatus de autorización.

### 8.2 Health Checks (`/actuator/health`)
* `db.ping`: Verificación de latencia relacional hacia Aurora PostgreSQL.
* `kafka.ping`: Conexión activa con el clúster MSK.

---

## 9. Quality Gates Técnicos

1. **Pruebas Unitarias:** Cobertura JaCoCo superior al 85% en servicios, mapper DTO y controladores.
2. **Pruebas de Componente Angular:** Verificación con Jasmine/Karma de que `icnEditarDiseno` e `icnEditarOperacion` solo se renderizan en el DOM cuando la bandera respectiva es `true`.
3. **Validación de Precisión Decimal:** Pruebas unitarias asegurando que los cálculos de totales evitan problemas de redondeo binario IEEE 754 mediante el uso estricto de `BigDecimal`.
4. **Análisis Estático SonarQube:** 0 vulnerabilidades, 0 code smells críticos y deuda técnica $< 5\%$.
