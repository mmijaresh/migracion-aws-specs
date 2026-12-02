---
id: "HU-FIJ-208"
title: "Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-207"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-025"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / HttpClient Blob)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: "2026-12-02"
---

# HU-FIJ-208 — Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-208` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUIOPEX` ([gestion_vr-bandeja_aprobacion_opex.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_OPEX` (ID `296`, Padre `229`) |
| **Scope OAuth2** | `fija:materiales:audit` |
| **Documentos Hermanos** | [HU-FIJ-208-funcional.md](HU-FIJ-208-funcional.md) \| [HU-FIJ-208-tecnica.md](HU-FIJ-208-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con permiso de auditoría técnica en la Bandeja de Aprobación OPEX,
* **Quiero:** Hacer clic en el botón inferior de la columna ACCIÓN (icono de evidencias/descarga) de una orden seleccionada para generar y descargar inmediatamente una hoja de cálculo en formato Excel estructurada bajo la pestaña `"ValeDatos"` con exactamente 12 columnas oficiales (`ITEMPLAN`, `ESTADOPLAN`, `CODIGO PO`, `ESTADO PO`, `CODIGO MATERIAL`, `MATERIAL`, `EECC`, `CENTRO` con valor fijo `PR02`, `ALMACEN`, `COSTO MAT`, `CANT. INGRESADA` y `TOTAL` formulado),
* **Para:** Auditar exhaustivamente la cuantía de materiales, validar la asignación del almacén determinístico cruzando Jefatura y EECC, y verificar que los costos totales coincidan con las partidas aprobadas antes de proceder con la asignación del Vale de Reserva (`HU-FIJ-209`).

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** Los códigos de ItemPlan, PTR/PO, código SAP de material y cantidades exportadas deben ser réplicas inmutables de los registros persistidos en base de datos. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** La invocación del endpoint de exportación exige token JWT con scope `fija:materiales:audit`. Bloqueo perimetral estricto (HTTP 403) para Empresas Colaboradoras (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-001` | Bloqueante | **Validación de Itemplan y Estado Operativo:** La descarga solo procede sobre órdenes de materiales válidas asociadas a proyectos de planta fija activos. | N/A |
| `RN-FIJ-025` | Auditoría | **Trazabilidad y Registro de Descarga:** La generación y despacho del reporte de materiales emite un evento de trazabilidad al clúster de observabilidad para control de auditoría. | `MSG-FIJ-608` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-601` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente."*
* `MSG-FIJ-608` [Error]: *"Error al generar el reporte de materiales de la orden seleccionada."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:materiales:audit`
* **Políticas SoD y ABAC:**
  * Si el usuario pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS` u homólogos), el API Gateway bloquea la petición con HTTP 403 Forbidden (`SOD-FIJ-001`).
  * Los perfiles TDP autorizados pueden exportar el reporte de materiales de cualquier orden que visualicen en su bandeja.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
GET /api/v1/fija/gestion-vr/opex/po/{codigoPo}/materiales/exportar
Authorization: Bearer <JWT>
Accept: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
```

#### Parámetros de Ruta (Path Variables)
* `codigoPo` *(String, obligatorio)*: Código correlativo de la orden PTR/PO (ej. `2026-030300015`).

#### Cabeceras de Respuesta HTTP (200 OK)
* `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* `Content-Disposition: attachment; filename="ValeDatos_{codigoPo}.xlsx"`

#### Códigos de Respuesta HTTP
* `200 OK`: Stream binario con la hoja de cálculo Excel estructurada bajo la pestaña `"ValeDatos"` con 12 columnas.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-601`).
* `403 Forbidden`: Ausencia de scope `fija:materiales:audit` o acceso denegado por contrata (`SOD-FIJ-001`).
* `404 Not Found`: No se encontraron materiales asociados a la orden solicitada.
* `500 Internal Server Error`: Falla transaccional o error al construir el archivo Excel (`MSG-FIJ-608`).

### 3.3 Modelo Relacional y Consulta de Datos (PostgreSQL Aurora)
* **Tablas Involucradas:** `planobra`, `planobra_po`, `planobra_po_detalle_partida`, `material`, `empresacolab`, `almacen_fija`.
* **Regla de Centro y Almacén:**
  * Columna `CENTRO`: Valor constante fijo `'PR02'`.
  * Columna `ALMACEN`: Código asignado según el Catálogo Maestro de Almacenes cruzando Jefatura Zonal y EECC bajo el centro `PR02` (ej. `BF12`).
  * Columna `TOTAL`: Calculado como $\text{costo\_unitario} \times \text{cantidad\_ingresada}$.

---

## Sección 4: Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-208 @smoke @happy_path
Escenario: Descarga exitosa del reporte de materiales en formato Excel con estructura oficial de 12 columnas
  Dado que el Gestor TDP visualiza una orden PTR en la grilla "/liquiOpex"
  Cuando hace clic en el botón inferior "btnDescargarMateriales" de la columna ACCIÓN correspondiente a la orden
  Entonces el sistema procesa la exportación y descarga automáticamente el archivo de hoja de cálculo
  Y el archivo contiene exactamente las 12 columnas oficiales en la pestaña "ValeDatos":
    | ITEMPLAN | ESTADOPLAN | CODIGO PO | ESTADO PO | CODIGO MATERIAL | MATERIAL | EECC | CENTRO | ALMACEN | COSTO MAT | CANT. INGRESADA | TOTAL |
  Y la columna CENTRO refleja el valor constante "PR02"
  Y la columna TOTAL refleja el cálculo formulado de COSTO MAT multiplicado por CANT. INGRESADA.

@HU-FIJ-208 @negative @error_backend
Escenario: Manejo de error por falla en la generación del archivo Excel
  Dado que el servicio backend experimenta una interrupción transitoria o timeout
  Cuando el gestor presiona "btnDescargarMateriales"
  Entonces el sistema intercepta la excepción HTTP
  Y despliega la notificación Toast con el mensaje oficial "MSG-FIJ-608"
  Y la grilla principal permanece inalterada y operable.

@HU-FIJ-208 @security @sod
Escenario: Intento de invocación no autorizada desde rol sin scope
  Dado que una petición HTTP al endpoint de exportación no incluye el scope "fija:materiales:audit"
  Cuando el API Gateway evalúa el token JWT
  Entonces rechaza la petición con código HTTP 403 Forbidden
  Y bloquea la descarga del stream binario.
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### Requisitos No Funcionales (NFR)
* **SLA de Descarga:** Generación y descarga del archivo Excel $< 1.5\text{ s}$ para órdenes de hasta 500 líneas de materiales.
* **Consumo de Memoria Backend:** Generación mediante streaming con Apache POI (`SXSSFWorkbook`) manteniendo un buffer máximo de 100 filas en memoria heap antes de flashear a disco temporal.
* **Seguridad:** Descarga restringida estrictamente a través de HTTPS TLS 1.3 con validación de scope en API Gateway.

### Criterios de Aceptación de Preparación (DoR - Definition of Ready)
* [x] Insumo funcional revisado y catalogado en `04_borradores/HU-FIJ-208/HU-FIJ-208-input.md`.
* [x] Flujo de procesos y especificación de 12 columnas validado en `02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md` (Sección 4).
* [x] Evidencia de Excel confirmada y auditada en `assets/Reporte Excel.png`.

### Criterios de Aceptación de Entrega (DoD - Definition of Done)
* [x] Suite completa generada: `HU-FIJ-208.md`, `HU-FIJ-208-funcional.md`, `HU-FIJ-208-funcional.html`, `HU-FIJ-208-tecnica.md` y `HU-FIJ-208-tecnica.html`.
* [x] Evidencias visuales copiadas localmente en `assets/`.
* [x] 100% de enlaces e imágenes verificados en rutas relativas portables.
* [x] Cero código HTML en documentos Markdown.
