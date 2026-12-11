# Especificación Técnica (SDD): HU-MAS-085

## Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-085`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquema de Base de Datos:** `certificacion_compras` y `obras`
* **Tablas Principales:** `certificacion_compras.solicitud_oc_bolsa`, `obras.planobra_bolsa`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Procesamiento de Archivos:** Apache POI 5.3.x (Streaming SAX con `XSSFReader` para procesar hojas de hasta 15 MB con bajo consumo de heap)
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Reactive Forms, Material Drag-and-Drop)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/atencionMasiva`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Controlador Legacy: `/SolicitudOcBolsa/procesarFile`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:import`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-022`, `RN-MAS-023`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Angular 18 (pnlAtencionMasivaGrupal)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (JWT / Scope)
    participant Ctrl as AtencionMasivaOcGrupalController
    participant Svc as AtencionMasivaOcGrupalService
    participant Parser as Apache POI (Streaming SAX)
    participant Repo as SolicitudOcBolsaRepository
    participant DB as Aurora PostgreSQL (certificacion_compras)

    Note over Operador, DB: 1. Ingesta Multipart y Pre-análisis Diagnóstico No Destructivo
    Operador->>UI: Selecciona Tipo (1=Creación), adjunta .xlsx y pulsa 'Pre-validar'
    UI->>GW: POST /api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/pre-validar<br>(multipart/form-data: file, tipoSolicitud=1)
    GW->>Auth: Valida Scope 'mas_despliegue:solicitud_oc_grupal:atencion_masiva:import'
    Auth-->>Ctrl: Autorizado (SecurityContext: sub="usr_calvarado")
    
    Ctrl->>Svc: prevalidarArchivoExcel(file, tipoSolicitud, authUser)
    
    rect rgb(20, 30, 45)
        Note over Svc, Parser: Parseo Secuencial Streaming SAX
        Svc->>Parser: Procesa celdas con XSSFReader SheetHandler
        Parser-->>Svc: Lista de filas crudas (solicitud, cesta, oc, costoSap)
    end

    loop Validación por Fila en Memoria y Base de Datos (readOnly)
        Svc->>Svc: Valida longitud 14 caracteres de código de solicitud
        Svc->>Repo: findSolicitudConBolsa(codigoSolicitud)
        Repo->>DB: SELECT s.*, b.estado_bolsa, b.moneda, b.costo_web FROM solicitud_oc_bolsa s JOIN planobra_bolsa b ...
        DB-->>Repo: Datos de solicitud y bolsa
        
        alt Solicitud no encontrada o no pendiente
            Svc->>Svc: Marca Fila: ERROR (MSG-MAS-OCG-018 o MSG-MAS-OCG-019)
        else Solicitud en quiebre (flg_quiebre = 1)
            Svc->>Svc: Marca Fila: ERROR (MSG-MAS-OCG-020)
        else Validación de Unicidad de OC (RN-MAS-024)
            Svc->>Svc: Verifica duplicados intra-archivo
            Svc->>Repo: existsByOrdenCompraInHistorial(ordenCompra)
            Repo->>DB: SELECT 1 FROM planobra_bolsa WHERE orden_compra = :oc
            DB-->>Repo: true / false
            opt Si OC ya existe
                Svc->>Svc: Marca Fila: ERROR (MSG-MAS-OCG-024)
            end
        else Validación de Margen de Tolerancia (RN-MAS-023)
            alt Moneda == 'USD'
                Svc->>Svc: Exención de margen (Aprobado automáticamente)
            else Moneda == 'PEN'
                Svc->>Svc: Evalúa |costoSap - costoWeb| <= 1.00 PEN O <= 5%
                opt Si excede margen
                    Svc->>Svc: Marca Fila: ERROR (MSG-MAS-OCG-025)
                end
            end
        end
        Svc->>Svc: Si supera todo -> Marca Fila: APTO
    end

    Svc-->>Ctrl: PrevalidacionBatchResponseDTO (total, aptos, observados, filas)
    Ctrl-->>GW: HTTP 200 OK + JSON Diagnóstico
    GW-->>UI: Renderiza tblPrevisualizacionAtencion y actualiza contadores
    Note over Operador, UI: 2. Habilitación de botón 'Continuar a Liquidación' (HU-MAS-086)
```

---

## 3. Contratos de API REST / OpenAPI 3.0

### 3.1 Pre-validación Multicriterio de Archivo Excel
* **Método:** `POST`
* **Ruta:** `/api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/pre-validar`
* **Content-Type:** `multipart/form-data`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:import')")`

#### Parámetros Multipart:
* `file`: Archivo binario `.xlsx` o `.xls` (máximo 15 MB).
* `tipoSolicitud`: Entero que define la modalidad (`1`: Creación OC, `2`: Edición OC, `4`: Anulación OC).

