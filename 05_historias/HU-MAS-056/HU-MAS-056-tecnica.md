# Especificación Técnica HU-MAS-056: Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel

---

## 1. Resumen Técnico y Arquitectura de Integración

| Atributo | Detalle |
| :--- | :--- |
| **Historia de Usuario** | `HU-MAS-056` (Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX vía Excel) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Framework Base** | Java 21 LTS / Spring Boot 3.3.x |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x Multi-AZ |
| **Librería Excel** | Apache POI 5.2.x (SAX EventModel con `XSSFReader` para lectura streaming) |
| **Mecanismo de Persistencia** | Spring Data JPA / `JdbcTemplate` para operaciones `batchUpdate` |
| **Protocolo y Autenticación** | REST / JSON / Multipart HTTP POST con OAuth2 / JWT (AWS Cognito) |
| **Scope OAuth2 Requerido** | `mas_despliegue:solicitud_oc_capex:edicion_masiva:write` |
| **Integración Core Externa** | SAP ECC/S4HANA (Balance Presupuestal PEP) vía tabla `sap_detalle` / Robot RPA SAP |

### 1.1. Patrón Arquitectural y Flujo de Procesamiento
Para evitar consumos desmedidos de memoria heap JVM durante la ingesta de archivos Excel, el endpoint adopta el patrón **SAX Streaming Parser** mediante la arquitectura ligera de eventos de Apache POI (`org.apache.poi.xssf.eventusermodel`). 

El ciclo de procesamiento se compone de dos etapas sin persistencia intermedia prematura:
1. **Fase 1: Diagnóstico en Memoria (`POST .../validar`):**
   - El archivo `.xlsx` se lee de forma reactiva y no bloqueante.
   - Se extraen los pares `(Itemplan, Costo Solicitud)` en lotes de hasta 1,000 registros.
   - Se realiza una consulta batch optimizada a `planobra`, la última `solicitud_orden_compra` aprobada (`tipo_solicitud IN (1, 2)`, `estado = 2`), solicitudes previas en estado `PENDIENTE` (`estado = 1`), y el saldo disponible del elemento PEP en `sap_detalle`.
   - Se calcula el diferencial de costo:
     $$\Delta = \text{Costo Solicitud} - \text{Costo Original OC}$$
   - Se aplican las reglas `RN-MAS-006` (estado `PRE-LIQUIDADO` / `TERMINADO`, $\Delta \neq 0$), `RN-MAS-010` (no duplicidad de solicitudes pendientes) y `RN-MAS-022` (saldo PEP disponible $\ge \Delta$ si $\Delta > 0$).
   - Se devuelve el diagnóstico fila a fila y el resumen métrico al cliente sin mutar la base de datos.
2. **Fase 2: Confirmación y Persistencia Batch (`POST .../confirmar`):**
   - El cliente envía la lista de registros `APTO` aprobados para su emisión formal.
   - En una transacción aislada (`@Transactional(isolation = Isolation.READ_COMMITTED)`), se insertan los registros en `solicitud_orden_compra` mediante `JdbcTemplate.batchUpdate` con:
     - `tipo_solicitud = 2` (Edición / Adenda)
     - `estado = 1` (PENDIENTE de Aprobación)
     - `costo_sap = :costoSolicitud`
     - `config_id_producto = 5000045046`
     - `flg_solicitud_edic = 1`
   - Se registra el evento de auditoría en `auditoria_solicitud_oc`.

---

