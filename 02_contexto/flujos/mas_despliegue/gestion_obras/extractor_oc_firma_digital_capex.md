---
flow_id: "FLUJO-MAS-GES-EXT-FIRMA-CAPEX"
name: "Flujo de Gestión de Obras: Extractor de Firmas Digitales de OC CAPEX"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-020"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarFirmaDigital"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarFirmaDigital"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteExtractorOcFirma"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-015"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Firma Digital CAPEX (`/generarFirmaDigital`)

> **Identificador:** `FLUJO-MAS-GES-EXT-FIRMA-CAPEX`  
> **Propósito Operativo:** Extraer y auditar la trazabilidad de firmas digitales estampadas sobre solicitudes de Órdenes de Compra para inversiones de capital (CAPEX). Provee a los gestores de compras, jefes de proyecto y contratas la evidencia fehaciente de las aprobaciones requeridas por nivel de autorización (Jefe de Cuadrilla, Supervisor de Obra, Gestor TDP, Gerente de Infraestructura), identificando responsables, marcas de tiempo y montos autorizados.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *OC FIRMA DIGITAL CAPEX* (Botón *Oc Firma.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir la descarga consolidada del padrón de validaciones y firmas digitales vinculadas a solicitudes de OC CAPEX:
1. **Auditoría de Cadena de Aprobación Digital:**  
   Verificar el estado exacto de la firma por cada participante del flujo (Pendiente, Firmado, Rechazado, Excepcionado), asegurando el cumplimiento de la matriz de delegación de facultades (DoA).
2. **Discriminación por Perfil de Contrata o Interno:**  
   Si el usuario en sesión ostenta un perfil de contrata (`idPerfilSession IN (5, 13, 17, 19, 22, 48)`), el reporte se filtra estrictamente para las solicitudes de su respectiva EECC (`eeccSessionTransporte`). Si es usuario interno de Telefónica, visualiza las solicitudes a su cargo o del dominio completo.
3. **Generación Automatizada en Cliente:**  
   El backend entrega la planilla formateada en Base64 para descarga inmediata en el navegador (`FIRMA_DIGITAL.xls`), manteniendo trazabilidad sobre el solicitante.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor de Compras / PMO | Empresa Colaboradora (EECC) | Gerente de Área | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Firmas y Estados** | I | I | I | **R** (Ejecuta m_extractor::getReporteExtractorOcFirma) |
| **3. Ensamblado de Metadatos de Firma** | I | I | I | **R** (Calcula Responsable, Fecha, Monto) |
| **4. Descarga del Reporte de Firmas** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte de Firmas CAPEX"]
        start_node(["🟢 Inicio: Clic en Tarjeta OC FIRMA DIGITAL CAPEX"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Validación de Roles y Consulta"]
        show_spinner --> invoke_api["⚙️ POST /generarFirmaDigital"]
        invoke_api --> check_profile{"❓ ¿Perfil Pertenece a Contrata?"}
        check_profile -- "Sí" --> set_eecc["🔒 Asignar idEECC del Usuario"]
        check_profile -- "No" --> set_null["🌐 Sin Restricción de Contrata"]
        set_eecc --> exec_query["⚙️ Ejecutar m_extractor::getReporteExtractorOcFirma"]
        set_null --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga del Reporte"]
        exec_query --> build_excel["📊 Construir Hoja FIRMA"]
        build_excel --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_download["💾 Descarga Automática FIRMA_DIGITAL.xls"]
        trigger_download --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Archivo de Firmas Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor de Compras / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "Oc Firma." (generarFirmaDigital)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /generarFirmaDigital {}
    Core->>Core: 4. Validar sesión e inferir perfil (flg_perfil)
    Core->>Model: 5. getReporteExtractorOcFirma(iddEECC, idUsuario)
    Model->>DB: 6. SELECT solicitud_orden_compra + firma_digital + usuarios
    DB-->>Model: 7. Registros de firmas estampadas
    Model-->>Core: 8. Dataset de firmas CAPEX
    Core->>Core: 9. Construir libro Excel y codificar Base64
    Core-->>UI: 10. JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
    UI->>UI: 11. Descargar archivo FIRMA_DIGITAL.xls
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **CODIGO SOLICITUD** | `soc.codigo_solicitud_oc` | Alfanumérico | Código identificador de la solicitud de Orden de Compra. |
| 2 | **ITEMPLAN** | `po.itemplan` | Alfanumérico | Identificador único de la obra asociada a la solicitud. |
| 3 | **SUBPROYECTO** | `sp.subProyectoDesc` | Texto | Nombre del subproyecto de Más Despliegue. |
| 4 | **EECC** | `ec.empresaColabDesc` | Texto | Empresa colaboradora contratista asignada a la obra. |
| 5 | **ESTADO FIRMA** | `f.estado_firma` | Texto | Situación de la aprobación: PENDIENTE, FIRMADO, RECHAZADO. |
| 6 | **RESPONSABLE** | `u.nombre` | Texto | Nombre y apellidos del usuario firmante. |
| 7 | **FECHA** | `f.fecha_firma` | Fecha-Hora | Timestamp exacto de suscripción electrónica de la solicitud. |
| 8 | **MONTO** | `soc.monto` | Numérico (12,2) | Importe económico total autorizado bajo la firma digital. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Firmas Digitales CAPEX Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/firmas-digitales-capex:
    post:
      summary: Extrae trazabilidad de firmas digitales para solicitudes OC CAPEX
      operationId: extraerReporteFirmasDigitalesCapex
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel con la bitácora de firmas digitales
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token JWT no suministrado
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere sesión de usuario autenticada en el sistema.
- **RN-MAS-005 (Segregación por Rol de Contrata):** Los perfiles correspondientes a contratas (`5, 13, 17, 19, 22, 48`) solo reciben registros de su empresa.
- **RN-MAS-015 (Validación de Cadena de Firmas CAPEX):** Solo se auditan solicitudes pertenecientes al presupuesto de inversión (CAPEX).

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarFirmaDigital` y `m_extractor::getReporteExtractorOcFirma`. |

