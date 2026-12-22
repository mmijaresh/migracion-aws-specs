---
id: "HU-FIJ-043"
title: "Especificación Funcional: Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-043 — Especificación Funcional: Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACIÓN MAYORISTA` (`/getValidarCotizacionPex`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-043.md](HU-FIJ-043.md) | [HU-FIJ-043-tecnica.md](HU-FIJ-043-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo de validación mayorista (`MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Acceder de forma exclusiva como Gestor TDP a `VALIDAR COTIZACIÓN MAYORISTA`, cargar directamente la grilla de 15 columnas **sin panel superior de filtros** listando todas las obras pendientes del proyecto `MAYORISTA` (subproyectos `HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`, incorporando la columna `DURACIÓN` y los encabezados TO-BE `EVIDENCIA` y `ACCIONES`), operar el buscador `"Buscar registros..."`, el selector `15 Registros`, impresión, pantalla completa y descarga, descargar en `.zip` las evidencias adjuntas y ejecutar las acciones heredadas de devolución (rollback a `REGISTRAR COTIZACIÓN`) y rechazo con comentario obligatorio y mensajes estandarizados que incluyan el código `ITEM PLAN`,
* **Para:** Centralizar de forma dedicada y expedita todas las cotizaciones de obras del proyecto `MAYORISTA` con segregación exclusiva TDP, garantizando trazabilidad obligatoria de motivos de devolución/rechazo y coherencia de interfaz y auditoría de `FECHA ENVIO` y `USUARIO ENVIO` respecto a `Validar Cotización Red`, `Historial de acciones` y `Consulta Cotización Red`.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Todas las obras pertenecientes al proyecto **`MAYORISTA`** (abarcando tanto subproyectos de naturaleza **CAPEX**, como `HL MAYORISTA CAPEX`, como subproyectos de naturaleza **OPEX**, como `HL MAYORISTA OPEX`) remitidas desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) ingresan automáticamente a **`VALIDAR COTIZACIÓN MAYORISTA`** en lugar de `Validar Cotización Red` (`HU-FIJ-042`).

* **Diferenciales Operativos Corroborados frente a `Validar Cotización Red`:**
  * **Ausencia total de panel superior de filtros:** Al ingresar al módulo, la vista despliega de inmediato la grilla principal con todos los expedientes pendientes del proyecto `MAYORISTA` en `ESTADO PLAN = Pre Registro`, sin panel superior de filtros ni botón `BUSCAR`.
  * **Estructura de 15 columnas (incorporación de `DURACIÓN`):** Suma la columna `DURACIÓN` en la posición 6 (observada en `0.00` en los registros vigentes) y normaliza en TO-BE los encabezados faltantes en AS-IS: **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 15), así como la remoción de puntos finales en `FECHA ENVIO` y `USUARIO ENVIO`.
  * **Brecha AS-IS vs. Requerimiento Mandatorio TO-BE en Devolución y Rechazo:** En la versión AS-IS (corroborada en `Devolver.png` y `Rechazar.png`), tanto la devolución (`"Esta seguro de Devolver la Cotizacion?"`, con botón erróneamente rotulado `"Si, rechazar!"`) como el rechazo (`"Esta seguro de Cancelar la Cotizacion?"`, botón `"Si, rechazar!"`) presentan únicamente un diálogo de confirmación simple **sin campo de comentario**. En el modelo **TO-BE**, ambos flujos **se homologan obligatoriamente con `Validar Cotización Red` (`HU-FIJ-306` y `HU-FIJ-307`)**, exigiendo un **campo de comentario/motivo obligatorio** tanto al devolver (`"Motivo de devolución"`, botón **`Sí, devolver!`**) como al rechazar (`"Motivo de rechazo"`, botón **`Sí, rechazar!`**), bloqueando la confirmación si el motivo está vacío (`MSG-FIJ-845`), persistiendo el sustento en `Historial de acciones` (`Consulta Cotización Red`) y emitiendo confirmación estandarizada con el código `ITEM PLAN` (`MSG-FIJ-847`).
