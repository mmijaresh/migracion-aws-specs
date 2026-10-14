---
name: crear-borradores-desde-flujos
description: Procesa y descompone documentos de flujo de procesos (02_contexto/flujos/) en microhistorias de usuario nucleares atómicas (04_borradores/HU-[DOM]-XXX/), alineadas a los estándares INVEST e IEEE 29148, preparando la información para desarrollo multinivel (Funcional, Angular 18+ y Spring Boot 3 / Java 21+), estandarizando controles UI bajo nomenclatura Java/.NET (txt, lbl, btn, cbo, tbl, mdl, etc.) sin dependencias de imágenes As-Is, sincronizando el flujo de origen y las matrices CSV por dominio sin tocar 05_historias/.
---

# Habilidad: Descomposición Nuclear de Flujos a Borradores de Historias de Usuario (`crear-borradores-desde-flujos`)

Esta habilidad gobierna la ingeniería de requisitos y la fragmentación Docs-as-Code de los flujos de procesos ubicados en `02_contexto/flujos/` para transformarlos en **Borradores Funcionales Atómicos (Briefs de Requerimiento)** en `04_borradores/`. Opera bajo los estándares internacionales **IEEE 29148** e **INVEST / Lean Slicing**, garantizando que cada borrador constituya una unidad de trabajo lista para ser implementada en **Angular 18+**, expuesta en **Genesis / Spring Boot 3 (Java 21+)** y validada por Operaciones y Negocio.

---

## 🧭 Invocación y Parámetros de Entrada

* **Invocación por Archivo de Flujo:** Se invoca indicando la ruta del documento de flujo (ej. `02_contexto/flujos/fija/administrativo/porcentaje_oc.md`) o su identificador de ruta (`route:`).
* **Inspección de Correlativos:** El skill lee la matriz del dominio (`02_contexto/matrices/matriz_<dominio>.csv`) para tomar el siguiente código disponible (`HU-[DOM]-XXX`).

---

## 🛑 Reglas de Oro e Invariantes de Proceso (Poka-Yoke)

### 1. Frontera de Trabajo Estricta (Aislamiento de `05_historias/`)
* **Prohibición sobre `05_historias/`:** Queda **estrictamente prohibido** crear, modificar o eliminar archivos en `05_historias/`. Dicho directorio es de uso exclusivo del revisor/funcional senior para la aprobación final.
* **Ciclo de Vida de Borradores:** Todo entregable generado vive exclusivamente en `04_borradores/HU-[DOM]-XXX/<ID>-input.md`. El estado inicial será siempre `Draft` o `IN_REVIEW`.

### 2. Principio de Atomicidad Nuclear (1 Capacidad del Flujo = 1 Historia de Usuario)
* **Mapeo Determinístico 1:1:** Cada Historia de Usuario Borrador debe corresponder a una **Capacidad Operativa** formalizada en la **Sección 6.1 del Flujo de Proceso origen**.
* **Prohibición de Fragmentación Artificial:** Queda estrictamente prohibido separar una pantalla de sus validaciones o dividir una acción en "historia de UI" e "historia de regla de negocio". La interacción completa (entrada, validaciones reactivas, reglas transaccionales y resultado de negocio) compone una única microhistoria atómica.
* **Tipología de Historias Atómicas Nucleares:**
  1. *Bandeja de Consulta y Visualización:* Acceso por permisos, grillas paginadas, filtros relacionales, segmentación por pestañas y herramientas de exportación[cite: 15].
  2. *Formulario / Mutación Atómica:* Ingreso de parámetros, apertura de modales, validaciones de formato, confirmación y persistencia transaccional[cite: 15].
  3. *Acción Masiva o por Lote:* Procesamiento agrupado, validación de consistencia del conjunto y actualización multi-registro.
  4. *Dictamen / Transición de Estado:* Aprobación, rechazo motivado obligatorio o derivación a quiebres operativos[cite: 11].

### 3. Cero Código Legacy en la Narrativa Funcional
* **Desacoplamiento Absoluto:** Queda **terminantemente prohibido** incluir nombres de controladores PHP (`C_*.php`), métodos físicos, llamadas SQL directas o nombres de tablas físicas dentro de la narrativa funcional del borrador.
* **Especificación de Negocio Pura:** Todo comportamiento debe describirse mediante nombres de campos funcionales, comportamientos de pantalla, condiciones algorítmicas de negocio y estados de entidades.
* **Confinamiento de Trazabilidad:** La correspondencia con el código actual se limita a una línea de metadatos en la cabecera YAML (`legacy_reference:`) para facilitar auditorías técnicas[cite: 15].

