---
id: HU-MAS-056
title: "Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel"
epic: "Más Despliegue / Módulo Administrativo (Certificación y Compras CAPEX)"
domain: mas_despliegue
bounded_context: administrativo
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-053"
  - "HU-MAS-054"
successor_stories:
  - "HU-MAS-010"
applicable_business_rules:
  - "RN-MAS-006"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcEdi"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_edicion_masivo"
target_architecture:
  frontend: "Angular 18+ (File Uploader / Adendas Preview Grid / MatTable / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming / JdbcTemplate Batch)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-056 -- Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `administrativo`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Ruta Legacy:** `/upMasiCreOcEdi` (Permiso DB: `307`) $\longrightarrow$ `/cf_certificacion/C_creacion_solicitud_edicion_masivo`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente batch para la **carga, auditoría y generación masiva de solicitudes de Edición de Orden de Compra (Adendas contractuales)** de inversión de capital (**CAPEX**) en Más Despliegue mediante archivos de hoja de cálculo Excel (`.xlsx`). Provee a los gestores de red móvil una herramienta robusta para regularizar ante SAP ERP y GETEC las variaciones presupuestales surgidas durante la liquidación de obras en campo:
1. **Plantilla Estructurada de Adendas:** Proporciona un formato oficial con dos columnas: `Itemplan` y `Costo Solicitud`.
2. **Auditoría Diferencial en Previsualización:** Valida que las obras se encuentren en estados terminales (`PRE-LIQUIDADO` o `TERMINADO`), que cuenten con una orden de compra inicial previa y que el nuevo costo solicitado difiera del monto original (`Monto Liquidado != Monto Creación OC`, conforme a `RN-MAS-006`).
3. **Cálculo de Variación y Control de Saldo PEP (`RN-MAS-022`):** Computa en caliente la diferencia diferencial ($\Delta = \text{Costo Solicitud} - \text{Costo Original OC}$) y audita que el incremento cuente con saldo disponible en `sap_detalle` (PEP 1 y PEP 2).
4. **Persistencia Transaccional de Adendas:** Registra las solicitudes confirmadas en la entidad `solicitud_orden_compra` con `tipo_solicitud = 2` (Edición) en estado `PENDIENTE` (`estado = 1`), asociándolas a su Itemplan en `itemplan_x_solicitud_oc`.
5. **Habilitación para Certificación Downstream (`RN-MAS-008`):** La atención oportuna de estas adendas en SAP permite que el monto de la OC contractual se iguale al valor liquidado, levantando el bloqueo para la firma secuencial de actas de certificación.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel (`ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`).
* **Quiero:** Cargar un archivo Excel con Itemplans y sus nuevos costos liquidados, auditar en una grilla de previsualización las diferencias presupuestales y confirmar la generación masiva de solicitudes de adenda de edición de OC.
* **Para:** Regularizar en lote los sobrecostos autorizados de obras liquidadas ante GETEC y SAP ERP sin tramitar adendas una por una, asegurando la concordancia contractual antes de la certificación.

### 1.3 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2 / OIDC:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:edicion_masiva:write`
  * **Claims Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-MAS-056 @administrativo @solicitudes_oc @edicion_masiva @smoke @happy_path
Característica: Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel

  Antecedentes:
    Dado que el usuario autenticado posee el rol "ROLE_GESTOR_MOVIL"
    Y cuenta con el scope activo "mas_despliegue:solicitud_oc_capex:edicion_masiva:write"
    Y se encuentra en la sub-consola "/solicitudes-oc-capex/edicion-masiva"

  @happy_path
  Escenario: Carga, validación diferencial y persistencia masiva exitosa de adendas de edición de OC
    Dado que el usuario carga el archivo "adendas_capex_lote_01.xlsx" con 5 Itemplans liquidados con variación de costo
    Y cada obra cuenta con OC inicial previa atendida y el incremento solicitado está cubierto por saldo en PEP 1 y PEP 2
    Cuando presiona el botón "btnProcesarArchivoEdicion"
    Entonces el backend procesa el archivo y despliega 5 filas en "tblPrevisualizacionEdicionOc" con badge verde "APTO"
    Y calcula la columna "Diferencia (S/)" exhibiendo la variación incremental neta de cada obra
    Y el resumen "lblResumenLoteEdicion" indica: "Total: 5 | Aptos: 5 | Rechazados: 0"
    Cuando el gestor pulsa "btnConfirmarGeneracionEdicion" y confirma en el modal "mdlConfirmacionEdicion"
    Entonces el backend persiste 5 solicitudes en "solicitud_orden_compra" con tipo_solicitud = 2 (Edición) en estado "PENDIENTE"
    Y emite el mensaje oficial de éxito "MSG-MAS-SUC-056": "Se generaron exitosamente 5 solicitudes de adenda de edición de OC en estado PENDIENTE."
    Y la vista resetea el formulario quedando lista para un nuevo lote

  @negative @business_rule @no_variation
  Escenario: Detección y rechazo de obras sin variación económica respecto a la OC original
    Dado que una fila del archivo Excel contiene un "Costo Solicitud" idéntico al monto original de creación de la OC
    Cuando el sistema evalúa la regla "RN-MAS-006"
    Entonces clasifica la fila con badge rojo "NO APTO" y diagnóstico "Sin variación de costo: no requiere adenda de edición"
    Y no permite la persistencia de dicha fila dentro del lote aprobado

  @negative @budget @budget_exceeded
  Escenario: Bloqueo de adenda por insuficiencia de saldo presupuestal en elemento PEP
    Dado que una obra liquidada solicita un incremento de S/ 12,000.00 pero el saldo disponible en su elemento PEP 1 es de solo S/ 5,000.00
    Cuando el sistema audita la disponibilidad presupuestal según la regla "RN-MAS-022"
    Entonces clasifica la obra con badge "NO APTO" y diagnóstico "Saldo insuficiente en PEP 1 para cubrir incremento"
    Y emite la alerta oficial "MSG-MAS-PEP-004"

  @alternative @download_template
  Escenario: Descarga de plantilla oficial estructurada de edición
    Dado que el gestor hace clic en "btnDescargarPlantillaEdicion"
    Cuando se despacha la petición al microservicio
    Entonces se descarga el archivo "plantilla_edicion_oc_capex.xlsx" conteniendo las dos columnas: "Itemplan" y "Costo Solicitud"