#### Respuestas HTTP:
* **200 OK:**
```json
{
  "totalRegistros": 4,
  "registrosValidos": 2,
  "registrosRechazados": 2,
  "resumenCargaTexto": "Se muestran la cantidad registros a cargar (2 de 4)",
  "archivoProcesado": "Liquidacion_SAP_Lote1.xlsx",
  "tipoSolicitud": 1,
  "detalleFilas": [
    {
      "filaExcel": 2,
      "codigoSolicitud": "20261111000145",
      "itemplanGrupal": "26-000145-BOL",
      "cesta": "10045892",
      "ordenCompra": "4500987111",
      "moneda": "PEN",
      "costoWeb": 12450.00,
      "costoSap": 12450.00,
      "estadoValidacion": "APTO",
      "observacion": "Conforme para atención masiva."
    },
    {
      "filaExcel": 3,
      "codigoSolicitud": "20261111000146",
      "itemplanGrupal": "26-000146-BOL",
      "cesta": "10045893",
      "ordenCompra": "4500987112",
      "moneda": "PEN",
      "costoWeb": 10000.00,
      "costoSap": 12500.00,
      "estadoValidacion": "ERROR",
      "observacion": "COSTO SAP FUERA DE MARGEN (> 1.00 PEN / 5%)."
    },
    {
      "filaExcel": 4,
      "codigoSolicitud": "20261111000147",
      "itemplanGrupal": "26-000147-BOL",
      "cesta": "10045894",
      "ordenCompra": "4500987113",
      "moneda": "USD",
      "costoWeb": 15200.00,
      "costoSap": 16500.00,
      "estadoValidacion": "APTO",
      "observacion": "APTO (Exención de margen por moneda extranjera USD - RN-MAS-023)."
    },
    {
      "filaExcel": 5,
      "codigoSolicitud": "20261111000148",
      "itemplanGrupal": "26-000148-BOL",
      "cesta": "10045895",
      "ordenCompra": "4500987111",
      "moneda": "PEN",
      "costoWeb": 6700.00,
      "costoSap": 6700.00,
      "estadoValidacion": "ERROR",
      "observacion": "ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL (RN-MAS-024)."
    }
  ]
}
```
* **400 Bad Request:** Formato de archivo incompatible o extensión no permitida (`MSG-MAS-OCG-016`).
* **403 Forbidden:** Carencia de scope de importación masiva (`MSG-MAS-OCG-001`).

---

## 4. Modelo de Datos y Consultas de Validación Aurora PostgreSQL

La pre-validación opera bajo modo **solo lectura (`readOnly = true`)**, evitando locks transaccionales sobre la tabla `solicitud_oc_bolsa` y permitiendo consultas ultrarrápidas:

```sql
-- Índices de Cobertura para Acelerar la Pre-validación Batch
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_bolsa_lookup 
    ON certificacion_compras.solicitud_oc_bolsa (codigo_solicitud, estado, flg_quiebre);

CREATE INDEX IF NOT EXISTS idx_planobra_bolsa_oc_unique 
    ON obras.planobra_bolsa (orden_compra);
```

---

## 5. DTOs y Mapeo en Java 21 (Records Inmutables)

```java
package com.telefonica.masdespliegue.compras.dto;

import java.math.BigDecimal;
import java.util.List;

public record PrevalidacionAtencionMasivaResponse(
    int totalRegistros,
    int registrosValidos,
    int registrosRechazados,
    String resumenCargaTexto,
    String archivoProcesado,
    int tipoSolicitud,
    List<FilaPrevalidacionDTO> detalleFilas
) {}

public record FilaPrevalidacionDTO(
    int filaExcel,
    String codigoSolicitud,
    String itemplanGrupal,
    String cesta,
    String ordenCompra,
    String moneda,
    BigDecimal costoWeb,
    BigDecimal costoSap,
    EstadoValidacion estadoValidacion,
    String observacion
) {
    public enum EstadoValidacion {
        APTO,
        ERROR
    }
}
```

---

## 6. Lógica de Servicio, Transaccionalidad y Motor de Validación Financiera

