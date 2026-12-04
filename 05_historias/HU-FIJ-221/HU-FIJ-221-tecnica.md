---
id: "HU-FIJ-221"
title: "Especificación Técnica: Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-076"
  - "RN-FIJ-077"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-221 — Especificación Técnica: Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE

> **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`)  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · Amazon S3 · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la evaluación transaccional, control presupuestal, carga de evidencias de exceso y cierre formal de la Solicitud de Vale de Reserva se implementa bajo un esquema Cloud-Native escalable y resiliente:

```
[ Frontend: Angular 18+ (Reactive Forms / MatDialog / Signals) ]
                                    │
                         HTTPS / TLS 1.3 (REST / Multipart)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                     OAuth2 / JWT Token Validation (ABAC)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: EvaluacionSolicitudVrController
              ├── Security: EeccMultiTenantFilter (RN-GLO-002)
              ├── Service: EvaluacionSolicitudVrService
              │     ├── 1. Evaluar Exceso Previo (RN-FIJ-076)
              │     ├── 2. Control Presupuestal Cotizado vs Nuevo Total
              │     ├── 3. Subir Evidencia Excel a Amazon S3 (RN-FIJ-077)
              │     └── 4. Transaccionar en Base de Datos (@Transactional)
              ├── Client: AmazonS3Client (AWS SDK v2)
              └── Repository: SolicitudVrRepository & SolicitudExcesoRepository
                                    │
               ┌────────────────────┴────────────────────┐
               ▼                                         ▼
   [ Amazon S3 Bucket ]               [ Amazon Aurora PostgreSQL 16 ]
   Evidencias Excel (<= 40 MB)        ├── solicitud_vale_reserva
   Prefijo: /excesos-vr/              ├── solicitud_vale_reserva_detalle
                                      └── solicitud_exceso_obra
```

### Componentes Arquitecturales
- **Backend Runtime:** Java 21 LTS con Spring Boot 3.3.x, haciendo uso de Virtual Threads (Loom) para procesamiento asíncrono y despacho concurrente de transferencias multipart hacia Amazon S3.
- **Frontend SPA:** Angular 18+ con componentes standalone, integración con `MatDialog` bloqueante (`disableClose: true`) y manejo reactivo de estados de carga (`isSubmittingSignal`).
- **Almacenamiento de Objetos:** Amazon S3 con cifrado SSE-S3 / SSE-KMS, ciclo de vida configurado y URLs presignadas para auditoría de archivos Excel de hasta 40 MB (`RN-FIJ-077`).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 Serverless v2 con transaccionalidad ACID estricta (`READ_COMMITTED`) y bloqueo pesimista en la tabla de excesos para evitar colisiones de concurrencia.
- **Seguridad Perimetral:** AWS WAF v2 + AWS API Gateway validando claims JWT (`custom:eecc_id == itemplan.eecc_id`) y scopes (`fija:vr:request:create`, `fija:exceso:request`).

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

### 2.1 Matriz de Control de Acceso (RBAC / ABAC)
El acceso al cierre y envío de solicitudes está gobernado por el Permiso de Base de Datos ID `125` (`getSolicitudVR`).

| Perfil / Rol | Scope JWT Requerido | Permiso BD (ID) | Nivel de Acceso | Validación de Tenencia (ABAC) |
| :--- | :--- | :---: | :--- | :--- |
| `TERRITORIO_INGENIERIA_CONTRATAS` | `fija:vr:request:create`, `fija:exceso:request` | `125` | Operador Principal (EECC) | Restricción estricta: `custom:eecc_id == po.id_empresa_colab`. Carga evidencias de exceso y confirma solicitudes. |
| `TERRITORIO_INGENIERIA_GESTOR` | `fija:vr:request:create` | `125` | Supervisión TDP | Acceso nacional irrestricto de consulta y recepción para aprobación downstream. |
| `DESPLIEGUE_SOPORTE` | `fija:vr:request:create` | `125` | Soporte Operativo | Consulta y diagnóstico sobre bolsas presupuestales y catálogos. |

### 2.2 Política de Bloqueo por Concurrencia y Tenencia Multi-Tenant
1. **Validación de Tenencia:** El backend extrae el claim `custom:eecc_id` del token JWT verificado y comprueba que coincida unívocamente con la contrata asignada al ItemPlan/PTR consultado.
2. **Control de Concurrencia de Excesos (`RN-FIJ-076`):** Antes de cualquier inserción, se ejecuta un `SELECT COUNT(*) FROM solicitud_exceso_obra WHERE codigo_po = ? AND estado = 'PENDIENTE_APROBACION'`. Si el conteo es mayor a cero, la transacción aborta con código HTTP `409 Conflict`.

---

## 3. Especificación de Endpoints REST (Contratos OpenAPI 3.0)

### 3.1 Evaluación Presupuestal Previa (Disparada por `btnAceptar`)
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes/evaluar`
- **Descripción:** Evalúa el estado de la PTR y compara el nuevo total resultante frente al presupuesto cotizado de materiales, determinando el escenario modal a desplegar en la SPA.