* **Dentro del Alcance:**
  * Segregación de acceso exclusiva para los 7 perfiles de Gestor Integratel (TDP), con bloqueo total a perfiles de Empresas Colaboradoras (EECC).
  * Carga directa de `tblValidarCotizacionMayorista` (15 columnas) sin filtros superiores, mostrando exclusivamente `PROYECTO = MAYORISTA` (`Pre Registro`).
  * Operación de la barra utilitaria de tabla: buscador dinámico `"Buscar registros..."`, selector `15 Registros` (`30`, `45`, `Todo`), impresión, pantalla completa y descarga/exportación.
  * Descarga en formato `.zip` de la evidencia adjunta por la EECC desde la columna `EVIDENCIA`.
  * Ejecución completa de los flujos TO-BE homologados de **Devolución** (rollback a `REGISTRAR COTIZACIÓN`) y **Rechazo** (retiro definitivo y registro en `Consulta Cotización Red`) con sustento obligatorio, y disparador del botón de aprobación hacia `HU-FIJ-308`.
* **Fuera del Alcance:**
  * El comportamiento interno del modal `APROBAR COTIZACIÓN` en sus modos CAPEX (`PEP 2`/`GRAFO` + `LISTA DE PEPS`) y OPEX (`LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL` + `LISTA DE COMBINATORIAS` con autocompletado), cubierto de forma nuclear en `HU-FIJ-308`.
  * Cotizaciones pertenecientes a proyectos distintos de `MAYORISTA` (gestionadas en `Validar Cotización Red` — `HU-FIJ-042`).

### 2.2 Matriz de Controles Utilitarios, Modales y Notificaciones

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). Único control de búsqueda al no existir panel superior de filtros. | Filtrado dinámico en vivo (debounce 300 ms) sobre las 15 columnas visibles sin mutar el conjunto en servidor. |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas visibles por página (`onChange`). | Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` | Botón Utilitario | No | Vista de impresión limpia (`onClick`). | Imprime la cartera `MAYORISTA` filtrada excluyendo menús de navegación y controles de acción. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Maximiza el contenedor de la grilla de 15 columnas para facilitar la auditoría horizontal. |
| `btnExportar` | Botón Utilitario | No | Descarga / Exportación de grilla (`onClick`). | Exporta los registros `MAYORISTA` visibles/filtrados en formato tabular UTF-8. |
| `btnVerEvidencia` | Control de Fila (Col. `EVIDENCIA`) | Sí | Descarga el paquete `.zip` de evidencias subido por la EECC (`onClick`). | Presente en cada fila de la Columna 1 (encabezado TO-BE `EVIDENCIA`). |
| `btnDevolverCotizacion` | Control de Fila (Col. `ACCIONES`) | Sí | Inicia devolución / rollback a `REGISTRAR COTIZACIÓN` (`onClick`). | Abre el modal TO-BE homologado exigiendo `"Motivo de devolución"` obligatorio (`RN-FIJ-017`). |
| `btnAprobarCotizacion` | Control de Fila (Col. `ACCIONES`) | Sí | Invoca el modal `APROBAR COTIZACIÓN` (`onClick`). | Delega la imputación presupuestal directa CAPEX u OPEX al alcance de `HU-FIJ-308`. |
| `btnRechazarCotizacion` | Control de Fila (Col. `ACCIONES`) | Sí | Inicia rechazo definitivo del expediente (`onClick`). | Abre el modal TO-BE homologado exigiendo `"Motivo de rechazo"` obligatorio (`RN-FIJ-017`). |
| `mdlMotivoDevolucionRechazo` | Modal TO-BE Homologado | Condicional | Reemplaza los diálogos simples AS-IS sin campo de texto para Devolver y Rechazar. | Exhibe el `ITEM PLAN` objetivo, el campo obligatorio `txtMotivo`, botón de confirmación corregido (`btnConfirmarDevolver` rotulado **`Sí, devolver!`** o `btnConfirmarRechazar` rotulado **`Sí, rechazar!`**) y botón **`Cancel`**. |
| `txtMotivo` | Área de Texto (`textarea`) | Sí (en modal) | Captura el sustento obligatorio (`"Motivo de devolución"` o `"Motivo de rechazo"`). | Bloquea confirmación si está vacío o contiene solo espacios (`MSG-FIJ-845`); el texto se registra en `Historial de acciones`. |
| `dlgConfirmacionExito` | Diálogo de Confirmación | Condicional | Presenta el resultado tras devolver o rechazar. | Despliega `MSG-FIJ-847` incluyendo explícitamente el código `ITEM PLAN` procesado y la acción ejecutada (`RN-FIJ-020`). |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Indicador de Carga y Alerta | No | Feedback de carga directa inicial y alertas de sesión/acceso. | Muestra estado de carga en progreso y mensajes `MSG-FIJ-841`, `MSG-FIJ-842`, `MSG-FIJ-843` o `MSG-FIJ-845`. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblValidarCotizacionMayorista` — 15 Columnas Exactas)

