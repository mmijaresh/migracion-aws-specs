---
flow_id: "FL-FIJ-RT-RECOTI"
name: "Flujo Oficial de Registro Cotización Red (REGISTRAR COTIZACIÓN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/reCoti"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
related_flows:
  - "cotizacion-validar_cotizacion_red.md"
  - "cotizacion-consulta_cotizacion_red.md"
child_flows:
  - "registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md"
  - "registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md"
  - "registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md"
  - "registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md"
  - "registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md"
child_stories:
  - "HU-FIJ-040"
  - "HU-FIJ-300"
  - "HU-FIJ-301"
  - "HU-FIJ-302"
  - "HU-FIJ-303"
rbac:
  authorized_profiles:
    - id: 104
      name: "DESPLIEGUE_APAGADOS_GESTOR"
      role: "Gestor de Integratel (TDP - Despliegue Apagados)"
    - id: 144
      name: "TERRITORIO_INGENIERIA_PIN_GESTOR"
      role: "Gestor de Integratel (TDP - Planta Interna)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor de Integratel (TDP - Territorio Ingeniería)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 124
      name: "TERRITORIO_PEX_GESTOR"
      role: "Gestor de Planta Externa (TDP)"
    - id: 150
      name: "TERRITORIO_PEX_CERTIFICADOR"
      role: "Certificador de Planta Externa (TDP)"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
      role: "Operaciones PEX / HFC (TDP)"
    - id: 115
      name: "OYM_NORORIENTE_GESTOR"
      role: "Gestor O&M Nororiente (TDP)"
    - id: 121
      name: "OYM_JEFE"
      role: "Jefatura O&M (TDP)"
    - id: 146
      name: "PLANACCESOS_TRANSPORTE_GESTOR"
      role: "Gestor Planificación y Accesos (TDP)"
    - id: 113
      name: "MAYORISTA_GESTOR"
      role: "Gestor Mayorista (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Auditoría (TDP)"
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC - Registro y Envío de Cotización)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-02"
  - "RN-COT-03"
  - "RN-COT-04"
  - "RN-COT-05"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "registro", "cotizacion_red"]
  child_stories:
    - "HU-FIJ-040"
    - "HU-FIJ-300"
    - "HU-FIJ-301"
    - "HU-FIJ-302"
    - "HU-FIJ-303"
legacy_trace:
  route: "/reCoti"
  controller: "C_registrar_cotizacion"
  method: "index"
  permission_db_id: 114
  permission_parent_id: 230
  permission_name: "Registro de Cotizacion RED"
  ajax_endpoints:
    - "/Cotizacion/buscar"
    - "/insertEviCoti"
    - "/sendToEC"
    - "/sendCoti"
    - "/Cotizacion/historico"
  tables_read: ["planobra", "cotizacion_red", "log_cotizacion_red"]
  views: ["v_registrar_cotizacion"]
last_updated: "2026-12-18"
---

# Registro Cotización Red — `REGISTRAR COTIZACIÓN` (`/reCoti`)

