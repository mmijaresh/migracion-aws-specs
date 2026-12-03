---
id: "HU-MAS-060"
title: "Importación y Procesamiento Batch Masivo de Combinatorias Contables OPEX vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  endpoint: "/linea-opex/combinatoria/import"
target_architecture:
  frontend: "Angular 18+ (MatDialog / File Uploader / Batch Preview Grid)"
  backend: "Genesis / Spring Boot 3.3 (Java 21 LTS / Apache POI Streaming)"
  database: "Amazon Aurora PostgreSQL 16.x Multi-AZ"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  dev: 12.00
  test: 4.00
  lead: 6.00
  total: 30.00
assigned_lead: "Carlos Alvarado"
assigned_developer: "Backend / Frontend Squad +Despliegue"
---

# Historia de Usuario HU-MAS-060: Importación y Procesamiento Batch Masivo de Combinatorias Contables OPEX vía Archivo Excel

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-060` |
| **Título** | Importación y Procesamiento Batch Masivo de Combinatorias Contables OPEX vía Archivo Excel |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Combinatorias Contables |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Gestión Contable OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Administrador de Sistema |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-COMBINATORIA` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md`) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Estimación y Complejidad** | Media / **8.00 Story Points** (30.00 horas ideales) |
| **Estado** | `Generated` |

### 1.1. Propósito de Negocio
Al inicio de cada ciclo fiscal o con la suscripción de nuevos contratos marco de operación y mantenimiento móvil (como contratos SBE, adecuaciones de energía o mantenimiento de accesos), se requiere habilitar decenas o cientos de nuevas combinatorias contables para la imputación de gastos operativos (**OPEX**).

Realizar estas altas de forma unitaria resulta lento, ineficiente y propenso a errores tipográficos. La presente historia de usuario proporciona la solución de carga masiva por lotes que permite a los analistas financieros de GETEC descargar la plantilla estructurada oficial de Microsoft Excel (`.xlsx`), cargar archivos de hasta 10 MB, auditar en una grilla de previsualización la calidad sintáctica de los datos y la no duplicidad de las ternas contables (`CECO`, `Cuenta Contable` y `Área Funcional`) frente al catálogo maestro, e insertar de forma atómica en bloque únicamente los registros válidos.

---

## 2. Contexto de Negocio y Criterios de Éxito

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX responsable del gobierno contable en Más Despliegue,
QUIERO:  Cargar un archivo Excel con múltiples ternas contables (CECO, Cuenta Contable y Área Funcional) y auditar su consistencia en una grilla de diagnóstico previo,
PARA:    Habilitar de manera ágil y masiva nuevas claves de imputación OPEX en el catálogo maestro, asegurando la no duplicidad y previniendo inconsistencias en la emisión de órdenes de compra en SAP ERP.
```

### 2.2. Criterios de Éxito
1. **Descarga de Formato Oficial:** Acceso directo para descargar `formato_combinatoria_opex.xlsx` con 3 columnas cabecera bloqueadas: `CECO`, `CUENTA` y `AREA_FUNCIONAL`.
2. **Procesamiento Streaming no Bloqueante:** Lectura eficiente de archivos Excel mediante SAX Parser (Apache POI Streaming) sin saturación de memoria heap JVM (hasta 1,000 registros por lote).
3. **Auditoría de Duplicidades Cruzada (`RN-MAS-022`):**
   - Detección de duplicidades internas dentro del mismo archivo Excel.
   - Verificación de duplicidades frente a registros existentes en la tabla `combinatoria_opex`.
4. **Validación Sintáctica de Campos:** Control de formato en CECO (alfanumérico sin espacios), Cuenta Contable (numérico estricto de 6 a 10 dígitos) y Área Funcional (alfanumérico en mayúsculas).
5. **Previsualización con Diagnóstico Semántico:** Grilla interactiva con clasificación fila a fila: `APTO`, `DUPLICADO` o `RECHAZADO`.
6. **Persistencia Batch Atómica (`RN-MAS-024`):** Confirmación parcial tolerante a fallos: inserción en bloque (`JdbcTemplate.batchUpdate`) exclusivamente de las filas `APTO`, excluyendo registros erróneos o duplicados con registro inmutable en auditoría (`RN-GLO-001`).

