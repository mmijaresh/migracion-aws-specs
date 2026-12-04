---
id: "HU-FIJ-212"
title: "Especificación Funcional: Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-025"
  - "RN-FIJ-037"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-212 — Especificación Funcional: Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones de auditoría en la Bandeja de Aprobación CAPEX (`/liqui`),
* **Quiero:** Hacer clic en el botón inferior de la columna ACCIÓN (icono de descarga de evidencias) de una orden seleccionada en la grilla `/liqui` para generar y descargar inmediatamente un archivo en formato Excel (`.xlsx`) estructurado con el layout logístico homologado de 16 columnas (A hasta P) de SAP ERP, con el Centro fijo `PR02` y el código de almacén determinado por el Catálogo Maestro SSOT,
* **Para:** Auditar exhaustivamente la lista y metrados de materiales requeridos, contrastar las existencias frente al almacén asignado por Jefatura y EECC, y alimentar directamente las tramas de aprovisionamiento en SAP ERP previo a la captura del Vale de Reserva (`HU-FIJ-213`).

---

## 2. Contexto Operativo y Alcance de Negocio

En proyectos de infraestructura de Planta Fija financiados bajo inversión de capital (CAPEX), la auditoría de materiales es un paso mandatorio previo a la emisión y confirmación de reservas en los almacenes centrales y zonales. A diferencia de las planillas de gasto operativo (OPEX) que demandan reportes valorizados multidimensionales, en el ámbito CAPEX las órdenes de trabajo requieren un **layout logístico plano de 16 columnas (A hasta P)** homologado para su ingesta directa por las transacciones de carga masiva de SAP ERP.

Esta microhistoria (`HU-FIJ-212`) abarca la interacción del botón inferior de acción, la resolución algorítmica del almacén según el cruce Jefatura territorial $\times$ Empresa Colaboradora (`RN-FIJ-037`), la fijación mandatoria del Centro `PR02` y la generación asíncrona del archivo Excel bajo la pestaña obligatoria `ValeDatos`.

### Alcance de la Microhistoria `HU-FIJ-212`:

* **Dentro del Alcance:**
  * Disparo de la exportación al hacer clic en el botón inferior interactivo de la columna ACCIÓN (`btnDescargarEvidencia` / `btnDescargarMateriales`) en la grilla `/liqui` (`HU-FIJ-211`).
  * Despliegue de un micro-spinner reactivo (`spnDescargaExcel`) en el botón mientras se construye la respuesta binaria en memoria del servidor.
  * Generación y descarga automática en el navegador del archivo Excel bajo formato moderno OpenXML (`.xlsx`) con nomenclatura estandarizada: `ValeDatos_[CODIGO_PO].xlsx`.
  * Estructuración exacta de las **16 columnas oficiales (A hasta P)** bajo la pestaña denominada mandatoriamente **`ValeDatos`**.
  * Fijación mandatoria de la columna B (`CENTRO`) con el valor constante e invariante **`PR02`** (Centro logístico nacional de red fija).
  * Asignación determinística del código de `ALMACEN` (columna H) conforme al Catálogo Maestro SSOT cruzando Jefatura territorial y Contrata (EECC) asignada (`RN-FIJ-037`).
  * Preservación de columnas técnicas intermedias reservadas en blanco (D, E, I, J, K, M, O) para compatibilidad con interfaces de carga masiva de SAP ERP.
  * Formateo de fecha de reporte en columna L (`FECHA`) en formato estricto `DD.MM.AAAA` con puntos (ej. `20.11.2026`).
  * Inclusión del código unívoco de la orden en columna P (`CODIGO PO`).
  * Manejo reactivo de errores transitorios con notificación Toast (`MSG-FIJ-ERR-008` o `MSG-FIJ-ERR-009`) sin bloquear la grilla principal.
* **Fuera del Alcance:**
  * La edición de partidas o cantidades de materiales en la hoja de cálculo (es un reporte de auditoría y carga SAP).
  * La apertura del modal de captura y validación del código VR de 7 dígitos (gobernada en `HU-FIJ-213`).
  * La aprobación definitiva, orquestación a SIOM/SISEGO y transición a "En Obra" (gobernada en `HU-FIJ-214`).
  * La exportación general de la grilla de la bandeja (cubierta en el botón utilitario `btnExportExcel` de `HU-FIJ-211`).

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