> **Identificador del Flujo:** `FL-FIJ-RT-RECOTI`  
> **Título Literal en Pantalla:** `REGISTRAR COTIZACIÓN`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso Oficial RBAC:** `ID 114` — **Registro de Cotizacion RED** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial:** `/reCoti` *(Arquitectura de Vista Dual: misma URL con comportamiento dinámico TDP vs. EECC)*  
> **Flujos Relacionados del Ciclo:** [cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md) (*Validar Cotización Red* — `/valCoti`) | [cotizacion-consulta_cotizacion_red.md](cotizacion-consulta_cotizacion_red.md) (*Consulta Cotización Red* — `/bandejaCotizacionRed`)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-040`, `HU-FIJ-300`, `HU-FIJ-301`, `HU-FIJ-302`, `HU-FIJ-303`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), `RN-COT-01`, `RN-COT-02`, `RN-COT-03`, `RN-COT-04`, `RN-COT-05`  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales con mejoras obligatorias TO-BE)

---

## 1. Actores, Arquitectura de Vista Dual y Gobernanza RBAC

### 1.1 Actores, Objetivo y Particularidad Arquitectónica (Misma URL / Dos Vistas)

El módulo **`REGISTRAR COTIZACIÓN`** (`/reCoti`) permite al **Gestor de Integratel (TDP)** cotizar directamente un ItemPlan recién registrado o derivarlo a la **Empresa Colaboradora (EECC)** para su cotización, y permite a la **EECC** registrar la cotización (por monto manual en AS-IS o obligatoriamente por partidas en TO-BE, más la carga del archivo de evidencia) y enviarla formalmente para validación del Gestor TDP.

* **Roles con Acceso Dual:**
  1. **Gestor de Integratel (TDP):** Visualiza los ItemPlan recién registrados en `Pre Registro`, pudiendo cotizarlos directamente o derivar su custodia a la EECC mediante el botón `Enviar a EECC`. Una vez derivada a la contrata, supervisa la carga de montos y evidencias hasta que la EECC la remita a validación.
  2. **Empresa Colaboradora (EECC):** Cualquier empresa colaboradora distinta a TDP (`eeccSession`). Visualiza únicamente los ItemPlan de su propia contrata que ya fueron derivados a EECC, registra la cotización (montos/partidas + archivo de evidencia) y ejecuta el envío formal hacia la bandeja de validación del Gestor TDP.
* **Particularidad de Arquitectura (Misma URL `/reCoti` / Dos Vistas Dinámicas):**
  * Ambos roles ingresan al **mismo módulo y misma URL (`/reCoti`)** y visualizan exactamente las **mismas 16 columnas** en la grilla principal.
  * Sin embargo, la **visibilidad de registros** y los **controles interactivos** de las columnas `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` cambian dinámicamente según el perfil autenticado (TDP vs. EECC) y la etapa en que se encuentre el ItemPlan (ver Sección 5).
* **Relación con Otros Módulos del Ciclo:**
  * **Módulo Destino — Validar Cotización Red ([cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md), `/valCoti`):** Destino al que viaja automáticamente el ItemPlan cuando la EECC envía formalmente la cotización para revisión. La validación (aprobación, devolución o rechazo) **no se ejecuta desde `REGISTRAR COTIZACIÓN`**.
  * **Módulo de Trazabilidad — Consulta Cotización Red ([cotizacion-consulta_cotizacion_red.md](cotizacion-consulta_cotizacion_red.md), `/bandejaCotizacionRed`):** Consola de seguimiento que debe reflejar con exactitud el **usuario EECC** y la **fecha** en que se ejecutó el envío formal de la cotización desde este módulo.

### 1.2 Descomposición en Subflujos Especializados (INVEST)

| N° Subproceso / Modalidad | Endpoint Legacy | Documento Atómico Detallado | Historia Hija |
| :---: | :--- | :--- | :---: |
| **Subproceso 1: Búsqueda y Grilla (16 Columnas)** | `/Cotizacion/buscar` | [subflujo_01_consulta_grilla_cotizaciones_red.md](registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md) | `HU-FIJ-040` |
| **Subproceso 2: Registro de Cotización y Evidencias** | `/insertEviCoti` | [subflujo_02_imputacion_costos_carga_evidencias.md](registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md) | `HU-FIJ-300` |
| **Subproceso 3: Derivación a EECC (Solo TDP)** | `/sendToEC` | [subflujo_03_derivacion_custodia_contrata.md](registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md) | `HU-FIJ-301` |
| **Subproceso 4: Envío Formal a Validación TDP** | `/sendCoti` | [subflujo_04_despacho_bandeja_validacion.md](registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md) | `HU-FIJ-302` |
| **Subproceso 5: Auditoría en `"Historial de acciones"`** | `/Cotizacion/historico` | [subflujo_05_auditoria_historial_modal.md](registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md) | `HU-FIJ-303` |

### 1.3 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a `/reCoti` exige el **Permiso DB `114` (`Registro de Cotizacion RED`, Padre `230`)**, asignado a **15 perfiles activos** (14 perfiles TDP + 1 perfil EECC):

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Vista Dinámica | Scope JWT Target | Atribuciones Operativas |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:registro_cotizacion_red:write` | Consulta, cotización directa, derivación `Enviar a EECC`, revisión de evidencias e historial. |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Consulta, cotización directa, derivación a EECC e inspección de historial. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Derivación territorial a EECC, cotización directa y monitoreo `CON EVIDENCIA`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte operativo, derivación a EECC y revisión de historial de movimientos. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión de cartera en `Pre Registro`, derivación y control presupuestal. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión de obras PEX, derivación a contrata y seguimiento de carga de evidencias. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Verificación de importes cotizados, revisión de adjuntos e historial. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión de cotizaciones PEX/HFC, derivación a EECC y monitoreo. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Registro y derivación a EECC de cotizaciones en jurisdicción O&M Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión O&M, derivación a EECC y exportación de reportes. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:registro_cotizacion_red:write` | Cotización directa o derivación a EECC en obras de planificación y transporte. |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión y derivación de cotizaciones de red para proyectos mayoristas. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte transversal de flujo, derivación y auditoría de cotizaciones. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría integral y soporte técnico del módulo `/reCoti`. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_registro_cotizacion_red:write` | Consulta acotada a su contrata (`eeccSession`), registro de cotización/partidas + carga de evidencia y envío formal a `Validar Cotización Red`. Sin botón `ENVIAR EECC`. |

### 1.4 Matriz de Gobernanza RACI

| Actividad en `REGISTRAR COTIZACIÓN` | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Módulos Consumidores (Validar / Consulta Cotización Red) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Búsqueda multicriterio (4 filtros) y exportación** | **A / R** | **R** (Solo su EECC derivada) | **R** (Aplica vista dual) | I |
| **2. Derivación a contrata (`Enviar a EECC`)** | **A / R** (Exclusivo TDP) | I (Recibe en su grilla) | **R** (Bloquea TDP y registra `ENVIO A EECC`) | I |
| **3. Registro de cotización (partidas/montos + evidencia)** | **R** (Solo antes de derivar) | **A / R** (Tras derivación) | **R** (Valida archivo, guarda y registra `COTIZADO` TO-BE) | I |
| **4. Envío formal a validación TDP (columna `ENVIAR`)** | I (Recibe en `/valCoti`) | **A / R** | **R** (Transiciona, registra `ENVIO DE COTIZACION` y propaga usuario/fecha) | **I** (Ingresa a `/valCoti` y actualiza `/bandejaCotizacionRed`) |
| **5. Inspección de modal `"Historial de acciones"`** | **R** | **R** | **R** (Despliega bitácora 4 columnas) | I |

---

## 2. Filtros Superiores y Estructura de la Grilla Principal (`REGISTRAR COTIZACIÓN`)

### 2.1 Filtros Superiores de Búsqueda (4 Filtros Literales + Botón `"BUSCAR"`)

