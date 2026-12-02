---
id: "HU-FIJ-213"
title: "Especificación Técnica: Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-213 — Especificación Técnica: Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE

> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3 (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS MSK (Kafka)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La implementación de la captura, validación reactiva y pre-validación de Vales de Reserva se estructura bajo la arquitectura desacoplada de microservicios de Genesis:

| Capa Arquitectural | Tecnología Seleccionada | Justificación y Rol en la Solución |
| :--- | :--- | :--- |
| **Frontend Framework** | Angular 18+ (Standalone Components) | Gestión reactiva de formularios modales (`ReactiveFormsModule`), control de estado aislado y directivas de teclado personalizadas. |
| **Librería de Componentes** | Angular Material / Tailwind CSS | Diálogos modales accesibles (`MatDialog` o headless modals con backdrop estático), manejo nativo de foco y atajos de teclado (ESC). |
| **Backend Microservicio** | Spring Boot 3.3+ (Java 21 LTS) | Microservicio `fija-gestion-vr-service`. Expone endpoints REST asegurados con Spring Security y validación declarativa con Bean Validation 3.0. |
| **Seguridad Perimetral** | AWS API Gateway + OAuth2 / JWT | Verificación de firmas criptográficas, validación de claim `custom:segmento == "FIJA"` y scope `fija:vr:assign`. |
| **Base de Datos Relacional** | Amazon Aurora PostgreSQL Serverless v2 | Consulta de unicidad y verificación de estado operativo de la PO (`estado_po = 2`). |
| **Observabilidad** | OpenTelemetry + CloudWatch + X-Ray | Trazabilidad distribuida E2E con correlación unívoca vía `traceparent` (W3C standard). |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

### 2.1 Modelo de Autorización y Scopes Requeridos
La invocación de las acciones sobre el Vale de Reserva requiere autorización granular:

```text
Scope Mandatorio: fija:vr:assign
Permiso Legado Equivalente: ID_PERMISO_BANDEJA_APROBACION_CAPEX (ID 11)
Claims Evaluados:
  - exp > now()
  - iss == "https://cognito-idp.us-east-1.amazonaws.com/{userPoolId}"
  - custom:segmento == "FIJA"
  - authorities CONTAINS "SCOPE_fija:vr:assign"
```

### 2.2 Política de Segregación de Funciones (SoD - Rule SOD-FIJ-001)
* **Empresas Colaboradoras (EECC):** Bloqueo total. Si el token JWT contiene claims de contratistas (`custom:empresa_colab != null` o rol `TERRITORIO_INGENIERIA_CONTRATAS`), el API Gateway retorna inmediatamente `HTTP 403 Forbidden` (`MSG-FIJ-601`).
* **Operadores TDP Autorizados:** Perfiles `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`.

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

### 3.1 Endpoint de Pre-Validación de Vale de Reserva

Permite validar sintácticamente y verificar colisiones preliminares del código de 7 dígitos antes de la ejecución de la transacción atómica de aprobación (`HU-FIJ-214`).

```http
POST /api/v1/fija/gestion-vr/capex/vr/pre-validar
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json
Accept: application/json
```

#### Request Body Schema (`ValidarVrRequest`)
```json
{
  "codigoPo": "2026-881600267",
  "itemplan": "2026-030300015",
  "codigoVr": "0101013"
}
```

#### Response Body (200 OK - `ValidarVrResponse`)
```json
{
  "valido": true,
  "codigoVr": "0101013",
  "mensaje": "Vale de Reserva con formato y disponibilidad conforme.",
  "timestamp": "2026-11-30T16:45:00Z"
}
```

#### Códigos de Respuesta HTTP
* `200 OK`: Código de 7 dígitos sintácticamente válido y sin colisiones de reserva previas.
* `400 Bad Request`: Formato no conforme a la máscara de 7 dígitos (`MSG-FIJ-602`).
* `401 Unauthorized`: Token ausente, firma inválida o sesión expirada (`MSG-FIJ-601`).
* `403 Forbidden`: Usuario sin permisos o perteneciente a contratas (`SOD-FIJ-001`).
* `404 Not Found`: Código de PO no encontrado en el sistema.
* `409 Conflict`: Código de Vale de Reserva ya asignado previamente en otra orden (`MSG-FIJ-611`).
* `422 Unprocessable Entity`: La orden PO no se encuentra en estado "Pre-Aprobado" (`estado_po != 2`).

### 3.2 Especificación OpenAPI 3.0 (Fragmento YAML)
```yaml
openapi: 3.0.3
info:
  title: API de Gestión VR CAPEX - Pre-validación de Vale de Reserva
  version: 1.0.0
paths:
  /api/v1/fija/gestion-vr/capex/vr/pre-validar:
    post:
      summary: Pre-validación de formato y disponibilidad de Vale de Reserva
      operationId: preValidarValeReserva
      security:
        - OAuth2Bearer: ["fija:vr:assign"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ValidarVrRequest'
      responses:
        '200':
          description: Validación exitosa
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ValidarVrResponse'
        '400':
          description: Formato inválido (menos o más de 7 dígitos)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorResponse'
        '409':
          description: Colisión de Vale de Reserva duplicado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorResponse'
components:
  schemas:
    ValidarVrRequest:
      type: object
      required:
        - codigoPo
        - itemplan
        - codigoVr
      properties:
        codigoPo:
          type: string
          pattern: '^[0-9]{4}-[0-9]{9}$'
          example: '2026-881600267'
        itemplan:
          type: string
          pattern: '^[0-9]{4}-[0-9]{9}$'
          example: '2026-030300015'
        codigoVr:
          type: string
          pattern: '^[0-9]{7}$'
          example: '0101013'
          description: Exactamente 7 dígitos numéricos de Vale de Reserva emitido por SAP.
    ValidarVrResponse:
      type: object
      properties:
        valido:
          type: boolean
          example: true
        codigoVr:
          type: string
          example: '0101013'
        mensaje:
          type: string
          example: 'Vale de Reserva con formato y disponibilidad conforme.'
        timestamp:
          type: string
          format: date-time
    ApiErrorResponse:
      type: object
      properties:
        codigoError:
          type: string
          example: 'MSG-FIJ-602'
        mensaje:
          type: string
          example: 'El vale de reserva debe tener 7 dígitos.'
        timestamp:
          type: string
          format: date-time
```

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Spring Boot 3)

