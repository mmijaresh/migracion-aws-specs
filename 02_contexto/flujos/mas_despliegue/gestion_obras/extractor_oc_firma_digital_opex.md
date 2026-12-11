---
flow_id: "FLUJO-MAS-GES-EXT-FIRMA-OPEX"
name: "Flujo de Gestión de Obras: Extractor de Firmas Digitales de OC OPEX"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-023"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarFirmaDigitalOpex"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarFirmaDigitalOpex"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteExtractorOcFirmaOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-018"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Firma Digital OPEX (`/generarFirmaDigitalOpex`)

> **Identificador:** `FLUJO-MAS-GES-EXT-FIRMA-OPEX`  
> **Propósito Operativo:** Extraer y consolidar la bitácora de firmas digitales de solicitudes de Órdenes de Compra aplicables al presupuesto de gasto operativo (OPEX) en Más Despliegue. Permite a los gestores de operaciones, auditores financieros y empresas colaboradoras verificar la secuencia cronológica de firmas emitidas sobre partidas recurrentes de mantenimiento, adecuaciones menores o servicios de planta interna móvil.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *OC FIRMA DIGITAL OPEX* (Botón *Oc Firma. Opex*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir la descarga consolidada del padrón de aprobaciones electrónicas sobre órdenes de compra de gasto corriente (OPEX):
1. **Verificación de Línea de Imputación OPEX:**  
   Controlar que las firmas registradas correspondan a las partidas cargadas a centros de costo (CECO), cuentas contables y áreas funcionales previamente autorizadas.
2. **Segregación Multitenant:**  
   Los usuarios con perfiles de contrata (`idPerfilSession IN (5, 13, 17, 19, 22, 48)`) acceden únicamente a los registros donde su empresa figura como adjudicataria (`eeccSessionTransporte`).
3. **Descarga Automatizada en Cliente:**  
   Ensambla la planilla en formato Excel con codificación Base64 y activa la descarga local en el navegador del usuario.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor de Mantenimiento / OPEX | Empresa Colaboradora (EECC) | Auditor Contable | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Firmas OPEX** | I | I | I | **R** (Ejecuta m_extractor::getReporteExtractorOcFirmaOpex) |
| **3. Ensamblado de Datos y Montos** | I | I | I | **R** (Genera Planilla Excel) |
| **4. Descarga del Reporte** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte de Firmas OPEX"]
        start_node(["🟢 Inicio: Clic en Tarjeta OC FIRMA DIGITAL OPEX"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Validación y Consulta de Firmas"]
        show_spinner --> invoke_api["⚙️ POST /generarFirmaDigitalOpex"]
        invoke_api --> check_profile{"❓ ¿Perfil Pertenece a Contrata?"}
        check_profile -- "Sí" --> set_eecc["🔒 Asignar idEECC del Usuario"]
        check_profile -- "No" --> set_null["🌐 Sin Restricción de Contrata"]
        set_eecc --> exec_query["⚙️ Ejecutar m_extractor::getReporteExtractorOcFirmaOpex"]
        set_null --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga de Planilla"]
        exec_query --> build_excel["📊 Construir Hoja FIRMA con Datos OPEX"]
        build_excel --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_download["💾 Descarga Automática FIRMA_DIGITAL.xls"]
        trigger_download --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Archivo de Firmas OPEX Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor OPEX / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "Oc Firma. Opex" (generarFirmaDigitalOpex)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /generarFirmaDigitalOpex {}
    Core->>Core: 4. Validar sesión e inferir perfil de contrata
    Core->>Model: 5. getReporteExtractorOcFirmaOpex(iddEECC, idUsuario)
    Model->>DB: 6. SELECT firmas digitales vinculadas a OC OPEX
    DB-->>Model: 7. Registros de firmas OPEX
    Model-->>Core: 8. Array estructurado de firmas
    Core->>Core: 9. Construir libro Excel y codificar Base64
    Core-->>UI: 10. JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
    UI->>UI: 11. Descargar automáticamente archivo en navegador
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **CODIGO SOLICITUD** | `soc.codigo_solicitud_oc` | Alfanumérico | Identificador oficial de la solicitud de OC OPEX. |
| 2 | **ITEMPLAN** | `po.itemplan` | Alfanumérico | Código unívoco del proyecto o servicio ejecutado. |
| 3 | **SUBPROYECTO** | `sp.subProyectoDesc` | Texto | Nombre descriptivo del subproyecto OPEX. |
| 4 | **EECC** | `ec.empresaColabDesc` | Texto | Contratista responsable del servicio. |
| 5 | **ESTADO FIRMA** | `f.estado_firma` | Texto | Situación: PENDIENTE, FIRMADO, RECHAZADO. |
| 6 | **RESPONSABLE** | `u.nombre` | Texto | Usuario firmante autorizado. |
| 7 | **FECHA** | `f.fecha_firma` | Fecha-Hora | Marca de tiempo de suscripción electrónica. |
| 8 | **MONTO** | `soc.monto` | Numérico (12,2) | Valor económico de la orden de gasto aprobada. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Firmas Digitales OPEX Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/firmas-digitales-opex:
    post:
      summary: Extrae bitácora de firmas digitales para solicitudes OC OPEX
      operationId: extraerReporteFirmasDigitalesOpex
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel con la bitácora de firmas OPEX
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token JWT inválido
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere sesión corporativa autenticada.
- **RN-MAS-005 (Aislamiento de Contratas):** Perfiles de contratistas solo consultan firmas de sus propias asignaciones.
- **RN-MAS-018 (Ámbito Presupuestal OPEX):** Se circunscribe a órdenes de compra cuya imputación corresponde a gasto operativo.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarFirmaDigitalOpex` y `m_extractor::getReporteExtractorOcFirmaOpex`. |

