---
id: "HU-FIJ-293"
title: "Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-CANCELPO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-028"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-080"
  - "RN-FIJ-081"
  - "RN-FIJ-VR-010"
  - "RN-FIJ-VR-012"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-293 — Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales

> **Módulo:** HubLean → Gestión VR → Bandeja Cancelación PO (`/cancelPO`)  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-293` |
| **Título Funcional** | Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales (`cancelPO`) |
| **Módulo del Sistema** | Gestión VR / Bandeja Cancelación PO (`/cancelPO`) |
| **Perfil Responsable (RACI)** | Gestor de Integratel (TDP) — 6 perfiles activos autorizados con Permiso `149` (exclusión total a contratas EECC) |
| **Permiso de Sistema** | Permiso de Acceso ID `149` (`Bandeja Cancelación PO`, Agrupador Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-CANCELPO` ([gestion_vr-bandeja_cancelacion_po.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md)) |
| **Historia Precedente** | `HU-FIJ-028` (Solicitud de Pre-Cancelación de PO de Materiales desde Detalle del ItemPlan) |
| **Historia Consecuente** | `HU-FIJ-294` (Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en `LOG PO`) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor de Integratel (TDP) autorizado para supervisar la baja de órdenes de materiales,  
**QUIERO** acceder a la consola Bandeja Cancelación PO (`/cancelPO`), filtrar las órdenes pre-canceladas por `Subproyecto`, `EECC`, `Fase` (con preselección automática del año operativo en curso `2026`) y `Zonal`, y visualizar la grilla optimizada TO-BE de 13 columnas operativas (depurando las columnas redundantes `TIPO` y `ESTADO` conforme a `RN-FIJ-080`) junto con utilidades de búsqueda dinámica, impresión y exportación (`.xlsx` / `.csv`), examinando el `Motivo`, la `Observación` técnica, el `Usuario de Pre-cancelación`, la `Fecha de Registro` original de la PO y el `Valor Material` acumulado,  
**PARA** auditar y fiscalizar técnicamente la procedencia de cada solicitud de anulación de materiales antes de autorizar su cancelación definitiva (`HU-FIJ-294`), garantizando una consola libre de información redundante y evaluando con precisión la antigüedad real e impacto presupuestal de la orden sin intervención de empresas contratistas.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

Cuando desde la consola Detalle del ItemPlan (`HU-FIJ-028`) se solicita anular una Orden de Pedido (PO) de materiales, el sistema impide la cancelación inmediata para evitar desabastecimientos indebidos o distorsiones presupuestales. En su lugar, la orden conmuta automáticamente al estado intermedio **`Pre-cancelado`** (`RN-FIJ-081` / `RN-FIJ-VR-010`) exigiendo la captura obligatoria de un **Motivo** tipificado y una **Observación** técnica, y se encola en la **Bandeja Cancelación PO** (`/cancelPO`).

### Condiciones Copulativas de Pertenencia a la Bandeja
Para que una orden aparezca en `/cancelPO` debe cumplir simultáneamente:
1. Corresponder exclusivamente a una PO del recurso **Materiales** (excluyendo Mano de Obra).
2. Encontrarse en estado operativo **`Pre-cancelado`** sobre una obra en curso (no liquidada, `RN-FIJ-001`).
3. Contar con motivo, observación y usuario de pre-cancelación registrados.

### Racionalización Editorial y Operativa TO-BE (`RN-FIJ-080`)
En la consola legacy (AS-IS) la tabla desplegaba 15 columnas, incluyendo las columnas `TIPO` (siempre `MAT`) y `ESTADO` (siempre `Pre-cancelado`). Al ser valores 100% invariantes por condición de encolamiento, en el modelo TO-BE se suprimen formalmente ambas columnas tanto en la grilla en pantalla como en los reportes exportados (`.xlsx` y `.csv`), reduciendo la estructura a **13 columnas operativas** de alto valor de auditoría.

