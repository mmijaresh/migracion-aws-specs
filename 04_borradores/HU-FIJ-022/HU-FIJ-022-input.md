---
id: HU-FIJ-022
title: Consulta Consolidada de Itemplan y Consola de Control de Obra
epic: Red Fija
domain: fija
parent_flow: "FL-FIJ-RT-CONSULTA-OBRAS"
bounded_context: fija
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-004
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-005
  - RN-FIJ-006
  - RN-FIJ-008
  - RN-FIJ-009
  - RN-FIJ-012
  - RN-FIJ-018
  - RN-FIJ-019
  - RN-FIJ-020
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-09-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador, audio o dataset CSV.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico o inconsistencias por precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-022`  
  *(✅ Identificado en el correlativo del dominio `fija`).*
- **Título de la Historia:** Consulta Consolidada de Itemplan y Consola de Control de Obra  
  *(✅ Identificado a partir del módulo de "Consulta de Itemplan" y gestión de obra).*
- **Sistema Origen (Legacy):** GICS / SISEGO / Red Fija  
  *(✅ Identificado en las referencias del sistema As-Is).*
- **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan  
  *(✅ Módulo indicado en la locución y estructura de pantalla).*
- **Rol de Usuario (Como):** Analista de Red Fija / Gestor de Obra / Empresa Colaboradora (EECC)  
  *(✅ Roles identificados según las acciones operativas).*
- **Acción / Necesidad (Quiero):** Consultar, filtrar, auditar y exportar el universo de obras e Itemplans utilizando filtros por Tipo de Planta, Proyecto, Subproyecto, Itemplan Madre o Itemplan Clonado, accediendo al catálogo completo de 19 acciones operativas.  
  *(✅ Detallado en la locución funcional y dataset).*
- **Valor / Beneficio (Para):** Visualizar el estado operativo y económico de las obras en tiempo real, ejecutar la validación de contrato paquetizado (PQT) de la obra, auditar logs de Orden de Compra (OC), gestionar tramas SIROPE, licencias, paralizaciones y descargar reportes masivos en formato CSV.  
  *(✅ Beneficio operativo declarado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La consulta de Itemplan es la consola principal para la supervisión y control de las obras de Red Fija. Permite rastrear la evolución de una obra desde su registro inicial hasta su liquidación o cancelación, evaluando sus conexiones jerárquicas (Itemplan Madre - Hijos), su origen de clonación, la automatización de POs de Licencia y la sincronización con tramas SIROPE (`AC`, `COAX`, `FO`).

- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en el portal, cuenta con los permisos del dominio `fija` e ingresa a la opción de menú "Gestión de Obra > Consulta de Itemplan".

- **Paso posterior en la operación (✅ Entregado):**  
  Al hacer clic en las acciones de una fila seleccionada, el usuario es redirigido a las consolas de "Gestión de Obra", "Análisis Económico", "Evidencias", "Diagrama Gantt", "Movimientos", "Log de Solicitudes/Actividades de OC", "Paralizaciones" o "Descarga de Acta de Certificación".

- **Premisa de Estado Operativo:**  
  Antes de cargar la grilla detallada, el sistema evalúa si el Itemplan pertenece a un contrato paquetizado (`PE/CO Paquetizado`). Si la obra registra paralizaciones activas, la fila se resalta visualmente en color amarillo (`#FDF96D`).

- **Flujo de Proceso Asociado:**  
  Consolidado en [`02_contexto/flujos/fija/consulta_itemplan.md`](../../02_contexto/flujos/fija/consulta_itemplan.md).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Filtros de Búsqueda (Cabecera)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Planta** | Dropdown Select | No | Opciones: `Planta Interna`, `Planta Externa`. | ✅ Dato entregado. |
| **Proyecto** | Dropdown Select | No | Carga los proyectos habilitados en el sistema. | ✅ Dato entregado. |
| **Subproyecto** | Dropdown Select (Cascada)| No | Se filtra dinámicamente según el Proyecto seleccionado. | ✅ Dato entregado (`RN-FIJ-002`). |
| **Itemplan** | Input Text | No | Búsqueda por código de Itemplan (ej: `26-9999699704`). | ✅ Dato entregado. |
| **Nombre de Proyecto** | Input Text | No | Búsqueda por coincidencia de texto en el nombre de la obra. | ✅ Dato entregado. |
| **Fase** | Dropdown / Input | No | Por defecto muestra la fase/año en curso (ej: `2026`). | ✅ Dato entregado. |
| **Itemplan Madre** | Input Text | No | Permite listar las obras hijas vinculadas a un Itemplan Madre. | ✅ Dato entregado. |
| **Itemplan Clon** | Input Text | No | Filtra las obras que han sido creadas por clonación. | ✅ Dato entregado. |
| **Botón CONSULTAR** | Botón Primario | **Sí** | Ejecuta la validación de contrato paquetizado (PQT) y carga la grilla. | ✅ Dato entregado. |
| **Botón EXPORTAR CSV** | Botón Secundario | No | Descarga el reporte consolidado en archivo `.csv`. | ✅ Dato entregado. |

