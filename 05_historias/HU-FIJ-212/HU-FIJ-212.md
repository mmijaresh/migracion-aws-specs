---
id: "HU-FIJ-212"
title: "Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-025"
  - "RN-FIJ-037"
status: "Validado_Funcional"
priority: "Medium"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / HttpClient Blob / Material Design)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming SXSSFWorkbook)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: "2026-12-02"
---

# HU-FIJ-212 — Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-212` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUI` ([gestion_vr-bandeja_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_CAPEX` (ID `11`, Padre `0`) |
| **Scope OAuth2** | `fija:materiales:audit` |
| **Documentos Hermanos** | [HU-FIJ-212-funcional.md](HU-FIJ-212-funcional.md) \| [HU-FIJ-212-tecnica.md](HU-FIJ-212-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con atribuciones de auditoría en la Bandeja de Aprobación CAPEX (`/liqui`),
* **Quiero:** Hacer clic en el botón inferior de la columna ACCIÓN (icono de descarga de evidencias) de una orden seleccionada en la grilla `/liqui` para generar y descargar inmediatamente un archivo en formato Excel (`.xlsx`) estructurado con el layout logístico homologado de 16 columnas (A hasta P) de SAP ERP, con el Centro fijo `PR02` y el código de almacén resuelto algorítmicamente mediante el cruce Jefatura territorial $\times$ EECC,
* **Para:** Auditar exhaustivamente la lista y metrados de materiales requeridos, contrastar las existencias frente al almacén asignado y alimentar directamente las tramas de aprovisionamiento en SAP ERP previo a la captura del Vale de Reserva (`HU-FIJ-213`).

### Diagrama Funcional del Flujo de Descarga
```mermaid
flowchart TD
    Inicio(["🟢 Gestor visualiza grilla /liqui (HU-FIJ-211)"]) --> ClicBoton["Clic en botón inferior de columna ACCIÓN (btnDescargarMateriales)"]
    ClicBoton --> ActivaSpinner["Front activa micro-spinner reactivo (spnDescargaExcel)"]
    ActivaSpinner --> PeticionHTTP["GET /api/v1/fija/gestion-vr/capex/po/{codigoPo}/materiales/exportar"]
    PeticionHTTP --> ValidaJWT{"¿Token válido y Scope fija:materiales:audit?"}
    ValidaJWT -- No --> ErrorAuth["HTTP 401 / 403 Forbidden - Bloqueo de seguridad SOD-FIJ-001"]
    ValidaJWT -- Sí --> ConsultaBD["Backend consulta partidas, resuelve almacén (Jefatura x EECC) y fija PR02"]
    ConsultaBD --> GeneraStream["Apache POI genera SXSSFWorkbook en pestaña 'ValeDatos' (16 columnas A-P)"]
    GeneraStream --> StreamResponse["StreamingResponseBody descarga binaria: ValeDatos_{codigoPo}.xlsx"]
    StreamResponse --> DescargaOK(["🟢 Navegador completa descarga y restaura botón"])
    ErrorAuth --> NotificaError["Front muestra Toast de error y restaura botón"]
    NotificaError --> FinError(["🔴 Proceso abortado"])
```

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** Los códigos de ItemPlan, PTR/PO, código SAP de material y cantidades exportadas deben ser réplicas inmutables de los registros persistidos en base de datos. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** La invocación del endpoint de exportación exige token JWT con scope `fija:materiales:audit`. Bloqueo perimetral estricto (HTTP 403) para Empresas Colaboradoras (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-001` | Bloqueante | **Validación de Itemplan y Estado Operativo:** La descarga solo procede sobre órdenes de materiales válidas asociadas a proyectos de planta fija activos. | N/A |
| `RN-FIJ-025` | Auditoría | **Trazabilidad y Registro de Auditoría:** La generación y despacho del reporte de materiales emite un evento de trazabilidad al clúster de observabilidad para control de auditoría. | `MSG-FIJ-ERR-008` |
| `RN-FIJ-037` | Negocio | **Determinación Algorítmica de Almacén de Despacho:** En órdenes CAPEX, el código de almacén (columna H) se determina unívocamente cruzando la Jefatura Zonal y la Empresa Colaboradora bajo el Centro logístico `PR02`. Si no existe parametrización, el sistema devuelve error formal sin generar el archivo. | `MSG-FIJ-ERR-009` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-601` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente."*
* `MSG-FIJ-ERR-008` [Error]: *"Error al generar el reporte de materiales de la orden seleccionada."*
* `MSG-FIJ-ERR-009` [Error]: *"No se encontró parametrización de almacén para la Jefatura y Contrata de la orden seleccionada."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:materiales:audit`
* **Políticas SoD y ABAC:**
  * Si el usuario pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS` u homólogos), el API Gateway bloquea la petición con HTTP 403 Forbidden (`SOD-FIJ-001`).
  * Los perfiles TDP autorizados pueden exportar el reporte de materiales de cualquier orden que visualicen en su bandeja `/liqui`.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
GET /api/v1/fija/gestion-vr/capex/po/{codigoPo}/materiales/exportar
Authorization: Bearer <JWT>
Accept: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
```

#### Parámetros de Ruta (Path Variables)
* `codigoPo` *(String, obligatorio)*: Código correlativo de la orden PTR/PO (ej. `2026-881600267`).

#### Cabeceras de Respuesta HTTP (200 OK)
* `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* `Content-Disposition: attachment; filename="ValeDatos_{codigoPo}.xlsx"`

#### Códigos de Respuesta HTTP
* `200 OK`: Stream binario con la hoja de cálculo Excel estructurada bajo la pestaña `"ValeDatos"` con 16 columnas homologadas para SAP ERP.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-601`).
* `403 Forbidden`: Ausencia de scope `fija:materiales:audit` o acceso denegado por contrata (`SOD-FIJ-001`).
* `404 Not Found`: No se encontraron materiales asociados a la orden solicitada.
* `422 Unprocessable Entity`: No existe almacén parametrizado para la combinación Jefatura y Contrata (`MSG-FIJ-ERR-009`).
* `500 Internal Server Error`: Falla transaccional o error al construir el archivo Excel (`MSG-FIJ-ERR-008`).

### 3.3 Layout de 16 Columnas de SAP ERP (Hoja "ValeDatos")

| Columna | Rótulo Cabecera | Tipo de Dato | Regla de Contenido / Formato |
| :---: | :--- | :--- | :--- |
| **A** | `MATERIAL` | Texto (11 car.) | Código de material SAP (ej. `20000000101`). |
| **B** | `CENTRO` | Texto (4 car.) | Valor constante e invariante `'PR02'`. |
| **C** | `CTD` | Numérico | Cantidad requerida de material. |
| **D** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **E** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **F** | `T` | Texto (1 car.) | Valor fijo `'L'`. |
| **G** | `R` | Texto | Rótulo `'R'`, celdas de datos en blanco. |
| **H** | `ALMACEN` | Texto (4 car.) | Código de almacén resuelto por `RN-FIJ-037` (ej. `BZ05`). |
| **I** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **J** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **K** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **L** | `FECHA` | Fecha | Fecha de descarga formateada estrictamente como `DD.MM.AAAA` con puntos (ej. `20.11.2026`). |
| **M** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **N** | `OBSERV` | Texto | Rótulo `'OBSERV'`, celdas de datos en blanco. |
| **O** | *(Vacío)* | N/A | Cabecera y celdas en blanco (reservado SAP). |
| **P** | `CODIGO PO` | Texto | Código correlativo de la orden PTR/PO (ej. `2026-881600267`). |

---

## Sección 4: Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-212 @smoke @happy_path
Escenario: Descarga exitosa del reporte de materiales en formato Excel con layout SAP de 16 columnas
  Dado que el Gestor TDP visualiza una orden PTR en la grilla "/liqui"
  Cuando hace clic en el botón inferior "btnDescargarMateriales" de la columna ACCIÓN correspondiente a la orden
  Entonces el sistema procesa la exportación y descarga automáticamente el archivo "ValeDatos_[CODIGO_PO].xlsx"
  Y el archivo contiene exactamente la pestaña "ValeDatos" con las 16 columnas oficiales (A hasta P):
    | MATERIAL | CENTRO | CTD | [Vacia] | [Vacia] | T | R | ALMACEN | [Vacia] | [Vacia] | [Vacia] | FECHA | [Vacia] | OBSERV | [Vacia] | CODIGO PO |
  Y la columna CENTRO refleja el valor constante "PR02"
  Y la columna ALMACEN refleja el código resuelto determinísticamente según la Jefatura Zonal y Contrata
  Y la columna FECHA refleja la fecha actual formateada estrictamente como "DD.MM.AAAA" con puntos.

@HU-FIJ-212 @negative @almacen_no_encontrado
Escenario: Falla por ausencia de parametrización de almacén para Jefatura y Contrata
  Dado que la orden seleccionada pertenece a una combinación Jefatura y Contrata sin almacén homologado en el catálogo
  Cuando el gestor presiona "btnDescargarMateriales"
  Entonces el backend responde con código HTTP 422 Unprocessable Entity
  Y despliega la notificación Toast con el mensaje oficial "MSG-FIJ-ERR-009"
  Y no se genera ni descarga archivo alguno en el cliente.

@HU-FIJ-212 @security @sod
Escenario: Intento de invocación no autorizada desde rol sin scope o contrata
  Dado que una petición HTTP al endpoint de exportación no incluye el scope "fija:materiales:audit" o proviene de una contrata
  Cuando el API Gateway evalúa el token JWT
  Entonces rechaza la petición con código HTTP 403 Forbidden
  Y bloquea la descarga del stream binario.
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### Requisitos No Funcionales (NFR)
* **SLA de Descarga:** Generación y descarga del archivo Excel $< 1.5\text{ s}$ para órdenes de hasta 500 líneas de materiales.
* **Consumo de Memoria Backend:** Generación mediante streaming con Apache POI (`SXSSFWorkbook`) manteniendo un buffer máximo de 100 filas en memoria heap antes de flashear a disco temporal.
* **Seguridad:** Descarga restringida estrictamente a través de HTTPS TLS 1.3 con validación de scope en API Gateway y política SoD contra empresas colaboradoras (`SOD-FIJ-001`).

### Criterios de Aceptación de Preparación (DoR - Definition of Ready)
* [x] Insumo funcional revisado y catalogado en `04_borradores/HU-FIJ-212/HU-FIJ-212-input.md`.
* [x] Flujo de procesos y especificación de 16 columnas validado en `02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md`.
* [x] Evidencias de grilla y reporte Excel confirmadas en `assets/Grilla principal.png` y `assets/Reporte Excel.png`.

### Criterios de Aceptación de Entrega (DoD - Definition of Done)
* [x] Suite completa generada: `HU-FIJ-212.md`, `HU-FIJ-212-funcional.md`, `HU-FIJ-212-funcional.html`, `HU-FIJ-212-tecnica.md` y `HU-FIJ-212-tecnica.html`.
* [x] Evidencias visuales copiadas localmente en `assets/`.
* [x] 100% de enlaces e imágenes verificados en rutas relativas portables.
* [x] Cero código HTML en documentos Markdown.