```java
package com.telefonica.fija.gestionvr.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import java.time.Instant;

/**
 * Petición de pre-validación de Vale de Reserva para orden CAPEX.
 */
public record ValidarVrRequest(
    @NotBlank(message = "El código PO es obligatorio")
    String codigoPo,

    @NotBlank(message = "El código Itemplan es obligatorio")
    String itemplan,

    @NotBlank(message = "El Vale de Reserva es obligatorio")
    @Pattern(regexp = "^[0-9]{7}$", message = "MSG-FIJ-602: El vale de reserva debe tener 7 dígitos.")
    String codigoVr
) {}

/**
 * Respuesta de validación de Vale de Reserva.
 */
public record ValidarVrResponse(
    boolean valido,
    String codigoVr,
    String mensaje,
    Instant timestamp
) {
    public static ValidarVrResponse conforme(String codigoVr) {
        return new ValidarVrResponse(
            true,
            codigoVr,
            "Vale de Reserva con formato y disponibilidad conforme.",
            Instant.now()
        );
    }
}
```

### 4.2 Interfaces TypeScript (Frontend Angular 18+)

```typescript
export interface ValidarVrRequest {
  codigoPo: string;
  itemplan: string;
  codigoVr: string;
}

export interface ValidarVrResponse {
  valido: boolean;
  codigoVr: string;
  mensaje: string;
  timestamp: string;
}

export interface ApiErrorResponse {
  codigoError: string;
  mensaje: string;
  timestamp: string;
}
```

---

## 5. Esquema de Base de Datos y Persistencia (DDL PostgreSQL)

Aunque la persistencia definitiva de la aprobación se delega transaccionalmente a `HU-FIJ-214`, el servicio de pre-validación consulta los estados de las órdenes y comprueba colisiones de unicidad en Amazon Aurora:

```sql
-- Verificación de estado de la orden PO y de existencia previa del VR
CREATE INDEX IF NOT EXISTS idx_planobra_po_estado_vr 
ON planobra_po (codigo_po, estado_po, vale_reserva);

CREATE INDEX IF NOT EXISTS idx_planobra_po_vr_lookup 
ON planobra_po (vale_reserva) 
WHERE vale_reserva IS NOT NULL;

-- Consulta ejecutada en la pre-validación para evitar colisiones:
-- SELECT COUNT(1) FROM planobra_po WHERE vale_reserva = :codigoVr;
```

---

## 6. Lógica de Negocio y Validación Reactiva (Frontend Angular 18+)

### 6.1 Directiva de Filtrado Numérico Exclusivo (`NumericOnlyDirective`)

```typescript
import { Directive, HostListener } from '@angular/core';

@Directive({
  selector: '[appNumericOnly]',
  standalone: true
})
export class NumericOnlyDirective {
  private allowedKeys: string[] = ['Backspace', 'Tab', 'End', 'Home', 'ArrowLeft', 'ArrowRight', 'Delete'];

  @HostListener('keydown', ['$event'])
  onKeyDown(event: KeyboardEvent) {
    if (this.allowedKeys.indexOf(event.key) !== -1 ||
      (event.key === 'a' && event.ctrlKey) ||
      (event.key === 'c' && event.ctrlKey) ||
      (event.key === 'v' && event.ctrlKey) ||
      (event.key === 'x' && event.ctrlKey)) {
      return;
    }
    if (event.key < '0' || event.key > '9') {
      event.preventDefault();
    }
  }

  @HostListener('paste', ['$event'])
  onPaste(event: ClipboardEvent) {
    const clipboardData = event.clipboardData?.getData('text/plain');
    if (clipboardData && !/^[0-9]+$/.test(clipboardData)) {
      event.preventDefault();
    }
  }
}
```