| N° | Cabecera AS-IS | Cabecera Normalizada TO-BE | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | *(Sin encabezado)* | **`EVIDENCIA`** | `btnVerEvidencia` | Control de descarga `.zip` | Permite descargar el paquete `.zip` con las evidencias de cotización cargadas por la EECC (`RN-FIJ-015`). |
| **2** | **`ITEM PLAN`** | **`ITEM PLAN`** | `lblItemplan` | Alfanumérico | Ej. `26-1232225098`, `26-1782480052`, `26-1910876053`, `26-2981339306`. Código identificador único de la obra. |
| **3** | **`MONTO MO`** | **`MONTO MO`** | `lblMontoMo` | Numérico / Moneda (`,`, 2 dec.) | Importe cotizado de Mano de Obra (ej. `20,089.00`, `1,415.00`, `36,328.00`). |
| **4** | **`MONTO MAT`** | **`MONTO MAT`** | `lblMontoMat` | Numérico / Moneda (`,`, 2 dec.) | Importe cotizado de Materiales (ej. `11,195.00`, `0.00`, `25,316.00`). |
| **5** | **`MONTO TOTAL`** | **`MONTO TOTAL`** | `lblMontoTotal` | Numérico / Moneda (`,`, 2 dec.) | Sumatoria exacta `MONTO MO + MONTO MAT` (`RN-FIJ-018`; ej. `20,089.00 + 11,195.00 = 31,284.00`). |
| **6** | **`DURACION`** | **`DURACIÓN`** | `lblDuracion` | Numérico (2 decimales) | Duración asociada a la cotización (observada como `0.00`); columna diferencial respecto a `Validar Cotización Red`. |
| **7** | **`PROYECTO`** | **`PROYECTO`** | `lblProyecto` | Texto | Valor exclusivo **`MAYORISTA`** en el 100% de las filas (`RN-FIJ-001`). |
| **8** | **`SUB PROYECTO`** | **`SUB PROYECTO`** | `lblSubproyecto` | Texto | Subproyecto técnico dentro de Mayorista: `HL MAYORISTA CAPEX` o `HL MAYORISTA OPEX`. |
| **9** | **`EECC`** | **`EECC`** | `lblEecc` | Texto | Empresa Colaboradora emisora de la cotización (ej. `LARI`, `TECHTRONIC`, `COMFICA`). |
| **10** | **`JEFATURA`** | **`JEFATURA`** | `lblJefatura` | Texto | Jefatura territorial asignada (ej. `CHIMBOTE`, `TARAPOTO`, `PUCALLPA`, `HUANCAYO`, `LIMA`, `PIURA`, `AYACUCHO`, `PUNO`, `HUARAZ`). |
| **11** | **`REGION`** | **`REGIÓN`** | `lblRegion` | Texto | Región territorial asignada (ej. `NOR CENTRO`, `NOR ORIENTE`, `LIMA`, `SUR`). |
| **12** | **`ESTADO PLAN`** | **`ESTADO PLAN`** | `lblEstadoPlan` | Estado operativo | Estado del ItemPlan en espera de validación: `Pre Registro`. |
| **13** | **`FECHA ENVIO.`** | **`FECHA ENVIO`** | `lblFechaEnvio` | Fecha (`DD/MM/YYYY`) | Fecha de envío por la EECC (ej. `04/11/2026`, `04/08/2026`, `10/11/2026`). Normalizada sin punto final y consistente con `Historial de acciones` (`RN-GLO-002`). |
| **14** | **`USUARIO ENVIO.`** | **`USUARIO ENVIO`** | `lblUsuarioEnvio` | Texto | Usuario EECC remitente (ej. `grodriguez`, `CGUTIERREZ4`, `cminaya`). Normalizada sin punto final y consistente con `Consulta Cotización Red` (`RN-GLO-002`). |
| **15** | *(Sin encabezado)* | **`ACCIONES`** | `btnDevolverCotizacion`, `btnAprobarCotizacion`, `btnRechazarCotizacion` | Grupo de 3 controles de gestión | **Devolver cotización** (rollback TO-BE con motivo obligatorio), **Aprobar cotización** (abre modal `APROBAR COTIZACIÓN` → `HU-FIJ-308`) y **Rechazar cotización** (retiro TO-BE con motivo obligatorio). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 7 Perfiles, 0 Perfiles EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el permiso funcional `420` (`Validar Cotización Mayorista`), el acceso es estrictamente exclusivo para los **7 perfiles internos de Integratel (TDP)**:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | **Gestor TDP (Principal)** | `fija:validar_cotizacion_mayorista:write` | **Operador Principal:** Audita la cartera directa `MAYORISTA`, descarga evidencias `.zip`, ejecuta devoluciones (rollback a `REGISTRAR COTIZACIÓN`) o rechazos con motivo obligatorio, y dispara el modal de aprobación (`HU-FIJ-308`). |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Revisión técnica/económica de cotizaciones `MAYORISTA`, descarga de evidencias y dictamen resolutivo. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Soporte operativo, auditoría de evidencias adjuntas y gestión de devoluciones o rechazos motivados. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Supervisión jerárquica y dictamen sobre expedientes pendientes del proyecto `MAYORISTA`. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Evaluación técnica de planta externa y dictamen sobre cotizaciones mayoristas CAPEX/OPEX. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Soporte transversal de flujo, verificación de trazabilidad (`FECHA ENVIO` / `USUARIO ENVIO`) y atención operativa. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría técnica integral y soporte de plataforma sobre `VALIDAR COTIZACIÓN MAYORISTA`. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusión Mandatoria de Empresas Colaboradoras (`RN-GLO-001`):** Ningún perfil de Empresa Colaboradora (`EECC`) posee acceso de lectura ni escritura a `VALIDAR COTIZACIÓN MAYORISTA`. Quien elabora y remite la cotización en `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) no puede auditar, devolver, rechazar ni aprobar su propio expediente; todo intento de acceso EECC es rechazado con `MSG-FIJ-842`.
* **Separación por Proyecto (`MAYORISTA` vs. Red General) (`RN-FIJ-001`):** Los expedientes de `PROYECTO = MAYORISTA` se segregan automáticamente hacia esta consola dedicada y no aparecen en `Validar Cotización Red` (`HU-FIJ-042`).
* **Rendición de Cuentas en Dictámenes Negativos (`RN-FIJ-017`, `RN-GLO-002`):** Ningún Gestor TDP puede devolver ni rechazar una cotización sin dejar registrado su usuario, fecha/hora y un motivo textual no vacío visible en `Historial de acciones` y `Consulta Cotización Red`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige sesión vigente, `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_mayorista:write` (o `fija:admin:soporte`) correspondiente a los 7 perfiles SSOT; bloquea cualquier perfil EECC con `MSG-FIJ-842`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Trazabilidad Unificada de `FECHA ENVIO` y `USUARIO ENVIO` | Garantiza coincidencia exacta de `FECHA ENVIO` y `USUARIO ENVIO` con `Historial de acciones` y `Consulta Cotización Red`, y audita cada dictamen de devolución o rechazo con autor, marca temporal y motivo. | Auditoría |
| `RN-FIJ-001` | Ingreso Automático Exclusivo de `MAYORISTA` sin Panel de Filtros | Todas las obras con `PROYECTO = MAYORISTA` (`HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`) enviadas desde `REGISTRAR COTIZACIÓN` en `Pre Registro` cargan directamente en la grilla sin panel superior de filtros ni botón `BUSCAR`. | Negocio |
| `RN-FIJ-015` | Encabezados TO-BE `EVIDENCIA` y `ACCIONES` | Incorpora explícitamente los títulos literales `EVIDENCIA` (Columna 1) y `ACCIONES` (Columna 15) y retira puntos finales en `FECHA ENVIO` y `USUARIO ENVIO`, alineando la tabla con `Validar Cotización Red`. | Usabilidad / TO-BE |
| `RN-FIJ-017` | Homologación TO-BE de Devolución y Rechazo con Comentario Obligatorio | Corrige la brecha AS-IS (modales sin caja de texto y etiqueta errónea `"Si, rechazar!"` al devolver): exige comentario obligatorio (`MSG-FIJ-845`) tanto al devolver (`"Motivo de devolución"`, botón **`Sí, devolver!`**, rollback a `REGISTRAR COTIZACIÓN`) como al rechazar (`"Motivo de rechazo"`, botón **`Sí, rechazar!`**), registrando el sustento en `Historial de acciones`. | Transición / TO-BE |
| `RN-FIJ-018` | Integridad Económica | `MONTO TOTAL` debe equivaler exactamente a la suma de `MONTO MO` + `MONTO MAT`, presentado con separador de miles `,` y 2 decimales `.`. | Integridad |
| `RN-FIJ-020` | Confirmaciones Estandarizadas con Código `ITEMPLAN` (TO-BE) | Todo mensaje final de devolución o rechazo debe indicar explícitamente el código `ITEMPLAN` procesado y la acción ejecutada (`MSG-FIJ-847`). | Usabilidad / TO-BE |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."` | Expiración de sesión al ingresar a la vista, descargar evidencia o confirmar un dictamen. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista."` | Intento de acceso de un perfil EECC o usuario TDP sin permiso autorizado. |
| `MSG-FIJ-843` | Informativo | `"Ningún dato disponible en esta tabla"` | Grilla sin expedientes `MAYORISTA` pendientes o sin coincidencias en `"Buscar registros..."`. |
| `MSG-FIJ-845` | Validación | `"Debe ingresar un motivo."` | Intento de confirmar devolución o rechazo dejando vacío `txtMotivo` (homologación TO-BE). |
| `MSG-FIJ-847` | Éxito | `"Operación Exitosa: Se registró la acción sobre el ItemPlan [ITEMPLAN]."` | Confirmación exitosa de devolución (rollback a `REGISTRAR COTIZACIÓN`) o rechazo definitivo. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Exclusivo TDP y Carga Directa sin Panel de Filtros"]
        A(["🟢 Inicio: Gestor TDP accede a VALIDAR COTIZACIÓN MAYORISTA"]) --> B{"¿Sesión activa y perfil TDP autorizado?"}
        B -- "No (Incluye EECC)" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-842"]
        B -- "Sí" --> D["Carga directa de tblValidarCotizacionMayorista sin panel de filtros ni botón BUSCAR"]
        D --> E{"¿Existen expedientes MAYORISTA pendientes?"}
        E -- "No" --> F["Mostrar MSG-FIJ-843: Ningún dato disponible en esta tabla"]
        E -- "Sí" --> G["Desplegar 15 columnas (EVIDENCIA, DURACIÓN, ACCIONES | 15 Registros | Buscar registros)"]
    end

    subgraph S2 ["2. Auditoría de Evidencia y Utilidades de Grilla"]
        G --> H["Filtrar localmente, cambiar paginación, imprimir, expandir o exportar"]
        G --> I["Accionar btnVerEvidencia en Columna EVIDENCIA -> Descargar archivo .zip"]
        I --> J{"¿Acción seleccionada en Columna ACCIONES?"}
    end

    subgraph S3 ["3. Dictámenes en Columna ACCIONES (TO-BE Homologado con Validar Cotización Red)"]
        J -- "Devolver cotización" --> K["Abrir modal TO-BE: Motivo de devolución (txtMotivo) + botón Sí, devolver!"]
        J -- "Rechazar cotización" --> L["Abrir modal TO-BE: Motivo de rechazo (txtMotivo) + botón Sí, rechazar!"]
        J -- "Aprobar cotización" --> M(["🔴 Continuación en HU-FIJ-308: Modal APROBAR COTIZACIÓN CAPEX/OPEX"])

        K --> N{"¿Motivo ingresado y confirmado?"}
        L --> N
        N -- "Cancel" --> G
        N -- "Vacío" --> O["Bloquear y mostrar MSG-FIJ-845: Debe ingresar un motivo."]
        O --> K
        N -- "Válido" --> P["Persistir motivo en Historial de acciones, ejecutar rollback a REGISTRAR COTIZACIÓN o rechazo y retirar fila"]
        P --> Q["Mostrar MSG-FIJ-847 con código ITEM PLAN"]
        Q --> R(["🔴 Fin: Dictamen Mayorista Registrado"])
    end

    C --> S(["🔴 Fin: Acceso Denegado"])
    F --> T(["🔴 Fin: Bandeja Vacía"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado de Carga Directa Inicial:** La vista muestra el encabezado `VALIDAR COTIZACIÓN MAYORISTA` sin tarjeta superior de filtros ni botón `BUSCAR`. Al montarse dispara inmediatamente la consulta con `spnCargaGrilla` activo.
* **Estado con Expedientes `MAYORISTA`:** Presenta la barra utilitaria superior (`txtBuscarRegistros` con placeholder `"Buscar registros..."`, selector `cboPaginacion` inicializado en `15 Registros`, y los controles `btnImprimir`, `btnPantallaCompleta`, `btnExportar`) inmediatamente sobre la tabla `tblValidarCotizacionMayorista` de 15 columnas con encabezados normalizados (`EVIDENCIA` en Col. 1, `DURACIÓN` en Col. 6, `FECHA ENVIO` y `USUARIO ENVIO` sin punto final, y `ACCIONES` en Col. 15).
* **Estado Modal TO-BE de Devolución o Rechazo:** Al accionar `btnDevolverCotizacion` o `btnRechazarCotizacion`, se abre `mdlMotivoDevolucionRechazo` mostrando el código `ITEM PLAN` de la obra, una caja de texto obligatoria `txtMotivo` (`"Motivo de devolución"` o `"Motivo de rechazo"`), el botón de confirmación correspondiente (**`Sí, devolver!`** o **`Sí, rechazar!`**) y **`Cancel`**. Si el campo se envía vacío, se resalta la validación con `MSG-FIJ-845`. Al confirmar con texto válido, la fila desaparece reactivamente de la grilla y se despliega `dlgConfirmacionExito` con `MSG-FIJ-847` incluyendo el `ITEM PLAN`.
* **Estado Sin Registros:** Exhibe el literal `MSG-FIJ-843` (`"Ningún dato disponible en esta tabla"`) manteniendo visible la cabecera de 15 columnas y el buscador para permitir limpiar el texto buscado.
* **Estado Sesión Expirada / Acceso Denegado:** Bloquea el acceso y despliega `MSG-FIJ-841` o `MSG-FIJ-842`.

---

## 7. Escenarios Operativos de Referencia

1. **Revisión Directa de Cartera Mayorista CAPEX y OPEX:** Un usuario `MAYORISTA_GESTOR` accede a `VALIDAR COTIZACIÓN MAYORISTA`, observa de inmediato la grilla de 15 columnas cargada con obras de `HL MAYORISTA CAPEX` (ej. `26-1232225098`, `MONTO MO = 20,089.00`, `MONTO MAT = 11,195.00`, `MONTO TOTAL = 31,284.00`, `DURACIÓN = 0.00`, `EECC = LARI`, `FECHA ENVIO = 04/11/2026`, `USUARIO ENVIO = grodriguez`) y `HL MAYORISTA OPEX` (ej. `26-1782480052`, `MONTO TOTAL = 1,415.00`, `EECC = TECHTRONIC`), descarga la evidencia `.zip` desde `EVIDENCIA` y usa `"Buscar registros..."` para filtrar rápidamente por `CHIMBOTE` o `COMFICA`.
2. **Devolución Motivada (Rollback TO-BE a `REGISTRAR COTIZACIÓN`):** Tras detectar un faltante en la evidencia `.zip` del `26-1232225098`, el Gestor TDP acciona `btnDevolverCotizacion`, ingresa el sustento en `"Motivo de devolución"` y pulsa **`Sí, devolver!`**. El sistema retorna la obra a `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) para que la EECC corrija y reenvíe, asienta el motivo en `Historial de acciones`, retira la fila y confirma con `MSG-FIJ-847` indicando `26-1232225098`.
3. **Rechazo Motivado (TO-BE):** Ante una cotización improcedente (ej. `26-2981339306`), el Gestor TDP acciona `btnRechazarCotizacion`, registra el sustento en `"Motivo de rechazo"` y pulsa **`Sí, rechazar!`**. La obra sale definitivamente de la bandeja, queda auditada en `Consulta Cotización Red` con su motivo y confirma con `MSG-FIJ-847` indicando `26-2981339306`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-043 @cotizacion @mayorista
Característica: Bandeja Directa Exclusiva TDP de Validación Mayorista y Acciones Heredadas
  Como Gestor de Integratel (TDP) autorizado
  Quiero consultar directamente la grilla de 15 columnas de obras MAYORISTA sin filtros superiores, descargar evidencias y devolver o rechazar cotizaciones con motivo obligatorio
  Para validar eficientemente las cotizaciones mayoristas CAPEX y OPEX con trazabilidad unificada

  @smoke @happy_path
  Escenario: Carga directa de grilla de 15 columnas sin panel de filtros listando exclusivamente obras MAYORISTA
    Dado que un Gestor de Integratel (TDP) con scope "fija:validar_cotizacion_mayorista:write" ingresa a "VALIDAR COTIZACIÓN MAYORISTA"
    Entonces la vista carga directamente "tblValidarCotizacionMayorista" sin mostrar panel superior de filtros ni botón "BUSCAR"
    Y presenta exactamente 15 columnas incluyendo "DURACIÓN" (Columna 6) y los encabezados TO-BE "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 15) paginadas en "15 Registros"
    Y todas las filas corresponden a "PROYECTO" igual a "MAYORISTA" ("HL MAYORISTA CAPEX" y "HL MAYORISTA OPEX") con "MONTO TOTAL" igual a "MONTO MO" más "MONTO MAT" y "FECHA ENVIO" y "USUARIO ENVIO" consistentes con el historial.

  @happy_path @evidencia
  Escenario: Descarga de paquete de evidencias en formato .zip desde la columna EVIDENCIA
    Dado que el Gestor TDP visualiza la obra "26-1232225098" en "tblValidarCotizacionMayorista"
    Cuando acciona el control "btnVerEvidencia" en la columna "EVIDENCIA"
    Entonces el sistema inicia la descarga del archivo ".zip" de evidencias adjuntas por la EECC sin alterar el estado de la fila.

  @negative @validation
  Escenario: Homologación TO-BE de comentario obligatorio tanto en devolución como en rechazo
    Dado que el Gestor TDP acciona "btnDevolverCotizacion" ("Motivo de devolución") o "btnRechazarCotizacion" ("Motivo de rechazo")
    Cuando deja vacío el campo de comentario obligatorio ("txtMotivo") y pulsa "Sí, devolver!" o "Sí, rechazar!"
    Entonces el sistema bloquea la operación y muestra "MSG-FIJ-845": "Debe ingresar un motivo."
    Y al ingresar un comentario válido y confirmar, persiste el sustento en "Historial de acciones", retira la fila de la grilla y muestra "MSG-FIJ-847" con el código "ITEM PLAN".

  @negative @business_rule
  Escenario: Bloqueo absoluto de acceso para perfiles de Empresa Colaboradora (EECC)
    Dado que un usuario autenticado posee "custom:tipo_actor" igual a "EECC"
    Cuando intenta acceder a "VALIDAR COTIZACIÓN MAYORISTA" o invocar su endpoint
    Entonces el sistema deniega el acceso con HTTP 403 Forbidden y despliega "MSG-FIJ-842".

  @alternative @cancel
  Escenario: Cancelación de devolución/rechazo o limpieza del buscador preservando la grilla MAYORISTA
    Dado que el Gestor TDP abrió el modal de devolución/rechazo o filtró localmente con "txtBuscarRegistros"
    Cuando pulsa "Cancel" en el modal o borra el texto de "txtBuscarRegistros"
    Entonces el sistema preserva sin alteraciones todos los registros pendientes de "MAYORISTA".
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Grilla Principal Directa (`VALIDAR COTIZACIÓN MAYORISTA` — Sin Filtros Superiores, 15 Columnas)
![Grilla Principal Directa VALIDAR COTIZACIÓN MAYORISTA](assets/Grilla%20principal.png)

### 9.2 Modal de Devolución AS-IS (Brecha Corroborada sin Campo de Comentario y Etiqueta Errónea)
![Modal de Devolución AS-IS sin Comentario](assets/Devolver.png)

### 9.3 Modal de Rechazo AS-IS (Brecha Corroborada sin Campo de Comentario)
![Modal de Rechazo AS-IS sin Comentario](assets/Rechazar.png)

* **Hallazgos Corroborados en las 3 Capturas:**
  * `Grilla principal.png`: Corrobora el título literal `VALIDAR COTIZACIÓN MAYORISTA`, ausencia total de panel superior de filtros, buscador `"Buscar registros..."`, selector `15 Registros`, 3 controles utilitarios (Imprimir, Pantalla Completa, Descarga), las 15 columnas exactas (evidenciando ausencia de encabezado en Col. 1 y Col. 15 en AS-IS y los literales `ITEM PLAN`, `DURACION`, `SUB PROYECTO`, `FECHA ENVIO.`, `USUARIO ENVIO.`), exclusividad de `PROYECTO = MAYORISTA` con subproyectos `HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`, integridad aritmética `MONTO MO + MONTO MAT = MONTO TOTAL` (ej. `20,089.00 + 11,195.00 = 31,284.00`) y 3 acciones operativas por fila.
  * `Devolver.png`: Evidencia la brecha AS-IS donde la devolución muestra únicamente el diálogo `"Esta seguro de Devolver la Cotizacion?"` sin campo de comentario y con el botón erróneamente rotulado `"Si, rechazar!"`, justificando la homologación TO-BE obligatoria con `Validar Cotización Red` (`"Motivo de devolución"` obligatorio y botón **`Sí, devolver!`**).
  * `Rechazar.png`: Evidencia la brecha AS-IS donde el rechazo muestra únicamente el diálogo `"Esta seguro de Cancelar la Cotizacion?"` sin campo de comentario, justificando la homologación TO-BE obligatoria con `Validar Cotización Red` (`"Motivo de rechazo"` obligatorio y botón **`Sí, rechazar!`**).

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC) y `HU-FIJ-302` (Envío formal de cotizaciones desde `REGISTRAR COTIZACIÓN` hacia validación).
* **Historias Relacionadas:** `HU-FIJ-308` (Modal `APROBAR COTIZACIÓN` en modos CAPEX `PEP 2`/`GRAFO` y OPEX `LISTA DE COMBINATORIAS`), `HU-FIJ-042` (`Validar Cotización Red`), `HU-FIJ-306` (Devolución con motivo en `/valCoti`) y `HU-FIJ-307` (Rechazo con motivo en `/valCoti`).
* **Flujo Origen y Relacionados:** [mayorista.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md) y [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso exclusivo para los 7 perfiles de Gestor Integratel (TDP) con exclusión explícita de perfiles EECC (`RN-GLO-001`).
- [x] Ausencia de panel superior de filtros, 15 columnas exactas con `DURACIÓN` y encabezados normalizados TO-BE (`EVIDENCIA` y `ACCIONES`) corroborados contra pantalla real.
- [x] Homologación TO-BE de devolución (`Sí, devolver!`) y rechazo (`Sí, rechazar!`) con motivo obligatorio (`MSG-FIJ-845`) y confirmación con `ITEM PLAN` (`MSG-FIJ-847`) documentada frente a la brecha AS-IS.
- [x] Frontera funcional respetada: redactado exclusivamente en vocabulario de negocio y controles funcionales de interfaz, sin referencias técnicas de persistencia física ni estética visual.
- [x] Cero rutas absolutas; las 3 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-043` basada en `HU-FIJ-043-input.md`, flujo `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX` y las 3 evidencias corroboradas (`Grilla principal.png`, `Devolver.png`, `Rechazar.png`). |
