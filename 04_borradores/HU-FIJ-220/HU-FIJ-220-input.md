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
  - "RN-FIJ-035"
legacy_reference:
  route: "getSolicitudVR"
  permission_db_id: 125
  endpoint: "/cf_liquidacion/C_solicitud_Vr/getKitMaterial"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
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
* **Acción / Necesidad (Quiero):** Visualizar la grilla de materiales aprobados de la orden, incorporar nuevos ítems desde el catálogo del modal "KIT MATERIAL", configurar las operaciones de movimiento (Adicionar, Devolver, Modificar) ingresando cantidades físicas y visualizar en tiempo real el recálculo de la cantidad sobrante y del monto acumulado de obra (✅ Entregado)
* **Valor / Beneficio (Para):** Permitir un dimensionamiento exacto y transparente de los requerimientos de materiales para la ejecución física de la obra antes de emitir la transacción (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (Perfil ID `127` - Operador Principal EECC)
  * `TERRITORIO_INGENIERIA_GESTOR` (Perfil ID `145` - Consulta y Supervisión TDP)
  * `DESPLIEGUE_SOPORTE` (Perfil ID `106` - Soporte)
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:request:create`, `fija:materiales:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:eecc_id == itemplan.eecc_id`, `custom:dominio == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Renderizado de grilla reactiva y modal de kit sujeto a directiva `*hasPermission="['fija:vr:request:create']"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales` y `GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}` protegidos con `@PreAuthorize("hasAuthority('SCOPE_fija:materiales:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La obra en campo suele requerir ajustes por discrepancias de metrado o cambios de diseño. La EECC necesita ajustar los materiales aprobados originalmente o incorporar materiales homologados disponibles para la estación/proyecto.
* **Paso previo en la operación:** La EECC consultó exitosamente el ItemPlan y seleccionó la PTR aprobada con VR (`HU-FIJ-219`).
* **Paso posterior en la operación:** Una vez configurados los movimientos y verificado el importe resultante, la EECC presiona el botón principal `btnAceptar` al pie de la grilla para la evaluación transaccional de excesos y confirmación (`HU-FIJ-221`).
* **Premisas de Estado:**
  * La cabecera logística de la PTR debe encontrarse completamente cargada y válida.
  * No se permite saldo negativo en devoluciones (`CANTIDAD SOBRANTE >= 0`).
  * En adiciones se exige `CANTIDAD > 0`.
* 🚫 **Fuera de Alcance:**
  * Evaluación de exceso presupuestal y envío del formulario a base de datos (cubierto en `HU-FIJ-221`).
  * Atención o rechazo de los ítems en bandejas de Integratel (cubierto en `HU-FIJ-291`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`tbl`, `btn`, `mdl`, `cbo`, `txt`, `lbl`, `chk`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTotalObra` | Etiqueta Dinámica / Badge | **Sí** | Muestra en tiempo real el costo total de los materiales calculados: `"Para la obra Total: S/. [Importe]"`. | Se actualiza reactivamente ante cualquier cambio de valor en la columna `txtCantidad` o selección en `cboTipo`. | ✅ Entregado |
| `btnNuevoMaterial` | Botón de Acción | **Sí** | Despliega la ventana modal `mdlKitMaterial` para incorporar ítems no presentes en la orden. Dispara `onClick`. | Habilitado siempre que la PTR esté seleccionada. Carga catálogo maestro de kits. | ✅ Entregado |
| `mdlKitMaterial` | Diálogo Modal Emergente | **No** | Ventana emergente con el catálogo de materiales disponibles para la estación/obra. | Modal con tabla interna `tblCatalogoKit`. Controles `btnAceptarKit` y `btnCerrarKit`. | ✅ Entregado |
| `tblCatalogoKit` | Grilla de Catálogo | **No** | Muestra columnas NRO, CODIGO, MATERIAL y SELECCIONAR. | Permite selección múltiple de materiales mediante casillas de verificación. | ✅ Entregado |
| `chkSeleccionarKit` | Casilla de Verificación | **No** | Marca el material del catálogo para ser incorporado a la grilla principal. | Actualiza el set de selección reactivo del modal. | ✅ Entregado |
| `btnAceptarKit` | Botón de Acción | **No** | Confirma los materiales marcados, los inserta en `tblMaterialesObra` y cierra el modal. Dispara `onClick`. | Muestra alerta `MSG-FIJ-646`: `"Se ingreso material para la solicitud"` e inserta las filas con `CANTIDAD PARA OBRA = 0.00`. | ✅ Entregado |
| `btnCerrarKit` | Botón de Cancelación | **No** | Descarta la selección de catálogo y cierra el modal sin alterar la grilla. Dispara `onClick`. | Cierra `mdlKitMaterial`. | ✅ Entregado |
| `tblMaterialesObra` | Grilla DataTable Principal | **Sí** | Muestra las 8 columnas oficiales de materiales para la obra. | Columnas: NRO, CODIGO, MATERIAL, COSTO MATERIAL, CANTIDAD PARA OBRA, CANTIDAD SOBRANTE, TIPO, CANTIDAD. | ✅ Entregado |
| `cboTipo` | Selector Desplegable por Fila | **Sí** | Selecciona la operación de movimiento: `Seleccionar`, `Adicionar`, `Devolver` o `Modificar`. Dispara `onSelect`. | Opciones disponibles. Al cambiar, recalcula la fórmula de `CANTIDAD SOBRANTE`. | ✅ Entregado |
| `txtCantidad` | Input Numérico por Fila | **Sí** | Captura la cantidad física a adicionar, devolver o establecer. Dispara `onChange / onInput`. | Validación numérica decimal $\ge 0$. Bloqueado cuando `cboTipo == 'Seleccionar'`. Recalcula reactivamente en caliente. | ✅ Entregado |
| `lblCantidadSobrante` | Etiqueta Calculada por Fila | **Sí** | Muestra el resultado final calculado de unidades de material para la obra. | Campo no editable. Se computa según la fórmula del tipo de operación. Resalta en rojo si es inválido. | ✅ Entregado |
| `btnAceptar` | Botón Principal de Envío | **Sí** | Dispara el proceso de validación transaccional y confirmación de la solicitud. Ubicado exclusivamente al pie de la grilla (TO BE). | Botón prominente al pie de `tblMaterialesObra`. Se habilita si al menos un ítem tiene movimiento configurado válido. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos SAP y nombres de materiales son de solo lectura e inmutables en la grilla. | Bloqueante |
| `RN-GLO-002` | Autorización RBAC y Segregación SoD | La configuración de cantidades y operaciones es potestad de la EECC asignada. | Bloqueante |
| `RN-FIJ-035` | Nomenclatura y Depuración TO BE | Se elimina el botón "Aceptar" duplicado de la cabecera (AS IS). Se conserva únicamente el botón `btnAceptar` al pie de la grilla. | Estructural |
| `RN-FIJ-VR-CALC` | Reglas de Cálculo de Cantidad Sobrante | Fórmulas determinísticas por fila: ; • `Seleccionar`: `SOBRANTE = OBRA` ; • `Adicionar`: `SOBRANTE = OBRA + CANTIDAD` (`CANTIDAD > 0`) ; • `Devolver`: `SOBRANTE = OBRA - CANTIDAD` (`0 < CANTIDAD <= OBRA`) ; • `Modificar`: `SOBRANTE = CANTIDAD` (`CANTIDAD >= 0`). | Cálculo Reactivo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Información y Éxito Parcial:**
  * `MSG-FIJ-646`: `"Se ingreso material para la solicitud"` (Al confirmar la incorporación desde el modal `KIT MATERIAL`).
* **Mensajes de Validación y Bloqueo en Grilla:**
  * `MSG-FIJ-643`: `"La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."`
  * `MSG-FIJ-644`: `"Debe ingresar una cantidad mayor a cero para operaciones de tipo Adicionar."`
  * `MSG-FIJ-645`: `"Debe configurar al menos un movimiento de material (Adicionar, Devolver o Modificar) antes de aceptar."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`tblMaterialesObra` (Grilla de 8 Columnas):**
  * *Estructura:* 1. `NRO` (correlativo), 2. `CODIGO` (código SAP), 3. `MATERIAL` (descripción), 4. `COSTO MATERIAL` (precio unitario oficial), 5. `CANTIDAD PARA OBRA` (asignación base), 6. `CANTIDAD SOBRANTE` (cálculo en caliente), 7. `TIPO` (desplegable de movimiento), 8. `CANTIDAD` (input numérico).
  * *Comportamiento:* Las filas agregadas mediante `mdlKitMaterial` ingresan con `CANTIDAD PARA OBRA = 0.00` y el selector `cboTipo` en `Seleccionar`.
* **`cboTipo` y `txtCantidad` (Controles Interactivos por Fila):**
  * *Función Operativa:* Definir la naturaleza y volumen del ajuste físico.
  * *Validación Reactiva:* Si el usuario selecciona `Devolver` e ingresa un valor superior a `CANTIDAD PARA OBRA`, el campo se marca con borde rojo reactivo y tooltip de advertencia (`MSG-FIJ-643`), bloqueando el botón `btnAceptar`.
* **`lblTotalObra` (Indicador Dinámico Superior):**
  * *Función Operativa:* Mostrar la sumatoria económica $\sum (	ext{CANTIDAD SOBRANTE} 	imes 	ext{COSTO MATERIAL})$ de todos los ítems de la grilla.
  * *Comportamiento:* Recálculo automático en cada tecleo (`(input)`) en `txtCantidad`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Ubicada inmediatamente debajo del panel de cabecera logística.
* **Manejo de Estado Reactivo:** Basado en `FormArray` reactivo de Angular 18+ acoplado con señales (`computed` signals) para recalcular instantáneamente subtotales y total general.
* **Flujo de Interacción:** El usuario revisa los materiales aprobados; si requiere un material no listado, presiona `btnNuevoMaterial`, marca los checkboxes en `mdlKitMaterial` y pulsa `btnAceptarKit`. Luego asigna `Adicionar`, `Devolver` o `Modificar` y digita las cantidades. El total se recalcula visualmente de inmediato. Una vez conforme, pulsa `btnAceptar` al pie de la tabla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-220 @smoke @happy_path
Escenario: Configuración exitosa de movimientos de materiales con cálculo reactivo
  Dado que la grilla "tblMaterialesObra" muestra los materiales aprobados de la PTR
  Cuando la EECC selecciona "Adicionar" en "cboTipo" para el material con código "MAT-001" (Costo: S/. 10.00, Cant. Obra: 5.00)
  E ingresa "3.00" en "txtCantidad"
  Entonces la columna "lblCantidadSobrante" de esa fila muestra reactivamente "8.00"
  Y el indicador "lblTotalObra" se incrementa en S/. 30.00 en tiempo real
  Y el botón "btnAceptar" al pie de la grilla se habilita.

@HU-FIJ-220 @smoke @happy_path
Escenario: Incorporación exitosa de nuevo material desde el modal KIT MATERIAL
  Dado que la EECC visualiza la grilla de materiales de la orden
  Cuando presiona el botón "btnNuevoMaterial"
  Entonces se despliega el modal "mdlKitMaterial" con el catálogo de materiales disponibles
  Cuando marca la casilla "chkSeleccionarKit" del material "MAT-099" y pulsa "btnAceptarKit"
  Entonces el sistema despliega la alerta "MSG-FIJ-646": "Se ingreso material para la solicitud"
  Y se inserta una nueva fila en "tblMaterialesObra" para "MAT-099" con "CANTIDAD PARA OBRA" igual a "0.00"
  Y el modal se cierra automáticamente.

@HU-FIJ-220 @negative @validation
Escenario: Validación de impedimento de saldo negativo en operación Devolver
  Dado que el material "MAT-002" tiene una "CANTIDAD PARA OBRA" de "4.00"
  Cuando la EECC selecciona "Devolver" en "cboTipo" e ingresa "5.00" en "txtCantidad"
  Entonces el campo "txtCantidad" resalta en rojo de error reactivo
  Y se muestra el tooltip de advertencia "MSG-FIJ-643": "La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."
  Y el botón "btnAceptar" se deshabilita impidiendo el envío.

@HU-FIJ-220 @alternative @cancel
Escenario: Cierre y descarte de selección en modal KIT MATERIAL
  Dado que la EECC abrió el modal "mdlKitMaterial" y marcó varios materiales
  Cuando presiona el botón "btnCerrarKit" o la tecla Escape
  Entonces el modal se cierra de inmediato
  Y la grilla principal "tblMaterialesObra" no sufre ninguna modificación preservando su estado anterior.
```
