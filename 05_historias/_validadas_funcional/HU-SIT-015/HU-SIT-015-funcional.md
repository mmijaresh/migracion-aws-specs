---
id: HU-SIT-015
title: "Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-015 -- Especificación Funcional: Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-015
* **Título:** Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil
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
| **1.0.0** | 2026-10-22 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, definiciones consolidadas (nomenclatura C00000000X, estado En servicio por defecto y duplicidad permisiva) y catálogo oficial de reglas de negocio. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Durante los proyectos de expansión, modernización (swap) y encendido de nuevas bandas de telefonía móvil (2G GSM, 3G UMTS, 4G LTE y 5G NR), los equipos de despliegue y planificación de radiofrecuencia (RF) necesitan registrar simultáneamente cientos de celdas en el inventario nacional de telecomunicaciones.

En el sistema legacy, este proceso presentaba severas fricciones:
1. **Ineficiencia por Carga Manual Unitaria:** Cuando los lotes masivos fallaban por inconsistencias en una sola fila, los usuarios debían recurrir al alta celda por celda en formularios individuales, tomando horas para dar de alta una sola estación base multitecnología.
2. **Cálculos Manuales de Ingeniería RF:** Parámetros esenciales de radiación como la Potencia Efectiva Irradiada (PIRE), la apertura de haz y la ganancia de antena se calculaban externamente en hojas de cálculo propensas a errores de transcripción.
3. **Incertidumbre en la Nomenclatura y Estado:** No existía una formalización documentada del identificador asignado por el sistema ni de su estado inicial de servicio tras la carga masiva.

### 2.2 Solución Propuesta
Estandarizar y formalizar la **Opción 1: "Crear celdas"** dentro del Asistente de Carga Masiva en 3 pasos (`HU-SIT-014`):
1. **Paso 1 (Ingesta):** Descarga de plantilla oficial en CSV con 26 columnas técnicas y descarga complementaria de los 9 catálogos de referencia vinculados (bandas, portadoras, antenas, jumpers, equipos, tecnologías, etc.). Carga de archivo CSV (hasta 10 MB).
2. **Paso 2 (Validación en Memoria):** Evaluación sintáctica, validación de integridad referencial contra los sitios (`Código Único`), validación de rangos numéricos y dependencias tecnológicas (LTE exige Sector Lógico y EUTRAN; UMTS exige Portadora). Deducción automática en backend de Ganancia, Apertura de Haz y PIRE (`RN-SIT-100`). Presentación de grilla interactiva con badges `OK` / `ERROR`.
3. **Paso 3 (Confirmación y Alta Atómica):** Persistencia en base de datos de las filas válidas, asignación automática del código correlativo global secuencial bajo nomenclatura **`C00000000X`** (`RN-SIT-222`), inicialización de estado en **`"En servicio"`** (`RN-SIT-223`), asignación de `origen = "carga masiva"` (`RN-SIT-099`) y adopción de la política permisiva As-Is para duplicidad técnica (`RN-SIT-224`).

### 2.3 Valor de Negocio y Beneficios
* **Time-to-Market:** Reducción del tiempo de puesta en servicio de celdas en más de un 80%.
* **Exactitud de Radiofrecuencia:** Autocálculo algorítmico de PIRE y ganancia, asegurando que las herramientas de propagación de RF y fiscalización regulatoria cuenten con datos consistentes.
* **Trazabilidad Total:** Registro automático del origen del alta ("carga masiva"), usuario ejecutor y fecha/hora exacta.

---

## 3. Actores y Permisos (RBAC y Segregación de Negocio)

Conforme a la matriz oficial de seguridad del dominio (`01_glosario/dominios/usuarios.md` y `RN-SIT-093`), el acceso a la creación masiva de celdas requiere atribuciones específicas:

