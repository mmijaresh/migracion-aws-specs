---
id: HU-MAS-036
title: "Especificación Funcional: Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-036 -- Especificación Funcional: Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Auditores Técnicos (TDP / GETEC / EECC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 8: Inspección de Evidencias AWS S3)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/tablaEvidenciaAws`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso de inspección documental, visualización y descarga segura de evidencias fotográficas, protocolos y sustentos técnicos de ejecución para obras bajo **Órdenes de Compra OPEX** en Más Despliegue. Permite a los Gestores de Despliegue, Auditores de Obra y Administradores de Órdenes de Compra consultar los archivos de sustento cargados por las empresas contratistas y archivados en el repositorio en la nube institucional de Amazon S3, verificando la conformidad física y operativa de las actividades antes de proceder con autorizaciones financieras o certificaciones contables (`RN-MAS-003`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Auditor Técnico o Administrador de Órdenes de Compra (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic sobre el icono de evidencias (carpeta/nube) en cualquier fila de la bandeja de órdenes de compra OPEX, abrir una ventana modal interactiva con la grilla de fotografías y documentos técnicos de la obra, y descargar archivos individuales o el paquete consolidado en ZIP.
* **Para:** Verificar técnica y visualmente la ejecución efectiva de los servicios contratados bajo gasto operativo corriente antes de visar la certificación contable, garantizando la trazabilidad documental y disponibilidad segura en el almacenamiento cloud (`RN-MAS-003`, `RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Gestor de Despliegue** | `ROLE_GESTOR_DESPLIEGUE` | Inspección visual de la ejecución de campo, validación de fotografías y verificación de sustentos de transporte. |
| **Auditor Técnico** | `ROLE_ADMIN_OC` | Auditoría de calidad de las evidencias técnicas previo a la certificación contable de la orden. |
| **Analista GETEC** | `ROLE_GETEC` | Verificación de documentación de respaldo para auditorías financieras y conciliación contable. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y autenticada con permisos de lectura de evidencias documentales de órdenes de compra OPEX.
2. La obra seleccionada debe encontrarse registrada en el sistema de Más Despliegue.

### 3.2 Disparadores
* El usuario hace clic sobre el icono de visualización de evidencias `icnVerEvidenciasAws` (carpeta/nube) en la columna de acciones de una fila dentro de la bandeja OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Consulta"]
        start_node(["🟢 Inicio: Clic en icnVerEvidenciasAws"]) --> open_dialog["🪟 Abrir Diálogo Modal mdlEvidenciasAwsOpex"]
        open_dialog --> show_spn["⏳ Activar Indicador de Carga spnCargandoEvidencias"]
    end

    subgraph S2 ["2. Consulta al Repositorio Cloud"]
        show_spn --> query_s3["⚙️ Consultar catálogo de evidencias archivadas"]
        query_s3 --> generate_urls["🔒 Generar Enlaces de Descarga Segura"]
        generate_urls --> render_grid["📊 Renderizar Grilla tblEvidenciasAwsOpex en el Modal"]
    end

    subgraph S3 ["3. Interacción y Descarga"]
        render_grid --> check_empty{"¿Existen evidencias registradas?"}
        check_empty -- "No" --> show_empty["ℹ️ Mensaje: 'Sin evidencias fotográficas ni técnicas'"]
        check_empty -- "Sí" --> user_choice{"Acción del Auditor"}
        user_choice -- "Descargar Individual" --> click_single["👆 Clic en btnDescargarEvidenciaIndividual"]
        user_choice -- "Descargar Lote ZIP" --> click_zip["👆 Clic en btnDescargarTodasZip"]
        user_choice -- "Cerrar Diálogo" --> click_close["👆 Clic en btnCerrarModalEvidencias"]
        click_single --> download_single["📥 Descarga directa del archivo seleccionado"]
        click_zip --> download_zip["📦 Descarga de paquete consolidado ZIP"]
        download_single --> end_node(["🔴 Fin: Evidencias OPEX Auditadas"])
        download_zip --> end_node
        click_close --> end_node
        show_empty --> end_node
    end
```

---

## 5. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Selección de Obra y Apertura de Diálogo de Evidencias
* **Acción:** El usuario localiza la obra en la bandeja de órdenes de compra OPEX y pulsa el botón `icnVerEvidenciasAws`.
* **Comportamiento UI:** Se abre el diálogo modal de gran formato `mdlEvidenciasAwsOpex`. Mientras el sistema consulta los metadatos de los archivos archivados, se presenta un indicador de carga reactivo (`spnCargandoEvidencias`). El encabezado del modal muestra el código de obra (Itemplan) consultado.

### Paso 2: Renderizado de Metadatos y Verificación de Contenido
* **Acción:** El sistema despliega la grilla interactiva `tblEvidenciasAwsOpex` con las siguientes columnas:
  1. Número correlativo secuencial.
  2. Nombre original del archivo (ej. `FOTO_POSTE_01.JPG`, `PROTOCOLO_OT_02.PDF`).
  3. Fecha y hora de carga.
  4. Tamaño legible del archivo (formateado en KB o MB).
  5. Tipo de evidencia (etiqueta: `FOTOGRAFÍA`, `PROTOCOLO TÉCNICO`, `INFORME`).
  6. Botón de acción para descarga individual (`btnDescargarEvidenciaIndividual`).
* **Regla:** Si la obra no registra evidencias, la grilla se oculta y se presenta el mensaje informativo: *"La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio."* (`MSG-MAS-ADM-014`), deshabilitando el botón de descarga consolidada.

### Paso 3: Descarga Individual o en Paquete Consolidado ZIP
* **Opciones del Usuario:**
  * Si pulsa `btnDescargarEvidenciaIndividual` en una fila, el navegador inicia de inmediato la descarga directa del archivo con enlace seguro temporal.
  * Si pulsa `btnDescargarTodasZip`, el sistema genera en streaming un archivo comprimido consolidado bajo la nomenclatura `Evidencias_OPEX_{itemplan}.zip` y notifica al usuario: *"Se inició la descarga del paquete consolidado de evidencias en formato ZIP."* (`MSG-MAS-SUC-013`).
  * Si pulsa `btnCerrarModalEvidencias` o la tecla `Escape`, el diálogo se cierra retornando al contexto de la bandeja.

---

## 6. Catálogo de Componentes de Interfaz

| Identificador Componente | Tipo de Control | Ubicación / Contexto | Descripción Funcional y Comportamiento |
|---|---|---|---|
| `icnVerEvidenciasAws` | Botón con icono de carpeta/nube | Grilla principal de Bandeja OPEX | Abre el modal interactivo de evidencias `mdlEvidenciasAwsOpex`. |
| `mdlEvidenciasAwsOpex` | Diálogo Modal Interactivo (Grande) | Capa modal (overlay) | Contenedor principal con título, resumen de obra, grilla de evidencias y botones de descarga. |
| `tblEvidenciasAwsOpex` | Grilla de datos paginada | Cuerpo del diálogo | Despliega el catálogo de archivos con metadatos técnicos y acciones. |
| `lblColNumeroEvidencia` | Columna de grilla | `tblEvidenciasAwsOpex` | Índice secuencial de los archivos listados. |
| `lblColNombreArchivo` | Columna de grilla | `tblEvidenciasAwsOpex` | Nombre del archivo con icono según extensión (.jpg, .pdf, .png). |
| `lblColFechaSubida` | Columna de grilla | `tblEvidenciasAwsOpex` | Marca temporal de la carga de la evidencia. |
| `lblColTamanioArchivo` | Columna de grilla | `tblEvidenciasAwsOpex` | Tamaño del archivo formateado en unidades estándar. |
| `lblColTipoEvidencia` | Columna de grilla | `tblEvidenciasAwsOpex` | Badge visual de clasificación de evidencia. |
| `btnDescargarEvidenciaIndividual` | Botón de acción por fila | `tblEvidenciasAwsOpex` | Descarga el archivo específico mediante enlace seguro. |
| `btnDescargarTodasZip` | Botón de acción superior | Encabezado de grilla en modal | Compila y descarga todas las evidencias de la obra en formato ZIP. |
| `btnCerrarModalEvidencias` | Botón de descarte | Pie del diálogo modal | Cierra la ventana modal sin acciones adicionales. |
| `spnCargandoEvidencias` | Indicador de progreso (Spinner) | Diálogo modal | Visible mientras se consultan las evidencias en el repositorio cloud. |
| `tstNotificacionS3` | Notificación flotante (Toast) | Esquina superior derecha | Notifica el inicio de descarga o eventuales fallos de conexión. |

---

## 7. Matriz de Mensajes y Notificaciones al Usuario

| Código de Mensaje | Evento Disparador | Tipo de Mensaje | Texto Literal Desplegado en Interfaz |
|---|---|---|---|
| `MSG-MAS-ADM-014` | Obra sin evidencias cargadas en el repositorio | Información (Azul) | *"La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio."* |
| `MSG-MAS-ADM-015` | Fallo de conexión con el repositorio en la nube o enlace expirado | Error Técnico (Rojo) | *"No fue posible acceder al archivo en el repositorio de evidencias. Intente nuevamente."* |
| `MSG-MAS-SUC-013` | Inicio de descarga del archivo comprimido consolidado | Éxito (Verde) | *"Se inició la descarga del paquete consolidado de evidencias en formato ZIP."* |

---

## 8. Reglas de Negocio Funcionales Vinculadas

* **`RN-MAS-003` (Trazabilidad de Evidencias por Itemplan):** Las evidencias técnicas y fotográficas pertenecen exclusivamente al expediente de la obra identificada por su Itemplan.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda consulta y descarga de sustentos técnicos queda registrada con usuario, fecha y lista de archivos auditados.
* **`RN-GLO-002` (Seguridad en Almacenamiento Cloud):** El acceso a los archivos se realiza bajo enlaces seguros de corta vigencia temporal, garantizando la privacidad de los documentos institucionales.

---

## 9. Escenarios de Aceptación BDD (Gherkin)

### Escenario 1: Consulta y Descarga Exitosa de Evidencia Individual (Happy Path)
* **Dado que** el Auditor Técnico visualiza una solicitud de OC OPEX en la bandeja activa,
* **Cuando** hace clic en el botón `icnVerEvidenciasAws`,
* **Entonces** se despliega el diálogo modal `mdlEvidenciasAwsOpex` con la lista de evidencias fotográficas de la obra,
* **Y** al pulsar `btnDescargarEvidenciaIndividual` sobre el archivo `"INFORME_TRANSPORTE_01.PDF"`,
* **Entonces** el navegador inicia la descarga directa del documento.

### Escenario 2: Descarga Masiva Consolidada en Formato ZIP
* **Dado que** la obra cuenta con múltiples evidencias cargadas en el repositorio,
* **Cuando** el usuario pulsa el botón `btnDescargarTodasZip`,
* **Entonces** el sistema inicia la descarga del archivo `"Evidencias_OPEX_26-4220000002.zip"`,
* **Y** presenta la notificación `MSG-MAS-SUC-013`: *"Se inició la descarga del paquete consolidado de evidencias en formato ZIP."*.

### Escenario 3: Obra sin Evidencias Disponibles
* **Dado que** una obra seleccionada aún no registra evidencias cargadas por la contratista,
* **Cuando** el usuario pulsa `icnVerEvidenciasAws`,
* **Entonces** el modal muestra el mensaje `MSG-MAS-ADM-014`: *"La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio."*,
* **Y** el botón `btnDescargarTodasZip` permanece deshabilitado.

---

## 10. Consideraciones de Usabilidad y Accesibilidad

1. **Previsualización de Documentos:** Los archivos tipo imagen (`.jpg`, `.png`) incluyen un indicador de miniatura al pasar el cursor sobre la fila para agilizar la verificación sin obligar a la descarga.
2. **Formato Amigable de Tamaños:** Los tamaños de archivo se presentan en formato humanizado (`KB` o `MB` con un decimal) en lugar de valores crudos en bytes.
3. **Navegación Fluida por Teclado:** El diálogo modal responde a la tecla `Escape` para un cierre instantáneo y permite recorrer las acciones con la tecla `Tab`.
4. **Streaming en Descargas Pesadas:** La descarga del paquete ZIP se realiza en streaming para evitar retardos perceptibles en el navegador y prevenir bloqueos de memoria.

