---
flow_id: "FL-FIJ-RT-GETREGITEMOP"
name: "Flujo Base de Registro de Itemplan Obras Públicas"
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
  routes:
    - "/getRegItemOp"
    - "/getRegItemOp?zona=true"
  permission_db_id:
    standard: 284
    without_zone_restriction: 423
  controller: "controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
participants:
  - "Gestor de Integratel (TDP)"
  - "HubLean Core / Backend Fija"
  - "Servicio de Georreferenciación / Google Maps API"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-018"
  - "RN-FIJ-OP-01"
  - "RN-FIJ-OP-02"
  - "RN-FIJ-OP-03"
  - "RN-FIJ-OP-04"
  - "RN-FIJ-OP-05"
---

# Flujo Base de Registro de Itemplan Obras Públicas (`/getRegItemOp`)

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
> **Estado:** `APROBADO (Homologado con Pruebas Reales de Producción)`  

---

## 1. Identificación y Objetivo del Módulo

### 1.1 Objetivo del Módulo
Gobernar el registro y alta transaccional de un nuevo **Itemplan Hijo** (`AA-XXXXXXXXXX`) perteneciente al proyecto **Obras Públicas**, vinculándolo de forma mandatoria a un **Itemplan Madre** (`M-AA-MM-XXX`) preexistente y activo. El módulo captura y valida la georreferenciación cartográfica, resuelve los metadatos territoriales (central, jefatura, zonal), asigna la Empresa Colaboradora (EECC) según la modalidad de registro, y define los parámetros cronológicos y operativos de la obra física.

En la arquitectura de red fija, este módulo materializa el **principio de desacoplamiento de Obras Públicas (`RN-FIJ-018`)**: el Itemplan Madre financia exclusivamente los expedientes de ingeniería y diseño de alta complejidad, mientras que el Itemplan Hijo generado en este formulario asume la ejecución física de obra, tendido, desvíos y partidas de Mano de Obra (MO) y Materiales (MAT) para un tramo específico.

### 1.2 Actor y Responsable Exclusivo del Módulo

| Actor / Rol | Responsabilidad Operativa y Atribuciones |
| :--- | :--- |
| **Gestor de Integratel (TDP)** | **Responsable exclusivo del módulo.** Es el único usuario facultado para seleccionar el subproyecto, asociar el Itemplan Madre, ubicar el punto cartográfico en el mapa, parametrizar los datos operativos y disparar la acción de guardado para la creación de los Itemplan hijos de obras públicas. |
| **Empresa Colaboradora (EECC)** | **No opera este formulario.** Las contratas externas no tienen acceso ni atribuciones de registro o asociación en esta interfaz. Su participación inicia con la recepción del Itemplan hijo una vez adjudicado en estado de diseño. |
| **HubLean Core (Backend Fija)** | Valida la sesión activa y el permiso RBAC correspondiente (284 o 423), evalúa las reglas de consistencia de contrata, genera el código correlativo oficial y persiste el registro en estado inicial listo para diseño. |

---

## 2. Rutas Técnicas y Modalidades de Registro

El módulo opera bajo dos rutas técnicas diferenciadas que condicionan la asignación de la Empresa Colaboradora (EECC):

```text
                                       ┌─────────────────────────────────────────────────────────────┐
                                       │              RUTAS TÉCNICAS DEL MÓDULO                     │
                                       └──────────────────────────────┬──────────────────────────────┘
                                                                      │
                                      ┌───────────────────────────────┴──────────────────────────────┐
                                      ▼                                                              ▼
                     ┌───────────────────────────────────┐                         ┌───────────────────────────────────┐
                     │    Modalidad Estándar             │                         │ Modalidad Sin Restricción de Zona │
                     │       (/getRegItemOp)             │                         │   (/getRegItemOp?zona=true)       │
                     ├───────────────────────────────────┤                         ├───────────────────────────────────┤
                     │ • Permiso RBAC: 284               │                         │ • Permiso RBAC: 423               │
                     │ • EECC: Bloqueada automáticamente │                         │ • EECC: Selector libre editable   │
                     │   según la central geográfica.    │                         │   (menú desplegable).             │
                     │ • Validación RN-FIJ-OP-01 ACTIVA: │                         │ • Validación RN-FIJ-OP-01 BYPASS: │
                     │   EECC Hijo DEBE ser igual a la   │                         │   Permite asignar EECC distinta a │
                     │   EECC del Itemplan Madre.        │                         │   la zonificación sin bloqueo.    │
                     └───────────────────────────────────┘                         └───────────────────────────────────┘
```