| Rol de Usuario | Permisos Requeridos | Nivel de Visibilidad y Alcance | Capacidades en el Asistente |
| :--- | :--- | :--- | :--- |
| **Ingeniero RF / Planificador Móvil** | `Crear Celda` (`sites:cells:create`) | Global (TDP / Integratel) | Visualiza y selecciona la opción "Crear celdas", descarga plantillas y catálogos, y ejecuta el alta de celdas a nivel nacional. |
| **Gestor de Despliegue Móvil / Operaciones** | `Crear Celda` (`sites:cells:create`) | Global / Asignado | Ejecución de lotes masivos de alta para nuevas estaciones base o expansiones de portadoras. |
| **Contratista Externo (EECC)** | `Crear Celda` (`RN-SIT-005`) | Segregado por Empresa Titular | Puede registrar celdas exclusivamente sobre sitios físicos (`Código Único`) cuya titularidad de infraestructura pertenece a su empresa colaboradora. |
| **Usuario sin permiso de creación** | Sin permiso `Crear Celda` | Sin Acceso a Creación | La opción "Crear celdas" no se renderiza en la lista desplegable del Paso 1 (denegación silenciosa, `RN-SIT-093`). |

---

## 4. Comportamiento de Pantalla y Matriz Exhaustiva de Campos

### 4.1 Comportamiento del Wizard en 3 Pasos

1. **Paso 1: Importar Archivo**
   - El usuario selecciona la opción **"Crear celdas"** en el selector desplegable `Tipo de Importación`.
   - Se habilitan dos botones de descarga:
     * **"DESCARGAR PLANTILLA BASE":** Descarga un archivo CSV formateado en UTF-8 conteniendo exactamente las 26 columnas requeridas con una fila de ejemplo representativa.
     * **"DESCARGAR CATALOGOS":** Descarga un archivo de referencia con los catálogos oficiales vigentes (Banda Frecuencia, Número Portadora, Modelo Jumper, Modelo Antena, Tecnología, Controlador, Modelo Equipo, Subtipo EBC).
   - El usuario arrastra o selecciona su archivo CSV (máximo 10 MB). El cliente valida peso y cabeceras (`RN-SIT-092`). Al ser conforme, el botón "Siguiente" se activa.

2. **Paso 2: Verificar y Validar (Mapeo)**
   - El backend analiza en memoria las filas sin persistir en base de datos.
   - Presenta la grilla de verificación con badges visuales:
     * <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-bold bg-emerald-100 text-emerald-800">OK</span>: Fila completamente íntegra. Muestra calculados en pantalla: `PIRE`, `Ganancia Antena` y `Amplitud Beam`.
     * <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-bold bg-rose-100 text-rose-800">ERROR</span>: Fila observada. Despliega en la columna adyacente el detalle del campo o catálogo rechazado.
   - Dispone de un botón "Exportar" para descargar en Excel/CSV los resultados preliminares.
   - El botón **"Confirmar"** permanece habilitado aun si existen registros en error (`RN-SIT-095`).

3. **Paso 3: Confirmar e Importar**
   - Al pulsar "Confirmar", el backend persiste atómicamente únicamente los registros en `OK`.
   - Para cada celda persistida:
     * Genera automáticamente el `Código de Celda` secuencial bajo formato **`C00000000X`** (`RN-SIT-222`).
     * Asigna automáticamente el `Estado de Servicio` como **`"En servicio"`** (`RN-SIT-223`).
     * Graba el atributo de auditoría `origen = "carga masiva"` (`RN-SIT-099`).
   - La grilla final despliega los registros exitosos con badge <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-bold bg-blue-100 text-blue-800">CREADO</span> y el código de celda generado.
   - Se emite el toast superior de éxito `MSG-SIT-SUC-011` y se habilita el botón "Exportar Errores" si hubo filas rechazadas.

---

### 4.2 Matriz de las 26 Columnas de la Plantilla de Alta

