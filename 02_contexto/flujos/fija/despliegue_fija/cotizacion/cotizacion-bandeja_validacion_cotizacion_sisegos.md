---
flow_id: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
name: "Flujo Oficial de Bandeja Validación Cotización Sisegos (CONFIRMAR COTIZACIÓN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 187
permission_parent_id: 230
module_id: 2
route: "/getBandejaValidCotizacion"
legacy_controller: "cf_cotizacion/C_bandeja_validacion_cotizacion"
legacy_view: "vf_cotizacion/v_bandeja_validacion_cotizacion"
legacy_model: "mf_cotizacion/m_bandeja_validacion_cotizacion"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-037"
  - "HU-FIJ-297"
  - "HU-FIJ-298"
upstream_flow: "bandeja_cotizacion_pin_sisego.md"
related_flows:
  - "bandeja_cotizacion_pin_sisego.md"
  - "sisegos.md"
rbac:
  authorized_profiles:
    - id: 131
      name: "TERRITORIO_INGENIERIA_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Sisegos B2B / Operador Principal)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial (TDP)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
      role: "Operaciones PEX / HFC (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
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
  - "RN-FIJ-018"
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
  labels: ["fija", "cotizacion", "validacion", "sisego"]
  child_stories:
    - "HU-FIJ-037"
    - "HU-FIJ-297"
    - "HU-FIJ-298"
legacy_trace:
  route: "/getBandejaValidCotizacion"
  controller: "C_bandeja_validacion_cotizacion"
  method: "index"
  permission_db_id: 187
  permission_parent_id: 230
  permission_name: "Bandeja Validación Cotización Sisegos"
  tables_read: ["planobra", "cotizacion_sisego", "cotizacion_analisis"]
  views: ["v_bandeja_validacion_cotizacion"]
last_updated: "2026-12-17"
---

# Bandeja Validación Cotización Sisegos — `CONFIRMAR COTIZACIÓN` (`/getBandejaValidCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`  
> **Título Literal en Pantalla:** `CONFIRMAR COTIZACIÓN`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php`  
> **Permiso Oficial RBAC:** `ID 187` — **Bandeja Validación Cotización Sisegos** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial:** `/getBandejaValidCotizacion`  
> **Flujo Upstream (Registro EECC):** [bandeja_cotizacion_pin_sisego.md](bandeja_cotizacion_pin_sisego.md) (`Bandeja Cotización Individual (Sisegos)`, `/getBandejaCotizacionIndividual`)  
> **Plataforma Externa Integrada:** **Web Smart** (`sisego web`)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-037`, `HU-FIJ-297`, `HU-FIJ-298`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-026](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales de producción con nombres literales exactos de la interfaz)

---

## 1. Actor Exclusivo, Gobernanza RBAC y Regla de Integración

### 1.1 Actor / Responsable Exclusivo del Módulo (Segregación SoD)

* **Rol Responsable Exclusivo:** **Gestor de Integratel (TDP)**. Es el único operador facultado para revisar, auditar los datos técnicos y documentos adjuntos, confirmar/aprobar el envío a **Web Smart** o rechazar con observación obligatoria las cotizaciones individuales enviadas por las Empresas Colaboradoras (EECC).
* **Exclusión Estricta de Contratistas (`SOD-FIJ-001`):** Las **Empresas Colaboradoras (EECC)** **no operan esta bandeja** ni tienen acceso al módulo, evitando conflictos de interés o auto-confirmaciones de cotizaciones propias.

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la **Bandeja Validación Cotización Sisegos** exige el **Permiso DB `187`** (Padre `230`), asignado exclusivamente a **7 perfiles activos de Integratel (TDP)** (cero perfiles EECC):

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Scope JWT Target | Responsabilidad en la Bandeja `CONFIRMAR COTIZACIÓN` |
| :---: | :--- | :--- | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | `fija:cotizacion_sisego:validate` | **Operador Principal:** Audita detalle, descarga `.zip`, confirma envío a Web Smart o rechaza con observación. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | `fija:cotizacion_sisego:validate` | Revisa cotizaciones zonales en `PDT CONFIRMACIÓN` y emite dictamen vinculante. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | `fija:cotizacion_sisego:validate` | Soporte técnico en revisión de parámetros, adjuntos y seguimiento de envío a Web Smart. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | `fija:cotizacion_sisego:validate` | Supervisión ejecutiva y confirmación/rechazo de cotizaciones críticas o de alto monto. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | `fija:cotizacion_sisego:validate` | Validación técnica de propuestas de Planta Externa / HFC asociadas a Sisegos. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | `fija:cotizacion_sisego:validate` | Soporte transversal del flujo de validación y auditoría de tramas hacia Web Smart. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | `fija:admin:soporte` | Auditoría técnica integral y atención de incidencias de comunicación con Web Smart. |

