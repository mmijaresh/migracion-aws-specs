---
id: HU-MAS-053
title: "Especificación Técnica: Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-053 -- Especificación Técnica: Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `administrativo`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Ruta Legacy de Referencia:** `/upMasiCreOcMen` (Permiso: `307`) $\longrightarrow$ `/cf_certificacion/C_creacion_solicitud_oc_menu`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST y la interfaz de navegación reactiva para la **Consola Hub de Gestión Masiva de Solicitudes de Orden de Compra CAPEX** en Más Despliegue. Provee el catálogo dinámico de modalidades batch y las políticas de autorización para canalizar la carga en lote de solicitudes de compra hacia el área de finanzas:

1. **Exposición de Catálogo Estructurado de Opciones:** Endpoint `GET` que suministra las modalidades operativas autorizadas:
   * `upMasiOcCre`: Creación Masiva de Solicitudes de OC.
   * `upMasiCreOcEdi`: Edición Masiva de Solicitudes de OC (Adendas).
   * `upMasiCreOcAnul`: Anulación Masiva de Posiciones de OC.
   * `CERTIFICACION`: Modalidad bloqueada con `habilitado: false` por gobernanza de firmas digitales (`RN-MAS-007`, `RN-MAS-008`).
2. **Arquitectura Frontend Desacoplada (Angular 18+ Signals):** Implementa el contenedor `HubGestionMasivaOcComponent` con formularios reactivos y señales (`Signals`), vinculando la selección del dropdown a la activación reactiva del botón de despacho sin recarga de página.
3. **Seguridad Stateless OAuth2 / RBAC (`RN-GLO-002`):** Protección del endpoint mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:menu:read')")` y guard de navegación `AuthGuard` en el cliente web.
4. **Gobierno de Inversión CAPEX (`RN-MAS-010`):** Asegura que todas las rutas y metadatos despachados operen bajo la línea presupuestal de capital vinculada a elementos `PEP 1` y `PEP 2` y producto estándar de compras `5000045046` (`config_id_producto_capex`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(HubGestionMasivaOcComponent)"] -->|GET /solicitudes-oc-capex/menu-opciones| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación Bearer JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph Microservice ["ms-obras-mas-despliegue (Puerto 8084)"]
        MS --> Controller["SolicitudOcMenuController"]
        Controller --> Service["SolicitudOcMenuService"]
        Service --> Catalog["Catálogo Canónico de Modalidades Batch"]
    end
    
    Catalog -->|MenuOpcionesResponseDto| Controller
    Controller -->|HTTP 200 OK| Client
    Client -->|Signals: selectedOption.set(code)| Client
    Client -->|Navegación reactiva hacia Sub-Consola Destino| SubConsola["Sub-Consolas Batch (HU-MAS-055..057)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend Framework** | Angular 18+ (LTS) / Standalone Components & Signals | Componente reactivo sin módulos (`standalone`), estado gobernado por `Signals` y guards de ruta. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio REST stateless con Virtual Threads (`Loom`) y validación de scopes OAuth2. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Verificación criptográfica de Bearer Token JWT y extracción de claims de usuario y segmento. |
| **Observabilidad** | Micrometer / AWS CloudWatch / X-Ray | Métricas de acceso al hub, tiempos de respuesta y trazabilidad distribuida e2e. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_capex:menu:read`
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
            .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones")
                .hasAuthority("SCOPE_mas_despliegue:solicitud_oc_capex:menu:read")
            .anyRequest().authenticated()
        )
        .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
        .build();
}
```

---

## 3. Contratos REST y Especificación OpenAPI 3.0

### 3.1 Endpoint de Catálogo de Modalidades Batch
* **Método y Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones`
* **Headers:**
  * `Authorization: Bearer <JWT>`
  * `X-Correlation-Id: <UUID>`
* **Respuestas:**
  * `200 OK`: Catálogo estructurado retornado exitosamente.
  * `401 Unauthorized` / `403 Forbidden`: Credenciales expiradas o scope ausente (`MSG-MAS-GMC-002`).

### 3.2 Especificación OpenAPI 3.0 (YAML)
```yaml
openapi: 3.0.3
info:
  title: API de Menú Hub de Solicitudes Masivas OC CAPEX - Más Despliegue
  version: 1.0.0
  description: Servicio de consulta de modalidades batch disponibles para la emisión masiva de solicitudes de compra CAPEX.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones:
    get:
      summary: Consulta el menú dinámico de modalidades batch de compra CAPEX
      operationId: obtenerMenuOpcionesMasivasOc
      responses:
        '200':
          description: Opciones de menú obtenidas exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/MenuOpcionesResponseDto'
        '403':
          description: Scope insuficiente para consultar el menú.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
components:
  schemas:
    MenuOpcionesResponseDto:
      type: object
      properties:
        modulo:
          type: string
          example: GESTION_MASIVA_OC_CAPEX
        opciones:
          type: array
          items:
            $ref: '#/components/schemas/OpcionModalidadDto'
        timestamp:
          type: string
          format: date-time
    OpcionModalidadDto:
      type: object
      properties:
        codigo:
          type: string
          example: upMasiOcCre
        nombre:
          type: string
          example: CREACION
        descripcion:
          type: string
          example: Generación masiva de solicitudes de creación de OC para obras en estado PDT. OC.
        habilitado:
          type: boolean
          example: true
        motivoBloqueo:
          type: string
          nullable: true
          example: null
        rutaDestino:
          type: string
          nullable: true
          example: /solicitudes-oc-capex/creacion-masiva
    ErrorResponseDto:
      type: object
      properties:
        codigoMensaje:
          type: string
          example: MSG-MAS-GMC-002
        mensaje:
          type: string
          example: Acceso denegado: no cuenta con privilegios para Gestión Masiva de Orden Compra CAPEX.
        timestamp:
          type: string
          format: date-time
```

---

## 4. DTOs y Modelos de Dominio (Java 21 Records)

```java
package com.telefonica.masdespliegue.solicitudoc.dto;

import java.time.LocalDateTime;
import java.util.List;

public final class SolicitudOcMenuDto {

    public record OpcionModalidadDto(
        String codigo,
        String nombre,
        String descripcion,
        boolean habilitado,
        String motivoBloqueo,
        String rutaDestino
    ) {}

    public record MenuOpcionesResponseDto(
        String modulo,
        List<OpcionModalidadDto> opciones,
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

## 5. Lógica de Negocio, Servicio de Catálogo y Reglas Técnicas

### 5.1 Servicio Backend (`SolicitudOcMenuService`)
```java
package com.telefonica.masdespliegue.solicitudoc.service;

import com.telefonica.masdespliegue.solicitudoc.dto.SolicitudOcMenuDto.*;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.util.List;

@Service
public class SolicitudOcMenuService {

    public MenuOpcionesResponseDto obtenerMenuOpciones() {
        List<OpcionModalidadDto> opciones = List.of(
            new OpcionModalidadDto(
                "upMasiOcCre",
                "CREACION",
                "Generación masiva de solicitudes de creación de OC para obras en estado PDT. OC con cotización aprobada.",
                true,
                null,
                "/solicitudes-oc-capex/creacion-masiva"
            ),
            new OpcionModalidadDto(
                "upMasiCreOcEdi",
                "EDICION",
                "Generación masiva de adendas de edición de OC para obras liquidadas con variaciones de costo.",
                true,
                null,
                "/solicitudes-oc-capex/edicion-masiva"
            ),
            new OpcionModalidadDto(
                "upMasiCreOcAnul",
                "ANULACION",
                "Generación masiva de solicitudes de anulación de posiciones de compra desestimadas.",
                true,
                null,
                "/solicitudes-oc-capex/anulacion-masiva"
            ),
            new OpcionModalidadDto(
                "CERTIFICACION",
                "CERTIFICACION",
                "No disponible para generación masiva directa. Requiere validación técnica y firmas digitales jerárquicas.",
                false,
                "GOBERNANZA_FIRMAS_RN_MAS_007_008",
                null
            )
        );

        return new MenuOpcionesResponseDto("GESTION_MASIVA_OC_CAPEX", opciones, LocalDateTime.now());
    }
}
```

---

## 6. Arquitectura Frontend (Angular 18+ Signals & Navigation Guard)

```typescript
import { Component, OnInit, signal, computed, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router } from '@angular/router';
import { HttpClient } from '@angular/common/http';
import { MatCardModule } from '@angular/material/card';
import { MatSelectModule } from '@angular/material/select';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatTooltipModule } from '@angular/material/tooltip';

export interface OpcionModalidad {
  codigo: string;
  nombre: string;
  descripcion: string;
  habilitado: boolean;
  motivoBloqueo?: string;
  rutaDestino?: string;
}

@Component({
  selector: 'app-hub-gestion-masiva-oc',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatSelectModule,
    MatButtonModule,
    MatProgressSpinnerModule,
    MatTooltipModule
  ],
  templateUrl: './hub-gestion-masiva-oc.component.html',
  styleUrls: ['./hub-gestion-masiva-oc.component.scss']
})
export class HubGestionMasivaOcComponent implements OnInit {
  private http = inject(HttpClient);
  private router = inject(Router);

  opciones = signal<OpcionModalidad[]>([]);
  selectedOption = signal<string>('');
  isLoading = signal<boolean>(true);

  // Computa si el botón de avance debe estar habilitado
  isActionEnabled = computed(() => {
    const selected = this.selectedOption();
    if (!selected) return false;
    const opt = this.opciones().find(o => o.codigo === selected);
    return opt ? opt.habilitado : false;
  });

  ngOnInit(): void {
    this.cargarOpcionesMenu();
  }

  cargarOpcionesMenu(): void {
    this.isLoading.set(true);
    this.http.get<{ opciones: OpcionModalidad[] }>('/api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones')
      .subscribe({
        next: (res) => {
          this.opciones.set(res.opciones);
          this.isLoading.set(false);
        },
        error: () => {
          this.isLoading.set(false);
        }
      });
  }

  onSelectionChange(codigo: string): void {
    this.selectedOption.set(codigo);
  }

  irAOpcion(): void {
    const opt = this.opciones().find(o => o.codigo === this.selectedOption());
    if (opt && opt.habilitado && opt.rutaDestino) {
      this.router.navigate([opt.rutaDestino]);
    }
  }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil / Integratel
    participant UI as Angular 18 (HubGestionMasivaOcComponent)
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as SolicitudOcMenuController
    participant Service as SolicitudOcMenuService

    Gestor->>UI: 1. Navega hacia /solicitudes-oc-capex/menu
    UI->>APIGW: 2. GET /api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones
    APIGW->>APIGW: 3. Valida Bearer JWT y Scope mas_despliegue:solicitud_oc_capex:menu:read
    APIGW->>Ctrl: 4. Despacha solicitud autorizada
    Ctrl->>Service: 5. obtenerMenuOpciones()
    Service-->>Ctrl: 6. Retorna MenuOpcionesResponseDto
    Ctrl-->>APIGW: 7. HTTP 200 OK con catálogo de opciones
    APIGW-->>UI: 8. JSON con opciones habilitadas e inhabilitadas
    UI->>UI: 9. Signal opciones.set(res.opciones) y renderiza dropdown
    Gestor->>UI: 10. Selecciona "CREACION (upMasiOcCre)"
    UI->>UI: 11. Signal selectedOption.set('upMasiOcCre') -> isActionEnabled = true
    Gestor->>UI: 12. Clic en "IR A OPCION" (btnIrAOpcion)
    UI->>UI: 13. router.navigate(['/solicitudes-oc-capex/creacion-masiva'])
    UI-->>Gestor: 14. Despliega sub-consola especializada de Creación Masiva
```

---

## 8. Estrategia de Testing (Unitario y BDD/Gherkin)

### 8.1 Prueba Unitaria Backend (JUnit 5)
```java
@ExtendWith(MockitoExtension.class)
class SolicitudOcMenuServiceTest {

    private final SolicitudOcMenuService menuService = new SolicitudOcMenuService();

    @Test
    @DisplayName("Debe retornar las 4 opciones canónicas con certificación inhabilitada")
    void testObtenerMenuOpciones() {
        var response = menuService.obtenerMenuOpciones();

        assertNotNull(response);
        assertEquals("GESTION_MASIVA_OC_CAPEX", response.modulo());
        assertEquals(4, response.opciones().size());

        var certOpt = response.opciones().stream()
            .filter(o -> "CERTIFICACION".equals(o.codigo()))
            .findFirst()
            .orElseThrow();

        assertFalse(certOpt.habilitado(), "La certificación masiva debe estar inhabilitada por gobernanza");
        assertEquals("GOBERNANZA_FIRMAS_RN_MAS_007_008", certOpt.motivoBloqueo());
    }
}
```

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus (Micrometer):**
  * `solicitud_oc_menu_access_total{segmento="MAS_DESPLIEGUE",status="SUCCESS|UNAUTHORIZED"}`: Contador de accesos a la consola hub.
  * `solicitud_oc_menu_duration_seconds`: Histograma de tiempo de respuesta del catálogo de opciones.
* **Logging Estructurado (JSON via Logback / CloudWatch):**
  * `INFO`: Acceso registrado al hub de solicitudes masivas con username y perfil de sesión.
  * `WARN`: Intento de acceso sin scope (`MSG-MAS-GMC-002`).
* **Distributed Tracing (AWS X-Ray / OpenTelemetry):** Encabezados `X-Amzn-Trace-Id` propagados en las llamadas GET hacia el backend.

---

## 10. Matriz de Trazabilidad Técnica

| Componente Técnico | Responsabilidad | Entrada / Parámetro | Salida / Efecto Colateral | Regla / Mensaje |
|---|---|---|---|---|
| `SolicitudOcMenuController` | Exposición REST y control HTTP | Header `Authorization` | HTTP 200 / HTTP 403 | `RN-GLO-002` |
| `SolicitudOcMenuService` | Provisión del catálogo estructurado | Llamada interna | `MenuOpcionesResponseDto` | `RN-MAS-007`, `RN-MAS-008` |
| `HubGestionMasivaOcComponent` | Renderizado reactivo y despacho | Signals de selección | Habilitación de botón y navegación | Catálogo Canónico |
| `AuthGuard` (Angular) | Protección perimetral de ruta | Route `/menu` | CanActivate: boolean | `MSG-MAS-GMC-002` |

