---
flow_id: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
name: "Flujo Oficial de Bandeja Cotización Individual (Sisegos)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 182
permission_parent_id: 230
module_id: 2
route: "/getBandejaCotizacionIndividual"
legacy_controller: "cf_cotizacion/C_bandeja_cotizacion_individual"
legacy_view: "vf_cotizacion/v_bandeja_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-033"
  - "HU-FIJ-034"
downstream_flow: "cotizacion-bandeja_validacion_cotizacion_sisegos.md"
related_flows:
  - "cotizacion-bandeja_validacion_cotizacion_sisegos.md"
  - "sisegos.md"
  - "../planta_interna/cotizacion_pin_sisego.md"
rbac:
  authorized_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC) - Rol Responsable Principal"
    - id: 131
      name: "TERRITORIO_INGENIERIA_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Sisegos B2B)"
    - id: 111
      name: "IMPLANTACION_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Implantación Sisegos)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial (TDP)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Auditoría (TDP)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
  - "RN-FIJ-026"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "High"
  labels: ["fija", "cotizacion", "sisego"]
  child_stories:
    - "HU-FIJ-033"
    - "HU-FIJ-034"
legacy_trace:
  route: "/getBandejaCotizacionIndividual"
  controller: "C_bandeja_cotizacion_individual"
  method: "index"
  permission_db_id: 182
  permission_parent_id: 230
  permission_name: "Bandeja Cotización Sisegos"
  tables_read: ["planobra", "cotizacion_sisego", "cotizacion_analisis"]
  views: ["v_bandeja_cotizacion_individual"]
last_updated: "2026-12-17"
---

