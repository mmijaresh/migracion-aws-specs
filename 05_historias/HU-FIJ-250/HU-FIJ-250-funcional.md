---
id: HU-FIJ-250
title: "Especificación Funcional: Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-015
  - RN-FIJ-017
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-250 — Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) con perfiles técnicos oficiales autorizados bajo el Permiso DB ID 65 (`DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149]).
* **Quiero:** Auditar analíticamente en la grilla principal los importes acumulados de Costo Materiales (`COSTO MAT`), Costo Mano de Obra (`COSTO MO`) y Total consolidado, comprobar la coherencia de la columna `FEC. EJEC.` exclusivamente como Fecha Prevista de Ejecución planificada, asociar cada registro a sus campos de trazabilidad (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`) y visualizar el identificador numérico interno de estado de la PTR.
* **Para:** Conciliar los importes valorizados de la obra con los compromisos contractuales de las contratas, supervisar los plazos límites de culminación sin distorsiones semánticas y verificar la integridad matemática previa a la preliquidación en sala técnica.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el ciclo de despliegue de infraestructura de Planta Interna (PIN), una vez que una orden de trabajo (PTR) supera las fases de cotización y aprobación y se emite la Solicitud de Orden de Compra (OC), los trabajos entran en fase de ejecución técnica directa dentro de centrales telefónicas, salas de datos o recintos MDF. Durante este período operativo (Hito 9.5), los gestores de Telefónica del Perú (TDP) y los operadores de las Empresas Colaboradoras (EECC) requieren una consola de monitoreo financiero y temporal que transparente de forma inequívoca los recursos comprometidos.

En el sistema legacy existían ambigüedades operativas recurrentes:
1. **Confusión en la Semántica de Fechas:** La columna de fecha de ejecución era frecuentemente malinterpretada como la fecha en que la obra pasó al estado "EN OBRA" o la fecha de liquidación, cuando en realidad constituye la **Fecha Prevista de Ejecución** planificada en el cronograma contractual. Esta distorsión generaba reclamos infundados de penalidades o desalineación en comités de seguimiento.
2. **Desglose y Consistencia Financiera:** La supervisión requería validar que la valorización de materiales suministrados (`COSTO MAT`) y las actividades de mano de obra (`COSTO MO`) cuadraran con exactitud matemática con el monto total consolidado (`TOTAL`), evitando discrepancias contables previas a la preliquidación.
3. **Inmutabilidad y Contexto Operativo:** Para salvaguardar la neutralidad del control de gestión, la grilla debe operar como un tablero de solo lectura, donde cada fila contextualice unívocamente la orden a través de sus identificadores territoriales y técnicos sin permitir mutaciones accidentales.

