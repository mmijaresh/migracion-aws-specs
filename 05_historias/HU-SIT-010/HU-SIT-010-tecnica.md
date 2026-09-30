---
id: HU-SIT-010-tecnica
title: Especificación Técnica -- Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-038
  - RN-SIT-063
  - RN-SIT-064
  - RN-SIT-065
  - RN-SIT-066
  - RN-SIT-067
  - RN-SIT-068
  - RN-SIT-069
  - RN-SIT-070
  - RN-SIT-071
  - RN-SIT-083
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-010 -- Especificación Técnica
## Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la agrupación y gestión jerárquica de códigos únicos similares en el microservicio `ms-sites-inventory`.
El componente garantiza la unicidad del nodo principal mediante restricciones de integridad en base de datos, ejecuta la cascada transaccional que conmuta los códigos secundarios a inactivos e inoperativos, gestiona la desvinculación atómica y notifica mutaciones de topología a Kafka MSK.

```
            [ Angular 17+ Client (Modal Edición) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── SimilaresClusterController
              ├── ClusterTopologyEngine
              │    ├── AntiSelfReferenceValidator (RN-SIT-063)
              │    ├── SingleClusterMembershipValidator (RN-SIT-064)
              │    └── PrincipalHierarchyResolver (RN-SIT-065)
              └── SimilaresCascadeService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora ]  [ Kafka MSK Topic ]
         - sitio_grupo_similar   hublean.sites-inventory.
         - sitio_grupo_miembro   cluster-similares-actualizado.v1
         - sitio_codigo_unico
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/sitios/{idSitio}/similares` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Scope Requerido** | `SCOPE_sites-inventory:sitio:similares` | RBAC para `ROLE_ADMIN` y `ROLE_DESPLIEGUE_MOVIL_GESTOR` |
| **Topic Kafka** | `hublean.sites-inventory.cluster-similares-actualizado.v1` | Particionado por `idGrupo`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: No se crean ni modifican agrupaciones. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia de clúster. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{SimilaresClusterController}: code--> 200:message->MSG-SIT-SUC-001: El código unico se ha actualizado correctamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece del permiso para editar códigos únicos similares.`
4. `{AntiSelfReferenceValidator}: code--> 422:message->MSG-SIT-ERR-024: Autorreferencia no permitida: un sitio no puede ser similar de sí mismo.`
5. `{SingleClusterMembershipValidator}: code--> 409:message->MSG-SIT-ERR-025: Conflicto: uno de los sitios seleccionados ya pertenece a otro clúster de similares.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint 1: Vincular o Actualizar Clúster de Similares
* **Ruta:** `PUT /api/v1/sites-inventory/sitios/{idSitio}/similares`
* **Consumes:** `application/json`
* **Produces:** `application/json`

### Endpoint 2: Desvincular Código Único del Clúster
* **Ruta:** `DELETE /api/v1/sites-inventory/sitios/{idSitio}/similares`
* **Consumes:** `N/A`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body (Vincular Clúster con Principal)
```json
{
  "esSimilar": true,
  "esPrincipal": true,
  "codigosSimilaresIds": [10453, 10454]
}
```

### 6.2 Response 200 OK (Vinculación Exitosa con Cascada)
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha actualizado correctamente.",
  "idGrupo": "grp-sim-99012",
  "idPrincipal": 10452,
  "secundariosActualizados": [10453, 10454],
  "estadoSecundarios": {
    "estadoGlobal": "INACTIVO",
    "operatividadGlobal": "INOPERATIVO"
  }
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos** | Tablas `sitio_grupo_similar`, `sitio_grupo_miembro` | Gestión relacional del clúster `@Transactional`. | Inmediata (ACID) |
| **Base de Datos** | Tabla `sitio_codigo_unico` | Cascada atómica de inactividad/inoperatividad sobre secundarios. | Inmediata (ACID) |
| **Kafka MSK** | Topic `hublean.sites-inventory.cluster-similares-actualizado.v1` | Notificación del clúster para desduplicación en mapas de red. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (Clúster de Similares)

```sql
-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_grupo_similar (
    id_grupo UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_sitio_principal BIGINT UNIQUE NOT NULL REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_grupo_miembro (
    id_grupo UUID NOT NULL REFERENCES sites_inventory.sitio_grupo_similar(id_grupo) ON DELETE CASCADE,
    id_sitio BIGINT NOT NULL UNIQUE REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    es_principal BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_grupo, id_sitio)
);

CREATE INDEX IF NOT EXISTS idx_grupo_miembro_sitio 
    ON sites_inventory.sitio_grupo_miembro(id_sitio);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Despliegue (Frontend)
    participant API as SimilaresClusterController
    participant Val as ClusterTopologyEngine
    participant Svc as SimilaresCascadeService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: PUT /sitios/10452/similares {esPrincipal: true, codigos: [10453, 10454]}
    API->>Val: validarAntiAutorreferencia(10452, [10453, 10454])
    Val-->>API: Sin autorreferencia (OK)

    API->>Val: verificarPertenenciaUnica([10453, 10454])
    Val->>DB: SELECT COUNT(*) FROM sitio_grupo_miembro WHERE id_sitio IN (10453, 10454)
    DB-->>Val: 0 (No pertenecen a otro grupo)

    API->>Svc: persistirClusterYCascada(10452, [10453, 10454])
    rect rgb(245, 243, 255)
        Note over Svc,DB: Transacción Atómica Relacional
        Svc->>DB: INSERT INTO sitio_grupo_similar (idPrincipal = 10452)
        Svc->>DB: INSERT INTO sitio_grupo_miembro (10452: Principal, 10453: Secundario, 10454: Secundario)
        Svc->>DB: UPDATE sitio_codigo_unico SET estado = 'INACTIVO', operatividad = 'INOPERATIVO' WHERE id_sitio IN (10453, 10454)
        Svc->>DB: INSERT INTO sitio_auditoria_log (canal = 'SIMILARES_CASCADE')
    end

    Svc->>MSK: Publish Event (CLUSTER_ACTUALIZADO)
    Svc-->>API: DTO Resultado (200 OK, MSG-SIT-SUC-001)
    API-->>Gestor: 200 OK
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Restricción de Integridad DDL:**
   - La columna `id_sitio` en `sitio_grupo_miembro` posee restricción `UNIQUE`, impidiendo a nivel de base de datos que un sitio pertenezca a más de un grupo.
2. **CoE Seguridad y DevSecOps:**
   - Verificación de permisos RBAC para asegurar que la cascada a inactivo no sea disparada por usuarios sin privilegios.
3. **CoE FastData & Consistencia:**
   - Emisión de evento Kafka para actualizar la topología de red en el visualizador geográfico corporativo.

---

## 11. Quality Gates Técnicos

* [x] Restricción DDL UNIQUE sobre membresía de sitio en clúster.
* [x] Cascada transaccional atómica de inactividad/inoperatividad sobre nodos secundarios.
* [x] Soporte de desvinculación atómica (DELETE) con restauración de independencia del nodo.
* [x] Notificación de topología de clúster a Kafka MSK.