| N° | Nombre Literal del Filtro | Tipo de Control UI | Placeholder / Opciones Exactas | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ItemPlan`** | Campo de texto libre | Placeholder: `ItemPlan` | Búsqueda directa por código identificador de ItemPlan. |
| **2** | **`EECC`** | Menú desplegable con buscador interno (`select2`) | Placeholder: `Seleccionar EECC` | Lista las Empresas Colaboradoras de Planta Fija. En vista EECC queda acotado a la empresa en sesión. |
| **3** | **`Proyecto`** | Menú desplegable (`select`) | Placeholder: `Seleccionar Proyecto` | Filtra por proyecto macro y acota el selector de subproyectos. |
| **4** | **`SubProyecto`** | Menú desplegable (`select`) | Placeholder: `Seleccionar SubProyecto` | Filtra por subproyecto técnico asociado al proyecto seleccionado. |
| **-** | **`BUSCAR`** | Botón de acción principal (ícono de lupa) | Disparador de búsqueda | Ejecuta la consulta aplicando los filtros seleccionados y refresca la grilla principal. |

### 2.2 Controles Utilitarios y Pie de Tabla

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real sobre las columnas visibles de la tabla.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**.
* **Botones Utilitarios de Cabecera:**
  * **Imprimir:** Abre la vista de impresión / imprimir pantalla de la grilla.
  * **Pantalla Completa (Full Screen):** Expande la tabla para visualización ampliada.
  * **Exportación / Descarga:** Descarga el reporte de la grilla en formatos **`Excel (.xlsx)`** y **`CSV (.csv)`**.
* **Pie de Tabla:** Muestra el contador de registros filtrados/totales y los controles de paginación numérica.

### 2.3 Columnas Exactas de la Tabla Principal (16 Columnas — Vista Dual TDP y EECC)

| N° | Cabecera Literal Exacta | Tipo / Ejemplo Real | Comportamiento Funcional y Dinámica por Rol |
| :---: | :--- | :--- | :--- |
| **1** | **`ENVIAR`** | Columna dinámica por rol y etapa | **Vista TDP:** Inicia vacía y pasa a mostrar texto literal **`EECC`** tras derivar el ItemPlan. **Vista EECC:** Inicia vacía; tras guardar la cotización (`CON EVIDENCIA`) habilita el botón de envío al Gestor TDP para validación; tras enviar muestra el acceso al archivo adjunto. |
| **2** | **`ACCIÓN`** | Botón de lápiz o texto `EECC` | Abre el modal de registro de cotización (`Itemplan: [CÓDIGO_ITEMPLAN]`). **Vista TDP:** Disponible antes de derivar; cambia a texto literal **`EECC`** (desaparece el lápiz) tras derivar a la contrata. **Vista EECC:** Disponible en etapas 2 y 3; desaparece tras enviar la cotización a validación. |
| **3** | **`ITEMPLAN`** | Alfanumérico (`26-1384871482`, `26-4918683939`, `26-6127361412`) | Código identificador único de la obra en PlanObra. |
| **4** | **`MONTO MO`** | Moneda / Decimal | Importe cotizado de Mano de Obra (`0.00` inicial). |
| **5** | **`MONTO MAT`** | Moneda / Decimal | Importe cotizado de Materiales (`0.00` inicial). |
| **6** | **`TOTAL`** | Moneda / Decimal | Sumatoria total cotizada (`MONTO MO` + `MONTO MAT`). |
| **7** | **`PROYECTO`** | Texto (`ORDINARIO LIMA`, `EMERGENCIA MANT - RPCP`) | Proyecto macro asociado al ItemPlan. |
| **8** | **`SUB PROYECTO`** | Texto | Subproyecto técnico asociado. |
| **9** | **`EECC`** | Texto (`DOMINION`, `TECHTRONIC`, `LARI`) | Razón social de la Empresa Colaboradora asignada. |
| **10** | **`JEFATURA`** | Texto (`LIMA`, `ICA`, `HUANCAYO`, `CHICLAYO`, `TRUJILLO`) | Jefatura territorial asignada. |
| **11** | **`REGION`** | Texto (`LIMA`, `SUR`, `NOR CENTRO`, `NORTE`) | Región territorial asignada. |
| **12** | **`ESTADO PLAN`** | Estado (`Pre Registro`) | Estado operativo vigente del ItemPlan. |
| **13** | **`FECHA CREACIÓN`** | Fecha (`21st August 2026`, `17th December 2026`) | Fecha de creación del registro de obra/cotización. |
| **14** | **`SITUACIÓN`** | Estado con indicador documental | Valores observados: **`SIN EVIDENCIA`**, **`CON EVIDENCIA`** (incluye ícono de documento para visualizar el archivo cargado), **`PENDIENTE DE APROBACIÓN`** (al enviarlo la EECC a validación) y **`APROBADO`**. |
| **15** | **`HISTORIAL`** | Botón de ojo | Abre el modal de solo lectura **`Historial de acciones`** (disponible en todas las etapas para ambos roles). |
| **16** | **`ENVIAR EECC`** | Botón con tooltip `"Enviar a EECC"` | **Exclusivo del Gestor TDP** mientras el registro no haya sido derivado a la contrata. Desaparece de la fila una vez ejecutada la derivación. No se habilita para usuarios EECC. |

---

## 3. Modales y Acciones Operativas (4 Modales Literales)

### 3.1 Modal A — Registro / Carga de Cotización (Botón de Lápiz en `ACCIÓN`)

* **Encabezado Literal:** **`Itemplan: [CÓDIGO_ITEMPLAN]`** (con control de cierre **`X`**).
* **Campos Económicos:**
  * **`MONTO MO`:** Campo numérico (editable en flujo manual AS-IS o **bloqueado** iniciando en `0.00` cuando el subproyecto cotiza por partidas; en TO-BE será **obligatoriamente por partidas** para todos los subproyectos, ver Sección 5).
  * **`MONTO MAT`:** Campo numérico (misma regla de bloqueo y carga automática desde partidas del ItemPlan).
* **Zona de Carga de Evidencia / Archivo de Cotización (Dropzone):**
  * Texto principal literal: **`Drop files here to upload`**
  * Nota interna literal: **`** Por favor, asegúrese que el nombre del archivo no contenga caracteres especiales.`**
  * Restricción general al pie de la vista: **`Tamaño Máximo por un archivo 40 MB`**.
* **Control de Guardado:** Botón **`Guardar`**.

### 3.2 Modal B — Confirmación de Derivación a EECC y Éxito (Columna `ENVIAR EECC` — Solo TDP)

* **Paso 1 — Diálogo de Confirmación:**
  * **Título literal:** **`Esta seguro de enviar la Cotizacion a la contrata?`**
  * **Subtítulo literal:** **`Recuerde que luego tendra que esperar que la contrata cargue la informacion!`**
  * **Controles:** Botón de confirmación **`Si, enviar!`** y botón de cancelación **`Cancel`**.
* **Paso 2 — Modal de Éxito Posterior (ícono de verificación):**
  * **Título literal:** **`Operación Exitosa`**
  * **Mensaje AS-IS:** **`Se actualizo correctamente!`**
  * **Control:** Botón **`OK`**.
  * **Estandarización Obligatoria TO-BE:** Incorporar explícitamente el código del `ITEMPLAN` afectado dentro del mensaje de confirmación final (ej. `"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`), manteniendo uniformidad con el resto de módulos de HubLean.

