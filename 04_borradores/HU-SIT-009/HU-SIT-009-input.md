---
id: HU-SIT-009
title: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-056
  - RN-SIT-057
  - RN-SIT-058
  - RN-SIT-059
  - RN-SIT-060
  - RN-SIT-061
  - RN-SIT-062
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-21  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador o verificada en la evidencia técnica de pantalla y controlador legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-009`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001` a `HU-SIT-008`).*
- **Título de la Historia:** Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue  
  *(✅ Título formal homologado según alcance operativo).*
- **Epic:** Operaciones Masivas y Actualización en Lote de Códigos Únicos  
  *(✅ Módulo macro de administración y regularización masiva de inventario).*
- **Dominio:** `sites_inventory`  
  *(✅ Bounded context de gestión y control de inventario de infraestructura pasiva y activa).*
- **Bounded Context:** `gestion_codigos_unicos`  
  *(✅ Subdominio de gestión del catálogo maestro de códigos únicos e inventario de sitios).*
- **Sistema Origen (Legacy):** Sites Inventory.  
  *(✅ Identificado en el controlador backend y en las pantallas operativas).*
- **Módulo Funcional:** Códigos Únicos > Importador Masivo (Capa de Ciclo de Vida de Despliegue y Estaciones sobre el Motor Base `HU-SIT-005`).  
  *(✅ Módulo verificado en la estructura de navegación y arquitectura de componentes).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Implementador` (o `Despliegue Implementador`), `Planning`, `Operaciones` o `Administrador` facultado para la administración masiva de hitos de obra, puesta en servicio (P.E.S.), truncos y leyendas de estación.  
  *(✅ Roles y perfiles oficiales definidos en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Perfil y Rol Autorizado en el Negocio (RBAC):**  
  * Rol / Perfil: `Implementador / Despliegue` (autorizado formalmente para gestionar hitos de obras, PES y truncos de sitios). *(✅ Confirmado).*  
  *(✅ [Dato Confirmado]: Resuelto en historias previas: Se permite la asignación y combinación concurrente de múltiples roles/perfiles para un mismo usuario (ej: `Implementador`, `Planning`, `Operaciones`, `Administrador` con control total). Los privilegios son acumulativos mediante la agregación de roles y scopes en el token JWT/claims de sesión).*
- **Acción / Necesidad (Quiero):** Importar en bloque archivos estructurados (Excel `.xlsx` o CSV `.csv`) para actualizar masivamente el estado del requerimiento de alta de despliegue, la Fecha Puesta en Servicio (PES), la Fecha de Trunco y los datos de inspección técnica de múltiples códigos únicos en una única transacción de lote, aplicando validaciones cruzadas de coherencia de ciclo de vida antes de su persistencia.  
  *(✅ Enunciado operativo homologado).*
- **Valor / Beneficio (Para):** Alinear la entrada en operación comercial de las estaciones celulares con el inventario oficial, formalizar el cierre o cancelación de proyectos de despliegue en campo, certificar la puesta en servicio ante las áreas de Operaciones y Mantenimiento, y evitar inconsistencias de sitios activos que mantengan proyectos truncos pendientes.  
  *(✅ Beneficio de calidad de inventario, gobierno de red y eficiencia operativa confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La expansión y despliegue de infraestructura celular móvil requiere coordinar hitos constructivos, instalaciones de radio y formalizaciones de encendido comercial entre las áreas de Despliegue, Operaciones y Mantenimiento. Cuando una estación celular concluye su instalación física e inicia la radiación de tráfico comercial, se requiere registrar formalmente su hito de Puesta en Servicio (PES). De manera análoga, si un proyecto de despliegue es cancelado, desestimado por inviabilidad técnica o rechazado municipalmente, debe asentarse formalmente la condición de Trunco de Implementación o Trunco en Búsqueda y Saneamiento (BYS).  
  Efectuar estas actualizaciones sitio por sitio mediante la ficha técnica individual genera retrasos en la regularización masiva de proyectos concluidos e inconsistencias en los reportes ejecutivos de cobertura. Esta historia implementa la lógica de negocio y validación de coherencia de ciclo de vida para la opción **"Leyenda de estación"** del selector "¿Qué vas a actualizar?" del motor masivo (`HU-SIT-005`), gobernando las siguientes restricciones operativas:
  1. **Precondición Mandatoria de Infraestructura:** El Código Único a procesar debe contar obligatoriamente con al menos una estación celular física (EBC o HBTS) activa registrada en el inventario. Sitios sin estaciones vinculadas o que pertenezcan a procesos preliminares de Búsqueda y Saneamiento (BYS) son rechazados.
  2. **Transición a "Finalizado Implementación":**
     - Es mandatorio ingresar una Fecha Puesta en Servicio (PES) válida.
     - Está terminantemente prohibido ingresar o mantener registrada una Fecha de Trunco previa o en archivo.
     - Certifica que la obra civil e instalación de radio está concluida y radiando tráfico comercial.
  3. **Transición a "Trunco Implementación" o "Trunco BYS":**
     - Es mandatorio ingresar una Fecha de Trunco válida.
     - Está terminantemente prohibido ingresar una Fecha Puesta en Servicio.
     - Si el sitio registraba previamente una Fecha PES en el inventario, se bloquea la transición a trunco (salvo anulación explícita previa con `'NULL'`).
     - Si el sitio registra una Fecha de Baja Global previa en el inventario, se bloquea la operación para evitar sobreescritura de desmantelamientos.
  4. **Estados de Despliegue Iniciales o En Curso (Diseño, Obras, etc.):**
     - No se permite consignar ni Fecha Puesta en Servicio ni Fecha Trunco activas, garantizando que fases preliminares no ostenten hitos terminales anticipados.
  5. **Inspección Técnica Asociada:**
     - Si se actualiza el estado de requerimiento o las fechas de servicio/trunco, los campos Tipo de Inspección y Fecha de Inspección son estrictamente mandatorios para avalar técnicamente el cambio.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El Gestor de Despliegue autenticado accede al portal Sites Inventory y verifica que su sesión mantenga el rol `Despliegue`.
  2. En el menú de navegación lateral, despliega la sección **"CÓDIGO UNICOS"** y pulsa **"IMPORTADOR MASIVO"** (`HU-SIT-005`).
  3. En la pantalla del **Paso 1 ("Importar archivo")**, despliega el selector **"¿Qué vas a actualizar?"** y escoge la opción **"Leyenda de estación"**.
  4. Presiona **"DESCARGAR PLANTILLA BASE"** para obtener el archivo Excel con las cabeceras oficiales homologadas y, voluntariamente, **"DESCARGAR CATALOGOS"** para consultar los estados de requerimiento y tipos de inspección permitidos.
  5. Selecciona el archivo completado (`.xlsx` o `.csv`, con tamaño menor o igual a 1,000 KB / 1 MB o hasta 15,000 filas conforme al motor base `HU-SIT-005`) y presiona **"CONTINUAR"**.

- **Flujo Secuencial de la Casuística en el Asistente Masivo (Wizard) (✅ Entregado):**  
  - **Paso 1 ("Importar archivo"):**  
    * El selector desplegable "¿Qué vas a actualizar?" muestra reactivamente las opciones según el rol o permisos del usuario. Si el usuario no cuenta con el rol `Despliegue` (o `Administrador`), la opción "Leyenda de estación" directamente **no aparece en la lista desplegable** (denegación silenciosa en frontend). A nivel de backend/API REST, todo intento directo no autorizado responde con `HTTP 403 Forbidden` (`MSG-SIT-ERR-009`).
    * El botón "DESCARGAR CATALOGOS" es general y transversal a todo usuario con acceso al módulo, mientras que "DESCARGAR PLANTILLA BASE" se habilita dinámicamente según la opción elegida en el selector.
    * Valida la extensión permitida (`.xlsx` o `.csv`) (`MSG-SIT-ERR-017`) y que el archivo contenga datos (`MSG-SIT-ERR-018`).
    * Al pulsar "CONTINUAR", se procesa la estructura tabular preliminar y se despliega la notificación toast `MSG-SIT-INF-005` (*"Archivo procesado."*), avanzando al Paso 2.
  - **Paso 2 ("Verificar y validar"):**  
    * El sistema presenta el mapeo de columnas con las 6 cabeceras oficiales. La columna `Código Único` permanece fija y mandatoria (`RN-SIT-034`).
    * Al pulsar **"VERIFICAR Y VALIDAR"**, el backend ejecuta las validaciones de negocio:
      - Existencia del código único en inventario activo y exclusión de BYS (`RN-SIT-032`, `MSG-SIT-ERR-014`, `MSG-SIT-ERR-041`).
      - Precondición de al menos una estación celular física asociada al sitio (`RN-SIT-056`, `MSG-SIT-ERR-050`).
      - Coherencia de estado 'Finalizado Implementación' con PES obligatoria y exclusión de trunco (`RN-SIT-057`, `MSG-SIT-ERR-051`, `MSG-SIT-ERR-054`).
      - Coherencia de estado 'Trunco' con fecha trunco obligatoria, exclusión de PES previa/archivo y exclusión de baja global (`RN-SIT-058`, `RN-SIT-059`, `MSG-SIT-ERR-052`, `MSG-SIT-ERR-053`, `MSG-SIT-ERR-055`, `MSG-SIT-ERR-056`).
      - Bloqueo de fechas terminales en estados iniciales o en curso (`RN-SIT-060`, `MSG-SIT-ERR-060`).
      - Obligatoriedad condicional y validez de inspección técnica (`RN-SIT-061`, `MSG-SIT-ERR-058`, `MSG-SIT-ERR-059`).
    * Se despliega la grilla de validación con badges `OK` o `ERROR`. En caso de inconsistencia, la columna `Observación` expone el mensaje literal del catálogo oficial.
    * El usuario puede presionar **"EXPORTAR"** para descargar el detalle de errores y corregir su archivo fuente.
  - **Paso 3 ("Confirmar e iniciar importación"):**  
    * Al presionar **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**, se interrumpe la acción mediante el diálogo modal `MSG-SIT-CNF-002` indicando el total de filas válidas.
    * Tras la confirmación del gestor, el motor persiste exclusivamente los registros con estado `OK` bajo procesamiento parcial tolerante a fallos (`RN-SIT-035`). Las filas con `ERROR` se omiten automáticamente sin abortar el lote.
    * Cada registro exitoso inserta de forma atómica su traza en la bitácora de auditoría histórica (`RN-SIT-036`, `RN-SIT-062`) y genera la entrada correspondiente en el histórico de inspecciones técnicas (`RN-SIT-047`).
    * Los registros conformes actualizan su badge a verde `ACTUALIZADO CORRECTAMENTE`, se notifica el toast `MSG-SIT-SUC-003` y se habilita el botón **"EXPORTAR"** del reporte final consolidado.

- **Paso posterior en la operación y trazabilidad (✅ Entregado):**  
  1. **Grilla Principal de Códigos Únicos (`HU-SIT-001`):**  
     - Muestra el estado actualizado del sitio, el badge de operatividad resultante y la fecha PES registrada, permitiendo la búsqueda y filtrado por estos nuevos valores.
  2. **Ficha Técnica del Sitio (`HU-SIT-002`):**  
     - En la **Pestaña "Información Básica" > Fieldset "Estación Móvil"**:
       * El control `Estado de Requerimiento de Alta` refleja el nuevo estado (ej: `Finalizado Implementación` o `Trunco Implementación`).
       * El control `Fecha Inicial de Puesta en Servicio (PES)` expone la fecha formal de inicio de operaciones (o vacío si se truncó).
       * El control `Fecha de Trunco` expone la fecha formal de desistimiento (o vacío si se finalizó).
     - En la **Pestaña "Actividades / Inspecciones" > Fieldset "Inspecciones Técnicas"**:
       * Se incorpora la nueva fila con el `Tipo de Inspección`, `Fecha de Inspección`, usuario gestor y origen `"IMPORTACIÓN MASIVA - LEYENDA ESTACIÓN"`.
  3. **Visor de Log de Auditoría ("Ver Log de Código"):**  
     - Registra la transacción con timestamp, identificador del usuario, canal de origen y tabla comparativa de valores antiguos vs. nuevos para cada campo de despliegue modificado.

- **Premisas de Estado Operativo (✅ Entregado):**  
  - Todo Código Único debe existir previamente en el inventario activo (`RN-SIT-032`).
  - El sitio debe tener al menos una estación celular activa (`RN-SIT-056`).
  - La Fecha PES y la Fecha Trunco son mutuamente excluyentes en todo momento (`RN-SIT-058`).
  - Ningún sitio con Fecha de Baja Global previa puede pasar a estado Trunco (`RN-SIT-059`).
  - Los estados iniciales o intermedios de obra no pueden registrar fechas terminales (`RN-SIT-060`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Selector de Casuística en Paso 1 del Wizard y Matriz de Permisos (RBAC)

| Control en Pantalla | Tipo de Control | Opción Interna / Valor | Perfil / Rol RBAC Requerido | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| **Selector "¿Qué vas a actualizar?"** | Dropdown / Lista desplegable | `Leyenda de estación` | Rol: `Despliegue` | ✅ Al seleccionar la opción autorizada, se habilita la descarga de la plantilla base "Leyenda de estación". El botón "DESCARGAR CATALOGOS" es general para todo usuario en el importador masivo, mientras que "DESCARGAR PLANTILLA BASE" depende de la opción seleccionada. |

*(✅ [Dato Confirmado]: El selector desplegable "¿Qué vas a actualizar?" siempre renderiza las opciones de acuerdo al rol/perfil o permiso/acceso del usuario (si no tiene el rol, la opción no se muestra). El botón "DESCARGAR CATALOGOS" es general y solo exige acceso al módulo del Importador Masivo, mientras que "DESCARGAR PLANTILLA BASE" depende de la opción seleccionada en el desplegable. No existe modo disociado de solo descarga de reportes sin permisos de ejecución; todo se gobierna por la visibilidad de la opción según RBAC).*

---

### 3.2 Matriz de Columnas en la Plantilla "Leyenda de Estación" (Archivo de Entrada)

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico (ej: `LI00001`) | **Sí** | Identificador oficial del sitio. Debe existir en el catálogo activo de inventario, no pertenecer a BYS preliminar y contar con al menos una estación celular física asociada. | `RN-SIT-032`, `RN-SIT-056` | `MSG-SIT-ERR-041` / `MSG-SIT-ERR-014` / `MSG-SIT-ERR-050` |
| `Estado de Requerimiento de Alta` | Texto (catálogo oficial) | **Sí** | Catálogo oficial: `Finalizado Implementación`, `Trunco Implementación`, `Trunco BYS`, `En proceso de implementación`, `Inicio de implementación`, `En proceso B&S`, `Finalizado B&S`, `Asignado`, `Por asignar`. | `RN-SIT-033`, `RN-SIT-057`, `RN-SIT-058`, `RN-SIT-060` | `MSG-SIT-ERR-015` / `MSG-SIT-ERR-016` |
| `Fecha Puesta en Servicio (PES)` | Fecha (`DD/MM/YYYY`) o texto `'NULL'` | **Condicional** | Obligatoria si estado = `Finalizado Implementación`. Terminantemente prohibida si estado es Trunco o en curso. Admite valor textual `'NULL'` para desvincular fecha previa. Validada $\ge 01/01/1990$. | `RN-SIT-057`, `RN-SIT-058`, `RN-SIT-060` | `MSG-SIT-ERR-051` / `MSG-SIT-ERR-052` / `MSG-SIT-ERR-057` / `MSG-SIT-ERR-060` |
| `Fecha Trunco` | Fecha (`DD/MM/YYYY`) o texto `'NULL'` | **Condicional** | Obligatoria si estado = `Trunco Implementación` o `Trunco BYS`. Prohibida si estado es Finalizado o en curso. Prohibida si el sitio tiene fecha de baja global previa. Admite valor `'NULL'`. Validada $\ge 01/01/1990$. | `RN-SIT-057`, `RN-SIT-058`, `RN-SIT-059`, `RN-SIT-060` | `MSG-SIT-ERR-052` / `MSG-SIT-ERR-053` / `MSG-SIT-ERR-054` / `MSG-SIT-ERR-055` / `MSG-SIT-ERR-056` / `MSG-SIT-ERR-060` |
| `Tipo de Inspección` | Texto (catálogo oficial) | **Condicional** | Obligatorio si se actualiza el estado de requerimiento o las fechas de servicio/trunco. Catálogo oficial: `Gabinete`, `Campo`. | `RN-SIT-033`, `RN-SIT-061` | `MSG-SIT-ERR-015` / `MSG-SIT-ERR-059` |
| `Fecha de Inspección` | Fecha (`DD/MM/YYYY`) | **Condicional** | Obligatoria si se actualiza el estado de requerimiento o las fechas de servicio/trunco. Debe encontrarse comprendida entre el `01/01/1990` y la fecha actual del sistema (`current_date`). Prohíbe fechas futuras. | `RN-SIT-046`, `RN-SIT-061` | `MSG-SIT-ERR-040` / `MSG-SIT-ERR-058` |

---

### 3.3 Controles de Validación en Paso 2 y Ejecución en Paso 3

| Control en Pantalla | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Notificación Toast Paso 2** | Mensaje flotante | Despliega *"Archivo procesado."* (`MSG-SIT-INF-005`). | ✅ Confirmado. |
| **Mapeo Dinámico de Columnas** | Selectores con botón de deselección rápida (`x`) | Mapea las 6 cabeceras oficiales. El campo `Código Único` permanece fijo y mandatorio. | ✅ Confirmado. |
| **Botón VERIFICAR Y VALIDAR** | Botón de acción primario | Ejecuta validaciones de precondición de estación celular, coherencia de hitos PES/Trunco e inspección (`RN-SIT-056` a `RN-SIT-061`). | ✅ Confirmado. |
| **Badge Cantidad de Errores** | Badge semántico | Muestra *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`). | ✅ Confirmado. |
| **Grilla de Validación** | Tabla de resultados | Columnas: `Código Único`, `Estado` (Badge `OK` / `ERROR`), `Observación` (Detalle explicativo del error oficial). | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 2)** | Botón secundario | Descarga archivo Excel con las filas observadas y su mensaje oficial para subsanación. | ✅ Confirmado. |
| **Botón CONFIRMAR Y COMENZAR IMPORTACIÓN** | Botón primario (Paso 3) | Despliega diálogo modal `MSG-SIT-CNF-002` y ejecuta persistencia exclusiva de filas con estado `OK`. | ✅ Confirmado. |
| **Grilla de Estado Final** | Tabla con badges actualizados | Filas procesadas conmutan a verde `ACTUALIZADO CORRECTAMENTE`. Filas con error permanecen en `ERROR`. | ✅ Confirmado. |
| **Toast de Culminación** | Mensaje flotante | Emite `MSG-SIT-SUC-003` indicando la cantidad total de sitios actualizados. | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 3)** | Botón secundario | Descarga el informe final consolidado con la auditoría de la importación. | ✅ Confirmado. |

