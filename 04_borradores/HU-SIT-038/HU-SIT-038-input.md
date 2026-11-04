---
id: HU-SIT-038
title: Creación Individual de Modelos de Antenas con Frecuencias Técnicas
epic: Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-037
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-185
  - RN-SIT-190
  - RN-SIT-191
  - RN-SIT-192
  - RN-SIT-193
  - RN-SIT-194
  - RN-SIT-195
  - RN-SIT-196
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el levantamiento funcional y validada en capturas de pantalla As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o decisiones funcionales pendientes de precisión por el analista funcional.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-038`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory`, continuador inmediato de la bandeja de consulta `HU-SIT-037` y antecedente de la edición `HU-SIT-039`).*
- **Título de la Historia:** Creación Individual de Modelos de Antenas con Frecuencias Técnicas.  
  *(✅ Título descriptivo oficial alineado al levantamiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo Web Legacy Cell Inventory).  
  *(✅ Identificado en el contexto operativo y evidencias visuales).*
- **Módulo Funcional:** Cell Inventory / Catálogos Técnicos de Radiodifusión / Submódulo "MODELO ANTENAS" (Ruta sugerida: `/cell-inventory/antenna-models`, URL base legacy: `/uniquecodes/`).  
  *(✅ Módulo indicado en el borrador).*
- **Ruta de Navegación (Breadcrumb):** `Inicio / Cell Inventory / Modelo Antenas`.  
  *(✅ Entregado en el levantamiento).*
- **Ruta de Menú Lateral:**
  1. El usuario accede al menú lateral izquierdo y despliega la sección **"CELL INVENTORY"** (ícono de celda/torre).
  2. Selecciona la opción de submenú **"Modelo Antenas"** (ubicada junto a *Importador Masivo*, *Controladores* y *Repositorio Reportes*).  
  *(✅ Entregado en el levantamiento).*
- **Rol de Usuario (Como):** Usuario autenticado que cuente con un rol o perfil que contenga el permiso/acceso oficial **`Crear Modelo Antenas`** (tales como `Administrador` o roles técnicos homologados en IAM), conforme a la matriz oficial de perfiles y permisos RBAC (`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`).  
  *(✅ Confirmado por el analista funcional: el alta de modelos no se restringe por tipo de empresa, sino que está facultado para todo usuario con un rol o perfil que contenga el permiso/acceso oficial `Crear Modelo Antenas`. Aplica tanto a personal interno corporativo como a colaboradores externos [EECC] o contratistas que cuenten con este permiso asignado).*
- **Acción / Necesidad (Quiero):** Registrar nuevos modelos de antenas en el catálogo maestro a través de un formulario modal interactivo, configurando sus datos generales (nombre, fabricante/proveedor y tipología) y agregando dinámicamente sus rangos de frecuencias, anchos de haz y cotas de ganancia dBi.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Mantener homologado y actualizado el catálogo de antenas celulares para su posterior asignación y cálculo automatizado de parámetros radioeléctricos (ganancia de antena, apertura de haz horizontal/vertical, PIRE) en las celdas y sectores del inventario nacional, evitando discrepancias operativas y sanciones regulatorias ante el MTC.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Para la ingeniería de radiofrecuencia y el despliegue de infraestructura celular (2G, 3G, 4G, 5G), cada modelo de antena instalado en las torres o postes debe encontrarse rigurosamente homologado con sus características físicas y parámetros de radiación por banda de frecuencia. El registro centralizado de estos modelos actúa como Fuente Única de Verdad (SSOT) técnica, impidiendo la asignación de antenas no certificadas en las celdas y habilitando el cálculo automatizado en backend de la ganancia teórica y apertura del haz de radiación mediante los algoritmos de ingeniería (`CalcularGananciaAntena` y `CalcularAmplitudBeam`).

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales corporativas válidas y token JWT que contenga los permisos `Visualizar Modelo Antenas` (ID: 108) y `Crear Modelo Antenas` (ID: 109) (`RN-SIT-005`, `RN-SIT-185`, `RN-SIT-190`).
  2. En el menú de navegación lateral, despliega "CELL INVENTORY" y hace clic en la opción "Modelo Antenas".
  3. Visualiza la bandeja principal de modelos registrados (133 registros base) con sus filtros superiores y la tabla de datos (`HU-SIT-037`).

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez persistido satisfactoriamente el nuevo modelo de antena:
  1. El modelo queda inmediatamente disponible en el catálogo maestro (`modelo_antenas`) para ser seleccionado en la creación o edición individual de celdas (`HU-SIT-033`).
  2. El modelo y sus frecuencias quedan habilitados en las plantillas y motores de importación masiva de celdas (Opción 18 / `HU-SIT-024` y `HU-SIT-032`).
  3. Las frecuencias técnicas registradas alimentan el cálculo derivado de ganancia máxima dBi y amplitud de haz sobre las celdas asociadas.
  4. El usuario puede visualizar las frecuencias registradas mediante la opción contextual "Ver Frecuencias" o modificar sus datos en "Editar modelo antena" (`HU-SIT-039`).