### 3.3 Modal C — Confirmación de Envío a Validación TDP (Columna `ENVIAR` — Solo EECC)

* **Condición de Habilitación:** Se activa únicamente después de que la EECC registra la cotización (montos/partidas) y carga su archivo de evidencia (`SITUACIÓN = CON EVIDENCIA`).
* **Acción y Efecto:** Al pulsar el botón de envío y confirmar (**`Sí, enviar`**), el sistema remite formalmente la cotización al Gestor de Integratel (TDP) hacia el módulo **`Validar Cotización Red`** (`/valCoti`), registrando el evento `ENVIO DE COTIZACION` en el historial y propagando el usuario EECC y la fecha de envío a **`Consulta Cotización Red`**.

### 3.4 Modal D — `"Historial de acciones"` (Botón de Ojo en `HISTORIAL` — 4 Columnas Exactas)

* **Estructura Homologada:** Comparte estructura con el modal de historial de **`Consulta Cotización Red`**.
* **Título Literal:** **`Historial de acciones`** (con control de cierre **`X`**).
* **Columnas Exactas (4 Columnas):**

| N° | Columna Exacta del Modal | Formato / Tipo | Descripción y Ejemplos Reales |
| :---: | :--- | :--- | :--- |
| **1** | **`FECHA`** | Fecha y hora (`dd/mm/aaaa hh:mm:ss AM/PM`) | Marca temporal exacta del evento registrado. |
| **2** | **`USUARIO`** | Texto (Nombre completo) | Nombre completo del actor (Gestor TDP o usuario de la EECC) que ejecutó el movimiento. |
| **3** | **`ACCIÓN`** | Catálogo de eventos | Tipo de movimiento: `ENVIO A EECC`, `ACTUALIZACIÓN DE MONTO`, `COTIZADO` *(nuevo evento TO-BE al guardar)*, `ENVIO DE COTIZACION`. |
| **4** | **`COMENTARIO`** | Texto descriptivo | Detalle del evento: `"Se cambio de cotizacion a EECC"`, `"Actualizacion de monto MO/MAT y duracion"`, `"Se envio la cotizacion para revision"`. |

---

## 4. Flujo Paso a Paso en 4 Etapas y Matriz de Visibilidad por Rol (TDP vs. EECC)

La evolución completa de un ItemPlan en `REGISTRAR COTIZACIÓN` sobre la misma URL (`/reCoti`) atraviesa **4 etapas exactas**:

| Etapa del Ciclo | Visibilidad y Controles en **Vista TDP** | Visibilidad y Controles en **Vista EECC** | Estado `SITUACIÓN` y Movimiento en `"Historial de acciones"` |
| :--- | :--- | :--- | :--- |
| **Etapa 1: ItemPlan recién registrado** (`Pre Registro`, aún no derivado) | Visible en grilla. `ENVIAR` vacía; `ACCIÓN` con botón de lápiz (TDP puede cotizar directamente); `ENVIAR EECC` con botón `"Enviar a EECC"`. | **No aparece** listado en la bandeja de la EECC. | `SITUACIÓN`: **`SIN EVIDENCIA`**. Sin movimiento de derivación aún. |
| **Etapa 2: Derivado a EECC** (TDP ejecuta `Enviar a EECC` → `Si, enviar!`) | Visible en grilla. `ENVIAR` y `ACCIÓN` muestran texto **`EECC`** (desaparece el lápiz); desaparece el botón en `ENVIAR EECC`. | **Aparece** en la bandeja de su contrata con `ENVIAR` vacía, `ACCIÓN` con botón de lápiz habilitado, `HISTORIAL` disponible y sin `ENVIAR EECC`. | `SITUACIÓN`: **`SIN EVIDENCIA`**. Historial registra **`ENVIO A EECC`** (`"Se cambio de cotizacion a EECC"`). |
| **Etapa 3: Cotizado por EECC** (EECC registra partidas/montos, adjunta archivo y pulsa `Guardar`) | Visualiza `MONTO MO`, `MONTO MAT`, `TOTAL` y `SITUACIÓN = CON EVIDENCIA` (puede abrir el archivo adjunto), pero **no puede validar** desde este módulo. | Muestra montos calculados (`MONTO MO`, `MONTO MAT`, `TOTAL`), `SITUACIÓN = CON EVIDENCIA` (con ícono de documento) y **habilita el botón en `ENVIAR`** para remitir al Gestor TDP. | `SITUACIÓN`: **`CON EVIDENCIA`**. **Brecha AS-IS:** no registraba evento. **Regla TO-BE:** registrar evento **`COTIZADO`** en `Historial de acciones`. |
| **Etapa 4: Enviado a Validación TDP** (EECC pulsa botón en `ENVIAR` → `Sí, enviar`) | **Desaparece de la grilla** de `REGISTRAR COTIZACIÓN` porque viaja automáticamente a **`Validar Cotización Red`** (`/valCoti`) para aprobación, devolución o rechazo. | Permanece consultable: desaparece el lápiz en `ACCIÓN`, la columna `ENVIAR` muestra el archivo adjunto y `SITUACIÓN` cambia a **`PENDIENTE DE APROBACIÓN`**. | `SITUACIÓN`: **`PENDIENTE DE APROBACIÓN`**. Historial registra **`ENVIO DE COTIZACION`** (`"Se envio la cotizacion para revision"`). Propagación TO-BE de usuario EECC y fecha a `Consulta Cotización Red`. |

