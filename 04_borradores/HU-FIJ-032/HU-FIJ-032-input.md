---
id: HU-FIJ-032
title: Registro y Carga de PO Mano de Obra (MO) desde Consola Detalle de Obra
epic: HL-133
domain: fija
parent_flow: "FLUJO-FIJ-MAIN"
bounded_context: fija
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-022
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-060
  - RN-FIJ-061
status: Draft
priority: Critical
parent_epic: HL-133
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Gestión de Obra / Registro de POs MO)  
> **Fecha de Traspaso:** 2026-09-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su audio, capturas y sistema legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o inconsistencias por precisar en contratos target.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-032`  
  *(✅ Identificado en el correlativo consecutivo libre del dominio `fija`).*
- **Título de la Historia:** Registro y Carga de PO Mano de Obra (MO) desde Consola Detalle de Obra  
  *(✅ Identificado a partir del subflujo de carga masiva y cotización de PO de Mano de Obra por Estación).*
- **Sistema Origen (Legacy):** Plan Obra 2.0 / `rePoMo`, `saPoMo`, `exParMO`, `upFiPoMo`  
  *(✅ Identificado en las rutas de captura de Mano de Obra).*
- **Módulo Funcional:** Gestión de Obra > Detalle de Obra > Estaciones > Carga PO Mano de Obra (`MO_*`)  
  *(✅ Identificado en la consola unificada).*
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / EECC  
  *(✅ Identificado según las atribuciones de gestión operativa).*
- **Acción / Necesidad (Quiero):** Seleccionar la estación requerida, adjuntar el archivo Excel/CSV de partidas de Mano de Obra, validar la disponibilidad de preciario y tope presupuestal de la EECC, cotizar las actividades y registrar la Orden de Pedido (PO/PTR MO).  
  *(✅ Detallado en la locución funcional y análisis de backend).*
- **Valor / Beneficio (Para):** Asegurar la valorización exacta de actividades de campo según preciarios contratados, control de excesos de partidas y vinculación directa con el expediente de liquidación.  
  *(✅ Beneficio operativo declared).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Al presionar la opción `MO_*` en la tarjeta de una Estación dentro del Detalle de Obra, se activa la interfaz de Carga de PO de Mano de Obra. El gestor descarga la plantilla de partidas de la estación, ingresa metrados y cantidades, sube el archivo, verifica la cotización generada contra preciario y confirma el registro de la PO.

- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa a la **Consola Unificada de Detalle de Obra** (`FLUJO-FIJ-DETALLE-OBRA`), ubica la estación requerida (ej. `FO`, `COAX`, `UM`) y hace clic en el enlace `MO_*`.

- **Paso posterior en la operación (✅ Entregado):**  
  El sistema registra la PO MO en estado `PO_REGISTRADO`, crea el desglose de partidas valorizadas, registra el evento en Log de PO y actualiza la consola Detalle de Obra.

- **Flujo de Proceso Asociado:**  
  Consolidado en [`02_contexto/flujos/fija/registro_po_mano_obra.md`](../../02_contexto/flujos/fija/registro_po_mano_obra.md).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Interfaz de Registro y Cotización de PO Mano de Obra (MO)

| Campo / Control | Tipo de Control UI | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Código Itemplan** | Etiqueta Texto | Sí | Muestra el código de la obra (ej: `26-9992965716`). Deshabilitado. | ✅ Dato entregado. |
| **Estación / Área** | Dropdown Select | Sí | Estación seleccionada (ej: `FO - Fibra Óptica`). | ✅ Dato entregado. |
| **Archivo CSV Partidas MO** | Input File | Sí | Selecciona el archivo CSV/Excel con las partidas y metrados ejecutados. | ✅ Dato entregado. |
| **[DESCARGAR PLANTILLA PARTIDAS]** | Botón Secundario | No | Descarga el formato CSV prellenado con las partidas autorizadas por preciario para la EECC y Subproyecto. | ✅ Dato entregado. |
| **Grilla Cotización Partidas MO** | Tabla Grilla | Sí | Muestra: `Código Partida`, `Descripción`, `Baremo`, `Costo Baremo`, `Cantidad Metrado`, `Subtotal Cotizado`. | ✅ Dato entregado. |
| **Costo Total PO MO** | Numérico Decimal | Sí | Sumatoria reactiva de subtotales valorizados en Soles (PEN). | ✅ Dato entregado. |
| **[REGISTRAR PO MO]** | Botón Primario | **Sí** | Valida preciario, verifica tope presupuestal de subproyecto y registra la PO MO en estado `PO_REGISTRADO`. | ✅ Dato entregado. |
| **[CANCELAR / VOLVER]** | Botón Secundario | No | Retorna a la consola Detalle de Obra sin guardar cambios. | ✅ Dato entregado. |

---

## 4. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Cotización y Registro Exitoso de PO MO por Preciario
- **Dado** que el usuario cuenta con el rol `Gestor Integratel` o `EECC` y accede al formulario `rePoMo` para el Itemplan `26-9992965716` y Estación `FO`,
- **Cuando** adjunta el archivo de partidas MO validado y presiona `[REGISTRAR PO MO]`,
- **Entonces** el sistema cotiza las partidas contra la matriz de preciarios activa para la EECC, verifica que no existan inconsistencias de baremos, registra la PO MO en estado `PO_REGISTRADO`, emite el mensaje `MSG-FIJ-034` ("PO MO registrada exitosamente") y actualiza la consola Detalle de Obra.

### Escenario 2: Bloqueo por Partida No Autorizada en Preciario
- **Dado** que el archivo subido incluye un código de partida no contemplado en la matriz del subproyecto,
- **Cuando** el usuario intenta cotizar o registrar la PO MO,
- **Entonces** el sistema cancela la operación, resalta la fila inconsistente y muestra el mensaje `MSG-FIJ-035` ("La partida {codigo_partida} no pertenece al preciario asignado").

---

## 5. Matriz de Mensajes de Sistema

| Código MSG | Mensaje al Usuario | Tipo | Contexto / Disparo |
| :--- | :--- | :---: | :--- |
| `MSG-FIJ-034` | "La Orden de Pedido de Mano de Obra (PO MO) ha sido registrada exitosamente con el código {codigo_po}." | Exitoso | Confirmación de registro de PO MO. |
| `MSG-FIJ-035` | "Error: La partida {codigo_partida} no se encuentra autorizada en el preciario de la EECC {eecc}." | Error | Inconsistencia de partida en preciario. |
| `MSG-FIJ-036` | "Error: El monto total de mano de obra supera el límite máximo permitido para la estación." | Error | Exceso de presupuesto MO. |

---

## 6. Reglas de Negocio Vinculadas

- **`RN-GLO-001`**: Control de Acceso basado en Roles (RBAC) y Ámbitos Territoriales.
- **`RN-GLO-002`**: Auditoría de Operaciones y Registro Delta.
- **`RN-FIJ-001`**: Invariante Estructural y Equivalencia de Dominio `Obra ≡ Itemplan`.
- **`RN-FIJ-060`**: Validación de Matriz de Preciarios y Baremos de Mano de Obra por EECC.
- **`RN-FIJ-061`**: Verificación de Topes Presupuestales y Cuotas MO por Subproyecto.