---

### 3.2 Grilla de Resultados (Columnas y Catálogo de 19 Acciones Operativas)

| Columna en Grilla | Tipo de Datos | Descripción / Ejemplo | ⚠️ Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **ACCIÓN** | Menú Acciones (19 Botones) | Menú desplegable con iconos interactivos de gestión operativa. | ✅ Dato entregado (Ver matriz 3.3). |
| **ITEM MADRE** | Texto | Código del Itemplan Padre (si aplica). | ✅ Dato entregado. |
| **ITEMPLAN** | Texto | Código único de obra (ej: `26-9999699704`). | ✅ Dato entregado. |
| **ESTADO PLAN** | Badge / Texto | Estado de la obra (ej: `Cancelado`, `En Aprobación`, `En Ejecución`, `Terminado`). | ✅ Dato entregado. |
| **AÑO** | Texto / Numérico | Año de la fase (ej: `2026`). | ✅ Dato entregado. |
| **OC** | Texto | Número de Orden de Compra vinculada. | ✅ Dato entregado. |
| **NOMBRE** | Texto | Descripción del proyecto (ej: `COBRA ARM RUTA APAGADO...`). | ✅ Dato entregado. |
| **PROYECTO** | Texto | Nombre del macro-proyecto (ej: `OPEX DESPLIEGUE`). | ✅ Dato entregado. |
| **SUBPROYECTO** | Texto | Subproyecto asignado (ej: `RUTA APAGADO COBRE - 26`). | ✅ Dato entregado. |
| **PROVEEDOR** | Texto | Empresa Colaboradora / Contratista (ej: `COBRA`). | ✅ Dato entregado. |
| **MDF/NODO** | Texto | Código de central o nodo (ej: `SBU0-SAN BORJA`). | ✅ Dato entregado. |
| **ZONAL** | Texto | Zonal geográfica (ej: `LIMA OESTE`). | ✅ Dato entregado. |
| **CLON** | Badge (`SI`/`NO`) | Indica si es una obra clonada (`NO`). | ✅ Dato entregado. |
| **IP CLON** | Texto | Código del Itemplan Origen si fue clonado. | ✅ Dato entregado. |
| **FEC. PREV. EJECUCION** | Fecha (`YYYY-MM-DD`) | Fecha estimada de término (ej: `2026-04-30`). | ✅ Dato entregado. |
| **FEC LIQUIDACION** | Fecha (`YYYY-MM-DD`) | Fecha real de liquidación de obra. | ✅ Dato entregado. |
| **SUBESTADO TRUNCO** | Texto | Motivo de detención si aplica. | ✅ Dato entregado. |
| **PRIORIZADO** | Badge (`SI`/`NO`) | Marca de prioridad operativa (`NO`). | ✅ Dato entregado. |
| **SIOM** | Badge (`SI`/`NO`) | Marca de integración con sistema SIOM (`NO`). | ✅ Dato entregado. |
| **COTIZACIÓN** | Badge (`SI`/`NO`) | Indica si requiere/mantiene cotización (`SI`). | ✅ Dato entregado. |
| **Sin Zonificación** | Badge (`SI`/`NO`) | Indicador de exención de zonificación (`NO`). | ✅ Dato entregado. |
| **UIP** | Texto | Código de Unidad de Inversión de Proyecto. | ✅ Dato entregado. |

---

### 3.3 Matriz de Botones de Acción Operativa (19 Opciones)

