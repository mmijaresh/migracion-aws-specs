---
flow_id: "FLUJO-MAS-GES-EXT-IMP-AMB"
name: "Flujo de Gestión de Obras: Extractor de Impacto Ambiental, Compromisos y Evidencias"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-019"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarImpactoAmbiental"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarImpactoAmbiental"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_methods:
    - "getEntidadAmbiental"
    - "getCompromisoEntidad"
    - "getEntidadEvidencia"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Multi-Sheet View)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-014"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Impacto Ambiental (`/generarImpactoAmbiental`)

> **Identificador:** `FLUJO-MAS-GES-EXT-IMP-AMB`  
> **Propósito Operativo:** Generar y descargar el reporte integral de gestión socio-ambiental estructurado en 3 hojas de cálculo complementarias: (1) Estudios Ambientales y Expedientes, (2) Compromisos y Medidas de Mitigación, y (3) Evidencias de Cumplimiento en Terreno. Permite a los especialistas ambientales de Telefónica y contratistas asegurar la conformidad con los instrumentos de gestión ambiental (IGA) aprobados por el OEFA y el MTC.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *IMPACTO AMBIENTAL* (Botón *IMPACTO AMBIENTAL*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Centralizar en un único libro Excel multidimensional la trazabilidad completa del ciclo de vida ambiental de las obras de telecomunicaciones:
1. **Hoja 1 - Instrumentos y Estudios Ambientales (`getEntidadAmbiental`):**  
   Auditoría de expedientes de impacto ambiental registrados bajo la entidad reguladora `idEntidad = 11`, verificando estados de estudio, vigencias de expedientes y pagos de derechos.
2. **Hoja 2 - Matriz de Compromisos Ambientales (`getCompromisoEntidad`):**  
   Control estricto de las obligaciones asumidas por obra (planes de manejo de residuos, control de ruido, monitoreo de radiaciones no ionizantes RNI, fechas de cumplimiento y responsable asignado).
3. **Hoja 3 - Evidencias y Sustentos Documentales (`getEntidadEvidencia`):**  
   Registro fotográfico y documental fechado que respalda la ejecución de las medidas de mitigación requeridas por ley.
4. **Segregación Multitenant por Contrata:**  
   Si el usuario pertenece a una contrata (`eeccSessionTransporte`), las tres consultas se filtran automáticamente por el identificador de dicha contrata (`idEECC`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Especialista Ambiental (TDP) | Empresa Colaboradora (EECC) | Supervisor de Seguridad/SST | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de 3 Datasets Ambientales** | I | I | I | **R** (Ejecuta Consultas Ambientales) |
| **3. Ensamblado Multi-Hoja del Libro** | I | I | I | **R** (Genera Hoja 1, Hoja 2 y Hoja 3) |
| **4. Descarga del Libro Consolidado** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte de Impacto Ambiental"]
        start_node(["🟢 Inicio: Clic en Tarjeta IMPACTO AMBIENTAL"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta Multi-Dataset"]
        show_spinner --> invoke_api["⚙️ POST /generarImpactoAmbiental"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata (EECC)?"}
        check_eecc -- "Sí" --> filter_eecc["🔒 Asignar idEECC del Usuario"]
        check_eecc -- "No" --> filter_all["🌐 Consultar Ámbito Corporativo"]
        filter_eecc --> q1["⚙️ Consulta 1: getEntidadAmbiental(11, idEECC)"]
        filter_all --> q1
        q1 --> q2["⚙️ Consulta 2: getCompromisoEntidad(idEECC)"]
        q2 --> q3["⚙️ Consulta 3: getEntidadEvidencia(idEECC)"]
    end

    subgraph S3 ["3. Construcción del Libro Multi-Hoja"]
        q3 --> build_h1["📊 Poblar Hoja 1: IMPACTO AMBIENTAL"]
        build_h1 --> build_h2["📊 Poblar Hoja 2: COMPROMISOS"]
        build_h2 --> build_h3["📊 Poblar Hoja 3: EVIDENCIAS"]
        build_h3 --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_dl["💾 Descargar Archivo Excel en Navegador"]
        trigger_dl --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Libro Ambiental Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Especialista Ambiental / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "IMPACTO AMBIENTAL" (descargarImpactoAmbiental)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /generarImpactoAmbiental {}
    Core->>Core: 4. Validar sesión e inferir idEECC
    Core->>Model: 5. getEntidadAmbiental(11, idEECC)
    Model->>DB: 6. SELECT estudios ambientales y expedientes
    DB-->>Model: 7. Dataset 1
    Core->>Model: 8. getCompromisoEntidad(idEECC)
    Model->>DB: 9. SELECT compromisos y planes de mitigación
    DB-->>Model: 10. Dataset 2
    Core->>Model: 11. getEntidadEvidencia(idEECC)
    Model->>DB: 12. SELECT evidencias fotográficas y documentales
    DB-->>Model: 13. Dataset 3
    Core->>Core: 14. Generar libro Excel con 3 hojas (PhpSpreadsheet)
    Core-->>UI: 15. JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
    UI->>UI: 16. Descargar automáticamente IMPACTO_AMBIENTAL.xls
    UI->>UI: 17. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Estructura de Hoja 1: `IMPACTO AMBIENTAL`
| N° | Columna | Campo Origen BD | Descripción de Negocio |
|:---:|---|---|---|
| 1 | **ITEMPLAN** | `ia.itemplan` | Código identificador de la obra. |
| 2 | **EE.CC** | `ec.empresaColabDesc` | Razón social de la contrata ejecutora. |
| 3 | **ESTADO PLAN** | `ep.estadoPlanDesc` | Estado actual de ejecución del Itemplan. |
| 4 | **ESTADO DE ESTUDIO AMBIENTAL** | `ea.estadoEstudioDesc` | Situación del estudio (En Elaboración, Presentado, Aprobado). |
| 5 | **TIPO ESTUDIO AMBIENTAL** | `ea.tipoEstudioDesc` | Clasificación ambiental (DIA, EIA-sd, EIA-d, ITS). |
| 6 | **USUARIO REG ESTUDIO AMBIENTAL** | `u.nombre` | Gestor que dio de alta el expediente. |
| 7 | **FECHA REG ESTUDIO AMBIENTAL** | `ea.fecha_registro` | Fecha y hora de alta en el sistema. |
| 8 | **DISTRITO** | `d.distritoDesc` | Distrito territorial del emplazamiento. |
| 9 | **FECHA INICIO EXPEDIENTE** | `ea.fecha_inicio` | Fecha de ingreso ante el regulador. |
| 10 | **FECHA FIN EXPEDIENTE** | `ea.fecha_fin` | Fecha de resolución o vencimiento. |
| 11 | **COD EXPEDIENTE** | `ea.codigo_expediente` | Número oficial de expediente regulatorio. |
| 12 | **FECHA REG. COMPROBANTE** | `ea.fecha_reg_comp` | Fecha de registro del pago de tasa. |
| 13 | **FECHA EMISION COMPROBANTE**| `ea.fecha_emision` | Fecha de emisión del recibo/factura. |
| 14 | **MONTO COMPROBANTE** | `ea.monto` | Importe pagado en Soles. |
| 15 | **NRO COMPROBANTE** | `ea.nro_comprobante` | Número de comprobante de la tasa. |

### 3.2 Estructura de Hoja 2: `COMPROMISOS`
| N° | Columna | Campo Origen BD | Descripción de Negocio |
|:---:|---|---|---|
| 1 | **ITEMPLAN** | `c.itemplan` | Código identificador de la obra. |
| 2 | **COMPROMISO** | `c.compromisoDesc` | Descripción del compromiso ambiental adquirido. |
| 3 | **FECHA INICIO COMPROMISO** | `c.fechaInicioCompromiso` | Plazo inicial de implementación. |
| 4 | **FECHA FIN COMPROMISO** | `c.fechaFinCompromiso` | Plazo límite de ejecución del compromiso. |
| 5 | **RESPONSABLE COMPROMISO** | `u.nombre` | Especialista asignado al cumplimiento. |
| 6 | **ESTADO COMPROMISO** | `c.compromisoEstadoDesc`| Estado: Pendiente, En Ejecución, Cumplido, Vencido. |
| 7 | **PLAN COMPROMISO** | `c.planCompromiso` | Plan o programa ambiental asociado. |
| 8 | **MEDIDAS COMPROMISO** | `c.medidasCompromiso` | Medidas específicas de mitigación/control. |

### 3.3 Estructura de Hoja 3: `EVIDENCIAS`
| N° | Columna | Campo Origen BD | Descripción de Negocio |
|:---:|---|---|---|
| 1 | **ITEMPLAN** | `ev.itemplan` | Código identificador de la obra. |
| 2 | **TIPO EVIDENCIA** | `ev.descripcionTipoEvidencia` | Categoría (Fotografía, Informe Técnico, Acta, Manifiesto). |
| 3 | **DESCRIPCION** | `ev.descripcion` | Detalle o comentario de la evidencia presentada. |
| 4 | **FECHA INICIO** | `ev.fechaInicio` | Fecha de inicio del registro de campo. |
| 5 | **FECHA FIN** | `ev.fechaFin` | Fecha de culminación del registro. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Impacto Ambiental Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/impacto-ambiental:
    post:
      summary: Genera reporte multi-hoja de impacto ambiental, compromisos y evidencias
      operationId: extraerReporteImpactoAmbiental
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo Excel XLSX multi-hoja retornado como archivo binario
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token inválido
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Exige autenticación y credenciales de usuario vigentes.
- **RN-MAS-005 (Filtro por Contratista):** Los usuarios de contratas solo obtienen datos de las obras asignadas a su empresa.
- **RN-MAS-014 (Identificador de Entidad Ambiental):** La consulta de estudios ambientales utiliza como filtro fijo el ID de entidad ambiental `idEntidad = 11`.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarImpactoAmbiental` con arquitectura de 3 pestañas y segregación EECC. |

