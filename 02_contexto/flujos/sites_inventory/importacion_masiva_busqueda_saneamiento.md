---
flow_id: FLUJO-SIT-IMPORTACION-MASIVA-BYS
name: Flujo Oficial de Importación Masiva en 3 Pasos de Búsqueda y Saneamiento
domain: sites_inventory
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Planificador de Red / Administrador de B&S
  - Wizard Frontend (React / Material Tailwind)
  - Microservicio Sites Inventory (ms-sites-inventory)
  - Base de Datos Transaccional (PostgreSQL Aurora) y Logs de Auditoría
---

# Flujo Oficial de Importación Masiva en 3 Pasos de Búsqueda y Saneamiento

> **Identificador del Flujo:** `FLUJO-SIT-IMPORTACION-MASIVA-BYS`  
> **Dominio de Negocio:** `sites_inventory` (Subdominio: `busqueda_y_saneamiento` / Operaciones Masivas)  
> **Sistema Orquestador:** `Sites Inventory` / `Plan de Obras`  
> **Microservicio Backend:** `ms-sites-inventory` (`UniqueCodeBSMassiveController`)  
> **Reglas de Negocio Asociadas:** `RN-SIT-019`, `RN-SIT-021`, `RN-SIT-032`, `RN-SIT-033`, `RN-SIT-034`, `RN-SIT-035`, `RN-SIT-036`, `RN-GLO-001`, `RN-GLO-004`, `RN-GLO-005`  
> **Catálogo de Mensajes:** `MSG-SIT-SUC-003`, `MSG-SIT-SUC-011`, `MSG-SIT-ERR-007`, `MSG-SIT-ERR-015`, `MSG-SIT-ERR-016`, `MSG-SIT-ERR-017`, `MSG-SIT-ERR-018`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Estandarizar y formalizar el procedimiento sistémico y operativo para la carga masiva, verificación, validación fila a fila y persistencia transaccional de las 8 operaciones en lote del subdominio de Búsqueda y Saneamiento (B&S):
1. Alta masiva Plan de Obra EBC (`crear-plan-obras`)
2. Alta masiva Plan de Obra HBTS (`crear-plan-obras-hbts`)
3. Alta masiva Reubicación EBC (`crear-plan-obras-reubicacion`)
4. Alta masiva Reubicación HBTS (`crear-plan-obras-reubicacion-hbts`)
5. Alta masiva Plan Regulatorio EBC (`crear-plan-obras-regulatorio`)
6. Alta masiva Plan Regulatorio HBTS (`crear-plan-obras-regulatorio-hbts`)
7. Carga y parametrización masiva de Valores de Renta / Preciarios de Contrato Marco (`store-values-renta-contract-marco-bys`)
8. Edición masiva de Requerimientos de Alta (`edit-req-alta`)

El flujo se implementa mediante un asistente guiado de 3 pasos (Wizard), garantizando validación estricta contra catálogos maestros oficiales, tolerancia a fallos por procesamiento parcial de filas válidas y generación automática de códigos de requerimiento y seguimiento.

### 1.2 Alcance
Aplica al **Planificador de Red**, al **Administrador de B&S**, al componente frontend **Wizard de Importación Masiva B&S** (`/searchsanitation/massive-import`), al backend **`ms-sites-inventory`** y a la base de datos relacional de inventario.

### 1.3 Matriz RACI del Proceso

| Actividad Operativa / Sistémica | Planificador / Admin B&S | Wizard Frontend | ms-sites-inventory | Base de Datos / Auditoría |
| :--- | :---: | :---: | :---: | :---: |
| **Paso 1: Selección de Tipo de Importación y Descarga de Catálogos / Plantilla Base** | **A / R** | C | I | - |
| **Paso 1: Selección y Carga de Archivo (.csv delimitado por comas)** | **A / R** | C | - | - |
| **Paso 1: Procesamiento Preliminar y Parseo de Filas** | I | C | **A / R** | - |
| **Paso 2: Mapeo Dinámico de Columnas vs. Atributos de Negocio** | **A / R** | C | - | - |
| **Paso 2: Validación de Reglas de Negocio Fila a Fila (Catálogos, Unicidad, Formatos)** | I | C | **A / R** | C |
| **Paso 2: Despliegue de Resultados, Badges de Error y Exportación de Observaciones** | C | **A / R** | I | - |
| **Paso 3: Confirmación de Carga Masiva y Procesamiento Transaccional** | **A / R** | C | - | - |
| **Paso 3: Persistencia de Filas Válidas, Generación de Códigos y Tolerancia a Fallos** | I | I | **A / R** | **A / R** |
| **Paso 3: Creación de Detalle de Seguimiento Inicial (`Por asignar`) y Frecuencias** | I | I | **A / R** | **A / R** |
| **Paso 3: Despliegue de Grilla Final de Estados y Exportación de Informe de Ejecución** | C | **A / R** | I | - |

