---
id: HU-SIT-039
title: Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas
epic: Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-037
  - HU-SIT-038
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-185
  - RN-SIT-197
  - RN-SIT-198
  - RN-SIT-199
  - RN-SIT-200
  - RN-SIT-201
  - RN-SIT-202
  - RN-SIT-203
  - RN-SIT-204
  - RN-SIT-205
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el levantamiento funcional y validada en evidencias visuales As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o decisiones funcionales pendientes de precisión por el analista funcional.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-039`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory`, continuador y extensión de la bandeja maestra `HU-SIT-037` y de la creación individual `HU-SIT-038`).*
- **Título de la Historia:** Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas.  
  *(✅ Título descriptivo oficial alineado al levantamiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo Web Legacy Cell Inventory).  
  *(✅ Identificado en el contexto operativo y evidencias visuales).*
- **Módulo Funcional:** Cell Inventory / Catálogos Técnicos de Radiodifusión / Submódulo "MODELO ANTENAS" (Ruta sugerida: `/cell-inventory/antenna-models`, URL base legacy: `/uniquecodes/`).  
  *(✅ Módulo indicado en el borrador).*
- **Ruta de Navegación (Breadcrumb):** `Inicio / Cell Inventory / Modelo Antenas`.  
  *(✅ Entregado en el levantamiento).*
- **Ruta de Menú Lateral:**
  1. El usuario accede a la barra de navegación lateral izquierda y despliega el módulo **"CELL INVENTORY"** (ícono de celda/torre).
  2. Selecciona la opción de submenú **"Modelo Antenas"** (ubicada junto a *Importador Masivo*, *Controladores* y *Repositorio Reportes*).  
  *(✅ Entregado en el levantamiento).*
- **Rol de Usuario (Como):** Usuario autenticado que cuente con un rol o perfil que contenga el permiso/acceso oficial **`Editar Modelo Antenas`** (tales como `Administrador` o roles técnicos homologados en IAM), conforme a la matriz oficial de perfiles y permisos RBAC (`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`).  
  *(✅ Confirmado por el analista funcional: el acceso a la edición de modelos se rige estrictamente por RBAC para todo usuario con un rol o perfil que posea el permiso oficial `Editar Modelo Antenas`, aplicando tanto a personal interno corporativo como a contratistas externos de ingeniería a quienes se les haya asignado este permiso).*
- **Acción / Necesidad (Quiero):** Modificar la información general de un modelo de antena previamente registrado (nombre comercial/técnico, fabricante/proveedor y tipología) y gestionar integralmente su matriz de frecuencias asociadas (actualizar valores numéricos existentes, incorporar nuevas bandas operativas mediante adición dinámica o eliminar frecuencias obsoletas).  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Mantener actualizado, depurado y homologado el catálogo de equipamiento radioeléctrico celular nacional, permitiendo corregir especificaciones de fábrica o habilitar nuevas capacidades multibanda sin romper la trazabilidad histórica ni la consistencia de las celdas y sectores que utilizan dicho modelo en la red.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el inventario celular de Sites Inventory, los modelos de antenas constituyen una entidad maestra técnica que define los parámetros de transmisión y cobertura (ganancias directivas mínima y máxima en dBi y aperturas de haz de radiación horizontal y vertical en grados sexagesimales) para las celdas y sectores de la red móvil (2G, 3G, 4G y 5G). Con la evolución tecnológica, la reconfiguración del espectro radioeléctrico y la homologación de nuevos equipos, es necesario corregir denominaciones, ajustar proveedores asignados o actualizar los rangos de frecuencia de modelos existentes sin necesidad de darlos de baja o duplicar registros, garantizando la continuidad de los algoritmos de cálculo de ingeniería de red.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales corporativas válidas y token de autenticación que contenga los permisos `Visualizar Modelo Antenas` y `Editar modelo antena` (`RN-SIT-005`, `RN-SIT-185`, `RN-SIT-197`).
  2. En el menú de navegación lateral izquierdo, despliega la sección "CELL INVENTORY" y hace clic en la opción "Modelo Antenas".
  3. El sistema carga la grilla maestra con el listado de modelos de antenas registrados, mostrando columnas: `Acción`, `Nombre`, `Proveedor`, `Tipo` y `Fecha Creación`, junto con sus filtros superiores de cabecera y paginador interactivo (`HU-SIT-037`).

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez persistida satisfactoriamente la actualización del modelo de antena:
  1. Las celdas operativas activas vinculadas a dicho modelo adoptan las especificaciones actualizadas para sus cálculos teóricos de cobertura, ganancia de antena y amplitud de haz (`CalcularGananciaAntena` y `CalcularAmplitudBeam`).
  2. El catálogo maestro queda sincronizado para futuras asignaciones en el flujo de creación y edición individual de celdas (`HU-SIT-033`).
  3. Los procesos de importación masiva de celdas (`HU-SIT-024` y `HU-SIT-032`) validan contra la denominación y rangos de frecuencia actualizados.
  4. Los usuarios con permiso de visualización pueden constatar los nuevos parámetros a través de la opción contextual "Ver Frecuencias" (`HU-SIT-037`).