### 1.3 Matriz de Gobernanza RACI

| Actividad en el Módulo | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Plataforma Web Smart |
| :--- | :---: | :---: | :---: | :---: |
| **1. Carga inicial y consulta de cartera `PDT CONFIRMACIÓN`** | **A / R** | *(Sin acceso SoD)* | **R** (Carga automática) | I |
| **2. Inspección de `DETALLE COTIZACIÓN` y descarga `.zip`** | **A / R** | *(Sin acceso SoD)* | **R** (Empaqueta `.zip`) | I |
| **3. Confirmar / Aprobar envío a Web Smart** | **A / R** | I | **R** (Transiciona a `PDT APROBACIÓN` y envía trama) | **R** (Recibe trama) |
| **4. Rechazar con Observación Obligatoria (Rollback)** | **A / R** | I (Recibe en `PDT COTIZACIÓN`) | **R** (Rollback a `PDT COTIZACIÓN` + guarda observación) | I |

---

## 2. Objetivo, Carga Inicial y Regla de Integración (Web Smart vs. Rollback)

### 2.1 Objetivo Operativo
Validar de manera técnica, económica y documental la cotización individual registrada por la EECC (datos del formulario, costos `MAT`/`MO`/`TOTAL` y adjuntos `PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) antes de su transmisión formal hacia la plataforma externa **Web Smart** (`sisego web`).

### 2.2 Comportamiento de Carga Inicial Predeterminada
De forma predeterminada, **al ingresar al módulo el sistema carga automáticamente la grilla con los registros en estado `PDT CONFIRMACIÓN`**, sin necesidad de que el Gestor TDP accione previamente el botón `CONSULTAR`.

### 2.3 Resultados Posibles de la Validación y Matriz de Transiciones

1. **Confirmar / Aprobar (Envío a Web Smart):**
   * Transmite la cotización hacia la plataforma externa **Web Smart** (`sisego web`).
   * Actualiza el registro en la **Bandeja Cotización Individual** ([bandeja_cotizacion_pin_sisego.md](bandeja_cotizacion_pin_sisego.md)) con:
     * `BAND. CONFIRMACIÓN` = **`Aprobado en Bandeja de Confirmación`** (con usuario y fecha).
     * Actualización de `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`.
     * Estado operativo **`PDT APROBACIÓN`** (saliendo de la cola de `PDT CONFIRMACIÓN`).
2. **Rechazar (Rollback a `PDT COTIZACIÓN`):**
   * **No trunca ni cancela definitivamente el flujo de la obra.**
   * Opera como un **rollback controlado** que devuelve el Sisego al estado **`PDT COTIZACIÓN`** en la **Bandeja Cotización Individual** para que la EECC lo cotice nuevamente.
   * Persiste la **`Observación`** obligatoria ingresada por el Gestor TDP, dejándola visible (junto con usuario y fecha) en la columna `ACCIÓN` de la Bandeja Cotización Individual y marcando `BAND. CONFIRMACIÓN` como **`Rechazado en Bandeja de Confirmación`**.

| Estado Origen | Acción del Gestor TDP | Estado Destino | Impacto en Bandeja Cotización Individual | Integración Externa |
| :--- | :--- | :--- | :--- | :--- |
| **`PDT CONFIRMACIÓN`** | Confirmar / Aprobar (`"Aceptar"`) | **`PDT APROBACIÓN`** | `BAND. CONFIRMACIÓN` = `Aprobado en Bandeja de Confirmación`; actualiza `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`. | Envía trama de cotización a **Web Smart** (`sisego web`). |
| **`PDT CONFIRMACIÓN`** | Rechazar con `Observación` (`"Aceptar"`) | **`PDT COTIZACIÓN`** *(Rollback)* | `BAND. CONFIRMACIÓN` = `Rechazado en Bandeja de Confirmación`; vuelve a habilitar el ícono de lápiz y muestra usuario, fecha y observación en `ACCIÓN`. | Sin envío a Web Smart (permanece en ciclo interno para recotización EECC). |

---

## 3. Filtros Superiores y Estructura de la Grilla Principal (`CONFIRMAR COTIZACIÓN`)

### 3.1 Filtros Superiores de Búsqueda

| N° | Nombre Literal del Filtro | Tipo de Control UI | Valores / Catálogo | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`SUB PROYECTO`** | Menú desplegable (`select`) | `EMPRESAS`, `NEGOCIO`, `MAYORISTA` | Filtra los registros pendientes de confirmación por subproyecto comercial. |
| **2** | **`EECC`** | Menú desplegable con buscador (`select2`) | Empresas Colaboradoras activas de Planta Fija (ej. `AP WIRELESS`, `ATC`, `ATP`, `CAMPERU`, `DOMINION`, etc.). | Filtra las cotizaciones según la contrata que las formuló. |
| **3** | **`JEFATURA`** | Menú desplegable con buscador (`select2`) | Jefaturas territoriales (ej. `TARAPOTO`, `TRUJILLO`, `TUMBES`, `CHIMBOTE`, `AREQUIPA`, etc.). | Filtra las cotizaciones según demarcación territorial. |
| **-** | **`CONSULTAR`** | Botón de acción principal | Disparador de búsqueda. | Re-ejecuta la consulta aplicando los filtros seleccionados y actualiza la grilla principal. |

### 3.2 Controles Utilitarios de la Grilla Principal

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real por ItemPlan, subproyecto, código u otro campo visible.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**.
* **Botones Utilitarios de Cabecera:** **Imprimir**, **Pantalla Completa (Full Screen)** y **Exportación/Descarga** en formatos **`Excel (.xlsx)`** y **`CSV (.csv)`**.

### 3.3 Columnas Exactas de la Tabla Principal (12 Columnas)

| N° | Nombre Literal de Columna | Tipo / Control UI | Ejemplos Reales | Descripción Funcional y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | 4 botones operativos (Confirmar, Rechazar, Descargar `.zip`, Ver Detalle) | Confirmar, Rechazar, Descargar `.zip`, Ver Detalle | (1) **Confirmar / Aprobar**: abre modal de envío a Web Smart. (2) **Rechazar**: abre modal de rollback a `PDT COTIZACIÓN` con observación obligatoria. (3) **Descargar Documentos**: descarga `.zip` con los adjuntos de la EECC. (4) **Ver Detalle**: abre modal solo lectura `"DETALLE COTIZACIÓN"`. |
| **2** | **`CÓDIGO`** | Alfanumérico | `CL-441180` | Código `CL` identificador de la solicitud de cotización. |
| **3** | **`SUBPROYECTO`** | Texto | `EMPRESAS`, `NEGOCIO`, `MAYORISTA` | Subproyecto comercial asociado. |
| **4** | **`SISEGO`** | Alfanumérico | `2024-12-383707` | Código identificador del proyecto/estudio Sisego. |
| **5** | **`EECC`** | Texto | `DOMINION` | Razón social de la Empresa Colaboradora que formuló la cotización. |
| **6** | **`MDF`** | Código técnico | Código de central / nodo | Código de la central telefónica o nodo MDF asociado. |
| **7** | **`JEFATURA`** | Texto | `AREQUIPA` | Jefatura territorial asignada al expediente. |
| **8** | **`COSTO MAT`** | Numérico / Moneda | Importe cotizado | Importe económico de materiales registrado por la EECC. |
| **9** | **`COSTO MO`** | Numérico / Moneda | Importe cotizado | Importe económico de mano de obra registrado por la EECC. |
| **10** | **`TOTAL`** | Numérico / Moneda | Sumatoria total | Monto total consolidado de la cotización. |
| **11** | **`FECHA CREACIÓN`** | Fecha y hora | `2025-11-17 16:27:49` | Fecha y hora de creación/registro en PlanObra. |
| **12** | **`ESTADO`** | Estado | `PDT CONFIRMACIÓN` | Estado operativo actual del registro (predominantemente `PDT CONFIRMACIÓN`). |

---

## 4. Acciones Operativas y Modales de la Columna `ACCIÓN`

### 4.1 Acción A — Modal `"DETALLE COTIZACIÓN"` (Solo Lectura — 3 Secciones / 29 Campos)

Al accionar el botón **Ver Detalle**, se despliega una ventana modal informativa estrictamente de solo lectura titulada **`DETALLE COTIZACIÓN`**, organizada en **3 secciones exactas**:

#### Sección 1: `CENTRAL OTRO OPERADOR` (2 Campos)
1. `NODO OTRO OPERADOR?`
2. `NODO OTRO OPERADOR`

#### Sección 2: `DATOS SISEGO` (10 Campos)
1. `OPERADOR`
2. `TIPO DISEÑO`
3. `TIPO ENLACE`
4. `ACCESO CLIENTE`
5. `TENDIDO EXTERNO`
6. `DURACIÓN`
7. `NOMBRE ESTUDIO`
8. `TIPO CLIENTE`
9. `CLASIFICACIÓN`
10. `NOMBRE EBC`

#### Sección 3: `DATOS FORMULARIO COTIZACIÓN` (17 Campos)
1. `NODO PRINCIPAL`
2. `NODO RESPALDO`
3. `FACILIDADES DE RED`
4. `CANT. CTO`
5. `NOMBRE ESTACIÓN / CÓDIGO UNICO` *(en To-Be normalizar tilde a `CÓDIGO ÚNICO`)*
6. `TIPO ESTACIÓN`
7. `METRO TENDIDO AÉREO`
8. `METRO TENDIDO SUBTERRANEO`
9. `METRO CANALIZACIÓN`
10. `CANT. CÁMARAS NUEVAS`
11. `CANT. POSTES NUEVOS`
12. `CANT. POSTES APOYO`
13. `CANT. APERTURA CÁMARA`
14. `REQUIERE SEIA`
15. `REQUIERE APROB. MML MTC`
16. `REQUIERE APROB. INC.`
17. `COMENTARIO` *(en As-Is muestra punto adicional `COMENTARIO.:`, normalizar a `COMENTARIO` en To-Be)*

* **Control de Cierre:** Botón inferior **`"Cerrar"`**, que cierra el modal y retorna a la grilla sin alterar filtros ni paginación.

### 4.2 Acción B — Descarga de Documentos Adjuntos (`.zip`)

Al accionar el botón **Descargar Documentos** (ícono de descarga), el sistema empaqueta y descarga en un archivo comprimido **`.zip`** todos los documentos obligatorios cargados por la EECC en la cotización individual:
* `PERFIL`
* `SISEGO COTIZADO`
* `RUTAS (KMZ)`

### 4.3 Acción C — Flujo de Aprobación / Confirmación (Envío a Web Smart)

Al pulsar el botón **Confirmar / Aprobar** (ícono de check), se despliega el modal de alerta de confirmación:
* **Título Literal:** `"¿Está seguro de realizar esta acción?"`
* **Mensaje Literal:** `"Al aceptar se enviará la cotización a sisego web."`
* **Controles:** Botón confirmatorio **`"Aceptar"`** y botón de descarte **`"Cerrar"`**.
* **Comportamiento al Confirmar (`"Aceptar"`):**
  1. Transmite la cotización hacia la plataforma externa **Web Smart** (`sisego web`).
  2. Registra el estado **`PDT APROBACIÓN`**, actualiza `BAND. CONFIRMACIÓN` a **`Aprobado en Bandeja de Confirmación`** y estampa `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`.
  3. Muestra el modal de confirmación exitosa (en As-Is: título `"Se aprobó correctamente"`, subtítulo `"correcto"`, botón `"OK"`; en To-Be estandarizado con `MSG-FIJ-796`) y remueve el registro de la cola pendiente de `CONFIRMAR COTIZACIÓN`.
  4. Ante fallo de comunicación con Web Smart, revierte la transacción local (Two-Phase Commit / rollback) preservando el estado `PDT CONFIRMACIÓN` sin inconsistencia entre sistemas.

### 4.4 Acción D — Flujo de Rechazo (Rollback a `PDT COTIZACIÓN` con Observación Obligatoria)

Al pulsar el botón **Rechazar** (ícono `X`), se despliega el modal de rechazo:
* **Título Literal:** `"¿Está seguro de realizar esta acción?"`
* **Mensaje Literal:** `"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."` *(en To-Be normalizar `PDTE COTIZACIÓN` a `PDT COTIZACIÓN`)*
* **Campo Obligatorio:** **`Observación`** (área de texto editable para sustentar el motivo del rechazo). Si está vacío, bloquea el envío.
* **Controles:** Botón confirmatorio **`"Aceptar"`** y botón de descarte **`"Cerrar"`**.
* **Comportamiento al Confirmar (`"Aceptar"`):**
  1. Valida que **`Observación`** contenga texto no vacío.
  2. Ejecuta **rollback controlado** devolviendo el Sisego al estado **`PDT COTIZACIÓN`** (sin truncar ni cancelar la obra).
  3. Registra `BAND. CONFIRMACIÓN` = **`Rechazado en Bandeja de Confirmación`** junto con el usuario Gestor TDP, la marca temporal y la `Observación` ingresada, despliega el modal de confirmación exitosa (en As-Is: título `"Se rechazó correctamente"`, subtítulo `"correcto"`, botón `"OK"`; en To-Be estandarizado con `MSG-FIJ-797`) y deja el expediente inmediatamente disponible en la **Bandeja Cotización Individual** para que la EECC vuelva a cotizarlo.

---

## 5. Diagramas del Proceso (Mermaid Nativo)

### 5.1 Diagrama de Flujo Operativo de Validación y Confirmación

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Exclusivo Gestor TDP y Carga Automática (/getBandejaValidCotizacion)"]
        Start(["🟢 Inicio: Gestor TDP accede a CONFIRMAR COTIZACIÓN"]) --> Auth{"¿Sesión activa y Permiso DB 187 (Solo TDP)?"}
        Auth -- "No / Perfil EECC" --> Deny["🔴 Bloqueo SoD (SOD-FIJ-001): MSG-FIJ-792"]
        Auth -- "Sí" --> AutoLoad["Carga automática predeterminada de registros en estado PDT CONFIRMACIÓN"]
        AutoLoad --> Grid["Desplegar Grilla de 12 Columnas ('15 Registros' por defecto + Buscar registros + Imprimir/Full Screen/Excel/CSV)"]
        Grid --> OptFilter{"¿Refinar búsqueda?"}
        OptFilter -- "Sí" --> Filters["Aplicar filtros: SUB PROYECTO (EMPRESAS/NEGOCIO/MAYORISTA), EECC, JEFATURA -> CONSULTAR"]
        Filters --> Grid
        OptFilter -- "No" --> ChooseAct{"¿Acción seleccionada en columna ACCIÓN?"}
    end

    subgraph S2 ["2. Auditoría Técnica y Documental"]
        ChooseAct -- "Ver Detalle" --> ModalDet["Abrir modal solo lectura DETALLE COTIZACIÓN (3 secciones: CENTRAL OTRO OPERADOR, DATOS SISEGO, DATOS FORMULARIO COTIZACIÓN) -> Cerrar"]
        ModalDet --> Grid
        ChooseAct -- "Descargar Documentos" --> ZipDown["Empaquetar y descargar .zip (PERFIL, SISEGO COTIZADO, RUTAS KMZ)"]
        ZipDown --> Grid
    end

    subgraph S3 ["3. Dictamen Vinculante: Confirmación vs. Rollback"]
        ChooseAct -- "Confirmar / Aprobar" --> ModalOk["Modal: '¿Está seguro de realizar esta acción?' / 'Al aceptar se enviará la cotización a sisego web.'"]
        ModalOk -- "Cerrar" --> Grid
        ModalOk -- "Aceptar" --> SendWS{"¿Envío exitoso a Web Smart (sisego web)?"}
        SendWS -- "Error API" --> RollbackWS["Rollback local: mantiene PDT CONFIRMACIÓN + MSG-FIJ-795"]
        RollbackWS --> Grid
        SendWS -- "Éxito" --> StateAprob["Actualizar a PDT APROBACIÓN + Aprobado en Bandeja de Confirmación + FECHA ENVIO COTIZACIÓN"]
        StateAprob --> FinOk(["🟢 Fin: Cotización remitida a Web Smart"])

        ChooseAct -- "Rechazar" --> ModalRej["Modal: 'Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte.'"]
        ModalRej -- "Cerrar" --> Grid
        ModalRej -- "Aceptar" --> CheckObs{"¿Campo Observación completo?"}
        CheckObs -- "Vacío" --> ErrObs["Bloquear envío y mostrar MSG-FIJ-794"]
        ErrObs --> ModalRej
        CheckObs -- "Válido" --> DoRollback["Rollback a PDT COTIZACIÓN + Rechazado en Bandeja de Confirmación (usuario, fecha, observación)"]
        DoRollback --> FinRej(["🔴 Fin: Retornado a Bandeja Cotización Individual para recotización EECC"])
    end
```

### 5.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Consola CONFIRMAR COTIZACIÓN (/getBandejaValidCotizacion)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PlanObra / Cotización)
    participant Storage as Repositorio Documental (S3)
    participant WS as Plataforma Externa Web Smart (sisego web)

    Note over Gestor,DB: 1. Acceso y Carga Inicial Predeterminada
    Gestor->>UI: Accede a CONFIRMAR COTIZACIÓN (Permiso DB 187)
    UI->>Core: Valida sesión JWT y bloqueo SoD (solo TDP) + consulta inicial automática
    Core->>DB: SELECT registros en estado PDT CONFIRMACIÓN
    DB-->>Core: Dataset inicial paginado (15 registros por defecto)
    Core-->>UI: Renderiza grilla de 12 columnas con 4 acciones por fila

    opt 2. Auditoría de Detalle y Descarga de Evidencias
        Gestor->>UI: Clic en Ver Detalle
        UI->>Core: GET detalle cotización (3 secciones / 29 campos)
        Core-->>UI: Muestra modal solo lectura DETALLE COTIZACIÓN
        Gestor->>UI: Clic en Descargar Documentos
        UI->>Core: GET paquete ZIP adjuntos
        Core->>Storage: Recupera PERFIL, SISEGO COTIZADO y RUTAS (KMZ)
        Storage-->>Core: Streams binarios
        Core-->>UI: Descarga archivo comprimido .zip
    end

    alt 3A. Confirmar / Aprobar (Envío a Web Smart)
        Gestor->>UI: Clic en Confirmar -> Modal "¿Está seguro de realizar esta acción?" -> Pulsa "Aceptar"
        UI->>Core: POST confirmar cotización
        Core->>WS: Remite trama de cotización hacia sisego web (Web Smart)
        alt Web Smart confirma recepción
            WS-->>Core: 200 OK
            Core->>DB: UPDATE estado = PDT APROBACIÓN, BAND. CONFIRMACIÓN = Aprobado en Bandeja de Confirmación, FECHA/USUARIO ENVIO
            Core-->>UI: Confirmación exitosa (MSG-FIJ-796) y remoción de fila
        else Error de comunicación con Web Smart
            WS-->>Core: Timeout / 5xx
            Core->>DB: ROLLBACK (preserva PDT CONFIRMACIÓN)
            Core-->>UI: Alerta de error (MSG-FIJ-795)
        end
    else 3B. Rechazar (Rollback a PDT COTIZACIÓN)
        Gestor->>UI: Clic en Rechazar -> Ingresa Observación obligatoria -> Pulsa "Aceptar"
        UI->>Core: POST rechazar cotización (observacion)
        Core->>DB: UPDATE estado = PDT COTIZACIÓN, BAND. CONFIRMACIÓN = Rechazado en Bandeja de Confirmación + log (usuario, fecha, observación)
        DB-->>Core: Confirmación transaccional
        Core-->>UI: Confirmación de rollback (MSG-FIJ-797) y retorno del registro a Bandeja Cotización Individual
    end
```

---

## 6. Reglas de Negocio Vinculadas y Matriz de Mensajes (SSOT)

### 6.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control RBAC e Inmutabilidad de Auditoría):** El acceso exige Permiso DB `187` (Padre `230`). Los 29 campos del modal `DETALLE COTIZACIÓN` son de estricta solo lectura y cada dictamen asienta usuario y marca temporal inmutable.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Segregación de Funciones SoD — `SOD-FIJ-001`):** Módulo exclusivo para **Gestores de Integratel (TDP)** (7 perfiles SSOT). Las Empresas Colaboradoras (EECC) tienen prohibición total de acceso y operación.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Carga Predeterminada y Transiciones de Estado):** La grilla carga automáticamente registros en `PDT CONFIRMACIÓN`. Solo admite confirmación (paso a `PDT APROBACIÓN`) o rechazo como rollback (retorno a `PDT COTIZACIÓN`).
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Compuerta Obligatoria de Validación Interna):** Ninguna cotización individual EECC llega a Web Smart sin la confirmación explícita del Gestor TDP en esta bandeja.
* **[RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md) (Transmisión Síncrona a Web Smart):** Al pulsar `"Aceptar"` en el modal de confirmación, el sistema remite la trama presupuestal y técnica hacia **Web Smart** (`sisego web`).
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Auditoría Documental Empaquetada en `.zip`):** Los 3 adjuntos obligatorios cargados por la EECC (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) deben poder descargarse de forma íntegra en un único archivo `.zip`.
* **[RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md) (Atomicidad / Reversión ante Fallo de Web Smart):** Si la transmisión a Web Smart falla o expira, la transacción local ejecuta rollback inmediato manteniendo el registro en `PDT CONFIRMACIÓN` para evitar desincronización.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Consistencia de Importes Económicos):** La grilla presenta de forma consistente `COSTO MAT`, `COSTO MO` y `TOTAL` tal como fueron consolidados en la cotización individual.
* **[RN-FIJ-026](../../../../../01_glosario/reglas_negocio/fija.md) (Observación Obligatoria en Rollback por Rechazo):** El rechazo no puede confirmarse con el campo `Observación` vacío; la justificación ingresada se traslada a la columna `ACCIÓN` de la Bandeja Cotización Individual para corrección de la EECC.

### 6.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad de sesión activa | `MSG-FIJ-791` | Sesión expirada | Redirige al login bloqueando dictámenes. | `"Su sesión ha caducado. Ingrese nuevamente para continuar."` |
| Perfil EECC o sin Permiso DB `187` | `MSG-FIJ-792` | `SOD-FIJ-001` | Bloquea vista y endpoints con HTTP `403`. | `"Acceso denegado: Solo los Gestores de Integratel (TDP) con Permiso DB 187 pueden operar la Bandeja Validación Cotización Sisegos."` |
| Búsqueda sin coincidencias | `MSG-FIJ-793` | `DATA_NOT_FOUND` | Limpia grilla mostrando aviso informativo. | `"No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados."` |
| Intento de rechazo sin `Observación` | `MSG-FIJ-794` | `VAL_REQUIRED_OBS` | Bloquea confirmación en modal y resalta campo `Observación`. | `"Debe ingresar una observación obligatoria para rechazar y devolver la cotización a PDT COTIZACIÓN."` |
| Error de comunicación con Web Smart | `MSG-FIJ-795` | `WEBSMART_ERROR` | Ejecuta rollback local manteniendo `PDT CONFIRMACIÓN`. | `"Error al enviar la cotización a sisego web (Web Smart). La operación no se completó."` |
| Confirmación y envío exitoso a Web Smart | `MSG-FIJ-796` | `CONFIRM_SUCCESS` | Transiciona a `PDT APROBACIÓN` y remueve fila de la cola. | `"Cotización confirmada y enviada exitosamente a sisego web."` |
| Rollback exitoso por rechazo | `MSG-FIJ-797` | `ROLLBACK_SUCCESS` | Devuelve Sisego a `PDT COTIZACIÓN` en Bandeja Cotización Individual y remueve fila. | `"Cotización rechazada: el registro retornó al estado PDT COTIZACIÓN con la observación registrada."` |

---

## 7. Desglose Operacional y Desacoplamiento (Base para Historias de Usuario INVEST)

### 7.1 Catálogo de Capacidades Operativas Nucleares

#### Capacidad 1: Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en `CONFIRMAR COTIZACIÓN` [`HU-FIJ-037`]
* **Propósito Operativo:** Permitir exclusivamente al Gestor TDP acceder a `CONFIRMAR COTIZACIÓN` (`/getBandejaValidCotizacion`), visualizar de forma automática los registros en `PDT CONFIRMACIÓN` sin pulsar `CONSULTAR`, aplicar los 3 filtros (`SUB PROYECTO` con `EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `EECC` y `JEFATURA`) mediante el botón `CONSULTAR`, y operar la grilla de 12 columnas con buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), Imprimir, Pantalla Completa y exportación `Excel (.xlsx)` / `CSV (.csv)`.