### 4. Normalización y Desduplicación de Mensajes SSOT (Regla de Primera Aparición)
* **Consulta de Índice Centralizado:** Antes de proponer un mensaje, el skill consulta obligatoriamente el índice en `01_glosario/mensajes/{dominio}/index_mensajes_{dominio}.json` y el catálogo en `01_glosario/mensajes/{dominio}/{dominio}_catalogo_mensajes.md`.
* **Reutilización por Unicidad Semántica:** Si el mensaje coincide con uno existente (ej. *"Usuario no autenticado"* o *"El campo X es obligatorio"*), **reutiliza obligatoriamente el código original** (ej. `MSG-GLO-001`, `MSG-FIJ-001`).
* **Nuevos Mensajes de Negocio:** Si la validación es única de la lógica operativa (ej. *"El itemplan no cuenta con fechaInicio"*), se registra con su correlativo oficial formal (`MSG-[DOM]-XXX`), precondición, componente y texto literal[cite: 8].

### 5. Seguridad Desacoplada: Scopes OAuth2 y Atributos ABAC
* **Prohibición de IDs Numéricos:** Queda prohibido acoplar la seguridad a identificadores de base de datos (`Permiso 438`)[cite: 15].
* **Scopes OAuth2 Jerárquicos:** Definir el acceso bajo la nomenclatura canónica `dominio:recurso:accion` (ej. `fija:presupuesto_tolerancia:read`, `fija:presupuesto_tolerancia:write`)[cite: 15].
* **Atributos y Claims de Negocio (ABAC):** Detallar los atributos que restringen la operación (ej. `custom:segmento`, `custom:approval_level`, `custom:zona_operativa`)[cite: 11, 15].
* **Directivas de Implementación:** Especificar directivas estructurales para frontend (`*hasPermission`) y anotaciones de seguridad para backend (`@PreAuthorize`).

### 6. Integridad Poka-Yoke con la Matriz CSV (`matriz_<dominio>.csv`)
* **Archivo en CSV pero Ausente en Disco:** Si un ID figura en `02_contexto/matrices/matriz_<dominio>.csv` pero no existe en `04_borradores/`, el skill **detiene la ejecución y pregunta al usuario** si desea regenerarlo desde el flujo o corregir la fila.
* **Archivo en Disco pero Ausente en CSV:** Si existe la carpeta `04_borradores/HU-[DOM]-XXX/` y no está en la matriz, el skill la indexa inmediatamente al final del CSV con estado `Draft`.
* **Asignación de Correlativos:** Al generar nuevas historias, toma el último número correlativo registrado en la matriz e incrementa de forma secuencial sin generar colisiones.

### 7. Prohibición de Dependencia de Capturas As-Is y Nomenclatura UI Estandarizada (Java / .NET)
* 🚫 **Cero Dependencia de Capturas de Pantalla As-Is:** Queda **estrictamente prohibido** exigir, crear carpetas de evidencias o incrustar capturas de pantalla As-Is (`assets/*.png`) en los borradores. El motivo técnico y de diseño es que las imágenes corresponden al sistema actual/legacy y desalinean el desarrollo de la plantilla visual del nuevo sistema (To-Be Angular 18+).
* 📝 **Descripción Exhaustiva de Componentes UI en Reemplazo de Imágenes:** En lugar de capturas gráficas, el analista/agente DEBE describir detalladamente cada componente de la interfaz de usuario, explicitando con total claridad:
  1. **Función Operativa:** Qué hace el componente, qué dato procesa y qué necesidad operativa satisface.
  2. **Acción y Disparador:** Qué evento ejecuta (clic, cambio de valor, desenfoque/blur, envío de formulario, paginación, selección de fila).
  3. **Comportamiento Reactivo y Feedback:** Validaciones en caliente, estados de habilitación/deshabilitación, badges de estado, indicadores de progreso (spinners) y ventanas emergentes o toasts.
