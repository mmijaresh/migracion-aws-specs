---
id: "HU-FIJ-033"
title: "Especificación Funcional: Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-026"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-033 — Especificación Funcional: Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `COTIZACIÓN INDIVIDUAL` (`/getBandejaCotizacionIndividual`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-033.md](HU-FIJ-033.md) | [HU-FIJ-033-tecnica.md](HU-FIJ-033-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC) como actor operativo responsable principal, o Gestor de Integratel (TDP) en rol de seguimiento y auditoría,
* **Quiero:** Consultar y filtrar los estudios/proyectos Sisegos en la bandeja `COTIZACIÓN INDIVIDUAL` mediante los 5 filtros superiores literales (`SUB PROYECTO` cerrado a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`, `SITUACIÓN`, `EECC`, `JEFATURA` y `STATUS BANDEJA CONFIRMACIÓN`) accionando `CONSULTAR`, visualizar la grilla paginada de 19 columnas con buscador rápido `"Buscar registros..."`, paginador configurable (`15 Filas`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `.csv`/`.xlsx`, identificar las acciones contextuales en la columna `ACCIÓN` (acceso al formulario de cotización en `PDT COTIZACIÓN`, ausencia de edición en `PDT CONFIRMACIÓN` y `PDT APROBACIÓN`, o detalle de rechazo interno) y monitorear el avance hacia Web Smart,
* **Para:** Gestionar oportunamente la cartera de Sisegos pendientes de cotización, auditar las observaciones de rechazo emitidas por el Gestor TDP en la *Bandeja Validación Cotización Sisegos* y dar trazabilidad completa hasta la aprobación externa con generación de ItemPlan.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Las solicitudes comerciales de Sisegos de los subproyectos `EMPRESAS`, `NEGOCIO` y `MAYORISTA` ingresan al flujo de cotización individual para ser valorizadas por la Empresa Colaboradora (EECC), revisadas internamente por el Gestor de Integratel (TDP) en la *Bandeja Validación Cotización Sisegos* y remitidas finalmente a la plataforma externa **Web Smart**. La bandeja `COTIZACIÓN INDIVIDUAL` centraliza la gestión de la cola `PDT COTIZACIÓN`, el seguimiento tras el envío (`PDT CONFIRMACIÓN`), la visualización de rechazos internos con su sustento y el avance hacia `PDT APROBACIÓN`.

* **Comportamiento Funcional por Estado (Corroborado en Pantalla Real):**
  * **Carga inicial sin precarga de tabla:** Al ingresar al módulo se muestran únicamente los 5 filtros superiores y el botón `CONSULTAR`; la grilla de 19 columnas y su barra utilitaria se despliegan únicamente tras accionar `CONSULTAR`.
  * **`PDT COTIZACIÓN`:** Habilita el control de edición (`btnEditarCotizacion`) en la columna `ACCIÓN` (solo para EECC) para abrir el formulario de cotización (`HU-FIJ-034`), muestra `COSTO MAT = 0`, `COSTO MO = 0`, `BANDEJA = BANDEJA EECC`, y mantiene vacías `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`.
  * **`PDT CONFIRMACIÓN`:** Retira el control de edición en `ACCIÓN`; `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` permanecen vacías mientras el Gestor TDP no atienda el expediente en la *Bandeja Validación Cotización Sisegos*.
  * **`Rechazado en Bandeja de Confirmación`:** Cuando el Gestor TDP rechaza la cotización en validación, `BAND. CONFIRMACIÓN` muestra `Rechazado en Bandeja de Confirmación` y la columna `ACCIÓN` exhibe el **usuario**, **fecha** y **observación** del rechazo.
  * **`PDT APROBACIÓN`:** Sin control de edición en `ACCIÓN`; exhibe `COSTO MAT` y `COSTO MO` valorizados (ej. `4800` / `5063`), `BANDEJA` como `BANDEJA EECC` o **`BANDEJA ROBOT`**, `FECHA ENVIO COTIZACIÓN` poblada, `USUARIO ENVIO COTIZACIÓN` con el operador (ej. `KATY`, `LUIS FERNANDO`) o **`ROBOT COTIZACION`**, y `BAND. CONFIRMACIÓN` en `Aprobado en Bandeja de Confirmación` (o vacía en registros procesados por `BANDEJA ROBOT` / históricos). En celda As-Is `ESTADO` aparece sin tilde (`PDT APROBACION`), homologándose en To-Be a `PDT APROBACIÓN`.
* **Dentro del Alcance:**
  * Control de acceso dual (EECC como actor operativo principal con aislamiento por contrata + Gestor TDP en seguimiento).
  * Panel de 5 filtros superiores literales y botón ejecutor `CONSULTAR`.
  * Grilla paginada de 19 columnas exactas con buscador rápido `"Buscar registros..."`, selector `"15 Filas"` (`30`, `45`, `Todo`), impresión, pantalla completa y exportación `.xlsx`/`.csv`.
  * Acciones contextuales de la columna `ACCIÓN`, consultas rápidas informativas en `CODIGO` y `SISEGO`, y trazabilidad post-confirmación.
* **Fuera del Alcance:**
  * El diligenciamiento de los 24 campos, reglas automáticas `INC(PMA)`, carga de 3 adjuntos y envío del Formulario de Cotización Individual (`HU-FIJ-034`).
  * La confirmación hacia Web Smart o rechazo interno ejecutado por el Gestor TDP (pertenece a la *Bandeja Validación Cotización Sisegos*, `HU-FIJ-037` / `HU-FIJ-297` / `HU-FIJ-298`).
  * La consulta histórica de Sisegos de Planta Interna PIN de solo lectura (`HU-FIJ-295` / `HU-FIJ-296`).

### 2.2 Matriz de Controles de Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmFiltrosCotizacionIndividual` | Formulario Reactivo | Sí | Agrupa los 5 filtros literales y dispara la consulta (`onSubmit`). | Mantiene el estado activo de filtros sin recargar la página. |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SUB PROYECTO` (`onChange`). | Lista cerrada estrictamente a **3 opciones**: `EMPRESAS`, `NEGOCIO`, `MAYORISTA` (más opción vacía "Todos"). |
| `cboSituacion` | Selector con Buscador | No | Filtro literal `SITUACIÓN` (`onChange`). | Buscador interno con **3 opciones exactas**: `PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`. |
| `cboEecc` | Selector Desplegable | No | Filtro literal `EECC` (`onChange`). | Lista EECC de Planta Fija (`COBRA`, `COMFICA`, `DOMINION`, `EZENTIS`, `LARI`, `LITEYCA`, etc.). Fijo y bloqueado a su empresa en sesiones EECC (`RN-FIJ-017`). |
| `cboJefatura` | Selector Desplegable | No | Filtro literal `JEFATURA` (`onChange`). | Lista jefaturas territoriales (`LIMA`, `CUSCO`, `AREQUIPA`, `HUANUCO`, `HUARAZ`, `PUNO`, `HUANCAYO`, etc.). |
| `cboStatusBandejaConfirmacion` | Selector Desplegable | No | Filtro literal `STATUS BANDEJA CONFIRMACIÓN` (`onChange`). | Filtra por resultado de validación interna (`Aprobado en Bandeja de Confirmación`, `Rechazado en Bandeja de Confirmación`). |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado `"CONSULTAR"` (`onClick`). | Muestra `spnCargaConsulta`, bloquea clics duplicados y renderiza `tblCotizacionIndividual`. |
| `txtBuscarRegistros` | Input de Búsqueda | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en tiempo real (debounce 300 ms) sobre las 19 columnas visibles. |
| `cboPaginacion` | Selector de Paginado | Sí | Controla filas por página (`onChange`). | Inicializado en **`"15 Filas"`**, ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` | Botón Utilitario | No | Vista de impresión limpia (`onClick`). | Imprime el conjunto filtrado activo excluyendo menús laterales y controles interactivos. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el contenedor de las 19 columnas para auditoría cómoda. |
| `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Exportación en formatos `.xlsx` y `.csv` (`onClick`). | Descarga el dataset consultado en UTF-8 respetando el aislamiento por rol. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblCotizacionIndividual` — 19 Columnas Exactas)

