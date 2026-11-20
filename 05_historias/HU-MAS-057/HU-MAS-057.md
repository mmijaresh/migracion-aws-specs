---
id: "HU-MAS-057"
title: "Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "administrativo"
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-053"
  - "HU-MAS-054"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-024"
legacy_reference:
  route: "upMasiCreOcAnul"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_anulacion_masivo"
target_architecture:
  frontend: "Angular 18+ (File Uploader / Cancellation Batch Grid)"
  backend: "Genesis / Spring Boot 3.3 (Java 21 LTS / Apache POI Streaming)"
  database: "Amazon Aurora PostgreSQL 16.x Multi-AZ"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  dev: 12.00
  test: 2.00
  lead: 4.00
  total: 24.00
assigned_lead: "Carlos Alvarado"
assigned_developer: "Backend / Frontend Squad +Despliegue"
last_updated: "2026-11-19"
---

# Historia de Usuario HU-MAS-057: Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-057` |
| **Título** | Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX) |
| **Módulo Funcional** | Consola de Gestión Masiva de Solicitudes de OC CAPEX / Anulación Masiva de OC |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Administrativo - Certificación y Compras CAPEX) |
| **Actores Principales** | Gestor Móvil Telefónica, Gestor Integratel (Contratista), Gestor Presupuestal GETEC |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-SOL-MAS-CAPEX` (`02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md`) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Estimación y Complejidad** | Media / **8.00 Story Points** (24.00 horas ideales) |
| **Estado** | `Generated` |

### 1.1. Propósito de Negocio
Cuando un proyecto de despliegue móvil se cancela debido a inviabilidad técnica, denegatoria de licencias municipales, replanteos estratégicos o duplicidad de cobertura, las órdenes de compra emitidas en SAP que no registraron avance físico devienen en compromisos financieros ociosos. Si estas órdenes no son desestimadas oportunamente, retienen saldo presupuestal en los elementos PEP de inversión, impidiendo su reasignación a obras prioritarias.

La presente historia de usuario proporciona la consola especializada y los endpoints transaccionales necesarios para que los gestores descarguen una plantilla oficial de Microsoft Excel (`.xlsx`), carguen en bloque un conjunto de obras (`Itemplan`) junto con su debida justificación administrativa (`Motivo de Anulación` $\ge 10$ caracteres), verifiquen en tiempo real que las órdenes de compra no se encuentren en estado `CERTIFICADO`, calculen el monto total a liberar en el balance contable de SAP, y generen en masa solicitudes de anulación (`tipo_solicitud = 4`) en estado `PENDIENTE` para su atención por el robot RPA SAP o analistas GETEC.

---

## 2. Contexto de Negocio y Criterios de Éxito

### 2.1. Formato Estándar Ágil
```text
COMO:    Gestor Móvil de Telefónica o Gestor Contratista Integratel con privilegios de compras CAPEX,
QUIERO:  Cargar un archivo Excel con el listado de Itemplans y sus respectivos motivos justificados de anulación,
PARA:    Auditar en previsualización la viabilidad de la baja, confirmar que las obras no estén certificadas, cuantificar el presupuesto que se liberará en el elemento PEP de SAP, y encolar masivamente las solicitudes de anulación de OC en estado PENDIENTE.
```

### 2.2. Criterios de Éxito
1. **Descarga de Plantilla Oficial:** Se suministra un botón directo para obtener `plantilla_anulacion_oc_capex.xlsx` con 2 columnas mandatorias: `Itemplan` y `Motivo de Anulación`.
2. **Validación Estructural y de Calidad:** Bloqueo de archivos no conformes (`.xlsx`, máximo 10 MB) y verificación de motivo justificado obligatorio con una longitud mínima de 10 caracteres alfanuméricos.
3. **Control de Ciclo de Vida y Certificación (`RN-GLO-001`):** Rechazo inmediato de obras que ya hayan transicionado al estado `CERTIFICADO` o que carezcan de una Orden de Compra previa vigente.
4. **Unicidad Transaccional (`RN-MAS-010`):** Bloqueo de obras que ya tengan una solicitud de OC previa en estado `PENDIENTE`.
5. **Cuantificación Financiera:** Cálculo en pantalla del monto total liberable ($\sum \text{Monto OC Vigente}$) proyectado para reintegro a los elementos PEP 1 / PEP 2.
6. **Persistencia Batch Tipificada (`RN-MAS-024`):** Inserción en `solicitud_orden_compra` con `tipo_solicitud = 4` (Anulación) y `estado = 1` (PENDIENTE).

---

## 3. Especificación Funcional Nuclear

### 3.1. Reglas de Negocio Aplicables

| Código | Nombre de Regla | Definición y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-GLO-001** | Secuencia Obligatoria de Estados del Itemplan | Se prohíbe generar solicitudes de anulación directa para obras en estado `CERTIFICADO` o que no cuenten con una orden de compra activa previa en el sistema. |
| **RN-GLO-002** | Validación de Insumos y Sanitización de Archivos | Se restringe la subida exclusivamente a archivos con extensión `.xlsx`, tamaño máximo de 10 MB y sanitización de celdas contra inyección de fórmulas CSV/Excel. |
| **RN-MAS-010** | Unicidad de Solicitudes Pendientes por Obra | No se permite registrar una nueva solicitud de anulación si el Itemplan ya registra otra solicitud previa (creación, edición, anulación o certificación) en estado `PENDIENTE` de resolución. |
| **RN-MAS-024** | Tipificación de Solicitud de Anulación Masiva | Toda anulación aprobada en lote se persiste en `solicitud_orden_compra` con `tipo_solicitud = 4` en estado `PENDIENTE` (`estado = 1`), asociando el código de producto corporativo `5000045046` y registrando el motivo en auditoría. |

### 3.2. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-057` | Éxito | *Se generaron exitosamente {total} solicitudes de anulación de OC en estado PENDIENTE.* | Confirmación y persistencia batch exitosa de las solicitudes de baja. |
| `MSG-MAS-GMC-005` | Error | *El archivo cargado no cumple con el formato estructurado requerido.* | Encabezados de columnas incorrectos o archivo no legible. |
| `MSG-MAS-ERR-057` | Error Fila | *El archivo contiene Itemplans no válidos o filas sin motivo de anulación justificado (mínimo 10 caracteres).* | Celda de motivo vacía o con longitud insuficiente. |
| `MSG-MAS-ERR-058` | Error Fila | *La obra {itemplan} se encuentra en estado CERTIFICADO y no admite anulación masiva directa.* | Fila bloqueada por encontrarse en fase final certificada (`RN-GLO-001`). |
| `MSG-MAS-ERR-059` | Error Fila | *La obra {itemplan} no registra una Orden de Compra vigente para anular.* | Fila bloqueada por ausencia de contrato o posición activa previa en SAP. |
| `MSG-MAS-ERR-060` | Error Fila | *La obra {itemplan} ya posee una solicitud de OC previa en estado PENDIENTE.* | Fila bloqueada por regla de unicidad `RN-MAS-010`. |
| `MSG-MAS-CNF-057` | Confirmación | *¿Está seguro de generar las solicitudes de anulación de OC para las {total_aptas} obras válidas procesadas? Se liberará un monto total de S/ {monto_liberar}.* | Diálogo modal previo a la persistencia definitiva. |

