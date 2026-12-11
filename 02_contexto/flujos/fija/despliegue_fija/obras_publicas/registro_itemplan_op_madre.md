---
flow_id: "FL-FIJ-RT-GETREGITEMOP"
name: "Flujo Oficial de Registro de Itemplan Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-237"
    - "HU-FIJ-238"
    - "HU-FIJ-239"
  antecessor_stories: []
  successor_stories:
    - "HU-FIJ-240"
legacy_trace:
  route: "/getRegItemOp"
  routes:
    - "/getRegItemOp"
    - "/getRegItemOp?zona=true"
  permission_db_id:
    standard: 284
    without_zone_restriction: 423
  permission_names:
    standard: "Registro Itemplan OP"
    without_zone_restriction: "Registro Itemplan OP (Sin Rest. Zona)"
  controller: "controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php"
rbac:
  standard_variant:
    permission_id: 284
    authorized_profiles:
      - id: 130
        name: "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR"
      - id: 145
        name: "TERRITORIO_INGENIERIA_GESTOR"
      - id: 132
        name: "TERRITORIO_INGENIERIA_JEFE"
      - id: 151
        name: "TERRITORIO_PEX_HFC_OPERACIONES"
      - id: 126
        name: "TERRITORIO_INGENIERIA_SOPORTE"
      - id: 106
        name: "DESPLIEGUE_SOPORTE"
      - id: 149
        name: "TI_SOPORTE"
  unrestricted_variant:
    permission_id: 423
    authorized_profiles:
      - id: 106
        name: "DESPLIEGUE_SOPORTE"
      - id: 149
        name: "TI_SOPORTE"
      - id: 151
        name: "TERRITORIO_PEX_HFC_OPERACIONES"
  forbidden_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
  deprecated_profiles:
    - "ADMINISTRADOR (4)"
    - "DISENO (9)"
    - "GESTOR VIP (10)"
    - "GESTOR OO.PP (100)"
    - "GESTOR DE OBRA (92)"
    - "SOPORTE (101)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-018"
  - "RN-FIJ-OP-01"
  - "RN-FIJ-OP-02"
  - "RN-FIJ-OP-03"
  - "RN-FIJ-OP-04"
  - "RN-FIJ-OP-05"
---

# Flujo Oficial de Registro de Itemplan Obras Públicas (`/getRegItemOp`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETREGITEMOP`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` / `obras_publicas`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Rutas Técnicas del Módulo:** `/getRegItemOp` (Estándar) y `/getRegItemOp?zona=true` (Sin Restricción de Zona)  
> **Permisos RBAC:** `284` (Con Restricción de Zona) y `423` (Sin Restricción de Zona)  
> **Actor Exclusivo:** Gestor de Integratel (TDP)  
> **Épica de Referencia:** `HL-133` (Mantenimiento de Proyectos Fija)  
> **Historias Vinculadas:** `HU-FIJ-237`, `HU-FIJ-238`, `HU-FIJ-239`  
> **Reglas Clave:** `RN-FIJ-OP-01` a `RN-FIJ-OP-05`, `RN-FIJ-018`  
> **Estado:** `APROBADO (Homologado con Pruebas Reales de Producción v2.0)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la captura interactiva, validación de ingeniería, georreferenciación cartográfica, resolución territorial y alta transaccional de un nuevo **Itemplan Hijo** (`AA-XXXXXXXXXX`) perteneciente al subproyecto **Obras Públicas**, vinculándolo de manera obligatoria a un **ItemPlan Madre** (`M-AA-MM-XXX`) preexistente y activo.

* **Rutas Técnicas de Acceso:**  
  * `/getRegItemOp`: Modalidad Estándar (Permiso RBAC `284`).
  * `/getRegItemOp?zona=true`: Modalidad Sin Restricción de Zona (Permiso RBAC `423`).
* **Controlador Backend Legacy:** `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php`.
* **Objetivo de Negocio:** Registrar un nuevo Itemplan hijo vinculándolo obligatoriamente a un ItemPlan Madre activo perteneciente a un subproyecto de Obras Públicas, definiendo su georreferenciación con Google Maps, fechas operativas de cronograma y la Empresa Colaboradora (EECC) asignada, para dar origen al tramo físico de obra en estado inicial de diseño.

### 1.1 Actores, Perfiles Técnicos y Permisos RBAC (`SSOT`)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el formulario de registro de obras hijas de Obras Públicas se encuentra estrictamente reservado para el personal autorizado de Telefónica / Integratel según la variante de ruta:

| Variante de Ruta | Permiso DB | Perfil Técnico Principal | Perfiles Autorizados Adicionales | Scope JWT | Política Territorial SoD |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **Estándar:**<br>`/getRegItemOp` | `284` | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`) | `TERRITORIO_INGENIERIA_GESTOR` (145)<br>`TERRITORIO_INGENIERIA_JEFE` (132)<br>`TERRITORIO_PEX_HFC_OPERACIONES` (151)<br>`TERRITORIO_INGENIERIA_SOPORTE` (126)<br>`DESPLIEGUE_SOPORTE` (106)<br>`TI_SOPORTE` (149) | `fija:op:gestor` | **Con Restricción de Zona:** La EECC se autocompleta por la central geográfica (`RN-FIJ-OP-01`) y el gestor solo visualiza madres de su jefatura. |
| **Sin Restricción de Zona:**<br>`/getRegItemOp?zona=true` | `423` | `DESPLIEGUE_SOPORTE` (ID `106`) | `TI_SOPORTE` (149)<br>`TERRITORIO_PEX_HFC_OPERACIONES` (151) | `fija:admin:soporte` | **Nacional / Selección Libre:** La EECC se desbloquea como menú desplegable para selección manual libre (`RN-FIJ-OP-02`) con visibilidad nacional. |
| **Contratas Externas:**<br>(Cualquier variante) | `N/A` | `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) | *Ninguno* | `fija:eecc:operador` | 🚫 **ACCESO PROHIBIDO:** Las EECC tienen estrictamente revocado el acceso al formulario de registro y alta de obras públicas. |

> [!NOTE]
> **Trazabilidad de Deprecación:** Los perfiles antiguos `ADMINISTRADOR` (4), `DISENO` (9), `GESTOR VIP` (10), `GESTOR OO.PP` (100) y `GESTOR DE OBRA` (92) se encuentran en estado `INACTIVO`.

### 1.2 Objetivo del Módulo y Principio de Desacoplamiento

En la arquitectura de red fija, este módulo materializa el **principio de desacoplamiento de Obras Públicas (`RN-FIJ-018`)**:
* El **ItemPlan Madre** (`M-AA-MM-XXX`) financia y liquida exclusivamente los expedientes de ingeniería y diseño de alta complejidad para su presentación consolidada ante el Estado (MTC / Concesionarios).
* El **Itemplan Hijo** (`AA-XXXXXXXXXX`) generado en este formulario asume la ejecución física de obra, tendidos, desvíos y partidas de Mano de Obra (MO) y Materiales (MAT) para un sector o tramo específico.

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Rutas Técnicas y Modalidades de Registro

El módulo opera bajo dos rutas técnicas diferenciadas que condicionan la asignación de la Empresa Colaboradora (EECC):

```text
                                       ┌─────────────────────────────────────────────────────────────┐
                                       │              RUTAS TÉCNICAS DEL MÓDULO                     │
                                       └──────────────────────────────┬──────────────────────────────┘
                                                                      │
                                       ┌──────────────────────────────┴──────────────────────────────┐
                                       ▼                                                             ▼
                      ┌───────────────────────────────────┐                         ┌───────────────────────────────────┐
                      │    Modalidad Estándar             │                         │ Modalidad Sin Restricción de Zona │
                      │       (/getRegItemOp)             │                         │   (/getRegItemOp?zona=true)       │
                      ├───────────────────────────────────┤                         ├───────────────────────────────────┤
                      │ • Permiso RBAC: 284               │                         │ • Permiso RBAC: 423               │
                      │ • EECC: Bloqueada automáticamente │                         │ • EECC: Selector libre editable   │
                      │   según la central geográfica.    │                         │   (menú desplegable).             │
                      │ • Validación RN-FIJ-OP-01 ACTIVA: │                         │ • Validación RN-FIJ-OP-01 BYPASS: │
                      │   EECC Hijo DEBE ser igual a la   │                         │   Permite asignar EECC distinta a │
                      │   EECC del ItemPlan Madre.        │                         │   la zonificación sin bloqueo.    │
                      └───────────────────────────────────┘                         └───────────────────────────────────┘
