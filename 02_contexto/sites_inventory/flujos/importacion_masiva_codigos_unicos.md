---
flow_id: FLUJO-SIT-IMPORTACION-MASIVA
name: Flujo Oficial de Importación y Actualización Masiva de Atributos de Códigos Únicos
domain: sites_inventory
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Despliegue Móvil / Administrador de Soporte de Infraestructura
  - Wizard Frontend (Angular 17+)
  - Microservicio Sites Inventory (ms-sites-inventory)
  - Base de Datos Transaccional (Aurora PostgreSQL) y Logs de Auditoría
---

# Flujo Oficial de Importación y Actualización Masiva de Atributos de Códigos Únicos

> **Identificador del Flujo:** `FLUJO-SIT-IMPORTACION-MASIVA`  
> **Dominio de Negocio:** `sites_inventory` (`sites_inventory_bulk_operations`)  
> **Sistema Orquestador:** `Sites Inventory` / `Plan de Obras`  
> **Microservicio Backend:** `ms-sites-inventory`  
> **Reglas de Negocio Asociadas:** `RN-SIT-032` a `RN-SIT-036`  
> **Catálogo de Mensajes:** `MSG-SIT-SUC-003`, `MSG-SIT-ERR-014` a `MSG-SIT-ERR-018`, `MSG-SIT-CNF-002`, `MSG-SIT-INF-005` a `MSG-SIT-INF-006`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Estandarizar y formalizar el procedimiento operativo y sistémico para la carga, verificación, validación y persistencia masiva de atributos técnicos y administrativos asociados a Códigos Únicos de Sitio preexistentes en el inventario. El proceso se instrumenta mediante un asistente guiado de tres pasos (Wizard), garantizando consistencia contra catálogos maestros oficiales, tolerancia a fallos por procesamiento parcial y trazabilidad estricta de auditoría.

### 1.2 Alcance
Aplica al **Gestor de Despliegue Móvil**, al **Administrador de Soporte de Infraestructura**, al componente frontend **Wizard de Importación Masiva** (`/uniquecodes/bulk-import`), al backend **`ms-sites-inventory`** y a la base de datos de inventario. Cubre las 24 casuísticas de entidades parametrizadas (incluyendo el caso testigo Leyenda de Torre).

### 1.3 Matriz RACI

| Actividad Operativa / Sistémica | Gestor de Despliegue / Admin | Wizard Frontend | ms-sites-inventory | Aurora PostgreSQL |
| :--- | :---: | :---: | :---: | :---: |
| **Paso 1: Selección de Entidad y Descarga de Plantilla/Catálogos** | **A / R** | C | I | - |
| **Paso 1: Selección y Carga de Archivo (.xlsx / .csv)** | **A / R** | C | - | - |
| **Paso 2: Mapeo Dinámico y Deselección de Columnas** | **A / R** | C | - | - |
| **Paso 2: Validación contra Inventario y Catálogos Maestros** | I | C | **A / R** | C |
| **Paso 2: Despliegue de Resultados y Exportación de Observaciones**| C | **A / R** | I | - |
| **Paso 3: Confirmación de Importación Masiva** | **A / R** | C | - | - |
| **Paso 3: Persistencia Parcial Aislada y Tolerancia a Fallos** | I | I | **A / R** | **A / R** |
| **Paso 3: Generación de Logs de Auditoría ("IMPORTACIÓN MASIVA")** | I | I | **A / R** | **A / R** |
| **Post-Proceso: Consulta y Verificación en Ficha y Bitácora** | **A / R** | C | I | - |

