---
id: HU-FIJ-031
title: Registro y Carga de PO Materiales (MAT) desde Consola Detalle de Obra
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
  - RN-FIJ-058
  - RN-FIJ-059
status: Draft
priority: Critical
parent_epic: HL-133
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Gestión de Obra / Registro de POs MAT)  
> **Fecha de Traspaso:** 2026-09-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su audio, capturas y sistema legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o inconsistencias por precisar en contratos target.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-031`  
  *(✅ Identificado en el correlativo consecutivo libre del dominio `fija`).*
- **Título de la Historia:** Registro y Carga de PO Materiales (MAT) desde Consola Detalle de Obra  
  *(✅ Identificado a partir del subflujo de carga individual y masiva de PO de Materiales por Estación).*
- **Sistema Origen (Legacy):** Plan Obra 2.0 / `regIndiPO`, `cargarArchivoPO`  
  *(✅ Identificado en las rutas de captura de materiales).*
- **Módulo Funcional:** Gestión de Obra > Detalle de Obra > Estaciones > Carga PO Materiales (`MAT_*`)  
  *(✅ Identificado en la consola unificada).*
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / EECC  
  *(✅ Identificado según las atribuciones de gestión operativa).*
- **Acción / Necesidad (Quiero):** Seleccionar la modalidad de registro (Individual por Formulario o Masivo por CSV), ingresar el listado de materiales por estación con sus cantidades correspondientes y registrar la Orden de Pedido (PO/PTR MAT) validando las banderas de automatización VR Robot, semáforo presupuestal y reglas de paquetización.  
  *(✅ Detallado en la locución funcional y análisis de backend).*
- **Valor / Beneficio (Para):** Asegurar el suministro oportuno de materiales en campo, la correcta imputación de reserva en SAP ERP y la trazabilidad de cantidades aprobadas vs solicitadas.  
  *(✅ Beneficio operativo declarado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Al presionar la opción `MAT_*` en la tarjeta de una Estación dentro del Detalle de Obra, se activa la interfaz de Carga de PO de Materiales. El gestor puede descargar el formato CSV de la estación, completar los códigos SAP de materiales y cantidades o utilizar la grilla interactiva individual. El sistema valida si el subproyecto requiere semáforo de presupuesto, si genera VR Robot automática y procesa la creación de la PO.

- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa a la **Consola Unificada de Detalle de Obra** (`FLUJO-FIJ-DETALLE-OBRA`), ubica la estación requerida (ej. `FO`, `COAX`, `UM`) y hace clic en el enlace `MAT_*`.

- **Paso posterior en la operación (✅ Entregado):**  
  El sistema genera la Orden de Pedido MAT en estado `PO_REGISTRADO`, crea el registro en el Log de PO, gatilla la solicitud de Vale de Reserva (VR) si aplica automatización Robot y retorna a la consola actualizando las sub-tarjetas de la estación.

- **Flujo de Proceso Asociado:**  
  Consolidado en [`02_contexto/flujos/fija/registro_po_materiales.md`](../../02_contexto/flujos/fija/registro_po_materiales.md).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Interfaz de Registro y Carga de PO Materiales (MAT)

| Campo / Control | Tipo de Control UI | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Código Itemplan** | Etiqueta Texto | Sí | Muestra el código de la obra (ej: `26-9992965716`). Deshabilitado. | ✅ Dato entregado. |
| **Estación / Área** | Dropdown Select | Sí | Estación seleccionada (ej: `FO - Fibra Óptica`). | ✅ Dato entregado. |
| **Modalidad Carga** | Radio Button / Tab | Sí | Opciones: `Individual (Formulario)` / `Masiva (Archivo CSV)`. | ✅ Dato entregado. |
| **Archivo CSV Materiales** | Input File | No | Permite adjuntar archivo CSV con columnas (`codigo_material`, `cantidad`). Requerido en modo Masivo. | ✅ Dato entregado. |
| **[DESCARGAR PLANTILLA CSV]** | Botón Secundario | No | Descarga el archivo CSV con la lista de materiales autorizados para la estación y subproyecto. | ✅ Dato entregado. |
| **Buscador de Materiales** | Input Text Autocomplete | No | Búsqueda por código SAP o descripción en modo Individual. | ✅ Dato entregado. |
| **Grilla de Materiales** | Tabla Grilla | Sí | Muestra: `Código Material`, `Descripción`, `Unidad Medida`, `Cantidad Solicitada`, `Costo Unitario`, `Subtotal`. | ✅ Dato entregado. |
| **Costo Total PO MAT** | Numérico Decimal | Sí | Sumatoria reactiva de los subtotales de materiales en Soles (PEN). | ✅ Dato entregado. |
| **[GENERAR PO MAT]** | Botón Primario | **Sí** | Ejecuta las validaciones de semáforo presupuestal, genera la PO MAT y gatilla VR si aplica Robot. | ✅ Dato entregado. |
| **[CANCELAR / VOLVER]** | Botón Secundario | No | Retorna a la consola Detalle de Obra sin guardar cambios. | ✅ Dato entregado. |

---

## 4. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Registro Exitoso de PO MAT en Modo Masivo por CSV
- **Dado** que el usuario cuenta con el rol `Gestor Integratel` o `EECC` y accede al formulario `regIndiPO` para el Itemplan `26-9992965716` y Estación `FO`,
- **Cuando** selecciona la modalidad `Masiva`, adjunta el archivo CSV validado con 5 materiales y presiona `[GENERAR PO MAT]`,
- **Entonces** el sistema valida que los códigos SAP existan en el catálogo maestro, verifica la disponibilidad de presupuesto, genera la PO MAT en estado `PO_REGISTRADO`, emite el mensaje `MSG-FIJ-031` ("PO MAT generada exitosamente") y actualiza la consola Detalle de Obra.

### Escenario 2: Rechazo por Superación de Umbral Presupuestal (Semáforo Rojo)
- **Dado** que la obra pertenece a un subproyecto con control presupuestal activo,
- **Cuando** el usuario ingresa cantidades de materiales que superan el presupuesto asignado a la fase de la obra,
- **Entonces** el sistema detiene la transacción, marca la alerta visual en rojo y muestra el mensaje `MSG-FIJ-032` ("La PO de Materiales excede el presupuesto disponible para la estación").

---

## 5. Matriz de Mensajes de Sistema

| Código MSG | Mensaje al Usuario | Tipo | Contexto / Disparo |
| :--- | :--- | :---: | :--- |
| `MSG-FIJ-031` | "La Orden de Pedido de Materiales (PO MAT) ha sido registrada exitosamente con el código {codigo_po}." | Exitoso | Confirmación de registro de PO MAT. |
| `MSG-FIJ-032` | "Error: El monto total de materiales ({monto}) supera el presupuesto disponible para la estación {estacion}." | Error | Bloqueo presupuestal por semáforo en rojo. |
| `MSG-FIJ-033` | "Error en la estructura del archivo CSV. Verifique que las columnas y códigos SAP sean válidos." | Error | Fallo en la parse de archivo masivo CSV. |

---

## 6. Reglas de Negocio Vinculadas

- **`RN-GLO-001`**: Control de Acceso basado en Roles (RBAC) y Ámbitos Territoriales.
- **`RN-GLO-002`**: Auditoría de Operaciones y Registro Delta.
- **`RN-FIJ-001`**: Invariante Estructural y Equivalencia de Dominio `Obra ≡ Itemplan`.
- **`RN-FIJ-058`**: Validación de Catálogo SAP y Estructura de Materiales por Estación.
- **`RN-FIJ-059`**: Automatización de Solicitud de VR Robot para POs de Materiales.
