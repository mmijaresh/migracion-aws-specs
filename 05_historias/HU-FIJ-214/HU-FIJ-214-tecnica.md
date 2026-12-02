---
id: "HU-FIJ-214"
title: "Especificación Técnica: Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-213"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-024"
  - "RN-FIJ-025"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-214 — Especificación Técnica: Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM

> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3 (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS MSK (Kafka) · API SIOM  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La transacción atómica de aprobación y asignación de Vale de Reserva en proyectos CAPEX se ejecuta sobre el microservicio desacoplado de Gestión VR de Genesis:

| Capa Arquitectural | Tecnología Seleccionada | Justificación y Rol en la Solución |
| :--- | :--- | :--- |
| **Frontend Framework** | Angular 18+ (Standalone Components) | Servicio reactivo `AprobacionCapexService` con RxJS para mutación atómica, control de concurrencia y actualización reactiva de la grilla sin recargas. |
| **Backend Microservicio** | Spring Boot 3.3+ (Java 21 LTS) | Microservicio `fija-gestion-vr-service`. Orquestador transaccional `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)`. |
| **Seguridad Perimetral** | AWS API Gateway + OAuth2 / JWT | Inspección de JWT con claims `custom:segmento == "FIJA"`, roles RBAC y scope `fija:capex:approve`. Bloqueo perimetral SoD contra contratas (`SOD-FIJ-001`). |
| **Base de Datos Relacional** | Amazon Aurora PostgreSQL Serverless v2 | Persistencia ACID multientidad: actualización de `planobra_po`, `planobra`, sincronización PEP-Grafo e inserción en bitácora `log_planobra_po`. |
| **Event Streaming** | Apache Kafka (AWS MSK) | Publicación asíncrona de eventos de dominio (`fija.vr.capex_aprobado`) para auditoría, analítica y sincronización con el lago de datos. |
| **Integraciones Satélites** | REST Client (Spring `RestClient` / HTTP Interface) | Comunicación resiliente con timeout estricto hacia la API de SIOM (despacho de OS) y notificación a SISEGO. |
| **Observabilidad** | OpenTelemetry + CloudWatch + X-Ray | Traza distribuida E2E correlacionando cliente, gateway, backend transaccional y llamadas satélites mediante cabeceras W3C. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

### 2.1 Modelo de Autorización y Scopes Requeridos
La ejecución de la transacción exige validación estricta de credenciales de seguridad:

```text
Scope Mandatorio: fija:capex:approve
Scope Auxiliar: fija:vr:assign
Permiso Legado Equivalente: ID_PERMISO_BANDEJA_APROBACION_CAPEX (ID 11)
Claims Evaluados:
  - exp > now()
  - iss == "https://cognito-idp.us-east-1.amazonaws.com/{userPoolId}"
  - custom:segmento == "FIJA"
  - authorities CONTAINS "SCOPE_fija:capex:approve"
```

### 2.2 Política de Segregación de Funciones (SoD - Rule SOD-FIJ-001)
* **Empresas Colaboradoras (EECC):** Bloqueo total. Si el token JWT contiene claims asociados a una contrata (`custom:empresa_colab != null` o roles derivados de `TERRITORIO_INGENIERIA_CONTRATAS`), el API Gateway retorna inmediatamente `HTTP 403 Forbidden` (`MSG-FIJ-601`).
* **Operadores Autorizados:** Perfiles fiscalizadores TDP (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) y actor robótico automatizado `RPASAPUSER`.

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

### 3.1 Endpoint Transaccional de Aprobación de PO CAPEX

```http
POST /api/v1/fija/capex/ordenes/{codigoPo}/asignar-vr
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json
Accept: application/json
```

#### Parámetros de Ruta (Path Variables)
* `codigoPo` *(String, obligatorio)*: Código correlativo de la orden PO de materiales (ej. `2026-881600267`).

#### Request Body Schema (`AsignarVrCapexRequest`)
```json
{
  "itemplan": "2026-030300015",
  "codigoVr": "0101013"
}
```

#### Response Body Schema (200 OK - `AsignarVrCapexResponse`)
```json
{
  "transaccionId": "tx-capex-7719283-2026",
  "codigoPo": "2026-881600267",
  "itemplan": "2026-030300015",
  "estadoPo": "Aprobado",
  "idEstadoPo": 3,
  "estadoPlan": "En Obra",
  "idEstadoPlan": 4,
  "valeReserva": "0101013",
  "osSiom": "OS-2026-991823",
  "notificacionSisego": "ENVIADA",
  "mensaje": "Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente.",
  "timestamp": "2026-11-30T17:00:00Z"
}
```

#### Códigos de Respuesta HTTP
* `200 OK`: Transacción atómica completada exitosamente. PO aprobada, ItemPlan en obra y orden despachada a SIOM.
* `400 Bad Request`: Formato de VR no conforme (`MSG-FIJ-602`) o parámetros incompletos.
* `401 Unauthorized`: Token ausente, firma inválida o sesión expirada (`MSG-FIJ-601`).
* `403 Forbidden`: Usuario sin permisos o perteneciente a contratas (`SOD-FIJ-001`).
* `404 Not Found`: Código de PO o Itemplan no encontrado en base de datos.
* `409 Conflict`: El código de Vale de Reserva ya se encuentra asignado a otra orden (`MSG-FIJ-611`).
* `422 Unprocessable Entity`: La PO no se encuentra en estado `Pre-aprobado` (`estado_po != 2`).
* `500 Internal Server Error`: Falla transaccional en base de datos o error no recuperable (`MSG-FIJ-ERR-010`).

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Spring Boot 3)

