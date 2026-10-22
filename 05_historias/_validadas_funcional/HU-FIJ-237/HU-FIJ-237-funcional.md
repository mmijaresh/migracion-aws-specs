---
id: HU-FIJ-237
title: "Especificación Funcional: Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-OP-05
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Funcional: HU-FIJ-237 — Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Acceder a la sección superior del formulario de registro de obra pública donde el campo Proyecto se encuentra fijado de forma inmutable en "OBRAS PUBLICAS", seleccionar interactivamente un Subproyecto de la cartera y desplegar en el selector de "ITEMPLAN MADRE" únicamente las obras macro que pertenezcan a dicho subproyecto, se encuentren activas y no estén en estado "Certificado", autocompletando el campo de Indicador con el código único del Itemplan Madre seleccionado.
* **Para:** Establecer el vínculo jerárquico indispensable entre el nuevo tramo físico de obra pública y su expediente madre de financiamiento de ingeniería, evitando la asignación errónea de proyectos o expedientes macro inhabilitados.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el ecosistema de Red Fija de Obras Públicas, la creación de nuevos tramos de obra física (ItemPlan Hijo) se rige bajo el principio fundamental de desacoplamiento jerárquico (`RN-FIJ-018`). Ningún tramo de obra física puede nacer de manera huérfana en el sistema; debe estar contractualmente respaldado y vinculado a un ItemPlan Madre activo que financia y liquida los estudios de ingeniería, suelos y permisos ante las entidades públicas solicitantes (MTC, ATU, Municipalidades).

Esta historia gobierna la inicialización del formulario de alta y la filiación del proyecto macro, garantizando que el Gestor seleccione de forma reactiva únicamente expedientes madre elegibles que no comprometan el ciclo constructivo.