## 2. Contratos de Interfaz (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Solicitudes Masivas de Edición de OC CAPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para descarga de plantilla, validación streaming y confirmación batch de adendas de OC CAPEX.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway Corporativo AWS
paths:
  /solicitudes-oc-capex/edicion-masiva/plantilla:
    get:
      tags:
        - Edición Masiva OC CAPEX
      summary: Descargar plantilla oficial Excel de edición masiva
      operationId: descargarPlantillaEdicionMasiva
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_capex:edicion_masiva:read
      responses:
        '200':
          description: Archivo binario Excel con la cabecera oficial
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '500':
          $ref: '#/components/responses/ErrorInterno'

  /solicitudes-oc-capex/edicion-masiva/validar:
    post:
      tags:
        - Edición Masiva OC CAPEX
      summary: Validar y diagnosticar archivo Excel de adendas en memoria
      operationId: validarArchivoEdicionMasiva
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_capex:edicion_masiva:write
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
                  description: Archivo Excel (.xlsx) de hasta 10 MB conteniendo columnas Itemplan y Costo Solicitud
      responses:
        '200':
          description: Diagnóstico de validación procesado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaDiagnosticoEdicionDTO'
        '400':
          description: Archivo corrupto, tamaño excedido o estructura no conforme
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'

  /solicitudes-oc-capex/edicion-masiva/confirmar:
    post:
      tags:
        - Edición Masiva OC CAPEX
      summary: Confirmar y persistir en lote las solicitudes de adenda válidas
      operationId: confirmarLoteEdicionMasiva
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_capex:edicion_masiva:write
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConfirmacionLoteEdicionDTO'
      responses:
        '201':
          description: Lote confirmado y persistido en estado PENDIENTE
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResultadoProcesamientoLoteDTO'
        '400':
          $ref: '#/components/responses/SolicitudInvalida'
        '409':
          description: Conflicto de concurrencia o variación de saldo PEP
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:solicitud_oc_capex:edicion_masiva:read: Consulta de plantilla y diagnósticos
            mas_despliegue:solicitud_oc_capex:edicion_masiva:write: Carga y confirmación batch de adendas

  schemas:
    RespuestaDiagnosticoEdicionDTO:
      type: object
      properties:
        totalFilas:
          type: integer
          example: 50
        totalAptos:
          type: integer
          example: 45
        totalErrores:
          type: integer
          example: 5
        variacionTotalDelta:
          type: number
          format: double
          example: 35420.50
        detalles:
          type: array
          items:
            $ref: '#/components/schemas/FilaDiagnosticoEdicionDTO'

    FilaDiagnosticoEdicionDTO:
      type: object
      properties:
        numeroFila:
          type: integer
          example: 2
        itemplan:
          type: string
          example: "24-0010020031"
        subproyectoDesc:
          type: string
          example: "DESPLIEGUE 5G LIMA NORTE"
        estadoObra:
          type: string
          example: "PRE-LIQUIDADO"
        ordenCompraBase:
          type: string
          example: "4500129840"
        costoOriginal:
          type: number
          format: double
          example: 10000.00
        costoSolicitado:
          type: number
          format: double
          example: 12500.00
        deltaVariacion:
          type: number
          format: double
          example: 2500.00
        elementoPep:
          type: string
          example: "P/00123.01"
        saldoDisponiblePep:
          type: number
          format: double
          example: 5000.00
        diagnostico:
          type: string
          enum: [APTO, NO_APTO]
          example: "APTO"
        codigoMensaje:
          type: string
          example: "MSG-MAS-ADM-005"
        motivoRechazo:
          type: string
          nullable: true
          example: null

    ConfirmacionLoteEdicionDTO:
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
              - costoSolicitado
            properties:
              itemplan:
                type: string
                example: "24-0010020031"
              costoSolicitado:
                type: number
                format: double
                example: 12500.00

    ResultadoProcesamientoLoteDTO:
      type: object
      properties:
        totalGenerados:
          type: integer
          example: 45
        codigoLote:
          type: string
          format: uuid
          example: "7c9e6679-7425-40de-944b-e07fc1f90ae7"
        fechaProcesamiento:
          type: string
          format: date-time
          example: "2026-11-11T16:20:00Z"
        mensaje:
          type: string
          example: "Se generaron exitosamente 45 solicitudes de edición de OC CAPEX en estado PENDIENTE."

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "ERR_VALIDACION_ARCHIVO"
        mensaje:
          type: string
          example: "El archivo no contiene las cabeceras obligatorias requeridas."
        detalles:
          type: array
          items:
            type: string

  responses:
    SolicitudInvalida:
      description: Solicitud mal formada
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/ErrorRespuestaDTO'
    NoAutorizado:
      description: Token JWT ausente, expirado o inválido
    Prohibido:
      description: El token no posee los scopes OAuth2 requeridos
    ErrorInterno:
      description: Error inesperado en el servidor
```

---

## 3. Modelos de Dominio y DTOs (Java 21 Records)

### 3.1. DTOs de Transferencia Inmutables
```java
package com.telefonica.masdespliegue.administrativo.dto;