### 2.1 Modalidad Estándar (`/getRegItemOp`)
* **Permiso RBAC requerido:** `284` (`ID_PERMISO_HIJO_REGISTRO_ITEMPLAN_OP`).
* **Comportamiento Operativo:**
  * Al marcar un punto en el mapa de Google Maps, el sistema resuelve la central telefónica y **autocompleta y bloquea** el campo `EMPRESA COLABORADORA` con la contrata adjudicada a dicha central geográfica.
  * **Validación Bloqueante Obligatoria (`RN-FIJ-OP-01`):** Al guardar, la EECC resuelta debe coincidir estrictamente con la EECC asignada al Itemplan Madre seleccionado. Si difieren, el sistema bloquea el guardado.

### 2.2 Modalidad Sin Restricción de Zona (`/getRegItemOp?zona=true`)
* **Permiso RBAC requerido:** `423` (`ID_PERMISO_HIJO_REGISTRO_ITEMPLAN_OP_SIN_ZONA`).
* **Comportamiento Operativo:**
  * Presenta la misma interfaz base, pero el campo `EMPRESA COLABORADORA` se mantiene **habilitado como menú desplegable interactivo**.
  * Permite al Gestor seleccionar libremente la Empresa Colaboradora desde la lista de contratas autorizadas, independientemente de que las coordenadas marcadas en el mapa correspondan a la zona de otra contrata (por ejemplo, marcar coordenadas en una central perteneciente a TECHTRONIC y asignar manualmente la EECC a DOMINION o CONFICA).
  * **Excepción de Consistencia (`RN-FIJ-OP-02`):** La validación de concordancia entre la contrata de la central y la contrata del Itemplan Madre queda desactivada en esta ruta.

---

## 3. Componentes y Campos del Formulario

El formulario se organiza en tres secciones operativas secuenciales:

### 3.1 Sección Superior: Filiación de Proyecto y Selección de Madre

Gobierna la pertenencia jerárquica de la nueva obra dentro de la cartera de Obras Públicas.

| Campo | Tipo de Control | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- |
| **PROYECTO** | Campo de texto bloqueado | Valor fijo predeterminado: **`OBRAS PUBLICAS`** (ID Proyecto = `4`). No editable por el usuario. |
| **SUBPROYECTO** | Menú desplegable | Lista los subproyectos configurados para Obras Públicas (ej. `MTC`, `ATU`, `SEDECOS/EDOS`, `PROYECTOS ESPECIALES MTC`). Su selección dispara la carga dinámica del combo `ITEMPLAN MADRE`. |
| **ITEMPLAN MADRE** | Menú desplegable dependiente | Despliega los expedientes macro disponibles según el subproyecto elegido. Su selección autocompleta el campo `INDICADOR (CÓDIGO ÚNICO)`.<br><br>**Regla de Filtrado en Combo (`RN-FIJ-OP-05`):** ÚNICAMENTE lista los expedientes que cumplan **tres condiciones simultáneas**:<br>1. Pertenecer al mismo **SUBPROYECTO** seleccionado.<br>2. Encontrarse en estado **ACTIVO** (no cancelados ni anulados).<br>3. **NO** encontrarse en estado **CERTIFICADO**. |

### 3.2 Sección Geográfica: Mapa y Coordenadas

Gestiona la ubicación espacial y la resolución de la infraestructura de red.