### 2.1 Matriz de Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `txtProyecto` | Cuadro de Texto | Sí | Muestra el proyecto corporativo asignado. | **Bloqueado (solo lectura).** Fijado inmutablemente con el valor `OBRAS PUBLICAS`. No editable. |
| `cboSubproyecto` | Selector Desplegable | Sí | Despliega el catálogo de subproyectos de Obras Públicas (ej: `MTC`, `ATU`, `SEDECOS/EDOS`, `PROYECTOS ESPECIALES MTC`). Evento `onChange`. | Carga asíncrona reactiva. Al cambiar, limpia y habilita `cboItemplanMadre` disparando la consulta de madres elegibles. |
| `cboItemplanMadre` | Selector Desplegable | Sí | Lista los ItemPlan Madre activos elegibles para vinculación. Evento `onSelect`. | Inicialmente deshabilitado. Aplica **filtro de 3 condiciones (`RN-FIJ-OP-05`)**: mismo subproyecto, activo (no cancelado) y no certificado. |
| `txtIndicador` | Cuadro de Texto | Sí | Muestra el código unívoco del ItemPlan Madre asociado (ej: `M-26-10-016`). | **Bloqueado (solo lectura).** Autocompletado reactivamente al seleccionar una opción en `cboItemplanMadre`. |
| `lblEeccMadreAsociada` | Etiqueta en Memoria | No | Registra internamente la contrata asignada al ItemPlan Madre seleccionado. | Variable reactiva en el estado del formulario utilizada para las validaciones posteriores de consistencia. |
| `pnlFiliacionProyecto` | Panel Contenedor | Sí | Agrupa los campos de la sección superior de filiación. | Contenedor superior responsivo con diseño institucional. |
| `spnCargaMadres` | Indicador de Carga | No | Indicador visual de consulta asíncrona de expedientes madre. | Se muestra activo mientras se descargan las madres del subproyecto elegido. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Autenticación y Autorización Centralizada):** El acceso al formulario de alta exige sesión activa con permiso de registro de obras públicas (Permiso Base 284 para ruta estándar o 423 para ruta sin restricción). La carencia del rol bloquea el acceso emitiendo `MSG-FIJ-691` o `MSG-FIJ-692`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** La asociación del ItemPlan Madre queda registrada de manera inmutable en las bitácoras de auditoría al completarse el alta definitiva de la obra física.
* **`RN-FIJ-001` (Control de Acceso por Módulo y SoD):** El acceso a la creación de obras públicas está reservado exclusivamente para personal interno de Telefónica / Integratel (TDP). Las Empresas Colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS`) tienen prohibido el ingreso a esta interfaz.
* **`RN-FIJ-002` (Trazabilidad y Auditoría de Estados de Obra):** Los estados operativos del ItemPlan Madre se evalúan en tiempo real para impedir la filiación de expedientes anulados o cerrados.
* **`RN-FIJ-018` (Principio de Desacoplamiento Madre vs. Hijo):** El Itemplan Hijo hereda la pertenencia a Obras Públicas pero se desvincula de las partidas de ingeniería macro de la madre, dedicándose a ejecutar las partidas físicas de obra civil, tendidos y materiales (MO y MAT).
* **`RN-FIJ-OP-05` (Filtrado Exclusivo de ItemPlan Madre en Combo):** El selector `cboItemplanMadre` muestra única y exclusivamente aquellas obras macro que cumplan **tres condiciones simultáneas**:
  1. Pertenecer al mismo **Subproyecto** seleccionado en `cboSubproyecto`.
  2. Encontrarse en estado **ACTIVO** (excluye obras en estado `CANCELADO`).
  3. **NO** encontrarse en estado **CERTIFICADO** (las obras macro con certificación finalizada no admiten la incorporación de nuevos tramos físicos).

### 3.2 Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-704`: *"Debe completar todos los campos obligatorios del formulario"*

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Inicialización y Selección de ItemPlan Madre

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor TDP accede a /getRegItemOp"]) --> CheckAuth{"¿Posee permiso RBAC 284 o 423?"}
    
    CheckAuth -- No --> DenyAccess["🔴 Acceso Denegado: MSG-FIJ-692"]
    DenyAccess --> EndDenied(["🔴 Fin: Redirección al Inicio"])
    
    CheckAuth -- Sí --> InitForm["Inicializar formulario de registro"]
    InitForm --> LockProy["Fijar campo txtProyecto en 'OBRAS PUBLICAS' (bloqueado)"]
    LockProy --> DisableMadre["Deshabilitar cboItemplanMadre hasta elegir subproyecto"]
    DisableMadre --> SelectSub["Gestor selecciona Subproyecto en cboSubproyecto"]
    
    SelectSub --> CallMadres["Consultar ItemPlan Madre asociados al subproyecto"]
    CallMadres --> FilterRules{"Aplicar filtro de 3 condiciones (RN-FIJ-OP-05)"}
    
    FilterRules --> CheckConds["Condición 1: subproyecto == seleccionado<br>Condición 2: estado != 'CANCELADO'<br>Condición 3: estado != 'CERTIFICADO'"]
    CheckConds --> PopulateCombo["Habilitar y poblar cboItemplanMadre con madres elegibles"]
    
    PopulateCombo --> UserPicksMadre["Gestor selecciona un ItemPlan Madre (ej: M-26-10-016)"]
    UserPicksMadre --> SetIndicador["Autocompletar txtIndicador con código de Madre (bloqueado)"]
    SetIndicador --> StoreEecc["Almacenar contrata asignada a la Madre en memoria del formulario"]
    StoreEecc --> EnableGeo["Habilitar sección inferior cartográfica (HU-FIJ-238)"]
    
    EnableGeo --> EndSuccess(["🟢 Fin de Filiación: Listo para Georreferenciación"])
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura Visual del Panel Superior (`pnlFiliacionProyecto`)
El encabezado del formulario de registro se distribuye en una disposición horizontal de dos columnas dentro de una tarjeta institucional:

1. **Fila 1:**
   * **Campo `PROYECTO` (`txtProyecto`):** Cuadro de texto con fondo gris suave y texto `OBRAS PUBLICAS`, bloqueado para cualquier edición.
   * **Selector `SUBPROYECTO` (`cboSubproyecto`):** Menú desplegable interactivo con la lista de subproyectos autorizados (`MTC`, `ATU`, `SEDECOS/EDOS`, `PROYECTOS ESPECIALES MTC`). Muestra placeholder *"Seleccione Subproyecto"*.
2. **Fila 2:**
   * **Selector `ITEMPLAN MADRE` (`cboItemplanMadre`):** Menú desplegable dinámico. Mientras no se seleccione un subproyecto, permanece atenuado con el texto *"Seleccione primero un subproyecto"*. Al elegirse el subproyecto, muestra el spinner `spnCargaMadres` y luego lista las obras madre elegibles mostrando código y nombre (ej: `M-26-10-016 — REUBICACION REDES MTC TRAMO 01`).
   * **Campo `INDICADOR (CÓDIGO ÚNICO)` (`txtIndicador`):** Cuadro de texto de solo lectura que se autocompleta al instante con el código seleccionado (ej: `M-26-10-016`), resaltado con borde azul institucional.

### 5.2 Estado Inicial y Transición Reactiva
* Al abrir la pantalla: `cboItemplanMadre` y `txtIndicador` están inactivos.
* Al seleccionar un Subproyecto: se ejecuta la petición en segundo plano y se cargan las opciones en `cboItemplanMadre`.
* Si no existen madres disponibles para el subproyecto: el combo muestra *"No se encontraron ItemPlan Madre disponibles"* y el formulario impide continuar hacia la sección cartográfica.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Filiación Exitosa de Proyecto y Obra Madre
1. El gestor TDP ingresa a la ruta `/getRegItemOp`.
2. Observa que el campo `PROYECTO` se encuentra predeterminado en `OBRAS PUBLICAS` y no puede modificarse.
3. Despliega `cboSubproyecto` y selecciona `MTC`.
4. El sistema presenta momentáneamente el indicador de carga y habilita `cboItemplanMadre`.
5. En el menú desplegable, el gestor selecciona la madre `M-26-10-016`.
6. Instantáneamente, el campo `txtIndicador` se autocompleta con `M-26-10-016` y el sistema registra en el estado del formulario que dicha madre tiene asignada a la contrata `DOMINION`.
7. La sección geográfica cartográfica inferior se desbloquea para continuar el flujo.

### Escenario 2: Exclusión de Madres Canceladas o Certificadas (`RN-FIJ-OP-05`)
1. En base de datos existen tres obras madre bajo el subproyecto `MTC`:
   * `M-26-10-016` en estado `Diseño`.
   * `M-26-05-001` en estado `CANCELADO`.
   * `M-26-06-002` en estado `Certificado`.
2. El gestor selecciona `MTC` en `cboSubproyecto`.
3. Al desplegar `cboItemplanMadre`, el sistema presenta **únicamente** la obra `M-26-10-016`.
4. Las obras `M-26-05-001` y `M-26-06-002` quedan estrictamente filtradas y no aparecen en la lista.

### Escenario 3: Intento de Acceso por Empresa Colaboradora (EECC)
1. Un usuario autenticado con perfil de contrata intenta acceder a la URL `/getRegItemOp`.
2. El sistema valida los permisos del token y detecta la prohibición de acceso SoD (`RN-FIJ-001`).
3. El frontend cancela la carga de la vista y redirige al usuario al panel principal emitiendo `MSG-FIJ-692`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-237 @smoke @happy_path
Escenario: Inicialización de formulario y filtrado exitoso de ItemPlan Madre elegible
  Dado que el usuario con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y permiso de registro accede a "/getRegItemOp"
  Entonces el sistema presenta el formulario con el campo "txtProyecto" bloqueado en "OBRAS PUBLICAS"
  Y el selector "cboItemplanMadre" permanece deshabilitado
  Cuando el usuario selecciona el subproyecto "MTC" en "cboSubproyecto"
  Entonces el sistema consulta al servidor y habilita "cboItemplanMadre"
  Y lista únicamente los ItemPlan Madre que pertenecen a "MTC", tienen estado diferente a "CANCELADO" y diferente a "CERTIFICADO"
  Cuando el usuario selecciona el ItemPlan Madre "M-26-10-016"
  Entonces el campo "txtIndicador" se autocompleta inmediatamente con "M-26-10-016"

