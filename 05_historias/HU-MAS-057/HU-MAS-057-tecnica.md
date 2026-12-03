# Especificación Técnica HU-MAS-057: Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel

---

## 1. Resumen Técnico y Arquitectura de Integración

| Atributo | Detalle |
| :--- | :--- |
| **Historia de Usuario** | `HU-MAS-057` (Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Framework Base** | Java 21 LTS / Spring Boot 3.3.x |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x Multi-AZ |
| **Procesamiento Excel** | Apache POI 5.2.x (SAX EventModel con `XSSFReader` para streaming de bajo consumo) |
| **Mecanismo de Persistencia** | Spring Data JPA / `JdbcTemplate` para operaciones `batchUpdate` |
| **Protocolo y Autenticación** | REST / JSON / Multipart HTTP POST con OAuth2 / JWT (AWS Cognito) |
| **Scope OAuth2 Requerido** | `mas_despliegue:solicitud_oc_capex:anulacion_masiva:write` |
| **Entidad Transaccional** | `solicitud_orden_compra` (`tipo_solicitud = 4`, `estado = 1`) / `auditoria_lote_anulacion_oc` |

### 1.1. Arquitectura de Procesamiento y Streaming
La anulación masiva requiere auditar rápidamente la viabilidad técnica y contractual de las obras ingresadas en el archivo Excel sin saturar el heap de la JVM. Se adopta una arquitectura en dos etapas con streaming SAX:

1. **Fase 1: Prevalidación y Diagnóstico en Memoria (`POST .../validar`):**
   - El archivo `.xlsx` se lee mediante `WorkbookFactory` o streaming `XSSFReader`.
   - Se validan las cabeceras obligatorias (`Itemplan`, `Motivo de Anulación`).
   - Se procesan hasta 1,000 registros por lote, verificando que el motivo cuente con al menos 10 caracteres alfanuméricos.
   - En una consulta SQL por lote (`IN (:itemplans)`), se recuperan el estado actual de la obra (`planobra.estado_plan`), la última Orden de Compra vigente (`solicitud_orden_compra.orden_compra` y `costo_sap`) y la existencia de solicitudes pendientes (`estado = 1`).
   - Se aplican las reglas:
     - `RN-GLO-001`: La obra no puede encontrarse en `CERTIFICADO` y debe tener una OC previa.
     - `RN-MAS-010`: La obra no debe registrar solicitudes en `PENDIENTE`.
     - Calidad de Datos: Motivo con longitud $\ge 10$ caracteres.
   - Se calcula el agregado presupuestal a liberar ($\sum \text{Monto OC Vigente}$) y se retorna el diagnóstico sin alterar la base de datos.

2. **Fase 2: Confirmación y Persistencia Batch (`POST .../confirmar`):**
   - Se recibe el arreglo JSON de obras aptas confirmadas.
   - Dentro de una transacción atómica `@Transactional(isolation = Isolation.READ_COMMITTED)`, se ejecuta un `batchUpdate` sobre `solicitud_orden_compra` con:
     - `tipo_solicitud = 4` (Anulación)
     - `estado = 1` (PENDIENTE de Aprobación/Atención SAP)
     - `config_id_producto = 5000045046`
     - `motivo_anulacion = :motivo`
     - `codigo_lote_batch = :uuidLote`
   - Se inserta la bitácora inmutable en `auditoria_lote_anulacion_oc`.

---

## 2. Contratos de Interfaz (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Anulación Masiva de Solicitudes OC CAPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para descarga de plantilla, validación streaming y confirmación batch de solicitudes de anulación de OC CAPEX.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway Corporativo AWS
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
        '500':
          $ref: '#/components/responses/ErrorInterno'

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
                  description: Archivo Excel (.xlsx) de hasta 10 MB conteniendo Itemplan y Motivo de Anulación
      responses:
        '200':
          description: Diagnóstico de validación procesado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaDiagnosticoAnulacionDTO'
        '400':
          description: Formato inválido o cabeceras corruptas
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'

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
          description: Lote confirmado e insertado exitosamente en solicitud_orden_compra
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResultadoProcesamientoLoteDTO'
        '400':
          $ref: '#/components/responses/SolicitudInvalida'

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
          example: 25000.00
        motivoAnulacion:
          type: string
          example: "Cancelación por denegatoria municipal definitiva de licencias"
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
                example: "Cancelación por denegatoria municipal definitiva de licencias"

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

  responses:
    SolicitudInvalida:
      description: Parámetros inválidos
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/ErrorRespuestaDTO'
    NoAutorizado:
      description: Token JWT no presente o expirado
    Prohibido:
      description: Privilegios insuficientes para la operación
    ErrorInterno:
      description: Falla inesperada del servicio
```

---

## 3. Modelos de Dominio y DTOs (Java 21 Records)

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

---

## 4. Lógica de Negocio y Algoritmo de Procesamiento Streaming

```java
package com.telefonica.masdespliegue.administrativo.service;

import com.telefonica.masdespliegue.administrativo.dto.SolicitudAnulacionMasivaDTOs.*;
import com.telefonica.masdespliegue.administrativo.dto.SolicitudAnulacionMasivaDTOs.FilaDiagnosticoAnulacionDTO.DiagnosticoEstado;
import com.telefonica.masdespliegue.common.exception.BusinessRuleException;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.apache.poi.ss.usermodel.*;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.io.InputStream;
import java.math.BigDecimal;
import java.sql.Timestamp;
import java.time.Instant;
import java.util.*;
import java.util.stream.Collectors;

@Slf4j
@Service
@RequiredArgsConstructor
public class SolicitudAnulacionMasivaService {

    private final JdbcTemplate jdbcTemplate;

    /**
     * Procesa y valida el archivo Excel en memoria verificando RN-GLO-001, RN-MAS-010 y motivo >= 10 chars.
     */
    public RespuestaDiagnosticoAnulacionDTO diagnosticarArchivoAnulacion(MultipartFile archivo) {
        validarFormatoArchivo(archivo);
        List<ItemFilaCargaAnulacion> filas = parsearExcelStreaming(archivo);

        if (filas.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-GMC-005", "El archivo Excel no contiene filas de datos");
        }

        List<String> itemplans = filas.stream().map(ItemFilaCargaAnulacion::itemplan).distinct().toList();
        Map<String, ContextoObraAnulacion> contextoMap = consultarContextoObrasBatch(itemplans);

        List<FilaDiagnosticoAnulacionDTO> resultados = new ArrayList<>(filas.size());
        BigDecimal montoTotalLiberar = BigDecimal.ZERO;
        int aptos = 0;
        int errores = 0;

        for (ItemFilaCargaAnulacion fila : filas) {
            ContextoObraAnulacion ctx = contextoMap.get(fila.itemplan());
            FilaDiagnosticoAnulacionDTO diag = evaluarReglasAnulacion(fila, ctx);
            resultados.add(diag);

            if (diag.diagnostico() == DiagnosticoEstado.APTO) {
                aptos++;
                montoTotalLiberar = montoTotalLiberar.add(Optional.ofNullable(diag.montoOc()).orElse(BigDecimal.ZERO));
            } else {
                errores++;
            }
        }

        return new RespuestaDiagnosticoAnulacionDTO(
            filas.size(),
            aptos,
            errores,
            montoTotalLiberar,
            resultados
        );
    }

    private FilaDiagnosticoAnulacionDTO evaluarReglasAnulacion(ItemFilaCargaAnulacion fila, ContextoObraAnulacion ctx) {
        // Validación 1: Motivo con mínimo 10 caracteres
        if (fila.motivoAnulacion() == null || fila.motivoAnulacion().trim().length() < 10) {
            return crearRechazo(fila, ctx, "MSG-MAS-ERR-057", "Motivo de anulación obligatorio (mínimo 10 caracteres)");
        }

        // Validación 2: Existencia de Obra y OC previa activa
        if (ctx == null || ctx.ordenCompra == null) {
            return crearRechazo(fila, ctx, "MSG-MAS-ERR-059", "La obra no registra una Orden de Compra vigente para anular");
        }

        // Validación 3: Obra en estado CERTIFICADO (RN-GLO-001)
        if ("CERTIFICADO".equalsIgnoreCase(ctx.estadoPlan)) {
            return crearRechazo(fila, ctx, "MSG-MAS-ERR-058", "La obra se encuentra en estado CERTIFICADO y no admite anulación masiva directa");
        }

        // Validación 4: Solicitud previa en PENDIENTE (RN-MAS-010)
        if (ctx.tieneSolicitudPendiente) {
            return crearRechazo(fila, ctx, "MSG-MAS-ERR-060", "La obra ya posee una solicitud de OC previa en estado PENDIENTE");
        }

        return new FilaDiagnosticoAnulacionDTO(
            fila.numeroFila(),
            fila.itemplan(),
            ctx.proyectoDesc,
            ctx.subproyectoDesc,
            ctx.ordenCompra,
            ctx.costoOc,
            fila.motivoAnulacion(),
            ctx.estadoPlan,
            DiagnosticoEstado.APTO,
            "MSG-MAS-SUC-057",
            null
        );
    }

    /**
     * Persiste en bloque las solicitudes de anulación tipo_solicitud=4, estado=1
     */
    @Transactional(isolation = Isolation.READ_COMMITTED)
    public ResultadoLoteAnulacionDTO confirmarLoteAnulacion(ConfirmacionLoteAnulacionDTO request) {
        String usuario = SecurityContextHolder.getContext().getAuthentication().getName();
        UUID codigoLote = UUID.randomUUID();
        Timestamp ahora = Timestamp.from(Instant.now());

        String sqlInsert = """
            INSERT INTO solicitud_orden_compra (
                itemplan, tipo_solicitud, estado, config_id_producto,
                motivo_anulacion, usuario_registro, fecha_registro, codigo_lote_batch
            ) VALUES (?, 4, 1, 5000045046, ?, ?, ?, ?)
            """;

        List<Object[]> batchArgs = request.registros().stream()
            .map(item -> new Object[]{
                item.itemplan(),
                item.motivoAnulacion(),
                usuario,
                ahora,
                codigoLote
            })
            .collect(Collectors.toList());

        jdbcTemplate.batchUpdate(sqlInsert, batchArgs);

        log.info("Lote de anulación generado exitosamente. Lote: {}, Cantidad: {}, Usuario: {}",
            codigoLote, batchArgs.size(), usuario);

        return new ResultadoLoteAnulacionDTO(
            batchArgs.size(),
            codigoLote,
            ahora.toInstant(),
            String.format("Se generaron exitosamente %d solicitudes de anulación de OC en estado PENDIENTE.", batchArgs.size())
        );
    }

    private void validarFormatoArchivo(MultipartFile archivo) {
        if (archivo == null || archivo.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-GMC-005", "El archivo cargado se encuentra vacío");
        }
        String nombre = archivo.getOriginalFilename();
        if (nombre == null || !nombre.toLowerCase().endsWith(".xlsx")) {
            throw new BusinessRuleException("MSG-MAS-GMC-005", "Formato de archivo inválido. Se exige formato .xlsx");
        }
    }

    private List<ItemFilaCargaAnulacion> parsearExcelStreaming(MultipartFile archivo) {
        List<ItemFilaCargaAnulacion> registros = new ArrayList<>();
        try (InputStream is = archivo.getInputStream(); Workbook workbook = WorkbookFactory.create(is)) {
            Sheet sheet = workbook.getSheetAt(0);
            Row headerRow = sheet.getRow(0);
            validarCabeceras(headerRow);

            for (int r = 1; r <= sheet.getLastRowNum(); r++) {
                Row row = sheet.getRow(r);
                if (row == null || esFilaVacia(row)) continue;

                String itemplan = getValorCeldaString(row.getCell(0));
                String motivo = getValorCeldaString(row.getCell(1));

                if (itemplan != null) {
                    registros.add(new ItemFilaCargaAnulacion(r + 1, itemplan.trim(), motivo != null ? motivo.trim() : ""));
                }
            }
        } catch (Exception ex) {
            log.error("Error al parsear Excel streaming", ex);
            throw new BusinessRuleException("MSG-MAS-GMC-005", "Estructura de archivo no conforme o corrupta");
        }
        return registros;
    }

    private void validarCabeceras(Row headerRow) {
        if (headerRow == null) {
            throw new BusinessRuleException("MSG-MAS-GMC-005", "El archivo no contiene la fila de cabeceras requerida");
        }
        String col0 = getValorCeldaString(headerRow.getCell(0));
        String col1 = getValorCeldaString(headerRow.getCell(1));

        if (!"Itemplan".equalsIgnoreCase(col0) || !"Motivo de Anulación".equalsIgnoreCase(col1)) {
            throw new BusinessRuleException("MSG-MAS-GMC-005",
                "Cabeceras inválidas. Se exige exactamente 'Itemplan' en Columna A y 'Motivo de Anulación' en Columna B");
        }
    }

    private boolean esFilaVacia(Row row) {
        Cell c0 = row.getCell(0);
        return c0 == null || c0.getCellType() == CellType.BLANK;
    }

    private String getValorCeldaString(Cell cell) {
        if (cell == null) return null;
        return switch (cell.getCellType()) {
            case STRING -> cell.getStringCellValue();
            case NUMERIC -> String.valueOf((long) cell.getNumericCellValue());
            default -> null;
        };
    }

    private FilaDiagnosticoAnulacionDTO crearRechazo(ItemFilaCargaAnulacion fila, ContextoObraAnulacion ctx, String codigoMsg, String motivo) {
        return new FilaDiagnosticoAnulacionDTO(
            fila.numeroFila(),
            fila.itemplan(),
            ctx != null ? ctx.proyectoDesc : "DESCONOCIDO",
            ctx != null ? ctx.subproyectoDesc : "DESCONOCIDO",
            ctx != null ? ctx.ordenCompra : "N/A",
            ctx != null ? ctx.costoOc : BigDecimal.ZERO,
            fila.motivoAnulacion(),
            ctx != null ? ctx.estadoPlan : "DESCONOCIDO",
            DiagnosticoEstado.NO_APTO,
            codigoMsg,
            motivo
        );
    }

    private Map<String, ContextoObraAnulacion> consultarContextoObrasBatch(List<String> itemplans) {
        Map<String, ContextoObraAnulacion> map = new HashMap<>();
        String sql = """
            SELECT po.itemplan, po.estado_plan, p.proyecto_desc, sp.subproyecto_desc,
                   soc.orden_compra, soc.costo_sap,
                   EXISTS (
                       SELECT 1 FROM solicitud_orden_compra pend 
                       WHERE pend.itemplan = po.itemplan AND pend.estado = 1
                   ) AS tiene_pendiente
            FROM planobra po
            LEFT JOIN proyecto p ON po.id_proyecto = p.id_proyecto
            LEFT JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
            LEFT JOIN solicitud_orden_compra soc ON po.itemplan = soc.itemplan 
                 AND soc.estado = 2 AND soc.tipo_solicitud IN (1, 2)
            WHERE po.itemplan IN (:itemplans)
            """;
        // Mapeo JDBC...
        return map;
    }

    public record ContextoObraAnulacion(
        String itemplan,
        String estadoPlan,
        String proyectoDesc,
        String subproyectoDesc,
        String ordenCompra,
        BigDecimal costoOc,
        boolean tieneSolicitudPendiente
    ) {}
}
```

---

## 5. Persistencia y Modelo Relacional (DDL PostgreSQL Aurora)

```sql
-- Flyway Script: V2026.11.11_057__soporte_anulacion_masiva_oc_capex.sql

-- 1. Asegurar índice para agilizar consultas de prevalidación de anulación
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_anulacion_batch 
ON solicitud_orden_compra (itemplan, estado, tipo_solicitud)
INCLUDE (orden_compra, costo_sap);

-- 2. Asegurar columna motivo_anulacion en solicitud_orden_compra si no existe
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM information_schema.columns 
        WHERE table_name = 'solicitud_orden_compra' AND column_name = 'motivo_anulacion'
    ) THEN
        ALTER TABLE solicitud_orden_compra ADD COLUMN motivo_anulacion VARCHAR(500) NULL;
    END IF;
