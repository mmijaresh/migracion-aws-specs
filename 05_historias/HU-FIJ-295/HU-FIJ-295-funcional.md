---
id: "HU-FIJ-295"
title: "Especificación Funcional: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-16"
---

# HU-FIJ-295 — Especificación Funcional: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Planta Interna (PIN) → `COTIZACIÓN SISEGO / PIN` (`/getCotizacionPinSisego`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETCOTIZACIONPINSISEGO`](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md)  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos — Planta Interna)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-16  
> **Documentos Relacionados:** [HU-FIJ-295.md](HU-FIJ-295.md) | [HU-FIJ-295-tecnica.md](HU-FIJ-295-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o usuario de Empresa Colaboradora (EECC) autorizado en Planta Interna (PIN),
* **Quiero:** Acceder a la consola de solo lectura `COTIZACIÓN SISEGO / PIN`, consultar y filtrar las solicitudes de cotización recibidas desde Web Smart mediante los 4 filtros superiores (`SUB PROYECTO` limitado exclusivamente a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`, `SITUACIÓN`, `EECC` y `JEFATURA`) accionando el botón `CONSULTAR`, y auditar la grilla interactiva de 13 columnas con buscador rápido en tiempo real, selector de paginación (`15`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación en formatos `Excel` y `CSV`,
* **Para:** Monitorear y auditar con trazabilidad completa el avance de las cotizaciones de Sisegos de Planta Interna —identificando tanto los registros en `PDT COTIZACIÓN` que aún no poseen `ITEMPLAN` como aquellos ya cotizados por un operador o por `ROBOT COTIZACION`— sin habilitar acciones de cotización directa, aprobación ni rechazo desde esta vista.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Las solicitudes de cotización de **Sisegos de Planta Interna (PIN)** ingresan a la plataforma desde el sistema externo **Web Smart**, portando un código de cotización (`CODIGO` con formato `CL-` + 6 dígitos) y un identificador `SISEGO`. El equipo de Integratel (TDP) y las Empresas Colaboradoras (EECC) requieren una consola unificada de **solo lectura** para auditar el estado de cada solicitud a lo largo del proceso sin alterar la operación transaccional.

* **Comportamiento Funcional según Estado del Registro:**
  * **`PDT COTIZACIÓN`:** El registro proviene directamente de **Web Smart** contando únicamente con su `CODIGO` (`CL-XXXXXX`) y su código `SISEGO`; **aún no posee un `ITEMPLAN` asociado**, ni `FECHA ENVIO COTIZACIÓN`, ni `USUARIO ENVIO COTIZACIÓN`.
  * **`PDT APROBACION` y `APROBADO`:** Una vez generado el `ITEMPLAN` y ejecutada la cotización desde el módulo de detalle del plan de obra, la bandeja refleja automáticamente el `ITEMPLAN`, la `FECHA ENVIO COTIZACIÓN` (`YYYY-MM-DD HH:MM:SS`), el `USUARIO ENVIO COTIZACIÓN` (operador o `ROBOT COTIZACION`) y el estado correspondiente.
  * **`RECHAZADO`:** Puede exhibir `ITEMPLAN` poblado con `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` vacíos cuando el rechazo ocurrió antes de registrarse un envío de cotización.

* **Dentro del Alcance:**
  * Control de acceso dual (Gestor TDP y EECC) con aislamiento obligatorio por contrata para usuarios EECC.
  * Panel superior de 4 filtros (`SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`) y botón ejecutor `CONSULTAR`.
  * Barra utilitaria sobre grilla: buscador rápido `"Buscar registros..."`, paginador configurable (`15 Registros` por defecto, `30`, `45`, `Todo`), Impresión, Pantalla Completa y exportación a `Excel (.xlsx)` y `CSV (.csv)`.
  * Grilla principal de exactamente 13 columnas de solo lectura, incluyendo el botón único en columna `ACCIÓN` que dispara la apertura del modal `DATA COTIZACIÓN` (`HU-FIJ-296`).
* **Fuera del Alcance:**
  * Cotizar partidas, editar montos, aprobar o rechazar solicitudes desde esta vista.
  * Despliegue y contenido interno de los 14 parámetros técnicos dentro del modal `DATA COTIZACIÓN` (cubierto en `HU-FIJ-296`).
  * Acciones de reasignación territorial de MDF, rechazo hacia API Sisego o bandera Robot pertenecientes a la bandeja de cotización individual general.

### 2.2 Matriz de Controles de Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmFiltrosCotizacionPin` | Formulario Reactivo | Sí | Agrupa los 4 filtros y el envío de consulta (`onSubmit`). | Mantiene el estado activo de filtros durante paginación y cierre de modales. |
| `cboSubProyecto` | Selector Desplegable | No | Filtra por subproyecto comercial (`onChange`). | Lista cerrada estrictamente a 3 opciones: `EMPRESAS`, `NEGOCIO`, `MAYORISTA` (más opción vacía "Todos"). |
| `cboSituacion` | Selector Desplegable | No | Filtra por estado de gestión pendiente (`onChange`). | Opciones habilitadas: `PDT COTIZACIÓN`, `PDT APROBACIÓN` (más opción vacía "Todos"). |
| `cboEecc` | Selector con Buscador | No | Filtra por Empresa Colaboradora activa (`onChange`). | Buscador incremental de contratas de Planta Fija (`AP WIRELESS`, `CAMPERU`, `COBRA`, `COMFICA`, `DOMINION`, `EZENTIS`, `LARI`, `LITEYCA`, etc.). Fijo y de solo lectura para usuarios EECC. |
| `cboJefatura` | Selector con Buscador | No | Filtra por jefatura territorial (`onChange`). | Buscador incremental (`AREQUIPA`, `HUANUCO`, `ICA`, `IQUITOS`, `LIMA`, `PIURA`, etc.). |
| `btnConsultar` | Botón de Acción | Sí | Rotulado `"CONSULTAR"`. Dispara la consulta (`onClick`). | Muestra `spnCargaConsulta` y previene clics duplicados mientras carga `tblCotizacionPinSisego`. |
| `txtBuscarRegistros` | Input de Búsqueda | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en tiempo real (debounce 300 ms) sobre las columnas visibles de la grilla. |
| `cboPaginacion` | Selector de Paginado | Sí | Define filas por página (`onChange`). | Por defecto `15 Registros`; opciones `15`, `30`, `45` y `Todo`. |
| `btnImprimir` | Botón Utilitario | No | Genera vista de impresión limpia (`onClick`). | Imprime los registros filtrados activos sin menús laterales. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Amplía el área visible de la grilla de 13 columnas. |
| `btnExportExcel` | Botón Utilitario | No | Descarga registros en `Excel (.xlsx)` (`onClick`). | Exporta columnas informativas (sin columna `ACCIÓN`). Muestra `MSG-FIJ-9214` si falla. |
| `btnExportCsv` | Botón Utilitario | No | Descarga registros en `CSV (.csv)` (`onClick`). | Exporta en UTF-8 respetando los filtros vigentes. Muestra `MSG-FIJ-9214` si falla. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblCotizacionPinSisego` — 13 Columnas)

| N° | Cabecera Oficial | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | `btnVerDataCotizacion` | Botón único (ícono de documento/tablero) | Despliega el modal de solo lectura `"DATA COTIZACIÓN"` (`HU-FIJ-296`). Única acción por fila. |
| **2** | **`CODIGO`** | `lblCodigo` | Alfanumérico (`CL-` + 6 dígitos) | Ej. `CL-341582`, `CL-214265`, `CL-169491`. Código comercial enviado desde Web Smart. Siempre poblado. |
| **3** | **`ITEMPLAN`** | `lblItemplan` | Alfanumérico (o vacío) | Ej. `22-8199060263`, `23-7719683938`. Permanece vacío cuando la solicitud está en `PDT COTIZACIÓN`. |
| **4** | **`SUBPROYECTO`** | `lblSubproyecto` | Texto | Ej. `JUMPER OPTICOS EMPRESAS PIN`. Subproyecto técnico/comercial asociado. |
| **5** | **`SISEGO`** | `lblSisego` | Alfanumérico | Ej. `2022-08-254396-1`, `2023-06-290505-1`. Código identificador generado en Web Smart. |
| **6** | **`MDF`** | `lblMdf` | Código técnico | Ej. `ARAR`, `AR48`, `LN02`, `SU01`. Central técnica o nodo asociado. |
| **7** | **`DISTRITO`** | `lblDistrito` | Texto | Ej. `AREQUIPA`, `LINCE`, `SANTIAGO DE SURCO`. Distrito de ubicación del nodo/cliente. |
| **8** | **`TIPO SISEGO`** | `lblTipoSisego` | Texto (opcional) | Ej. `RESPALDO`, `ESTUDIO DE PLANTA INTERNA`, `PRINCIPAL`. Puede figurar vacío según trama. |
| **9** | **`CLASIFICACIÓN`** | `lblClasificacion` | Texto | Ej. `Estudio Especial Gris`, `Estudio Especial One`, `Estudio de Campo`, `Traslado Interno`. |
| **10** | **`FECHA CREACION.`** *(TO-BE: `FECHA CREACIÓN`)* | `lblFechaCreacion` | Fecha y hora (`YYYY-MM-DD HH:MM:SS`) | Ej. `2022-08-11 11:48:11`. Marca temporal de recepción en PlanObra. |
| **11** | **`FECHA ENVIO COTIZACIÓN`** | `lblFechaEnvioCotizacion` | Fecha y hora (`YYYY-MM-DD HH:MM:SS`, opcional) | Ej. `2022-08-16 09:18:09`. Vacío en `PDT COTIZACIÓN` y opcionalmente vacío en `RECHAZADO` sin envío previo. |
| **12** | **`USUARIO ENVIO COTIZACIÓN`** | `lblUsuarioCotizacion` | Texto (opcional) | Ej. `LUIS ROJAS` o `ROBOT COTIZACION`. Vacío en `PDT COTIZACIÓN` y opcionalmente vacío en `RECHAZADO` sin envío previo. |
| **13** | **`ESTADO`** | `bdgEstado` | Etiqueta / Badge | Valores: `PDT COTIZACIÓN`, `PDT APROBACION`, `APROBADO`, `RECHAZADO`. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: Gestor TDP y EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija y la validación funcional de acceso dual para el módulo `COTIZACIÓN SISEGO / PIN`, el acceso de **solo lectura** corresponde a los siguientes perfiles:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:pin_sisego:read` | Consulta transversal multizonal, filtrado multicriterio y exportación `Excel`/`CSV`. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:pin_sisego:read` | Supervisión ejecutiva de avance de solicitudes recibidas desde Web Smart y descarga de reportes. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:pin_sisego:read` | Monitoreo operativo de solicitudes en `PDT COTIZACIÓN`, `PDT APROBACION`, `APROBADO` y `RECHAZADO`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:pin_sisego:read` | Auditoría técnica de tramas Web Smart, verificación de códigos `CL`/`SISEGO` y soporte operativo. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:pin_sisego:read` | Seguimiento gerencial de tiempos entre `FECHA CREACION.` y `FECHA ENVIO COTIZACIÓN`. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:pin_sisego:read` | Soporte transversal de flujo, consulta de estados y trazabilidad de envíos (`ROBOT COTIZACION` u operador). |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:pin_sisego:read` | Auditoría técnica integral y verificación de recepción de datos desde Web Smart. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras (EECC) | EECC | `fija:eecc_pin_sisego:read` | Consulta y exportación en modo **solo lectura** restringida exclusivamente a las solicitudes asignadas a su propia contrata. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Restricción Estricta de Solo Lectura (TDP y EECC — `RN-GLO-002`):** Ningún actor autorizado (ni Gestor TDP ni Empresa Colaboradora) puede registrar cotizaciones, editar montos, aprobar ni rechazar solicitudes desde esta bandeja. La formulación económica ocurre en el módulo de detalle del ItemPlan y el dictamen aprobatorio en las bandejas de aprobación de Planta Interna.
* **Aislamiento de Cartera entre Contratistas (`RN-FIJ-017`):** Los usuarios con perfil `TERRITORIO_INGENIERIA_CONTRATAS` (`127`) visualizan `cboEecc` bloqueado a su propia Empresa Colaboradora y solo pueden consultar y exportar sus propias solicitudes asignadas, quedando estrictamente prohibida la visibilidad cruzada de otras contratas.
* **Bloqueo Perimetral a Perfiles No Autorizados (`RN-GLO-001`):** Cualquier usuario autenticado que carezca de los scopes `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read` es bloqueado con el mensaje oficial `MSG-FIJ-9211`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Inmutabilidad e Identidad RBAC | Los códigos `CODIGO`, `SISEGO` e `ITEMPLAN` son de solo lectura. Se exige sesión activa y autorización vigente. | Integridad / Bloqueante |
| `RN-GLO-002` | Acceso Dual de Solo Lectura | Gestores TDP y EECC consultan y exportan la cartera; se prohíben acciones de cotización directa, aprobación o rechazo en esta pantalla. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Consistencia de Estado e ItemPlan | `PDT COTIZACIÓN` no tiene `ITEMPLAN` ni datos de envío; `PDT APROBACION` y `APROBADO` exhiben `ITEMPLAN`, fecha y usuario/robot; `RECHAZADO` admite campos de envío vacíos si se rechazó antes del envío. | Negocio |
| `RN-FIJ-011` | Subproyectos Comerciales PIN | `cboSubProyecto` expone únicamente 3 valores: `EMPRESAS`, `NEGOCIO` y `MAYORISTA`. | Validación |
| `RN-FIJ-013` | Fidelidad de Origen Web Smart | Conserva exactamente el `CODIGO` (`CL-XXXXXX`) y `SISEGO` recibidos en la trama externa, tolerando `TIPO SISEGO` vacío. | Integración |
| `RN-FIJ-017` | Aislamiento Territorial por EECC | Los usuarios EECC visualizan exclusivamente las solicitudes asignadas a su propia Empresa Colaboradora. | Seguridad |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-9210` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."` | Expiración de sesión durante navegación o consulta. |
| `MSG-FIJ-9211` | Seguridad | `"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."` | Intento de acceso sin permiso autorizado. |
| `MSG-FIJ-9212` | Informativo | `"No se encontraron cotizaciones PIN - SISEGO que coincidan con los criterios seleccionados."` | Consulta sin registros coincidentes. |
| `MSG-FIJ-9214` | Error | `"Ocurrió un error al exportar los registros de la bandeja. Intente nuevamente."` | Incidencia técnica al generar exportación Excel o CSV. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Control de Acceso Dual"]
        A(["🟢 Inicio: Usuario accede a /getCotizacionPinSisego"]) --> B{"¿Sesión activa y scope autorizado (TDP o EECC)?"}
        B -- "No" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-9211"]
        B -- "Sí" --> D{"¿El actor es EECC?"}
        D -- "Sí" --> E["Fijar cboEecc con empresa en sesión y aislar cartera"]
        D -- "No (Gestor TDP)" --> F["Habilitar filtros transversales de todas las EECC"]
    end

    subgraph S2 ["2. Filtrado Multicriterio y Consulta"]
        E --> G["Seleccionar filtros: SUB PROYECTO (3 opciones), SITUACIÓN, EECC, JEFATURA"]
        F --> G
        G --> H["Accionar botón CONSULTAR (btnConsultar)"]
        H --> I{"¿Existen registros coincidentes?"}
        I -- "No" --> J["Mostrar estado vacío informativo: MSG-FIJ-9212"]
        I -- "Sí" --> K["Renderizar grilla de 13 columnas (15 Registros por defecto)"]
    end

    subgraph S3 ["3. Interacciones de Solo Lectura"]
        K --> L{"¿Acción del usuario en la grilla?"}
        L -- "Digitar en Buscador" --> M["txtBuscarRegistros: Filtrar en tiempo real"]
        M --> K
        L -- "Cambiar Paginado" --> N["cboPaginacion: 15, 30, 45 o Todo"]
        N --> K
        L -- "Exportar o Imprimir" --> O["btnImprimir / btnPantallaCompleta / btnExportExcel / btnExportCsv"]
        O --> K
        L -- "Clic en ACCIÓN" --> P["Abrir modal solo lectura DATA COTIZACIÓN (HU-FIJ-296)"]
        P --> Q(["🔴 Fin: Continuación en HU-FIJ-296"])
    end

    C --> R(["🔴 Fin: Acceso Denegado"])
    J --> G
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial de Carga:** Se renderiza la cabecera `COTIZACIÓN SISEGO / PIN`, la fila de 4 filtros (`cboSubProyecto`, `cboSituacion`, `cboEecc`, `cboJefatura`), el botón `btnConsultar` y la barra de herramientas de tabla con paginador en `15 Registros`.
* **Estado Cargando:** Al accionar `btnConsultar`, el botón queda temporalmente deshabilitado y despliega `spnCargaConsulta` sobre el cuerpo de la grilla para impedir consultas concurrentes.
* **Estado con Resultados:** Muestra las 13 columnas con ordenamiento por cabecera y scroll horizontal controlado. Las celdas de `ITEMPLAN`, `TIPO SISEGO`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` se muestran vacías de forma limpia cuando no aplican al estado del registro.
* **Estado Sin Resultados:** Despliega un panel vacío centrado con el mensaje `MSG-FIJ-9212` y deshabilita temporalmente las opciones de exportación/impresión.
* **Estado Sesión Expirada / Acceso Denegado:** Presenta el mensaje oficial `MSG-FIJ-9210` o `MSG-FIJ-9211` impidiendo visualizar información operativa.

---

## 7. Escenarios Operativos de Referencia

1. **Seguimiento de Trama Reciente de Web Smart (TDP):** Un gestor selecciona `SUB PROYECTO = EMPRESAS` y `SITUACIÓN = PDT COTIZACIÓN`, pulsa `CONSULTAR` y verifica las solicitudes recién llegadas con `CODIGO` `CL-XXXXXX` y `SISEGO` que aún esperan generación de `ITEMPLAN`.
2. **Auditoría de Envíos por Robot o Contrata (EECC):** Un operador de `COBRA` accede a la bandeja, observa su empresa bloqueada en `cboEecc`, consulta `PDT APROBACIÓN` y audita el `ITEMPLAN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` (`LUIS ROJAS` o `ROBOT COTIZACION`).
3. **Extracción para Reporte Operativo:** El gestor aplica filtro de `JEFATURA = AREQUIPA`, depura resultados con `"Buscar registros..."` y descarga el reporte en `Excel (.xlsx)` o `CSV (.csv)`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-295 @planta_interna @cotizacion_pin_sisego
Característica: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO
  Como Gestor de Integratel (TDP) o usuario de Empresa Colaboradora (EECC) autorizado
  Quiero consultar, filtrar y exportar la grilla de 13 columnas en COTIZACIÓN SISEGO / PIN
  Para auditar el estado de las solicitudes provenientes de Web Smart en modo estrictamente de solo lectura

  @smoke @happy_path
  Escenario: Carga y consulta de solicitudes pendientes de cotización sin ItemPlan
    Dado que un Gestor de Integratel (TDP) con scope "fija:pin_sisego:read" accede a la bandeja
    Cuando selecciona "EMPRESAS" en "cboSubProyecto" y "PDT COTIZACIÓN" en "cboSituacion"
    Y hace clic en el botón "CONSULTAR" ("btnConsultar")
    Entonces la grilla "tblCotizacionPinSisego" presenta exactamente 13 columnas
    Y el selector "cboPaginacion" se inicializa en "15 Registros"
    Y los registros en "PDT COTIZACIÓN" muestran "CODIGO" en formato "CL-XXXXXX", "SISEGO" y "ITEMPLAN" vacío
    Y cada fila ofrece únicamente el botón "btnVerDataCotizacion" en la columna "ACCIÓN".

  @happy_path @eecc_isolation
  Escenario: Consulta con aislamiento de Empresa Colaboradora y visualización de cotizaciones enviadas o rechazadas
    Dado que un usuario EECC de "COBRA" con scope "fija:eecc_pin_sisego:read" accede a la bandeja
    Cuando pulsa "btnConsultar"
    Entonces el filtro "cboEecc" permanece restringido a "COBRA"
    Y los registros en "PDT APROBACION" y "APROBADO" muestran "ITEMPLAN", "FECHA ENVIO COTIZACIÓN" en formato "YYYY-MM-DD HH:MM:SS" y "USUARIO ENVIO COTIZACIÓN" (operador o "ROBOT COTIZACION")
    Y los registros en "RECHAZADO" sin envío previo muestran "ITEMPLAN" poblado con los campos de envío vacíos sin errores visuales.

  @happy_path @tools
  Escenario: Búsqueda en tiempo real, cambio de paginación y exportación Excel / CSV
    Dado que la grilla "tblCotizacionPinSisego" contiene múltiples registros consultados
    Cuando el usuario digita "CL-341582" en "txtBuscarRegistros"
    Entonces la tabla filtra dinámicamente mostrando solo la fila coincidente
    Cuando limpia el buscador, cambia "cboPaginacion" a "30 Registros" y pulsa "btnExportExcel"
    Entonces el sistema descarga el archivo ".xlsx" en codificación UTF-8 con las columnas informativas.

  @negative @validation
  Escenario: Verificación de opciones cerradas de Subproyecto y consulta sin resultados
    Dado que el usuario despliega "cboSubProyecto"
    Entonces visualiza únicamente las opciones comerciales "EMPRESAS", "NEGOCIO" y "MAYORISTA"
    Cuando ejecuta una consulta sin registros coincidentes
    Entonces el sistema limpia la grilla y despliega "MSG-FIJ-9212".

  @negative @security
  Escenario: Denegación de acceso a perfil no autorizado
    Dado que un usuario sin scope autorizado intenta ingresar a la bandeja
    Cuando el sistema valida sus permisos
    Entonces bloquea la vista y muestra "MSG-FIJ-9211".
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

![Filtros y grilla principal - COTIZACIÓN SISEGO / PIN](assets/Filtros%20y%20grilla%20principal.png)

* **Hallazgos Corroborados en la Captura:**
  * Título superior: `COTIZACIÓN SISEGO / PIN`.
  * 4 filtros en una fila (`SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`) y botón `CONSULTAR`.
  * Barra utilitaria con buscador `"Buscar registros..."`, selector `15 Registros` y controles de Impresión, Pantalla Completa y Descarga.
  * Grilla exacta de 13 columnas incluyendo `FECHA CREACION.` (normalizada en TO-BE a `FECHA CREACIÓN`), `FECHA ENVIO COTIZACIÓN` (`YYYY-MM-DD HH:MM:SS`), `USUARIO ENVIO COTIZACIÓN` y `ESTADO`, confirmando registros `RECHAZADO` (`CL-444677`, `CL-457166`) con campos de envío vacíos.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC).
* **Historia Relacionada (Continuación):** `HU-FIJ-296` (Modal de solo lectura `DATA COTIZACIÓN` con 14 parámetros técnicos de Web Smart).
* **Flujo Macro:** [planta_interna.md](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md) y [cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Naturaleza estrictamente de solo lectura explícita y verificada.
- [x] Acceso dual TDP + EECC con aislamiento de contrata (`RN-FIJ-017`) documentado.
- [x] Cero referencias a entidades físicas de base de datos, SQL o código legacy.
- [x] Evidencia visual corroborada y enlazada de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-16 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-295` basada en `HU-FIJ-295-input.md`, flujo `FL-FIJ-RT-GETCOTIZACIONPINSISEGO` y evidencia corroborada `Filtros y grilla principal.png`. |
| `1.0.1` | 2026-12-16 | Antigravity AI (Analista Docs-as-Code) | Incorporación quirúrgica de la Sección `3. Actores y Matriz de Responsabilidades (SoD)` con el desglose completo de perfiles RBAC autorizados (TDP + EECC) y reglas de segregación de funciones. |