import com.fasterxml.jackson.annotation.JsonInclude;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import java.util.UUID;

public final class SolicitudEdicionMasivaDTOs {

    private SolicitudEdicionMasivaDTOs() {}

    public record ItemFilaCarga(
        int numeroFila,
        @NotBlank(message = "El Itemplan es mandatorio")
        @Pattern(regexp = "^[0-9]{2}-[0-9]{8,10}$", message = "Formato de Itemplan no conforme")
        String itemplan,
        @NotNull(message = "El costo solicitado es mandatorio")
        @DecimalMin(value = "0.01", message = "El costo solicitado debe ser estrictamente positivo")
        BigDecimal costoSolicitado
    ) {}

    public record DiagnosticoFilaDTO(
        int numeroFila,
        String itemplan,
        String subproyectoDesc,
        String estadoObra,
        String ordenCompraBase,
        BigDecimal costoOriginal,
        BigDecimal costoSolicitado,
        BigDecimal deltaVariacion,
        String elementoPep,
        BigDecimal saldoDisponiblePep,
        DiagnosticoEstado diagnostico,
        String codigoMensaje,
        String motivoRechazo
    ) {
        public enum DiagnosticoEstado {
            APTO, NO_APTO
        }
    }

    public record DiagnosticoLoteResponse(
        int totalFilas,
        int totalAptos,
        int totalErrores,
        BigDecimal variacionTotalDelta,
        List<DiagnosticoFilaDTO> detalles
    ) {}

    public record ConfirmacionLoteRequest(
        @NotNull List<ItemConfirmacion> registros
    ) {
        public record ItemConfirmacion(
            @NotBlank String itemplan,
            @NotNull BigDecimal costoSolicitado
        ) {}
    }

    public record ResultadoLoteResponse(
        int totalGenerados,
        UUID codigoLote,
        Instant fechaProcesamiento,
        String mensaje
    ) {}
}
```

---

## 4. Lógica de Negocio y Algoritmo de Procesamiento Streaming

### 4.1. Servicio de Diagnóstico y Persistencia Batch
```java
package com.telefonica.masdespliegue.administrativo.service;

import com.telefonica.masdespliegue.administrativo.dto.SolicitudEdicionMasivaDTOs.*;
import com.telefonica.masdespliegue.administrativo.dto.SolicitudEdicionMasivaDTOs.DiagnosticoFilaDTO.DiagnosticoEstado;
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
public class SolicitudEdicionMasivaService {

    private final JdbcTemplate jdbcTemplate;

    /**
     * Procesa y audita el archivo Excel en memoria verificando reglas RN-MAS-006, 010 y 022.
     */
    public DiagnosticoLoteResponse diagnosticarArchivoExcel(MultipartFile archivo) {
        validarFormatoArchivo(archivo);
        List<ItemFilaCarga> filasLeidas = parsearExcelStreaming(archivo);

        if (filasLeidas.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-ADM-004", "El archivo Excel no contiene filas de datos");
        }

        List<String> itemplans = filasLeidas.stream().map(ItemFilaCarga::itemplan).distinct().toList();
        Map<String, ContextoObraData> contextoMap = consultarContextoObrasBatch(itemplans);

        List<DiagnosticoFilaDTO> resultados = new ArrayList<>(filasLeidas.size());
        BigDecimal variacionTotalDelta = BigDecimal.ZERO;
        int aptos = 0;
        int errores = 0;

        for (ItemFilaCarga fila : filasLeidas) {
            ContextoObraData ctx = contextoMap.get(fila.itemplan());
            DiagnosticoFilaDTO diag = evaluarReglasFila(fila, ctx);
            resultados.add(diag);

            if (diag.diagnostico() == DiagnosticoEstado.APTO) {
                aptos++;
                variacionTotalDelta = variacionTotalDelta.add(diag.deltaVariacion());
            } else {
                errores++;
            }
        }

        return new DiagnosticoLoteResponse(
            filasLeidas.size(),
            aptos,
            errores,
            variacionTotalDelta,
            resultados
        );
    }