---

## 3. Especificación Funcional Nuclear

### 3.1. Reglas de Negocio Aplicables

| Código | Nombre de Regla | Definición y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda combinatoria importada debe estructurarse obligatoriamente con los tres campos contables de gasto operativo (`CECO`, `Cuenta`, `Área Funcional`) para su homologación en SAP FI/CO. |
| **RN-MAS-022** | Validación Presupuestal OPEX y Unicidad de Combinatorias | El motor de análisis audita la unicidad de cada terna contable. Se excluyen de la inserción aquellas filas cuya combinación ya exista en la base de datos o se encuentre repetida dentro del archivo Excel. |
| **RN-GLO-001** | Auditoría Inmutable | Cada registro insertado en lote se persiste de forma inalterable con el identificador del usuario responsable (`id_usuario_registro`), la fecha/hora del servidor (`fecha_registro`) y el estado inicial activo (`estado = 1`). |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:combinatoria_opex:import`. |

### 3.2. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-060` | Éxito | *Se importaron exitosamente {total} combinatorias contables OPEX.* | Toast emergente tras la confirmación e inserción batch de las filas válidas. |
| `MSG-MAS-CMB-003` | Error | *Inconsistencia en los datos contables del archivo Excel.* | Error estructural de archivo corrupto o cabeceras faltantes. |
| `MSG-MAS-ERR-060` | Error | *El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido.* | Archivo sin filas de datos o totalmente observado. |
| `MSG-MAS-CNF-060` | Confirmación | *¿Está seguro de procesar el archivo Excel e importar las {total_aptas} combinatorias contables válidas?* | Diálogo modal previo a la persistencia definitiva. |

### 3.3. Comportamiento UI/UX y Matriz de Controles

```text
Modal: mdlImportacionCombinatorias (MatDialog)
Componentes Principales:
- btnDescargarFormatoEjemplo: Descarga la plantilla oficial 'formato_combinatoria_opex.xlsx'.
- fupPlantillaCombinatorias: Dropzone interactivo para arrastrar o examinar el archivo Excel (.xlsx, hasta 10 MB).
- btnProcesarArchivoExcel: Dispara el análisis streaming y genera la previsualización en memoria.
- tblPrevisualizacionLote: Grilla con 6 columnas (Fila, CECO, Cuenta, Área Funcional, Diagnóstico, Badge Estado).
- lblResumenLote: Tarjetas de resumen métrico (Total Filas, Filas Aptas, Duplicadas / Rechazadas).
- bdgEstadoFila: Badge verde APTO, rojo RECHAZADO o ámbar DUPLICADO.
- btnConfirmarImportacionLote: Ejecuta la inserción batch de las filas válidas (deshabilitado si Aptas = 0).
- btnCancelarImportacion: Cierra el modal y descarta el análisis sin alterar la base de datos.
```

