---
id: HU-MAS-027
title: "Especificación Funcional: Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-027 -- Especificación Funcional: Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales

> **Audiencia:** Product Owners, Analistas de Negocio, Especialistas de Gestión Económica, Diseñadores UX/UI y QA Funcionales.  
> **Sistema Origen:** HubLean (+Despliegue) / Módulo Administrativo / Bandeja Orden de Compra CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)  
> **Historia Precursora:** [HU-MAS-021 (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)  
> **Historia Conexa:** [HU-MAS-024 (Certificación Operativa Individual de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-024/HU-MAS-024.md)

---

## 1. Resumen Ejecutivo de la Historia de Usuario

* **Como:** Gestor de Proyectos de Despliegue, Administrador de Órdenes de Compra, Analista de Gestión Económica (GETEC) o Empresa Colaboradora (EECC)
* **Quiero:** Seleccionar la acción de descarga de acta (icono PDF) en la fila de una solicitud de certificación de OC CAPEX, invocar el generador documental para obtener el archivo PDF oficial del Acta de Certificación consolidada conteniendo la liquidación de partidas de mano de obra, los montos valorizados y el estampado gráfico y digital de las firmas de los 4 niveles jerárquicos (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP), visualizándolo en un visor interactivo integrado o descargándolo localmente
* **Para:** Disponer del soporte probatorio legal, técnico y financiero indispensable para la auditoría de gasto de capital (`RN-MAS-008`), permitiendo a la empresa colaboradora tramitar el pago de sus valorizaciones y sustentando la conformidad de obra ante los entes de control corporativo y fiscal (`RN-GLO-001`).

---

## 2. Objetivos y Alcance Funcional

### 2.1 Objetivos de Negocio
* **Soporte Legal y Auditoría Contable:** Proveer un instrumento probatorio oficial con pleno valor legal que certifique la liquidación física y económica de los trabajos ejecutados.
* **Integridad de Firmas Digitales:** Asegurar la visualización fehaciente de las firmas electrónicas y digitales estampadas por los 4 niveles de supervisión jerárquica (`RN-MAS-008`).
* **Autonomía Operativa de Contratistas:** Facilitar a las empresas colaboradoras (EECC) la obtención inmediata del acta requerida para la radicación de facturas comerciales y trámite de la HES en SAP ERP.
* **Experiencia de Usuario Fluida:** Proporcionar un visor embebido de alta fidelidad que permita examinar el documento sin necesidad de abandonar la plataforma, ofreciendo a la vez la opción de descarga a disco local.

### 2.2 Alcance
* **Dentro del Alcance:**
  * Activación del botón de acta (`icnDescargarActaPdf`) en filas de solicitudes de certificación en la bandeja de órdenes de compra CAPEX.
  * Generación en tiempo real del documento PDF consolidado con partidas de baremo, costos unitarios, cantidades ejecutadas, importes subtotales e impuestos.
  * Estampado de sellos digitales y firmas de los 4 niveles (Supervisor EECC, Jefe EECC, Gestor TDP, Jefatura TDP).
  * Diálogo modal interactivo (`mdlVisorActaPdf`) con visor PDF incrustado (`pnlVisorPdf`) que incluye controles de zoom y navegación.
  * Botón de descarga directa (`btnDescargarPdfLocal`) para guardar el archivo localmente con nomenclatura estandarizada (`Acta_Certificacion_{codigoSolicitud}.pdf`).
* **Fuera del Alcance:**
  * Modificación del contenido de las partidas o alteración de montos desde el visor (documento inmutable de solo lectura).
  * Suscripción o firma digital de actas (atendida en el módulo especializado de firma digital de actas).

---

## 3. Perfil de Usuario y Permisos Funcionales

| Rol Funcional | Responsabilidad en el Módulo | Nivel de Acceso y Visibilidad |
|---|---|---|
| **Gestor de Proyectos de Despliegue (`ROLE_GESTOR_DESPLIEGUE`)** | Audita la documentación técnica de entrega de obra y valida la presencia de firmas. | Visualización en visor interactivo y descarga de actas PDF. |
| **Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)** | Verifica el respaldo documental previo o posterior a la certificación contable. | Visualización en visor interactivo y descarga de actas PDF. |
| **Analista de Gestión Económica (`ROLE_GETEC`)** | Examina las valorizaciones y sustentos para conciliar con SAP ERP. | Visualización en visor interactivo y descarga de actas PDF. |
| **Empresa Colaboradora (`ROLE_EECC`)** | Descarga el acta firmada para adjuntarla como sustento de su factura comercial. | Visualización y descarga de actas de sus obras asignadas. |

---

## 4. Flujo de Trabajo Operativo (Workflow Funcional)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Generación"]
        start_node(["🟢 Inicio: Clic en icnDescargarActaPdf"]) --> check_auth{"¿Usuario posee permisos de consulta documental?"}
        check_auth -- "No" --> err_403["🔴 Acceso denegado"]
        check_auth -- "Sí" --> show_spn["⏳ Activar spnGenerandoPdf"]
    end

    subgraph S2 ["2. Compilación del Reporte Oficial"]
        show_spn --> fetch_solicitud["⚙️ Recuperar metadatos de obra y solicitud"]
        fetch_solicitud --> fetch_partidas["⚙️ Consolidar partidas de mano de obra liquidadas"]
        fetch_partidas --> fetch_firmas["⚙️ Cargar sellos y firmas digitales de los 4 niveles (RN-MAS-008)"]
        fetch_firmas --> build_pdf["📄 Compilar documento PDF en motor de reportes"]
    end

    subgraph S3 ["3. Visualización y Descarga"]
        build_pdf --> open_modal["🪟 Desplegar Modal mdlVisorActaPdf"]
        open_modal --> render_preview["📋 Renderizar documento en pnlVisorPdf"]
        render_preview --> user_decision{"¿Acción del usuario?"}
        user_decision -- "Cerrar Visor" --> click_close["👆 Clic en btnCerrarVisorPdf"]
        user_decision -- "Descargar Local" --> click_download["👆 Clic en btnDescargarPdfLocal"]
        click_download --> download_file["💾 Guardar Acta_Certificacion_{codigoSolicitud}.pdf"]
        download_file --> end_node(["🔴 Fin: Documento Descargado"])
        click_close --> end_node
    end
```

---

## 5. Matriz de Componentes y Controles UI (Java/.NET Estándar)

| Identificador de Control | Tipo de Control | Obligatorio | Función Operativa | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| **`icnDescargarActaPdf`** | Botón Icono (PDF Rojo) | Sí | Inicia la generación del acta y solicita la apertura del visor. | Habilitado en la grilla para solicitudes de tipo Certificación que posean acta generada. |
| **`mdlVisorActaPdf`** | Diálogo Modal (MatDialog Extra-Large) | Sí | Ventana maximizada para la visualización segura del documento PDF. | Modal con fondo atenuado, soporte de tecla Escape y botón de cerrar. |
| **`pnlVisorPdf`** | Contenedor de Documento | Sí | Incrusta el visor de PDF mediante Blob URL segura sanitizada. | Renderiza las páginas del documento con soporte nativo de scroll y zoom. |
| **`btnDescargarPdfLocal`** | Botón Primario de Acción | Sí | Descarga el archivo PDF directamente en el equipo del operador. | Dispara la descarga con nombre estandarizado `Acta_Certificacion_{codigoSolicitud}.pdf`. |
| **`btnCerrarVisorPdf`** | Botón de Descarte | No | Cierra la ventana modal del visor. | Libera el recurso Blob de memoria y restablece el foco en la bandeja. |
| **`spnGenerandoPdf`** | Indicador de Progreso / Spinner | No | Informa al usuario que el documento está siendo generado. | Muestra mensaje flotante *"Generando Acta de Certificación..."*. |
| **`tstNotificacionDocumental`** | Toast Flotante | Sí | Despliega avisos informativos o de error en la generación. | Muestra notificaciones temporales de éxito o falla técnica. |

---

## 6. Reglas de Negocio Oficiales Aplicadas (SSOT)

### `RN-MAS-008` [Sincronización de Firmas en el Acta de Certificación]
* El documento PDF del Acta de Certificación debe reflejar con total fidelidad la trazabilidad de las firmas digitales obtenidas en el circuito de aprobación.
* El documento debe incluir de forma mandatoria las firmas de los 4 niveles jerárquicos:
  1. **Supervisor EECC:** Representante técnico del contratista en campo.
  2. **Jefe de Proyecto EECC:** Responsable operativo del contratista.
  3. **Gestor de Despliegue TDP:** Supervisor técnico institucional de Telefónica.
  4. **Jefatura de Despliegue TDP:** Autoridad de control y aprobación final de obra.
* Cada bloque de firma debe estampar el nombre completo, rol, documento de identidad, marca temporal de firma y sello criptográfico de verificación.

### `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional y Consulta Documental]
* Toda invocación de generación, apertura del visor o descarga del documento PDF del acta queda registrada en la bitácora de auditoría del sistema con la identidad del operador, código de solicitud y marca de tiempo.