*(Leyenda RACI: A = Accountable / Responsable Final; R = Responsible / Ejecutor; C = Consulted / Consultado; I = Informed / Informado).*

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_paso1 ["Paso 1: Importar Archivo"]
        start_node(["🟢 Inicio: Acceso a Importador Masivo"]) --> act_sel_entidad["Seleccionar entidad objetivo en ¿Qué vas a actualizar?<br>(24 casuísticas, ej: Leyenda de torre)"]
        act_sel_entidad --> act_opt_descargas{"¿Requiere plantillas o catálogos?"}
        act_opt_descargas -- "Sí" --> act_descarga["Clic en DESCARGAR CATALOGOS o DESCARGAR PLANTILLA BASE<br>(Descarga Excel oficial formateado)"]
        act_descarga --> act_cargar_archivo["Seleccionar archivo estructurado (.xlsx o .csv)"]
        act_opt_descargas -- "No" --> act_cargar_archivo
        act_cargar_archivo --> act_click_continuar["Clic en CONTINUAR"]
    end

    subgraph sub_paso2 ["Paso 2: Verificar y Validar"]
        act_click_continuar --> act_toast_procesado["Mostrar Toast: Archivo procesado (MSG-SIT-INF-005)"]
        act_toast_procesado --> act_mapeo_columnas["Presentar Mapeo Dinámico de Columnas<br>(Omitir columnas deseadas con 'x', Código Único obligatorio)"]
        act_mapeo_columnas --> act_click_validar["Clic en VERIFICAR Y VALIDAR"]
        act_click_validar --> srv_validar_bd["Backend valida cada fila contra:<br>1. Existencia en inventario (RN-SIT-032)<br>2. Catálogos maestros (RN-SIT-033)<br>3. Campos obligatorios (RN-SIT-034)"]
        srv_validar_bd --> act_render_grilla["Renderizar Tabla de Resultados con Badges:<br>- OK (registro íntegro)<br>- ERROR (con observación descriptiva)"]
        act_render_grilla --> act_badge_errores["Desplegar Badge Resumen: Cantidad de errores: N (MSG-SIT-INF-006)"]
        act_badge_errores --> act_eval_exportar{"¿Desea exportar resultados?"}
        act_eval_exportar -- "Sí" --> act_export_p2["Clic en EXPORTAR (Descarga Excel de validación)"]
        act_export_p2 --> act_avance_p3["Avanzar a Paso 3 (Pestaña habilitada)"]
        act_eval_exportar -- "No" --> act_avance_p3
    end

    subgraph sub_paso3 ["Paso 3: Confirmar e Iniciar Importación"]
        act_avance_p3 --> act_click_confirmar["Clic en CONFIRMAR Y COMENZAR IMPORTACIÓN"]
        act_click_confirmar --> act_modal_cnf["Desplegar Modal de Confirmación (MSG-SIT-CNF-002)"]
        act_modal_cnf --> act_decision_proceder{"¿Usuario confirma?"}
        act_decision_proceder -- "No" --> act_cancelar_proc["Permanece en vista actual sin cambios"]
        act_decision_proceder -- "Sí" --> srv_filtrar_ok["Filtrar únicamente filas con estado previo OK<br>(Filas con ERROR se omiten automáticamente, RN-SIT-035)"]
        srv_filtrar_ok --> srv_persistencia["Ejecutar transacciones aisladas por fila/bloque válido:<br>Actualizar atributos en BD"]
        srv_persistencia --> srv_auditoria["Insertar log atómico en bitácora de auditoría<br>(Origen: IMPORTACIÓN MASIVA, RN-SIT-036)"]
        srv_auditoria --> act_render_final["Renderizar Grilla de Estado Final:<br>- ACTUALIZADO CORRECTAMENTE (Badge verde)<br>- ERROR (Badge rojo con observación)"]
        act_render_final --> act_toast_exito["Emitir Toast de Éxito (MSG-SIT-SUC-003)"]
        act_toast_exito --> act_export_final["Clic en EXPORTAR (Descarga informe final de ejecución)"]
    end

    subgraph sub_post ["Post-Proceso: Auditoría y Verificación"]
        act_export_final --> act_buscar_sitio["Navegar a Búsqueda de Códigos Únicos y filtrar código (ej: LI07395)"]
        act_buscar_sitio --> act_verificar_ficha["Ingresar a Editar Código > Pestaña Torre:<br>Verificar nuevos valores (OUTDOOR, Autosoportada, etc.)"]
        act_verificar_ficha --> act_verificar_log["Ingresar a Ver Log de Código (/uniquecodes/logdetails):<br>Auditar fecha, hora, usuario y canal IMPORTACIÓN MASIVA"]
        act_verificar_log --> end_node(["🔴 Fin: Inventario Actualizado y Auditado"])
    end