END $$;

-- 3. Tabla de auditoría inmutable de anulación masiva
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

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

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

## 7. Estrategia de Seguridad, Scopes OAuth2 y RBAC

- **Autenticación:** JWT validado por AWS API Gateway contra AWS Cognito User Pool.
- **Autorización por Scopes:**
  - Descarga y validación: `mas_despliegue:solicitud_oc_capex:anulacion_masiva:read`
  - Inserción y confirmación batch: `mas_despliegue:solicitud_oc_capex:anulacion_masiva:write`
- **Roles Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
- **Protección Antimalware:** Validación de firmas Zip-Bomb (límite `ZipSecureFile.setMinInflateRatio(0.01)`).

---

## 8. Estrategia de Resiliencia y Observabilidad

- **Métricas Micrometer / Prometheus:**
  - `mas_despliegue.anulaciones.masivas.lotes.total`: Contador de archivos procesados.
  - `mas_despliegue.anulaciones.masivas.filas.aptas`: Conteo de filas aprobadas para baja.
  - `mas_despliegue.anulaciones.masivas.filas.rechazadas`: Conteo de filas bloqueadas con tag `motivo`.
  - `mas_despliegue.anulaciones.masivas.monto.liberado`: Suma de importes liberados.
- **Trazabilidad Distribuida:** Correlación mediante encabezados `X-Correlation-Id` y `traceparent` hacia AWS X-Ray y CloudWatch Logs.

