---
flow_id: FLUJO-PAN-002
name: Flujo Oficial de Consulta Server-Side, Desglose de Estaciones/PO, Georreferenciación y Detalle Histórico de Obras Hijas
domain: pangeaco
application: PangeaCo / Gestión de Obra
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Obras Pangea / EECC / Supervisor / Auditor (Usuario RBAC)
  - Microfrontend Angular (Módulo Gestión de Obra)
  - Backend ms-pangeaco-query (Spring Boot 3 en AWS)
  - Base de Datos Histórica (pangea_db_dev)
  - Repositorio Cloud Storage (AWS S3) y Servicio de Mapas
---

# Flujo Oficial de Consulta Server-Side, Desglose de Estaciones/PO, Georreferenciación y Detalle Histórico de Obras Hijas

> **Identificador del Flujo:** `FLUJO-PAN-002`  
> **Dominio de Negocio:** `pangeaco`  
> **Módulo Funcional:** Gestión de Obra / `Consulta de Itemplan` y `Detalle Consulta`  
> **Microservicio Destino:** `ms-pangeaco-query` (Spring Boot 3 en AWS - Modo Solo Lectura)  
> **Base de Datos:** `pangea_db_dev`  
> **Servicios Relacionados:** AWS S3 (Descarga de evidencias y adjuntos de bitácora) y Visor Cartográfico (Coordenadas de Obra)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Especificar el flujo extremo a extremo (E2E) para la consulta paginada en servidor (*Server-Side*) de Obras Hijas (`Itemplan`), abarcando sus modales de auditoría rápida (Log de Estados, Estaciones con Órdenes de Pedido `PO` de Materiales y Mano de Obra, y Evidencias de Campo), así como la navegación hacia la vista dedicada de **Detalle Individual de Obra** con georreferenciación en mapa interactivo, última bitácora y pestañas históricas del ciclo de vida (`Licencia`, `En Obra`, `Liquidado`, `Terminado`) en modalidad 100% de solo lectura.

### 1.2 Alcance Funcional (Solo Lectura)
1. **Bandeja Paginada de Alto Volumen:** Consulta paginada en servidor con búsqueda rápida, selector de registros por página, visibilidad de columnas y filtros multicriterio (Código Itemplan, Proyecto, Subproyecto, Estados múltiples).
2. **Vínculo con Obra Madre:** Visualización explícita del código y nombre de la Obra Madre asociada a cada Itemplan Hijo.
3. **Auditoría de Estados del Itemplan:** Modal con el historial cronológico de transiciones de estado (`REGISTRADO`, `EN OBRA`, `LIQUIDADO`, `CERTIFICADO`), fecha, usuario, motivo y comentario.
4. **Exploración de Estaciones y Órdenes de Pedido (PO):** Modal de estaciones (ej. Fibra Óptica `FO`) que clasifica las POs en paneles de Materiales (`MAT`) y Mano de Obra (`MO`), permitiendo abrir el detalle de cada PO con sus pestañas de `LOG PO` y `DETALLE` (partidas baremadas o materiales valorizados).
5. **Consulta y Descarga de Evidencias:** Modal con la relación de archivos de evidencia, fechas de registro/actualización, usuario de carga, usuario validador y descarga directa desde almacenamiento cloud.
6. **Vista de Detalle Individual y Mapa:** Pantalla dedicada que presenta los metadatos de la obra, la tarjeta destacada con la descripción de la última bitácora y el mapa interactivo posicionado en las coordenadas (Latitud/Longitud) del edificio o sitio intervenido.
7. **Pestañas del Ciclo de Vida y Bitácora de Situaciones:** Navegación de solo lectura por las etapas de `Licencia` (entidades y expedientes por estación), `En Obra` (acceso al modal de Bitácora de Situaciones y descarga de evidencias de situación), `Liquidado` y `Terminado`.

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Pangea | Contratista (EECC) | Frontend Angular (UI) | ms-pangeaco-query | Cloud Storage (S3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Consulta Server-Side y Filtros** | **R** | **R** | C | **A / R** | - |
| **Auditoría de Log de Estados** | **R** | **R** | C | **R** | - |
| **Consulta de Estaciones y Detalle PO** | **R** | **R** | C | **R** | - |
| **Descarga de Evidencias de Campo** | **R** | **R** | C | **R** | **A / R** |
| **Visualización de Ficha Detalle y Mapa** | **R** | **R** | **R** | **R** | - |
| **Consulta de Pestañas (Licencia / Obra / Liquidado / Terminado)** | **R** | **R** | C | **R** | - |
| **Consulta de Bitácora de Situaciones** | **R** | **R** | C | **R** | **A / R** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo Poka-Yoke)