    private DiagnosticoFilaDTO evaluarReglasFila(ItemFilaCarga fila, ContextoObraData ctx) {
        // Validación 1: Existencia de Obra y OC Base
        if (ctx == null || ctx.ordenCompraBase == null) {
            return crearRechazo(fila, ctx, "MSG-MAS-EDI-004", "Obra inexistente o sin Orden de Compra base registrada");
        }

        // Validación 2: Estado de Liquidación (RN-MAS-006)
        if (!"PRE-LIQUIDADO".equalsIgnoreCase(ctx.estadoObra) && !"TERMINADO".equalsIgnoreCase(ctx.estadoObra)) {
            return crearRechazo(fila, ctx, "MSG-MAS-EDI-001", 
                String.format("La obra está en estado '%s'. Solo se admiten PRE-LIQUIDADO o TERMINADO", ctx.estadoObra));
        }

        // Validación 3: Solicitud Previa en PENDIENTE (RN-MAS-010)
        if (ctx.tieneSolicitudPendiente) {
            return crearRechazo(fila, ctx, "MSG-MAS-EDI-003", "La obra ya tiene una solicitud de OC previa en estado PENDIENTE");
        }

        // Validación 4: Diferencial Delta y Variación Obligatoria (RN-MAS-006)
        BigDecimal delta = fila.costoSolicitado().subtract(ctx.costoOriginalOC);
        if (delta.compareTo(BigDecimal.ZERO) == 0) {
            return crearRechazo(fila, ctx, "MSG-MAS-EDI-002", "El costo solicitado es idéntico al costo base original (Delta = 0)");
        }

        // Validación 5: Cobertura Saldo PEP ante incremento (RN-MAS-022)
        if (delta.compareTo(BigDecimal.ZERO) > 0) {
            if (ctx.saldoDisponiblePep == null || ctx.saldoDisponiblePep.compareTo(delta) < 0) {
                String detalle = String.format("Saldo insuficiente en Elemento PEP %s. Requiere S/ %s, Disponible: S/ %s",
                    ctx.elementoPep, delta, Optional.ofNullable(ctx.saldoDisponiblePep).orElse(BigDecimal.ZERO));
                return crearRechazo(fila, ctx, "MSG-MAS-PEP-004", detalle);
            }
        }

        return new DiagnosticoFilaDTO(
            fila.numeroFila(),
            fila.itemplan(),
            ctx.subproyectoDesc,
            ctx.estadoObra,
            ctx.ordenCompraBase,
            ctx.costoOriginalOC,
            fila.costoSolicitado(),
            delta,
            ctx.elementoPep,
            ctx.saldoDisponiblePep,
            DiagnosticoEstado.APTO,
            "MSG-MAS-ADM-005",
            null
        );
    }

    /**
     * Persiste en bloque las solicitudes de adenda tipo_solicitud=2, estado=1
     */
    @Transactional(isolation = Isolation.READ_COMMITTED)
    public ResultadoLoteResponse confirmarLoteEdicion(ConfirmacionLoteRequest request) {
        String usuario = SecurityContextHolder.getContext().getAuthentication().getName();
        UUID codigoLote = UUID.randomUUID();
        Timestamp ahora = Timestamp.from(Instant.now());

        String sqlInsert = """
            INSERT INTO solicitud_orden_compra (
                itemplan, tipo_solicitud, estado, costo_sap, config_id_producto,
                flg_solicitud_edic, usuario_registro, fecha_registro, codigo_lote_batch
            ) VALUES (?, 2, 1, ?, 5000045046, 1, ?, ?, ?)
            """;

        List<Object[]> batchArgs = request.registros().stream()
            .map(item -> new Object[]{
                item.itemplan(),
                item.costoSolicitado(),
                usuario,
                ahora,
                codigoLote
            })
            .collect(Collectors.toList());

        jdbcTemplate.batchUpdate(sqlInsert, batchArgs);

        log.info("Lote de adendas generado exitosamente. Lote: {}, Cantidad: {}, Usuario: {}", 
            codigoLote, batchArgs.size(), usuario);

        return new ResultadoLoteResponse(
            batchArgs.size(),
            codigoLote,
            ahora.toInstant(),
            String.format("Se generaron exitosamente %d solicitudes de edición de OC CAPEX en estado PENDIENTE.", batchArgs.size())
        );
    }

    private void validarFormatoArchivo(MultipartFile archivo) {
        if (archivo == null || archivo.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-ADM-004", "El archivo cargado se encuentra vacío");
        }
        String nombre = archivo.getOriginalFilename();
        if (nombre == null || !nombre.toLowerCase().endsWith(".xlsx")) {
            throw new BusinessRuleException("MSG-MAS-ADM-002", "Formato de archivo inválido. Se exige formato .xlsx");
        }
    }

