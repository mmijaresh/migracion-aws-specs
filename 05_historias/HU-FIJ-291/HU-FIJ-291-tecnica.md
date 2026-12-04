---
id: "HU-FIJ-291"
title: "Especificación Técnica: Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-290"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-VR-001"
  - "RN-FIJ-VR-002"
  - "RN-FIJ-VR-003"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-291 — Especificación Técnica: Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento

> **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL 16 · Amazon MSK (Kafka) · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la atención transaccional de partidas dentro del modal `mdlGestionMateriales` combina consistencia ACID con bloqueo pesimista a nivel de cabecera de solicitud (evitando condiciones de carrera en la regla de consolidación al 100%) y publicación confiable hacia el canal del robot RPA (`RPASAPUSER`) mediante patrón **Transactional Outbox** sobre Amazon MSK (Kafka):

```
[ Frontend: Angular 18+ (MatDialog / Signals / *hasPermission) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                  OAuth2 / JWT + Scopes Granulares SoD
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: AtencionMaterialesVrController
              ├── Security: ManualValidateRoleGuard (SCOPE_fija:vr:manual:validate)
              ├── Service: AtencionMaterialesVrService (@Transactional)
              │     ├── 1. Consultar Partidas y Capacidades UI (RN-FIJ-VR-001 / 002)
              │     ├── 2. Despachar a RPA (CHECK RPA -> Outbox Kafka)
              │     ├── 3. Validar Manual Exclusivo Soporte (FOR UPDATE + Auditoría)
              │     ├── 4. Rechazar con Sustento Obligatorio (MSG-FIJ-VR-010)
              │     └── 5. ConsolidacionSolicitudService (Regla 100% RN-FIJ-VR-003)
              └── Repository: SolicitudVrRepository, DetalleRepository, AuditoriaRepository
                                    │
               ┌────────────────────┴────────────────────┐
               ▼                                         ▼
  [ Amazon Aurora PostgreSQL 16 ]             [ Amazon MSK (Kafka) ]
  ├── solicitud_vale_reserva                  ├── fija.gestion-vr.rpa.asignado
  ├── solicitud_vale_reserva_detalle          └── fija.gestion-vr.solicitud.consolidada
  ├── auditoria_atencion_vr                       (Consumido por RPASAPUSER / SAP)
  └── outbox_event
```

### Consideraciones Arquitecturales y Lineamientos CoE
- **CoE Seguridad (`RN-FIJ-VR-001`):** La restricción de la casilla `VALIDAR` se impone obligatoriamente en **dos capas**: ocultamiento visual en el DOM para usuarios estándar y validación estricta `@PreAuthorize("hasAuthority('SCOPE_fija:vr:manual:validate')")` en el controlador backend (con estrategia pluggable para la transición desde el listado nominal `JROMERO`/`AROMANI` hacia el rol RBAC `DESPLIEGUE_SOPORTE`).
- **CoE Integración (Patrón Outbox + Kafka MSK):** Para garantizar que la asignación `CHECK RPA` no quede inconsistente entre PostgreSQL y la cola del robot RPA en caso de falla de red, el evento `fija.gestion-vr.rpa.asignado` se escribe en la tabla `outbox_event` dentro de la misma transacción ACID y un relay asíncrono lo publica hacia Amazon MSK con clave de partición `codigo_solicitud`.
- **Integridad de Concurrencia (`RN-FIJ-VR-003`):** El servicio `ConsolidacionSolicitudService` adquiere bloqueo pesimista (`LockModeType.PESSIMISTIC_WRITE`) sobre la fila padre en `solicitud_vale_reserva` antes de recalcular el estado consolidado, evitando que dos dictámenes simultáneos pierdan la transición al 100%.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

### 2.1 Matriz de Control de Acceso por Endpoint