---

## 5. Brechas AS-IS y Mejoras Obligatorias del Modelo Objetivo (TO-BE)

### 5.1 Modalidades de Cotización: Eliminación de Digitación Manual (Cotización Obligatoria por Partidas TO-BE)

> [!IMPORTANT]
> **Regla Estratégica TO-BE (100% Cotización por Partidas):**  
> En el modelo objetivo (**TO-BE**), **todos los subproyectos deberán cotizarse obligatoriamente mediante partidas**, eliminándose definitivamente la digitación manual directa de importes en `MONTO MO` y `MONTO MAT`.

| Escenario | Comportamiento Actual (AS-IS) | Comportamiento Objetivo Obligatorio (TO-BE) |
| :--- | :--- | :--- |
| **Subproyectos Planta Externa (Defecto AS-IS)** | Nacen permitiendo digitar manualmente `MONTO MO` y `MONTO MAT` en el modal y adjuntar evidencia. | **Eliminado.** Ningún subproyecto permitirá digitación manual libre de importes MO/MAT. |
| **Subproyectos Adecuados por Partidas** | `MONTO MO` y `MONTO MAT` aparecen **bloqueados** iniciando en `0.00` (ej. `26-6127361412`). La EECC registra primero las **partidas directamente dentro del ItemPlan** y el sistema jala automáticamente los importes hacia las casillas bloqueadas del modal. | **Estándar universal obligatorio** para el 100% de subproyectos: el modal lee de forma solo lectura los importes consolidados desde las partidas del ItemPlan y exige la carga del archivo de evidencia (máx. `40 MB`, nombre sin caracteres especiales). |

### 5.2 Brecha de Registro en Historial al Guardar Cotización (Etapa 3)

| Dimensión | Brecha Confirmada (AS-IS) | Corrección Obligatoria (TO-BE) |
| :--- | :--- | :--- |
| **Registro al pulsar `Guardar` (Etapa 3)** | Cuando la EECC guarda los montos y el archivo de evidencia (`CON EVIDENCIA`), el modal `"Historial de acciones"` no registra ningún movimiento nuevo. | Al guardar la cotización, el sistema **debe insertar obligatoriamente un evento** en `"Historial de acciones"` reflejando la acción y el usuario actuante (ej. `ACCIÓN: COTIZADO` con su fecha/hora y comentario descriptivo). |

### 5.3 Trazabilidad Exacta hacia `"Consulta Cotización Red"` y Mensaje de Éxito Estándar

* **Propagación de Autoría hacia `Consulta Cotización Red` (`/bandejaCotizacionRed`):** La **fecha** y el **usuario EECC** registrados en `"Historial de acciones"` al ejecutarse el envío formal a validación en Etapa 4 (`ENVIO DE COTIZACION`) deben ser propagados y exhibidos exactamente en las columnas **`USUARIO COTIZACION`** y **`FECHA COTIZACION`** de **`Consulta Cotización Red`**, garantizando coherencia total tras eventuales reenvíos luego de devoluciones.
* **Estandarización de Mensaje de Confirmación (`Operación Exitosa`):** Incluir explícitamente el código del `ITEMPLAN` actualizado en la confirmación de derivación a EECC y de envío a validación.

---

## 6. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Diagrama de Flujo Operativo de Vista Dual y Ciclo de 4 Etapas

