---
id: HU-SIT-010
title: "Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-010 -- Especificación Funcional: Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-010
* **Título:** Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual
* **Épica:** Gestión y Consulta Individual de Códigos Únicos (HL-SIT-001)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_codigos_unicos`
* **Dependencias Compartidas:** `usuarios` (Autenticación y RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado), HU-SIT-002 (Detalle de Sitio), HU-SIT-004 (Edición y Actualización de Atributos)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-06  
* **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario conforme a los roles operativos del sistema (Operaciones, Implementador, Reubicador, Administrador) con capacidad "Editar codigos unicos similares" (`RN-SIT-070`) según matriz RBAC. Resto de secciones preservadas íntegramente.

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-02 | Carlos Alvarado (Analista Funcional) | Versión inicial oficial consolidada: vinculación de similares, nodo rector principal, cascada de inactividad, prevención de autorreferencia/colisión, modal preventivo de desvinculación MSG-SIT-CNF-005 y diferenciación visual por badges. |
| **1.0.1** | 2026-10-06 | Integratel / QA | Homologación de roles operativos RBAC (Operaciones, Implementador, Reubicador, Administrador) y alineación formal con permisos del catálogo. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En el inventario coexisten códigos únicos que provienen de migraciones históricas, regularizaciones y consolidación de diversas fuentes del área de Integratel hacia Sites Inventory. Determinados emplazamientos físicos concentran múltiples códigos únicos originados por evolución tecnológica (2G/3G a 4G/5G) o regularizaciones estructurales. Sin una jerarquía explícita de agrupación:
* Se generan duplicidades en auditorías operativas y reportes de cobertura.
* Se presentan discrepancias operativas sobre qué código cursa el tráfico comercial y sostiene los activos vigentes.
* Los gestores carecen de un mecanismo unificado para inactivar sitios homónimos sin alterar la historia operativa del emplazamiento.

### 2.2 Solución Propuesta
Habilitar en el modal de edición individual de Código Único (pestaña Resumen, sección Estación General) la capacidad de:
1. Agrupar códigos similares mediante un selector predictivo múltiple con chips interactivos.
2. Designar a uno de los miembros como Código Principal (nodo rector), lo que desencadena de forma inmediata y automática la transición a estado "Inactivo" y operatividad "Inoperativo" sobre todos los demás códigos secundarios del grupo.
3. Prevenir de forma proactiva desvinculaciones involuntarias mediante un diálogo modal de alerta preventiva (MSG-SIT-CNF-005) si un código ya agrupado apaga la opción de similares.
4. Diferenciar visualmente la jerarquía en la grilla principal y fichas de detalle mediante etiquetas con código de color (azul sólido para el Principal y contorno neutro transparente para los Secundarios).

### 2.3 Valor de Negocio y KPIs de Impacto
* **Integridad del Inventario Físico:** Reducción al 0% de sitios homónimos concurrentemente activos con tráfico duplicado.
* **Eficiencia Operativa:** Disminución del 90% en el tiempo dedicado a regularizar manualmente códigos secundarios tras una modernización tecnológica.
* **Seguridad de Datos:** Eliminación de desvinculaciones accidentales gracias a la confirmación interactiva previa.

---

## 3. Actores y Permisos (RBAC)

| Actor / Rol de Negocio | Permiso Específico (Scope JWT) | Nivel de Acceso | Comportamiento en Interfaz |
| :--- | :--- | :--- | :--- |
| **Operaciones / Implementador / Reubicador / Administrador** | `sites:uniquecodes:edit-similar` | Control Total de Agrupación | Visualiza y opera los switches interactivos de similares y principal, busca en el multiselect y guarda cambios. |
| **Gestor Operativo / Consulta** | `sites:uniquecodes:read` | Solo Lectura | Visualiza badges en grilla y detalle. En edición no puede modificar la agrupación de similares. |
| **Usuario sin permisos** | Ninguno | Sin Acceso | No visualiza la opción de edición en la grilla (denegación silenciosa). |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Gestión de Códigos Similares"]) --> step_grid["1. Ubicar Código Único en Grilla (/uniquecodes)"]
    step_grid --> step_menu["2. Menú de fila (...) -> Seleccionar 'Editar código único'"]
    step_menu --> val_rbac{"¿Cuenta con permiso 'Editar codigos unicos similares'?"}
    
    val_rbac -- "No" --> step_readonly["Mostrar controles de similares en Solo Lectura u Ocultos"]
    val_rbac -- "Sí" --> step_modal["3. Modal 'EDITAR CÓDIGO ÚNICO' (Pestaña Resumen)"]
    
    step_modal --> step_check_state{"¿Código ya pertenecía a un cluster?"}
    
    step_check_state -- "Sí y desactiva Switch" --> step_confirm_unlink["⚠️ Modal preventivo de desvinculación (MSG-SIT-CNF-005)"]
    step_confirm_unlink --> dec_unlink{"¿Usuario confirma desvinculación?"}
    dec_unlink -- "Cancelar" --> step_keep_on["Revertir switch a ON y mantener agrupación"]
    dec_unlink -- "Confirmar" --> step_prepare_unlink["Apagar switch a OFF y ocultar controles subordinados"]
    step_prepare_unlink --> step_save_unlink["Guardar cambios: Desvincular código del cluster"]
    step_save_unlink --> step_toast_success["Toast de éxito: 'El código unico se ha actualizado correctamente.'"]
    
    step_check_state -- "Configuración / Edición Normal" --> step_toggle_sim["4. Activar switch 'Codigo único similar' (ON)"]
    step_toggle_sim --> step_role_config{"¿Marcar switch 'Principal' (ON)?"}
    
    step_role_config -- "Sí (ON)" --> step_set_principal["Asignar código en edición como Nodo Rector del grupo"]
    step_role_config -- "No (OFF)" --> step_set_secundario["Asignar código en edición como Miembro Secundario"]
    
    step_set_principal --> step_multiselect["5. Escribir y seleccionar códigos en selector predictivo"]
    step_set_secundario --> step_multiselect
    
    step_multiselect --> val_autoexclusion{"¿Código seleccionado es el mismo en edición?"}
    val_autoexclusion -- "Sí" --> err_self["Bloqueo inmediato: 'No es posible vincular el mismo código que se encuentra en edición' (MSG-SIT-ERR-062)"]
    val_autoexclusion -- "No" --> val_cluster_existente{"¿Código seleccionado pertenece a otro grupo previo?"}
    
    val_cluster_existente -- "Sí" --> err_cluster["Bloqueo inmediato: 'El código único ya pertenece a otro grupo...' (MSG-SIT-ERR-061)"]
    val_cluster_existente -- "No" --> step_add_chip["Agregar código como chip removible en selector"]
    
    step_add_chip --> step_click_guardar["6. Hacer clic en botón 'GUARDAR'"]
    step_click_guardar --> val_min_one{"¿Selector tiene al menos 1 código similar?"}
    val_min_one -- "No" --> err_empty["Bloqueo de validación: MSG-SIT-ERR-063"]
    val_min_one -- "Sí" --> val_is_principal{"¿Switch Principal está en ON?"}
    
    val_is_principal -- "Sí" --> step_confirm_cascade["7. Modal de advertencia de cascada (MSG-SIT-CNF-003)"]
    step_confirm_cascade --> dec_cascade{"¿Usuario confirma cascada?"}
    dec_cascade -- "Cancelar" --> step_modal
    dec_cascade -- "Aceptar" --> step_persist_cascade["8. Persistir cluster y pasar secundarios a Inactivo / Inoperativo"]
    
    val_is_principal -- "No" --> step_persist_normal["8. Persistir asociación de similares manteniendo estados"]
    
    step_persist_cascade --> step_toast_success
    step_persist_normal --> step_toast_success
    step_toast_success --> step_refresh_views["9. Refrescar Grilla y Ficha de Detalle con Badges (Azul y Outline)"]
    step_refresh_views --> end_node(["🔴 Fin: Configuración de Similares Consolidada"])
```

