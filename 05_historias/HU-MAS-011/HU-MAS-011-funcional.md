---
id: HU-MAS-011-funcional
title: Especificación Funcional -- Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-010
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-025
  - RN-MAS-026
status: Ready_for_Development
priority: High
---

# HU-MAS-011 -- Especificación Funcional
## Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora / Contratista (`ROLE_EECC`) asignada a una obra de Más Despliegue en estado `EN OBRA`.
* **Quiero:** Ingresar a la consola de liquidación de obra, conciliar las partidas realmente ejecutadas ajustando cantidades o incorporando actividades autorizadas del catálogo, y adjuntar el archivo contenedor de evidencias fotográficas y técnicas.
* **Para:** Declarar formalmente el monto final de la ejecución física, registrar el 100% de avance físico de la obra, detectar discrepancias de costo para tramitar la adenda de Edición de OC si corresponde, y transicionar el Itemplan al estado `PRE-LIQUIDADO` para la auditoría del Gestor Integratel.

---

## 2. Justificación y Necesidad de Negocio

La fase de liquidación de obra constituye el cierre operativo de los trabajos en campo realizados por las empresas contratistas.
El proceso exige el cumplimiento simultáneo de dos requisitos de negocio:
1. **Liquidación Económica de Mano de Obra:** Ajuste de cantidades finales contra el baremo contractual pactado, impidiendo liquidaciones en cero o cantidades nulas.
2. **Respaldo Documental y Probatorio:** Carga mandatoria del informe fotográfico, protocolos de prueba y planillas de certificación en formatos admitidos y tamaño controlado (máx. 10 MB).
3. **Control Automático de Discrepancias:** Detección en tiempo real de variaciones respecto a la Orden de Compra inicial, preparando la información para la adenda de Edición de OC (`HL-118`).
4. **Gobierno de la Transición de Estado:** Aseguramiento de que el Itemplan avance a `PRE-LIQUIDADO` únicamente cuando ambas condiciones se han satisfecho.

---

## 3. Matriz de Controles y Comportamiento de Pantalla

### 3.1 Modal Principal: `LIQUIDACION DE OBRA`

| Elemento | Tipo de Control | Comportamiento en Interfaz |
| :--- | :--- | :--- |
| **Tarjeta de Estación** | Panel informativo | Muestra el nombre de la estación técnica (`MOVIL` o la configurada). |
| **Microtexto de Evidencia** | Etiqueta de estado | Muestra `FALTA EVIDENCIA` en rojo mientras no se suba el archivo; cambia a `EVIDENCIA CARGADA` en verde tras completar la carga. |
| **Badge de Avance** | Indicador porcentual | Inicia en `0%` y pasa automáticamente a `100%` al confirmar la evidencia. |
| **Botón PO** | Botón de acción | Abre la consola de ajuste de partidas de la Orden de Compra de Mano de Obra. |
| **Botón Eviden.** | Botón de acción | Abre el modal de carga de archivos de evidencias técnicas. |

### 3.2 Consola de Ajuste de Partidas: `EDITAR PO`

| Control / Tabla | Tipo | Comportamiento y Validación |
| :--- | :--- | :--- |
| **Buscador de Catálogo** | Input de texto | Permite filtrar actividades del contrato por código o descripción. |
| **Tabla Superior de Catálogo** | Tabla interactiva | Permite seleccionar nuevas actividades ejecutadas y agregarlas a la PO mediante el botón `Agregar`. |
| **Tabla Inferior `PTRs Asociadas`** | Tabla con inputs | Muestra las partidas cotizadas. La columna `CANTIDAD FINAL` es un input editable. |
| **Recálculo en Vivo** | Cálculo automático | Recalcula en tiempo real $\text{Total Fila} = \text{Precio} \times \text{Baremo} \times \text{Cantidad Final}$. |
| **Botón `Liquidar PO`** | Botón de acción primaria | Valida que el costo final sea mayor a cero y solicita confirmación mediante `MSG-MAS-CNF-005`. |

### 3.3 Modal `CARGAR EVIDENCIA`

| Control | Tipo | Comportamiento y Validación |
| :--- | :--- | :--- |
| **Selector de Archivo** | Control File Upload | Admite `.zip, .pdf, .doc, .docx, .xlsx, .xls, .ppt, .pptx`. Límite: **10 MB**. |
| **Botón `Guardar`** | Botón de confirmación | Valida formato y tamaño, y abre el diálogo modal `MSG-MAS-CNF-006`. |