| Acción / Botón | Icono / Tipo | Condición Funcional / Regla de Negocio |
| :--- | :--- | :--- |
| **1. Gestión de Obra** | Botón Primario | Muestra aviso si la obra está cerrada/cancelada o redirige a la consola de control. |
| **2. Análisis Económico** | Icono Dinero | Abre modal con desglose de montos de Mano de Obra (MO), Materiales y valorizaciones. |
| **3. Evidencias / Fotos ZIP** | Icono Carpeta | Permite descargar el paquete ZIP con evidencias fotográficas acumuladas. |
| **4. Diagrama Gantt** | Icono Cronograma | Visualización del cronograma de ejecución del Itemplan. |
| **5. Log de Movimientos** | Icono Lupa | Muestra la traza histórica de cambios de estado del Itemplan. |
| **6. Log Orden de Compra** | Icono Lupa OC | Presenta la traza de solicitudes y estados de la Orden de Compra (OC). |
| **7. Paradas de Reloj** | Icono Temporizador | Permite registrar o auditar paradas de reloj si la obra está activa. |
| **8. Gestión Ambiental EIA** | Icono Formulario | Abre formulario de estudios de impacto ambiental si el subproyecto lo requiere. |
| **9. Salvoconducto Reembolso** | Icono Avance Rápido| Habilita excepción para reembolso si no ha sido aplicado previamente. |
| **10. Reanudar Trunco/Suspendido**| Icono Reanudar | Activo únicamente cuando la obra está en estado `TRUNCO` o `SUSPENDIDO`. |
| **11. Truncar / Cancelar** | Icono Detener | Activo en estados primarios (Pre-Registro, Pre-Diseño, Licencia, Aprobación). |
| **12. Paralización** | Icono Alerta | Resalta la fila en amarillo (`#FDF96D`) y permite gestionar/revertir paralización. |
| **13. Código SIOM** | Icono Laptop | Se activa cuando la obra cuenta con registros en el sistema SIOM. |
| **14. Edición de Montos** | Icono Carrito | Activo para proyectos SISEGOS en fases de Diseño, Licencia, Aprobación o En Obra. |
| **15. Documentos CV** | Icono Maletín | Para subproyectos integrales / cableado de edificios (expedientes TSS). |
| **16. Gestión Obra Pública** | Icono Alerta OC | Activo para proyectos categorizados como Obra Pública. |
| **17. Reversión OTs SIROPE** | Icono Revertir | Permite reenviar o revertir tramas SIROPE (`AC`, `COAX`, `FO`). |
| **18. Crear Clones** | Icono Copiar | Permite clonar la obra si el Itemplan Madre está certificado. |
| **19. Acta de Certificación** | Icono Documento | Descarga el PDF del acta oficial si la Orden de Compra está atendida. |

---

### 3.4 Consola de Control de Detalle de Obra y Sub-Modal de Inspección de PO / PTR

Al hacer clic en el hipervínculo interactivo del código de **Itemplan** en la grilla de resultados (o al invocar la opción "Gestión de Obra"), el usuario navega a la **Consola Unificada de Control de Detalle de Obra** respaldada por el flujo [`FLUJO-FIJ-DETALLE-OBRA`](../../02_contexto/flujos/fija/detalle_obra.md).

#### 3.4.1 Estructura de Tarjetas por Estación Técnica y Áreas Funcionales (`MAT_*` / `MO_*`)
La pantalla organiza visualmente la obra en bloques de **Estaciones Operativas** (`FO`, `COAXIAL`, `DC`, `UM`, `LICENCIA`):
- **Encabezado de Estación:** Identificador de Estación, Nombre/Descripción Técnica y Estado del Expediente (`CON EXPEDIENTE`, `VALIDADO`, `FINALIZADO`).
- **Áreas de Materiales (`MAT_*`):** Presenta las POs de insumos y materiales emitidas para dicha estación. Al hacer clic en el código de la PO, abre el Sub-Modal de Información de PO.
- **Áreas de Mano de Obra (`MO_*`):** Presenta las POs de baremo y servicios operativos. Al hacer clic en el código de la PO, abre el Sub-Modal de Información de PO con similar comportamiento.

#### 3.4.2 Sub-Modal de Inspección: "Información de la PO" (Materiales y Mano de Obra)
Al seleccionar el código de una PO dentro de cualquier tarjeta de Área (`MAT_*` o `MO_*`), el sistema despliega un sub-modal de control organizado en **5 Pestañas Funcionales**:

1. **Pestaña DETALLE PO:** 
   - **Campos:** Código PO, Estado Actual (ej: *Aprobado*, *Pre-Aprobado*, *Pre-Cancelado*), Nombre del Proyecto, Subproyecto, Código VR, Área asignada, Jefatura Territorial, EECC contratista, Central/Nodo, Almacén de origen y Monto Total valorizado.
   - **Acción:** Botón **"Solicitar Cancelación"** (permite emitir la solicitud de anulación previa validación de motivos parametrizados y estado del plan).