```mermaid
flowchart TD
    subgraph S1 ["1. Bandeja Principal de Consulta de Itemplan"]
        start_node(["🟢 Inicio: Acceso a Consulta de Itemplan"])
        act_nav["Navegar a: Menú Principal > Gestión de Obra > Consulta de Itemplan"]
        act_carga_ss["Cargar grilla paginada con registros iniciales y vínculo a Obra Madre"]
        decision_filtrar{"¿Desea aplicar<br>filtros multicriterio?"}
        act_modal_filtro["Abrir modal Filtrar: Ingresar Itemplan, Proyecto, Subproyecto o Estados"]
        act_aplicar_filtro["Presionar botón: Aceptar"]
        act_recargar_grilla["Ejecutar búsqueda paginada y actualizar contador de registros"]
        decision_hay_datos{"¿Existen registros<br>coincidentes?"}
        act_sin_datos["Mostrar estado vacío: No se encontraron obras para los filtros aplicados"]
        decision_accion_item{"¿Qué acción por fila<br>desea realizar?"}
    end

    subgraph S2 ["2. Modales de Auditoría Rápida desde Bandeja"]
        act_btn_log["Clic en botón: Ver Log de Estados"]
        act_modal_log["Desplegar modal Log de Estados con historial cronológico y usuarios"]

        act_btn_estaciones["Clic en botón: Ver Estaciones"]
        act_modal_estaciones["Desplegar modal Estaciones (FO) con paneles de Materiales y Mano de Obra"]
        act_btn_detalle_po["Clic en botón: Ver Detalle dentro de tarjeta de PO"]
        act_modal_detalle_po["Desplegar modal Detalle PO con pestañas: LOG PO y DETALLE de Partidas/Materiales"]

        act_btn_evidencia["Clic en botón: Ver Evidencias"]
        act_modal_evidencia["Desplegar modal Evidencia con metadatos de validación"]
        act_descargar_evi["Clic en icono Descarga: Obtener archivo desde Cloud Storage"]
    end

    subgraph S3 ["3. Vista de Detalle Individual y Georreferenciación"]
        act_btn_detalle_ind["Clic en botón: Ir a Detalle Consulta Individual"]
        act_cargar_ficha["Cargar Ficha Técnica, Fechas, Descripción Última Bitácora y Coordenadas"]
        act_render_mapa["Renderizar Mapa Interactivo con marcador en Latitud y Longitud de la obra"]
        decision_tab_ciclo{"¿Qué pestaña del ciclo<br>de vida desea consultar?"}
        
        act_tab_licencia["Pestaña Licencia: Visualizar entidades, expedientes, distritos y comprobantes por estación"]
        act_tab_en_obra["Pestaña En Obra: Visualizar resumen operativo"]
        act_btn_bitacora["Clic en botón: Bitácora de Situaciones"]
        act_modal_bitacora["Desplegar modal con historial de situaciones, comentarios y descarga de evidencia"]
        act_tab_liquidado["Pestaña Liquidado: Consultar estado de pre-liquidación y evidencias"]
        act_tab_terminado["Pestaña Terminado: Consultar consolidado de partidas de cierre"]
        
        end_node(["🔴 Fin: Consulta de Obra Hija Completada"])
    end

    start_node --> act_nav --> act_carga_ss --> decision_filtrar
    decision_filtrar -- "Sí" --> act_modal_filtro --> act_aplicar_filtro --> act_recargar_grilla
    decision_filtrar -- "No" --> act_recargar_grilla
    act_recargar_grilla --> decision_hay_datos
    decision_hay_datos -- "No" --> act_sin_datos --> act_modal_filtro
    decision_hay_datos -- "Sí" --> decision_accion_item

    decision_accion_item -- "Log de Estados" --> act_btn_log --> act_modal_log --> end_node
    decision_accion_item -- "Estaciones y PO" --> act_btn_estaciones --> act_modal_estaciones --> act_btn_detalle_po --> act_modal_detalle_po --> end_node
    decision_accion_item -- "Evidencias" --> act_btn_evidencia --> act_modal_evidencia --> act_descargar_evi --> end_node
    decision_accion_item -- "Detalle Individual" --> act_btn_detalle_ind --> act_cargar_ficha --> act_render_mapa --> decision_tab_ciclo

    decision_tab_ciclo -- "Licencia" --> act_tab_licencia --> end_node
    decision_tab_ciclo -- "En Obra" --> act_tab_en_obra --> act_btn_bitacora --> act_modal_bitacora --> end_node
    decision_tab_ciclo -- "Liquidado" --> act_tab_liquidado --> end_node
    decision_tab_ciclo -- "Terminado" --> act_tab_terminado --> end_node
```

