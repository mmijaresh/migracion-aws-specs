---
flow_id: "FLUJO-FIJ-REG-CV-INTEGRAL-MASIVO"
name: "Flujo Oficial de Registro Masivo Integral de Itemplan (Crecimiento Vertical)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
    - "HU-FIJ-002"
    - "HU-FIJ-003"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories:
    - "HU-FIJ-025"
legacy_trace:
  route: "getRegCvIntegralMasivo"
  permission_db_id: 398
  controller: "controllers/cf_crecimiento_vertical/C_reg_itemplan_cv_integral_masivo.php"
  view: "views/vf_crecimiento_vertical/v_registro_itemplan_cv_integral_masivo.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
---

# Flujo Oficial de Registro Masivo Integral de Itemplan en Crecimiento Vertical (`getRegCvIntegralMasivo`)

> **Identificador del Flujo:** `FLUJO-FIJ-REG-CV-INTEGRAL-MASIVO`  
> **Propósito Operativo:** Administrar la ingesta, validación síncrona y alta masiva en lote de obras e Itemplans para proyectos de Crecimiento Vertical / Edificios bajo modalidad Integral mediante archivo de datos tabular (.xls/.xlsx).  
> **Ruta Legacy de Acceso:** `getRegCvIntegralMasivo` (Permiso DB: `398` - Registro Masivo Integral)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo de **Registro Masivo Integral de Itemplan** (`getRegCvIntegralMasivo`) constituye la interfaz transaccional especializada para la incorporación por lotes de proyectos y subproyectos de Cableado de Edificios / Crecimiento Vertical bajo modelo de contratación integral. Proporciona a los gestores operativos la capacidad de cargar plantillas de datos tabulares, validar la consistencia geográfica y técnica de cada registro de forma síncrona, asignar la central y zonal correspondiente, determinar el requerimiento de cotización de red y dar de alta de forma atómica los expedientes de obra en el repositorio de Red Fija.

### 1.2 Alcance Funcional
Aplica a todos los usuarios del dominio Red Fija con rol autorizado para la gestión de proyectos de Crecimiento Vertical / Cableado de Edificios (Gestor de Obra Integratel, Validador Técnico y Administrador del Sistema) que requieran procesar expedientes masivos bajo subproyectos integrales (como Cableado de Edificios Residencial Integral, Overlay Integral o Megaproyectos Integrales).

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | Gestor de Obra Integratel | Validador Técnico PQT | Jefe de Obra EECC | HubLean Core (Sistema Orquestador) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Carga de Plantilla Excel (.xls/.xlsx)** | **A / R** | I | - | **C** (Control de Sesión y Permisos) |
| **2. Validación de Campos y Consistencia Cartográfica** | **R** | C | - | **A** (Resolución de Central y Bounding Box) |
| **3. Generación de Correlativos de Itemplan** | I | I | - | **A / R** (Asignación Transaccional en Base de Datos) |
| **4. Notificación y Despliegue de Resultados** | I | I | I | **A / R** (Presentación de Grilla con Observaciones) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra Integratel | `GESTOR DE OBRA [ID 92]` | **A / R** | `fija:itemplan:create`, `fija:itemplan:view` |
| `sub_validador` | Validador Técnico PQT | `VALIDADOR PQT [ID 51]` | **C** | `fija:itemplan:read` |
| `sub_eecc` | Jefe de Obra EECC | `JEFE DE OBRA EECC [ID 91]` | **I** | `fija:itemplan:view` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Seguridad RBAC
1. **Autenticación y Sesión Activa:** El usuario debe poseer una sesión válida en la plataforma y el permiso `398` asignado en el árbol de permisos de Red Fija.
2. **Estructura Tabular Conforme:** El archivo a procesar debe poseer extensión `.xls` o `.xlsx` y seguir estrictamente el orden de columnas definido en la plantilla modelo de registro masivo integral.
3. **Valores Numéricos Puros en Coordenadas:** Las columnas de latitud y longitud no deben contener fórmulas de hoja de cálculo ni caracteres alfabéticos.

### 2.2 Catálogo de Proyectos y Subproyectos Integrales Vinculados
El módulo procesa solicitudes asociadas al proyecto de Cableado de Edificios y sus variantes integrales:

| Código / ID Referencia | Denominación del Proyecto / Subproyecto | Vigencia / Plazo Estándar | Modalidad Operativa |
|:---:|---|:---:|---|
| Proyecto 21 | CABLEADO DE EDIFICIOS (CV) | Permanente | Proyecto Macro |
| Subproyecto 663 | CABLEADO DE EDIFICIOS RESIDENCIAL - INTEGRAL | 60 días | Bucle Integral |
| Subproyecto 665 | CABLEADO DE EDIFICIOS RESIDENCIAL OVERLAY - INTEGRAL | 60 días | Bucle Integral |
| Subproyecto 670 | MEGAPROYECTOS INTEGRAL | 60 días | Bucle Integral |
| Subproyecto 671 | MEGAPROYECTOS OVERLAY INTEGRAL | 60 días | Bucle Integral |
| Subproyecto 693 | CABLEADO DE EDIFICIO CTO EXPRESS | 60 días | Bucle Integral |
| Subproyecto 703 | CABLEADO DE EDIFICIO CTO EXPRESS - 2 CTO | 60 días | Bucle Integral |

### 2.3 Catálogo Maestro de Estaciones Técnicas y Centrales
El alta y configuración de obras en Crecimiento Vertical impacta de forma directa sobre las estaciones del Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido y empalmes) |
| 06 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 07 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 08 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 09 | `INST. TROBA` | Instalación de Trobadas HFC |
| 10 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 11 | `PIN` | Planta Interna (Salas MDF / Core) |
| 12 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 13 | `UM` | Última Milla de cliente final |
| 14 | `AT. CLIENTE` | Atención técnica y acometida |
| 15 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 16 | `FO_DIST` | Fibra Óptica Distribuidora |
| 17 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 19 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 20 | `LICENCIA` | Gestiones municipales y permisos viales |
| 21 | `ADICIONALES_EXTRA` | Obras complementarias no estandarizadas |
| 22 | `MANTENIMIENTO` | Mantenimiento preventivo y correctivo |
| 23 | `RUTA COAX` | Canalización y tendido coaxial |
| 24 | `TRANSPORTE` | Enlaces de alta capacidad / Backhaul |
| 25 | `POSTE` | Izado y mantenimiento de posteado |
| 26 | `INFRAESTRUCTURA` | Obras civiles, cámaras y canalizaciones |
| 27 | `SIN TAPA` | Regularización de buzones sin tapa |
| 28 | `TAPA DAÑADA` | Sustitución de tapas de buzón deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga Masiva de Obras Integrales (`#tab_registro`)
1. **Acceso a la Consola:** El gestor ingresa a la vista transaccional y visualiza las directivas operativas de llenado y el enlace para la descarga de la plantilla modelo oficial.
2. **Selección del Archivo:** Mediante el selector de archivos, el operador adjunta la hoja de cálculo local con los registros de obras a incorporar.
3. **Ejecución de la Ingesta:** Al accionar el botón de confirmación, el indicador visual de progreso se inicializa y avanza conforme se transfieren y validan los datos.
4. **Verificación de Reglas Fila por Fila:** Por cada fila del archivo, el sistema efectúa la resolución de catálogo para el proyecto y subproyecto, determina la central geográfica más cercana por proximidad espacial, valida la consistencia de coordenadas y el indicador de requerimiento de cotización.
5. **Generación del Código Itemplan:** Para las filas que cumplen con la totalidad de criterios técnicos, se genera el identificador unívoco de obra y se asigna el estado operativo inicial según la naturaleza del subproyecto.
6. **Retorno de la Matriz de Resultados:** El sistema renderiza la tabla de control detallando el número de fila, el código Itemplan generado (o vacío en caso de inconsistencia), el subproyecto y la observación de validación respectiva.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Registro Masivo Integral"] --> nav_reg["🖥️ Acceso a Consola Masiva Integral"]
    nav_reg --> download_tpl["📥 Descargar Plantilla Modelo Oficial"]
    download_tpl --> upload_file["📁 Cargar Plantilla Masiva de Obras e Itemplans"]
    upload_file --> proc_batch["⚙️ Validar Formato, Zonas y Duplicidad de Archivo"]
    proc_batch --> dec_val{"¿Registros Validados Correctamente?"}
    dec_val -->|Sí| exec_batch["✅ Procesar Ingesta y Crear Obras Masivas"]
    dec_val -->|No| err_batch["⚠️ Generar Tabla de Control con Inconsistencias"]
    exec_batch --> end_ok["🔴 Fin: Carga Masiva Completada"]
    err_batch --> end_ok
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra Integratel
    participant FE as Consola Web Frontend
    participant ORQ as Sistema Orquestador
    participant DB as Repositorio Transaccional

    U->>FE: 1. Adjunta archivo Excel y solicita procesamiento
    FE->>ORQ: 2. Transfiere archivo en lote para validación
    ORQ->>DB: 3. Consulta catálogos de proyectos, subproyectos y cobertura zonal
    DB-->>ORQ: 4. Retorna parámetros de validación territorial
    ORQ->>DB: 5. Registra expedientes de obra y genera correlativos
    DB-->>ORQ: 6. Confirma persistencia de registros válidos
    ORQ-->>FE: 7. Retorna matriz de auditoría con resultados
    FE-->>U: 8. Despliega resumen de creación y observaciones
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#import_form` | Formulario Multipart | Vista transaccional | Gestiona la captura y transmisión del archivo en lote. |
| `#fileExcelKit` | Input de Archivo | Formato `.xls`, `.xlsx` | Campo obligatorio para la selección de la plantilla de obras. |
| `btnAceptar` | Botón de Acción (`input[type=submit]`) | Disparador de procesamiento | Inicia la validación y el cálculo del progreso de carga. |
| `#data-table` | Grilla de Resultados | Tabla de auditoría | Presenta el consolidado con columnas Nro, Itemplan, Subproyecto y Observación. |
| `#contProgres` | Indicador Gráfico | Componente de progreso porcentual | Refleja visualmente los estados de transferencia (40%, 70%, 100%). |
| `linkPlantilla` | Enlace de Descarga | Archivo `modelo_registro_itemplan_masivo_integral.xlsx` | Permite obtener la estructura canónica de columnas para la carga. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Caducidad o ausencia de sesión activa | `MSG-FIJ-001` | Sesión Invalida | SEGURIDAD | Bloqueo / Redirección | "La sesión ha expirado, recargue la página" |
| Subproyecto no registrado o mal digitado | `MSG-FIJ-002` | Subproyecto No Hallado | GESTOR | Notificación en Grilla | "VERIFICAR QUE ESTE BIEN ESCRITO EL SUBPROYECTO." |
| Central no localizada por coordenadas | `MSG-FIJ-003` | Central No Encontrada | OPERACIONES | Notificación en Grilla | "ERROR INTERNO, CENTRAL NO ENCONTRADO." |
| Zonal no determinada para la obra | `MSG-FIJ-004` | Zonal No Hallada | OPERACIONES | Notificación en Grilla | "VERIFICAR QUE ESTE BIEN ESCRITO LA ZONAL." |
| Longitud geográfica nula o no numérica | `MSG-FIJ-005` | Longitud Inválida | GESTOR | Notificación en Grilla | "DEBE INGRESAR LA LONGITUD VALIDO2." |
| Latitud geográfica nula o no numérica | `MSG-FIJ-006` | Latitud Inválida | GESTOR | Notificación en Grilla | "DEBE INGRESAR LA LATITUD VALIDO." |
| Proyecto principal vacío o no identificado | `MSG-FIJ-007` | Proyecto Ausente | GESTOR | Notificación en Grilla | "DEBE INGRESAR EL PROYECTO." |
| Indicador operativo de obra no especificado | `MSG-FIJ-008` | Indicador Ausente | GESTOR | Notificación en Grilla | "DEBE INGRESAR EL INDICADOR." |
| Nombre del plan u obra no ingresado | `MSG-FIJ-009` | Nombre Plan Vacío | GESTOR | Notificación en Grilla | "DEBE INGRESAR EL NOMBRE DEL PLAN." |
| Requerimiento de cotización sin valor válido | `MSG-FIJ-010` | Cotización Inválida | GESTOR | Notificación en Grilla | "DEBE INGRESAR SI O NO." |
| Inconsistencia en la inserción de registros | `MSG-FIJ-011` | Error Transaccional | SISTEMAS | Reversión de Lote | "Hubo un error interno en la transacción" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** La transición del ciclo de vida del Itemplan debe respetar estrictamente la secuencia operativa predefinida.
- **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** Toda operación requiere autenticación válida y perfil con permiso 398 activo en la plataforma.
- **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Verificación integral del estado técnico y operativo antes de cualquier procesamiento transaccional.
- **RN-FIJ-016 (Parámetros de Diseño y Carga Masiva en Crecimiento Vertical):** El alta inicial se realiza mediante carga masiva de Itemplans asignando el flujo de cotización y diseño correspondiente.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta y Validación Cartográfica en Lote de Obras Integrales [HU-FIJ-001]
* **Propósito Operativo:** Permitir la subida de un archivo tabular con múltiples obras y verificar la validez sintáctica de cada fila, incluyendo coordenadas de latitud y longitud dentro del marco territorial peruano.
* **Criterios de Entrada:** Archivo en formato `.xls` o `.xlsx` conteniendo columnas de proyecto, subproyecto, coordenadas X/Y, indicador, nombre de obra y requerimiento de cotización.
* **Lógica de Decisión y Reglas de Negocio:** Comprobar que latitud y longitud sean valores numéricos válidos. Determinar la central y zonal geográfica más cercana por proximidad espacial. Si algún campo obligatorio está ausente, registrar el quiebre descriptivo en la observación de la fila.
* **Resultado y Efecto de Negocio:** Conjunto de filas estructuradas y etiquetadas como aptas para la creación o marcadas con mensaje de rechazo para corrección del operador.
* 📌 *Traza Legacy de Verificación:* Método `regItemplanCvIntegralMasivo` en `C_reg_itemplan_cv_integral_masivo.php` e invocación a `_getCentralCercana()`.