| Campo / Componente | Tipo de Control | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- |
| **UBICACIÓN DE LAS COORDENADAS X Y** | Visor cartográfico Google Maps | Componente interactivo que permite navegar, posicionar el marcador (pin) de obra y arrastrarlo. Dispara la resolución espacial contra los polígonos KMZ de centrales. |
| **COORDENADAS X** | Campo numérico | Longitud geográfica en formato WGS84 (decimal). Se autocompleta al hacer clic sobre el mapa y admite edición/ingreso manual. |
| **COORDENADAS Y** | Campo numérico | Latitud geográfica en formato WGS84 (decimal). Se autocompleta al hacer clic sobre el mapa y admite edición/ingreso manual. |
| **CENTRAL** | Menú desplegable / Bloqueado | Código y nombre del nodo/central telefónica que cubre el área geográfica marcada (resuelto automáticamente por intersección espacial KMZ). |
| **JEFATURA** | Campo de texto de solo lectura | Jefatura técnica responsable asociada a la central resuelta. |
| **ZONAL** | Menú desplegable / Bloqueado | Zona operativa asignada a la central (ej. `LIMA`, `ZONAL NORTE`, `ZONAL SUR`). |
| **EMPRESA COLABORADORA** | Selector condicional según ruta | **En `/getRegItemOp` (Estándar):** Autocompletada y bloqueada según la contrata adjudicada a la central geográfica.<br><br>**En `/getRegItemOp?zona=true` (Sin Restricción):** Campo habilitado como menú desplegable para selección manual libre entre las contratas disponibles a nivel nacional. |

### 3.3 Sección de Datos Operativos y Comerciales

Registra los metadatos contractuales, fechas de ejecución y la denominación del plan.

| Campo | Tipo de Control | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- |
| **EMPRESA ELÉCTRICA** | Menú desplegable | Catálogo oficial de concesionarias y distribuidoras eléctricas (ej. `ELECTRO ORIENTE`, `ENEL`, `ELECTRONORTE`, `LUZ DEL SUR`, etc.). Selección obligatoria. |
| **INDICADOR (CÓDIGO ÚNICO)** | Campo de texto bloqueado | Muestra de forma automática y de solo lectura el código del Itemplan Madre seleccionado en la Sección Superior (ej. `M-26-10-016`). |
| **NOMBRE DEL PLAN** | Campo de texto | Denominación estructurada del plan de obra. Se genera mediante la concatenación obligatoria:<br>`[Código Itemplan Madre] - [Distrito/Ubicación] - [Texto alfanumérico complementario ingresado por el Gestor]` |
| **FECHA DE INICIO** | Selector de fecha (Calendario) | Fecha programada para el inicio de las actividades.<br>**Regla de Validación (`RN-FIJ-OP-03`):** La fecha debe ser igual o posterior a la fecha actual del sistema. Si se ingresa una fecha anterior, el guardado se bloquea con la alerta modal: *"Verificar la fecha ingresada"*. |
| **FECHA PREVISTA DE EJECUCIÓN** | Campo de fecha calculado | Calculada y autocompletada automáticamente por el sistema sumando los días de SLA técnico configurados para el subproyecto a partir de la fecha de inicio ingresada. No editable. |
| **FASE** | Campo de texto bloqueado | Año operativo en curso predeterminado y bloqueado por el sistema (ej. `2026`). Representa el prefijo canónico del código de obra (`26-`). |

---

## 4. Reglas de Negocio y Validaciones Bloqueantes al Guardar

Al accionar el botón **`Guardar Datos`**, el sistema ejecuta en orden estricto las siguientes compuertas de validación:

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
                         │    ¿EECC Hijo == EECC Itemplan Madre?        │                                       │ Omite validación de consistencia madre   │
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
                                                                │ • Estado inicial: DISEÑO                                   │
                                                                │ • MODAL DE CONFIRMACIÓN (Check verde):                     │
                                                                │   "Se ha creado con éxito el ITEMPLAN [CÓDIGO]"            │
                                                                │   "Registros correctos: 1"                                 │
                                                                └────────────────────────────────────────────────────────────┘
