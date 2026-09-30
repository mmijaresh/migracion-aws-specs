---
id: HU-SIT-002-tecnica
title: Especificación Técnica -- Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
status: Ready_for_Development
priority: Medium
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-002 -- Especificación Técnica
## Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña la arquitectura de backend para la consulta técnica consolidada de un sitio en el microservicio `ms-sites-inventory` bajo Java 21 y Spring Boot 3.3.x en AWS.

El servicio expone un endpoint unificado de alto rendimiento que orquesta la lectura de la entidad maestra `sitio` y sus componentes relacionales `sitio_torre` y `sitio_propietario_contrato` desde la réplica de lectura de Amazon Aurora Serverless v2. El servicio valida la segregación empresarial multitenant (`RN-SIT-005`) y evalúa los claims de seguridad para condicionar la exposición de la sección documental (`RN-SIT-011`).

```
              [ Angular 17+ Frontend (/uniquecodes/{codigo}) ]
                                    │
                                    ▼ (HTTPS / OAuth2 JWT)
                      [ AWS API Gateway / ALB ]
                                    │
                                    ▼
                   [ ms-sites-inventory (ECS Fargate) ]
                 ├── SitioDetalleController
                 ├── SitioSegregacionValidator
                 └── SitioDetalleQueryService
                                    │
                                    ▼ (HikariCP Read Replica)
                   [ PostgreSQL Aurora Serverless v2 ]
                   - site.sitio
                   - site.sitio_torre
                   - site.sitio_propietario_contrato
```

---

## 2. Parámetros de Infraestructura y Seguridad

| Parámetro | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21 LTS, Spring Boot 3.3.x |
| **Base de Datos** | Aurora PostgreSQL Serverless v2 | Consulta optimizada sobre Read Replica |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación criptográfica de JWKS |
| **Scope Base** | `sites-inventory:sitios:detalle:leer` | Requerido para acceder a la ficha técnica (RN-SIT-009) |
| **Scope Documental** | `sites-inventory:documentos:leer` | Evalúa si el usuario puede visualizar repositorios en Actividades |
| **Manejo de Errores** | RFC 7807 Problem Details | Excepciones controladas (`MSG-SIT-ERR-009`, `MSG-ERR-SIT-002`) |

---

## 3. Contratos de Integración (REST OpenAPI 3.0)

### 3.1 Endpoint de Consulta de Ficha Técnica
* **Método y Ruta:** `GET /api/v1/sites-inventory/sitios/{codigoUnico}/detalle`
* **Headers:** `Authorization: Bearer <JWT>`, `Accept: application/json`

#### Response 200 OK (`SitioDetalleCompletoDTO.java`):
```json
{
  "codigoUnico": "TU00112",
  "informacionBasica": {
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO",
    "traficoMovil": true,
    "reubicacion": false,
    "codigoUnicoAnterior": null,
    "nombreEstacion": "OCONA_REEM",
    "tipoEstacion": "EBC",
    "fechaBaja": null,
    "tipoServicio": "Móvil",
    "propietarioServicio": "TDP",
    "codigoMtc": "MTC-00112",
    "medioTx": "Microondas",
    "vendorEquipo": "HUAWEI",
    "estadoReqAlta": "Finalizado Implementacion",
    "ultimaFechaTrafico": "2021-04-20",
    "primeraFechaPes": "2021-04-15",
    "subtipoEbc": "Estación Base Celular",
    "fechaTrunco": null,
    "direccion": "CALLE PRINCIPAL S/N - PREDIO EL CARMEN",
    "latitud": -16.425120,
    "longitud": -73.104580,
    "departamento": "AREQUIPA",
    "provincia": "CAMANA",
    "distrito": "OCONA",
    "centroPoblado": "OCONA",
    "codigoUbigeo": "040201",
    "tipoZona": "URBANA",
    "msnm": 15,
    "alrededorPenitenciario": false,
    "googleMapsUrl": "https://maps.google.com/?q=-16.425120,-73.104580"
  },
  "torre": {
    "ubicacionTorre": "OUTDOOR",
    "clasificacionTorre": "ROOFTOP",
    "tipoTorre": "Autosoportada",
    "alturaTorre": 30.00,
    "alturaEdificio": 0.00,
    "tipoMimetizado": "No Aplica",
    "mimetizado": "No"
  },
  "propietario": {
    "terminosContractuales": {
      "instalacionViaPublica": false,
      "instalacionEquiposPorTorrero": true,
      "tipoGerencia": "B2B"
    },
    "infraestructura": {
      "indicativoRenta": "Con renta",
      "razonSocial": "TELEFONICA DEL PERU S.A.A.",
      "tipoAdquisicion": "Torrero",
      "tipoPlazo": "Plazo forzoso",
      "plazoContrato": "10 años",
      "limiteDias": 30,
      "fechaInicio": "2020-01-01",
      "fechaFin": "2029-12-31"
    },
    "piso": {
      "indicativoRenta": "Con renta",
      "razonSocial": "TORRES UNIDAS DEL PERU S.R.L.",
      "tipoAdquisicion": "Tercero",
      "tipoPlazo": "Plazo forzoso",
      "plazoContrato": "5 años",
      "limiteDias": 30,
      "fechaInicio": "2020-02-15",
      "fechaFin": "2025-02-14"
    },
    "servidumbrePaso": {
      "tipoAdquisicion": "Tercero",
      "tipoPlazo": "Plazo no forzoso",
      "fechaInicio": "2020-03-01",
      "fechaFin": null
    },
    "suministroElectrico": {
      "tipoAdquisicion": "Propio",
      "razonSocial": "TELEFONICA DEL PERU S.A.A.",
      "empresaDistribuidora": "SOCIEDAD ELÉCTRICA DEL SUR OESTE S.A.",
      "numSuministro": "SUM-8834912",
      "tarifa": "BT5B",
      "localSubestacion": "SUB-ESTACIÓN OCOÑA",
      "potenciaContratada": "15.00 kW"
    },
    "espacioAdicional": {
      "indicativoRenta": "Con renta",
      "tipoMoneda": "PEN",
      "monto": 1500.00,
      "fechaInicio": "2020-06-01",
      "fechaFin": "2025-05-31",
      "tipoPlazo": "Plazo forzoso"
    }
  },
  "actividades": {
    "totalActividades": 0,
    "mensajeActividades": "Sin datos registrados.",
    "tienePermisoDocumentos": false
  }
}
```