```mermaid
flowchart TD
    subgraph S1 ["1. Ingreso a /reCoti (Misma URL / Vista Dual TDP vs. EECC)"]
        Start(["🟢 Inicio: Usuario accede a REGISTRAR COTIZACIÓN (/reCoti)"]) --> Auth{"¿Sesión activa y Permiso DB 114?"}
        Auth -- "No" --> Deny["🔴 Bloqueo de Acceso: MSG-FIJ-002"]
        Auth -- "Sí" --> Filters["Aplicar hasta 4 filtros: ItemPlan, EECC, Proyecto, SubProyecto -> pulsar BUSCAR"]
        Filters --> Role{"¿Perfil autenticado es Gestor TDP o EECC?"}
    end

    subgraph S2 ["2. Vista Gestor TDP (Etapa 1 y Etapa 2)"]
        Role -- "Gestor TDP" --> GridTDP["Etapa 1: Grilla 16 columnas (Pre Registro / SIN EVIDENCIA | ACCIÓN: lápiz | ENVIAR EECC: botón)"]
        GridTDP --> ActTDP{"¿Decisión del Gestor TDP?"}
        ActTDP -- "Cotizar directamente" --> ModalCoti
        ActTDP -- "Derivar a EECC (Enviar a EECC)" --> ConfDer{"Modal: Esta seguro de enviar la Cotizacion a la contrata? (Si, enviar! / Cancel)"}
        ConfDer -- "Cancel" --> GridTDP
        ConfDer -- "Si, enviar!" --> PostDer["Etapa 2 TDP: ENVIAR y ACCIÓN muestran EECC; desaparece ENVIAR EECC; log ENVIO A EECC; Modal Operación Exitosa (con ItemPlan TO-BE)"]
    end

    subgraph S3 ["3. Vista EECC (Etapa 2, Etapa 3 y Etapa 4)"]
        Role -- "Empresa Colaboradora (EECC)" --> GridEECC["Etapa 2 EECC: Aparece ItemPlan derivado (ENVIAR vacío | ACCIÓN: lápiz | sin ENVIAR EECC)"]
        PostDer -. "Habilita registro en bandeja EECC" .-> GridEECC
        GridEECC --> ModalCoti["Abrir modal Itemplan: [CÓDIGO] -> Partidas jaladas a MONTO MO/MAT (TO-BE) + Dropzone (máx. 40 MB, sin caracteres especiales) -> Guardar"]
        ModalCoti --> Etapa3["Etapa 3: SITUACIÓN = CON EVIDENCIA + evento COTIZADO en Historial (TO-BE) + se habilita botón en ENVIAR"]
        Etapa3 --> SendVal{"¿EECC confirma envío a validación (Sí, enviar)?"}
        SendVal -- "No" --> GridEECC
        SendVal -- "Sí, enviar" --> Etapa4["Etapa 4: SITUACIÓN = PENDIENTE DE APROBACIÓN (EECC) | desaparece de /reCoti para TDP | log ENVIO DE COTIZACION"]
        Etapa4 --> NextMod(["🔴 Fin: Viaja a Validar Cotización Red (/valCoti) y propaga USUARIO/FECHA COTIZACION a Consulta"])
    end
```

### 6.2 Diagrama de Secuencia E2E (Derivación TDP, Cotización por Partidas EECC y Despacho a `/valCoti`)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP)
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Consola REGISTRAR COTIZACIÓN (/reCoti)
    participant Core as HubLean Core Backend
    participant DB as Repositorio Transaccional y Bitácora
    participant Storage as Repositorio Documental (S3)

    Note over TDP,DB: Etapa 1 -> Etapa 2: Derivación a EECC (Exclusivo TDP)
    TDP->>UI: Busca ItemPlan en Pre Registro y pulsa Enviar a EECC
    UI->>TDP: Muestra modal "Esta seguro de enviar la Cotizacion a la contrata?"
    TDP->>UI: Confirma "Si, enviar!"
    UI->>Core: POST /sendToEC (Permiso DB 114 - TDP)
    Core->>DB: Asigna custodia EECC y registra log ENVIO A EECC ("Se cambio de cotizacion a EECC")
    Core-->>UI: Muestra "Operación Exitosa" (con ItemPlan TO-BE) y fija texto EECC en ENVIAR / ACCIÓN para TDP

    Note over EECC,Storage: Etapa 2 -> Etapa 3: Registro de Cotización por Partidas y Evidencia (EECC)
    EECC->>UI: Ingresa a /reCoti (misma URL) y abre modal "Itemplan: [CÓDIGO]"
    UI->>Core: GET montos MO/MAT calculados desde partidas del ItemPlan (obligatorio TO-BE)
    Core-->>UI: Carga MONTO MO y MONTO MAT bloqueados
    EECC->>UI: Carga archivo en Dropzone (<= 40 MB, nombre sin caracteres especiales) y pulsa Guardar
    UI->>Core: POST /insertEviCoti (validador regex nombre y tamaño)
    Core->>Storage: Persiste archivo de evidencia
    Core->>DB: Actualiza montos, SITUACIÓN = CON EVIDENCIA y registra evento COTIZADO en historial (TO-BE)
    Core-->>UI: Muestra CON EVIDENCIA (con documento) y habilita botón en columna ENVIAR

    Note over EECC,DB: Etapa 3 -> Etapa 4: Envío Formal a Validación TDP
    EECC->>UI: Pulsa botón en columna ENVIAR y confirma "Sí, enviar"
    UI->>Core: POST /sendCoti
    Core->>DB: Transiciona a PENDIENTE DE APROBACIÓN, registra ENVIO DE COTIZACION y propaga USUARIO/FECHA COTIZACION (EECC)
    Core-->>UI: Desaparece lápiz en EECC (muestra archivo en ENVIAR); retira fila de vista TDP hacia /valCoti