#### Payload de Solicitud (`POST`)
```json
{
  "codigo_po": "2024-0014521",
  "itemplan": "24-0012345678",
  "total_materiales_solicitud": 20681.88,
  "movimientos": [
    {
      "codigo_material": "10402520019",
      "tipo_movimiento": "ADICIONAR",
      "cantidad_operar": 3.00,
      "costo_material": 235.52
    }
  ]
}
```

#### Respuestas Posibles

##### A) Escenario A: Exceso Pendiente (`200 OK`)
```json
{
  "timestamp": "2026-11-30T18:00:00Z",
  "status": 200,
  "data": {
    "escenario": "ESCENARIO_A_EXCESO_PENDIENTE",
    "puede_continuar": false,
    "codigo_mensaje": "MSG-FIJ-647",
    "mensaje": "No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."
  }
}
```

##### B) Escenario B: Supera Presupuesto Cotizado (`200 OK`)
```json
{
  "timestamp": "2026-11-30T18:00:00Z",
  "status": 200,
  "data": {
    "escenario": "ESCENARIO_B_EXCESO_PRESUPUESTAL",
    "puede_continuar": true,
    "requiere_exceso": true,
    "desglose_financiero": {
      "monto_cotizado_material": 4153.24,
      "monto_consumido": 0.00,
      "nuevo_total_solicitud": 20681.88,
      "monto_exceso": 16528.64
    },
    "codigo_mensaje": "MSG-FIJ-648"
  }
}
```

##### C) Escenario C: Dentro del Presupuesto (`200 OK`)
```json
{
  "timestamp": "2026-11-30T18:00:00Z",
  "status": 200,
  "data": {
    "escenario": "ESCENARIO_C_ESTANDAR",
    "puede_continuar": true,
    "requiere_exceso": false,
    "codigo_mensaje": "MSG-FIJ-649",
    "mensaje": "¿Está seguro de realizar esta acción? Al aceptar, se registrará el formulario."
  }
}
```

---

### 3.2 Registro Transaccional Estándar (Escenario C)
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes`
- **Descripción:** Persiste formalmente el Vale de Reserva y sus partidas cuando no existe sobrecosto de materiales.

#### Respuesta Exitosa (`201 Created`)
```json
{
  "timestamp": "2026-11-30T18:00:01Z",
  "status": 201,
  "data": {
    "id_solicitud_vr": 98451,
    "codigo_solicitud": "201936029",
    "estado": "PENDIENTE_VALIDACION",
    "fecha_registro": "2026-11-30T18:00:01Z",
    "mensaje": "Operación Exitosa: Se registró la solicitud correctamente. Código de Solicitud: 201936029"
  }
}
```

---

### 3.3 Registro de Solicitud de Exceso con Archivo S3 (Escenario B)
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes-exceso`
- **Content-Type:** `multipart/form-data`
- **Parámetros Multipart:**
  - `datos` (Part tipo JSON): Estructura con `codigo_po`, `monto_exceso`, `justificacion_comentario` y detalle de movimientos.
  - `archivo_evidencia` (Part tipo Binary): Archivo Excel `.xlsx` o `.xls` ($\le 40$ MB).