---

## 7. Matriz de Mensajes al Usuario y Notificaciones

| Código Oficial | Nivel de Severidad | Evento Disparador | Componente Visual | Texto Literal del Mensaje |
|---|:---:|---|---|---|
| **`MSG-MAS-ADM-009`** | Error de Negocio | El código de solicitud no existe o no tiene datos de acta válidos en el sistema. | `tstNotificacionDocumental` (Toast Rojo) | "Hoja de Gestión o Solicitud no válida." |
| **`MSG-MAS-ADM-013`** | Error Técnico | Fallo en el motor de reportes durante la compilación del archivo PDF. | `tstNotificacionDocumental` (Toast Rojo) | "Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente." |
| **`MSG-MAS-SUC-012`** | Éxito Operativo | Compilación y descarga exitosa del Acta de Certificación en PDF. | `tstNotificacionDocumental` (Toast Verde) | "El Acta de Certificación se generó satisfactoriamente." |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-MAS-027 @smoke @happy_path
Scenario: Generación, visualización interactiva y descarga local del Acta de Certificación en PDF
  Given que el Gestor de Despliegue con permisos autorizados visualiza la bandeja de OC CAPEX
  And la solicitud de certificación "2026-03-00089" cuenta con el Acta de Certificación firmada
  When hace clic en el botón "icnDescargarActaPdf"
  Then el sistema muestra el spinner "spnGenerandoPdf"
  And el backend compila el reporte consolidado con las partidas y firmas de los 4 niveles jerárquicos
  And se abre el modal "mdlVisorActaPdf" mostrando el documento en "pnlVisorPdf"
  And al presionar "btnDescargarPdfLocal", el navegador descarga el archivo "Acta_Certificacion_2026-03-00089.pdf"

