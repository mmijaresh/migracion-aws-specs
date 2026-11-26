---
id: "HU-MAS-027"
title: "Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-021"
successor_stories: []
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-GLO-001"
legacy_reference:
  route: "createOC"
  permission_db_id: 256
  endpoint: "/getActaCertificacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-027`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-CAPEX` (Capacidad 7)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-027` (✅ Entregado)
* **Título de la Historia:** Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Generador de Acta PDF de Certificación (`C_creacion_oc::getActaCertificacion` / `/getActaCertificacion`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Documentación Legal de Actas (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Despliegue, Administrador de OC, Analista GETEC o Contratista EECC (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`, `ROLE_EECC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar el icono de descarga de acta (icono PDF) en la fila de una solicitud de certificación de OC CAPEX, invocar el generador documental para obtener el archivo PDF oficial del Acta de Certificación consolidada conteniendo la liquidación de partidas de mano de obra, los montos valorizados y el estampado gráfico y digital de las firmas de los 4 niveles jerárquicos (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP), visualizándolo en un visor interactivo integrado o descargándolo localmente. (✅ Entregado)
* **Valor / Beneficio (Para):** Disponer del soporte probatorio legal, técnico y financiero indispensable para la auditoría de gasto de capital (`RN-MAS-008`), permitiendo a la empresa colaboradora tramitar el pago de sus valorizaciones y sustentando la conformidad de obra ante los entes de control corporativo y fiscal (`RN-GLO-001`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GESTOR_DESPLIEGUE` (Gestor de Despliegue Móvil)
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_EECC` (Empresa Colaboradora / Contratista)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_capex:read_documents`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnDescargarActaPdf` se encuentra habilitado en solicitudes de certificación (`tipo_solicitud == 3`) que cuentan con acta generada.
  - Al pulsar el botón, se abre el visor `mdlVisorActaPdf` desplegando el documento PDF incrustado mediante un visor PDF nativo o descargándolo directamente según la preferencia configurada.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/capex/solicitud/{codigoSolicitud}/acta-pdf` protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read_documents')")`.
  - Retorna un stream binario con `Content-Type: application/pdf` y cabecera `Content-Disposition: inline; filename="Acta_Certificacion_{codigoSolicitud}.pdf"`.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Generación"]
        start_node(["🟢 Inicio: Clic en icnDescargarActaPdf"]) --> check_auth{"❓ ¿Scope read_documents?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden"]
        check_auth -- "Sí" --> show_spn["⏳ Activar spnGenerandoPdf"]
    end

    subgraph S2 ["2. Compilación Documental en Backend"]
        show_spn --> fetch_solicitud["⚙️ Recuperar Metadatos de Solicitud y Subproyecto"]
        fetch_solicitud --> fetch_partidas["⚙️ Recuperar Partidas de Mano de Obra Liquidadas"]
        fetch_partidas --> fetch_firmas["⚙️ Recuperar Trazas y Firmas Digitales de los 4 Niveles"]
        fetch_firmas --> build_pdf["📄 Compilar PDF con Motor de Reporte (Jasper/OpenPDF)"]
        build_pdf --> stream_pdf["📤 Transmitir Stream Binario al Frontend"]
    end

    subgraph S3 ["3. Visualización y Descarga"]
        stream_pdf --> open_modal["🪟 Abrir Componente mdlVisorActaPdf"]
        open_modal --> render_preview["📋 Desplegar Documento en pnlVisorPdf"]
        render_preview --> user_choice{"❓ Acción del Operador"}
        user_choice -- "Descargar Archivo" --> click_download["👆 Clic en btnDescargarPdfLocal"]
        user_choice -- "Cerrar Visor" --> click_close["👆 Clic en btnCerrarVisorPdf"]
        click_download --> save_file["💾 Guardado de Acta en Disco Local"]
        save_file --> end_node(["🔴 Fin: Documento Descargado"])
        click_close --> end_node
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Descarga y Visor PDF
* **`icnDescargarActaPdf`:**
  - **Tipo / Control:** Botón con icono de documento PDF (`btn-outline-danger` / `mat-icon: picture_as_pdf`).
  - **Disparador:** Clic de usuario en filas de solicitudes de certificación en `tblSolicitudesOcCapex`.
  - **Función:** Invoca la generación del acta y abre el visor interactivo.
* **`mdlVisorActaPdf`:**
  - **Tipo / Control:** Ventana modal emergente de vista previa (`MatDialog` fullscreen o extra-large).
  - **Título:** *"Acta de Certificación de Orden de Compra CAPEX - {codigoSolicitud}"*.
* **`pnlVisorPdf`:**
  - **Tipo / Control:** Contenedor de renderizado de documentos (`<pdf-viewer>` / `<iframe>` seguro con blob URL).
  - **Función:** Despliega visualmente el contenido del PDF con controles de zoom, navegación por páginas y ajuste de ancho.
* **`btnDescargarPdfLocal`:**
  - **Tipo / Control:** Botón de acción primario con icono de guardado (`btn btn-primary`).
  - **Función:** Descarga el archivo `Acta_Certificacion_{codigoSolicitud}.pdf` en el equipo del usuario.
* **`btnCerrarVisorPdf`:**
  - **Tipo / Control:** Botón de cierre (`btn btn-secondary`).
  - **Función:** Cierra la ventana modal liberando la memoria del Blob URL.
* **`spnGenerandoPdf`:**
  - **Tipo / Control:** Spinner de progreso overlay con mensaje *"Generando Acta de Certificación..."*.
* **`tstNotificacionDocumental`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.
  - **Función:** Notifica en caso de errores en la compilación del reporte o descarga exitosa.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-ADM-009` | Identificador de solicitud o datos de hoja de gestión no válidos | `tstNotificacion` | Error | "Hoja de Gestión o Solicitud no válida." |
| `MSG-MAS-ADM-013` | Error en la compilación del documento PDF en el motor de reportes | `tstNotificacionDocumental` | Error Técnico | "Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente." |
| `MSG-MAS-SUC-012` | Generación y descarga satisfactoria del acta | `tstNotificacionDocumental` | Éxito | "El Acta de Certificación se generó satisfactoriamente." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización de Firmas en el Acta de Certificación):** El documento PDF del Acta debe estampar de forma fidedigna los 4 niveles jerárquicos de firma digital (nombres, cargos, marcas temporales y sellos criptográficos), garantizando el valor probatorio del instrumento.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda descarga o consulta del documento de certificación queda registrada en la bitácora de auditoría de seguridad y trazabilidad documental.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Generación y Visualización Exitosa del Acta de Certificación (Happy Path)
* **Dado que** el Gestor de Despliegue visualiza una solicitud de certificación de OC en la grilla,
* **Cuando** hace clic en el botón `icnDescargarActaPdf`,
* **Entonces** el sistema activa `spnGenerandoPdf`, compila el documento en el backend y abre el modal `mdlVisorActaPdf`,
* **Y** despliega en `pnlVisorPdf` el reporte completo con partidas liquidadas, montos totales y el detalle de las 4 firmas digitales suscritas,
* **Y** al pulsar `btnDescargarPdfLocal`, descarga el archivo `Acta_Certificacion_SOC-2026-000456.pdf` en su equipo.

### Escenario 2: Control de Acceso por Scope Requerido
* **Dado que** un usuario no cuenta con el scope `mas_despliegue:orden_compra_capex:read_documents`,
* **Cuando** intenta solicitar el flujo binario del acta PDF,
* **Entonces** el sistema rechaza la petición con código HTTP 403 Forbidden y no expone el contenido del documento.

### Escenario 3: Manejo de Excepción ante Error de Generación
* **Dado que** ocurre un fallo imprevisto en el motor de reportes durante la compilación del PDF,
* **Cuando** el cliente procesa la respuesta de error,
* **Entonces** el sistema cierra el spinner de carga y emite la notificación `"Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."` (`MSG-MAS-ADM-013`).

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de consulta y descarga documental).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `pnl...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_capex:read_documents`).
- [x] Respaldo legal de los 4 niveles de firmas digitales en el documento (`RN-MAS-008`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-ADM-009`, `MSG-MAS-ADM-013`, `MSG-MAS-SUC-012`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-CAPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