### 3.3. Comportamiento UI/UX y Matriz de Controles

```text
Ruta: /solicitudes-oc-capex/anulacion-masiva
Controles Principales:
- btnDescargarPlantillaAnulacion: Genera archivo 'plantilla_anulacion_oc_capex.xlsx' (Columnas: Itemplan | Motivo de Anulación).
- fupPlantillaAnulacionOc: Dropzone drag & drop con soporte exclusivo .xlsx (hasta 10 MB).
- btnProcesarArchivoAnulacion: Dispara diagnóstico fila a fila en memoria.
- tblPrevisualizacionAnulacionOc: Grilla con 9 columnas (Itemplan, Proyecto, Subproyecto, Orden Compra, Monto OC S/, Motivo Anulación, Estado Plan, Diagnóstico, Badge Estado).
- lblResumenLoteAnulacion: Métricas en caliente (Total Filas, Aptas, Rechazadas, Monto a Liberar S/).
- btnConfirmarGeneracionAnulacion: Abre modal de confirmación si existe al menos 1 registro APTO.
- btnDescartarLoteAnulacion: Restablece la vista sin alterar base de datos.
```

### 3.4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Anulación Masiva"]) --> DescargarPlantilla["Descargar Plantilla Oficial Excel (.xlsx)<br>Columnas: Itemplan | Motivo de Anulación"]
    DescargarPlantilla --> AdjuntarArchivo["Gestor adjunta archivo diligenciado"]
    AdjuntarArchivo --> ClicValidar["Clic en 'Validar Archivo'"]

    ClicValidar --> ValidaEstructura{"¿Archivo .xlsx válido<br>y cabeceras correctas?"}
    ValidaEstructura -- No --> MuestraErrorEstructura["Mostrar MSG-MAS-GMC-005 (Formato no conforme)"]
    MuestraErrorEstructura --> AdjuntarArchivo

    ValidaEstructura -- Sí --> DiagnosticaFilas["Motor analiza filas en memoria"]

    subgraph EvaluacionFila ["Diagnóstico por Fila (RN-GLO-001, RN-MAS-010, Motivo)"]
        ValidaMotivo{"¿Motivo no vacío<br>y >= 10 caracteres?"} -- No --> RechazaMotivo["NO APTO: Motivo insuficiente (MSG-MAS-ERR-057)"]
        ValidaMotivo -- Sí --> ValidaOC{"¿Itemplan tiene OC vigente?"}
        ValidaOC -- No --> RechazaSinOC["NO APTO: Sin OC activa (MSG-MAS-ERR-059)"]
        ValidaOC -- Sí --> ValidaCertificado{"¿Estado es CERTIFICADO?"}
        ValidaCertificado -- Sí --> RechazaCert["NO APTO: Obra ya certificada (MSG-MAS-ERR-058)"]
        ValidaCertificado -- No --> ValidaPendiente{"¿Tiene solicitud en PENDIENTE?"}
        ValidaPendiente -- Sí --> RechazaPend["NO APTO: Solicitud previa en trámite (MSG-MAS-ERR-060)"]
        ValidaPendiente -- No --> MarcaApto["🟢 APTO: Computar Monto Liberable en PEP"]
    end

    DiagnosticaFilas --> MuestraGrilla["Presentar Grilla de Diagnóstico y Métricas:<br>Aptos vs No Aptos | Total Presupuesto a Liberar S/"]
    MuestraGrilla --> DecisionGestor{"¿Confirmar Solicitudes Aptas?"}
    DecisionGestor -- Cancelar --> FinCancelado(["🔴 Operación Descartada"])
    DecisionGestor -- Confirmar --> ModalConfirmacion["Desplegar Modal MSG-MAS-CNF-057 con Resumen"]
    ModalConfirmacion --> Persistencia["Generar registros en solicitud_orden_compra (tipo_solicitud=4, estado=PENDIENTE)"]
    Persistencia --> NotificaExito["Mostrar Toast MSG-MAS-SUC-057"]
    NotificaExito --> FinExito(["🟢 Fin: Solicitudes encoladas para anulación en SAP"])