- **Flujo Operativo Paso a Paso (✅ Entregado):**  
  1. **Selección del Registro:** El usuario localiza en la grilla maestra el modelo de antena que requiere modificar (apoyándose si es necesario en los filtros por Nombre, Proveedor o Tipo) y pulsa el botón de acciones (tres puntos verticales `⋮`) ubicado en la columna `Acción` de la fila correspondiente.
  2. **Despliegue del Menú Contextual:** El sistema despliega un menú flotante con dos opciones:
     - `Editar modelo antena` (con ícono de lápiz).
     - `Ver Frecuencias` (con ícono de lista).
  3. **Apertura del Panel/Modal de Edición:** El usuario hace clic en `Editar modelo antena`. El sistema valida la autorización (`RN-SIT-197`) y abre un modal lateral (drawer) con el título `EDITAR MODELO DE ANTENA` y un botón de cierre `✕` en la esquina superior derecha (`RN-SIT-198`).
  4. **Carga y Precarga de Datos Existentes:**
     - El formulario carga y precarga automáticamente la información vigente del modelo seleccionado:
       - `Nombre`: Texto actual del modelo (ej: `Antena xyz`).
       - `Proveedor`: Valor vigente seleccionado en el catálogo desplegable (ej: `HUAWEI`, `ANDREW`).
       - `Tipo`: Tipología técnica vigente seleccionada (ej: `SECTORIAL X/Y/Z`).
       - `Frecuencias`: Todas las filas de frecuencia asociadas se muestran prellenadas con sus 6 parámetros técnicos numéricos (`Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima dBi`, `Ganancia Máxima dBi`).
  5. **Modificación de Información General:**
     - El usuario puede editar el nombre comercial/técnico en el campo de texto (ej: actualizar de `Antena xyz` a `Antena xyz abc`).
     - Puede cambiar el fabricante/proveedor seleccionando otra opción del catálogo homologado de 25 proveedores (ej: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`).
     - Puede modificar la tipología de antena entre las 6 opciones autorizadas (ej: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`).
  6. **Gestión de la Matriz Dinámica de Frecuencias:**
     - **Edición en línea:** El usuario puede modificar los valores numéricos de cualquiera de las filas de frecuencias existentes.
     - **Adición Dinámica de Frecuencias:** Al presionar el botón secundario `AGREGAR` (a la derecha de la sección Frecuencias), el sistema inserta una nueva fila editable al final del arreglo con los 6 campos numéricos vacíos (`RN-SIT-200`).
     - **Eliminación de Frecuencias:** Cada fila cuenta con un control de eliminación (botón con ícono de papelera) para descartar bandas innecesarias o agregadas por error (`RN-SIT-200`). Si el modelo solo cuenta con 1 fila, este botón se mantiene deshabilitado para evitar dejar el modelo sin frecuencias.
  7. **Disparo de Guardado y Validación:**
     - El usuario pulsa el botón `GUARDAR` (con ícono de disquete) ubicado en la esquina inferior derecha del panel.
     - **Validación de Campos Obligatorios:** Si el campo `Nombre` queda vacío, se bordea en rojo con el mensaje `"El nombre es requerido"` (`MSG-SIT-ERR-130`). Si el proveedor o tipo no están seleccionados, se emiten `"El proveedor es requerido"` (`MSG-SIT-ERR-131`) o `"El tipo es requerido"` (`MSG-SIT-ERR-132`).
     - **Validación de Parámetros de Frecuencia:** Si en cualquier fila se ingresa un valor no numérico, vacío o incompleto (ej: caracteres alfabéticos o símbolos como `¡`), el control se bordea en rojo y muestra `"Ingrese un valor numérico válido"` (`MSG-SIT-ERR-133`).
     - **Validación de Coherencia de Rangos:** En cada fila, `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior` (`MSG-SIT-ERR-135`) y `Ganancia Máxima dBi` debe ser mayor o igual a `Ganancia Mínima dBi` (`MSG-SIT-ERR-136`).
     - **Validación de Unicidad de Nombre:** Si se modifica el nombre y este colisiona con otro modelo ya registrado, se rechaza la persistencia con `MSG-SIT-ERR-137`. Si se mantiene el mismo nombre, la validación se aprueba (`RN-SIT-203`).
     - **Validación de Integridad con Celdas:** Si se intenta eliminar una fila de frecuencia que se encuentra actualmente asignada a celdas operativas activas, el sistema bloquea el guardado con `MSG-SIT-ERR-142` (`RN-SIT-204`).
  8. **Persistencia Exitosa y Cierre:**
     - Al superar todas las validaciones, el sistema ejecuta la actualización atómica en base de datos (`RN-SIT-205`).
     - El sistema despliega una notificación de confirmación de guardado satisfactorio: `MSG-SIT-SUC-015` (*"El modelo de antena ha sido actualizado correctamente."*).
     - El panel modal/drawer se cierra automáticamente.
     - La grilla principal de `Modelo Antenas` se refresca de inmediato en segundo plano, reflejando las modificaciones en la fila correspondiente (por ejemplo, mostrando la denominación actualizada `Antena xyz abc`), preservando la página y filtros actuales.
  9. **Cancelación o Cierre sin Guardar:** Si el usuario pulsa el botón `✕` de la esquina superior derecha o hace clic fuera del modal, el panel se cierra. Si se detectan cambios sin guardar, se despliega confirmación `MSG-SIT-CNF-006`.

