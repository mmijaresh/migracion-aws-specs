---
id: "HU-FIJ-208"
title: "Especificación Funcional: Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-208 — Especificación Funcional: Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones de auditoría en la Bandeja de Aprobación OPEX,
* **Quiero:** Hacer clic en el botón inferior de la columna ACCIÓN (icono de evidencias/descarga) correspondiente a una orden de materiales seleccionada para generar y descargar inmediatamente una hoja de cálculo en formato Excel estructurada bajo la pestaña `"ValeDatos"` con exactamente 12 columnas oficiales (`ITEMPLAN`, `ESTADOPLAN`, `CODIGO PO`, `ESTADO PO`, `CODIGO MATERIAL`, `MATERIAL`, `EECC`, `CENTRO` fijado en `PR02`, `ALMACEN`, `COSTO MAT`, `CANT. INGRESADA` y `TOTAL` formulado),
* **Para:** Auditar exhaustivamente la cuantía de materiales cargados, validar la concordancia del almacén asignado por Jefatura y EECC, y verificar que los costos totales coincidan con las partidas aprobadas antes de proceder con la asignación formal del Vale de Reserva (`HU-FIJ-209`).

---

## 2. Contexto Operativo y Alcance de Negocio

La auditoría previa de materiales es un paso mandatorio en la gobernanza operativa de Planta Fija. Las obras financiadas bajo gasto operativo (OPEX) demandan que los materiales cargados en las órdenes de trabajo (PTR/PO) sean fiscalizados en códigos SAP, descripciones homologadas, precios unitarios oficiales y centros de aprovisionamiento logístico antes de comprometer el presupuesto del proyecto.

### Alcance de la Microhistoria `HU-FIJ-208`:

* **Dentro del Alcance:**
  * Disparo de la exportación al hacer clic en el botón inferior interactivo de la columna ACCIÓN (`btnDescargarMateriales`) en la grilla principal `/liquiOpex` (`HU-FIJ-207`).
  * Despliegue de un micro-spinner reactivo en el botón mientras se construye la respuesta binaria.
  * Generación y descarga automática en el navegador de la hoja de cálculo en formato Excel (`.xlsx` / `.xls`) bajo el libro o pestaña denominado obligatoriamente **`"ValeDatos"`**.
  * Consolidación exacta de las 12 columnas oficiales de detalle de materiales valorizados.
  * Fijación mandatoria de la columna `CENTRO` con el valor constante **`PR02`** (Centro logístico de red fija).
  * Asignación determinística del código de `ALMACEN` conforme al Catálogo Maestro cruzando Jefatura territorial y Contrata (EECC) asignada.
  * Cálculo formulado del importe total por ítem: $\text{TOTAL} = \text{COSTO MAT} \times \text{CANT. INGRESADA}$.
  * Manejo reactivo de errores transitorios con notificación Toast (`MSG-FIJ-608`) sin bloquear la navegación ni recargar la tabla principal.
* **Fuera del Alcance:**
  * La edición directa de cantidades o partidas en la hoja de cálculo (es un reporte de solo lectura para auditoría).
  * La asignación del Vale de Reserva o aprobación definitiva de la orden (cubierto en `HU-FIJ-209` y `HU-FIJ-210`).
  * La exportación general de la grilla de la bandeja (cubierta en los botones utilitarios de `HU-FIJ-207`).

---

## 3. Descripción del Requerimiento y Matriz de Controles UI

