---
id: "HU-FIJ-220"
title: "Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación"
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
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / Computed / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Virtual Threads / JPA)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2)"
last_updated: "2026-12-02"
---

# HU-FIJ-220 — Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-220` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETSOLICITUDVR` |
| **Ruta del Flujo** | [gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md) |
| **Historia Precedente** | `HU-FIJ-219` (Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico) |
| **Historia Consecuente** | `HU-FIJ-221` (Validación de Exceso Presupuestal, Carga de Evidencias en S3 y Envío Transaccional) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Media |

### Narrativa de la Historia de Usuario
**COMO** Ingeniero Residente o Gestor de Materiales de la Empresa Colaboradora (EECC),  
**QUIERO** visualizar la grilla de materiales aprobados de la orden de trabajo seleccionada, incorporar nuevos materiales autorizados desde el modal emergente "KIT MATERIAL" haciendo clic en el botón "nuevo material", configurar las operaciones de movimiento en la columna TIPO (Seleccionar, Adicionar, Devolucion, Modificar) digitando las cantidades físicas correspondientes, y visualizar en tiempo real el recálculo reactivo de la cantidad sobrante y del monto total de variación acumulado ("total: [importe]"),  
**PARA** dimensionar con exactitud física y financiera los metrados requeridos para la ejecución de la obra, garantizando que los saldos y excedentes se sincronicen de forma transparente antes de iniciar la evaluación presupuestal o el envío final de la solicitud.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Despliegue de la tabla interactiva `tblMaterialesObra` con cabecera oficial azul marino (`#004f71`) estructurada en 8 columnas oficiales: `NRO.`, `CÓDIGO`, `MATERIAL`, `COSTO MATERIAL`, `CANTIDAD PARA OBRA`, `CANTIDAD SOBRANTE`, `TIPO` y `CANTIDAD`.
  - Botón superior izquierdo `"nuevo material"` para la apertura de la ventana modal emergente `mdlKitMaterial`.
  - Modal `mdlKitMaterial` con título en magenta cursiva `"KIT MATERIAL"` y grilla de 4 columnas: `NRO.`, `CÓDIGO`, `MATERIAL` y `SELECCIONAR` (con checkbox interactivo).
  - Inserción de materiales de kit en la grilla principal con `CANTIDAD PARA OBRA = 0.00` y emisión del mensaje oficial `MSG-FIJ-646` (`"Se ingreso material para la solicitud"`).
  - Selector desplegable en columna `TIPO` con 4 opciones oficiales: `"Seleccionar"` (default), `"Adicionar"`, `"Devolucion"` y `"Modificar"`.
  - Input numérico editable en columna `CANTIDAD` habilitado únicamente cuando `TIPO` es distinto de `"Seleccionar"`.
  - Algoritmo reactivo de cálculo determinístico (`RN-FIJ-VR-CALC`):
    - `Seleccionar`: `SOBRANTE = OBRA`
    - `Adicionar`: `SOBRANTE = OBRA + CANTIDAD` (`CANTIDAD > 0`)
    - `Devolucion`: `SOBRANTE = OBRA - CANTIDAD` (`0 < CANTIDAD <= OBRA`, saldo negativo prohibido)
    - `Modificar`: `SOBRANTE = CANTIDAD` (`CANTIDAD >= 0`)
  - Indicador dinámico de cabecera en texto magenta `"total: [importe]"` que acumula reactivamente el importe monetario de las variaciones positivas adicionadas.
  - Validación de impedimento de saldo negativo en devoluciones: borde rojo de error reactivo y mensaje `MSG-FIJ-643`.
  - Botón centrado al pie `"Aceptar"` que valida la configuración de al menos un movimiento (`MSG-FIJ-645`) y transiciona hacia `HU-FIJ-221`.
- **Fuera del Alcance:**
  - Consulta del ItemPlan y selección de la orden de trabajo PTR (gestionada en `HU-FIJ-219`).
  - Validación de bolsas presupuestales y subida de archivos Excel de justificación en AWS S3 (gestionadas en `HU-FIJ-221`).
  - Aprobación o rechazo de la solicitud en la bandeja de gestión de VR (gestionada en `HU-FIJ-215` / `HU-FIJ-216`).

### Flujo Operativo Funcional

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

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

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

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Precios | Los códigos de material SAP, denominaciones y costos unitarios son estrictamente inmutables durante toda la interacción en la grilla. |
| `RN-GLO-002` | Segregación SoD | La configuración de movimientos y tipeo de cantidades en la grilla es potestad exclusiva de la Empresa Colaboradora (`EECC`). |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Los materiales base desplegados corresponden forzosamente a una orden en estado `"Aprobado"` con Vale de Reserva válido de 7 dígitos. |
| `RN-FIJ-058` | Validación de Catálogo y Kit de Materiales | El modal `"KIT MATERIAL"` lista exclusivamente los materiales homologados y autorizados para la tipología técnica y estación de la obra en curso. |
| `RN-FIJ-VR-CALC` | Reglas de Cálculo Determinístico de Sobrante | Fórmulas determinísticas por fila: (1) `Seleccionar`: `SOBRANTE = OBRA` · (2) `Adicionar`: `SOBRANTE = OBRA + CANTIDAD` (`CANTIDAD > 0`) · (3) `Devolucion`: `SOBRANTE = OBRA - CANTIDAD` (`0 < CANTIDAD <= OBRA`, saldo negativo prohibido) · (4) `Modificar`: `SOBRANTE = CANTIDAD` (`CANTIDAD >= 0`). |