# Bandeja Cotización Individual (Sisegos) — `COTIZACIÓN INDIVIDUAL` (`/getBandejaCotizacionIndividual`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`  
> **Título Literal en Interfaz:** `COTIZACIÓN INDIVIDUAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso Oficial RBAC:** `ID 182` — **Bandeja Cotización Sisegos** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial:** `/getBandejaCotizacionIndividual`  
> **Flujo Downstream (Validación Interna):** [cotizacion-bandeja_validacion_cotizacion_sisegos.md](cotizacion-bandeja_validacion_cotizacion_sisegos.md) (`Bandeja Validación Cotización Sisegos`, `/getBandejaValidCotizacion`)  
> **Plataforma Externa Integrada:** **Web Smart** (recepción de trama confirmada y dictamen final de aprobación/generación de `ItemPlan` o rechazo)  
> **Épica Madre:** `HL-133` | **Historias Relacionadas:** `HU-FIJ-033`, `HU-FIJ-034`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-026](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales de producción con nombres literales exactos de la interfaz)

> [!NOTE]
> **Desambiguación Arquitectural (Cotización Individual vs. Consulta PIN - SISEGO):**  
> Este documento especifica el módulo operativo **`COTIZACIÓN INDIVIDUAL`** (`/getBandejaCotizacionIndividual`, Permiso DB `182`, Padre `230` — Cotización), donde la Empresa Colaboradora (EECC) registra y envía la cotización individual de Sisegos hacia validación interna y Web Smart. No debe confundirse con el módulo de consulta de solo lectura **`COTIZACIÓN SISEGO / PIN`** (`/getCotizacionPinSisego`, Permiso DB `329`, Padre `54` — Planta Interna), documentado de forma independiente en [cotizacion_pin_sisego.md](../planta_interna/cotizacion_pin_sisego.md).

---

## 1. Actores, Alcance, Gobernanza RBAC e Integraciones

### 1.1 Actores y Responsabilidades del Módulo

La **Bandeja Cotización Individual (Sisegos)** (`COTIZACIÓN INDIVIDUAL`) centraliza la consulta de Sisegos pendientes de cotización, el registro técnico-económico individual mediante su formulario especializado y el seguimiento integral de los estados de validación interna y aprobación externa.

1. **Empresa Colaboradora (EECC) — Rol Responsable Principal:**
   * Es el actor operativo titular encargado de consultar los Sisegos asignados en estado `PDT COTIZACIÓN`, ingresar al formulario de cotización individual (mediante el ícono de lápiz en la columna `ACCIÓN`), registrar los parámetros técnicos, metrados, costos y los 3 archivos obligatorios (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), y enviar la cotización a validación interna.
   * En caso de observación o rechazo en la bandeja de validación, audita en la columna `ACCIÓN` el usuario, fecha y observación del Gestor TDP para subsanar la propuesta.
2. **Gestor de Integratel (TDP) — Rol Secundario de Acceso:**
   * Accede a la bandeja para consulta, seguimiento transversal de cartera y verificación de estados (`PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN`), así como auditoría de los montos cotizados y de la trazabilidad de confirmación.
   * Su dictamen vinculante (confirmar para envío a Web Smart o rechazar con observación) se ejecuta en el módulo complementario **Bandeja Validación Cotización Sisegos** ([cotizacion-bandeja_validacion_cotizacion_sisegos.md](cotizacion-bandeja_validacion_cotizacion_sisegos.md)).

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a `/getBandejaCotizacionIndividual` exige el **Permiso DB `182` (`Bandeja Cotización Sisegos`, Padre `230` — Cotización)**, asignado a **7 perfiles activos**:

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Rol Operativo y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC (Principal)** | `fija:cotizacion_sisego:write` | **Operador Principal:** Consulta Sisegos asignados a su contrata, accede al formulario de cotización y envía propuestas a confirmación. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Seguimiento y verificación de estados, costos cotizados y trazabilidad de confirmación de Sisegos B2B. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:cotizacion_sisego:read` | Monitoreo operativo de solicitudes Sisego en fase de cotización y confirmación. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Supervisión territorial de cartera de cotizaciones individuales. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Soporte operativo, verificación de registros y asistencia en incidencias de cotización. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:read` | Seguimiento ejecutivo de cartera, plazos y estatus de bandeja de confirmación. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría transversal de estados, trazabilidad y soporte técnico. |

### 1.3 Matriz de Gobernanza RACI

| Etapa del Flujo | Empresa Colaboradora (EECC) | Gestor Integratel (TDP) | HubLean Core | Plataforma Web Smart |
| :--- | :---: | :---: | :---: | :---: |
| **1. Consulta y Filtrado en `COTIZACIÓN INDIVIDUAL`** | **A / R** | **R** (Seguimiento) | **R** (Consulta) | I |
| **2. Registro y Envío en Formulario de Cotización** | **A / R** | I | **R** (Cálculos, adjuntos y paso a `PDT CONFIRMACIÓN`) | I |
| **3. Revisión en Bandeja Validación Cotización Sisegos** | C / I | **A / R** (Confirma o Rechaza) | **R** (Actualiza `BAND. CONFIRMACIÓN` y envía trama) | I |
| **4. Dictamen Final y Generación de ItemPlan** | I | I | **R** (Registra Aprobado + `ItemPlan` o Rechazado) | **A / R** (Aprobación / Rechazo final) |

### 1.4 Integración con Otros Módulos y Plataformas

* **Bandeja Validación Cotización Sisegos (`/getBandejaValidCotizacion`):** Bandeja intermedia ([cotizacion-bandeja_validacion_cotizacion_sisegos.md](cotizacion-bandeja_validacion_cotizacion_sisegos.md)) donde el Gestor de Integratel revisa y confirma (o rechaza con observación) la cotización registrada por la EECC antes de remitir la trama a Web Smart.
* **Web Smart:** Plataforma comercial externa que recibe la trama confirmada por el Gestor TDP y devuelve la respuesta final:
  * **Aprobación:** El Sisego pasa a estado **Aprobado** y se genera formalmente el **`ItemPlan`**.
  * **Rechazo:** El Sisego queda en estado **Rechazado** y concluye ahí el flujo de la obra.

---

## 2. Objetivo y Ciclo de Estados (`SITUACIÓN` / `ESTADO`)

### 2.1 Objetivo Operativo
Permitir a la Empresa Colaboradora (EECC) cotizar individualmente los estudios y proyectos Sisegos —con cálculo automático de duración, costo adicional de zona rural y costo total, más adjuntos técnicos obligatorios— y brindar trazabilidad completa del avance entre la validación interna y la aprobación final de Web Smart.

### 2.2 Secuencia Canónica de Estados del Sisego

1. **`PDT COTIZACIÓN`:**
   * Estado inicial del Sisego listo para que la EECC ingrese al formulario de cotización individual mediante el **ícono de lápiz** en la columna `ACCIÓN`.
2. **`PDT CONFIRMACIÓN`:**
   * Una vez que la EECC registra y envía la cotización (`ENVIAR COTIZACION`), el registro pasa a `PDT CONFIRMACIÓN` y viaja a la **Bandeja Validación Cotización Sisegos** para revisión del Gestor de Integratel.
   * El ícono de lápiz desaparece de la columna `ACCIÓN`.
   * Las columnas `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` permanecen vacías mientras el Gestor TDP no atienda el registro.
   * **Desvío por Rechazo Interno:** Si el Gestor de Integratel rechaza la cotización en la bandeja de validación, el registro se marca en `BAND. CONFIRMACIÓN` como **`Rechazado en Bandeja de Confirmación`** y muestra en la columna `ACCIÓN` el **usuario**, **fecha** y **observación** del rechazo emitido por el Gestor TDP.
3. **`PDT APROBACIÓN`:**
   * Cuando el Gestor de Integratel acepta y confirma la cotización en la Bandeja Validación Cotización Sisegos y remite la trama hacia **Web Smart**:
     * `BAND. CONFIRMACIÓN` se actualiza a **`Aprobado en Bandeja de Confirmación`** (registrando usuario y fecha).
     * Se actualiza `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`.
     * El Sisego sale de la cola de confirmación y pasa a estado **`PDT APROBACIÓN`**, a la espera de la respuesta externa de Web Smart.
4. **Respuesta Final de Web Smart (`Aprobado` / `Rechazado`):**
   * **Si Web Smart aprueba:** El Sisego pasa a estado **`Aprobado`** y se genera el **`ItemPlan`** para continuar el despliegue de obra.
   * **Si Web Smart rechaza:** El Sisego queda en estado **`Rechazado`** y concluye definitivamente el flujo de la obra.

### 2.3 Matriz de Transiciones de Estado

| Estado Origen (`ESTADO`) | Acción / Actor | Estado Destino (`ESTADO`) | Valor en `BAND. CONFIRMACIÓN` | Efecto en Columna `ACCIÓN` y Fechas |
| :--- | :--- | :--- | :--- | :--- |
| **`PDT COTIZACIÓN`** | EECC completa formulario y confirma `"Sí, guardar los datos"` | **`PDT CONFIRMACIÓN`** | *(Vacío mientras no sea atendida)* | Desaparece el ícono de lápiz; `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` vacías. |
| **`PDT CONFIRMACIÓN`** | Gestor TDP rechaza en Bandeja Validación Cotización Sisegos | Retorna a corrección / rechazado en confirmación | `Rechazado en Bandeja de Confirmación` | Muestra **usuario**, **fecha** y **observación** del rechazo registrado por el Gestor TDP. |
| **`PDT CONFIRMACIÓN`** | Gestor TDP confirma en Bandeja Validación Cotización Sisegos | **`PDT APROBACIÓN`** | `Aprobado en Bandeja de Confirmación` | Se registran usuario y fecha de confirmación; se actualiza `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`; se remite trama a Web Smart. |
| **`PDT APROBACIÓN`** | Web Smart devuelve dictamen favorable | **`Aprobado`** | `Aprobado en Bandeja de Confirmación` | Se genera formalmente el **`ItemPlan`** de la obra. |
| **`PDT APROBACIÓN`** | Web Smart devuelve rechazo comercial/técnico | **`Rechazado`** | `Aprobado en Bandeja de Confirmación` | Concluye definitivamente el flujo de la obra sin generar `ItemPlan`. |

---

## 3. Filtros Superiores y Estructura de la Grilla Principal (`COTIZACIÓN INDIVIDUAL`)

### 3.1 Filtros Superiores de Búsqueda (Nombres Literales)

| N° | Nombre Literal del Filtro | Tipo de Control UI | Valores / Catálogo Exacto | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`SUB PROYECTO`** | Menú desplegable (`select`) | **Limitado exclusivamente a 3 opciones:** `EMPRESAS`, `NEGOCIO`, `MAYORISTA`. | Acota los Sisegos según su subproyecto comercial. |
| **2** | **`SITUACIÓN`** | Menú desplegable con buscador interno (`select2`) | **3 opciones exactas:** `PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`. | Filtra la cartera según el estado vigente en el ciclo de cotización. |
| **3** | **`EECC`** | Menú desplegable (`select`) | Catálogo de Empresas Colaboradoras de Planta Fija (ej. `COBRA`, `COMFICA`, `DOMINION`, `LARI`). | Filtra por contrata asignada (aislado a su empresa en sesión de EECC). |
| **4** | **`JEFATURA`** | Menú desplegable (`select`) | Catálogo de jefaturas territoriales (ej. `LIMA`, `CUSCO`, `AREQUIPA`, `HUANUCO`, `HUARAZ`, `PUNO`). | Filtra según demarcación territorial del nodo/central. |
| **5** | **`STATUS BANDEJA CONFIRMACIÓN`** | Menú desplegable (`select`) | Estados de la bandeja de validación interna (ej. `Aprobado en Bandeja de Confirmación`, `Rechazado en Bandeja de Confirmación`). | Permite filtrar si la cotización ya fue validada o rechazada en la bandeja de confirmación. |
| **-** | **`CONSULTAR`** | Botón de acción principal | Disparador de búsqueda. | Ejecuta la consulta aplicando los filtros seleccionados y carga la grilla principal. |

### 3.2 Controles Utilitarios de la Grilla Principal

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real sobre las columnas visibles de la tabla.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`"15 Filas"`**, ampliable para gestionar el volumen de visualización (**`30`**, **`45`** o **`Todo`**).
* **Botones Utilitarios de Cabecera:** **Imprimir**, **Pantalla Completa (Full Screen)** y **Exportación/Descarga** en formatos **`.csv`** o **`.xlsx`** del dataset consultado.

### 3.3 Columnas Exactas de la Tabla Principal (19 Columnas)

| N° | Nombre Literal de Columna | Tipo / Control UI | Ejemplos Reales | Descripción Funcional y Reglas de Presentación |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | Acción contextual / texto | Ícono de **lápiz** / detalle de rechazo / vacío | En `PDT COTIZACIÓN`: muestra ícono de **lápiz** que redirige al formulario de cotización individual. Si fue rechazado en bandeja de confirmación: muestra **usuario**, **fecha** y **observación** del Gestor TDP. En `PDT CONFIRMACIÓN` tras el envío: desaparece el ícono de lápiz. |
| **2** | **`CODIGO`** | Alfanumérico + lupa | `CL-480672` | Código `CL` identificador de la solicitud. Incluye **ícono de lupa** de consulta. |
| **3** | **`SUBPROYECTO`** | Texto | `EMPRESAS`, `NEGOCIO`, `MAYORISTA` | Subproyecto comercial asociado al Sisego. |
| **4** | **`SISEGO`** | Alfanumérico + lupa | `2025-05-359071` | Código identificador del Sisego. Incluye **ícono de lupa** de consulta. |
| **5** | **`EECC`** | Texto | `COBRA`, `COMFICA`, `DOMINION`, `LARI` | Razón social de la Empresa Colaboradora asignada. |
| **6** | **`MDF`** | Código técnico | `MOU1`, `CUCU`, `ARMA`, `HNHU` | Central telefónica o nodo MDF asociado. |
| **7** | **`DISTRITO`** | Texto | `SANTIAGO DE SURCO`, `CUSCO`, `WANCHAQ`, `ISLAY` | Distrito geográfico de ubicación del cliente/nodo. |
| **8** | **`JEFATURA`** | Texto | `LIMA`, `CUSCO`, `AREQUIPA`, `HUANUCO`, `HUARAZ`, `PUNO` | Jefatura territorial asignada. |
| **9** | **`TIPO SISEGO`** | Texto | `RESPALDO`, `PRINCIPAL` | Tipificación del estudio o proyecto Sisego. |
| **10** | **`COSTO MAT`** | Numérico / Moneda | Importe cotizado | Importe de materiales cotizado por la EECC. |
| **11** | **`COSTO MO`** | Numérico / Moneda | Importe cotizado | Importe de mano de obra cotizado por la EECC. |
| **12** | **`CLASIFICACIÓN`** | Texto | `Estudio Especial Gris`, `Traslado Interno`, `Estudio de Campo` | Categoría o clasificación técnica de la solicitud. |
| **13** | **`FECHA CREACION.`** | Fecha y hora | `2025-05-07 00:27:21` | Fecha y hora de creación del registro en PlanObra. |
| **14** | **`BANDEJA`** | Texto | `BANDEJA EECC` | Indica la bandeja operativa actual en la que reside el registro. |
| **15** | **`BAND. CONFIRMACIÓN`** | Texto / Estado | `Aprobado en Bandeja de Confirmación`, `Rechazado en Bandeja de Confirmación` | Estado de revisión en la bandeja de validación interna (vacío mientras permanezca sin atender en `PDT CONFIRMACIÓN`). |
| **16** | **`FECHA ENVIO COTIZACIÓN`** | Fecha y hora | `YYYY-MM-DD HH:MM:SS` | Fecha y hora en que se envió la cotización confirmada hacia Web Smart (se actualiza tras aprobación del Gestor TDP en bandeja de validación). |
| **17** | **`USUARIO ENVIO COTIZACIÓN`** | Texto | Usuario responsable | Usuario responsable del envío hacia Web Smart (vacío mientras no se confirme). |
| **18** | **`ESTADO`** | Estado | `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN` | Estado general del Sisego dentro del flujo de cotización. |
| **19** | **`PAQUETIZADO`** | Indicador | `SI` / `NO` | Señaliza si el Sisego corresponde o no al modelo paquetizado. |

---

## 4. Formulario de Cotización Individual (`FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`)

Al pulsar el **ícono de lápiz** en la columna `ACCIÓN` de un registro en `PDT COTIZACIÓN`, el sistema abre el formulario de cotización individual con la cabecera literal:
**`FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`**

### 4.1 Matriz de los 24 Campos del Formulario

| N° | Nombre Literal del Campo | Tipo de Control UI | Estado / Editabilidad | Reglas de Negocio y Comportamiento Dinámico |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **`TIPO RED`** | Menú desplegable | Editable | Placeholder `"Seleccionar Tipo de Red"`. |
| **2** | **`NODO PRINCIPAL`** | Menú desplegable | Editable | Alimentado por el catálogo de centrales / nodos MDF. |
| **3** | **`NODO RESPALDO`** | Menú desplegable | Editable | Permite seleccionar el nodo de respaldo cercano si el principal no estuviera disponible. |
| **4** | **`¿EBC?`** | Menú desplegable | Editable | Placeholder `"Seleccionar SI/NO"`. Si se selecciona **`SI`**, habilita la selección de la Estación Base Celular (EBC) correspondiente. |
| **5** | **`FACILIDADES DE RED`** | Campo de texto | Editable | Detalle de facilidades técnicas disponibles en red. |
| **6** | **`CANTIDAD CTO`** | Numérico | Editable | Cantidad de Cajas Terminales Ópticas proyectadas. |
| **7** | **`METROS TENDIDO AÉREO`** | Numérico | Editable | Metraje proyectado de tendido aéreo. |
| **8** | **`METROS TENDIDO SUBTERRANEO`** | Numérico | Editable | Metraje proyectado de tendido subterráneo. |
| **9** | **`METROS NUEVA CANALIZACIÓN`** | Numérico | Editable | Metraje de nueva canalización requerida. |
| **10** | **`CANT. CAMARAS NUEVAS`** | Numérico | Editable | Cantidad de cámaras nuevas a construir. |
| **11** | **`CANT. POSTES NUEVOS`** | Numérico | Editable | Cantidad de postes nuevos proyectados. |
| **12** | **`CANT. POSTES DE APOYO`** | Numérico | Editable | Cantidad de postes de apoyo requeridos. |
| **13** | **`CANT. APERTURA DE CÁMARA`** | Numérico | Editable | Cantidad de aperturas de cámara requeridas. |
| **14** | **`REQUIERE SEIA`** | Menú desplegable (`Seleccionar`) | **Bloqueado automáticamente** | Campo bloqueado de solo lectura por el sistema. |
| **15** | **`REQUIERE APROBACION MML, MTC`** | Campo / Selector | **Bloqueado automáticamente** | Campo bloqueado automáticamente *(nota funcional: motivo de bloqueo aún no documentado funcionalmente)*. |
| **16** | **`REQUIERE APROBACION INC(PMA)`** | Menú desplegable (`Seleccionar`: `SI` / `NO`) | Editable | **Dispara dos reglas automáticas críticas:** (1) **Duración en días:** si es `NO`, asigna hasta **`210 días`**; si es `SI`, baja automáticamente a **`105 días`** (valores ajustables/editables). (2) **Costo Adicional Zona Rural:** si es **`SI`**, agrega automáticamente **`25,000`** en `COSTO ADICIONALES ZONA RURAL S./`; si es **`NO`**, no agrega dicho monto. |
| **17** | **`DURACIÓN (DÍAS)`** | Numérico calculado | Calculado / bloqueado visualmente según `INC(PMA)` | Refleja el plazo calculado a partir de `REQUIERE APROBACION INC(PMA)` (`210` días si `NO`, `105` días si `SI`, con regla de ajuste cuando aplica). |
| **18** | **`TIPO DISEÑO`** | Menú desplegable (Crítico) | Editable | **13 opciones exactas:** `AP`, `Creación AP`, `Traslado`, `Fibra Oscura`, `Clúster`, `Clúster de Edificio`, `Habilitación`, `Estudio de Campo`, `UM`, `UM Edificio`, `Obra Civil`, `Media Potencia`, `Estudio KTB`. **Regla crítica:** Define las variaciones posteriores del flujo de Sisegos (ej. diseños que no permiten materiales traídos del **LMCM**, diseños que no requieren licencias, diseños sin fibra óptica o diseños que solo trabajan una estación de obra civil). |
| **19** | **`COSTO OBRA CIVIL`** | Numérico | Editable | Importe de obra civil cotizado (integra el cálculo de `COSTO TOTAL S./`). |
| **20** | **`COSTO MATERIALES`** | Numérico | Editable | Importe de materiales cotizado (integra el cálculo de `COSTO TOTAL S./`). |
| **21** | **`COSTO MANO DE OBRA`** | Numérico | Editable | Importe de mano de obra cotizado (integra el cálculo de `COSTO TOTAL S./`). |
| **22** | **`COSTO EXPEDIENTE EIA,CIRA,PMEA S./`** | Menú desplegable | Restringido a valor único **`0`** | Únicamente permite seleccionar el valor **`0`** (no permite digitar otro monto). |
| **23** | **`COSTO ADICIONALES ZONA RURAL S./`** | Numérico calculado | Automático según `INC(PMA)` | Se autocompleta con **`25,000`** cuando `REQUIERE APROBACION INC(PMA)` = `SI`; en `NO` permanece en `0` / sin recargo. |
| **24** | **`COSTO TOTAL S./`** | Numérico calculado | Solo lectura (Automático) | Sumatoria automática de los costos ingresados (`COSTO MANO DE OBRA` + `COSTO MATERIALES` + `COSTO OBRA CIVIL` + `COSTO ADICIONALES ZONA RURAL S./` cuando aplique). |

### 4.2 Archivos Adjuntos Obligatorios, Comentario y Envío

* **Adjuntos Obligatorios (`Tamaño Máximo por un archivo 40 MB`):**
  1. **`PERFIL`** (`Elegir archivo`) — Sustento técnico de perfil/diseño (máx. 40 MB).
  2. **`SISEGO COTIZADO`** (`Elegir archivo`) — Expediente/presupuesto del Sisego cotizado (máx. 40 MB).
  3. **`RUTAS (KMZ)`** (`Elegir archivo`) — Traza georreferenciada de rutas en formato KMZ (máx. 40 MB).
* **`COMENTARIO`:** Campo de texto editable para observaciones adicionales de la EECC.
* **Secuencia de Envío (`ENVIAR COTIZACION`):**
  1. La EECC pulsa el botón principal **`ENVIAR COTIZACION`**.
  2. El sistema despliega el diálogo de confirmación con la acción **`"Sí, guardar los datos"`**.
  3. Al confirmar, persiste la cotización, transiciona el estado a **`PDT CONFIRMACIÓN`**, despliega el mensaje de envío exitoso y, al pulsar **`"OK"`**, redirige nuevamente a la vista inicial de `COTIZACIÓN INDIVIDUAL`.

### 4.3 Tabla Inferior de Detalle Técnico del Sisego (Solo Lectura — 17 Columnas Exactas)

En la parte inferior del formulario se despliega una tabla informativa de solo lectura con los datos técnicos recibidos para el Sisego, compuesta exactamente por **17 columnas**:

| N° | Columna Exacta | N° | Columna Exacta | N° | Columna Exacta |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **1** | `SISEGO` | **7** | `TIPO CLIENTE` | **13** | `PISO` |
| **2** | `ID` | **8** | `NRO PISOS` | **14** | `INTERIOR` |
| **3** | `CLIENTE` | **9** | `DEPARTAMENTO` | **15** | `LATITUD` |
| **4** | `DESCRIPCION` | **10** | `PROVINCIA` | **16** | `LONGITUD` |
| **5** | `ACCESO CLIENTE` | **11** | `DISTRITO` | **17** | `NOMBRE ESTUDIO` |
| **6** | `TENDIDO EXTERNO` | **12** | `DIRECCION` | — | — |

---

## 5. Diagramas del Proceso (Mermaid Nativo)

### 5.1 Diagrama de Flujo Operativo End-to-End

```mermaid
flowchart TD
    subgraph S1 ["1. Bandeja COTIZACIÓN INDIVIDUAL (/getBandejaCotizacionIndividual)"]
        Start(["🟢 Inicio: EECC o Gestor TDP accede con Permiso DB 182"]) --> Filters["Aplicar 5 filtros: SUB PROYECTO (EMPRESAS/NEGOCIO/MAYORISTA), SITUACIÓN, EECC, JEFATURA, STATUS BANDEJA CONFIRMACIÓN"]
        Filters --> Consultar["Accionar botón CONSULTAR"]
        Consultar --> Grid["Desplegar Grilla de 19 Columnas ('15 Filas' por defecto + Buscar registros + Imprimir/Full Screen/Exportar)"]
        Grid --> CheckState{"¿Estado del Sisego en grilla?"}
        CheckState -- "PDT COTIZACIÓN" --> Pencil["Mostrar ícono de lápiz en ACCIÓN"]
        CheckState -- "Rechazado en Bandeja de Confirmación" --> ShowRej["Mostrar usuario, fecha y observación del Gestor TDP en ACCIÓN"]
        CheckState -- "PDT CONFIRMACIÓN / PDT APROBACIÓN" --> NoPencil["Sin ícono de lápiz; consulta de trazabilidad y lupas en CODIGO/SISEGO"]
    end

    subgraph S2 ["2. Formulario de Cotización Individual (EECC)"]
        Pencil --> OpenForm["Abrir FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO) + Tabla Técnica Inferior (17 cols)"]
        OpenForm --> FillData["Completar 24 campos (TIPO RED, NODO PRINCIPAL/RESPALDO, ¿EBC?, metrados, TIPO DISEÑO, costos)"]
        FillData --> CheckInc{"¿REQUIERE APROBACION INC(PMA)?"}
        CheckInc -- "SI" --> IncSi["Duración = 105 días + COSTO ADICIONALES ZONA RURAL S./ = 25,000"]
        CheckInc -- "NO" --> IncNo["Duración = hasta 210 días + Sin costo adicional zona rural"]
        IncSi --> CalcTotal["Recalcular COSTO TOTAL S./ automáticamente + Cargar 3 adjuntos obligatorios (PERFIL, SISEGO COTIZADO, RUTAS KMZ <= 40 MB)"]
        IncNo --> CalcTotal
        CalcTotal --> ClickSend["Clic en ENVIAR COTIZACION -> Confirmar 'Sí, guardar los datos'"]
        ClickSend --> MsgOk["Mostrar mensaje de éxito -> Clic 'OK' -> Redirigir a bandeja inicial"]
        MsgOk --> StatePdtConf["Estado pasa a PDT CONFIRMACIÓN (BAND. CONFIRMACIÓN, FECHA/USUARIO ENVIO vacíos)"]
    end

    subgraph S3 ["3. Validación Interna (Gestor TDP) y Respuesta Externa (Web Smart)"]
        StatePdtConf --> ValBandeja["Bandeja Validación Cotización Sisegos (/getBandejaValidCotizacion)"]
        ValBandeja --> DecTdp{"¿Gestor TDP confirma cotización?"}
        DecTdp -- "Rechaza" --> TdpRej["BAND. CONFIRMACIÓN = Rechazado en Bandeja de Confirmación (usuario, fecha, observación)"]
        TdpRej --> ShowRej
        DecTdp -- "Confirma" --> TdpOk["BAND. CONFIRMACIÓN = Aprobado en Bandeja de Confirmación + Actualizar FECHA ENVIO COTIZACIÓN + Estado = PDT APROBACIÓN"]
        TdpOk --> WebSmart["Remitir trama confirmada a plataforma externa Web Smart"]
        WebSmart --> DecWs{"¿Dictamen final de Web Smart?"}
        DecWs -- "Aprueba" --> WsOk(["🟢 Estado Aprobado: Se genera el ItemPlan"])
        DecWs -- "Rechaza" --> WsRej(["🔴 Estado Rechazado: Concluye flujo de la obra"])
    end