| N° | Cabecera Oficial | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | `btnEditarCotizacion` / `lblDetalleRechazo` | Acción contextual / texto | En `PDT COTIZACIÓN` (solo EECC): botón de edición hacia `HU-FIJ-034`. Ante rechazo interno: despliega usuario, fecha y observación del Gestor TDP (`RN-FIJ-026`). Vacío en `PDT CONFIRMACIÓN` y `PDT APROBACIÓN`. |
| **2** | **`CODIGO`** | `lblCodigo` / `btnConsultarCodigo` | Alfanumérico + consulta rápida | Ej. `CL-480672`. Código comercial `CL` con disparador de consulta informativa rápida. |
| **3** | **`SUBPROYECTO`** | `lblSubproyecto` | Texto | `EMPRESAS`, `NEGOCIO` o `MAYORISTA`. |
| **4** | **`SISEGO`** | `lblSisego` / `btnConsultarSisego` | Alfanumérico + consulta rápida | Ej. `2025-05-359071`. Identificador Sisego con disparador de consulta informativa rápida. |
| **5** | **`EECC`** | `lblEecc` | Texto | Razón social de la contrata (`COBRA`, `COMFICA`, `DOMINION`, `EZENTIS`, `LARI`, `LITEYCA`). |
| **6** | **`MDF`** | `lblMdf` | Código técnico | Ej. `MOU1`, `CUCU`, `PUJU`, `CRU0`, `JUHC`, `MA`. |
| **7** | **`DISTRITO`** | `lblDistrito` | Texto | Ej. `SANTIAGO DE SURCO`, `CUSCO`, `WANCHAQ`, `JULIACA`, `CHORRILLOS`, `CHILCA`, `JESUS MARIA`. |
| **8** | **`JEFATURA`** | `lblJefatura` | Texto | Ej. `LIMA`, `CUSCO`, `PUNO`, `HUANCAYO`, `AREQUIPA`, `HUANUCO`, `HUARAZ`. |
| **9** | **`TIPO SISEGO`** | `lblTipoSisego` | Texto | `PRINCIPAL` o `RESPALDO`. |
| **10** | **`COSTO MAT`** | `lblCostoMat` | Numérico / Moneda | Muestra `0` en `PDT COTIZACIÓN`; importe cotizado al avanzar (ej. `4800`, `115`, `1897`, `4008`). |
| **11** | **`COSTO MO`** | `lblCostoMo` | Numérico / Moneda | Muestra `0` en `PDT COTIZACIÓN`; importe cotizado al avanzar (ej. `5063`, `2140`, `6837`, `6586`). |
| **12** | **`CLASIFICACIÓN`** | `lblClasificacion` | Texto | Ej. `Estudio Especial Gris`, `Traslado Interno`, `Estudio de Campo`, `NAP Express`. |
| **13** | **`FECHA CREACION.`** *(To-Be: `FECHA CREACIÓN`)* | `lblFechaCreacion` | Fecha y hora (`YYYY-MM-DD HH:MM:SS`) | Ej. `2025-05-07 00:27:21`. Marca temporal de recepción en PlanObra. |
| **14** | **`BANDEJA`** | `lblBandeja` | Texto | Bandeja operativa actual: `BANDEJA EECC` o `BANDEJA ROBOT`. |
| **15** | **`BAND. CONFIRMACIÓN`** | `bdgBandConfirmacion` | Badge / Texto | `Aprobado en Bandeja de Confirmación` o `Rechazado en Bandeja de Confirmación` (vacío en `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN` sin atender y casos `BANDEJA ROBOT`/históricos). |
| **16** | **`FECHA ENVIO COTIZACIÓN`** | `lblFechaEnvioCotizacion` | Fecha y hora (`YYYY-MM-DD HH:MM:SS`) | Ej. `2020-12-01 18:07:50`. Vacío en `PDT COTIZACIÓN` y `PDT CONFIRMACIÓN`; poblado tras confirmación TDP o proceso robot. |
| **17** | **`USUARIO ENVIO COTIZACIÓN`** | `lblUsuarioEnvioCotizacion` | Texto | Operador (ej. `KATY`, `LUIS FERNANDO`) o `ROBOT COTIZACION`. Vacío en `PDT COTIZACIÓN` y `PDT CONFIRMACIÓN`. |
| **18** | **`ESTADO`** | `bdgEstado` | Badge de Estado | `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN` (en As-Is celda `PDT APROBACION` sin tilde; homologar ortografía en To-Be). |
| **19** | **`PAQUETIZADO`** | `lblPaquetizado` | Indicador | `SI` / `NO`. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: EECC Principal y Gestor TDP Seguimiento)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `COTIZACIÓN INDIVIDUAL` (Permiso DB `182`), los 7 perfiles autorizados son:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC (Principal)** | `fija:cotizacion_sisego:write` | **Operador Principal:** Consulta exclusivamente los Sisegos asignados a su contrata, audita rechazos en `ACCIÓN`, exporta su cartera y accede al formulario de cotización (`HU-FIJ-034`) en registros `PDT COTIZACIÓN`. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Seguimiento y verificación transversal de estados, costos cotizados y trazabilidad de confirmación de Sisegos B2B. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:cotizacion_sisego:read` | Monitoreo operativo de solicitudes Sisego en fases de cotización, confirmación y espera de Web Smart. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Supervisión territorial de cartera de cotizaciones individuales y tiempos de respuesta. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Soporte operativo, verificación de registros (`BANDEJA EECC` / `BANDEJA ROBOT`) y asistencia en incidencias. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Seguimiento gerencial de cartera, plazos y estatus de la bandeja de confirmación. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría transversal de estados, trazabilidad de envíos y soporte técnico de plataforma. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Separación Formulación (EECC) vs. Validación (TDP) (`RN-GLO-002`):** La Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS`) es el único actor habilitado para abrir el formulario de cotización (`btnEditarCotizacion`) desde esta bandeja en registros `PDT COTIZACIÓN`. El Gestor TDP consulta esta vista estrictamente en modo seguimiento, ejecutando la confirmación hacia Web Smart o el rechazo con observación exclusivamente en la *Bandeja Validación Cotización Sisegos* (`/getBandejaValidCotizacion`).
* **Aislamiento de Cartera entre Contratistas (`RN-FIJ-017`):** Los usuarios EECC visualizan `cboEecc` fijado a su propia empresa colaboradora y quedan imposibilitados de consultar o exportar cotizaciones asignadas a otras contratas.
* **Bloqueo Perimetral a Perfiles No Autorizados (`RN-GLO-001`):** Cualquier usuario sin los scopes `fija:cotizacion_sisego:write` o `fija:cotizacion_sisego:read` recibe el bloqueo oficial `MSG-FIJ-762`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC e Inmutabilidad de Claves | Exige sesión autenticada y scope vigente (`fija:cotizacion_sisego:write` o `read`). Los identificadores `CODIGO` (`CL-XXXXXX`) y `SISEGO` son inmutables. | Seguridad / Integridad |
| `RN-GLO-002` | Segregación de Funciones (SoD) en Bandeja | EECC consulta sus registros y accede al formulario de cotización en `PDT COTIZACIÓN`; TDP consulta en seguimiento y dicta validación solo en `/getBandejaValidCotizacion`. | Seguridad / SoD |
| `RN-FIJ-001` | Ciclo de Estados y Visibilidad de `ACCIÓN` | Sin tabla precargada al inicio. `btnEditarCotizacion` aparece exclusivamente en `PDT COTIZACIÓN` (EECC). Al pasar a `PDT CONFIRMACIÓN` desaparece la edición y permanecen vacías las columnas de confirmación/envío hasta atención TDP; tras confirmación TDP pasa a `Aprobado en Bandeja de Confirmación`, actualiza fecha/usuario y transiciona a `PDT APROBACIÓN` (incluyendo registros `BANDEJA ROBOT` / `ROBOT COTIZACION`). | Transición / Negocio |
| `RN-FIJ-017` | Aislamiento por EECC y Filtros Cerrados | `cboSubProyecto` admite exclusivamente `EMPRESAS`, `NEGOCIO` y `MAYORISTA`; `cboSituacion` admite exclusivamente `PDT COTIZACIÓN`, `PDT APROBACIÓN` y `PDT CONFIRMACIÓN`. Sesiones EECC quedan aisladas a su propia contrata. | Seguridad / ABAC |
| `RN-FIJ-026` | Trazabilidad de Rechazo en Bandeja de Confirmación | Todo rechazo emitido por el Gestor TDP en validación actualiza `BAND. CONFIRMACIÓN` a `Rechazado en Bandeja de Confirmación` y expone usuario, fecha y observación en la columna `ACCIÓN`. | Auditoría / Negocio |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-761` | Seguridad | `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."` | Expiración de sesión al navegar o accionar `CONSULTAR`. |
| `MSG-FIJ-762` | Seguridad | `"Acceso denegado: No cuenta con permisos para acceder a la Bandeja Cotización Individual (Sisegos)."` | Intento de acceso sin permiso autorizado o consulta cruzada de otra EECC. |
| `MSG-FIJ-763` | Informativo | `"No se encontraron cotizaciones individuales que coincidan con los filtros ingresados."` | Consulta ejecutada sin registros coincidentes. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Dual y Carga Inicial de Filtros"]
        A(["🟢 Inicio: EECC o Gestor TDP accede a COTIZACIÓN INDIVIDUAL"]) --> B{"¿Sesión activa y scope autorizado?"}
        B -- "No" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-762"]
        B -- "Sí" --> D{"¿El actor es EECC?"}
        D -- "Sí" --> E["Fijar cboEecc a empresa en sesión y mostrar 5 filtros sin grilla precargada"]
        D -- "No (Gestor TDP)" --> F["Habilitar filtros transversales de todas las EECC sin grilla precargada"]
    end

    subgraph S2 ["2. Filtrado Multicriterio y Despliegue de Grilla"]
        E --> G["Seleccionar filtros: SUB PROYECTO (3 opciones), SITUACIÓN (3 opciones), EECC, JEFATURA, STATUS BANDEJA CONFIRMACIÓN"]
        F --> G
        G --> H["Accionar botón CONSULTAR (btnConsultar)"]
        H --> I{"¿Existen registros coincidentes?"}
        I -- "No" --> J["Limpiar grilla y mostrar MSG-FIJ-763"]
        I -- "Sí" --> K["Desplegar grilla de 19 columnas ('15 Filas' + Buscar registros + Imprimir / Full Screen / Excel / CSV)"]
    end

    subgraph S3 ["3. Comportamiento Contextual en Columna ACCIÓN y Seguimiento"]
        K --> L{"¿Estado del registro y perfil?"}
        L -- "PDT COTIZACIÓN + EECC" --> M["Mostrar botón de edición (btnEditarCotizacion) -> Navegar a Formulario (HU-FIJ-034)"]
        L -- "Rechazado en Bandeja de Confirmación" --> N["Exhibir en ACCIÓN: usuario, fecha y observación del Gestor TDP"]
        L -- "PDT CONFIRMACIÓN" --> O["Sin edición; BAND. CONFIRMACIÓN y FECHA/USUARIO ENVIO vacías en espera de TDP"]
        L -- "PDT APROBACIÓN" --> P["Sin edición; mostrar montos, BANDEJA EECC/ROBOT, fecha/usuario envío y estado hacia Web Smart"]
        M --> Q(["🔴 Fin: Continuación en HU-FIJ-034"])
        N --> K
        O --> K
        P --> K
    end

    C --> R(["🔴 Fin: Acceso Denegado"])
    J --> G
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial de Ingreso:** Presenta el título `COTIZACIÓN INDIVIDUAL`, el panel de 5 selectores (`cboSubProyecto`, `cboSituacion`, `cboEecc`, `cboJefatura`, `cboStatusBandejaConfirmacion`) y el botón `btnConsultar`, sin renderizar la grilla hasta que el operador ejecute una consulta explícita.
* **Estado Cargando:** Al pulsar `btnConsultar`, deshabilita el botón y muestra `spnCargaConsulta` evitando solicitudes simultáneas duplicadas.
* **Estado con Resultados:** Renderiza la barra utilitaria (`txtBuscarRegistros`, `cboPaginacion` en `15 Filas`, `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv`) y la tabla `tblCotizacionIndividual` de 19 columnas con scroll horizontal controlado y celdas vacías manejadas limpiamente cuando no aplican al estado.
* **Estado Sin Resultados:** Despliega el aviso informativo `MSG-FIJ-763` preservando los criterios seleccionados para facilitar su ajuste.
* **Estado Sesión Expirada / Acceso Denegado:** Bloquea el acceso mostrando `MSG-FIJ-761` o `MSG-FIJ-762`.