```

### 3.5. Criterios de Aceptación BDD (Cucumber / Gherkin)

```gherkin
@HU-MAS-057 @smoke @happy_path
Escenario: Carga y generación masiva exitosa de solicitudes de Anulación de OC CAPEX
  Dado que el gestor con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_capex:anulacion_masiva:write" está autenticado
  Y dispone de un archivo Excel con 3 Itemplans con OC activa y motivos válidos (>= 10 caracteres)
  Cuando sube el archivo a "fupPlantillaAnulacionOc" y presiona "btnProcesarArchivoAnulacion"
  Entonces el sistema valida el lote y despliega las 3 filas en "tblPrevisualizacionAnulacionOc" con badge "APTO"
  Y al hacer clic en "btnConfirmarGeneracionAnulacion" y aceptar el modal "mdlConfirmacionAnulacion"
  Entonces se persisten 3 registros en "solicitud_orden_compra" con tipo de solicitud 4 (Anulación) en estado "PENDIENTE"
  Y muestra el mensaje de confirmación oficial "MSG-MAS-SUC-057"

@HU-MAS-057 @negative @validation
Escenario: Rechazo de fila por motivo de anulación vacío o insuficiente
  Dado que una fila del archivo Excel presenta un motivo de anulación en blanco o con menos de 10 caracteres
  Cuando el sistema ejecuta el procesamiento del archivo
  Entonces clasifica dicha fila con badge "NO APTO" y diagnóstico "Motivo de anulación obligatorio (mínimo 10 caracteres)"
  Y bloquea la confirmación de dicha fila emitiendo la alerta "MSG-MAS-ERR-057"