La presente historia modela la visualización analítica, las reglas de consistencia económica y el control temporal de las 11 columnas oficiales de la grilla de PTRs pendientes de Planta Interna.

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * Modelado de las 3 columnas financieras de auditoría: `COSTO MAT` (Costo Materiales), `COSTO MO` (Costo Mano de Obra) y `TOTAL` (Costo Total Consolidado).
  * Aplicación estricta de la regla de consistencia matemática `RN-FIJ-019`: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$.
  * Gobernanza semántica de la columna `FEC. EJEC.` conforme a `RN-FIJ-018`: despliegue en formato `YYYY-MM-DD` representando exclusivamente la Fecha Prevista de Ejecución programada.
  * Exposición de los 6 campos de trazabilidad contextual (`ITEMPLAN` en texto plano inmutable, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`).
  * Exposición de la columna `ESTADO` con el identificador numérico interno de la PTR (valor `1` para PTRs activas sobre obras en estado `EN OBRA`).
  * Formateo visual numérico en Soles (`PEN`) con separadores de miles, dos posiciones decimales y alineación a la derecha.
* **Fuera del Alcance:**
  * Filtros de cabecera de búsqueda (Proyecto, Subproyecto autocompletable, Itemplan) y eliminación del selector legacy de Tipo Planta (gestionados en `HU-FIJ-249`).
  * Edición o mutación de partidas, metrados o costos (la grilla es estrictamente de solo lectura bajo `RN-FIJ-017`).
  * Botones utilitarios de exportación masiva a Excel (.xlsx), CSV e impresión (especificados en `HU-FIJ-251`).
  * Trámites transaccionales de preliquidación o cierre de obra (manejados en la Bandeja de Validación PIN).

### 2.2 Disposición Visual de la Grilla de Auditoría (Wireframe Conceptual Markdown)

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
| Paginación: [<<] [<] 1 [2] [3] [>] [>>]  | Mostrando registros del 1 al 8 de 142             | Paginación fija: 15 Registros por vista                          |
| Reglas Críticas de Control:                                                                                                                                             |
| * Columna 1 (ITEMPLAN): Texto plano sin enlace clickeable (RN-FIJ-017).                                                                                                 |
| * Columna 4 (MDF/NODO): Denominación oficial de sala técnica o nodo físico.                                                                                             |
| * Columna 7 (FEC. EJEC.): Fecha Prevista de Ejecución planificada en cronograma (RN-FIJ-018). No es fecha de pase a obra.                                             |
| * Columna 10 (TOTAL): Cierre matemático estricto TOTAL = COSTO MAT + COSTO MO (RN-FIJ-019).                                                                            |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.3 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador UI | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `tblPtrsPendientesPin` | Grilla de Auditoría | Grilla Tabular DataTable | Sí | Contenedor principal de los registros de PTRs de Planta Interna en ejecución. | Estructura en 11 columnas de solo lectura. Soporta ordenamiento por encabezados y renderizado virtual para óptimo rendimiento. |
| `lblItemplanPlano` | `ITEMPLAN` | Etiqueta de Texto | Sí | Columna 1: Código unívoco de la obra (10 caracteres, ej. `25-5476731912`). | **Texto plano sin hipervínculos** (`RN-FIJ-017`). No interactivo para evitar navegación accidental durante la auditoría. |
| `lblPtr` | `PTR` | Etiqueta de Texto | Sí | Columna 2: Código unívoco de la Petición de Trabajo (ej. `2025-960600001`). | Solo lectura. Identificador operativo de la orden auditada. |
| `lblSubproyecto` | `SUBPROYECTO` | Etiqueta de Texto | Sí | Columna 3: Nombre de la línea de inversión técnica (ej. `OBRAS B2B CAPEX C.T.`). | Solo lectura. Contextualiza el presupuesto financiero asignado a la obra. |
| `lblMdfNodo` | `MDF/NODO` | Etiqueta de Texto | Sí | Columna 4: Sala técnica o recinto MDF donde se ejecutan los trabajos (ej. `CUYA-YAURI`). | Solo lectura. Representa la ubicación física y central de la infraestructura conforme a la evidencia de producción. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Columna 5: Demarcación territorial operativa (ej. `CUZCO`, `LIMA OESTE`). | Solo lectura. Ámbito geográfico del despliegue. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Columna 6: Razón social de la Empresa Colaboradora contratista (ej. `LARI`, `DOMINION`). | Solo lectura. En perfiles EECC, coincide estrictamente con la contrata del usuario autenticado. |
| `lblFechaPrevistaEjecucion` | `FEC. EJEC.` | Fecha (`YYYY-MM-DD`) | Sí | Columna 7: **Fecha Prevista de Ejecución** planificada en cronograma (ej. `2025-11-03`). | Solo lectura bajo `RN-FIJ-018`. Refleja exclusivamente el plazo límite planificado de culminación física. No representa fecha de pase a obra. Formato ISO estándar. |
| `lblCostoMateriales` | `COSTO MAT` | Decimal Moneda (PEN) | Sí | Columna 8: Importe acumulado valorizado de materiales asignados a la orden (ej. `9,450.00`). | Solo lectura. Formateado con pipe monetario (`PenCurrencyPipe`), separador de miles y 2 decimales. Alineado a la derecha. |
| `lblCostoManoObra` | `COSTO MO` | Decimal Moneda (PEN) | Sí | Columna 9: Importe acumulado de mano de obra según baremos y partidas (ej. `30,041.60`). | Solo lectura. Formateado con separador de miles y 2 decimales. Alineado a la derecha. |
| `lblCostoTotalConsolidado` | `TOTAL` | Decimal Moneda (PEN) | Sí | Columna 10: Importe consolidado: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$ (ej. `39,491.60`). | Solo lectura bajo `RN-FIJ-019`. Resaltado visual en negrita para contraste analítico. Alineado a la derecha. |
| `lblEstadoPtrId` | `ESTADO` | Numérico Entero | Sí | Columna 11: Identificador numérico interno del subestado de la PTR (ej. `1`) en obras `EN OBRA`. | Solo lectura en texto plano. Representa una PTR activa en ejecución física. Texto centrado. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC):** El acceso a la información económica y de plazos de la bandeja está restringido a usuarios con el **Permiso DB ID `65` (`Bandeja Pendiente PIN`)**. En caso de operadores de Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]), el backend aplica automáticamente una cláusula de segregación territorial que delimita la consulta exclusivamente a las órdenes asignadas a su propia empresa (`custom:eecc_id`).
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda consulta a los importes financieros de las órdenes de Planta Interna queda registrada pasivamente en la bitácora de auditoría del sistema para control de accesos a información valorizada y cumplimiento de gobernanza corporativa.
* **`RN-FIJ-001` (Validación de Itemplan y Existencia Operativa):** Toda PTR listada debe pertenecer a un código de Itemplan activo y válidamente catalogado en el maestro de obras de Red Fija.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las órdenes auditadas corresponden a actividades ejecutadas dentro de salas técnicas, nodos y centrales, sin interferencia con vías públicas ni requerimiento de licencias municipales.
* **`RN-FIJ-015` (Segmentación Estricta de Planta Interna):** Todas las órdenes desplegadas en la grilla pertenecen de forma invariable a la tipología de Planta Interna (`idTipoPlanta = 2`). El backend fija esta condición en la consulta, garantizando que no se mezclen órdenes de Planta Externa.
* **`RN-FIJ-017` (Carácter Estrictamente Informativo y Sin Hipervínculos):** La grilla es de carácter exclusivamente informativo y de supervisión pasiva. Queda prohibida la inclusión de hipervínculos navegables sobre el código del Itemplan o la presencia de botones de edición/mutación en las filas.
* **`RN-FIJ-018` (Semántica de la Fecha Prevista de Ejecución):** La columna `FEC. EJEC.` refleja **únicamente la Fecha Prevista de Ejecución planificada en cronograma**. No representa ni debe confundirse en ningún caso con la fecha de transición de la obra al estado "EN OBRA" ni con la fecha de cierre.
* **`RN-FIJ-019` (Integridad y Formulación Matemática de Totales):** El importe de la columna `TOTAL` debe cumplir obligatoriamente con la formulación matemática exacta:
  $$\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$$
  Cualquier posible distorsión por redondeo decimal en orígenes legacy debe ser normalizada por el backend antes de emitir el DTO.

### 3.2 Mensajería Oficial del Sistema (SSOT Desduplicada)

* `MSG-FIJ-746`: *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* (Mensaje emitido tras la carga conforme de los datos tabulares).
* `MSG-FIJ-744`: *"Ocurrió un error al compilar los registros de la bandeja de pendientes."* (Alerta de fallo interno de comunicación con base de datos o cómputo).
* `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* (Notificación informativa ante búsquedas sin registros coincidentes).
* `MSG-FIJ-742`: *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* (Bloqueo de seguridad por carencia de perfil o scope requerido).
* `MSG-FIJ-741`: *"Su sesión ha caducado, recargue la página nuevamente."* (Notificación de expiración del token JWT de autenticación).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    Start(["🟢 Inicio: Auditoría de PTRs de Planta Interna"]) --> CheckAuth{"¿Usuario cuenta con Permiso DB 65 activo?"}

    CheckAuth -->|No| AccessDenied["Bloquear visualización y emitir MSG-FIJ-742"]
    AccessDenied --> EndAuthErr(["🔴 Fin: Acceso Denegado por Seguridad"])

    CheckAuth -->|Sí| DetectProfile{"¿Tipo de Actor autenticado?"}

    DetectProfile -->|"Gestor TDP (Redes / Jefe / Soporte)"| ScopeTdp["Cargar vista global de órdenes PIN en ejecución"]
    DetectProfile -->|"Operador EECC (Contratista)"| ScopeEecc["Aplicar filtro mandatorio por EECC asignada"]

    ScopeTdp --> LoadGrid["Consultar backend fijando idTipoPlanta = 2"]
    ScopeEecc --> LoadGrid

    LoadGrid --> CheckData{"¿Se recuperaron registros coincidentes?"}

    CheckData -->|No| ShowEmpty["Desplegar aviso MSG-FIJ-743 en contenedor tabular"]
    ShowEmpty --> EndEmpty(["⚠️ Fin: Sin Órdenes Pendientes"])

    CheckData -->|Sí| FormatGrid["Renderizar Grilla de 11 Columnas de Solo Lectura"]

    FormatGrid --> AuditCols["Inspección Analítica del Auditor:"]
    AuditCols --> StepDate["1. Verificar FEC. EJEC. como Fecha Prevista de Ejecución (RN-FIJ-018)"]
    StepDate --> StepCosts["2. Auditar COSTO MAT y COSTO MO"]
    StepCosts --> VerifyMath{"¿TOTAL == COSTO MAT + COSTO MO? (RN-FIJ-019)"}

    VerifyMath -->|Conforme| ShowMathOk["Confirmar consistencia matemática en columna TOTAL"]
    VerifyMath -->|Discrepancia| FixMath["Backend normaliza cálculo y alerta consistencia"]
    FixMath --> ShowMathOk

    ShowMathOk --> StepContext["3. Validar Trazabilidad: ITEMPLAN plano, PTR, MDF/NODO, Zonal, EECC, Estado"]
    StepContext --> EndSuccess(["🔴 Fin: Auditoría Económica Concluida con Éxito"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Arquitectura Reactiva en Angular 18+ y Renderizado Financiero
* **Presentación Tabular con Angular Material (`mat-table`):** La grilla `tblPtrsPendientesPin` estructura sus celdas mediante tipografía de ancho uniforme (`JetBrains Mono` / `Roboto Mono`) para columnas numéricas y de fecha, garantizando que los decimales y fechas queden perfectamente alineados verticalmente.
* **Tubería Monetaria (`PenCurrencyPipe`):** Los campos `COSTO MAT`, `COSTO MO` y `TOTAL` aplican el formateador reactivo `PenCurrencyPipe`, el cual:
  1. Inserta el separador de miles con coma (ej. `30,041.60`).
  2. Fuerza la visualización de dos dígitos decimales invariables.
  3. No incluye caracteres de texto extraños dentro del valor numérico que interfieran con la lectura tabular.
* **Formateador de Fechas ISO:** La columna `FEC. EJEC.` procesa el valor de fecha bajo la directiva de formato local asegurando la presentación uniforme `YYYY-MM-DD` (ej. `2025-11-03`), suprimiendo estampas horarias o zonas que pudieran inducir a error.

### 5.2 Modelo Matemático de Consistencia de Costos (`RN-FIJ-019`)
El sistema aplica la regla algorítmica de conciliación de importes:
$$\text{TOTAL}_k = \text{COSTO MAT}_k + \text{COSTO MO}_k \quad \forall k \in \text{Registros}$$

Si una orden presenta `COSTO MAT = 0.00` (como en el caso de la PTR `2025-960600002` o `2026-169130051`), el importe consolidado adopta íntegramente el valor de `COSTO MO`:
$$\text{TOTAL} = 0.00 + 20,090.32 = 20,090.32$$

### 5.3 Carácter Inmutable de Texto Plano (`RN-FIJ-017`)
* La columna `ITEMPLAN` se renderiza como un elemento de texto plano estándar, sin enlaces de navegación, sin cursor pointer y sin eventos de clic asociados.
* Las filas de la grilla no cuentan con botones de acción (`Editar`, `Eliminar`, `Aprobar`). El operador no puede mutar datos desde este módulo.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Auditoría Económica y Control de Plazo)
1. El gestor de Integratel (`DESPLIEGUE_REDES_GESTOR`) ingresa a la Bandeja de PTR Interna Pendiente (`/bandPendientes`).
2. Visualiza la orden `2025-960600001` asociada al Itemplan `25-5476731912`, subproyecto `OBRAS B2B CAPEX C.T.` y central `CUYA-YAURI` en la Zonal `CUZCO`.
3. Examina la columna `FEC. EJEC.` y constata que el plazo límite de ejecución física en sala técnica está programado para el `2025-11-03`.
4. Inspecciona el desglose económico:
   * `COSTO MAT`: S/ 9,450.00
   * `COSTO MO`: S/ 30,041.60
   * `TOTAL`: S/ 39,491.60
5. Verifica que la suma $9,450.00 + 30,041.60 = 39,491.60$ cumple estrictamente la regla `RN-FIJ-019`.
6. Verifica que la contrata asignada es `LARI` y el estado operativo interno es `1`.
7. El gestor concluye la auditoría sin requerir ninguna acción mutacional sobre la plataforma.

### 6.2 Caso de Uso con Costo de Materiales Cero (Solo Mano de Obra)
1. El gestor consulta la PTR `2025-960600002` vinculada al Itemplan `25-6493886972`.
2. Observa que `COSTO MAT` presenta `0.00` debido a que la intervención en sala técnica solo requirió actividades de configuración y mano de obra técnica.
3. Observa que `COSTO MO` asciende a S/ 20,090.32 y la columna `TOTAL` refleja fielmente S/ 20,090.32.
4. Constata la coherencia matemática y la fecha prevista `2025-11-14`.

### 6.3 Caso de Uso para Empresa Colaboradora (Segregación de Contrata)
1. Un operador de la contrata `DOMINION` accede a la bandeja con perfil `TERRITORIO_INGENIERIA_CONTRATAS`.
2. El sistema aplica automáticamente la segregación por `custom:eecc_id`.
3. El operador únicamente visualiza órdenes asignadas a `DOMINION` (ej. PTR `2025-951300205` en Callao, PTR `2025-1580100002` en Pisco, PTR `2026-1701300097` en Arequipa).
4. No visualiza registros de `LARI` ni de otras contratas, preservando la confidencialidad comercial.

### 6.4 Caso de Uso de Excepción (Bloqueo por Falta de Permiso DB 65)
1. Un usuario autenticado en el portal intenta acceder a la bandeja sin contar con el Permiso DB ID 65.
2. El sistema deniega el acceso, emitiendo el mensaje `MSG-FIJ-742` e impidiendo la exposición de datos financieros.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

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
  Y verifica que la Empresa Colaboradora indique "LARI"
  Y verifica que la columna "ESTADO" presenta el ID numérico interno "1".

@HU-FIJ-250 @negative @arithmetic_consistency
Escenario: Normalización de consistencia matemática en consolidado de costos
  Dado que el microservicio compila los registros de órdenes de Planta Interna desde base de datos
  Cuando un registro presenta una discrepancia de centavos entre la sumatoria de materiales más mano de obra y el total registrado
  Entonces el backend ejecuta la normalización aritmética conforme a RN-FIJ-019 fijando TOTAL = COSTO MAT + COSTO MO
  Y expone en el DTO los importes garantizando que la columna TOTAL coincida con la suma exacta
  Y el frontend despliega los montos alineados a la derecha con formato PEN "1.2-2".

@HU-FIJ-250 @validation @read_only_itemplan
Escenario: Formato de solo lectura inmutable en código de Itemplan
  Dado que el usuario visualiza la grilla de pendientes
  Cuando inspecciona la columna 1 correspondiente a "ITEMPLAN"
  Entonces verifica que el valor se renderiza en texto plano sin enlace clickeable
  Y constata que no existen botones de mutación ni acciones en la fila conforme a RN-FIJ-017.

@HU-FIJ-250 @negative @security
Escenario: Bloqueo de acceso por falta de Permiso DB 65
  Dado que un usuario autenticado carece del rol o scope "fija:ptr_pendiente_pin:read"
  Cuando intenta consultar el servicio de órdenes de Planta Interna
  Entonces el sistema responde con HTTP 403 Forbidden
  Y retorna el mensaje de seguridad "MSG-FIJ-742".
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Carácter de la Evidencia | Descripción del Contenido y Trazabilidad |
| :--- | :---: | :--- |
| [`assets/auditoria y control.png`](assets/auditoria%20y%20control.png) | **Evidencia Real de Producción** | Captura de pantalla de la Bandeja PTR Interna Pendiente en producción (`/bandPendientes`). Valida la presencia de las 11 columnas operativas: `ITEMPLAN` en texto plano, `PTR`, `SUBPROYECTO`, `MDF/NODO` (centrales y salas técnicas: `CUYA-YAURI`, `CA-CALLAO`, `ICPI-PISCO`, etc.), `ZONAL`, `EECC`, `FEC. EJEC.` (fechas previstas planificadas en formato `YYYY-MM-DD`), `COSTO MAT`, `COSTO MO`, `TOTAL` y `ESTADO` (ID numérico interno `1`). |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores e Historias Previas:**
  * [bandeja_ptr_interna_pendiente_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md): Flujo oficial de la Bandeja de PTR Interna Pendiente PIN.
  * `HU-FIJ-249`: Consulta y filtrado multicriterio de órdenes de Planta Interna en ejecución (cabecera de filtros, búsqueda reactiva y paginación fija de 15 registros).
* **Historias Posteriores y Módulos Downstream:**
  * `HU-FIJ-251`: Tablero Read-Only y exportación de auditoría PIN (generación y descarga de archivos en formato Excel `.xlsx`, CSV e impresión).
  * `HU-FIJ-252` a `HU-FIJ-254`: Bandeja de Validación PIN (atención de liquidación y cierre contable tras la culminación física de los trabajos).
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo maestro de roles RBAC y perfiles con Permiso DB ID 65 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Requerimiento estructurado a partir del input brief homologado y el flujo oficial `FL-FIJ-RT-BANDPENDIENTES`, matriz de controles UI completa con estándar Java/.NET (`lbl`, `tbl`), reglas de negocio `RN-FIJ-018` y `RN-FIJ-019` catalogadas, evidencia de producción enlazada y consistencia de 11 columnas validada.
* **DoD Funcional:** 4 escenarios BDD Gherkin especificados cubriendo happy path con datos reales de producción, consistencia matemática con normalización, validación de solo lectura sin hipervínculos y seguridad RBAC; diagrama Mermaid en sintaxis Poka-Yoke; cero tags HTML; cero tabs; frontera funcional estrictamente preservada sin entidades SQL ni DDL; y suite documental generada con estado `Generated`.