@HU-FIJ-237 @business_rule @filter
Escenario: Exclusión estricta de ItemPlan Madre cancelados o certificados
  Dado que existe un ItemPlan Madre "M-26-05-001" en estado "CANCELADO"
  Y existe un ItemPlan Madre "M-26-06-002" en estado "CERTIFICADO", ambos pertenecientes al subproyecto "MTC"
  Cuando el gestor selecciona el subproyecto "MTC" en "cboSubproyecto"
  Entonces el selector "cboItemplanMadre" excluye de la lista tanto a "M-26-05-001" como a "M-26-06-002"
  Y muestra únicamente expedientes en estados operativos vigentes ("Registrado", "Diseño", "Terminado", "En Certificación")

@HU-FIJ-237 @security @sod
Escenario: Bloqueo de acceso a usuario de Empresa Colaboradora (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a la ruta "/getRegItemOp"
  Cuando el sistema evalúa los permisos del usuario
  Entonces bloquea el renderizado de la pantalla
  Y redirige al usuario a la vista principal emitiendo el mensaje de seguridad "MSG-FIJ-692"
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Rutas Legacy:** `/getRegItemOp` (Permiso 284) y `/getRegItemOp?zona=true` (Permiso 423).
* **Controlador Legacy:** `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::index`.
* **Comportamiento As-Is Identificado:**
  * La carga de madres se realizaba mediante llamadas AJAX síncronas que bloqueaban la interfaz completa.
  * El filtrado no siempre excluía de forma estricta las obras madre certificadas en versiones antiguas, provocando adiciones de tramos físicos sobre expedientes macro ya liquidados.
* **Mejora To-Be Implementada:**
  * Componentes desacoplados en Angular 18+ con observables y Angular Signals.
  * Filtro estricto de 3 condiciones (`RN-FIJ-OP-05`) en backend y frontend.
  * Autocompletado reactivo de `txtIndicador` y preservación de contrata para las siguientes fases.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-GETREGITEMOP` (Registro de Itemplan Obras Públicas).
* **Historias Sucesivas Inmediatas:**
  * `HU-FIJ-238` (Capacidad 2): Georreferenciación cartográfica en Google Maps y asignación de EECC según ruta.
  * `HU-FIJ-239` (Capacidad 3): Validación de cronograma y alta transaccional en PRE-REGISTRO con pase automático a DISEÑO.
* **Dependencias de Catálogo Transversal:**
  * Módulo `usuarios` para resolución de permisos 284 y 423.
  * Catálogo de subproyectos de red fija.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:**
  - [x] Controles y eventos de interfaz estandarizados bajo nomenclatura Java/.NET.
  - [x] Reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-018`, `RN-FIJ-OP-05` incorporadas.
  - [x] Diagrama Mermaid nativo validado con sintaxis poka-yoke.
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación.

* **DoD Funcional:**
  - [ ] Sección de filiación implementada en Angular 18+ con `txtProyecto` inmutable.
  - [ ] Filtro en cascada de `cboItemplanMadre` probado con exclusión de obras canceladas y certificadas.
  - [ ] Autocompletado de `txtIndicador` verificado funcionalmente.
  - [ ] Bloqueo de acceso para personal de contratas verificado en ambiente integrado.