### Semántica de Antigüedad (`RN-FIJ-VR-012`)
La columna **`FECHA DE REGISTRO`** expone estrictamente la **fecha y hora de creación/alta original de la PO de materiales en su historial**, y no la fecha de creación del ItemPlan ni la fecha en que se solicitó la pre-cancelación, permitiendo al Gestor TDP auditar la antigüedad real de la orden antes de autorizar su baja.

---

## 3. Actores y Matriz de Responsabilidades (SoD)

| Perfil Oficial Autorizado (Permiso `149`) | ID Perfil | Familia Funcional | Facultad Operativa en `/cancelPO` |
| :--- | :---: | :--- | :--- |
| **`TERRITORIO_PEX_GESTOR`** | `124` | Territorio e Ingeniería PEX | Filtrado territorial, auditoría de motivos/observaciones y selección de órdenes para cancelación (`HU-FIJ-294`). |
| **`TERRITORIO_PEX_CERTIFICADOR`** | `150` | Territorio e Ingeniería PEX | Verificación técnica de no consumo de partidas y auditoría económica (`VALOR MAT.`). |
| **`TERRITORIO_PEX_HFC_OPERACIONES`** | `151` | Territorio e Ingeniería PEX | Auditoría de solicitudes de baja técnica de materiales en red HFC/FTTH. |
| **`DESPLIEGUE_SOPORTE`** | `106` | Soporte Operativo y SoD | Supervisión transversal de contingencias y auditoría de órdenes complejas. |
| **`TI_SOPORTE`** | `149` | Soporte Operativo y SoD | Auditoría técnica de consistencia de estados y trazabilidad. |
| **`ADMINISTRADOR`** | `4` | Administración y Gobierno | Supervisión global y control de gobernanza. |
| **Empresas Colaboradoras (EECC)** | `127` | Bloqueado (SoD) | **Sin acceso (`RN-GLO-002`).** Cualquier intento emite `MSG-FIJ-602`. |

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Carga inicial con preselección de fase `2026` y grilla de 13 columnas (Happy Path)
- **Dado que** un Gestor de Integratel autorizado con Permiso `149` accede a `/cancelPO`,
- **Cuando** la pantalla finaliza su inicialización,
- **Entonces** el selector `cboFase` queda preseleccionado automáticamente en el año operativo en curso (`2026`),
- **Y cuando** acciona el botón `btnBuscar`,
- **Entonces** la grilla `tblBandejaCancelacionPo` despliega exclusivamente órdenes de materiales en estado `Pre-cancelado`, con paginación por defecto de `15` registros y exactamente **13 columnas operativas TO-BE**.

### Escenario 2: Depuración formal de columnas redundantes `TIPO` y `ESTADO` (`RN-FIJ-080`)
- **Dado que** el gestor visualiza resultados en `tblBandejaCancelacionPo`,
- **Cuando** inspecciona las cabeceras de la tabla y exporta los resultados mediante `btnExportExcel` o `btnExportCsv`,
- **Entonces** constata la presencia exclusiva de las 13 columnas oficiales: `ACCIÓN`, `PO`, `ITEMPLAN`, `MOTIVO`, `OBSERVACIÓN`, `USU. PRECAN.`, `FECHA DE REGISTRO`, `SUB PROY`, `ZONAL`, `EECC`, `FASE`, `ÁREA` y `VALOR MAT.`,
- **Y** verifica que las columnas redundantes `TIPO` y `ESTADO` han sido omitidas tanto en pantalla como en los archivos exportados.

### Escenario 3: Filtrado multicriterio y búsqueda dinámica en caliente
- **Dado que** el gestor se encuentra en `/cancelPO`,
- **Cuando** selecciona el subproyecto `"FTTH BARRANCA"` en `cboSubProyecto` y acciona `btnBuscar`,
- **Entonces** la grilla se actualiza mostrando únicamente las órdenes pre-canceladas de dicho subproyecto,
- **Cuando** escribe `"SIN NECESIDAD"` en `txtBuscarRegistros`,
- **Entonces** la tabla filtra instantáneamente en memoria cliente las filas coincidentes sin recargar la página.