---

### 3.4 Impacto y Controles en la Ficha Técnica del Sitio (HU-SIT-002) y Grilla Principal (HU-SIT-001)

| Vista / Pantalla | Pestaña / Sección | Fieldset / Bloque | Control Visual | Comportamiento Posterior a la Importación Masiva |
| :--- | :--- | :--- | :--- | :--- |
| **Grilla Principal (`HU-SIT-001`)** | Tabla general | N/A | Columna `Estado Requerimiento` | Refleja el nuevo estado de despliegue (`Finalizado Implementación`, `Trunco Implementación`, etc.). |
| **Grilla Principal (`HU-SIT-001`)** | Tabla general | N/A | Columna `Fecha P.E.S.` | Muestra la fecha formal de puesta en servicio actualizada (o vacía si el sitio fue truncado). |
| **Grilla Principal (`HU-SIT-001`)** | Tabla general | N/A | Columna `Operatividad` | Si el sitio se finalizó con PES válida, conmuta a `Operativo`. Si se truncó, permanece/pasa a `Inoperativo`. |
| **Ficha Detalle (`HU-SIT-002`)** | Información Básica | Fieldset: "Estación Móvil" | Selector `Estado de Requerimiento de Alta` | Muestra el estado actualizado persistido por el lote. |
| **Ficha Detalle (`HU-SIT-002`)** | Información Básica | Fieldset: "Estación Móvil" | Datepicker `Fecha Inicial Puesta en Servicio (PES)` | Expone la fecha de puesta en servicio oficial. |
| **Ficha Detalle (`HU-SIT-002`)** | Información Básica | Fieldset: "Estación Móvil" | Datepicker `Fecha de Trunco` | Expone la fecha de desistimiento o cancelación del despliegue. |
| **Ficha Detalle (`HU-SIT-002`)** | Actividades / Inspecciones | Fieldset: "Inspecciones Técnicas" | Grilla histórica de inspecciones | Agrega una fila con fecha de inspección, tipo (`Gabinete`/`Campo`), usuario gestor y origen `"IMPORTACIÓN MASIVA - LEYENDA ESTACIÓN"`. |
| **Ficha Detalle (`HU-SIT-002`)** | Auditoría ("Ver Log") | Bitácora de cambios | Tabla comparativa de auditoría | Registra la entrada inmutable con usuario, fecha/hora, canal masivo y comparativa de valores anteriores vs. nuevos. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Creación de nuevos códigos únicos de sitio (alcance de `HU-SIT-003`).
> - Actualización de parámetros estructurales de torre o alturas (alcance de `HU-SIT-005` casuística "Leyenda de torre").
> - Actualización de coordenadas geográficas o límites penitenciarios (alcance de `HU-SIT-007`).
> - Modificación de contratos inmobiliarios, cánones o titulares de predio (alcance de `HU-SIT-008`).
> - Desmantelamiento físico de equipos o cierre contable de bajas definitivas (alcance de `HU-SIT-006` y flujos de baja NR/R).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código Oficial | Nombre de la Regla | Condición Funcional | ⚠️ Estado / Qué falta precisar |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-056`** | **Precondición de Estación Celular Activa** | El Código Único debe contar obligatoriamente con al menos una estación celular física (EBC o HBTS) activa registrada en el inventario. Sitios sin estaciones o pertenecientes a BYS preliminar son rechazados. | ✅ Validado (`MSG-SIT-ERR-050`, `MSG-SIT-ERR-014`). |
| **`RN-SIT-057`** | **Obligatoriedad de PES y Exclusión de Trunco en Finalización** | Si el estado es 'Finalizado Implementación', la Fecha Puesta en Servicio (PES) es estrictamente obligatoria y no puede existir Fecha Trunco (ni en el archivo ni registrada previamente en el inventario). | ✅ Validado (`MSG-SIT-ERR-051`, `MSG-SIT-ERR-054`). |
| **`RN-SIT-058`** | **Exclusión Mutua de Hitos Terminales y Restricciones de Trunco** | La Fecha PES y la Fecha Trunco son mutuamente excluyentes. Si el estado es Trunco, la Fecha Trunco es obligatoria, se prohíbe Fecha PES en archivo y se bloquea si el sitio ya tenía Fecha PES previa en inventario (salvo anulación con 'NULL'). | ✅ Validado (`MSG-SIT-ERR-052`, `MSG-SIT-ERR-053`, `MSG-SIT-ERR-056`). |
| **`RN-SIT-059`** | **Prioridad de Baja de Sitio (Global) sobre Trunco** | Si el Código Único cuenta con una Fecha formal de Baja Global en el inventario, se bloquea la asignación de estado Trunco para preservar la trazabilidad del desmantelamiento definitivo. | ✅ Validado (`MSG-SIT-ERR-055`). |
| **`RN-SIT-060`** | **Restricción en Estados Iniciales o en Curso** | Requerimientos de despliegue en fases preliminares o en ejecución no pueden registrar fechas finales de puesta en servicio ni de trunco activas. | ✅ Validado (`MSG-SIT-ERR-060`). |
| **`RN-SIT-061`** | **Validación y Obligatoriedad Condicional de Inspección Técnica** | Al modificar el estado de requerimiento o las fechas de servicio/trunco, el Tipo de Inspección (catálogo) y la Fecha de Inspección (rango 1990 a fecha actual) son obligatorios para avalar el cambio. | ✅ Validado (`MSG-SIT-ERR-058`, `MSG-SIT-ERR-059`). |
| **`RN-SIT-062`** | **Trazabilidad y Auditoría de Despliegue** | Todo cambio en los hitos de puesta en servicio o trunco genera un registro atómico e inmutable en la bitácora histórica y en la tabla de inspecciones técnicas con usuario, fecha y origen masivo. | ✅ Validado (`MSG-SIT-ERR-013`). |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación RBAC** | El usuario debe poseer el rol `Despliegue` (o `Administrador`) activo para visualizar y ejecutar la casuística de leyenda de estación en el importador masivo (filtrado silencioso en selector; `MSG-SIT-ERR-009` en backend). | ✅ Validado formalmente. |
| **`RN-SIT-031`** | **Auditoría Transaccional Obligatoria** | Persistencia atómica de la modificación del sitio y el log de auditoría; si el log falla, se ejecuta rollback completo. | ✅ Validado (`MSG-SIT-ERR-013`). |
| **`RN-SIT-032`** | **Existencia de Código Único y Exclusión BYS** | El código único debe existir en el inventario activo y no pertenecer al flujo preliminar de Búsqueda y Saneamiento. | ✅ Validado (`MSG-SIT-ERR-014`, `MSG-SIT-ERR-041`). |
| **`RN-SIT-033`** | **Validación Estricta contra Catálogos** | Concordancia exacta contra la lista homologada de estados de requerimiento de alta y tipos de inspección técnica. | ✅ Validado (`MSG-SIT-ERR-015`). |
| **`RN-SIT-034`** | **Obligatoriedad de Identificadores** | La columna `Código Único` es ineludible en el archivo y no puede contener celdas vacías. | ✅ Validado (`MSG-SIT-ERR-016`). |
| **`RN-SIT-035`** | **Procesamiento Parcial Seguro** | Se persisten únicamente las filas con estado `OK`; las filas en `ERROR` se omiten sin cancelar el lote. | ✅ Validado (`MSG-SIT-SUC-003`). |
| **`RN-SIT-036`** | **Auditoría Integral de Importación Masiva** | Etiquetado obligatorio del canal `"IMPORTACIÓN MASIVA"` en el historial del sitio. | ✅ Validado. |
| **`RN-SIT-046`** | **Rango Temporal de Inspección Técnica** | Fecha de inspección en formato DD/MM/YYYY, mayor o igual a 1990 y menor o igual a la fecha actual. | ✅ Validado (`MSG-SIT-ERR-040`). |
| **`RN-SIT-047`** | **Persistencia de Inspección Técnica** | Creación sincronizada del registro de inspección con usuario y origen de carga. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-003`: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
- **Mensajes de Confirmación Modal:**
  - `MSG-SIT-CNF-002`: *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*