```

#### A. Modalidad Estándar (`/getRegItemOp`)
* **Permiso RBAC requerido:** `284` (`ID_PERMISO_HIJO_REGISTRO_ITEMPLAN_OP`).
* **Comportamiento Operativo:**
  * Al marcar un punto en el componente interactivo de Google Maps, el sistema resuelve la central telefónica y **autocompleta y bloquea** el campo `EMPRESA COLABORADORA` con la contrata adjudicada a dicha central geográfica.
  * **Validación Bloqueante Obligatoria (`RN-FIJ-OP-01`):** Al guardar, la EECC resuelta por coordenadas debe coincidir estrictamente con la EECC asignada al ItemPlan Madre seleccionado. Si difieren, el sistema bloquea el guardado.

#### B. Modalidad Sin Restricción de Zona (`/getRegItemOp?zona=true`)
* **Permiso RBAC requerido:** `423` (`ID_PERMISO_HIJO_REGISTRO_ITEMPLAN_OP_SIN_ZONA`).
* **Comportamiento Operativo:**
  * Presenta la misma interfaz base, pero el campo `EMPRESA COLABORADORA` se mantiene **habilitado como lista desplegable para selección manual libre**.
  * Permite al Gestor seleccionar libremente la Empresa Colaboradora sin importar que el punto marcado en el mapa pertenezca a otra contrata (por ejemplo, marcar coordenadas en una central perteneciente a TECHTRONIC y cambiar manualmente la EECC a DOMINION o CONFICA sin bloqueo).
  * **Excepción de Consistencia (`RN-FIJ-OP-02`):** La validación de concordancia entre la contrata de la central y la contrata del ItemPlan Madre queda desactivada en esta ruta.

---

### 2.2 Componentes y Campos del Formulario

El formulario se organiza en tres secciones operativas secuenciales:

#### A. Sección Superior (Filiación de Proyecto)

Gobierna la vinculación jerárquica de la nueva obra dentro de la cartera de Obras Públicas.

| Campo | Tipo de Control | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- |
| **`PROYECTO`** | Campo de texto bloqueado | Valor fijo predeterminado: **`OBRAS PUBLICAS`** (ID Proyecto = `4`). No editable por el usuario. |
| **`SUBPROYECTO`** | Menú desplegable | Selector interactivo de la tipología o cliente de obra pública (ej. `MTC`, `ATU`, `SEDECOS/EDOS`, `PROYECTOS ESPECIALES MTC`, etc.). Su selección dispara la carga reactiva del combo `ITEMPLAN MADRE`. |
| **`ITEMPLAN MADRE`** | Menú desplegable dependiente | Despliega los expedientes macro disponibles según el subproyecto elegido. Su selección autocompleta el campo `INDICADOR (CÓDIGO ÚNICO)`.<br><br>**Regla de Filtrado en Combo (`RN-FIJ-OP-05`):** ÚNICAMENTE lista los ItemPlan Madre que cumplan **tres condiciones simultáneas**:<br>1. Pertenecer al mismo **SUBPROYECTO** seleccionado.<br>2. Encontrarse en estado **ACTIVO** (no cancelados ni anulados).<br>3. **NO** encontrarse en estado **CERTIFICADO**. |

#### B. Sección Geográfica (Mapa y Coordenadas)

Gestiona la ubicación espacial y la resolución territorial de la infraestructura de red.

| Campo / Componente | Tipo de Control | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- |
| **`UBICACIÓN DE LAS COORDENADAS X Y`** | Visor interactivo Google Maps | Componente cartográfico que permite navegar, ubicar y desplazar el marcador (pin) de la obra sobre el mapa. Dispara la resolución espacial contra los polígonos KMZ de centrales. |
| **`COORDENADAS X`** | Campo numérico | Longitud geográfica en formato WGS84 (decimal). Se autocompleta al hacer clic en el mapa y admite también edición/ingreso manual. |
| **`COORDENADAS Y`** | Campo numérico | Latitud geográfica en formato WGS84 (decimal). Se autocompleta al hacer clic en el mapa y admite también edición/ingreso manual. |
| **`CENTRAL`** | Campo autocompletado | Código y nombre del nodo/central telefónica que cubre el área geográfica marcada (resuelto por intersección espacial KMZ). |
| **`JEFATURA`** | Campo de texto de solo lectura | Jefatura técnica responsable asociada a la central resuelta. |
| **`ZONAL`** | Campo autocompletado | Zona operativa asignada a la central geográfica (ej. `LIMA`, `ZONAL NORTE`, `ZONAL SUR`). |
| **`EMPRESA COLABORADORA`** | Control condicional según ruta | **En `/getRegItemOp` (Estándar):** Autocompletada y bloqueada según la cobertura de la central geográfica.<br><br>**En `/getRegItemOp?zona=true` (Sin Restricción):** Habilitada como lista desplegable para selección manual libre entre las contratas autorizadas. |

#### C. Sección de Datos Operativos y Comerciales

Registra los metadatos contractuales, cronograma de obra y la denominación formal del plan.

| Campo | Tipo de Control | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- |
| **`EMPRESA ELÉCTRICA`** | Menú desplegable | Catálogo oficial de concesionarias y distribuidoras eléctricas (ej. `ELECTRO ORIENTE`, `ENEL`, `ELECTRONORTE`, `LUZ DEL SUR`, etc.). Selección obligatoria. |
| **`INDICADOR (CÓDIGO ÚNICO)`** | Campo de texto bloqueado | Muestra de forma automática y de solo lectura el código del ItemPlan Madre asociado seleccionado previamente (ej. `M-26-10-016`). |
| **`NOMBRE DEL PLAN`** | Campo de texto | Denominación estructurada del plan de obra generada mediante la concatenación obligatoria:<br>`[Código ItemPlan Madre] - [Distrito/Ubicación] - [Texto alfanumérico complementario libre ingresado por el Gestor]` |
| **`FECHA DE INICIO`** | Selector de fecha (Calendario) | Fecha programada para el inicio de las actividades.<br>**Regla de Validación (`RN-FIJ-OP-03`):** La fecha debe ser igual o posterior a la fecha actual del sistema. Si se ingresa una fecha anterior o inválida, el sistema bloquea el guardado mostrando la alerta modal: *"Verificar la fecha ingresada"*. |
| **`FECHA PREVISTA DE EJECUCIÓN`** | Campo de fecha calculado | Calculada y autocompletada automáticamente por el sistema sumando los días de SLA técnico configurados para el subproyecto a partir de la fecha de inicio ingresada. No editable. |
| **`FASE`** | Campo de texto bloqueado | Año operativo en curso predeterminado y bloqueado por el sistema (ej. `2026`). Define el prefijo canónico del código de obra (`26-`). |

---

### 2.3 Reglas de Negocio y Validaciones Bloqueantes al Guardar

Al hacer clic en el botón azul **`Guardar Datos`**, el sistema ejecuta en orden estricto las siguientes validaciones:

```text
                                       ┌─────────────────────────────────────────────────────────────┐
                                       │                 CLIC EN "GUARDAR DATOS"                     │
                                       └──────────────────────────────┬──────────────────────────────┘
                                                                      │
                                                                      ▼
                                       ┌─────────────────────────────────────────────────────────────┐
                                       │ 1. VALIDACIÓN DE CRONOGRAMA (RN-FIJ-OP-03)                  │
                                       │    ¿Fecha Inicio >= Fecha Actual del Sistema?               │
                                       └──────────────────────────────┬──────────────────────────────┘
                                                                      │
                                                ┌─────────────────────┴─────────────────────┐
                                                │ NO                                        │ SÍ
                                                ▼                                           ▼
                             ┌──────────────────────────────────────┐    ┌───────────────────────────────────────────┐
                             │ ALERTA MODAL BLOQUEANTE:             │    │ 2. EVALUACIÓN DE RUTA TÉCNICA             │
                             │ "Verificar la fecha ingresada"       │    │    ¿Modalidad Estándar o Sin Restricción? │
                             └──────────────────────────────────────┘    └─────────────────────┬─────────────────────┘
                                                                                               │
                                            ┌──────────────────────────────────────────────────┴───────────────────────────────────┐
                                            ▼ (/getRegItemOp)                                                                      ▼ (/getRegItemOp?zona=true)
                         ┌──────────────────────────────────────────────┐                                       ┌──────────────────────────────────────────┐
                         │ 3. CONSISTENCIA DE CONTRATA (RN-FIJ-OP-01)   │                                       │ EXCEPCIÓN SIN RESTRICCIÓN (RN-FIJ-OP-02) │
                         │    ¿EECC Hijo == EECC ItemPlan Madre?        │                                       │ Omite validación de consistencia madre   │
                         └──────────────────────┬───────────────────────┘                                       │ vs hijo. Permite EECC seleccionada.      │
                                                │                                                               └────────────────────┬─────────────────────┘
                                   ┌────────────┴────────────┐                                                                       │
                                   │ NO                      │ SÍ                                                                    │
                                   ▼                         ▼                                                                       │
             ┌──────────────────────────────────────┐        └─────────────────────────────────┬─────────────────────────────────────┘
             │ ALERTA MODAL BLOQUEANTE:             │                                          │
             │ "La EECC del Itemplan hijo debe ser  │                                          │
             │ igual a la del Itemplan Madre."      │                                          │
             └──────────────────────────────────────┘                                          │
                                                                                               ▼
                                                                ┌────────────────────────────────────────────────────────────┐
                                                                │ 4. GENERACIÓN EXITOSA DEL ITEMPLAN HIJO (RN-FIJ-OP-04)     │
                                                                │ • Autogeneración: [FASE]-[10 DÍGITOS] (ej: 26-1549101018)  │
                                                                │ • Generación en PRE-REGISTRO y pase automático a DISEÑO    │
                                                                │ • MODAL DE CONFIRMACIÓN (Check verde):                     │
                                                                │   "Se ha creado con éxito el ITEMPLAN [CÓDIGO]"            │
                                                                │   "Registros correctos: 1"                                 │
                                                                └────────────────────────────────────────────────────────────┘
