---
id: HU-SIT-011
title: "Edición Individual de Código Único para Asociación de Reubicación de Sitio"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-011 -- Especificación Funcional: Edición Individual de Código Único para Asociación de Reubicación de Sitio

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-011
* **Título:** Edición Individual de Código Único para Asociación de Reubicación de Sitio
* **Épica:** Gestión y Consulta Individual de Códigos Únicos (HL-SIT-001)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_codigos_unicos`
* **Dependencias Compartidas:** `usuarios` (Autenticación y RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado), HU-SIT-002 (Detalle de Sitio), HU-SIT-004 (Edición y Actualización de Atributos)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-06  
* **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario conforme a los roles operativos del sistema (Reubicador, Administrador) con capacidades "Editar Codigo Unico" y "Editar Codigo Unico Anterior" (`Edit Codigo anterior` — `RN-SIT-077`) según matriz RBAC. Resto de secciones preservadas íntegramente.

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-02 | Carlos Alvarado (Analista Funcional) | Versión inicial oficial consolidada: subflujo de reubicación en edición individual, selector condicional dinámico, filtros anti-autorreferencia y anti-colisión, cascada de inactividad sobre el sitio anterior y microtexto informativo de trazabilidad. |
| **1.0.1** | 2026-10-06 | Integratel / QA | Homologación de roles operativos RBAC (Reubicador, Administrador) y alineación formal con permisos del catálogo. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Cuando una estación o sitio celular debe ser trasladado físicamente a una nueva ubicación (debido a vencimiento o resolución de contratos de arrendamiento, requerimientos municipales, replanteo de cobertura o contingencias geográficas), se crea o gestiona un nuevo código único (sitio receptor) para sustituirlo. Sin un mecanismo de vinculación y transición automática:
* Ambos sitios pueden permanecer concurrentemente activos en inventario, distorsionando las auditorías de activos y duplicando la contabilización de estaciones operativas.
* Se pierde el historial técnico-contractual de la estación sustituida.
* Los gestores deben realizar múltiples tareas manuales propensas a error para inactivar la estación previa y documentar la sustitución.

### 2.2 Solución Propuesta
Incorporar en el formulario de edición individual del código receptor (pestaña Resumen, sección Estación General) la capacidad de:
1. Activar la opción de Reubicación para desplegar dinámicamente un buscador predictivo de sitios anteriores.
2. Aplicar validaciones en tiempo real para evitar que un sitio se seleccione a sí mismo o que se reutilice un código ya reubicado previamente.
3. Actualizar de forma atómica y síncrona el sitio anterior a condición "Inactivo" e "Inoperativo", advirtiendo al operador mediante un diálogo modal de confirmación.
4. Establecer trazabilidad bidireccional permanente, reflejando en la ficha del sitio anterior el microtexto informativo fijo: *"Codigo único reubicado en: {CODIGO_RECEPTOR}"*.

### 2.3 Valor de Negocio y KPIs de Impacto
* **Cero Duplicidad de Inventario Activo:** Garantiza que el 100% de los sitios reubicados cesen inmediatamente su operatividad en el inventario.
* **Trazabilidad Integral:** Mantenimiento automático del histórico técnico-contractual entre la estación sustituida y el nuevo emplazamiento.
* **Reducción de Tiempos Operativos:** Disminución del 80% en el tiempo dedicado a regularizar y dar de baja estaciones reemplazadas por traslados.

---

## 3. Actores y Permisos (RBAC)

| Actor / Rol de Negocio | Permisos Específicos Requeridos | Nivel de Acceso | Comportamiento en Interfaz |
| :--- | :--- | :--- | :--- |
| **Reubicador / Administrador** | `Editar Codigo Unico` + `Editar Codigo Unico Anterior` (`Edit Codigo anterior` — `RN-SIT-077`) | Control Total | Visualiza y activa el switch Reubicación, opera el selector predictivo, confirma el impacto en cascada y formaliza la sustitución de emplazamientos. |
| **Gestor de Operaciones / Consulta** | `Visualizar Codigo Unico` | Solo Lectura | Visualiza el microtexto de trazabilidad en la ficha de detalle, sin capacidad de editar la reubicación. |
| **Usuario sin permisos específicos** | Ninguno | Sin Acceso | El switch de Reubicación se muestra deshabilitado o en modo solo lectura (`MSG-SIT-ERR-009`). |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Edición y Asociación de Reubicación"]) --> step_grid["1. Ubicar Código Receptor en Grilla (/uniquecodes)"]
    step_grid --> step_menu["2. Menú de fila (...) -> Seleccionar 'Editar código único'"]
    step_menu --> val_rbac{"¿Cuenta con permisos 'Editar Codigo Unico' + 'Editar Codigo Unico Anterior'?"}
    
    val_rbac -- "No" --> step_readonly["Mostrar controles de reubicación bloqueados o en Solo Lectura"]
    val_rbac -- "Sí" --> step_modal["3. Modal 'EDITAR CÓDIGO ÚNICO' (Pestaña Resumen)"]
    
    step_modal --> step_toggle_reub["4. Activar switch 'Reubicación' (ON)"]
    step_toggle_reub --> step_show_selector["5. Despliegue dinámico de selector 'Código unico (Anterior)'"]
    
    step_show_selector --> step_search_ant["6. Escribir en buscador predictivo de código anterior"]
    
    step_search_ant --> val_autoexclusion{"¿Código sugerido es el mismo en edición?"}
    val_autoexclusion -- "Sí" --> err_self["Bloqueo inmediato: 'El código único anterior no puede ser igual al código en edición' (MSG-SIT-ERR-065)"]
    val_autoexclusion -- "No" --> val_prev_reub{"¿Código anterior ya fue reubicado previamente?"}
    
    val_prev_reub -- "Sí" --> err_prev["Bloqueo inmediato: 'El código único anterior ya se encuentra registrado...' (MSG-SIT-ERR-066)"]
    val_prev_reub -- "No" --> step_select_ant["7. Seleccionar código anterior coincidente"]
    
    step_select_ant --> step_click_save["8. Hacer clic en botón 'GUARDAR'"]
    step_click_save --> val_req_ant{"¿Selector 'Código unico (Anterior)' contiene valor?"}
    val_req_ant -- "No" --> err_empty["Bloqueo de validación: MSG-SIT-ERR-064"]
    val_req_ant -- "Sí" --> step_confirm_modal["9. Modal interactivo de advertencia (MSG-SIT-CNF-004)"]
    
    step_confirm_modal --> dec_confirm{"¿Usuario pulsa 'Confirmar'?"}
    dec_confirm -- "Cancelar" --> step_modal
    dec_confirm -- "Confirmar" --> step_persist["10. Persistencia atómica de reubicación y cascada de inactividad"]
    
    step_persist --> step_toast["11. Toast de confirmación: MSG-SIT-SUC-005"]
    step_toast --> step_refresh["12. Actualización de vistas: Sitio anterior pasa a Inactivo e Inoperativo con microtexto fijo"]
    step_refresh --> end_node(["🔴 Fin: Reubicación Consolidada"])
```