```

### 5.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Bandeja COTIZACIÓN INDIVIDUAL (/getBandejaCotizacionIndividual)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PlanObra / Cotización)
    actor Gestor as Gestor Integratel (TDP)
    participant ValUI as Bandeja Validación Cotización Sisegos (/getBandejaValidCotizacion)
    participant WS as Plataforma Externa Web Smart

    Note over EECC,DB: 1. Consulta y Apertura de Formulario
    EECC->>UI: Aplica filtros (SUB PROYECTO, SITUACIÓN=PDT COTIZACIÓN, EECC, JEFATURA) y pulsa CONSULTAR
    UI->>Core: Consulta cartera con Permiso DB 182
    Core->>DB: Recupera registros (19 columnas, 15 filas por defecto)
    DB-->>Core: Dataset de cotizaciones individuales
    Core-->>UI: Renderiza grilla con ícono de lápiz en registros PDT COTIZACIÓN

    EECC->>UI: Clic en ícono de lápiz (ACCIÓN) del registro CL-480672
    UI->>Core: Solicita ficha técnica del Sisego (17 columnas) y catálogos del formulario
    Core-->>UI: Despliega FORMULARIO - CL-480672 (24 campos + 3 adjuntos + tabla 17 columnas)

    Note over EECC,DB: 2. Registro de Cotización y Paso a PDT CONFIRMACIÓN
    EECC->>UI: Completa campos, selecciona INC(PMA) (calcula 105/210 días y 25,000), TIPO DISEÑO, costos (suma COSTO TOTAL S./) y adjunta PERFIL, SISEGO COTIZADO, RUTAS (KMZ) <= 40 MB
    EECC->>UI: Clic en ENVIAR COTIZACION y confirma "Sí, guardar los datos"
    UI->>Core: Envía cotización + 3 archivos obligatorios
    Core->>DB: Persiste cotización y actualiza estado a PDT CONFIRMACIÓN (BAND. CONFIRMACIÓN y FECHA/USUARIO ENVIO vacíos)
    DB-->>Core: Confirmación transaccional
    Core-->>UI: Mensaje de envío exitoso (Botón OK -> retorno a bandeja inicial sin ícono de lápiz)

    Note over Gestor,WS: 3. Validación Interna y Dictamen de Web Smart
    Gestor->>ValUI: Revisa cotización en Bandeja Validación Cotización Sisegos
    alt Gestor TDP Rechaza
        Gestor->>ValUI: Registra rechazo con observación
        ValUI->>DB: Marca BAND. CONFIRMACIÓN = Rechazado en Bandeja de Confirmación (usuario, fecha, observación visibles en ACCIÓN)
    else Gestor TDP Confirma
        Gestor->>ValUI: Confirma cotización para envío a Web Smart
        ValUI->>Core: Actualiza BAND. CONFIRMACIÓN = Aprobado en Bandeja de Confirmación, FECHA ENVIO COTIZACIÓN y estado = PDT APROBACIÓN
        Core->>WS: Remite trama confirmada a Web Smart
        alt Web Smart Aprueba
            WS-->>Core: Dictamen Aprobado
            Core->>DB: Actualiza estado a Aprobado y genera ItemPlan
        else Web Smart Rechaza
            WS-->>Core: Dictamen Rechazado
            Core->>DB: Actualiza estado a Rechazado (fin del flujo)
        end
    end
```

