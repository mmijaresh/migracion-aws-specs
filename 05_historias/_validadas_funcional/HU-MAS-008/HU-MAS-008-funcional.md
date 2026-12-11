---
id: HU-MAS-008
title: "Especificación Funcional: Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-008 -- Especificación Funcional: Cotización y Registro de PO de Mano de Obra

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Macroproceso:** `HL-112: Cotización de la obra`  
> **Módulo:** Consulta +Despliegues → Detalle Itemplan → Registro PO / Itemplan – Estación MOVIL  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Empresa Colaboradora / Contratista (`ROLE_EECC`) asignada a la obra  
**Quiero** Consultar la obra en estado `REGISTRADO`, descargar el kit de partidas de Mano de Obra del contrato marco, ingresar cantidades, procesar el archivo con cálculo por baremo y crear formalmente la PO de Mano de Obra  
**Para** Formalizar la cotización económica, garantizar la unicidad de PO activa y transicionar el Itemplan al estado `EN APROBACIÓN` para evaluación del Gestor Integratel.

---

## 2. Flujo Operativo Paso a Paso

### Paso 1 — Consulta de la Obra (Pantalla: Bandeja Consulta +Despliegues)

El usuario `ROLE_EECC` accede al módulo **Consulta +Despliegues** y aplica filtros opcionales (Itemplan, Proyecto, Sub Proyecto, Gestor). La grilla muestra las obras donde `Estado Plan = Registrado` asignadas a su empresa.

| Control | Tipo | Comportamiento |
| :--- | :--- | :--- |
| ITEMPLAN | Input con filtro | Búsqueda por código correlativo (ej: `26-1920000036`) |
| PROYECTO | Selector | Filtro por proyecto padre |
| SUB PROYECTO | Selector dependiente | Filtro por subproyecto móvil |
| GESTOR | Selector | Filtro por gestor Integratel asignado |
| Botón CONSULTAR | Botón primario | Ejecuta la consulta y refresca la grilla |
| Columna ACCIÓN | Iconos | Anular / **Detalle** (lupa) / Historial / Reporte |

### Paso 2 — Detalle Itemplan y Selección de Estación

Al hacer clic en **Detalle** se abre la vista `DETALLE ITEMPLAN: {codigo_itemplan}`. En Más Despliegue, las obras móviles admiten **únicamente la estación `MOVIL`**. Dentro de la estación se muestran dos opciones: `MAT_MOVIL` (Materiales) y `MO_MOVIL` (Mano de Obra). La contrata hace clic en **`MO_MOVIL`**.

### Paso 3 — Pantalla Registro PO / Itemplan – Estación MOVIL

| Elemento | Tipo | Comportamiento |
| :--- | :--- | :--- |
| **1) Exportar Partidas** | Botón de acción | Descarga `partidas.xlsx` con el kit de partidas autorizadas para el Contrato Marco y Contrata asignados |
| **Seleccionar archivo** | Input File Uploader | Adjuntar el Excel completado. Límite: **50 MB**. Extensiones: `.xlsx`, `.xls` |
| **2) Procesar Partidas** | Botón de acción | Valida partidas contra catálogo del contrato, calcula subtotales por baremo y puebla la grilla |
| **3) Crear PO** | Botón primario | Persiste la PO, transiciona Itemplan a `EN APROBACIÓN` |
| **Grilla Procesada** | DataTable | Columnas: CODIGO, DESCRIPCION, TIPO, COSTO, BAREMO, CANTIDAD INGRESADA, TOTAL, SITUACION |
| **Footer TOTAL** | Indicador | `TOTAL: S/ {monto_acumulado}` (inicialmente `0.00`) |

### Paso 4 — Llenado del Excel (Hoja ValeDatos)

| Columna Excel | Editable | Descripción |
| :--- | :---: | :--- |
| CODIGO | No | Código canónico de la partida |
| PARTIDA | No | Descripción de la actividad u servicio |
| CONTRATO / CONTRATA | No | Empresa Colaboradora y contrato marco |
| COSTO | No | Costo base unitario pactado en contrato |
| BAREMO | No | Factor multiplicador de la partida |
| **CANTIDAD INGRESADA** | **Sí** | Cantidad requerida de la partida para la obra |

---

## 3. Reglas de Negocio Críticas

| Código | Nombre | Condición Funcional |
| :--- | :--- | :--- |
| `RN-MAS-001` | Premisa de Estado | Solo se permite cotizar si el Itemplan está en estado `REGISTRADO` |
| `RN-MAS-018` | Unicidad de PO Activa | Una obra solo puede tener **una PO de MO activa**. Si ya existe PO no cancelada → bloqueo. Si PO previa = `Cancelado` → nueva PO permitida |
| `RN-MAS-019` | Validación y Baremo | Partidas deben pertenecer al catálogo del contrato. `Total Fila = Costo × Baremo × Cantidad` |
| `RN-MAS-020` | Transición Itemplan Bolsa (idempotente) | Si la obra es hijo de un Itemplan Bolsa en `REGISTRADO`, el bolsa transiciona a `EN APROBACIÓN` **solo por el primer hijo** |
| `RN-GLO-002` | Control RBAC | Solo `ROLE_EECC` asignada contractualmente a la obra puede cotizar |