La interacción se rige por los estándares de diseño web institucional y nomenclatura Java/.NET (`btn`, `spn`, `tst`, `col`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `btnDescargarMateriales` | Botón Interactivo en Fila | Sí | Dispara la exportación de materiales de la orden. Evento `onClick`. | Ubicado en la celda inferior de la columna ACCIÓN. Muestra micro-spinner y despacha la petición al microservicio sin recargar la página. |
| `spnDescarga` | Micro-Spinner de Carga | No | Indicador visual de procesamiento en el botón. | Reemplaza temporalmente el ícono del botón durante la generación del archivo para evitar clics concurrentes. |
| `tstErrorDescarga` | Notificación Flotante (Toast) | No | Informa contingencias en la generación. | Despliega el mensaje oficial `MSG-FIJ-608` si la exportación no se completa, manteniendo la grilla activa. |
| `wbValeDatos` | Hoja de Cálculo Excel | Sí | Archivo descargado en el navegador del usuario. | Nombre estructurado `ValeDatos[TIMESTAMP].xlsx`. Contiene la pestaña `"ValeDatos"` con 12 columnas oficiales. |

---

## 4. Detalle de las 12 Columnas Oficiales del Reporte Excel (Pestaña "ValeDatos")

Conforme a la auditoría técnica y evidencia en producción (`Reporte Excel.png`), el archivo descargado contiene exactamente las siguientes 12 columnas normalizadas:

| N° Columna | Nombre de Cabecera | Tipo de Dato | Formato Visual | Descripción Funcional y Regla Operativa |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ITEMPLAN** | Alfanumérico | `XX-XXXXXXXXXX` | Código unívoco del expediente de obra auditado (13 caracteres, ej. `26-1351322590`). |
| **2** | **ESTADOPLAN** | Texto | Estado Vigente | Estado operativo del ItemPlan matriz al momento de consulta (ej. en evidencia AS-IS figura `En Obra`; puede variar según el ciclo: `En Aprobación`, `En Licencia`, etc.). |
| **3** | **CODIGO PO** | Alfanumérico | Código Correlativo | Código identificador de la orden de trabajo de materiales (ej. `2026-030300015`). |
| **4** | **ESTADO PO** | Texto | Estado Vigente | Estado operativo de la orden PO en su ciclo de vida (en evidencia AS-IS figura `Registrado`; para órdenes en bandeja OPEX se encuentra en `Pre-aprobado`). |
| **5** | **CODIGO MATERIAL** | Alfanumérico | Código SAP | Código de catálogo homologado del material en SAP ERP (ej. `10407900138`). |
| **6** | **MATERIAL** | Texto | Descripción Técnica | Denominación y especificación técnica oficial del material (ej. `CABLE F.OPT.MONOMODO KP 32 FIBRAS NOMCT`). |
| **7** | **EECC** | Texto | Razón Social | Empresa Colaboradora responsable asignada a la orden (ej. `TECHTRONIC`, `COBRA`). |
| **8** | **CENTRO** | Texto Fijo | **`PR02`** | **Constante Mandatoria:** Centro logístico oficial de aprovisionamiento para planta fija. Refleja invariablemente el valor `PR02`. |
| **9** | **ALMACEN** | Alfanumérico | 4 Caracteres | Código de almacén de red fija determinado determinísticamente cruzando Jefatura Zonal y EECC (ej. `BF12`). |
| **10** | **COSTO MAT** | Numérico Decimal | Moneda Soles | Precio unitario oficial vigente asignado al material en el catálogo institucional (ej. `1,76`). |
| **11** | **CANT. INGRESADA** | Numérico Entero/Decimal | Cantidad Solicitada | Unidades físicas requeridas y cargadas en la orden de trabajo (ej. `700`). |
| **12** | **TOTAL** | Numérico Calculado | Moneda Soles | Importe total valorizado del material formulado como: $\text{TOTAL} = \text{COSTO MAT} \times \text{CANT. INGRESADA}$ (ej. `1232`). |

---

## 5. Reglas de Negocio Oficiales y Validación Algorítmica

### `RN-GLO-001`: Inmutabilidad de Identificadores y Cantidades
* **Condición Lógica:** Los datos exportados en el reporte Excel (ItemPlan, PTR/PO, código SAP de material, almacén y cantidades valorizadas) son réplicas inmutables de los registros activos en la base de datos central. Queda prohibida la alteración de valores durante el proceso de extracción.
* **Tipo:** Integridad de Datos / Trazabilidad.

### `RN-GLO-002`: Autenticación y Autorización RBAC / JWT
* **Condición Lógica:** La invocación del servicio de exportación exige un token JWT válido con scope `fija:materiales:audit` asignado a perfiles TDP autorizados (Permiso DB 296).
* **Segregación SoD (`SOD-FIJ-001`):** Las Empresas Colaboradoras (contratas) tienen bloqueada la generación y descarga de este reporte interno de auditoría.
* **Tipo:** Seguridad / Segregación de Funciones.

### `RN-FIJ-001`: Validación de Itemplan y Estado Operativo
* **Condición Lógica:** La exportación procede sobre órdenes PTR/PO de materiales asociadas a obras válidas y activas en la plataforma.
* **Tipo:** Bloqueante / Consistencia.

### `RN-FIJ-025`: Trazabilidad y Auditoría Transaccional
* **Condición Lógica:** Cada evento de descarga genera una traza de auditoría en el sistema de observabilidad técnica con el identificador del gestor solicitante, código de orden y estampa temporal.
* **Tipo:** Auditoría / No Repudio.

---

## 6. Mensajería Oficial del Sistema (SSOT)

| Código Mensaje | Canal / Componente | Tipo | Texto Literal Oficial | Justificación y Acción del Sistema |
| :--- | :--- | :---: | :--- | :--- |
| `MSG-FIJ-601` | Pantalla Completa | Seguridad | *"Su sesión ha expirado, ingrese nuevamente."* | Token caducado o sesión inactiva. Redirige a la pantalla de login institucional. |
| `MSG-FIJ-608` | Notificación Toast | Error Operativo | *"Error al generar el reporte de materiales de la orden seleccionada."* | Falla de comunicación con el backend o timeout en la construcción del archivo Excel. Mantiene la grilla intacta. |

---

## 7. Flujo Operativo Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Auditoría desde la Grilla"]
        A(["🟢 Inicio: Gestor TDP visualiza grilla /liquiOpex"]) --> B["Identificar fila de orden PTR/PO a auditar"]
        B --> C["👉 Clic en Botón Inferior de ACCIÓN: btnDescargarMateriales"]
        C --> D["Activar micro-spinner reactivo en el botón"]
    end

    subgraph S2 ["2. Validación y Generación Asíncrona"]
        D --> E{"¿Sesión activa y Scope fija:materiales:audit?"}
        E -- "No / Token Caducado" --> F["🔴 MSG-FIJ-601: Sesión Expirada"]
        E -- "Sí" --> G["Backend consulta partidas, Centro PR02 y Almacén Jefatura x EECC"]
        G --> H{"¿Generación de Excel exitosa?"}
        H -- "Falla / Error Transaccional" --> I["⚠️ Notificación Toast: MSG-FIJ-608"]
        I --> J["Restaurar ícono del botón sin recargar grilla"]
    end

    subgraph S3 ["3. Entrega de Hoja de Cálculo"]
        H -- "Éxito" --> K["Retornar stream binario de archivo Excel (.xlsx)"]
        K --> L["📥 Navegador descarga archivo ValeDatos_[TIMESTAMP].xlsx"]
        L --> M["Gestor abre reporte con pestaña ValeDatos y 12 columnas"]
        M --> N["Auditar códigos SAP, metrados, Almacén y Costo Total"]
    end

    N --> O(["🔵 Fin: Auditoría Conforme para Asignación de VR (HU-FIJ-209)"])
    J --> A
    F --> P(["🔴 Fin: Acceso Interrumpido"])
```

---

## 8. Experiencia de Usuario y Prototipos TO-BE

* **Descarga Asíncrona sin Bloqueo:** La operación se procesa en segundo plano a través de Angular HttpClient con `responseType: 'blob'`, evitando la recarga de la página o el bloqueo de los filtros de la grilla principal.
* **Feedback Visual Inmediato:** Al hacer clic en `btnDescargarMateriales`, el ícono de descarga es sustituido por un micro-spinner, señalizando que la solicitud se encuentra en curso e impidiendo dobles peticiones accidentales.
* **Estructura Excel Limpia y Compatible:** El archivo generado adopta el estándar Office Open XML (`.xlsx`), estructurado con encabezados en negrita, anchos de columna ajustados automáticamente y formato de moneda en las columnas de costo.

---

## 9. Evidencias Visuales del Sistema (AS-IS vs TO-BE)

### 9.1 Evidencia de la Grilla y Botón de Descarga
![Bandeja de Aprobación OPEX](assets/Bandeja de Aprobación OPEX.png)

* **Ubicación en la Interfaz:** En la primera columna de la grilla (rotulada en el modelo TO-BE como **"ACCIÓN"**), se encuentra el botón inferior con ícono de evidencias/descarga de materiales (`btnDescargarMateriales`).

### 9.2 Evidencia del Archivo Excel Generado
![Reporte Excel](assets/Reporte Excel.png)

* **Análisis de la Hoja de Cálculo (`Reporte Excel.png`):**
  * **Nombre de Archivo y Pestaña:** El archivo se descarga bajo el libro denominado **`ValeDatos`** (ej. `ValeDatos1765519011.xls`).
  * **Estructura de Cabecera (Fila 1):** Contiene exactamente las 12 columnas: `ITEMPLAN`, `ESTADOPLAN`, `CODIGO PO`, `ESTADO PO`, `CODIGO MATERIAL`, `MATERIAL`, `EECC`, `CENTRO`, `ALMACEN`, `COSTO MAT`, `CANT. INGRESADA`, `TOTAL`.
  * **Datos de Muestra Auditados (Fila 2):**
    * `ITEMPLAN`: `26-1351322590`
    * `ESTADOPLAN`: `En Obra`
    * `CODIGO PO`: `2026-030300015`
    * `ESTADO PO`: `Registrado`
    * `CODIGO MATERIAL`: `10407900138`
    * `MATERIAL`: `CABLE F.OPT.MONOMODO KP 32 FIBRAS NOMCT`
    * `EECC`: `TECHTRONIC`
    * `CENTRO`: `PR02` (Constante oficial de red fija)
    * `ALMACEN`: `BF12` (Cruce de almacén asignado)
    * `COSTO MAT`: `1,76`
    * `CANT. INGRESADA`: `700`
    * `TOTAL`: `1232` (Verificación formulada: $1,76 \times 700 = 1232$).

---

## 10. Criterios de Aceptación BDD (INVEST / Gherkin)

```gherkin
@HU-FIJ-208 @smoke @happy_path
Escenario: Descarga exitosa del reporte de materiales en formato Excel con estructura oficial de 12 columnas
  Dado que el Gestor TDP visualiza una orden PTR en la grilla "/liquiOpex"
  Cuando hace clic en el botón inferior "btnDescargarMateriales" de la columna ACCIÓN correspondiente a la orden
  Entonces el sistema procesa la exportación y descarga automáticamente el archivo de hoja de cálculo
  Y el archivo contiene exactamente las 12 columnas oficiales en la pestaña "ValeDatos":
    | ITEMPLAN | ESTADOPLAN | CODIGO PO | ESTADO PO | CODIGO MATERIAL | MATERIAL | EECC | CENTRO | ALMACEN | COSTO MAT | CANT. INGRESADA | TOTAL |
  Y la columna CENTRO refleja el valor constante "PR02"
  Y la columna TOTAL refleja el cálculo formulado de COSTO MAT multiplicado por CANT. INGRESADA.

@HU-FIJ-208 @negative @error_backend
Escenario: Manejo de error por falla en la generación del archivo Excel
  Dado que el servicio backend experimenta una interrupción transitoria o timeout
  Cuando el gestor presiona "btnDescargarMateriales"
  Entonces el sistema intercepta la excepción HTTP
  Y despliega la notificación Toast con el mensaje oficial "MSG-FIJ-608"
  Y la grilla principal permanece inalterada y operable.

@HU-FIJ-208 @security @sod
Escenario: Intento de invocación no autorizada desde rol sin scope
  Dado que una petición HTTP al endpoint de exportación no incluye el scope "fija:materiales:audit"
  Cuando el API Gateway evalúa el token JWT
  Entonces rechaza la petición con código HTTP 403 Forbidden
  Y bloquea la descarga del stream binario.
```