@HU-MAS-027 @negative @unauthorized
Scenario: Intento de acceso sin permisos de consulta documental
  Given un usuario autenticado sin el permiso correspondiente
  When intenta acceder al enlace de descarga del acta PDF
  Then el sistema rechaza la petición con código de acceso denegado (403 Forbidden)
  And no se expone el documento ni sus metadatos

@HU-MAS-027 @negative @not_found
Scenario: Solicitud con identificador inexistente o sin datos de acta
  Given una petición con código de solicitud inexistente en base de datos
  When se solicita la generación del reporte
  Then el servidor retorna error de no encontrado (404 Not Found)
  And muestra la notificación "Hoja de Gestión o Solicitud no válida." (MSG-MAS-ADM-009)

@HU-MAS-027 @negative @engine_error
Scenario: Manejo de error controlado por fallo en el motor de reportes
  Given un fallo imprevisto en el servicio de compilación documental
  When el sistema procesa la solicitud
  Then oculta el spinner de carga
  And emite la notificación "Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente." (MSG-MAS-ADM-013)
```

---

## 9. Requisitos Funcionales Transversales y Trazabilidad

* **Inmutabilidad Documental:** El acta generada en PDF constituye un instrumento definitivo e inalterable que respalda la liquidación de la orden de compra.
* **Seguridad de Visualización:** El documento debe transmitirse mediante flujos binarios seguros en memoria (sin archivos huérfanos temporales en disco del cliente ni del servidor).
* **Trazabilidad Funcional:** Enlaza directamente con la solicitud certificada en [HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-024/HU-MAS-024.md) y originada en [HU-MAS-021](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md).

---

## 10. Glosario de Términos Funcionales

* **Acta de Certificación:** Instrumento documental que acredita la recepción y conformidad formal de las obras y partidas ejecutadas por una contratista.
* **Firmas Digitales de 4 Niveles:** Protocolo jerárquico que exige la suscripción secuencial del Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP para conferir validez legal a la liquidación.
* **Visor PDF Embebido:** Componente de interfaz que permite inspeccionar y navegar documentos PDF dentro de la aplicación sin recurrir a visores externos.