### Escenario 4: Verificación semántica de `FECHA DE REGISTRO` (`RN-FIJ-VR-012`)
- **Dado que** una PO de materiales fue dada de alta originalmente el `"2026-01-15 10:30:00"` y colocada en estado `Pre-cancelado` el `"2026-02-14 18:45:00"`,
- **Cuando** el gestor audita la fila en `/cancelPO`,
- **Entonces** la columna `FECHA DE REGISTRO` (`lblFechaRegistro`) muestra inequívocamente `"2026-01-15 10:30:00"`.

### Escenario 5: Consulta sin coincidencias y exportación controlada
- **Dado que** el gestor aplica una combinación de filtros sin registros coincidentes,
- **Cuando** presiona `btnBuscar`,
- **Entonces** el sistema informa mediante `MSG-FIJ-603`: `"No se encontraron registros coincidentes con los filtros aplicados."`,
- **Y cuando** existen registros y acciona `btnExportExcel` o `btnExportCsv`, el sistema notifica `MSG-FIJ-610` (`"Generando archivo de exportación con [CANTIDAD] registros coincidentes."`) y descarga el archivo.

### Escenario 6: Bloqueo perimetral para contratistas EECC (`RN-GLO-002`)
- **Dado que** un usuario de Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS`) intenta ingresar a `/cancelPO`,
- **Cuando** el sistema valida sus privilegios,
- **Entonces** rechaza el acceso y presenta `MSG-FIJ-602`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Cancelación PO."`.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Panel de Filtros y Barra Utilitaria (`pnlFiltrosCancelacion`)

| Identificador UI | Tipo de Componente | Obligatorio | Formato / Opciones | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| `cboSubProyecto` | Selector predictivo | No | Catálogo de subproyectos de Planta Fija | Filtra por subproyecto técnico con autocompletado. |
| `cboEecc` | Selector predictivo | No | Catálogo de Empresas Colaboradoras activas | Filtra por contrata asignada a la obra. |
| `cboFase` | Selector desplegable | No | Catálogo de fases anuales (`2023` a `2026+`) | Preselecciona automáticamente el año operativo en curso (`2026`). |
| `cboZonal` | Selector predictivo | No | Catálogo de zonales territoriales | Filtra por demarcación zonal territorial. |
| `btnBuscar` | Botón de acción principal | Sí | Etiqueta `"Buscar"` | Ejecuta la consulta filtrada y recarga `tblBandejaCancelacionPo`. |
| `cboPaginacion` | Selector de paginación | Sí | `15` (defecto), `30`, `45`, `Todo` | Controla la cantidad de registros visibles por página. |
| `txtBuscarRegistros` | Campo de búsqueda rápida | No | Texto libre (retardo 300 ms) | Filtra dinámicamente en memoria cliente sobre las 13 columnas visibles. |
| `btnPrint` | Botón utilitario | No | Acción `"Imprimir"` | Abre vista optimizada de impresión para auditoría. |
| `btnFullScreen` | Botón utilitario | No | Acción `"Pantalla completa"` | Alterna la expansión de la tabla a pantalla completa. |
| `btnExportExcel` | Botón utilitario | No | Acción `"Excel"` (`.xlsx`) | Emite `MSG-FIJ-610` y descarga hoja de cálculo con las 13 columnas TO-BE. |
| `btnExportCsv` | Botón utilitario | No | Acción `"CSV"` (`.csv`) | Emite `MSG-FIJ-610` y descarga archivo delimitado por comas con las 13 columnas TO-BE. |

### 5.2 Catálogo Oficial de Columnas de la Grilla Principal (`tblBandejaCancelacionPo` — 13 Columnas TO-BE)