---

## 6. Reglas de Negocio Vinculadas y Matriz de Excepciones (SSOT)

### 6.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control RBAC e Inmutabilidad de Claves):** El acceso exige Permiso DB `182` (Padre `230`). Los códigos `CODIGO` (`CL-XXXXXX`), `SISEGO` y los 17 campos de la tabla técnica inferior son inmutables y de solo lectura.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Segregación de Funciones SoD y Trazabilidad):** La EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127]) formula y envía la cotización; la confirmación o rechazo interno previo a Web Smart corresponde exclusivamente al Gestor TDP en la Bandeja Validación Cotización Sisegos (`/getBandejaValidCotizacion`).
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Ciclo de Estados de Cotización Individual):** La edición mediante ícono de lápiz se habilita exclusivamente en `PDT COTIZACIÓN`. Al enviar pasa a `PDT CONFIRMACIÓN` (desaparece el lápiz); tras confirmación TDP pasa a `PDT APROBACIÓN`; tras respuesta de Web Smart pasa a `Aprobado` (con generación de `ItemPlan`) o `Rechazado` (fin del flujo).
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Validación Obligatoria Previa a Web Smart):** Toda cotización registrada por la EECC debe pasar obligatoriamente por la confirmación del Gestor de Integratel en la Bandeja Validación Cotización Sisegos antes de transmitirse a Web Smart.
* **[RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md) (Integración con Web Smart y Reglas de `TIPO DISEÑO`):** El `TIPO DISEÑO` seleccionado entre las 13 opciones oficiales determina las variaciones operativas aguas abajo en el flujo de Sisegos (restricción de materiales traídos del **LMCM**, exoneración de licencias, proyectos sin fibra óptica o proyectos limitados a una estación de obra civil).
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Adjuntos Obligatorios y Límite de Peso 40 MB):** Para enviar la cotización es mandatorio adjuntar los 3 archivos (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`), respetando el límite máximo de **40 MB por archivo**.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Aislamiento por Empresa Colaboradora y Subproyectos Comerciales):** Las EECC visualizan y cotizan únicamente sus registros asignados. El filtro `SUB PROYECTO` está restringido exclusivamente a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Cálculos Automáticos de `INC(PMA)`, Zona Rural y Costo Total):**
  * Si `REQUIERE APROBACION INC(PMA)` = `SI`: la duración automática baja a **`105 días`** y se suma automáticamente **`25,000`** en `COSTO ADICIONALES ZONA RURAL S./`.
  * Si `REQUIERE APROBACION INC(PMA)` = `NO`: la duración automática es de hasta **`210 días`** y no se agrega monto de zona rural.
  * `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` permite seleccionar únicamente **`0`**.
  * `COSTO TOTAL S./` equivale a la sumatoria automática de `COSTO MANO DE OBRA` + `COSTO MATERIALES` + `COSTO OBRA CIVIL` + `COSTO ADICIONALES ZONA RURAL S./` (cuando aplique).
  * `REQUIERE SEIA` y `REQUIERE APROBACION MML, MTC` permanecen bloqueados automáticamente.
* **[RN-FIJ-026](../../../../../01_glosario/reglas_negocio/fija.md) (Trazabilidad de Rechazo en Bandeja de Confirmación):** Todo rechazo efectuado por el Gestor TDP en la bandeja de validación expone en la columna `ACCIÓN` el usuario, la fecha y la observación registrada, junto con el estado `Rechazado en Bandeja de Confirmación` en `BAND. CONFIRMACIÓN`.

### 6.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad de sesión activa | `MSG-FIJ-761` | Sesión expirada | Redirige al login bloqueando consulta o envío. | `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."` |
| Perfil sin Permiso DB `182` | `MSG-FIJ-762` | Acceso no autorizado | Deniega el ingreso a `/getBandejaCotizacionIndividual` con HTTP `403`. | `"Acceso denegado: Se requiere Permiso DB 182 para acceder a la Bandeja Cotización Individual (Sisegos)."` |
| Consulta sin coincidencias | `MSG-FIJ-763` | `DATA_NOT_FOUND` | Limpia el cuerpo de la grilla con aviso informativo. | `"No se encontraron cotizaciones individuales que coincidan con los filtros ingresados."` |
| Falta de campos obligatorios o adjuntos | `MSG-FIJ-764` | `VAL_REQUIRED_FORM` | Bloquea el envío resaltando campos o archivos faltantes (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`). | `"Debe completar los campos obligatorios y adjuntar los archivos PERFIL, SISEGO COTIZADO y RUTAS (KMZ)."` |
| Archivo adjunto excede 40 MB | `MSG-FIJ-768` | `VAL_MAX_FILE_SIZE` | Rechaza el archivo cargado indicando el tope por archivo. | `"El archivo seleccionado supera el tamaño máximo permitido de 40 MB por archivo."` |
| Diálogo confirmatorio de envío | `MSG-FIJ-769` | Confirmación previa | Solicita confirmación explícita mediante botón `"Sí, guardar los datos"`. | `"¿Está seguro de enviar la cotización individual?"` |
| Envío exitoso de cotización EECC | `MSG-FIJ-770` | `COTIZACION_SENT_OK` | Persiste cotización, pasa a `PDT CONFIRMACIÓN` y al pulsar `"OK"` retorna a la bandeja inicial. | `"Cotización enviada exitosamente a la Bandeja de Confirmación."` |

---

## 7. Desglose Operacional y Desacoplamiento (Base para Historias de Usuario INVEST)

### 7.1 Catálogo de Capacidades Operativas Nucleares

#### Capacidad 1: Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja `COTIZACIÓN INDIVIDUAL` [`HU-FIJ-033`]
* **Propósito Operativo:** Permitir a Empresas Colaboradoras (EECC) y Gestores TDP consultar y monitorear los Sisegos mediante los 5 filtros superiores literales (`SUB PROYECTO` cerrado a `EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `SITUACIÓN` con `PDT COTIZACIÓN`/`PDT APROBACIÓN`/`PDT CONFIRMACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`) y el botón `CONSULTAR`, visualizando la grilla de 19 columnas (`"15 Filas"` por defecto, ampliable a `30`, `45` o `Todo`, buscador `"Buscar registros..."`, Imprimir, Pantalla Completa y Exportación `.csv`/`.xlsx`), lupas de consulta en `CODIGO`/`SISEGO`, acciones contextuales en `ACCIÓN` (lápiz en `PDT COTIZACIÓN`, desaparición del lápiz en `PDT CONFIRMACIÓN`, o usuario/fecha/observación ante rechazo) y trazabilidad de confirmación (`Aprobado en Bandeja de Confirmación`, `FECHA ENVIO COTIZACIÓN`, pase a `PDT APROBACIÓN`).

#### Capacidad 2: Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos [`HU-FIJ-034`]
* **Propósito Operativo:** Permitir a la EECC abrir `FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)` desde el ícono de lápiz, revisar la tabla técnica inferior de solo lectura (17 columnas), completar los 24 campos aplicando automáticamente las reglas de `¿EBC?`, campos bloqueados (`REQUIERE SEIA`, `REQUIERE APROBACION MML, MTC`), `REQUIERE APROBACION INC(PMA)` (`105`/`210` días y `25,000` en zona rural), 13 opciones de `TIPO DISEÑO`, selector restringido a `0` en `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` y sumatoria en `COSTO TOTAL S./`, cargar los 3 adjuntos obligatorios de hasta 40 MB (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), agregar `COMENTARIO` y confirmar `"Sí, guardar los datos"` en `ENVIAR COTIZACION` para transicionar el registro a `PDT CONFIRMACIÓN` y retornar a la bandeja inicial.

### 7.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Gestión y Registro en Bandeja Cotización Individual (Sisegos) (/getBandejaCotizacionIndividual)

  Escenario: Consulta multicriterio en COTIZACIÓN INDIVIDUAL con 5 filtros literales y grilla de 19 columnas
    Dado que un usuario EECC o Gestor TDP con Permiso DB 182 accede a "/getBandejaCotizacionIndividual"
    Cuando selecciona "EMPRESAS" en "SUB PROYECTO" y "PDT COTIZACIÓN" en "SITUACIÓN" y pulsa "CONSULTAR"
    Entonces el sistema despliega la grilla de 19 columnas con paginación por defecto en "15 Filas"
    Y muestra el ícono de lápiz en la columna "ACCIÓN" para los registros en "PDT COTIZACIÓN"
    Y muestra ícono de lupa de consulta en las columnas "CODIGO" y "SISEGO".

  Escenario: Registro de cotización individual con regla INC(PMA)=SI, cálculo automático y 3 adjuntos obligatorios
    Dado que la EECC hace clic en el ícono de lápiz de un Sisego en estado "PDT COTIZACIÓN"
    Cuando visualiza "FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)" y la tabla técnica inferior de 17 columnas
    Y selecciona "SI" en "REQUIERE APROBACION INC(PMA)"
    Entonces "DURACIÓN (DÍAS)" se ajusta automáticamente a "105" y "COSTO ADICIONALES ZONA RURAL S./" se autocompleta con "25,000"
    Cuando selecciona un "TIPO DISEÑO" válido, ingresa "COSTO OBRA CIVIL", "COSTO MATERIALES" y "COSTO MANO DE OBRA"
    Entonces "COSTO TOTAL S./" calcula automáticamente la sumatoria incluyendo los "25,000" de zona rural
    Cuando adjunta "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)" (cada uno menor o igual a 40 MB), pulsa "ENVIAR COTIZACION" y confirma "Sí, guardar los datos"
    Entonces el sistema muestra el mensaje de envío exitoso, al pulsar "OK" redirige a la bandeja inicial
    Y el registro pasa a estado "PDT CONFIRMACIÓN" sin el ícono de lápiz y con "BAND. CONFIRMACIÓN", "FECHA ENVIO COTIZACIÓN" y "USUARIO ENVIO COTIZACIÓN" vacías.

  Escenario: Seguimiento post-confirmación del Gestor TDP hacia Web Smart
    Dado que el Gestor de Integratel confirma la cotización en "Bandeja Validación Cotización Sisegos"
    Cuando el usuario consulta el registro en "COTIZACIÓN INDIVIDUAL"
    Entonces "BAND. CONFIRMACIÓN" muestra "Aprobado en Bandeja de Confirmación"
    Y "FECHA ENVIO COTIZACIÓN" queda actualizada
    Y el registro transiciona al estado "PDT APROBACIÓN" a la espera de la respuesta final de Web Smart.

  Escenario: Visualización de rechazo proveniente de la Bandeja de Confirmación
    Dado que el Gestor de Integratel rechazó la cotización en "Bandeja Validación Cotización Sisegos"
    Cuando la EECC consulta el registro en "COTIZACIÓN INDIVIDUAL"
    Entonces "BAND. CONFIRMACIÓN" muestra "Rechazado en Bandeja de Confirmación"
    Y la columna "ACCIÓN" exhibe el usuario, fecha y observación registrada por el Gestor TDP.
```

### 7.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-033`** | Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos) | EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) / Gestor TDP | `Draft` | [HU-FIJ-033-input.md](../../../../../04_borradores/HU-FIJ-033/HU-FIJ-033-input.md) |
| **`HU-FIJ-034`** | Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos | EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-034-input.md](../../../../../04_borradores/HU-FIJ-034/HU-FIJ-034-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`. |
| `2.0.0` | 2026-12-17 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral con especificación funcional extraída de pruebas reales de producción: acceso EECC (principal) y Gestor TDP (secundario) alineado a los 7 perfiles SSOT del Permiso DB `182`, ciclo de estados completo (`PDT COTIZACIÓN` → `PDT CONFIRMACIÓN` → `PDT APROBACIÓN` → Web Smart), 5 filtros literales, grilla exacta de 19 columnas, formulario completo de 24 campos (reglas `INC(PMA)`, `DURACIÓN`, `25,000`, 13 opciones `TIPO DISEÑO`, `COSTO TOTAL S./`), 3 adjuntos obligatorios de 40 MB y tabla técnica inferior de 17 columnas. |
