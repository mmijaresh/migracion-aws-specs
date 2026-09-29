---
flow_id: FLUJO-SIT-EXPORTACION-REPORTES
name: Flujo Oficial de Exportación y Descarga de Reportes de Códigos Únicos (Excel y CSV Comprimido ZIP)
domain: sites_inventory
application: Site Inventory / Plan de Obras
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Códigos Únicos / Usuario Autorizado
  - Plataforma Web Sites Inventory Frontend
  - Microservicio Backend (ms-sites-inventory)
  - Motor de Streaming y Generación de Archivos (FastData / S3 / MemoryStream)
---

# Flujo Oficial de Exportación y Descarga de Reportes de Códigos Únicos (Excel y CSV Comprimido ZIP)

> **Identificador del Flujo:** `FLUJO-SIT-EXPORTACION-REPORTES`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Sites Inventory` / `Plan de Obras` (`ms-sites-inventory` / `ms-fastdata`)  
> **Historia de Usuario Asociada:** `HU-SIT-012`  
> **Reglas de Negocio Oficiales:** [`RN-SIT-005`](../../01_glosario/reglas_negocio/sites_inventory.md), [`RN-SIT-078` a `RN-SIT-082`](../../01_glosario/reglas_negocio/sites_inventory.md), [`RN-GLO-002`](../../01_glosario/reglas_negocio/globales.md), [`RN-REP-003`, `RN-REP-004`](../../01_glosario/reglas_negocio/globales.md)  
> **Catálogo de Mensajes:** [`MSG-SIT-INF-001`, `MSG-SIT-INF-002`, `MSG-SIT-INF-008`, `MSG-SIT-ERR-002`, `MSG-SIT-ERR-009`, `MSG-SIT-ERR-068`](../../01_glosario/dominios/sites_inventory.md)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir y estandarizar la secuencia operativa, las compuertas lógicas y el comportamiento transaccional del sistema durante la exportación masiva de Códigos Únicos del inventario en dos modalidades:
1. **Libro Excel (.xlsx):** Estructurado en dos hojas relacionales sincronizadas ("Resumen" y "Propietarios") para análisis analítico offline y gestión gerencial.
2. **Archivos CSV Comprimidos en ZIP (.zip):** Estructurado en dos archivos CSV planos homólogos (`reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`) para transferencia de alta velocidad, bajo consumo de ancho de banda e interoperabilidad con sistemas externos.

### 1.2 Alcance
Aplica a todos los usuarios autenticados que cuenten con el permiso operativo `Visualizar Codigo Unico` o `Exportar Codigo Unico` sobre el módulo de Códigos Únicos (`/uniquecodes/`). El alcance comprende tanto la exportación del catálogo completo (~17,920 sitios registrados) como la exportación delimitada por criterios y filtros dinámicos aplicados en la grilla.

### 1.3 Matriz RACI

| Actividad Operativa | Usuario Gestor | Frontend (Angular) | Backend (ms-sites-inventory) | Motor de Streaming |
| :--- | :---: | :---: | :---: | :---: |
| **Acceso a módulo y aplicación opcional de filtros** | **A / R** | C | I | I |
| **Validación de permisos RBAC y sesión activa** | I | **A / R** | **A / R** | I |
| **Selección de modalidad (Botón EXCEL o Menú ••• -> CSV)**| **A / R** | C | I | I |
| **Emisión de feedback y notificación Toast (MSG-SIT-INF-002)**| I | **A / R** | I | I |
| **Ejecución de consulta cursor/streaming en base de datos** | I | I | **A / R** | C |
| **Construcción de estructuras duales (Resumen + Propietarios)**| I | I | C | **A / R** |
| **Empaquetamiento ZIP y compresión / Formateo XLSX** | I | I | I | **A / R** |
| **Descarga directa en cliente y registro de auditoría** | **A** | **A / R** | **A / R** | I |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph SG_UI ["1. Interfaz de Usuario (Sites Inventory /uniquecodes)"]
        start_node(["🟢 Inicio: Necesidad de Exportar Inventario"])
        step_access["📋 Ingreso al Módulo Códigos Únicos (/uniquecodes)"]
        step_grid["📋 Grilla Carga Registros Iniciales (~17,920 sitios)"]
        step_filter_decision{"¿Aplica filtros de búsqueda en grilla?"}
        step_apply_filters["🔍 Seleccionar Criterios y Clic en 'FILTRAR'"]
        step_filtered_grid["📋 Grilla Actualiza con Universo Delimitado (ej: 3,492 sitios)"]
        step_export_choice{"¿Modalidad de exportación seleccionada?"}
        step_click_excel["🖱️ Clic en Botón Primario 'EXCEL'"]
        step_click_more["🖱️ Clic en Botón Opciones Adicionales ('•••')"]
        step_hover_csv["👁️ Hover en 'Descargar CSV': Ver Tooltip MSG-SIT-INF-008"]
        step_click_csv["🖱️ Clic en 'Descargar CSV'"]
        step_toast_start["ℹ️ Notificación Toast: Generando archivo (MSG-SIT-INF-002)"]
        step_receive_file["💾 Descarga Automática de Archivo en Navegador"]
        end_node(["🔴 Fin: Reporte Descargado Exitosamente"])
    end

    subgraph SG_VALIDATION ["2. Capa de Seguridad y Reglas de Negocio"]
        val_auth{"¿Usuario autenticado y con rol activo? (RN-GLO-002)"}
        val_rbac{"¿Permiso 'Visualizar Codigo Unico' o 'Exportar Codigo Unico'? (RN-SIT-078)"}
        val_segregation["🛡️ Aplicar Segregación por Empresa (RN-SIT-005 / RN-REP-003)"]
        val_count{"¿Universo de registros > 0? (RN-SIT-080)"}
        val_err_empty["ℹ️ Notificar: Sin resultados para exportar (MSG-SIT-INF-001)"]
        val_err_auth["⛔ Acceso Denegado: 403 Forbidden (MSG-SIT-ERR-009)"]
    end

    subgraph SG_BACKEND ["3. Backend y Motor de Streaming (ms-sites-inventory / FastData)"]
        srv_query["⚙️ Consultar Aurora PostgreSQL mediante Cursor / Streaming (RN-SIT-082)"]
        srv_branch{"¿Tipo de Formato?"}
        srv_build_xlsx["📊 Generar Workbook XLSX: Hoja 1 'Resumen' + Hoja 2 'Propietarios'"]
        srv_build_csv["📄 Generar CSV 1 'Resumen' + CSV 2 'Propietarios' (RN-SIT-079)"]
        srv_zip["🗜️ Empaquetar en Contenedor Comprimido .zip (RN-SIT-081)"]
        srv_stream_out["🚀 Transmitir Stream Binario a Response HTTP"]
        srv_audit["📝 Registrar Log de Auditoría de Exportación"]
        srv_error["❌ Manejo de Excepción / Timeout (MSG-SIT-ERR-068)"]
    end

    start_node --> step_access
    step_access --> step_grid
    step_grid --> step_filter_decision

    step_filter_decision -- "Sí" --> step_apply_filters
    step_apply_filters --> step_filtered_grid
    step_filtered_grid --> step_export_choice

    step_filter_decision -- "No" --> step_export_choice

    step_export_choice -- "Opción A: Excel" --> step_click_excel
    step_export_choice -- "Opción B: CSV Comprimido" --> step_click_more
    step_click_more --> step_hover_csv
    step_hover_csv --> step_click_csv

    step_click_excel --> val_auth
    step_click_csv --> val_auth

    val_auth -- "No" --> val_err_auth
    val_auth -- "Sí" --> val_rbac

    val_rbac -- "No" --> val_err_auth
    val_rbac -- "Sí" --> val_segregation

    val_segregation --> val_count
    val_count -- "0 Registros" --> val_err_empty
    val_count -- "> 0 Registros" --> step_toast_start

    step_toast_start --> srv_query
    srv_query --> srv_branch

    srv_branch -- "EXCEL" --> srv_build_xlsx
    srv_build_xlsx --> srv_stream_out

    srv_branch -- "CSV / ZIP" --> srv_build_csv
    srv_build_csv --> srv_zip
    srv_zip --> srv_stream_out

    srv_query -. "Error o Timeout" .-> srv_error

    srv_stream_out --> step_receive_file
    step_receive_file --> srv_audit
    srv_audit --> end_node
```

