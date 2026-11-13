---
id: HU-MAS-054
title: "Especificación Técnica: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-054 -- Especificación Técnica: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `administrativo`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Ruta Legacy de Referencia:** `/upMasiCreOcMen` (Permiso: `307`) $\longrightarrow$ función JS `goToOption()`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio de validación de despacho y la lógica de enrutamiento reactivo en Angular 18+ para canalizar la navegación hacia las tres sub-consolas especializadas de generación masiva de órdenes de compra (**CAPEX**) en Más Despliegue:

1. **Validación Previa al Despacho (Backend & Frontend):** Endpoint `POST /api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion` que evalúa que el código de modalidad pertenezca a la whitelist canónica:
   * `upMasiOcCre` $\longrightarrow$ Creación Masiva (`/solicitudes-oc-capex/creacion-masiva`).
   * `upMasiCreOcEdi` $\longrightarrow$ Edición Masiva (`/solicitudes-oc-capex/edicion-masiva`).
   * `upMasiCreOcAnul` $\longrightarrow$ Anulación Masiva (`/solicitudes-oc-capex/anulacion-masiva`).
2. **Gobernanza de Certificación (`RN-MAS-007`, `RN-MAS-008`):** Rechaza con HTTP 422 Unprocessable Entity cualquier intento de despacho hacia procesos de certificación abierta, protegiendo la regla de firmas digitales jerárquicas obligatorias.
3. **Despacho Reactivo sin Recargas de Página:** Inyección de `Router` de Angular 18+ para navegación interna protegida por guards de ruta.
4. **Protección Stateless OAuth2 (`RN-GLO-002`):** Verificación de token Bearer JWT con scope `mas_despliegue:solicitud_oc_capex:menu:dispatch`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Hub / Dispatcher)"] -->|POST /validar-opcion| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación Bearer JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph Microservice ["ms-obras-mas-despliegue (Puerto 8084)"]
        MS --> Ctrl["SolicitudOcDispatchController"]
        Ctrl --> Service["SolicitudOcDispatchService"]
        Service --> Whitelist{"¿Código en Whitelist?"}
        Whitelist -- "Inválido / CERTIFICACION" --> ErrResp["Throw InvalidDispatchOptionException (MSG-MAS-GMC-004)"]
        Whitelist -- "Válido (Creación/Edición/Anulación)" --> OkResp["Retornar ValidarOpcionResponseDto (Ruta Destino)"]
    end
    
    OkResp -->|HTTP 200 OK| Client
    Client -->|Router.navigate([rutaDestino])| SubConsolas["Sub-Consolas Batch (HU-MAS-055..057)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend Framework** | Angular 18+ (LTS) / Reactive Router & Signals | Enrutamiento SPA sin recarga de página, desacoplamiento de vistas y reactividad. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Endpoint ligero de validación y auditoría de despacho con Virtual Threads (`Loom`). |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación perimetral de scopes específicos de despacho (`dispatch`). |
| **Observabilidad** | Micrometer / AWS CloudWatch Logs | Métrica de despachos por modalidad y registro estructurado de transiciones de ruta. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_capex:menu:dispatch`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_MOVIL`
  * `ROLE_GESTOR_INTEGRATEL`
  * `ROLE_ADMINISTRADOR`
  * `ROLE_GESTOR_PRESUPUESTAL`
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`

### 2.2 Configuración Spring Security 6.3
```java
@Bean
public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
    return http
        .csrf(AbstractHttpConfigurer::disable)
        .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion")
                .hasAuthority("SCOPE_mas_despliegue:solicitud_oc_capex:menu:dispatch")
            .anyRequest().authenticated()
        )
        .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
        .build();
}
```

---

## 3. Contratos REST y Especificación OpenAPI 3.0

### 3.1 Endpoint de Validación de Opción y Despacho
* **Método y Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion`
* **Headers:**
  * `Authorization: Bearer <JWT>`
  * `Content-Type: application/json`
  * `X-Correlation-Id: <UUID>`
* **Payload Request:**
  ```json
  {
    "codigoModalidad": "upMasiOcCre"
  }
  ```
* **Respuestas:**
  * `200 OK`: Modalidad aprobada para despacho.
  * `422 Unprocessable Entity`: Modalidad restringida o inexistente (`MSG-MAS-GMC-004`).
  * `400 Bad Request`: Payload malformado o código vacío (`MSG-MAS-GMC-003`).