| Endpoint | Método | Scope JWT Obligatorio | Perfiles Autorizados | Validación Adicional |
| :--- | :---: | :--- | :--- | :--- |
| `/solicitudes/{codigo}/materiales` | `GET` | `fija:vr:read` | Todos los perfiles con Permiso `128` (No EECC) | Retorna bandera `can_manual_validate` según claim/rol |
| `/solicitudes/{codigo}/asignar-rpa` | `POST` | `fija:vr:rpa:assign` | Gestores TDP + Soporte (Permiso `128`) | Rechaza partidas tipo `MODIFICAR` (ya pre-automatizadas) |
| `/solicitudes/{codigo}/validar-manual` | `POST` | `fija:vr:manual:validate` | **Exclusivo `DESPLIEGUE_SOPORTE` (ID `106`)** | HTTP `403 Forbidden` a cualquier otro perfil (`RN-FIJ-VR-001`) |
| `/solicitudes/{codigo}/rechazar-manual` | `POST` | `fija:vr:reject` | Todo gestor autorizado con Permiso `128` | Exige `motivo_rechazo` no vacío (`MSG-FIJ-VR-010`) |

---

## 3. Especificación de Endpoints REST (Contratos OpenAPI 3.0)

### 3.1 Obtener Detalle de Partidas del Modal (10 Columnas)
- **Método y Ruta:** `GET /api/v1/fija/gestion-vr/solicitudes/{codigo}/materiales`
- **Descripción:** Recupera las partidas de materiales asociadas a la solicitud junto con los metadatos de permisos del usuario autenticado.

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:45:00Z",
  "status": 200,
  "data": {
    "codigo_solicitud": "201936029",
    "itemplan": "26-6960383674",
    "estado_consolidado": "ATENCIÓN PENDIENTE",
    "can_manual_validate": true,
    "items_gestionados": 0,
    "total_items": 2,
    "partidas": [
      {
        "id_solicitud_detalle": 5001,
        "ptr": "2026-1991300067",
        "codigo_solicitud": "201936029",
        "codigo_material": "10402570070",
        "material": "TROBA HFC MARCA HARMONIC",
        "cantidad": 1.00,
        "tipo_solicitud": "ADICIONAR",
        "vr": "6123443",
        "permite_check_rpa": true,
        "check_rpa_activo": false,
        "estado_item": "PENDIENTE",
        "motivo_rechazo": null
      },
      {
        "id_solicitud_detalle": 5002,
        "ptr": "2026-1991300067",
        "codigo_solicitud": "201936029",
        "codigo_material": "10402520019",
        "material": "CABLE FIBRA OPTICA 48 FO",
        "cantidad": 32.00,
        "tipo_solicitud": "MODIFICAR",
        "vr": "6123443",
        "permite_check_rpa": false,
        "check_rpa_activo": true,
        "estado_item": "PENDIENTE",
        "motivo_rechazo": null
      }
    ]
  }
}
```

---

### 3.2 Asignar Partidas a Robot RPA (`CHECK RPA`)
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/asignar-rpa`
- **Descripción:** Habilita el envío de partidas de tipo `ADICIONAR` o `DEVOLUCION` hacia el robot RPA y publica el evento en Amazon MSK.

#### Payload de Solicitud (`POST`)
```json
{
  "ids_solicitud_detalle": [5001]
}
```

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:45:10Z",
  "status": 200,
  "data": {
    "codigo_solicitud": "201936029",
    "items_asignados_rpa": 1,
    "estado_rpa": "RPA 100%",
    "codigo_mensaje": "MSG-FIJ-VR-005",
    "mensaje": "Se asignó el material de la solicitud 201936029 para el robot RPA exitosamente."
  }
}
```

---

### 3.3 Validación Manual Exclusiva (`DESPLIEGUE_SOPORTE`)
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/validar-manual`
- **Descripción:** Registra la aprobación manual irreversible de las partidas marcadas con `chkValidar` y ejecuta la evaluación de consolidación al 100%.