---

## 4. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 EECC accede a Consulta +Despliegues"]) --> Filter["Aplica filtros opcionales y presiona Consultar"]
    Filter --> Grid["Visualiza grilla con obras en Estado Plan: REGISTRADO"]
    Grid --> Detail["Hace clic en Detalle (lupa) de la obra"]
    Detail --> Station["Sistema muestra vista DETALLE ITEMPLAN con única estación MOVIL"]
    Station --> SelectMO["Hace clic en MO_MOVIL"]
    SelectMO --> RegistroPO["Sistema abre REGISTRO PO / ITEMPLAN - Estación MOVIL"]
    RegistroPO --> CheckPO{"¿Ya existe PO activa (no cancelada)?"}
    CheckPO -- "Sí" --> BlockPO["Bloqueo MSG-MAS-021: PO activa preexistente"]
    CheckPO -- "No" --> ExportPartidas["Paso 1: Descarga partidas.xlsx del kit autorizado"]
    ExportPartidas --> FillXLS["Llena columna CANTIDAD INGRESADA en Excel"]
    FillXLS --> UploadXLS["Sube archivo y presiona Paso 2: Procesar Partidas"]
    UploadXLS --> ValidatePartidas{"¿Partidas pertenecen al catálogo del contrato?"}
    ValidatePartidas -- "No" --> ShowPartidasError["MSG-MAS-022: partidas inválidas"]
    ShowPartidasError --> FillXLS
    ValidatePartidas -- "Sí" --> ShowGrid["Grilla procesada con subtotales y TOTAL: S/"]
    ShowGrid --> ConfirmPO["Muestra MSG-MAS-CNF-002 y presiona Paso 3: Crear PO"]
    ConfirmPO --> CreatePO["Sistema persiste PO de Mano de Obra"]
    CreatePO --> TransitionItemplan["Itemplan transiciona: REGISTRADO → EN APROBACIÓN"]
    TransitionItemplan --> CheckBolsa{"¿Itemplan hijo de bolsa en REGISTRADO?"}
    CheckBolsa -- "Sí (primer hijo)" --> TransitionBolsa["Itemplan Bolsa → EN APROBACIÓN (MSG-MAS-023)"]
    CheckBolsa -- "No / Hijo posterior" --> SkipBolsa["Sin cambio en Itemplan Bolsa (idempotencia)"]
    TransitionBolsa --> Success["MSG-MAS-SUC-002: PO generada exitosamente"]
    SkipBolsa --> Success
    Success --> End(["🔴 Obra disponible para validación del Gestor Integratel"])
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-MAS-008 @smoke @happy_path
Escenario: Cotización exitosa con cálculo por baremo
  Dado que el usuario ROLE_EECC accede al "REGISTRO PO / ITEMPLAN" de la estación MOVIL
  Y el Itemplan está en estado "REGISTRADO" sin PO activa
  Cuando descarga partidas.xlsx, ingresa cantidades válidas y procesa el archivo
  Y presiona "3) Crear PO"
  Entonces el sistema persiste la PO y transiciona el Itemplan a "EN APROBACIÓN"
  Y emite MSG-MAS-SUC-002

@HU-MAS-008 @bolsa
Escenario: Transición automática del Itemplan Bolsa al cotizar el primer hijo
  Dado un Itemplan hijo vinculado a un Itemplan Bolsa en estado "REGISTRADO"
  Cuando la EECC registra exitosamente la PO del primer hijo
  Entonces el Itemplan Bolsa transiciona a "EN APROBACIÓN" con MSG-MAS-023

@HU-MAS-008 @idempotencia
Escenario: El segundo hijo no vuelve a promover el Itemplan Bolsa
  Dado que el Itemplan Bolsa ya está en "EN APROBACIÓN"
  Cuando se registra la PO de un segundo hijo
  Entonces el sistema crea la PO del hijo sin alterar el estado del Itemplan Bolsa

@HU-MAS-008 @negative
Escenario: Bloqueo por PO activa preexistente
  Dado que el Itemplan ya tiene una PO activa
  Cuando la EECC intenta crear una nueva PO
  Entonces el sistema bloquea con MSG-MAS-021
```

---

## 6. Mensajería del Sistema

- `MSG-MAS-SUC-002`: "Se ha generado exitosamente la PO {codigo_po} para el Itemplan {itemplan}. La obra pasa al estado EN APROBACIÓN."
- `MSG-MAS-CNF-002`: "¿Está seguro de generar la PO de Mano de Obra para el Itemplan {itemplan} por un monto total de S/ {monto_total}?"
- `MSG-MAS-023`: "PO creada exitosamente. El Itemplan Bolsa asociado ha transicionado al estado EN APROBACIÓN."
- `MSG-MAS-021`: "El Itemplan ya cuenta con una PO de Mano de Obra activa. No se permite registrar más de una PO activa por obra."
- `MSG-MAS-022`: "El archivo no contiene partidas válidas asociadas al contrato marco y contrata del Itemplan."