- **Premisas de Estado Operativo y Seguridad (✅ Entregado):**  
  - Requiere usuario autenticado con perfil y permiso `Editar modelo antena`.
  - El modelo seleccionado debe existir previamente en el catálogo de inventario (`RN-SIT-198`).
  - La actualización es estrictamente transaccional: cabecera y reconciliación de frecuencias se persisten en bloque (`RN-SIT-205`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Grilla Base y Disparador de Edición

| Elemento en Pantalla | Tipo de Control | Comportamiento Funcional | ⚠️ Estado / Consideraciones (Auditoría) |
| :--- | :--- | :--- | :--- |
| **Columna Acción (Menú `⋮`)** | Botón de acción por fila | Despliega menú flotante contextual con las opciones: `Editar modelo antena` y `Ver Frecuencias`. | ✅ [Dato Entregado]. Identificado en captura As-Is `vista_modelo_antenas_boton_acciones_desplegado.png`. |
| **Opción "Editar modelo antena"** | Ítem de menú interactivo (con ícono de lápiz) | Dispara la apertura del panel lateral (drawer) con el título `EDITAR MODELO DE ANTENA` y precarga completa de los datos vigentes del registro. | ✅ [Dato Entregado]. Requiere permiso `Editar modelo antena` (`RN-SIT-197`). |
| **Opción "Ver Frecuencias"** | Ítem de menú interactivo (con ícono de lista) | Dispara la apertura de la ventana modal de solo lectura con la tabla de frecuencias técnicas (`HU-SIT-037`). | ✅ [Dato Entregado]. Comportamiento cubierto en historia previa. |

---

### 3.2 Datos Generales del Modal (`EDITAR MODELO DE ANTENA`)

| Campo / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Precarga | Validación y Mensaje de Error Asociado | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Título del Modal** | Header fijo | No | Muestra el texto: `EDITAR MODELO DE ANTENA`. | N/A | ✅ [Dato Entregado]. |
| **Botón Cerrar (`✕`)** | Botón ícono | No | Ubicado en la esquina superior derecha; cierra el panel drawer. | Cierra el panel de forma directa sin solicitar confirmación ni alertas de estado dirty. | ✅ [Dato Entregado y Confirmado por Funcional]. Cierre directo sin diálogo de confirmación. |
| **Campo "Nombre"** | Input de texto alfanumérico | **Sí** | Precarga el nombre actual del modelo (ej: `Antena xyz`). Permite edición alfanumérica (hasta 100 caracteres). Al guardar con valor vacío, se bordea en rojo. | *"El nombre es requerido"* (`MSG-SIT-ERR-130`). Unicidad evaluada con exclusión del propio ID (`RN-SIT-203`, `MSG-SIT-ERR-137`). | ✅ [Dato Entregado]. Validado en captura `vista_modelo_antenas_con_validaciones_campos.png`. |
| **Selector "Proveedor"** | Selector Desplegable (Select) | **Sí** | Precarga el fabricante actual (ej: `HUAWEI`, `ANDREW`). Despliega las 25 opciones del catálogo homologado (`proveedor_antenas`: `ANDREW`, `COMBA`, `COMMSCOPE`, `ESB`, `HUAWEI`, etc.). | *"El proveedor es requerido"* (`MSG-SIT-ERR-131`) si se anula la selección. | ✅ [Dato Entregado]. |
| **Selector "Tipo"** | Selector Desplegable (Select) | **Sí** | Precarga la tipología actual (ej: `SECTORIAL X/Y/Z`). Despliega las 6 opciones del catálogo homologado (`tipo_antenas`: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`). | *"El tipo es requerido"* (`MSG-SIT-ERR-132`) si queda sin selección. | ✅ [Dato Entregado]. |

---

### 3.3 Sección Frecuencias (Arreglo Dinámico de Sub-registros)

- **Título de Sección:** Subtítulo `Frecuencias`.
- **Botón "AGREGAR":** Botón secundario ubicado a la derecha de la sección. Al hacer clic, inserta una nueva fila editable vacía al final del arreglo dinámico de frecuencias (`RN-SIT-200`).
- **Cardinalidad:** Mínimo 1 fila de frecuencia obligatoria (`frecuencias.length >= 1`).

| Campo por Fila | Tipo de Control | ¿Obligatorio? | Tipo de Dato / Formato Aceptado | Comportamiento Funcional y Precarga | Validación / Mensaje de Error Asociado | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **Frecuencia Inferior** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `11.00`, `11`, `10`). | Precarga el valor vigente de la cota mínima en MHz. Permite edición. | *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). Debe ser menor que Frecuencia Superior (`RN-SIT-202`, `MSG-SIT-ERR-135`). | ✅ [Dato Entregado]. |
| **Frecuencia Superior** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `13.00`, `13`, `11`). | Precarga el valor vigente de la cota máxima en MHz. Permite edición. | *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). Debe ser mayor que Frecuencia Inferior (`RN-SIT-202`, `MSG-SIT-ERR-135`). | ✅ [Dato Entregado]. |
| **Ancho Haz Vertical** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `24.00`, `22`, `1`). | Precarga la apertura vertical del haz de radiación en grados sexagesimales (°). Permite edición. | *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). | ✅ [Dato Entregado]. |
| **Ancho Haz Horizontal** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `24.00`, `22`). | Precarga la apertura horizontal del haz de radiación en grados sexagesimales (°). Permite edición. | *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). | ✅ [Dato Entregado]. |
| **Ganancia Mínima dBi** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `0.00`, `21.00`, `22`). | Precarga la ganancia directiva mínima en dBi. Permite edición. Admite valor `0` para indicar ganancia no especificada o nula. | *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). Debe ser menor o igual a Ganancia Máxima (`RN-SIT-202`, `MSG-SIT-ERR-136`). | ✅ [Dato Entregado y Confirmado por Funcional]. Se permite valor 0. |
| **Ganancia Máxima dBi** | Input numérico | **Sí** | Numérico entero o decimal con hasta 5 decimales (ej: `0.00`, `22.00`, `21`). | Precarga la ganancia directiva máxima en dBi. Permite edición. | *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`). Debe ser mayor o igual a Ganancia Mínima (`RN-SIT-202`, `MSG-SIT-ERR-136`). Base para cálculo de PIRE en celdas. | ✅ [Dato Entregado]. |
| **Botón Eliminar Fila** | Botón con ícono papelera | Condicional | Botón interactivo con ícono de papelera al final de cada fila. | Remueve la fila del arreglo dinámico. Al presionar este botón se verifica en caliente si la frecuencia está en uso por celdas activas (`RN-SIT-204`); si está en uso, bloquea con `MSG-SIT-ERR-142` (se permite previa reasignación de celdas). Si cuenta con 1 fila, permanece deshabilitado (`RN-SIT-200`). | Validación de uso ejecutada al presionar el botón papelera. Si está en uso, bloquea con `MSG-SIT-ERR-142`. | ✅ [Dato Entregado y Confirmado por Funcional]. Verificación en caliente al pulsar papelera; permitida previa reasignación de celdas. |

---

### 3.4 Barra de Acciones del Modal

| Componente | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Botón GUARDAR** | Botón Primario (Submit) | **Sí** | Ubicado en la esquina inferior derecha del modal. Presenta ícono de disquete y texto `GUARDAR`. Al hacer clic, dispara la validación integral del formulario, envía la solicitud de actualización al backend (`PUT /api/v1/antenna-models/{id}`), emite la confirmación de guardado satisfactorio `MSG-SIT-SUC-015`, cierra el modal y refresca la fila en la grilla maestra. | ✅ [Dato Entregado]. Validado en captura As-Is `vista_modelo_antenas_edicion.png`. |

> 🚫 **Fuera de Alcance para esta HU:**
> - **Eliminación Física de Modelos de Antena:** La baja o borrado completo de un modelo de antena no forma parte de este modal para evitar orfandad o rotura de integridad con celdas históricas.
> - **Alta de Nuevos Fabricantes o Tipologías:** La creación de nuevos proveedores en `proveedor_antenas` o tipos en `tipo_antenas` corresponde a la administración general de catálogos maestros.
> - **Consulta Aislada de Frecuencias:** La visualización de frecuencias en modal independiente de solo lectura corresponde a `HU-SIT-037`.
> - **Creación Inicial de Modelos:** El flujo de registro desde cero corresponde a `HU-SIT-038`.
> - **Carga Masiva de Modelos:** La actualización en lote vía archivos Excel/CSV corresponde al módulo Importador Masivo (`HU-SIT-024` y `HU-SIT-032`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Reglas catalogadas en `01_glosario/reglas_negocio/sites_inventory.md` y `01_glosario/reglas_negocio/globales.md`)*

| Código | Nombre de la Regla | Condición Funcional Resumida | ⚠️ Estado / Qué falta precisar por el Funcional (Auditoría) |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Segregación de Datos y Multitenancy** | Los modelos de antena pertenecen al catálogo maestro nacional compartido entre Telefónica e Integratel. | ✅ Validado. |
| **`RN-SIT-185`** | **Control de Acceso RBAC a Catálogos Técnicos** | Acceso a la vista base condicionado a permisos sobre Cell Inventory. | ✅ Validado. |
| **`RN-SIT-197`** | **Control RBAC para Edición de Modelos de Antenas** | Requiere rol o perfil que posea el permiso oficial `Editar Modelo Antenas` (código 55 en matriz de permisos únicos). Aplica tanto a personal interno como a contratistas externos de ingeniería autorizados. Sin permiso, la opción contextual no se renderiza y llamadas API responden `HTTP 403 Forbidden` (`MSG-SIT-ERR-140`). | ✅ Validado y Confirmado por Funcional. Rige estrictamente por RBAC para todo perfil con el permiso. |
| **`RN-SIT-198`** | **Precarga de Datos Existentes en Modal de Edición** | Al accionar la edición, el formulario precarga automáticamente los valores vigentes de cabecera (`Nombre`, `Proveedor`, `Tipo`) y la totalidad de filas de frecuencias asociadas. Si el registro no existe, emite `MSG-SIT-ERR-141`. | ✅ Validado. *(Homologa comportamiento As-Is).* |
| **`RN-SIT-199`** | **Obligatoriedad y Validación de Atributos Generales** | `Nombre`, `Proveedor` y `Tipo` son mandatorios. Si el nombre se vacía, se bordea en rojo y muestra `"El nombre es requerido"` (`MSG-SIT-ERR-130`). Si proveedor o tipo quedan sin selección, emiten `MSG-SIT-ERR-131` o `MSG-SIT-ERR-132`. | ✅ Validado. *(Homologa RN-ANT-001).* |
| **`RN-SIT-200`** | **Cardinalidad Mínima y Reconciliación Dinámica** | El modelo debe mantener al menos 1 fila de frecuencia (`frecuencias.length >= 1`). Si solo queda 1 fila, el botón de eliminar se deshabilita (Poka-Yoke). Permite agregar $N$ nuevas filas con el botón `AGREGAR` y eliminar filas no deseadas. | ✅ Validado. *(Homologa RN-ANT-002).* |
| **`RN-SIT-201`** | **Formato y Precisión Numérica de Parámetros RF** | Los 6 parámetros por fila (`Frecuencia Inferior`, `Superior`, `Haz Vertical`, `Horizontal`, `Ganancia Mínima`, `Máxima`) son numéricos obligatorios positivos con hasta 5 decimales. Separador decimal: punto (`.`). Si se ingresa texto, vacío o caracteres especiales (ej: `¡`), emite `"Ingrese un valor numérico válido"` (`MSG-SIT-ERR-133`). | ✅ Validado en pantalla. *(Homologa RN-ANT-003).* |
| **`RN-SIT-202`** | **Consistencia Lógica y Validación de Límites** | 1. `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior` (`MSG-SIT-ERR-135`).<br>2. `Ganancia Máxima dBi` debe ser mayor o igual a `Ganancia Mínima dBi` (`MSG-SIT-ERR-136`), admitiendo valor 0.<br>3. Validación on-submit: se evalúa al presionar el botón `GUARDAR`. | ✅ Validado y Confirmado por Funcional. Validación ejecutada al pulsar GUARDAR (on-submit). |
| **`RN-SIT-203`** | **Unicidad de Denominación en Modificación** | El nombre modificado debe ser único en el catálogo maestro, excluyendo el ID del propio modelo en edición (`WHERE UPPER(TRIM(nombre)) = UPPER(TRIM(:nombre)) AND id != :idActual`). Se evalúa exclusivamente al presionar `GUARDAR` (on-submit). Si colisiona con otro modelo, responde `HTTP 409 Conflict` con `MSG-SIT-ERR-137`. | ✅ Validado y Confirmado por Funcional. Validación evaluada al pulsar GUARDAR (on-submit). |
| **`RN-SIT-204`** | **Integridad Referencial con Celdas Operativas** | La verificación de uso de la frecuencia se ejecuta en caliente al presionar el ícono de papelera. Si la frecuencia está en uso por celdas operativas activas, el sistema bloquea con `MSG-SIT-ERR-142`. Se permite la eliminación previa reasignación de dichas celdas a otra banda o modelo en el inventario. | ✅ Validado y Confirmado por Funcional. Verificación en botón papelera; permitida previa reasignación de celdas. |
| **`RN-SIT-205`** | **Atomicidad Transaccional y Refresco Reactivo** | La actualización de cabecera y la reconciliación de frecuencias (actualización, adición y borrado) se ejecuta en una única transacción de base de datos. Al tener éxito, emite `MSG-SIT-SUC-015`, cierra el modal automáticamente y refresca la grilla principal mostrando los datos modificados. Ante error emite `MSG-SIT-ERR-143`. | ✅ Validado. *(Homologa RN-ANT-007).* |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Catálogo oficial unificado en `01_glosario/dominios/sites_inventory.md`)*