---

## 5. Especificación Detallada del Proceso y Comportamiento de Interfaz

### 5.1 Grilla General de Códigos Únicos (`/uniquecodes`)
* **Columna "Código Únicos":**
  * Presenta de forma agrupada los códigos asociados a la estación del registro.
  * **Código Principal:** Se resalta visualmente mediante una etiqueta sólida de color azul (`badge-primary`).
  * **Códigos Secundarios:** Se muestran mediante etiquetas con fondo transparente y contorno neutro visible (`badge-outline`).
  * Al hacer clic sobre cualquier etiqueta de la celda, el sistema no redirige abruptamente, sino que permite filtrar o inspeccionar el grupo relacionado.
* **Menú Contextual de Fila (`...`):**
  * Opción "Editar código único" visible únicamente para usuarios con permiso de edición.

### 5.2 Modal de Edición Individual ("EDITAR CÓDIGO ÚNICO [CÓDIGO]") - Pestaña Resumen
Ubicado en la pestaña **Resumen**, sección superior **ESTACIÓN GENERAL**:

| Control de Pantalla | Tipo de Elemento | Estado Inicial | Comportamiento Dinámico | Regla Asociada |
| :--- | :--- | :--- | :--- | :--- |
| **Switch "Codigo único similar"** | Toggle Switch interactivo | `OFF` (si no tiene) / `ON` (si tiene) | Al encenderse (`ON`), despliega el switch "Principal" y el multiselect. Si ya tenía grupo y se apaga (`OFF`), dispara el modal de confirmación `MSG-SIT-CNF-005`. | RN-SIT-083 |
| **Switch "Principal"** | Toggle Switch condicional | `OFF` | Visible únicamente si "Codigo único similar" está en `ON`. Si se enciende, postula al código actual como nodo rector del cluster. | RN-SIT-065 |
| **Selector Múltiple "Código único"** | Campo predictivo con chips | Vacío | Permite escribir letras o números para buscar códigos sugeridos. Cada código seleccionado se muestra como un chip con icono de cierre ("x") para eliminación rápida. | RN-SIT-063, RN-SIT-064, RN-SIT-071 |
| **Contenedor "CODIGOS UNICOS SIMILARES"** | Bloque informativo de solo lectura | Oculto | Si se edita un código que es miembro secundario de un grupo, el selector abierto no se muestra; en su lugar aparece este bloque destacando el código principal en badge azul y los secundarios en badge outline. | RN-SIT-068, RN-SIT-069 |
| **Botón "GUARDAR"** | Botón Primario de acción | Habilitado | Valida obligatoriedad de al menos 1 código similar (`RN-SIT-071`). Si "Principal" = `ON`, despliega el modal `MSG-SIT-CNF-003`. Al confirmar, persiste y emite Toast `MSG-SIT-SUC-001`. | RN-SIT-066 |
| **Botón "CANCELAR"** | Botón Secundario | Habilitado | Cierra el modal. Si hubo cambios sin guardar, solicita confirmación mediante `MSG-SIT-CNF-001`. | Lineamiento UX |