| N° | Columna en Plantilla CSV | Tipo de Dato | ¿Obligatorio? | Valores Posibles / Formato / Catálogo | Regla de Negocio / Validación |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **1** | **Código Único** | Alfanumérico | **Sí** | Identificador de sitio (ej: `LI07185`, `AR00026`). | Existencia obligatoria en BD de sitios (`RN-SIT-094`, `RN-SIT-102`). Si no existe, fila rechazada (`MSG-SIT-ERR-077`). |
| **2** | **Sector Físico** | Entero positivo | **Sí** | Número entero (ej: `1`, `2`, `3`). | Valor entero positivo mayor a cero. |
| **3** | **Sector Lógico** | Entero positivo | **Condicional** | Número entero (ej: `1`, `2`). | **Mandatorio para tecnología LTE** (`RN-SIT-097`, `RN-SIT-102`). Si falta en LTE, emite `MSG-SIT-ERR-080`. |
| **4** | **Banda Frecuencia** | Selector / Catálogo | **Sí** | Catálogo oficial (`700`, `850`, `900`, `1900`, `2100`, `2600`, `3500`). | Debe existir exactamente en el catálogo maestro (`RN-SIT-102`). |
| **5** | **Número Portadora** | Selector / Catálogo | **Condicional** | Número de portadora homologado (ej: `10562`, `10587`). | **Mandatorio para tecnología UMTS** (`RN-SIT-097`, `RN-SIT-102`). Si falta en UMTS, emite `MSG-SIT-ERR-083`. |
| **6** | **EUTRAN** | Numérico entero | **Condicional** | Número entero hasta `999999999`. | **Mandatorio para tecnología LTE** (`RN-SIT-097`). |
| **7** | **CI / SAC** | Numérico entero | **Condicional** | Identificador de celda/área de servicio. | **Mandatorio para GSM y UMTS** (`RN-SIT-097`). |
| **8** | **Tilt Mecánico** | Decimal con punto | **Sí** | Grados de inclinación física `[-999.99 a 999.99]` (ej: `0.0`, `-2.5`). | Validación de rango numérico (`RN-SIT-096`). |
| **9** | **Tilt Eléctrico** | Decimal con punto | **Sí** | Grados de inclinación electrónica `[-999.99 a 999.99]` (ej: `4.0`). | Validación de rango numérico (`RN-SIT-096`). |
| **10** | **Altura Antena** | Decimal con punto | **Sí** | Altura en metros `[-999.99 a 999.99]` (ej: `30.0`, `45.5`). | Validación de rango numérico (`RN-SIT-096`). |
| **11** | **Azimuth** | Entero positivo | **Sí** | Grados de orientación geográfica `[0 a 4294967295]` (ej: `0`, `120`, `240`). | Admite enteros positivos en rango amplio (`RN-SIT-096`, `RN-SIT-231`). |
| **12** | **Modelo Jumper** | Selector / Catálogo | **Sí** | Catálogo de cables jumper (ej: `1/2" SUPERFLEX`, `1/2" STANDARD`). | Debe coincidir con el catálogo de modelos de jumper (`RN-SIT-102`). |
| **13** | **Longitud Jumper** | Entero / Decimal | **Sí** | Longitud en metros `[0 a 65535]` (ej: `3`, `5`). | Si incluye decimales, se redondea según regla estándar de jumper (`RN-SIT-232`). |
| **14** | **Pérdida Conector** | Decimal con punto | **Sí** | Atenuación en dB `[-999.99 a 999.99]` (ej: `1.5`, `2.0`). | Utilizado para deducción de PIRE (`RN-SIT-100`). |
| **15** | **Fecha Creación / P.E.S.** | Fecha | **Sí** | Formato estructurado `DD/MM/AAAA` (ej: `15/10/2026`). | Permite fechas pasadas, presentes o futuras (`RN-SIT-234`). |
| **16** | **Código Cruce** | Texto libre | No | Alfanumérico (máx. 31 caracteres). | Si excede 31 caracteres, genera `MSG-SIT-ERR-093`. |
| **17** | **Modelo Antena** | Selector / Catálogo | **Sí** | Catálogo de antenas (ej: `APXV18-206517S-C`, `AQU4518R4`). | Insumo obligatorio para cálculo de Ganancia y Haz (`RN-SIT-100`, `RN-SIT-102`). |
| **18** | **Nombre Nodo** | Texto libre | **Sí** | Identificador de nodo de red (máx. 127 caracteres). | No puede ser nulo o vacío (`RN-SIT-102`). |
| **19** | **Tecnología** | Selector / Catálogo | **Sí** | `LTE`, `UMTS`, `GSM`, `CAMBIUM`, `NR`, `1X`. | Gobierna las validaciones condicionales de red (`RN-SIT-097`, `RN-SIT-102`). |
| **20** | **Controlador** | Selector / Catálogo | No | Catálogo de RNC / BSC / eNodeB Controller. | Si se envía valor, debe existir en catálogo maestro. |
| **21** | **LAC / TAC** | Entero | No | Código de área de localización/rastreo `[-32768 a 32767]`. | Rango técnico numérico (`RN-SIT-096`). |
| **22** | **EnodeB** | Numérico entero | **Condicional** | Identificador de estación base eNodeB. | **Mandatorio para tecnología LTE** (`RN-SIT-097`). |
| **23** | **Potencia** | Decimal con punto | **Sí** | Potencia en Watts o dBm `[-999.99 a 999.99]` (ej: `43.0`, `46.0`). | Insumo obligatorio para deducción de PIRE (`RN-SIT-100`). |
| **24** | **Modelo Equipo** | Selector / Catálogo | **Sí** | Fabricante/modelo de radio (ej: `RRU3959`, `BBU3900`). | Debe existir en catálogo maestro de equipos (`RN-SIT-102`). |
| **25** | **ARFCN** | Texto | No | Canal de radiofrecuencia (máx. 200 caracteres). | Si se envía, valida longitud máxima. |
| **26** | **Subtipo (EBC)** | Selector / Catálogo | **Sí** | `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, etc. | Debe coincidir con catálogo de subtipos de estación base (`RN-SIT-102`). |

> 🚫 **Campos Excluidos Intencionalmente de la Plantilla de Alta (Asignados por Backend):**
> 1. **`Código de Celda`**: No se solicita en la plantilla. El backend lo autogenera con correlativo secuencial `C00000000X` (`RN-SIT-222`).
> 2. **`Estado de Servicio`**: No se solicita en la plantilla. El backend lo inicializa automáticamente en `"En servicio"` (`RN-SIT-223`).

---

## 5. Reglas de Negocio y Validaciones Aplicables

* **`RN-SIT-099`: Atribución de Origen Carga Masiva**  
  Todo registro de celda originado en este asistente se persistirá con el atributo de trazabilidad `origen = "carga masiva"`, distinguiéndolo de celdas creadas individualmente por interfaz manual (`origen = "manual"`).
* **`RN-SIT-100`: Cálculos Automáticos de Ingeniería RF (PIRE, Ganancia y Haz)**  
  A partir de la frecuencia de servicio (columna 4) y el modelo de antena (columna 17), el motor consulta las características electromagnéticas de la antena:
  - Extrae la **Ganancia de Antena** en dBi.
  - Extrae la **Amplitud Beam** (ancho de haz horizontal en grados).
  - Calcula la **PIRE** mediante la fórmula: $\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$.  
  Los tres valores se persisten directamente en el registro de la celda.
* **`RN-SIT-101`: Aproximación por Límites de Frecuencia**  
  Si la frecuencia del registro no coincide de manera exacta con los rangos tabulados del modelo de antena, el backend aplica un algoritmo heurístico de aproximación al valor paramétrico más cercano dentro de los límites válidos. De no existir coincidencia razonable, almacena valor nulo en los derivados sin rechazar la celda.
* **`RN-SIT-102`: Casuísticas de Rechazo por Fila en Alta Masiva**  
  Una fila se descarta y marca como `ERROR` si incumple cualquiera de las siguientes condiciones:
  1. `Código Único` no existe en la base de datos de sitios.
  2. Discrepancia o inexistencia en cualquiera de los 9 catálogos de referencia vinculados.
  3. Falta de dependencias tecnológicas requeridas (LTE sin Sector Lógico/EUTRAN; UMTS sin Portadora; GSM sin CI/SAC).
  4. Tipos de datos incompatibles o valores fuera de rango numérico.
* **`RN-SIT-222`: Nomenclatura y Correlativo Automático de Código de Celda**  
  El código de celda se genera de manera automática bajo el formato estandarizado **`C00000000X`** (prefijo literal `C` en mayúscula seguido de 9 dígitos numéricos correlativos con relleno de ceros a la izquierda, iniciando históricamente desde `C000000001` hasta `C000193381`). Toda nueva celda persistida en el sistema tomará la secuencia global unívoca iniciando en **`C000193382`**, con independencia del sitio o configuración técnica.
* **`RN-SIT-223`: Asignación Automática por Defecto de Estado de Servicio en Alta**  
  Toda celda creada en el proceso masivo nace automáticamente con el estado operativo **`"En servicio"`**. No se admite el ingreso de estado en la plantilla. Toda modificación posterior de ciclo de vida se realiza a través de la acción individual "Editar celda" (`HU-SIT-033`) o la opción masiva de estado y fechas (`HU-SIT-022`).
* **`RN-SIT-224`: Política Permisiva de Duplicidad de Configuración de Celda (As-Is)**  
  El motor transaccional opera bajo la política permisiva As-Is: permite registrar celdas que compartan exactamente la misma combinación técnica de atributos (`Sector Físico`, `Banda Frecuencia`, `Tecnología` y `Código Único`). El sistema no emite bloqueos ni alertas de colisión, procediendo con la creación y asignación de un código correlativo independiente para cada registro válido.

---

## 6. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-011`** | Éxito | `Archivo procesado con éxito.` | Desplegado al consolidar la persistencia de las celdas válidas en el Paso 3. |
| **`MSG-SIT-ERR-075`** | Error | `{nombre_columna} - El valor excede el rango numérico permitido.` | Parámetro numérico (tilts, altura, azimuth) fuera de límite técnico en Paso 2 (`RN-SIT-096`). |
| **`MSG-SIT-ERR-077`** | Error | `El identificador base (Código Único / Código de Celda) no existe en la base de datos.` | El `Código Único` indicado en la fila no existe en el catálogo de sitios (`RN-SIT-094`, `RN-SIT-102`). |
| **`MSG-SIT-ERR-080`** | Error | `Sector Lógico: El sector lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo.` | Registro de celda LTE que omite el sector lógico (`RN-SIT-097`, `RN-SIT-102`). |
| **`MSG-SIT-ERR-081`** | Error | `Banda Frecuencia: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Banda de frecuencia no homologada en el catálogo maestro (`RN-SIT-102`). |
| **`MSG-SIT-ERR-083`** | Error | `Portadora: La portadora es obligatoria para celdas UMTS y no puede ser nula.` | Registro de celda UMTS que omite el número de portadora (`RN-SIT-097`, `RN-SIT-102`). |
| **`MSG-SIT-ERR-087`** | Error | `Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Modelo de jumper no homologado en el catálogo maestro (`RN-SIT-102`). |
| **`MSG-SIT-ERR-094`** | Error | `Modelo Antena: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Modelo de antena no homologado en el catálogo maestro (`RN-SIT-102`). |

---

## 7. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Ingeniero RF / Gestor de Operaciones"]
        start_node(["🟢 Inicio: Carga Masiva > Crear Celdas"])
        act_sel_crear["📋 Seleccionar Tipo de Importación: 'Crear celdas'"]
        act_descargar_insumos["📋 Descargar Plantilla Base CSV (26 cols) y Catálogos"]
        act_cargar_archivo["📋 Cargar Archivo CSV con Nuevas Celdas (máx. 10 MB)"]
        act_click_siguiente["📋 Clic en botón 'Siguiente'"]
        
        act_revisar_grilla["📋 Revisar Grilla de Previsualización en Paso 2:<br>Badges OK / ERROR y autocalculos de RF"]
        decision_proceder{"¿Desea confirmar<br>la creación?"}
        act_click_confirmar["📋 Clic en 'Confirmar' (Paso 3)"]
        
        act_ver_feedback["📋 Visualizar celdas con badge 'CREADO'<br>y código secuencial C00000000X asignado"]
        end_node(["🔴 Fin: Nuevas Celdas Registradas en Servicio"])
    end

    subgraph sub_frontend ["Microfrontend Angular 17+"]
        ui_check_rbac{"¿Posee permiso<br>Crear Celda?"}
        ui_hide_op["🚫 Denegación Silenciosa / No mostrar opción"]
        ui_render_step1["📋 Renderizar Paso 1 (Botones plantilla, catálogos y uploader)"]
        ui_valid_file{"¿Formato CSV válido<br>y peso <= 10MB?"}
        ui_enable_siguiente["📋 Habilitar botón 'Siguiente'"]
        ui_render_step2["📋 Renderizar Paso 2 (Grilla, 26 mapeos, PIRE, Ganancia, Badges)"]
        ui_render_step3["📋 Renderizar Paso 3 (Feedback CREADO, Toast MSG-SIT-SUC-011)"]
    end

    subgraph sub_backend ["Microservicio ms-cell-inventory"]
        be_eval_memoria["⚙️ Validación en Memoria sin Persistir"]
        be_check_site{"¿Existe Código Único<br>en BD de sitios?"}
        be_check_catalogos{"¿Coincide con los<br>9 catálogos maestros?"}
        be_check_tecnologia{"¿Cumple condicionales<br>(LTE/UMTS/GSM)?"}
        be_calc_rf["⚡ Autocalcular: PIRE = Potencia + Ganancia - Pérdida<br>y deducir Haz/Ganancia de Antena"]
        be_mark_ok["✅ Marcar fila: OK"]
        be_mark_error["❌ Marcar fila: ERROR con detalle de columna"]
        
        be_filter_ok["⚙️ Filtrar exclusivamente filas en estado OK"]
        be_gen_correlativo["🔢 Generar secuencia C00000000X (RN-SIT-222)"]
        be_init_estado["🏷️ Asignar Estado = 'En servicio' (RN-SIT-223)"]
        be_set_origen["🏷️ Grabar origen = 'carga masiva' (RN-SIT-099)"]
        be_persist_atomic["💾 Insertar atómicamente celdas en Aurora PostgreSQL"]
        be_emit_kafka["📡 Publicar evento Kafka MSK"]
    end

    start_node --> act_sel_crear
    act_sel_crear --> ui_check_rbac
    ui_check_rbac -->|"No"| ui_hide_op
    ui_check_rbac -->|"Sí"| ui_render_step1
    ui_render_step1 --> act_descargar_insumos
    act_descargar_insumos --> act_cargar_archivo
    act_cargar_archivo --> ui_valid_file
    ui_valid_file -->|"Sí"| ui_enable_siguiente
    ui_enable_siguiente --> act_click_siguiente
    act_click_siguiente --> be_eval_memoria
    
    be_eval_memoria --> be_check_site
    be_check_site -->|"No"| be_mark_error
    be_check_site -->|"Sí"| be_check_catalogos
    be_check_catalogos -->|"No"| be_mark_error
    be_check_catalogos -->|"Sí"| be_check_tecnologia
    be_check_tecnologia -->|"No"| be_mark_error
    be_check_tecnologia -->|"Sí"| be_calc_rf
    be_calc_rf --> be_mark_ok
    
    be_mark_ok --> ui_render_step2
    be_mark_error --> ui_render_step2
    ui_render_step2 --> act_revisar_grilla
    act_revisar_grilla --> decision_proceder
    decision_proceder -->|"Sí"| act_click_confirmar
    
    act_click_confirmar --> be_filter_ok
    be_filter_ok --> be_gen_correlativo
    be_gen_correlativo --> be_init_estado
    be_init_estado --> be_set_origen
    be_set_origen --> be_persist_atomic
    be_persist_atomic --> be_emit_kafka
    be_emit_kafka --> ui_render_step3
    ui_render_step3 --> act_ver_feedback
    act_ver_feedback --> end_node
```