*(Leyenda RACI: A = Accountable / Responsable Final; R = Responsible / Ejecutor; C = Consulted / Consultado; I = Informed / Informado).*

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_paso1 ["Paso 1: Importar Archivo (.csv)"]
        start_node(["🟢 Inicio: Acceso a Importador Masivo B&S"]) --> act_val_rol{"¿Usuario posee rol Planificador o Admin?"}
        act_val_rol -- "No" --> act_bloqueo_acceso["Bloqueo de vista: 'Usted no tiene permisos para ver esta sección' (HTTP 403)"]
        act_bloqueo_acceso --> fin_bloqueo(["🔴 Fin: Acceso Denegado"])
        
        act_val_rol -- "Sí" --> act_render_paso1["Renderizar formulario de Paso 1:<br>- Uploader de archivo .csv (máx 10MB)<br>- Selector 'Tipo de importación' (8 opciones)"]
        act_render_paso1 --> act_descargas{"¿Usuario requiere soporte de plantillas o catálogos?"}
        
        act_descargas -- "Catálogos" --> act_modal_catalogos["Clic en DESCARGAR CATÁLOGOS:<br>Abre modal con 7 catálogos oficiales (Motivos, Frecuencias, Subtipos, Vendors, Torres, Proyectos)"]
        act_modal_catalogos --> act_cargar_csv["Seleccionar archivo local (.csv delimitado por comas)"]
        
        act_descargas -- "Plantilla Base" --> act_descarga_plantilla["Clic en DESCARGAR PLANTILLA BASE:<br>Genera Excel dinámico según tipo de importación seleccionado"]
        act_descarga_plantilla --> act_cargar_csv
        
        act_descargas -- "Ya dispone de archivo" --> act_cargar_csv
        
        act_cargar_csv --> act_click_continuar["Clic en CONTINUAR"]
        act_click_continuar --> srv_parse_csv["Backend procesa archivo preliminar:<br>Valida extensión .csv, tamaño <= 10MB y estructura de filas (POST /bs/massive-import/process)"]
        srv_parse_csv --> act_eval_parse{"¿Estructura de archivo válida?"}
        act_eval_parse -- "No" --> act_toast_err_p1["Toast Error: Formato no admitido o archivo vacío (MSG-SIT-ERR-017)"]
        act_toast_err_p1 --> act_render_paso1
        
        act_eval_parse -- "Sí" --> act_toast_exito_p1["Toast Éxito: 'Procesado correctamente'<br>Habilitar Paso 2 ('Verificar y validar') y Paso 3"]
    end

    subgraph sub_paso2 ["Paso 2: Verificar y Validar"]
        act_toast_exito_p1 --> act_render_mapeo["Renderizar mapeo dinámico de columnas:<br>Dropdowns mapean cabeceras del CSV a campos de negocio según el tipo de importación"]
        act_render_mapeo --> act_ajuste_mapeo["Usuario confirma o reasigna selectores de columnas"]
        act_ajuste_mapeo --> act_click_validar["Clic en VALIDAR"]
        
        act_click_validar --> srv_validador_backend["Backend ejecuta motor de validación fila a fila (POST /bs/massive-import/validate):<br>1. Subtipo de Estación en maestro (EBC)<br>2. Unicidad de Nombre de Estación (No en B&S ni en Inventario C.U.)<br>3. Coordenadas probables, altura ideal y radio requeridos<br>4. Proveedor RF existente y activo<br>5. Frecuencias: tuplas válidas y no duplicadas<br>6. Cód. Único Banda Base / Cód. Anterior activos (HBTS y Reubicación)<br>7. Preciarios: Contrato Marco, alturas y montos válidos"]
        
        srv_validador_backend --> act_render_grilla_p2["Renderizar Tabla de Resultados de Validación:<br>- Badge Estado: OK (Verde) / ERROR (Rojo)<br>- Observación consolidada por fila con errores específicos"]
        act_render_grilla_p2 --> act_badge_conteo["Desplegar Badge Resumen: 'Cantidad de errores: N'"]
        
        act_badge_conteo --> act_eval_export_p2{"¿Desea exportar resultados de validación?"}
        act_eval_export_p2 -- "Sí" --> act_exportar_excel_p2["Clic en EXPORTAR:<br>Descarga Excel con columnas Estado y Motivo"]
        act_exportar_excel_p2 --> act_transicion_p3["Navegar a Paso 3 ('Confirmar e importar')"]
        act_eval_export_p2 -- "No" --> act_transicion_p3
    end

    subgraph sub_paso3 ["Paso 3: Confirmar e Importar (Tolerancia a Fallos)"]
        act_transicion_p3 --> act_render_paso3["Visualizar resumen de validación y botón CONFIRMAR E IMPORTAR"]
        act_render_paso3 --> act_click_confirmar["Clic en CONFIRMAR E IMPORTAR"]
        
        act_click_confirmar --> srv_procesar_import["Backend ejecuta persistencia transaccional (POST /bs/massive-import/run):<br>Filtra únicamente filas con has_errors == false (RN-SIT-035)"]
        
        srv_procesar_import --> srv_creacion_entidades["Por cada fila válida procesada:<br>1. Crea Requerimiento de Alta en estado 'Por asignar'<br>2. Genera código correlativo (ej: REQ-ALTA-PLAN-YYYY&MM-ID)<br>3. Registra frecuencias asociadas en detalle de tecnologías<br>4. Inicializa registro en detalle de seguimiento B&S<br>5. O actualiza valores de renta o requerimientos según corresponda"]
        
        srv_creacion_entidades --> act_render_grilla_final["Renderizar Grilla de Estado Final con resultados procesados"]
        act_render_grilla_final --> act_toast_final["Toast Éxito: 'Archivo procesado con éxito.' (MSG-SIT-SUC-011)"]
        act_toast_final --> act_exportar_resumen_final["Clic en EXPORTAR:<br>Descarga libro Excel final con auditoría de filas procesadas y rechazadas"]
        act_exportar_resumen_final --> end_node(["🔴 Fin: Requerimientos / Parámetros Importados Exitosamente"])
    end