- **Flujo Operativo Paso a Paso (✅ Entregado):**  
  1. **Disparo de la Acción:** Estando en la cabecera de la vista de modelos de antena, el usuario presiona el botón primario destacado `CREAR MODELO ANTENA` (estilo fucsia/magenta corporativo).
  2. **Apertura y Despliegue de Modal:** El sistema abre una ventana modal interactiva titulada `CREAR MODELO DE ANTENA` con fondo bloqueante (backdrop). El modal presenta la cabecera de atributos generales en blanco, el botón `AGREGAR` y una primera fila editable en blanco en la sección `Frecuencias` (`RN-SIT-192`).
  3. **Ingreso de Datos Generales de Antena:**
     - El usuario digita el nombre comercial o técnico del modelo en el campo de texto `Nombre` (ej: `Antena xyz`).
     - Despliega el selector `Proveedor` y selecciona el fabricante correspondiente de la lista oficial de 25 proveedores homologados (ej: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`).
     - Despliega el selector `Tipo` y selecciona la tipología técnica adecuada entre las 6 opciones homologadas (ej: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`).
  4. **Configuración de Parámetros de Frecuencia (Grid Dinámico):**
     - En la primera fila disponible, el usuario ingresa los 6 parámetros técnicos obligatorios: `Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima dBi` y `Ganancia Máxima dBi` (`RN-SIT-193`). Se permite ingresar `0` en las ganancias dBi para representar valores no especificados o nulos sin bloqueos entre valores.
     - Si la antena es multi-banda (ej: opera en bandas separadas 700 MHz, 1900 MHz o 3.5 GHz), el usuario pulsa el botón secundario `AGREGAR`. El sistema inserta una nueva fila vacía al final del arreglo conservando los datos de las filas previas.
     - Si el usuario requiere descartar una fila añadida por error, presiona el botón con ícono de papelera ubicado al final de dicha fila (`RN-SIT-192`).
  5. **Disparo de Guardado y Validación:**
     - El usuario pulsa el botón `GUARDAR` ubicado en la esquina inferior derecha del modal.
     - **Bloqueo Preventivo en Frontend:** Antes del submit, el frontend realiza una validación preventiva bloqueante de obligatoriedad y consistencia (`RN-SIT-194`). Si algún campo de cabecera o de frecuencias se encuentra vacío, no numérico o inconsistente, detiene el envío, resalta los controles en rojo y despliega los mensajes explicativos en línea (`MSG-SIT-ERR-130` al `MSG-SIT-ERR-136`).
     - **Validación de Unicidad On-Submit:** Si la validación preventiva de frontend es superada, se envía la petición al backend donde se evalúa la unicidad del nombre exclusivamente al presionar `GUARDAR` (`RN-SIT-195`). Si el nombre ya existe, responde `HTTP 409 Conflict` con `MSG-SIT-ERR-137`, conservando los datos en el modal para corrección.
     - **Camino Feliz (Persistencia Exitosa):** Si todos los datos son válidos y la inserción atómica en base de datos es confirmada (`RN-SIT-196`), el backend retorna `HTTP 201 Created`. El frontend despliega una notificación Toast de éxito superior con el mensaje `MSG-SIT-SUC-014` (*"Modelo de antena guardado con éxito"*), cierra el modal automáticamente y refresca la grilla principal mostrando el nuevo modelo en la primera fila de la tabla.
  6. **Cancelación o Abandono:** Si el usuario decide no continuar, puede presionar el botón `X` de la esquina superior derecha o hacer clic fuera del modal (backdrop). El modal se cierra de forma directa sin persistir registros y sin solicitar diálogos de confirmación, descartando cualquier cambio no guardado.

