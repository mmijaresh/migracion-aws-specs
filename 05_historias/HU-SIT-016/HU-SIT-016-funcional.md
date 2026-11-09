---
id: HU-SIT-016
title: "Carga Masiva: Edición y Actualización Integral de Celdas Existentes"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-016 -- Especificación Funcional: Carga Masiva: Edición y Actualización Integral de Celdas Existentes

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-016
* **Título:** Carga Masiva: Edición y Actualización Integral de Celdas Existentes
* **Épica:** Operaciones Masivas y Actualización en Lote de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación y Control de Acceso RBAC)
* **Historias Prerrequisito:** HU-SIT-014 (Motor Transaccional y Asistente Base de Importación Masiva)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-22

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-22 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional basada en el borrador auditado, definiciones consolidadas (política de no vaciado por blanco o "null", reasignación de Código Único y desacoplamiento de auditoría histórica en Mantenimiento) y catálogo de reglas de negocio oficial. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Las estaciones base de telefonía móvil experimentan constantes modificaciones técnicas a lo largo de su ciclo de vida (cambios de potencia, reorientación de azimuth, ajuste de tilts por optimización de interferencias, sustitución de jumpers y reasignación de emplazamientos de infraestructura). Realizar estas actualizaciones celda por celda a través de formularios individuales resulta inviable para campañas nacionales de mantenimiento de red.

En el sistema legado existían tres vulnerabilidades operativas principales:
1. **Riesgo de Corrupción y Vaciado Accidental:** Al subir archivos masivos donde no todas las columnas requerían cambio, existía el peligro de que los campos dejados en blanco o cargados con `"null"` sobrescribieran y anularan los datos preexistentes en la base de datos.
2. **Restricción de Reasignación Física:** No se contemplaba de manera clara si una celda existente podía transferirse administrativamente a otro sitio de infraestructura (`Código Único`).
3. **Falta de Recálculo Dinámico de Radiofrecuencia:** Cuando se modificaba la potencia de transmisión, el modelo de antena o la pérdida del cableado, los parámetros derivados (PIRE y Ganancia) quedaban desfasados si el usuario no los actualizaba manualmente.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la **Opción 2: "Editar celdas"** dentro del Asistente de Carga Masiva (`HU-SIT-014`):
1. **Identificador Obligatorio de Búsqueda:** Utilizar el `Código de Celda` como clave unívoca mandataria para localizar la entidad a modificar en el inventario (`RN-SIT-107`).
2. **Política Estricta de No Vaciado de Datos (`RN-SIT-103`, `RN-SIT-104`):** Garantizar que cualquier columna recibida en blanco, vacía o con el texto literal `"null"` sea ignorada en la actualización, preservando intacto el dato preexistente en la base de datos.
3. **Reasignación Permitida de Sitio (`RN-SIT-225`):** Permitir la actualización del campo `Código Único`, validando que el nuevo código informado exista en el inventario de sitios y reasociando formalmente la celda al nuevo emplazamiento.
4. **Recálculo Automático de Parámetros de RF (`RN-SIT-100`, `RN-SIT-106`):** Disparar de forma automática la deducción de PIRE, Ganancia y Amplitud Beam en caso de detectarse modificaciones en potencia, conector, banda o modelo de antena.
5. **Omisión de Filas Sin Cambios (`RN-SIT-105`):** Omitir transacciones innecesarias cuando los datos provistos sean idénticos a los vigentes.
6. **Auditoría Desacoplada (`RN-SIT-226`):** Focalizar el reporte de ejecución en el estado del lote (`ACTUALIZADO` o `ERROR`), manteniendo la trazabilidad histórica de valores antiguos vs. nuevos en el módulo especializado `MANTENIMIENTO > Seguimiento / Auditoría`.

### 2.3 Valor de Negocio y Beneficios
* **Seguridad Operacional:** Cero pérdida de información técnica preexistente gracias a la regla de preservación selectiva.
* **Eficiencia en Mantenimiento RF:** Capacidad de modificar atributos puntuales (ej: solo tilts o solo potencia) en miles de celdas con un solo archivo simplificado.
* **Consistencia Técnica:** Autocálculo de derivadas de ingeniería que garantiza la sincronización de valores electromagnéticos en toda la red.

---