---

## 3. Máquina de Estados Observables del Itemplan Hijo y de la PO

### 3.1. Ciclo de Vida Histórico del Itemplan Hijo
En el repositorio histórico, el Itemplan Hijo registra transiciones a través de los siguientes estados observables (con posibilidad de retorno histórico de `LIQUIDADO` a `EN OBRA` por observaciones previas a su certificación final):

```mermaid
stateDiagram-v2
    [*] --> REGISTRADO: Alta inicial de Itemplan Hijo
    REGISTRADO --> DISENO: Asignación de ingeniería
    DISENO --> EN_LICENCIA: Gestión municipal / concesionaria
    EN_LICENCIA --> EN_APROBACION: Validación de presupuesto
    EN_APROBACION --> EN_OBRA: Inicio de ejecución en campo
    EN_OBRA --> LIQUIDADO: Carga de pruebas y evidencias por EECC
    LIQUIDADO --> EN_OBRA: Observado en revisión técnica (Reproceso histórico)
    LIQUIDADO --> TERMINADO: Conformidad técnica de liquidación
    TERMINADO --> CERTIFICADO: Cierre económico en Obra Madre
    CERTIFICADO --> [*]
```

### 3.2. Ciclo de Vida Histórico de la Orden de Pedido (PO)
Dentro del modal `DETALLE PO` (pestaña `LOG PO`), cada PO refleja tres estados secuenciales:
1. **`REGISTRADO`**: PO generada con cantidades iniciales de partidas o materiales.
2. **`VALIDADO`**: Cantidades finales revisadas y aprobadas por el supervisor o validador.
3. **`CERTIFICADO`**: PO incorporada en la certificación económica final.

---

## 4. Árbol de Decisión y Reglas de Visualización Condicional

1. **Clasificación de PO en Modal Estaciones (`MAT` vs. `MO`):**
   - **Condición:** Al consultar las POs de una estación (ej. `FO`), el sistema evalúa la naturaleza del área de la PO.
   - **Rama Materiales (`MAT`):** Si corresponde a materiales, se ubica en la columna izquierda y su detalle despliega las columnas: `Material`, `Descripción`, `UDM`, `Precio`, `Cantidad Inicial`, `Cantidad Final`, `Total`.
   - **Rama Mano de Obra (`MO`):** Si corresponde a servicios/mano de obra, se ubica en la columna derecha y su detalle despliega las columnas: `Código`, `Partida`, `Baremo`, `Precio`, `Cantidad Inicial`, `Cantidad Final`, `Total`.
2. **Pestaña Activa por Defecto en Vista de Detalle Individual:**
   - **Condición:** Al abrir la pantalla de Detalle Individual de un Itemplan Hijo, el sistema evalúa el estado actual del plan para resaltar la pestaña contextual en la sección inferior, manteniendo habilitada la navegación de lectura entre las 4 pestañas (`Licencia`, `En Obra`, `Liquidado`, `Terminado`).
3. **Renderizado de Coordenadas en el Mapa:**
   - **Condición:** Se verifica que el Itemplan cuente con valores numéricos válidos de `Latitud` y `Longitud` dentro del rango geográfico nacional.
   - **Rama Válida:** Posiciona el marcador en el mapa interactivo con zoom a nivel de calle/edificio.
   - **Rama Sin Coordenadas:** Muestra aviso informativo *"Coordenadas geográficas no registradas para esta obra"* sin bloquear el resto de la ficha técnica.

---

## 5. Matriz de Caminos E2E (7 Dimensiones)