2. **Pestaña LOG PO:** 
   - **Campos:** Tabla de auditoría histórica con Estado de la PO, Fecha/Hora exacta del evento y Usuario ejecutor (ej: *Gestor Integratel* o *RPA SAP User*).
3. **Pestaña VALE RESERVA (VR):** 
   - **Campos:** Tabla con Código de Material, Descripción Técnica, Unidad de Medida (UDM), Cantidad Solicitada/Ingresada, Registro en SAP / Cantidad Necesaria, Contabilizado SAP / Cantidad Reducida, Pendiente Contabilizar y Material Devuelto.
4. **Pestaña PARTIDAS:** 
   - **Campos:** Tabla con Partidas de baremo cotizadas, descripción, metrado, precio unitario y subtotal.
5. **Pestaña PRESUPUESTO:** 
   - **Campos:** Código PEP / Grafo asignado, partida presupuestal y saldo ejecutado.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Control de Acceso RBAC** | El usuario debe poseer el rol autorizado para visualizar el módulo Fija. | ✅ Validado. |
| **`RN-GLO-004`** | **Límite de Descarga CSV** | La exportación a CSV no debe exceder los 10,000 registros por consulta. | ⚠️ Confirmar si se aplica paginación previa. |
| **`RN-FIJ-001`** | **Identificación Única de Obra** | El código de Itemplan es único y sigue la estructura `AA-NNNNNNNNNN`. | ✅ Validado. |
| **`RN-FIJ-002`** | **Filtro de Cascadas Proyecto-Subproyecto** | La lista de Subproyectos solo muestra elementos habilitados para el Proyecto. | ✅ Validado. |
| **`RN-FIJ-005`** | **Validación Contrato Paquetizado** | Antes de cargar la consulta, el sistema valida si el Itemplan pertenece a un contrato paquetizado (`PE/CO Paquetizado`). | ✅ Validado. |
| **`RN-FIJ-006`** | **Sincronización SIROPE** | Procesa las tramas técnicas (`AC`, `COAX`, `FO`) antes de confirmar estado final. | ✅ Validado. |
| **`RN-FIJ-008`** | **Jerarquía Itemplan Madre - Hijo** | Al buscar por Itemplan Madre, la grilla retorna todas las obras hijas asociadas. | ✅ Validado. |
| **`RN-FIJ-009`** | **Herencia de Clonación** | Si `CLON = SI`, debe mostrarse la referencia `IP CLON` correspondiente. | ✅ Validado. |
| **`RN-FIJ-012`** | **Pase a Estado TERMINADO** | Evalúa pase a `TERMINADO` en Planta Externa al validar estado `PRE_LIQUIDADO` o `TRUNCO`. | ✅ Validado. |
| **`RN-FIJ-018`** | **Generación PO Licencias** | Genera PO de Licencias de Gestión para obras en `PRE_LIQUIDADO` o `TERMINADO`. | ✅ Validado. |
| **`RN-FIJ-019`** | **Alerta Visual por Paralización** | Resalta filas en amarillo (`#FDF96D`) cuando existan paralizaciones vigentes. | ✅ Validado. |
| **`RN-FIJ-020`** | **Descarga de Acta de Certificación** | Emite el PDF del acta oficial cuando la Orden de Compra ha sido atendida. | ✅ Validado. |
| **`RN-FIJ-053`** | **Restricción Bloqueante por Exceso Pendiente** | Falla la pre-cancelación de PO si la obra registra solicitudes de exceso pendientes (`estado_valida IS NULL`). | ✅ Validado (*"Tiene una solicitud de exceso pendiente, verificar."*). |
| **`RN-FIJ-054`** | **Matriz de Pre-Cancelación por Estado de PO** | Estado `REGISTRADO`: Eliminación + Log. Estado `PREAPROBADO/LIQUIDADO`: Conmuta a Estado 8 (`PRE_CANCELADO`). Estado `APROBADO`: Combo de motivos de quiebre catalogados. | ✅ Validado. |
| **`RN-FIJ-055`** | **Recálculo Transaccional de Costo Materiales** | Al pre-cancelar una PO de Materiales, recalcula automáticamente el costo total y costo unitario de materiales (`costo_unitario_mat`). | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-022`  
  *Texto oficial:* *"La exportación del reporte de Itemplan se ha generado correctamente."*
- **Mensaje de Error en Validación de Paquetizado:** `MSG-ERR-020`  
  *Texto oficial:* *"No se pudo validar la condición de contrato paquetizado para el Itemplan ingresado. Intente nuevamente."*
- **Mensaje de Consulta Sin Resultados:** `MSG-ERR-021`  
  *Texto oficial:* *"No se encontraron obras o Itemplans que coincidan con los criterios de búsqueda especificados."*
- **Mensaje de Advertencia por Límite de Registros:** `MSG-ADV-004`  
  *Texto oficial:* *"La búsqueda superó los 10,000 registros. Use filtros más específicos para la descarga en CSV."*

---

## 6. Evidencias Visuales y Auditoría de Brechas

### Referencia Visual 01: Dataset de Prueba Entregado en CSV
* **Archivo local:** [`assets/dataset_ejemplo_consulta_itemplan.csv`](assets/dataset_ejemplo_consulta_itemplan.csv)  
* **Tipo de Referencia:** `[Dataset de Prueba - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Contiene la estructura de 22 columnas entregada en el insumo para validar la cabecera y el orden de los campos de la grilla de consulta.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
Característica: Consulta Consolidada de Itemplan y Consola de Control de Obra
  Como Analista de Red Fija / Gestor de Obra
  Quiero filtrar y consultar el listado de Itemplans por proyecto, subproyecto, Itemplan madre o clonado
  Para auditar el estado operativo, económico, de OC, paralizaciones y exportar el dataset a CSV

  @smoke @happy_path
  Escenario: Consulta exitosa de Itemplan con filtros aplicados y contrato paquetizado válido
    Dado que el gestor de obra se encuentra en la pantalla "Consulta de Itemplan"
    Y selecciona el Proyecto "OPEX DESPLIEGUE" y Subproyecto "RUTA APAGADO COBRE - 26"
    Y el año de fase por defecto es "2026"
    Cuando hace clic en el botón "CONSULTAR"
    Entonces el sistema verifica la condición de contrato paquetizado para las obras filtradas
    Y la validación de paquetizado responde de manera exitosa
    Y la grilla muestra los registros correspondientes incluyendo el Itemplan "26-9999699704"
    Y los campos "PROVEEDOR", "MDF/NODO" y "ZONAL" muestran "COBRA", "SBU0-SAN BORJA" y "LIMA OESTE" respectivamente

  @validation
  Escenario: Bloqueo de consulta por fallo en la validación de contrato paquetizado
    Dado que el gestor ingresa un código de Itemplan en el filtro de búsqueda
    Cuando hace clic en el botón "CONSULTAR"
    Y la validación de contrato paquetizado resulta no permitida
    Entonces el sistema muestra el mensaje de error "MSG-ERR-020"
    Y la grilla de resultados no carga la información detallada hasta resolver la validación

  @happy_path
  Escenario: Identificación visual de obra paralizada y gestión de paralizaciones
    Dado que el gestor ejecuta una consulta de obras en la grilla
    Y una de las obras retornadas registra una paralización activa
    Entonces el sistema resalta la fila correspondiente en color amarillo "#FDF96D"
    Y activa el botón de acción "Paralización" para gestionar o revertir la paralización

  @happy_path
  Escenario: Descarga de Acta de Certificación para Orden de Compra atendida
    Dado que una obra en la grilla cuenta con Orden de Compra en estado atendido
    Cuando el gestor selecciona la acción "Acta de Certificación" en la fila
    Entonces el sistema genera y descarga el archivo PDF con el acta oficial de certificación

  @happy_path
  Escenario: Búsqueda de obras hijas a partir de un Itemplan Madre
    Dado que el gestor ingresa el código "26-8888001122" en el filtro "Itemplan Madre"
    Cuando hace clic en el botón "CONSULTAR"
    Entonces el sistema retorna todas las obras hijas vinculadas a dicho Itemplan Madre
    Y muestra la relación en la columna "ITEM MADRE" de la grilla

  @happy_path
  Escenario: Exportación exitosa de resultados a formato CSV
    Dado que la grilla contiene 150 registros cargados tras una consulta exitosa
    Cuando el gestor me hace clic en el botón "EXPORTAR CSV"
    Entonces el sistema genera el archivo "exportar_itemplan.csv" con la cabecera exacta de 22 columnas
    Y muestra el mensaje de éxito "MSG-SUC-022"

  @negative
  Escenario: Consulta de Itemplan sin coincidencia de resultados
    Dado que el gestor aplica un filtro con un código de Itemplan inexistente "99-0000000000"
    Cuando hace clic en el botón "CONSULTAR"
    Entonces el sistema no muestra filas en la grilla
    Y despliega el mensaje informativo "MSG-ERR-021"
```
