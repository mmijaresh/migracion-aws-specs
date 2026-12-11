---
id: HU-SIT-007
title: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario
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
  - RN-SIT-027
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-043
  - RN-SIT-044
  - RN-SIT-045
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-048
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-17  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador o verificada en la evidencia técnica de pantalla y controlador legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-007`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001` a `HU-SIT-006`).*
- **Título de la Historia:** Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario  
  *(✅ Título formal homologado según alcance operativo).*
- **Epic:** Operaciones Masivas y Actualización en Lote de Códigos Únicos  
  *(✅ Módulo macro de administración y regularización masiva de inventario).*
- **Dominio:** `sites_inventory`  
  *(✅ Bounded context de gestión y control de inventario de infraestructura pasiva y activa).*
- **Bounded Context:** `gestion_codigos_unicos`  
  *(✅ Subdominio de gestión del catálogo maestro de códigos únicos e inventario de sitios).*
- **Sistema Origen (Legacy):** Sites Inventory.  
  *(✅ Identificado en el controlador backend y en las pantallas operativas).*
- **Módulo Funcional:** Códigos Únicos > Submódulo "IMPORTADOR MASIVO" - Capa de Georreferenciación, Ubicación y Cumplimiento Regulatorio sobre el Motor Base `HU-SIT-005`.  
  *(✅ Módulo verificado en la estructura de navegación y arquitectura de componentes).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Operaciones` o `Administrador` autorizado para la actualización masiva de georreferenciación, parámetros de ubicación y cumplimiento regulatorio.  
  *(✅ Roles oficiales catalogados en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Matriz de Roles y Permisos Requeridos (RBAC):**  
  * Para Leyenda de ubicación: Rol `Operaciones` / Permiso `Edit Leyenda ubicacion`. *(✅ Confirmado).*  
  * Para Alrededor penitenciarios: Rol `Operaciones`. *(✅ Confirmado).*  
  *(✅ [Dato Confirmado]: No existen perfiles denominados 'Superadministrador' ni 'Soporte Técnico'. Todo acceso se rige estrictamente por la matriz oficial de roles y permisos definida en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md). Los administradores cuentan con control total únicamente si poseen el rol asignado en el sistema; no existe mecanismo de bypass no documentado).*
- **Acción / Necesidad (Quiero):** Actualizar en lote las coordenadas geográficas (latitud y longitud en WGS84 decimal), dirección física, altitud (m.s.n.m.), estructura político-administrativa (departamento, provincia, distrito y centro poblado) y la condición regulatoria de proximidad a centros penitenciarios de múltiples códigos únicos mediante plantillas Excel (`.xlsx`) o CSV (`.csv`), aplicando validaciones jerárquicas en cascada, georreferenciación automática de centros poblados y registro de inspecciones técnicas.  
  *(✅ Enunciado operativo homologado).*
- **Valor / Beneficio (Para):** Garantizar la georreferenciación exacta del parque de infraestructura celular, evitar inconsistencias en el ubigeo nacional, automatizar la asignación de centros poblados por proximidad espacial, salvaguardar la bitácora técnica de inspecciones y cumplir rigurosamente con las normativas sectoriales del MTC y el INPE sobre estaciones en áreas de influencia penitenciaria, sin requerir edición manual registro a registro.  
  *(✅ Beneficio de calidad de datos, gobierno territorial y cumplimiento regulatorio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La precisión de la información geográfica y regulatoria de los sitios móviles es un activo crítico para la operación, planificación de cobertura y cumplimiento legal ante entidades fiscalizadoras (MTC, OSIPTEL, INPE y Gobiernos Locales). En el marco de campañas de saneamiento físico, regularización de ubigeos o adecuación por nuevas normativas de bloqueo de señal en recintos penitenciarios, los operadores técnicos deben actualizar simultáneamente cientos de registros de localización y condiciones especiales.  
  Efectuar estas modificaciones individualmente a través de la ficha técnica de cada sitio (`HU-SIT-002`) genera retrasos operativos severos, errores tipográficos en nombres de distritos o provincias, y descoordinaciones en la identificación de centros poblados. El motor de importación masiva resuelve esta problemática estructurando dos casuísticas clave del selector "¿Qué vas a actualizar?":
  1. Leyenda de ubicación: Actualiza dirección física, coordenadas geográficas en formato decimal con punto, altitud sobre el nivel del mar, estructura territorial en cascada (departamento $\rightarrow$ provincia $\rightarrow$ distrito $\rightarrow$ centro poblado) y metadatos de inspección técnica. Incorpora un algoritmo de georreferenciación por proximidad espacial para inferir automáticamente el centro poblado cuando este no sea provisto explícitamente en el archivo.
  2. Alrededor penitenciarios: Clasifica de forma masiva si las estaciones de telecomunicaciones se encuentran dentro de las zonas de exclusión o influencia de centros penitenciarios, lo cual condiciona la potencia de transmisión y los regímenes de fiscalización de radiofrecuencia del MTC / INPE.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario autenticado accede a la plataforma Sites Inventory y valida que su sesión posea el Rol `Operaciones`.
  2. En el menú de navegación lateral, despliega la sección principal **"CÓDIGO UNICOS"** y hace clic en **"IMPORTADOR MASIVO"**.
  3. En la pestaña del **Paso 1 ("Importar archivo")**, despliega el selector **"¿Qué vas a actualizar?"** y escoge una de las dos casuísticas cubiertas por esta historia:
     - Leyenda de ubicación.
     - Alrededor penitenciarios.
  4. Presiona **"DESCARGAR PLANTILLA BASE"** para obtener la plantilla Excel (`.xlsx`) estructurada con las cabeceras requeridas. Opcionalmente, para la opción de ubicación, presiona **"DESCARGAR CATALOGOS"** para revisar la nomenclatura oficial de departamentos, provincias, distritos y tipos de inspección.
  5. Completa la plantilla localmente, selecciona el archivo resultante (`.xlsx` o `.csv`, con tamaño menor o igual a 1,000 KB / 1 MB o hasta 15,000 filas conforme al motor base `HU-SIT-005`) y presiona el botón primario **"CONTINUAR"**.

- **Flujo Secuencial de las Casuísticas en el Wizard (✅ Entregado):**  
  - **Paso 1 ("Importar archivo"):**  
    * El sistema evalúa reactivamente el token del usuario. Si el usuario no cuenta con el Rol `Operaciones` o el permiso correspondiente, el selector desplegable "¿Qué vas a actualizar?" **no muestra las opciones** de "Leyenda de ubicación" ni "Alrededor penitenciarios" (denegación silenciosa en frontend). De contar con el acceso, permite seleccionar la casuística y continuar.
    * Valida que el archivo no esté vacío y cumpla con el formato admitido (`.xlsx` o `.csv`).
    * Al hacer clic en "CONTINUAR", se procesa la estructura tabular preliminar y se emite la notificación toast `MSG-SIT-INF-005` (*"Archivo procesado."*), trasladando la vista al Paso 2.
  - **Paso 2 ("Verificar y validar"):**  
    * El sistema presenta el mapeo interactivo de columnas con botón de deselección rápida (`x`).
    * Al presionar **"VERIFICAR Y VALIDAR"**, el backend ejecuta las validaciones sintácticas, topológicas y de negocio:
      - Para Leyenda de ubicación: Valida existencia de código único en inventario activo (`RN-SIT-032`), formato decimal WGS84 de coordenadas (`RN-SIT-043`), valor numérico de altitud msnm (`RN-SIT-043`), jerarquía territorial en cascada departamento $\rightarrow$ provincia $\rightarrow$ distrito $\rightarrow$ centro poblado (`RN-SIT-044`), fallback de cálculo espacial de centro poblado si viene vacío (`RN-SIT-045`) y rango de fecha de inspección entre 1990 y fecha actual (`RN-SIT-046`).
      - Para Alrededor penitenciarios: Valida existencia de código único (`RN-SIT-032`) y valores normalizados 'SI' / 'NO' (`RN-SIT-048`).
    * Se despliega la grilla de validación con badges de estado `OK` o `ERROR`. En caso de fallo, la columna `Observación` expone el mensaje literal del catálogo oficial (ej: mensajes `MSG-SIT-ERR-032` a `MSG-SIT-ERR-040`).
    * El usuario puede descargar las observaciones detectadas mediante el botón **"EXPORTAR"**.
  - **Paso 3 ("Confirmar e iniciar importación"):**  
    * Al presionar **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**, se interrumpe la acción mediante el diálogo modal `MSG-SIT-CNF-002` informando el número total de registros válidos.
    * Tras la confirmación del gestor, el motor procesa y persiste de forma aislada y transaccional únicamente los registros con estado `OK` (`RN-SIT-035`). Las filas con `ERROR` se omiten automáticamente.
    * Para Leyenda de ubicación, la persistencia actualiza la ficha del sitio y registra de forma atómica la bitácora técnica de inspección (`RN-SIT-047`).
    * Para ambas casuísticas, se inserta la traza en la bitácora general de auditoría (`RN-SIT-036`).
    * Los registros conformes conmutan su badge a verde `ACTUALIZADO CORRECTAMENTE`, se notifica el toast `MSG-SIT-SUC-003` y se habilita el botón **"EXPORTAR"** del informe final.

- **Paso posterior en la operación y trazabilidad (✅ Entregado):**  
  1. **Grilla Principal de Códigos Únicos (`HU-SIT-001`):**  
     - El gestor busca los códigos procesados y accede a su menú de acciones ("Ver Detalle", "Editar Código", "Ver Log").
  2. **Ficha Técnica del Sitio (`HU-SIT-002`):**  
     - En la **Pestaña "Ubicación"**: Constata los campos actualizados: Dirección física (`direccion`), Latitud (`latitud`), Longitud (`longitud`), Altitud (`msnm`), Departamento (`departamento`), Provincia (`provincia`), Distrito (`distrito`) y Centro Poblado (`centro_poblado` explícito o auto-resuelto por georreferenciación).
     - En la **Pestaña "Información Básica"** (sección técnica / regulatoria): Constata la actualización del flag "Alrededor penitenciarios" con valor `SI` o `NO`.
     - En la **Pestaña "Inspecciones"** / Submódulo técnico: Se visualiza el nuevo registro de inspección técnica insertado con tipo de inspección, fecha, gestor en sesión y fuente `'actualizacion_masiva_codigos_unicos'`.
  3. **Visor de Log de Auditoría:**  
     - Audita las entradas generadas con fecha, hora, usuario en sesión, origen `"IMPORTACIÓN MASIVA"` y tabla comparativa de valores anteriores vs. valores nuevos para cada campo de geolocalización o cumplimiento regulatorio modificado.

- **Premisas de Estado Operativo (✅ Entregado):**  
  - Todo Código Único debe existir previamente en el inventario activo de Sites Inventory (`RN-SIT-032`).
  - Los códigos pertenecientes a Búsqueda y Saneamiento (`BYS`) aún no formalizados en Códigos Únicos se rechazan de manera estricta con `MSG-SIT-ERR-014`.
  - El importador opera exclusivamente como mecanismo de actualización de atributos existentes; no permite el alta de nuevos sitios ni su eliminación.
  - Se aplica sanitización estricta por expresión regular unicode al campo `Codigo Unico` para depurar caracteres de espacio invisibles (`\p{Z}`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Selector de Casuística en Paso 1 del Wizard y Matriz de Permisos (RBAC)

| Control en Pantalla | Tipo de Control | Valor / Opción Interna | Rol / Permiso RBAC Requerido | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| **Opción 5** | Elemento de lista desplegable | Leyenda de ubicación | Rol: `Operaciones` | ✅ Habilita descarga de plantilla base de ubicación y catálogos territoriales/inspección. |
| **Opción 23** | Elemento de lista desplegable | Alrededor penitenciarios | Rol: `Operaciones` | ✅ Habilita descarga de plantilla base con columna de clasificación penitenciaria. |

*(✅ [Dato Confirmado]: Al igual que en `HU-SIT-006`, opera bajo el principio de denegación silenciosa en interfaz: el selector desplegable del importador masivo directamente no muestra las opciones en la lista desplegable si el usuario no tiene el rol o permiso habilitante en su perfil).*

---

### 3.2 Matriz de Columnas por Casuística en Archivos de Entrada (Plantillas)

#### A. Casuística: "Leyenda de ubicación"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico (ej: `LI00001`) | **Sí** | Identificador unívoco del sitio. Sanitizado con regex unicode. Valida existencia en inventario activo y exclusión de BYS. | `RN-SIT-032` | `MSG-SIT-ERR-014` |
| `direccion` | Texto libre (máx. 255 caracteres) | No | Dirección física o referencia descriptiva de ubicación del sitio. | `RN-SIT-047` | N/A |
| `latitud` | Numérico decimal con signo (ej: `-12.046374`) | **Sí** | Coordenada geográfica WGS84. Expresión regular obligatoria `/^-?\d+\.\d+$/`. Se prohíben comas y grados sexagesimales. | `RN-SIT-043` | `MSG-SIT-ERR-032` / `MSG-SIT-ERR-033` |
| `longitud` | Numérico decimal con signo (ej: `-77.042793`) | **Sí** | Coordenada geográfica WGS84. Expresión regular obligatoria `/^-?\d+\.\d+$/`. Se prohíben comas y grados sexagesimales. | `RN-SIT-043` | `MSG-SIT-ERR-034` / `MSG-SIT-ERR-035` |
| `msnm` | Numérico (entero o decimal $\ge 0$) | No | Altitud expresada en metros sobre el nivel del mar. Valida formato numérico. | `RN-SIT-043` | `MSG-SIT-ERR-036` |
| `departamento` | Texto (catálogo) | **Sí** | Departamento político. Coincidencia insensible a mayúsculas con catálogo oficial de departamentos. | `RN-SIT-044` | `MSG-SIT-ERR-015` |
| `provincia` | Texto (catálogo) | **Sí** | Provincia política. Debe pertenecer obligatoriamente al departamento informado en la misma fila. | `RN-SIT-044` | `MSG-SIT-ERR-037` |
| `ditrito` | Texto (catálogo) | **Sí** | Distrito político. Debe pertenecer obligatoriamente a la provincia informada en la misma fila. | `RN-SIT-044` | `MSG-SIT-ERR-038` |
| `centro_poblado` | Texto (catálogo) | No | Centro poblado. Si se indica, debe pertenecer obligatoriamente al distrito informado (`MSG-SIT-ERR-039`). Si viene vacío, el sistema ejecuta el algoritmo de resolución espacial automática (`RN-SIT-045`). | `RN-SIT-044` / `RN-SIT-045` | `MSG-SIT-ERR-039` |
| `tipo_inspeccion` | Texto (catálogo) | No | Tipo de inspección técnica efectuada (Gabinete, Campo, etc.). Debe coincidir exactamente con el catálogo oficial. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `fecha_inspeccion` | Fecha (`d/m/Y`) | No | Fecha de la inspección. Validada entre `01/01/1990` y la fecha actual del sistema. Prohíbe fechas futuras. | `RN-SIT-046` | `MSG-SIT-ERR-040` |

#### B. Casuística: "Alrededor penitenciarios"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico | **Sí** | Código único del sitio en inventario activo. Sanitizado con regex unicode. Valida existencia y exclusión de BYS. | `RN-SIT-032` | `MSG-SIT-ERR-014` |
| `alrededor_penitenciarios` | Texto categórico ('SI' / 'NO' o vacío) | **Sí** | Flag de calificación regulatoria de proximidad a centros de reclusión (INPE/MTC). Se normaliza internamente a indicador booleano. | `RN-SIT-048` | `MSG-SIT-ERR-015` |

---

### 3.3 Controles de Validación en Paso 2 y Ejecución en Paso 3

| Control en Pantalla | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Notificación Toast Paso 2** | Mensaje flotante | Despliega *"Archivo procesado."* (`MSG-SIT-INF-005`). | ✅ Confirmado. |
| **Mapeo Dinámico de Columnas** | Selectores con botón de deselección rápida (`x`) | Mapea las columnas del archivo cargado según la casuística seleccionada. El campo `Codigo Unico` se mantiene fijo y obligatorio. | ✅ Confirmado. |
| **Botón VERIFICAR Y VALIDAR** | Botón de acción primario | Ejecuta las validaciones sintácticas, jerárquicas territoriales y espaciales (`RN-SIT-043` a `RN-SIT-048`). | ✅ Confirmado. |
| **Badge Cantidad de Errores** | Badge semántico | Muestra *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`). | ✅ Confirmado. |
| **Grilla de Validación** | Tabla de resultados | Columnas: `Codigo Unico`, `Estado` (Badge `OK` / `ERROR`), `Observación` (Detalle explicativo del error literal). | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 2)** | Botón secundario | Descarga informe Excel con el consolidado de inconsistencias para corrección por el usuario. | ✅ Confirmado. |
| **Botón CONFIRMAR Y COMENZAR IMPORTACIÓN** | Botón primario (Paso 3) | Despliega modal de confirmación `MSG-SIT-CNF-002` y ejecuta la persistencia transaccional exclusiva de filas `OK`. | ✅ Confirmado. |
| **Grilla de Estado Final** | Tabla con badges actualizados | Filas conformes actualizan su badge a verde `ACTUALIZADO CORRECTAMENTE`. Filas erróneas permanecen en `ERROR`. | ✅ Confirmado. |
| **Toast de Culminación** | Mensaje flotante | Emite `MSG-SIT-SUC-003` informando el total de registros actualizados. | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 3)** | Botón secundario | Descarga el reporte final de auditoría de importación. | ✅ Confirmado. |