| Dimensión de Camino | Escenario Operativo | Comportamiento del Sistema (Frontend / Backend) | Estado Observable |
| :--- | :--- | :--- | :--- |
| **1. Camino Feliz (Paginación Server-Side)** | Usuario consulta la bandeja y navega entre páginas o busca un código específico. | Backend ejecuta consulta paginada e indexada retornando el bloque solicitado (10, 25, 50 o 100 registros) y el total general. | Grilla fluida con insignias de estado y botones de acción activos. |
| **2. Fallo de Validación / Búsqueda Vacía** | Usuario filtra por un código Itemplan inexistente o combinación sin resultados. | Backend responde HTTP 200 con `recordsFiltered: 0` y arreglo vacío. | Mensaje en tabla: *"No se encontraron registros coincidentes"*. |
| **3. Obra sin POs Registradas en Estación** | Usuario abre el modal `Estaciones` de un Itemplan que quedó en estado temprano sin PO generada. | Los contenedores `MAT` y `MO` muestran estado vacío informativo. | Texto en panel: *"Sin órdenes de pedido registradas en esta estación"*. |
| **4. Coordenadas Geográficas Inválidas o Nulas** | Usuario ingresa al Detalle Individual de una obra antigua sin latitud/longitud. | El panel de ubicación muestra campos con guion (`-`) y un contenedor estático informativo en lugar del mapa vacío. | Ficha técnica operativa al 100% sin errores de consola cartográfica. |
| **5. Archivo de Evidencia No Disponible en Cloud** | Usuario solicita descargar una evidencia o adjunto de bitácora cuyo objeto no existe en el bucket S3. | Backend intercepta la ausencia del objeto y retorna código controlado HTTP 404 con mensaje de negocio (`MSG-PAN-004`). | Notificación toast de advertencia sin redirigir a páginas de error XML de S3. |
| **6. Segregación por Empresa Colaboradora (RBAC)** | Usuario de contrata (EECC) intenta consultar por URL directa (`?itemplan=...`) una obra de otra contrata. | Backend valida pertenencia del Itemplan al `idEmpresaColab` del token JWT; rechaza con HTTP 403 Forbidden. | Pantalla de acceso restringido y redirección segura a la bandeja principal. |
| **7. Inmutabilidad en Lectura (Zero Side-Effects)** | Usuario consulta el detalle de un Itemplan en estado `PRE-LIQUIDADO` de planta externa. | A diferencia del legacy, el endpoint `GET` solo lee y proyecta la información sin ejecutar actualizaciones silenciosas de estado. | Estado histórico preservado íntegramente en la base de datos. |

---

## 6. Contratos Conceptuales de Integración (APIs de Solo Lectura)

### 6.1. Listado Paginado Server-Side de Itemplans Hijos
* **Método y Ruta:** `GET /api/v1/pangeaco/itemplans`
* **Parámetros de Consulta (Query Params):**
  - `itemplan` (opcional, string)
  - `idProyecto` (opcional, integer)
  - `idSubProyecto` (opcional, integer)
  - `estados` (opcional, lista separada por comas)
  - `search` (opcional, string para filtro rápido global)
  - `page` (integer, default: `0`)
  - `size` (integer, default: `10`)
* **Respuesta Esperada (HTTP 200):** Objeto paginado con `recordsTotal`, `recordsFiltered` y lista `data`: `itemplan`, `itemplanMadre`, `nombrePlanMadre`, `nombrePlan`, `subproyecto`, `cantidadFactorPlanificado`, `proveedor`, `idEstadoPlan`, `estadoPlan`, `fechaRegistro`.

### 6.2. Log de Estados del Itemplan Hijo
* **Método y Ruta:** `GET /api/v1/pangeaco/itemplans/{itemplan}/log-estados`
* **Respuesta Esperada (HTTP 200):** Lista cronológica con: `estado`, `fechaActualizacion`, `usuario`, `motivo`, `comentario`.

### 6.3. Estaciones y Órdenes de Pedido (PO) por Itemplan
* **Método y Ruta:** `GET /api/v1/pangeaco/itemplans/{itemplan}/estaciones`
* **Respuesta Esperada (HTTP 200):** Lista de estaciones (`FO`, etc.) agrupando sus POs por tipo (`MAT` y `MO`) con: `codigoPo`, `estadoPo`, `empresaColab`, `montoTotal`.

### 6.4. Detalle de Partidas/Materiales y Log de una PO
* **Método y Ruta:** `GET /api/v1/pangeaco/ordenes-pedido/{codigoPo}`
* **Respuesta Esperada (HTTP 200):**
  - `tipoArea` (`MAT` o `MO`)
  - `logEstados`: lista de `{ estadoPo, fechaRegistro, usuarioRegistro }`
  - `itemsDetalle`: lista de partidas/materiales con `{ codigo, descripcion, unidadMedida, baremo, precio, cantidadInicial, cantidadFinal, montoTotal }` y `costoTotalGeneral`.

### 6.5. Evidencias de Campo del Itemplan Hijo
* **Método y Ruta:** `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias`
* **Respuesta Esperada (HTTP 200):** Lista con: `correlativo`, `urlDescargaSegura`, `fechaRegistro`, `fechaActualizacion`, `usuarioCarga`, `usuarioValidacion`, `fechaValidacion`.