## 3. Actores y Permisos (RBAC y Segregación de Negocio)

Conforme a la estructura de permisos y segregación por empresa (`01_glosario/dominios/usuarios.md`, `RN-SIT-005` y `RN-SIT-093`), el acceso a la edición masiva se rige por la siguiente matriz:

| Rol de Usuario | Permisos Requeridos | Nivel de Visibilidad y Alcance | Capacidades en el Asistente |
| :--- | :--- | :--- | :--- |
| **Ingeniero RF / Planificador Móvil** | `Editar Celda` (`sites:cells:edit`) | Global (TDP / Integratel) | Visualiza y ejecuta la opción "Editar celdas", descargando la plantilla de edición y modificando parámetros a nivel nacional. |
| **Gestor de Operaciones / Soporte** | `Editar Celda` (`sites:cells:edit`) | Global / Asignado | Mantenimiento masivo de parámetros de infraestructura, reasignación de sitios y ajustes de estado. |
| **Contratista Externo (EECC)** | `Editar Celda` (`RN-SIT-005`) | Segregado por Empresa Titular | Puede editar celdas únicamente montadas sobre sitios de su titularidad de infraestructura. |
| **Usuario sin permiso de edición** | Sin permiso `Editar Celda` | Sin Acceso a Edición | La opción "Editar celdas" no se renderiza en el catálogo de importación (denegación silenciosa, `RN-SIT-093`). |

---

## 4. Comportamiento de Pantalla y Matriz Exhaustiva de Campos

### 4.1 Comportamiento del Wizard en 3 Pasos

1. **Paso 1: Importar Archivo**
   - El usuario selecciona la opción **"Editar celdas"** en el selector `Tipo de Importación`.
   - Se habilita el botón **"DESCARGAR PLANTILLA BASE"**, el cual genera un archivo CSV con la columna obligatoria `Código de Celda` y el conjunto de atributos técnicos editables.
   - El usuario arrastra o selecciona su archivo CSV (máx. 10 MB). El frontend valida formato y cabeceras (`RN-SIT-092`). Al ser conforme, el botón "Siguiente" se habilita.

2. **Paso 2: Verificar y Validar (Mapeo)**
   - El backend analiza en memoria las filas sin persistir en la base de datos.
   - Para cada fila:
     * Verifica la preexistencia del `Código de Celda` en el inventario (`RN-SIT-107`).
     * Evalúa las columnas que contienen datos nuevos, ignorando aquellas vacías o con `"null"` (`RN-SIT-103`, `RN-SIT-104`).
     * Si se envió un nuevo `Código Único`, valida su existencia en el catálogo maestro de sitios (`RN-SIT-225`).
     * Si se alteró potencia, conector o antena, recalcula y previsualiza los valores derivados de PIRE (`RN-SIT-106`).
   - Renderiza la grilla con badges:
     * OK: Celda existente y datos a modificar conformes.
     * ERROR: Celda inexistente, sitio inválido o dato fuera de rango/catálogo.
   - El botón **"Confirmar"** permanece habilitado incluso si existen registros con error (`RN-SIT-095`).

3. **Paso 3: Confirmar e Importar**
   - Al pulsar "Confirmar", el backend persiste de forma atómica únicamente las filas con estado `OK`.
   - Aplica actualización selectiva sobre los campos informados, preservando intactos los demás atributos.
   - Graba el atributo de auditoría `origen = "carga masiva"` (`RN-SIT-099`).
   - La grilla final despliega los registros exitosos con badge ACTUALIZADO.
   - Se emite el toast de éxito `MSG-SIT-SUC-011` y se habilita el botón "Exportar Errores" si hubo filas rechazadas.

---

### 4.2 Matriz de Lógica de Actualización de Campos