---

### 3.4 Impacto y Controles en la Grilla Principal de Códigos Únicos (HU-SIT-001)

| Columna / Elemento en Grilla | Tipo de Control Visual | Comportamiento Posterior a la Importación Masiva |
| :--- | :--- | :--- |
| **Columna 'Código Único'** | Enlace / Texto | Permite ubicar los sitios procesados mediante búsqueda textual o filtros combinados y navegar a su ficha técnica. |
| **Columna 'Departamento'** | Texto | Muestra el nuevo departamento normalizado tras la importación de `Leyenda Ubicacion`. |
| **Columna 'Provincia'** | Texto | Muestra la nueva provincia asociada de forma coherente al departamento. |
| **Columna 'Distrito'** | Texto | Muestra el distrito actualizado en el ubigeo nacional. |
| **Menú de Acciones por Fila** | Menú contextual | Permite acceder a "Ver Detalle", "Editar Código" y "Ver Log de Código" para auditar las coordenadas y atributos modificados. |

---

### 3.5 Impacto y Controles en la Ficha Técnica de Detalle (HU-SIT-002)

#### A. Pestaña "Ubicación" > Fieldset "Datos de Ubicación Física y Georreferenciación"

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva (`Leyenda Ubicacion`) |
| :--- | :--- | :--- |
| **Dirección** | Input de texto / Textarea | Refleja la dirección descriptiva física actualizada (`direccion`). |
| **Latitud** | Input numérico decimal | Muestra el nuevo valor decimal WGS84 persistido (ej: `-12.046374`). |
| **Longitud** | Input numérico decimal | Muestra el nuevo valor decimal WGS84 persistido (ej: `-77.042793`). |
| **Altitud (m.s.n.m.)** | Input numérico | Muestra la altitud en metros sobre el nivel del mar actualizada (`msnm`). |
| **Departamento** | Selector desplegable | Refleja el departamento seleccionado del catálogo oficial (`departamento`). |
| **Provincia** | Selector desplegable | Refleja la provincia validada y perteneciente al departamento (`provincia`). |
| **Distrito** | Selector desplegable | Refleja el distrito validado y perteneciente a la provincia (`distrito`). |
| **Centro Poblado** | Selector / Texto | Refleja el centro poblado asignado explícitamente en el archivo o resuelto de forma automática mediante el cálculo espacial por proximidad (`RN-SIT-045`). |