---

## 3. Descripción Funcional de las Fases del Proceso

### Fase 1: Acceso, Navegación y Delimitación de Criterios
1. El usuario autenticado accede al módulo **Códigos Únicos** (`https://siteinventory.plandeobras.com/uniquecodes/`).
2. La grilla inicial renderiza los primeros registros con paginación y presenta en la barra superior el universo total (~17,920 sitios).
3. **Escenario Sin Filtros:** Si el usuario no aplica filtros, el requerimiento de exportación asumirá la totalidad del inventario al que el usuario tenga acceso según su pertenencia institucional (`RN-SIT-005` / `RN-SIT-080`).
4. **Escenario Con Filtros:** El usuario puede seleccionar filtros dinámicos (Tipo de estación, Estado Global, Operatividad Global, Renta, Fechas de tráfico) y pulsar el botón **FILTRAR**. La grilla recalcula los resultados reduciendo el universo (ej: a 3,492 registros), el cual delimita la descarga posterior (`RN-SIT-080`).

### Fase 2: Selección del Mecanismo de Descarga
El sistema provee dos vías mutuamente excluyentes en interfaz:
- **Vía A — Descarga Directa Excel (.xlsx):**
  - El usuario pulsa directamente el botón primario **EXCEL** en la cabecera.
  - El frontend emite la petición GET/POST hacia el endpoint de exportación Excel enviando el payload de filtros activos.