### 3.2 Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-646` | Confirmación | **`"Se ingreso material para la solicitud"`** | Notificación emitida al confirmar la incorporación de materiales desde el modal `KIT MATERIAL`. |
| `MSG-FIJ-643` | Error / Validación | **`"La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido)."`** | Desplegado si la cantidad a devolver supera el metrado asignado (`CANTIDAD PARA OBRA`). |
| `MSG-FIJ-644` | Advertencia | *"Debe ingresar una cantidad mayor a cero para operaciones de tipo Adicionar."* | Emitido si se selecciona `Adicionar` y se deja la cantidad en cero o vacía. |
| `MSG-FIJ-645` | Advertencia | *"Debe configurar al menos un movimiento de material (Adicionar, Devolucion o Modificar) antes de aceptar."* | Emitido al presionar el botón `"Aceptar"` si todas las filas permanecen en `"Seleccionar"`. |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contratos de API REST (OpenAPI 3.0)
- `GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales`: Recupera las partidas aprobadas base de la orden seleccionada.
- `GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}`: Recupera los códigos SAP homologados para el modal de kit de materiales (`RN-FIJ-058`).
- `POST /api/v1/fija/gestion-vr/solicitudes/validar-materiales`: Pre-valida en backend la consistencia matemática de los movimientos antes de la transición a `HU-FIJ-221`.

### 4.2 Modelo de Datos Relacional (PostgreSQL 16)
El modelo de datos se estructura en el esquema `fija_gestion_vr`:
- `po_material`: Partidas base de la orden de trabajo con metrados aprobados.
- `catalogo_kit_material`: Catálogo oficial de materiales autorizados por subproyecto.
- `solicitud_vale_reserva_detalle`: Detalle de movimientos de la solicitud de VR configurados por la contrata.

### 4.3 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Operador EECC (Navegador)
    participant Angular as SPA Angular 18+ (Signals)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Amazon Aurora PostgreSQL

    Note over Contrata, Aurora: 1. Carga de Materiales Base
    Contrata->>Angular: Selecciona PTR aprobada
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales
    APIGW->>Backend: Validar JWT + Delegar
    Backend->>Aurora: Consulta partidas po_material
    Aurora-->>Backend: Registros de partidas base
    Backend-->>Angular: 200 OK con materiales (8 columnas)
    Angular-->>Contrata: Renderiza tblMaterialesObra (Cabecera #004f71)

    Note over Contrata, Aurora: 2. Modal Kit Material
    Contrata->>Angular: Clic en botón "nuevo material"
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}
    APIGW->>Backend: Consultar kit homologado
    Backend->>Aurora: SELECT catalogo_kit_material
    Aurora-->>Backend: Lista homologada
    Backend-->>Angular: 200 OK (KitMaterialResponse)
    Angular-->>Contrata: Despliega modal "KIT MATERIAL"
    Contrata->>Angular: Marca ítems y confirma
    Angular-->>Contrata: Emite MSG-FIJ-646 ("Se ingreso material...")
    Angular->>Angular: Inyecta partidas en grilla con CANTIDAD OBRA = 0.00

    Note over Contrata, Aurora: 3. Configuración y Cálculo Reactivo
    Contrata->>Angular: Configura TIPO y CANTIDAD
    alt Devolución > Obra
        Angular-->>Contrata: 🔴 Borde rojo + MSG-FIJ-643 (Saldo negativo no permitido)
    else Válido
        Angular->>Angular: Recalcula CANTIDAD SOBRANTE e indicador "total: 719.36"
    end

    Note over Contrata, Aurora: 4. Aceptación y Pre-validación
    Contrata->>Angular: Clic en botón "Aceptar"
    Angular->>APIGW: POST /api/v1/fija/gestion-vr/solicitudes/validar-materiales
    Backend-->>Angular: 200 OK (Validación Exitosa)
    Angular-->>Contrata: Habilita transición a HU-FIJ-221
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad y Dependencias
- **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`).
- **Flujo Madre:** `FL-FIJ-RT-GETSOLICITUDVR` ([gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md)).
- **Permiso de Sistema:** Permiso de Base de Datos ID `125` (`getSolicitudVR`).
- **Predecesora:** `HU-FIJ-219` (Consulta de ItemPlan y Autocompletado Logístico).
- **Sucesora:** `HU-FIJ-221` (Validación de Exceso Presupuestal y Envío de Solicitud VR).

### 5.2 Galería de Evidencias Visuales Locales

#### Modal "KIT MATERIAL"
![Modal KIT MATERIAL](assets/Boton%20nuevo%20material.png)
*Figura 1: Ventana modal emergente con 4 columnas y casillas de selección para incorporar nuevos códigos SAP autorizados.*

#### Desplegable de Tipo de Movimiento
![Opciones de Tipo de Movimiento](assets/Seleccionar%20Tipo.png)
*Figura 2: Menú desplegable interactivo en la columna `TIPO` con las opciones: Seleccionar, Adicionar, Devolución y Modificar.*

#### Cálculo Previo y Balance Reactivo
![Cálculo Previo y Balance de Materiales](assets/Calculo%20previo.png)
*Figura 3: Grilla con movimientos combinados: Fila 1 (`Adicionar`), Fila 2 (`Devolucion`) y Fila 3 (`Modificar`). En cabecera se constata el indicador dinámico `"total: 719.36"`.*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-220-funcional.md](HU-FIJ-220-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-220-funcional.html](HU-FIJ-220-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-220-tecnica.md](HU-FIJ-220-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + Angular Signals + Aurora).
- [HU-FIJ-220-tecnica.html](HU-FIJ-220-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