```

#### `RN-FIJ-OP-01`: Consistencia de Contrata Madre vs. Hijo en Ruta Estándar
* **Ámbito de Aplicación:** Exclusivo de la ruta estándar `/getRegItemOp`.
* **Condición de Negocio:** La Empresa Colaboradora (EECC) asignada automáticamente al Itemplan hijo a partir de las coordenadas del mapa **DEBE COINCIDIR obligatoriamente** con la EECC asignada al ItemPlan Madre seleccionado.
* **Comportamiento ante Discrepancia:** Si las coordenadas marcadas en el mapa corresponden a una EECC distinta a la del ItemPlan Madre (ej. el ItemPlan Madre tiene asignada `DOMINION` y el punto marcado pertenece a `TECHTRONIC` o `CONFICA`), el sistema interrumpe la transacción y despliega la alerta modal:
  > **"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."**
* **Acción de Subsanación:** El Gestor de Integratel debe reubicar el marcador en el mapa dentro de una central o polígono cuya cobertura corresponda a la misma EECC del ItemPlan Madre.

#### `RN-FIJ-OP-02`: Excepción en Ruta Sin Restricción de Zona
* **Ámbito de Aplicación:** Exclusivo de la ruta `/getRegItemOp?zona=true`.
* **Condición de Negocio:** La validación bloqueante de consistencia de contrata (`RN-FIJ-OP-01`) queda **desactivada**.
* **Comportamiento Operativo:** El sistema autoriza al Gestor a vincular el Itemplan hijo a una EECC diferente a la zonificación del mapa sin emitir error ni advertencia, permitiendo atender contingencias operativas o redistribución de carga entre contratas.

#### `RN-FIJ-OP-03`: Validación de Cronograma (Fecha No Retroactiva)
* **Ámbito de Aplicación:** Aplica a ambas rutas (`/getRegItemOp` y `/getRegItemOp?zona=true`).
* **Condición de Negocio:** La `FECHA DE INICIO` ingresada debe ser **igual o posterior a la fecha actual del sistema** (**Fecha Inicio** ≥ **Fecha Actual**).
* **Comportamiento ante Inconsistencia:** Si el Gestor ingresa una fecha anterior a la fecha en curso o una estructura inválida, el sistema bloquea el guardado mostrando la alerta modal:
  > **"Verificar la fecha ingresada"**

#### `RN-FIJ-OP-04`: Estructura y Generación Exitosa del Itemplan Hijo
* **Condición de Negocio:** Superadas las validaciones de cronograma y consistencia de contrata, el sistema persiste la nueva obra en base de datos.
* **Estructura del Código Autogenerado:**
  `Código Itemplan Hijo = [FASE]-[10 dígitos aleatorios autogenerados]`
  * Los dos primeros dígitos representan la fase anual activa (ej. `26-` para el año 2026).
  * Los siguientes 10 dígitos corresponden a una serie numérica aleatoria no colisionable generada por el backend.
  * **Ejemplo oficial:** `26-1549101018`.
  * **Expresión regular:** `^[0-9]{2}-[0-9]{10}$`.
* **Estado Inicial y Transición Automática:** El Itemplan hijo genera su código en estado **`PRE-REGISTRO`** y el sistema lo envía automáticamente a estado **`DISEÑO`** (listo para la cotización y elaboración de ingeniería por tramo).
* **Ventana Modal de Confirmación:** El sistema despliega una modal con **ícono de check verde** de confirmación:
  * Mensaje principal: **`"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"`**
  * Mensaje secundario: **`"Registros correctos: 1"`**
  * Botón interactivo: **`OK`**

#### `RN-FIJ-OP-05`: Filtro Exclusivo de ItemPlan Madre Disponibles
* **Condición de Negocio:** El menú desplegable `ITEMPLAN MADRE` debe mostrar únicamente obras macro válidas para vincular nuevos tramos de obra física.
* **Criterios de Filtrado Simultáneos:**
  1. `subproyecto_id = subproyecto_seleccionado`
  2. `estado != 'CANCELADO'` (Obra activa)
  3. `estado != 'CERTIFICADO'` (Una obra madre con certificación finalizada no admite la adición de nuevos tramos físicos).

---

## 3. Diagrama del Flujo de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Evaluación de Modalidad"]
        start_reg(["🟢 Inicio: Gestor accede al Registro de Itemplan OP"])
        chk_ruta{"¿Ruta de Registro?"}
        modo_std["🔒 Modalidad Estándar (/getRegItemOp):<br>EECC bloqueada por mapa"]
        modo_libre["🔓 Modalidad Sin Restricción (/getRegItemOp?zona=true):<br>EECC editable libremente"]
    end

    subgraph sub_filiacion ["2. Filiación de Proyecto y Selección de Madre"]
        set_proy["🏷️ Proyecto fijo: OBRAS PUBLICAS"]
        sel_subproy["📋 Seleccionar Subproyecto (MTC, ATU, etc.)"]
        load_madre["🔄 Filtrar ItemPlan Madre:<br>• Mismo Subproyecto<br>• Estado Activo (No cancelado)<br>• Estado No Certificado (RN-FIJ-OP-05)"]
        sel_madre["📌 Seleccionar ItemPlan Madre"]
        set_ind["🏷️ Indicador: Código del ItemPlan Madre"]
    end

    subgraph sub_georef ["3. Georreferenciación y Resolución de EECC"]
        click_map["🗺️ Marcar ubicación en Google Maps (o ingresar X/Y)"]
        calc_kmz["📍 Resolver Central, Zonal y Jefatura por polígonos KMZ"]
        chk_eval_eecc{"¿Modalidad de Registro?"}
        lock_eecc["🔒 Fijar EECC resuelta por la Central"]
        pick_eecc["📋 Seleccionar EECC libremente desde menú desplegable"]
    end

    subgraph sub_operativo ["4. Datos Operativos y Cronograma"]
        sel_eelec["⚡ Seleccionar Empresa Eléctrica"]
        input_nom["📝 Ingresar Nombre del Plan:<br>[Cod Madre] - [Distrito] - [Texto libre]"]
        input_fec["📅 Ingresar Fecha de Inicio"]
        calc_sla["⏱️ Calcular Fecha Prevista de Ejecución (según SLA)"]
        set_fase["🏷️ Fase: Año en curso (ej: 2026)"]
        act_guardar["⚡ Clic en botón azul 'Guardar Datos'"]
    end

    subgraph sub_validacion ["5. Validaciones Bloqueantes"]
        chk_fecha{"¿Fecha Inicio >= Fecha Actual?<br>(RN-FIJ-OP-03)"}
        err_fecha["⚠️ Alerta Modal:<br>'Verificar la fecha ingresada'"]
        
        chk_modo_eecc{"¿Modalidad Estándar?"}
        chk_match_eecc{"¿EECC Hijo == EECC Madre?<br>(RN-FIJ-OP-01)"}
        err_eecc["⚠️ Alerta Modal:<br>'La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre.'"]
    end

    subgraph sub_exito ["6. Generación y Notificación Exitosa"]
        gen_code["⚙️ Autogenerar Código Itemplan Hijo:<br>[FASE]-[10 DÍGITOS] en PRE-REGISTRO"]
        save_db["💾 Persistir y Enviar Automáticamente a DISEÑO"]
        modal_ok["✅ Modal con Check Verde:<br>'Se ha creado con éxito el ITEMPLAN [CÓDIGO]'<br>'Registros correctos: 1'"]
        end_ok(["🔴 Fin: Itemplan Hijo Creado y Enviado a DISEÑO"])
        end_err(["⚠️ Fin: Registro Bloqueado"])
    end

    start_reg --> chk_ruta
    chk_ruta -->|Estándar| modo_std
    chk_ruta -->|Sin Restricción| modo_libre

    modo_std --> set_proy
    modo_libre --> set_proy
    set_proy --> sel_subproy
    sel_subproy --> load_madre
    load_madre --> sel_madre
    sel_madre --> set_ind

    set_ind --> click_map
    click_map --> calc_kmz
    calc_kmz --> chk_eval_eecc

    chk_eval_eecc -->|/getRegItemOp| lock_eecc
    chk_eval_eecc -->|/getRegItemOp?zona=true| pick_eecc

    lock_eecc --> sel_eelec
    pick_eecc --> sel_eelec

    sel_eelec --> input_nom
    input_nom --> input_fec
    input_fec --> calc_sla
    calc_sla --> set_fase
    set_fase --> act_guardar

    act_guardar --> chk_fecha
    chk_fecha -->|No| err_fecha
    err_fecha --> end_err

    chk_fecha -->|Sí| chk_modo_eecc
    chk_modo_eecc -->|Sí: Estándar| chk_match_eecc
    chk_modo_eecc -->|No: Sin Restricción| gen_code

    chk_match_eecc -->|No Coinciden| err_eecc
    err_eecc --> end_err
    chk_match_eecc -->|Coinciden| gen_code

    gen_code --> save_db
    save_db --> modal_ok
    modal_ok --> end_ok
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor Integratel (TDP)
    participant UI as Formulario Web (Angular 18+)
    participant GM as API Google Maps / KMZ
    participant CORE as HubLean Core (Spring Boot 3)
    participant DB as Base de Datos (Aurora PostgreSQL)

    Note over G,UI: Inicialización según Ruta Técnica
    G->>UI: Accede a /getRegItemOp o /getRegItemOp?zona=true
    UI->>CORE: GET /api/v1/obras-publicas/registro-itemplan/init?zona={bool}
    CORE->>DB: Consultar Subproyectos y Concesionarias Eléctricas
    DB-->>CORE: Retornar catálogos maestros
    CORE-->>UI: Renderiza vista (configura EECC bloqueada o editable según flag 'zona')

    Note over G,UI: Selección de Subproyecto e ItemPlan Madre
    G->>UI: Selecciona Subproyecto (ej: MTC)
    UI->>CORE: GET /api/v1/obras-publicas/itemplans-madre?subproyectoId={id}
    CORE->>DB: Filtrar Madres: mismo subproyecto, activas y NO certificadas (RN-FIJ-OP-05)
    DB-->>CORE: Lista de ItemPlan Madre válidos
    CORE-->>UI: Poblar combo ITEMPLAN MADRE

    G->>UI: Selecciona ItemPlan Madre (ej: M-26-10-016)
    UI->>UI: Autocompletar INDICADOR con código de Madre y registrar EECC asociada

    Note over G,GM: Georreferenciación y Resolución Territorial
    G->>UI: Hace clic sobre el mapa Google Maps o ingresa Coordenadas X/Y
    UI->>GM: Geocodificación y evaluación de intersección KMZ
    GM-->>UI: Retornar Central, Jefatura y Zonal correspondientes
    alt Modalidad Estándar (/getRegItemOp)
        UI->>UI: Autocompletar y bloquear EECC según cobertura de Central
    else Modalidad Sin Restricción (/getRegItemOp?zona=true)
        UI->>UI: Mantener combo EECC editable para selección manual libre
    end

    Note over G,UI: Datos Operativos y Cronograma
    G->>UI: Selecciona Empresa Eléctrica e ingresa Nombre del Plan
    G->>UI: Ingresa Fecha de Inicio
    UI->>UI: Calcular reactivamente Fecha Prevista de Ejecución según SLA
    G->>UI: Presiona botón azul "Guardar Datos"

    Note over UI,CORE: Validación y Transacción de Guardado
    UI->>CORE: POST /api/v1/obras-publicas/itemplan-hijo (Payload de Registro)

    critical Validación de Cronograma (RN-FIJ-OP-03)
        CORE->>CORE: Validar que Fecha Inicio >= Fecha Actual
    option Fecha Retroactiva
        CORE-->>UI: 400 Bad Request: "Verificar la fecha ingresada"
        UI-->>G: Despliega Alerta Modal: "Verificar la fecha ingresada"
    end

    alt Modalidad Estándar
        critical Consistencia de Contrata (RN-FIJ-OP-01)
            CORE->>CORE: Validar que EECC Hijo == EECC Madre
        option Discrepancia de Contrata
            CORE-->>UI: 422 Unprocessable Entity: "La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."
            UI-->>G: Despliega Alerta Modal: "La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."
        end
    else Modalidad Sin Restricción
        CORE->>CORE: Bypass de consistencia de contrata autorizado (RN-FIJ-OP-02)
    end

    CORE->>CORE: Autogenerar código Itemplan: [FASE]-[10 DÍGITOS] en PRE-REGISTRO
    CORE->>DB: INSERT INTO planobra (itemplan, id_madre, eecc, estado='PRE-REGISTRO', ...)
    CORE->>DB: UPDATE planobra SET estado='DISEÑO' (Transición automática a DISEÑO)
    DB-->>CORE: Confirmación de persistencia y pase automático a DISEÑO
    CORE-->>UI: 201 Created: { itemplan: "26-1549101018", status: "OK", count: 1 }

    UI-->>G: Despliega Modal de Confirmación (Check verde):<br>"Se ha creado con éxito el ITEMPLAN 26-1549101018"<br>"Registros correctos: 1"
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida las alertas modales exactas y excepciones del catálogo SSOT del módulo de registro de obras públicas:

| Código Formal SSOT | Tipo Mensaje | Texto Exacto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-701` | Alerta Modal Bloqueante | *"Verificar la fecha ingresada"* | Intento de guardar con `FECHA DE INICIO` anterior a la fecha actual del sistema o con estructura inválida (`RN-FIJ-OP-03`). | Seleccionar en el calendario una fecha igual o posterior a la fecha actual. |
| `MSG-FIJ-702` | Alerta Modal Bloqueante | *"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."* | En ruta estándar `/getRegItemOp`, la EECC resuelta por coordenadas en el mapa difiere de la EECC del ItemPlan Madre (`RN-FIJ-OP-01`). | Reubicar el marcador en el mapa dentro de una central correspondiente a la misma EECC del ItemPlan Madre. |
| `MSG-FIJ-703` | Modal de Confirmación (Check Verde) | Título: *"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"*<br>Subtexto: *"Registros correctos: 1"* | Registro exitoso de la obra pública hija tras superar todas las validaciones de cronograma y consistencia (`RN-FIJ-OP-04`). | Presionar botón `OK` para finalizar o continuar con la gestión en la bandeja correspondiente. |
| `MSG-FIJ-704` | Advertencia | *"Debe completar todos los campos obligatorios del formulario"* | Intento de presionar "Guardar Datos" dejando campos mandatorios vacíos (Subproyecto, Madre, Empresa Eléctrica). | Completar los datos requeridos antes de guardar. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso al formulario de registro exige estrictamente el rol de Gestor de Integratel (TDP) y el permiso `284` (para la ruta estándar `/getRegItemOp`) o `423` (para la ruta `/getRegItemOp?zona=true`). Las EECC carecen de acceso a esta interfaz.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda creación de obra debe registrar inmutablemente el usuario del Gestor TDP creador, la estampa de tiempo, el ItemPlan Madre vinculado y las coordenadas geográficas asignadas.
* **RN-FIJ-018 (Principio de Desacoplamiento Madre vs. Hijo):** El ItemPlan Madre financia y liquida exclusivamente los expedientes de ingeniería/diseño macro, mientras que el Itemplan Hijo ejecuta las obras físicas de campo (MO y MAT).
* **RN-FIJ-OP-01 (Consistencia de Contrata en Ruta Estándar):** En `/getRegItemOp`, la EECC resuelta por coordenadas debe ser idéntica a la del ItemPlan Madre seleccionado; de lo contrario, se bloquea el guardado con la alerta `MSG-FIJ-702`.
* **RN-FIJ-OP-02 (Excepción en Ruta Sin Restricción de Zona):** En `/getRegItemOp?zona=true`, la validación `RN-FIJ-OP-01` queda desactivada, permitiendo al Gestor seleccionar libremente la EECC desde la lista desplegable.
* **RN-FIJ-OP-03 (Cronograma No Retroactivo):** La fecha de inicio programada debe ser estrictamente mayor o igual a la fecha en curso del sistema.
* **RN-FIJ-OP-04 (Estructura Canónica, Estado Inicial y Pase Automático a DISEÑO):** El código se genera con la estructura `[FASE]-[10 DÍGITOS]` (ej: `26-1549101018`) en estado `PRE-REGISTRO` y se envía automáticamente al estado `DISEÑO`.
* **RN-FIJ-OP-05 (Filtrado Exclusivo de ItemPlan Madre en Combo):** El selector de ItemPlan Madre solo muestra obras macro que pertenecen al subproyecto seleccionado, se encuentran en estado activo y no están certificadas.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para su desarrollo e implementación desacoplada en Angular 18+ y Spring Boot 3, el flujo se descompone en tres microhistorias de usuario según el principio INVEST:

### 7.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Filiación de Proyecto y Selección de ItemPlan Madre [HU-FIJ-237]
* **Propósito Operativo:** Proveer la sección superior del formulario fijando el proyecto en `OBRAS PUBLICAS`, cargando los subproyectos dinámicamente y filtrando en el combo de `ITEMPLAN MADRE` exclusivamente los registros que cumplan las 3 reglas de negocio (mismo subproyecto, activos y no certificados), autocompletando el campo Indicador.
* **Criterios de Entrada:** Gestor de Integratel autenticado con permiso RBAC 284 o 423.
* **Lógica de Decisión:** Consulta reactiva de subproyectos y filtrado dinámico de obras madre según `RN-FIJ-OP-05`.
* **Resultado y Efecto:** Asociación formal del ItemPlan Madre que actuará como paraguas presupuestal.
* 📌 *Traza Legacy:* Reemplaza la inicialización de combos en `cf_pqt_plan_obra/C_registro_itemplan_op.php`.

#### Capacidad 2: Georreferenciación Cartográfica y Asignación de EECC [HU-FIJ-238]
* **Propósito Operativo:** Integrar el componente interactivo de Google Maps para captura de coordenadas X/Y, autocompletado de central, jefatura y zonal por intersección KMZ, y gestión diferenciada del campo `EMPRESA COLABORADORA` (bloqueada por central en `/getRegItemOp` vs editable libremente en `/getRegItemOp?zona=true`).
* **Criterios de Entrada:** Marcación en el mapa o ingreso numérico de coordenadas X/Y.
* **Lógica de Decisión:** Evaluación de la ruta activa para aplicar o hacer bypass a la restricción territorial de contrata (`RN-FIJ-OP-01` y `RN-FIJ-OP-02`).
* **Resultado y Efecto:** Resolución territorial y asignación de la contrata ejecutora de obra.
* 📌 *Traza Legacy:* Reemplaza las funciones JavaScript del mapa `#map_canvas` y la resolución de polígonos KMZ.

