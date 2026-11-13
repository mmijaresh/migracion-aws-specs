---
id: HU-MAS-028
title: "Especificación Funcional: Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-028 -- Especificación Funcional: Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3

> **Audiencia:** Product Owners, Analistas de Negocio, Supervisores de Campo, Diseñadores UX/UI y QA Funcionales.  
> **Sistema Origen:** HubLean (+Despliegue) / Módulo Administrativo / Bandeja Orden de Compra CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)  
> **Historia Precursora:** [HU-MAS-021 (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)  
> **Historias Conexas:** [HU-MAS-022 (Auditoría Modal de Detalle de Obra y POs)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-022/HU-MAS-022.md), [HU-MAS-027 (Acta de Certificación en PDF)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-027/HU-MAS-027.md)

---

## 1. Resumen Ejecutivo de la Historia de Usuario

* **Como:** Gestor de Proyectos de Despliegue, Auditor Técnico o Administrador de Órdenes de Compra
* **Quiero:** Seleccionar el icono de evidencias (carpeta/nube) sobre una fila de la bandeja de órdenes de compra CAPEX, abrir una ventana modal interactiva que liste todas las fotografías, protocolos y archivos técnicos de sustento de ejecución de la obra alojados en el almacenamiento cloud de AWS, visualizando metadatos (nombre de archivo, fecha de subida, tamaño en bytes y miniatura de previsualización), y contar con opciones de descarga directa individual mediante URLs seguras temporales o descarga masiva del repositorio en un paquete comprimido ZIP
* **Para:** Verificar técnica y visualmente la ejecución física real de las partidas liquidadas en la estación móvil antes de autorizar la conciliación de costos o la certificación contable, garantizando la inmutabilidad y disponibilidad de las evidencias en el almacenamiento cloud (`RN-MAS-003`, `RN-GLO-001`).

---

## 2. Objetivos y Alcance Funcional

### 2.1 Objetivos de Negocio
* **Auditoría Visual de Obra:** Permitir a los gestores y auditores inspeccionar el respaldo fotográfico real de las partidas de mano de obra (zanjas, canalizaciones, cableados, torres y antenas) antes de aprobar desembolsos de capital.
* **Seguridad en Acceso a Repositorios:** Garantizar que los archivos técnicos se consulten mediante enlaces seguros temporales que expiran automáticamente, resguardando la privacidad y seguridad corporativa (`RN-GLO-002`).
* **Eficiencia en Descargas:** Ofrecer tanto la descarga individual de fotos específicas como la exportación masiva de todo el expediente en un archivo ZIP consolidado.
* **Integridad del Expediente:** Vincular unívocamente las fotografías y documentos técnicos a su Itemplan correspondiente (`RN-MAS-003`).

### 2.2 Alcance
* **Dentro del Alcance:**
  * Botón de acción (`icnVerEvidenciasAws`) en cada fila de la grilla de la bandeja de órdenes de compra CAPEX.
  * Diálogo modal interactivo (`mdlEvidenciasAws`) con título indicando el código de obra (Itemplan).
  * Grilla paginada de evidencias (`tblEvidenciasAws`) que despliega nombre de archivo, fecha de subida, tamaño formateado y tipo de evidencia.
  * Descarga individual mediante enlace directo seguro (`btnDescargarEvidenciaIndividual`).
  * Descarga masiva empaquetada en formato ZIP (`btnDescargarTodasZip`).
  * Mensaje de aviso cuando la obra no registre fotografías aún (`MSG-MAS-ADM-014`).
* **Fuera del Alcance:**
  * Carga, edición o eliminación de fotografías desde este módulo (la carga se realiza desde la aplicación móvil de campo o módulo de supervisión técnica).

---

## 3. Perfil de Usuario y Permisos Funcionales

| Rol Funcional | Responsabilidad en el Módulo | Nivel de Acceso y Visibilidad |
|---|---|---|
| **Gestor de Proyectos de Despliegue (`ROLE_GESTOR_DESPLIEGUE`)** | Supervisa la calidad física y técnica de los trabajos entregados por la contrata. | Consulta de evidencias, previsualización y descarga individual o masiva ZIP. |
| **Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)** | Valida el cumplimiento documental antes de atender solicitudes de compra. | Consulta de evidencias y descarga para cotejo con partidas liquidadas. |
| **Analista de Gestión Económica (`ROLE_GETEC`)** | Audita las valorizaciones previo a la certificación contable. | Consulta de evidencias y descarga de respaldos para auditoría de inversiones. |

---

