---
id: "HU-FIJ-037"
title: "Especificación Funcional: Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-034"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-037 — Especificación Funcional: Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONFIRMAR COTIZACIÓN` (`/getBandejaValidCotizacion`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-037.md](HU-FIJ-037.md) | [HU-FIJ-037-tecnica.md](HU-FIJ-037-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — operador exclusivo de validación de cotizaciones Sisegos),
* **Quiero:** Ingresar de forma exclusiva a la consola `CONFIRMAR COTIZACIÓN`, visualizar automáticamente en la carga inicial todos los expedientes en estado `PDT CONFIRMACIÓN` sin necesidad de accionar `CONSULTAR`, refinar la búsqueda mediante los 3 filtros superiores (`SUB PROYECTO` con `EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `EECC` con buscador interno y `JEFATURA` con buscador interno) accionando `CONSULTAR`, y operar la grilla paginada de 12 columnas con buscador rápido `"Buscar registros..."`, selector de paginación (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación a `Excel (.xlsx)` / `CSV (.csv)`,
* **Para:** Centralizar, priorizar y auditar con segregación estricta de funciones (`SOD-FIJ-001`) la cola de cotizaciones individuales remitidas por las Empresas Colaboradoras antes de inspeccionar sus adjuntos (`HU-FIJ-297`) o emitir el dictamen hacia Web Smart o rollback a `PDT COTIZACIÓN` (`HU-FIJ-298`).

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Una vez que una Empresa Colaboradora (EECC) registra y envía una cotización individual de Sisego con sus 3 archivos obligatorios (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`) desde `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-034`), el expediente transiciona al estado **`PDT CONFIRMACIÓN`** y queda en cola para validación exclusiva del Gestor de Integratel (TDP) antes de su transmisión formal hacia la plataforma externa **Web Smart** (`sisego web`).

* **Comportamiento Funcional Corroborado en Pantalla Real:**
  * **Carga inicial automática predeterminada:** Al abrir `CONFIRMAR COTIZACIÓN`, el sistema recupera y despliega inmediatamente la grilla de 12 columnas con los registros en estado `PDT CONFIRMACIÓN` sin exigir pulsar previamente `CONSULTAR`, manteniendo los 3 selectores superiores vacíos para mostrar toda la cola vigente.
  * **Segregación estricta de funciones (`SOD-FIJ-001`):** Solo los usuarios autenticados de Integratel (TDP) autorizados acceden a esta consola; cualquier intento de acceso por personal de Empresa Colaboradora (EECC) es bloqueado de inmediato.
  * **Integridad económica de importes (`RN-FIJ-019`):** Las columnas `COSTO MAT`, `COSTO MO` y `TOTAL` muestran importes enteros exactos consolidados desde la cotización individual cumpliendo `TOTAL = COSTO MAT + COSTO MO` (ej. `5053 + 14338 = 19391`, `12633 + 22037 = 34670`, `23426 + 36821 = 60247`, `10161 + 13093 = 23254`).
  * **Múltiples códigos `CL` asociados a un mismo `SISEGO`:** Un mismo código `SISEGO` (ej. `2026-12-385651` o `2026-12-385660`) puede presentar distintas solicitudes `CODIGO` (`CL-487642` y `CL-587643`; `CL-887653` y `CL-387654`), cada una listada como fila independiente con su propio monto y acciones.
  * **Normalización ortográfica To-Be:** En la pantalla As-Is figuran las etiquetas `CODIGO`, `FECHA CREACION.` y el valor de celda `PDT CONFIRMACION` sin tildes ni punto normalizado; en To-Be se homologan respectivamente a `CÓDIGO`, `FECHA CREACIÓN` y `PDT CONFIRMACIÓN`.
* **Dentro del Alcance:**
  * Control de acceso exclusivo TDP (`SOD-FIJ-001`) y validación de sesión vigente.
  * Carga inicial automática de la cola `PDT CONFIRMACIÓN` paginada por defecto en `15 Registros`.
  * Panel de 3 filtros superiores opcionales y combinables (`SUB PROYECTO`, `EECC`, `JEFATURA`) con disparador `CONSULTAR`.
  * Grilla de 12 columnas exactas con ordenamiento, buscador rápido `"Buscar registros..."`, selector de paginación (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)`.
  * Renderizado y habilitación de los 4 botones disparadores de la columna `ACCIÓN` por fila (`btnConfirmarAprobar`, `btnRechazar`, `btnDescargarZip`, `btnVerDetalle`).
* **Fuera del Alcance:**
  * El contenido interno de las 3 secciones (29 campos) del modal de solo lectura `"DETALLE COTIZACIÓN"` y la descarga del paquete comprimido `.zip` con los 3 sustentos (cubiertos en `HU-FIJ-297`).
  * La ejecución de los modales transaccionales de Confirmación (transmisión hacia Web Smart) y de Rechazo con observación obligatoria como rollback a `PDT COTIZACIÓN` (cubiertos en `HU-FIJ-298`).

### 2.2 Matriz de Controles de Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `pnlFiltrosValidacionSisego` | Contenedor de Filtros | Sí | Aloja el formulario de filtros superiores y el botón ejecutor. | Visible desde el ingreso sin ocultar la grilla precargada. |
| `frmFiltrosValidacionSisego` | Formulario Reactivo | Sí | Agrupa los 3 filtros literales superiores y dispara la re-consulta (`onSubmit`). | Mantiene la selección vigente; no exige interacción previa para la carga inicial automática. |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SUB PROYECTO` (`onChange`). | Lista cerrada a las 3 opciones comerciales: `EMPRESAS`, `NEGOCIO`, `MAYORISTA` (más opción vacía "Todos"). |
| `cboEecc` | Selector con Buscador | No | Filtro literal `EECC` (`onChange`). | Lista con buscador interno de Empresas Colaboradoras activas de Planta Fija (`AP WIRELESS`, `ATC`, `ATP`, `CAMPERU`, `DOMINION`, `TECHTRONIC`, etc.). |
| `cboJefatura` | Selector con Buscador | No | Filtro literal `JEFATURA` (`onChange`). | Lista con buscador interno de jefaturas territoriales (`AREQUIPA`, `CHICLAYO`, `CHIMBOTE`, `LIMA`, `TARAPOTO`, `TRUJILLO`, `TUMBES`, etc.). |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado `"CONSULTAR"` (`onClick`). | Muestra `spnCargaConsulta`, evita envíos duplicados en vuelo y refresca `tblConfirmarCotizacion` con los filtros activos. |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtra dinámicamente en vivo (debounce 300 ms) sobre las columnas visibles (`CODIGO`, `SUBPROYECTO`, `SISEGO`, `EECC`, `MDF`, `JEFATURA`, etc.). |
| `cboPaginacion` | Selector de Paginación | Sí | Configura la cantidad de filas visibles por página (`onChange`). | Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` | Botón Utilitario | No | Abre la vista de impresión del conjunto visible (`onClick`). | Genera salida estructurada excluyendo menús de navegación y la columna operativa de botones. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el contenedor de la grilla de 12 columnas para revisión cómoda de importes y fechas. |
| `btnExportExcel` | Botón Utilitario | No | Exporta el conjunto consultado a `Excel (.xlsx)` (`onClick`). | Descarga planilla `.xlsx` con las columnas informativas respetando los filtros vigentes. |
| `btnExportCsv` | Botón Utilitario | No | Exporta el conjunto consultado a `CSV (.csv)` (`onClick`). | Descarga archivo `.csv` en codificación UTF-8 con las columnas informativas vigentes. |
| `spnCargaConsulta` | Indicador de Progreso | No | Retroalimentación durante la carga inicial automática y re-consultas. | Activo mientras el servicio retorna el resultado solicitado. |
| `tstNotificacionAlerta` | Notificación de Sistema | No | Despliega mensajes de sesión expirada, bloqueo SoD o consulta vacía. | Presenta los textos oficiales `MSG-FIJ-791`, `MSG-FIJ-792` y `MSG-FIJ-793`. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblConfirmarCotizacion` — 12 Columnas Exactas)

| N° | Cabecera Oficial | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | `btnConfirmarAprobar`, `btnRechazar`, `btnDescargarZip`, `btnVerDetalle` | 4 controles operativos por fila | (1) `btnConfirmarAprobar`: abre el modal de confirmación para envío a Web Smart (`HU-FIJ-298`). (2) `btnRechazar`: abre el modal de rechazo con observación obligatoria para rollback a `PDT COTIZACIÓN` (`HU-FIJ-298`). (3) `btnDescargarZip`: dispara la descarga del paquete `.zip` con los 3 sustentos (`HU-FIJ-297`). (4) `btnVerDetalle`: abre el modal de solo lectura `"DETALLE COTIZACIÓN"` (`HU-FIJ-297`). |
| **2** | **`CODIGO`** *(To-Be: `CÓDIGO`)* | `lblCodigo` | Alfanumérico (solo lectura) | Código `CL` identificador de solicitud (ej. `CL-487642`, `CL-587643`, `CL-587632`, `CL-187679`, `CL-887653`, `CL-387654`). |
| **3** | **`SUBPROYECTO`** | `lblSubproyecto` | Texto (solo lectura) | Subproyecto comercial (`EMPRESAS`, `NEGOCIO` o `MAYORISTA`). |
| **4** | **`SISEGO`** | `lblSisego` | Alfanumérico (solo lectura) | Código identificador del proyecto/estudio Sisego (ej. `2026-12-385651`, `2026-12-385696`, `2026-12-385714`, `2026-12-385660`). |
| **5** | **`EECC`** | `lblEecc` | Texto (solo lectura) | Razón social de la Empresa Colaboradora que formuló la cotización (ej. `DOMINION`, `TECHTRONIC`). |
| **6** | **`MDF`** | `lblMdf` | Código técnico (solo lectura) | Código de la central telefónica o nodo MDF asociado (ej. `ARAR`, `LACH`, `HIU1`, `LIU0`). |
| **7** | **`JEFATURA`** | `lblJefatura` | Texto (solo lectura) | Jefatura territorial asignada (ej. `AREQUIPA`, `CHICLAYO`, `LIMA`). |
| **8** | **`COSTO MAT`** | `lblCostoMat` | Numérico (solo lectura) | Importe de materiales cotizado (ej. `5053`, `12633`, `23426`, `10161`, `46310`). Presentado como entero sin decimales (`RN-FIJ-019`). |
| **9** | **`COSTO MO`** | `lblCostoMo` | Numérico (solo lectura) | Importe de mano de obra cotizado (ej. `14338`, `22037`, `36821`, `13093`, `64714`). Presentado como entero sin decimales (`RN-FIJ-019`). |
| **10** | **`TOTAL`** | `lblTotal` | Numérico (solo lectura) | Sumatoria consolidada `COSTO MAT + COSTO MO` (ej. `19391`, `34670`, `60247`, `23254`, `111024`) (`RN-FIJ-019`). |
| **11** | **`FECHA CREACION.`** *(To-Be: `FECHA CREACIÓN`)* | `lblFechaCreacion` | Fecha y hora (`YYYY-MM-DD HH:MM:SS`) | Marca temporal de registro en Plan Obra 2.0 (ej. `2026-12-18 10:16:43`, `2026-12-18 10:42:29`, `2026-12-17 11:57:58`). |
| **12** | **`ESTADO`** | `bdgEstado` | Indicador de Estado | En pantalla As-Is figura como `PDT CONFIRMACION`; en To-Be se homologa a `PDT CONFIRMACIÓN`. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 7 Perfiles SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `CONFIRMAR COTIZACIÓN` (Permiso oficial `187` — *Bandeja Validación Cotización Sisegos*, agrupado bajo *Cotización*), los únicos 7 perfiles autorizados pertenecen a Integratel (TDP):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | **Gestor TDP (Principal)** | `fija:cotizacion_sisego:validate` | **Operador Principal:** Visualiza la cola automática `PDT CONFIRMACIÓN`, filtra por subproyecto/EECC/jefatura, exporta reportes y selecciona acciones de auditoría (`HU-FIJ-297`) o dictamen (`HU-FIJ-298`). |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Consulta y prioriza cotizaciones zonales en `PDT CONFIRMACIÓN` para revisión y emisión de dictamen vinculante. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Soporte técnico operativo en verificación de cola pendiente, importes cotizados y seguimiento de expedientes. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Supervisión ejecutiva de la cola de validación, exportación de cartera y control de cotizaciones de alto monto. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Revisión técnica de propuestas de Planta Externa / HFC asociadas a enlaces Sisegos pendientes de confirmación. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:cotizacion_sisego:validate` | Soporte transversal del flujo de validación y verificación de consistencia de expedientes pendientes. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría transversal de la cola de confirmación y atención de incidencias operativas. |

### 3.2 Matriz de Segregación de Funciones (SoD — `SOD-FIJ-001`)

* **Exclusividad Absoluta de Integratel TDP (`RN-GLO-002` / `SOD-FIJ-001`):** Ningún perfil de Empresa Colaboradora (EECC), incluyendo `TERRITORIO_INGENIERIA_CONTRATAS`, posee visibilidad en el menú ni permiso de acceso a `/getBandejaValidCotizacion`. Con ello se garantiza que quien formula la cotización (`HU-FIJ-034`) jamás pueda acceder a la bandeja donde se confirma hacia Web Smart o se rechaza.
* **Control Perimetral de Acceso (`RN-GLO-001`):** Cualquier intento de navegación directa o consumo del servicio por un perfil EECC o un usuario TDP sin los scopes `fija:cotizacion_sisego:validate` / `fija:admin:soporte` es rechazado con `MSG-FIJ-792`.
* **Continuidad de Responsabilidades en Historias Derivadas:** Desde esta bandeja el Gestor TDP navega hacia la inspección documental (`HU-FIJ-297`) o el dictamen transaccional (`HU-FIJ-298`) preservando la misma política SoD.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige sesión autenticada vigente y scope `fija:cotizacion_sisego:validate` (o `fija:admin:soporte`) con atributo de actor igual a `TDP` y segmento `FIJA`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Segregación de Funciones (`SOD-FIJ-001`) | Prohibición total de acceso y operación a usuarios de Empresas Colaboradoras (EECC) para evitar auto-confirmación de cotizaciones propias. | Seguridad / SoD |
| `RN-FIJ-001` | Carga Inicial Automática en `PDT CONFIRMACIÓN` | Al abrir `CONFIRMAR COTIZACIÓN`, el sistema carga automáticamente todos los expedientes en estado `PDT CONFIRMACIÓN` paginados en `15 Registros` sin exigir pulsar `CONSULTAR`. | Negocio / UX |
| `RN-FIJ-019` | Consistencia de Importes Económicos | Las columnas `COSTO MAT`, `COSTO MO` y `TOTAL` presentan fielmente los montos consolidados de la cotización individual verificando la sumatoria exacta `TOTAL = COSTO MAT + COSTO MO`. | Integridad |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-791` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para continuar."` | Expiración de sesión al ingresar, consultar o exportar en la consola. |
| `MSG-FIJ-792` | Seguridad | `"Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos."` | Intento de acceso por usuario EECC (`SOD-FIJ-001`) o usuario sin permiso autorizado. |
| `MSG-FIJ-793` | Informativo | `"No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados."` | Consulta inicial o filtrada que no retorna registros coincidentes. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Exclusivo Gestor TDP y Control SoD"]
        A(["🟢 Inicio: Usuario accede a CONFIRMAR COTIZACIÓN"]) --> B{"¿Sesión activa?"}
        B -- "No" --> C["🔴 Redirigir a Login: MSG-FIJ-791"]
        B -- "Sí" --> D{"¿Actor TDP y scope autorizado (SOD-FIJ-001)?"}
        D -- "No / Perfil EECC" --> E["🔴 Bloqueo de Acceso: MSG-FIJ-792"]
        D -- "Sí" --> F["Disparar carga inicial automática de cola PDT CONFIRMACIÓN"]
    end

    subgraph S2 ["2. Visualización Inicial y Filtrado Multicriterio"]
        F --> G{"¿Existen cotizaciones en PDT CONFIRMACIÓN?"}
        G -- "No" --> H["Limpiar cuerpo de grilla y mostrar MSG-FIJ-793"]
        G -- "Sí" --> I["Renderizar grilla de 12 columnas ('15 Registros' + Buscar registros + Imprimir / Pantalla Completa / Excel / CSV)"]
        I --> J{"¿Refinar búsqueda con filtros superiores?"}
        J -- "Sí" --> K["Seleccionar SUB PROYECTO / EECC / JEFATURA y accionar CONSULTAR (btnConsultar)"]
        K --> G
    end

    subgraph S3 ["3. Operación de Grilla y Derivación desde ACCIÓN"]
        J -- "No" --> L{"¿Acción seleccionada por el Gestor TDP?"}
        L -- "Buscar / Paginar / Exportar" --> M["Filtrar en vivo con txtBuscarRegistros, cambiar cboPaginacion o exportar .xlsx / .csv"]
        M --> I
        L -- "Ver Detalle / Descargar ZIP" --> N(["🟢 Fin: Continuación en Auditoría Documental (HU-FIJ-297)"])
        L -- "Confirmar / Rechazar" --> O(["🟢 Fin: Continuación en Dictamen Transaccional (HU-FIJ-298)"])
    end

    C --> P(["🔴 Fin: Sesión Expirada"])
    E --> Q(["🔴 Fin: Acceso Denegado SoD"])
    H --> K
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado de Carga Inicial Automática:** Al montar la pantalla `CONFIRMAR COTIZACIÓN`, el sistema despliega inmediatamente el panel superior `pnlFiltrosValidacionSisego` (con los 3 selectores `cboSubProyecto`, `cboEecc`, `cboJefatura` vacíos y `btnConsultar`), activa el indicador `spnCargaConsulta` y puebla automáticamente la grilla `tblConfirmarCotizacion` con los registros en estado `PDT CONFIRMACIÓN` paginados en `15 Registros`.
* **Estado con Resultados:** Muestra la barra utilitaria superior (`txtBuscarRegistros`, `cboPaginacion`, `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv`) y la tabla de 12 columnas exactas con sus 4 controles operativos en `ACCIÓN` (`btnConfirmarAprobar`, `btnRechazar`, `btnDescargarZip`, `btnVerDetalle`), montos enteros exactos y barra de desplazamiento vertical/horizontal responsiva.
* **Estado Consultando / Filtrando:** Al accionar `btnConsultar`, deshabilita temporalmente el botón principal y muestra `spnCargaConsulta` hasta recibir el nuevo conjunto filtrado, evitando peticiones concurrentes duplicadas.
* **Estado Sin Resultados:** Limpia el cuerpo de la tabla y presenta la notificación informativa `MSG-FIJ-793` preservando las selecciones activas en los 3 filtros para permitir su ajuste inmediato.
* **Estado Sesión Expirada / Bloqueo SoD:** Bloquea el acceso y despliega `MSG-FIJ-791` (redirigiendo a autenticación) o `MSG-FIJ-792` (impidiendo la carga de la consola a perfiles EECC o no autorizados).

---

## 7. Escenarios Operativos de Referencia

1. **Priorización Territorial al Inicio de Jornada:** Un Gestor TDP (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`) ingresa a `CONFIRMAR COTIZACIÓN`; sin pulsar `CONSULTAR`, visualiza de inmediato en la carga inicial expedientes pendientes como `CL-487642` (`EMPRESAS`, `DOMINION`, `AREQUIPA`, `COSTO MAT = 5053`, `COSTO MO = 14338`, `TOTAL = 19391`) y `CL-587632` (`EMPRESAS`, `TECHTRONIC`, `CHICLAYO`, `TOTAL = 60247`).
2. **Filtrado Combinado y Exportación para Comité de Costos:** El Jefe de Ingeniería (`TERRITORIO_INGENIERIA_JEFE`) selecciona `SUB PROYECTO = EMPRESAS`, `EECC = TECHTRONIC` y `JEFATURA = LIMA`, acciona `CONSULTAR`, revisa en pantalla completa las cotizaciones de mayor importe (`CL-887653` por `111024`, `CL-387654` por `138348`) y exporta la lista filtrada en `Excel (.xlsx)` y `CSV (.csv)`.
3. **Búsqueda Rápida y Ajuste de Paginación:** Un gestor de soporte digita `CL-187679` en `"Buscar registros..."` para localizar de forma inmediata la cotización de `NEGOCIO` en `LIMA` (`TOTAL = 23254`), y luego limpia el buscador y amplía `cboPaginacion` a `30` registros para continuar revisando la cola.
4. **Intento de Acceso por Usuario EECC (`SOD-FIJ-001`):** Un usuario de contrata (`TERRITORIO_INGENIERIA_CONTRATAS`) intenta ingresar por URL directa a `/getBandejaValidCotizacion`; el sistema bloquea la vista y muestra `MSG-FIJ-792`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-037 @cotizacion @confirmar_cotizacion
Característica: Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización
  Como Gestor de Integratel (TDP) autorizado
  Quiero visualizar automáticamente la cola PDT CONFIRMACIÓN, filtrarla por subproyecto, EECC o jefatura y exportar resultados
  Para centralizar y auditar con segregación SoD las cotizaciones individuales antes de inspeccionar adjuntos o emitir dictamen

  @smoke @happy_path
  Escenario: Carga inicial automática de registros PDT CONFIRMACIÓN y filtrado multicriterio para Gestor TDP
    Dado que un Gestor de Integratel (TDP) con rol "TERRITORIO_INGENIERIA_SISEGOS_GESTOR" y scope "fija:cotizacion_sisego:validate" accede a "CONFIRMAR COTIZACIÓN"
    Cuando finaliza la carga inicial de la pantalla sin presionar "btnConsultar"
    Entonces el sistema despliega automáticamente "tblConfirmarCotizacion" con exactamente 12 columnas mostrando los registros en estado "PDT CONFIRMACIÓN"
    Y "cboPaginacion" se encuentra inicializado en "15 Registros"
    Y cada fila exhibe en la columna "ACCIÓN" los 4 botones ("btnConfirmarAprobar", "btnRechazar", "btnDescargarZip", "btnVerDetalle")
    Y los valores numéricos cumplen exactamente "TOTAL = COSTO MAT + COSTO MO"
    Cuando selecciona "EMPRESAS" en "cboSubProyecto", "DOMINION" en "cboEecc" y "AREQUIPA" en "cboJefatura" y pulsa "btnConsultar"
    Entonces la grilla se actualiza con los registros coincidentes habilitando exportación a Excel y CSV.

  @negative @validation
  Escenario: Consulta sin resultados coincidentes para la combinación de filtros ingresada
    Dado que el Gestor TDP se encuentra en "CONFIRMAR COTIZACIÓN"
    Cuando selecciona una combinación de "cboSubProyecto", "cboEecc" y "cboJefatura" sin cotizaciones pendientes y pulsa "btnConsultar"
    Entonces el sistema limpia el cuerpo de "tblConfirmarCotizacion"
    Y muestra el mensaje informativo "MSG-FIJ-793": "No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados."

  @negative @business_rule
  Escenario: Bloqueo estricto SoD (SOD-FIJ-001) ante intento de acceso por usuario de Empresa Colaboradora (EECC)
    Dado que un usuario autenticado pertenece a una Empresa Colaboradora con atributo "custom:tipo_actor" igual a "EECC"
    Cuando intenta navegar a la bandeja "CONFIRMAR COTIZACIÓN" o consumir el servicio de consulta
    Entonces el sistema rechaza el acceso con HTTP 403 Forbidden
    Y despliega el mensaje oficial "MSG-FIJ-792".

  @negative @security
  Escenario: Bloqueo ante caducidad de sesión activa al consultar o exportar
    Dado que el Gestor TDP mantiene abierta la consola "CONFIRMAR COTIZACIÓN" con su sesión expirada
    Cuando acciona "btnConsultar" o intenta exportar la grilla
    Entonces el sistema interrumpe la operación con HTTP 401 Unauthorized
    Y despliega el mensaje oficial "MSG-FIJ-791".

  @alternative @cancel
  Escenario: Limpieza del buscador rápido interno restaurando la cola PDT CONFIRMACIÓN
    Dado que el Gestor TDP digitó "CL-487642" en "txtBuscarRegistros" acotando visualmente la grilla
    Cuando limpia el texto ingresado en "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
    Entonces la grilla restaura inmediatamente todos los registros obtenidos en la consulta vigente sin alterar ningún estado.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Pantalla Principal: Filtros Superiores y Grilla Precargada (`CONFIRMAR COTIZACIÓN`)
![Filtros y grilla principal - CONFIRMAR COTIZACIÓN](assets/Filtros%20y%20grilla%20principal.png)

* **Hallazgos Corroborados en la Evidencia:**
  * Título literal `CONFIRMAR COTIZACIÓN`, 3 filtros superiores (`SUB PROYECTO`, `EECC`, `JEFATURA`) sin selección inicial y botón ejecutor `CONSULTAR`.
  * Carga inicial automática de la grilla de 12 columnas (`ACCIÓN`, `CODIGO`, `SUBPROYECTO`, `SISEGO`, `EECC`, `MDF`, `JEFATURA`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `FECHA CREACION.`, `ESTADO`) con registros en `PDT CONFIRMACION` sin requerir accionar `CONSULTAR`.
  * Barra utilitaria con buscador rápido `"Buscar registros..."`, selector `"15 Registros"`, Impresión, Pantalla Completa y Descarga/Exportación (`Excel` / `CSV`).
  * Exactitud aritmética corroborada en todos los registros visibles (`5053 + 14338 = 19391`, `12633 + 22037 = 34670`, `23426 + 36821 = 60247`, `10161 + 13093 = 23254`, `46310 + 64714 = 111024`, `61470 + 76878 = 138348`, `61702 + 102608 = 164310`) y 4 controles operativos en `ACCIÓN` por cada fila.
  * Normalización ortográfica To-Be identificada: `CODIGO` → `CÓDIGO`, `FECHA CREACION.` → `FECHA CREACIÓN` y `PDT CONFIRMACION` → `PDT CONFIRMACIÓN`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC), `HU-FIJ-034` (Formulario de Cotización Individual que sitúa los expedientes en `PDT CONFIRMACIÓN` con los 3 sustentos obligatorios).
* **Historias Relacionadas:** `HU-FIJ-033` (Bandeja Cotización Individual `/getBandejaCotizacionIndividual`), `HU-FIJ-297` (Modal `DETALLE COTIZACIÓN` de 3 secciones / 29 campos y descarga de evidencias `.zip`), `HU-FIJ-298` (Dictamen de Confirmación hacia Web Smart y Rechazo como rollback a `PDT COTIZACIÓN`).
* **Flujo Origen y Upstream:** [cotizacion-bandeja_validacion_cotizacion_sisegos.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md) y [bandeja_cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso exclusivo Integratel TDP (7 perfiles SSOT) y exclusión mandatoria EECC (`SOD-FIJ-001`) documentados en la Sección 3.
- [x] Carga inicial automática en `PDT CONFIRMACIÓN`, 3 filtros superiores y 12 columnas exactas corroboradas contra evidencia visual real.
- [x] Consistencia aritmética (`TOTAL = COSTO MAT + COSTO MO`) y 4 controles operativos de `ACCIÓN` especificados sin invadir el alcance de `HU-FIJ-297` ni `HU-FIJ-298`.
- [x] Cero referencias a entidades físicas de almacenamiento, sintaxis técnica ni detalles estéticos o colores de interfaz.
- [x] Cero rutas absolutas; evidencia visual enlazada de forma 100% relativa (`assets/Filtros%20y%20grilla%20principal.png`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-037` a partir de `HU-FIJ-037-input.md`, flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` y evidencia corroborada (`Filtros y grilla principal.png`). |