#### Response 403 Forbidden (`MSG-SIT-ERR-009`):
```json
{
  "tipo": "https://api.hublean.com/errores/acceso-denegado",
  "codigo": "MSG-SIT-ERR-009",
  "titulo": "Acceso Denegado",
  "detalle": "No cuenta con los permisos requeridos para ejecutar esta acción.",
  "status": 403,
  "timestamp": "2026-09-30T15:50:00Z"
}
```

---

## 4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor
    participant UI as Angular 17+ Frontend
    participant GW as AWS ALB / Gateway
    participant Ctrl as SitioDetalleController
    participant Val as SitioSegregacionValidator
    participant Svc as SitioDetalleQueryService
    participant DB as Aurora PostgreSQL (Read Replica)

    Operador->>UI: Clic en 'Ver Detalle' del sitio TU00112
    UI->>GW: GET /api/v1/sites-inventory/sitios/TU00112/detalle + JWT
    GW->>Ctrl: Enrutar petición autenticada
    
    Ctrl->>Val: validarAccesoSitio("TU00112", jwtSecurityContext)
    Val->>DB: Consultar id_empresa del sitio TU00112
    DB-->>Val: id_empresa = 1 (TDP)
    
    alt Usuario pertenece a contrata externa distinta (RN-SIT-005)
        Val-->>Ctrl: Lanzar AccesoDenegadoException
        Ctrl-->>UI: 403 Forbidden (MSG-SIT-ERR-009)
        UI-->>Operador: Alerta de acceso denegado
    else Acceso Autorizado
        Ctrl->>Svc: obtenerDetalleCompleto("TU00112", tienePermisoDoc)
        Svc->>DB: Consultar sitio + sitio_torre + sitio_propietario_contrato
        DB-->>Svc: Tuplas relacionales de las 3 entidades
        
        Svc->>Svc: Mapear a DTO agrupado (Básica, Torre, Propietario, Actividades)
        Svc-->>Ctrl: SitioDetalleCompletoDTO
        Ctrl-->>UI: HTTP 200 OK con payload JSON
        UI-->>Operador: Renderizar ficha técnica con 4 pestañas en modo solo lectura
    end
```

---

## 5. Esquema Relacional de Base de Datos (DDL PostgreSQL Aurora)

```sql
CREATE SCHEMA IF NOT EXISTS site;