### 5.3 Lógica Poka-Yoke de Desvinculación Explícita (RN-SIT-083)
Cuando un código único ya forma parte de un cluster preexistente y el operador hace clic para apagar el switch "Codigo único similar" (`OFF`):
1. La interfaz intercepta el evento antes de ejecutar cualquier cambio en memoria.
2. Despliega el diálogo modal interactivo de advertencia:
   * **Título:** Desactivar Códigos Similares
   * **Mensaje:** "¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados." (`MSG-SIT-CNF-005`).
   * **Acciones:** Botón "Cancelar" (mantiene el switch en `ON` y no altera nada) y Botón "Confirmar" (pasa el switch a `OFF`, oculta controles subordinados y programa la desvinculación para el momento de presionar "GUARDAR").
3. Al presionar "GUARDAR", el sistema desvincula el código del grupo, elimina las referencias en los demás miembros y emite el Toast de éxito "El código unico se ha actualizado correctamente." (`MSG-SIT-SUC-001`).

### 5.4 Comportamiento en Ficha de Detalle de Sitio (`HU-SIT-002`)
* La sección **Códigos Únicos Similares** se presenta en modo lectura, exhibiendo todos los códigos del grupo diferenciados con badges (azul para Principal, outline para Secundarios), permitiendo a cualquier gestor con rol de consulta entender la topología operativa del emplazamiento.

