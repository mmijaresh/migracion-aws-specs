---
id: HU-MAS-031
title: "Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories:
  - "HU-MAS-033"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-GLO-001"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/getActaCertificacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: Medium
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-031 -- Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 3: Consulta y Descarga de Acta de Certificación OPEX)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/getActaCertificacion`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario proporciona el servicio de generación, previsualización interactiva y descarga en formato PDF del documento legal **Acta de Certificación de Orden de Compra OPEX** en Más Despliegue. Consolida de forma inalterable y en tiempo real la liquidación de partidas de mano de obra de transporte/mantenimiento, los montos valorizados, la imputación contable y el estampado gráfico y digital de las firmas de los cuatro niveles jerárquicos (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP), de acuerdo con la norma corporativa `RN-MAS-008`.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Administrador de OC, Analista GETEC o Contratista EECC (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`, `ROLE_EECC`).
* **Quiero:** Seleccionar el icono de documento PDF en una solicitud de certificación de OC OPEX, compilar y visualizar el acta oficial en un visor modal integrado o descargarla directamente a mi equipo.
* **Para:** Disponer del soporte probatorio legal indispensable previo a la imputación del código oficial de certificación contable (`HU-MAS-033`), acreditando la conformidad de los trabajos ante auditorías financieras internas y habilitando a la empresa colaboradora a gestionar el pago de sus servicios (`RN-MAS-008`, `RN-GLO-001`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Supervisión y consulta documental de actas suscritas.
  * `ROLE_ADMIN_OC`: Auditoría contractual previa a la certificación contable.
  * `ROLE_GETEC`: Verificación financiera y soporte documental para SAP ERP.
  * `ROLE_EECC`: Consulta y descarga de actas de liquidación asignadas a su contrata.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:read_documents`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Generación"]
        start_node(["🟢 Inicio: Clic en icnDescargarActaPdf"]) --> check_auth{"¿Scope read_documents?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden"]
        check_auth -- "Sí" --> show_spn["⏳ Activar spnGenerandoPdf"]
    end

    subgraph S2 ["2. Compilación Documental en Backend"]
        show_spn --> fetch_solicitud["⚙️ Recuperar Metadatos de Solicitud y Combinatoria OPEX"]
        fetch_solicitud --> fetch_partidas["⚙️ Recuperar Partidas de Mano de Obra Liquidadas"]
        fetch_partidas --> fetch_firmas["⚙️ Recuperar Trazas y Firmas Digitales de los 4 Niveles"]
        fetch_firmas --> build_pdf["📄 Compilar PDF con Motor de Reporte en Memoria"]
        build_pdf --> stream_pdf["📤 Transmitir Stream Binario al Frontend"]
    end

    subgraph S3 ["3. Visualización y Descarga"]
        stream_pdf --> open_modal["🪟 Abrir Componente mdlVisorActaPdfOpex"]
        open_modal --> render_preview["📋 Desplegar Documento en pnlVisorPdf"]
        render_preview --> user_choice{"¿Acción del Operador?"}
        user_choice -- "Descargar Archivo" --> click_download["👆 Clic en btnDescargarPdfLocal"]
        user_choice -- "Cerrar Visor" --> click_close["👆 Clic en btnCerrarVisorPdf"]
        click_download --> save_file["💾 Guardado de Acta en Disco Local"]
        save_file --> end_node(["🔴 Fin: Documento Descargado"])
        click_close --> end_node
    end
```

### 2.3 Componentes de Interfaz de Usuario
* **Disparador:** `icnDescargarActaPdf` (botón con icono de PDF en solicitudes de certificación en `tblSolicitudesOcOpex`).
* **Modal de Vista Previa (`mdlVisorActaPdfOpex`):** Diálogo modal de gran formato con título *"Acta de Certificación de Orden de Compra OPEX - {codigoSolicitud}"*.
* **Contenedor Visor (`pnlVisorPdf`):** Visor PDF interactivo incrustado mediante Blob URL segura sanitizada.
* **Acciones:**
  * `btnDescargarPdfLocal`: Descarga el archivo oficial `Acta_Certificacion_OPEX_{codigoSolicitud}.pdf`.
  * `btnCerrarVisorPdf`: Cierra el visor y libera la memoria en el navegador.
* **Indicadores:** `spnGenerandoPdf` (overlay con mensaje *"Generando Acta de Certificación OPEX..."*).

### 2.4 Reglas de Negocio y Mensajería (SSOT)
* **`RN-MAS-008` (Sincronización de Firmas en el Acta de Certificación):** El documento PDF del Acta debe incluir el registro fidedigno de los cuatro niveles jerárquicos de firma digital (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP), garantizando la validez probatoria del instrumento previo a la imputación del código contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Toda consulta y descarga del acta PDF registra un evento en el diario inmutable `log_auditoria_descargas`.
* **Mensajes Oficiales:**
  * `MSG-MAS-OPE-002`: *"Hoja de Gestión o Solicitud no válida."*
  * `MSG-MAS-ADM-013`: *"Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."*
  * `MSG-MAS-SUC-012`: *"El Acta de Certificación se generó satisfactoriamente."*

---

## 3. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
Característica: Generación y Descarga de Acta de Certificación OPEX en PDF

  Escenario: Generación y Visualización Exitosa del Acta OPEX (Happy Path)
    Dado que el Gestor de Despliegue visualiza una solicitud de certificación OPEX en la grilla
    Cuando hace clic en el botón "icnDescargarActaPdf"
    Entonces el sistema activa "spnGenerandoPdf", compila el documento en el backend y abre el modal "mdlVisorActaPdfOpex"
    Y despliega en "pnlVisorPdf" el reporte completo con partidas liquidadas de transporte, combinatoria contable OPEX y el detalle de las 4 firmas digitales suscritas segun "RN-MAS-008"
    Y al pulsar "btnDescargarPdfLocal", descarga el archivo "Acta_Certificacion_OPEX_2026-03-00045.pdf" en su equipo

  Escenario: Control de Acceso por Scope Requerido
    Dado que un usuario no cuenta con el scope "mas_despliegue:orden_compra_opex:read_documents"
    Cuando intenta solicitar el flujo binario del acta PDF
    Entonces el sistema rechaza la petición con código HTTP 403 Forbidden y no expone el contenido del documento

  Escenario: Solicitud Inválida o Inexistente
    Dado que el código de solicitud solicitado no existe en base de datos
    Cuando el cliente solicita el acta PDF
    Entonces el sistema devuelve código HTTP 404 Not Found con el mensaje "Hoja de Gestión o Solicitud no válida." segun "MSG-MAS-OPE-002"
```

---

## 4. Especificación Técnica y Arquitectura Cloud

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Endpoint:** `GET /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/acta-pdf`
* **Seguridad:** Bearer Token JWT con scope `mas_despliegue:orden_compra_opex:read_documents`
* **Respuesta Exitosa HTTP 200 (`application/pdf`):**
  * Cabecera `Content-Type: application/pdf`
  * Cabecera `Content-Disposition: inline; filename="Acta_Certificacion_OPEX_2026-03-00045.pdf"`
  * Payload: Stream binario generado en memoria mediante `StreamingResponseBody` a través de OpenPDF / JasperReports.

### 4.2 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor / Admin OC / Contratista (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Replica)
    participant Engine as Report Engine (OpenPDF/Jasper)

    Note over Usuario,Engine: Fase 1: Petición y Consulta de Datos OPEX
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/opex/solicitud/{id}/acta-pdf (JWT)
    APIGW->>MS: Forward request con claims validados (Scope read_documents)
    MS->>DB: Consultar datos de obra, partidas de transporte y firmas digitales (RN-MAS-008)
    alt Solicitud Inexistente
        DB-->>MS: Fila no encontrada
        MS-->>APIGW: 404 Not Found (MSG-MAS-OPE-002)
        APIGW-->>Usuario: 404 Alerta "Hoja de Gestión o Solicitud no válida."
    else Datos Conformes
        DB-->>MS: Dataset consolidado de obra, partidas y firmas
        Note over MS,Engine: Fase 2: Compilación de Documento en Memoria
        MS->>Engine: Compilar plantilla de Acta OPEX con dataset y sellos criptográficos
        Engine-->>MS: Stream binario (application/pdf)
        MS->>DB: INSERT INTO log_auditoria_descargas (RN-GLO-001)
        MS-->>APIGW: 200 OK (Content-Type: application/pdf, Content-Disposition: inline)
        APIGW-->>Usuario: 200 OK (Renderizar en modal pnlVisorPdf o descargar a disco)
    end
```

---

## 5. Matriz de Trazabilidad y Calidad Docs-as-Code

| Elemento Funcional / Criterio | Artefacto Técnico / Implementación | Regla Vinculada | Estado |
|---|---|---|:---:|
| **Compilación Documental en Memoria** | Motor OpenPDF/JasperReports sobre `ByteArrayOutputStream` | `CoE Rendimiento` | Conforme |
| **Estampado de 4 Niveles de Firmas** | Tabla `detalle_obra_firmas` con sellos criptográficos | `RN-MAS-008` | Conforme |
| **Auditoría Inmutable de Descargas** | Inserción en `log_auditoria_descargas` | `RN-GLO-001` | Conforme |
| **Streaming Binario Seguro** | Retorno vía `StreamingResponseBody` con cabecera `inline` | `CoE Seguridad` | Conforme |

