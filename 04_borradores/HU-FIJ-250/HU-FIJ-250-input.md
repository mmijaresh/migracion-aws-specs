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
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandPendientes"
  permission_db_id: 65
  endpoint: "controllers/cf_plantaInterna/C_bandeja_pendientes.php::getDataTableItem"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-250`  
> **Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-250` (✅ Entregado)
* **Título de la Historia:** Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Interna Pendiente (`/bandPendientes`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) (Perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Auditar analíticamente en la grilla los importes acumulados de Costo Materiales (`COSTO MAT`), Costo Mano de Obra (`COSTO MO`) y Total consolidado, comprobar la coherencia de la columna `FEC. EJEC.` exclusivamente como Fecha Prevista de Ejecución planificada y visualizar el identificador numérico interno de estado de la PTR, (✅ Entregado)
* **Valor / Beneficio (Para):** Conciliar los importes valorizados de la obra con los compromisos contractuales de las contratas, supervisar los plazos límites de culminación sin distorsiones semánticas y verificar la integridad matemática previa a la preliquidación. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles técnicos autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:ptr_pendiente_pin:read` (Permiso DB ID `65`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`.
* **Comportamiento en Frontend (Angular 18+):** Renderizado de columnas numéricas formateadas bajo pipes monetarios (`currency:'PEN':'symbol':'1.2-2'`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/pendientes` proyecta los DTOs con tipos de datos `BigDecimal` garantizando precisión aritmética estricta.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La fiscalización de montos y fechas en la bandeja pendiente es un control esencial para evitar desviaciones antes de que la contrata emita su preliquidación manual en el Hito 9.6. Conforme a `RN-FIJ-018`, es crítico aclarar que la columna `FEC. EJEC.` representa la fecha prevista y no la fecha de pase a obra.
* **Paso previo en la operación:** El usuario accede a la grilla y delimita los registros mediante los filtros de cabecera (`HU-FIJ-249`).
* **Paso posterior en la operación:** Con los montos y plazos auditados, el operador exporta los reportes para su comité de seguimiento (`HU-FIJ-251`).
* **Premisas de Estado:** Las órdenes consultadas se encuentran en fase de ejecución activa (ID `1`).
* 🚫 **Fuera de Alcance:** La modificación de partidas o importes (no se permite edición en esta bandeja) y la tramitación de pagos o liquidaciones.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `tbl`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblNodoCentral` | Etiqueta de Texto | Sí | Muestra el nodo o local técnico donde se ejecuta la obra. | Solo lectura. Formato estándar (ej. `CHI-CALLAO`, `LOR-IQUITOS IQUITOS`). | ✅ Entregado |
| `lblZonalGeografica` | Etiqueta de Texto | Sí | Muestra la demarcación zonal operativa. | Solo lectura. Ámbito territorial (ej. `LIMA OESTE`, `IQUITOS`). | ✅ Entregado |
| `lblEeccAsignada` | Etiqueta de Texto | Sí | Razón social de la contratista encargada de los trabajos. | Solo lectura. Identificación de la contrata (ej. `LARI`, `DOMINION`). | ✅ Entregado |
| `lblFechaPrevistaEjecucion` | Etiqueta de Fecha | Sí | Muestra la **Fecha Prevista de Ejecución planificada** (`FEC. EJEC.`). | Solo lectura. Formato `YYYY-MM-DD`. **Regla Crítica (`RN-FIJ-018`):** No corresponde a la fecha de pase a obra. | ✅ Entregado |
| `lblCostoMateriales` | Etiqueta Numérica | Sí | Importe acumulado de materiales de la PTR (`COSTO MAT`). | Formato moneda nacional (`S/ #,##0.00`). Alineado a la derecha. | ✅ Entregado |
| `lblCostoManoObra` | Etiqueta Numérica | Sí | Importe acumulado de mano de obra según baremos (`COSTO MO`). | Formato moneda nacional (`S/ #,##0.00`). Alineado a la derecha. | ✅ Entregado |
| `lblCostoTotalConsolidado` | Etiqueta Numérica | Sí | Importe consolidado de la PTR (`TOTAL`). | Cumple estrictamente: $	ext{TOTAL} = 	ext{COSTO MAT} + 	ext{COSTO MO}$ (`RN-FIJ-019`). Resaltado en negrita. | ✅ Entregado |
| `lblEstadoPtrId` | Etiqueta Numérica | Sí | Visualiza el identificador numérico interno del estado. | Solo lectura. Muestra el ID numérico de BD (ej. `1`) conforme al modelo relacional. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Visualización autorizada a los 5 perfiles con Permiso DB ID 65. | Seguridad |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Los valores presentados provienen de las tablas maestras de PTRs y partidas. | Integridad de Datos |
| `RN-FIJ-018` | Semántica de la Fecha Prevista de Ejecución | La columna `FEC. EJEC.` refleja **únicamente la Fecha Prevista de Ejecución planificada**. No representa ni debe confundirse con la fecha de transición al estado "EN OBRA". | **Regla Semántica Crítica** |
| `RN-FIJ-019` | Integridad y Formulación Matemática de Totales | El importe de la columna `TOTAL` debe ser exactamente igual a: $	ext{TOTAL} = 	ext{COSTO MAT} + 	ext{COSTO MO}$. | Consistencia Matemática |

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
  * *Validación y Reglas Asociadas:* Renderiza el valor numérico entero correspondiente al estado operativo en base de datos.
  * *Feedback Visual al Usuario:* Número centrado en la celda.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Celdas formateadas dentro de `mat-table` con estilos de auditoría financiera (anchos fijos de columna, tipografía tabular `Roboto Mono` para números).
* **Manejo de Estado Reactivo:** Pipe personalizado `PenCurrencyPipe` para formatear montos y directivas de formato de fechas.
* **Flujo de Interacción:**
  1. El usuario visualiza la grilla de pendientes.
  2. Localiza una orden específica y audita la columna `FEC. EJEC.`, constatando que corresponde a la fecha prevista planificada.
  3. Revisa `COSTO MAT` y `COSTO MO`, verificando que la columna `TOTAL` refleja la suma exacta.
  4. Constata el ID de estado y concluye su verificación técnica.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-250 @smoke @happy_path
Escenario: Verificación de la Fecha Prevista de Ejecución y Consolidación de Costos
  Dado que el gestor visualiza la PTR "2026-0610000001" en la grilla principal
  Cuando audita los valores de la fila
  Entonces comprueba que la columna "FEC. EJEC." muestra la Fecha Prevista de Ejecución planificada
  Y no muestra ninguna referencia a la fecha de pase o transición a obra
  Y comprueba que "COSTO MAT" es "S/ 1,200.00" y "COSTO MO" es "S/ 2,450.00"
  Y constata que la columna "TOTAL" es exactamente "S/ 3,650.00" cumpliendo la fórmula de RN-FIJ-019
  Y verifica que la columna "ESTADO" presenta el ID numérico interno "1".

@HU-FIJ-250 @negative @arithmetic_consistency
Escenario: Validación de consistencia matemática de totales
  Dado que el microservicio compila los registros de órdenes de Planta Interna
  Cuando un registro presenta discrepancia entre la suma de materiales y mano de obra versus el total
  Entonces el backend normaliza el cálculo asegurando la igualdad estricta TOTAL = COSTO MAT + COSTO MO
  Y expone el DTO íntegro sin inconsistencias financieras a la grilla.
```\n