### 6.2 Componente Modal de Captura (`VrCaptureModalComponent`)

```typescript
import { Component, EventEmitter, Input, Output, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { NumericOnlyDirective } from './numeric-only.directive';

@Component({
  selector: 'app-vr-capture-modal',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, NumericOnlyDirective],
  templateUrl: './vr-capture-modal.component.html',
  styleUrls: ['./vr-capture-modal.component.css']
})
export class VrCaptureModalComponent implements OnInit {
  private fb = inject(FormBuilder);

  @Input() initialVr: string = '';
  @Output() continue = new EventEmitter<string>();
  @Output() cancel = new EventEmitter<void>();

  vrForm!: FormGroup;
  mostrarError = false;

  ngOnInit(): void {
    this.vrForm = this.fb.group({
      codigoVr: [this.initialVr, [Validators.required, Validators.pattern('^[0-9]{7}$')]]
    });
  }

  onContinuar(): void {
    if (this.vrForm.invalid) {
      this.mostrarError = true;
      return;
    }
    this.mostrarError = false;
    this.continue.emit(this.vrForm.get('codigoVr')?.value);
  }

  onCancelar(): void {
    this.cancel.emit();
  }
}
```

### 6.3 Componente Diálogo Confirmatorio TO BE (`VrConfirmModalComponent`)

```typescript
import { Component, EventEmitter, Input, Output } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-vr-confirm-modal',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './vr-confirm-modal.component.html',
  styleUrls: ['./vr-confirm-modal.component.css']
})
export class VrConfirmModalComponent {
  @Input() codigoVr: string = '';
  @Output() confirm = new EventEmitter<void>();
  @Output() cancel = new EventEmitter<void>();

  onConfirmar(): void {
    this.confirm.emit();
  }

  onCancelar(): void {
    this.cancel.emit();
  }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Browser)
    participant UI as Angular 18 (VrModalFlow)
    participant GW as AWS API Gateway
    participant BE as Spring Boot (fija-gestion-vr)
    participant DB as Aurora PostgreSQL

    Note over Gestor,UI: 1. Disparo desde grilla /liqui (PO en Pre-aprobado)
    Gestor->>UI: Clic en btnAsignarVr (Círculo con Check)
    UI->>UI: Abre modal Paso 1 (mdlIngresoVr)
    
    Note over Gestor,UI: 2. Captura y Validación de Máscara (7 dígitos)
    Gestor->>UI: Digita "0101013" y presiona btnContinuarVr
    UI->>UI: Evalúa Validators.pattern('^[0-9]{7}$')
    alt Longitud < 7 dígitos o inválido
        UI-->>Gestor: Resalta campo y muestra MSG-FIJ-602
    else Válido (exactamente 7 dígitos)
        UI->>GW: POST /api/v1/fija/gestion-vr/capex/vr/pre-validar
        GW->>GW: Valida token JWT y scope fija:vr:assign
        GW->>BE: Forward petición
        BE->>DB: Consulta unicidad de VR (planobra_po)
        DB-->>BE: 0 colisiones
        BE-->>GW: 200 OK (valido = true)
        GW-->>UI: 200 OK
        UI->>UI: Cierra Paso 1 y abre Paso 2 (mdlConfirmacionVr)
    end

    Note over Gestor,UI: 3. Diálogo Confirmatorio TO BE
    UI-->>Gestor: Despliega "¿Está seguro de asignar el vale de reserva?"
    alt Gestor presiona "Cancelar"
        Gestor->>UI: Clic en btnCancelarConfirmacionVr
        UI->>UI: Reabre Paso 1 conservando "0101013"
    else Gestor presiona "Si, Asignar VR"
        Gestor->>UI: Clic en btnConfirmarAsignacionVr
        UI->>UI: Emite evento hacia transacción HU-FIJ-214
    end
```

---

## 8. Manejo de Errores, Excepciones y Resiliencia