## 4. Flujo de Trabajo Operativo (Workflow Funcional)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Consulta"]
        start_node(["🟢 Inicio: Clic en icnVerEvidenciasAws"]) --> check_auth{"¿Usuario posee permisos de consulta de evidencias?"}
        check_auth -- "No" --> err_403["🔴 Acceso denegado"]
        check_auth -- "Sí" --> open_modal["🪟 Desplegar Modal mdlEvidenciasAws"]
        open_modal --> show_spn["⏳ Activar spnCargandoEvidencias"]
    end

    subgraph S2 ["2. Carga de Repositorio Cloud AWS"]
        show_spn --> fetch_metadata["⚙️ Consultar metadatos de evidencias por Itemplan"]
        fetch_metadata --> generate_urls["🔒 Generar enlaces seguros temporales (TTL 15 min)"]
        generate_urls --> render_grid["📊 Renderizar tblEvidenciasAws en el Modal"]
    end

    subgraph S3 ["3. Auditoría y Descarga"]
        render_grid --> check_empty{"¿Existen evidencias registradas en la obra?"}
        check_empty -- "No" --> show_empty["ℹ️ MSG-MAS-ADM-014: Sin evidencias fotográficas cargadas"]
        check_empty -- "Sí" --> user_choice{"¿Acción del auditor?"}
        user_choice -- "Descargar Archivo Individual" --> click_single["👆 Clic en btnDescargarEvidenciaIndividual"]
        user_choice -- "Descargar Paquete ZIP" --> click_zip["👆 Clic en btnDescargarTodasZip"]
        user_choice -- "Cerrar Modal" --> click_close["👆 Clic en btnCerrarModalEvidencias"]
        click_single --> download_single["📥 Descarga de archivo específico"]
        click_zip --> download_zip["📦 Descarga de archivo Evidencias_{itemplan}.zip"]
        download_single --> end_node(["🔴 Fin: Evidencias Consultadas"])
        download_zip --> end_node
        click_close --> end_node
        show_empty --> end_node
    end
```

---

## 5. Matriz de Componentes y Controles UI (Java/.NET Estándar)

| Identificador de Control | Tipo de Control | Obligatorio | Función Operativa | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| **`icnVerEvidenciasAws`** | Botón Icono (Nube / Carpeta) | Sí | Abre el diálogo modal de exploración de evidencias de la obra. | Habilitado en la grilla para todas las obras con Itemplan asociado. |
| **`mdlEvidenciasAws`** | Diálogo Modal (MatDialog Tamaño Grande) | Sí | Ventana interactiva para la exploración y auditoría de archivos de sustento. | Backdrop oscuro, centrado en pantalla y soporte para tecla Escape. |
| **`tblEvidenciasAws`** | Grilla de Datos Paginada | Sí | Despliega el listado de archivos de sustento registrados para la obra. | Paginación local, ordenamiento por fecha y columnas de metadatos. |
| **`lblColNombreArchivo`** | Columna Grilla | No | Muestra el nombre original del archivo (ej. `EVIDENCIA_TORRE_01.JPG`). | Texto con tipografía monoespaciada para legibilidad. |
| **`lblColFechaSubida`** | Columna Grilla | No | Presenta la fecha y hora en que la fotografía fue subida desde campo. | Formato fecha estándar `DD/MM/YYYY HH:mm`. |
| **`lblColTamanioArchivo`** | Columna Grilla | No | Indica el tamaño del archivo formateado (ej. `2.4 MB`, `850 KB`). | Texto alineado a la derecha. |
| **`lblColTipoEvidencia`** | Columna Grilla | No | Badge tipificado del tipo de entregable (ej. `FOTOGRAFIA`, `PROTOCOLO`). | Badge visual coloreado según el tipo. |
| **`btnDescargarEvidenciaIndividual`** | Botón Icono por Fila | Sí | Inicia la descarga del archivo seleccionado mediante el enlace temporal. | Invoca la descarga directa en nueva pestaña o descarga forzada. |
| **`btnDescargarTodasZip`** | Botón Primario de Acción | Sí | Descarga la totalidad de archivos de sustento en un único archivo ZIP. | Estilo `btn-success`; muestra spinner mientras se compila el archivo comprimido. |
| **`btnCerrarModalEvidencias`** | Botón de Descarte | No | Cierra el diálogo modal de evidencias. | Cierra el diálogo y restablece el foco en la bandeja principal. |
| **`spnCargandoEvidencias`** | Indicador de Progreso / Spinner | No | Informa al usuario que se están consultando las evidencias en la nube. | Bloquea la grilla mientras el backend genera los enlaces seguros. |
| **`tstNotificacionS3`** | Toast Flotante | Sí | Despliega notificaciones de estado de descarga o errores técnicos. | Muestra notificaciones temporales de 4 segundos. |

---

## 6. Reglas de Negocio Oficiales Aplicadas (SSOT)

### `RN-MAS-003` [Trazabilidad de Evidencias por Itemplan]
* Todas las fotografías, planos y actas de campo deben estar estricta e inmutablemente asociadas al identificador unívoco de la obra (Itemplan).
* Se prohíbe mezclar o exponer evidencias entre distintas obras o solicitudes.

### `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional y Consulta Documental]
* Toda consulta, visualización y descarga de evidencias genera una traza en la bitácora de auditoría con la identidad del operador (`preferred_username`), el código de Itemplan y la fecha/hora exacta.

