---
id: HU-MAS-010-funcional
title: Especificación Funcional -- Atención Masiva de Solicitudes de Orden de Compra por GETEC
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-009
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-003
  - RN-MAS-023
  - RN-MAS-024
status: Ready_for_Development
priority: High
---

# HU-MAS-010 -- Especificación Funcional
## Atención Masiva de Solicitudes de Orden de Compra por GETEC

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica (`ROLE_GETEC`) con perfil de Plan Estratégico y Control (`planestrategia_controlador`).
* **Quiero:** Exportar la planilla de solicitudes de Orden de Compra pendientes, cargar de forma masiva el archivo Excel completado con las Cestas y Órdenes de Compra generadas en SAP ERP, pre-visualizar el análisis de consistencia de costos y confirmar la asignación masiva de compras.
* **Para:** Sincronizar de forma rápida los datos de compra autorizados por finanzas, garantizar que no existan discrepancias económicas ni órdenes duplicadas, avanzar los Itemplans al estado `EN OBRA` y facultar a las Empresas Colaboradoras para dar inicio inmediato a la ejecución en campo.

---

## 2. Justificación y Necesidad de Negocio

En el modelo operativo de despliegue móvil, las solicitudes de Orden de Compra originadas por la aprobación de cotizaciones (`HU-MAS-009`) son gestionadas en bloque por el equipo de Gestión Económica (GETEC) directamente en el sistema contable corporativo SAP ERP.

La presente especificación provee una consola de sincronización masiva que aporta:
1. **Productividad Operativa:** Capacidad para atender cientos de solicitudes en una única carga de archivo Excel sin requerir digitación manual individual.
2. **Control Financiero Automatizado:** Validación de tolerancia monetaria estricta ($\le 1.00$ PEN) en moneda nacional para descartar desalineaciones contables, contemplando exención automática en moneda extranjera (USD) por diferencias de tipo de cambio.
3. **Garantía de Unicidad y Prevención de Colisiones:** Bloqueo preventivo si un número de Orden de Compra ya se encuentra asociado a otra obra en el sistema.
4. **Activación Transaccional de Obras:** Transición automática e inmediata del estado `PDT. OC` a `EN OBRA`, desbloqueando las actividades físicas de las contratas en campo.

---

## 3. Matriz de Controles y Comportamiento de Pantalla

### 3.1 Consola Principal: `ACTUALIZACION MASIVA DE CREACION OC`

| Control / Elemento | Tipo de Control | Obligatorio | Comportamiento en Interfaz |
| :--- | :--- | :---: | :--- |
| **Instrucción Operativa** | Texto guía destacado | No | Instrucciones para la descarga de plantilla y llenado de columnas mandatorias. |
| **Botón 1) Exportar Formato** | Botón de acción secundaria | Sí | Genera y descarga el archivo `solicitud_oc.xlsx` con las solicitudes actualmente en estado `PENDIENTE`. |
| **Selector de Archivo** | Control de carga (Upload) | Sí | Permite seleccionar el archivo Excel (`.xlsx`, `.xls`) completado. Tamaño máximo: **50 MB**. |
| **Botón 2) Procesar Obras** | Botón de acción primaria | Sí | Lee el archivo, evalúa las reglas fila por fila y puebla la grilla de pre-visualización. |
| **Botón 3) Asignar OC** | Botón de confirmación (Submit) | Sí | Se activa únicamente cuando existen filas válidas (`OK`). Dispara el modal de confirmación y la asignación final. |
| **Grilla de Pre-visualización** | Tabla interactiva | No | Presenta el consolidado procesado con columnas: Cód. Solicitud, Cesta, Orden de Compra, Costo SAP y Observación. |
| **Buscador y Paginador** | Controles de grilla | No | Paginación estándar de 15 filas y filtrado rápido por texto. |

### 3.2 Estructura del Archivo de Carga (`solicitud_oc.xlsx`)

| Columna | Formato Esperado | Obligatorio | Validación Funcional |
| :--- | :--- | :---: | :--- |
| **`CODIGO SOLICITUD`** | Texto alfanumérico | Sí | Debe existir en el sistema y encontrarse estrictamente en estado `PENDIENTE`. |
| **`CESTA`** | Texto alfanumérico | Sí | Código de cesta presupuestaria generada en SAP. No puede ser vacío. |
| **`ORDEN DE COMPRA`** | Texto alfanumérico | Sí | Número correlativo de OC de SAP. Debe ser único en el sistema (`RN-MAS-024`). |
| **`COSTO SAP`** | Decimal monetario ($> 0$) | Sí | Monto aprobado en SAP. Sujeto a regla de tolerancia de costo (`RN-MAS-023`). |

---

## 4. Catálogo Detallado de Reglas de Negocio

