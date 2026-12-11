---
id: "HU-FIJ-237"
title: "Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-GETREGITEMOP"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-018"
  - "RN-FIJ-OP-05"
legacy_reference:
  routes:
    - "/getRegItemOp"
    - "/getRegItemOp?zona=true"
  permission_db_id:
    standard: 284
    unrestricted: 423
  endpoint: "controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-237`  
> **Flujo Origen:** `FL-FIJ-RT-GETREGITEMOP`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-237` (✅ Entregado)
* **Título de la Historia:** Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Registro de Itemplan OP (`/getRegItemOp` y `/getRegItemOp?zona=true`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la sección superior del formulario de registro de obra pública donde el campo Proyecto se encuentra fijado en "OBRAS PUBLICAS", seleccionar interactivamente un Subproyecto de la cartera y desplegar en el selector de "ITEMPLAN MADRE" únicamente las obras macro que pertenezcan a dicho subproyecto, se encuentren activas y no estén en estado "Certificado", autocompletando el campo de Indicador con el código único del Itemplan Madre seleccionado, (✅ Entregado)
* **Valor / Beneficio (Para):** Establecer el vínculo jerárquico indispensable entre el nuevo tramo físico de obra pública y su expediente madre de financiamiento de ingeniería, evitando la asignación errónea de proyectos o expedientes macro inhabilitados. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor titular de obras públicas en ruta estándar (`Permiso 284`).
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestor zonal en ruta estándar.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Supervisión jefatural en ruta estándar.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor` / `fija:admin:soporte`): Operaciones PEX autorizado en ambas rutas (`284` y `423`).
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de ingeniería en ruta estándar.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`) / `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Super-usuarios operativos autorizados en ambas modalidades (`284` y `423`).
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las Empresas Colaboradoras (EECC) tienen terminantemente prohibido acceder a la interfaz de registro de obras públicas (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido Modalidad Estándar:** `fija:registro_itemplan_op:read` (Permiso DB `284`).
  * **Scope Requerido Modalidad Sin Restricción:** `fija:registro_itemplan_op:unrestricted_zone` (Permiso DB `423`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado a las directivas estructurales `*hasPermission="'fija:registro_itemplan_op:read'"` o `*hasPermission="'fija:registro_itemplan_op:unrestricted_zone'"`. Redirección inmediata al portal si no cuenta con el rol.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/obras-publicas/registro-itemplan/init` protegido por `@PreAuthorize("hasAnyAuthority('fija:registro_itemplan_op:read', 'fija:registro_itemplan_op:unrestricted_zone')")`. Retorna `HTTP 403 Forbidden` si carece de claims válidos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Conforme al principio de desacoplamiento de Obras Públicas (`RN-FIJ-018`), un Itemplan Hijo no puede nacer de forma aislada sin la cobertura contractual de un ItemPlan Madre. Esta historia gobierna la inicialización del formulario y la filiación del expediente madre bajo las reglas de integridad de cartera (`RN-FIJ-OP-05`).
* **Paso previo en la operación:** El Gestor TDP ingresa a la opción de menú "Registro Itemplan OP" (`/getRegItemOp` o `/getRegItemOp?zona=true`).
* **Paso posterior en la operación:** Con el ItemPlan Madre seleccionado, el operador procede a la georreferenciación cartográfica en el mapa y resolución de EECC (`HU-FIJ-238`).
* **Premisas de Estado:** El campo `PROYECTO` debe cargar bloqueado en `OBRAS PUBLICAS`. El selector `cboItemplanMadre` permanece deshabilitado hasta que el usuario elija un `SUBPROYECTO`. Solo se listan madres activas y no certificadas.
* 🚫 **Fuera de Alcance:** La georreferenciación cartográfica en Google Maps y asignación de EECC (cubierto en `HU-FIJ-238`), y la captura de cronograma, validación de fechas y alta transaccional (cubierto en `HU-FIJ-239`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`txt`, `cbo`, `lbl`, `pnl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtProyecto` | Cuadro de Texto | Sí | Muestra el proyecto corporativo asignado. | **Bloqueado (solo lectura).** Fijado inmutablemente con el valor `OBRAS PUBLICAS` (ID = 4). | ✅ Entregado |
| `cboSubproyecto` | Selector Desplegable | Sí | Despliega catálogo de subproyectos de Obras Públicas (ej: `MTC`, `ATU`, `SEDECOS/EDOS`, `PROYECTOS ESPECIALES MTC`). Evento `onChange`. | Carga asíncrona reactiva. Al cambiar, limpia y habilita `cboItemplanMadre` disparando la consulta de madres elegibles. | ✅ Entregado |
| `cboItemplanMadre` | Selector Desplegable | Sí | Lista los ItemPlan Madre activos elegibles para vinculación. Evento `onSelect`. | Inicialmente deshabilitado. Aplica **filtro de 3 condiciones (`RN-FIJ-OP-05`)**: mismo subproyecto, activo (no cancelado) y no certificado. | ✅ Entregado |
| `txtIndicador` | Cuadro de Texto | Sí | Muestra el código unívoco del ItemPlan Madre asociado (ej: `M-26-10-016`). | **Bloqueado (solo lectura).** Autocompletado reactivamente al seleccionar una opción en `cboItemplanMadre`. | ✅ Entregado |
| `lblEeccMadreAsociada` | Etiqueta Informativa | No | Registra internamente la EECC asignada al ItemPlan Madre seleccionado. | Variable reactiva en memoria del formulario utilizada para la posterior validación de consistencia en `HU-FIJ-238`. | ✅ Entregado |
| `pnlFiliacionProyecto` | Panel Contenedor | Sí | Agrupa los campos de la sección superior de filiación. | Contenedor responsivo con estilos institucionales HubLean. | ✅ Entregado |
| `spnCargaMadres` | Spinner de Progreso | No | Indicador visual de consulta asíncrona de expedientes madre. | Se muestra activo mientras se descargan las madres del subproyecto elegido. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Todo acceso al formulario exige token JWT vigente y claim de perfil TDP autorizado. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La asociación del ItemPlan Madre queda registrada para auditoría en la posterior creación de la obra. | Trazabilidad |
| `RN-FIJ-001` | Control de Acceso por Módulo y SoD | Acceso reservado exclusivamente para personal TDP (Permisos 284/423). Prohibición tajante a contratas EECC. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría de Estados | Los estados del ItemPlan Madre se evalúan en tiempo real para evitar vinculaciones inconsistentes. | Integridad de Datos |
| `RN-FIJ-018` | Desacoplamiento de Obras Públicas | El Itemplan Hijo hereda la filiación de Obras Públicas pero se desvincula presupuestalmente para ejecutar obras físicas. | Arquitectura de Negocio |
| `RN-FIJ-OP-05` | Filtrado Exclusivo de ItemPlan Madre en Combo | `cboItemplanMadre` lista únicamente expedientes macro que cumplan: (1) `subproyecto_id == subproyecto_seleccionado`, (2) `estado != 'CANCELADO'`, y (3) `estado != 'CERTIFICADO'`. | Filtro de Catálogo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-704`: `"Debe completar todos los campos obligatorios del formulario"` (Disparado si el usuario intenta avanzar sin seleccionar Subproyecto o ItemPlan Madre).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento de acceso no autorizado).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtProyecto` (Cuadro de Texto Inmutable):**
  * *Función Operativa:* Identifica el proyecto macro del ecosistema de Red Fija.
  * *Evento / Acción Disparadora:* Inicialización del componente (Carga inicial).
  * *Validación y Reglas Asociadas:* Fijado inmutablemente con `OBRAS PUBLICAS`. Deshabilitado para interacción de usuario.
  * *Feedback Visual al Usuario:* Campo sombreado en gris claro con texto bloqueado.

* **`cboSubproyecto` (Selector Desplegable de Subproyectos):**
  * *Función Operativa:* Permite clasificar la tipología del tramo de obra pública según el cliente estatal (ej. MTC, Municipalidad, Concesión).
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar un ítem.
  * *Validación y Reglas Asociadas:* Campo obligatorio (`MSG-FIJ-704`). Su selección desencadena la llamada reactiva al endpoint de búsqueda de madres.
  * *Feedback Visual al Usuario:* Muestra spinner `spnCargaMadres` junto al combo dependiente mientras se resuelve el catálogo.

* **`cboItemplanMadre` (Selector Reactivo de ItemPlan Madre):**
  * *Función Operativa:* Establece el expediente macro de financiamiento de ingeniería al cual se subordina el nuevo tramo físico.
  * *Evento / Acción Disparadora:* Evento `onSelect` al elegir un código de obra madre.
  * *Validación y Reglas Asociadas:* Exige el cumplimiento estricto de las 3 condiciones de `RN-FIJ-OP-05`. Si el subproyecto no tiene madres activas elegibles, el combo muestra el placeholder *"No se encontraron ItemPlan Madre disponibles"*.
  * *Feedback Visual al Usuario:* Al seleccionar una madre válida, actualiza reactivamente el campo `txtIndicador` con el código seleccionado y almacena en el estado del formulario la contrata asignada para las validaciones posteriores.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Encabezado del formulario reactivo dentro de una tarjeta `mat-card` que delimita la sección de filiación institucional.
* **Manejo de Estado Reactivo:** Implementado mediante `FormGroup` reactivo con controles vinculados. El cambio en `cboSubproyecto` dispara un `valueChanges` que ejecuta un `switchMap` hacia el servicio `ObrasPublicasService.getMadresElegibles(subproyectoId)`, actualizando una Angular Signal con la lista de madres disponibles.
* **Flujo de Interacción:**
  1. El gestor accede a la pantalla de registro y visualiza el campo Proyecto bloqueado en `OBRAS PUBLICAS`.
  2. Selecciona un Subproyecto (ej. `MTC`).
  3. El sistema carga las madres elegibles en `cboItemplanMadre`.
  4. El gestor selecciona la madre deseada (ej. `M-26-10-016`); el campo `txtIndicador` se autocompleta instantáneamente con dicho código y se habilita la sección cartográfica inferior.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-237 @smoke @happy_path
Escenario: Inicialización de formulario y filtrado exitoso de ItemPlan Madre elegible
  Dado que el usuario con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y scope "fija:registro_itemplan_op:read" accede a "/getRegItemOp"
  Entonces el sistema presenta el formulario con el campo "txtProyecto" bloqueado en "OBRAS PUBLICAS"
  Y el selector "cboItemplanMadre" permanece deshabilitado
  Cuando el usuario selecciona el subproyecto "MTC" en "cboSubproyecto"
  Entonces el sistema consulta al backend y habilita "cboItemplanMadre"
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
  Cuando el frontend evalúa los permisos del token JWT
  Entonces el sistema bloquea el renderizado de la pantalla
  Y redirige al usuario a la vista principal emitiendo el mensaje de seguridad "MSG-FIJ-692"
```