```java
package com.telefonica.fija.gestionvr.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import java.time.Instant;

/**
 * Petición de aprobación y asignación de Vale de Reserva CAPEX.
 */
public record AsignarVrCapexRequest(
    @NotBlank(message = "El Itemplan es obligatorio")
    String itemplan,

    @NotBlank(message = "El Vale de Reserva es obligatorio")
    @Pattern(regexp = "^[0-9]{7}$", message = "MSG-FIJ-602: El vale de reserva debe tener 7 dígitos.")
    String codigoVr
) {}

/**
 * Respuesta consolidada de la aprobación transaccional.
 */
public record AsignarVrCapexResponse(
    String transaccionId,
    String codigoPo,
    String itemplan,
    String estadoPo,
    Integer idEstadoPo,
    String estadoPlan,
    Integer idEstadoPlan,
    String valeReserva,
    String osSiom,
    String notificacionSisego,
    String mensaje,
    Instant timestamp
) {}
```

### 4.2 Interfaces TypeScript (Frontend Angular 18+)

```typescript
export interface AsignarVrCapexRequest {
  itemplan: string;
  codigoVr: string;
}

export interface AsignarVrCapexResponse {
  transaccionId: string;
  codigoPo: string;
  itemplan: string;
  estadoPo: string;
  idEstadoPo: number;
  estadoPlan: string;
  idEstadoPlan: number;
  valeReserva: string;
  osSiom: string;
  notificacionSisego: string;
  mensaje: string;
  timestamp: string;
}
```

---

## 5. Esquema de Base de Datos y Persistencia Transaccional (DDL PostgreSQL)

La transacción ACID consolida los cambios en múltiples tablas relacionales bajo Amazon Aurora Serverless v2:

```sql
-- Índices para optimización de concurrencia y consultas de unicidad
CREATE INDEX IF NOT EXISTS idx_planobra_po_aprobacion 
ON planobra_po (codigo_po, estado_po);

CREATE UNIQUE INDEX IF NOT EXISTS uq_planobra_po_vr 
ON planobra_po (vale_reserva) 
WHERE vale_reserva IS NOT NULL;

-- Tabla de auditoría inmutable de estados de PO
CREATE TABLE IF NOT EXISTS log_planobra_po (
    id_log_po BIGSERIAL PRIMARY KEY,
    codigo_po VARCHAR(30) NOT NULL,
    itemplan VARCHAR(20) NOT NULL,
    id_usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    id_estado_po INTEGER NOT NULL,
    controlador VARCHAR(50) NOT NULL,
    observacion TEXT
);

CREATE INDEX IF NOT EXISTS idx_log_planobra_po_query 
ON log_planobra_po (codigo_po, fecha_registro DESC);
```