### 5.1 Mensajes de Notificación y Éxito
- **`MSG-SIT-SUC-015`**: `El modelo de antena ha sido actualizado correctamente.`  
  *Contexto:* Notificación Toast superior o modal informativo tras guardar satisfactoriamente las modificaciones del modelo y sus frecuencias en base de datos (`RN-SIT-205`, homologa `MSG-SUC-002`).

### 5.2 Mensajes de Validación en Línea (Formulario Drawer)
- **`MSG-SIT-ERR-130`**: `El nombre es requerido`  
  *Contexto:* Texto de error en color rojo mostrado inmediatamente debajo del campo `Nombre` cuando se vacía el texto o se intenta enviar en blanco (`RN-SIT-199`).
- **`MSG-SIT-ERR-131`**: `El proveedor es requerido`  
  *Contexto:* Texto de error en color rojo mostrado inmediatamente debajo del selector `Proveedor` cuando no se ha seleccionado ninguna opción (`RN-SIT-199`).
- **`MSG-SIT-ERR-132`**: `El tipo es requerido`  
  *Contexto:* Texto de error en color rojo mostrado inmediatamente debajo del selector `Tipo` cuando no se ha seleccionado ninguna opción (`RN-SIT-199`).
- **`MSG-SIT-ERR-133`**: `Ingrese un valor numérico válido`  
  *Contexto:* Texto de error en color rojo mostrado debajo de cualquiera de los 6 inputs numéricos de la sección de frecuencias cuando se dejan vacíos, incompletos o se ingresan datos alfanuméricos/inválidos (ej: `¡`) (`RN-SIT-201`).