* 🏷️ **Nomenclatura Estandarizada de Elementos UI (Estándares Java / .NET / Web):** Todos los campos, controles, tablas, modales y botones DEBEN nombrarse obligatoriamente siguiendo la convención canónica de prefijos por tipo de control:
  * `txt...`: Cuadro de texto / Entrada alfanumérica / Área de texto (`txtCaption`, `txtItemplan`, `txtMotivoRechazo`, `txtObservaciones`).
  * `lbl...`: Etiqueta de texto informativo / Campo solo lectura (`lblTitulo`, `lblItemplan`, `lblFechaActual`, `lblEstadoExpediente`).
  * `btn...`: Botón de acción transaccional o navegación (`btnConfirmar`, `btnCancelar`, `btnReenviarTrama`, `btnExportarExcel`).
  * `cbo...` / `cmb...`: Selector desplegable / ComboBox / Select2 (`cboProyecto`, `cmbEstado`, `cboSubproyecto`).
  * `chk...`: Casilla de verificación / Checkbox (`chkSeleccionarTodo`, `chkActivo`, `chkRequiereInspeccion`).
  * `rdo...` / `opt...`: Botón de selección única / Radio Button (`rdoModoIndividual`, `rdoModoMasivo`).
  * `tbl...` / `dt...`: Grilla de datos / DataTable / DataGrid (`tblDetalleSirope`, `dtTramasConsolidadas`, `tblDetalleSiom`).
  * `mdl...` / `dlg...`: Ventana modal emergente o diálogo de confirmación (`mdlDetalleSirope`, `dlgConfirmacionReenvio`).
  * `tab...`: Pestaña de navegación o contenedor de pestañas (`tabSirope`, `tabSiom`, `tabSisego`, `tabTransferencia`).
  * `pnl...` / `crd...`: Panel contenedor, acordeón o tarjeta resumen (`pnlFiltros`, `crdMetricasTurno`).
  * `dtp...` / `dp...`: Selector de fecha / DatePicker / Calendario (`dtpFechaInicio`, `dpFechaPrevista`).
  * `fup...` / `upld...`: Cargador de archivos adjuntos / FileUploader (`fupEvidenciaLiquidacion`).
  * `spn...`: Indicador de progreso o rueda de carga (`spnCargaTransaccion`).
  * `tgl...`: Interruptor booleano / Switch Toggle (`tglHabilitarAuditoria`).
  * `icn...`: Icono interactivo en fila o barra de herramientas (`icnReintentar`, `icnDescargarDetalle`).
  * `bdg...`: Etiqueta destacada / Badge de estado (`bdgEstadoExitoso`, `bdgEficienciaTurno`).
  * `frm...`: Formulario reactivo agrupador (`frmReenvioTrama`, `frmFiltroAvanzado`).
  * `tst...` / `ntf...`: Mensaje toast o notificación flotante (`tstNotificacionExito`, `ntfAlertaBloqueo`).

---

## 📚 Red Relacional de Fuentes de Verdad SSOT

El skill debe consumir recursivamente los siguientes archivos según el `{dominio}` declarado:

* **Especificaciones del Dominio y Glosario Maestro:**
  * `01_glosario/dominios/{dominio}.md`: Definición funcional del dominio y catálogo de mensajes `MSG-[DOM]-XXX`[cite: 8].
  * `01_glosario/terminos-compartidos.md`: Conceptos comunes (Itemplan, Solicitud, Contrata/EECC, Quiebre, PEP, VR).
  * `01_glosario/reglas_negocio/{dominio}.md` y `01_glosario/reglas_negocio/globales.md`: Reglas `RN-[DOM]-XXX` y `RN-GLO-XXX`[cite: 1, 8].
  * `01_glosario/permisos/{dominio}/*.md` y `01_glosario/insumos/{dominio}/{dominio}_catalogo_permisos_y_perfiles.md`: Roles oficiales para la cláusula **Como**[cite: 12].
  * `01_glosario/insumos/{dominio}/{dominio}_catalogo_estados_proyectos_subproyectos.md` y `catalogo_maestro_{dominio}.json`: Estados de obras y tipologías de proyectos[cite: 13, 14].
* **Flujos de Proceso y Enlaces Cruzados:**
  * `02_contexto/flujos/{dominio}/<archivo_principal>.md`: Flujo disparador.
  * **Resolución Recursiva:** Si el flujo enlaza a otros flujos Markdown relativos (ej. `[Flujo Rutas](../../flujos/fija/operativo/rutas.md)`), el skill debe seguir el enlace para extraer precondiciones, pasos previos o posteriores[cite: 8].

---

## ⚙️ Protocolo Secuencial de Ejecución (Paso a Paso)

```mermaid
flowchart TD
    A["1. Leer Flujo Origen (02_contexto/flujos/)"] --> B["2. Extraer Capacidades de Sección 6.1 y Enlaces Cruzados"]
    B --> C["3. Consultar matriz_<dominio>.csv y Auditar Consistencia en Disco"]
    C --> D{"¿Discrepancia en CSV vs Disco?"}
    D -- "Sí" --> E["Preguntar al Usuario cómo proceder"]
    D -- "No" --> F["4. Reservar IDs correlativos (HU-[DOM]-XXX)"]
    F --> G["5. Resolver Catálogos SSOT (Roles, RN, MSG desduplicados, OAuth2)"]
    G --> H["6. Crear 04_borradores/<ID>/<ID>-input.md con Nomenclatura UI Java/.NET"]
    H --> I["7. Actualizar child_stories en Flujo Origen"]
    I --> J["8. Insertar filas en matriz_<dominio>.csv (Status: Draft)"]

```