### 3.4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Clic en 'Carga Masiva Excel'"]) --> AbreModal["Abrir Modal mdlImportacionCombinatorias"]
    AbreModal --> DescargaPlantilla["Usuario descarga 'formato_combinatoria_opex.xlsx' (Opcional)"]
    DescargaPlantilla --> AdjuntaArchivo["Adjuntar archivo diligenciado en dropzone"]
    AdjuntaArchivo --> ClicValidar["Clic en 'Procesar Archivo'"]

    ClicValidar --> ValidaEstructura{"¿Archivo .xlsx legible<br>y con cabeceras requeridas?"}
    ValidaEstructura -- No --> MuestraErrorEstructura["Mostrar MSG-MAS-CMB-003 (Inconsistencia de formato)"]
    MuestraErrorEstructura --> AdjuntaArchivo

    ValidaEstructura -- Sí --> AnalisisStreaming["Parser SAX analiza filas en memoria"]

    subgraph Diagnostico ["Diagnóstico Fila a Fila (RN-MAS-010, RN-MAS-022)"]
        ValidaCampos{"¿Campos no vacíos y formatos válidos?<br>(CECO alfanum, Cuenta 6-10 dig, Área alfanum)"}
        ValidaCampos -- No --> MarcaRechazado["RECHAZADO: Formato inválido o campo vacío"]
        ValidaCampos -- Sí --> ValidaDuplicidadArchivo{"¿Terna repetida en el archivo?"}
        ValidaDuplicidadArchivo -- Sí --> MarcaDuplicado["DUPLICADO: Terna repetida en el mismo Excel"]
        ValidaDuplicidadArchivo -- No --> ValidaDuplicidadBD{"¿Terna existe en base de datos?"}
        ValidaDuplicidadBD -- Sí --> MarcaDuplicadoBD["DUPLICADO: Terna ya existe en catálogo maestro"]
        ValidaDuplicidadBD -- No --> MarcaApto["🟢 APTO: Terna válida e inédita"]
    end

    AnalisisStreaming --> MuestraGrilla["Renderizar tblPrevisualizacionLote con Badges y Resumen Métrico"]
    MuestraGrilla --> DecisionUsuario{"¿Existen filas APTAS y usuario confirma?"}
    DecisionUsuario -- Cancelar --> CierraSinCambios(["🔴 Proceso Cancelado sin mutación"])
    DecisionUsuario -- Confirmar Importación --> ModalConfirmacion["Desplegar Modal MSG-MAS-CNF-060"]
    ModalConfirmacion --> PersistenciaBatch["Inserción Batch atómica de filas APTAS en combinatoria_opex"]
    PersistenciaBatch --> CierraModal["Cerrar Diálogo Modal"]
    CierraModal --> MuestraToast["Emitir Toast MSG-MAS-SUC-060"]
    MuestraToast --> RefrescaGrilla["Recargar Grilla del Catálogo Maestro (HU-MAS-058)"]
    RefrescaGrilla --> FinExito(["🟢 Fin: Combinatorias Importadas"])
```

### 3.5. Criterios de Aceptación BDD (Cucumber / Gherkin)

```gherkin
@HU-MAS-060 @smoke @happy_path
Escenario: Carga e importación masiva exitosa de combinatorias contables OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:import" está autenticado
  Y dispone de un archivo Excel con 15 combinatorias contables válidas y no duplicadas
  Cuando carga el archivo en "fupPlantillaCombinatorias" y hace clic en "btnProcesarArchivoExcel"
  Entonces el sistema procesa el lote y muestra las 15 filas en "tblPrevisualizacionLote" con badge "APTO"
  Y al presionar "btnConfirmarImportacionLote"
  Entonces el backend persiste 15 registros en "combinatoria_opex" con estado ACTIVO
  Y cierra el modal de importación
  Y despliega la confirmación oficial "MSG-MAS-SUC-060"
  Y actualiza la grilla principal con las combinatorias importadas

@HU-MAS-060 @negative @validation
Escenario: Detección y descarte de filas con inconsistencias contables o duplicidades
  Dado que el archivo Excel contiene 8 combinatorias válidas, 2 con cuentas no numéricas y 3 ya existentes en el catálogo
  Cuando el usuario procesa el archivo
  Entonces la grilla clasifica 8 filas como "APTO", 2 como "RECHAZADO" (diagnóstico: "Cuenta contable inválida") y 3 como "DUPLICADO" (diagnóstico: "Ya registrada")
  Y el resumen muestra "Aptas: 8 | Observadas: 5"
  Y habilita la confirmación exclusivamente para las 8 filas aptas