#### B. Pestaña "Información Básica" > Fieldset "Regulación y Restricciones de Zona"

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva (`Alrededor Penitenciarios`) |
| :--- | :--- | :--- |
| **Alrededor Penitenciario** | Badge / Indicador Booleano | Muestra el estado regulatorio actualizado (`SI` con alerta visual o `NO` en estado estándar) conforme a lo importado (`RN-SIT-048`). |

#### C. Pestaña "Inspecciones Técnicas" > Grilla de Bitácora de Inspección

| Elemento de Inspección | Tipo de Dato | Contenido Registrado por la Importación Masiva (`RN-SIT-047`) |
| :--- | :--- | :--- |
| **Código Único** | Texto | Identificador del sitio inspeccionado. |
| **Tipo de Inspección** | Texto (Catálogo) | Valor importado en la columna `tipo_inspeccion` (ej: `Gabinete`, `Campo`). |
| **Fecha de Inspección** | Fecha (`DD/MM/YYYY`) | Valor importado en la columna `fecha_inspeccion`. |
| **Usuario Responsable** | Texto | Identificador y nombre del Gestor de Operaciones autenticado en sesión. |
| **Fuente de Registro** | Etiqueta del sistema | Registra el valor fijo y normalizado `'actualizacion_masiva_codigos_unicos'`. |

