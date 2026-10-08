---
title: "Flujo Operativo de Mantenimiento de Cambiar Eecc Subproyecto"
rbac_permission: "ID_PERMISO_HIJO_CAMBIAR_EECC_SUBPROYECTO"
child_stories: []

flow_id: "FL-FIJ-MANT-CAMBIAR_EECC_SUBPROYECTO"
version: "1.0.0"
status: "IN_REVIEW"

domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "changeecmas"
controller: "controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php"
view: "views/vf_pqt_plan_obra/v_cambiar_eecc_subpro_itemplan_masivo.php"
model: "models/mf_pqt_plan_obra/M_cambiar_eecc_subpro_itemplan_masivo.php"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: [] 
updated_at: "2026-10-01"

permission_db_id: 318
fg_modulo: 4
---

# Flujo Operativo de Mantenimiento de Cambiar Eecc Subproyecto

> **Identificador del Flujo:** `FL-FIJ-MANT-CAMBIAR_EECC_SUBPROYECTO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php`  
> **Vista PHP Real:** `views/vf_pqt_plan_obra/v_cambiar_eecc_subpro_itemplan_masivo.php`  
> **Modelo SQL Real:** `models/mf_pqt_plan_obra/M_cambiar_eecc_subpro_itemplan_masivo.php`  
> **Ruta HTTP Acceso:** `changeecmas`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Cambio EECC - Subproyecto Masivo** regula la migración y reasignación en lote de Empresas Colaboradoras (EECC) y Subproyectos para obras de Red Fija en etapa inicial. Su propósito operacional es permitir a la jefatura de gestión de obras reestructurar masivamente la contrata o el subproyecto adjudicado a un conjunto de Itemplans, aplicando validaciones automáticas para garantizar que solo se procesen obras en estado `PRE REGISTRO` sin solicitudes de Orden de Compra (OC) vigentes ni pertenecientes al proyecto SISEGO.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Cambio EECC - Subproyecto Masivo"]) --> CargarVista["Cargar Consola de Cambio Masivo (#changeecmas)"]
    CargarVista --> Paso1Exportar["Paso 1: Exportar Formato de Carga (.xlsx)"]
    Paso1Exportar --> DiligenciarExcel["Completar datos de ITEMPLAN, EECC y SUBPROYECTO en plantilla"]
    DiligenciarExcel --> Paso2Procesar["Paso 2: Adjuntar Archivo y presionar 'Procesar Obras' (uploadPOMO)"]
    Paso2Procesar --> ValidarReglas{"¿Cumple validaciones de negocio?"}

    ValidarReglas -->|"Errores Detectados"| MostrarErrores["Presentar Inconsistencias en Grilla (#data-table)"]
    MostrarErrores --> FinError(["🔴 Carga Masiva Detenida por Inconsistencias"])

    ValidarReglas -->|"Conforme"| MostrarConforme["Desplegar Filas Conformes en Grilla (#contBodyTable)"]
    MostrarConforme --> Paso3Actualizar["Paso 3: Presionar 'Actualizar' (regMasiveOcSol)"]
    Paso3Actualizar --> PersistirBD["Actualizar EECC y Subproyectos e inyectar bitácora de auditoría"]
    PersistirBD --> FinExito(["🟢 Reasignación Masiva Finalizada Satisfactoriamente"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Botón 1) Exportar Formato | `.btnExportar` | `click` | Genera y descarga la plantilla oficial `cambio_estado.xlsx` (`getExcelPartidasMO`). |
| Campo Adjuntar Archivo | `#file` | `change` | Selecciona la hoja de cálculo Excel (`.xls` / `.xlsx`, máx 40 MB) para su procesamiento. |
| Botón 2) Procesar Obras | `#btnProcesar` | `click` | Invoca `uploadPOMO()` realizando la lectura y validación fila a fila del archivo. |
| Grilla Central de Obras | `#data-table` | `render` | Muestra columnas: `ITEMPLAN`, `ESTADO PLAN`, `EECC ACTUAL`, `SUBPROYECTO ACTUAL`, `EECC NUEVO`, `SUB PROYECTO NUEVO` y `OBSERVACION`. |
| Buscador General | `#data-table_filter` | `input` | Permite filtrar dinámicamente los registros validados o con error en la tabla. |
| Botón 3) Actualizar | `#btnActualizar` | `click` | Invoca `regMasiveOcSol()` actualizando en base de datos los Itemplans validados. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obras Red Fija
    participant Vista as Consola Cambio EECC Masivo
    participant Orquestador as Orquestador Backend Masivo
    participant Modelo as Modelo Transaccional Obra
    participant BD as Base de Datos Central (obra2.0)

    Gestor->>Vista: Accedes a la consola /changeecmas
    Vista->>Orquestador: Cargar vista y verificar permiso RBAC ID 318 (Padre 241)
    Orquestador-->>Vista: Presenta la consola de 3 pasos con la grilla inicial vacía

    alt Paso 1: Exportación de Plantilla
        Gestor->>Vista: Presiona '1) Exportar Formato'
        Vista->>Orquestador: Solicitar plantilla Excel (getExcelPartidasMO)
        Orquestador-->>Vista: Descarga archivo 'cambio_estado.xlsx'
    end

    alt Paso 2: Procesamiento y Validación Masiva
        Gestor->>Vista: Adjunta Excel completado y presiona '2) Procesar Obras'
        Vista->>Orquestador: Cargar archivo a /uploads/oc_masivo/ y procesar (uploadPOMO)
        Orquestador->>Orquestador: Parsear Excel (PHPExcel_IOFactory) e inspeccionar filas
        loop Por cada fila del Excel
            Orquestador->>Modelo: Consultar información del Itemplan (getInfoItemplanToEditEECC)
            Modelo->>BD: Consultar Estado de Plan, Proyecto y Solicitudes OC
            BD-->>Modelo: Retornar datos del Itemplan
            Modelo-->>Orquestador: Entrega estado de la obra
            alt Validaciones Conformes (PRE REGISTRO, No SISEGO, Sin OC)
                Orquestador->>Orquestador: Generar fila conforme verde (getHtmlOk)
            else Inconsistencia (En Obra, Proyecto SISEGO o Solicitud OC activa)
                Orquestador->>Orquestador: Generar fila de error roja con observación (getHtmlError)
            end
        end
        Orquestador-->>Vista: Despliega la grilla cargada #contBodyTable y habilita Paso 3
    end

    alt Paso 3: Persistencia de Reasignación
        Gestor->>Vista: Presiona '3) Actualizar'
        Vista->>Orquestador: Transmitir lista de obras validadas (regMasiveOcSol)
        Orquestador->>Modelo: Actualizar EECC y Subproyecto por Itemplan
        Modelo->>BD: Persistir actualizaciones e inyectar registros de auditoría
        BD-->>Modelo: Confirmar actualización exitosa
        Modelo-->>Orquestador: Retornar informe de éxito
        Orquestador-->>Vista: Notificar actualización completada y limpiar formulario
    end