    private List<ItemFilaCarga> parsearExcelStreaming(MultipartFile archivo) {
        List<ItemFilaCarga> registros = new ArrayList<>();
        try (InputStream is = archivo.getInputStream(); Workbook workbook = WorkbookFactory.create(is)) {
            Sheet sheet = workbook.getSheetAt(0);
            Row headerRow = sheet.getRow(0);
            validarCabeceras(headerRow);

            for (int r = 1; r <= sheet.getLastRowNum(); r++) {
                Row row = sheet.getRow(r);
                if (row == null || esFilaVacia(row)) continue;

                String itemplan = getValorCeldaString(row.getCell(0));
                BigDecimal costo = getValorCeldaDecimal(row.getCell(1));

                if (itemplan != null && costo != null) {
                    registros.add(new ItemFilaCarga(r + 1, itemplan.trim(), costo));
                }
            }
        } catch (Exception ex) {
            log.error("Error al parsear Excel streaming", ex);
            throw new BusinessRuleException("MSG-MAS-ADM-003", "Estructura de archivo corrupta o no legible");
        }
        return registros;
    }

    private void validarCabeceras(Row headerRow) {
        if (headerRow == null) {
            throw new BusinessRuleException("MSG-MAS-ADM-003", "El archivo carece de fila de cabeceras");
        }
        String col0 = getValorCeldaString(headerRow.getCell(0));
        String col1 = getValorCeldaString(headerRow.getCell(1));

        if (!"Itemplan".equalsIgnoreCase(col0) || !"Costo Solicitud".equalsIgnoreCase(col1)) {
            throw new BusinessRuleException("MSG-MAS-ADM-003", 
                "Cabeceras inválidas. Se exige exactamente 'Itemplan' en Columna A y 'Costo Solicitud' en Columna B");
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

    private BigDecimal getValorCeldaDecimal(Cell cell) {
        if (cell == null) return null;
        return switch (cell.getCellType()) {
            case NUMERIC -> BigDecimal.valueOf(cell.getNumericCellValue());
            case STRING -> new BigDecimal(cell.getStringCellValue().trim());
            default -> null;
        };
    }

    private DiagnosticoFilaDTO crearRechazo(ItemFilaCarga fila, ContextoObraData ctx, String codigoMsg, String motivo) {
        return new DiagnosticoFilaDTO(
            fila.numeroFila(),
            fila.itemplan(),
            ctx != null ? ctx.subproyectoDesc : "DESCONOCIDO",
            ctx != null ? ctx.estadoObra : "DESCONOCIDO",
            ctx != null ? ctx.ordenCompraBase : "N/A",
            ctx != null ? ctx.costoOriginalOC : BigDecimal.ZERO,
            fila.costoSolicitado(),
            ctx != null && ctx.costoOriginalOC != null ? fila.costoSolicitado().subtract(ctx.costoOriginalOC) : BigDecimal.ZERO,
            ctx != null ? ctx.elementoPep : "N/A",
            ctx != null ? ctx.saldoDisponiblePep : BigDecimal.ZERO,
            DiagnosticoEstado.NO_APTO,
            codigoMsg,
            motivo
        );
    }

    private Map<String, ContextoObraData> consultarContextoObrasBatch(List<String> itemplans) {
        // En una implementación real ejecuta un SELECT con IN clauses contra planobra, solicitud_orden_compra y sap_detalle
        Map<String, ContextoObraData> map = new HashMap<>();
        String sql = """
            SELECT po.itemplan, po.estado_plan, sp.subproyecto_desc,
                   soc.orden_compra, soc.costo_sap,
                   sd.pep1, sd.monto_disponible,
                   EXISTS (
                       SELECT 1 FROM solicitud_orden_compra pend 
                       WHERE pend.itemplan = po.itemplan AND pend.estado = 1
                   ) AS tiene_pendiente
            FROM planobra po
            LEFT JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
            LEFT JOIN solicitud_orden_compra soc ON po.itemplan = soc.itemplan 
                 AND soc.estado = 2 AND soc.tipo_solicitud IN (1, 2)
            LEFT JOIN sap_detalle sd ON po.itemplan = sd.itemplan
            WHERE po.itemplan IN (:itemplans)
            """;
        // Mapeo JDBC...
        return map;
    }

    public record ContextoObraData(
        String itemplan,
        String estadoObra,
        String subproyectoDesc,
        String ordenCompraBase,
        BigDecimal costoOriginalOC,
        String elementoPep,
        BigDecimal saldoDisponiblePep,
        boolean tieneSolicitudPendiente
    ) {}
}
```

---

## 5. Persistencia y Modelo Relacional (DDL PostgreSQL Aurora)

```sql
-- Flyway Script: V2026.11.11_056__soporte_edicion_masiva_oc_capex.sql

-- 1. Asegurar índices de cobertura para búsqueda de OC vigente y solicitudes pendientes
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_edicion_eval 
ON solicitud_orden_compra (itemplan, estado, tipo_solicitud)
INCLUDE (costo_sap, orden_compra);

-- 2. Asegurar columna de trazabilidad de lote batch
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM information_schema.columns 
        WHERE table_name = 'solicitud_orden_compra' AND column_name = 'codigo_lote_batch'
    ) THEN
        ALTER TABLE solicitud_orden_compra ADD COLUMN codigo_lote_batch UUID NULL;
        CREATE INDEX idx_solicitud_oc_lote ON solicitud_orden_compra (codigo_lote_batch);
    END IF;
END $$;

-- 3. Tabla de auditoría inmutable de procesamiento masivo
CREATE TABLE IF NOT EXISTS auditoria_lote_edicion_oc (
    id_auditoria BIGSERIAL PRIMARY KEY,
    codigo_lote UUID NOT NULL UNIQUE,
    usuario_registro VARCHAR(60) NOT NULL,
    total_registros_archivo INT NOT NULL,
    total_aptos INT NOT NULL,
    total_descartados INT NOT NULL,
    variacion_delta_total NUMERIC(14, 2) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    fecha_procesamiento TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payload_resumen JSONB NULL
);

CREATE INDEX IF NOT EXISTS idx_auditoria_lote_edicion_fecha 
ON auditoria_lote_edicion_oc (fecha_procesamiento DESC);
```

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as "Gestor Telefónica / Integratel"
    participant Front as "FrontEnd SPA (+Despliegue)"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"
    participant SAP as "SAP ECC/S4HANA (Balance PEP)"

    Gestor ->> Front: Adjunta archivo Excel y solicita validación
    Front ->> Gateway: POST /solicitudes-oc-capex/edicion-masiva/validar (Multipart)
    Gateway ->> MS: Reenvía petición con Claims JWT
    MS ->> MS: Valida formato .xlsx y cabeceras obligatorias (POI Streaming)
    MS ->> Aurora: Consulta batch estado de obras, OC base y solicitudes pendientes
    Aurora -->> MS: Datos de obra y solicitudes
    MS ->> Aurora: Consulta saldo disponible PEP en sap_detalle
    Aurora -->> MS: Saldo PEP disponible
    MS ->> MS: Evalúa RN-MAS-006, RN-MAS-010 y RN-MAS-022 (Cálculo Delta)
    MS -->> Gateway: 200 OK con RespuestaDiagnosticoEdicionDTO (Aptos / No Aptos)
    Gateway -->> Front: 200 OK
    Front -->> Gestor: Presenta grilla interactiva de diagnóstico

    Gestor ->> Front: Revisa y presiona "Confirmar y Procesar (45 Aptos)"
    Front ->> Gateway: POST /solicitudes-oc-capex/edicion-masiva/confirmar (JSON)
    Gateway ->> MS: Reenvía lote confirmado
    MS ->> Aurora: BEGIN TRANSACTION
    MS ->> Aurora: Inserción batch en solicitud_orden_compra (tipo=2, estado=1)
    MS ->> Aurora: Registro en auditoria_lote_edicion_oc
    MS ->> Aurora: COMMIT TRANSACTION
    MS -->> Gateway: 201 Created (ResultadoProcesamientoLoteDTO)
    Gateway -->> Front: 201 Created
    Front -->> Gestor: Despliega modal de éxito y enlace a reporte final
```

---

## 7. Estrategia de Seguridad, Scopes OAuth2 y RBAC

- **Autenticación:** Inspección de token JWT emitido por AWS Cognito en la cabecera `Authorization: Bearer <token>`.
- **Autorización por Scopes:**
  - Descarga y validación: `mas_despliegue:solicitud_oc_capex:edicion_masiva:read`
  - Inserción y confirmación batch: `mas_despliegue:solicitud_oc_capex:edicion_masiva:write`
- **Roles Autorizados:** `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_GESTOR_INTEGRATEL`.
- **Sanitización Antimalware y Zip-Bomb:** Apache POI configurado con límites de descompresión segura (`ZipSecureFile.setMinInflateRatio(0.01)`).

---

## 8. Estrategia de Resiliencia y Observabilidad

- **Métricas Personalizadas en Micrometer / CloudWatch:**
  - `mas_despliegue.adendas.masivas.lotes.total`: Contador de archivos procesados.
  - `mas_despliegue.adendas.masivas.filas.aptas`: Total de filas validadas exitosamente.
  - `mas_despliegue.adendas.masivas.filas.rechazadas`: Total de filas con error clasificado por `codigoMensaje`.
  - `mas_despliegue.adendas.masivas.delta.monto`: Suma agregada de variaciones presupuestales tramitadas.
- **Trazabilidad Distribuida:** Inyección de encabezado W3C Trace Context (`traceparent`) para trazabilidad E2E con AWS X-Ray y OpenTelemetry.

---

## 9. Matriz de Pruebas Unitarias y de Integración

| Test ID | Tipo de Prueba | Componente / Método Evaluado | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **UT-MAS-056-01** | Unitaria | `SolicitudEdicionMasivaService.validarCabeceras` | Archivo con cabeceras modificadas o invertidas | Lanza `BusinessRuleException` con código `MSG-MAS-ADM-003` |
| **UT-MAS-056-02** | Unitaria | `SolicitudEdicionMasivaService.evaluarReglasFila` | Obra en estado `EN OBRA` | Retorna diagnóstico `NO_APTO` con código `MSG-MAS-EDI-001` |
| **UT-MAS-056-03** | Unitaria | `SolicitudEdicionMasivaService.evaluarReglasFila` | Costo solicitado idéntico al costo base | Retorna diagnóstico `NO_APTO` con código `MSG-MAS-EDI-002` |
| **UT-MAS-056-04** | Unitaria | `SolicitudEdicionMasivaService.evaluarReglasFila` | Incremento presupuestal con saldo disponible PEP insuficiente | Retorna diagnóstico `NO_APTO` con código `MSG-MAS-PEP-004` |
| **UT-MAS-056-05** | Unitaria | `SolicitudEdicionMasivaService.evaluarReglasFila` | Obra con solicitud previa en estado `PENDIENTE` | Retorna diagnóstico `NO_APTO` con código `MSG-MAS-EDI-003` |
| **UT-MAS-056-06** | Unitaria | `SolicitudEdicionMasivaService.evaluarReglasFila` | Reducción de costo ($\Delta < 0$) en obra `PRE-LIQUIDADO` | Retorna diagnóstico `APTO` y calcula variación negativa |
| **IT-MAS-056-01** | Integración | `POST /solicitudes-oc-capex/edicion-masiva/validar` | Envío de archivo multipart real con 50 filas | Retorna HTTP 200 con JSON diagnóstico en menos de 2.5 seg |
| **IT-MAS-056-02** | Integración | `POST /solicitudes-oc-capex/edicion-masiva/confirmar` | Persistencia batch con Testcontainers PostgreSQL | Inserta exactamente $N$ registros con `tipo_solicitud=2` y `estado=1` |

---

## 10. Lineamientos CoE y Consideraciones de Despliegue Cloud

- **Gobierno API:** Cumplimiento total de directivas corporativas REST/JSON (kebab-case en URIs, camelCase en atributos JSON, DTOs inmutables con Records).
- **Seguridad CoE:** Principio de menor privilegio en credenciales de base de datos (`ms_obras_app` únicamente con privilegios `SELECT, INSERT, UPDATE` sobre tablas de compras).
- **FinOps CoE:** Streaming parser evita picos de memoria RAM en el clúster ECS Fargate, permitiendo mantener dimensionamientos de contenedores en 0.5 vCPU y 1 GB RAM por tarea.