---

## 5. Especificación Detallada del Proceso y Comportamiento de Interfaz

### 5.1 Grilla General de Códigos Únicos (`/uniquecodes`)
* **Localización del Código Receptor:** El gestor ubica el código receptor vigente (ej: `UC00254`) que se encuentra en condición `Estado Global: Activo` (semáforo verde) y `Operatividad Global: Operativo`.
* **Menú de Fila (`...`):** Al presionar la opción "Editar Código" / "Editar código único", el sistema abre el formulario modal de edición.
* **Reflejo Posterior del Sitio Anterior:** Al consolidarse la reubicación, la fila correspondiente al código anterior (ej: `UC00253`) actualiza de inmediato sus indicadores en la grilla a `Estado Global: Inactivo` (semáforo rojo) y `Operatividad Global: Inoperativo` (switch apagado).

### 5.2 Modal de Edición Individual ("EDITAR CÓDIGO ÚNICO [CÓDIGO]") - Pestaña Resumen
Ubicado en la pestaña **Resumen**, sección superior **ESTACIÓN GENERAL**:

| Control de Pantalla | Tipo de Elemento | Estado Inicial | Comportamiento Dinámico | Regla Asociada |
| :--- | :--- | :--- | :--- | :--- |
| **Código Único** | Campo de texto de solo lectura | Informativo | Muestra el código del sitio receptor en edición (ej: `UC00254`). No modificable. | Invariante |
| **Nombre de Estación** | Campo de texto / Solo lectura | Informativo | Muestra el nombre oficial homologado del sitio receptor. | Invariante |
| **Estado Global** | Toggle Switch interactivo | `ON` (Activo) | Refleja el estado del sitio receptor. Tras la reubicación se mantiene en condición Activa. | RN-SIT-002 |
| **Operatividad Global** | Toggle Switch interactivo | `ON` (Operativo) | Refleja la operatividad del sitio receptor. Permanece Operativo. | RN-SIT-002 |
| **Switch "Reubicación"** | Toggle Switch interactivo | `OFF` | Por defecto apagado. Al encenderlo (`ON`), despliega inmediatamente el campo selector `Código unico (Anterior)`. Al apagarlo (`OFF`), el selector se oculta y limpia su contenido en memoria. | RN-SIT-072 |
| **Selector "Código unico (Anterior)"** | Combobox predictivo (`react-select`) | Oculto | Visible y mandatorio únicamente cuando `Reubicación = ON`. Permite escribir caracteres con búsqueda predictiva debounce de 300 ms. Ofrece botón de borrado rápido ("x") para limpiar la selección. Aplica anti-autorreferencia y anti-colisión. | RN-SIT-072, RN-SIT-073, RN-SIT-074 |
| **Microtexto de Trazabilidad** | Etiqueta informativa fija | Oculta en receptor | Se renderiza **exclusivamente en la ficha y formulario del código anterior**, situada directamente encima del switch inactivo de Reubicación: `"Codigo único reubicado en: {CODIGO_RECEPTOR}"`. | RN-SIT-076 |
| **Botón "GUARDAR"** | Botón Primario de acción | Habilitado | Valida campos requeridos. Si `Reubicación = ON` y contiene un código anterior, abre el diálogo modal de advertencia `MSG-SIT-CNF-004`. | RN-SIT-075 |
| **Botón "CANCELAR"** | Botón Secundario | Habilitado | Cierra el modal sin guardar cambios. Si hubo ediciones sin persistir, solicita confirmación con `MSG-SIT-CNF-001`. | Lineamiento UX |