### 3.2 Especificación OpenAPI 3.0 (YAML)
```yaml
openapi: 3.0.3
info:
  title: API de Despacho de Modalidades Batch OC CAPEX - Más Despliegue
  version: 1.0.0
  description: Servicio de validación y enrutamiento hacia sub-consolas masivas de órdenes de compra.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion:
    post:
      summary: Valida la modalidad seleccionada y autoriza el despacho hacia la sub-consola
      operationId: validarOpcionDespacho
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ValidarOpcionRequestDto'
      responses:
        '200':
          description: Modalidad válida y autorizada para navegación.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ValidarOpcionResponseDto'
        '422':
          description: Modalidad restringida o bloqueada por gobernanza.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
components:
  schemas:
    ValidarOpcionRequestDto:
      type: object
      required:
        - codigoModalidad
      properties:
        codigoModalidad:
          type: string
          example: upMasiOcCre
    ValidarOpcionResponseDto:
      type: object
      properties:
        valido:
          type: boolean
          example: true
        codigoModalidad:
          type: string
          example: upMasiOcCre
        rutaDestino:
          type: string
          example: /solicitudes-oc-capex/creacion-masiva
        mensaje:
          type: string
          example: Modalidad autorizada para despacho batch.
        timestamp:
          type: string
          format: date-time
    ErrorResponseDto:
      type: object
      properties:
        codigoMensaje:
          type: string
          example: MSG-MAS-GMC-004
        mensaje:
          type: string
          example: La opción seleccionada no está disponible para generación masiva directa.
        timestamp:
          type: string
          format: date-time
```

---

## 4. DTOs y Modelos de Dominio (Java 21 Records)

```java
package com.telefonica.masdespliegue.solicitudoc.dto;

import jakarta.validation.constraints.NotBlank;
import java.time.LocalDateTime;

public final class SolicitudOcDispatchDto {

    public record ValidarOpcionRequestDto(
        @NotBlank(message = "MSG-MAS-GMC-003: Debe seleccionar una opción para continuar.")
        String codigoModalidad
    ) {}

    public record ValidarOpcionResponseDto(
        boolean valido,
        String codigoModalidad,
        String rutaDestino,
        String mensaje,
        LocalDateTime timestamp
    ) {}

    public record ErrorResponseDto(
        String codigoMensaje,
        String mensaje,
        LocalDateTime timestamp
    ) {}
}
```

---

## 5. Lógica de Negocio, Validación de Despacho y Reglas Técnicas

### 5.1 Servicio Backend (`SolicitudOcDispatchService`)
```java
package com.telefonica.masdespliegue.solicitudoc.service;

import com.telefonica.masdespliegue.solicitudoc.dto.SolicitudOcDispatchDto.*;
import com.telefonica.masdespliegue.solicitudoc.exception.InvalidDispatchOptionException;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.util.Map;

@Service
public class SolicitudOcDispatchService {

    private static final Map<String, String> MODALIDADES_PERMITIDAS = Map.of(
        "upMasiOcCre", "/solicitudes-oc-capex/creacion-masiva",
        "upMasiCreOcEdi", "/solicitudes-oc-capex/edicion-masiva",
        "upMasiCreOcAnul", "/solicitudes-oc-capex/anulacion-masiva"
    );

    public ValidarOpcionResponseDto validarYDespachar(ValidarOpcionRequestDto request) {
        String codigo = request.codigoModalidad() != null ? request.codigoModalidad().trim() : "";

        if (codigo.isEmpty()) {
            throw new IllegalArgumentException("MSG-MAS-GMC-003: Debe seleccionar una opción para continuar.");
        }

        if ("CERTIFICACION".equalsIgnoreCase(codigo)) {
            throw new InvalidDispatchOptionException(
                "MSG-MAS-GMC-004",
                "La opción seleccionada no está disponible para generación masiva directa."
            );
        }

        String ruta = MODALIDADES_PERMITIDAS.get(codigo);
        if (ruta == null) {
            throw new InvalidDispatchOptionException(
                "MSG-MAS-GMC-004",
                "La opción seleccionada no está disponible para generación masiva directa."
            );
        }

        return new ValidarOpcionResponseDto(
            true,
            codigo,
            ruta,
            "Modalidad autorizada para despacho batch.",
            LocalDateTime.now()
        );
    }
}
```

---

## 6. Arquitectura Frontend (Angular 18+ Router & Dispatcher Service)

