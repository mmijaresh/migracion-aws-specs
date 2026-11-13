---
id: HU-MAS-055
title: "Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel"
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
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiOcCre"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_creacion_masivo"
target_architecture:
  frontend: "Angular 18+ (File Uploader / Batch Preview Grid / MatTable / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming / JdbcTemplate Batch)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-055 -- Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `administrativo`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Ruta Legacy:** `/upMasiOcCre` (Permiso DB: `307`) $\longrightarrow$ `/cf_certificacion/C_creacion_solicitud_creacion_masivo`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente operativo y transaccional para la **carga, validación y generación masiva de solicitudes de creación de Orden de Compra (OC)** de inversión de capital (**CAPEX**) en Más Despliegue mediante archivos de hoja de cálculo Excel (`.xlsx`). Permite a los gestores de red móvil tramitar en bloque cientos de Itemplans que han completado la aprobación de su cotización de mano de obra:
1. **Descarga de Plantilla Oficial:** Genera la plantilla estándar `.xlsx` con una única columna requerida: `Itemplan`.
2. **Auditoría y Validación en Previsualización:** Procesa el archivo con Apache POI Streaming evaluando fila por fila:
   * Estado de la obra en `PDT. OC` (`idEstadoPlan = 24`) conforme a `RN-MAS-001`.
   * Existencia de cotización de mano de obra aprobada con costo mayor a cero.
   * Ausencia de solicitudes de compra previas en estado pendiente para el mismo Itemplan (`RN-MAS-024`).
   * Cobertura presupuestal concurrente en los elementos `PEP 1` y `PEP 2` asociados (`RN-MAS-022`).
3. **Persistencia Transaccional Selectiva:** Permite confirmar la generación exclusivamente para las obras que obtuvieron diagnóstico `APTO`, persistiendo las órdenes en la entidad `solicitud_orden_compra` en estado `PENDIENTE` (`estado = 1`, `tipo_solicitud = 1`) con producto estándar de telecomunicaciones `5000045046` (`config_id_producto_capex`).
4. **Alimentación Downstream a GETEC:** Las solicitudes generadas quedan encoladas de inmediato para su atención financiera en la bandeja de gestión de compras CAPEX ([`HU-MAS-010`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md)).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel (`ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`).
* **Quiero:** Cargar un archivo Excel con un listado de Itemplans, auditar en una grilla de previsualización la aptitud y disponibilidad presupuestal de cada obra y confirmar la generación masiva de sus solicitudes de creación de OC.
* **Para:** Canalizar de forma simultánea decenas de requerimientos contractuales hacia GETEC y SAP ERP, garantizando el cumplimiento de las reglas financieras y acelerando el despliegue en campo.

### 1.3 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2 / OIDC:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:creacion_masiva:write`
  * **Claims Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-MAS-055 @administrativo @solicitudes_oc @creacion_masiva @smoke @happy_path
Característica: Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel

  Antecedentes:
    Dado que el usuario autenticado posee el rol "ROLE_GESTOR_MOVIL"
    Y cuenta con el scope activo "mas_despliegue:solicitud_oc_capex:creacion_masiva:write"
    Y se encuentra en la sub-consola "/solicitudes-oc-capex/creacion-masiva"

  @happy_path
  Escenario: Carga, validación conforme y persistencia masiva exitosa de solicitudes de creación de OC
    Dado que el usuario selecciona el archivo "creacion_oc_lote_marzo.xlsx" con 15 Itemplans válidos en estado "PDT. OC"
    Y cada obra cuenta con cotización de MO aprobada y cobertura de saldo en grafos PEP 1 y PEP 2
    Cuando presiona el botón "btnProcesarArchivoCreacion"
    Entonces el backend valida las 15 obras y despliega la grilla "tblPrevisualizacionCreacionOc" con 15 filas en estado "APTO"
    Y el resumen "lblResumenLoteCreacion" refleja: "Total: 15 | Aptos: 15 | Rechazados: 0"
    Cuando el gestor hace clic en "btnConfirmarGeneracionCreacion" y confirma el diálogo "mdlConfirmacionCreacion"
    Entonces el backend persiste 15 registros en "solicitud_orden_compra" con estado = 1 (PENDIENTE), tipo_solicitud = 1 y producto "5000045046"
    Y vincula unívocamente cada solicitud en "itemplan_x_solicitud_oc"
    Y retorna el código HTTP 201 Created con el mensaje oficial "MSG-MAS-SUC-055": "Se generaron exitosamente 15 solicitudes de creación de OC en estado PENDIENTE."
    Y la vista resetea el archivo procesado mostrando el toast de éxito

  @negative @validation
  Escenario: Detección y clasificación de obras no aptas por estado o falta de cotización
    Dado que el archivo cargado contiene 8 Itemplans, de los cuales 6 están en "PDT. OC" y 2 están en estado "REGISTRADO" (sin cotización aprobada)
    Cuando el gestor procesa el archivo
    Entonces la grilla previsualiza 6 filas con badge verde "APTO" y 2 filas con badge rojo "NO APTO" con diagnóstico "Estado inválido: se requiere PDT. OC"
    Y el resumen indica: "Aptos: 6 | Rechazados: 2"
    Y el botón "btnConfirmarGeneracionCreacion" permite confirmar la persistencia exclusivamente para las 6 obras aptas

  @negative @budget_exceeded
  Escenario: Bloqueo de creación por insuficiencia de saldo presupuestal en elemento PEP
    Dado que el costo acumulado de los Itemplans evaluados excede el saldo disponible en el elemento PEP 1 asociado en SAP ERP
    Cuando el motor de validación presupuestal evalúa la regla "RN-MAS-022"
    Entonces clasifica las filas excedentes con badge "NO APTO" y diagnóstico "Saldo presupuestal insuficiente en elemento PEP"
    Y emite la alerta oficial "MSG-MAS-PEP-003" impidiendo la generación de dichas órdenes

  @alternative @download_template
  Escenario: Descarga interactiva de la plantilla estructurada oficial
    Dado que el gestor hace clic en el botón "btnDescargarPlantillaCreacion"
    Cuando se despacha la petición al endpoint de plantilla
    Entonces el navegador descarga el archivo "plantilla_creacion_oc_capex.xlsx" conteniendo el encabezado oficial "Itemplan"