#### D. Pantalla de Auditoría: "Ver Log de Código"

| Elemento de Auditoría | Tipo de Dato | Contenido Registrado por la Importación Masiva (`RN-SIT-036`) |
| :--- | :--- | :--- |
| **Fecha y Hora** | Timestamp | Marca de tiempo exacta (UTC/zona horaria local) de la persistencia transaccional. |
| **Usuario Responsable** | Texto | Identificador del gestor autenticado que ejecutó la importación en lote. |
| **Acción / Origen** | Etiqueta de auditoría | Registra explícitamente el canal `"IMPORTACIÓN MASIVA"`. |
| **Atributos Modificados** | Lista comparativa | Muestra lado a lado el `Valor Anterior` y el `Valor Nuevo` para cada campo geográfico o regulatorio alterado (Latitud, Longitud, Dirección, Ubigeo, Alrededor Penitenciario). |

---

### 3.6 Fuera de Alcance para esta Historia de Usuario

> 🚫 **Fuera de Alcance:**
> - Creación de nuevos Códigos Únicos de Sitio o candidatos de red desde este importador (debe gestionarse mediante el formulario individual `HU-SIT-003` o el flujo de B&S).
> - Modificación masiva de estados de torre, contratistas o atributos de contratos prediales (gestionados en casuísticas independientes).
> - Geocodificación inversa hacia direcciones físicas textuales a partir de coordenadas (el cálculo automático se limita exclusivamente a resolver el ID del Centro Poblado dentro del distrito).
> - Modificación de las coordenadas poligonales de los recintos penitenciarios (la capa espacial de penales del INPE/MTC es gestionada por el módulo de Cartografía Central y se asume estática para esta historia).
> - Eliminación física o depuración irreversible de registros de inventario en base de datos.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-043`**| **Validación Numérica Decimal de Coordenadas WGS84** | Latitud y Longitud deben cumplir el patrón regex `/^-?\d+\.\d+$/`. Se prohíben comas y formatos en grados/minutos/segundos. Falla emite `MSG-SIT-ERR-032`/`033` para latitud y `MSG-SIT-ERR-034`/`035` para longitud. Altitud `msnm` debe ser numérico (`MSG-SIT-ERR-036`). | ✅ Validado formalmente. |
| **`RN-SIT-044`**| **Integridad Territorial Jerárquica en Cascada (Ubigeo)** | Departamento debe existir en catálogo oficial (`MSG-SIT-ERR-015`). Provincia debe pertenecer al departamento especificado (`MSG-SIT-ERR-037`). Distrito debe pertenecer a la provincia (`MSG-SIT-ERR-038`). Centro poblado debe pertenecer al distrito (`MSG-SIT-ERR-039`). | ✅ Validado formalmente. |
| **`RN-SIT-045`**| **Resolución Automática de Centro Poblado por Georreferenciación (Fallback)** | Si `ccpp` viene vacío en el archivo pero se proveen coordenadas válidas y distrito (o el sitio ya registra coordenadas), el sistema calcula por proximidad espacial y asigna el Centro Poblado automáticamente sin marcar error. | ✅ Validado formalmente. |
| **`RN-SIT-046`**| **Rango Temporal de Inspección Técnica** | La fecha de inspección (`fecha_inspeccion`) debe encontrarse comprendida entre el `01/01/1990` y la fecha actual del sistema (`current_date`). Se prohíben fechas futuras (`MSG-SIT-ERR-040`). | ✅ Validado formalmente. |
| **`RN-SIT-047`**| **Persistencia y Auditoría de Datos de Inspección** | Toda actualización de ubicación física registra una fila en la entidad de inspecciones con `codigo_unico`, `tipo_inspeccion`, `fecha_inspeccion`, `usuario` y `fuente = 'actualizacion_masiva_codigos_unicos'`. Si falla, aplica rollback (`MSG-SIT-ERR-013`). | ✅ Validado formalmente. |
| **`RN-SIT-048`**| **Calificación de Influencia Penitenciaria (INPE/MTC)** | Flag regulatorio para estaciones en zonas de penales. Admite valores 'SI' / 'NO' o vacío y se normaliza a booleano en la ficha técnica del sitio. | ✅ Validado formalmente. |
| **`RN-SIT-005`** | **Control de Acceso y Segregación RBAC** | Exige estrictamente el Rol `Operaciones` para habilitar y procesar las casuísticas `change-ubication` y `alrededor-penitenciarios`. | ✅ [Dato Confirmado]: Denegación silenciosa por filtrado en interfaz (homologado con `HU-SIT-006`): El selector desplegable del importador masivo no muestra la opción en la lista desplegable si el usuario no cuenta con el rol o permiso correspondiente. A nivel de backend se responde con `HTTP 403 Forbidden`. No existen perfiles `Superadministrador` ni `Soporte Técnico`; la seguridad se rige estrictamente por [`permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md). |
| **`RN-SIT-027`** | **Permisos de Edición Granular (Pestaña Ubicación)** | La actualización de atributos territoriales y geográficos homologa a nivel de servicio las políticas de edición de la pestaña Ubicación. | ✅ Validado formalmente. |
| **`RN-SIT-031`** | **Auditoría Transaccional Obligatoria de Edición** | Toda persistencia sobre la ficha del sitio debe estar atada de forma atómica a la bitácora histórica. | ✅ Validado formalmente. |
| **`RN-SIT-032`** | **Validación de Existencia de Código Único y Ámbito** | Todo código debe existir previamente en el inventario activo de Sites Inventory y no pertenecer a BYS (`MSG-SIT-ERR-014`). | ✅ Validado formalmente. |
| **`RN-SIT-033`** | **Validación Estricta contra Catálogos Maestros Oficiales** | Los nombres de departamento y tipo de inspección deben coincidir exactamente con los catálogos descargables (`MSG-SIT-ERR-015`). | ✅ Validado formalmente. |
| **`RN-SIT-034`** | **Obligatoriedad de Identificadores y Atributos Mandatorios** | El Código Único, departamento, provincia, distrito y coordenadas son obligatorios según el mapeo activo (`MSG-SIT-ERR-016`). | ✅ Validado formalmente. |
| **`RN-SIT-035`** | **Procesamiento Parcial Seguro y Tolerancia a Fallos en Lote** | En el Paso 3 solo se persisten las filas con estado previo `OK`. Registros con `ERROR` se omiten automáticamente sin abortar el lote. | ✅ Validado formalmente. |
| **`RN-SIT-036`** | **Auditoría Integral y Trazabilidad Histórica de Importación Masiva** | Todo cambio masivo persiste log histórico atómico etiquetado como `"IMPORTACIÓN MASIVA"`. Falla de log genera rollback (`MSG-SIT-ERR-013`). | ✅ Validado formalmente. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  * `MSG-SIT-SUC-003`: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
- **Mensaje de Confirmación (Modal Paso 3):**  
  * `MSG-SIT-CNF-002`: *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*