| N° | Cabecera Oficial TO-BE | Identificador UI | Tipo / Formato | Propósito y Comportamiento Operativo |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `ACCIÓN` | `btnAccionCancelar` | Control interactivo de fila | Captura el identificador de la PO y dispara la apertura del modal de confirmación de cancelación (`HU-FIJ-294`). No cancela directamente sin confirmación. |
| 2 | `PO` | `lblPo` | Alfanumérico | Código identificador de la PO de materiales (ej. `2026-101360387`). Solo lectura. |
| 3 | `ITEMPLAN` | `lblItemPlan` | Alfanumérico (13 car.) | Código único del proyecto en Planta Fija (ej. `26-9938563197`). Solo lectura. |
| 4 | `MOTIVO` | `lblMotivo` | Texto | Causal tipificada durante la pre-cancelación (ej. `SIN NECESIDAD DE MATERIAL`). Solo lectura. |
| 5 | `OBSERVACIÓN` | `lblObservacion` | Texto | Sustento técnico detallado ingresado al pre-cancelar. Solo lectura. |
| 6 | `USU. PRECAN.` | `lblUsuPrecan` | Texto | Nombre completo del usuario solicitante de la pre-cancelación. Solo lectura. |
| 7 | `FECHA DE REGISTRO` | `lblFechaRegistro` | `YYYY-MM-DD HH:MM:SS` | Fecha y hora de alta original de la PO en su log histórico (`RN-FIJ-VR-012`). Solo lectura. |
| 8 | `SUB PROY` | `lblSubProy` | Texto | Nombre del subproyecto técnico asignado. Solo lectura. |
| 9 | `ZONAL` | `lblZonal` | Texto | Demarcación zonal territorial de la orden. Solo lectura. |
| 10 | `EECC` | `lblEecc` | Texto | Razón social de la Empresa Colaboradora ejecutora. Solo lectura. |
| 11 | `FASE` | `lblFase` | Numérico (Año) | Año operativo de la fase (ej. `2026`). Solo lectura. |
| 12 | `ÁREA` | `lblArea` | Texto | Código de especialidad de materiales (`MAT_FO`, `MAT_COAX`, etc.). Solo lectura. |
| 13 | `VALOR MAT.` | `lblValorMat` | Moneda (`S/ #,##0.00`) | Importe valorizado acumulado de los materiales de la PO. Solo lectura. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría e Inmutabilidad | Los códigos de PO, ItemPlan, motivo, observación y montos son estrictamente inmutables en esta vista de auditoría. |
| `RN-GLO-002` | Autenticación y Segregación SoD | Acceso exclusivo a usuarios con Permiso `149`; bloqueo total a Empresas Colaboradoras (EECC). |
| `RN-FIJ-001` | Consistencia de Obras en Curso | Las órdenes pre-canceladas corresponden a obras activas en ejecución, nunca liquidadas. |
| `RN-FIJ-080` | Depuración de Columnas Redundantes `TIPO` y `ESTADO` | Eliminación formal en pantalla y exportables `.xlsx`/`.csv` de las columnas invariantes `TIPO` (`MAT`) y `ESTADO` (`Pre-cancelado`), optimizando la grilla a 13 columnas operativas. |
| `RN-FIJ-081` | Encolamiento Exclusivo de PO de Materiales en `Pre-cancelado` | Toda solicitud de anulación de PO de materiales desde el Detalle del ItemPlan conmuta a `Pre-cancelado` con motivo y observación obligatorios para auditoría TDP. |
| `RN-FIJ-VR-010` | Criterio de Visibilidad en Bandeja | Únicamente se listan órdenes de materiales que se encuentren en estado `Pre-cancelado`. |
| `RN-FIJ-VR-012` | Definición Semántica de `FECHA DE REGISTRO` | La columna expone la fecha y hora de creación original de la PO, permitiendo evaluar su antigüedad real. |

---