---

## 6. Reglas de Negocio Vinculadas

| Código de Regla | Denominación Oficial | Descripción Funcional | Tipo de Regla | Mensaje Vinculado |
| :--- | :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | Situación de un Código Único | El estado operativo se descompone en Estado Global (Activo/Inactivo) y Operatividad Global (Operativo/Inoperativo). Ambos son modificados en cascada por la asignación rectora. | Validación de Estado | N/A |
| **`RN-SIT-005`** | Permisos de Acceso y Segregación | El usuario debe contar con credenciales válidas y perfil operativo para acceder al inventario de sitios. | Seguridad | MSG-SIT-ERR-009 |
| **`RN-SIT-027`** | Permisos de Edición Granular RBAC | Requiere permiso de edición individual para abrir el modal de actualización de atributos. | Autorización | MSG-SIT-ERR-009 |
| **`RN-SIT-038`** | Reversión de Baja en Códigos Similares | En un cluster de similares, la potestad de revertir una fecha de baja queda reservada de forma exclusiva al código principal. | Integridad de Ciclo | MSG-SIT-ERR-023 |
| **`RN-SIT-063`** | Auto-exclusión en Selección de Similares | El selector predictivo no debe permitir seleccionar el mismo código en edición (autorreferencia prohibida). | Integridad Referencial | MSG-SIT-ERR-062 |
| **`RN-SIT-064`** | Exclusión de Clusters Preexistentes | Un código único solo puede pertenecer a un único grupo de similares. El selector filtra códigos agrupados previamente. | Consistencia Relacional | MSG-SIT-ERR-061 |
| **`RN-SIT-065`** | Unicidad del Nodo Rector | Un grupo solo puede tener un único código principal activo a la vez (`parent = true`). | Jerarquía Estructural | N/A |
| **`RN-SIT-066`** | Cascada Automática de Inactividad e Inoperatividad | Al designar un código como Principal, los demás miembros pasan automáticamente a Inactivo e Inoperativo, previa confirmación modal. | Transición en Cascada | MSG-SIT-CNF-003 |
| **`RN-SIT-067`** | Reactivación por Excepción de Secundarios | La asignación automática de inactividad no bloquea la edición individual posterior de un código secundario si se requiere reactivarlo sin desvincularlo del grupo. | Flexibilidad Operativa | N/A |
| **`RN-SIT-068`** | Sincronización Bidireccional y Consistencia | La relación de similares es bidireccional y recíproca. Todos los miembros reconocen la pertenencia al cluster y al principal asignado. | Integridad Transaccional | MSG-SIT-SUC-004 |
| **`RN-SIT-069`** | Diferenciación Visual mediante Badges | Código Principal se renderiza con badge azul sólido; Códigos Secundarios con badge outline neutro de fondo transparente. | Especificación Visual | N/A |
| **`RN-SIT-070`** | Permiso para Gestión de Códigos Similares | Requiere el permiso específico `Editar codigos unicos similares` en el token de seguridad para interactuar con los controles de similares. | Seguridad RBAC | MSG-SIT-ERR-009 |
| **`RN-SIT-071`** | Obligatoriedad al Habilitar Similares | Si el switch de similares está en `ON`, es mandatorio seleccionar al menos un código similar en el multiselect antes de guardar. | Validación de Formulario | MSG-SIT-ERR-063 |
| **`RN-SIT-083`** | Confirmación Obligatoria y Desvinculación Explícita | Si un código agrupado desactiva el switch de similares (`OFF`), el sistema exige confirmación interactiva mediante modal preventivo antes de desvincularlo. | Poka-Yoke / Validación | MSG-SIT-CNF-005 |