- **Mensajes de Error Específicos de Ubicación y Coordenadas (Backend Oficial):**  
  * `MSG-SIT-ERR-032`: *"El valor de latitud no es correcto, porfavor revise: {latitud_value}"*  
  * `MSG-SIT-ERR-033`: *"El campo latitud debe tener el formato correcto (ejemplo: -14.958982)."*  
  * `MSG-SIT-ERR-034`: *"El valor de longitud no es correcto, porfavor revise: {longitud_value}"*  
  * `MSG-SIT-ERR-035`: *"El campo longitud debe tener el formato correcto (ejemplo: -14.958982)."*  
  * `MSG-SIT-ERR-036`: *"El valor de msnm no es correcto, porfavor revise: {msnm_value}"*  
- **Mensajes de Error Específicos de Jerarquía Territorial (Ubigeo):**  
  * `MSG-SIT-ERR-037`: *"No existe la provincia para ese departamento, porfavor verifique"*  
  * `MSG-SIT-ERR-038`: *"No existe el distrito para esa provincia, porfavor verifique "*  
  * `MSG-SIT-ERR-039`: *"No existe el centro poblado para ese distrito, porfavor verifique "*  
- **Mensajes de Discrepancia contra Catálogo Maestro:**  
  * `MSG-SIT-ERR-015`: *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*  
    *(Aplica para `Departamento`, `Provincia`, `Distrito`, `Centro Poblado`, `Tipo de inspección` y `Alrededor penitenciario`).*