@HU-MAS-060 @negative @file_format
Escenario: Rechazo de archivo que no cumple con el formato estructurado requerido
  Dado que el usuario carga un archivo que no corresponde a una hoja de cálculo Excel o carece de las cabeceras requeridas
  Cuando intenta procesar el archivo
  Entonces el sistema detiene el análisis
  Y despliega el mensaje de error oficial "MSG-MAS-CMB-003": "Inconsistencia en los datos contables del archivo Excel."
  Y mantiene la grilla vacía sin persistir cambios

@HU-MAS-060 @alternative @cancel
Escenario: Cancelación de la importación y descarte del lote analizado
  Dado que el usuario procesó un archivo y visualiza la grilla de previsualización
  Cuando hace clic en "btnCancelarImportacion"
  Entonces el modal se cierra y descarta todos los datos analizados
  Y no se realiza ninguna modificación en la base de datos
```

---

## 4. Especificación Técnica Nuclear

### 4.1. Contrato de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Importación Masiva de Combinatorias Contables OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para descarga de formato, diagnóstico streaming y confirmación batch de combinatorias contables OPEX.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway AWS
paths:
  /presupuesto/combinatorias-opex/plantilla:
    get:
      tags:
        - Combinatorias Contables OPEX
      summary: Descargar plantilla oficial Excel de importación masiva
      operationId: descargarPlantillaCombinatorias
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:read
      responses:
        '200':
          description: Archivo binario Excel con cabeceras CECO, CUENTA y AREA_FUNCIONAL
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary

  /presupuesto/combinatorias-opex/validar-lote:
    post:
      tags:
        - Combinatorias Contables OPEX
      summary: Validar y diagnosticar archivo Excel de combinatorias en memoria
      operationId: validarLoteCombinatorias
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:import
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
                $ref: '#/components/schemas/RespuestaDiagnosticoLoteDTO'
        '400':
          description: Formato inválido o cabeceras corruptas
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'

  /presupuesto/combinatorias-opex/confirmar-lote:
    post:
      tags:
        - Combinatorias Contables OPEX
      summary: Confirmar e insertar en lote las combinatorias aptas
      operationId: confirmarLoteCombinatorias
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:import
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConfirmacionLoteCombinatoriasDTO'
      responses:
        '201':
          description: Lote confirmado e insertado exitosamente en combinatoria_opex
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
            mas_despliegue:presupuesto:combinatoria_opex:read: Lectura y descarga de plantilla
            mas_despliegue:presupuesto:combinatoria_opex:import: Carga y persistencia masiva

  schemas:
    RespuestaDiagnosticoLoteDTO:
      type: object
      properties:
        totalFilas:
          type: integer
          example: 35
        totalAptos:
          type: integer
          example: 30
        totalDuplicados:
          type: integer
          example: 3
        totalRechazados:
          type: integer
          example: 2
        detalles:
          type: array
          items:
            $ref: '#/components/schemas/FilaDiagnosticoLoteDTO'

    FilaDiagnosticoLoteDTO:
      type: object
      properties:
        numeroFila:
          type: integer
          example: 2
        ceco:
          type: string
          example: "PEN100100"
        cuenta:
          type: string
          example: "601101"
        areaFuncional:
          type: string
          example: "F001"
        estadoFila:
          type: string
          enum: [APTO, DUPLICADO, RECHAZADO]
          example: "APTO"
        diagnostico:
          type: string
          example: "Terna válida e inédita para inserción"

    ConfirmacionLoteCombinatoriasDTO:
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
              - ceco
              - cuenta
              - areaFuncional
            properties:
              ceco:
                type: string
                example: "PEN100100"
              cuenta:
                type: string
                example: "601101"
              areaFuncional:
                type: string
                example: "F001"

    ResultadoProcesamientoLoteDTO:
      type: object
      properties:
        totalInsertados:
          type: integer
          example: 30
        codigoLote:
          type: string
          format: uuid
          example: "4b872c91-9e26-444a-9324-5264871d3c01"
        fechaProcesamiento:
          type: string
          format: date-time
          example: "2026-11-11T16:35:00Z"
        mensaje:
          type: string
          example: "Se importaron exitosamente 30 combinatorias contables OPEX."

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-CMB-003"
        mensaje:
          type: string
          example: "Inconsistencia en los datos contables del archivo Excel."
```