La descarga de evidencias de materiales con layout logístico SAP está reservada exclusivamente a perfiles fiscalizadores de Telefónica del Perú (TDP).

### 3.1 Perfiles Oficiales Autorizados (Permiso DB 11 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Responsabilidad en el Flujo | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Operador Principal (Gestor TDP) | `fija:capex:approve`, `fija:materiales:audit` |
| `124` | `TERRITORIO_PEX_GESTOR` | Territorio e Ingeniería PEX | Gestor Territorial PEX | `fija:capex:approve`, `fija:materiales:audit` |
| `150` | `TERRITORIO_PEX_CERTIFICADOR` | Territorio e Ingeniería PEX | Certificador PEX | `fija:capex:approve`, `fija:materiales:audit` |
| `151` | `TERRITORIO_PEX_HFC_OPERACIONES` | Territorio e Ingeniería PEX | Operaciones HFC/FTTH | `fija:capex:approve`, `fija:materiales:audit` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Soporte Especializado Zonal | `fija:capex:approve`, `fija:materiales:audit` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Soporte Transversal Despliegue | `fija:capex:approve`, `fija:support:manage` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Super-Usuario Operativo TI | `fija:admin:soporte`, `fija:capex:approve` |
| `4` | `ADMINISTRADOR` | Administración y Seguridad | Gobierno Global y Auditoría | `fija:admin:global`, `fija:system:audit` |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Empresas Colaboradoras (EECC):** Bloqueo total (`SOD-FIJ-001`). Los contratistas no pueden descargar la planilla técnica de auditoría de materiales en layout SAP para evitar autogestión no supervisada de despachos logísticos.

---

## 4. Diagrama de Navegación e Interacción Operativa

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Auditoría desde Grilla CAPEX (/liqui)"]
        A(["🟢 Inicio: Grilla /liqui"]) --> B["Gestor localiza orden en estado 'Pre-aprobado'"]
        B --> C{"¿Gestor posee Permiso DB 11 y Scope fija:materiales:audit?"}
        C -- "No" --> D["🔴 Bloqueo SoD: HTTP 403 Forbidden"]
        C -- "Sí" --> E["Clic en botón inferior ACCIÓN (btnDescargarEvidencia)"]
        E --> F["Capturar itemplan, codigoPo e idEmpresaColab"]
        F --> G["Activar micro-spinner spnDescargaExcel en botón"]
    end

    subgraph S2 ["2. Orquestación Backend y Resolución de Almacén"]
        G --> H["Consultar partidas en planobra_po_detalle_mat"]
        H --> I["Resolver Almacén según RN-FIJ-037 (Jefatura x EECC)"]
        I --> J{"¿Existe almacén en Catálogo Maestro?"}
        J -- "No" --> K["🔴 422 Unprocessable: Toast MSG-FIJ-ERR-009"]
        J -- "Sí" --> L["Asignar código de almacén (ej. BZ05) y fijar Centro PR02"]
        L --> M["Construir libro Excel 'ValeDatos' con 16 columnas (A a P)"]
    end

    subgraph S3 ["3. Entrega de Archivo Binario y Feedback"]
        M --> N["Transmitir stream binario con MIME OpenXML"]
        N --> O["Desactivar micro-spinner y restaurar icono en botón"]
        O --> P["Descarga automática del archivo en navegador: ValeDatos_[PO].xlsx"]
        P --> Q(["🏁 Fin: Hoja lista para auditoría y carga en SAP ERP"])
        K --> R["Restaurar botón y mantener grilla operable"]
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