### 5.3 Mensajes de Error y Bloqueo Backend
- **`MSG-SIT-ERR-134`**: `Debe registrar al menos un rango de frecuencias para el modelo de antena.`  
  *Contexto:* Rechazo transaccional cuando la solicitud contiene cero frecuencias técnicas registradas (`RN-SIT-200`).
- **`MSG-SIT-ERR-135`**: `La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior.`  
  *Contexto:* Error de coherencia física cuando el valor de frecuencia superior es menor o igual al inferior en una misma fila (`RN-SIT-202`, homologa `MSG-ERR-021`).
- **`MSG-SIT-ERR-136`**: `La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi.`  
  *Contexto:* Error de coherencia técnica cuando la ganancia máxima es numéricamente menor a la ganancia mínima configurada (`RN-SIT-202`, homologa `MSG-ERR-022`).
- **`MSG-SIT-ERR-137`**: `Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}.`  
  *Contexto:* Error por colisión de unicidad devuelto por el backend (`HTTP 409 Conflict`) al detectar que el nuevo nombre ingresado coincide con otro modelo registrado distinto al actual (`RN-SIT-203`, homologa `MSG-ERR-020`).
- **`MSG-SIT-ERR-140`**: `No cuenta con los permisos necesarios para editar modelos de antenas.`  
  *Contexto:* Respuesta de seguridad `HTTP 403 Forbidden` cuando el usuario intenta invocar la edición sin contar con el permiso `Editar modelo antena` (`RN-SIT-197`).