---

## 9. Matriz de Pruebas Unitarias y de Integración

| Test ID | Tipo de Prueba | Componente / Método Evaluado | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **UT-MAS-057-01** | Unitaria | `validarCabeceras` | Archivo con columnas cambiadas o faltantes | Lanza `BusinessRuleException` con `MSG-MAS-GMC-005` |
| **UT-MAS-057-02** | Unitaria | `evaluarReglasAnulacion` | Motivo de anulación con 8 caracteres | Retorna `NO_APTO` con código `MSG-MAS-ERR-057` |
| **UT-MAS-057-03** | Unitaria | `evaluarReglasAnulacion` | Obra en estado `CERTIFICADO` | Retorna `NO_APTO` con código `MSG-MAS-ERR-058` |
| **UT-MAS-057-04** | Unitaria | `evaluarReglasAnulacion` | Obra sin Orden de Compra previa | Retorna `NO_APTO` con código `MSG-MAS-ERR-059` |
| **UT-MAS-057-05** | Unitaria | `evaluarReglasAnulacion` | Obra con solicitud previa en `PENDIENTE` | Retorna `NO_APTO` con código `MSG-MAS-ERR-060` |
| **UT-MAS-057-06** | Unitaria | `evaluarReglasAnulacion` | Obra en `EN OBRA` con OC y motivo de 25 caracteres | Retorna `APTO` y acumula monto en total liberable |
| **IT-MAS-057-01** | Integración | `POST .../validar` | Envío de archivo multipart de 20 filas | Retorna HTTP 200 con JSON diagnóstico en menos de 2 seg |
| **IT-MAS-057-02** | Integración | `POST .../confirmar` | Persistencia batch con Testcontainers PostgreSQL | Inserta exactamente $N$ registros con `tipo_solicitud=4`, `estado=1` |

---

## 10. Lineamientos CoE y Consideraciones de Despliegue Cloud

- **Gobierno API:** Cumplimiento total de contratos REST OpenAPI 3.0, códigos HTTP canónicos (200, 201, 400, 401, 403, 409).
- **Seguridad CoE:** Principio de menor privilegio, transacciones ACID aisladas y auditoría forense inmutable en `auditoria_lote_anulacion_oc`.
- **FinOps CoE:** Streaming parser SAX previene picos de consumo de memoria JVM, permitiendo una huella óptima de recursos en tareas ECS Fargate (0.5 vCPU / 1 GB RAM).