@HU-MAS-057 @negative @business_rule
Escenario: Bloqueo de anulación para obra en estado CERTIFICADO
  Dado que una fila del archivo corresponde a un Itemplan que ya transicionó a estado "CERTIFICADO"
  Cuando el sistema valida el estado según la regla "RN-GLO-001"
  Entonces marca la fila con badge "NO APTO" y diagnóstico "Obra ya certificada: no admite anulación masiva"
  Y muestra la alerta oficial "MSG-MAS-ERR-058"

@HU-MAS-057 @alternative @cancel
Escenario: Descarte del lote de anulaciones sin persistir cambios
  Dado que el usuario procesó el archivo y visualiza la grilla de previsualización
  Cuando hace clic en el botón "btnDescartarLoteAnulacion"
  Entonces el sistema resetea la pantalla y no persiste ninguna solicitud de anulación
```

---

## 4. Especificación Técnica Nuclear

### 4.1. Contrato de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Anulación Masiva de Solicitudes OC CAPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para descarga de plantilla, validación streaming y confirmación batch de anulaciones de OC CAPEX.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway AWS
paths:
  /solicitudes-oc-capex/anulacion-masiva/plantilla:
    get:
      tags:
        - Anulación Masiva OC CAPEX
      summary: Descargar plantilla oficial Excel de anulación masiva
      operationId: descargarPlantillaAnulacionMasiva
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_capex:anulacion_masiva:read
      responses:
        '200':
          description: Archivo binario Excel con cabeceras Itemplan y Motivo de Anulación
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary

  /solicitudes-oc-capex/anulacion-masiva/validar:
    post:
      tags:
        - Anulación Masiva OC CAPEX
      summary: Validar y diagnosticar archivo Excel de anulaciones en memoria
      operationId: validarArchivoAnulacionMasiva
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_capex:anulacion_masiva:write
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required:
                - archivo
              properties:
                archivo:
                  type: string
                  format: binary
                  description: Archivo Excel (.xlsx) de hasta 10 MB
      responses:
        '200':
          description: Diagnóstico de validación procesado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaDiagnosticoAnulacionDTO'
        '400':
          description: Archivo corrupto o cabeceras inválidas
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'

  /solicitudes-oc-capex/anulacion-masiva/confirmar:
    post:
      tags:
        - Anulación Masiva OC CAPEX
      summary: Confirmar y persistir solicitudes de anulación masiva en estado PENDIENTE
      operationId: confirmarLoteAnulacionMasiva
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_capex:anulacion_masiva:write
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConfirmacionLoteAnulacionDTO'
      responses:
        '201':
          description: Lote confirmado e insertado en solicitud_orden_compra
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResultadoProcesamientoLoteDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:solicitud_oc_capex:anulacion_masiva:read: Descarga de plantilla y consultas
            mas_despliegue:solicitud_oc_capex:anulacion_masiva:write: Carga y confirmación de anulaciones

  schemas:
    RespuestaDiagnosticoAnulacionDTO:
      type: object
      properties:
        totalFilas:
          type: integer
          example: 20
        totalAptos:
          type: integer
          example: 18
        totalErrores:
          type: integer
          example: 2
        montoTotalLiberar:
          type: number
          format: double
          example: 145000.00
        detalles:
          type: array
          items:
            $ref: '#/components/schemas/FilaDiagnosticoAnulacionDTO'

    FilaDiagnosticoAnulacionDTO:
      type: object
      properties:
        numeroFila:
          type: integer
          example: 2
        itemplan:
          type: string
          example: "24-0010020031"
        proyectoDesc:
          type: string
          example: "MOVIL 2024"
        subproyectoDesc:
          type: string
          example: "DESPLIEGUE 5G LIMA"
        ordenCompra:
          type: string
          example: "4500129840"
        montoOc:
          type: number
          format: double
          example: 12500.00
        motivoAnulacion:
          type: string
          example: "Desestimación técnica por denegatoria municipal"
        estadoPlan:
          type: string
          example: "EN OBRA"
        diagnostico:
          type: string
          enum: [APTO, NO_APTO]
          example: "APTO"
        codigoMensaje:
          type: string
          example: "MSG-MAS-SUC-057"
        motivoRechazo:
          type: string
          nullable: true
          example: null

    ConfirmacionLoteAnulacionDTO:
      type: object
      required:
        - registros
      properties:
        registros:
          type: array
          minItems: 1
          items:
            type: object
            required:
              - itemplan
              - motivoAnulacion
            properties:
              itemplan:
                type: string
                example: "24-0010020031"
              motivoAnulacion:
                type: string
                example: "Desestimación técnica por denegatoria municipal"

    ResultadoProcesamientoLoteDTO:
      type: object
      properties:
        totalGenerados:
          type: integer
          example: 18
        codigoLote:
          type: string
          format: uuid
          example: "3fa85f64-5717-4562-b3fc-2c963f66afa6"
        fechaProcesamiento:
          type: string
          format: date-time
          example: "2026-11-11T16:25:00Z"
        mensaje:
          type: string
          example: "Se generaron exitosamente 18 solicitudes de anulación de OC en estado PENDIENTE."

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-GMC-005"
        mensaje:
          type: string
          example: "El archivo cargado no cumple con el formato estructurado requerido."
```

