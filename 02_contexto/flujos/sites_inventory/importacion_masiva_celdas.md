---
flow_id: FLUJO-SIT-IMPORTACION-MASIVA-CELDAS
name: Flujo Oficial de Importación y Actualización Masiva de Celdas y Frecuencias
domain: sites_inventory
application: Sites Inventory / Cell Inventory
version: 1.0.0
status: APROBADO
participants:
  - Ingeniero RF / Gestor de Operaciones / Planificador Móvil
  - Wizard Frontend (Angular 17+)
  - Microservicio Cell Inventory (ms-cell-inventory)
  - Base de Datos Transaccional (Aurora PostgreSQL) y Apache Kafka MSK
---

# Flujo Oficial de Importación y Actualización Masiva de Celdas y Frecuencias

> **Identificador del Flujo:** `FLUJO-SIT-IMPORTACION-MASIVA-CELDAS`  
> **Dominio de Negocio:** `sites_inventory` (`gestion_celdas`)  
> **Sistema Orquestador:** `Sites Inventory` / `Cell Inventory`  
> **Microservicio Backend:** `ms-cell-inventory`  
> **Reglas de Negocio Asociadas:** `RN-SIT-092` a `RN-SIT-098`, `RN-SIT-099` a `RN-SIT-104`, `RN-SIT-222` a `RN-SIT-234`  
> **Catálogo de Mensajes:** `MSG-SIT-SUC-011`, `MSG-SIT-ERR-073` a `MSG-SIT-ERR-077`, `MSG-SIT-ERR-078` a `MSG-SIT-ERR-094`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Estandarizar y formalizar el procedimiento operativo y sistémico para el procesamiento transaccional en lote (altas, bajas y actualizaciones técnicas) de celdas celulares y frecuencias en la infraestructura móvil de telecomunicaciones. El proceso se ejecuta mediante un asistente guiado de 3 pasos (Wizard), garantizando validación reactiva de permisos RBAC, tolerancia a fallos por persistencia parcial de filas íntegras, cálculo automático de derivados de radiofrecuencia (PIRE, ganancia y apertura de haz) y trazabilidad inmutable.

### 1.2 Alcance
Aplica al **Ingeniero RF**, **Gestor de Operaciones**, **Planificador Móvil**, al componente frontend **Wizard de Carga Masiva Celdas** (`/cellinventory/batch-import`), al backend **`ms-cell-inventory`**, a la base de datos **Aurora PostgreSQL** y al broker de mensajería **Apache Kafka MSK**. Gobierna las 18 operaciones masivas del módulo (altas con `codigo_unico`, bajas y ediciones con `codigo_celda`).

### 1.3 Matriz RACI

| Actividad Operativa / Sistémica | Ingeniero RF / Gestor | Wizard Frontend | ms-cell-inventory | Aurora PostgreSQL | Kafka MSK |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Paso 1: Selección de Operación (18 tipos) y RBAC** | **A / R** | C | I | - | - |
| **Paso 1: Descarga de Plantilla CSV Oficial** | C | **A / R** | I | - | - |
| **Paso 1: Carga y Validación Estructural del CSV (10 MB)** | **A / R** | C | **A / R** | - | - |
| **Paso 2: Evaluación en Memoria y Mapeo de Reglas (Sin persistir)** | I | C | **A / R** | C | - |
| **Paso 2: Renderizado de Grilla con Badges (OK / ERROR)** | I | **A / R** | I | - | - |
| **Paso 2: Exportación Opcional de Previsualización / Errores** | **A / R** | C | I | - | - |
| **Paso 3: Confirmación y Persistencia Parcial Atómica (Solo OK)** | **A / R** | C | **A / R** | **A / R** | - |
| **Paso 3: Emisión de Eventos Asíncronos de Auditoría** | I | I | **A / R** | - | **A / R** |
| **Paso 3: Resumen de Ejecución y Descarga de Errores** | C | **A / R** | I | - | - |
| **Post-Proceso: Verificación en Inventario y Bitácora** | **A / R** | C | I | C | - |