### `RN-GLO-001` -- Auditoría Transaccional
Toda atención masiva registra en bitácora el identificador del usuario GETEC, timestamp UTC, dirección IP de origen, listado de solicitudes procesadas y cantidad de obras avanzadas al estado `EN OBRA`.

### `RN-GLO-002` -- Control de Acceso por Roles (RBAC)
Módulo restringido estrictamente a usuarios autenticados con rol `ROLE_GETEC` y perfil `planestrategia_controlador`.

### `RN-MAS-003` -- Datos Mandatorios para la Atención de OC
Para autorizar la atención de la solicitud y el cambio de estado de la obra a `EN OBRA`, el registro debe poseer obligatoriamente código de solicitud, cesta, orden de compra y monto SAP mayor a cero.

### `RN-MAS-023` -- Tolerancia de Costos y Exención en Moneda Extranjera
Durante el pre-procesamiento del archivo:
* **Moneda Nacional (`PEN`):** El sistema calcula la diferencia absoluta entre el costo registrado en web y el costo reportado por SAP ERP:
  $$|\text{Costo Web} - \text{Costo SAP}| \le 1.00$$
  Si la diferencia es mayor a S/ 1.00, la fila se rechaza con la observación descriptiva `MSG-MAS-030`.
* **Moneda Extranjera (`USD`):** Si la obra opera bajo contrato en Dólares, el sistema exime automáticamente la regla de tolerancia para admitir las fluctuaciones naturales del tipo de cambio contable.

### `RN-MAS-024` -- Unicidad de Orden de Compra y Control de Quiebres
Para autorizar la asignación formal de la Orden de Compra:
1. **Unicidad:** El número de Orden de Compra no debe encontrarse previamente registrado en ninguna otra obra del sistema.
2. **Estado de Solicitud:** La solicitud debe encontrarse estrictamente en estado `PENDIENTE`.
3. **Sin Quiebres Activos:** La obra no debe registrar quiebres presupuestales pendientes de resolución.
Al confirmarse, la solicitud pasa a estado `ATENDIDO` y el Itemplan pasa de `PDT. OC` a **`EN OBRA`** (`MSG-MAS-SUC-004`).

---

## 5. Flujo Operativo del Proceso

```mermaid
flowchart TD
    subgraph S1 ["1. Exportación y Llenado"]
        A(["🟢 Inicio: Solicitudes Pendientes"]) --> B["Usuario GETEC pulsa: 1) Exportar Formato"]
        B --> C["Descarga de archivo Excel: solicitud_oc.xlsx"]
        C --> D["Operador gestiona compras en SAP ERP y completa Cesta, OC y Costo SAP"]
    end

    subgraph S2 ["2. Carga y Pre-procesamiento"]
        D --> E["Seleccionar archivo y pulsar: 2) Procesar Obras"]
        E --> F["Validar Fila por Fila"]
        F --> G{"¿Solicitud existe y está PENDIENTE?"}
        G -->|No| H["Marcar Fila: Error de Solicitud"]
        G -->|Sí| I{"¿Orden de Compra es Única?"}
        I -->|No: Ya Asignada| J["Marcar Fila: MSG-MAS-031"]
        I -->|Sí| K{"¿Cumple Tolerancia de Costo?"}
        K -->|No: PEN dif > 1.00| L["Marcar Fila: MSG-MAS-030"]
        K -->|Sí: Conforme o USD| M["Marcar Fila: OBSERVACIÓN OK"]
    end

    subgraph S3 ["3. Confirmación y Transición"]
        M --> N["Renderizar Grilla de Pre-visualización"]
        N --> O{"¿Existen Filas Válidas?"}
        O -->|No| P["Bloquear Botón Asignar OC"]
        O -->|Sí| Q["Usuario pulsa: 3) Asignar OC"]
        Q --> R["Confirmar en Modal: MSG-MAS-CNF-004"]
        R --> S["Actualizar Solicitud a: ATENDIDO"]
        S --> T["Asignar OC, Cesta y Monto SAP a la Obra"]
        T --> U["Transicionar Itemplan a: EN OBRA"]
        U --> V["Emitir Mensaje de Éxito: MSG-MAS-SUC-004"]
        V --> W(["🟢 Fin: Obras Habilitadas para Ejecución"])
    end
```

---

## 6. Prototipo y Especificación de Interfaz To-Be

### 6.1 Barra Superior de Acciones
* Botón destacado `1) Exportar Formato` (Estilo azul slate).
* Input File con drag-and-drop y selector contextual.
* Botón de procesamiento `2) Procesar Obras` (Púrpura corporativo con spinner de carga).
* Botón de finalización `3) Asignar OC` (Verde esmeralda, deshabilitado hasta procesar filas válidas).

### 6.2 Grilla de Pre-visualización de Resultados
* Filas con estado visual condicional:
  * Fila conforme (`OK`): Fondo blanco, badge verde de aprobación.
  * Fila con observación / error: Fondo ligeramente rojizo, texto explicativo del motivo de rechazo en la columna `OBSERVACION`.