- **Premisas de Estado Operativo y Seguridad (✅ Entregado):**  
  - Exige usuario debidamente autenticado en la plataforma con claims válidos en JWT.
  - El botón `CREAR MODELO ANTENA` se renderiza únicamente si el usuario posee el permiso granular `Crear Modelo Antenas` (ID: `109`) (`RN-SIT-190`).
  - La persistencia en base de datos es atómica (`@Transactional`): se registran la cabecera en `modelo_antenas` y sus $N$ frecuencias hijas en `modelo_antena_frecuencias` en una única transacción de base de datos. Ante cualquier excepción, se ejecuta rollback total.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Cabecera y Datos Generales del Modal (`CREAR MODELO DE ANTENA`)

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional en el Borrador | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Título del Modal** | Etiqueta / Header modal | No | Muestra el texto fijo `CREAR MODELO DE ANTENA` en negrita con tipografía estándar del sistema. | ✅ [Dato Entregado]. |
| **Botón Cerrar (`X`)** | Botón de acción con icono | No | Ubicado en la esquina superior derecha del modal. Cancela la operación y cierra la ventana emergente sin persistir información. Cierra de forma directa sin emitir diálogo de confirmación ni advertencias. | ✅ [Dato Entregado y Confirmado por Funcional]. Cierre directo sin diálogo de confirmación. |
| **Campo "Nombre"** | Input de texto alfanumérico | **Sí** | Permite ingresar la denominación comercial o código técnico del modelo (ej: `Antena xyz`, `AAU5356`, `ATR4518R25v06`). Longitud máxima: 100 caracteres. Insensible a mayúsculas/minúsculas para unicidad (`RN-SIT-191`, `RN-SIT-195`). La validación de unicidad se evalúa únicamente al pulsar `GUARDAR` (on-submit). | ✅ [Dato Entregado y Confirmado por Funcional]. Si queda en blanco al pulsar guardar, se resalta en rojo con `"El nombre es requerido"` (`MSG-SIT-ERR-130`). Unicidad evaluada on-submit. |
| **Selector "Proveedor"** | Selector Desplegable (Dropdown / Select) | **Sí** | Lista desplegable vinculada a la tabla `cell_inventory_db_dev.proveedor_antenas` (25 fabricantes homologados: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`, `ERICSSON`, `KATHREIN`, etc.). Placeholder inicial: *"Selecciona una opción"*. | ✅ [Dato Entregado]. Si no se selecciona ninguna opción, se resalta en rojo y muestra `"El proveedor es requerido"` (`MSG-SIT-ERR-131`). |
| **Selector "Tipo"** | Selector Desplegable (Dropdown / Select) | **Sí** | Lista desplegable vinculada a la tabla `cell_inventory_db_dev.tipo_antenas` (6 tipologías: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`). Placeholder inicial: *"Selecciona una opción"*. | ✅ [Dato Entregado]. Si no se selecciona opción, se resalta en rojo y muestra `"El tipo es requerido"` (`MSG-SIT-ERR-132`). |

---

### 3.2 Sección Frecuencias (Grid Dinámico por Filas)

- **Título de Sección:** Etiqueta `Frecuencias` en subtítulo secundario.
- **Botón "AGREGAR":** Botón secundario ubicado a la derecha del título de sección. Al hacer clic, agrega reactivamente una nueva fila vacía al final del arreglo de frecuencias.
- **Cardinalidad:** Mínimo obligatorio 1 fila de frecuencia (`frecuencias.length >= 1`). Máximo técnico sugerido: 20 bandas/haces por antena.