```

---

## 3. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Solo se admiten obras en estados avanzados (`PRE-LIQUIDADO` o `TERMINADO`) donde el nuevo costo solicitado difiera del costo inicial de la orden de compra (`Monto Liquidado != Monto Creación OC`).
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Toda adenda generada debe imputarse a proyectos de inversión CAPEX vinculados a sus respectivos grafos `PEP 1` y `PEP 2` con producto estándar `5000045046`.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1 / PEP 2):** La diferencia positiva de costo ($\Delta > 0$) no debe sobrepasar el saldo disponible del elemento PEP en SAP ERP (`sap_detalle`). Si falta saldo, la adenda es rechazada o marcada para trámite de quiebre presupuestal.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Estado de Solicitud):** Cada adenda procesada se persiste en `solicitud_orden_compra` con `tipo_solicitud = 2` en estado inicial `PENDIENTE` (`estado = 1`), quedando unívocamente vinculada al Itemplan.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda solicitud creada registra usuario de sesión y timestamp exacto, generando trazabilidad histórica en `auditoria_solicitud_oc`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Exige sesión activa y posesión del scope `mas_despliegue:solicitud_oc_capex:edicion_masiva:write`.

---

## 4. Arquitectura y Especificación Técnica Resumida

### 4.1 Endpoints y Contratos REST

* **`GET /api/v1/mas-despliegue/solicitudes-oc-capex/edicion-masiva/plantilla`:**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:edicion_masiva:write')")`
  * **Produce:** Binario `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (`plantilla_edicion_oc_capex.xlsx`).
* **`POST /api/v1/mas-despliegue/solicitudes-oc-capex/edicion-masiva/validar`:**
  * **Consumes:** `multipart/form-data` (`file`: archivo Excel con columnas `Itemplan` y `Costo Solicitud`).
  * **Respuesta 200 OK:**
    ```json
    {
      "totalRegistros": 5,
      "totalAptos": 5,
      "totalRechazados": 0,
      "incrementoTotalApto": 22450.00,
      "items": [
        {
          "itemplan": "26-0001234567",
          "costoOriginalOc": 15000.00,
          "costoSolicitado": 19500.00,
          "diferencia": 4500.00,
          "pep1": "P-2026-01-9988",
          "pep2": "P-2026-01-9988-01",
          "estadoPlan": "PRE-LIQUIDADO",
          "esApto": true,
          "diagnostico": "Apto para adenda de edición"
        }
      ]
    }
    ```
* **`POST /api/v1/mas-despliegue/solicitudes-oc-capex/edicion-masiva/confirmar`:**
  * **Consumes:** `application/json` (`adendas`: array de objetos con `itemplan` y `costoSolicitado`).
  * **Respuesta 201 Created:**
    ```json
    {
      "codigoMensaje": "MSG-MAS-SUC-056",
      "mensaje": "Se generaron exitosamente 5 solicitudes de adenda de edición de OC en estado PENDIENTE.",
      "totalGenerados": 5,
      "solicitudesIds": [20101, 20102, 20103]
    }
    ```

### 4.2 Modelo de Datos y Persistencia
* **Tablas Afectadas:** `solicitud_orden_compra`, `itemplan_x_solicitud_oc`, `auditoria_solicitud_oc`.
* **Transacción:** `@Transactional(isolation = Isolation.READ_COMMITTED)` mediante `JdbcTemplate.batchUpdate` insertando en `solicitud_orden_compra` con `tipo_solicitud = 2` (Edición), `estado = 1` (PENDIENTE), `config_id_producto = 5000045046` y `costo_sap = :costoSolicitado`.

### 4.3 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil / Integratel
    participant UI as Angular 18 (EdicionMasivaOcComponent)
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as SolicitudOcEdicionMasivaController
    participant Parser as ExcelStreamingParserService (POI)
    participant Service as SolicitudOcEdicionService
    participant DB as Aurora PostgreSQL (Writer)

    Gestor->>UI: 1. Adjunta archivo Excel de adendas y pulsa "btnProcesarArchivoEdicion"
    UI->>APIGW: 2. POST /edicion-masiva/validar (FormData: file)
    APIGW->>APIGW: 3. Valida Bearer JWT y Scope edicion_masiva:write
    APIGW->>Ctrl: 4. Despacha MultipartFile
    Ctrl->>Parser: 5. parseAndValidateAdendas(file)
    Parser->>DB: 6. Consultar costo OC previa, estado y saldos PEP de Itemplans
    DB-->>Parser: 7. Dataset de costos históricos y saldos
    Parser-->>Ctrl: 8. PrevisualizacionEdicionBatchDto (Diferencias calculadas)
    Ctrl-->>APIGW: 9. HTTP 200 OK
    APIGW-->>UI: 10. Despliega grilla tblPrevisualizacionEdicionOc y resumen
    Gestor->>UI: 11. Pulsa "Confirmar Generación"
    UI->>UI: 12. Modal de confirmación (MSG-MAS-CNF-056)
    Gestor->>UI: 13. Acepta confirmación
    UI->>APIGW: 14. POST /edicion-masiva/confirmar (JSON: adendas aptas)
    APIGW->>Ctrl: 15. Despacha lista confirmada
    Ctrl->>Service: 16. generarAdendasBatch(adendasAptas, username)
    activate Service
    Service->>DB: 17. BEGIN TRANSACTION (READ_COMMITTED)
    Service->>DB: 18. batchUpdate INSERT INTO solicitud_orden_compra (tipo=2, estado=1, costo_sap=nuevo)
    Service->>DB: 19. batchUpdate INSERT INTO itemplan_x_solicitud_oc
    Service->>DB: 20. INSERT INTO auditoria_solicitud_oc
    Service->>DB: 21. COMMIT TRANSACTION
    deactivate Service
    Service-->>Ctrl: 22. GeneracionMasivaResponseDto (MSG-MAS-SUC-056)
    Ctrl-->>APIGW: 23. HTTP 201 Created
    APIGW-->>UI: 24. Confirmación exitosa JSON
    UI->>UI: 25. Limpia cargador y resetea grilla
    UI->>Gestor: 26. Notificación Toast verde oficial
```

