---
id: "HU-MAS-028"
title: "Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3"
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
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "createOC"
  permission_db_id: 256
  endpoint: "/tablaEvidenciaAws"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-028`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-CAPEX` (Capacidad 8)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-028` (✅ Entregado)
* **Título de la Historia:** Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3 (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Modal de Evidencias Técnicas en AWS S3 (`C_creacion_oc::tablaEvidenciaAws` / `/tablaEvidenciaAws`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Auditoría de Evidencias AWS S3 (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Despliegue, Auditor Técnico o Administrador de OC (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar el icono de evidencias (carpeta/nube) sobre una fila de la bandeja de OC CAPEX, abrir una ventana modal interactiva que liste todas las fotografías, planos y archivos técnicos de sustento de ejecución de la obra alojados en Amazon S3, visualizando metadatos (nombre de archivo, fecha de subida, tamaño en bytes y miniatura de previsualización), y contar con opciones de descarga directa individual mediante URLs presignadas o descarga masiva del repositorio en un paquete comprimido ZIP. (✅ Entregado)
* **Valor / Beneficio (Para):** Verificar técnica y visualmente la ejecución física real de las partidas liquidadas en la estación móvil antes de autorizar la conciliación de costos o la certificación contable, garantizando la inmutabilidad y disponibilidad de las evidencias en el almacenamiento cloud de AWS (`RN-GLO-001`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GESTOR_DESPLIEGUE` (Gestor de Proyectos de Despliegue Móvil)
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_capex:read_evidences`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnVerEvidenciasAws` en la grilla abre el componente dialog `mdlEvidenciasAws` (`MatDialog`), invocando de forma reactiva la lista de evidencias y desplegando `spnCargandoEvidencias`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3` protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read_evidences')")`.
  - Integración nativa con Amazon S3 Client (AWS SDK v2 Java) generando URLs presignadas con expiración temporal de 15 minutos (`S3Presigner`) para salvaguardar la privacidad de los buckets.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Consulta"]
        start_node(["🟢 Inicio: Clic en icnVerEvidenciasAws"]) --> check_auth{"❓ ¿Scope read_evidences?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden"]
        check_auth -- "Sí" --> open_dialog["🪟 Abrir Componente mdlEvidenciasAws"]
        open_dialog --> show_spn["⏳ Activar spnCargandoEvidencias"]
    end

    subgraph S2 ["2. Consulta a Repositorio Cloud AWS S3"]
        show_spn --> query_s3["⚙️ Consultar tabla siom_obra_evidencias y prefijos S3"]
        query_s3 --> generate_urls["🔒 Generar URLs Presignadas con expiración de 15 min"]
        generate_urls --> render_grid["📊 Renderizar tblEvidenciasAws en el Modal"]
    end

    subgraph S3 ["3. Interacción y Descarga"]
        render_grid --> check_empty{"❓ ¿Existen evidencias registradas?"}
        check_empty -- "No" --> show_empty["ℹ️ MSG-MAS-ADM-014: Sin evidencias fotográficas cargadas"]
        check_empty -- "Sí" --> user_choice{"❓ Acción del Auditor"}
        user_choice -- "Descargar Archivo Individual" --> click_single["👆 Clic en btnDescargarEvidenciaIndividual"]
        user_choice -- "Descargar Lote Completo ZIP" --> click_zip["👆 Clic en btnDescargarTodasZip"]
        user_choice -- "Cerrar Diálogo" --> click_close["👆 Clic en btnCerrarModalEvidencias"]
        click_single --> download_single["📥 Descarga de archivo mediante URL presignada"]
        click_zip --> download_zip["📦 Compilación y descarga de archivo ZIP con evidencias"]
        download_single --> end_node(["🔴 Fin: Evidencias Auditadas"])
        download_zip --> end_node
        click_close --> end_node
        show_empty --> end_node
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de Exploración de Evidencias
* **`icnVerEvidenciasAws`:**
  - **Tipo / Control:** Botón con icono de carpeta o nube (`btn-outline-info` / `mat-icon: cloud_download`).
  - **Disparador:** Clic de usuario en filas de la grilla principal `tblSolicitudesOcCapex`.
  - **Función:** Abre el modal de exploración `mdlEvidenciasAws`.
* **`mdlEvidenciasAws`:**
  - **Tipo / Control:** Diálogo modal interactivo de gran formato (`MatDialog` size `lg`).
  - **Título:** *"Repositorio de Evidencias Fotográficas y Técnicas (AWS S3) - Obra {itemplan}"*.