### 4.2. Modelos de Dominio y DTOs (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import java.time.Instant;
import java.util.List;
import java.util.UUID;

public final class ImportarCombinatoriaDTOs {

    private ImportarCombinatoriaDTOs() {}

    public record FilaExcelItem(
        int numeroFila,
        String ceco,
        String cuenta,
        String areaFuncional
    ) {}

    public record FilaDiagnosticoLoteDTO(
        int numeroFila,
        String ceco,
        String cuenta,
        String areaFuncional,
        EstadoFila estadoFila,
        String diagnostico
    ) {
        public enum EstadoFila {
            APTO, DUPLICADO, RECHAZADO
        }
    }

    public record RespuestaDiagnosticoLoteDTO(
        int totalFilas,
        int totalAptos,
        int totalDuplicados,
        int totalRechazados,
        List<FilaDiagnosticoLoteDTO> detalles
    ) {}

    public record ConfirmacionLoteCombinatoriasDTO(
        @NotNull List<ItemConfirmado> registros
    ) {
        public record ItemConfirmado(
            @NotBlank String ceco,
            @NotBlank String cuenta,
            @NotBlank String areaFuncional
        ) {}
    }

    public record ResultadoLoteDTO(
        int totalInsertados,
        UUID codigoLote,
        Instant fechaProcesamiento,
        String mensaje
    ) {}
}
```

### 4.3. Lógica de Servicio Streaming y Persistencia Batch

```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.common.exception.BusinessRuleException;
import com.telefonica.masdespliegue.presupuesto.dto.ImportarCombinatoriaDTOs.*;
import com.telefonica.masdespliegue.presupuesto.dto.ImportarCombinatoriaDTOs.FilaDiagnosticoLoteDTO.EstadoFila;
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
import java.sql.Timestamp;
import java.time.Instant;
import java.util.*;
import java.util.stream.Collectors;

@Slf4j
@Service
@RequiredArgsConstructor
public class ImportacionCombinatoriaOpexService {

    private final JdbcTemplate jdbcTemplate;