```

### `RN-FIJ-OP-01`: Consistencia de Contrata Madre vs. Hijo en Ruta Estándar
* **Ámbito de Aplicación:** Exclusivo de la ruta estándar `/getRegItemOp`.
* **Condición de Negocio:** La Empresa Colaboradora (EECC) asignada automáticamente al Itemplan hijo a partir de las coordenadas del mapa **DEBE COINCIDIR obligatoriamente** con la EECC asignada al Itemplan Madre seleccionado.
* **Comportamiento en Discrepancia:** Si las coordenadas marcadas corresponden a una EECC distinta a la del Itemplan Madre (ej. el Itemplan Madre tiene asignada `DOMINION` y el punto marcado en el mapa pertenece a la cobertura de `TECHTRONIC` o `CONFICA`), el sistema interrumpe la transacción y despliega la alerta modal:
  > **"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."**
* **Acción de Remediación:** El Gestor de Integratel debe reubicar el marcador en el mapa dentro de una central o polígono cuya cobertura corresponda a la misma EECC del Itemplan Madre.

### `RN-FIJ-OP-02`: Excepción en Ruta Sin Restricción de Zona
* **Ámbito de Aplicación:** Exclusivo de la ruta `/getRegItemOp?zona=true`.
* **Condición de Negocio:** La validación bloqueante de consistencia de contrata (`RN-FIJ-OP-01`) queda **desactivada**.
* **Comportamiento Operativo:** El sistema autoriza al Gestor a vincular el Itemplan hijo a una EECC diferente a la zonificación del mapa sin emitir error ni advertencia, permitiendo atender situaciones excepcionales de contingencia técnica o redistribución de carga operativa.

### `RN-FIJ-OP-03`: Validación de Cronograma (Fecha No Retroactiva)
* **Ámbito de Aplicación:** Aplica a ambas rutas (`/getRegItemOp` y `/getRegItemOp?zona=true`).
* **Condición de Negocio:** La `FECHA DE INICIO` ingresada debe ser **igual o posterior a la fecha actual del sistema** ($\text{Fecha Inicio} \ge \text{Fecha Actual}$).
* **Comportamiento en Inconsistencia:** Si el Gestor ingresa una fecha anterior a la fecha en curso o una estructura no válida, el sistema bloquea el guardado mostrando la alerta modal:
  > **"Verificar la fecha ingresada"**

### `RN-FIJ-OP-04`: Estructura y Generación Exitosa del Itemplan Hijo
* **Condición de Negocio:** Una vez superadas las validaciones de cronograma y consistencia de contrata, el sistema persiste la nueva obra en base de datos.
* **Estructura del Código Autogenerado:**
  $$\text{Código Itemplan Hijo} = \text{[FASE]} + \text{"-"} + \text{[10 dígitos aleatorios autogenerados]}$$
  * Los dos primeros dígitos representan la fase anual activa (ej. `26-` para el año 2026).
  * Los siguientes 10 dígitos corresponden a una secuencia numérica aleatoria no colisionable generada por el backend.
  * **Ejemplo oficial:** `26-1549101018`.
  * **Expresión regular:** `^[0-9]{2}-[0-9]{10}$`.
* **Estado Inicial:** El Itemplan hijo se crea formalmente en estado **`DISEÑO`** (listo para la cotización y elaboración de ingeniería por tramo).
* **Notificación al Usuario:** El sistema despliega una ventana modal con check verde de confirmación:
  * Mensaje principal: **`"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"`**
  * Mensaje secundario: **`"Registros correctos: 1"`**
  * Botón de cierre: **`OK`**

### `RN-FIJ-OP-05`: Filtro Exclusivo de Itemplans Madre Disponibles
* **Condición de Negocio:** El menú desplegable `ITEMPLAN MADRE` debe mostrar únicamente expedientes válidos para vincular nuevas obras físicas.
* **Criterios de Filtrado Simultáneos:**
  1. `subproyecto_id = subproyecto_seleccionado`
  2. `estado != 'CANCELADO'` (Expediente activo)
  3. `estado != 'CERTIFICADO'` (Un expediente madre con certificación liquidada no admite la adición de nuevos tramos de obra física).

---

## 5. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 5.1 Diagrama de Flujo de Negocio (Flowchart Nativo)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Evaluación de Modalidad"]
        start_reg(["🟢 Inicio: Registro de Itemplan Obra Pública"])
        chk_ruta{"¿Ruta de Registro?"}
        modo_std["🔒 Modalidad Estándar (/getRegItemOp):<br>EECC bloqueada por mapa"]
        modo_libre["🔓 Modalidad Sin Restricción (/getRegItemOp?zona=true):<br>EECC editable libremente"]
    end

    subgraph sub_filiacion ["2. Filiación de Proyecto y Selección de Madre"]
        set_proy["🏷️ Proyecto fijo: OBRAS PUBLICAS"]
        sel_subproy["📋 Seleccionar Subproyecto (MTC, ATU, etc.)"]
        load_madre["🔄 Filtrar Itemplans Madre:<br>• Mismo Subproyecto<br>• Estado Activo (No cancelado)<br>• Estado No Certificado (RN-FIJ-OP-05)"]
        sel_madre["📌 Seleccionar Itemplan Madre"]
        set_ind["🏷️ Indicador: Código del Itemplan Madre"]
    end

    subgraph sub_georef ["3. Georreferenciación y Resolución de EECC"]
        click_map["🗺️ Marcar ubicación en Google Maps (o ingresar X/Y)"]
        calc_kmz["📍 Resolver Central, Zonal y Jefatura por polígonos KMZ"]
        chk_eval_eecc{"¿Modalidad de Registro?"}
        lock_eecc["🔒 Fijar EECC resuelta por la Central"]
        pick_eecc["📋 Seleccionar EECC libremente desde combo"]
    end

    subgraph sub_operativo ["4. Datos Operativos y Validación de Cronograma"]
        sel_eelec["⚡ Seleccionar Empresa Eléctrica"]
        input_nom["📝 Ingresar Nombre del Plan:<br>[Cod Madre] - [Distrito] - [Texto libre]"]
        input_fec["📅 Ingresar Fecha de Inicio"]
        calc_sla["⏱️ Calcular Fecha Prevista de Ejecución (según SLA)"]
        set_fase["🏷️ Fase: Año en curso (ej: 2026)"]
        act_guardar["⚡ Clic en 'Guardar Datos'"]
    end

    subgraph sub_validacion ["5. Validaciones Bloqueantes"]
        chk_fecha{"¿Fecha Inicio >= Fecha Actual?<br>(RN-FIJ-OP-03)"}
        err_fecha["⚠️ Alerta Modal:<br>'Verificar la fecha ingresada'"]
        
        chk_modo_eecc{"¿Modalidad Estándar?"}
        chk_match_eecc{"¿EECC Hijo == EECC Madre?<br>(RN-FIJ-OP-01)"}
        err_eecc["⚠️ Alerta Modal:<br>'La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre.'"]
    end

    subgraph sub_exito ["6. Generación y Notificación Exitosa"]
        gen_code["⚙️ Autogenerar Código Itemplan Hijo:<br>[FASE]-[10 DÍGITOS] (ej: 26-1549101018)"]
        save_db["💾 Persistir en Base de Datos (Estado Inicial: DISEÑO)"]
        modal_ok["✅ Modal con Check Verde:<br>'Se ha creado con éxito el ITEMPLAN [CÓDIGO]'<br>'Registros correctos: 1'"]
        end_ok(["🔴 Fin: Itemplan Hijo Creado y Listo para Diseño"])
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

    chk_eval_eecc -->|getRegItemOp| lock_eecc
    chk_eval_eecc -->|getRegItemOp?zona=true| pick_eecc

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

### 5.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor Integratel (TDP)
    participant UI as Formulario Web (Angular 18+)
    participant GM as API Google Maps / KMZ
    participant CORE as HubLean Core (Spring Boot 3)
    participant DB as Base de Datos (Aurora PostgreSQL)

    Note over G,UI: Carga del Formulario según Ruta Técnica
    G->>UI: Accede a /getRegItemOp o /getRegItemOp?zona=true
    UI->>CORE: GET /api/v1/obras-publicas/registro-itemplan/init?zona={bool}
    CORE->>DB: Consultar Subproyectos y Concesionarias Eléctricas
    DB-->>CORE: Retornar catálogos maestros
    CORE-->>UI: Renderiza vista (configura EECC bloqueada o editable según flag 'zona')

    Note over G,UI: Selección de Subproyecto e Itemplan Madre
    G->>UI: Selecciona Subproyecto (ej: MTC)
    UI->>CORE: GET /api/v1/obras-publicas/itemplans-madre?subproyectoId={id}
    CORE->>DB: Filtrar Madres: mismo subproyecto, activas y NO certificadas (RN-FIJ-OP-05)
    DB-->>CORE: Lista de Itemplans Madre válidos
    CORE-->>UI: Poblar combo ITEMPLAN MADRE

    G->>UI: Selecciona Itemplan Madre (ej: M-26-10-016)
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
    G->>UI: Presiona botón "Guardar Datos"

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

    CORE->>CORE: Autogenerar código Itemplan: [FASE]-[10 DÍGITOS] (ej: 26-1549101018)
    CORE->>DB: INSERT INTO planobra (itemplan, id_madre, eecc, estado='DISEÑO', ...)
    DB-->>CORE: Confirmación de persistencia exitosa
    CORE-->>UI: 201 Created: { itemplan: "26-1549101018", status: "OK", count: 1 }

    UI-->>G: Despliega Modal de Éxito (Check verde):<br>"Se ha creado con éxito el ITEMPLAN 26-1549101018"<br>"Registros correctos: 1"
```

