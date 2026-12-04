---
id: "HU-FIJ-220"
title: "Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación"
epic: "Gestión VR"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-219"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-058"
  - "RN-FIJ-VR-CALC"
legacy_reference:
  route: "getSolicitudVR"
  permission_db_id: 125
  endpoint: "/cf_liquidacion/C_solicitud_Vr/getKitMaterial"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-220`  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-220` (✅ Entregado)
* **Título de la Historia:** Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Solicitud VR / Solicitud Gestión VR (`getSolicitudVR`) (✅ Entregado)
* **Rol de Usuario (Como):** Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Visualizar la grilla de materiales aprobados de la orden seleccionada, incorporar nuevos materiales desde el catálogo del modal emergente "KIT MATERIAL" pulsando el botón "nuevo material", configurar las operaciones de movimiento en la columna TIPO (`Seleccionar`, `Adicionar`, `Devolucion`, `Modificar`) digitando las cantidades físicas correspondientes, y visualizar en tiempo real el recálculo reactivo de la cantidad sobrante y del monto de variación acumulado (`total: [importe]`), (✅ Entregado)
* **Valor / Beneficio (Para):** Permitir un dimensionamiento físico y financiero exacto de los materiales para la ejecución de obra, garantizando que los metrados ajustados se sincronicen antes de emitir la transacción hacia validación o exceso presupuestal. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (Perfil ID `127` - Operador Principal EECC)
  * `TERRITORIO_INGENIERIA_GESTOR` (Perfil ID `145` - Consulta y Supervisión TDP)
  * `DESPLIEGUE_SOPORTE` (Perfil ID `106` - Soporte)
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:request:create`, `fija:materiales:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:eecc_id == itemplan.eecc_id`, `custom:dominio == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Renderizado de grilla reactiva y modal de kit sujeto a directiva estructural `*hasPermission="['fija:vr:request:create']"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales` y `GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}` protegidos con `@PreAuthorize("hasAuthority('SCOPE_fija:materiales:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante el despliegue en campo, las obras de planta externa o interna suelen requerir ajustes por discrepancias de metrado, devoluciones de sobrantes a almacén o incorporación de materiales homologados en el catálogo de la estación. La EECC realiza estos ajustes sobre la grilla interactiva antes de disparar la validación presupuestal.
* **Paso previo en la operación:** La EECC consultó exitosamente el ItemPlan y seleccionó la PTR aprobada con Vale de Reserva (`HU-FIJ-219`).
* **Paso posterior en la operación:** Una vez configurados los movimientos y verificado el importe resultante, la EECC presiona el botón principal `btnAceptar` al pie de la grilla para la evaluación transaccional de excesos y confirmación (`HU-FIJ-221`).
* **Premisas de Estado:**
  * La cabecera logística de la PTR debe encontrarse completamente cargada y válida.
  * No se permite saldo negativo en devoluciones (`CANTIDAD SOBRANTE >= 0`).
  * En adiciones se exige `CANTIDAD > 0`.
* 🚫 **Fuera de Alcance:**
  * Evaluación de exceso presupuestal y envío final a base de datos (cubierto en `HU-FIJ-221`).
  * Atención o rechazo de los ítems en bandejas de validación de Integratel (cubierto en `HU-FIJ-215` / `HU-FIJ-216`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`tbl`, `btn`, `mdl`, `cbo`, `txt`, `lbl`, `chk`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTotalObra` | Etiqueta Dinámica en Magenta | **Sí** | Muestra en tiempo real el costo total de variación de los materiales calculados. | Formato visual corroborado: **`"total: [Importe]"`** (ej. `total: 719.36`). Se actualiza reactivamente ante cualquier cambio de valor en `txtCantidad` o `cboTipo`. | ✅ Entregado |