### 4.2. Modelos de Dominio y DTOs (Java 21 Records)

```java
package com.telefonica.masdespliegue.administrativo.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import java.util.UUID;

public final class SolicitudAnulacionMasivaDTOs {

    private SolicitudAnulacionMasivaDTOs() {}

    public record ItemFilaCargaAnulacion(
        int numeroFila,
        @NotBlank(message = "El Itemplan es mandatorio")
        @Pattern(regexp = "^[0-9]{2}-[0-9]{8,10}$", message = "Formato de Itemplan inválido")
        String itemplan,
        @NotBlank(message = "El motivo de anulación es mandatorio")
        @Size(min = 10, max = 500, message = "El motivo debe contener al menos 10 caracteres")
        String motivoAnulacion
    ) {}

    public record FilaDiagnosticoAnulacionDTO(
        int numeroFila,
        String itemplan,
        String proyectoDesc,
        String subproyectoDesc,
        String ordenCompra,
        BigDecimal montoOc,
        String motivoAnulacion,
        String estadoPlan,
        DiagnosticoEstado diagnostico,
        String codigoMensaje,
        String motivoRechazo
    ) {
        public enum DiagnosticoEstado {
            APTO, NO_APTO
        }
    }

    public record RespuestaDiagnosticoAnulacionDTO(
        int totalFilas,
        int totalAptos,
        int totalErrores,
        BigDecimal montoTotalLiberar,
        List<FilaDiagnosticoAnulacionDTO> detalles
    ) {}

    public record ConfirmacionLoteAnulacionDTO(
        @NotNull List<ItemConfirmacionAnulacion> registros
    ) {
        public record ItemConfirmacionAnulacion(
            @NotBlank String itemplan,
            @NotBlank @Size(min = 10) String motivoAnulacion
        ) {}
    }

    public record ResultadoLoteAnulacionDTO(
        int totalGenerados,
        UUID codigoLote,
        Instant fechaProcesamiento,
        String mensaje
    ) {}
}
```

### 4.3. Persistencia Relacional (PostgreSQL Aurora / DDL)

```sql
-- DDL Soporte de Solicitudes de Anulación Masiva OC CAPEX
-- Tabla principal de solicitudes de OC (tipo_solicitud = 4: Anulación)

CREATE INDEX IF NOT EXISTS idx_solicitud_oc_anulacion_eval
ON solicitud_orden_compra (itemplan, tipo_solicitud, estado);

-- Tabla de auditoría específica de lotes de anulación
CREATE TABLE IF NOT EXISTS auditoria_lote_anulacion_oc (
    id_auditoria BIGSERIAL PRIMARY KEY,
    codigo_lote UUID NOT NULL UNIQUE,
    usuario_registro VARCHAR(60) NOT NULL,
    total_registros_archivo INT NOT NULL,
    total_aptos INT NOT NULL,
    total_descartados INT NOT NULL,
    monto_liberado_total NUMERIC(14, 2) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    fecha_procesamiento TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payload_resumen JSONB NULL
);

CREATE INDEX IF NOT EXISTS idx_auditoria_lote_anulacion_fecha 
ON auditoria_lote_anulacion_oc (fecha_procesamiento DESC);
```