---

## 8. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Alta Masiva Exitosa de Expansión 4G con Correlativo Oficial
Un planificador de red carga un archivo con 30 nuevas celdas LTE para la región Lima:
1. Accede a "Carga Masiva" y selecciona "Crear celdas".
2. Descarga la plantilla CSV y completa las 26 columnas (omitiendo código de celda y estado).
3. Sube el archivo y avanza al Paso 2.
4. El backend valida los 30 registros, calcula automáticamente Ganancia y PIRE, y renderiza 30 badges verdes `OK`.
5. El usuario hace clic en "Confirmar".
6. El sistema crea las 30 celdas asignando los códigos correlativos correlativos desde `C000193382` hasta `C000194011`, las establece en `"En servicio"`, asigna `origen = "carga masiva"` y emite el toast `MSG-SIT-SUC-011`.
7. Las celdas aparecen inmediatamente en el inventario general listas para su operación.

### Caso de Uso 2: Registro Permisivo de Duplicidad Técnica (As-Is)
Un ingeniero necesita dar de alta una celda compartiendo la misma banda y sector físico en un sitio existente para balanceo de carga:
1. El archivo contiene una celda en `LI07185` con Sector 1, Banda 700 y Tecnología LTE (igual a una celda ya existente).
2. En el Paso 2, el sistema evalúa la fila y asigna badge `OK`.
3. No emite ninguna advertencia ni bloqueo de duplicidad (`RN-SIT-224`).
4. Al confirmar, la celda es persistida exitosamente con su propio código correlativo independiente `C00000000X`.

