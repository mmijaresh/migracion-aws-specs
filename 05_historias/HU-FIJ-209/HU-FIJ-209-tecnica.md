---
id: "HU-FIJ-209"
title: "Especificación Técnica: Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-209 — Especificación Técnica: Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)

> **Microservicio:** `ms-fija-gestion-vr`  
> **Bounded Context:** `gestion_vr`  
> **Dominio:** `fija`  
> **Subdominio:** `despliegue_fija`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Controlador / Vista Legacy:** `views/vf_gestion_vr/v_bandeja_aprobacion_opex.php::#modalAsignarGrafo`  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La implementación se ajusta a los estándares cloud target institucionales definidos para la modernización de Plan Obra / HubLean:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / Reactive Forms | Componente modal standalone con `FormGroup`, validadores reactivos sincrónicos y directivas de intercepción de teclas (`onKeyPress`). |
| **Diseño y Estilos** | Tailwind CSS / Design System Institucional | Diálogos emergentes con backdrop estático, accesibilidad WCAG 2.1 AA y microinteracciones de error. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación perimetral de JWT Bearer, verificación de claims y mitigación de tráfico abusivo (Rate Limiting). |
| **Backend Core** | Genesis / Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular con Spring Security, Bean Validation (Jakarta Validation) y arquitectura hexagonal. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Verificación transaccional del estado de la orden (`estado_po = 2`, `Pre-aprobado`) previo al bloqueo transaccional. |
| **Event Broker** | Amazon MSK (Managed Streaming for Kafka) | Emisión de eventos de auditoría y telemetría de interacción operativa en el clúster corporativo. |
| **Observabilidad** | OpenTelemetry / Micrometer / CloudWatch | Registro de tiempos de validación, errores de formato (`MSG-FIJ-602`) y métricas de experiencia de usuario. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

La interacción con el diálogo modal y sus servicios de soporte requiere un token JWT Bearer emitido por el Identity Provider corporativo.

### 2.1 Especificación de Scopes y Permisos
* **Scopes OAuth2 Requeridos:** `fija:opex:approve`, `fija:vr:assign`
* **Permiso DB Legacy Mapeado:** `ID: 296` (`Bandeja Aprob (OPEX)`, Permiso Padre `229`)
* **Perfiles Autorizados (SSOT):** `TERRITORIO_INGENIERIA_GESTOR` (145), `TERRITORIO_PEX_GESTOR` (124), `TERRITORIO_PEX_CERTIFICADOR` (150), `TERRITORIO_PEX_HFC_OPERACIONES` (151), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149).

### 2.2 Política de Segregación SoD (`SOD-FIJ-001`)
* Las contratas (EECC) no tienen acceso a la apertura modal de asignación de Vale de Reserva ni a la validación de órdenes.
* **Control en Spring Security (Pre-validación y servicio de estado):**
```java
@PreAuthorize("hasAnyAuthority('SCOPE_fija:opex:approve', 'SCOPE_fija:vr:assign')")
@GetMapping("/api/v1/fija/gestion-vr/opex/po/{codigoPo}/estado-asignacion")
public ResponseEntity<EstadoOrdenAsignacionResponse> consultarEstadoAsignacion(
        @PathVariable String codigoPo,
        @AuthenticationPrincipal Jwt jwt) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento de red no autorizado");
    }

    String userRole = jwt.getClaimAsString("custom:role");
    if (userRole != null && userRole.contains("CONTRATAS")) {
        throw new AccessDeniedException("Acceso restringido: política SOD-FIJ-001");
    }
    return ResponseEntity.ok(gestionVrService.obtenerEstadoOrdenParaCaptura(codigoPo));
}
```

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

Aun cuando la validación de formato opera principalmente del lado del cliente (Angular Reactive Forms), el microservicio expone un endpoint ligero para la pre-verificación de consistencia del Vale de Reserva y el estado de la orden antes de comprometer la transacción atómica de `HU-FIJ-210`:

```yaml
openapi: 3.0.3
info:
  title: Microservicio Fija - Gestión VR (Bandeja OPEX)
  version: 1.0.0
  description: Endpoints de soporte para la validación y captura de Vale de Reserva en órdenes OPEX.
paths:
  /api/v1/fija/gestion-vr/opex/po/{codigoPo}/estado-asignacion:
    get:
      summary: Consulta el estado operativo de la orden para habilitar captura de VR
      operationId: consultarEstadoAsignacion
      security:
        - BearerAuth: [fija:opex:approve, fija:vr:assign]
      parameters:
        - name: codigoPo
          in: path
          required: true
          schema:
            type: string
            pattern: '^[0-9]{4}-[0-9]{9}$'
            example: "2026-030300015"
      responses:
        '200':
          description: Estado verificado conforme para apertura modal
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EstadoOrdenAsignacionResponse'
        '403':
          description: Acceso denegado por SoD o scopes insuficientes
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '404':
          description: Orden de trabajo no localizada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

  /api/v1/fija/gestion-vr/opex/vales-reserva/validar-formato:
    post:
      summary: Validación sintáctica y algorítmica de Vale de Reserva de 7 dígitos
      operationId: validarFormatoValeReserva
      security:
        - BearerAuth: [fija:opex:approve, fija:vr:assign]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ValidarFormatoVrRequest'
      responses:
        '200':
          description: Formato evaluado satisfactoriamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ValidarFormatoVrResponse'
        '400':
          description: Formato o longitud inválida (MSG-FIJ-602)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    EstadoOrdenAsignacionResponse:
      type: object
      required:
        - codigoPo
        - itemplan
        - estadoPoId
        - estadoPoDescripcion
        - permiteCapturaVr
      properties:
        codigoPo:
          type: string
          example: "2026-030300015"
        itemplan:
          type: string
          example: "26-1351322590"
        estadoPoId:
          type: integer
          example: 2
        estadoPoDescripcion:
          type: string
          example: "Pre-aprobado"
        permiteCapturaVr:
          type: boolean
          example: true

    ValidarFormatoVrRequest:
      type: object
      required:
        - valeReserva
      properties:
        valeReserva:
          type: string
          pattern: '^[0-9]{7}$'
          maxLength: 7
          minLength: 7
          example: "6543210"

    ValidarFormatoVrResponse:
      type: object
      required:
        - valeReserva
        - formatoValido
        - mensaje
      properties:
        valeReserva:
          type: string
          example: "6543210"
        formatoValido:
          type: boolean
          example: true
        mensaje:
          type: string
          example: "Formato conforme a regla RN-FIJ-023"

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
          example: "https://api.telefonica.com.pe/errors/bad-request"
        title:
          type: string
          example: "Error de Validación de Formato"
        status:
          type: integer
          example: 400
        detail:
          type: string
          example: "El vale de reserva debe tener 7 dígitos."
        instance:
          type: string
          example: "/api/v1/fija/gestion-vr/opex/vales-reserva/validar-formato"
        code:
          type: string
          example: "MSG-FIJ-602"
```

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Core)

```java
package pe.com.telefonica.fija.gestionvr.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public final class ValeReservaDtos {

    private ValeReservaDtos() {}

    public record EstadoOrdenAsignacionResponse(
            @JsonProperty("codigoPo") String codigoPo,
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("estadoPoId") Integer estadoPoId,
            @JsonProperty("estadoPoDescripcion") String estadoPoDescripcion,
            @JsonProperty("permiteCapturaVr") boolean permiteCapturaVr
    ) {}

    public record ValidarFormatoVrRequest(
            @JsonProperty("valeReserva")
            @NotBlank(message = "El vale de reserva es obligatorio")
            @Size(min = 7, max = 7, message = "El vale de reserva debe tener exactamente 7 dígitos")
            @Pattern(regexp = "^[0-9]{7}$", message = "El vale de reserva debe ser numérico")
            String valeReserva
    ) {}

    public record ValidarFormatoVrResponse(
            @JsonProperty("valeReserva") String valeReserva,
            @JsonProperty("formatoValido") boolean formatoValido,
            @JsonProperty("mensaje") String mensaje
    ) {}
}
```