---

## 6. Matriz de Estados y Ciclo de Vida del Itemplan Hijo

El Itemplan hijo generado en este módulo inicia su ciclo de vida vinculado al Itemplan Madre y transita por los siguientes estados operacionales:

| Estado | Tipo de Hito | Descripción Operativa y Regla de Negocio |
| :--- | :--- | :--- |
| **`DISEÑO`** | **Estado Inicial** | **Estado con el que nace el Itemplan hijo al crearse.** La obra queda disponible para que la EECC asignada elabore la cotización y expediente técnico de su tramo físico. |
| **`EN LICENCIA`** | Intermedio | Tramitación y carga de licencias municipales y permisos de interferencia de vía (FUITT y comprobante). |
| **`EN APROBACIÓN`** | Intermedio | Asignación de Grafo de materiales y tramitación del Vale de Reserva (VR) en caso de requerir suministro. |
| **`EN OBRA`** | Ejecución | Inicio de los trabajos físicos en campo (tendido, zanjado, empalmes) con Orden de Compra de Mano de Obra (MO) atendida. |
| **`TERMINADO`** | Pre-cierre | Conclusión física de los trabajos y liquidación de metrados de MO y MAT en los 4 puntos de control (`RN-FIJ-019`). |
| **`CERTIFICADO`** | Cierre Final | Suscripción del circuito de firmas digitales (`RN-FIJ-020`) y liquidación contable de la obra física. |