---

## 9. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-SIT-015 @smoke @happy_path @alta_masiva_exitosa
Scenario: Creación masiva exitosa de celdas con correlativo C00000000X y estado En Servicio
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Crear Celda"
  And accede al asistente de Carga Masiva y selecciona la operación "Crear celdas"
  When sube un archivo CSV con 50 registros válidos asociados al Código Único "LI07185"
  And el archivo no incluye las columnas "Código de Celda" ni "Estado de Servicio"
  And hace clic en "Siguiente" y valida la previsualización en el Paso 2
  And pulsa el botón "Confirmar" en el Paso 3
  Then el backend persiste atómicamente las 50 celdas en base de datos
  And a cada celda se le asigna el código correlativo secuencial bajo formato "C00000000X" (iniciando en C000193382)
  And todas las celdas creadas se inicializan automáticamente con estado "En servicio"
  And se registra el valor "carga masiva" en el atributo de auditoría "origen"
  And los campos "PIRE", "Ganancia Antena" y "Amplitud Beam" quedan calculados y persistidos
  And la interfaz muestra el estado "CREADO" para los 50 registros y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-015 @happy_path @permisividad_duplicidad
Scenario: Registro permisivo de celdas con configuración idéntica (As-Is)
  Given el sitio "LI07185" ya cuenta con una celda activa con Sector Físico 1, Banda 700 y Tecnología LTE
  When el usuario carga una nueva celda en el archivo con los mismos valores de Sector 1, Banda 700, LTE y Código Único "LI07185"
  And ejecuta la validación en el Paso 2
  Then el motor de validación asigna el badge "OK" a la fila
  And no emite ninguna advertencia ni bloqueo por duplicidad técnica
  And al confirmar en el Paso 3, se crea la nueva celda con un código correlativo independiente