### 4.2 Modelos e Interfaces en Angular 18+ (Frontend)

```typescript
export interface EstadoOrdenAsignacion {
  codigoPo: string;
  itemplan: string;
  estadoPoId: number;
  estadoPoDescripcion: string;
  permiteCapturaVr: boolean;
}

export interface AsignacionVrPayload {
  codigoPo: string;
  itemplan: string;
  valeReserva: string;
}
```

---

## 5. Esquema de Base de Datos y Persistencia (DDL PostgreSQL)

La verificación de estado para habilitar la captura consulta la tabla principal `planobra_po` asegurando que `estado_po = 2` (`Pre-aprobado`):

```sql
-- Consulta optimizada para verificación previa a la captura
SELECT 
    po.codigo_po,
    po.itemplan,
    po.estado_po AS estado_po_id,
    ep.descripcion AS estado_po_descripcion,
    CASE WHEN po.estado_po = 2 THEN TRUE ELSE FALSE END AS permite_captura_vr
FROM planobra_po po
JOIN estado_po ep ON po.estado_po = ep.id_estado_po
WHERE po.codigo_po = :codigoPo
  AND po.flg_tipo_area = 2; -- Filtro OPEX
```

---

## 6. Lógica de Negocio y Validación Reactiva (Frontend Angular 18+)

Componente standalone con doble validación síncrona en cliente y control de teclado:

```typescript
import { Component, EventEmitter, Input, Output } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';

@Component({
  selector: 'app-modal-asignar-vr-opex',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './modal-asignar-vr-opex.component.html',
  styleUrls: ['./modal-asignar-vr-opex.component.css']
})
export class ModalAsignarVrOpexComponent {
  @Input() visible: boolean = false;
  @Input() codigoPo: string = '';
  @Input() itemplan: string = '';

  @Output() onCancelar = new EventEmitter<void>();
  @Output() onConfirmarAsignacion = new EventEmitter<{ codigoPo: string; valeReserva: string }>();

  // Estados del patrón de 2 pasos seguros
  pasoActual: 'CAPTURA' | 'CONFIRMACION' = 'CAPTURA';
  vrForm: FormGroup;
  mensajeError: string = '';

  constructor(private fb: FormBuilder) {
    this.vrForm = this.fb.group({
      txtValeReserva: ['', [
        Validators.required,
        Validators.minLength(7),
        Validators.maxLength(7),
        Validators.pattern('^[0-9]{7}$')
      ]]
    });
  }

  // Interceptor de teclado para filtrar caracteres no numéricos
  filtrarTeclasNoNumericas(event: KeyboardEvent): void {
    const charCode = event.key.charCodeAt(0);
    if (charCode < 48 || charCode > 57) {
      event.preventDefault(); // Rechazar teclas no numéricas
    }
  }

  // Validación y pase a Paso 2 (Confirmación TO BE)
  continuarAPasoConfirmacion(): void {
    this.mensajeError = '';
    const control = this.vrForm.get('txtValeReserva');

    if (this.vrForm.invalid || !control?.value || control.value.length !== 7) {
      this.mensajeError = 'El vale de reserva debe tener 7 dígitos.'; // MSG-FIJ-602
      control?.markAsTouched();
      return;
    }

    // Avanzar a modal confirmatorio TO BE
    this.pasoActual = 'CONFIRMACION';
  }

  // Descarte en diálogo confirmatorio (retorna a captura)
  descartarConfirmacion(): void {
    this.pasoActual = 'CAPTURA';
  }

  // Confirmación definitiva (dispara evento hacia HU-FIJ-210)
  confirmarDefinitivo(): void {
    const vr = this.vrForm.get('txtValeReserva')?.value;
    this.onConfirmarAsignacion.emit({
      codigoPo: this.codigoPo,
      valeReserva: vr
    });
  }

  // Cancelar y cerrar modal desde Paso 1
  cerrarModal(): void {
    this.vrForm.reset();
    this.pasoActual = 'CAPTURA';
    this.mensajeError = '';
    this.onCancelar.emit();
  }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

El siguiente diagrama detalla la orquestación e interacción de componentes durante la captura y confirmación de dos pasos:

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Auditor)
    participant UI as Angular SPA (Grilla liquiOpex)
    participant Modal as ModalAsignarVR (Component)
    participant GW as AWS API Gateway
    participant MS as ms-fija-gestion-vr (Spring Boot 3)
    participant DB as Aurora PostgreSQL

    Gestor->>UI: Clic en botón superior ACCIÓN (btnAbrirAsignarVR)
    UI->>GW: GET /api/v1/.../po/{codigoPo}/estado-asignacion (JWT Bearer)
    GW->>MS: Valida Scope fija:opex:approve y ABAC
    MS->>DB: SELECT estado_po FROM planobra_po WHERE codigo_po = :po
    DB-->>MS: Retorna estado_po = 2 (Pre-aprobado)
    MS-->>GW: 200 OK { permiteCapturaVr: true }
    GW-->>UI: 200 OK
    UI->>Modal: Desplegar mdlIngresoVR (Paso 1: CAPTURA)

    Gestor->>Modal: Digita caracteres en txtValeReserva
    Note over Modal: onKeyPress filtra caracteres no numéricos [0-9]
    Gestor->>Modal: Clic en btnContinuarVR ("CONTINUAR")
    alt Longitud != 7 dígitos
        Modal-->>Gestor: Resalta borde rojo y muestra MSG-FIJ-602 ("El vale de reserva debe tener 7 dígitos.")
    else Longitud == 7 dígitos numéricos (RN-FIJ-023)
        Modal->>Modal: Oculta Paso 1 y activa mdlConfirmacionVR (Paso 2: CONFIRMACION)
        Modal-->>Gestor: Muestra "¿Está seguro de asignar el vale de reserva?" (MSG-FIJ-CNF-001)
        alt Gestor presiona "Cancelar" (btnDescartarConfirmacion)
            Gestor->>Modal: Clic en Cancelar
            Modal->>Modal: Restaura Paso 1 con valor digitado preservado
        else Gestor presiona "Si, Asignar VR" (btnConfirmarVR)
            Gestor->>Modal: Clic en "Si, Asignar VR"
            Modal->>UI: Emite evento onConfirmarAsignacion({ codigoPo, valeReserva })
            Note over UI: Handover a HU-FIJ-210 para transacción atómica backend
        end
    end
```

---

## 8. Manejo de Errores, Excepciones y Resiliencia

El microservicio utiliza el estándar **RFC 7807 (ProblemDetail)** para reportar errores estructurados:

```java
@RestControllerAdvice
public class GestionVrExceptionHandler {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ProblemDetail handleValidationExceptions(MethodArgumentNotValidException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.BAD_REQUEST, "El vale de reserva debe tener 7 dígitos.");
        problem.setTitle("Error de Validación de Formato");
        problem.setProperty("code", "MSG-FIJ-602");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }

    @ExceptionHandler(AccessDeniedException.class)
    public ProblemDetail handleAccessDenied(AccessDeniedException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.FORBIDDEN, ex.getMessage());
        problem.setTitle("Acceso Denegado por Política SoD");
        problem.setProperty("code", "SOD-FIJ-001");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas

Se implementan métricas con Micrometer y trazas W3C TraceContext:

```java
@Service
public class MetricasGestionVrService {

    private final MeterRegistry meterRegistry;
    private final Counter modalAperturaCounter;
    private final Counter formatoInvalidoCounter;