- **Mensaje de Error de Rango Temporal de Inspección:**  
  * `MSG-SIT-ERR-040`: *"Fecha inspección - El valor de fecha no es correcto: {fecha_inspeccion_value}"*  
- **Mensajes Generales de Validación del Motor Masivo:**  
  * `MSG-SIT-ERR-014`: *"No se pudo procesar ya que no existe o pertenece a BYS."*  
  * `MSG-SIT-ERR-013`: *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*  
  * `MSG-SIT-ERR-016`: *"{nombre_columna} - Este campo es obligatorio."*  
  * `MSG-SIT-ERR-017`: *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*  
  * `MSG-SIT-ERR-018`: *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*  
- **Mensajes Informativos y Badges:**  
  * `MSG-SIT-INF-005`: *"Archivo procesado."*  
  * `MSG-SIT-INF-006`: *"Tabla de resultados: Cantidad de errores: {total_errores}."*  

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Paso 1 - Selector de Entidades y Carga de Archivo
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la interfaz inicial del importador masivo con el selector desplegable "¿Qué vas a actualizar?" desplegado, evidenciando las opciones `change-ubication` ("Leyenda de ubicación") y `alrededor-penitenciarios` ("Alrededor penitenciarios"), los botones para descargar plantillas y catálogos, el selector de archivo local y el botón "CONTINUAR".  
* **Comportamiento esperado en el nuevo sistema:** Implementar selector reactivo con control de permisos RBAC dinámico en Angular 17+, restringiendo el acceso si el usuario en sesión no cuenta con el Rol `Operaciones`.