---

## 5. Matriz de Trazabilidad y Riesgos

### 5.1 Matriz de Trazabilidad
| Requerimiento Funcional | Regla de Negocio | Componente UI / Frontend | Servicio / Backend | Endpoint REST | Criterio de Aceptación |
|---|---|---|---|---|---|
| Descarga de Plantilla 2 Cols | Catálogo Canónico | `btnDescargarPlantillaEdicion` | `PlantillaService` | `GET /plantilla` | Escenario 4 (Descarga plantilla) |
| Validación de Variación Costo | `RN-MAS-006` | `tblPrevisualizacionEdicionOc` | `ExcelStreamingParserService` | `POST /validar` | Escenario 1 y 2 (Validación) |
| Control Presupuestal PEP | `RN-MAS-022` | `bdgEstadoValidacionAdenda` | `SolicitudOcEdicionService` | `POST /validar` | Escenario 3 (Saldo PEP) |
| Persistencia Adenda Tipo 2 | `RN-MAS-010`, `RN-MAS-024` | `btnConfirmarGeneracionEdicion` | `SolicitudOcEdicionService` | `POST /confirmar` | Escenario 1 (Persistencia) |
| Descarte de Lote | N/A | `btnDescartarLoteEdicion` | Frontend Store | N/A | Escenario 4 (Descarte) |

### 5.2 Gestión de Riesgos y Mitigación
* **Riesgo 1: Intentos de registrar adendas sobre obras sin orden de compra inicial aprobada en SAP.**  
  *Mitigación:* La consulta inicial verifica que exista una orden de compra previa en estado atendido; si no existe, la obra es rechazada de inmediato en el diagnóstico.
* **Riesgo 2: Errores de redondeo o formato en la columna `Costo Solicitud`.**  
  *Mitigación:* Se implementa formateo estricto a `BigDecimal` con escala a dos decimales y redondeo `HALF_UP` tanto en el parser frontend como en el backend.

