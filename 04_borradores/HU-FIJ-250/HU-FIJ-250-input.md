---
id: "HU-FIJ-250"
title: "Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDPENDIENTES"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-249"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandPendientes"
  permission_db_id: 65
  endpoint: "controllers/cf_plantaInterna/C_bandeja_pendientes.php::getDataTableItem"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-250`  
> **Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-250` (✅ Entregado)
* **Título de la Historia:** Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Interna Pendiente (`/bandPendientes`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) (Perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Auditar analíticamente en la grilla los importes acumulados de Costo Materiales (`COSTO MAT`), Costo Mano de Obra (`COSTO MO`) y Total consolidado, comprobar la coherencia de la columna `FEC. EJEC.` exclusivamente como Fecha Prevista de Ejecución planificada, asociar cada registro a sus campos de trazabilidad (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`) y visualizar el identificador numérico interno de estado de la PTR, (✅ Entregado)
* **Valor / Beneficio (Para):** Conciliar los importes valorizados de la obra con los compromisos contractuales de las contratas, supervisar los plazos límites de culminación sin distorsiones semánticas y verificar la integridad matemática previa a la preliquidación. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de supervisión de órdenes en centrales y nodos.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Operador de Empresa Colaboradora. Consulta órdenes asignadas a su contrata (`custom:eecc_id`).
  * `DESPLIEGUE_SOPORTE` (ID `106`) y `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte operativo y TI.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:ptr_pendiente_pin:read` (homologado con Permiso DB ID `65`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`.
* **Comportamiento en Frontend (Angular 18+):** Renderizado de columnas numéricas formateadas bajo pipes monetarios (`currency:'PEN':'symbol':'1.2-2'`) y directivas de formato de fechas.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/pendientes` proyecta los DTOs con tipos de datos `BigDecimal` garantizando precisión aritmética estricta.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La fiscalización de montos y fechas en la bandeja pendiente es un control esencial para evitar desviaciones antes de que la contrata emita su preliquidación manual en el Hito 9.6. Conforme a `RN-FIJ-018`, es crítico aclarar que la columna `FEC. EJEC.` representa la fecha prevista y no la fecha de pase a obra.
* **Paso previo en la operación:** El usuario accede a la grilla y delimita los registros mediante los filtros de cabecera (`HU-FIJ-249`).
* **Paso posterior en la operación:** Con los montos y plazos auditados, el operador exporta los reportes para su comité de seguimiento (`HU-FIJ-251`).
* **Premisas de Estado:** Las órdenes consultadas pertenecen a **Itemplans en estado `EN OBRA` (`ID 3`)** y muestran las **PTRs activas (`estado_ptr = 1`, valor numérico `1` en la columna `ESTADO`)**.
* 🚫 **Fuera de Alcance:** La modificación de partidas o importes (no se permite edición en esta bandeja) y la tramitación de pagos o liquidaciones.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `tbl`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas del sistema en producción (`assets/auditoria y control.png`).

### 3.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA PTR INTERNA PENDIENTE                                                                                                                           [EECC / TDP] [X]|
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA DE AUDITORÍA ECONÓMICA Y CONTROL DE FECHAS (tblPtrsPendientesPin - 11 Columnas de Solo Lectura):                                                                 |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| | ITEMPLAN      | PTR            | SUBPROYECTO                | MDF/NODO            | ZONAL      | EECC     | FEC. EJEC. | COSTO MAT | COSTO MO  | TOTAL     | ESTADO | |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| | 25-5476731912 | 2025-960600001 | OBRAS B2B CAPEX C.T.       | CUYA-YAURI          | CUZCO      | LARI     | 2025-11-03 |  9,450.00 | 30,041.60 | 39,491.60 |      1 | |
| | 25-5843130906 | 2025-951300205 | OBRAS B2B CAPEX C.RI.      | CA-CALLAO           | LIMA OESTE | DOMINION | 2026-02-24 |  1,470.00 |  2,347.00 |  3,817.00 |      1 | |
| | 25-6493886972 | 2025-960600002 | OBRAS B2B CAPEX C.T.       | CUYA-YAURI          | CUZCO      | LARI     | 2025-11-14 |      0.00 | 20,090.32 | 20,090.32 |      1 | |
| | 25-7733413445 | 2025-1580100002| MICROONDAS CAPEX 2026      | ICPI-PISCO          | ICA        | DOMINION | 2026-01-27 |  5,976.00 | 13,941.18 | 19,917.18 |      1 | |
| | 25-9123310680 | 2025-961200004 | OBRAS MAYORISTA OPEX C.T.  | LOIQ-IQUITOS-IQUITOS| IQUITOS    | LARI     | 2025-12-28 |  1,061.32 | 15,705.85 | 16,767.17 |      1 | |
| | 25-9770851729 | 2025-1581500002| MICROONDAS CAPEX 2026      | PICH-CHULUCANAS     | PIURA      | DOMINION | 2026-01-27 |  5,706.00 | 13,377.90 | 19,083.90 |      1 | |
| | 26-1011215798 | 2026-1701300097| OBRAS SERVIDORES CACHE     | ARAR-AREQUIPA PRX   | AREQUIPA   | DOMINION | 2026-06-30 |  1,442.08 |  3,825.61 |  5,267.69 |      1 | |
| | 26-1030621542 | 2026-1691300051| OBRAS OPEX CT MAGDALENA ...| MAU2-SAN MIGUEL LIM | LIMA OESTE | DOMINION | 2026-05-17 |      0.00 |  1,408.20 |  1,408.20 |      1 | |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| Reglas de consistencia:                                                                                                                                                 |
| [Columna 1: ITEMPLAN texto plano sin enlace]      | [Columna 4: Cabecera oficial MDF/NODO (central técnica)]                                                            |
| [Columna 7: FEC. EJEC. = Fecha Prevista Planif.]  | [Columna 10: TOTAL = COSTO MAT + COSTO MO (Consistencia matemática RN-FIJ-019)]                                      |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

---

### 3.2 Matriz de Campos y Catálogo de Componentes UI

> **Aclaración de Modelado y Trazabilidad de Campos (Poka-Yoke):**  
> * **Trazabilidad de Cabecera:** Aunque los filtros de búsqueda corresponden funcionalmente a `HU-FIJ-249`, cada fila de la grilla expone unívocamente las columnas de identificación (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`) que contextualizan los importes y fechas auditados en esta historia.  
> * **Columnas de la Grilla (11 Columnas Oficiales):** Se desglosan explícitamente todas las 11 columnas con su correspondiente cabecera oficial, tipo de dato y comportamiento reactivo de auditoría.

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `tblPtrsPendientesPin` | Grilla de Auditoría | Grilla DataTable | Sí | Contenedor tabular principal de 11 columnas operativas de solo lectura. | Renderiza el listado paginado (15 reg/página) de órdenes activas de Planta Interna. Permite ordenamiento y verificación analítica. |
| `lblItemplanPlano` | `ITEMPLAN` | Etiqueta de Texto | Sí | Columna 1: Código unívoco de obra en texto plano. | **Sin hipervínculos.** Formato inmutable para preservar la naturaleza de solo lectura (`RN-FIJ-017`). |
| `lblPtr` | `PTR` | Etiqueta de Texto | Sí | Columna 2: Código unívoco de la Petición de Trabajo (ej. `2025-960600001`). | Solo lectura en texto estándar. Identificador de la orden a auditar. |
| `lblSubproyecto` | `SUBPROYECTO` | Etiqueta de Texto | Sí | Columna 3: Nombre descriptivo de la línea de inversión técnica (ej. `OBRAS B2B CAPEX C.T.`). | Solo lectura. Contextualiza el presupuesto financiero asignado. |
| `lblMdfNodo` | `MDF/NODO` | Etiqueta de Texto | Sí | Columna 4: Central técnica o sala MDF (ej. `CUYA-YAURI`, `CA-CALLAO`). | Solo lectura. Representa la ubicación física de la infraestructura. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Columna 5: Demarcación territorial operativa (ej. `CUZCO`, `LIMA OESTE`). | Solo lectura. Ámbito geográfico de la supervisión. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Columna 6: Razón social de la Empresa Colaboradora asignada (ej. `LARI`, `DOMINION`). | Solo lectura. Permite contrastar los compromisos contractuales de la contrata. |
| `lblFechaPrevistaEjecucion` | `FEC. EJEC.` | Fecha (`YYYY-MM-DD`) | Sí | Columna 7: **Fecha Prevista de Ejecución:** Fecha programada en cronograma (ej. `2025-11-03`). | Solo lectura (`RN-FIJ-018`). No corresponde a la fecha de pase a obra. Formato ISO `YYYY-MM-DD`. |
| `lblCostoMateriales` | `COSTO MAT` | Decimal Moneda (PEN) | Sí | Columna 8: Costo valorizado acumulado de materiales asignados a la PTR (ej. `9,450.00`). | Solo lectura formateado bajo pipe monetario con separador de miles y 2 decimales. Alineado a la derecha. |
| `lblCostoManoObra` | `COSTO MO` | Decimal Moneda (PEN) | Sí | Columna 9: Costo valorizado de mano de obra según partidas y baremos (ej. `30,041.60`). | Solo lectura formateado bajo pipe monetario con separador de miles y 2 decimales. Alineado a la derecha. |
| `lblCostoTotalConsolidado` | `TOTAL` | Decimal Moneda (PEN) | Sí | Columna 10: Importe consolidado: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$ (ej. `39,491.60`). | Solo lectura matemática (`RN-FIJ-019`). Resaltado visual para contraste de cierre financiero. |
| `lblEstadoPtrId` | `ESTADO` | Numérico Entero | Sí | Columna 11: Identificador numérico interno del estado de la PTR en base de datos (`estado_ptr = 1`, Itemplan en `EN OBRA` [`ID 3`]). | Solo lectura en texto plano. Representa el estado activo de la PTR en el modelo de persistencia. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Visualización autorizada a los 5 perfiles con Permiso DB ID 65. | Seguridad |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Los valores presentados provienen de las tablas maestras de PTRs y partidas sin alteraciones. | Integridad de Datos |
| `RN-FIJ-001` | Validación de Itemplan y Existencia Operativa | Las órdenes auditadas pertenecen a Itemplans válidos en el maestro de obras. | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Peticiones de trabajo asociadas a centrales y salas técnicas cerradas. | Dominio Operativo |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Todas las órdenes listadas pertenecen exclusivamente a Planta Interna (`idTipoPlanta = 2`). | Integridad de Segmento |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja opera como un tablero de solo lectura. Queda prohibida la inclusión de hipervínculos navegables o botones de mutación. | Poka-Yoke de Interfaz |
| `RN-FIJ-018` | Semántica de la Fecha Prevista de Ejecución | La columna `FEC. EJEC.` refleja **únicamente la Fecha Prevista de Ejecución planificada**. No representa ni debe confundirse con la fecha de transición al estado "EN OBRA". | **Regla Semántica Crítica** |
| `RN-FIJ-019` | Integridad y Formulación Matemática de Totales | El importe de la columna `TOTAL` debe ser exactamente igual a: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$. | Consistencia Matemática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Confirmación y Error:**
  * `MSG-FIJ-746`: `"Consulta de órdenes de Planta Interna en ejecución completada con éxito."` (Recuperación conforme de datos).
  * `MSG-FIJ-744`: `"Ocurrió un error al compilar los registros de la bandeja de pendientes."` (Error de comunicación o base de datos).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`lblFechaPrevistaEjecucion` (Columna FEC. EJEC.):**
  * *Función Operativa:* Proveer visibilidad del plazo límite planificado para la ejecución física en sala técnica.
  * *Evento / Acción Disparadora:* Renderizado de fila en grilla.
  * *Validación y Reglas Asociadas:* Exclusivamente Fecha Prevista (`RN-FIJ-018`). En caso de discrepancias de fechas, el auditor verifica los compromisos contractuales de la EECC.
  * *Feedback Visual al Usuario:* Texto formateado en fecha corta estándar (`YYYY-MM-DD`).

* **`lblCostoMateriales`, `lblCostoManoObra` y `lblCostoTotalConsolidado` (Columnas Financieras):**
  * *Función Operativa:* Exponer el desglose monetario consolidado de la PTR.
  * *Evento / Acción Disparadora:* Carga de datos en tabla.
  * *Validación y Reglas Asociadas:* El backend valida que la sumatoria sea consistente en cada registro (`RN-FIJ-019`). No se admiten discrepancias de redondeo decimal.
  * *Feedback Visual al Usuario:* Valores formateados en moneda peruana con dos decimales, alineados a la derecha para facilitar la lectura tabular comparativa.

* **`lblEstadoPtrId` (Columna ESTADO):**
  * *Función Operativa:* Mostrar el estado relacional de la orden.
  * *Evento / Acción Disparadora:* Carga de fila.
  * *Validación y Reglas Asociadas:* Renderiza el valor numérico entero correspondiente al estado de la PTR en base de datos (`estado_ptr = 1`, sobre Itemplan en `EN OBRA` [`ID 3`]).
  * *Feedback Visual al Usuario:* Número centrado en la celda.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Celdas formateadas dentro de `mat-table` con estilos de auditoría financiera (anchos fijos de columna, tipografía tabular `Roboto Mono` para números).
* **Manejo de Estado Reactivo:** Pipe personalizado `PenCurrencyPipe` para formatear montos y directivas de formato de fechas.
* **Flujo de Interacción:**
  1. El usuario visualiza la grilla de pendientes (`HU-FIJ-249`).
  2. Localiza una orden específica y audita la columna `FEC. EJEC.`, constatando que corresponde a la fecha prevista planificada.
  3. Revisa `COSTO MAT` y `COSTO MO`, verificando que la columna `TOTAL` refleja la suma exacta.
  4. Constata el ID de estado y concluye su verificación técnica.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-250 @smoke @happy_path
Escenario: Verificación de la Fecha Prevista de Ejecución y Consolidación de Costos con datos reales
  Dado que el gestor visualiza la PTR "2025-960600001" vinculada al Itemplan "25-5476731912" en la grilla principal
  Cuando audita los valores de la fila
  Entonces comprueba que la columna "FEC. EJEC." muestra la Fecha Prevista de Ejecución planificada "2025-11-03"
  Y no muestra ninguna referencia a la fecha de pase o transición a obra
  Y comprueba que "COSTO MAT" es "9,450.00" y "COSTO MO" es "30,041.60"
  Y constata que la columna "TOTAL" es exactamente "39,491.60" cumpliendo la fórmula de RN-FIJ-019
  Y verifica que la columna "MDF/NODO" indique "CUYA-YAURI" y la Zonal sea "CUZCO"
  Y verifica que la columna "ESTADO" presenta el ID numérico interno "1".

@HU-FIJ-250 @negative @arithmetic_consistency
Escenario: Validación de consistencia matemática de totales
  Dado que el microservicio compila los registros de órdenes de Planta Interna
  Cuando un registro presenta discrepancia entre la suma de materiales y mano de obra versus el total
  Entonces el backend normaliza el cálculo asegurando la igualdad estricta TOTAL = COSTO MAT + COSTO MO
  Y expone el DTO íntegro sin inconsistencias financieras a la grilla.
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/auditoria y control.png`](assets/auditoria%20y%20control.png) | Captura de pantalla real de la Bandeja PTR Interna Pendiente en producción (`/bandPendientes`). | Valida los campos de auditoría económica (`COSTO MAT`, `COSTO MO`, `TOTAL`), control temporal de la fecha prevista planificada (`FEC. EJEC.`), código de estado interno (`ESTADO` = 1) y los identificadores de trazabilidad (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`). |