---

## 6. Lógica Transaccional ACID y Orquestación Satélite (Spring Boot 3)

```java
package com.telefonica.fija.gestionvr.service;

import com.telefonica.fija.gestionvr.dto.AsignarVrCapexRequest;
import com.telefonica.fija.gestionvr.dto.AsignarVrCapexResponse;
import com.telefonica.fija.gestionvr.exception.ConflictException;
import com.telefonica.fija.gestionvr.exception.UnprocessableException;
import com.telefonica.fija.gestionvr.repository.PlanObraPoRepository;
import com.telefonica.fija.gestionvr.repository.PlanObraRepository;
import com.telefonica.fija.gestionvr.repository.LogPlanObraPoRepository;
import com.telefonica.fija.gestionvr.integration.SiomClient;
import com.telefonica.fija.gestionvr.integration.SisegoClient;
import com.telefonica.fija.gestionvr.event.KafkaEventPublisher;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;
import java.time.Instant;
import java.util.UUID;

@Service
public class AprobacionCapexService {

    private final PlanObraPoRepository poRepository;
    private final PlanObraRepository planObraRepository;
    private final LogPlanObraPoRepository logPoRepository;
    private final SiomClient siomClient;
    private final SisegoClient sisegoClient;
    private final KafkaEventPublisher eventPublisher;

    public AprobacionCapexService(PlanObraPoRepository poRepository,
                                  PlanObraRepository planObraRepository,
                                  LogPlanObraPoRepository logPoRepository,
                                  SiomClient siomClient,
                                  SisegoClient sisegoClient,
                                  KafkaEventPublisher eventPublisher) {
        this.poRepository = poRepository;
        this.planObraRepository = planObraRepository;
        this.logPoRepository = logPoRepository;
        this.siomClient = siomClient;
        this.sisegoClient = sisegoClient;
        this.eventPublisher = eventPublisher;
    }

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public AsignarVrCapexResponse aprobarPoCapex(String codigoPo, AsignarVrCapexRequest req, String usuarioSesion) {
        // 1. Validar unicidad del Vale de Reserva (RN-GLO-001)
        if (poRepository.existsByValeReserva(req.codigoVr())) {
            throw new ConflictException("MSG-FIJ-611: El vale de Reserva ya se encuentra registrado.");
        }

        // 2. Verificar estado Pre-Aprobado (estado_po == 2)
        var po = poRepository.findByCodigoPoForUpdate(codigoPo)
                .orElseThrow(() -> new UnprocessableException("PO no encontrada: " + codigoPo));
        if (po.getEstadoPo() != 2) {
            throw new UnprocessableException("La PO no se encuentra en estado Pre-aprobado.");
        }

        // 3. Actualizar PO a Aprobado (ID: 3) con su VR asignado
        po.setEstadoPo(3);
        po.setValeReserva(req.codigoVr());
        poRepository.save(po);

        // 4. Validar que el ItemPlan no sea posterior a En Obra y transicionar a En Obra (ID: 4) si estaba en estado previo
        var plan = planObraRepository.findByItemplanForUpdate(req.itemplan())
                .orElseThrow(() -> new UnprocessableException("ItemPlan no encontrado: " + req.itemplan()));
        if (planObraRepository.isEstadoPosteriorAEnObra(plan.getIdEstadoPlan())) {
            throw new UnprocessableException("El ItemPlan no puede encontrarse en un estado posterior a En Obra (Pre-Liquidado o superior).");
        }
        if (plan.getIdEstadoPlan() != 4) {
            plan.setIdEstadoPlan(4);
            planObraRepository.save(plan);
        }

        // 5. Orquestación Satélite SIOM y SISEGO (RN-FIJ-024)
        String osSiom = siomClient.generarOrdenServicioSiom(req.itemplan(), codigoPo);
        sisegoClient.notificarDisenio(req.itemplan());

        // 6. Inserción de Auditoría Inmutable (RN-FIJ-025)
        logPoRepository.registrarLog(codigoPo, req.itemplan(), usuarioSesion, 3, "BANDEJA APROB");

        // 7. Publicación de Evento Kafka
        String txId = UUID.randomUUID().toString();
        eventPublisher.publishAprobacionCapexEvent(txId, codigoPo, req.itemplan(), req.codigoVr(), usuarioSesion);

        return new AsignarVrCapexResponse(
                txId,
                codigoPo,
                req.itemplan(),
                "Aprobado",
                3,
                "En Obra",
                4,
                req.codigoVr(),
                osSiom,
                "ENVIADA",
                "Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente.",
                Instant.now()
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Browser)
    participant UI as Angular 18 (Bandeja /liqui)
    participant GW as AWS API Gateway
    participant BE as Spring Boot (fija-gestion-vr)
    participant DB as Aurora PostgreSQL
    participant SIOM as API SIOM Externa
    participant KFK as AWS MSK (Kafka)

    Note over Gestor,UI: 1. Disparo de confirmación definitiva (HU-FIJ-213)
    Gestor->>UI: Clic en "Si, Asignar VR" (btnConfirmarAsignacionVr)
    UI->>UI: Deshabilita botón y despliega spnProcesandoAprobacion
    UI->>GW: POST /api/v1/fija/capex/ordenes/{codigoPo}/asignar-vr
    GW->>GW: Valida token JWT y scope fija:capex:approve
    GW->>BE: Forward petición transaccional

    Note over BE,DB: 2. Transacción ACID Multientidad
    BE->>DB: BEGIN TRANSACTION (READ COMMITTED)
    BE->>DB: SELECT COUNT(1) FROM planobra_po WHERE vale_reserva = :vr
    alt VR ya registrado en otra orden
        DB-->>BE: Existe colisión (count > 0)
        BE->>DB: ROLLBACK
        BE-->>GW: 409 Conflict (MSG-FIJ-611)
        GW-->>UI: 409 Conflict
        UI->>UI: Oculta spinner y despliega Toast de error MSG-FIJ-611
    else VR libre y disponible
        DB-->>BE: 0 colisiones
        BE->>DB: UPDATE planobra_po SET estado_po = 3, vale_reserva = :vr
        BE->>DB: UPDATE planobra SET idEstadoPlan = 4 WHERE itemplan = :itemplan (si era previo a En Obra)
        BE->>DB: INSERT INTO log_planobra_po (controlador = 'BANDEJA APROB')
        BE->>SIOM: PUT /api/v1/siom/ordenes-servicio (despacho OS)
        SIOM-->>BE: 200 OK (OS-2026-991823)
        BE->>KFK: Send fija.vr.capex_aprobado
        BE->>DB: COMMIT TRANSACTION
        BE-->>GW: 200 OK (AsignarVrCapexResponse)
        GW-->>UI: 200 OK
        
        Note over UI,Gestor: 3. Cierre Limpio y Actualización Reactiva de UI
        UI->>UI: Cierra automáticamente y definitivamente modales
        UI->>UI: Remueve reactivamente la fila de la grilla /liqui
        UI-->>Gestor: Despliega Toast verde de éxito MSG-FIJ-618
    end
```

