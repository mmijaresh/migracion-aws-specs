---
id: "HU-FIJ-245"
title: "Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-243"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-011"
  - "RN-FIJ-020"
legacy_reference:
  route_detalle: "/detalleIP?item=[CÓDIGO_ITEMPLAN]"
  route_creacion_ptr: "/creacionPTR"
  permission_db_id: 96
  endpoint: "controllers/cf_plantaInterna/C_detalle_planta_interna.php::cotizarEstacionPin"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-245`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-245` (✅ Entregado)
* **Título de la Historia:** Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Detalle de Itemplan y Creación de PTR (`/detalleIP?item=...`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) (Perfil autorizado: `TERRITORIO_INGENIERIA_CONTRATAS` [ID `127`], scope `fija:cotizacion_pin:write`) bajo fiscalización del Gestor TDP (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder desde la Bandeja de Cotización al Detalle del Itemplan, seleccionar el área técnica de Mano de Obra (`MO_PIN`) bajo la estación "PIN", ingresar a la pantalla "CREACION PTR DEL ITEMPLAN", seleccionar actividades desde el catálogo superior mediante casillas de verificación (CHECK), ingresar las cantidades requeridas en la tabla inferior calculando en tiempo real los costos de Mano de Obra, Materiales y Total consolidado, y guardar la propuesta para generar la Petición de Trabajo (PTR), (✅ Entregado)
* **Valor / Beneficio (Para):** Formular con exactitud técnica y tarifaria la cotización económica de la PTR de Planta Interna, garantizando la correcta integración de baremos y kits de materiales, reflejando la PTR generada en estado inicial "No Aprobado" dentro del detalle de obra y encolándola automáticamente en la Bandeja de Aprobación PIN para el dictamen del Gestor TDP. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:cotizacion_pin:write`): Responsable operativo exclusivo de la confección, ingreso de partidas y guardado de la PTR.
  * Perfiles TDP de consulta y supervisión: `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `TI_SOPORTE` (ID `149`) con scope de lectura `fija:cotizacion_pin:read`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_pin:write` (Permiso DB ID `96`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (debe coincidir estrictamente con la EECC asignada al Itemplan).
* **Comportamiento en Frontend (Angular 18+):** El botón "Guardar" y los campos editables de cantidad solo se habilitan para el rol de contrata titular (`fija:cotizacion_pin:write`). Para perfiles TDP la pantalla opera en modo auditoría/lectura.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/ptrs` protegido por `@PreAuthorize("hasAuthority('fija:cotizacion_pin:write')")`. Valida la pertinencia de la EECC y que la obra no cuente con PTRs bloqueantes concurrentes.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida de Planta Interna (`planta_interna.md`), en el Hito 9.2 (Cotización de la Obra), la contratista debe convertir el requerimiento técnico en una Petición de Trabajo (PTR) económica formalizada con precios y baremos homologados.
* **Paso previo en la operación:** El operador EECC localiza su Itemplan en la Bandeja de Cotización (`HU-FIJ-243`) y pulsa sobre el código en enlace de texto para abrir la vista `/detalleIP`.
* **Paso posterior en la operación:** Tras presionar "Guardar", se genera la PTR en estado inicial "No Aprobado" dentro del Detalle de Itemplan y el expediente transiciona al Hito 9.3 ingresando a la Bandeja de Aprobación PIN (`bandeja_aprobacion_interna_pin.md` / `HU-FIJ-240`).
* **Premisas de Estado:** El Itemplan debe encontrarse en estado `PRE-DISEÑO` (`ID 1`) o en `DISEÑO` (`ID 2`) con rechazo de cotización desde la Bandeja de Aprobación PIN para re-cotización.
* 🚫 **Fuera de Alcance:**  
  * La cotización separada en el área `MAT_PIN`: Los materiales ya se encuentran homologados e incluidos dentro de las actividades/partidas técnicas de `PIN` mediante el concepto de Kit de Materiales (`COSTO KIT` / `PRECIO KIT`).  
  * La aprobación o rechazo de la PTR generada (atendida en `HU-FIJ-241` y `HU-FIJ-242`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`lnk`, `pnl`, `stp`, `crd`, `btn`, `tbl`, `lbl`, `txt`, `chk`, `spn`, `tst`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas del sistema en producción (`assets/DetallePI.png` y `assets/Creacion PTR.png`).

### 3.1 Disposición Visual de la Pantalla Intermedia `/detalleIP` (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------------------------------+
| DETALLE ITEMPLAN: 26-9913427334                                                                                 [EECC / TDP] [X] |
+----------------------------------------------------------------------------------------------------------------------------------+
| BARRA HORIZONTAL DE PROGRESIÓN DE ESTADOS DE LA PTR / ESTACIÓN (stpProgresionEstados):                                                |
| [ No Aprobado ]---[ Aprobado ]---[ Pendiente de validacion ]---[ Liquidado ]---[ Certificado ]---[ Cancelado ]---[ No tiene det ] |
| (Estado activo resaltado en barra superior con color distintivo)                                                                 |
+----------------------------------------------------------------------------------------------------------------------------------+
| ESTACIONES TÉCNICAS DE LA OBRA:                                                                                                  |
| +------------------------------------------------------------------------------------------------------------------------------+ |
| | TARJETA ESTACIÓN: PIN (#crdEstacionPin)                                                                                      | |
| | Subdivisión por Áreas Técnicas:                                                                                              | |
| |                                                                                                                              | |
| | [ MAT_PIN ] (Solo lectura / Materiales integrados en partidas)                                                               | |
| |                                                                                                                              | |
| | [ MO_PIN  ] (#btnAreaMoPin - Clic navega a pantalla 'CREACION PTR DEL ITEMPLAN')                                             | |
| |                                                                                                                              | |
| | (Tras guardar la cotización, aquí se renderiza la tarjeta de la PTR generada: ej. '2026-001928' en estado 'No Aprobado')     | |
| +------------------------------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------------------------------+
```

### 3.2 Disposición Visual de la Pantalla "CREACION PTR DEL ITEMPLAN" (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------------------------------+
| CREACION PTR DEL ITEMPLAN: 26-9913427334                                                                        [EECC / TDP] [X] |
+----------------------------------------------------------------------------------------------------------------------------------+
| TABLA SUPERIOR: CATÁLOGO DE ACTIVIDADES DISPONIBLES (tblCatalogoActividades)                                                     |
| Toolbar: [Q Buscar registros...                    ]                              [= 5 Filas |v]   [Imprimir] [Expandir] [Export]|
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| | ACTIVIDAD                                                         | BAREMO | COSTO KIT | CHECK |                               |
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| | ACTUALIZACION DE RED HFC                                          |   10.7 |     31.60 |  [ ]  |                               |
| | ADECUACIONES COBRE XDSL EFM CENTRAL HASTA 12M                     |    7.0 |   1359.93 |  [ ]  |                               |
| | ADECUACIONES COBRE XDSL EFM URA HASTA 7.5M                        |    5.5 |    804.25 |  [ ]  |                               |
| | ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M                    |    7.5 |    857.61 |  [X]  | ---> (Seleccionada)           |
| | ADECUACIONES FIBRA ÓPTICA EN URA HASTA 7.5M                       |    6.5 |    620.52 |  [ ]  |                               |
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| Mostrando 1 a 5 de 259 registros                                             [ < ] (1) [2] [3] [4] [5] ... [52] [ > ]            |
+----------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                  |
| TABLA INFERIOR: DESGLOSE DE COTIZACIÓN DE LA PTR (tblCotizacionPtr)                                                              |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+----------+--------+          |
| | PARTIDA                        | PRECIO | BAREMO | CANTIDAD | COSTO MO | PRECIO KIT | COSTO MAT | TOTAL    | ACCIÓN |          |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+----------+--------+          |
| | ADECUACIONES FIBRA ÓPTICA C... |  43.19 |    7.5 | [  2   ] |   647.85 |     857.61 |   1715.22 |  2363.07 |  (🗑)  |          |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+----------+--------+          |
|                                                                                                                                  |
| FILA DE CIERRE Y CONSOLIDADO:                                                                                                    |
| [ Guardar ] (#btnGuardarPtr)                                                                        TOTAL: S/ 2,363.07           |
+----------------------------------------------------------------------------------------------------------------------------------+
```

### 3.3 Matriz Exhaustiva de Campos y Catálogo de Componentes UI

#### Zona A: Vista Intermedia Detalle Itemplan (`/detalleIP`)

| Identificador UI | Elemento / Control | Tipo de Control | Función Operativa y Comportamiento |
|---|---|---|---|
| `pnlDetalleItemplan` | Vista Detalle de Obra | Panel Contenedor | Despliega el resumen maestro del Itemplan, código superior y zonas técnicas. |
| `stpProgresionEstados` | Barra de Estados | Stepper Horizontal | Visualiza las 7 etapas operativas de la PTR/estación en `/detalleIP` (distinto de los 7 estados macro del Itemplan): `No Aprobado`, `Aprobado`, `Pendiente de validacion`, `Liquidado`, `Certificado`, `Cancelado`, `No tiene detalle`. |
| `crdEstacionPin` | Tarjeta Estación "PIN" | Tarjeta Técnica UI | Contenedor de la estación de Planta Interna que aloja los accesos a `MAT_PIN` y `MO_PIN`. |
| `btnAreaMatPin` | Acceso `MAT_PIN` | Enlace / Botón | Área de Materiales. Solo informativo; los materiales se cotizan integrados en las partidas de Mano de Obra. |
| `btnAreaMoPin` | Acceso `MO_PIN` | Botón Primario de Área | Al pulsar, navega inmediatamente a la pantalla de cotización "CREACION PTR DEL ITEMPLAN". |
| `crdPtrGenerada` | Tarjeta de PTR Creada | Caja / Card de Estado | Aparece en el área tras guardar la cotización. Muestra el código de la PTR bajo la columna de estado `No Aprobado`. |

#### Zona B: Tabla Superior - Catálogo de Actividades Disponibles

| Identificador UI | Cabecera / Control | Tipo de Control | Comportamiento y Regla de Interacción |
|---|---|---|---|
| `txtBuscarActividad` | `Buscar registros...` | Cuadro de Texto | Búsqueda reactiva en tiempo real sobre la descripción de actividades del catálogo. |
| `cboPaginacionCatalogo` | `5 Filas` | Desplegable (`cbo`) | Paginador fijo configurable (por defecto `5 Filas`). |
| `tblCatalogoActividades` | Catálogo de Actividades | Grilla DataTable | Tabla superior con las actividades autorizadas del tarifario de Planta Interna. |
| `lblColActividadDesc` | `ACTIVIDAD` | Texto Descriptivo | Nombre detallado de la tarea técnica (ej. `ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M`). |
| `lblColBaremoCatalogo` | `BAREMO` | Numérico Decimal | Coeficiente de baremo asignado a la actividad según complejidad técnica. |
| `lblColCostoKit` | `COSTO KIT` | Moneda Decimal | Costo base del kit de materiales asignado a la actividad en tarifario. |
| `chkSeleccionActividad` | `CHECK` | Casilla de Verificación | Al marcarse, la actividad se traslada y agrega automáticamente a la tabla inferior de cotización. Al desmarcarse, se retira de la tabla inferior. |

#### Zona C: Tabla Inferior - Desglose de Cotización de la PTR

| Identificador UI | Cabecera Oficial | Tipo de Control | Editable | Función Operativa y Regla de Cálculo |
|---|---|---|:---:|---|
| `tblCotizacionPtr` | Desglose Cotización | Grilla DataTable | No | Tabla inferior que lista las partidas incorporadas para la PTR en curso. |
| `lblColPartidaNombre` | `PARTIDA` | Texto | No | Nombre de la actividad seleccionada desde el catálogo superior. |
| `lblColPrecioBase` | `PRECIO` | Moneda Decimal | No | Tarifa unitaria base pactada en el contrato de la EECC (ej. `43.19`). |
| `lblColBaremoPartida` | `BAREMO` | Numérico Decimal | No | Coeficiente de baremo transferido desde la actividad. |
| `txtCantidadPartida` | `CANTIDAD` | Input Numérico (`txt`) | **Sí** | Metrado o unidades requeridas. Al escribir, dispara recálculo reactivo de MO, MAT y TOTAL. |
| `lblColCostoMoPartida` | `COSTO MO` | Moneda Decimal | No | Monto calculado de Mano de Obra: $\text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$. |
| `lblColPrecioKitPartida`| `PRECIO KIT` | Moneda Decimal | No | Precio base del kit de materiales asociado. |
| `lblColCostoMatPartida` | `COSTO MAT` | Moneda Decimal | No | Monto calculado de Materiales: $\text{PRECIO KIT} \times \text{CANTIDAD}$. |
| `lblColTotalPartida` | `TOTAL` | Moneda Decimal | No | Importe total de la partida: $\text{COSTO MO} + \text{COSTO MAT}$. |
| `btnEliminarPartida` | `ACCIÓN` (Tacho Rojo) | Botón de Ícono (`btn`) | **Sí** | Ícono de tacho de basura en círculo rojo. Remueve la fila, desmarca el CHECK en catálogo y recalcula el consolidado. |

#### Zona D: Barra Consolidada y Controles de Acción

| Identificador UI | Control / Etiqueta | Tipo de Control | Comportamiento y Efecto Operativo |
|---|---|---|---|
| `lblTotalConsolidado` | `TOTAL: S/ [Importe]` | Etiqueta Numérica | Sumatoria automática de la columna `TOTAL` de todas las partidas añadidas. |
| `btnGuardarPtr` | Botón `Guardar` | Botón Primario Azul | Procesa la cotización, autogenera el código de PTR, retorna a `/detalleIP` e inserta la tarjeta bajo "No Aprobado". |
| `spnGuardandoPtr` | Spinner de Progreso | Indicador UI | Bloquea la interfaz mientras se confirma la transacción en base de datos. |
| `tstPtrGenerada` | Toast de Notificación | Notificación Flotante | Mensaje de éxito con el código autogenerado (`MSG-FIJ-726`). |

---

## 4. Reglas de Cálculo Automático en Tiempo Real

Al ingresar o modificar el valor numérico en el campo `CANTIDAD` (`txtCantidadPartida`) de cualquier fila de la tabla inferior, el sistema ejecuta de forma sincrónica las siguientes operaciones algorítmicas:

1. **Cálculo de Mano de Obra (MO):**
   $$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$

2. **Cálculo de Materiales (MAT):**
   $$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$

3. **Cálculo del Total por Partida:**
   $$\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$$

4. **Cálculo del Total Consolidado de la PTR:**
   $$\text{TOTAL S/} = \sum_{i=1}^{n} \text{TOTAL}_i$$
   *El valor resultante actualiza en tiempo real la etiqueta `TOTAL: S/` al pie de la tabla.*

---

## 5. Gestión de Partidas y Guardado de la PTR

### 5.1 Eliminación de Partidas
* Al hacer clic en el botón con **ícono de tacho de basura en círculo rojo** (`btnEliminarPartida`):
  1. La fila seleccionada se remueve inmediatamente de la tabla inferior `tblCotizacionPtr`.
  2. La actividad correspondiente en la tabla superior `tblCatalogoActividades` desmarca automáticamente su casilla `CHECK`.
  3. El sistema computa de nuevo el Total Consolidado restando los importes de la partida eliminada.

### 5.2 Guardado y Ciclo Post-Transaccional (Botón "Guardar")
Al hacer clic en el botón azul **"Guardar"** (`btnGuardarPtr`):
1. **Validación Bloqueante:**
   * La tabla inferior debe contener al menos una partida con `CANTIDAD > 0`. Si no hay partidas o las cantidades son cero, bloquea la acción con `MSG-FIJ-727` o `MSG-FIJ-728`.
2. **Persistencia y Autogeneración de PTR:**
   * El backend genera el código correlativo oficial de la PTR (formato: `[AÑO]-[CORRELATIVO]`, ej. `2026-00192837`).
   * Inserta las partidas en la tabla `ptr_partidas` y crea el registro de cabecera en `ptr` vinculado al Itemplan.
   * Inserta evento en `log_planobra` con acción `COTIZACION_PTR_REGISTRADA`.
3. **Efecto Visual y Redirección:**
   * El sistema redirige automáticamente al usuario a la pantalla **"DETALLE ITEMPLAN"** (`/detalleIP`).
   * En la sección del área trabajada (`MO_PIN`), se genera y visualiza una tarjeta que exhibe el código de la PTR generada ubicada bajo el estado inicial **`No Aprobado`**.
4. **Encolado Downstream:**
   * La PTR queda inmediatamente encolada en la **Bandeja de Aprobación PIN** ([`bandeja_aprobacion_interna_pin.md`](bandeja_aprobacion_interna_pin.md)), quedando lista para la fiscalización, revisión de baremos y emisión de dictamen de aprobación o rechazo por parte del Gestor TDP.

---

## 6. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Roles | Creación y guardado de PTR reservado a la contrata asignada (`TERRITORIO_INGENIERIA_CONTRATAS` [127]). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El alta de la PTR y su desglose económico se registra con estampa de tiempo y usuario en `log_planobra`. | Auditoría |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse en estado `PRE-DISEÑO` (`ID 1`) o en `DISEÑO` (`ID 2`) con rechazo de cotización desde Bandeja de Aprobación PIN para permitir re-cotizar. | Integridad de Datos |
| `RN-FIJ-002` | Integración Automática de Materiales en PIN | Las partidas de Planta Interna incorporan su kit de materiales estándar dentro del catálogo técnico. | Modelo de Costos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | La PTR avanza en el circuito de aprobación interna sin requerir licencias de interferencia de vías. | Regla de Dominio |
| `RN-FIJ-020` | Enlace Bidireccional con Detalle de Obra | Retorno fluido y persistente entre la consola de Detalle de Itemplan y la pantalla de cotización. | Navegabilidad / UX |

---

## 7. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-727`: `"Debe ingresar una cantidad mayor a cero para las partidas seleccionadas."` (Cantidad vacía o en cero al intentar guardar).
  * `MSG-FIJ-728`: `"Debe seleccionar al menos una actividad del catálogo para generar la cotización de la PTR."` (Intento de guardar con tabla inferior vacía).
  * `MSG-FIJ-722`: `"Acceso denegado: No cuenta con permisos para formular cotizaciones de PTR."` (Perfil sin permiso DB 96).
* **Mensaje de Éxito:**
  * `MSG-FIJ-726`: `"Operación exitosa: Se generó la PTR [CÓDIGO_PTR] para el Itemplan [CÓDIGO_ITEMPLAN] correctamente."` (Generación y guardado conforme).

---

## 8. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-245 @smoke @happy_path
Escenario: Acceso desde Detalle Itemplan y apertura de creación de PTR en área MO_PIN
  Dado que el operador de la EECC está autenticado y visualiza la pantalla "DETALLE ITEMPLAN: 26-9913427334"
  Cuando pulsa sobre el acceso "MO_PIN" dentro de la tarjeta de estación "PIN"
  Entonces el sistema navega a la pantalla "CREACION PTR DEL ITEMPLAN: 26-9913427334"
  Y despliega la tabla superior con el catálogo de actividades (paginación de 5 filas por defecto)
  Y muestra la tabla inferior de cotización vacía con "TOTAL: S/ 0.00".

@HU-FIJ-245 @happy_path @calculation
Escenario: Selección de actividad, ingreso de cantidad y cálculo en tiempo real
  Dado que el operador visualiza la actividad "ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M" (Precio: 43.19, Baremo: 7.5, Costo Kit: 857.61)
  Cuando marca la casilla "CHECK" de dicha actividad
  Entonces la actividad se añade a la tabla inferior como nueva partida
  Cuando el operador ingresa "2" en el campo CANTIDAD
  Entonces el sistema calcula automáticamente:
    * COSTO MO  = 43.19 * 7.5 * 2 = 647.85
    * COSTO MAT = 857.61 * 2       = 1715.22
    * TOTAL     = 647.85 + 1715.22 = 2363.07
  Y actualiza la etiqueta de cierre a "TOTAL: S/ 2,363.07".

@HU-FIJ-245 @happy_path @delete
Escenario: Eliminación de partida desde la tabla inferior
  Dado que la tabla inferior contiene una partida seleccionada con Total "2363.07"
  Cuando el operador pulsa el botón de tacho de basura en círculo rojo de dicha fila
  Entonces la partida es removida de la tabla inferior
  Y la casilla "CHECK" de la actividad en el catálogo superior se desmarca automáticamente
  Y el importe consolidado se actualiza a "TOTAL: S/ 0.00".

@HU-FIJ-245 @happy_path @save
Escenario: Guardado exitoso de cotización, generación de PTR y renderizado de tarjeta en estado No Aprobado
  Dado que la tabla inferior contiene partidas válidas con importes calculados
  Cuando el operador pulsa el botón azul "Guardar"
  Entonces el sistema genera el código de PTR unívoco "2026-00192837"
  Y persiste las partidas en base de datos registrando la bitácora
  Y redirige al operador a la pantalla "DETALLE ITEMPLAN"
  Y en el área "MO_PIN" renderiza una tarjeta con el código "2026-00192837" bajo el estado "No Aprobado"
  Y la PTR queda disponible en la Bandeja de Aprobación PIN para el Gestor TDP.
```

---

## 9. Evidencias Visuales y Referencias de Capturas As-Is

A continuación se registran formalmente las capturas de pantalla del sistema en producción almacenadas localmente en el repositorio:

### Referencia Visual 01: Pantalla Detalle de Itemplan y Áreas Técnicas PIN
* **Archivo local:** [`assets/DetallePI.png`](assets/DetallePI.png)
* **Tipo de Evidencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional:** Muestra la vista intermedia `/detalleIP?item=26-9913427334`:
  1. Título superior central: `DETALLE ITEMPLAN: 26-9913427334`.
  2. Barra horizontal de 7 etapas de la PTR/estación: `No Aprobado`, `Aprobado`, `Pendiente de validacion`, `Liquidado`, `Certificado`, `Cancelado`, `No tiene detalle`.
  3. Tarjeta de la estación `PIN` con los accesos directos por área técnica: `MAT_PIN` y `MO_PIN`.

### Referencia Visual 02: Pantalla Creación de PTR y Cotización de Partidas
* **Archivo local:** [`assets/Creacion PTR.png`](assets/Creacion PTR.png)
* **Tipo de Evidencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional:** Muestra la pantalla operativa de cotización:
  1. Título superior central: `CREACION PTR DEL ITEMPLAN: 26-9913427334`.
  2. Tabla superior (Catálogo de Actividades): Toolbar con buscador y paginador `5 Filas`, columnas `ACTIVIDAD`, `BAREMO`, `COSTO KIT` y casilla `CHECK`.
  3. Tabla inferior (Desglose de Cotización): Columnas `PARTIDA`, `PRECIO`, `BAREMO`, `CANTIDAD`, `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL` y botón de tacho rojo en `ACCIÓN`.
  4. Pie con totalizador `TOTAL:S/. 0.00` y botón azul `Guardar`.