---

## 7. Matriz de Excepciones y Notificaciones al Usuario

| Tipo de Mensaje | Evento Disparador | Texto Exacto del Mensaje | Elemento Visual / Modal | Acción de Subsanación |
| :--- | :--- | :--- | :--- | :--- |
| **Alerta Bloqueante (RN-FIJ-OP-03)** | Fecha de inicio anterior a la fecha actual del sistema. | *"Verificar la fecha ingresada"* | Modal de advertencia con botón Aceptar. | Seleccionar una fecha igual o posterior a la fecha en curso. |
| **Alerta Bloqueante (RN-FIJ-OP-01)** | En ruta estándar, la EECC resuelta por coordenadas difiere de la EECC del Itemplan Madre. | *"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."* | Modal de advertencia con botón Aceptar. | Reubicar el marcador en el mapa dentro de una central correspondiente a la misma EECC del Itemplan Madre. |
| **Confirmación de Éxito (RN-FIJ-OP-04)** | Registro exitoso de la obra pública hija tras superar todas las validaciones. | Título: *"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"*<br>Subtexto: *"Registros correctos: 1"* | Modal de confirmación con ícono de check verde y botón OK. | Continuar con la consulta del expediente en la bandeja de gestión. |

---

## 8. Criterios de Aceptación BDD (Gherkin Scenarios)

### Escenario 1: Alta Exitosa de Itemplan Hijo en Modalidad Estándar (`/getRegItemOp`)
* **Dado que** el Gestor de Integratel accede a la ruta `/getRegItemOp` con permiso RBAC 284,
* **Y** selecciona el subproyecto `"MTC"`,
* **Y** selecciona un Itemplan Madre activo `"M-26-10-016"` que tiene asignada la contrata `"DOMINION"`,
* **Y** marca un punto en el mapa cuyas coordenadas corresponden a una central atendida por `"DOMINION"`,
* **Y** el sistema autocompleta y bloquea el campo de Empresa Colaboradora con `"DOMINION"`,
* **Y** selecciona la concesionaria eléctrica e ingresa una fecha de inicio igual o posterior a la actual,
* **Cuando** pulsa el botón `"Guardar Datos"`,
* **Entonces** el sistema valida que ambas contratas son idénticas,
* **Y** genera un código de Itemplan hijo con formato `26-XXXXXXXXXX` (ej: `26-1549101018`),
* **Y** persiste la obra en estado inicial `DISEÑO`,
* **Y** despliega una ventana modal con check verde con el título `"Se ha creado con éxito el ITEMPLAN 26-1549101018"` y el subtítulo `"Registros correctos: 1"`.