| Campo por Fila | Tipo de Control | ¿Obligatorio? | Tipo de Dato / Formato Aceptado | Comportamiento y Validación Asociada | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Frecuencia Inferior** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `12`, `15.6`, `690.00`). | Cota mínima de la banda de operación en MHz. Obligatorio. Si está vacío o contiene letras, resalta en rojo con *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). Debe ser estrictamente menor que la Frecuencia Superior (`RN-SIT-194`, `MSG-SIT-ERR-135`). | ✅ [Dato Entregado]. |
| **Frecuencia Superior** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `15`, `16.0`, `894.00`). | Cota máxima de la banda de operación en MHz. Obligatorio. Si está vacío o contiene letras, resalta en rojo con *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). Debe ser estrictamente mayor que la Frecuencia Inferior (`RN-SIT-194`, `MSG-SIT-ERR-135`). | ✅ [Dato Entregado]. |
| **Ancho Haz Vertical** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `24`, `22.0`, `6.5`). | Apertura vertical del lóbulo de radiación (beamwidth vertical) en grados sexagesimales (°). Obligatorio. Rango admitido: > 0 y ≤ 360. Si no es válido, emite `MSG-SIT-ERR-133`. | ✅ [Dato Entregado]. |
| **Ancho Haz Horizontal** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `24`, `22.0`, `65.0`). | Apertura horizontal del lóbulo de radiación (beamwidth horizontal) en grados sexagesimales (°). Obligatorio. Rango admitido: > 0 y ≤ 360. Si no es válido, emite `MSG-SIT-ERR-133`. | ✅ [Dato Entregado]. |
| **Ganancia Mínima dBi** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `0`, `15.5`, `24.0`). | Ganancia directiva mínima de la antena en dBi. Obligatorio. Admite valor 0 o positivo para representar ganancia no especificada o nula; no hay validación restrictiva entre valores. Si no es numérico, emite `MSG-SIT-ERR-133`. Debe ser menor o igual a Ganancia Máxima (`RN-SIT-194`, `MSG-SIT-ERR-136`). | ✅ [Dato Entregado y Confirmado por Funcional]. Se permite valor 0 sin restricciones. |
| **Ganancia Máxima dBi** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `0`, `17.5`, `24.0`). | Ganancia directiva máxima de la antena en dBi. Obligatorio. Debe ser mayor o igual a Ganancia Mínima (`RN-SIT-194`, `MSG-SIT-ERR-136`). Si no es válido, emite `MSG-SIT-ERR-133`. Base para cálculo de PIRE en celdas. | ✅ [Dato Entregado]. |
| **Botón Eliminar Fila** | Botón con ícono de papelera | Condicional | Botón azul con ícono blanco de papelera (`fa-trash` / SVG). | Ubicado en la última columna de cada fila. Remueve la fila correspondiente del arreglo reactivo. Si solo existe 1 fila en el modal, este botón debe permanecer deshabilitado (Poka-Yoke) para impedir eliminar la única fila obligatoria (`RN-SIT-192`). | ✅ [Dato Entregado]. |

---

### 3.3 Barra de Acciones del Modal

| Componente | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Botón GUARDAR** | Botón Primario (Submit) | **Sí** | Ubicado en la esquina inferior derecha del modal. Presenta ícono de guardado (disquete / save) y etiqueta de texto `GUARDAR` en mayúsculas. Al hacer clic, dispara la validación síncrona en cliente de todos los campos del formulario. Si pasa las validaciones, envía el payload al backend, muestra spinner o estado bloqueante durante la petición, emite toast `MSG-SIT-SUC-014`, cierra el modal y recarga la grilla principal. | ✅ [Dato Entregado]. |

> 🚫 **Fuera de Alcance para esta HU:**
> - **Edición de Modelos de Antena Existentes:** La modificación de atributos de modelos ya registrados y la actualización de sus frecuencias asociadas corresponde a la historia `HU-SIT-039` (*"Editar modelo antena"* / *"Editar frecuencias"*).
> - **Eliminación Física de Modelos de Antena:** No se contempla borrado físico desde este modal para evitar rotura de integridad referencial con celdas históricas.
> - **Carga Masiva de Modelos o Frecuencias:** La importación de catálogos mediante plantillas masivas Excel/CSV corresponde al módulo Importador Masivo / Opción 18 (`HU-SIT-024` y `HU-SIT-032`).
> - **Gestión de Fabricantes y Tipologías:** El alta o baja de nuevos proveedores en `proveedor_antenas` o nuevos tipos en `tipo_antenas` es gestión de catálogos maestros de administración general.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Reglas catalogadas en `01_glosario/reglas_negocio/sites_inventory.md` y `01_glosario/reglas_negocio/globales.md`)*