---

## 7. Catálogo de Mensajes e Interacciones de Usuario

### 7.1 Mensajes de Notificación Toast (Flotantes)
* **`MSG-SIT-SUC-001`:**
  * *Texto:* "El código unico se ha actualizado correctamente."
  * *Disparador:* Notificación estándar tras persistir cualquier actualización individual sobre un código único, incluyendo modificaciones de atributos o desvinculaciones de cluster.
* **`MSG-SIT-SUC-004`:**
  * *Texto:* "La configuración del código único {codigo_unico} y su vinculación de similares se guardó exitosamente."
  * *Disparador:* Notificación alternativa de éxito tras formalizar una vinculación o reestructuración de cluster.

### 7.2 Mensajes de Confirmación (Modales Interactivos)
* **`MSG-SIT-CNF-003`:**
  * *Texto:* "¿Está seguro de guardar la configuración de códigos similares? Al definir este código como Principal, los demás códigos del grupo pasarán automáticamente a estado Inactivo e Inoperativo."
  * *Disparador:* Ventana modal previa al guardado cuando el switch "Principal" está en estado `ON`.
* **`MSG-SIT-CNF-005`:**
  * *Texto:* "¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados."
  * *Disparador:* Diálogo modal preventivo que se despliega inmediatamente al cambiar el switch "Codigo único similar" de `ON` a `OFF` en un código que ya formaba parte de un cluster preexistente.

### 7.3 Mensajes de Error y Bloqueo
* **`MSG-SIT-ERR-061`:** "El código único {codigo_seleccionado} ya pertenece a otro grupo de códigos similares y no puede ser seleccionado."
* **`MSG-SIT-ERR-062`:** "No es posible vincular el mismo código que se encuentra en edición."
* **`MSG-SIT-ERR-063`:** "Debe seleccionar al menos un código similar si la opción 'Código único similar' está habilitada."
* **`MSG-SIT-ERR-009`:** "No cuenta con los permisos requeridos para modificar este campo o sección del sitio."

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-SIT-010 @smoke @happy_path
Scenario: Vinculación exitosa de códigos similares estableciendo código actual como Principal
  Given el usuario "calvarado" con rol "Gestor de Despliegue Móvil" y permiso "Editar codigos unicos similares" ha iniciado sesión
  And accede al módulo de Códigos Únicos en la ruta "/uniquecodes"
  And abre el modal de edición para el código único "LI07400"
  When se posiciona en la pestaña "Resumen", sección "ESTACIÓN GENERAL"
  And activa el switch "Codigo único similar" pasando a "ON"
  And activa el switch "Principal" pasando a "ON"
  And escribe "LI07399" en el selector predictivo y selecciona la sugerencia
  And observa que "LI07399" se agrega como un chip removible
  And hace clic en el botón primario "GUARDAR"
  Then el sistema despliega el diálogo modal de confirmación con el mensaje "MSG-SIT-CNF-003"
  When el usuario pulsa el botón "Aceptar" en el modal
  Then el sistema guarda la configuración transaccionalmente
  And actualiza automáticamente el estado global de "LI07399" a "Inactivo" y su operatividad a "Inoperativo"
  And cierra el modal de edición y muestra el Toast de éxito "El código unico se ha actualizado correctamente."
  And en la grilla principal la fila de "LI07400" muestra en la columna "Código Únicos" a "LI07400" con badge azul sólido y a "LI07399" con badge outline neutro