```

---

## 7. Reglas de Negocio Vinculadas y Matriz de Mensajes (SSOT)

### 7.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control RBAC y Vista Dual `/reCoti`):** Exige Permiso DB `114` (Padre `230`). La misma URL adapta dinámicamente filas visibles y controles (`ENVIAR`, `ACCIÓN`, `ENVIAR EECC`) según perfil TDP o EECC (`eeccSession`).
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Auditoría Completa en `"Historial de acciones"`):** Registra `ENVIO A EECC`, `ACTUALIZACIÓN DE MONTO`, `COTIZADO` (obligatorio TO-BE al guardar en Etapa 3) y `ENVIO DE COTIZACION` en la bitácora de 4 columnas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`).
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Precondición `Pre Registro` y Secuencia de Etapas):** Solo se cotizan obras en `ESTADO PLAN = Pre Registro`. La EECC no visualiza el ItemPlan hasta que el Gestor TDP ejecuta la derivación (`Enviar a EECC`).
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Segregación de Validación):** La validación (aprobación, devolución o rechazo) nunca se ejecuta desde `REGISTRAR COTIZACIÓN`, sino exclusivamente desde `Validar Cotización Red` (`/valCoti`).
* **`RN-COT-01` (Inicialización de Cotización):** Todo ItemPlan recién registrado inicia con `MONTO MO = 0.00`, `MONTO MAT = 0.00`, `TOTAL = 0.00` y `SITUACIÓN = SIN EVIDENCIA`.
* **`RN-COT-02` (Exclusividad y Bloqueo tras Derivación a EECC):** El botón `ENVIAR EECC` es exclusivo de TDP; tras confirmar `Si, enviar!`, desaparece el botón, TDP visualiza `EECC` en `ENVIAR` y `ACCIÓN` (sin lápiz) y la custodia pasa a la EECC.
* **`RN-COT-03` (Cotización Obligatoria por Partidas TO-BE):** En TO-BE se elimina la digitación manual de `MONTO MO` y `MONTO MAT`; todos los subproyectos deben registrar partidas en el ItemPlan para que el modal jale automáticamente los importes en campos bloqueados.
* **`RN-COT-04` (Sanitización y Tamaño de Archivo Dropzone):** El archivo cargado en `Drop files here to upload` no debe contener caracteres especiales en su nombre (`^[a-zA-Z0-9._-]+$`) ni exceder **`40 MB`**.
* **`RN-COT-05` (Envío Formal a `/valCoti` y Propagación de Autoría a `/bandejaCotizacionRed`):** El botón en `ENVIAR` (EECC) se habilita únicamente en `CON EVIDENCIA` con montos válidos (`TOTAL > 0.00`). Al confirmar el envío, el registro pasa a `PENDIENTE DE APROBACIÓN` (EECC), sale de la grilla de TDP hacia `/valCoti`, y propaga el **usuario EECC** y la **fecha de envío** a `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red`.

### 7.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad de sesión activa | `MSG-FIJ-001` | Sesión expirada | Redirige a la pantalla de autenticación. | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| Perfil sin Permiso DB `114` o intento cruzado | `MSG-FIJ-002` | Acceso denegado (`403`) | Bloquea vista o acción no autorizada. | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| Nombre de archivo con caracteres especiales | `MSG-FIJ-087` | Falla validación de nombre en Dropzone | Rechaza la carga antes de persistir el archivo. | `"Por favor, asegúrese que el nombre del archivo no contenga caracteres especiales."` |
| Archivo excede tamaño máximo permitido | `MSG-FIJ-088` | Tamaño de archivo > `40 MB` | Bloquea la subida en Dropzone informando límite. | `"El archivo supera el tamaño máximo permitido de 40 MB."` |
| Confirmación de derivación a EECC (TDP) | `MSG-FIJ-094` | Clic en `Enviar a EECC` | Despliega diálogo modal con botones `Si, enviar!` y `Cancel`. | `"Esta seguro de enviar la Cotizacion a la contrata? Recuerde que luego tendra que esperar que la contrata cargue la informacion!"` |
| Éxito al derivar a EECC (con estandarización TO-BE) | `MSG-FIJ-095` | Derivación persistida en BD | Muestra modal `Operación Exitosa` con botón `OK` (TO-BE incluye código `ITEMPLAN`). | `"Se actualizo correctamente!"` *(TO-BE: `"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`)* |
| Intento de envío a validación sin evidencia o montos | `MSG-FIJ-096` | `SITUACIÓN != CON EVIDENCIA` o `TOTAL <= 0` | Mantiene botón deshabilitado / bloquea envío. | `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."` |
| Error interno en guardado, derivación o envío | `MSG-FIJ-097` | Excepción transaccional en backend | Revierte operación manteniendo estado previo. | `"Error Interno"` |
| Despacho exitoso a Validación TDP | `MSG-FIJ-098` | EECC confirma envío en columna `ENVIAR` | Transiciona a `PENDIENTE DE APROBACIÓN`, retira fila de TDP hacia `/valCoti` y actualiza historial. | `"La cotización fue enviada exitosamente a la bandeja de validación de Integratel."` |

---

## 8. Desglose Operacional INVEST, Criterios Gherkin BDD y Control de Cambios

### 8.1 Catálogo de Capacidades Operativas Nucleares (`HU-FIJ-040`, `HU-FIJ-300` a `HU-FIJ-303`)