| Código | Nombre de la Regla | Condición Funcional Resumida | ⚠️ Estado / Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Segregación de Datos y Multitenancy** | Los modelos de antena pertenecen al catálogo maestro nacional compartido entre Telefónica e Integratel. | ✅ Validado. |
| **`RN-SIT-185`** | **Control RBAC al Módulo de Antenas** | Acceso a la vista base condicionado a permisos de consulta sobre Cell Inventory. | ✅ Validado. |
| **`RN-SIT-190`** | **Control RBAC para Creación de Modelos** | Requiere rol o perfil que contenga el permiso oficial `Crear Modelo Antenas` (ID: 44 en matriz de permisos únicos). Aplica tanto a personal interno como a colaboradores externos (EECC/contratistas) con perfil habilitado. Sin permiso, el botón no se renderiza y llamadas directas responden `HTTP 403 Forbidden` (`MSG-SIT-ERR-139`). | ✅ Validado y Confirmado por Funcional. Rige estrictamente por RBAC para todo perfil con el permiso. |
| **`RN-SIT-191`** | **Obligatoriedad de Atributos Generales** | `Nombre`, `Proveedor Antena` y `Tipo Antena` son mandatorios. No se permite valor nulo ni cadenas vacías. Emite `MSG-SIT-ERR-130`, `MSG-SIT-ERR-131` o `MSG-SIT-ERR-132`. | ✅ Validado. |
| **`RN-SIT-192`** | **Cardinalidad Mínima de Frecuencias** | El modelo debe contener al menos 1 fila de frecuencia completa (`frecuencias.length >= 1`). La fila inicial viene precargada. Si solo hay 1 fila, el botón de eliminar fila se deshabilita para evitar arreglo vacío (`MSG-SIT-ERR-134`). | ✅ Validado. |
| **`RN-SIT-193`** | **Formato y Precisión de Parámetros RF** | Los 6 parámetros por fila (`Frecuencia Inferior`, `Superior`, `Haz Vertical`, `Horizontal`, `Ganancia Mínima`, `Máxima`) son numéricos obligatorios positivos con hasta 5 decimales. Separador decimal: punto (`.`). Emite `MSG-SIT-ERR-133`. | ✅ Validado. |
| **`RN-SIT-194`** | **Consistencia Lógica de Rangos RF** | 1. `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior` (`MSG-SIT-ERR-135`).<br>2. `Ganancia Máxima dBi` debe ser mayor o igual que `Ganancia Mínima dBi` (`MSG-SIT-ERR-136`), admitiendo valor 0 para ganancias no especificadas o nulas.<br>3. Bloqueo preventivo en frontend antes del submit. | ✅ Validado y Confirmado por Funcional. Bloqueo preventivo en frontend antes del submit confirmado. Se permite 0 en ganancias. |
| **`RN-SIT-195`** | **Unicidad de Denominación de Modelo** | El `Nombre` del modelo debe ser único en `modelo_antenas`. La validación es case-insensitive y aplica `trim()`. Se evalúa exclusivamente al presionar `GUARDAR` (on-submit). Ante duplicidad, responde `HTTP 409 Conflict` con `MSG-SIT-ERR-137`. | ✅ Validado y Confirmado por Funcional. Validación evaluada al dar clic en GUARDAR (on-submit). |
| **`RN-SIT-196`** | **Atomicidad Transaccional y Refresco** | Persistencia en una sola transacción `@Transactional` de cabecera y frecuencias. Ante éxito emite `MSG-SIT-SUC-014`, cierra el modal y recarga la tabla mostrando el registro nuevo al inicio (`created_at DESC`). Ante error transaccional emite `MSG-SIT-ERR-138` manteniendo datos en el modal. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Catálogo oficial unificado en `01_glosario/dominios/sites_inventory.md`)*

### 5.1 Mensajes de Notificación y Éxito
- **`MSG-SIT-SUC-014`**: `Modelo de antena guardado con éxito.`  
  *Contexto:* Notificación Toast superior tras guardar satisfactoriamente el modelo de antena y sus frecuencias en base de datos (`RN-SIT-196`).