### Referencia Visual 02: Paso 2 - Mapeo Dinámico de Columnas y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 2 mostrando los selectores de columnas con botón de deselección rápida (`x`), el botón "VERIFICAR Y VALIDAR", el botón "EXPORTAR", el badge rojo "Tabla de resultados: Cantidad de errores: [N]" y la grilla con filas en estado `OK` y `ERROR` exponiendo observaciones literales de negocio (ej: coordenadas inválidas, inconsistencias en ubigeo o fechas fuera de rango).  
* **Comportamiento esperado en el nuevo sistema:** Grilla interactiva con filtrado rápido por estado (Todos, Solo OK, Solo Errores), paginación virtual para archivos voluminosos y tooltips explicativos para las fallas jerárquicas de ubigeo.

### Referencia Visual 03: Paso 3 - Confirmación, Procesamiento Parcial y Persistencia
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 3 tras presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", evidenciando la persistencia exclusiva de registros conformes con badge verde `ACTUALIZADO CORRECTAMENTE`, la omisión automática de filas con error y el botón "EXPORTAR" para descargar el resumen consolidado de ejecución.  
* **Comportamiento esperado en el nuevo sistema:** Barra de progreso porcentual para cargas de alta volumetría, toast de culminación exitosa y emisión asíncrona de eventos Kafka para sincronizar la ubicación con sistemas de monitoreo y mapas de cobertura.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/uniquecodes/bulk-import`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md) (`FLUJO-SIT-IMPORTACION-MASIVA`).  
- **Historia Base de Infraestructura:** [`04_borradores/HU-SIT-005/HU-SIT-005-input.md`](../HU-SIT-005/HU-SIT-005-input.md) (Motor de Importación y Actualización Masiva en 3 Pasos).  
- **Historia Complementaria de Ciclo de Vida:** [`04_borradores/HU-SIT-006/HU-SIT-006-input.md`](../HU-SIT-006/HU-SIT-006-input.md) (Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios).  
- **Catálogo de Reglas del Dominio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-043` a `RN-SIT-048`, `RN-SIT-032` a `RN-SIT-036`, `RN-SIT-005`, `RN-SIT-027`, `RN-SIT-031`).  
- **Catálogo Oficial de Mensajes:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (`MSG-SIT-SUC-003`, `MSG-SIT-CNF-002`, `MSG-SIT-ERR-014`, `MSG-SIT-ERR-032` a `MSG-SIT-ERR-040`, `MSG-SIT-ERR-015`, `MSG-SIT-ERR-016`, `MSG-SIT-INF-005` a `MSG-SIT-INF-006`).  
- **Bounded Context / Microservicio Target:** `sites_inventory_bulk_operations` (`ms-sites-inventory`).  
- **Jira / Requerimiento Origen:** `JIRA-SITES-1107` *(⚠️ Código provisional asignado, pendiente de confirmación formal por el Product Owner).*  
- **Figma / Wireframes To-Be:** *(⚠️ [FALTA AGREGAR POR EL FUNCIONAL]: Wireframes To-Be de las pantallas del wizard de importación y visor geográfico en Angular 17+ pendientes de consolidación por el equipo UX/UI).*