## 7. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-601` | Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Caducidad del token o sesión al ejecutar una búsqueda o exportación. |
| `MSG-FIJ-602` | Seguridad | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Cancelación PO."` | Intento de ingreso sin Permiso `149` o desde cuentas de contratas EECC. |
| `MSG-FIJ-603` | Informativo | `"No se encontraron registros coincidentes con los filtros aplicados."` | Búsqueda filtrada que no arroja órdenes pre-canceladas. |
| `MSG-FIJ-610` | Informativo | `"Generando archivo de exportación con [CANTIDAD] registros coincidentes."` | Disparo de descarga mediante `btnExportExcel` o `btnExportCsv`. |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario accede a /cancelPO"]) --> CheckPerm{"¿Posee Permiso 149 y<br/>no es perfil EECC?<br/>(RN-GLO-002)"}
    
    CheckPerm -- No --> Deny["🔴 Bloqueo de acceso<br/>MSG-FIJ-602: Acceso denegado"]
    Deny --> EndBlocked(["🔴 Fin de Sesión Denegada"])
    
    CheckPerm -- Sí --> InitView["Inicializar pnlFiltrosCancelacion<br/>Preseleccionar cboFase = 2026"]
    InitView --> Search["Ejecutar consulta (automática inicial o clic en 'Buscar')<br/>Filtrar solo PO de Materiales en estado Pre-cancelado (RN-FIJ-VR-010)"]
    
    Search --> HasRows{"¿Existen órdenes coincidentes?"}
    HasRows -- No --> ShowEmpty["Mostrar MSG-FIJ-603<br/>Sin registros coincidentes"]
    ShowEmpty --> InitView
    
    HasRows -- Sí --> RenderGrid["Renderizar tblBandejaCancelacionPo (13 columnas TO-BE)<br/>Omitir columnas redundantes TIPO y ESTADO (RN-FIJ-080)<br/>Exponer FECHA DE REGISTRO original de la PO (RN-FIJ-VR-012)"]
    
    RenderGrid --> UserAction{"Acción del Gestor TDP"}
    
    UserAction -- Búsqueda rápida / Paginación / Pantalla completa --> LocalOps["Aplicar txtBuscarRegistros / cboPaginacion / btnFullScreen"]
    LocalOps --> UserAction
    
    UserAction -- Imprimir / Exportar Excel o CSV --> ExportOps["Notificar MSG-FIJ-610 y generar vista o archivo<br/>(13 columnas operativas TO-BE)"]
    ExportOps --> UserAction
    
    UserAction -- Clic en btnAccionCancelar de una fila --> Transition294["Capturar código de PO y abrir modal de confirmación<br/>(Transición hacia HU-FIJ-294)"]
    Transition294 --> EndFlow(["🟢 Fin de Interacción en Consulta"])
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-028: Detalle del ItemPlan (Pre-cancelación de PO)        │
│ • Captura obligatoria de Motivo y Observación técnica           │
│ • Conmuta PO de materiales al estado Pre-cancelado (RN-FIJ-081) │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Encolamiento automático)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-293: Consulta y Filtrado en Bandeja Cancelación PO       │
│ • Acceso exclusivo Gestor TDP (Permiso 149, bloqueo EECC)       │
│ • Fase actual 2026 preseleccionada y 13 columnas TO-BE          │
│ • Auditoría de Motivo, Observación, Valor Mat. y Fecha original │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Clic en btnAccionCancelar)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-294: Aprobación Transaccional de Cancelación Definitiva  │
│ • Confirmación unidireccional, liberación presupuestal y LOG PO │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Cabecera de Filtros y Grilla Principal de Bandeja Cancelación PO
La siguiente evidencia corresponde al sistema heredado (AS-IS) y respalda tanto el diseño de filtros y barra utilitaria como la depuración de las columnas invariantes `TIPO` (`MAT`) y `ESTADO` (`Pre-cancelado`) en el modelo objetivo TO-BE (`RN-FIJ-080`):

![Filtros y Grilla Principal](assets/Filtros%20y%20Grilla%20principal.png)

*Figura 1: Panel de filtros (`Sub Proyecto`, `EECC`, `Fase 2026`, `Zonal`), utilidades (`Imprimir`, `Pantalla completa`, `Excel`, `CSV`, buscador) y grilla de órdenes pre-canceladas.*