#### Capacidad 2: Asignación de Correlativos y Alta Atómica de Obras de Crecimiento Vertical [HU-FIJ-002]
* **Propósito Operativo:** Generar el identificador unívoco de Itemplan y registrar de forma atómica en base de datos cada obra validada bajo la parametrización del subproyecto integral correspondiente.
* **Criterios de Entrada:** Registros validados con proyecto, subproyecto, central, zonal y coordenadas.
* **Lógica de Decisión y Reglas de Negocio:** Generar correlativo de Itemplan mediante el servicio de numeración de Red Fija para la zonal y proyecto. Establecer el estado inicial del plan en pre-diseño o pre-registro según el tipo de subproyecto. Persistir la obra con indicación de paquetizado y registrar la bandera de cotización de red.
* **Resultado y Efecto de Negocio:** Expedientes de obra persistidos en base de datos listos para el ciclo de diseño y despliegue técnico.
* 📌 *Traza Legacy de Verificación:* Métodos `getItemplanPlanObra` e `inserMasivoItemplan` en `m_utils.php`.

#### Capacidad 3: Publicación de Matriz de Auditoría y Control de Inconsistencias [HU-FIJ-003]
* **Propósito Operativo:** Renderizar al operador una grilla consolidada de resultados que certifique las obras dadas de alta e individualice las filas con errores para su subsanación inmediata.
* **Criterios de Entrada:** Lista de filas procesadas con número correlativo, código de Itemplan asignado (si fue exitoso), subproyecto y texto de observación.
* **Lógica de Decisión y Reglas de Negocio:** Consolidar los registros de éxito y las observaciones de inconsistencia en una grilla interactiva, actualizando el indicador porcentual de progreso al 100%.
* **Resultado y Efecto de Negocio:** Visibilidad inmediata de los resultados del procesamiento masivo y trazabilidad de los expedientes generados.
* 📌 *Traza Legacy de Verificación:* Método `getTablaItems` en `C_reg_itemplan_cv_integral_masivo.php` y actualización dinámica de `#contTablaItems` en `v_registro_itemplan_cv_integral_masivo.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los expedientes generados a través de la carga masiva integral impactan en los siguientes procesos downstream:
1. **Bandeja de Validación de Cotizaciones:** Las obras marcadas con requerimiento de cotización quedan disponibles para la asignación de costos y revisión presupuestal.
2. **Módulo de Asignación y Elaboración de Diseño:** Las obras en pre-diseño pasan a la bandeja de ingeniería para la elaboración de la trama técnica y expediente por parte de la contrata adjudicada.
3. **Eventos Kafka de Dominio:** Emisión del evento de alta de obra para sincronización con sistemas satélites y microservicios target de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Carga Masiva Exitosa de Obras Integrales (Happy Path)**
  * **Dado que** el Gestor de Obra Integratel accede a la ruta `/getRegCvIntegralMasivo` con sesión activa y permiso 398,
  * **Cuando** selecciona y sube una plantilla Excel válida con datos correctos de proyecto, subproyecto, coordenadas de Lima y requerimiento de cotización,
  * **Entonces** el sistema procesa la totalidad de filas, genera los códigos de Itemplan correspondientes, da de alta las obras en base de datos y despliega la grilla de control con el estado de registro correcto de cada ítem.

* **Escenario 2: Detección y Notificación de Coordenadas Inválidas**
  * **Dado que** una fila de la plantilla contiene coordenadas alfabéticas o vacías,
  * **Cuando** el sistema ejecuta la validación del archivo en lote,
  * **Entonces** la fila es marcada con la observación `DEBE INGRESAR LA LATITUD VALIDO` o `DEBE INGRESAR LA LONGITUD VALIDO2`, no se genera Itemplan para dicho registro y se informa en la grilla para corrección del operador.

* **Escenario 3: Rechazo por Subproyecto Inexistente**
  * **Dado que** se ingresa una denominación de subproyecto no registrada en el catálogo,
  * **Cuando** el sistema efectúa la consulta del identificador correspondiente,
  * **Entonces** la fila se detiene con la advertencia `VERIFICAR QUE ESTE BIEN ESCRITO EL SUBPROYECTO`, impidiendo la creación errónea de la obra.