#### Capacidad 3: Validación de Cronograma, Alta Transaccional y Confirmación [HU-FIJ-239]
* **Propósito Operativo:** Validar la fecha de inicio no retroactiva (`RN-FIJ-OP-03`), calcular la fecha prevista según SLA, ejecutar la validación de consistencia de contratas, autogenerar el código `[FASE]-[10 DÍGITOS]` en estado `PRE-REGISTRO`, enviar automáticamente la obra a estado `DISEÑO` y desplegar la ventana modal de confirmación con check verde (`MSG-FIJ-703`).
* **Criterios de Entrada:** Formulario completo y clic en botón azul "Guardar Datos".
* **Lógica de Decisión:** Ejecución secuencial de compuertas bloqueantes, registro en PRE-REGISTRO y pase automático a DISEÑO en base de datos.
* **Resultado y Efecto:** Creación exitosa del Itemplan hijo con código generado en PRE-REGISTRO y envío automático a estado `DISEÑO` (listo para cotización y diseño técnico).
* 📌 *Traza Legacy:* Reemplaza el método `/createplanobraop` del controlador.

### 7.2 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Alta Exitosa de Itemplan Hijo en Modalidad Estándar (Happy Path - HU-FIJ-239)**
  * **Dado que** el Gestor de Integratel accede a `/getRegItemOp` con permiso 284,
  * **Y** selecciona el subproyecto `"MTC"` y un ItemPlan Madre activo `"M-26-10-016"` con contrata `"DOMINION"`,
  * **Y** marca coordenadas en el mapa dentro de una central asignada a `"DOMINION"`, autocompletándose la EECC en modo bloqueado,
  * **Y** selecciona la empresa eléctrica e ingresa una fecha de inicio igual o posterior a la actual,
  * **Cuando** pulsa el botón azul `"Guardar Datos"`,
  * **Entonces** el sistema valida que ambas contratas son idénticas, genera el código `26-XXXXXXXXXX` (ej: `26-1549101018`) en estado `PRE-REGISTRO`, lo envía automáticamente a `DISEÑO`, y despliega la modal con check verde con el título `"Se ha creado con éxito el ITEMPLAN 26-1549101018"` y el subtítulo `"Registros correctos: 1"`.