@HU-SIT-015 @negative @rechazo_dependencia_lte
Scenario: Rechazo de fila por omisión de Sector Lógico en tecnología LTE
  Given el usuario procesa un archivo donde la fila 8 corresponde a tecnología "LTE" con Sector Lógico en blanco
  When el sistema ejecuta la validación en el Paso 2
  Then asigna a la fila 8 el badge visual "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-080: Sector Lógico es mandatorio para celdas con tecnología LTE"
  And la celda no es persistida en el Paso 3

@HU-SIT-015 @negative @rechazo_dependencia_umts
Scenario: Rechazo de fila por omisión de Portadora en tecnología UMTS
  Given el usuario procesa un archivo donde la fila 12 corresponde a tecnología "UMTS" sin Número de Portadora
  When el sistema ejecuta la validación en el Paso 2
  Then asigna a la fila 12 el badge visual "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-083: Portadora es obligatoria para celdas UMTS y no puede ser nula"
  And la celda no es persistida en el Paso 3

@HU-SIT-015 @validation @autocalculo_pire
Scenario: Verificación de autocálculo de PIRE a partir de potencia, ganancia y pérdida
  Given el usuario carga una celda con Potencia 43.0 dBm, Modelo Antena "AQU4518R4" (Ganancia 17.5 dBi) y Pérdida Conector 2.0 dB
  When el sistema evalúa la fila en el Paso 2
  Then el backend calcula automáticamente el valor de PIRE como 58.5 dBm (43.0 + 17.5 - 2.0)
  And el valor se muestra en la columna de previsualización sin requerir ingreso manual
