---
id: "HU-FIJ-212"
title: "Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-025"
  - "RN-FIJ-037"
legacy_reference:
  route: "/liqui"
  permission_db_id: 11
  endpoint: "controllers/cf_liquidacion/C_liquidacion.php::exportMateriales"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-212`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-212` (✅ Entregado)
* **Título de la Historia:** Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02 (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación CAPEX (`/liqui`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón de descarga de evidencias ubicado en la fila de una orden seleccionada dentro de la grilla `/liqui`, (✅ Entregado)
* **Valor / Beneficio (Para):** Generar y descargar de forma inmediata un archivo en formato Excel (`.xlsx`) estructurado con el layout logístico homologado de 16 columnas (A hasta P) de SAP ERP, con el Centro fijo `PR02` y el código de almacén determinado por el Catálogo Maestro SSOT, permitiendo auditar la lista de materiales y alimentar directamente las tramas de aprovisionamiento en SAP. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 11 (`Bandeja Aprob`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145 - Operador Principal)
  * `TERRITORIO_PEX_GESTOR` (ID: 124 - Gestor Territorial)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150 - Certificador PEX)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151 - Operaciones HFC)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126 - Soporte Zonal)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
  * `ADMINISTRADOR` (ID: 4 - Gobierno Global)
* **Segregación de Funciones (SoD):** Restricción absoluta para roles de empresas colaboradoras (`SOD-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:materiales:audit`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Botón `btnDescargarMateriales` habilitado mediante directiva `*hasPermission="'fija:materiales:audit'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PreAuthorize("hasAuthority('SCOPE_fija:materiales:audit')")`. Retorna el stream binario del archivo Excel con MIME `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Antes de asignar un Vale de Reserva o emitir tramas hacia SAP, el Gestor de Integratel requiere contrastar físicamente los códigos de materiales, metrados y almacenes de despacho asignados a la orden. El reporte Excel exportado sirve de insumo directo para su validación en el ERP corporativo.
* **Paso previo en la operación:** El gestor visualiza la grilla `/liqui` con órdenes pre-aprobadas filtradas mediante `HU-FIJ-211`.
* **Paso posterior en la operación:** Con los materiales auditados y la reserva verificada en SAP, el gestor procede a capturar el Vale de Reserva en modal asistido (`HU-FIJ-213`).
* **Premisas de Estado:**
  * La orden PTR/PO debe existir y tener materiales asociados en el catálogo `planobra_po_detalle_mat`.
  * La combinación Jefatura y EECC debe tener correspondencia en el Catálogo Maestro de Almacenes (`RN-FIJ-037`).
* 🚫 **Fuera de Alcance:** La modificación de cantidades de materiales (se realiza en el módulo de gestión de solicitud VR), la asignación del Vale de Reserva (`HU-FIJ-213`) y la aprobación de la orden (`HU-FIJ-214`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnDescargarEvidencia` / `btnDescargarMateriales` | Botón de Fila (Columna ACCIÓN, Inferior) | Sí | Inicia descarga de Excel de materiales de la orden seleccionada, dispara onClick | Captura identificadores (`itemplan`, `codigo_po`, `idEmpresaColab`), activa micro-spinner en el botón y descarga el archivo `.xlsx` | ✅ Entregado |
| `spnDescargaExcel` | Indicador de Progreso / Spinner | No | Feedback visual durante descarga | Reemplaza temporalmente el icono de descarga mientras se genera el binario | ✅ Entregado |
| `tstNotificacionDescarga` | Toast / Notificación Flotante | No | Notifica inicio o fallo de la descarga | Muestra alerta informativa o de error según resultado de la API | ✅ Entregado |

### 3.1 Estructura del Archivo Excel Descargado (Layout Logístico SAP de 16 Columnas A a P)

> **Evidencia Visual Corroborada (`assets/Reporte Excel.png`):**  
> * **Nombre de la Hoja / Pestaña:** `ValeDatos`  
> * **Nombre del Archivo:** En AS-IS generado como `ValeDatos<timestamp>.xls` (ej. `ValeDatos1744465465.xls`); en TO-BE se estandariza a formato OpenXML moderno `.xlsx` (`ValeDatos_[CODIGO_PO].xlsx`).  
> * **Distribución de Columnas:** Exactamente 16 columnas (A a P), donde las columnas técnicas intermedias (D, E, I, J, K, M, O) se reservan sin texto en cabecera para compatibilidad estricta con las tramas de carga masiva de SAP ERP.

| Columna | Encabezado Fila 1 | Tipo de Dato | Ejemplo Corroborado | Regla de Negocio / Comportamiento Logístico |
|:---:|:---|:---|:---|:---|
| **A** | `MATERIAL` | Numérico (11 dígitos) | `10402520314`, `10402520352` | Código maestro SAP oficial del material solicitado en la orden |
| **B** | `CENTRO` | Alfanumérico Fijo | **`PR02`** | Centro logístico mandatorio nacional de Planta Fija en SAP ERP |
| **C** | `CTD` | Numérico | `1`, `25.5` | Cantidad física de unidades requeridas del material |
| **D** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna reservada para compatibilidad de interfaz SAP |
| **E** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna reservada para compatibilidad de interfaz SAP |
| **F** | `T` | Alfanumérico (1 char) | `L` | Tipo de posición / imputación logística de almacén |
| **G** | `R` | Alfanumérico (1 char) | *(Celda en blanco por defecto)* | Indicador auxiliar de reserva (rótulo `R` en cabecera) |
| **H** | `ALMACEN` | Alfanumérico | `BZ05`, `BM11` | Código de almacén resuelto por cruce de Jefatura x EECC (`RN-FIJ-037`), ej. Huancayo x Lari -> `BZ05` |
| **I, J, K** | *(Cabeceras vacías)* | Sin valor | *(Celdas en blanco)* | Columnas reservadas para interfaz SAP |
| **L** | `FECHA` | Fecha | `20.11.2026` | Fecha de generación del reporte en formato con puntos `DD.MM.AAAA` |
| **M** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna reservada para interfaz SAP |
| **N** | `OBSERV` | Texto Libre | *(Celda en blanco por defecto)* | Campo de notas u observaciones logísticas (rótulo `OBSERV` en cabecera) |
| **O** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna reservada para interfaz SAP |
| **P** | `CODIGO PO` | Alfanumérico | `2026-881600267` | Código correlativo de la PO auditada (coincide con fila en grilla) |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de material y PO coinciden estrictamente con la base de datos. | Integridad |
| `RN-GLO-002` | Segregación SoD | Solo perfiles autorizados de Integratel pueden descargar el layout logístico. | Seguridad |
| `RN-FIJ-025` | Trazabilidad de Auditoría | La descarga queda trazada en logs operativos del servidor. | Auditoría |
| `RN-FIJ-037` | Determinación de Almacén de Despacho | Resuelve almacén por cruce de Jefatura y EECC bajo centro `PR02` según Catálogo Maestro (ej. Huancayo x LARI -> `BZ05`). | Negocio / Logística |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Error en Generación:**  
  * `MSG-FIJ-ERR-008`: `"Error al generar el reporte de materiales de la orden seleccionada."`
* **Mensaje de Almacén No Mapeado:**  
  * `MSG-FIJ-ERR-009`: `"No se encontró un almacén configurado para la combinación de Jefatura y Contrata."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnDescargarEvidencia` / `btnDescargarMateriales` (Botón Inferior en Columna ACCIÓN):**
  * *Contexto Visual Corroborado:* Ubicado en la celda de la columna **`ACCIÓN`** (columna 1), inmediatamente debajo del botón de aprobación con check circular, según se visualiza en `assets/Grilla principal.png`.
  * *Función Operativa:* Solicita al backend la generación del archivo Excel de materiales de la orden seleccionada (ej. PTR `2026-881600267`).
  * *Evento Disparador:* `onClick`.
  * *Comportamiento Reactivo:* Deshabilita temporalmente el botón, muestra `spnDescargaExcel` y dispara la descarga en el navegador del archivo `.xlsx` con hoja `ValeDatos`.
  * *Feedback Visual:* Si la descarga falla, restaura el botón y emite notificación Toast con `MSG-FIJ-ERR-008`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Flujo de Interacción:** El gestor localiza la fila deseada en `tblAprobacionCapex` (ej. fila con PTR `2026-881600267` de la contrata LARI), hace clic en el botón inferior con icono de descarga de la columna `ACCIÓN`. El navegador inicia la descarga directa del archivo Excel `.xlsx` sin abandonar ni recargar la bandeja, permitiendo auditar inmediatamente los materiales solicitados frente a las existencias logísticas.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-212 @smoke @happy_path
Escenario: Descarga exitosa de archivo Excel de materiales con layout SAP de 16 columnas
  Dado que el Gestor de Integratel localiza la orden "2026-881600267" (ItemPlan "26-9851038981", Zonal "HUANCAYO", EECC "LARI") en la grilla "/liqui"
  Cuando hace clic en el botón inferior "btnDescargarEvidencia" de la columna ACCIÓN
  Entonces el backend procesa los materiales asociados a la orden
  Y resuelve el almacén "BZ05" cruzando la Jefatura territorial Huancayo y la contrata LARI
  Y genera y descarga un archivo en formato ".xlsx" con la hoja "ValeDatos"
  Y el archivo contiene exactamente 16 columnas (A hasta P) respetando el layout SAP:
    | Columna | Campo | Valor / Formato |
    | A | MATERIAL | Código numérico SAP del material ("10402520314", "10402520352") |
    | B | CENTRO | Valor fijo "PR02" |
    | C | CTD | Cantidad requerida de unidades ("1") |
    | D, E | (Cabecera vacía) | Sin valor para compatibilidad SAP |
    | F | T | Valor fijo "L" |
    | G | R | Cabecera con rótulo "R" y celdas en blanco |
    | H | ALMACEN | Código de almacén resuelto "BZ05" |
    | I, J, K | (Cabecera vacía) | Sin valor para compatibilidad SAP |
    | L | FECHA | Fecha actual en formato "DD.MM.AAAA" (ej. "20.11.2026") |
    | M | (Cabecera vacía) | Sin valor para compatibilidad SAP |
    | N | OBSERV | Cabecera con rótulo "OBSERV" y celdas en blanco |
    | O | (Cabecera vacía) | Sin valor para compatibilidad SAP |
    | P | CODIGO PO | Código correlativo "2026-881600267" |

@HU-FIJ-212 @negative @almacen_inexistente
Escenario: Alerta ante combinación territorial sin almacén en Catálogo Maestro
  Dado que una orden posee una combinación anómala de Jefatura y EECC sin correspondencia en el Catálogo Maestro
  Cuando el gestor solicita la descarga de materiales
  Entonces el sistema detecta la ausencia de almacén homologado
  Y muestra la notificación Toast de error "MSG-FIJ-ERR-009"
  Y detiene la descarga preservando la integridad del proceso.
```\n