* **`tblEvidenciasAws`:**
  - **Tipo / Control:** Grilla de datos paginada (`MatTable`).
  - **Columnas de la Grilla:**
    - `lblColNumeroEvidencia`: Índice secuencial (1..N).
    - `lblColNombreArchivo`: Nombre original del archivo (ej. `EVIDENCIA_TORRE_01.JPG`).
    - `lblColFechaSubida`: Marca temporal de carga en el sistema móvil.
    - `lblColTamanioArchivo`: Tamaño formateado del archivo (ej. `2.4 MB`).
    - `lblColTipoEvidencia`: Badge descriptivo (ej. `FOTOGRAFIA`, `ACTA_CAMPO`, `PROTOCOLO`).
    - `lblColAccionEvidencia`: Botón con icono de descarga directa `btnDescargarEvidenciaIndividual`.
* **`btnDescargarEvidenciaIndividual`:**
  - **Tipo / Control:** Botón de acción por fila (`btn btn-sm btn-outline-primary`).
  - **Función:** Abre o descarga el archivo específico utilizando la URL presignada de S3.
* **`btnDescargarTodasZip`:**
  - **Tipo / Control:** Botón de acción superior con icono de compresión (`btn btn-success`).
  - **Función:** Empaqueta y descarga la totalidad de archivos de sustento en un único archivo comprimido `Evidencias_{itemplan}.zip`.
* **`btnCerrarModalEvidencias`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-secondary`).
  - **Función:** Cierra la ventana modal.
* **`spnCargandoEvidencias`:**
  - **Tipo / Control:** Spinner de progreso overlay.
  - **Función:** Se muestra mientras se consultan los metadatos en AWS S3.
* **`tstNotificacionS3`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.
  - **Función:** Informa errores de conexión con el bucket o inicio de descargas.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-ADM-014` | Obra sin evidencias cargadas en el repositorio S3 | `mdlEvidenciasAws` | Información | "La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio." |
| `MSG-MAS-ADM-015` | Error al conectar con el servicio Amazon S3 o URL presignada expirada | `tstNotificacionS3` | Error Técnico | "No fue posible acceder al archivo en el repositorio de evidencias. Intente nuevamente." |
| `MSG-MAS-SUC-013` | Inicio de descarga del paquete comprimido de evidencias | `tstNotificacionS3` | Éxito | "Se inició la descarga del paquete consolidado de evidencias en formato ZIP." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Trazabilidad de Evidencias por Itemplan):** Todas las evidencias fotográficas y documentales están unívocamente indexadas bajo el prefijo del Itemplan en el bucket S3 corporativo de Más Despliegue.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda descarga y visualización de archivos de sustento audita la identidad del operador y la fecha de acceso.
* **`RN-GLO-002` (Seguridad en Almacenamiento Cloud):** El acceso a los objetos en Amazon S3 se realiza exclusivamente mediante tokens presignados de corta duración (TTL 15 min), sin exposición pública de credenciales ni buckets.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Consulta y Descarga Exitosa de Evidencias en AWS S3 (Happy Path)
* **Dado que** el Auditor Técnico visualiza una solicitud de OC en la bandeja principal,
* **Cuando** hace clic en el botón `icnVerEvidenciasAws`,
* **Entonces** el sistema abre `mdlEvidenciasAws`, activa `spnCargandoEvidencias` y consulta las rutas en Amazon S3,
* **Y** despliega en `tblEvidenciasAws` la lista de archivos fotográficos con sus nombres, fechas y tamaños,
* **Y** al pulsar `btnDescargarEvidenciaIndividual`, descarga el archivo seleccionado mediante la URL presignada.

### Escenario 2: Descarga Masiva de Evidencias en Paquete ZIP
* **Dado que** la obra cuenta con múltiples fotografías de sustento en el repositorio,
* **Cuando** el usuario pulsa el botón `btnDescargarTodasZip`,
* **Entonces** el backend empaqueta los archivos de forma asíncrona,
* **Y** descarga el archivo `Evidencias_26-4220000002.zip` en el navegador del operador.

### Escenario 3: Manejo de Solicitud sin Evidencias Cargadas
* **Dado que** una obra recién registrada aún no cuenta con fotografías subidas por la contrata,
* **Cuando** el usuario intenta consultar sus evidencias,
* **Entonces** el modal muestra el mensaje informativo `"La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio."` (`MSG-MAS-ADM-014`) con los botones de descarga deshabilitados.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de auditoría documental S3).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `tbl...`, `lbl...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_capex:read_evidences`) y URLs presignadas S3 (TTL 15 min).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-ADM-014`, `MSG-MAS-ADM-015`, `MSG-MAS-SUC-013`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-CAPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