@HU-SIT-010 @negative @anti_autorreferencia
Scenario: Bloqueo de auto-selección del código en edición en el multiselect
  Given el usuario está editando el código único "LI07400" con switch "Codigo único similar" en "ON"
  When escribe "LI07400" en el campo del selector predictivo múltiple
  Then el sistema filtra automáticamente el texto y no muestra a "LI07400" dentro de las sugerencias
  And si el usuario intenta forzar la inclusión mediante el teclado
  Then el sistema bloquea la acción y emite el mensaje de error "No es posible vincular el mismo código que se encuentra en edición." (MSG-SIT-ERR-062)

@HU-SIT-010 @negative @anti_colision
Scenario: Bloqueo de selección de un código que ya pertenece a otro cluster de similares
  Given existe un grupo de similares conformado por los códigos "LI00010" (Principal) y "LI00011" (Secundario)
  And el usuario se encuentra editando el código único independiente "LI07400" con switch "Codigo único similar" en "ON"
  When escribe "LI00011" en el selector predictivo de similares
  Then el sistema no lista a "LI00011" en las sugerencias disponibles
  And si por concurrencia el usuario intenta agregarlo
  Then el sistema bloquea el guardado emitiendo el mensaje de error "MSG-SIT-ERR-061"

@HU-SIT-010 @validation @selector_vacio
Scenario: Intento de guardado con switch de similares activo y selector vacío
  Given el usuario se encuentra editando el código único "LI07400"
  When activa el switch "Codigo único similar" a "ON"
  And no selecciona ningún código en el selector múltiple (cero chips agregados)
  And presiona el botón "GUARDAR"
  Then el sistema no abre el diálogo de confirmación ni persiste los datos
  And resalta el campo selector en color rojo de error
  And muestra el mensaje de validación "Debe seleccionar al menos un código similar si la opción 'Código único similar' está habilitada." (MSG-SIT-ERR-063)

@HU-SIT-010 @poka_yoke @desvinculacion_cancelada
Scenario: Cancelación de la desvinculación de un código que integra un cluster
  Given el código único "LI07399" forma parte de un grupo de similares junto a "LI07400"
  When el usuario abre el modal de edición de "LI07399"
  And apaga el switch "Codigo único similar" pasando de "ON" a "OFF"
  Then el sistema interrumpe la acción y despliega el modal interactivo de advertencia con el mensaje "MSG-SIT-CNF-005"
  When el usuario presiona el botón "Cancelar"
  Then el modal interactivo se cierra
  And el switch "Codigo único similar" regresa automáticamente a la posición "ON"
  And los datos de agrupación permanecen intactos

@HU-SIT-010 @poka_yoke @desvinculacion_confirmada
Scenario: Confirmación y guardado de la desvinculación de un código perteneciente a un cluster
  Given el código único "LI07399" forma parte de un grupo de similares junto a "LI07400"
  When el usuario abre el modal de edición de "LI07399"
  And apaga el switch "Codigo único similar" pasando de "ON" a "OFF"
  Then el sistema despliega el modal interactivo de advertencia con el mensaje "MSG-SIT-CNF-005"
  When el usuario presiona el botón "Confirmar"
  Then el modal interactivo se cierra y el switch queda en posición "OFF"
  And los selectores dependientes se ocultan de la interfaz
  When el usuario presiona el botón "GUARDAR"
  Then el sistema desvincula atómicamente a "LI07399" del grupo en base de datos
  And cierra el modal de edición emitiendo la notificación Toast "El código unico se ha actualizado correctamente." (MSG-SIT-SUC-001)
  And en la grilla principal "LI07399" ya no muestra badges de similares en su columna

@HU-SIT-010 @excepcion @reactivacion_secundario
Scenario: Reactivación por excepción de un código secundario manteniendo la pertenencia al grupo
  Given el código único "LI07399" es secundario en el grupo de "LI07400" y se encuentra en estado "Inactivo" e "Inoperativo"
  When un gestor autorizado abre el modal de edición de "LI07399"
  And modifica su campo "Estado Global" a "Activo" y su "Operatividad Global" a "Operativo"
  And mantiene el switch "Codigo único similar" en "ON"
  And presiona el botón "GUARDAR"
  Then el sistema actualiza el estado y operatividad de "LI07399" a condición activa
  And mantiene la vinculación al grupo de similares sin modificar el rol principal de "LI07400"
  And emite la notificación Toast "El código unico se ha actualizado correctamente."