*(Leyenda RACI: A = Accountable / Responsable Final; R = Responsible / Ejecutor; C = Consulted / Consultado; I = Informed / Informado).*

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_paso1 ["Paso 1: Ingesta de Archivo"]
        start_node(["🟢 Inicio: Acceso a Carga Masiva"]) --> act_eval_rbac{"¿Permiso RBAC en sesión?<br>(RN-SIT-093)"}
        act_eval_rbac -- "Sin permiso" --> act_rbac_denied["🚫 Opción no disponible / Denegación silenciosa"]
        act_eval_rbac -- "Autorizado" --> act_render_select["Desplegar selector 'Tipo de Importación'<br>(Hasta 18 operaciones autorizadas)"]
        act_render_select --> act_select_op["Seleccionar Operación masiva (ej: Crear celdas)"]
        act_select_op --> act_opt_plantilla{"¿Requiere plantilla?"}
        act_opt_plantilla -- "Sí" --> act_descarga_csv["Clic en DESCARGAR PLANTILLA<br>(Descarga CSV formateado)"]
        act_descarga_csv --> act_upload_file["Arrastrar o seleccionar archivo CSV"]
        act_opt_plantilla -- "No" --> act_upload_file
        act_upload_file --> act_valid_file{"¿Tamaño <= 10MB y cabecera válida?<br>(RN-SIT-092)"}
        act_valid_file -- "No" --> act_error_file["Emitir Toast Error (MSG-SIT-ERR-073 / 074)"]
        act_valid_file -- "Sí" --> act_click_siguiente["Clic en SIGUIENTE"]
    end

    subgraph sub_paso2 ["Paso 2: Mapeo y Validación en Memoria"]
        act_click_siguiente --> srv_parse_memoria["Backend procesa lote en memoria sin persistir"]
        srv_parse_memoria --> srv_valida_identificador{"¿Identificador existe en BD?<br>(RN-SIT-094)"}
        srv_valida_identificador -- "No existe" --> srv_mark_error_id["Marcar fila: ERROR<br>(MSG-SIT-ERR-077 / 078)"]
        srv_valida_identificador -- "Existe" --> srv_valida_rangos{"¿Tipos de datos y rangos válidos?<br>(RN-SIT-096, RN-SIT-231..233)"}
        srv_valida_rangos -- "Fuera de rango" --> srv_mark_error_rango["Marcar fila: ERROR<br>(MSG-SIT-ERR-075 / 076 / 084)"]
        srv_valida_rangos -- "Válido" --> srv_valida_tecnologia{"¿Cumple condicional tecnológico?<br>(LTE/UMTS/GSM, RN-SIT-097)"}
        srv_valida_tecnologia -- "Incompleto" --> srv_mark_error_tec["Marcar fila: ERROR<br>(MSG-SIT-ERR-080 / 083)"]
        srv_valida_tecnologia -- "Cumple" --> srv_calc_derivados["Calcular derivados de RF automáticamente:<br>PIRE, Amplitud Beam, Ganancia (RN-SIT-098)"]
        srv_calc_derivados --> srv_mark_ok["Marcar fila: OK"]
        
        srv_mark_error_id --> act_render_grid["Renderizar Grilla de Previsualización:<br>Badges OK / ERROR y mensaje específico"]
        srv_mark_error_rango --> act_render_grid
        srv_mark_error_tec --> act_render_grid
        srv_mark_ok --> act_render_grid
        
        act_render_grid --> act_eval_export_p2{"¿Desea exportar previsualización?"}
        act_eval_export_p2 -- "Sí" --> act_export_pre["Descargar Excel/CSV con observaciones"]
        act_eval_export_p2 -- "No" --> act_click_confirmar["Clic en CONFIRMAR (Habilitado aun con errores, RN-SIT-095)"]
        act_export_pre --> act_click_confirmar
    end

    subgraph sub_paso3 ["Paso 3: Confirmación y Persistencia Parcial"]
        act_click_confirmar --> srv_filter_ok["Filtrar exclusivamente filas con estado OK<br>(Filas con ERROR se omiten de forma segura)"]
        srv_filter_ok --> srv_tx_batch["Ejecutar persistencia atómica en Aurora PostgreSQL<br>(Atributo origen = 'carga masiva', RN-SIT-099)"]
        srv_tx_batch --> srv_emit_kafka["Emitir evento en Kafka MSK:<br>telecom.sites.cellinventory.batch.processed.v1"]
        srv_emit_kafka --> act_render_kpi["Presentar Tarjetas KPI de Resumen:<br>- Total Procesados<br>- Éxitos (Persistidos)<br>- Errores (Omitidos)"]
        act_render_kpi --> act_toast_exito["Emitir Toast de Éxito (MSG-SIT-SUC-011)"]
        act_toast_exito --> act_eval_descarga_err{"¿Existen registros erróneos?"}
        act_eval_descarga_err -- "Sí" --> act_descarga_errores["Clic en EXPORTAR ERRORES<br>(Descarga CSV con detalle de rechazos)"]
        act_eval_descarga_err -- "No" --> end_proc(["🔴 Fin: Lote Procesado y Sincronizado"])
        act_descarga_errores --> end_proc
    end