#### Respuesta Exitosa (`201 Created`)
```json
{
  "timestamp": "2026-11-30T18:00:02Z",
  "status": 201,
  "data": {
    "id_solicitud_exceso": 4120,
    "codigo_solicitud": "201936030",
    "s3_key": "excesos-vr/2026/11/2024-0014521_1764525602.xlsx",
    "monto_exceso": 16528.64,
    "estado": "PENDIENTE_APROBACION_GESTOR",
    "mensaje": "Operación Exitosa: Se generó la solicitud de exceso correctamente. Código de Solicitud: 201936030"
  }
}
```

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- 1. Cabecera Transaccional de Solicitud de Vale de Reserva
CREATE TABLE IF NOT EXISTS fija_gestion_vr.solicitud_vale_reserva (
    id_solicitud_vr         BIGSERIAL PRIMARY KEY,
    codigo_solicitud        VARCHAR(20) NOT NULL UNIQUE,
    codigo_po               VARCHAR(30) NOT NULL,
    itemplan                VARCHAR(30) NOT NULL,
    vale_reserva            VARCHAR(10) NOT NULL,
    id_empresa_colab        INTEGER NOT NULL,
    id_jefatura             INTEGER NOT NULL,
    centro                  VARCHAR(10) NOT NULL DEFAULT 'PR02',
    almacen                 VARCHAR(10) NOT NULL,
    estado_solicitud        VARCHAR(30) NOT NULL DEFAULT 'PENDIENTE_VALIDACION',
    monto_total             NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    es_exceso               BOOLEAN NOT NULL DEFAULT FALSE,
    id_solicitud_exceso     BIGINT,
    usuario_registro        VARCHAR(50) NOT NULL,
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_solicitud_vr_po ON fija_gestion_vr.solicitud_vale_reserva(codigo_po);
CREATE INDEX idx_solicitud_vr_itemplan ON fija_gestion_vr.solicitud_vale_reserva(itemplan);
CREATE INDEX idx_solicitud_vr_estado ON fija_gestion_vr.solicitud_vale_reserva(estado_solicitud);

-- 2. Tabla de Solicitudes de Ampliación de Costo (Exceso)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.solicitud_exceso_obra (
    id_solicitud_exceso     BIGSERIAL PRIMARY KEY,
    codigo_solicitud        VARCHAR(20) NOT NULL UNIQUE,
    codigo_po               VARCHAR(30) NOT NULL,
    itemplan                VARCHAR(30) NOT NULL,
    monto_cotizado_material NUMERIC(14, 2) NOT NULL,
    monto_consumido         NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    nuevo_monto_total       NUMERIC(14, 2) NOT NULL,
    monto_exceso            NUMERIC(14, 2) NOT NULL,
    comentario_justificacion TEXT NOT NULL,
    s3_bucket               VARCHAR(100) NOT NULL,
    s3_key_evidencia        VARCHAR(300) NOT NULL,
    nombre_archivo_original VARCHAR(250) NOT NULL,
    tamano_bytes            BIGINT NOT NULL,
    estado                  VARCHAR(30) NOT NULL DEFAULT 'PENDIENTE_APROBACION',
    usuario_registro        VARCHAR(50) NOT NULL,
    usuario_aprobacion      VARCHAR(50),
    fecha_aprobacion        TIMESTAMP WITH TIME ZONE,
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    CONSTRAINT chk_monto_exceso_positivo CHECK (monto_exceso > 0)
);

CREATE INDEX idx_solicitud_exceso_po ON fija_gestion_vr.solicitud_exceso_obra(codigo_po);
CREATE INDEX idx_solicitud_exceso_estado ON fija_gestion_vr.solicitud_exceso_obra(estado);
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Operador EECC (Navegador)
    participant Angular as SPA Angular 18+ (MatDialog)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant S3 as Amazon S3 Bucket (Evidencias)
    participant Aurora as Amazon Aurora PostgreSQL

    Note over Contrata, Aurora: 1. Disparo de Evaluación al pulsar "Aceptar" al pie de la grilla
    Contrata->>Angular: Clic en botón "Aceptar"
    Angular->>APIGW: POST /api/v1/fija/gestion-vr/solicitudes/evaluar
    APIGW->>Backend: Validar JWT y delegar petición
    Backend->>Aurora: SELECT COUNT(*) FROM solicitud_exceso_obra WHERE codigo_po = ? AND estado = 'PENDIENTE_APROBACION'
    Aurora-->>Backend: Conteo de solicitudes pendientes

    alt Escenario A: Exceso Pendiente de Aprobación (RN-FIJ-076)
        Backend-->>Angular: 200 OK (ESCENARIO_A_EXCESO_PENDIENTE / MSG-FIJ-647)
        Angular-->>Contrata: Despliega mdlMensajeInformativo ("Mensaje Informativo")
        Contrata->>Angular: Clic en botón "OK"
        Angular-->>Contrata: Cierra diálogo y preserva grilla intacta
    else Escenario B: Nuevo Monto > Cotizado (RN-FIJ-077)
        Backend->>Aurora: SELECT monto_cotizado FROM planobra_po WHERE codigo_po = ?
        Aurora-->>Backend: Monto Cotizado: S/. 4,153.24
        Backend-->>Angular: 200 OK (ESCENARIO_B_EXCESO_PRESUPUESTAL / Desglose Financiero)
        Angular-->>Contrata: Despliega mdlExcesoPresupuestal con desglose económico
        Contrata->>Angular: Selecciona Excel (<= 40 MB) + digita justificación + Clic en "¡Sí, generar solicitud!"
        Angular->>APIGW: POST /api/v1/fija/gestion-vr/solicitudes-exceso (multipart/form-data)
        APIGW->>Backend: Streaming de archivo y metadatos
        Backend->>S3: PutObject (s3://.../excesos-vr/2026/11/PTR_timestamp.xlsx)
        S3-->>Backend: 200 OK (ETag generado)
        Backend->>Aurora: INSERT INTO solicitud_exceso_obra & solicitud_vale_reserva
        Aurora-->>Backend: Commit Exitoso (Código Solicitud: 201936030)
        Backend-->>Angular: 201 Created (Código 201936030)
        Angular-->>Contrata: Despliega mdlCodigoSolicitud ("Código de Solicitud: 201936030")
        Contrata->>Angular: Clic en "Aceptar"
        Angular->>Angular: Ejecuta resetForm() integral TO BE
        Angular-->>Contrata: Pantalla en estado inicial limpio
    else Escenario C: Dentro del Presupuesto Cotizado (Happy Path)
        Backend-->>Angular: 200 OK (ESCENARIO_C_ESTANDAR / MSG-FIJ-649)
        Angular-->>Contrata: Despliega mdlConfirmacionEstandar (Cabecera roja #ff0000)
        Contrata->>Angular: Clic en botón azul marino "Aceptar"
        Angular->>APIGW: POST /api/v1/fija/gestion-vr/solicitudes
        APIGW->>Backend: Despachar guardado estándar
        Backend->>Aurora: INSERT INTO solicitud_vale_reserva & detalle (TX Serializable)
        Aurora-->>Backend: Commit Exitoso (Código Solicitud: 201936029)
        Backend-->>Angular: 201 Created (Código 201936029)
        Angular-->>Contrata: Despliega mdlCodigoSolicitud ("Código de Solicitud: 201936029")
        Contrata->>Angular: Clic en "Aceptar"
        Angular->>Angular: Ejecuta resetForm() integral TO BE
        Angular-->>Contrata: Pantalla en estado inicial limpio
    end
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.util.List;

public final class EvaluacionSolicitudDtos {

    public enum EscenarioEvaluacion {
        ESCENARIO_A_EXCESO_PENDIENTE,
        ESCENARIO_B_EXCESO_PRESUPUESTAL,
        ESCENARIO_C_ESTANDAR
    }

    public record EvaluarSolicitudRequest(
        @NotBlank @JsonProperty("codigo_po") String codigoPo,
        @NotBlank @JsonProperty("itemplan") String itemplan,
        @NotNull @JsonProperty("total_materiales_solicitud") BigDecimal totalMaterialesSolicitud,
        @NotNull @JsonProperty("movimientos") List<MovimientoDto> movimientos
    ) {}

    public record DesgloseFinancieroDto(
        @JsonProperty("monto_cotizado_material") BigDecimal montoCotizadoMaterial,
        @JsonProperty("monto_consumido") BigDecimal montoConsumido,
        @JsonProperty("nuevo_total_solicitud") BigDecimal nuevoTotalSolicitud,
        @JsonProperty("monto_exceso") BigDecimal montoExceso
    ) {}

    public record EvaluarSolicitudResponse(
        @JsonProperty("escenario") EscenarioEvaluacion escenario,
        @JsonProperty("puede_continuar") boolean puedeContinuar,
        @JsonProperty("requiere_exceso") boolean requiereExceso,
        @JsonProperty("desglose_financiero") DesgloseFinancieroDto desgloseFinanciero,
        @JsonProperty("codigo_mensaje") String codigoMensaje,
        @JsonProperty("mensaje") String mensaje
    ) {}

    public record RegistrarSolicitudVrResponse(
        @JsonProperty("id_solicitud_vr") Long idSolicitudVr,
        @JsonProperty("codigo_solicitud") String codigoSolicitud,
        @JsonProperty("estado") String estado,
        @JsonProperty("mensaje") String mensaje
    ) {}
}
```

---

### 6.2 Modelos TypeScript e Interfaces (Angular 18+)

```typescript
export type TipoEscenario = 'ESCENARIO_A_EXCESO_PENDIENTE' | 'ESCENARIO_B_EXCESO_PRESUPUESTAL' | 'ESCENARIO_C_ESTANDAR';

export interface DesgloseFinanciero {
  montoCotizadoMaterial: number;
  montoConsumido: number;
  nuevoTotalSolicitud: number;
  montoExceso: number;
}

export interface EvaluacionSolicitudResult {
  escenario: TipoEscenario;
  puedeContinuar: boolean;
  requiereExceso: boolean;
  desgloseFinanciero?: DesgloseFinanciero;
  codigoMensaje: string;
  mensaje: string;
}

export interface SolicitudConfirmadaResponse {
  codigoSolicitud: string;
  estado: string;
  mensaje: string;
}
```

---

## 7. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Regla / Mensaje Asociado | Causa y Resolución Técnica |
| :--- | :---: | :--- | :--- |
| `ERR_EXCESO_PENDIENTE` | `409 Conflict` | `MSG-FIJ-647` | La PTR registra una solicitud de exceso previa en estado pendiente. Retornar bloqueo informativo. |
| `ERR_TAMANO_EXCEDIDO` | `413 Payload Too Large` | `RN-FIJ-077` | El archivo adjunto supera el límite de 40 MB. Restringir en el componente Angular y en API Gateway. |
| `ERR_EXTENSION_INVALIDA` | `415 Unsupported Media Type` | `RN-FIJ-077` | El archivo subido no corresponde a `.xlsx` o `.xls`. Validar magic numbers en backend. |
| `ERR_COMENTARIO_VACIO` | `400 Bad Request` | `RN-FIJ-077` | Intento de enviar una solicitud de exceso sin justificación técnica. Exigir comentario obligatorio. |

---

## 8. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 8.1 Métricas Micrometer
- `fija.vr.solicitudes.evaluaciones`: Total de evaluaciones presupuestales despachadas.
- `fija.vr.solicitudes.excesos_generados`: Contador de solicitudes de ampliación de costo registradas con éxito.
- `fija.vr.s3.upload_duration_seconds`: Histograma de tiempo de subida de evidencias Excel a Amazon S3.

### 8.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T18:00:02.450Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "9b8d3c6f2e015a4b",
  "span_id": "d4f2a1b3e6c78902",
  "event": "SOLICITUD_EXCESO_REGISTRADA",
  "codigo_po": "2024-0014521",
  "itemplan": "24-0012345678",
  "codigo_solicitud": "201936030",
  "monto_exceso": 16528.64,
  "s3_key": "excesos-vr/2026/11/2024-0014521_1764525602.xlsx",
  "usuario_id": "US_EECC_1204",
  "mensaje": "Solicitud de exceso registrada con evidencia documental en S3 y encolada para aprobación del Gestor TDP"
}
```

---

## 9. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, signal } from '@angular/core';
import { MatDialog } from '@angular/material/dialog';
import { EvaluacionSolicitudResult, SolicitudConfirmadaResponse } from './evaluacion-vr.models';
import { EvaluacionSolicitudVrService } from './evaluacion-vr.service';

@Component({
  selector: 'app-evaluacion-solicitud-vr',
  standalone: true,
  templateUrl: './evaluacion-solicitud-vr.component.html',
  styleUrls: ['./evaluacion-solicitud-vr.component.scss']
})
export class EvaluacionSolicitudVrComponent {

  readonly isSubmitting = signal<boolean>(false);
  readonly codigoGenerado = signal<string | null>(null);

  constructor(
    private readonly evaluacionService: EvaluacionSolicitudVrService,
    private readonly dialog: MatDialog
  ) {}

  onAceptarClick(datosFormulario: any): void {
    this.isSubmitting.set(true);

    this.evaluacionService.evaluarPresupuesto(datosFormulario).subscribe({
      next: (resultado: EvaluacionSolicitudResult) => {
        this.isSubmitting.set(false);
        this.procesarEscenario(resultado, datosFormulario);
      },
      error: (err) => {
        this.isSubmitting.set(false);
        console.error('Error al evaluar solicitud VR:', err);
      }
    });
  }

  private procesarEscenario(resultado: EvaluacionSolicitudResult, datosFormulario: any): void {
    switch (resultado.escenario) {
      case 'ESCENARIO_A_EXCESO_PENDIENTE':
        this.abrirModalInformativoBloqueo(resultado.mensaje);
        break;
      case 'ESCENARIO_B_EXCESO_PRESUPUESTAL':
        this.abrirModalExcesoPresupuestal(resultado.desgloseFinanciero!, datosFormulario);
        break;
      case 'ESCENARIO_C_ESTANDAR':
        this.abrirModalConfirmacionEstandar(datosFormulario);
        break;
    }
  }

  private abrirModalInformativoBloqueo(mensaje: string): void {
    // Despliega mdlMensajeInformativo con MSG-FIJ-647 y botón OK
  }

  private abrirModalExcesoPresupuestal(desglose: any, datosFormulario: any): void {
    // Despliega mdlExcesoPresupuestal exigiendo Excel (<= 40 MB) y justificación
  }

  private abrirModalConfirmacionEstandar(datosFormulario: any): void {
    // Despliega mdlConfirmacionEstandar con cabecera roja (#ff0000)
  }

  mostrarCodigoYResetear(codigoSolicitud: string): void {
    this.codigoGenerado.set(codigoSolicitud);
    // Al presionar "Aceptar" en mdlCodigoSolicitud, se ejecuta resetForm() integral
  }

  resetForm(): void {
    this.codigoGenerado.set(null);
    // Limpieza total reactiva de la cabecera y grilla de materiales
  }
}
```

---

## 10. Estrategia de Pruebas Automatizadas (TDD)

### 10.1 Pruebas Unitarias de Backend (JUnit 5 + Mockito)
- **`debeRetornarEscenarioACuandoExisteExcesoPendiente`:** Verifica que si la consulta a `solicitud_exceso_obra` retorna registros pendientes, se responda con `ESCENARIO_A_EXCESO_PENDIENTE` y `MSG-FIJ-647`.
- **`debeRetornarEscenarioBCuandoNuevoMontoSuperaCotizado`:** Constata que cuando la sumatoria de materiales excede la cotización, se calcule el exceso exacto y se responda con `ESCENARIO_B_EXCESO_PRESUPUESTAL`.
- **`debeRechazarArchivosMayoresA40MB`:** Comprueba que un intento de adjuntar un archivo de 41 MB lance `PayloadTooLargeException`.
- **`debePersistirSolicitudYGenerarCodigoCorrelativo`:** Verifica que en el escenario estándar se genere el código unívoco y se retorne HTTP 201 Created.

### 10.2 Pruebas de Frontend (Jasmine / Karma)
- **`should open standard confirmation dialog when within budget`:** Comprueba la apertura de `mdlConfirmacionEstandar` al recibir `ESCENARIO_C_ESTANDAR`.
- **`should trigger resetForm when closing final code dialog`:** Verifica que tras aceptar en `mdlCodigoSolicitud` la pantalla quede 100% reseteada y limpia.