#### Payload de Solicitud (`POST`)
```json
{
  "ids_solicitud_detalle": [5001, 5002]
}
```

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:45:20Z",
  "status": 200,
  "data": {
    "codigo_solicitud": "201936029",
    "items_validados": 2,
    "solicitud_consolidada_100": true,
    "estado_consolidado": "ATENCIÓN TOTAL",
    "codigo_mensaje": "MSG-FIJ-VR-008",
    "mensaje": "La atención y validación manual de la Solicitud 201936029 ha sido procesada exitosamente."
  }
}
```

---

### 3.4 Rechazo Manual Motivado (Todo Gestor Autorizado)
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/rechazar-manual`
- **Descripción:** Rechaza una o varias partidas exigiendo sustento técnico no vacío por cada ítem y ejecuta la evaluación de consolidación al 100%.

#### Payload de Solicitud (`POST`)
```json
{
  "rechazos": [
    {
      "id_solicitud_detalle": 5001,
      "motivo_rechazo": "Metrado excede lo sustentado en plano de diseño aprobado."
    }
  ]
}
```

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:45:30Z",
  "status": 200,
  "data": {
    "codigo_solicitud": "201936029",
    "items_rechazados": 1,
    "solicitud_consolidada_100": false,
    "estado_consolidado": "ATENCIÓN PENDIENTE",
    "codigo_mensaje": "MSG-FIJ-VR-008",
    "mensaje": "La atención y validación manual de la Solicitud 201936029 ha sido procesada exitosamente."
  }
}
```

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- Extensión de atributos de dictamen sobre solicitud_vale_reserva_detalle
ALTER TABLE fija_gestion_vr.solicitud_vale_reserva_detalle
    ADD COLUMN IF NOT EXISTS flg_check_rpa       BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS estado_item         VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    ADD COLUMN IF NOT EXISTS motivo_rechazo      TEXT,
    ADD COLUMN IF NOT EXISTS usuario_dictamen    VARCHAR(60),
    ADD COLUMN IF NOT EXISTS fecha_dictamen      TIMESTAMP WITH TIME ZONE,
    ADD CONSTRAINT chk_estado_item_valido CHECK (estado_item IN ('PENDIENTE', 'EN_RPA', 'VALIDADO', 'RECHAZADO')),
    ADD CONSTRAINT chk_motivo_obligatorio_rechazo CHECK (
        estado_item <> 'RECHAZADO' OR (motivo_rechazo IS NOT NULL AND LENGTH(TRIM(motivo_rechazo)) > 0)
    );

CREATE INDEX IF NOT EXISTS idx_svr_det_solicitud_estado
    ON fija_gestion_vr.solicitud_vale_reserva_detalle (id_solicitud_vr, estado_item);

-- Bitácora Inmutable de Auditoría de Atenciones VR (RN-GLO-001)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.auditoria_atencion_vr (
    id_auditoria            BIGSERIAL PRIMARY KEY,
    id_solicitud_vr         BIGINT NOT NULL,
    id_solicitud_detalle    BIGINT,
    accion                  VARCHAR(30) NOT NULL, -- ASIGNAR_RPA | VALIDAR_MANUAL | RECHAZAR_MANUAL | CONSOLIDAR_100
    estado_anterior         VARCHAR(30) NOT NULL,
    estado_nuevo            VARCHAR(30) NOT NULL,
    motivo_detalle          TEXT,
    usuario_actor           VARCHAR(60) NOT NULL,
    rol_actor               VARCHAR(60) NOT NULL,
    trace_id                VARCHAR(64),
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_aud_vr_solicitud ON fija_gestion_vr.auditoria_atencion_vr (id_solicitud_vr, created_at DESC);

-- Tabla Outbox para publicación transaccional confiable hacia Amazon MSK (Kafka)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.outbox_event (
    id_event                UUID PRIMARY KEY,
    aggregate_type          VARCHAR(60) NOT NULL,
    aggregate_id            VARCHAR(60) NOT NULL,
    topic                   VARCHAR(120) NOT NULL,
    payload_json            JSONB NOT NULL,
    published               BOOLEAN NOT NULL DEFAULT FALSE,
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    published_at            TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_outbox_pending ON fija_gestion_vr.outbox_event (published, created_at) WHERE published = FALSE;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / DESPLIEGUE_SOPORTE
    participant Angular as SPA Angular 18+ (MatDialog)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Amazon Aurora PostgreSQL 16
    participant Kafka as Amazon MSK / Robot RPA

    Note over Operador, Kafka: 1. Apertura del Modal de Atención de Materiales
    Operador->>Angular: Clic en btnGestionarMateriales (HU-FIJ-290)
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/solicitudes/{codigo}/materiales
    APIGW->>Backend: Validar JWT + Permiso 128
    Backend->>Aurora: SELECT partidas detalle + evaluar can_manual_validate
    Aurora-->>Backend: Lista de partidas (10 columnas)
    Backend-->>Angular: 200 OK (partidas + can_manual_validate)
    Angular-->>Operador: Renderiza mdlGestionMateriales (CHECK RPA y VALIDAR condicionados)

    alt Caso A: Despacho a Robot RPA (ADICIONAR / DEVOLUCION)
        Operador->>Angular: Activa btnCheckRpa + Clic en "Aceptar"
        Angular-->>Operador: mdlAdvertenciaCheckRpa (MSG-FIJ-VR-003)
        Operador->>Angular: Confirma "Aceptar"
        Angular->>APIGW: POST /solicitudes/{codigo}/asignar-rpa
        APIGW->>Backend: Validar SCOPE_fija:vr:rpa:assign
        Backend->>Aurora: TX: UPDATE flg_check_rpa=true + INSERT auditoria + INSERT outbox_event
        Aurora-->>Backend: Commit ACID
        Backend->>Kafka: Relay publica fija.gestion-vr.rpa.asignado (consumido por RPASAPUSER)
        Backend-->>Angular: 200 OK (MSG-FIJ-VR-005)
        Angular-->>Operador: mdlExitoCheckRpa ("OK")
    else Caso B: Validación Manual Exclusiva (DESPLIEGUE_SOPORTE)
        Operador->>Angular: Marca chkValidar + Clic en "Aceptar"
        Angular-->>Operador: mdlAdvertenciaValidarManual (MSG-FIJ-VR-006)
        Operador->>Angular: Confirma "Aceptar"
        Angular->>APIGW: POST /solicitudes/{codigo}/validar-manual
        APIGW->>Backend: Validar SCOPE_fija:vr:manual:validate (RN-FIJ-VR-001)
        Backend->>Aurora: TX: SELECT cabecera FOR UPDATE + UPDATE estado_item='VALIDADO' + INSERT auditoria
        Backend->>Backend: ConsolidacionSolicitudService (RN-FIJ-VR-003)
        opt Si 100% de partidas dictaminadas
            Backend->>Aurora: UPDATE solicitud_vale_reserva SET estado_solicitud = ATENCION_TOTAL | ATENCION_PARCIAL
            Backend->>Kafka: Publica fija.gestion-vr.solicitud.consolidada
        end
        Backend-->>Angular: 200 OK (MSG-FIJ-VR-008 + estado_consolidado)
        Angular-->>Operador: mdlExitoValidarManual ("OK") y refresca bandeja
    else Caso C: Rechazo Manual con Sustento (Todo Gestor)
        Operador->>Angular: Digita sustento en txtRechazar + Clic en "Aceptar"
        Angular->>Angular: Validar motivo no vacío (si vacío -> MSG-FIJ-VR-010)
        Angular-->>Operador: mdlAdvertenciaValidarManual (MSG-FIJ-VR-006)
        Operador->>Angular: Confirma "Aceptar"
        Angular->>APIGW: POST /solicitudes/{codigo}/rechazar-manual
        APIGW->>Backend: Validar SCOPE_fija:vr:reject + @NotBlank motivo
        Backend->>Aurora: TX: SELECT FOR UPDATE + UPDATE estado_item='RECHAZADO' + Consolidación 100%
        Backend-->>Angular: 200 OK (MSG-FIJ-VR-008 + estado_consolidado)
        Angular-->>Operador: Confirmación de éxito y refresca bandeja
    end
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.util.List;

public final class AtencionMaterialesDtos {

    public record PartidaAtencionResponse(
        @JsonProperty("id_solicitud_detalle") Long idSolicitudDetalle,
        @JsonProperty("ptr") String ptr,
        @JsonProperty("codigo_solicitud") String codigoSolicitud,
        @JsonProperty("codigo_material") String codigoMaterial,
        @JsonProperty("material") String material,
        @JsonProperty("cantidad") BigDecimal cantidad,
        @JsonProperty("tipo_solicitud") String tipoSolicitud,
        @JsonProperty("vr") String vr,
        @JsonProperty("permite_check_rpa") boolean permiteCheckRpa,
        @JsonProperty("check_rpa_activo") boolean checkRpaActivo,
        @JsonProperty("estado_item") String estadoItem,
        @JsonProperty("motivo_rechazo") String motivoRechazo
    ) {}

    public record ModalAtencionResponse(
        @JsonProperty("codigo_solicitud") String codigoSolicitud,
        @JsonProperty("itemplan") String itemplan,
        @JsonProperty("estado_consolidado") String estadoConsolidado,
        @JsonProperty("can_manual_validate") boolean canManualValidate,
        @JsonProperty("items_gestionados") int itemsGestionados,
        @JsonProperty("total_items") int totalItems,
        @JsonProperty("partidas") List<PartidaAtencionResponse> partidas
    ) {}

    public record AsignarRpaRequest(
        @NotEmpty @JsonProperty("ids_solicitud_detalle") List<Long> idsSolicitudDetalle
    ) {}

    public record ValidarManualRequest(
        @NotEmpty @JsonProperty("ids_solicitud_detalle") List<Long> idsSolicitudDetalle
    ) {}

    public record RechazoItemRequest(
        @NotNull @JsonProperty("id_solicitud_detalle") Long idSolicitudDetalle,
        @NotBlank(message = "MSG-FIJ-VR-010") @JsonProperty("motivo_rechazo") String motivoRechazo
    ) {}

    public record RechazarManualRequest(
        @NotEmpty @Valid @JsonProperty("rechazos") List<RechazoItemRequest> rechazos
    ) {}

    public record DictamenResultadoResponse(
        @JsonProperty("codigo_solicitud") String codigoSolicitud,
        @JsonProperty("solicitud_consolidada_100") boolean solicitudConsolidada100,
        @JsonProperty("estado_consolidado") String estadoConsolidado,
        @JsonProperty("codigo_mensaje") String codigoMensaje,
        @JsonProperty("mensaje") String mensaje
    ) {}
}
```