- **Vía B — Descarga CSV Ligero Comprimido (.zip):**
  - El usuario hace clic en el botón de opciones adicionales (`•••`) junto al botón Excel.
  - Se despliega el menú contextual. Al posar el cursor sobre **"Descargar CSV"**, se activa el tooltip informativo `MSG-SIT-INF-008`: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"*.
  - Al hacer clic, el frontend despacha la solicitud de exportación CSV/ZIP con los mismos parámetros de filtrado activos.

### Fase 3: Validación, Autorización y Feedback Inmediato
1. El sistema valida los permisos RBAC (`RN-SIT-078`): el usuario debe contar con el permiso `Visualizar Codigo Unico` o `Exportar Codigo Unico`.
2. Aplica la segregación institucional (`RN-SIT-005`): contratistas externos solo reciben sitios de su propiedad o asignación.
3. El frontend muestra de inmediato la notificación Toast `MSG-SIT-INF-002` (*"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."*), manteniendo la grilla interactiva y disponible sin congelar el navegador.
4. Si la consulta devuelve 0 registros con los filtros seleccionados, se cancela la generación emitiendo `MSG-SIT-INF-001`.

### Fase 4: Procesamiento por Streaming y Empaquetamiento
1. El microservicio backend (`ms-sites-inventory`) ejecuta la consulta utilizando cursores de base de datos (`ResultSet` con fetch size controlado) para no sobrecargar el heap (`RN-SIT-082`).
2. Procesa simultáneamente los dos bloques de datos vinculados por `Codigo Unico` (`RN-SIT-079`):
   - **Bloque 1 ("Resumen"):** 45 atributos técnicos, geográficos, de torre y operacionales.
   - **Bloque 2 ("Propietarios"):** 48 atributos de titularidad, contratos, rentas y suministros eléctricos.
3. **Generación según modalidad:**
   - **Para Excel:** Construye un libro de cálculo `.xlsx` con dos hojas ("Resumen" y "Propietarios").
   - **Para CSV / ZIP:** Genera dos streams CSV (`reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`) y los comprime al vuelo en un archivo `.zip` (`RN-SIT-081`).
4. Envía el flujo binario con las cabeceras HTTP `Content-Disposition: attachment; filename="reporte-codigos-unicos-..."` y `Content-Type` correspondiente.
5. El navegador dispara la descarga local del archivo.
6. Se registra el evento en la bitácora de auditoría con identificación de usuario, IP, filtros utilizados, formato seleccionado y total de registros exportados.