    public MetricasGestionVrService(MeterRegistry meterRegistry) {
        this.meterRegistry = meterRegistry;
        this.modalAperturaCounter = Counter.builder("fija.gestion_vr.modal_apertura")
                .description("Contador de aperturas del modal de captura de VR")
                .tag("modulo", "liquiOpex")
                .register(meterRegistry);
        this.formatoInvalidoCounter = Counter.builder("fija.gestion_vr.formato_invalido")
                .description("Contador de validaciones fallidas por longitud o caracteres")
                .tag("modulo", "liquiOpex")
                .register(meterRegistry);
    }

    public void registrarAperturaModal() {
        modalAperturaCounter.increment();
    }

    public void registrarFalloFormato() {
        formatoInvalidoCounter.increment();
    }
}
```

---

## 10. Estrategia de Pruebas Automatizadas

### 10.1 Prueba Unitaria en Frontend (Jasmine / Angular Test Bed)

```typescript
describe('ModalAsignarVrOpexComponent', () => {
  let component: ModalAsignarVrOpexComponent;
  let fixture: ComponentFixture<ModalAsignarVrOpexComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ModalAsignarVrOpexComponent]
    }).compileComponents();

    fixture = TestBed.createComponent(ModalAsignarVrOpexComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('debe rechazar cadenas con menos de 7 dígitos y activar mensaje MSG-FIJ-602', () => {
    component.vrForm.get('txtValeReserva')?.setValue('12345');
    component.continuarAPasoConfirmacion();

    expect(component.pasoActual).toBe('CAPTURA');
    expect(component.mensajeError).toBe('El vale de reserva debe tener 7 dígitos.');
  });

  it('debe avanzar a paso CONFIRMACION cuando se ingresan exactamente 7 dígitos numéricos', () => {
    component.vrForm.get('txtValeReserva')?.setValue('6543210');
    component.continuarAPasoConfirmacion();

    expect(component.pasoActual).toBe('CONFIRMACION');
    expect(component.mensajeError).toBe('');
  });
});
```

### 10.2 Prueba de Integración en Backend (Spring Boot Test)

```java
@SpringBootTest
@AutoConfigureMockMvc
class ValeReservaControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:opex:approve"})
    void validarFormato_conSieteDigitos_retorna200Ok() throws Exception {
        String jsonRequest = "{\"valeReserva\":\"6543210\"}";

        mockMvc.perform(post("/api/v1/fija/gestion-vr/opex/vales-reserva/validar-formato")
                .contentType(MediaType.APPLICATION_JSON)
                .content(jsonRequest))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.formatoValido").value(true));
    }

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:opex:approve"})
    void validarFormato_conLongitudInvalida_retorna400BadRequest() throws Exception {
        String jsonRequest = "{\"valeReserva\":\"12345\"}";

        mockMvc.perform(post("/api/v1/fija/gestion-vr/opex/vales-reserva/validar-formato")
                .contentType(MediaType.APPLICATION_JSON)
                .content(jsonRequest))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.code").value("MSG-FIJ-602"));
    }
}
```

---

## 11. Matriz de Trazabilidad Técnica y Control de Versiones

| Parámetro / Componente | Implementación Target | Origen / Requerimiento |
| :--- | :--- | :--- |
| **Componente Modal** | `ModalAsignarVrOpexComponent` | `views/vf_gestion_vr/v_bandeja_aprobacion_opex.php::#modalAsignarGrafo` |
| **Campo de Entrada** | `txtValeReserva` (7 dígitos numéricos) | `txtGrafo` (legacy no validado) |
| **Botón de Confirmación** | `btnConfirmarVR` ("Si, Asignar VR") | `btnAsignarGrafo` (legacy: "Si, Asignar Grafo") |
| **Regla de Formato** | `RN-FIJ-023` (`^[0-9]{7}$`) | Requerimiento de integración logística y SAP |
| **Handover Transaccional** | Emisión a `HU-FIJ-210` (`AprobarPoOpexRequest`) | `controllers/cf_gestion_vr/C_gestion_vr.php::asignarGrafo` |
| **Versión** | `1.0.0` (2026-11-30) | Arquitectura Target Genesis / Spring Boot 3 |
