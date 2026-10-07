---
id: HU-MAS-001
title: "Especificación Técnica: Microservicio ms-obras-mas-despliegue – Registro de Obra (Itemplan)"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-001 -- Especificación Técnica: Microservicio ms-obras-mas-despliegue – Registro de Obra (Itemplan)

> **Audiencia:** Arquitectos de Software, Desarrolladores Backend (Java / Spring Boot), Desarrolladores Frontend (Angular), QA Automation.  
> **Microservicio Responsable:** `ms-obras-mas-despliegue`  
> **Dominio / Bounded Context:** `mas_despliegue` / `registro_obras`  
> **Última Actualización:** 2026-10-07  

---

## 1. Resumen Ejecutivo de Arquitectura

`HU-MAS-001` implementa el formulario reactivo de alta de obra en el microservicio `ms-obras-mas-despliegue`. Las claves de arquitectura son:
- **Formulario Reactivo Angular:** Angular Reactive Forms con validadores síncronos y asíncronos. Dependencias encadenadas (Proyecto → Subproyecto → Tipo Presupuesto) via RxJS `switchMap`.
- **Integración Desacoplada con Site Inventory:** El adaptador `SiteInventoryClient` implementa la interfaz `SiteInventoryPort`, llamando a `GET /api/v1/sitios/{codigoSitio}` en `ms-sitios-inventory`.
- **Generación de Código Correlativo:** UUID-based con prefijo de año (ej: `26-1920000036`) de 12 caracteres alfanuméricos. Generado en el backend al momento de persistencia.
- **Imputación Presupuestaria Condicional:** El formulario y los DTOs de backend respetan la exclusión mutua OPEX/CAPEX validada tanto en frontend como en backend.

---

## 2. Stack Tecnológico y Componentes

| Capa | Tecnología | Rol |
| :--- | :--- | :--- |
| Frontend | Angular 17+ / RxJS / Angular Reactive Forms | Formulario reactivo de 4 secciones con dependencias encadenadas |
| API Gateway | AWS API Gateway | Enrutamiento y validación JWT |
| Backend | Spring Boot 3.3.x / Java 21 / Arquitectura Hexagonal | Microservicio `ms-obras-mas-despliegue` |
| Persistencia | PostgreSQL 15+ (Aurora) | Tablas `itemplans`, `itemplans_presupuesto_opex`, `itemplans_presupuesto_capex` |
| Integración | HTTP REST (Feign Client) | Validación de sitio contra `ms-sitios-inventory` |
| Eventos | Apache Kafka / Amazon MSK | Notificación de obra registrada a EECC asignada |

---

## 3. Contrato de Integración REST (OpenAPI 3.0)

### 3.1 Creación de Itemplan

```http
POST /api/v1/mas/obras HTTP/1.1
Authorization: Bearer <jwt_token>
Content-Type: application/json
X-Correlation-Id: f3b42c1d-9801-4a20-bc22-5f67aa91e3d1
```

**Body de Solicitud:**
```json
{
  "proyectoId": 14,
  "subproyectoId": 87,
  "contratosPadreId": 3,
  "proveedorId": 22,
  "contratoMarcoId": 55,
  "codigoSitio": "LI01234",
  "descripcionObra": "Modernización equipo radiante sitio LI01234 - 5G NR",
  "fechaPrevEjecucion": "2026-11-15",
  "requiereHardware": false,
  "esOcGrupal": false,
  "itemplanMadreId": null,
  "presupuesto": {
    "tipo": "OPEX",
    "sisego": "SIS-2026-045",
    "cecoPep": "CE-0045-2026",
    "cuenta": "6321",
    "areaFuncional": "TI-RED",
    "tipoEstudio": "MODERNIZACION",
    "segmento": "MOVIL",
    "servicio": "5G-NR",
    "velocidad": "3.5GHz"
  }
}
```

**Respuestas:**
- `201 Created` → `{ "codigoObra": "26-1920000036", "estado": "REGISTRADO", "itemplanId": 9045 }`
- `400 Bad Request` → Campos mandatorios faltantes (`MSG-MAS-001`)
- `409 Conflict` → Código sitio inactivo o inexistente (`MSG-MAS-012`)
- `422 Unprocessable Entity` → Cupo de fase agotado (`MSG-MAS-014`)

---

## 4. Modelo de Datos Relacional (PostgreSQL DDL)