### 5.3 Lógica Preventiva de Confirmación en Cascada (RN-SIT-075)
Al hacer clic en "GUARDAR" con la reubicación habilitada y un código anterior seleccionado:
1. El sistema no ejecuta el guardado directo; interrumpe el flujo y despliega el diálogo modal:
   * **Título:** Confirmar Reubicación de Sitio
   * **Mensaje:** *"¿Está seguro de asociar el código único {codigo_anterior} como sitio anterior reubicado? Esta acción cambiará automáticamente su estado a Inactivo e Inoperativo."* (`MSG-SIT-CNF-004`).
   * **Acciones:** Botón "Cancelar" (cierra el diálogo y retorna al formulario sin alterar nada) y Botón "Confirmar" (dispara la transacción atómica de persistencia).
2. Si el usuario confirma, el sistema persiste la reubicación, actualiza de forma síncrona el sitio anterior y emite la notificación Toast de éxito `MSG-SIT-SUC-005`.

---

## 6. Reglas de Negocio Vinculadas

| Código de Regla | Denominación Oficial | Descripción Funcional | Tipo de Regla | Mensaje Vinculado |
| :--- | :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | Situación de un Código Único | El Estado Global se define en Activo/Inactivo y la Operatividad Global en Operativo/Inoperativo. | Validación de Estado | N/A |
| **`RN-SIT-005`** | Permisos de Acceso y Segregación | El usuario debe contar con credenciales válidas y perfil operativo para acceder al inventario de sitios. | Seguridad | MSG-SIT-ERR-009 |
| **`RN-SIT-027`** | Control de Edición Granular de Atributos | Gobierna la potestad de abrir y modificar atributos generales desde el formulario de edición individual. | Autorización | MSG-SIT-ERR-009 |
| **`RN-SIT-072`** | Visibilidad y Condicionalidad del Selector Anterior | El selector `Código unico (Anterior)` solo es visible y obligatorio si `Reubicación = ON`. Si el switch se apaga, el campo se oculta y limpia. Si se intenta guardar en `ON` sin valor, bloquea la acción. | Validación Reactiva | MSG-SIT-ERR-064 |
| **`RN-SIT-073`** | Búsqueda Sensitiva y Anti-Autorreferencia | El selector ofrece autocompletado en tiempo real y prohíbe terminantemente seleccionar como anterior al mismo código que se encuentra en edición. | Integridad Referencial | MSG-SIT-ERR-065 |
| **`RN-SIT-074`** | Exclusión de Códigos Previamente Reubicados | Un código anterior no puede ser reutilizado como anterior de otra reubicación en el sistema (anti-colisión). El buscador los filtra y el backend rechaza duplicidades. | Integridad Relacional | MSG-SIT-ERR-066 |
| **`RN-SIT-075`** | Cascada Transaccional de Inactivación e Inoperatividad | Al guardar en el receptor, el código anterior pasa automáticamente a Inactivo e Inoperativo dentro de la misma transacción atómica. Si falla, ejecuta rollback completo. | Transición en Cascada | MSG-SIT-CNF-004, MSG-SIT-ERR-067 |
| **`RN-SIT-076`** | Trazabilidad Cruzada y Microtexto Informativo | En la ficha técnica y formulario del código anterior, se expone sobre el switch de Reubicación el microtexto: `"Codigo único reubicado en: {CODIGO_RECEPTOR}"`. El switch permanece en `OFF` y bloqueado. | Presentación / UX | MSG-SIT-INF-007 |
| **`RN-SIT-077`** | Control de Acceso y Permisos RBAC para Reubicación | Requiere rol `DESPLIEGUE_MOVIL_GESTOR` o `Reubicador`, y permisos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`. | Seguridad RBAC | MSG-SIT-ERR-009 |

---

## 7. Catálogo de Mensajes e Interacciones de Usuario

### 7.1 Mensajes de Éxito (Notificación Toast)
* **`MSG-SIT-SUC-005`:**
  * *Texto:* "El código único {codigo_actual} ha sido actualizado correctamente y se ha registrado la reubicación del sitio {codigo_anterior}."
  * *Contexto de Uso:* Notificación Toast flotante de éxito emitida tras persistir la reubicación y ejecutar la inactivación en cascada sobre el código anterior.

### 7.2 Mensajes de Confirmación (Modal Interactivo)
* **`MSG-SIT-CNF-004`:**
  * *Texto:* "¿Está seguro de asociar el código único {codigo_anterior} como sitio anterior reubicado? Esta acción cambiará automáticamente su estado a Inactivo e Inoperativo."
  * *Contexto de Uso:* Diálogo modal emergente que se dispara preventivamente al pulsar "GUARDAR" cuando el switch de Reubicación se encuentra activo.

### 7.3 Mensajes de Error y Bloqueo
* **`MSG-SIT-ERR-064`:** "Debe seleccionar un código único anterior válido si la opción de reubicación está habilitada." (`RN-SIT-072`).
* **`MSG-SIT-ERR-065`:** "El código único anterior seleccionado no puede ser igual al código único en edición." (`RN-SIT-073`).
* **`MSG-SIT-ERR-066`:** "El código único anterior {codigo_anterior} ya se encuentra registrado como sitio anterior de otra reubicación en el sistema." (`RN-SIT-074`).
* **`MSG-SIT-ERR-067`:** "No se pudo actualizar el estado del código anterior {codigo_anterior}. La operación fue revertida." (`RN-SIT-075`).
* **`MSG-SIT-ERR-009`:** "No cuenta con los permisos requeridos para modificar este campo o sección del sitio." (`RN-SIT-077`).

### 7.4 Mensaje Informativo Contextual
* **`MSG-SIT-INF-007`:**
  * *Texto:* "Codigo único reubicado en: {codigo_receptor}"
  * *Contexto de Uso:* Microtexto fijo situado directamente encima del switch inactivo de Reubicación en el formulario y ficha de consulta del código anterior.

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-SIT-011 @smoke @happy_path
Scenario: Asociación exitosa de reubicación de sitio y cascada de inactividad sobre el anterior
  Given el usuario "calvarado" con rol "Gestor de Despliegue Móvil" y permisos "Editar Codigo Unico" y "Editar Codigo Unico Anterior" ha iniciado sesión
  And accede al módulo de Códigos Únicos en la ruta "/uniquecodes"
  And ubica en la grilla el código receptor "UC00254" en estado "Activo" y operatividad "Operativo"
  And abre el modal de edición mediante la opción "Editar Código" del menú de fila
  When se sitúa en la pestaña "Resumen", sección "ESTACIÓN GENERAL"
  And activa el switch "Reubicación" pasando a "ON"
  Then el sistema despliega de forma dinámica el campo selector "Código unico (Anterior)"
  When el usuario escribe "uc00253" en el buscador predictivo
  Then el sistema despliega sugerencias de autocompletado en tiempo real
  When el usuario selecciona el código coincidente "UC00253"
  And presiona el botón primario "GUARDAR"
  Then el sistema despliega el diálogo modal de confirmación con el mensaje "MSG-SIT-CNF-004"
  When el usuario pulsa el botón "Confirmar" en el modal
  Then el sistema persiste atómicamente la relación de reubicación en base de datos
  And actualiza el código anterior "UC00253" a "Estado Global = Inactivo" y "Operatividad Global = Inoperativo"
  And registra en "UC00253" la trazabilidad de reubicación hacia "UC00254"
  And cierra el modal y emite el Toast de éxito "MSG-SIT-SUC-005"
  And en la grilla principal "UC00253" refleja inmediatamente semáforo rojo de Inactivo y switch de operatividad apagado

@HU-SIT-011 @negative @anti_autorreferencia
Scenario: Bloqueo de auto-selección del código receptor como código anterior
  Given el usuario está editando el código receptor "UC00254" con switch "Reubicación" en "ON"
  When escribe "UC00254" en el campo del selector predictivo "Código unico (Anterior)"
  Then el sistema filtra el listado y no muestra a "UC00254" dentro de las sugerencias
  And si el usuario intenta forzar la inclusión
  Then el sistema bloquea la acción y emite el mensaje "El código único anterior seleccionado no puede ser igual al código único en edición." (MSG-SIT-ERR-065)

@HU-SIT-011 @negative @anti_colision
Scenario: Bloqueo de selección de un código que ya fue reubicado como sitio anterior
  Given el código único "UC00100" ya fue registrado como sitio anterior reubicado en otro sitio
  And el usuario se encuentra editando el código receptor "UC00254" con switch "Reubicación" en "ON"
  When escribe "UC00100" en el selector de código anterior
  Then el sistema no muestra a "UC00100" dentro de las sugerencias disponibles
  And si se intenta enviar el guardado
  Then el backend aborta la transacción y emite el mensaje de error "MSG-SIT-ERR-066"

@HU-SIT-011 @validation @selector_vacio
Scenario: Intento de guardado con switch Reubicación activo y selector vacío
  Given el usuario edita el código receptor "UC00254"
  When activa el switch "Reubicación" a "ON"
  And deja el campo selector "Código unico (Anterior)" sin valor seleccionado
  And hace clic en el botón "GUARDAR"
  Then el sistema no abre el diálogo de confirmación ni guarda los datos
  And resalta el campo selector en color rojo de error
  And muestra el mensaje de validación "Debe seleccionar un código único anterior válido si la opción de reubicación está habilitada." (MSG-SIT-ERR-064)

@HU-SIT-011 @trazabilidad @microtexto_anterior
Scenario: Verificación de microtexto informativo y bloqueo de switch en la ficha del código anterior
  Given la reubicación de "UC00253" hacia "UC00254" ha sido guardada exitosamente
  When un gestor autorizado abre el formulario de edición o la ficha de detalle de "UC00253"
  Then en la sección "ESTACIÓN GENERAL" se observa el "Estado Global" en "Inactivo" y "Operatividad Global" en "Inoperativo"
  And directamente sobre el switch "Reubicación" se visualiza el microtexto fijo "Codigo único reubicado en: UC00254" (MSG-SIT-INF-007)
  And el switch "Reubicación" se encuentra en estado apagado ("OFF") y completamente deshabilitado para evitar manipulaciones
```