| `btnNuevoMaterial` | Botón de Acción (Azul Oscuro) | **Sí** | Despliega el modal emergente `mdlKitMaterial` para incorporar ítems del catálogo. Dispara `onClick`. | Botón ubicado en el margen superior izquierdo de la grilla con texto literal en minúsculas: **`"nuevo material"`**. | ✅ Entregado |
| `mdlKitMaterial` | Diálogo Modal Emergente | **No** | Ventana modal que despliega el catálogo de materiales disponibles para la estación/obra. | Encabezado en magenta cursiva **`"KIT MATERIAL"`**. Contiene la tabla `tblCatalogoKit`. | ✅ Entregado |
| `tblCatalogoKit` | Grilla de Catálogo (4 Columnas) | **No** | Despliega columnas: `NRO.`, `CÓDIGO`, `MATERIAL`, `SELECCIONAR`. | Lista los materiales homologados para la obra. Cabecera azul marino `#004f71`. | ✅ Entregado |
| `chkSeleccionarKit` | Casilla de Verificación (Checkbox) | **No** | Permite marcar uno o múltiples materiales para incorporarlos a la grilla principal. | Ubicado en la columna `SELECCIONAR`. Al marcarse, habilita la confirmación del modal. | ✅ Entregado |
| `tblMaterialesObra` | Grilla DataTable Principal (8 Columnas) | **Sí** | Muestra los materiales de la orden y los nuevos ítems incorporados. | Cabecera azul marino `#004f71`. Columnas: `NRO.`, `CÓDIGO`, `MATERIAL`, `COSTO MATERIAL`, `CANTIDAD PARA OBRA`, `CANTIDAD SOBRANTE`, `TIPO`, `CANTIDAD`. | ✅ Entregado |
| `cboTipo` | Selector Desplegable por Fila | **Sí** | Selecciona la operación de ajuste sobre el material. Dispara `selectionChange`. | 4 opciones oficiales: **`Seleccionar`** (default), **`Adicionar`**, **`Devolucion`**, **`Modificar`**. | ✅ Entregado |
| `txtCantidad` | Input Numérico por Fila | **Sí** | Captura la cantidad física para la operación seleccionada. Dispara `input` reactivo. | Numérico decimal $\ge 0$. Bloqueado cuando `cboTipo == 'Seleccionar'`. Activo para `Adicionar`, `Devolucion` y `Modificar`. | ✅ Entregado |
| `lblCantidadSobrante` | Etiqueta Calculada por Fila | **Sí** | Muestra el balance final resultante de unidades de material para la obra. | Campo no editable. Se recalcula en caliente según la fórmula del tipo de operación. | ✅ Entregado |
| `btnAceptar` | Botón Principal de Envío | **Sí** | Confirma la configuración de materiales y transiciona a la evaluación presupuestal (`HU-FIJ-221`). | Botón centrado al pie de la grilla con fondo azul marino (`#004f71`) y texto **`"Aceptar"`**. | ✅ Entregado |

---

### 3.1 Evidencias Visuales y Corroboración con Assets

La funcionalidad y estética han sido contrastadas y homologadas con las capturas de pantalla provistas en `04_borradores/HU-FIJ-220/assets/`:

1. **Modal de Catálogo "KIT MATERIAL" (`assets/Boton nuevo material.png`):**
   * Al accionar el botón azul oscuro **`nuevo material`**, se despliega la ventana modal con título superior en color magenta y tipografía cursiva: **`KIT MATERIAL`**.
   * La tabla del modal (`tblCatalogoKit`) presenta **4 columnas oficiales**:
     * **`NRO.`**: Numerador correlativo secuencial (`1`, `2`, `3`, ..., `18`).
     * **`CÓDIGO`**: Código de material SAP normalizado de 11 dígitos (ej. `10400190353`, `10402180016`, `10402180018`, `10402520021`).
     * **`MATERIAL`**: Descripción técnica en mayúsculas (ej. `OOPORTE ACOMETIDAS P/POSTE ELECTRICOS`, `TEMPLADOR PREFORMADO P/MENSAJERO 7.94 MM`, `CAJA EMPALME 128/96 FIBRAS OPTICAS`, `REPARTIDOR OPTICO P/BASTIDOR 19"`).
     * **`SELECCIONAR`**: Columna interactiva con casillas de verificación cuadradas (`Checkbox`) para selección unitaria o múltiple.
   * Al confirmarse, los ítems seleccionados se inyectan en la grilla principal con **`CANTIDAD PARA OBRA` igual a `0.00`** y `cboTipo` en `Seleccionar`.

2. **Opciones Desplegables en Columna TIPO (`assets/Seleccionar Tipo.png`):**
   * En la columna **`TIPO`**, al hacer clic sobre una fila, el desplegable exhibe exactamente **4 opciones oficiales**:
     1. **`Seleccionar`** (valor predeterminado / neutral sin movimiento)
     2. **`Adicionar`** (incremento de unidades respecto a la base de obra)
     3. **`Devolucion`** (literal exacto en interfaz: `"Devolucion"`, reingreso de sobrantes a almacén)
     4. **`Modificar`** (sustitución directa del volumen requerido)