---

## 8. Manejo de Errores, Excepciones y Resiliencia

| Código HTTP | Excepción Backend | Causa Raíz | Acción Resolutiva en Frontend | Mensaje Oficial |
| :---: | :--- | :--- | :--- | :--- |
| `400` | `MethodArgumentNotValidException` | Parámetros incompletos o formato no numérico de 7 dígitos. | Mantiene modal abierto y resalta validación. | `MSG-FIJ-602` |
| `401` | `AuthenticationCredentialsNotFoundException` | Token ausente, firma corrupta o expirada. | Redirige a flujo de login centralizado SSO. | `MSG-FIJ-601` |
| `403` | `AccessDeniedException` | Usuario sin scope `fija:capex:approve` o perteneciente a contratas EECC. | Presenta Toast de violación de seguridad `SOD-FIJ-001`. | `MSG-FIJ-601` |
| `409` | `ConflictException` | Código de Vale de Reserva duplicado en otra orden. | Cierra confirmación y reabre Paso 1 para rectificar. | `MSG-FIJ-611` |
| `422` | `UnprocessableException` | Orden PO en estado incompatible (`estado_po != 2`). | Cierra modales y refresca grilla principal. | `MSG-FIJ-ERR-005` |
| `500` | `TransactionSystemException` | Falla transaccional en Aurora o quiebre de red. | Ejecuta rollback ACID y notifica fallo. | `MSG-FIJ-ERR-010` |