---

## 9. Evidencias Visuales y Trazabilidad

### Referencia Visual 01: Modal de Edición del Código Receptor (`UC00254`)
* **Archivo local:** `assets/codigo_unico_reubicado_1.png`
* **Descripción Funcional:** Vista del formulario modal de edición para el sitio receptor `UC00254` en pestaña Resumen, exhibiendo el switch "Reubicación" activo (`ON`), el selector "Código unico (Anterior)" poblado con `UC00253`, y el estado del receptor en Activo y Operativo.

### Referencia Visual 02: Detalle de Componente Funcional y Selector React-Select
* **Archivo local:** `assets/codigo_unico_reubicado_2.png`
* **Descripción Funcional:** Acercamiento en alta definición del selector `react-select` mostrando el código seleccionado `UC00253`, los controles de borrado rápido ("x") y la flecha desplegable de búsqueda.

### Referencia Visual 03: Modal de Edición del Código Anterior Tras Guardado (`UC00253`)
* **Archivo local:** `assets/codigo_unico_reubicado_3.png`
* **Descripción Funcional:** Vista del formulario para el código anterior `UC00253` tras la reubicación: Estado Global en Inactivo (rojo), Operatividad Global en Inoperativo (apagado), switch de Reubicación apagado y el microtexto fijo `"Codigo único reubicado en: UC00254"`.