- **`MSG-SIT-ERR-141`**: `No se encontró el modelo de antena especificado para edición o fue dado de baja.`  
  *Contexto:* Respuesta de error `HTTP 404 Not Found` cuando el identificador del modelo solicitado no existe en base de datos (`RN-SIT-198`).
- **`MSG-SIT-ERR-142`**: `No es posible eliminar la frecuencia porque se encuentra asignada a celdas operativas activas en el inventario.`  
  *Contexto:* Bloqueo de integridad referencial (`HTTP 409 Conflict`) al intentar suprimir una banda de frecuencia en uso por celdas del inventario (`RN-SIT-204`, homologa `MSG-ERR-023`).
- **`MSG-SIT-ERR-143`**: `Ocurrió un error al actualizar el modelo de antena. Intente nuevamente.`  
  *Contexto:* Error genérico transaccional devuelto por el microservicio `ms-cell-inventory` ante fallo de comunicación o excepción de base de datos (`RN-SIT-205`, homologa `MSG-ERR-001`).

### 5.4 Mensajes de Confirmación Modal
- **`MSG-SIT-CNF-006`**: *(Descartado por definición funcional).*  
  *Contexto:* Confirmado por el analista funcional: el panel drawer se cierra de forma directa sin diálogos de confirmación ni alertas de estado dirty.
