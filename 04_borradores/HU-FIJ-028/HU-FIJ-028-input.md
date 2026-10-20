---
id: HU-FIJ-028
title: Pre-Cancelación y Eliminación de Orden de Pedido (PO) desde Consola Detalle de Obra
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
  - RN-FIJ-053
  - RN-FIJ-054
  - RN-FIJ-055
status: Draft
priority: Critical
parent_epic: HL-133
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Gestión de Obra / Control de POs)  
> **Fecha de Traspaso:** 2026-09-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su audio, capturas y sistema legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o inconsistencias por precisar en contratos target.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-028`  
  *(✅ Identificado en el correlativo consecutivo libre del dominio `fija`).*
- **Título de la Historia:** Pre-Cancelación y Eliminación de Orden de Pedido (PO) desde Consola Detalle de Obra  
  *(✅ Identificado a partir del módulo de "Detalle de Itemplan" y gestión de anulación de POs).*
- **Sistema Origen (Legacy):** Plan Obra 2.0 / `http://po.localhost/obra2.0/getCmbMotPreCancelaPqt`  
  *(✅ Identificado en la ruta declarada).*
- **Módulo Funcional:** Gestión de Obra > Detalle de Obra > Modal Información de PO  
  *(✅ Identificado en la consola unificada).*
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / Gestor GETEC  
  *(✅ Identificado según las atribuciones de control presupuestal).*
- **Acción / Necesidad (Quiero):** Pre-cancelar o eliminar Órdenes de Pedido (POs/PTRs) de Materiales (`MAT_*`) o Mano de Obra (`MO_*`) desde la consola de detalle de obra, sometiendo la transacción a la validación de excesos pendientes, máquina de estados de la PO y selección obligatoria del motivo de quiebre.  
  *(✅ Detallado en la locución funcional y análisis de backend).*