```

---

## 3. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Ingesta de Archivo (Selección y Carga)
1. **Validación de Acceso RBAC (`RN-SIT-093`):** El usuario ingresa a la vista de Carga Masiva. El frontend analiza los permisos de sesión y filtra las 18 opciones del catálogo:
   - Permiso `Crear Celda`: Habilita "Crear celdas".
   - Permiso `Crear Frecuencia`: Habilita "Crear frecuencias".
   - Permiso `Eliminar Celda`: Habilita "Eliminar celdas".
   - Permiso `Editar Celda`: Habilita las 15 variantes de edición (sectores, bandas, eNodeB, antenas, etc.).
2. **Descarga de Plantilla Base:** El usuario puede pulsar "Descargar Plantilla", obteniendo el archivo CSV estructurado correspondiente con cabeceras requeridas.
3. **Carga y Validación de Archivo (`RN-SIT-092`):** El usuario arrastra o selecciona un archivo CSV. El sistema verifica que no exceda 10 MB y contenga la fila de cabeceras correspondiente. De superarse, emite `MSG-SIT-ERR-073` o `MSG-SIT-ERR-074`. Al validar, se habilita el botón "Siguiente".

### Paso 2: Mapeo y Validación en Memoria (Backend sin Persistencia)
1. **Ejecución en Memoria (`RN-SIT-095`):** Al avanzar al Paso 2, el backend analiza línea por línea el archivo sin escribir en base de datos.
2. **Verificación de Identificador Principal (`RN-SIT-094`):**
   - Altas: Requiere `Código Único` preexistente en el inventario de sitios. Si no existe, marca ERROR (`MSG-SIT-ERR-077`).
   - Ediciones/Bajas: Requiere `Código de Celda` preexistente en inventario. Si no existe, marca ERROR (`MSG-SIT-ERR-077` o `MSG-SIT-ERR-078`).
3. **Validación de Rangos y Longitudes (`RN-SIT-096`, `RN-SIT-231` a `RN-SIT-233`):** Verifica límites tipológicos (tilts, alturas, azimuth, jumpers, pérdidas).
4. **Validaciones Condicionales Tecnológicas (`RN-SIT-097`):** Verifica obligatoriedad condicional (LTE exige Sector Lógico y EUTRAN; UMTS exige Portadora).
5. **Autocálculos Derivados de RF (`RN-SIT-098`):** Calcula automáticamente PIRE (`Potencia + Ganancia - Pérdida`), Ganancia y Amplitud de Haz según modelo de antena.
6. **Grilla de Previsualización:** Renderiza cada fila con badge "OK" o "ERROR", detallando la columna y motivo en caso de falla. El usuario puede exportar este informe previo. El botón "Confirmar" permanece habilitado incluso si existen filas con error (`RN-SIT-095`).

### Paso 3: Confirmación y Persistencia Parcial (Tolerancia a Fallos)
1. **Aislamiento y Persistencia Parcial (`RN-SIT-095`):** Al confirmar, el motor filtra únicamente las filas con estado "OK". Las filas con "ERROR" se omiten sin bloquear el lote.
2. **Atomicidad y Auditoría (`RN-SIT-099`):** Las filas válidas se insertan o actualizan en bloques transaccionales atómicos en PostgreSQL, registrando `origen = "carga masiva"`.
3. **Notificación y Telemetría:** Se emite el evento Kafka `telecom.sites.cellinventory.batch.processed.v1` y se presenta la pantalla de resumen con tarjetas KPI (Total, Éxitos, Errores).
4. **Descarga de Reporte de Rechazos:** Si hubo filas erróneas, se ofrece el botón "Exportar Errores" para descargar el CSV con el detalle de las observaciones para su pronta corrección.