### 6.6. Ficha de Detalle Individual, Mapa y Ciclo de Vida
* **Método y Ruta:** `GET /api/v1/pangeaco/itemplans/{itemplan}/detalle-integral`
* **Respuesta Esperada (HTTP 200):**
  - `infoObra`: `itemplan`, `fechaRegistro`, `fechaUltimoEstado`, `nombrePlan`, `proyecto`, `subproyecto`, `estadoPlan`, `cantidad`, `fase`, `fechaInicio`, `fechaPrevEjecucion`, `ultimaBitacoraDescripcion`.
  - `ubicacion`: `latitud`, `longitud`, `proveedor`.
  - `licenciasPorEstacion`: lista de estaciones con sus entidades (`nro`, `entidad`, `nroExpediente`, `tipo`, `distrito`, `fechaInicio`, `fechaFin`, `comprobantes`).
  - `bitacoraSituaciones`: lista de `{ nro, itemplan, situacionDescripcion, comentario, urlDescargaEvidencia, fechaRegistro, usuarioRegistro }`.

---

## 7. Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/pangeaco.md`)

* **`RN-PAN-001` (Jerarquía Itemplan Madre/Hija):** Todo Itemplan Hijo muestra en la bandeja principal la trazabilidad hacia su Obra Madre (`ITEM PLAN(M)` y `NOMBRE PLAN(M)`).
* **`RN-PAN-004` (Valorización Diferenciada de PO por Área `MAT` vs. `MO`):** El detalle de una Orden de Pedido de Mano de Obra (`MO`) calcula el subtotal multiplicando `Baremo * Precio * Cantidad Final`, mientras que el de Materiales (`MAT`) multiplica `Precio * Cantidad Final` con su respectiva Unidad de Medida (`UDM`).
* **`RN-PAN-005` (Inmutabilidad Estricta en Consulta de Detalle):** La apertura de la vista de detalle individual y sus pestañas de ciclo de vida es estrictamente idempotente y de solo lectura; bajo ninguna circunstancia debe disparar cambios automáticos de estado en la base de datos.
* **`RN-PAN-013` (Consulta Paginada Server-Side y Filtrado Multicriterio):** La bandeja opera bajo paginación en servidor para altos volúmenes de datos, con ordenamiento y filtros por código de obra, proyecto, subproyecto y estados múltiples.
* **`RN-PAN-014` (Trazabilidad Cronológica de Transición de Estados del Itemplan Hijo):** El modal de Log de Estados expone la secuencia histórica de cambios de estado ordenados cronológicamente de forma ascendente con fecha, usuario, motivo estandarizado y comentarios, bajo estricta inmutabilidad.
* **`RN-PAN-015` (Trazabilidad y Consulta de Órdenes de Pedido en Estaciones):** Clasificación paralela de POs en paneles MAT y MO, con tarjetas de resumen y modal de detalle con pestañas de Log PO y desglose técnico-económico de solo lectura.
* **`RN-PAN-016` (Consulta y Descarga Segura de Evidencias de Campo del Itemplan Hijo):** Visualización tabular de archivos de evidencia en modal dedicado, con metadatos de auditoría (fechas de registro/actualización, usuario de carga, usuario validador y fecha de validación) y descarga directa segura desde AWS S3 en modo estrictamente de solo lectura.
* **`RN-PAN-017` (Ficha Técnica de Detalle Individual, Última Bitácora y Renderizado Georreferenciado en Mapa del Itemplan Hijo):** Presentación integral de datos maestros de la obra, indicador destacado con la descripción de la última situación de bitácora reportada (así como observaciones y comentarios de quiebre/rechazo) y visor cartográfico interactivo posicionado en las coordenadas geográficas (Latitud y Longitud) de la obra con marcador urbano, manejando estado vacío (`MSG-PAN-015`) ante coordenadas no registradas, bajo estricta inmutabilidad y cero efectos secundarios de escritura en base de datos.
* **`RN-PAN-018` (Consulta de Pestañas de Ciclo de Vida y Bitácora de Situaciones del Itemplan Hijo):** Navegación estructurada de solo lectura por las 4 pestañas operativas de la obra (`Licencia`, `En Obra`, `Liquidado`, `Terminado`), integrando la consulta tabular de expedientes y comprobantes por estación técnica en Licencia, el acceso al modal de historial cronológico de Bitácora de Situaciones de campo con descarga directa de archivos de sustento desde AWS S3, la consulta de evidencias en Liquidado y el consolidado de partidas en Terminado, bajo estricta inmutabilidad (`RN-PAN-005`), exclusión de toda mutación legacy y control de acceso multitenant por contrata (`RN-GLO-002`).
* **`RN-GLO-002` (Segregación Multitenant por EECC):** Restricción obligatoria de visibilidad de obras hijas y POs según la empresa colaboradora del usuario autenticado.