- **Valor / Beneficio (Para):** Garantizar el control presupuestal estricto, la liberación de reservas de compromiso en SAP ERP y el recálculo automático del costo unitario de materiales de la obra.  
  *(✅ Beneficio operativo declarado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Durante la ejecución de una obra de Red Fija, una PO de Materiales o Mano de Obra puede requerir eliminación o pre-cancelación por motivos técnicos, duplicidad, rediseño o quiebre presupuestal. El sistema debe evaluar de forma atómica si la obra registra solicitudes de exceso pendientes (`solicitud_exceso_obra`), la máquina de estados de la PO (`PO_REGISTRADO`, `PO_PREAPROBADO`, `PO_LIQUIDADO`, `PO_APROBADO`) y recalcular los costos de materiales.

- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa a la **Consola Unificada de Detalle de Obra** (`FLUJO-FIJ-DETALLE-OBRA`), hace clic en el código de una PO dentro de cualquier sub-tarjeta de Área (`MAT_*` o `MO_*`) y abre el Modal de 5 Pestañas ("Información de la PO").

- **Paso posterior en la operación (✅ Entregado):**  
  Al confirmarse la pre-cancelación o eliminación, la PO conmuta al Estado 8 (`PRE_CANCELADO`) o se elimina lógicamente, actualizando el Log de PO, el Log de Planobra, la tabla de cancelaciones (`po_cancelar`) y recalculando el `costo_unitario_mat` en `planobra`.

- **Flujo de Proceso Asociado:**  
  Consolidado en [`02_contexto/flujos/fija/cancelacion_po_itemplan.md`](../../02_contexto/flujos/fija/cancelacion_po_itemplan.md).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Modal "Información de la PO" (Pestaña Detalle PO)

| Campo / Control | Tipo de Control UI | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Código PO** | Etiqueta Texto | Sí | Muestra el código correlativo de la PO de 14 caracteres (ej: `2026-702000176`). | ✅ Dato entregado. |
| **Estado PO** | Badge Estado | Sí | Muestra el estado actual (`Registrado`, `Pre-Aprobado`, `Aprobado`, `Liquidado`). | ✅ Dato entregado. |
| **Nombre Proyecto** | Etiqueta Texto | Sí | Nombre del proyecto de la obra. | ✅ Dato entregado. |
| **Subproyecto** | Etiqueta Texto | Sí | Subproyecto asignado a la obra. | ✅ Dato entregado. |
| **Código VR** | Etiqueta Texto | No | Código del Vale de Reserva asociado en SAP. | ✅ Dato entregado. |
| **Área** | Etiqueta Texto | Sí | Muestra la sub-área asignada (ej: `MAT_FO`, `MO_FO`). | ✅ Dato entregado. |
| **Jefatura** | Etiqueta Texto | Sí | Jefatura territorial (ej: `TRUJILLO`). | ✅ Dato entregado. |
| **EE.CC.** | Etiqueta Texto | Sí | Contratista asignada (ej: `COBRA`). | ✅ Dato entregado. |
| **Central / Nodo** | Etiqueta Texto | Sí | Nodo técnico de cabecera. | ✅ Dato entregado. |
| **Almacén** | Etiqueta Texto | No | Código de almacén de origen. | ✅ Dato entregado. |
| **Monto Total** | Numérico Decimal | Sí | Monto total valorizado en Soles (PEN). | ✅ Dato entregado. |
| **[SOLICITAR CANCELACIÓN]** | Botón Primario | **Sí** | Inicia el flujo de anulación / eliminación de PO previa validación de excesos y estado PO. | ✅ Dato entregado. |

---

### 3.2 Modal Secundario: Selección de Motivo de Quiebre (Estado `PO_APROBADO`)

| Campo / Control | Tipo de Control UI | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Motivo de Pre-Cancelación** | Dropdown Select | **Sí** | Carga los 12 motivos de quiebre catalogados (`IDs: 11, 28, 39, 42, 80, 165, 40, 41, 47, 50, 57, 78`). | ✅ Dato entregado (`RN-FIJ-054`). |
| **[ACEPTAR / CONFIRMAR]** | Botón Primario | **Sí** | Confirma la pre-cancelación, conmuta estado a 8 y recalcula costos. | ✅ Dato entregado. |
| **[CANCELAR]** | Botón Secundario | No | Cierra el modal emergente sin aplicar cambios. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Control de Acceso RBAC** | El usuario debe contar con el rol `GESTOR DE OBRA` (ID: 92) o `GESTOR GETEC` (ID: 97). | ✅ Validado. |
| **`RN-FIJ-001`** | **Identificación Única de Obra** | La PO está vinculada a un Itemplan válido de 13 caracteres. | ✅ Validado. |
| **`RN-FIJ-053`** | **Restricción Bloqueante por Exceso Pendiente** | Falla el proceso si existe una solicitud de exceso de obra pendiente (`solicitud_exceso_obra` con `estado_valida IS NULL`). | ✅ Validado (*"Tiene una solicitud de exceso pendiente, verificar."*). |
| **`RN-FIJ-054`** | **Matriz de Pre-Cancelación por Estado de PO** | - `PO_REGISTRADO`: Eliminación + Log.<br>- `PO_PREAPROBADO`/`PO_LIQUIDADO`: Conmuta a Estado 8 (`PRE_CANCELADO`).<br>- `PO_APROBADO`: Carga combo de 12 motivos de quiebre. | ✅ Validado. |
| **`RN-FIJ-055`** | **Recálculo Transaccional de Costo Materiales** | Al pre-cancelar una PO de Materiales (`flg_tipo_area = 1`), recalcula automáticamente el costo total y unitario de materiales (`costo_unitario_mat`). | ✅ Validado. |

---

## 5. Mensajería del Sistema (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-054`  
  *Texto oficial:* *"Se pre-canceló correctamente la PO!!"*
- **Mensaje de Error por Exceso Pendiente:** `MSG-ERR-053`  
  *Texto oficial:* *"Tiene una solicitud de exceso pendiente, verificar."*
- **Mensaje de Error por Sesión Expirada:** `MSG-ERR-001`  
  *Texto oficial:* *"La sesión de usuario ha expirado, por favor ingrese nuevamente."*
- **Mensaje de Error por Costo Inconsistente:** `MSG-ERR-055`  
  *Texto oficial:* *"Error con el costo unitario de materiales, verificar."*

---

## 6. Criterios de Aceptación Funcionales BDD (Sintaxis Gherkin Estándar)

```gherkin
@HU-FIJ-028 @smoke @happy_path
Escenario: Pre-cancelación exitosa de PO Aprobada con selección de motivo de quiebre
  Dado que el gestor de obra se encuentra en el modal "Información de la PO" de una PO en estado "APROBADO"
  Y la obra no registra solicitudes de exceso de obra pendientes
  Cuando el gestor hace clic en el botón "Solicitar Cancelación"
  Entonces el sistema valida la regla "RN-FIJ-053" y habilita el modal emergente con los 12 motivos de quiebre
  Y el gestor selecciona el motivo "SIN NECESIDAD DE MATERIAL" (ID: 165) y confirma
  Entonces el sistema conmuta el estado de la PO a "PRE_CANCELADO" (Estado 8)
  Y registra la traza en el Log de PO y la tabla "po_cancelar"
  Y actualiza automáticamente el costo unitario de materiales en "planobra"
  Y muestra la notificación de éxito "Se pre-canceló correctamente la PO!!"

@HU-FIJ-028 @validation @negative
Escenario: Bloqueo de pre-cancelación de PO por solicitud de exceso pendiente
  Dado que el gestor de obra se encuentra en el modal "Información de la PO"
  Y el Itemplan registra una solicitud de exceso de obra pendiente de validación ("estado_valida IS NULL")
  Cuando el gestor hace clic en el botón "Solicitar Cancelación"
  Entonces el sistema interrumpe el flujo transaccional mediante la regla "RN-FIJ-053"
  Y rechaza la anulación mostrando el mensaje "Tiene una solicitud de exceso pendiente, verificar."

@HU-FIJ-028 @happy_path
Escenario: Eliminación física/lógica de PO en estado Registrado
  Dado que el gestor se encuentra en el modal de una PO en estado "REGISTRADO"
  Y la obra no registra solicitudes de exceso pendientes
  Cuando hace clic en el botón "Solicitar Cancelación"
  Entonces el sistema ejecuta la eliminación de la PO ("deletePO" o "deletePOMONoDiseno")
  Y marca la bandera "flg_eliminar = 1" en el Log de PO e inserta auditoría en "log_planobra"
  Y la sub-tarjeta del área en la consola de detalle de obra se actualiza desasociando la PO
```
