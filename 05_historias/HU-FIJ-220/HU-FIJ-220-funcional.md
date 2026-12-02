---
id: "HU-FIJ-220"
title: "Especificación Funcional: Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-219"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-058"
  - "RN-FIJ-VR-CALC"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-220 — Especificación Funcional: Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación

> **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`)  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-220` |
| **Título Funcional** | Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación |
| **Módulo del Sistema** | Gestión VR / Solicitud de Gestión de Vale de Reserva (`getSolicitudVR`) |
| **Perfil Responsable (RACI)** | Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) — Supervisión TDP: `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_SOPORTE` |
| **Permiso de Sistema** | Permiso de Base de Datos ID `125` (`getSolicitudVR`, Permiso Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-GETSOLICITUDVR` ([gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md)) |
| **Historia Precedente** | `HU-FIJ-219` (Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico) |
| **Historia Consecuente** | `HU-FIJ-221` (Validación de Exceso Presupuestal, Carga de Evidencias en S3 y Envío Transaccional) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Ingeniero Residente o Gestor de Materiales de la Empresa Colaboradora (EECC),  
**QUIERO** visualizar la grilla de materiales aprobados de la orden de trabajo seleccionada, incorporar nuevos materiales autorizados desde el modal emergente "KIT MATERIAL" haciendo clic en el botón "nuevo material", configurar las operaciones de movimiento en la columna TIPO (Seleccionar, Adicionar, Devolucion, Modificar) digitando las cantidades físicas correspondientes, y visualizar en tiempo real el recálculo reactivo de la cantidad sobrante y del monto total de variación acumulado ("total: [importe]"),  
**PARA** dimensionar con exactitud física y financiera los metrados requeridos para la ejecución de la obra, garantizando que los saldos y excedentes se sincronicen de forma transparente antes de iniciar la evaluación presupuestal o el envío final de la solicitud.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

Durante la fase de ejecución de obras de Planta Fija, las cuadrillas operativas en campo identifican variaciones entre el metrado proyectado inicialmente y las necesidades físicas reales del terreno. Dichas variaciones abarcan:
1. **Adición de Materiales:** Incremento de partidas preexistentes para cubrir tramos imprevistos de red.
2. **Devolución de Excedentes:** Reingreso de materiales sobrantes hacia el almacén central de Telefónica (ej. bobinas de fibra o cajas de empalme no instaladas).
3. **Modificación de Cantidades:** Ajuste o sustitución directa del volumen asignado a la obra.
4. **Incorporación de Nuevos Materiales (Kit Material):** Integración de códigos SAP que no formaban parte de la orden aprobada original pero que están homologados para la estación y tipología del proyecto.

La **Grilla de Materiales de Obra** en `/getSolicitudVR` constituye la mesa de dimensionamiento técnico:
- **Estructura Oficial de 8 Columnas:** Presenta la totalidad de partidas asociadas a la orden aprobada bajo una cabecera azul marino (`#004f71`), exponiendo código SAP, descripción, costo unitario oficial, metrado inicial, saldo calculado, tipo de operación y cantidad a operar.
- **Modal "KIT MATERIAL":** Diálogo emergente que lista los materiales disponibles para la tipología de obra mediante casillas de verificación (`Checkbox`), permitiendo su inserción en la grilla con metrado inicial en `0.00`.
- **Cálculo Reactivo Multi-Operación (`RN-FIJ-VR-CALC`):** Al modificar el tipo de movimiento o la cantidad en cualquier fila, el sistema recalcula en caliente la columna `CANTIDAD SOBRANTE` y actualiza la etiqueta de cabecera `"total: [importe]"`, reflejando la variación económica acumulada sin necesidad de recargar la página ni ejecutar llamadas innecesarias al servidor.

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Actores Autorizados
El dimensionamiento y ajuste de materiales en la grilla está a cargo de la Empresa Colaboradora bajo supervisión de Integratel:

| Rol / Perfil Funcional | Código / ID | Responsabilidad en la Grilla de Materiales |
| :--- | :---: | :--- |
| **`TERRITORIO_INGENIERIA_CONTRATAS`** | `127` | **Operador Principal (EECC):** Selección de movimientos, tipeo de cantidades físicas, incorporación de kits y confirmación. |
| **`TERRITORIO_INGENIERIA_GESTOR`** | `145` | **Supervisión TDP:** Consulta, auditoría de precios unitarios y seguimiento de variaciones solicitadas. |
| **`DESPLIEGUE_SOPORTE`** | `106` | **Soporte Operativo:** Verificación de catálogo de kit de materiales y consistencia de partidas. |

### 3.2 Segregación de Responsabilidades y Reglas de Control
- **Inmutabilidad de Catálogo (`RN-GLO-001`):** La EECC no puede alterar códigos SAP, descripciones ni costos unitarios oficiales (`COSTO MATERIAL`). Estos campos son estrictamente de solo lectura.
- **Potestad de Ajuste Físico (`RN-GLO-002`):** La selección de tipos de movimiento y cantidades es responsabilidad exclusiva de la contrata, asumiendo la exactitud técnica de los metrados declarados.

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Configuración exitosa de movimientos combinados de materiales con cálculo reactivo (Happy Path)
- **Dado que** la grilla `tblMaterialesObra` despliega los materiales aprobados de la orden seleccionada,
- **Cuando** la contrata selecciona `"Adicionar"` en `cboTipo` para la fila 1 (Costo: `235.52`, Cant. Obra: `2.00`) e ingresa `"3"` en `txtCantidad`,
- **Y** selecciona `"Devolucion"` en `cboTipo` para la fila 2 (Costo: `4.52`, Cant. Obra: `150.00`) e ingresa `"50"` en `txtCantidad`,
- **Y** selecciona `"Modificar"` en `cboTipo` para la fila 3 (Costo: `2.56`, Cant. Obra: `0.00`, ítem de kit) e ingresa `"5"` en `txtCantidad`,
- **Entonces** la columna `CANTIDAD SOBRANTE` recalcula reactivamente los siguientes saldos:
  - Fila 1: `"5.00"` ($2.00 + 3 = 5.00$)
  - Fila 2: `"100.00"` ($150.00 - 50 = 100.00$)
  - Fila 3: `"5"` ($0.00 \rightarrow 5$)
- **Y** el indicador dinámico superior de cabecera muestra en color magenta exactamente:
  $$\text{total: 719.36}$$
  correspondiente a $(3 \times 235.52) + (5 \times 2.56) = 706.56 + 12.80 = 719.36$,
- **Y** el botón centrado `"Aceptar"` al pie de la grilla se habilita para proceder a la validación downstream (`HU-FIJ-221`).

### Escenario 2: Incorporación exitosa de nuevo material desde el modal KIT MATERIAL
- **Dado que** la EECC se encuentra en la pantalla de Solicitud VR con la grilla de materiales cargada,
- **Cuando** hace clic sobre el botón azul oscuro `"nuevo material"` ubicado en el margen superior izquierdo,
- **Entonces** se despliega la ventana modal emergente `mdlKitMaterial` con título en magenta cursiva `"KIT MATERIAL"`,
- **Y** la tabla del catálogo `tblCatalogoKit` exhibe las 4 columnas: `NRO.`, `CÓDIGO`, `MATERIAL` y `SELECCIONAR`,
- **Cuando** la EECC marca la casilla de verificación `chkSeleccionarKit` correspondiente al material `"10402520021"` (`"CAJA EMPALME 128/96 FIBRAS OPTICAS"`) y confirma la selección,
- **Entonces** el sistema emite el mensaje oficial de confirmación `MSG-FIJ-646`: `"Se ingreso material para la solicitud"`,
- **Y** se inserta una nueva fila en la grilla principal `tblMaterialesObra` con el código `"10402520021"`, su costo unitario oficial y `CANTIDAD PARA OBRA` fijada en `"0.00"`,
- **Y** la ventana modal `mdlKitMaterial` se cierra automáticamente.

### Escenario 3: Validación de impedimento de saldo negativo en operación Devolución
- **Dado que** el material de la fila 2 tiene una `CANTIDAD PARA OBRA` de `"150.00"`,
- **Cuando** la EECC selecciona `"Devolucion"` en `cboTipo` e ingresa `"151.00"` en `txtCantidad`,
- **Entonces** el campo `txtCantidad` resalta inmediatamente con borde de error reactivo,
- **Y** el sistema despliega la advertencia `MSG-FIJ-643`: `"La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."`,
- **Y** el botón `"Aceptar"` al pie de la grilla se bloquea impidiendo continuar con el flujo.

### Escenario 4: Cierre y descarte de selección en modal KIT MATERIAL
- **Dado que** la EECC abrió el modal `"KIT MATERIAL"` y marcó casillas de verificación,
- **Cuando** hace clic en el botón de aspa `"×"`, en el botón de cancelar o presiona la tecla física `ESC`,
- **Entonces** el diálogo modal se cierra de forma inmediata,
- **Y** la grilla principal `tblMaterialesObra` preserva íntegramente su estado previo sin incorporar ningún nuevo material.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Grilla Principal de Materiales de Obra (`tblMaterialesObra`)

| N° | Cabecera Oficial | Identificador UI | Tipo de Componente | Formato / Valores | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `NRO.` | `lblNroFila` | Texto / Correlativo | `1`, `2`, `3`, ... | Numerador secuencial de filas en la tabla. |
| 2 | `CÓDIGO` | `lblCodigoMaterial` | Texto alfanumérico | 11 dígitos (ej. `10402520019`) | Código de material SAP normalizado. Solo lectura. |
| 3 | `MATERIAL` | `lblDescripcionMaterial` | Texto estándar | Mayúsculas técnicas | Denominación técnica oficial del material. Solo lectura. |
| 4 | `COSTO MATERIAL` | `lblCostoMaterial` | Numérico decimal | Moneda: `#,##0.00` (ej. `235.52`) | Precio unitario oficial según catálogo de Planta Fija. Solo lectura. |
| 5 | `CANTIDAD PARA OBRA` | `lblCantidadObra` | Numérico decimal | `#,##0.00` (ej. `2.00`, `150.00`) | Metrado inicial aprobado de la orden. En ítems de kit nace en `0.00`. Solo lectura. |
| 6 | `CANTIDAD SOBRANTE` | `lblCantidadSobrante` | Numérico calculado | `#,##0.00` (ej. `5.00`, `100.00`) | Balance físico resultante recalculado reactivamente según `RN-FIJ-VR-CALC`. |
| 7 | `TIPO` | `cboTipo` | Selector desplegable | `Seleccionar`, `Adicionar`, `Devolucion`, `Modificar` | Tipo de movimiento sobre la partida. Valor inicial: `"Seleccionar"`. |
| 8 | `CANTIDAD` | `txtCantidad` | Input numérico editable | Decimal $\ge 0$ (ej. `3`, `50`) | Cantidad a operar. Bloqueado si `cboTipo == 'Seleccionar'`. Activo para otros tipos. |

### 5.2 Controles Superiores e Inferiores de la Grilla

| Control UI | Identificador | Ubicación | Formato / Estilo | Función Operativa |
| :--- | :--- | :--- | :--- | :--- |
| Botón Nuevo Material | `btnNuevoMaterial` | Margen superior izquierdo | Botón azul oscuro con texto **`"nuevo material"`** | Abre la ventana modal `mdlKitMaterial` para incorporar códigos del catálogo. |
| Indicador Total Variación | `lblTotalObra` | Bajo títulos en magenta | Texto en magenta: **`"total: [Importe]"`** | Suma económica acumulada de las variaciones positivas adicionadas. Recalculado reactivamente. |
| Botón Aceptar Envío | `btnAceptar` | Centrado al pie de la grilla | Botón azul marino (`#004f71`) con texto **`"Aceptar"`** | Valida la existencia de al menos un movimiento y transiciona hacia la evaluación presupuestal (`HU-FIJ-221`). |

### 5.3 Componentes del Modal de Catálogo "KIT MATERIAL" (`mdlKitMaterial`)

| Control UI | Identificador | Tipo de Componente | Formato / Valores | Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| Diálogo Modal | `mdlKitMaterial` | Ventana modal | Título en magenta cursiva **`"KIT MATERIAL"`** | Backdrop bloqueante que aísla la selección del catálogo. |
| Grilla de Catálogo | `tblCatalogoKit` | Tabla interactiva | Cabecera azul marino con 4 columnas | Lista: `NRO.`, `CÓDIGO`, `MATERIAL` y `SELECCIONAR`. |
| Casilla de Selección | `chkSeleccionarKit` | Checkbox por fila | Cuadrícula interactiva | Permite marcar uno o múltiples códigos SAP para incorporación simultánea. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Precios | Los códigos de material SAP, denominaciones y costos unitarios son estrictamente inmutables durante toda la interacción en la grilla. |
| `RN-GLO-002` | Segregación SoD | La configuración de movimientos y tipeo de cantidades en la grilla es potestad exclusiva de la Empresa Colaboradora (`EECC`). |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Los materiales base desplegados corresponden forzosamente a una orden en estado `"Aprobado"` con Vale de Reserva válido de 7 dígitos. |
| `RN-FIJ-058` | Validación de Catálogo y Kit de Materiales | El modal `"KIT MATERIAL"` lista exclusivamente los materiales homologados y autorizados para la tipología técnica y estación de la obra en curso. |
| `RN-FIJ-VR-CALC` | Reglas de Cálculo Determinístico de Sobrante | Fórmulas determinísticas por fila: (1) **`Seleccionar`**: `SOBRANTE = OBRA` · (2) **`Adicionar`**: `SOBRANTE = OBRA + CANTIDAD` (`CANTIDAD > 0`) · (3) **`Devolucion`**: `SOBRANTE = OBRA - CANTIDAD` (`0 < CANTIDAD <= OBRA`, saldo negativo prohibido) · (4) **`Modificar`**: `SOBRANTE = CANTIDAD` (`CANTIDAD >= 0`) |

---

## 7. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-646` | Confirmación | **`"Se ingreso material para la solicitud"`** | Notificación emitida al confirmar la incorporación de materiales desde el modal `KIT MATERIAL`. |
| `MSG-FIJ-643` | Error / Validación | **`"La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."`** | Desplegado si la cantidad a devolver supera el metrado asignado (`CANTIDAD PARA OBRA`). |
| `MSG-FIJ-644` | Advertencia | *"Debe ingresar una cantidad mayor a cero para operaciones de tipo Adicionar."* | Emitido si se selecciona `Adicionar` y se deja la cantidad en cero o vacía. |
| `MSG-FIJ-645` | Advertencia | *"Debe configurar al menos un movimiento de material (Adicionar, Devolucion o Modificar) antes de aceptar."* | Emitido al presionar el botón `"Aceptar"` si todas las filas permanecen en `"Seleccionar"`. |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Cabecera Logística Cargada (HU-FIJ-219)"]) --> RenderGrid["Desplegar tblMaterialesObra (8 Columnas)<br/>Mostrar partidas base de la orden aprobada"]
    
    RenderGrid --> UserOption{"Acción de la Contrata EECC"}
    
    UserOption -- Clic en 'nuevo material' --> OpenKitModal["Abrir modal 'KIT MATERIAL'<br/>Listar códigos homologados en tblCatalogoKit"]
    OpenKitModal --> SelectKitItems["Marcar checkboxes en columna SELECCIONAR"]
    SelectKitItems --> ConfirmKit{"¿Confirma selección?"}
    
    ConfirmKit -- Cancelar / ESC --> CloseKit["Cerrar modal sin cambios"]
    CloseKit --> RenderGrid
    
    ConfirmKit -- Aceptar --> InjectItems["Inyectar filas con CANTIDAD PARA OBRA = 0.00<br/>Notificación MSG-FIJ-646: Se ingreso material"]
    InjectItems --> RenderGrid
    
    UserOption -- Modificar Fila de Material --> SelectTipo["Seleccionar TIPO en cboTipo:<br/>Adicionar / Devolucion / Modificar"]
    SelectTipo --> InputCantidad["Digitar valor físico en txtCantidad"]
    
    InputCantidad --> ValidateRules{"Validación de Reglas (RN-FIJ-VR-CALC)"}
    
    ValidateRules -- Devolucion > OBRA --> ErrorNegative["🔴 Borde rojo: MSG-FIJ-643<br/>Saldo negativo no permitido. Bloquear Aceptar"]
    ErrorNegative --> InputCantidad
    
    ValidateRules -- Reglas Válidas --> CalcRow["Recalcular CANTIDAD SOBRANTE en caliente:<br/>- Adicionar: OBRA + CANTIDAD<br/>- Devolucion: OBRA - CANTIDAD<br/>- Modificar: CANTIDAD"]
    
    CalcRow --> CalcTotal["Recalcular indicador dinámico:<br/>total: [Importe acumulado variaciones]"]
    CalcTotal --> ReadyToSubmit{"¿Presiona botón 'Aceptar'?"}
    
    ReadyToSubmit -- Sin movimientos configurados --> WarnEmpty["MSG-FIJ-645: Configure al menos un movimiento"]
    WarnEmpty --> RenderGrid
    
    ReadyToSubmit -- Movimientos válidos configurados --> SubmitDownstream["Transicionar hacia HU-FIJ-221<br/>Evaluación presupuestal y envío final"]
    SubmitDownstream --> EndFlow(["🟢 Fin de Configuración de Materiales"])
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-219: Consulta de ItemPlan y Autocompletado Logístico     │
│ • Consulta reactiva sin botón de búsqueda                       │
│ • Validación de órdenes aprobadas con VR y Centro PR02/Almacén  │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-220: Gestión de Grilla de Materiales y Kit Material      │
│ • Grilla interactiva de 8 columnas con cabecera azul marino     │
│ • Botón "nuevo material" y modal emergente "KIT MATERIAL"       │
│ • Configuración de tipos: Seleccionar, Adicionar, Devolución,   │
│   Modificar con recálculo reactivo de sobrante y total          │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Clic en botón "Aceptar")
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-221: Validación Exceso Presupuestal y Envío Solicitud VR │
│ • Evaluación de bolsas presupuestales de materiales             │
│ • Carga obligatoria de evidencias Excel (máx. 40 MB) en caso    │
│   de exceso presupuestal y registro transaccional definitivo    │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Modal de Catálogo "KIT MATERIAL"
La siguiente evidencia documenta la ventana modal emergente con las 4 columnas oficiales y casillas de selección:

![Modal KIT MATERIAL](assets/Boton%20nuevo%20material.png)

*Figura 1: Diálogo modal emergente con título en magenta cursiva `"KIT MATERIAL"`, tabla con columnas `NRO.`, `CÓDIGO`, `MATERIAL` y casillas de verificación en `SELECCIONAR` para incorporación de ítems.*

### 10.2 Desplegable de Operaciones en Columna TIPO
La siguiente captura corrobora las 4 opciones oficiales disponibles por fila:

![Opciones de Tipo de Movimiento](assets/Seleccionar%20Tipo.png)

*Figura 2: Menú desplegable interactivo en la columna `TIPO` con las opciones: `"Seleccionar"` (default), `"Adicionar"`, `"Devolucion"` y `"Modificar"`.*

### 10.3 Cálculo Reactivo y Balance Económico Dinámico
La siguiente evidencia constata la ejecución concurrente de los tres tipos de movimiento y el indicador de total en cabecera:

![Cálculo Previo y Balance de Materiales](assets/Calculo%20previo.png)

*Figura 3: Grilla con movimientos combinados: Fila 1 (`Adicionar`: $2.00 + 3 = 5.00$), Fila 2 (`Devolucion`: $150.00 - 50 = 100.00$) y Fila 3 (`Modificar`: $0.00 \rightarrow 5$). En cabecera se constata el indicador `"total: 719.36"`.*