### 5.2 Mensajes de Validación en Línea (Formulario Modal)
- **`MSG-SIT-ERR-130`**: `El nombre es requerido`  
  *Contexto:* Texto de error en color rojo mostrado inmediatamente debajo del campo `Nombre` cuando se intenta enviar el formulario vacío (`RN-SIT-191`).
- **`MSG-SIT-ERR-131`**: `El proveedor es requerido`  
  *Contexto:* Texto de error en color rojo mostrado inmediatamente debajo del selector `Proveedor` cuando no se ha seleccionado ninguna opción (`RN-SIT-191`).
- **`MSG-SIT-ERR-132`**: `El tipo es requerido`  
  *Contexto:* Texto de error en color rojo mostrado inmediatamente debajo del selector `Tipo` cuando no se ha seleccionado ninguna opción (`RN-SIT-191`).
- **`MSG-SIT-ERR-133`**: `Ingrese un valor numérico válido`  
  *Contexto:* Texto de error en color rojo mostrado debajo de cualquiera de los 6 inputs numéricos de la sección de frecuencias cuando se dejan vacíos o se ingresan datos alfanuméricos/inválidos (`RN-SIT-193`).

### 5.3 Mensajes de Error y Bloqueo Backend
- **`MSG-SIT-ERR-134`**: `Debe registrar al menos un rango de frecuencias para el modelo de antena.`  
  *Contexto:* Validación de cardinalidad mínima al intentar persistir un modelo con arreglo de frecuencias vacío (`RN-SIT-192`).
- **`MSG-SIT-ERR-135`**: `La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior.`  
  *Contexto:* Error de coherencia física cuando el valor de frecuencia superior es menor o igual al inferior en una misma fila (`RN-SIT-194`).
- **`MSG-SIT-ERR-136`**: `La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi.`  
  *Contexto:* Error de coherencia técnica cuando la ganancia máxima es numéricamente menor a la ganancia mínima configurada (`RN-SIT-194`).
- **`MSG-SIT-ERR-137`**: `Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}.`  
  *Contexto:* Error por colisión de unicidad devuelto por el backend (`HTTP 409 Conflict`) al detectar un registro preexistente con la misma denominación (`RN-SIT-195`).
- **`MSG-SIT-ERR-138`**: `Error al registrar el modelo de antena. Verifique los datos o intente nuevamente.`  
  *Contexto:* Error genérico transaccional devuelto por el microservicio `ms-cell-inventory` ante indisponibilidad de base de datos o fallo en el commit (`RN-SIT-196`).
- **`MSG-SIT-ERR-139`**: `No cuenta con los permisos necesarios para crear modelos de antenas.`  
  *Contexto:* Respuesta de seguridad `HTTP 403 Forbidden` cuando el usuario intenta invocar la creación sin contar con el permiso `Crear Modelo Antenas` (ID: 109) (`RN-SIT-190`).

### 5.4 Mensajes de Confirmación (Modal)
- **`MSG-SIT-CNF-001`**: *(Descartado por definición funcional).*  
  *Contexto:* Confirmado por el analista funcional: el modal se cierra de forma directa al presionar `X` o hacer clic en el backdrop sin desplegar diálogo de confirmación ni advertencias de pérdida de datos.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Pantalla Principal de Modelos de Antenas y Botón de Creación