* **Capacidad 1 — Consulta de Vista Dual (4 Filtros + Grilla de 16 Columnas + Exportación) [`HU-FIJ-040`]:** Acceso dual en `/reCoti` para Gestor TDP y EECC con los 4 filtros literales (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`, botón `BUSCAR`), grilla de 16 columnas con visibilidad dinámica por rol/etapa, buscador `"Buscar registros..."`, paginador (`15`, `30`, `45`, `Todo`), Imprimir, Pantalla Completa y exportación `Excel`/`CSV`.
* **Capacidad 2 — Registro de Cotización Obligatoria por Partidas (TO-BE) y Carga Dropzone [`HU-FIJ-300`]:** Modal `Itemplan: [CÓDIGO_ITEMPLAN]` leyendo `MONTO MO` y `MONTO MAT` bloqueados desde partidas del ItemPlan (eliminando digitación manual en TO-BE), carga Dropzone (`<= 40 MB`, sin caracteres especiales), guardado hacia `CON EVIDENCIA` y registro obligatorio del evento `COTIZADO` en historial.
* **Capacidad 3 — Derivación Manual de Custodia a EECC (Exclusivo TDP) [`HU-FIJ-301`]:** Botón `Enviar a EECC`, diálogo de confirmación (`Si, enviar!` / `Cancel`), modal `Operación Exitosa` (incluyendo código `ITEMPLAN` en TO-BE), cambio de `ENVIAR`/`ACCIÓN` a `EECC` para TDP, habilitación en vista EECC y asiento `ENVIO A EECC` en historial.
* **Capacidad 4 — Envío Formal a `Validar Cotización Red` y Propagación de Autoría [`HU-FIJ-302`]:** Botón de envío en `ENVIAR` (habilitado solo en `CON EVIDENCIA`), confirmación `Sí, enviar`, transición a `PENDIENTE DE APROBACIÓN` (EECC), retiro automático de la vista TDP hacia `/valCoti` y propagación exacta de usuario EECC y fecha a `Consulta Cotización Red`.
* **Capacidad 5 — Auditoría Cronológica en Modal `"Historial de acciones"` [`HU-FIJ-303`]:** Botón de ojo en `HISTORIAL` desplegando las 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) incluyendo `ENVIO A EECC`, `COTIZADO` (TO-BE) y `ENVIO DE COTIZACION`.

### 8.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Registro y Derivación en REGISTRAR COTIZACIÓN (/reCoti)

  Escenario: Derivación de ItemPlan por Gestor TDP a la EECC (Etapa 1 -> Etapa 2)
    Dado que un Gestor TDP con Permiso DB 114 visualiza el ItemPlan "26-1384871482" en "Pre Registro" y "SIN EVIDENCIA" en "/reCoti"
    Y dicho ItemPlan aún no es visible en la bandeja de la EECC
    Cuando el Gestor TDP acciona "Enviar a EECC" y confirma "Si, enviar!" en el modal de advertencia
    Entonces se muestra "Operación Exitosa" indicando el código "26-1384871482" (TO-BE)
    Y en la vista TDP las columnas "ENVIAR" y "ACCIÓN" pasan a mostrar "EECC" y desaparece "ENVIAR EECC"
    Y el ItemPlan aparece habilitado en la vista EECC con botón de lápiz en "ACCIÓN"
    Y "Historial de acciones" registra "ENVIO A EECC" con comentario "Se cambio de cotizacion a EECC".

  Escenario: Registro de cotización obligatoria por partidas (TO-BE), carga Dropzone y evento COTIZADO (Etapa 2 -> Etapa 3)
    Dado que la EECC registra las partidas del ItemPlan "26-6127361412" y abre el modal "Itemplan: 26-6127361412"
    Entonces los campos "MONTO MO" y "MONTO MAT" muestran automáticamente los importes calculados en modo bloqueado (sin digitación manual)
    Cuando la EECC carga un archivo válido menor o igual a 40 MB sin caracteres especiales y pulsa "Guardar"
    Entonces "SITUACIÓN" cambia a "CON EVIDENCIA" con el ícono de documento adjunto y se habilita el botón en la columna "ENVIAR"
    Y "Historial de acciones" registra obligatoriamente el evento "COTIZADO" (TO-BE).

  Escenario: Envío formal de la EECC a Validar Cotización Red y propagación de usuario/fecha (Etapa 3 -> Etapa 4)
    Dado que la EECC visualiza el registro en "CON EVIDENCIA" con el botón habilitado en la columna "ENVIAR"
    Cuando acciona el envío y confirma "Sí, enviar"
    Entonces en la vista EECC desaparece el lápiz de "ACCIÓN", la columna "ENVIAR" muestra el archivo adjunto y "SITUACIÓN" cambia a "PENDIENTE DE APROBACIÓN"
    Y el registro desaparece de la grilla de "/reCoti" para el Gestor TDP viajando hacia "Validar Cotización Red" (/valCoti)
    Y el usuario EECC y la fecha registrados en "ENVIO DE COTIZACION" se propagan exactamente a "USUARIO COTIZACION" y "FECHA COTIZACION" en "Consulta Cotización Red".
```

### 8.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-040`** | Consulta de Vista Dual (4 Filtros + Grilla de 16 Columnas + Exportación) | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-040-input.md](../../../../../04_borradores/HU-FIJ-040/HU-FIJ-040-input.md) |
| **`HU-FIJ-300`** | Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento `COTIZADO` | EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) / TDP (Etapa 1) | `Draft` | [HU-FIJ-300-input.md](../../../../../04_borradores/HU-FIJ-300/HU-FIJ-300-input.md) |
| **`HU-FIJ-301`** | Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-301-input.md](../../../../../04_borradores/HU-FIJ-301/HU-FIJ-301-input.md) |
| **`HU-FIJ-302`** | Envío Formal a `Validar Cotización Red` y Propagación Exacta de Autoría EECC | EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-302-input.md](../../../../../04_borradores/HU-FIJ-302/HU-FIJ-302-input.md) |
| **`HU-FIJ-303`** | Auditoría Cronológica en Modal `Historial de acciones` (4 Columnas) | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-303-input.md](../../../../../04_borradores/HU-FIJ-303/HU-FIJ-303-input.md) |

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo `FL-FIJ-RT-RECOTI` (`/reCoti`) y sus 5 subflujos atómicos. |
| `2.0.0` | 2026-12-18 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral basada en pruebas reales y mejoras obligatorias TO-BE: arquitectura de vista dual sobre la misma URL `/reCoti` (14 perfiles TDP + perfil EECC `127` del Permiso DB `114`), 4 filtros literales + botón `BUSCAR`, grilla de 16 columnas con visibilidad dinámica por rol, 4 modales literales (registro con Dropzone máx. `40 MB`, confirmación de derivación a EECC + éxito con código `ITEMPLAN` en TO-BE, confirmación de envío a `/valCoti` y modal `"Historial de acciones"` de 4 columnas), ciclo completo de 4 etapas, regla TO-BE de cotización obligatoria por partidas (eliminando digitación manual), cierre de brecha de registro del evento `COTIZADO` en historial y propagación exacta de usuario EECC y fecha hacia `Consulta Cotización Red`. |