```

---

## 3. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Condición de Itemplans para Emisión Masiva de OC):** Solo pueden procesarse aquellos Itemplans que cuenten con su cotización técnica y económica de mano de obra formalmente aprobada y se encuentren en estado `PDT. OC` (`idEstadoPlan = 24`).
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Toda solicitud generada debe imputarse a proyectos de inversión CAPEX vinculados a elementos `PEP 1` y `PEP 2` con producto estándar de telecomunicaciones `5000045046` (`config_id_producto_capex`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1 / PEP 2):** Valida concurrentemente que la suma acumulada de los costos cotizados de las obras no supere el saldo disponible en los elementos PEP asociados en SAP ERP (`sap_detalle`).
* **`RN-MAS-024` (Unicidad de Orden de Compra y Estado de Solicitud):** Cada solicitud generada en lote se persiste en `solicitud_orden_compra` en estado inicial `PENDIENTE` (`estado = 1`, `tipo_solicitud = 1`) y vinculada de forma unívoca a su Itemplan en `itemplan_x_solicitud_oc`.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda inserción persiste usuario de sesión y timestamp exacto, generando trazabilidad histórica en `auditoria_solicitud_oc`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Exige sesión activa y posesión del scope `mas_despliegue:solicitud_oc_capex:creacion_masiva:write`.

---

## 4. Arquitectura y Especificación Técnica Resumida

### 4.1 Endpoints y Contratos REST

* **`GET /api/v1/mas-despliegue/solicitudes-oc-capex/creacion-masiva/plantilla`:**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:creacion_masiva:write')")`
  * **Produce:** Binario `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (`plantilla_creacion_oc_capex.xlsx`).
* **`POST /api/v1/mas-despliegue/solicitudes-oc-capex/creacion-masiva/validar`:**
  * **Consumes:** `multipart/form-data` (`file`: archivo Excel con columna `Itemplan`).
  * **Respuesta 200 OK:**
    ```json
    {
      "totalRegistros": 15,
      "totalAptos": 15,
      "totalRechazados": 0,
      "montoTotalApto": 45850.00,
      "items": [
        {
          "itemplan": "26-0001234567",
          "proyectoDesc": "DESPLIEGUE MOVIL 2026",
          "subproyectoDesc": "FTTH_LIMA_SUR",
          "costoMo": 3050.00,
          "pep1": "P-2026-01-9988",
          "pep2": "P-2026-01-9988-01",
          "estadoPlan": "PDT. OC",
          "esApto": true,
          "diagnostico": "Apto para generación de OC"
        }
      ]
    }
    ```
* **`POST /api/v1/mas-despliegue/solicitudes-oc-capex/creacion-masiva/confirmar`:**
  * **Consumes:** `application/json` (`itemplans`: array de strings de Itemplans aptos).
  * **Respuesta 201 Created:**
    ```json
    {
      "codigoMensaje": "MSG-MAS-SUC-055",
      "mensaje": "Se generaron exitosamente 15 solicitudes de creación de OC en estado PENDIENTE.",
      "totalGenerados": 15,
      "solicitudesIds": [10101, 10102, 10103]
    }
    ```

### 4.2 Modelo de Datos y Persistencia
* **Tablas Afectadas:** `solicitud_orden_compra`, `itemplan_x_solicitud_oc`, `auditoria_solicitud_oc`.
* **Transacción:** `@Transactional(isolation = Isolation.READ_COMMITTED)` mediante `JdbcTemplate.batchUpdate` insertando en `solicitud_orden_compra` con `tipo_solicitud = 1`, `estado = 1`, `config_id_producto = 5000045046`.

### 4.3 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil / Integratel
    participant UI as Angular 18 (CreacionMasivaOcComponent)
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as SolicitudOcCreacionMasivaController
    participant Parser as ExcelStreamingParserService (POI)
    participant Service as SolicitudOcCreacionService
    participant DB as Aurora PostgreSQL (Writer)

    Gestor->>UI: 1. Adjunta archivo Excel y pulsa "btnProcesarArchivoCreacion"
    UI->>APIGW: 2. POST /creacion-masiva/validar (FormData: file)
    APIGW->>APIGW: 3. Valida JWT y Scope creacion_masiva:write
    APIGW->>Ctrl: 4. Despacha MultipartFile
    Ctrl->>Parser: 5. parseAndValidateItemplans(file)
    Parser->>DB: 6. Consultar estado, cotización aprobada y saldos PEP de Itemplans
    DB-->>Parser: 7. Dataset de auditoría y validación
    Parser-->>Ctrl: 8. PrevisualizacionBatchDto (Items aptos y no aptos)
    Ctrl-->>APIGW: 9. HTTP 200 OK con resultados
    APIGW-->>UI: 10. Despliega grilla tblPrevisualizacionCreacionOc y resumen
    Gestor->>UI: 11. Revisa filas y pulsa "btnConfirmarGeneracionCreacion"
    UI->>UI: 12. Despliega modal de confirmación mdlConfirmacionCreacion (MSG-MAS-CNF-055)
    Gestor->>UI: 13. Acepta confirmación
    UI->>APIGW: 14. POST /creacion-masiva/confirmar (JSON: itemplans aptos)
    APIGW->>Ctrl: 15. Despacha lista confirmada
    Ctrl->>Service: 16. generarSolicitudesBatch(itemplansAptos, username)
    activate Service
    Service->>DB: 17. BEGIN TRANSACTION (READ_COMMITTED)
    Service->>DB: 18. batchUpdate INSERT INTO solicitud_orden_compra (tipo=1, estado=1, prod=5000045046)
    Service->>DB: 19. batchUpdate INSERT INTO itemplan_x_solicitud_oc
    Service->>DB: 20. INSERT INTO auditoria_solicitud_oc
    Service->>DB: 21. COMMIT TRANSACTION
    deactivate Service
    Service-->>Ctrl: 22. GeneracionMasivaResponseDto (MSG-MAS-SUC-055)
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
| Descarga de Plantilla | Catálogo Canónico | `btnDescargarPlantillaCreacion` | `PlantillaService` | `GET /plantilla` | Escenario 4 (Descarga plantilla) |
| Validación de Itemplans | `RN-MAS-001`, `RN-MAS-022` | `tblPrevisualizacionCreacionOc` | `ExcelStreamingParserService` | `POST /validar` | Escenario 1 y 2 (Validación) |
| Control Presupuestal PEP | `RN-MAS-022` | `bdgEstadoValidacionItemplan` | `SolicitudOcCreacionService` | `POST /validar` | Escenario 3 (Saldo PEP) |
| Persistencia Transaccional | `RN-MAS-010`, `RN-MAS-024` | `btnConfirmarGeneracionCreacion` | `SolicitudOcCreacionService` | `POST /confirmar` | Escenario 1 (Persistencia) |
| Descarte de Lote | N/A | `btnDescartarLoteCreacion` | Frontend Store | N/A | Escenario 4 (Descarte) |

### 5.2 Gestión de Riesgos y Mitigación
* **Riesgo 1: Duplicidad concurrente de solicitudes de creación sobre el mismo Itemplan.**  
  *Mitigación:* Se valida a nivel de servicio y mediante índice condicional que no exista ninguna solicitud previa en estado `PENDIENTE` (`estado = 1`) vinculada a la obra (`RN-MAS-024`).
* **Riesgo 2: Sobregiro del presupuesto PEP en SAP por lotes masivos concurrentes.**  
  *Mitigación:* La validación consulta concurrentemente el saldo disponible real en `sap_detalle`, restando el monto comprometido acumulado dentro de la misma transacción.