#### Capacidad 2: Auditoría Técnica en Modal `"DETALLE COTIZACIÓN"` (3 Secciones / 29 Campos) y Descarga de Evidencias `.zip` [`HU-FIJ-297`]
* **Propósito Operativo:** Permitir al Gestor TDP inspeccionar desde la columna `ACCIÓN` el modal de solo lectura `"DETALLE COTIZACIÓN"` estructurado en 3 secciones exactas (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO`, `DATOS FORMULARIO COTIZACIÓN`) con botón `"Cerrar"`, y descargar en un paquete `.zip` los 3 archivos adjuntos cargados por la EECC (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`).

#### Capacidad 3: Dictamen Transaccional de Confirmación (Envío a Web Smart) y Rechazo como Rollback a `PDT COTIZACIÓN` [`HU-FIJ-298`]
* **Propósito Operativo:** Permitir al Gestor TDP ejecutar desde la columna `ACCIÓN`: (a) la confirmación mediante el modal `"¿Está seguro de realizar esta acción?"` / `"Al aceptar se enviará la cotización a sisego web."` (`Aceptar` / `Cerrar`) transmitiendo a Web Smart y actualizando a `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` + `FECHA ENVIO COTIZACIÓN`), o (b) el rechazo mediante el modal `"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."` con campo obligatorio `Observación`, ejecutando rollback a `PDT COTIZACIÓN` en la Bandeja Cotización Individual.

