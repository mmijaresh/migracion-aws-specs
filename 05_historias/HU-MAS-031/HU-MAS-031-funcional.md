---
id: HU-MAS-031
title: "Especificación Funcional: Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-031 -- Especificación Funcional: Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Negocio (TDP / GETEC / EECC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 3: Consulta y Descarga de Acta de Certificación OPEX)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/getActaCertificacion`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el servicio de generación, visualización interactiva y descarga en formato PDF del **Acta de Certificación de Orden de Compra OPEX** en Más Despliegue. Este instrumento legal consolida la liquidación de partidas de mano de obra de transporte y mantenimiento ejecutadas en campo, los montos valorizados, la imputación contable de la obra y el estampado fidedigno de las firmas digitales aprobadas a lo largo de los cuatro niveles jerárquicos de autorización (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP), en estricto cumplimiento de la regla `RN-MAS-008`.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Administrador de Órdenes de Compra, Analista de Gestión Económica y Finanzas (GETEC) o Contratista (EECC).
* **Quiero:** Hacer clic sobre el icono de documento PDF en una solicitud de certificación OPEX para abrir una ventana modal interactiva con el visor del documento oficial o descargarlo directamente a mi equipo.
* **Para:** Contar con el soporte probatorio y contractual indispensable previo a registrar el código oficial de certificación contable (`HU-MAS-033`), asegurando el respaldo auditado de los servicios prestados ante auditorías internas y habilitando el trámite de pago a favor de la empresa colaboradora (`RN-MAS-008`, `RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones con el Acta |
|---|---|---|
| **Gestor de Despliegue** | `ROLE_GESTOR_DESPLIEGUE` | Consulta y supervisión técnica del acta y verificación de las firmas suscritas. |
| **Administrador de OC** | `ROLE_ADMIN_OC` | Auditoría documental previa al cierre transaccional y certificación contable. |
| **Analista GETEC** | `ROLE_GETEC` | Verificación de los montos valorizados y conciliación contra la contabilidad corporativa. |
| **Contratista EECC** | `ROLE_EECC` | Consulta y descarga del acta legal como constancia de conformidad de obra para facturación. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y tener asignado el permiso de consulta documental sobre la bandeja de Órdenes de Compra OPEX.
2. La solicitud seleccionada debe corresponder a un trámite de certificación (`CERTIFICACIÓN OC`) en estado `PENDIENTE`.
3. El acta debe contar con el circuito de firmas digitales suscrito por los niveles jerárquicos correspondientes (`RN-MAS-008`).

### 3.2 Disparadores
* El usuario pulsa el icono de documento PDF `icnDescargarActaPdf` en la fila de una solicitud de certificación dentro de la grilla de la bandeja OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Generación"]
        start_node(["🟢 Inicio: Clic en icnDescargarActaPdf"]) --> check_auth{"¿Usuario con Permiso Documental?"}
        check_auth -- "No" --> err_auth["🔴 Bloqueo: Notificación 403 Forbidden"]
        check_auth -- "Sí" --> show_spn["⏳ Activar Indicador spnGenerandoPdf"]
    end

    subgraph S2 ["2. Compilación del Documento Legal"]
        show_spn --> fetch_data["⚙️ Recuperar Datos de Obra, Partidas y Firmas Digitales"]
        fetch_data --> check_found{"¿Datos Existentes?"}
        check_found -- "No" --> err_404["⚠️ Notificar: 'Hoja de Gestión o Solicitud no válida'"]
        check_found -- "Sí" --> generate_pdf["📄 Compilar Documento PDF Oficial en Memoria"]
        generate_pdf --> stream_pdf["📤 Transmitir Archivo al Navegador"]
    end

    subgraph S3 ["3. Previsualización y Descarga"]
        stream_pdf --> open_modal["🪟 Desplegar Ventana Modal mdlVisorActaPdfOpex"]
        open_modal --> render_view["📋 Renderizar Documento en pnlVisorPdf"]
        render_view --> user_action{"¿Acción del Operador?"}
        user_action -- "Descargar a Disco" --> click_download["👆 Clic en botón 'Descargar'"]
        user_action -- "Cerrar Visor" --> click_close["👆 Clic en botón 'Cerrar'"]
        click_download --> save_file["💾 Guardado de Acta en el Equipo"]
        save_file --> end_node(["🔴 Fin: Documento Descargado"])
        click_close --> end_node
    end
```

---

## 5. Descripción Detallada del Flujo Funcional

### 5.1 Flujo Principal: Generación y Visualización Exitosa del Acta (Happy Path)
1. **Disparo de la Acción:** En la grilla principal de solicitudes OPEX, el operador localiza una solicitud de certificación y presiona el botón con icono de PDF `icnDescargarActaPdf`.
2. **Activación del Proceso de Generación:** El sistema despliega un indicador visual de progreso (`spnGenerandoPdf`) informando: *"Generando Acta de Certificación OPEX..."*.
3. **Consolidación de Contenidos del Acta:** El sistema consolida en tiempo real:
   - Datos de cabecera: Código de Itemplan, nombre de la obra, zonal, subproyecto, empresa colaboradora y número de Orden de Compra.
   - Imputación contable: Línea OPEX, CECO, Cuenta Contable y Área Funcional.
   - Liquidación de partidas: Detalle de actividades de transporte valorizadas con baremos, precios unitarios pactados, metrados ejecutados y montos subtotales.
   - Sello legal de firmas digitales: Identificación, cargo, fecha, hora y hash criptográfico de los firmantes de los 4 niveles (`RN-MAS-008`).
4. **Apertura de la Ventana Modal:** Se abre el diálogo `mdlVisorActaPdfOpex` y se renderiza el documento completo en el visor interactivo `pnlVisorPdf`.
5. **Descarga Local:** Si el operador requiere almacenar el archivo, pulsa el botón `Descargar` (`btnDescargarPdfLocal`), guardando en su equipo el archivo oficial `Acta_Certificacion_OPEX_{codigoSolicitud}.pdf` y emitiendo la notificación de éxito `MSG-MAS-SUC-012`.
6. **Cierre:** Al presionar `Cerrar` (`btnCerrarVisorPdf`), la modal se cierra liberando los recursos en el navegador.

### 5.2 Flujos Alternativos y Excepcionales
* **FA-1: Solicitud No Encontrada o Identificador Inválido:** Si la solicitud referenciada no existe o contiene un identificador anómalo, el sistema suspende la generación y despliega la alerta `MSG-MAS-OPE-002` (*"Hoja de Gestión o Solicitud no válida."*).
* **FA-2: Error en la Compilación del Documento:** Si ocurre una inconsistencia técnica durante el renderizado del PDF, se interrumpe el proceso y se notifica al usuario con el mensaje `MSG-MAS-ADM-013` (*"Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."*).

---

## 6. Catálogo de Componentes de Interfaz y Comportamiento UI

### 6.1 Controles de Disparo en la Grilla
* **`icnDescargarActaPdf`:** Botón de acción con icono de documento PDF (`btn-outline-danger`). Se muestra habilitado exclusivamente en solicitudes de certificación (`CERTIFICACIÓN OC`).

### 6.2 Componentes de la Ventana Modal (`mdlVisorActaPdfOpex`)
* **`mdlVisorActaPdfOpex`:** Diálogo modal de gran formato con fondo oscurecido y controles de cabecera.
* **`lblTituloModalActa`:** Título dinámico que indica *"Acta de Certificación de Orden de Compra OPEX - {codigoSolicitud}"*.
* **`pnlVisorPdf`:** Contenedor de visualización documental con barra de herramientas integrada (zoom, navegación de páginas e impresión directa).
* **`btnDescargarPdfLocal`:** Botón principal de descarga que transfiere el archivo binario al disco local del usuario.
* **`btnCerrarVisorPdf`:** Botón de acción secundario para desestimar el visor y liberar memoria.
* **`spnGenerandoPdf`:** Indicador visual de progreso con spinner durante la compilación en el servidor.
* **`tstNotificacionDocumental`:** Notificación emergente Toast para avisos de éxito o incidencias operativas.

---

## 7. Reglas de Negocio Aplicables (Glosario SSOT)

* **`RN-MAS-008` (Sincronización de Firmas en el Acta de Certificación):** El documento PDF del Acta de Certificación debe plasmar de forma fidedigna y obligatoria las firmas digitales suscritas de los cuatro niveles de autorización (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP). La ausencia de alguna de las firmas requeridas invalida la emisión del acta oficial e impide el avance hacia la certificación contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Toda generación, apertura en pantalla y descarga a disco del Acta de Certificación OPEX genera un registro inmutable en los diarios de auditoría del sistema con usuario, fecha, hora y dirección IP.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La información compilada en el acta refleja el estado consolidado de la base de datos para impedir inconsistencias de datos concurrentes.

---

## 8. Matriz de Mensajes y Notificaciones

| Código Oficial | Nivel / Tipo | Canal / Componente | Mensaje Literal de Negocio | Causa Disparadora |
|---|---|---|---|---|
| `MSG-MAS-OPE-002` | Error | Notificación Toast | *"Hoja de Gestión o Solicitud no válida."* | El código de solicitud no existe en el sistema o contiene un formato no permitido. |
| `MSG-MAS-ADM-013` | Error Técnico | Notificación Toast | *"Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."* | Fallo interno en el motor de renderizado de reportes. |
| `MSG-MAS-SUC-012` | Éxito | Notificación Toast | *"El Acta de Certificación se generó satisfactoriamente."* | Generación y descarga completada sin incidencias. |

---

## 9. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Generación y Visualización Exitosa del Acta OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue visualiza una solicitud de certificación OPEX en la grilla,
* **Cuando** hace clic en el botón `icnDescargarActaPdf`,
* **Entonces** el sistema activa `spnGenerandoPdf`, compila el documento en el backend y abre el modal `mdlVisorActaPdfOpex`,
* **Y** despliega en `pnlVisorPdf` el reporte completo con partidas liquidadas de transporte, combinatoria contable OPEX y el detalle de las 4 firmas digitales suscritas según `RN-MAS-008`,
* **Y** al presionar `btnDescargarPdfLocal`, descarga el archivo `Acta_Certificacion_OPEX_2026-03-00045.pdf` en su equipo.

### Escenario 2: Control de Acceso por Scope Requerido
* **Dado que** un usuario no cuenta con el permiso de lectura documental sobre solicitudes OPEX,
* **Cuando** intenta solicitar la generación del acta PDF,
* **Entonces** el sistema rechaza la petición con código HTTP 403 Forbidden y no expone el contenido del documento.

### Escenario 3: Solicitud Inválida o Inexistente
* **Dado que** el código de solicitud solicitado no existe en el sistema,
* **Cuando** el usuario solicita el acta PDF,
* **Entonces** el sistema interrumpe la carga y despliega la notificación de error `MSG-MAS-OPE-002` (*"Hoja de Gestión o Solicitud no válida."*).

---

## 10. Dependencias e Impacto Cross-Domain

* **Pre-requisitos Funcionales:**
  * `HU-MAS-029`: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX.
* **Historias Sucesoras Habilitadas:**
  * `HU-MAS-033`: Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable.