- **Mensajes Informativos:**
  - `MSG-SIT-INF-005`: *"Archivo procesado."*
  - `MSG-SIT-INF-006`: *"Tabla de resultados: Cantidad de errores: {total_errores}."*
- **Mensajes de Error y Bloqueo (Catálogo Oficial):**
  - `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para modificar este campo o sección del sitio."*
  - `MSG-SIT-ERR-013`: *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*
  - `MSG-SIT-ERR-014`: *"No se pudo procesar ya que no existe o pertenece a BYS."*
  - `MSG-SIT-ERR-015`: *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*
  - `MSG-SIT-ERR-016`: *"{nombre_columna} - Este campo es obligatorio."*
  - `MSG-SIT-ERR-017`: *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*
  - `MSG-SIT-ERR-018`: *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*
  - `MSG-SIT-ERR-040`: *"Fecha inspección - El valor de fecha no es correcto: {inspectiondate_value}"*
  - `MSG-SIT-ERR-041`: *"El código único no existe en el inventario activo de sitios."*
  - `MSG-SIT-ERR-050`: *"No existen estaciones registradas para este código único en el inventario."*
  - `MSG-SIT-ERR-051`: *"Fecha puesta en servicio no corresponde con el estado de requerimiento de alta: Para estado Finalizado Implementación la fecha es obligatoria."*
  - `MSG-SIT-ERR-052`: *"Inconsistencia de ciclo de vida: La fecha puesta en servicio no corresponde a un estado Trunco."*
  - `MSG-SIT-ERR-053`: *"El código único tiene registrado una Fecha puesta en servicio, por favor verifique antes de truncar el sitio."*
  - `MSG-SIT-ERR-054`: *"El código único tiene registrado una Fecha trunco, por favor verifique antes de finalizar la implementación."*
  - `MSG-SIT-ERR-055`: *"El código único tiene registrado una fecha de Baja de Site (global), por favor verifique."*
  - `MSG-SIT-ERR-056`: *"Fecha trunco requerida: Debe consignar una fecha válida de trunco para este estado."*
  - `MSG-SIT-ERR-057`: *"Fecha puesta en servicio inválida: Debe cumplir el formato DD/MM/YYYY y ser una fecha calendario válida."*
  - `MSG-SIT-ERR-058`: *"Fecha de inspección inválida: La fecha no puede ser futura ni anterior al año 1990."*
  - `MSG-SIT-ERR-059`: *"Tipo de inspección requerido: Debe seleccionar un tipo de inspección homologado."*
  - `MSG-SIT-ERR-060`: *"Inconsistencia de hito: No se permite registrar Fecha Puesta en Servicio ni Fecha Trunco para estados de despliegue iniciales o en curso."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Wizard Paso 1 con Selector "Leyenda de estación"
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el Asistente de Importación Masiva en el Paso 1 ("Importar archivo"), con el selector "¿Qué vas a actualizar?" posicionado en la opción "Leyenda de estación", los enlaces de descarga de plantilla base y catálogos, y la zona de carga de archivos (.xlsx / .csv).
* **Comportamiento esperado en el nuevo sistema:** Mantener la experiencia guiada en Angular 17+ con validación reactiva de formato y peso de archivo.

### Referencia Visual 02: Grilla Paso 2 con Validación de Hitos de Despliegue e Incoherencias
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Presenta la grilla de validación del Paso 2 mostrando las columnas de Requerimiento de Alta, Fecha PES, Fecha Trunco y datos de inspección, destacando badges de `ERROR` ante la detección de inconsistencias cruzadas (ej: PES en estado trunco o ausencia de fecha en finalizado) junto al mensaje descriptivo oficial en la columna `Observación`.
* **Comportamiento esperado en el nuevo sistema:** Grilla interactiva con filtrado rápido por estado (OK / ERROR) y descarga inmediata del reporte de inconsistencias en formato Excel.

### Referencia Visual 03: Grilla Paso 3 con Confirmación Exitosa de Despliegue
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Confirma la persistencia exitosa en lote en el Paso 3, visualizando las filas validadas con el badge verde `ACTUALIZADO CORRECTAMENTE`, el conteo total de registros actualizados y el botón para exportar el reporte final.
* **Comportamiento esperado en el nuevo sistema:** Actualización atómica en base de datos, notificación Toast de éxito y redirección opcional a la grilla general de códigos únicos.

### Referencia Visual 04: Pestaña Estación Móvil en Ficha Técnica del Sitio
* **Archivo local:** [`assets/datos_estacion_despliegue_ficha_tecnica.png`](assets/datos_estacion_despliegue_ficha_tecnica.png)  
  *(⚠️ Respaldar localmente la captura de la pestaña Información Básica > Estación Móvil de `HU-SIT-002` en `04_borradores/HU-SIT-009/assets/`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is / To-Be]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra los controles de `Estado de Requerimiento de Alta`, `Fecha Inicial de Puesta en Servicio (PES)` y `Fecha Trunco` reflejando los valores actualizados tras el procesamiento masivo, además de la nueva entrada generada en la pestaña de inspecciones técnicas.

---

## 7. Referencias Documentales y Trazabilidad

- **Prerrequisito Base:** `HU-SIT-005` (Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos).
- **Ficha Técnica de Detalle:** `HU-SIT-002` (Consultar Detalle de Sitio - Información Básica, Torre, Infraestructura y Actividades).
- **Grilla de Consulta:** `HU-SIT-001` (Consulta y Listado de Códigos Únicos).
- **Catálogos Oficiales de Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (Catálogo de Estados de Requerimiento de Alta, Tipos de Inspección Técnica y Mensajería Oficial `MSG-SIT-ERR-050` a `MSG-SIT-ERR-060`).
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-056` a `RN-SIT-062` y transversales `RN-SIT-005`, `RN-SIT-031` a `RN-SIT-036`, `RN-SIT-046`, `RN-SIT-047`).
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md) (`FLUJO-SIT-IMPORTACION-MASIVA`).
- **Jira / Ticket Origen:** `REQ-SIT-DESP-009 / JIRA-SIT-092` *(⚠️ Confirmar por el analista funcional).*
- **Figma / UX:** `https://figma.com/file/sites-inventory-bulk-despliegue` *(⚠️ Confirmar enlace To-Be).* 