-- Tablas hijas especializadas vinculadas al catálogo de sitios
CREATE TABLE IF NOT EXISTS site.sitio_torre (
    id_torre BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL REFERENCES site.sitio(codigo_unico) ON DELETE CASCADE,
    ubicacion_torre VARCHAR(50),
    clasificacion_torre VARCHAR(50),
    tipo_torre VARCHAR(50),
    altura_torre NUMERIC(6,2),
    altura_edificio NUMERIC(6,2),
    tipo_mimetizado VARCHAR(50),
    mimetizado VARCHAR(10),
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS site.sitio_propietario_contrato (
    id_contrato BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL REFERENCES site.sitio(codigo_unico) ON DELETE CASCADE,
    instalacion_via_publica BOOLEAN DEFAULT FALSE,
    instalacion_equipos_torrero BOOLEAN DEFAULT FALSE,
    tipo_gerencia VARCHAR(50),
    -- Infraestructura
    indicativo_renta_infra VARCHAR(30),
    tipo_adquisicion_infra VARCHAR(50),
    propietario_infra_prop VARCHAR(100),
    tipo_plazo_infra VARCHAR(50),
    plazo_contrato_infra INT,
    tipo_moneda_infra VARCHAR(10),
    monto_infra NUMERIC(12,2),
    fecha_inicio_infra DATE,
    fecha_fin_infra DATE,
    limite_dias_infra INT,
    -- Piso
    tipo_instalacion VARCHAR(50),
    indicativo_renta_piso VARCHAR(30),
    tipo_adquisicion_piso VARCHAR(50),
    propietario_piso_prop VARCHAR(100),
    tipo_plazo_piso VARCHAR(50),
    plazo_contrato_piso INT,
    tipo_moneda_piso VARCHAR(10),
    monto_piso NUMERIC(12,2),
    fecha_inicio_piso DATE,
    fecha_fin_piso DATE,
    limite_dias_piso INT,
    -- Servidumbre de paso
    tipo_adquisicion_servpaso VARCHAR(50),
    propietario_servpaso VARCHAR(100),
    -- Suministro Eléctrico
    tipo_adquisicion_sumelec VARCHAR(50),
    propietario_sumelec VARCHAR(100),
    empresa_sumelec VARCHAR(100),
    tarifa_sumelec VARCHAR(30),
    num_suministro_sumelec VARCHAR(50),
    local_se_sumelec VARCHAR(100),
    potencia_contratada_sumelec NUMERIC(8,2),
    -- Espacio Adicional
    indicativo_renta_ea VARCHAR(30),
    tipo_moneda_ea VARCHAR(10),
    monto_ea NUMERIC(12,2),
    fecha_inicio_ea DATE,
    fecha_fin_ea DATE,
    tipo_plazo_ea VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_sitio_torre_cod ON site.sitio_torre (codigo_unico);
CREATE UNIQUE INDEX IF NOT EXISTS idx_sitio_prop_cod ON site.sitio_propietario_contrato (codigo_unico);
```

---

## 6. Lógica de Servicio y Ensamblado de Ficha (Spring Boot 3.3.x)

```java
@Service
@RequiredArgsConstructor
public class SitioDetalleQueryService {

    private final SitioRepository sitioRepository;
    private final SitioTorreRepository torreRepository;
    private final SitioPropietarioRepository propietarioRepository;
    private final SitioDetalleMapper mapper;

    @Transactional(readOnly = true)
    public SitioDetalleCompletoDTO obtenerDetalleCompleto(String codigoUnico, boolean tienePermisoDocumentos) {
        SitioEntity sitio = sitioRepository.findByCodigoUnico(codigoUnico)
            .orElseThrow(() -> new RecursoNoEncontradoException("MSG-ERR-SIT-002", "Sitio no encontrado: " + codigoUnico));

        SitioTorreEntity torre = torreRepository.findByCodigoUnico(codigoUnico).orElse(null);
        SitioPropietarioEntity propietario = propietarioRepository.findByCodigoUnico(codigoUnico).orElse(null);

        SitioDetalleCompletoDTO dto = mapper.toDto(sitio, torre, propietario);
        dto.getActividades().setTienePermisoDocumentos(tienePermisoDocumentos);
        dto.getActividades().setMensajeActividades("Sin datos registrados.");

        return dto;
    }
}
```

---

## 7. Consideraciones de Rendimiento y CoE Lineamientos

1. **CoE API & Rendimiento:** Consolidación de las 4 pestañas en un único DTO de consulta agregada, reduciendo los viajes de red (roundtrips) desde el frontend Angular de 4 llamadas a 1 sola invocación HTTP GET con tiempo de respuesta $< 80\text{ ms}$.
2. **CoE Seguridad:** Verificación de scope `sites-inventory:documentos:leer` en el backend para omitir la carga o retorno de URLs firmadas S3 si el usuario carece del permiso documental (`RN-SIT-011`).
3. **CoE Base de Datos:** Relaciones 1:1 con carga perezosa (`FetchType.LAZY`) e índices únicos sobre `codigo_unico` para lecturas de acceso directo (Index Scan).