* Resumen en cabecera: Total procesadas, cantidad aptas y cantidad observadas.

---

## 7. Escenarios de Negocio y Casos de Excepción

### 7.1 Escenario Óptimo: Carga Masiva Exitosa
El operador de GETEC descarga la plantilla con 30 solicitudes pendientes. Gestiona las OCs en SAP, carga el archivo y pulsa `Procesar Obras`. Las 30 filas se validan conformes (`OK`). Al presionar `Asignar OC` y confirmar, el sistema atiende las 30 solicitudes y transiciona las 30 obras al estado `EN OBRA`.

### 7.2 Escenario de Tolerancia Excedida en Moneda Nacional
Una solicitud cotizada en la web por S/ 2,000.00 se carga con un Costo SAP de S/ 2,005.00. El sistema detecta una discrepancia de S/ 5.00 (mayor a la tolerancia permitida de S/ 1.00), rechaza la fila y muestra la observación `MSG-MAS-030`. Dicha obra no es asignada hasta su subsanación contable.

### 7.3 Escenario de Carga en Moneda Extranjera (USD)
Una solicitud en dólares cotizada en web por USD 10,000.00 se carga con Costo SAP de USD 10,003.50. Debido a la exención por tipo de cambio contable, el sistema aprueba la fila con `OK` y permite su asignación normal.

### 7.4 Escenario de Orden de Compra Duplicada
Un archivo incluye una OC que ya fue registrada previamente en otro Itemplan. El sistema detecta la duplicidad, bloquea la fila con la alerta `MSG-MAS-031` y protege la unicidad de compras corporativas.

---

## 8. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @funcional @atencion_orden_compra
Característica: Atención Masiva de Solicitudes de Orden de Compra por GETEC

  @smoke @happy_path
  Escenario: Carga masiva exitosa de Órdenes de Compra en moneda nacional
    Dado que el usuario GETEC carga un archivo con solicitudes en estado "PENDIENTE"
    Y la solicitud "2026-06-02586" tiene costo web de S/ 2,742.14 y costo SAP de S/ 2,742.14
    Y la Orden de Compra no se encuentra registrada en ninguna otra obra
    Cuando el usuario presiona "3) Asignar OC" y confirma en el modal
    Entonces la solicitud cambia al estado "ATENDIDO"
    Y el Itemplan transiciona de "PDT. OC" a "EN OBRA"
    Y se muestra la notificación de éxito "MSG-MAS-SUC-004"

  @happy_path @moneda_extranjera
  Escenario: Carga masiva en dólares con exención de tolerancia monetaria
    Dado que una solicitud corresponde a un contrato en "USD"
    Y existe variación entre el costo web y el costo SAP por tipo de cambio
    Cuando el sistema pre-procesa el archivo
    Entonces clasifica la fila como válida con observación "OK"
    Y permite su asignación formal a "EN OBRA"

  @negative @tolerancia_excedida
  Escenario: Rechazo de fila por diferencia de costos mayor a 1.00 PEN
    Dado que una solicitud en moneda "PEN" registra una diferencia mayor a S/ 1.00
    Cuando el operador pulsa "2) Procesar Obras"
    Entonces el sistema marca la fila con observación de inconsistencia
    Y muestra la advertencia "MSG-MAS-030" bloqueando su asignación

  @negative @oc_colision
  Escenario: Rechazo de fila por colisión de Orden de Compra ya existente
    Dado que el número de Orden de Compra ya pertenece a otra obra registrada
    Cuando el sistema valida el archivo cargado
    Entonces rechaza la fila emitiendo la alerta "MSG-MAS-031"
```

---

## 9. Evidencias Visuales As-Is

### Referencia 01: Consola de Actualización Masiva de Creación OC
* **Ubicación del archivo:** `assets/01_actualizacion_masiva_creacion_oc.png`
* **Descripción funcional:** Captura del sistema actual mostrando la botonera de 3 pasos (`1) Exportar Formato`, `2) Procesar Obras`, `3) Asignar OC`), la instrucción en rojo y la grilla de pre-visualización con el paginador de 15 filas.

---

## 10. Dependencias y Quality Gates Funcionales

### 10.1 Dependencias del Negocio
* **Entrada:** La obra debe contar con cotización validada y solicitud de compra generada en estado `PENDIENTE` (`HU-MAS-009`).
* **Salida:** La obra queda en estado `EN OBRA` con OC asignada, habilitando a la contrata para la ejecución y liquidación de partidas (`HU-MAS-011`).

### 10.2 Quality Gates de Aceptación Funcional
* [x] Verificación de la regla de tolerancia monetaria estricta para PEN y exención para USD.
* [x] Aprobación del Product Owner sobre el comportamiento del flujo masivo de 3 pasos.
