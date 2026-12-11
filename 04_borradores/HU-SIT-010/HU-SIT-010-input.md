---
id: HU-SIT-010
title: Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-038
  - RN-SIT-063
  - RN-SIT-064
  - RN-SIT-065
  - RN-SIT-066
  - RN-SIT-067
  - RN-SIT-068
  - RN-SIT-069
  - RN-SIT-070
  - RN-SIT-071
  - RN-SIT-083
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-24  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada y validada en las especificaciones funcionales y operativas consolidadas.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o puntos que el analista funcional de negocio debe precisar con los usuarios finales.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-010`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras las historias `HU-SIT-001` a `HU-SIT-009`).*
- **Título de la Historia:** Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual  
  *(✅ Título formal alineado con la especificación de negocio y la jerarquía de código rector).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (GESOSIS / HubLean).  
  *(✅ Identificado en el ecosistema operativo de despliegue e inventario de infraestructura móvil).*
- **Módulo Funcional:** Códigos Únicos / Edición de Código Único (Gestión de Códigos Únicos Similares) - Ruta `/uniquecodes` y modal de edición.  
  *(✅ Módulo y rutas web identificados en la navegación operativa).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Operaciones`, `Implementador`, `Reubicador` o `Administrador` que posea la capacidad oficial `"Editar codigos unicos similares"` (`RN-SIT-070`).  
  *(✅ Roles y capacidades oficiales catalogados en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Acción / Necesidad (Quiero):** Vincular uno o varios códigos únicos similares a un código único durante la edición individual y definir cuál de ellos actúa como el código principal que rige sobre el grupo.  
  *(✅ Necesidad operativa consolidada).*
- **Valor / Beneficio (Para):** Eliminar discrepancias operativas, evitar duplicidades de inventario y asegurar que solo el código principal concentre el estado activo y el tráfico operativo, dejando a los homónimos o secundarios en estado inactivo e inoperativo de forma controlada.  
  *(✅ Beneficio de negocio y mitigación de inconsistencias en inventario).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el inventario coexisten códigos únicos que fueron cargados inicialmente a partir de la consolidación de inventarios provenientes de diversas fuentes del área de Integratel hacia una fuente única en Sites Inventory. A lo largo del tiempo, determinados emplazamientos físicos recibieron múltiples códigos únicos por cambios de tecnología (migraciones de 2G/3G a 4G/5G), reubicaciones estructurales o regularizaciones históricas. Para evitar confusiones técnicas sobre qué código cursa el tráfico real, prevenir duplicidades en auditorías y centralizar la gestión de infraestructura, se requiere agrupar estos códigos homónimos o similares e indicar con precisión cuál actúa como el sitio principal activo que rige la operación del conjunto.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El gestor autorizado inicia sesión en la plataforma Sites Inventory.
  2. Ingresa al módulo **Códigos Únicos** (ruta `/uniquecodes`).
  3. Localiza el código único deseado mediante los filtros de búsqueda o la barra interactiva de la grilla principal.
  4. En la columna **Acción**, despliega el menú contextual de tres puntos (`...`) de la fila y selecciona la opción **"Editar código único"** (o "Editar Código").
  5. El sistema valida el permiso RBAC `Editar codigo unico` y abre el modal **"EDITAR CÓDIGO ÚNICO [CÓDIGO]"** precargando los datos vigentes del sitio.

- **Flujo detallado dentro del modal de edición (✅ Entregado):**  
  1. **Navegación inicial:** El usuario se ubica en la pestaña **Resumen**, sección **ESTACIÓN GENERAL**.
  2. **Habilitación de similares:** El usuario activa el toggle switch **"Codigo único similar"** (`ON`).
  3. **Despliegue dinámico:** Al activarlo, el sistema despliega dos controles dependientes:
     - Toggle switch **"Principal"**.
     - Selector múltiple predictivo **"Código único"** (agrupador de códigos similares).
  4. **Configuración de jerarquía (`RN-SIT-065`):**
     - Si activa el switch **"Principal" (ON):** El código único que se está editando se establece como el nodo rector del grupo.
     - Si deja el switch **"Principal" (OFF):** El código en edición permanece como miembro similar secundario sin jerarquía principal.
  5. **Búsqueda y adición de similares (`RN-SIT-063`, `RN-SIT-064`, `RN-SIT-071`):**
     - En el selector múltiple predictivo, el gestor escribe términos de coincidencia para recibir sugerencias en tiempo real.
     - El sistema excluye de las sugerencias al propio código en edición (`RN-SIT-063`) y a cualquier código que ya pertenezca a otro grupo preexistente (`RN-SIT-064`).
     - El usuario selecciona uno o varios códigos coincidentes, visualizándose como etiquetas o chips removibles.
  6. **Confirmación y persistencia (`RN-SIT-066`, `RN-SIT-068`):**
     - El usuario hace clic en el botón primario **"GUARDAR"**.
     - Si el código en edición fue marcado como **Principal**, el sistema presenta el diálogo modal de confirmación `MSG-SIT-CNF-003` alertando sobre el cambio en cascada de los códigos secundarios.
     - Al confirmar, el sistema persiste la vinculación de forma transaccional, cierra el modal y emite el Toast de confirmación `MSG-SIT-SUC-001` (*"El código unico se ha actualizado correctamente."*).
  7. **Desvinculación explícita de cluster (`RN-SIT-083`):**
     - Si el código en edición ya formaba parte de un grupo de similares y el usuario desactiva el switch **"Codigo único similar"** (`OFF`), el sistema interrumpe la acción y despliega el diálogo modal de alerta y confirmación `MSG-SIT-CNF-005` (*"¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados."*).
     - Si el usuario presiona **"Cancelar"**: el toggle permanece encendido (`ON`) y la agrupación se preserva intacta.
     - Si el usuario presiona **"Confirmar"**: el toggle cambia a apagado (`OFF`), los campos dependientes se ocultan y, al presionar **"GUARDAR"**, el backend desvincula el código del grupo emitiendo el Toast de éxito `MSG-SIT-SUC-001`.

- **Paso posterior en la operación y efectos colaterales (✅ Entregado):**  
  1. **Sincronización bidireccional (`RN-SIT-068`):** Todos los códigos seleccionados quedan recíprocamente vinculados al mismo grupo. Si se consulta o edita cualquiera de los códigos secundarios, la relación persiste y refleja la pertenencia al cluster.
  2. **Cascada de inactividad e inoperatividad (`RN-SIT-066`):** De manera automática e inmediata, los códigos secundarios del grupo actualizan su **Estado Global** a `Inactivo` y su **Operatividad Global** a `Inoperativo`.
  3. **Visualización en Grilla Principal (`RN-SIT-069`):** En la grilla de `/uniquecodes`, la columna **"Código Únicos"** muestra el conjunto completo de códigos del grupo asociados a esa fila:
     - El código principal se resalta mediante un badge con relleno azul sólido.
     - Los códigos secundarios se muestran mediante badges con estilo outline (contorno neutro visible y fondo transparente).
  4. **Visualización en Código Secundario / Ficha de Detalle (`RN-SIT-068`, `RN-SIT-069`):**
     - Al abrir el modal de edición de un código secundario, el switch "Principal" se muestra apagado (OFF) y en lugar del selector abierto se renderiza el bloque informativo de solo lectura **"CODIGOS UNICOS SIMILARES"** informando con badge azul cuál es el código principal asignado.
     - En la pantalla de consulta **"DETALLE DE CÓDIGO ÚNICO"** (`HU-SIT-002`), la sección de códigos similares muestra el agrupamiento en modo lectura.
  5. **Reactivación por excepción (`RN-SIT-067`):** Si por contingencia técnica o comercial un gestor requiere activar o hacer operativo un código secundario, podrá editarlo individualmente para modificar sus estados, manteniéndolo vinculado al grupo.
  6. **Efecto de desvinculación atómica (`RN-SIT-083`):** Al guardar la desvinculación, el código único deja de pertenecer a la agrupación, desaparece de la columna "Código Únicos" de sus antiguos miembros y se elimina la referencia en sus fichas de detalle. Si el código desvinculado era el nodo rector ("Principal"), el grupo subsistente queda sin principal hasta que un gestor designe explícitamente un nuevo principal entre los miembros restantes.

- **Premisas de Estado Operativo:**  
  - Todo código único activo o inactivo puede ser asociado a un grupo de similares.
  - La asignación de principalidad impone de forma estricta la condición de inactivo e inoperativo sobre los secundarios en el momento del guardado (`RN-SIT-066`).
  - Solo puede existir un único código principal por grupo a la vez (`RN-SIT-065`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles en Grilla Principal (`/uniquecodes`)

| Elemento / Columna | Tipo de Control | ¿Obligatorio? | Comportamiento en Pantalla | Estado de Auditoría / Definición Pendiente |
| :--- | :--- | :---: | :--- | :--- |
| **Columna "Código Únicos"** | Celda compuesta con Badges | **Sí** | Muestra el código de la fila junto a los demás códigos vinculados al grupo. Resalta el código principal con badge azul sólido y los códigos secundarios con badge outline neutro (`RN-SIT-069`). | ✅ [Dato Entregado]: Evidencia visual 01 confirmada. |
| **Menú Contextual (...)** | Menú desplegable de fila | **Sí** | Muestra la opción *"Editar código único"* únicamente si el usuario cuenta con el permiso `Editar código único` (`RN-SIT-027`). | ✅ [Dato Entregado]: Validado contra matriz RBAC. |

### 3.2 Controles en Modal de Edición ("EDITAR CÓDIGO ÚNICO [CÓDIGO]") - Pestaña Resumen

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | Estado de Auditoría / Definición Pendiente |
| :--- | :--- | :---: | :--- | :--- |
| **Switch "Codigo único similar"** | Toggle Switch interactivo | No | Valor por defecto: Apagado (`OFF`). Si está apagado, los controles subordinados de similares permanecen ocultos. Al encenderlo (`ON`), despliega el switch "Principal" y el multiselect de códigos. Si el código ya formaba parte de un cluster preexistente y el usuario desactiva el switch (`OFF`), el sistema intercepta la acción con el diálogo modal de confirmación `MSG-SIT-CNF-005`. Si confirma, se apaga el switch y se prepara la desvinculación al guardar; si cancela, regresa a `ON` (`RN-SIT-083`). | ✅ [Dato Resuelto / Confirmado]: En el sistema actual (As-Is) no existía advertencia previa. Para el sistema nuevo (To-Be) se define formalmente el modal interactivo de alerta `MSG-SIT-CNF-005`. |
| **Switch "Principal"** | Toggle Switch condicional | No | Visible solo si "Codigo único similar" = `ON`. Si se enciende (`ON`), define al código en edición como nodo rector del grupo (`RN-SIT-065`). Por defecto en edición de nodo nuevo: Apagado (`OFF`). | ✅ [Dato Entregado]: Confirmado. Solo un principal por grupo. |
| **Selector Múltiple "Código único"** | Dropdown multiselección reactivo | **Sí** (si similar = ON) | Despliega buscador predictivo. Permite seleccionar uno o varios códigos mostrándolos como chips con icono de eliminación ("x"). Aplica auto-exclusión (`RN-SIT-063`) y exclusión de grupos preexistentes (`RN-SIT-064`). Exige al menos un código (`RN-SIT-071`). | ✅ [Dato Entregado]: Verificado en referencia 03. |
| **Fieldset "CODIGOS UNICOS SIMILARES"** | Bloque informativo de solo lectura | No | Se presenta cuando se edita o consulta un código secundario. Muestra el badge azul del código principal asignado y los badges outline de los demás similares, sin selector editable abierto. | ✅ [Dato Entregado]: Verificado en referencia 04. |
| **Botón "GUARDAR"** | Botón Primario (Submit) | **Sí** | Valida campos. Si switch Principal = ON, dispara el modal de confirmación `MSG-SIT-CNF-003`. Al aceptar, ejecuta persistencia transaccional, cierra el modal y emite la notificación Toast de éxito `MSG-SIT-SUC-001` (*"El código unico se ha actualizado correctamente."*) o `MSG-SIT-SUC-004`. | ✅ [Dato Entregado]: Confirmado en flujo operativo y validado con evidencia visual 06. |
| **Botón "CANCELAR"** | Botón Secundario | No | Cierra el modal. Si hay cambios pendientes de guardar, solicita confirmación mediante `MSG-SIT-CNF-001`. | ✅ [Dato Entregado]: Estandarizado según lineamientos CoE. |

### 3.3 Controles en Ficha "DETALLE DE CÓDIGO ÚNICO" (`HU-SIT-002`)

| Sección / Componente | Tipo de Control | ¿Obligatorio? | Comportamiento en Pantalla | Estado de Auditoría / Definición Pendiente |
| :--- | :--- | :---: | :--- | :--- |
| **Bloque "Códigos Únicos Similares"** | Ficha informativa de lectura | No | Renderiza el listado de códigos asociados diferenciando visualmente al principal con badge azul sólido y a los secundarios con contorno outline neutro (`RN-SIT-069`). | ✅ [Dato Entregado]: Verificado en referencia visual 05. |

### 3.4 Consideraciones Fuera de Alcance (Out of Scope)

> 🚫 **Fuera de Alcance para esta HU:**
> - Carga masiva o importación por archivo Excel de códigos similares (gobernado de forma independiente en la historia de importación masiva `HU-SIT-006`).
> - Creación de un nuevo código único desde el selector predictivo de similares (la creación formal se realiza en `HU-SIT-003`).
> - Fusión contable o financiera de activos fijos entre sitios del grupo (la agrupación es física, operativa y de inventario lógico).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código de Regla | Nombre de la Regla | Condición Funcional y Comportamiento Esperado | Estado de Auditoría / Qué falta precisar |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | **Situación de un código único** | El estado de un sitio se descompone en `Estado Global` (Activo/Inactivo) y `Operatividad Global` (Operativo/Inoperativo). Ambos atributos son gobernados en cascada al designar un código principal. | ✅ [Dato Entregado]: Regla base del dominio. |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación por Empresa** | El usuario debe poseer sesión válida y pertenecer a un perfil autorizado para consultar y editar el inventario de sitios. | ✅ [Dato Entregado]: Gobernanza de seguridad base. |
| **`RN-SIT-027`** | **Permisos de Edición Granular RBAC** | Evalúa el permiso `Editar código único` para mostrar la acción en la grilla y permitir la modificación de atributos generales. | ✅ [Dato Entregado]: Matriz RBAC consolidada. |
| **`RN-SIT-038`** | **Reversión Condicional de Baja y Códigos Similares** | Establece que en familias taxonómicas de códigos similares, la potestad de revertir una baja de sitio queda reservada exclusivamente al nodo principal (`MSG-SIT-ERR-023`). | ✅ [Dato Entregado]: Consistencia con reglas previas. |
| **`RN-SIT-063`** | **Auto-exclusión en Selección de Códigos Similares** | El selector no debe listar ni permitir seleccionar el mismo código único actualmente en edición (autorreferencia prohibida). Si se fuerza, emite `MSG-SIT-ERR-062`. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-064`** | **Exclusión Mutua de Agrupaciones Preexistentes** | Un código único solo puede pertenecer a un único grupo de similares. El selector filtra códigos ya agrupados. Si colisiona, emite `MSG-SIT-ERR-061`. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-065`** | **Unicidad del Nodo Rector en Agrupación de Similares** | Un grupo de similares solo puede tener un único código principal activo a la vez (`parent = true`). Si se marca Principal en un código, asume la jefatura rectora del cluster. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-066`** | **Cascada Automática de Inactividad e Inoperatividad** | Al guardar un código marcado como Principal, los demás códigos del grupo pasan de forma automática e inmediata a `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`. Previo a persistir, exige confirmación modal `MSG-SIT-CNF-003`. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-067`** | **Modificación Individual y Reactivación por Excepción** | Un gestor puede acceder a la edición individual de un código secundario y modificar su estado u operatividad sin desvincularlo del grupo de similares. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-068`** | **Sincronización Bidireccional y Consistencia Transaccional** | La relación de similares es recíproca y atómica. Al persistir el grupo, todos los miembros reflejan la asociación y reconocen al código principal designado. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-069`** | **Diferenciación Visual de Jerarquía mediante Badges** | En grilla y fichas de detalle: Código Principal = Badge azul sólido; Códigos Secundarios = Badge outline neutro con fondo transparente. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-070`** | **Control de Acceso y Permiso de Códigos Similares** | Requiere el permiso específico `Editar codigos unicos similares` en el JWT. Sin este permiso, los controles permanecen ocultos o en solo lectura (`MSG-SIT-ERR-009`). | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-071`** | **Obligatoriedad de Selección al Habilitar Códigos Similares** | Si el toggle "Codigo único similar" está activo (`ON`), es mandatorio seleccionar al menos un código en el multiselect. De lo contrario, bloquea con `MSG-SIT-ERR-063`. | ✅ [Dato Entregado]: Regla validada en catálogo. |
| **`RN-SIT-083`** | **Confirmación Obligatoria y Desvinculación Explícita de Códigos Similares** | Si un código único asociado a un cluster desactiva el switch "Codigo único similar" (`OFF`), el sistema exige confirmación interactiva mediante modal `MSG-SIT-CNF-005` antes de desvincularlo. Si cancela, el toggle regresa a `ON`. Al persistir, el backend desvincula el código atómicamente y emite notificación de éxito (`MSG-SIT-SUC-001`). | ✅ [Dato Resuelto / Confirmado]: Validación funcional completada por el analista. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-001`:  
    *Texto oficial:* *"El código unico se ha actualizado correctamente."*  
    *Contexto de Uso:* Notificación Toast flotante de confirmación emitida por el sistema tras persistir cualquier actualización individual sobre un código único, incluyendo modificaciones de atributos o desvinculaciones de cluster (evidenciado en captura `assets/toast_actualizado_correctamente_codigo_unico.png`).
  - `MSG-SIT-SUC-004`:  
    *Texto oficial:* *"La configuración del código único {codigo_unico} y su vinculación de similares se guardó exitosamente."*  
    *Contexto de Uso:* Notificación Toast flotante de éxito al persistir la configuración de agrupación en base de datos (`RN-SIT-068`).

- **Mensajes de Confirmación (Modal):**
  - `MSG-SIT-CNF-003`:  
    *Texto oficial:* *"¿Está seguro de guardar la configuración de códigos similares? Al definir este código como Principal, los demás códigos del grupo pasarán automáticamente a estado Inactivo e Inoperativo."*  
    *Contexto de Uso:* Ventana modal de advertencia previa al guardado cuando el switch "Principal" se encuentra activo (`RN-SIT-066`).
  - `MSG-SIT-CNF-005`:  
    *Texto oficial:* *"¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados."*  
    *Contexto de Uso:* Diálogo modal interactivo de alerta y confirmación disparado de forma preventiva al desactivar el switch interactivo "Codigo único similar" (`OFF`) para un código que ya formaba parte de un cluster preexistente (`RN-SIT-083`).

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-061`: *"El código único {codigo_seleccionado} ya pertenece a otro grupo de códigos similares y no puede ser seleccionado."* (`RN-SIT-064`).
  - `MSG-SIT-ERR-062`: *"No es posible vincular el mismo código que se encuentra en edición."* (`RN-SIT-063`).
  - `MSG-SIT-ERR-063`: *"Debe seleccionar al menos un código similar si la opción 'Código único similar' está habilitada."* (`RN-SIT-071`).
  - `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para modificar este campo o sección del sitio."* (`RN-SIT-070`).

- **Definiciones Resueltas por el Analista Funcional:**
  - ✅ **[Dato Resuelto / Confirmado]:** Se confirma que en el sistema actual (As-Is) no existe mensaje de advertencia al apagar el switch "Codigo único similar" (`OFF`) y al guardar únicamente emite el mensaje genérico *"El código unico se ha actualizado correctamente."* (el mismo para cualquier edición de código único, documentado en evidencia visual 06). Para el sistema To-Be se define e implementa obligatoriamente un **mensaje modal de alerta y confirmación (`MSG-SIT-CNF-005`)** previo a la desvinculación, evitando desasociaciones involuntarias de códigos que integran un cluster (`RN-SIT-083`).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Visualización de Grupo de Similares en Grilla Principal
- **Archivo local:** [`assets/listado_codigos_unicos_casos_similares_1.png`](assets/listado_codigos_unicos_casos_similares_1.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Vista de la grilla general de Códigos Únicos (`/uniquecodes`) demostrando la columna "Código Únicos" donde se aprecia el agrupamiento de códigos similares para una misma estación: el código `LI07400` se resalta con badge azul sólido como principal, mientras que `LI07399` se visualiza con badge outline como secundario.
- **Comportamiento esperado en el nuevo sistema:** Reproducir idéntica diferenciación visual mediante componentes Badge accesibles en Angular.

### Referencia Visual 02: Modal de Edición de Código Principal
- **Archivo local:** [`assets/listado_codigos_unicos_casos_similares_2.png`](assets/listado_codigos_unicos_casos_similares_2.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Modal "EDITAR CÓDIGO ÚNICO LI07400" en pestaña Resumen, sección ESTACIÓN GENERAL, mostrando el toggle "Codigo único similar" activo (`ON`), el toggle "Principal" activo (`ON`), y el selector predictivo multiselección con el código secundario asociado `LI07399`.
- **Comportamiento esperado en el nuevo sistema:** Mantener la disposición reactiva y la jerarquía de controles dependientes.

### Referencia Visual 03: Detalle de Controles y Selector Multiselección
- **Archivo local:** [`assets/listado_codigos_unicos_casos_similares_3.png`](assets/listado_codigos_unicos_casos_similares_3.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Acercamiento en alta definición de la sección de controles: switches interactivos "Codigo único similar" y "Principal", junto al campo de entrada con chips removibles para la adición de múltiples códigos similares.
- **Comportamiento esperado en el nuevo sistema:** Implementar componente de multiselección con soporte de teclado, búsqueda debounce de 300ms y eliminación ágil mediante botón "x".

### Referencia Visual 04: Modal de Edición en Código Secundario
- **Archivo local:** [`assets/listado_codigos_unicos_casos_similares_4.png`](assets/listado_codigos_unicos_casos_similares_4.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Modal "EDITAR CÓDIGO ÚNICO LI07399" correspondiente a un nodo secundario, donde el switch "Principal" se encuentra deshabilitado/apagado (`OFF`) y se presenta el contenedor informativo "CODIGOS UNICOS SIMILARES" informando con badge azul que `LI07400` es el nodo principal asignado.
- **Comportamiento esperado en el nuevo sistema:** Evitar la reasignación accidental de principalidad desde un nodo secundario sin confirmación explícita.

### Referencia Visual 05: Ficha Técnica de Consulta de Detalle
- **Archivo local:** [`assets/listado_codigos_unicos_casos_similares_5.png`](assets/listado_codigos_unicos_casos_similares_5.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Pantalla "DETALLE DE CÓDIGO ÚNICO" en modo lectura, donde se aprecian los atributos generales del sitio y el bloque consolidado de códigos similares asociados con sus respectivos badges de jerarquía.
- **Comportamiento esperado en el nuevo sistema:** Integración nativa con la vista de detalle de `HU-SIT-002`.

### Referencia Visual 06: Notificación Toast de Actualización Exitosa de Código Único
- **Archivo local:** [`assets/toast_actualizado_correctamente_codigo_unico.png`](assets/toast_actualizado_correctamente_codigo_unico.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Notificación flotante tipo Toast emitida por el sistema legacy tras ejecutar la acción "GUARDAR" en el modal de edición: *"El código unico se ha actualizado correctamente."*. En el flujo As-Is, no se emite ninguna alerta intermedia al desactivar el switch de similares (`OFF`) y se muestra directamente este toast genérico tras persistir.
- **Comportamiento esperado en el nuevo sistema:** Implementar previamente el diálogo modal preventivo de alerta y confirmación (`MSG-SIT-CNF-005`) al desactivar el switch de un código perteneciente a un cluster (`RN-SIT-083`), manteniendo la emisión del toast de éxito al persistir la transacción.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH actual Sistema Actual (Legacy):** `uniquecodes` y modal contextual de edición.  
- **Jira / Requerimiento Origen:** `REQ-SIT-SIMILAR-001 / JIRA-SIT-1024`.  
- **Flujo Oficial de Proceso:** [`02_contexto/flujos/sites_inventory/edicion_codigos_unicos_similares.md`](../../02_contexto/flujos/sites_inventory/edicion_codigos_unicos_similares.md) (`FLUJO-SIT-CODIGOS-SIMILARES`).  
- **Historias Relacionadas en Sites Inventory:**
  - [`HU-SIT-001`](../HU-SIT-001/HU-SIT-001-input.md): Consulta y Listado de Códigos Únicos (Grilla principal con columna "Código Únicos").
  - [`HU-SIT-002`](../HU-SIT-002/HU-SIT-002-input.md): Consulta de Detalle de Sitio (Ficha de lectura con sección de códigos similares).
  - [`HU-SIT-004`](../HU-SIT-004/HU-SIT-004-input.md): Edición y Actualización de Atributos de Código Único (Formulario base de edición individual).
  - [`HU-SIT-006`](../HU-SIT-006/HU-SIT-006-input.md): Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida (Validación de bajas sobre códigos similares, `RN-SIT-038`).
- **Figma / Diseño UX To-Be:** *(⚠️ Pendiente de validación final por el equipo de diseño de interfaces)*.