```

---

## 10. Evidencias Visuales As-Is, Dependencias y Quality Gates

### 10.1 Evidencias Visuales As-Is
* **Referencia Visual 01:** Paso 1 - Configuración inicial y uploader ([`assets/carga_masiva_cell_inventory_1.png`](assets/carga_masiva_cell_inventory_1.png)).
* **Referencia Visual 02:** Paso 1 - Selección de la opción "Crear celdas" ([`assets/carga_masiva_cell_inventory_2.png`](assets/carga_masiva_cell_inventory_2.png)).
* **Referencia Visual 03:** Paso 1 - Descarga de catálogos de referencia vinculados ([`assets/carga_masiva_cell_inventory_3.png`](assets/carga_masiva_cell_inventory_3.png)).
* **Referencia Visual 04:** Paso 2 - Grilla de mapeo de 26 selectores y estados de validación ([`assets/carga_masiva_cell_inventory_4.png`](assets/carga_masiva_cell_inventory_4.png)).
* **Referencia Visual 05:** Paso 3 - Ejecución final con estados "CREADO" y códigos asignados ([`assets/carga_masiva_cell_inventory_5.png`](assets/carga_masiva_cell_inventory_5.png)).

### 10.2 Dependencias e Interacciones Cross-Domain
* **Historia Base `HU-SIT-014`:** Hereda la arquitectura del asistente guiado en 3 pasos, el motor transaccional en memoria y la persistencia parcial tolerante a fallos.
* **Dominio `usuarios`:** Validación de tokens JWT y permisos `Crear Celda` (`sites:cells:create`).
* **HU Hija `HU-SIT-033`:** Edición individual de celdas para eventuales modificaciones de estado post-creación.

### 10.3 Quality Gates Funcionales (Definition of Ready / Done)
* **DoR (Definition of Ready):**
  - [x] Regla de nomenclatura correlativa `C00000000X` e inicialización en `"En servicio"` homologadas por el analista funcional.
  - [x] Política permisiva de duplicidad técnica documentada formalmente (`RN-SIT-224`).
  - [x] Matriz de las 26 columnas de la plantilla y exclusión de identificador/estado aprobadas.
* **DoD (Definition of Done):**
  - [x] 100% de escenarios BDD Gherkin especificados para caminos felices, validaciones condicionales y fórmulas de RF.
  - [x] 5 evidencias visuales locales vinculadas con rutas relativas a `assets/`.
  - [x] Visor interactivo HTML generado y verificado con renderizado Mermaid nativo.