### 4.4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as "Gestor Móvil / Integratel"
    participant Front as "FrontEnd Angular 18+"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Gestor ->> Front: Adjunta archivo Excel con Itemplans y Motivos
    Front ->> Gateway: POST /solicitudes-oc-capex/anulacion-masiva/validar (Multipart)
    Gateway ->> MS: Reenvía petición con Claims JWT
    MS ->> MS: Parsea streaming con Apache POI y valida formato
    MS ->> Aurora: Consulta batch planobra, OC vigente y solicitudes pendientes
    Aurora -->> MS: Datos de obra, OC y solicitudes
    MS ->> MS: Evalúa RN-GLO-001 (no CERTIFICADO), motivo >= 10 chars y RN-MAS-010
    MS -->> Gateway: 200 OK con RespuestaDiagnosticoAnulacionDTO (Aptos, Errores, Monto Total)
    Gateway -->> Front: 200 OK
    Front -->> Gestor: Despliega grilla de previsualización y total a liberar en PEP

    Gestor ->> Front: Revisa y confirma lote ("Confirmar Anulaciones")
    Front ->> Front: Muestra diálogo modal MSG-MAS-CNF-057
    Gestor ->> Front: Acepta confirmación
    Front ->> Gateway: POST /solicitudes-oc-capex/anulacion-masiva/confirmar (JSON)
    Gateway ->> MS: Reenvía lote confirmado
    MS ->> Aurora: BEGIN TRANSACTION
    MS ->> Aurora: Inserción batch en solicitud_orden_compra (tipo_solicitud=4, estado=1)
    MS ->> Aurora: Inserta bitácora en auditoria_lote_anulacion_oc
    MS ->> Aurora: COMMIT TRANSACTION
    MS -->> Gateway: 201 Created (ResultadoLoteAnulacionDTO)
    Gateway -->> Front: 201 Created
    Front -->> Gestor: Emite notificación Toast MSG-MAS-SUC-057
```

---

## 5. Matriz de Trazabilidad y Validación (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-057-01** | Descarga de plantilla oficial Excel | UI/UX | Archivo `.xlsx` con columnas `Itemplan` y `Motivo de Anulación` | Menor |
| **TC-MAS-057-02** | Validación de archivo corrupto o formato no .xlsx | RN-GLO-002 | Rechazo con `MSG-MAS-GMC-005` | Media |
| **TC-MAS-057-03** | Fila con motivo de anulación menor a 10 caracteres | Calidad | Marca `NO APTO` con mensaje `MSG-MAS-ERR-057` | Alta |
| **TC-MAS-057-04** | Obra en estado `CERTIFICADO` | RN-GLO-001 | Marca `NO APTO` con mensaje `MSG-MAS-ERR-058` | Crítica |
| **TC-MAS-057-05** | Obra sin Orden de Compra previa vigente | Integridad | Marca `NO APTO` con mensaje `MSG-MAS-ERR-059` | Alta |
| **TC-MAS-057-06** | Obra con solicitud previa en estado `PENDIENTE` | RN-MAS-010 | Marca `NO APTO` con mensaje `MSG-MAS-ERR-060` | Crítica |
| **TC-MAS-057-07** | Obra válida con OC activa y motivo justificado | Camino Feliz | Marca `APTO` y suma monto a liberar en balance | Crítica |
| **TC-MAS-057-08** | Descarte voluntario de lote previsualizado | UI/UX | Resetea la grilla sin impacto en base de datos | Media |
| **TC-MAS-057-09** | Confirmación y persistencia batch de solicitudes | RN-MAS-024 | Inserta registros con `tipo_solicitud=4`, `estado=1` y emite `MSG-MAS-SUC-057` | Crítica |