- **`MSG-SIT-CNF-007`**: *(Descartado por definición funcional).*  
  *Contexto:* Al presionar el botón papelera se evalúa directamente el uso de la frecuencia (`RN-SIT-204`), bloqueando con `MSG-SIT-ERR-142` si está en uso o eliminando la fila si no tiene celdas vinculadas.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Grilla Maestro con Menú de Acciones Desplegado
* **Archivo local:** [`assets/vista_modelo_antenas_boton_acciones_desplegado.png`](assets/vista_modelo_antenas_boton_acciones_desplegado.png)  
  *(Copia espejo en: `02_contexto/sites_inventory/flujos/cell-inventory/editar_modelo_antena/vista_modelo_antenas_boton_acciones_desplegado.png`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la bandeja maestra de `Modelo Antenas` en la URL `/uniquecodes/`. Muestra la tabla de datos con 10 registros visibles, paginador interactivo, filtros superiores y el menú flotante contextual de la columna "Acción" abierto sobre una fila específica, destacando las opciones `Editar modelo antena` (con ícono de lápiz) y `Ver Frecuencias` (con ícono de lista).

### Referencia Visual 02: Modal de Edición con Validaciones de Campos Obligatorios
* **Archivo local:** [`assets/vista_modelo_antenas_con_validaciones_campos.png`](assets/vista_modelo_antenas_con_validaciones_campos.png)  
  *(Copia espejo en: `02_contexto/sites_inventory/flujos/cell-inventory/editar_modelo_antena/vista_modelo_antenas_con_validaciones_campos.png`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Panel lateral drawer `EDITAR MODELO DE ANTENA` mostrando el comportamiento reactivo de validación tras intentar presionar `GUARDAR` con campos faltantes o inválidos. Muestra el borde rojo y texto de error *"El nombre es requerido"* (`MSG-SIT-ERR-130`) bajo el campo Nombre vaciado, y el borde rojo con *"Ingrese un valor numérico válido"* (`MSG-SIT-ERR-133`) en cada uno de los inputs correspondientes a una nueva fila de frecuencias agregada mediante el botón `AGREGAR`.

### Referencia Visual 03: Modal de Edición con Formulario Completo y Datos Validados
* **Archivo local:** [`assets/vista_modelo_antenas_edicion.png`](assets/vista_modelo_antenas_edicion.png)  
  *(Copia espejo en: `02_contexto/sites_inventory/flujos/cell-inventory/editar_modelo_antena/vista_modelo_antenas_edicion.png`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Demostración de captura completa y consistente en el panel lateral drawer `EDITAR MODELO DE ANTENA`. Muestra el nombre actualizado a `"Antena xyz abc"`, el proveedor seleccionado `"ANDREW"`, el tipo de antena seleccionado `"SECTORIAL X/Y/Z"` y 3 filas de frecuencias debidamente diligenciadas con parámetros numéricos válidos (Frecuencia Inferior = `10`/`11`, Frecuencia Superior = `11`/`13`, Ancho Haz Vertical = `22`/`24`, Ancho Haz Horizontal = `22`/`24`, Ganancia Mínima dBi = `21`/`22`, Ganancia Máxima dBi = `22`), listo para accionar el botón `GUARDAR`.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://siteinventorydev.plandeobras.com/uniquecodes/` (Ruta: Menú `CELL INVENTORY` > `Modelo Antenas`)  
- **Jira / Épica Origen:** `HL-SIT-002` (Cell Inventory / Catálogos Técnicos de Red Móvil)  
- **Flujo Oficial de Proceso:** [`02_contexto/flujos/sites_inventory/gestion_modelos_antenas.md`](../../02_contexto/flujos/sites_inventory/gestion_modelos_antenas.md) (`FLUJO-SIT-ANT-001`)  
- **Historias Previas y Relacionadas:**
  - `HU-SIT-001`: Gestión Base y Consulta de Inventario de Sitios (Códigos Únicos).
  - `HU-SIT-037`: Consulta, Filtrado y Visualización de Modelos de Antenas y Frecuencias Técnicas en Modal de Solo Lectura.
  - `HU-SIT-038`: Creación Individual de Modelos de Antenas con Frecuencias Técnicas.
  - `HU-SIT-033`: Edición Individual de Celdas de Red Celular (consumidor del catálogo de modelos).
  - `HU-SIT-024` y `HU-SIT-032`: Importación Masiva de Celdas y Mapeo Dinámico de Modelos de Antena.
- **Documentos Técnicos y Catálogos Relacionados:**
  - `02_contexto/sites_inventory/cell_inventory/catalogo_proveedor_tipo_antenas.md` (Catálogo maestro de 25 Proveedores y 6 Tipos de Antena).
  - `02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md` (Catálogo maestro de campos y atributos de Cell Inventory, Campo 7: Modelo Antena).
  - `02_contexto/sites_inventory/cell_inventory/procedimiento_almacenado_sql_CalcularGananciaAntena.txt` (Algoritmo de cálculo de ganancia de antena en base a bandas de frecuencia).
  - `02_contexto/sites_inventory/cell_inventory/procedimiento_almacenado_sql_CalcularAmplitudBeam.txt` (Algoritmo de cálculo de apertura de haz horizontal y vertical).
  - `02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md` (Matriz de permisos RBAC para Catálogos RF, capacidad `Editar modelo antena`).
- **Figma / Mockups UX To-Be:** `Pendiente de homologación To-Be en Angular 17+ (Design System Corporativo)`.