```

---

## 9. Evidencias Visuales y Trazabilidad

### Referencia Visual 01: Visualización de Grupo de Similares en Grilla Principal
* **Archivo local:** `assets/listado_codigos_unicos_casos_similares_1.png`
* **Descripción Funcional:** Grilla de inventario en `/uniquecodes` exhibiendo la columna "Código Únicos" donde conviven `LI07400` resaltado en badge azul sólido (Principal) y `LI07399` en badge outline neutro (Secundario).

### Referencia Visual 02: Modal de Edición de Código Principal
* **Archivo local:** `assets/listado_codigos_unicos_casos_similares_2.png`
* **Descripción Funcional:** Modal de edición para el sitio rector `LI07400` en pestaña Resumen, mostrando switches "Codigo único similar" en `ON`, "Principal" en `ON` y selector con chip del código secundario `LI07399`.

### Referencia Visual 03: Detalle de Controles y Selector Multiselección
* **Archivo local:** `assets/listado_codigos_unicos_casos_similares_3.png`
* **Descripción Funcional:** Vista en acercamiento de la disposición de switches interactivos y la caja de texto predictiva con chips removibles para la agregación de múltiples similares.

### Referencia Visual 04: Modal de Edición en Código Secundario
* **Archivo local:** `assets/listado_codigos_unicos_casos_similares_4.png`
* **Descripción Funcional:** Modal de edición para el nodo secundario `LI07399`, donde el switch "Principal" permanece inactivo (`OFF`) y se despliega el bloque informativo de solo lectura "CODIGOS UNICOS SIMILARES" señalando a `LI07400` como principal.

### Referencia Visual 05: Ficha Técnica de Consulta de Detalle
* **Archivo local:** `assets/listado_codigos_unicos_casos_similares_5.png`
* **Descripción Funcional:** Pantalla de consulta de detalle (`HU-SIT-002`) en modo lectura exhibiendo la sección consolidada de códigos similares con sus etiquetas de jerarquía.

### Referencia Visual 06: Notificación Toast de Actualización Exitosa
* **Archivo local:** `assets/toast_actualizado_correctamente_codigo_unico.png`
* **Descripción Funcional:** Notificación flotante Toast emitida tras presionar "GUARDAR": *"El código unico se ha actualizado correctamente."*. En el sistema nuevo To-Be, previo a este toast, se incorpora el modal interactivo `MSG-SIT-CNF-005` ante desvinculaciones.

---

## 10. Glosario de Términos Funcionales del Caso de Uso

* **Código Único:** Identificador alfanumérico unívoco de un emplazamiento o estación de telecomunicaciones en el inventario.
* **Códigos Únicos Similares (Cluster):** Agrupación lógica de códigos únicos que corresponden a una misma ubicación física pero que fueron creados por evoluciones tecnológicas o regularizaciones de fuentes del área de Integratel.
* **Código Principal (Nodo Rector):** Miembro único del grupo que ostenta la condición de sitio rector (`parent = true`), concentrando el tráfico comercial, la operatividad y la representación oficial del emplazamiento.
* **Código Secundario (Miembro Homónimo):** Código perteneciente al grupo que acompaña al principal y que, por regla de negocio, pasa a condición inactiva e inoperativa para evitar duplicidades de inventario.
* **Auto-exclusión:** Mecanismo de validación que impide que un código pueda seleccionarse a sí mismo como similar (anti-autorreferencia).
* **Desvinculación Explícita:** Acción controlada mediante la cual un código único abandona un cluster preexistente, requiriendo confirmación preventiva obligatoria para evitar desafiliaciones accidentales.
* **Badge (Etiqueta de Jerarquía):** Componente visual de interfaz que permite identificar de un vistazo si un código es Principal (azul sólido) o Secundario (outline transparente).