Nomenclatura formal estandarizada Java/.NET (`btn`, `spn`, `tst`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `btnDescargarEvidencia` / `btnDescargarMateriales` | Botón en Fila (Columna ACCIÓN, Inferior) | Sí | Inicia la generación y descarga del reporte Excel de materiales. Dispara `onClick`. | Ubicado en la celda inferior de la columna ACCIÓN (icono de descarga). Captura los parámetros contextuales de la orden, activa el micro-spinner y gestiona la respuesta binaria. |
| `spnDescargaExcel` | Spinner / Indicador de Progreso | No | Feedback visual durante la generación del stream binario. | Reemplaza temporalmente el icono de descarga dentro del botón mientras dura la petición HTTP. |
| `tstNotificacionDescarga` | Notificación Toast | No | Feedback informativo o de error operativo. | Muestra alertas no intrusivas en pantalla ante fallas transitorias (`MSG-FIJ-ERR-008`) o problemas de mapeo (`MSG-FIJ-ERR-009`). |

---

### 5.1 Estructura Exhaustiva del Archivo Excel Descargado (Layout Logístico SAP de 16 Columnas)

El reporte se genera obligatoriamente en formato OpenXML `.xlsx` bajo la hoja **`ValeDatos`** con exactamente 16 columnas (A hasta P):

| Columna | Rótulo Encabezado (Fila 1) | Tipo de Dato | Formato / Ejemplo Corroborado | Regla de Negocio y Gobernanza Logística |
|:---:|:---|:---|:---|:---|
| **A** | `MATERIAL` | Numérico / Texto | `10402520314`, `10402520352` | Código maestro SAP oficial del material solicitado en la orden (11 dígitos). |
| **B** | `CENTRO` | Alfanumérico Fijo | **`PR02`** | Centro logístico mandatorio nacional de Planta Fija en SAP ERP. |
| **C** | `CTD` | Numérico Entero/Decimal | `1`, `25.5` | Cantidad física de unidades requeridas del material en la obra. |
| **D** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna reservada en blanco para compatibilidad de interfaces de carga SAP. |
| **E** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna reservada en blanco para compatibilidad de interfaces de carga SAP. |
| **F** | `T` | Alfanumérico (1 char) | `L` | Tipo de posición / imputación logística de almacén en SAP. |
| **G** | `R` | Alfanumérico (1 char) | *(Celda en blanco por defecto)* | Indicador auxiliar de reserva (rótulo `R` en cabecera). |
| **H** | `ALMACEN` | Alfanumérico | `BZ05`, `BM11` | Código de almacén resuelto por cruce de Jefatura $\times$ EECC (`RN-FIJ-037`), ej. Huancayo $\times$ LARI $\rightarrow$ `BZ05`. |
| **I, J, K** | *(Cabeceras vacías)* | Sin valor | *(Celdas en blanco)* | Columnas técnicas intermedias reservadas para interfaz SAP. |
| **L** | `FECHA` | Fecha | `20.11.2026` | Fecha de generación y descarga en formato estricto con puntos `DD.MM.AAAA`. |
| **M** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna técnica reservada para interfaz SAP. |
| **N** | `OBSERV` | Texto Libre | *(Celda en blanco por defecto)* | Campo de notas u observaciones logísticas (rótulo `OBSERV` en cabecera). |
| **O** | *(Cabecera vacía)* | Sin valor | *(Celda en blanco)* | Columna técnica reservada para interfaz SAP. |
| **P** | `CODIGO PO` | Alfanumérico | `2026-881600267` | Código correlativo de la PO auditada (coincide con la orden en grilla). |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de material y PO coinciden estrictamente con los registros persistidos en la base de datos. | Integridad |
| `RN-GLO-002` | Segregación SoD | Solo perfiles autorizados de Integratel (TDP) pueden descargar el layout logístico. Bloqueo estricto a EECC. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Integridad de Expediente | La orden de trabajo debe estar vinculada a un ItemPlan activo de Planta Fija con materiales registrados. | Consistencia |
| `RN-FIJ-025` | Trazabilidad de Auditoría | La descarga del archivo queda registrada en los logs operativos del servidor. | Auditoría |
| `RN-FIJ-037` | Determinación de Almacén de Despacho | Resuelve el almacén por cruce determinístico de Jefatura y EECC bajo centro `PR02` según Catálogo Maestro (ej. Huancayo $\times$ LARI $\rightarrow$ `BZ05`). | Negocio / Logística |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Contexto de Activación |
|---|---|:---:|---|
| `MSG-FIJ-ERR-008` | `"Error al generar el reporte de materiales de la orden seleccionada."` | Error | Falla en generación del archivo binario o tiempo de espera agotado. |
| `MSG-FIJ-ERR-009` | `"No se encontró un almacén configurado para la combinación de Jefatura y Contrata."` | Error | Ausencia de correspondencia territorial en el Catálogo Maestro de Almacenes (`RN-FIJ-037`). |
| `MSG-FIJ-617` | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación."` | Error | Intento de descarga desde rol de contrata o sin atribuciones. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-212 @gestion_vr @reporte_excel_capex @despliegue_fija
Característica: Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02
  Como Gestor de Integratel (TDP) con Permiso DB 11 en la Bandeja de Aprobación CAPEX (/liqui)
  Quiero descargar el reporte consolidado de materiales de una orden seleccionada en formato Excel
  Para auditar los insumos solicitados y disponer del layout homologado de 16 columnas para su carga en SAP ERP

  Antecedentes:
    Dado que el usuario ha iniciado sesión como Gestor TDP con Permiso DB 11 y scope "fija:materiales:audit"
    Y se encuentra en la consola "/liqui" visualizando la orden "2026-881600267" vinculada a la Zonal "HUANCAYO" y contrata "LARI"

  @smoke @happy_path
  Escenario: Descarga exitosa de archivo Excel de materiales con layout SAP de 16 columnas
    Cuando hace clic en el botón inferior "btnDescargarEvidencia" de la columna ACCIÓN
    Entonces el sistema activa temporalmente el indicador "spnDescargaExcel" en el botón
    Y el backend resuelve el almacén "BZ05" conforme a la regla RN-FIJ-037 cruzando Huancayo y LARI
    Y genera y descarga un archivo en formato ".xlsx" con la hoja "ValeDatos"
    Y el archivo contiene exactamente 16 columnas (A hasta P) respetando el layout SAP:
      | Columna | Rótulo | Valor / Formato |
      | A | MATERIAL | Código numérico SAP del material ("10402520314", "10402520352") |
      | B | CENTRO | Valor fijo "PR02" |
      | C | CTD | Cantidad requerida de unidades ("1") |
      | D, E | (Cabecera vacía) | Celdas en blanco para compatibilidad SAP |
      | F | T | Valor fijo "L" |
      | G | R | Cabecera con rótulo "R" y celdas en blanco |
      | H | ALMACEN | Código de almacén resuelto "BZ05" |
      | I, J, K | (Cabecera vacía) | Celdas en blanco para interfaz SAP |
      | L | FECHA | Fecha actual en formato "DD.MM.AAAA" (ej. "20.11.2026") |
      | M | (Cabecera vacía) | Celdas en blanco para interfaz SAP |
      | N | OBSERV | Cabecera con rótulo "OBSERV" y celdas en blanco |
      | O | (Cabecera vacía) | Celdas en blanco para interfaz SAP |
      | P | CODIGO PO | Código correlativo "2026-881600267" |
    Y restaura el botón de la fila manteniendo la grilla principal operable.

  @negative @almacen_inexistente
  Escenario: Alerta ante combinación territorial sin almacén configurado en Catálogo Maestro
    Dado que una orden posee una combinación territorial anómala sin correspondencia en el Catálogo Maestro
    Cuando el gestor pulsa "btnDescargarEvidencia"
    Entonces el backend detecta la inconsistencia y retorna código de error HTTP 422
    Y el frontend despliega la notificación Toast "MSG-FIJ-ERR-009": "No se encontró un almacén configurado para la combinación de Jefatura y Contrata."
    Y detiene la descarga preservando la integridad del proceso.

  @negative @security_sod
  Escenario: Bloqueo perimetral para usuarios de contratas EECC
    Dado que un usuario con rol de contrata intenta invocar el endpoint de exportación
    Cuando emite la solicitud HTTP con token no autorizado
    Entonces el API Gateway retorna código HTTP 403 Forbidden
    Y el sistema bloquea la entrega del archivo binario.
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

Las capturas corroboradas del sistema legado se encuentran almacenadas localmente:

### 9.1 Grilla Principal y Ubicación del Botón Inferior
Ubicación del disparador de descarga (`btnDescargarEvidencia`, botón inferior de la columna ACCIÓN) en la bandeja `/liqui`:

![Grilla Principal](assets/Grilla%20principal.png)

### 9.2 Reporte Excel Descargado (Layout SAP de 16 Columnas A a P)
Estructura corroborada del archivo Excel con la pestaña `ValeDatos`, centro fijo `PR02`, almacén `BZ05`, fecha `20.11.2026` y columnas intermedias en blanco:

![Reporte Excel](assets/Reporte%20Excel.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional basada en `HU-FIJ-212-input.md` y flujo `FL-FIJ-RT-LIQUI`. Especificación del layout SAP de 16 columnas (A a P), fijación de Centro `PR02` y resolución algorítmica de almacén (`RN-FIJ-037`). |