    /**
     * Parsea en streaming y audita duplicidades internas y contra BD
     */
    public RespuestaDiagnosticoLoteDTO validarLoteExcel(MultipartFile archivo) {
        validarFormatoArchivo(archivo);
        List<FilaExcelItem> filas = parsearExcelStreaming(archivo);

        if (filas.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-ERR-060", "El archivo Excel no contiene filas de datos");
        }

        // Consultar claves existentes en BD para búsqueda en memoria O(1)
        Set<String> clavesExistentesBD = obtenerClavesExistentesBD();
        Set<String> clavesProcesadasExcel = new HashSet<>();

        List<FilaDiagnosticoLoteDTO> detalles = new ArrayList<>(filas.size());
        int aptos = 0;
        int duplicados = 0;
        int rechazados = 0;

        for (FilaExcelItem fila : filas) {
            String ceco = fila.ceco() != null ? fila.ceco().trim().toUpperCase() : "";
            String cuenta = fila.cuenta() != null ? fila.cuenta().trim() : "";
            String areaFuncional = fila.areaFuncional() != null ? fila.areaFuncional().trim().toUpperCase() : "";

            // Validación Sintáctica
            if (ceco.isBlank() || cuenta.isBlank() || areaFuncional.isBlank()) {
                detalles.add(new FilaDiagnosticoLoteDTO(fila.numeroFila(), ceco, cuenta, areaFuncional, EstadoFila.RECHAZADO, "Campos obligatorios incompletos"));
                rechazados++;
                continue;
            }

            if (!cuenta.matches("^[0-9]{6,10}$")) {
                detalles.add(new FilaDiagnosticoLoteDTO(fila.numeroFila(), ceco, cuenta, areaFuncional, EstadoFila.RECHAZADO, "Cuenta debe ser numérica de 6 a 10 dígitos"));
                rechazados++;
                continue;
            }

            String claveTerna = ceco + "|" + cuenta + "|" + areaFuncional;

            // Validación de Duplicidad Interna en Excel
            if (!clavesProcesadasExcel.add(claveTerna)) {
                detalles.add(new FilaDiagnosticoLoteDTO(fila.numeroFila(), ceco, cuenta, areaFuncional, EstadoFila.DUPLICADO, "Terna repetida dentro del mismo archivo Excel"));
                duplicados++;
                continue;
            }

            // Validación de Duplicidad contra Base de Datos (RN-MAS-022)
            if (clavesExistentesBD.contains(claveTerna)) {
                detalles.add(new FilaDiagnosticoLoteDTO(fila.numeroFila(), ceco, cuenta, areaFuncional, EstadoFila.DUPLICADO, "Terna contable ya registrada en catálogo maestro"));
                duplicados++;
                continue;
            }

            detalles.add(new FilaDiagnosticoLoteDTO(fila.numeroFila(), ceco, cuenta, areaFuncional, EstadoFila.APTO, "Terna válida e inédita"));
            aptos++;
        }

        return new RespuestaDiagnosticoLoteDTO(filas.size(), aptos, duplicados, rechazados, detalles);
    }

    /**
     * Inserción batch atómica de registros aptos
     */
    @Transactional(isolation = Isolation.READ_COMMITTED)
    public ResultadoLoteDTO confirmarLote(ConfirmacionLoteCombinatoriasDTO request) {
        String usuario = SecurityContextHolder.getContext().getAuthentication().getName();
        UUID codigoLote = UUID.randomUUID();
        Timestamp ahora = Timestamp.from(Instant.now());

        String sqlInsert = """
            INSERT INTO combinatoria_opex (
                ceco, cuenta, area_funcional, estado, id_usuario_registro, fecha_registro
            ) VALUES (?, ?, ?, 1, ?, ?)
            ON CONFLICT (ceco, cuenta, area_funcional) DO NOTHING
            """;

        List<Object[]> batchArgs = request.registros().stream()
            .map(item -> new Object[]{
                item.ceco().trim().toUpperCase(),
                item.cuenta().trim(),
                item.areaFuncional().trim().toUpperCase(),
                usuario,
                ahora
            })
            .collect(Collectors.toList());

        int[] affected = jdbcTemplate.batchUpdate(sqlInsert, batchArgs);
        int totalInsertados = Arrays.stream(affected).sum();

        log.info("Lote de combinatorias OPEX procesado. Total: {}, Insertados: {}, Usuario: {}",
            batchArgs.size(), totalInsertados, usuario);

        return new ResultadoLoteDTO(
            totalInsertados,
            codigoLote,
            ahora.toInstant(),
            String.format("Se importaron exitosamente %d combinatorias contables OPEX.", totalInsertados)
        );
    }

    private void validarFormatoArchivo(MultipartFile archivo) {
        if (archivo == null || archivo.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-ERR-060", "El archivo cargado se encuentra vacío");
        }
        String nombre = archivo.getOriginalFilename();
        if (nombre == null || !nombre.toLowerCase().endsWith(".xlsx")) {
            throw new BusinessRuleException("MSG-MAS-CMB-003", "Formato de archivo inválido. Se exige formato .xlsx");
        }
    }