---

## 4. Catálogo Detallado de Reglas de Negocio

### `RN-GLO-001` -- Auditoría Transaccional
Registro mandatorio de contratista (`ROLE_EECC`), fecha/hora UTC, IP, partidas ajustadas, hash del archivo cargado y cambio de estado a `PRE-LIQUIDADO`.

### `RN-GLO-002` -- Control de Acceso por Roles (RBAC)
Acceso reservado a la Empresa Colaboradora adjudicataria de la obra con rol `ROLE_EECC`.

### `RN-MAS-004` -- Condición Concurrente de Transición a Pre-Liquidado
El Itemplan solo transiciona al estado `PRE-LIQUIDADO` si se han completado satisfactoriamente tanto la liquidación de la PO de Mano de Obra como la carga del archivo de evidencias.

### `RN-MAS-006` -- Detección de Discrepancia Financiera para Edición de OC
Si el costo final liquidado difiere del monto inicial de la Orden de Compra, el sistema activa la marca interna de discrepancia para requerir formalmente la adenda de Edición de OC durante la validación del gestor.

### `RN-MAS-025` -- Liquidación de PO de Mano de Obra y Costo Positivo
El total final de la PO debe ser estrictamente mayor a cero ($\text{Costo Final MO} > 0.00$). No se permiten cantidades finales vacías ni valores numéricos negativos (`MSG-MAS-032`).

### `RN-MAS-026` -- Requisitos de Archivo de Evidencias y Avance al 100%
El archivo de evidencia fotográfica debe cumplir con los formatos autorizados y no superar los 10 MB. Su confirmación fija el avance físico de la obra en 100%. En obras OPEX, exige que todas las órdenes de compra de equipo estén aprobadas previamente (`MSG-MAS-033`, `MSG-MAS-034`).

---

## 5. Flujo Operativo de Liquidación

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso a Liquidación"]
        A(["🟢 Inicio: Obra en EN OBRA"]) --> B["Contrata accede a Consulta +Despliegues"]
        B --> C["Hacer clic en icono: Liquidación de Obra"]
        C --> D["Desplegar Modal: LIQUIDACION DE OBRA"]
    end

    subgraph S2 ["2. Liquidación de PO de Mano de Obra"]
        D --> E["Pulsar botón: PO"]
        E --> F["Consola EDITAR PO: Ajustar Cantidades Finales"]
        F --> G{"¿Desea agregar partidas extras?"}
        G -->|Sí| H["Seleccionar de catálogo y agregar"]
        G -->|No| I["Recalcular Costo Total con Baremo"]
        H --> I
        I --> J{"¿Costo Final MO > 0.00?"}
        J -->|No| K["Bloquear con MSG-MAS-032"]
        J -->|Sí| L["Pulsar Liquidar PO y confirmar"]
        L --> M["Guardar ajuste de PO y registrar discrepancia"]
    end

    subgraph S3 ["3. Carga de Evidencias"]
        D --> N["Pulsar botón: Eviden."]
        N --> O["Modal CARGAR EVIDENCIA: Adjuntar archivo"]
        O --> P{"¿Formato permitido y tamaño <= 10 MB?"}
        P -->|No| Q["Rechazar con MSG-MAS-033"]
        P -->|Sí| R["Pulsar Guardar y confirmar en modal"]
        R --> S["Almacenar archivo y fijar Avance al 100%"]
    end

    subgraph S4 ["4. Cierre y Transición"]
        M --> T{"¿PO liquidada y Evidencia cargada?"}
        S --> T
        T -->|No: Falta una fase| U["Mantener estado EN OBRA con avance parcial"]
        T -->|Sí: Ambas Fases Completas| V["Transicionar Itemplan a: PRE-LIQUIDADO"]
        V --> W["Emitir Notificación: MSG-MAS-SUC-005"]
        W --> X(["🟢 Fin: Obra lista para Validación"])
    end