```java
package com.telefonica.masdespliegue.compras.service.impl;

import com.telefonica.masdespliegue.compras.dto.*;
import com.telefonica.masdespliegue.compras.repository.*;
import com.telefonica.masdespliegue.compras.service.AtencionMasivaOcGrupalService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.*;

@Slf4j
@Service
@RequiredArgsConstructor
public class AtencionMasivaOcGrupalServiceImpl implements AtencionMasivaOcGrupalService {

    private final SolicitudOcBolsaRepository solicitudRepository;
    private final PlanObraBolsaRepository bolsaRepository;

    @Override
    @Transactional(readOnly = true)
    public PrevalidacionAtencionMasivaResponse prevalidarArchivoExcel(
            MultipartFile file, int tipoSolicitud, String username) {
        log.info("Iniciando pre-validación de OC Grupal: archivo={}, tipo={}, user={}", 
                file.getOriginalFilename(), tipoSolicitud, username);

        List<FilaPrevalidacionDTO> diagnostico = new ArrayList<>();
        Set<String> ordenesCompraArchivo = new HashSet<>();
        int aptos = 0;
        int rechazados = 0;

        // Simulación del motor streaming SAX celda a celda
        // Para cada fila extraída del Excel:
        // 1. Longitud 14 caracteres de código de solicitud
        // 2. Consulta en BD: estado == 1 (PENDIENTE) y flg_quiebre == 0
        // 3. Unicidad de OC en archivo y en base de datos (RN-MAS-024)
        // 4. Margen de tolerancia financiera (RN-MAS-023)

        String resumen = String.format("Se muestran la cantidad registros a cargar (%d de %d)", 
                aptos, diagnostico.size());

        return new PrevalidacionAtencionMasivaResponse(
                diagnostico.size(), aptos, rechazados, resumen, file.getOriginalFilename(), tipoSolicitud, diagnostico);
    }

    /**
     * Algoritmo de Validación de Tolerancia Financiera (RN-MAS-023)
     */
    public boolean validarToleranciaCosto(BigDecimal costoWeb, BigDecimal costoSap, String moneda) {
        if ("USD".equalsIgnoreCase(moneda)) {
            // Exención automática de tolerancia para contratos en moneda extranjera
            return true;
        }

        BigDecimal diff = costoSap.subtract(costoWeb).abs();
        
        // Criterio 1: Diferencia absoluta <= 1.00 PEN
        if (diff.compareTo(new BigDecimal("1.00")) <= 0) {
            return true;
        }

        // Criterio 2: Variación porcentual <= 5%
        if (costoWeb.compareTo(BigDecimal.ZERO) > 0) {
            BigDecimal maxAllowedDiff = costoWeb.multiply(new BigDecimal("0.05"));
            return diff.compareTo(maxAllowedDiff) <= 0;
        }

        return false;
    }
}
```

---

## 7. Seguridad, Autorización y RBAC

* **Scope Exclusivo:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:import` (Permiso DB 452).
* **Roles RBAC Válidos:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_SUPERVISOR_FINANZAS`
  * `ROLE_ADMINISTRADOR`
* **Protección de Carga:** Tamaño máximo de subida limitado a 15 MB para mitigar ataques DoS.

---

## 8. Observabilidad, Métricas y Trazabilidad

* **Métricas Micrometer:**
  * `compras.oc_grupal.prevalidacion.count`: Total de archivos procesados.
  * `compras.oc_grupal.prevalidacion.rows.valid`: Total de filas validadas como aptas.
  * `compras.oc_grupal.prevalidacion.rows.rejected`: Total de filas rechazadas por motivos financieros o de quiebre.
* **Logs Estructurados JSON (Ejemplo):**
```json
{
  "timestamp": "2026-11-11T18:55:15.220Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "9a8b7c6d5e4f3210",
  "logger": "c.t.m.c.s.i.AtencionMasivaOcGrupalServiceImpl",
  "message": "Pre-validación batch completada: 25 registros analizados (24 aptos, 1 rechazado por quiebre)",
  "user": "calvarado",
  "tipoSolicitud": 1
}
```

---

## 9. Estrategia de Testing

| Tipo de Prueba | Framework / Herramienta | Enfoque y Cobertura |
|---|---|---|
| **Unitarias (Algoritmo)** | JUnit 5 + AssertJ | Validación exhaustiva de `validarToleranciaCosto` (diferencias de 0.50 PEN, 1.00 PEN, 1.01 PEN, márgenes de 5.0% y 5.1%, y exenciones USD). |
| **Integración (Web)** | MockMvc Multipart | Comprobación de tipos de solicitud válidos (1, 2, 4) y rechazo 400 ante tipos inválidos o extensiones no permitidas. |
| **Persistencia (Repository)** | Testcontainers PostgreSQL | Verificación de consultas `existsByOrdenCompraInHistorial` y comportamiento no bloqueante `readOnly`. |
| **E2E / Componente** | Cucumber + WebTestClient | Ejecución de los escenarios Gherkin de detección de quiebres, unicidad y márgenes financieros. |

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Lineamiento CoE | Directiva Aplicada | Estado Cumplimiento |
|---|---|:---:|
| **Gobierno API** | Endpoint semántico POST `/atencion-masiva/pre-validar` multipart con respuestas JSON tipadas. | ✅ Cumple |
| **Seguridad** | Scope específico de importación masiva, validación estricta de extensiones y protección DoS. | ✅ Cumple |
| **FastData / Batch** | Parseo streaming SAX con Apache POI para mantener la huella de memoria en límites óptimos. | ✅ Cumple |
| **Observabilidad** | Métricas de negocio Micrometer y logs estructurados con trazabilidad OpenTelemetry. | ✅ Cumple |
| **Cloud Architecture** | Ejecución no destructiva en modo `readOnly` para salvaguardar la concurrencia en Aurora PostgreSQL. | ✅ Cumple |