* **Archivo local:** [`assets/vista_modelo_antenas_1.png`](assets/vista_modelo_antenas_1.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la bandeja de catálogo en `/uniquecodes/`. Muestra la cabecera superior con los filtros de búsqueda (*Nombre*, selector *Proveedor Antena*, selector *Tipo Antena*), el botón secundario azul `FILTRAR`, el botón primario destacado fucsia `CREAR MODELO ANTENA` en la esquina superior derecha, y la tabla de datos con 10 registros visibles por página, paginador interactivo y columnas: *Acción* (menú `⋮`), *Nombre*, *Proveedor*, *Tipo* y *Fecha Creación*.

### Referencia Visual 02: Modal Inicial de Creación de Modelo de Antena (Estado Vacío)
* **Archivo local:** [`assets/modal_crear_modelo_antena.png`](assets/modal_crear_modelo_antena.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal emergente superpuesta titulada `CREAR MODELO DE ANTENA` con botón de cierre `X`. Muestra en la parte superior los tres campos mandatorios en blanco: input de texto `Nombre` con placeholder *"Nombre"*, selector `Proveedor` con placeholder *"Selecciona una opción"* y selector `Tipo` con placeholder *"Selecciona una opción"*. En la sección inferior se observa el encabezado `Frecuencias` junto al botón `AGREGAR`, y la primera fila editable en blanco con sus 6 inputs numéricos y el botón de acción de eliminar fila con ícono de papelera. En el pie del modal se visualiza el botón `GUARDAR`.

### Referencia Visual 03: Modal con Datos Diligenciados y Múltiples Filas de Frecuencia
* **Archivo local:** [`assets/modal_crear_modelo_antena_con_datos.png`](assets/modal_crear_modelo_antena_con_datos.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Demostración de captura completa de información en el modal. Datos generales: Nombre = `Antena xyz`, Proveedor = `HUAWEI`, Tipo = `SECTORIAL X/Y/Z`. Sección frecuencias con dos filas activas configuradas:
  - Fila 1: Frecuencia Inferior = `12`, Frecuencia Superior = `15`, Ancho Haz Vertical = `24`, Ancho Haz Horizontal = `24`, Ganancia Mínima dBi = `0`, Ganancia Máxima dBi = `0`.
  - Fila 2 (añadida mediante botón `AGREGAR`): Frecuencia Inferior = `15.6`, Frecuencia Superior = `16`, Ancho Haz Vertical = `22`, Ancho Haz Horizontal = `22`, Ganancia Mínima dBi = `24`, Ganancia Máxima dBi = `24`. Cada fila cuenta con su respectivo botón de eliminación activo.

### Referencia Visual 04: Demostración de Validación de Campos Obligatorios
* **Archivo local:** [`assets/modal_crear_modelo_antena_validacion_campos_obligatorios.png`](assets/modal_crear_modelo_antena_validacion_campos_obligatorios.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Comportamiento reactivo de la interfaz al hacer clic en el botón `GUARDAR` con campos vacíos. Demuestra el resaltado en borde rojo (clase de error de validación) en todos los controles mandatorios y los textos descriptivos en línea:
  - Debajo de Nombre: *"El nombre es requerido"* (`MSG-SIT-ERR-130`).
  - Debajo de Proveedor: *"El proveedor es requerido"* (`MSG-SIT-ERR-131`).
  - Debajo de Tipo: *"El tipo es requerido"* (`MSG-SIT-ERR-132`).
  - Debajo de cada uno de los 6 inputs de frecuencia: *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`).

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://siteinventorydev.plandeobras.com/uniquecodes/`  
- **Jira / Épica Origen:** `HL-SIT-002` (Cell Inventory / Catálogos Técnicos de Red Móvil)  
- **Historia Previa Asociada:** `HU-SIT-037` (Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas)  
- **Historia Posterior en Roadmap:** `HU-SIT-039` (Edición y Actualización de Atributos de Modelo de Antena y Frecuencias)  
- **Documentos Técnicos y Catálogos Relacionados:**
  - `02_contexto/sites_inventory/cell_inventory/catalogo_proveedor_tipo_antenas.md` (Catálogo oficial de 25 Proveedores y 6 Tipos de Antena).
  - `02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md` (Catálogo de campos y atributos de Cell Inventory, Campo 7: Modelo Antena).
  - `02_contexto/sites_inventory/cell_inventory/procedimiento_almacenado_sql_CalcularGananciaAntena.txt` (Algoritmo de cálculo de ganancia de antena en base a bandas de frecuencia).
  - `02_contexto/sites_inventory/cell_inventory/procedimiento_almacenado_sql_CalcularAmplitudBeam.txt` (Algoritmo de cálculo de apertura de haz horizontal y vertical).
  - `02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md` (Matriz de permisos RBAC para Catálogos RF, IDs 108 y 109).
  - `02_contexto/matrices/matriz_sites_inventory.csv` (Matriz consolidada de procesos y operaciones de Sites Inventory).