### 7.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Validación y Confirmación de Cotizaciones Sisegos (CONFIRMAR COTIZACIÓN)

  Escenario: Carga inicial automática de registros PDT CONFIRMACIÓN y bloqueo SoD a EECC
    Dado que un Gestor de Integratel (TDP) con Permiso DB 187 accede a "CONFIRMAR COTIZACIÓN"
    Cuando finaliza la carga inicial de la pantalla sin presionar "CONSULTAR"
    Entonces el sistema despliega automáticamente la grilla de 12 columnas con los registros en estado "PDT CONFIRMACIÓN" paginados en "15 Registros" por defecto
    Y presenta en la columna "ACCIÓN" los 4 botones operativos (Ver Detalle, Descargar Documentos, Confirmar y Rechazar).

  Escenario: Inspección del modal DETALLE COTIZACIÓN (3 secciones) y descarga de adjuntos en ZIP
    Dado que el Gestor TDP visualiza la cotización "CL-441180" en la grilla
    Cuando hace clic en "Ver Detalle"
    Entonces se despliega el modal de solo lectura "DETALLE COTIZACIÓN" con las secciones "CENTRAL OTRO OPERADOR" (2 campos), "DATOS SISEGO" (10 campos) y "DATOS FORMULARIO COTIZACIÓN" (17 campos) y el botón "Cerrar"
    Cuando hace clic en "Descargar Documentos"
    Entonces el sistema descarga un archivo ".zip" conteniendo "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)".

  Escenario: Confirmación exitosa de cotización y envío hacia Web Smart
    Dado que el Gestor TDP hace clic en el botón "Confirmar / Aprobar" de la cotización "CL-441180"
    Cuando visualiza el modal "¿Está seguro de realizar esta acción?" con el texto "Al aceptar se enviará la cotización a sisego web." y pulsa "Aceptar"
    Entonces el backend remite la cotización a Web Smart
    Y actualiza el estado a "PDT APROBACIÓN", "BAND. CONFIRMACIÓN" a "Aprobado en Bandeja de Confirmación" y la "FECHA ENVIO COTIZACIÓN"
    Y muestra "MSG-FIJ-796" removiendo el registro de la cola de confirmación.

  Escenario: Rechazo con observación obligatoria y rollback al estado PDT COTIZACIÓN
    Dado que el Gestor TDP hace clic en el botón "Rechazar" de la cotización "CL-441180"
    Cuando visualiza el modal con el texto "Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."
    Y deja el campo "Observación" vacío y pulsa "Aceptar"
    Entonces el sistema bloquea el envío y muestra "MSG-FIJ-794"
    Cuando ingresa una observación sustentatoria y pulsa "Aceptar"
    Entonces el registro realiza rollback al estado "PDT COTIZACIÓN" y regresa a la "Bandeja Cotización Individual" con la observación visible para la EECC.