```typescript
import { Injectable, inject, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { Observable, tap, catchError, throwError } from 'rxjs';

export interface ValidarOpcionResponse {
  valido: boolean;
  codigoModalidad: string;
  rutaDestino: string;
  mensaje: string;
}

@Injectable({
  providedIn: 'root'
})
export class SolicitudOcDispatcherService {
  private http = inject(HttpClient);
  private router = inject(Router);

  isNavigating = signal<boolean>(false);

  despachar(codigoModalidad: string): Observable<ValidarOpcionResponse> {
    this.isNavigating.set(true);

    return this.http.post<ValidarOpcionResponse>(
      '/api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion',
      { codigoModalidad }
    ).pipe(
      tap((res) => {
        if (res.valido && res.rutaDestino) {
          this.router.navigate([res.rutaDestino]).then(() => {
            this.isNavigating.set(false);
          });
        } else {
          this.isNavigating.set(false);
        }
      }),
      catchError((err) => {
        this.isNavigating.set(false);
        return throwError(() => err);
      })
    );
  }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil / Integratel
    participant UI as Angular 18 (Hub / Selector)
    participant Dispatcher as SolicitudOcDispatcherService
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as SolicitudOcDispatchController
    participant Service as SolicitudOcDispatchService
    participant Router as Angular Router

    Gestor->>UI: 1. Selecciona "upMasiOcCre" y pulsa "IR A OPCION"
    UI->>UI: 2. Activa spinner spnDespachoRuta
    UI->>Dispatcher: 3. despachar("upMasiOcCre")
    Dispatcher->>APIGW: 4. POST /validar-opcion (Payload: codigoModalidad)
    APIGW->>APIGW: 5. Valida Bearer JWT y Scope mas_despliegue:solicitud_oc_capex:menu:dispatch
    APIGW->>Ctrl: 6. Despacha solicitud autorizada
    Ctrl->>Service: 7. validarYDespachar(request)
    Service->>Service: 8. Verifica código en whitelist permitida
    Service-->>Ctrl: 9. ValidarOpcionResponseDto (rutaDestino: /creacion-masiva)
    Ctrl-->>APIGW: 10. HTTP 200 OK JSON
    APIGW-->>Dispatcher: 11. Respuesta conforme
    Dispatcher->>Router: 12. router.navigate(['/solicitudes-oc-capex/creacion-masiva'])
    Router-->>UI: 13. Carga sub-consola de Creación Masiva (HU-MAS-055)
    UI-->>Gestor: 14. Interfaz de importación lista para uso
```

---

## 8. Estrategia de Testing (Unitario y BDD/Gherkin)

### 8.1 Prueba Unitaria Backend (JUnit 5)
```java
@ExtendWith(MockitoExtension.class)
class SolicitudOcDispatchServiceTest {

    private final SolicitudOcDispatchService dispatchService = new SolicitudOcDispatchService();

    @Test
    @DisplayName("Debe autorizar el despacho para modalidades válidas (upMasiOcCre)")
    void testDespachoCreacionValido() {
        var request = new ValidarOpcionRequestDto("upMasiOcCre");
        var response = dispatchService.validarYDespachar(request);

        assertTrue(response.valido());
        assertEquals("/solicitudes-oc-capex/creacion-masiva", response.rutaDestino());
    }

    @Test
    @DisplayName("Debe lanzar excepción al intentar despachar opción de CERTIFICACION")
    void testBloqueoCertificacion() {
        var request = new ValidarOpcionRequestDto("CERTIFICACION");

        var ex = assertThrows(InvalidDispatchOptionException.class, () ->
            dispatchService.validarYDespachar(request)
        );

        assertEquals("MSG-MAS-GMC-004", ex.getCodigoError());
    }
}
```

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus (Micrometer):**
  * `solicitud_oc_dispatch_total{modalidad="upMasiOcCre|upMasiCreOcEdi|upMasiCreOcAnul",status="SUCCESS|REJECTED"}`: Contador de despachos hacia cada sub-consola.
  * `solicitud_oc_dispatch_duration_seconds`: Histograma de tiempo de resolución de la validación.
* **Logging Estructurado (JSON via Logback / CloudWatch):**
  * `INFO`: Despacho autorizado hacia ruta destino indicando `codigoModalidad` y `usuario`.
  * `WARN`: Intento de despacho sobre opción restringida (`MSG-MAS-GMC-004`).
* **Distributed Tracing (AWS X-Ray / OpenTelemetry):** Trazabilidad distribuida continua propagando encabezados `traceparent` desde el hub hacia la sub-consola especializada.

---

## 10. Matriz de Trazabilidad Técnica

| Componente Técnico | Responsabilidad | Entrada / Parámetro | Salida / Efecto Colateral | Regla / Mensaje |
|---|---|---|---|---|
| `SolicitudOcDispatchController` | Exposición REST y control HTTP | Payload JSON con código | HTTP 200 / HTTP 422 | `RN-GLO-002` |
| `SolicitudOcDispatchService` | Whitelist de modalidades y validación | `ValidarOpcionRequestDto` | `ValidarOpcionResponseDto` | `RN-MAS-007`, `RN-MAS-008` |
| `SolicitudOcDispatcherService` | Orquestación reactiva de navegación | Llamada de frontend | `router.navigate` | Catálogo Canónico |
| `btnIrAOpcion` | Disparador de despacho en UI | Clic del operador | Spinner activo y enrutamiento | `MSG-MAS-INF-054` |
| `cboTipoSolicitudMasiva` | Captura de modalidad elegida | Selección de usuario | Señal reactiva `selectedOption` | `MSG-MAS-GMC-003` |