| Campo en Plantilla | Tipo de Dato | Obligatoriedad | Tratamiento si viene Vacío o "null" | Regla de Validación al Informar Dato |
| :--- | :--- | :---: | :--- | :--- |
| **Código de Celda** | Alfanumérico | **MANDATORIO (Sí)** | **Fila rechazada.** Clave primaria de búsqueda. | Debe existir activamente en el inventario de celdas (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Código Único** | Alfanumérico | Opcional | Preserva el sitio actual asociado a la celda. | Debe existir en catálogo de sitios. Permite reasignar la celda a otro sitio (`RN-SIT-225`). |
| **Sector Físico** | Entero positivo | Opcional | Preserva el valor preexistente en BD. | Valida número entero positivo en rango `[1 a 255]`. |
| **Sector Lógico** | Entero positivo | Opcional | Preserva el valor preexistente en BD. | Valida número entero positivo y consistencia tecnológica en LTE (`RN-SIT-097`). |
| **Banda Frecuencia** | Selector / Catálogo | Opcional | Preserva la banda actual de la celda. | Debe existir en catálogo maestro. Dispara recálculo de derivadas de RF (`RN-SIT-106`). |
| **Número Portadora** | Selector / Catálogo | Opcional | Preserva la portadora actual. | Debe existir en catálogo de portadoras. Coherencia en UMTS. |
| **EUTRAN** | Numérico entero | Opcional | Preserva el EUTRAN actual. | Valida número entero hasta 999999999. |
| **CI / SAC** | Numérico entero | Opcional | Preserva el valor actual. | Valida número entero para GSM/UMTS. |
| **Tilt Mecánico** | Decimal con punto | Opcional | Preserva el tilt físico actual. | Valida rango numérico `[-999.99 a 999.99]`. |
| **Tilt Eléctrico** | Decimal con punto | Opcional | Preserva el tilt electrónico actual. | Valida rango numérico `[-999.99 a 999.99]`. |
| **Altura Antena** | Decimal con punto | Opcional | Preserva la altura actual. | Valida rango numérico `[-999.99 a 999.99]`. |
| **Azimuth** | Entero positivo | Opcional | Preserva la orientación geográfica actual. | Valida entero positivo en rango `[0 a 4294967295]` (`RN-SIT-231`). |
| **Modelo Jumper** | Selector / Catálogo | Opcional | Preserva el modelo actual de jumper. | Debe existir en catálogo de modelos de jumper (`RN-SIT-102`). |
| **Longitud Jumper** | Numérico | Opcional | Preserva la longitud actual de jumper. | Valida rango `[0 a 65535]` aplicando redondeo estándar (`RN-SIT-232`). |
| **Pérdida Conector** | Decimal con punto | Opcional | Preserva la pérdida actual en dB. | Valida rango `[-999.99 a 999.99]`. Dispara recálculo de PIRE (`RN-SIT-106`). |
| **Estado Servicio** | Selector / Catálogo | Opcional | Preserva el estado operativo actual. | Valores admitidos: `"En servicio"` o `"Fuera de servicio"` (`RN-SIT-234`). |
| **Fecha Creación / P.E.S.** | Fecha | Opcional | Preserva la fecha actual de la celda. | Formato estructurado `DD/MM/AAAA` (`RN-SIT-234`). |
| **Código Cruce** | Texto | Opcional | Preserva el valor actual. | Longitud máxima hasta 31 caracteres (`RN-SIT-096`). |
| **Modelo Antena** | Selector / Catálogo | Opcional | Preserva el modelo actual de antena. | Debe existir en catálogo. Dispara recálculo de Haz y Ganancia (`RN-SIT-106`). |
| **Nombre Nodo** | Texto | Opcional | Preserva el identificador de nodo actual. | Longitud máxima hasta 127 caracteres (`RN-SIT-096`). |
| **Tecnología** | Selector / Catálogo | Opcional | Preserva la tecnología actual. | Catálogo oficial (`LTE`, `UMTS`, `GSM`, `CAMBIUM`, `NR`, `1X`). |
| **Controlador** | Selector / Catálogo | Opcional | Preserva el controlador actual. | Debe existir en catálogo maestro de controladores si se informa. |
| **LAC / TAC** | Entero | Opcional | Preserva el código de área actual. | Rango técnico numérico `[-32768 a 32767]`. |
| **EnodeB** | Numérico entero | Opcional | Preserva el eNodeB actual. | Valida tipo numérico entero. |
| **Potencia** | Decimal con punto | Opcional | Preserva la potencia actual. | Valida rango `[-999.99 a 999.99]`. Dispara recálculo de PIRE (`RN-SIT-106`). |
| **Modelo Equipo** | Selector / Catálogo | Opcional | Preserva el modelo de equipo actual. | Debe existir en catálogo maestro de equipos (`RN-SIT-102`). |
| **ARFCN** | Texto | Opcional | Preserva el canal actual. | Longitud máxima hasta 200 caracteres. |
| **Subtipo EBC** | Selector / Catálogo | Opcional | Preserva el subtipo actual. | Debe existir en catálogo de subtipos de estación base. |

---

## 5. Reglas de Negocio y Validaciones Aplicables

* **`RN-SIT-103`: Regla de No Alteración por Campo Vacío**  
  Las columnas de atributos recibidas vacías o en blanco en el archivo CSV no limpian ni modifican los valores preexistentes de la celda en la base de datos; la sentencia de actualización omite selectivamente esos campos y preserva los datos vigentes.
* **`RN-SIT-104`: Política de No Vaciado por "null"**  
  El envío explícito del texto literal `"null"`, cadenas de espacios o valores vacíos no actúa como orden de anulación o blanqueo de campos; el motor transaccional descarta el campo para actualización y mantiene íntegro el valor original preexistente.
* **`RN-SIT-105`: Omisión Segura de Filas Sin Cambios**  
  Si todos los valores con datos contenidos en una fila coinciden exactamente con los registros vigentes de la celda en base de datos, el backend omite la ejecución del `UPDATE`, evitando bloqueos y escrituras redundantes.
* **`RN-SIT-106`: Disparadores de Recálculo Automático de Radiofrecuencia**  
  Si la actualización masiva modifica cualquiera de los siguientes atributos: `Banda Frecuencia`, `Modelo Antena`, `Potencia` o `Pérdida Conector`, el sistema recalcula de forma obligatoria y automática:
  1. Ganancia de Antena (dBi) y Amplitud Beam (grados) según modelo de antena.
  2. Potencia Efectiva Irradiada (PIRE) mediante: $\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$.
* **`RN-SIT-107`: Casuísticas de Rechazo Exclusivas de Edición**  
  Una fila se rechaza con badge `ERROR` en caso de:
  - `Código de Celda` inexistente, vacío o nulo en el inventario (`MSG-SIT-ERR-078`).
  - `Código Único` informado que no exista en el inventario de sitios (`MSG-SIT-ERR-077`).
  - Valores fuera de los rangos matemáticos permitidos o no homologados en catálogos.
* **`RN-SIT-225`: Reasignación de Sitio / Código Único en Edición de Celda**  
  Se permite transferir una celda a otra estación base física. Al informar un `Código Único` distinto al actual, el backend comprueba que el nuevo código exista en el catálogo maestro de sitios y reasocia formalmente la celda al nuevo sitio de infraestructura física.
* **`RN-SIT-226`: Alcance de Reporte de Exportación y Auditoría en Mantenimiento**  
  La exportación generada en el Paso 3 del Asistente se enfoca estrictamente en el resultado transaccional del lote (identificador, estado y observaciones de rechazo). No expone columnas comparativas históricas (*"Valor Anterior"* vs *"Valor Nuevo"*). La consulta histórica completa y comparativa reside de forma desacoplada en el módulo de auditoría `MANTENIMIENTO > Seguimiento / Auditoría`.
* **`RN-SIT-099`: Atribución de Origen Carga Masiva**  
  Toda celda actualizada a través de este proceso registrará en su metadato de trazabilidad `origen = "carga masiva"`.

---

## 6. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-011`** | Éxito | `Archivo procesado con éxito.` | Desplegado al concluir la actualización de las celdas válidas en el Paso 3. |
| **`MSG-SIT-ERR-077`** | Error | `El identificador base (Código Único / Código de Celda) no existe en la base de datos.` | El `Código Único` informado para reasignación no existe en la tabla de sitios. |
| **`MSG-SIT-ERR-078`** | Error | `Celda no encontrada: {codigo_celda} no existe en inventario.` | El `Código de Celda` informado en la fila no existe en la base de datos de celdas (`RN-SIT-107`). |
| **`MSG-SIT-ERR-075`** | Error | `{nombre_columna} - El valor excede el rango numérico permitido.` | Parámetro numérico que viola los rangos técnicos permitidos. |
| **`MSG-SIT-ERR-080`** | Error | `Sector Lógico: El sector lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo.` | Intento de alterar celda LTE sin informar sector lógico. |
| **`MSG-SIT-ERR-081`** | Error | `Banda Frecuencia: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Banda de frecuencia no homologada en el catálogo maestro. |

---

## 7. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Ingeniero RF / Gestor de Operaciones"]
        start_node(["🟢 Inicio: Carga Masiva > Editar Celdas"])
        act_sel_editar["📋 Seleccionar Tipo de Importación: 'Editar celdas'"]
        act_descarga_tpl["📋 Descargar Plantilla Base CSV de Edición"]
        act_cargar_archivo["📋 Cargar Archivo CSV con Celdas a Modificar"]
        act_click_siguiente["📋 Clic en botón 'Siguiente'"]
        
        act_revisar_grilla["📋 Revisar Grilla de Previsualización en Paso 2: / Verificar celdas OK / ERROR y autocalculos de RF"]
        decision_confirmar{"¿Desea confirmar / los cambios?"}
        act_click_confirmar["📋 Clic en 'Confirmar' (Paso 3)"]
        
        act_ver_feedback["📋 Visualizar celdas en estado 'ACTUALIZADO' / Toast de éxito y descarga de errores"]
        end_node(["🔴 Fin: Inventario Actualizado sin Vaciado de Datos"])
    end

    subgraph sub_frontend ["Microfrontend Angular 17+"]
        ui_check_rbac{"¿Posee permiso / Editar Celda?"}
        ui_hide_op["🚫 Denegación Silenciosa / No mostrar opción"]
        ui_render_step1["📋 Renderizar Paso 1 (Selector, Botón plantilla y uploader)"]
        ui_valid_file{"¿Formato CSV válido / y peso <= 10MB?"}
        ui_enable_siguiente["📋 Habilitar botón 'Siguiente'"]
        ui_render_step2["📋 Renderizar Paso 2 (Grilla, Badges OK/ERROR, Recálculos RF)"]
        ui_render_step3["📋 Renderizar Paso 3 (Badges ACTUALIZADO, Toast MSG-SIT-SUC-011)"]
    end

    subgraph sub_backend ["Microservicio ms-cell-inventory"]
        be_eval_memoria["⚙️ Validación en Memoria sin Persistir"]
        be_check_celda{"¿Existe Código de Celda / en inventario? (RN-SIT-107)"}
        be_filter_datos["🔍 Descartar columnas vacías o con 'null' (RN-SIT-103, 104)"]
        be_check_site{"¿Informa nuevo Código Único? / (RN-SIT-225)"}
        be_valida_site{"¿Existe nuevo sitio / en catálogo?"}
        be_check_rf_trigger{"¿Modifica banda, antena, / potencia o conector? (RN-SIT-106)"}
        be_recalc_rf["⚡ Recalcular PIRE, Ganancia y Amplitud Beam"]
        be_mark_ok["✅ Marcar fila: OK"]
        be_mark_error["❌ Marcar fila: ERROR con motivo descriptivo"]
        
        be_filter_ok["⚙️ Filtrar exclusivamente filas en estado OK"]
        be_persist_update["💾 Ejecutar UPDATE selectivo sobre campos informados"]
        be_set_origen["🏷️ Grabar origen = 'carga masiva' (RN-SIT-099)"]
        be_emit_kafka["📡 Publicar evento Kafka MSK"]
    end

    start_node --> act_sel_editar
    act_sel_editar --> ui_check_rbac
    ui_check_rbac -->|"No"| ui_hide_op
    ui_check_rbac -->|"Sí"| ui_render_step1
    ui_render_step1 --> act_descarga_tpl
    act_descarga_tpl --> act_cargar_archivo
    act_cargar_archivo --> ui_valid_file
    ui_valid_file -->|"Sí"| ui_enable_siguiente
    ui_enable_siguiente --> act_click_siguiente
    act_click_siguiente --> be_eval_memoria
    
    be_eval_memoria --> be_check_celda
    be_check_celda -->|"No"| be_mark_error
    be_check_celda -->|"Sí"| be_filter_datos
    be_filter_datos --> be_check_site
    be_check_site -->|"Sí"| be_valida_site
    be_valida_site -->|"No existe"| be_mark_error
    be_valida_site -->|"Existe"| be_check_rf_trigger
    be_check_site -->|"No envía"| be_check_rf_trigger
    be_check_rf_trigger -->|"Sí"| be_recalc_rf
    be_recalc_rf --> be_mark_ok
    be_check_rf_trigger -->|"No"| be_mark_ok
    
    be_mark_ok --> ui_render_step2
    be_mark_error --> ui_render_step2
    ui_render_step2 --> act_revisar_grilla
    act_revisar_grilla --> decision_confirmar
    decision_confirmar -->|"Sí"| act_click_confirmar
    
    act_click_confirmar --> be_filter_ok
    be_filter_ok --> be_persist_update
    be_persist_update --> be_set_origen
    be_set_origen --> be_emit_kafka
    be_emit_kafka --> ui_render_step3
    ui_render_step3 --> act_ver_feedback
    act_ver_feedback --> end_node
```

---

## 8. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Optimización de Azimuth y Tilts Preservando Datos Previos
Un ingeniero de radiofrecuencia requiere actualizar el Azimuth y el Tilt Eléctrico de 40 celdas tras un análisis de interferencia:
1. Accede a "Carga Masiva" y selecciona "Editar celdas".
2. Descarga la plantilla y completa únicamente las columnas `Código de Celda`, `Azimuth` y `Tilt Eléctrico`, dejando en blanco las demás columnas.
3. Sube el archivo y avanza al Paso 2.
4. El sistema comprueba que las 40 celdas existen y asigna badge `OK`.
5. Al pulsar "Confirmar", el backend ejecuta `UPDATE` selectivo sobre Azimuth y Tilt Eléctrico; los modelos de antena, potencias y tecnologías preexistentes no sufren modificaciones (`RN-SIT-103`).
6. La grilla muestra las 40 celdas en estado `ACTUALIZADO`.

### Caso de Uso 2: Reasignación de Sitio Físico (Código Único)
Por una reestructuración de infraestructura, la celda `C000192550` es trasladada del sitio `LI07185` al sitio `AR00026`:
1. El usuario carga en el archivo la celda `C000192550` con el nuevo `Código Único = "AR00026"`.
2. El sistema valida que `AR00026` existe activamente en el catálogo maestro de sitios (`RN-SIT-225`).
3. En el Paso 2 marca badge `OK`.
4. Al confirmar, la celda queda formalmente reasociada a `AR00026`, manteniendo sus frecuencias y equipamiento previos.

### Caso de Uso 3: Recálculo Automático de PIRE por Cambio de Potencia
Un operador actualiza la potencia de transmisión de una celda de 43.0 dBm a 46.0 dBm:
1. En la grilla de previsualización (Paso 2), el backend recalcula inmediatamente el valor de PIRE: si la ganancia es 17.5 dBi y la pérdida 2.0 dB, la PIRE pasa automáticamente de 58.5 dBm a 61.5 dBm (`RN-SIT-106`).
2. Al persistir, el nuevo valor de PIRE se graba en base de datos.

---

## 9. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-SIT-016 @smoke @happy_path @edicion_masiva_exitosa
Scenario: Actualización masiva de celdas preservando campos vacíos y recalculando PIRE
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And accede al asistente de Carga Masiva y selecciona la operación "Editar celdas"
  When sube un archivo CSV con 20 filas conteniendo códigos de celda válidos (ej: "C000192827")
  And el archivo actualiza únicamente "Potencia" y "Pérdida Conector", dejando las demás columnas en blanco
  And hace clic en "Siguiente" y valida la previsualización en el Paso 2
  And pulsa el botón "Confirmar" en el Paso 3
  Then el backend actualiza en base de datos las 20 celdas
  And recalcula automáticamente el valor de PIRE en base a la nueva potencia y pérdida
  And los atributos no informados (Azimuth, Tilts, Frecuencias) preservan exactamente sus valores preexistentes
  And se graba el atributo "origen = 'carga masiva'"
  And la grilla final muestra las celdas en estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-016 @happy_path @reasignacion_sitio
Scenario: Reasignación exitosa de sitio (Código Único) durante la edición masiva
  Given la celda "C000193001" se encuentra asociada al sitio "LI07185"
  When el usuario carga en el archivo de edición la celda "C000193001" con Código Único "AR00026" (sitio existente en catálogo)
  And ejecuta la validación y confirmación del lote
  Then el sistema valida la existencia de "AR00026" en la base de datos de sitios
  And actualiza la celda "C000193001" reasociándola al sitio "AR00026"
  And la fila se consolida con estado "ACTUALIZADO"

@HU-SIT-016 @validation @politica_no_vaciado_null
Scenario: Preservación de dato existente ante el envío de literal "null" o vacío
  Given la celda "C000193002" tiene configurado "Azimuth = 120" y "Nombre Nodo = NODO_SUR"
  When el usuario carga dicha celda enviando el texto literal "null" en Azimuth y espacio vacío en Nombre Nodo
  And ejecuta la confirmación de la importación
  Then el backend omite la actualización de ambos campos
  And la celda mantiene en base de datos "Azimuth = 120" y "Nombre Nodo = NODO_SUR"

@HU-SIT-016 @negative @rechazo_celda_inexistente
Scenario: Rechazo de fila por código de celda inexistente en base de datos
  Given el usuario carga en el archivo la celda "C999999999" que no existe en el inventario
  When el sistema ejecuta la validación en el Paso 2
  Then asigna a la fila el badge visual "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-078: Celda no encontrada: C999999999 no existe en inventario"
  And el registro es omitido de la persistencia en el Paso 3

@HU-SIT-016 @negative @rechazo_sitio_reasignado_inexistente
Scenario: Rechazo de reasignación por Código Único inexistente
  Given la celda "C000193003" existe válidamente en el inventario
  When el usuario envía en la columna Código Único el valor "XX99999" inexistente en sitios
  Then el validador en el Paso 2 marca la fila con badge "ERROR"
  And la observación indica "MSG-SIT-ERR-077: Identificador base no existe en la base de datos"
  And la celda no se reasigna ni modifica
```

---

## 10. Evidencias Visuales As-Is, Dependencias y Quality Gates

### 10.1 Evidencias Visuales As-Is
* **Referencia Visual 01:** Paso 1 - Configuración inicial y uploader ([`assets/carga_masiva_cell_inventory_1.png`](assets/carga_masiva_cell_inventory_1.png)).
* **Referencia Visual 02:** Paso 1 - Selección de la opción "Editar celdas" ([`assets/carga_masiva_cell_inventory_2.png`](assets/carga_masiva_cell_inventory_2.png)).
* **Referencia Visual 03:** Paso 1 - Insumos y catálogo de referencia ([`assets/carga_masiva_cell_inventory_3.png`](assets/carga_masiva_cell_inventory_3.png)).
* **Referencia Visual 04:** Paso 2 - Grilla de verificación y mapeo de edición masiva ([`assets/carga_masiva_cell_inventory_4.png`](assets/carga_masiva_cell_inventory_4.png)).
* **Referencia Visual 05:** Paso 3 - Ejecución final con estados "ACTUALIZADO" ([`assets/carga_masiva_cell_inventory_5.png`](assets/carga_masiva_cell_inventory_5.png)).

### 10.2 Dependencias e Interacciones Cross-Domain
* **Historia Base `HU-SIT-014`:** Marco operativo en 3 pasos, persistencia parcial y tolerancia a fallos.
* **Dominio `usuarios`:** Validación de tokens JWT y permisos `Editar Celda` (`sites:cells:edit`).
* **Módulo de Mantenimiento:** `MANTENIMIENTO > Seguimiento / Auditoría` para consulta comparativa desacoplada de auditoría histórica (*"Valor Anterior"* vs *"Valor Nuevo"*, `RN-SIT-226`).

### 10.3 Quality Gates Funcionales (Definition of Ready / Done)
* **DoR (Definition of Ready):**
  - [x] Reglas de no vaciado por blanco o `"null"` formalizadas (`RN-SIT-103`, `RN-SIT-104`).
  - [x] Reasignación de `Código Único` documentada (`RN-SIT-225`).
  - [x] Desacoplamiento de comparativa histórica hacia Mantenimiento acordada (`RN-SIT-226`).
* **DoD (Definition of Done):**
  - [x] 100% de escenarios BDD Gherkin especificados para caminos felices, reasignación y negativas.
  - [x] 5 evidencias visuales locales vinculadas con rutas relativas a `assets/`.
  - [x] Visor interactivo HTML generado y verificado con renderizado Mermaid nativo.