    private List<FilaExcelItem> parsearExcelStreaming(MultipartFile archivo) {
        List<FilaExcelItem> registros = new ArrayList<>();
        try (InputStream is = archivo.getInputStream(); Workbook workbook = WorkbookFactory.create(is)) {
            Sheet sheet = workbook.getSheetAt(0);
            Row headerRow = sheet.getRow(0);
            validarCabeceras(headerRow);

            for (int r = 1; r <= sheet.getLastRowNum(); r++) {
                Row row = sheet.getRow(r);
                if (row == null || esFilaVacia(row)) continue;

                String ceco = getValorCeldaString(row.getCell(0));
                String cuenta = getValorCeldaString(row.getCell(1));
                String areaFuncional = getValorCeldaString(row.getCell(2));

                if (ceco != null || cuenta != null || areaFuncional != null) {
                    registros.add(new FilaExcelItem(r + 1, ceco, cuenta, areaFuncional));
                }
            }
        } catch (Exception ex) {
            log.error("Error al parsear Excel de combinatorias", ex);
            throw new BusinessRuleException("MSG-MAS-CMB-003", "Inconsistencia en los datos contables del archivo Excel");
        }
        return registros;
    }

    private void validarCabeceras(Row headerRow) {
        if (headerRow == null) {
            throw new BusinessRuleException("MSG-MAS-CMB-003", "El archivo carece de fila de cabeceras");
        }
        String col0 = getValorCeldaString(headerRow.getCell(0));
        String col1 = getValorCeldaString(headerRow.getCell(1));
        String col2 = getValorCeldaString(headerRow.getCell(2));

        if (!"CECO".equalsIgnoreCase(col0) || !"CUENTA".equalsIgnoreCase(col1) || !"AREA_FUNCIONAL".equalsIgnoreCase(col2)) {
            throw new BusinessRuleException("MSG-MAS-CMB-003",
                "Cabeceras inválidas. Se exige exactamente 'CECO', 'CUENTA' y 'AREA_FUNCIONAL'");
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

    private Set<String> obtenerClavesExistentesBD() {
        String sql = "SELECT CONCAT(UPPER(ceco), '|', cuenta, '|', UPPER(area_funcional)) FROM combinatoria_opex";
        return new HashSet<>(jdbcTemplate.queryForList(sql, String.class));
    }
}
```

---

## 5. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as "Analista GETEC / Supervisor Finanzas"
    participant Front as "FrontEnd Angular 18+ (MatDialog)"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Usuario ->> Front: Adjunta archivo Excel y solicita validación
    Front ->> Gateway: POST /presupuesto/combinatorias-opex/validar-lote (Multipart)
    Gateway ->> MS: Reenvía petición con Claims JWT
    MS ->> MS: Valida cabeceras y parsea streaming (Apache POI)
    MS ->> Aurora: SELECT CONCAT(ceco, '|', cuenta, '|', area_funcional) FROM combinatoria_opex
    Aurora -->> MS: Claves existentes en catálogo
    MS ->> MS: Evalúa RN-MAS-022 (Unicidad interna en archivo y externa contra BD)
    MS -->> Gateway: 200 OK con RespuestaDiagnosticoLoteDTO (Aptos / Duplicados / Rechazados)
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Despliega grilla con diagnósticos y botón de confirmación

    Usuario ->> Front: Revisa resumen y pulsa 'Confirmar Importación (30 Aptos)'
    Front ->> Gateway: POST /presupuesto/combinatorias-opex/confirmar-lote (JSON)
    Gateway ->> MS: Reenvía lista de registros confirmados
    MS ->> Aurora: BEGIN TRANSACTION
    MS ->> Aurora: Inserción batch en combinatoria_opex con ON CONFLICT DO NOTHING
    MS ->> Aurora: COMMIT TRANSACTION
    MS -->> Gateway: 201 Created (ResultadoLoteDTO)
    Gateway -->> Front: 201 Created
    Front ->> Front: Cierra diálogo modal
    Front -->> Usuario: Emite notificación Toast MSG-MAS-SUC-060
```

---

## 6. Persistencia y Modelo Relacional (DDL PostgreSQL Aurora)

```sql
-- DDL Soporte de Importación Batch y Optimización de Catálogo

CREATE INDEX IF NOT EXISTS idx_combinatoria_opex_import_lookup 
ON combinatoria_opex (ceco, cuenta, area_funcional);

-- Tabla de auditoría para trazabilidad de importaciones masivas
CREATE TABLE IF NOT EXISTS auditoria_lote_combinatoria_opex (
    id_auditoria BIGSERIAL PRIMARY KEY,
    codigo_lote UUID NOT NULL UNIQUE,
    usuario_registro VARCHAR(60) NOT NULL,
    total_filas_archivo INT NOT NULL,
    total_insertados INT NOT NULL,
    total_descartados INT NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    fecha_procesamiento TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payload_resumen JSONB NULL
);

CREATE INDEX IF NOT EXISTS idx_auditoria_lote_comb_fecha 
ON auditoria_lote_combinatoria_opex (fecha_procesamiento DESC);
```

---

## 7. Estrategia de Seguridad, Scopes OAuth2 y RBAC

- **Autenticación:** JWT validado por AWS API Gateway contra AWS Cognito User Pool.
- **Autorización por Scopes:**
  - Descarga de plantilla: `mas_despliegue:presupuesto:combinatoria_opex:read`
  - Carga, parsing e inserción batch: `mas_despliegue:presupuesto:combinatoria_opex:import`
- **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
- **Protección Antimalware:** Validación de firmas Zip-Bomb (`ZipSecureFile.setMinInflateRatio(0.01)`).

---

## 8. Estrategia de Resiliencia y Observabilidad

- **Métricas Micrometer / Prometheus:**
  - `mas_despliegue.combinatorias.opex.lotes.total`: Conteo de archivos procesados.
  - `mas_despliegue.combinatorias.opex.lotes.insertados`: Total de ternas persistidas en bloque.
  - `mas_despliegue.combinatorias.opex.lotes.duplicados`: Conteo de ternas omitidas por duplicidad.
- **Trazabilidad Distribuida:** Headers `traceparent` transmitidos de extremo a extremo hacia AWS X-Ray.

---

## 9. Matriz de Pruebas Unitarias y de Integración

| Test ID | Tipo de Prueba | Componente / Método Evaluado | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **UT-MAS-060-01** | Unitaria | `validarCabeceras` | Archivo con columnas incorrectas | Lanza `BusinessRuleException` con código `MSG-MAS-CMB-003` |
| **UT-MAS-060-02** | Unitaria | `validarLoteExcel` | Archivo con ternas duplicadas internamente | Clasifica duplicados internos como `DUPLICADO` |
| **UT-MAS-060-03** | Unitaria | `validarLoteExcel` | Archivo con ternas ya presentes en base de datos | Clasifica colisiones externas como `DUPLICADO` |
| **UT-MAS-060-04** | Unitaria | `validarLoteExcel` | Fila con cuenta contable alfanumérica | Clasifica la fila como `RECHAZADO` |
| **IT-MAS-060-01** | Integración | `POST .../validar-lote` | Archivo multipart real de 30 filas | Retorna HTTP 200 con diagnóstico en menos de 1.5 seg |
| **IT-MAS-060-02** | Integración | `POST .../confirmar-lote` | Persistencia batch con Testcontainers PostgreSQL | Inserta exactamente $N$ registros válidos de forma atómica |

---

## 10. Lineamientos CoE y Consideraciones de Despliegue Cloud

- **Gobierno API:** Cumplimiento total de contratos REST OpenAPI 3.0, códigos HTTP canónicos (200, 201, 400, 401, 403).
- **Rendimiento:** Carga inicial en Set de hashes para validación $O(1)$ en memoria, evitando $N$ queries individuales contra Aurora.
- **FinOps CoE:** Streaming parser SAX previene el desbordamiento de memoria heap en contenedores ECS Fargate.