### 6.2 Interfaces TypeScript (Angular 18+)

```typescript
export type TipoSolicitudPartida = 'ADICIONAR' | 'DEVOLUCION' | 'MODIFICAR';
export type EstadoPartidaVr = 'PENDIENTE' | 'EN_RPA' | 'VALIDADO' | 'RECHAZADO';

export interface PartidaAtencionVr {
  idSolicitudDetalle: number;
  ptr: string;
  codigoSolicitud: string;
  codigoMaterial: string;
  material: string;
  cantidad: number;
  tipoSolicitud: TipoSolicitudPartida;
  vr: string;
  permiteCheckRpa: boolean;
  checkRpaActivo: boolean;
  estadoItem: EstadoPartidaVr;
  motivoRechazo: string | null;
  seleccionadoRpa?: boolean;
  seleccionadoValidar?: boolean;
  textoRechazo?: string;
}

export interface ModalAtencionData {
  codigoSolicitud: string;
  itemplan: string;
  estadoConsolidado: string;
  canManualValidate: boolean;
  itemsGestionados: number;
  totalItems: number;
  partidas: PartidaAtencionVr[];
}
```

---

## 7. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Regla / Mensaje | Causa y Resolución |
| :--- | :---: | :--- | :--- |
| `ERR_VALIDACION_MANUAL_NO_AUTORIZADA` | `403 Forbidden` | `RN-FIJ-VR-001` | Usuario sin rol `DESPLIEGUE_SOPORTE` / scope `fija:vr:manual:validate` intenta invocar validación manual. |
| `ERR_MOTIVO_RECHAZO_OBLIGATORIO` | `400 Bad Request` | `MSG-FIJ-VR-010` | Intento de rechazar una partida con `motivo_rechazo` nulo o en blanco. |
| `ERR_CHECK_RPA_NO_APLICABLE` | `422 Unprocessable Entity` | `RN-FIJ-VR-002` | Intento de activar `CHECK RPA` sobre una partida `MODIFICAR` (ya automatizada al 100%). |
| `ERR_PARTIDA_YA_DICTAMINADA` | `409 Conflict` | `RN-FIJ-VR-003` | Partida previamente validada o rechazada; las validaciones manuales son irreversibles. |