### `RN-GLO-002` [Seguridad en Almacenamiento Cloud y Enlaces Temporales]
* Los objetos alojados en el almacenamiento cloud de AWS se protegen contra accesos no autorizados mediante enlaces seguros temporales que expiran a los 15 minutos de su generación (TTL = 900 s).
* Bajo ninguna circunstancia se expondrán buckets públicos o credenciales directas en el frontend.

---

## 7. Matriz de Mensajes al Usuario y Notificaciones

| Código Oficial | Nivel de Severidad | Evento Disparador | Componente Visual | Texto Literal del Mensaje |
|---|:---:|---|---|---|
| **`MSG-MAS-ADM-014`** | Información | La obra consultada no registra fotografías ni archivos técnicos en el repositorio. | `mdlEvidenciasAws` (Panel Central) | "La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio." |
| **`MSG-MAS-ADM-015`** | Error Técnico | Fallo de conexión con el repositorio en la nube o enlace expirado. | `tstNotificacionS3` (Toast Rojo) | "No fue posible acceder al archivo en el repositorio de evidencias. Intente nuevamente." |
| **`MSG-MAS-SUC-013`** | Éxito Operativo | Inicio de la descarga del archivo ZIP consolidado de evidencias. | `tstNotificacionS3` (Toast Verde) | "Se inició la descarga del paquete consolidado de evidencias en formato ZIP." |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-MAS-028 @smoke @happy_path
Scenario: Consulta y descarga individual exitosa de evidencias fotográficas en AWS S3
  Given que el Auditor Técnico con permisos autorizados visualiza la bandeja de OC CAPEX
  And la obra "24-001234-CAPEX" registra archivos fotográficos en el repositorio cloud
  When hace clic en el botón "icnVerEvidenciasAws"
  Then el sistema abre el diálogo modal "mdlEvidenciasAws" y activa "spnCargandoEvidencias"
  And despliega en "tblEvidenciasAws" la lista de archivos con sus nombres, fechas y tamaños
  And al presionar "btnDescargarEvidenciaIndividual", el navegador descarga el archivo seleccionado directamente

@HU-MAS-028 @export @zip_download
Scenario: Descarga consolidada de evidencias en paquete comprimido ZIP
  Given el modal "mdlEvidenciasAws" abierto con múltiples archivos de sustento listados
  When el analista pulsa el botón "btnDescargarTodasZip"
  Then el sistema muestra la notificación "Se inició la descarga del paquete consolidado de evidencias en formato ZIP." (MSG-MAS-SUC-013)
  And el navegador inicia la descarga del archivo "Evidencias_24-001234-CAPEX.zip"

@HU-MAS-028 @negative @no_evidences
Scenario: Manejo de obra sin evidencias cargadas en el repositorio
  Given una obra recién aperturada sin fotografías subidas en campo
  When el usuario intenta consultar sus evidencias
  Then el modal despliega el mensaje informativo "La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio." (MSG-MAS-ADM-014)
  And los botones de descarga permanecen inhabilitados

@HU-MAS-028 @negative @forbidden_access
Scenario: Denegación de acceso por falta de permisos de auditoría documental
  Given un usuario autenticado sin permisos de consulta de evidencias
  When intenta acceder a la funcionalidad de evidencias
  Then el sistema rechaza la petición con código de acceso denegado (403 Forbidden)
  And no se exponen enlaces de descarga ni metadatos de los archivos
```

---

## 9. Requisitos Funcionales Transversales y Trazabilidad

* **Protección de Datos en Tránsito:** Toda transmisión de archivos se realiza a través de conexiones cifradas TLS 1.3 con URLs presignadas HTTPS.
* **Trazabilidad Funcional:** Enlaza directamente con la orden de compra en la bandeja principal ([HU-MAS-021](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)).

---

## 10. Glosario de Términos Funcionales

* **Evidencias de Obra:** Fotografías, protocolos de prueba, certificados de calibración y planos de replanteo subidos por las cuadrillas en campo como respaldo físico de los trabajos realizados.
* **URL Presignada:** Enlace web seguro y temporal generado criptográficamente que otorga permiso de descarga a un objeto específico en Amazon S3 durante un período limitado de tiempo (15 minutos).
* **Paquete ZIP de Evidencias:** Archivo comprimido que agrupa todas las fotografías y documentos técnicos de una obra para facilitar su descarga masiva.

