---
flow_id: FLUJO-PAN-003
name: Flujo Oficial de Consulta Histórica de Bandeja de Validación de Obras, Niveles de Revisión, Quiebres y Partidas Efectivas
domain: pangeaco
application: PangeaCo / Gestión de Obra - Validación
version: 1.0.0
status: APROBADO
participants:
  - Validador Técnico / Gestor Pangea / EECC / Auditor (Usuario RBAC)
  - Microfrontend Angular (Módulo Bandeja Validación de Obras)
  - Backend ms-pangeaco-query (Spring Boot 3 en AWS)
  - Base de Datos Histórica (pangea_db_dev)
  - Repositorio Cloud Storage (AWS S3)
---

# Flujo Oficial de Consulta Histórica de Bandeja de Validación de Obras, Niveles de Revisión, Quiebres y Partidas Efectivas

> **Identificador del Flujo:** `FLUJO-PAN-003`  
> **Dominio de Negocio:** `pangeaco`  
> **Módulo Funcional:** Gestión de Obra / `Bandeja Validación de Obras`  
> **Microservicio Destino:** `ms-pangeaco-query` (Spring Boot 3 en AWS - Modo Solo Lectura)  
> **Base de Datos:** `pangea_db_dev`  
> **Servicios Relacionados:** AWS S3 (Descarga de evidencias de pruebas, adjuntos y actas)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Especificar el flujo de consulta y auditoría histórica para la **Bandeja de Validación de Obras**, permitiendo inspeccionar las obras en etapa de pre-liquidación/revisión técnica, su nivel de validación alcanzado (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`), el monto total consolidado de sus órdenes de pedido activas (`MAT + MO`), las alertas de quiebre histórico, las observaciones registradas en bandeja y el desglose detallado de partidas con cantidades ejecutadas efectivas y no efectivas en modo 100% de solo lectura.

### 1.2 Alcance Funcional (Solo Lectura)
1. **Bandeja de Validación y Estado de Nivel:** Listado de obras con trazabilidad hacia su Obra Madre (`Item plan Madre` e `IPM Nombre`), subproyecto, empresa colaboradora (`EECC`), estado de obra, estado de nivel de validación y monto total acumulado.
2. **Visualización de Alertas de Quiebre:** Indicador visual de quiebre en la fila con visualización del motivo de rechazo histórico, usuario y fecha.
3. **Modal Detalle General de Partidas por PO:** Vista previa detallada (`Ver detalle antes de validar`) que lista todas las partidas de las POs del Itemplan con `Código PO`, `Código Partida`, `Partida`, `Baremo`, `Precio`, `Cantidad`, `Cantidad Ejec. Efectiva`, `Cantidad Ejec. No Efectiva` y `Total`.
4. **Modal de Observación de Bandeja (Solo Lectura):** Consulta del texto de observación técnica registrado sobre el Itemplan durante su proceso de revisión.
5. **Integración con Modales Transversales y Descargas:** Invocación directa a los modales de `Bitácora de Situaciones` (`HU-PAN-012`), `Evidencias de Campo` (`HU-PAN-010`) y descarga directa de paquetes de pruebas y actas desde S3.

### 1.3 Matriz RACI

| Actividad Operativa | Validador / Gestor Pangea | Contratista (EECC) | Frontend Angular (UI) | ms-pangeaco-query | Cloud Storage (S3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Consulta de Bandeja de Validación** | **R** | **R** | C | **A / R** | - |
| **Inspección de Alerta de Quiebre** | **R** | **R** | **R** | C | - |
| **Consulta de Detalle General (Partidas Efectivas)** | **R** | **R** | C | **R** | - |
| **Lectura de Observación de Bandeja** | **R** | **R** | C | **R** | - |
| **Consulta de Evidencias y Bitácora** | **R** | **R** | C | **R** | **A / R** |
| **Descarga Directa de Pruebas / Actas** | **R** | **R** | C | **R** | **A / R** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo Poka-Yoke)

```mermaid
flowchart TD
    subgraph S1 ["1. Bandeja de Validación de Obras"]
        start_node(["🟢 Inicio: Acceso a Bandeja Validación de Obras"])
        act_nav["Navegar a: Menú Principal > Gestión de Obra > Bandeja Validación de Obras"]
        act_cargar_bandeja["Cargar listado de obras con cálculo Total (MAT + MO) y Estado de Nivel"]
        decision_quiebre{"¿La obra presenta<br>alerta de quiebre?"}
        act_ver_quiebre["Visualizar indicador de alerta con el motivo de quiebre histórico"]
        decision_accion{"¿Qué información de auditoría<br>desea inspeccionar?"}
    end

    subgraph S2 ["2. Modales Especializados de Validación"]
        act_btn_detalle_gen["Clic en botón: Ver Detalle General de Partidas"]
        act_modal_detalle_gen["Desplegar modal Detalle General: POs, Partidas, Baremo, Cant. Efectiva y No Efectiva"]

        act_btn_observacion["Clic en botón: Ver Observación"]
        act_modal_observacion["Desplegar modal Observación en modo solo lectura con el comentario registrado"]

        act_btn_bitacora["Clic en botón: Bitácora de Situaciones"]
        act_modal_bitacora["Desplegar modal Bitácora de Situaciones e historial de avances"]

        act_btn_evidencia["Clic en botón: Evidencia"]
        act_modal_evidencia["Desplegar modal Evidencias con usuario/fecha de validación y descarga"]

        act_btn_descarga_directa["Clic en botón: Descargar Evidencia de Pruebas o Acta"]
        act_descarga_s3["Obtener archivo desde Cloud Storage y descargar al navegador"]
    end

    subgraph S3 ["3. Exportación y Cierre"]
        act_exportar["Exportar grilla de validación en Excel, CSV o PDF"]
        end_node(["🔴 Fin: Auditoría de Validación Completada"])
    end

    start_node --> act_nav --> act_cargar_bandeja --> decision_quiebre
    decision_quiebre -- "Sí (Tiene Quiebre)" --> act_ver_quiebre --> decision_accion
    decision_quiebre -- "No" --> decision_accion

    decision_accion -- "Detalle Partidas" --> act_btn_detalle_gen --> act_modal_detalle_gen --> act_exportar
    decision_accion -- "Observación" --> act_btn_observacion --> act_modal_observacion --> act_exportar
    decision_accion -- "Bitácora" --> act_btn_bitacora --> act_modal_bitacora --> act_exportar
    decision_accion -- "Evidencias" --> act_btn_evidencia --> act_modal_evidencia --> act_exportar
    decision_accion -- "Descarga Directa" --> act_btn_descarga_directa --> act_descarga_s3 --> act_exportar
    decision_accion -- "Exportar Bandeja" --> act_exportar

    act_exportar --> end_node
```

---

## 3. Máquina de Estados de Nivel de Validación (`Estado Nivel`)

En la Bandeja de Validación, cada obra exhibe un estado específico de revisión técnica multinivel (`Estado Nivel`) independiente del estado general del plan:

```mermaid
stateDiagram-v2
    [*] --> PENDIENTE: Obra ingresa a bandeja de pre-liquidación
    PENDIENTE --> VALIDADO_NIVEL_1: Conformidad de primera instancia técnica
    VALIDADO_NIVEL_1 --> VALIDADO_NIVEL_2: Conformidad de segunda instancia y pase a Terminado
    PENDIENTE --> RECHAZADO: Quiebre detectado en pruebas o cantidades
    VALIDADO_NIVEL_1 --> RECHAZADO: Observación en segunda instancia
    RECHAZADO --> PENDIENTE: Subsanación histórica por EECC
    VALIDADO_NIVEL_2 --> [*]
```

| Estado de Nivel Observable | Significado Funcional en la Auditoría Histórica |
| :--- | :--- |
| **`PENDIENTE`** | Obra pre-liquidada sin dictamen de validación de nivel registrado al cierre del sistema legacy. |
| **`VALIDADO NIVEL 1`** | Obra que aprobó la primera revisión de evidencias y partidas. |
| **`VALIDADO NIVEL 2`** | Obra con validación técnica completa en ambos niveles jerárquicos. |
| **`RECHAZADO`** | Obra observada con registro de quiebre (`motivoQuiebre`) por inconsistencias técnicas o documentales. |

---

## 4. Matriz de Caminos E2E (7 Dimensiones)

| Dimensión de Camino | Escenario Operativo | Comportamiento del Sistema (Frontend / Backend) | Estado Observable |
| :--- | :--- | :--- | :--- |
| **1. Camino Feliz (Consulta y Desglose)** | Usuario consulta la bandeja y abre el `Detalle General` de un Itemplan. | Backend consolida todas las POs activas (`MAT` y `MO`) y desglosa cada partida con sus cantidades efectivas y no efectivas. | Modal `#mdlDetailIP` renderizado con totales exactos. |
| **2. Obra con Quiebre Histórico** | Registro posee bandera `hasQuiebre` activa en la base de datos histórica. | Frontend renderiza insignia/icono de alerta en la fila; al posicionar el cursor o hacer clic muestra el `motivoQuiebre`, usuario y fecha. | Alerta visual clara del motivo de rechazo histórico. |
| **3. Obra sin Observaciones Registradas** | Usuario abre el modal `Observación` de un Itemplan que no tuvo reparos. | Backend retorna objeto vacío o descripción nula; Frontend muestra texto informativo en solo lectura: *"Sin observaciones registradas para esta obra"*. | Modal limpio sin campos editables ni botones de guardado. |
| **4. Exclusión de POs Canceladas en el Total** | Un Itemplan tiene 2 POs activas y 1 PO cancelada (`estado_po` 7 u 8). | La consulta ignora estrictamente la PO cancelada en la sumatoria de la columna `Total` (`RN-PAN-006`). | Monto `Total` consistente con el valor real liquidable. |
| **5. Múltiples Archivos de Evidencia en Fila** | Una obra cuenta con múltiples evidencias individuales y PDF de pruebas de estación. | El sistema agrupa ordenadamente los accesos de descarga o los centraliza en el modal de `Evidencia` para evitar desbordar el ancho de la columna `Acción`. | Interfaz ordenada con descargas verificadas desde S3. |
| **6. Segregación por Empresa Colaboradora (RBAC)** | Usuario contratista (EECC) ingresa a la Bandeja de Validación. | Backend filtra los registros restringiendo la consulta exclusivamente al `idEmpresaColab` del usuario autenticado. | Aislamiento estricto de datos entre contratistas. |
| **7. Bloqueo de Mutaciones Legacy** | Intento de invocar rutas de validación, rechazo o subida de archivos. | Endpoints de escritura inexistentes en `ms-pangeaco-query` (arquitectura estrictamente Read-Only). | Cero alteración de los estados de nivel ni de las evidencias históricas. |

---

## 5. Contratos Conceptuales de Integración (APIs de Solo Lectura)

### 5.1. Consulta de Bandeja de Validación de Obras
* **Método y Ruta:** `GET /api/v1/pangeaco/validaciones-obra`
* **Parámetros de Consulta (Query Params):**
  - `itemplan` (opcional, string)
  - `idSubProyecto` (opcional, integer)
  - `idEstadoNivel` (opcional, integer: `1`, `2`, `3`)
  - `page` (integer, default: `0`)
  - `size` (integer, default: `20`)
* **Respuesta Esperada (HTTP 200):** Lista paginada con: `itemplan`, `itemplanMadre`, `nombrePlan`, `nombrePlanMadre`, `proyecto`, `subproyecto`, `empresaColab`, `estadoObra`, `idEstadoNivel`, `estadoNivel`, `fechaValidaNivel`, `usuarioValidaNivel`, `montoTotalConsolidado`, `tieneQuiebre`, `motivoQuiebre`, `usuarioQuiebre`, `fechaQuiebre`, `rutaEvidenciaPruebas`, `rutaActa`.

### 5.2. Consulta de Detalle General de Partidas Efectivas y No Efectivas por Itemplan
* **Método y Ruta:** `GET /api/v1/pangeaco/validaciones-obra/{itemplan}/detalle-partidas`
* **Respuesta Esperada (HTTP 200):** Lista consolidada de partidas por PO con: `nro`, `itemplan`, `codigoPo`, `codigoPartida`, `descripcionPartida`, `baremo`, `precio`, `cantidadInicial`, `cantidadEjecutadaEfectiva`, `cantidadEjecutadaNoEfectiva`, `montoTotal`.

### 5.3. Consulta de Observación de Validación en Bandeja
* **Método y Ruta:** `GET /api/v1/pangeaco/validaciones-obra/{itemplan}/observacion`
* **Respuesta Esperada (HTTP 200):** Objeto con: `itemplan`, `descripcionObservacion`, `fechaRegistro`, `usuarioRegistro`.

---

## 6. Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/pangeaco.md`)

* **`RN-PAN-006` (Consolidación de Costo Total en Validación Excluyendo POs Canceladas):** El cálculo del monto `Total` de la obra en validación suma los montos finales de Materiales (`MAT`) y Mano de Obra (`MO`) únicamente de las POs vigentes, descartando las POs canceladas o anuladas.
* **`RN-PAN-007` (Clasificación de Estado de Nivel e Indicador de Quiebre):** Exposición transparente del nivel de revisión (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`) y trazabilidad completa de quiebres históricos.
* **`RN-PAN-019` (Consulta de Bandeja de Validación de Obras, Estados por Niveles y Alertas de Quiebre):** Especificación integral de visualización de la bandeja en solo lectura, cálculo consolidado, alertas de quiebre y descargas directas de pruebas/actas.
* **`RN-PAN-020` (Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación):** Desglose consolidado de partidas de órdenes de pedido de mano de obra con cantidades efectivas y no efectivas, y consulta de texto de observación técnica en modo estrictamente de solo lectura, suprimiendo controles de edición y guardado.
* **`RN-PAN-005` (Inmutabilidad Estricta en Consulta Histórica):** Las observaciones de bandeja y las evidencias cargadas se proyectan exclusivamente en modo lectura y descarga, deshabilitando cualquier formulario de edición o validación.
* **`RN-GLO-002` (Segregación Multitenant por EECC):** Filtrado obligatorio por empresa colaboradora.