* **Escenario 2: Bloqueo por Discrepancia de Contrata en Modalidad Estándar (Excepción - HU-FIJ-238)**
  * **Dado que** el Gestor opera en la ruta estándar `/getRegItemOp` con un ItemPlan Madre asignado a `"DOMINION"`,
  * **Cuando** marca coordenadas en el mapa pertenecientes a una central atendida por `"TECHTRONIC"` y presiona `"Guardar Datos"`,
  * **Entonces** el sistema interrumpe el guardado sin persistir datos en base de datos, y despliega la alerta modal: `"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."`.

* **Escenario 3: Alta Exitosa en Modalidad Sin Restricción de Zona (Excepción - HU-FIJ-238)**
  * **Dado que** el Gestor accede a `/getRegItemOp?zona=true` con permiso 423 y un ItemPlan Madre asignado a `"DOMINION"`,
  * **Cuando** marca coordenadas en una central perteneciente a `"TECHTRONIC"` y selecciona manualmente en la lista desplegable la contrata `"DOMINION"`, pulsando `"Guardar Datos"`,
  * **Entonces** el sistema aplica la excepción `RN-FIJ-OP-02` autorizando el guardado, crea el Itemplan hijo en estado `PRE-REGISTRO`, lo envía automáticamente a `DISEÑO` y muestra la modal de confirmación con check verde.