---

## 9. Observabilidad, Logging Estructurado y Métricas

```json
{
  "timestamp": "2026-11-30T17:00:01.450Z",
  "logLevel": "INFO",
  "service": "fija-gestion-vr-service",
  "traceId": "9c8a1b2c3d4e5f60718293a4b5c6d7e8",
  "spanId": "1a2b3c4d5e6f7081",
  "eventType": "APROBACION_PO_CAPEX_COMPLETA",
  "codigoPo": "2026-881600267",
  "itemplan": "2026-030300015",
  "codigoVrMasked": "010****",
  "osSiom": "OS-2026-991823",
  "duracionMs": 142
}
```

---

## 10. Estrategia de Pruebas Automatizadas

### 10.1 Prueba Unitaria de Servicio Transaccional (JUnit 5 + Mockito)

```java
@ExtendWith(MockitoExtension.class)
class AprobacionCapexServiceTest {

    @Mock private PlanObraPoRepository poRepository;
    @Mock private PlanObraRepository planObraRepository;
    @Mock private LogPlanObraPoRepository logPoRepository;
    @Mock private SiomClient siomClient;
    @Mock private SisegoClient sisegoClient;
    @Mock private KafkaEventPublisher eventPublisher;

    @InjectMocks
    private AprobacionCapexService service;

    @Test
    void aprobarPoCapex_ConVrDuplicado_LanzaConflictException() {
        var req = new AsignarVrCapexRequest("2026-030300015", "0101013");
        when(poRepository.existsByValeReserva("0101013")).thenReturn(true);

        assertThrows(ConflictException.class, () -> 
            service.aprobarPoCapex("2026-881600267", req, "JESTUDILLO")
        );
        verify(poRepository, never()).save(any());
    }
}
```

### 10.2 Prueba de Integración Transaccional (Testcontainers PostgreSQL)

```java
@SpringBootTest
@Testcontainers
class AprobacionCapexIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:15-alpine");

    @Autowired
    private AprobacionCapexService service;

    @Autowired
    private PlanObraPoRepository poRepository;

    @Test
    void aprobarPoCapex_TransaccionCompleta_ActualizaPoYPlan() {
        var req = new AsignarVrCapexRequest("2026-030300015", "0101013");
        var resp = service.aprobarPoCapex("2026-881600267", req, "JESTUDILLO");

        assertEquals(3, resp.idEstadoPo());
        assertEquals("En Obra", resp.estadoPlan());
        assertEquals("0101013", resp.valeReserva());
    }
}
```

---

## 11. Matriz de Trazabilidad Técnica y Control de Versiones

| Componente Técnico | Ruta en Repositorio Cloud Target | Responsabilidad |
| :--- | :--- | :--- |
| **API Controller** | `com.telefonica.fija.gestionvr.web.AprobacionCapexController` | Exposición del endpoint POST de aprobación. |
| **Service Layer** | `com.telefonica.fija.gestionvr.service.AprobacionCapexService` | Orquestación transaccional ACID, unicidad y pase a En Obra. |
| **SIOM Integration** | `com.telefonica.fija.gestionvr.integration.SiomClient` | Despacho y registro de trazas de Orden de Servicio a SIOM. |
| **Event Publisher** | `com.telefonica.fija.gestionvr.event.KafkaEventPublisher` | Publicación de eventos a AWS MSK (`fija.vr.capex_aprobado`). |
| **Frontend Service** | `src/app/features/gestion-vr/services/aprobacion-capex.service.ts` | Disparo HTTP y gestión reactiva de estado en grilla. |

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Especificación técnica inicial para la aprobación transaccional de órdenes CAPEX (`HU-FIJ-214`). Inclusión de orquestación transaccional ACID, transición de ItemPlan a "En Obra", despacho a SIOM/SISEGO, bitácora de auditoría, cierre limpio TO BE y eventos Kafka. |