```

---

## 6. Prototipo y Especificación de Interfaz To-Be

### 6.1 Modal de Liquidación de Obra
* Tarjeta informativa con datos del Itemplan, estación técnica y contratista.
* Indicadores visuales de estado por fase:
  * Check verde al completar la liquidación de la PO.
  * Check verde al subir satisfactoriamente la evidencia.
* Avance porcentual con barra de progreso que alcanza el 100% al finalizar.

### 6.2 Consola de Edición de Partidas (PO MO)
* Buscador integrado de partidas con autocompletado reactivo.
* Inputs numéricos optimizados con incremento decimal.
* Totalizador sticky en pie de página mostrando: Total Inicial OC, Total Final Liquidado y Diferencia Monetaria.

---

## 7. Escenarios de Negocio y Casos de Excepción

### 7.1 Escenario Óptimo: Liquidación sin Variación de Costo
La contrata ejecuta exactamente las partidas cotizadas. Ajusta cantidades manteniendo el total de S/ 2,742.14. Adjunta el archivo `26-1920000015-1.zip` de 5 MB. El sistema guarda la PO, sube las evidencias, fija el avance al 100% y transiciona la obra a `PRE-LIQUIDADO` sin requerir futura edición de OC.

### 7.2 Escenario con Incremento de Partidas (Discrepancia)
Durante la obra se requirió metrado adicional de canalización. La contrata agrega la partida desde el catálogo elevando el total a S/ 3,120.50. El sistema liquida la PO, registra la marca de discrepancia de OC y al subir las evidencias pasa la obra a `PRE-LIQUIDADO`, quedando lista para que el gestor genere la solicitud de Edición de OC.

### 7.3 Caso de Excepción: Archivo no Permitido o Sobredimensionado
La contrata intenta subir un video explicativo de 45 MB en formato `.mp4`. El sistema rechaza el archivo en el navegador y en el backend, indicando que solo se admiten documentos o carpetas comprimidas de hasta 10 MB (`MSG-MAS-033`).

---

## 8. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @funcional @liquidacion_obras
Característica: Liquidación de Obra, Ajuste de Partidas PO MO y Carga de Evidencias

  @smoke @happy_path
  Escenario: Cierre exitoso de liquidación de obra pasando a PRE-LIQUIDADO
    Dado que la contrata accede a una obra en estado "EN OBRA"
    Cuando concilia la PO de Mano de Obra con costo positivo mayor a cero
    Y adjunta el archivo ZIP de evidencias fotográficas de 8 MB
    Entonces el avance de la obra se registra al 100%
    Y el estado del Itemplan transiciona automáticamente a "PRE-LIQUIDADO"
    Y se emite la confirmación de éxito "MSG-MAS-SUC-005"

  @happy_path @discrepancia_detectada
  Escenario: Identificación de discrepancia de montos para trámite de Edición de OC
    Dado que el monto inicial de la OC fue de S/ 2,742.14
    Cuando la contrata declara partidas ejecutadas por S/ 3,120.50
    Entonces el sistema registra la marca de discrepancia de compra
    Y programa la obra para bifurcación con solicitud de Edición de OC

  @negative @costo_invalido
  Escenario: Rechazo de liquidación con costo final igual a cero
    Dado que la contrata ingresa cantidades en cero en todas las partidas
    Cuando presiona "Liquidar PO"
    Entonces el sistema bloquea el guardado emitiendo "MSG-MAS-032"

  @negative @evidencia_pesada
  Escenario: Rechazo de archivo de evidencias que supera el límite de 10 MB
    Dado que el contratista selecciona un archivo de 15 MB
    Cuando pulsa "Guardar"
    Entonces el sistema detiene la subida con la advertencia "MSG-MAS-033"
```

---

## 9. Evidencias Visuales As-Is

### Referencias del Proceso de Liquidación
* `assets/01_acceso_liquidacion_obra_bandeja.png`: Icono de liquidación en grilla.
* `assets/02_modal_liquidacion_seleccion_po.png`: Modal con botones `Eviden.` y `PO`.
* `assets/03_edicion_partidas_po_mo.png`: Consola de ajuste de partidas y catálogo.
* `assets/05_modal_carga_evidencias.png`: Ventana de carga de evidencias documentales.
* `assets/07_transicion_estado_pre_liquidado.png`: Obra transicionada a `Pre Liquidado`.

---

## 10. Dependencias y Quality Gates Funcionales

### 10.1 Dependencias del Negocio
* **Entrada:** La obra debe encontrarse en estado `EN OBRA` con Orden de Compra asignada (`HU-MAS-010` o `HU-MAS-009`).
* **Salida:** La obra queda disponible en la `Bandeja Validación` para revisión y dictamen por el Gestor Integratel (`HU-MAS-012`).

### 10.2 Quality Gates de Aceptación Funcional
* [x] Aprobación del Product Owner sobre las reglas de baremo y discrepancia de montos.
* [x] Verificación de la política de tamaño y tipos MIME permitidos para evidencias fotográficas.