3. **Cálculo Reactivo en Caliente y Balance Económico (`assets/Calculo previo.png`):**
   * Evidencia visual de la ejecución concurrente de los 3 tipos de operación sobre la grilla:
     * **Fila 1 (`Adicionar`):** `CANTIDAD PARA OBRA = 2.00`, `CANTIDAD = 3` $\rightarrow$ `CANTIDAD SOBRANTE = 5.00` ($2.00 + 3 = 5.00$).
     * **Fila 2 (`Devolucion`):** `CANTIDAD PARA OBRA = 150.00`, `CANTIDAD = 50` $\rightarrow$ `CANTIDAD SOBRANTE = 100.00` ($150.00 - 50 = 100.00$).
     * **Fila 3 (`Modificar`):** `CANTIDAD PARA OBRA = 0.00` (ítem incorporado vía Kit), `CANTIDAD = 5` $\rightarrow$ `CANTIDAD SOBRANTE = 5` ($0.00 \rightarrow 5$).
   * **Indicador Económico en Cabecera:** Bajo los títulos en magenta `"Materiales"` y `"Para la obra"`, se renderiza la etiqueta dinámica:
     $$\text{total: 719.36}$$
     Correspondiente al costo total acumulado de las variaciones positivas adicionadas:
     $$(3 \times 235.52) + (5 \times 2.56) = 706.56 + 12.80 = 719.36$$

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos SAP, descripciones y precios unitarios oficiales (`COSTO MATERIAL`) son de solo lectura e inmutables en la grilla. | Integridad |
| `RN-GLO-002` | Segregación SoD | La configuración de cantidades y operaciones en la grilla es potestad exclusiva de la contrata colaboradora (`EECC`). | Seguridad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Los materiales mostrados pertenecen a una orden en estado "Aprobado" con VR válido de 7 dígitos. | Bloqueante Funcional |
| `RN-FIJ-058` | Validación de Catálogo SAP y Kit de Materiales | El modal `"KIT MATERIAL"` lista exclusivamente los códigos autorizados y homologados para la tipología y estación de la obra en curso. | Integridad de Catálogo |
| `RN-FIJ-VR-CALC` | Reglas de Cálculo Determinístico de Sobrante | Fórmulas determinísticas por fila: ; • `Seleccionar`: `SOBRANTE = OBRA` ; • `Adicionar`: `SOBRANTE = OBRA + CANTIDAD` (`CANTIDAD > 0`) ; • `Devolucion`: `SOBRANTE = OBRA - CANTIDAD` (`0 < CANTIDAD <= OBRA`) ; • `Modificar`: `SOBRANTE = CANTIDAD` (`CANTIDAD >= 0`). | Cálculo Reactivo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Confirmación:**
  * `MSG-FIJ-646`: `"Se ingreso material para la solicitud"` (Desplegado al confirmar la selección de materiales desde el modal `KIT MATERIAL`).