* **Escenario 4: Bloqueo por Fecha de Inicio Retroactiva (Excepción - HU-FIJ-239)**
  * **Dado que** el Gestor ingresa en el selector de fecha una fecha anterior a la fecha actual del sistema,
  * **Cuando** pulsa `"Guardar Datos"`,
  * **Entonces** el sistema bloquea inmediatamente la operación y despliega la alerta modal: `"Verificar la fecha ingresada"`.

### 7.3 Trazabilidad de Historias de Usuario Derivadas

| Código Historia | Capacidad Operativa | Estado | Archivo Borrador |
| :---: | :--- | :---: | :--- |
| `HU-FIJ-237` | Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública | `Draft` | [HU-FIJ-237-input.md](../../../../04_borradores/HU-FIJ-237/HU-FIJ-237-input.md) |
| `HU-FIJ-238` | Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública | `Draft` | [HU-FIJ-238-input.md](../../../../04_borradores/HU-FIJ-238/HU-FIJ-238-input.md) |
| `HU-FIJ-239` | Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo | `Draft` | [HU-FIJ-239-input.md](../../../../04_borradores/HU-FIJ-239/HU-FIJ-239-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `2.1.1` | 2026-10-19 | Antigravity AI / Gestor Integratel | Precisión del ciclo de vida del Itemplan Hijo: se genera el código en estado `PRE-REGISTRO` y se envía automáticamente a estado `DISEÑO` (listo para cotización y diseño). |
| `2.1.0` | 2026-10-19 | Antigravity AI / Gestor Integratel | Incorporación de la tabla de trazabilidad oficial de microhistorias derivadas (`HU-FIJ-237`, `HU-FIJ-238`, `HU-FIJ-239`). |
| `2.0.0` | 2026-10-17 | Antigravity AI / Gestor Integratel | Reestructuración integral y formalización canónica del flujo base del módulo `getRegItemOp` y su variante `getRegItemOp?zona=true` basada en pruebas reales de producción: rol exclusivo del Gestor de Integratel (TDP), exclusión de la EECC, rutas técnicas y permisos RBAC 284/423, reglas de filtrado de madre (`RN-FIJ-OP-05`), validaciones bloqueantes `RN-FIJ-OP-01` (consistencia contrata) y `RN-FIJ-OP-03` (fecha retroactiva), excepción `RN-FIJ-OP-02` (sin restricción de zona), estructura del código autogenerado `[FASE]-[10 DÍGITOS]`, ventana modal con check verde (`RN-FIJ-OP-04`) y descomposición INVEST en microhistorias (`HU-FIJ-237`, `HU-FIJ-238`, `HU-FIJ-239`). |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Registro Itemplan OP. |