---

## 8. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 8.1 Métricas Micrometer
- `fija.vr.atencion.rpa_asignados.total`: Contador de partidas delegadas al bot RPA (`ADICIONAR` / `DEVOLUCION`).
- `fija.vr.atencion.validaciones_manuales.total`: Contador de partidas aprobadas manualmente por `DESPLIEGUE_SOPORTE`.
- `fija.vr.atencion.rechazos.total`: Contador de partidas rechazadas con sustento por jefatura/contrata.
- `fija.vr.consolidaciones_100.total`: Contador etiquetado por estado final (`ATENCION_TOTAL`, `ATENCION_PARCIAL`, `ATENCION_RECHAZADA`).

### 8.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T19:45:20.321Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "7d1e4f9a2b3c8d5e",
  "span_id": "f9e8d7c6b5a43210",
  "event": "SOLICITUD_VR_CONSOLIDADA_100",
  "codigo_solicitud": "201936029",
  "itemplan": "26-6960383674",
  "accion": "VALIDAR_MANUAL",
  "estado_anterior": "ATENCIÓN PENDIENTE",
  "estado_nuevo": "ATENCIÓN TOTAL",
  "usuario_actor": "JROMERO",
  "rol_actor": "DESPLIEGUE_SOPORTE"
}
```

---

## 9. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, Inject, OnInit, computed, signal } from '@angular/core';
import { MAT_DIALOG_DATA, MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ModalAtencionData, PartidaAtencionVr } from './atencion-materiales.models';
import { AtencionMaterialesService } from './atencion-materiales.service';

@Component({
  selector: 'app-modal-atencion-materiales',
  standalone: true,
  templateUrl: './modal-atencion-materiales.component.html',
  styleUrls: ['./modal-atencion-materiales.component.scss']
})
export class ModalAtencionMaterialesComponent implements OnInit {

  readonly itemplan = signal<string>('');
  readonly codigoSolicitud = signal<string>('');
  readonly canManualValidate = signal<boolean>(false);
  readonly partidas = signal<PartidaAtencionVr[]>([]);
  readonly busquedaInterna = signal<string>('');
  readonly procesando = signal<boolean>(false);
  readonly alertaValidacion = signal<string | null>(null);

  readonly partidasFiltradas = computed<PartidaAtencionVr[]>(() => {
    const q = this.busquedaInterna().trim().toLowerCase();
    const list = this.partidas();
    if (!q) return list;
    return list.filter(p =>
      p.codigoMaterial.toLowerCase().includes(q) ||
      p.material.toLowerCase().includes(q) ||
      p.tipoSolicitud.toLowerCase().includes(q)
    );
  });

  constructor(
    @Inject(MAT_DIALOG_DATA) private readonly input: { codigoSolicitud: string },
    private readonly dialogRef: MatDialogRef<ModalAtencionMaterialesComponent>,
    private readonly dialog: MatDialog,
    private readonly service: AtencionMaterialesService
  ) {}

  ngOnInit(): void {
    this.cargarDetalle(this.input.codigoSolicitud);
  }

  cargarDetalle(codigo: string): void {
    this.service.obtenerDetalleMateriales(codigo).subscribe((data: ModalAtencionData) => {
      this.codigoSolicitud.set(data.codigoSolicitud);
      this.itemplan.set(data.itemplan);
      this.canManualValidate.set(data.canManualValidate);
      this.partidas.set(data.partidas);
    });
  }

  onToggleCheckRpa(item: PartidaAtencionVr): void {
    if (!item.permiteCheckRpa) return; // RN-FIJ-VR-002: MODIFICAR no operable
    item.seleccionadoRpa = !item.seleccionadoRpa;
  }

  onToggleValidar(item: PartidaAtencionVr): void {
    if (!this.canManualValidate()) return; // RN-FIJ-VR-001: Exclusivo DESPLIEGUE_SOPORTE
    item.seleccionadoValidar = !item.seleccionadoValidar;
    if (item.seleccionadoValidar) {
      item.textoRechazo = '';
    }
  }

  onRechazoInput(item: PartidaAtencionVr, texto: string): void {
    item.textoRechazo = texto;
    if (texto.trim().length > 0) {
      item.seleccionadoValidar = false; // Exclusión mutua
    }
  }

  onAceptar(): void {
    this.alertaValidacion.set(null);
    const items = this.partidas();

    const paraRpa = items.filter(i => i.seleccionadoRpa && i.permiteCheckRpa);
    const paraValidar = items.filter(i => i.seleccionadoValidar && this.canManualValidate());
    const paraRechazar = items.filter(i => (i.textoRechazo ?? '').trim().length > 0);

    if (paraRpa.length === 0 && paraValidar.length === 0 && paraRechazar.length === 0) {
      this.alertaValidacion.set(
        'Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar.'
      ); // MSG-FIJ-VR-010
      return;
    }

    if (paraRpa.length > 0) {
      this.confirmarYDespacharRpa(paraRpa.map(i => i.idSolicitudDetalle));
    } else if (paraValidar.length > 0) {
      this.confirmarYValidarManual(paraValidar.map(i => i.idSolicitudDetalle));
    } else {
      this.confirmarYRechazarManual(paraRechazar);
    }
  }

  private confirmarYDespacharRpa(ids: number[]): void {
    // Abre mdlAdvertenciaCheckRpa (MSG-FIJ-VR-003) -> POST /asignar-rpa -> mdlExitoCheckRpa (MSG-FIJ-VR-005)
  }

  private confirmarYValidarManual(ids: number[]): void {
    // Abre mdlAdvertenciaValidarManual (MSG-FIJ-VR-006) -> POST /validar-manual -> mdlExitoValidarManual (MSG-FIJ-VR-008)
  }

  private confirmarYRechazarManual(items: PartidaAtencionVr[]): void {
    // Abre mdlAdvertenciaValidarManual (MSG-FIJ-VR-006) -> POST /rechazar-manual -> confirmación
  }

  onCerrar(): void {
    this.dialogRef.close();
  }
}
```