```sql
CREATE TABLE itemplans (
    id BIGSERIAL PRIMARY KEY,
    codigo_obra CHAR(12) NOT NULL,
    proyecto_id BIGINT NOT NULL,
    subproyecto_id BIGINT NOT NULL,
    fase INT NOT NULL DEFAULT EXTRACT(YEAR FROM CURRENT_DATE),
    tipo_presupuesto VARCHAR(10) NOT NULL CHECK (tipo_presupuesto IN ('OPEX','CAPEX')),
    proveedor_id BIGINT NOT NULL,
    contrato_padre_id BIGINT,
    contrato_marco_id BIGINT NOT NULL,
    codigo_sitio VARCHAR(30) NOT NULL,
    descripcion_obra TEXT NOT NULL,
    fecha_prev_ejecucion DATE NOT NULL,
    requiere_hardware BOOLEAN DEFAULT FALSE,
    es_oc_grupal BOOLEAN DEFAULT FALSE,
    itemplan_madre_id BIGINT REFERENCES itemplans(id),
    estado VARCHAR(30) NOT NULL DEFAULT 'REGISTRADO',
    created_by VARCHAR(80) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_itemplans_codigo_obra UNIQUE (codigo_obra)
);

CREATE TABLE itemplans_presupuesto_opex (
    id BIGSERIAL PRIMARY KEY,
    itemplan_id BIGINT NOT NULL REFERENCES itemplans(id) ON DELETE CASCADE,
    sisego VARCHAR(80),
    ceco_pep VARCHAR(80),
    cuenta VARCHAR(30),
    area_funcional VARCHAR(80),
    tipo_estudio VARCHAR(80),
    segmento VARCHAR(80),
    servicio VARCHAR(80),
    velocidad VARCHAR(30),
    CONSTRAINT uq_opex_itemplan UNIQUE (itemplan_id)
);

CREATE TABLE itemplans_presupuesto_capex (
    id BIGSERIAL PRIMARY KEY,
    itemplan_id BIGINT NOT NULL REFERENCES itemplans(id) ON DELETE CASCADE,
    pep1 VARCHAR(60) NOT NULL,
    pep2 VARCHAR(60) NOT NULL,
    CONSTRAINT uq_capex_itemplan UNIQUE (itemplan_id)
);

CREATE INDEX idx_itemplans_codigo_obra ON itemplans(codigo_obra);
CREATE INDEX idx_itemplans_estado ON itemplans(estado);
CREATE INDEX idx_itemplans_subproyecto ON itemplans(subproyecto_id, fase);
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant SiteMS as ms-sitios-inventory
    participant DB as PostgreSQL Aurora
    participant Kafka as Apache MSK

    Gestor->>UI: Selecciona Proyecto → filtro reactivo Subproyectos
    Gestor->>UI: Selecciona Subproyecto → determina Tipo Presupuesto (OPEX/CAPEX)
    Gestor->>UI: Ingresa Código Sitio y presiona búsqueda
    UI->>GW: GET /api/v1/site-inventory/sitios/{codigoSitio}
    GW->>SiteMS: Validar existencia del sitio
    alt Sitio No Existe
        SiteMS-->>GW: 404 Not Found
        GW-->>UI: 404 Not Found
        UI-->>Gestor: Alerta MSG-MAS-012
    else Sitio Existe
        SiteMS-->>GW: 200 OK (coords, nombre, ubicación)
        GW-->>UI: 200 OK
        UI-->>Gestor: Autocompleta campos de ubicación y muestra mapa
    end

    Gestor->>UI: Completa Sección 4 (Descripción, Fecha, OPEX o CAPEX)
    Gestor->>UI: Presiona "Guardar"
    UI->>GW: POST /api/v1/mas/obras (payload completo)
    GW->>MS: Enruta solicitud con X-Correlation-Id y User Context

    MS->>MS: Validar campos mandatorios (RN-MAS-001)
    MS->>MS: Validar Descripción (RN-MAS-009)
    MS->>MS: Validar bloque presupuestal OPEX/CAPEX (RN-MAS-010)
    MS->>MS: Verificar cupo disponible de fase activa (RN-MAS-014)

    alt Cupo Agotado
        MS-->>GW: 422 Unprocessable Entity (MSG-MAS-014)
        GW-->>UI: 422
        UI-->>Gestor: Alerta cupo agotado
    else Cupo Disponible
        MS->>DB: INSERT INTO itemplans (genera codigo_obra de 12 chars)
        DB-->>MS: 201 Created
        MS--)Kafka: Publish pe.com.telefonica.mas.obra.registered
        MS-->>GW: 201 Created { codigoObra, estado: REGISTRADO }
        GW-->>UI: 201 Created
        UI-->>Gestor: Muestra MSG-MAS-SUC-001 con el código de obra
    end
```

---

## 6. Lógica de Generación de Código Correlativo

El código de 12 caracteres sigue el patrón: `{YY}-{NNNNNNNNNN}` (2 dígitos año + guión + 10 dígitos secuenciales con cero relleno), generado vía secuencia PostgreSQL `seq_itemplan_codigo` por año. El servicio invoca `NEXTVAL('seq_itemplan_codigo_{year}')` y formatea el resultado.

---

## 7. Eventos Asíncronos (Kafka CloudEvents)

```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.mas.obra.registered",
  "source": "ms-obras-mas-despliegue",
  "id": "9f2b3c14-8812-4d11-a223-6d77ae01b3f2",
  "time": "2026-09-17T12:00:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoObra": "26-1920000036",
    "subproyectoId": 87,
    "proveedorId": 22,
    "codigoSitio": "LI01234",
    "estado": "REGISTRADO"
  }
}
```

---

## 8. Seguridad y Observabilidad (CoE)

- **OAuth2 / JWT:** Scope `mas-despliegue:obras:write` validado en Spring Security.
- **Gobernanza API (CoE):** Contrato OpenAPI versionado en `/api/v1/`.
- **Observabilidad:** Métricas `mas.obras.create.total`, `mas.obras.create.latency`. Trazas distribuidas con `X-Correlation-Id`.

---

## 9. Quality Gates Técnicos (DoD)

- [x] Contrato OpenAPI 3.0 documentado con todos los códigos de estado HTTP.
- [x] DDL PostgreSQL con constraints, índices y tipos de datos estándar.
- [x] Diagrama de secuencia E2E en Mermaid nativo.
- [x] Integración desacoplada con `ms-sitios-inventory` via Puerto/Adaptador.
- [x] Evento Kafka en formato CloudEvents v1.0 documentado.