```

---

## 5. Reglas de Negocio, Estructuras de Archivos y Excepciones

### 5.1 Reglas de Negocio Vinculadas
- **RN-FIJ-029 (Restricción de Estado de Plan para Cambio EECC):** El cambio masivo de EECC o Subproyecto únicamente está permitido para obras en estado `PRE REGISTRO` (`ESTADO_PLAN_PRE_REGISTRO`).
- **RN-FIJ-030 (Incompatibilidad con Proyectos SISEGO):** Prohibida la reasignación de EECC por este módulo para obras pertenecientes al proyecto SISEGO.
- **RN-FIJ-031 (Bloqueo por Solicitud OC Activa):** Si el Itemplan ya cuenta con una solicitud de Orden de Compra (OC) generada o en proceso, el sistema bloquea el cambio de EECC y notifica la observación.

### 5.2 Estructura del Archivo de Carga (`cambio_estado.xlsx`)
- **Formato Permitido:** Microsoft Excel (`.xls` o `.xlsx`), tamaño máximo **40 MB**.
- **Layout de Columnas:**
  - Fila 1: Encabezados de columna.
  - Filas 2 en adelante:
    - **Columna A (Posición 0):** `ITEMPLAN` (ej. `FI-10-1234567`).
    - **Columna B (Posición 1):** `EECC` (Nombre descriptivo de la nueva Empresa Colaboradora, ej. `CAMPERU`, `QUANTA`).
    - **Columna C (Posición 2):** `SUBPROYECTO` (Opcional: Nombre del nuevo subproyecto destino).

### 5.3 Control de Acceso RBAC
- El acceso a la consola `/changeecmas` requiere el permiso activo `318` asignado bajo la jerarquía del Permiso Padre `241` en el módulo de Mantenimiento (`ID_MODULO_MANTENIMIENTO`).