---

## 10. Estrategia de Pruebas Automatizadas (TDD)

### 10.1 Pruebas Unitarias y de Integración Backend (JUnit 5 + Mockito + MockMvc)
- **`debeRetornar403CuandoUsuarioSinDespliegueSoporteIntentaValidarManual`:** Verifica la barrera de seguridad `RN-FIJ-VR-001` en el endpoint `/validar-manual`.
- **`debeOmitirPermiteCheckRpaParaPartidasModificar`:** Comprueba que el endpoint GET retorne `permite_check_rpa = false` en `MODIFICAR` y `true` en `ADICIONAR`/`DEVOLUCION` (`RN-FIJ-VR-002`).
- **`debeMantenerAtencionPendienteCuandoFaltanPartidasPorDictaminar`:** Verifica que con 5 de 6 partidas resueltas la cabecera permanezca en `ATENCIÓN PENDIENTE` (`RN-FIJ-VR-003`).
- **`debeConsolidarEstadoFinalExactoAlCompletar100PorCiento`:** Prueba parametrizada que verifica `ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` y `ATENCIÓN RECHAZADA` al completar la última partida y registrar el evento Outbox.
- **`debeRechazarCon400CuandoMotivoRechazoEsBlanco`:** Verifica el cumplimiento de `MSG-FIJ-VR-010`.

### 10.2 Pruebas de Frontend (Jasmine / Karma)
- **`should render empty VALIDAR cells when canManualValidate is false`:** Confirma que no existen checkboxes de validación en el DOM para gestores estándar.
- **`should clear seleccionarValidar when entering textoRechazo`:** Valida la exclusión mutua entre validar y rechazar una misma partida.