### Referencia Visual 04: Detalle de Etiqueta Informativa de Trazabilidad
* **Archivo local:** `assets/codigo_unico_reubicado_4.png`
* **Descripción Funcional:** Acercamiento de la etiqueta de trazabilidad `"Codigo único reubicado en: UC00254"` situada exactamente encima del switch inactivo de Reubicación.

---

## 10. Glosario de Términos Funcionales del Caso de Uso

* **Código Único Receptor:** Identificador oficial del nuevo emplazamiento o sitio vigente que absorbe las operaciones y cobertura del sitio trasladado, manteniendo su condición activa y operativa.
* **Código Único Anterior (Sitio Sustituido):** Identificador del emplazamiento previo que ha sido desactivado y trasladado, el cual pasa automáticamente a condición inactiva e inoperativa preservando su trazabilidad histórica.
* **Reubicación de Sitio:** Procedimiento operativo y técnico mediante el cual una estación celular es desmontada o reemplazada por un nuevo punto de emisión física.
* **Anti-Autorreferencia Circular:** Validación de integridad que impide que un código pueda asociarse a sí mismo como sitio anterior o receptor.
* **Anti-Colisión de Reubicaciones:** Regla de exclusión que impide que un mismo código anterior pueda ser reubicado hacia múltiples sitios receptores concurrentes.
* **Microtexto Informativo de Trazabilidad:** Mensaje contextual no editable (`MSG-SIT-INF-007`) que expone en la ficha del sitio sustituido el código del sitio receptor que lo absorbió.