```

---

## 3. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Infraestructura
    participant Front as Wizard UI (Angular 17+)
    participant API as ms-sites-inventory
    participant DB as Aurora PostgreSQL
    participant Audit as Bitácora Logs Auditoría

    Note over Gestor,Front: Paso 1: Selección y Carga
    Gestor->>Front: Selecciona entidad (ej: Leyenda de torre)
    opt Descarga Previa
        Gestor->>Front: Clic en DESCARGAR CATALOGOS / PLANTILLA BASE
        Front->>API: GET /api/v1/bulk-import/templates?entity=torre
        API-->>Front: Retorna archivo .xlsx formateado
        Front-->>Gestor: Descarga local de archivo
    end
    Gestor->>Front: Carga archivo .xlsx/.csv y clic en CONTINUAR
    Front->>Front: Extrae cabeceras y estructura tabular en memoria
    Front-->>Gestor: Toast: Archivo procesado (MSG-SIT-INF-005)

    Note over Gestor,Front: Paso 2: Mapeo y Validación
    Front->>Gestor: Muestra selectores de columnas (con opción deselección 'x')
    Gestor->>Front: Ajusta mapeo y clic en VERIFICAR Y VALIDAR
    Front->>API: POST /api/v1/bulk-import/validate (Payload con datos y columnas mapeadas)
    activate API
    loop Por cada fila del lote
        API->>DB: Verificar existencia de Código Único y entidad (RN-SIT-032)
        DB-->>API: Retorna existencia y módulo
        API->>API: Validar valores contra Catálogo Maestro (RN-SIT-033)
        API->>API: Validar campos obligatorios por entidad (RN-SIT-034)
        API->>API: Asignar estado OK o ERROR con observación descriptiva
    end
    API-->>Front: Retorna lista de validación [{codigo, estado, observacion}]
    deactivate API
    Front-->>Gestor: Renderiza grilla con Badges OK/ERROR y Badge resumen de errores (MSG-SIT-INF-006)

    Note over Gestor,Audit: Paso 3: Confirmación y Persistencia
    Gestor->>Front: Clic en CONFIRMAR Y COMENZAR IMPORTACIÓN
    Front-->>Gestor: Despliega Modal de Confirmación (MSG-SIT-CNF-002)
    Gestor->>Front: Confirma acción en modal
    Front->>API: POST /api/v1/bulk-import/execute (Lista de filas validadas)
    activate API
    API->>API: Filtrar estrictamente filas con estado OK (RN-SIT-035)
    loop Por cada registro OK
        API->>DB: UPDATE site_attributes SET ... WHERE codigo_unico = ?
        DB-->>API: Confirmación de actualización
        API->>Audit: INSERT INTO site_audit_log (codigo, usuario, canal='IMPORTACIÓN MASIVA', cambios) (RN-SIT-036)
        Audit-->>API: Log persistido
    end
    API-->>Front: Retorna resultado final [{codigo, estado='ACTUALIZADO CORRECTAMENTE' | 'ERROR', observacion}]
    deactivate API
    Front-->>Gestor: Grilla con estado final actualizado y Toast MSG-SIT-SUC-003

    Note over Gestor,Audit: Post-Proceso: Trazabilidad
    Gestor->>Front: Consulta código en /uniquecodes y accede a /uniquecodes/logdetails/{codigo}
    Front->>API: GET /api/v1/sites/{codigo}/logs
    API->>Audit: SELECT * FROM site_audit_log WHERE codigo_unico = ?
    Audit-->>API: Historial de cambios
    API-->>Front: Payload de logs de auditoría
    Front-->>Gestor: Muestra registro histórico con origen IMPORTACIÓN MASIVA
```