```

---

## 3. Matriz de Errores Operativos y Decisiones de Control

| Escenario Operativo | Causa Raíz Sistémica | Comportamiento del Motor | Acción Correctiva del Usuario |
| :--- | :--- | :--- | :--- |
| **Archivo no adjunto o corrupto** | Usuario envía formulario sin seleccionar archivo o con formato no CSV. | Bloqueo en Paso 1 emitiendo Toast de error. | Seleccionar archivo `.csv` delimitado por comas (máx. 10 MB). |
| **Nombre de estación duplicado** | El nombre digitado ya existe en requerimientos B&S o en el inventario general de Códigos Únicos (`RN-SIT-006`). | Fila marcada con estado `ERROR`: *"Nombre de estacion: El nombre estación ya se encuentra registrado."* | Modificar el nombre en el archivo o usar la consulta de banco de nombres disponibles. |
| **Subtipo de estación no válido** | El valor de subtipo no existe en el catálogo maestro (`RN-SIT-033`). | Fila marcada con estado `ERROR`: *"SubTipo de estacion: Valor no permitido: {valor}"*. | Consultar la descarga de catálogos y seleccionar un subtipo homologado (ej: `EBC GREENFIELD`, `EBC ROOFTOP`). |
| **Vendor RF no reconocido o no es proveedor** | La razón social no existe o la empresa no tiene categoría de Proveedor (tipo 2). | Fila marcada con estado `ERROR`: *"Proveedor: Valor no permitido (no es un proveedor)"*. | Homologar la razón social con el catálogo de empresas tipo proveedor. |
| **Frecuencia duplicada en la misma fila** | El campo frecuencias contiene la misma combinación tecnología-frecuencia más de una vez. | Fila marcada con estado `ERROR`: *"Frecuencia duplicada: {tecnologia}-{frecuencia}"*. | Eliminar elementos repetidos en la lista separada por comas del archivo. |
| **Código Único Banda Base inactivo (HBTS)** | El código único banda base ingresado se encuentra inactivo en el inventario (`estado_sitio = 0`). | Fila marcada con estado `ERROR`: *"No se puede crear Req.Alta con un Codigo de Banda Base inactivo."* | Indicar un Código Único Banda Base formalmente activo en el inventario. |
| **Código Único Anterior inactivo (Reubicación)** | El código único del sitio a reubicar se encuentra inactivo (`estado_sitio = 0`). | Fila marcada con estado `ERROR`: *"No se puede crear Req.Alta a partir de un sitio inactivo."* | Verificar que el sitio a reubicar mantenga estado activo antes de solicitar su traslado. |
| **Carga con errores parciales** | El archivo contiene $N$ filas válidas y $M$ filas con errores de validación (`RN-SIT-035`). | En Paso 3 se persisten exitosamente las $N$ filas válidas y se descartan las $M$ filas con error sin detener el lote. | Exportar el informe Excel de validación, corregir las $M$ filas observadas y cargarlas en un nuevo lote. |