---

## 7. Escenarios Operativos de Referencia

1. **Gestión de Cola Pendiente por EECC:** Un operador de `COBRA` ingresa a `COTIZACIÓN INDIVIDUAL`, verifica su contrata fijada en `cboEecc`, selecciona `SUB PROYECTO = EMPRESAS` y `SITUACIÓN = PDT COTIZACIÓN`, pulsa `CONSULTAR`, localiza `CL-480672` (`COSTO MAT = 0`, `COSTO MO = 0`) y acciona el botón de edición en `ACCIÓN` para pasar al formulario (`HU-FIJ-034`).
2. **Revisión de Rechazo Interno:** La EECC filtra `STATUS BANDEJA CONFIRMACIÓN = Rechazado en Bandeja de Confirmación`, revisa directamente en la columna `ACCIÓN` el usuario, fecha y observación del Gestor TDP y prepara la recotización.
3. **Seguimiento Post-Confirmación y Robot por Gestor TDP:** Un Gestor TDP consulta `SITUACIÓN = PDT APROBACIÓN` sobre `LIMA`, verifica montos cotizados, identifica registros procesados por `BANDEJA EECC` (con `Aprobado en Bandeja de Confirmación`) y por `BANDEJA ROBOT` (`ROBOT COTIZACION`), y exporta la cartera en `.xlsx` o `.csv`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-033 @cotizacion @cotizacion_individual
Característica: Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)
  Como Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) autorizado
  Quiero consultar, filtrar y dar seguimiento a la cartera de Sisegos en COTIZACIÓN INDIVIDUAL
  Para gestionar las cotizaciones pendientes, auditar rechazos internos y monitorear su avance hacia Web Smart

  @smoke @happy_path
  Escenario: Ingreso sin tabla precargada y consulta multicriterio con grilla de 19 columnas para EECC
    Dado que un usuario EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" y scope "fija:cotizacion_sisego:write" accede a "COTIZACIÓN INDIVIDUAL"
    Entonces visualiza inicialmente únicamente los 5 filtros superiores y el botón "CONSULTAR" sin tabla precargada
    Y el selector "cboEecc" permanece fijado a su propia empresa colaboradora
    Cuando selecciona "EMPRESAS" en "cboSubProyecto" y "PDT COTIZACIÓN" en "cboSituacion" y pulsa "btnConsultar"
    Entonces "tblCotizacionIndividual" despliega exactamente 19 columnas paginadas en "15 Filas"
    Y muestra "COSTO MAT" y "COSTO MO" en 0, "BANDEJA" igual a "BANDEJA EECC" y el control de edición ("btnEditarCotizacion") habilitado en "ACCIÓN".

  @happy_path @tracking
  Escenario: Seguimiento post-confirmación del Gestor TDP, registros de robot y visualización de rechazo interno
    Dado que un Sisego fue confirmado por el Gestor TDP en la Bandeja Validación Cotización Sisegos
    Cuando el usuario consulta dicho registro filtrando por "PDT APROBACIÓN"
    Entonces "BAND. CONFIRMACIÓN" muestra "Aprobado en Bandeja de Confirmación", "FECHA ENVIO COTIZACIÓN" y "USUARIO ENVIO COTIZACIÓN" aparecen pobladas y la columna "ACCIÓN" no habilita edición
    Y si el expediente fue procesado por "BANDEJA ROBOT", muestra "USUARIO ENVIO COTIZACIÓN" como "ROBOT COTIZACION" tolerando "BAND. CONFIRMACIÓN" vacía
    Y para un registro rechazado en validación, "BAND. CONFIRMACIÓN" muestra "Rechazado en Bandeja de Confirmación" y "ACCIÓN" exhibe usuario, fecha y observación del Gestor TDP.

  @negative @validation
  Escenario: Validación de opciones cerradas en filtros y consulta sin coincidencias
    Dado que el usuario despliega los filtros en "COTIZACIÓN INDIVIDUAL"
    Entonces "cboSubProyecto" expone únicamente "EMPRESAS", "NEGOCIO" y "MAYORISTA"
    Y "cboSituacion" expone únicamente "PDT COTIZACIÓN", "PDT APROBACIÓN" y "PDT CONFIRMACIÓN"
    Cuando ejecuta una combinación sin resultados y acciona "btnConsultar"
    Entonces el sistema limpia "tblCotizacionIndividual" y despliega "MSG-FIJ-763".

  @negative @security
  Escenario: Bloqueo de acceso a perfil sin scope autorizado o consulta cruzada EECC
    Dado que un usuario autenticado carece de los scopes "fija:cotizacion_sisego:write" y "fija:cotizacion_sisego:read"
    Cuando intenta acceder a la bandeja o invocar el servicio de consulta
    Entonces el sistema deniega la operación con HTTP 403 Forbidden y despliega "MSG-FIJ-762".

  @alternative @cancel
  Escenario: Limpieza del buscador rápido interno y cambio de paginación sin mutar registros
    Dado que el usuario visualiza registros en "tblCotizacionIndividual" y filtró localmente mediante "txtBuscarRegistros"
    Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" filas
    Entonces la grilla restaura inmediatamente la totalidad de registros de la consulta vigente sin modificar estados.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Pantalla Inicial de Filtros (Sin Tabla Precargada)