* **Mensajes de Validación y Bloqueo en Grilla:**
  * `MSG-FIJ-643`: `"La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."` (Disparo si `Devolucion > CANTIDAD PARA OBRA`).
  * `MSG-FIJ-644`: `"Debe ingresar una cantidad mayor a cero para operaciones de tipo Adicionar."`
  * `MSG-FIJ-645`: `"Debe configurar al menos un movimiento de material (Adicionar, Devolucion o Modificar) antes de aceptar."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`tblMaterialesObra` (Grilla Principal de 8 Columnas):**
  * *Estructura:* 1. `NRO.` (correlativo), 2. `CÓDIGO` (código SAP), 3. `MATERIAL` (descripción), 4. `COSTO MATERIAL` (precio unitario oficial), 5. `CANTIDAD PARA OBRA` (metrado inicial aprobado), 6. `CANTIDAD SOBRANTE` (cálculo reactivo), 7. `TIPO` (desplegable de 4 opciones), 8. `CANTIDAD` (campo editable numérico).
  * *Comportamiento de Nuevos Ítems:* Los materiales inyectados desde `mdlKitMaterial` nacen con `CANTIDAD PARA OBRA = 0.00`, permitiendo a la EECC aplicar `Adicionar` o `Modificar`.
* **`cboTipo` y `txtCantidad` (Controles Interactivos por Fila):**
  * *Función Operativa:* Definir la naturaleza y volumen del ajuste físico.
  * *Validación Reactiva:* Si el usuario selecciona `Devolucion` e ingresa un valor superior a `CANTIDAD PARA OBRA`, el campo se marca con borde rojo reactivo y mensaje `MSG-FIJ-643`, deshabilitando el botón `btnAceptar`.
* **`lblTotalObra` (Indicador Dinámico Superior):**
  * *Función Operativa:* Mostrar en caliente bajo el título `"Para la obra"` el texto `"total: [Importe]"`.
  * *Comportamiento:* Recálculo automático en cada tecleo (`(input)`) en `txtCantidad`.
* **`btnAceptar` (Botón Principal de Envío):**
  * Ubicado centrado al pie de la grilla (depurado el botón redundante superior del AS IS).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Ubicada inmediatamente debajo del panel de cabecera logística `pnlCabeceraLogistica`.
* **Manejo de Estado Reactivo:** Basado en `FormArray` reactivo de Angular 18+ acoplado con señales (`computed` signals) para recalcular instantáneamente subtotales por fila y el indicador de cabecera.
* **Flujo de Interacción:** 
  1. La EECC visualiza los materiales base de la PTR.
  2. Si requiere un material adicional, presiona el botón `nuevo material`, marca los checkboxes en el modal `KIT MATERIAL` y confirma con alerta `MSG-FIJ-646`.
  3. En cada fila a intervenir, selecciona el tipo (`Adicionar`, `Devolucion`, `Modificar`) e ingresa la cantidad física.
  4. La columna `CANTIDAD SOBRANTE` y el indicador `total: [importe]` se actualizan en tiempo real.
  5. Una vez conforme, pulsa el botón centrado `Aceptar` al pie de la tabla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-220 @smoke @happy_path
Escenario: Configuración exitosa de movimientos combinados de materiales con cálculo reactivo
  Dado que la grilla "tblMaterialesObra" muestra los materiales aprobados de la PTR
  Cuando la EECC selecciona "Adicionar" en "cboTipo" para la fila 1 (Costo: 235.52, Cant. Obra: 2.00) e ingresa "3" en "txtCantidad"
  Y selecciona "Devolucion" en "cboTipo" para la fila 2 (Costo: 4.52, Cant. Obra: 150.00) e ingresa "50" en "txtCantidad"
  Y selecciona "Modificar" en "cboTipo" para la fila 3 (Costo: 2.56, Cant. Obra: 0.00) e ingresa "5" en "txtCantidad"
  Entonces la columna "CANTIDAD SOBRANTE" muestra reactivamente:
    | Fila | Sobrante Calculado |
    | 1    | "5.00"             |
    | 2    | "100.00"           |
    | 3    | "5"                |
  Y el indicador superior de variación muestra exactamente "total: 719.36"
  Y el botón "btnAceptar" al pie de la grilla se encuentra habilitado.

@HU-FIJ-220 @smoke @happy_path
Escenario: Incorporación exitosa de nuevo material desde el modal KIT MATERIAL
  Dado que la EECC visualiza la grilla de materiales de la orden en "/getSolicitudVR"
  Cuando hace clic en el botón azul oscuro "nuevo material"
  Entonces se despliega el modal emergente "mdlKitMaterial" con título en magenta "KIT MATERIAL"
  Y el catálogo "tblCatalogoKit" exhibe las 4 columnas "NRO.", "CÓDIGO", "MATERIAL" y "SELECCIONAR"
  Cuando marca la casilla "chkSeleccionarKit" del material "10402520021" ("CAJA EMPALME 128/96 FIBRAS OPTICAS")
  Y confirma la selección en el modal
  Entonces el sistema emite el mensaje de confirmación "MSG-FIJ-646": "Se ingreso material para la solicitud"
  Y se inserta una nueva fila en "tblMaterialesObra" con el código "10402520021" y "CANTIDAD PARA OBRA" inicializada en "0.00"
  Y el modal se cierra automáticamente.

@HU-FIJ-220 @negative @validation
Escenario: Validación de impedimento de saldo negativo en operación Devolucion
  Dado que el material de la fila 2 tiene una "CANTIDAD PARA OBRA" de "150.00"
  Cuando la EECC selecciona "Devolucion" en "cboTipo" e ingresa "151.00" en "txtCantidad"
  Entonces el campo "txtCantidad" resalta con borde de error reactivo
  Y se muestra la advertencia "MSG-FIJ-643": "La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."
  Y el botón "btnAceptar" se bloquea impidiendo la confirmación.

@HU-FIJ-220 @alternative @cancel
Escenario: Cierre y descarte de selección en modal KIT MATERIAL
  Dado que la EECC abrió el modal "KIT MATERIAL" y marcó casillas de verificación
  Cuando presiona el botón de cierre del modal o la tecla Escape
  Entonces el diálogo modal se cierra de inmediato
  Y la grilla principal "tblMaterialesObra" no sufre ninguna modificación, preservando su estado previo.
```