### Paso 1: Lectura y Extracción del Flujo

Abrir el flujo en `02_contexto/flujos/{dominio}/<archivo>.md`. Extraer permisos, roles RACI, matriz de controles, reglas vinculadas, excepciones y capacidades operativas de la Sección 6.1.

### Paso 2: Determinación de Microhistorias Nucleares

Identificar el número de capacidades operativas independientes presentes en la Sección 6.1. Cada una derivará en un borrador nuclear independiente (`HU-[DOM]-XXX`).

### Paso 3: Resolución de Insumos y Mensajes SSOT

Cruzar los requerimientos contra los glosarios de reglas, términos compartidos y catálogos de mensajes, aplicando la desduplicación de códigos `MSG-[DOM]-XXX`.

### Paso 4: Generación de Borradores en `04_borradores/`

Crear para cada historia su carpeta `04_borradores/<ID>/` y el archivo `<ID>-input.md` bajo la plantilla de brief avanzado, aplicando estrictamente la nomenclatura estandarizada UI (Java/.NET: `txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, etc.) y describiendo exhaustivamente la función, acción y comportamiento de cada componente sin dependencias de capturas As-Is.

### Paso 5: Sincronización Bidireccional

1. **Flujo Origen:** Registrar los nuevos IDs en el array `child_stories` del Frontmatter YAML y listarlos en la Sección 6.3.


2. **Matriz del Dominio:** Insertar las nuevas filas en `02_contexto/matrices/matriz_<dominio>.csv` con estado `Draft`, asignando la épica, el título y la ruta del flujo en la columna `Ver origen`.

---

## 📋 Plantilla Obligatoria del Borrador (`04_borradores/<ID>/<ID>-input.md`)

```markdown
---
id: "HU-[DOM]-XXX"
title: "Título Descriptivo y Nuclear de la Historia"
epic: "Nombre de la Épica / Dominio"
domain: "fija" # fija | movil | etc.
bounded_context: "nombre_contexto"
parent_flow: "FLUJO-[DOM]-[MODULO]-[NOMBRE]"
flow_origin_path: "02_contexto/flujos/{dominio}/..."
parent_epic: "HL-XXX"
prerequisites: []
applicable_business_rules:
  - "RN-[DOM]-XXX"
legacy_reference:
  route: "ruta/legacy"
  permission_db_id: 123
  endpoint: "/controlador/metodo"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-[DOM]-XXX`  
> **Flujo Origen:** `[parent_flow]`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-[DOM]-XXX` (✅ Entregado)
* **Título de la Historia:** [Título descriptivo de la capacidad nuclear] (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** [Nombre del módulo funcional] (✅ Entregado)
* **Rol de Usuario (Como):** [Perfil formal extraído del catálogo SSOT] (✅ Entregado)
* **Acción / Necesidad (Quiero):** [Acción concreta que realiza el usuario en la interfaz] (✅ Entregado)
* **Valor / Beneficio (Para):** [Resultado operativo o beneficio de gestión esperado] (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** [Lista de roles oficiales, ej. ROLE_GESTOR_GETEC]
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `[dominio]:[recurso]:[accion]` (ej. `fija:presupuesto_tolerancia:write`)
  * **Claims / Atributos Evaluados (ABAC):** [Claims restrictivos, ej. custom:segmento == "FIJA"]
* **Comportamiento en Frontend (Angular 18+):** [Visibilidad/habilitación del control mediante directivas]
* **Comportamiento en Backend (Spring Boot 3):** [Seguridad en endpoint vía @PreAuthorize y retorno 403 Forbidden]

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** [Por qué ocurre este requerimiento y qué problema resuelve] (✅ Entregado)
* **Paso previo en la operación:** [Cómo llega el usuario a este estado o qué acción lo antecede] (✅ Entregado)
* **Paso posterior en la operación:** [Qué proceso o actor continúa el flujo tras completar esta acción] (✅ Entregado)
* **Premisas de Estado:** [Condiciones obligatorias para habilitar la acción, ej. estado del expediente] (✅ Entregado)
* 🚫 **Fuera de Alcance:** [Detalle explícito de lo que no cubre esta microhistoria nuclear] (✅ Entregado)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles deben usar obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `tab`, `pnl`, `dtp`, `fup`, `spn`, `tgl`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txt[NombreCampo]` | Cuadro de Texto / Input | **Sí / No** | [Captura dato, dispara onChange/onBlur] | [Validación reactiva, patrón regex, máscara] | ✅ Entregado |
| `cbo[NombreCombo]` | Selector Desplegable / Select | **Sí / No** | [Despliega catálogo, dispara onSelect] | [Carga asíncrona, filtrado dinámico] | ✅ Entregado |
| `btn[NombreBoton]` | Botón de Acción / Submit | **Sí** | [Ejecuta acción, dispara onClick] | [Habilitación reactiva, spinner de espera] | ✅ Entregado |
| `tbl[NombreTabla]` | Grilla DataTable | **Sí** | [Lista registros, ordenamiento, paginación] | [Columnas, sorting reactivo, resaltado condicional] | ✅ Entregado |
| `mdl[NombreModal]` | Diálogo Modal Emergente | **Sí / No** | [Contiene subformulario o confirmación] | [Apertura modal, bloqueo de backdrop, descarte] | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-[DOM]-XXX` | [Nombre Regla] | [Condición de negocio, validación de permisos o cálculo] | Bloqueante / Transición |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-[DOM]-SUC-XXX`  
  *Texto oficial:* `"[Mensaje exacto de confirmación en pantalla]"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-[DOM]-ERR-XXX`: `"[Texto exacto de error o bloqueo de negocio]"`
* **Mensaje de Confirmación (Modal si aplica):**  
  * `MSG-[DOM]-CNF-XXX`: `"[Texto exacto de pregunta de confirmación]"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`[prefijo][NombreControl]` (Tipo Componente UI):**
  * *Función Operativa:* [Propósito específico y necesidad operativa que resuelve]
  * *Evento / Acción Disparadora:* [Evento que captura: onClick, onChange, onBlur, onRowSelect, onSubmit]
  * *Validación y Reglas Asociadas:* [Controles reactivos de formulario, condiciones de negocio aplicadas]
  * *Feedback Visual al Usuario:* [Respuestas en pantalla: badges de estado, tooltips, modales o notificaciones toast]

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** [Distribución de paneles, pestañas `mat-tab-group` o vistas maestras]
* **Manejo de Estado Reactivo:** [FormGroups reactivos, Angular Signals, directivas estructurales `*hasPermission`]
* **Flujo de Interacción:** [Paso a paso de la experiencia del operador desde la carga hasta la confirmación de la acción]

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-[DOM]-XXX @smoke @happy_path
Escenario: Ejecución exitosa de la capacidad operativa
  Dado que el usuario con rol "[Rol Oficial]" y scope "[dominio]:[recurso]:[accion]" está autenticado
  Y se cumplen las premisas de estado para "[Entidad]"
  Cuando ingresa los campos requeridos y confirma la operación
  Entonces el sistema procesa la solicitud exitosamente
  Y muestra el mensaje oficial "MSG-[DOM]-SUC-XXX"
  Y actualiza la entidad al estado correspondiente

@HU-[DOM]-XXX @negative @validation
Escenario: Bloqueo por validación de campos requeridos o formato
  Dado que el usuario ingresa información con formato inválido o campos obligatorios vacíos
  Cuando intenta confirmar la operación
  Entonces el sistema bloquea el envío
  Y resalta los campos con error mostrando las alertas visuales correspondientes

@HU-[DOM]-XXX @negative @business_rule
Escenario: Bloqueo por incumplimiento de regla de negocio
  Dado que la entidad no cumple con la regla "RN-[DOM]-XXX"
  Cuando el usuario intenta procesar la operación
  Entonces el sistema rechaza la transacción
  Y muestra el mensaje de error catalogado "MSG-[DOM]-ERR-XXX"

@HU-[DOM]-XXX @alternative @cancel
Escenario: Cancelación de la acción y preservación de estado
  Dado que el usuario abrió la ventana o modal de operación
  Cuando presiona el botón cancelar o descarta el formulario
  Entonces el sistema cierra la interfaz sin persistir cambios
  Y mantiene la entidad en su estado original
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

Antes de dar por finalizada la tarea, el skill debe validar:
- [ ] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [ ] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [ ] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [ ] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [ ] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [ ] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [ ] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [ ] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, etc.).
- [ ] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [ ] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [ ] El flujo origen tiene actualizados sus IDs en `child_stories` y en la Sección 6.3.
- [ ] La matriz `matriz_<dominio>.csv` fue sincronizada con la nueva fila en estado `Draft`.