![Pantalla Inicial de Filtros - COTIZACIÓN INDIVIDUAL](assets/Filtros.png)

### 9.2 Grilla Filtrada en `PDT COTIZACIÓN`
![Grilla Filtrada en PDT COTIZACIÓN](assets/PDT%20COTIZACI%C3%93N.png)

### 9.3 Grilla Filtrada en `PDT APROBACIÓN` (Incluyendo `BANDEJA EECC` y `BANDEJA ROBOT`)
![Grilla Filtrada en PDT APROBACIÓN](assets/PDT%20APROBACI%C3%93N.png)

* **Hallazgos Corroborados en las 3 Capturas:**
  * Título literal `COTIZACIÓN INDIVIDUAL`, 5 filtros superiores (`SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`), botón `CONSULTAR` y ausencia de tabla precargada al ingresar.
  * Barra utilitaria con `"Buscar registros..."`, selector `"15 Filas"`, Impresión, Pantalla Completa y Descarga `.csv`/`.xlsx`.
  * Grilla exacta de 19 columnas con montos enteros (`0` en `PDT COTIZACIÓN`; valorizados en `PDT APROBACIÓN`), consultas rápidas en `CODIGO` y `SISEGO`, soporte para `BANDEJA EECC` y `BANDEJA ROBOT` (`ROBOT COTIZACION`) y normalización To-Be de `FECHA CREACION.` → `FECHA CREACIÓN` y `PDT APROBACION` → `PDT APROBACIÓN`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC).
* **Historias Relacionadas:** `HU-FIJ-034` (Formulario de Cotización Individual con 24 campos, cálculo `INC(PMA)` y 3 adjuntos), `HU-FIJ-037` / `HU-FIJ-297` / `HU-FIJ-298` (Bandeja Validación Cotización Sisegos `/getBandejaValidCotizacion`).
* **Flujo Origen y Downstream:** [bandeja_cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md) y [cotizacion-bandeja_validacion_cotizacion_sisegos.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso dual EECC (principal con aislamiento `RN-FIJ-017`) + Gestor TDP (seguimiento SoD `RN-GLO-002`) documentado.
- [x] 5 filtros cerrados y 19 columnas exactas corroboradas contra evidencias visuales reales.
- [x] Cero referencias a entidades físicas de base de datos, SQL, DDL o código legacy.
- [x] Cero rutas absolutas; las 3 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-033` basada en `HU-FIJ-033-input.md`, flujo `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL` y las 3 evidencias corroboradas (`Filtros.png`, `PDT COTIZACIÓN.png`, `PDT APROBACIÓN.png`). |