### Escenario 2: Bloqueo por Discrepancia de Contrata en Modalidad Estándar (`RN-FIJ-OP-01`)
* **Dado que** el Gestor de Integratel opera en la ruta estándar `/getRegItemOp`,
* **Y** tiene seleccionado un Itemplan Madre cuya contrata asignada es `"DOMINION"`,
* **Y** marca coordenadas en el mapa correspondientes a una central asignada a `"TECHTRONIC"`,
* **Cuando** pulsa el botón `"Guardar Datos"`,
* **Entonces** el sistema interrumpe la transacción sin persistir datos en base de datos,
* **Y** despliega la alerta modal: `"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."`,
* **Y** el formulario permanece en pantalla permitiendo al Gestor reubicar el marcador en el mapa.

### Escenario 3: Alta Exitosa en Modalidad Sin Restricción de Zona (`/getRegItemOp?zona=true`)
* **Dado que** el Gestor de Integratel accede a la ruta `/getRegItemOp?zona=true` con permiso RBAC 423,
* **Y** tiene seleccionado un Itemplan Madre con contrata `"DOMINION"`,
* **Y** marca coordenadas en el mapa dentro de una central perteneciente territorialmente a `"TECHTRONIC"`,
* **Y** selecciona manualmente en el menú desplegable de Empresa Colaboradora la contrata `"DOMINION"`,
* **Cuando** pulsa el botón `"Guardar Datos"`,
* **Entonces** el sistema aplica la excepción `RN-FIJ-OP-02` omitiendo el bloqueo por discrepancia territorial,
* **Y** genera exitosamente el nuevo código de Itemplan hijo en estado `DISEÑO` con la contrata `"DOMINION"`,
* **Y** muestra la ventana modal con check verde: `"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"` y `"Registros correctos: 1"`.

### Escenario 4: Bloqueo por Fecha de Inicio Retroactiva (`RN-FIJ-OP-03`)
* **Dado que** el Gestor de Integratel se encuentra en el formulario de registro (en cualquiera de sus dos modalidades),
* **Y** selecciona en el calendario de `FECHA DE INICIO` una fecha anterior a la fecha actual del sistema,
* **Cuando** pulsa el botón `"Guardar Datos"`,
* **Entonces** el sistema bloquea inmediatamente la operación,
* **Y** despliega la alerta modal: `"Verificar la fecha ingresada"`,
* **Y** no genera ningún código de Itemplan ni altera el estado de la base de datos.

### Escenario 5: Filtrado de Itemplans Madre Disponibles (`RN-FIJ-OP-05`)
* **Dado que** el Gestor de Integratel selecciona un subproyecto en el formulario,
* **Cuando** se despliega el menú interactivo `ITEMPLAN MADRE`,
* **Entonces** el sistema lista únicamente los expedientes madre que pertenecen al subproyecto seleccionado, se encuentran en estado activo y no están en estado Certificado,
* **Y** excluye automáticamente aquellos expedientes cancelados o que ya cuenten con certificación finalizada.

---

## 9. Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-20 | Equipo Fija HubLean | Especificación preliminar de registro de obras de obra pública. |
| `2.0.0` | 2026-10-16 | Antigravity AI / Gestor Integratel | Reestructuración integral y formalización del flujo base del módulo `getRegItemOp` y su variante `getRegItemOp?zona=true` basada en pruebas reales de producción: delimitación del rol exclusivo del Gestor de Integratel (TDP), reglas de filtrado de madre (`RN-FIJ-OP-05`), validaciones bloqueantes `RN-FIJ-OP-01` (consistencia contrata) y `RN-FIJ-OP-03` (fecha retroactiva), excepción `RN-FIJ-OP-02` (sin restricción de zona), estructura del código autogenerado `AA-XXXXXXXXXX` y modal de éxito (`RN-FIJ-OP-04`). |