```

### 7.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-037`** | Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en `CONFIRMAR COTIZACIÓN` | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-037-input.md](../../../../../04_borradores/HU-FIJ-037/HU-FIJ-037-input.md) |
| **`HU-FIJ-297`** | Auditoría Técnica en Modal `DETALLE COTIZACIÓN` (3 Secciones / 29 Campos) y Descarga de Evidencias `.zip` | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-297-input.md](../../../../../04_borradores/HU-FIJ-297/HU-FIJ-297-input.md) |
| **`HU-FIJ-298`** | Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a `PDT COTIZACIÓN` | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-298-input.md](../../../../../04_borradores/HU-FIJ-298/HU-FIJ-298-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`. |
| `2.0.0` | 2026-12-17 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral basada en pruebas reales de producción: acceso exclusivo del Gestor TDP (7 perfiles SSOT del Permiso DB `187`, bloqueo `SOD-FIJ-001` a EECC), carga inicial predeterminada en `PDT CONFIRMACIÓN`, 3 filtros literales, grilla de 12 columnas con 4 botones en `ACCIÓN`, modal `DETALLE COTIZACIÓN` de 3 secciones (29 campos), descarga `.zip`, modal de confirmación hacia Web Smart (`sisego web`) y modal de rechazo como rollback a `PDT COTIZACIÓN` con `Observación` obligatoria. |