| Código HTTP | Excepción Backend | Causa Raíz | Acción Resolutiva en Frontend | Mensaje Oficial |
| :---: | :--- | :--- | :--- | :--- |
| `400` | `MethodArgumentNotValidException` | Máscara de 7 dígitos no satisfecha o caracteres prohibidos. | Resalta `txtCodigoVr` en rojo e impide el avance a Paso 2. | `MSG-FIJ-602` |
| `401` | `AuthenticationCredentialsNotFoundException` | Token JWT ausente, expirado o con firma criptográfica corrupta. | Redirige al flujo de login centralizado SSO. | `MSG-FIJ-601` |
| `403` | `AccessDeniedException` | Perfil sin scope `fija:vr:assign` o perteneciente a contratas EECC. | Presenta Toast de violación de seguridad `SOD-FIJ-001`. | `MSG-FIJ-601` |
| `409` | `ValeReservaDuplicadoException` | El código de VR ya fue asignado en otra orden del sistema. | Bloquea confirmación y alerta al usuario para rectificación. | `MSG-FIJ-611` |
| `422` | `EstadoPoInvalidoException` | La orden PO seleccionada no se encuentra en estado `Pre-aprobado (2)`. | Cierra modales y refresca la fila en la grilla principal. | `MSG-FIJ-ERR-005` |

---

## 9. Observabilidad, Logging Estructurado y Métricas

### 9.1 Formato de Log JSON Estructurado (OpenSearch / CloudWatch)

```json
{
  "timestamp": "2026-11-30T16:45:01.120Z",
  "logLevel": "INFO",
  "service": "fija-gestion-vr-service",
  "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
  "spanId": "00f067aa0ba902b7",
  "eventType": "PRE_VALIDACION_VALE_RESERVA",
  "codigoPo": "2026-881600267",
  "itemplan": "2026-030300015",
  "codigoVrMasked": "010****"
}
```

---

## 10. Estrategia de Pruebas Automatizadas

### 10.1 Prueba Unitaria en Frontend (Jasmine / Karma)

```typescript
describe('VrCaptureModalComponent', () => {
  let component: VrCaptureModalComponent;
  let fixture: ComponentFixture<VrCaptureModalComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [VrCaptureModalComponent]
    }).compileComponents();

    fixture = TestBed.createComponent(VrCaptureModalComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('debe rechazar un código con menos de 7 dígitos y activar mostrarError', () => {
    component.vrForm.patchValue({ codigoVr: '12345' });
    component.onContinuar();
    expect(component.mostrarError).toBeTrue();
  });

  it('debe emitir el código si contiene exactamente 7 dígitos numéricos', () => {
    spyOn(component.continue, 'emit');
    component.vrForm.patchValue({ codigoVr: '0101013' });
    component.onContinuar();
    expect(component.mostrarError).toBeFalse();
    expect(component.continue.emit).toHaveBeenCalledWith('0101013');
  });
});
```

### 10.2 Prueba de Integración en Backend (JUnit 5 + MockMvc)

```java
@SpringBootTest
@AutoConfigureMockMvc
class ValidacionVrControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_fija:vr:assign")
    void preValidarVr_ConCodigoSieteDigitos_Retorna200Ok() throws Exception {
        String payload = """
            {
              "codigoPo": "2026-881600267",
              "itemplan": "2026-030300015",
              "codigoVr": "0101013"
            }
            """;

        mockMvc.perform(post("/api/v1/fija/gestion-vr/capex/vr/pre-validar")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.valido").value(true))
                .andExpect(jsonPath("$.codigoVr").value("0101013"));
    }

    @Test
    @WithMockUser(authorities = "SCOPE_fija:vr:assign")
    void preValidarVr_ConMenosDeSieteDigitos_Retorna400BadRequest() throws Exception {
        String payload = """
            {
              "codigoPo": "2026-881600267",
              "itemplan": "2026-030300015",
              "codigoVr": "12345"
            }
            """;

        mockMvc.perform(post("/api/v1/fija/gestion-vr/capex/vr/pre-validar")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.codigoError").value("MSG-FIJ-602"));
    }
}
```

---

## 11. Matriz de Trazabilidad Técnica y Control de Versiones

| Componente Técnico | Ruta en Repositorio Cloud Target | Responsabilidad |
| :--- | :--- | :--- |
| **API Controller** | `com.telefonica.fija.gestionvr.web.ValidacionVrController` | Exposición REST y verificación de pre-validación de VR. |
| **Service Layer** | `com.telefonica.fija.gestionvr.service.ValidacionVrService` | Lógica de negocio y verificación de unicidad en BD. |
| **Directive UI** | `src/app/shared/directives/numeric-only.directive.ts` | Filtrado estricto de entrada de caracteres numéricos. |
| **Modal Step 1 UI** | `src/app/features/gestion-vr/components/vr-capture-modal.component.ts` | Captura de VR con validación reactiva de 7 dígitos. |
| **Modal Step 2 UI** | `src/app/features/gestion-vr/components/vr-confirm-modal.component.ts` | Diálogo confirmatorio corregido TO BE ("Si, Asignar VR"). |

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Especificación técnica inicial para captura, validación reactiva y diálogo confirmatorio TO BE de Vale de Reserva en órdenes CAPEX. |
