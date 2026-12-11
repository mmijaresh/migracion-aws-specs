---
flow_id: "FL-FIJ-RT-REGINDPI"
name: "Flujo Oficial de Negocio: Registro Individual de Obra de Planta Interna (Registro Obra PIN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "planta_interna"
application: "HubLean / Plan Obra 2.0 / Genesis"
version: "2.2.0"
status: "Oficial"
parent_flow: "planta_interna.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
    - "HU-FIJ-256"
    - "HU-FIJ-257"
  antecessor_stories: []
  successor_stories:
    - "HU-FIJ-243"
legacy_trace:
  route_standard: "/regindPI"
  route_no_zonal: "/regindPI?zona=true"
  permission_db_id_standard: 92
  permission_db_id_no_zonal: "REF-604"
  permission_name_standard: "Registro Obra PIN"
  permission_name_no_zonal: "Registro Obra PIN (Sin Rest. Zona)"
  controller: "cf_plan_obra/C_planobra_pi.php"
  view: "vf_plan_obra/v_registro_individual_pi.php"
rbac:
  permission_92_standard:
    total_profiles: 16
    scope: "fija:pin:gestor"
    exclusive_role: "Gestor de Integratel (TDP)"
  permission_ref604_no_zonal:
    total_profiles: 9
    scope: "fija:pin:nacional"
    exclusive_role: "Jefaturas y Soporte Central (TDP)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-036"
  - "RN-FIJ-037"
  - "RN-FIJ-038"
  - "RN-FIJ-039"
---

# Flujo Oficial de Negocio: Registro Individual de Obra de Planta Interna (Registro Obra PIN) (`/regindPI`)

> **Identificador del Flujo:** `FL-FIJ-RT-REGINDPI`  
> **Propósito Operativo:** Alta individual de proyectos, acondicionamiento de cabeceras, salas de transmisión y formalización de nuevas obras e Itemplans de Planta Interna (PIN), ejecutando la cascada determinística de Zonal y EECC, validación bloqueante de cupos por subproyecto y emisión del código identificador inicial.  
> **Hito en el Macro-Flujo Maestro:** **Hito 9.1: Registro de Obra PIN** en [planta_interna.md](planta_interna.md)  
> **Flujo Sucesor Inmediato:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md) (Hito 9.2: Cotización de Obra PIN)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0` / `Genesis`  
> **Rutas Oficiales de Acceso:**  
> • *Modalidad Estándar (Con Restricción de Zona):* `/regindPI` (Permiso DB: `92` — **Registro Obra PIN**, 16 perfiles TDP)  
> • *Modalidad Especial (Sin Restricción de Zona):* `/regindPI?zona=true` (Permiso Ref: `REF-604` — **Registro Obra PIN (Sin Rest. Zona)**, 9 perfiles TDP)  
> **Controlador Backend Legacy:** `cf_plan_obra/C_planobra_pi.php` | **Vista Legacy:** `vf_plan_obra/v_registro_individual_pi.php`  
> **Catálogo Geográfico Insumo:** [fija_catalogo_centrales.csv](../../../../../01_glosario/insumos/fija/fija_catalogo_centrales.csv) (935 centrales y nodos con asignación territorial de EECC)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-255`, `HU-FIJ-256`, `HU-FIJ-257`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-036](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto), [RN-FIJ-037](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-037-asignación-restricción-y-flexibilidad-de-empresa-colaboradora-eecc-por-zona-y-trazabilidad-geográfica), [RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología), [RN-FIJ-039](../../../../../01_glosario/reglas_negocio/fija.md)  

---

## 1. Identificación, Actores y Responsabilidad Exclusiva

### 1.1 Actores y Responsabilidad Exclusiva
* **Rol Responsable Único:** **Gestor de Integratel (TDP)**.
* **Segregación Operativa:** Es el encargado de registrar, configurar y formalizar el alta de nuevas obras e Itemplans de Planta Interna en la plataforma.
* **Aislamiento Funcional:** La Empresa Colaboradora (**EECC**) **NO opera este formulario de creación inicial**. Su intervención inicia formalmente en la etapa posterior de cotización ([bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md)) una vez que el Itemplan ha sido creado por TDP.

### 1.2 Objetivo del Módulo
Dar de alta un nuevo Itemplan de Planta Interna mediante el despliegue del formulario modal interactivo **"AGREGAR PLAN OBRA"**, vinculando los parámetros obligatorios de proyecto, subproyecto dependiente, central técnica o MDF, zonificación geográfica, empresa colaboradora asignada, programación de fechas operativas y generación del nombre de plan derivado del lugar de ejecución.

### 1.3 Dualidad Operativa de Registro (Con Restricción vs Sin Restricción de Zona)

Conforme a la matriz de gobernanza territorial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el módulo dispone de dos modalidades operativas según el perfil de seguridad del usuario:

| Criterio / Parámetro | Modalidad 1: Registro Obra PIN (Estándar) | Modalidad 2: Registro Obra PIN (Sin Rest. Zona) |
| :--- | :--- | :--- |
| **Ruta Web y Permiso** | `/regindPI` (Permiso DB ID: `92`) | `/regindPI?zona=true` (Permiso Ref: `REF-604`) |
| **Denominación Oficial** | **Registro Obra PIN** | **Registro Obra PIN (Sin Rest. Zona)** |
| **Perfiles Autorizados** | 16 perfiles TDP (Gestores de Redes, PIN e Ingeniería) | 9 perfiles TDP (Jefaturas, TI Soporte y Despliegue Soporte) |
| **Selección de Central** | Menú desplegable con catálogo de 935 sitios | Menú desplegable con catálogo de 935 sitios |
| **Asignación de Zonal** | Autocompletada automáticamente (ReadOnly) | Autocompletada automáticamente (ReadOnly) |
| **Asignación de EECC** | Automática y Bloqueada: Asigna inmutablemente la EECC titular de la central según [fija_catalogo_centrales.csv](../../../../../01_glosario/insumos/fija/fija_catalogo_centrales.csv). | Libre y Desbloqueada: El selector queda abierto para que el gestor seleccione libremente cualquier EECC sobre cualquier MDF a nivel nacional. |
| **Trazabilidad y Auditoría** | Registro estándar en `planobra`. | Registro en `planobra` con estampa obligatoria de excepción en bitácora de zona (`log_planobra`). |

### 1.4 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo maestro de identidades [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso al módulo se encuentra estrictamente delimitado a personal interno de Telefónica / Integratel (TDP), prohibiendo el acceso a empresas contratistas:

#### A. Perfiles Autorizados para Modalidad Estándar (Permiso DB ID `92` - `Registro Obra PIN`):

| ID Perfil | Nombre Oficial del Perfil Técnico | Área Funcional | Scope JWT Requerido | Rol Operativo y Atribuciones en el Módulo |
| :---: | :--- | :--- | :---: | :--- |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería | `fija:pin:gestor` | **Gestor Titular PIN:** Alta formal de expedientes de Planta Interna en salas técnicas y centrales. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería | `fija:pin:gestor` | **Gestor Territorial:** Registro y supervisión de obras en centrales zonales asignadas. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Redes TDP:** Creación de obras para proyectos de transporte y conmutación. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija | `fija:jefe:aprobador` | **Jefatura de Despliegue TDP:** Creación y supervisión de obras estratégicas de despliegue. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija | `fija:admin:soporte` | **Soporte de Despliegue TDP:** Asistencia y alta operativa de proyectos de red fija. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería | `fija:pin:soporte` | **Soporte de Ingeniería TDP:** Mantenimiento y apertura de expedientes técnicos. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería | `fija:jefe:aprobador` | **Jefatura de Territorio TDP:** Control jerárquico de planes de inversión en centrales. |
| `149` | **`TI_SOPORTE`** | Soporte TI Central | `fija:admin:ti` | **Soporte TI TDP:** Configuración y creación de obras para soporte o regularizaciones. |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Apagados:** Apertura de obras para desmontajes y adecuación de cabeceras. |
| `113` | **`MAYORISTA_GESTOR`** | Despliegue Mayorista | `fija:mayorista:gestor` | **Gestor Mayorista PIN:** Alta de obras para compartición de infraestructura con terceros. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operaciones y Mantenimiento | `fija:oym:gestor` | **Gestor O&M Zonal:** Registro de obras de adecuación operativa y mantenimiento en salas. |
| `154` | **`CALIDAD_BUCLE_GESTOR`** | Calidad y Procesos | `fija:calidad:gestor` | **Auditor de Calidad:** Registro de planes de remediación y optimización de bucle. |
| `155` | **`CALIDAD_SBEFLM_GESTOR`** | Calidad y Procesos | `fija:calidad:gestor` | **Auditor SBEFLM:** Apertura de expedientes para aseguramiento de calidad de servicio. |
| `156` | **`CALIDAD_BUCLE_GESTOR_APROBADOR`** | Calidad y Procesos | `fija:calidad:aprobador` | **Aprobador Calidad Bucle:** Gestión y creación de obras de aseguramiento técnico. |
| `157` | **`CALIDAD_SBEFLM_GESTOR_APROBADOR`** | Calidad y Procesos | `fija:calidad:aprobador` | **Aprobador SBEFLM:** Formalización de obras preventivas y de remediación. |
| `158` | **`CALIDAD_JEFE`** | Calidad y Procesos | `fija:jefe:aprobador` | **Jefatura de Calidad:** Supervisión y alta de proyectos de control de planta. |

#### B. Perfiles Autorizados para Modalidad Sin Restricción de Zona (Permiso Ref `REF-604` - `Registro Obra PIN (Sin Rest. Zona)`):

| ID Perfil | Nombre Oficial del Perfil Técnico | Área Funcional | Scope JWT Requerido | Rol Operativo y Atribuciones Especiales |
| :---: | :--- | :--- | :---: | :--- |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija | `fija:jefe:aprobador` | **Jefatura Despliegue:** Atribución de asignación libre de EECC nacional sobre cualquier central. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería | `fija:jefe:aprobador` | **Jefatura Territorio:** Adjudicación de obras PIN a contratas especializadas fuera de zona. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija | `fija:admin:soporte` | **Soporte Despliegue:** Bypass operativo autorizado de zonificación de contratas. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería | `fija:pin:soporte` | **Soporte Ingeniería:** Adjudicación libre de EECC para proyectos de alcance interzonal. |
| `149` | **`TI_SOPORTE`** | Soporte TI Central | `fija:admin:ti` | **Soporte TI Nacional:** Bypass territorial para correcciones operativas y migraciones. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Redes:** Habilitado para adjudicar contratas en proyectos troncales de red. |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Apagados:** Asignación libre de contratas de desmantelamiento especializado. |
| `113` | **`MAYORISTA_GESTOR`** | Despliegue Mayorista | `fija:mayorista:gestor` | **Gestor Mayorista:** Adjudicación nacional de contratas en convenios inter-operadores. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operaciones y Mantenimiento | `fija:oym:gestor` | **Gestor O&M:** Asignación de contratas especializadas para emergencias regionales. |

---

## 2. Pantalla Principal y Acceso al Modal de Registro

### 2.1 Vista Base de la Consola
Al ingresar a la ruta del módulo (`/regindPI`), el usuario accede a la vista base de Planta Interna que presenta:
1. **Cabecera y Controles de Gestión:** Barra superior con información de contexto operativo y filtros de visualización.
2. **Disparador Operativo Principal:** Botón de acción destacado **"AGREGAR PLAN OBRA"** (`#btnOpenModalAdd`).
3. **Grilla de Obras Registradas:** Tabla interactiva que consolida las obras creadas recientemente para su consulta rápida y trazabilidad.

### 2.2 Despliegue del Modal de Registro
Al presionar el botón **"AGREGAR PLAN OBRA"**:
* El sistema inicializa y despliega la ventana modal interactiva `#modalRegistrarPlanobra` titulada **"AGREGAR PLAN OBRA"**.
* Carga de forma asíncrona los catálogos maestros de proyectos activos de Planta Interna (`idTipoPlanta = 2`) y la lista de centrales/MDFs autorizadas.
* El foco visual se posiciona en el primer campo de selección obligatoria (`PROYECTO`).

---

## 3. Componentes y Campos del Formulario Modal

El modal **"AGREGAR PLAN OBRA"** (`#formAddPlanobra`) está conformado por los siguientes controles estructurados:

| N° | Campo / Control UI | Tipo de Control | Obligatoriedad | Regla Operativa y Semántica de Negocio |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **PROYECTO** | Menú desplegable (`select`) | **Obligatorio** | Lista los proyectos maestros de Red Fija clasificados como Planta Interna (`idTipoPlanta = 2`). Al seleccionarlo, detona la carga reactiva de subproyectos. |
| **2** | **SUBPROYECTO** | Menú desplegable (`select`) | **Obligatorio** | Selector dinámico dependiente del Proyecto elegido. Muestra exclusivamente los subproyectos asociados a dicho proyecto. Al seleccionarlo, el backend evalúa el saldo de cupos disponibles ([RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología)). |
| **3** | **CENTRAL** | Menú desplegable (`select`) | **Obligatorio** | Catálogo maestro de 935 centrales telefónicas, salas técnicas MDF y nodos de distribución ([fija_catalogo_centrales.csv](../../../../../01_glosario/insumos/fija/fija_catalogo_centrales.csv)). Detona la cascada determinística de Zonal y EECC ([RN-FIJ-036](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto)). |
| **4** | **ZONAL** | Campo de texto / select | **Automático (ReadOnly)** | Resuelto y autocompletado inmediatamente por el sistema a partir de la Central seleccionada (ej. `AREQUIPA`, `LIMA ESTE`, `TRUJILLO`, etc.). Bloqueado contra edición manual. |
| **5** | **EMPRESA COLABORADORA (EECC)** | Menú desplegable (`select`) | **Obligatorio** | En modo Estándar: Autocompletado y bloqueado con la EECC natural asignada a la central. En modo Sin Rest. Zona: Desbloqueado, permitiendo seleccionar cualquier EECC homologada (`COMFICA`, `DOMINION`, `LARI`, `TECHTRONIC`) para esa central. |
| **6** | **LUGAR** | Campo de texto libre | **Obligatorio** | Descripción específica del ambiente físico, piso, sala de equipos o identificador alfanumérico complementario dentro de la central (ej. `SALA DE TRANSMISION PISO 2`). |
| **7** | **NOMBRE DEL PLAN** | Campo de texto | **Automático (Concatenado)** | Campo calculado automáticamente que concatena la descripción de la Central con el valor ingresado en LUGAR: $\text{Nombre del Plan} = \text{[Central]} + \text{" - "} + \text{[Lugar]}$. |
| **8** | **FECHA DE INICIO** | Selector de fecha (`datepicker`) | **Obligatorio** | Selector de calendario para capturar la fecha programada de inicio y apertura de los trabajos de Planta Interna. |
| **9** | **FECHA PREVISTA DE EJECUCIÓN** | Selector de fecha (`datepicker`) | **Obligatorio** | Selector de calendario que define la fecha límite comprometida para el término y liquidación de la obra PIN (precalculada opcionalmente con el plazo estándar del subproyecto). |
| **10** | **ITEMPLAN PLANTA EXTERNA** | Campo de texto libre | *Opcional* | Permite ingresar un código de Itemplan de Planta Externa (PEX) preexistente para establecer un enlace bidireccional y trazabilidad cruzada en proyectos integrados. |
| **11** | **CARGA DE ARCHIVO** | Selector de archivo (`input file`) | *Opcional* | Permite adjuntar el expediente técnico preliminar, plano de planta, memoria descriptiva o requerimiento inicial de la obra (formatos autorizados: `.pdf`, `.zip`, `.xlsx`, `.dwg`, máx. 50 MB). |

### 3.1 Controles Utilitarios del Modal
* **Botón "Close" (`#btnCloseModal`):** Cancela de forma inmediata la operación en curso, limpia los campos del formulario y cierra la ventana modal sin persistir ninguna información en base de datos.
* **Botón "Save Changes" (`#btnSavePlanobra`):** Procesa de forma sincrónica las validaciones de campos obligatorios, ejecuta la validación bloqueante de cupo por subproyecto ([RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología)) y formaliza la creación del Itemplan en `planobra`.

---

## 4. Reglas de Negocio y Validaciones al Guardar

Al hacer clic en el botón **"Save Changes"**, el sistema evalúa estrictamente las siguientes reglas antes de persistir la obra:

### 4.1 Validación Bloqueante de Cupo / Capacidad de Subproyecto (`RN-FIJ-038`)
* **Fundamento Operativo:** Cada subproyecto de Planta Interna cuenta con un límite máximo o cuota autorizada anual de creación de Itemplans (`cantFactor` o cupo asignado en la configuración de subproyectos).
* **Mecanismo de Evaluación:** El sistema consulta en tiempo real la cantidad de Itemplans activos ya creados para el subproyecto en la fase vigente:
  $$\text{Itemplans Creados} \ge \text{Cupo Máximo Configurado}$$
* **Comportamiento ante Agotamiento de Cupo:**  
  Si el subproyecto alcanzó o superó el límite (por ejemplo: configurado para un límite de 10 Itemplans y ya cuenta con 10 registros activos), el sistema **bloquea inmediatamente la transacción**, interrumpe el guardado y despliega una alerta modal bloqueante:
  ```text
  "El subproyecto superó el límite de creación de itemplan para el subproyecto."
  ```
* **Efecto de Negocio:** No se genera ningún código de Itemplan ni se realiza ninguna inserción en base de datos. El modal permanece abierto permitiendo al Gestor seleccionar un subproyecto alternativo que disponga de saldo de cupo disponible.

### 4.2 Generación Exitosa del Itemplan PIN (`RN-FIJ-039`)
* **Mecanismo de Creación:** Una vez superadas las validaciones de campos obligatorios y disponibilidad de cupo:
  1. El sistema invoca el correlativo unívoco y genera el código alfanumérico oficial del Itemplan de Planta Interna (código de 10 caracteres con prefijo de año, ej. `26-XXXXXXXXXX`).
  2. Inscribe el nuevo registro en la tabla `planobra` estableciendo:
     * `idEstadoPlan = 1` (Estado inicial canónico: **`PRE-DISEÑO`** / `Pre-Diseño`).
     * `idTipoPlanta = 2` (Identificador estricto de **Planta Interna**).
     * `nombrePlan`: Cadena resultante de la concatenación $\text{[Central]} + \text{" - "} + \text{[Lugar]}$.
     * `idCentral`, `idZonal`, `idEmpresaColab`, `fechaInicio`, `fechaPrevEjec`.
     * `itemplan_pe`: Código referencial de Planta Externa (si fue ingresado).
  3. Si se adjuntó un archivo de sustento, se almacena en el bucket S3 corporativo y se vincula la ruta en el expediente de la obra.
* **Mensaje de Confirmación y Notificación:**  
  El sistema despliega una ventana modal interactiva de confirmación exitosa con el mensaje literal:
  ```text
  "Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."
  ```
  Adicionalmente, el código autogenerado se refleja en la barra de notificación superior (toast/banner) de la plataforma.
* **Transición en el Macro-Flujo:**  
  El Itemplan PIN queda creado y habilitado formalmente en el sistema, permitiendo a la Empresa Colaboradora asignada visualizar la obra e iniciar el **Hito 9.2: Cotización de Obra** en la [Bandeja de Cotización PIN](bandeja_cotizacion_pin.md).

---

## 5. Diagramas del Proceso (Mermaid Nativo)

### 5.1 Diagrama de Navegación y Lógica Operativa (Flowchart TD)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor TDP accede a /regindPI"]) --> ViewBase["🖥️ Visualizar Pantalla Principal Registro Obra PIN"]
    ViewBase --> BtnModal["🖱️ Clic en Botón 'AGREGAR PLAN OBRA' (#btnOpenModalAdd)"]
    BtnModal --> OpenModal["📋 Desplegar Modal Interactivo 'AGREGAR PLAN OBRA'"]
    
    OpenModal --> SelectProy["1. Seleccionar PROYECTO PIN (Obligatorio)"]
    SelectProy --> SelectSubproy["2. Seleccionar SUBPROYECTO PIN (Dependiente)"]
    
    SelectSubproy --> CheckCupo{"RN-FIJ-038: ¿Subproyecto cuenta con cupo disponible?"}
    CheckCupo -- "No (Cupo Agotado)" --> AlertCupo["🔴 Alerta Modal Bloqueante:<br>'El subproyecto superó el límite de creación de itemplan para el subproyecto.'"]
    AlertCupo --> SelectSubproy
    
    CheckCupo -- "Sí (Cupo Disponible)" --> SelectCentral["3. Seleccionar CENTRAL / MDF (Obligatorio)"]
    SelectCentral --> EvaluarModo{"¿Modalidad Operativa?"}
    
    EvaluarModo -- "Modo Estándar (/regindPI)" --> AutoEECC["🔒 Autocompletar ZONAL (ReadOnly)<br>🔒 Autocompletar EECC natural (Bloqueada)"]
    EvaluarModo -- "Modo Sin Rest. Zona (/regindPI?zona=true)" --> FreeEECC["🔒 Autocompletar ZONAL (ReadOnly)<br>🔓 Selector EECC libre a nivel nacional"]
    
    AutoEECC --> InputLugar["4. Ingresar LUGAR (Obligatorio)"]
    FreeEECC --> InputLugar
    
    InputLugar --> ConcatPlan["⚙️ Concatenar autom. Central + Lugar en 'NOMBRE DEL PLAN'"]
    ConcatPlan --> InputFechas["5. Seleccionar FECHA DE INICIO y FECHA PREVISTA (Obligatorios)"]
    InputFechas --> OptFields["6. Campos Opcionales:<br>• ITEMPLAN PLANTA EXTERNA (opcional)<br>• CARGA DE ARCHIVO (opcional)"]
    
    OptFields --> ActionsModal{"Acción del Usuario en Modal"}
    ActionsModal -- "Clic en 'Close'" --> CloseNoSave["❌ Cancelar operación y cerrar modal sin guardar"]
    CloseNoSave --> EndCancel(["🔴 Fin: Operación Cancelada"])
    
    ActionsModal -- "Clic en 'Save Changes'" --> ValidaOblig{"¿Todos los campos obligatorios completos?"}
    ValidaOblig -- "No" --> AlertCampos["⚠️ Notificar campos requeridos incompletos"]
    AlertCampos --> ActionsModal
    
    ValidaOblig -- "Sí" --> SaveCore["⚙️ Backend Genesis / Core:<br>1. Reservar cupo de subproyecto<br>2. Generar clave unívoca de Itemplan PIN<br>3. Insertar en planobra (Estado: PRE-DISEÑO [ID: 1])<br>4. Registrar estampa en log_planobra"]
    
    SaveCore --> ModalExito["✅ Desplegar Modal de Éxito:<br>'Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente.'"]
    ModalExito --> ToastHeader["📢 Mostrar código en notificación superior de la plataforma"]
    ToastHeader --> NextStep["➡️ Itemplan listo para Hito 9.2: Cotización de Obra PIN"]
    NextStep --> FinExitoso(["🔴 Fin: Itemplan PIN Registrado Satisfactoriamente"])
```

### 5.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Consola UI (/regindPI)
    participant Core as HubLean Core Backend
    participant Cat as Motor Catálogos / Centrales (CSV)
    participant DB as Base de Datos (PostgreSQL)

    Note over Gestor,UI: 1. Apertura de Consola y Formulario Modal
    Gestor->>UI: Clic en botón "AGREGAR PLAN OBRA" (#btnOpenModalAdd)
    UI->>Core: GET /api/v1/fija/planta-interna/proyectos-activos
    Core->>DB: Consultar proyectos PIN activos (idTipoPlanta = 2)
    DB-->>Core: Retorna catálogo de proyectos
    Core-->>UI: Despliega modal "#modalRegistrarPlanobra"

    Note over Gestor,UI: 2. Selección de Proyecto, Subproyecto y Validación de Cupos (RN-FIJ-038)
    Gestor->>UI: Selecciona Proyecto y Subproyecto dependiente
    UI->>Core: GET /api/v1/fija/subproyectos/{id}/validar-cupo
    Core->>DB: Contar itemplans activos vs cupo máximo anual
    DB-->>Core: Saldo de cupos disponibles
    alt Cupo agotado (canCreate == false)
        Core-->>UI: Retorna excepción de cupo excedido
        UI-->>Gestor: Despliega alerta modal: "El subproyecto superó el límite de creación de itemplan para el subproyecto." (MSG-FIJ-038A)
    else Cupo disponible (canCreate == true)
        Core-->>UI: Confirmación de cupo disponible
        UI-->>Gestor: Habilita el selector de CENTRAL / MDF
    end

    Note over Gestor,UI: 3. Cascada Determinística de Central, Zonal y EECC (RN-FIJ-036 / RN-FIJ-037)
    Gestor->>UI: Selecciona CENTRAL / MDF desde catálogo maestro
    UI->>Cat: Resolver Zonal y EECC natural según fija_catalogo_centrales.csv
    Cat-->>UI: Retorna Zonal y Empresa Colaboradora
    UI-->>Gestor: Autocompleta campo Zonal (ReadOnly)
    
    alt Modalidad Estándar Con Restricción (Permiso 92)
        UI-->>Gestor: Asigna y bloquea EECC natural titular de la central
    else Modalidad Sin Restricción de Zona (Permiso REF-604 / ?zona=true)
        UI-->>Gestor: Desbloquea selector de EECC para libre asignación nacional
    end

    Note over Gestor,UI: 4. Ingreso de Datos Técnicos y Concatenación de Nombre de Plan
    Gestor->>UI: Ingresa Lugar de ejecución (ej. "SALA TRANSMISION PISO 2")
    UI-->>UI: Concatena automáticamente Central + Lugar en "Nombre del Plan"
    Gestor->>UI: Selecciona Fecha Inicio y Fecha Prevista (proyección SLA RN-FIJ-038B)
    Gestor->>UI: Ingresa campos opcionales (Itemplan PE, Carga de Archivo)

    Note over Gestor,DB: 5. Confirmación, Persistencia y Modal de Éxito (RN-FIJ-039)
    Gestor->>UI: Clic en botón "Save Changes" (#btnSavePlanobra)
    UI->>Core: POST /api/v1/fija/planta-interna/itemplan (payload multipart)
    Core->>DB: Iniciar transacción: reservar cupo y generar código único
    Core->>DB: INSERT en planobra (Estado: Pre-Diseño [ID: 1], idTipoPlanta: 2)
    Core->>DB: INSERT en log_planobra (auditoría y trazabilidad de zona)
    DB-->>Core: Transacción confirmada exitosamente
    Core-->>UI: 201 Created con código de Itemplan PIN (ej. 26-XXXXXXXXXX)
    UI-->>Gestor: Despliega modal de éxito: "Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO] correctamente." (MSG-FIJ-9200)
    UI-->>Gestor: Refleja el código autogenerado en la notificación superior
```

---

## 6. Matriz de Excepciones y Mensajes de Control Oficiales (SSOT)

A continuación se detalla la matriz canónica de eventos de control, códigos técnicos de error, severidad operativa y los mensajes literales desplegados en pantalla extraídos de pruebas reales del sistema:

| Evento / Disparador de Control | Código Formal SSOT | Tipo de Notificación UI | HTTP Status / Retorno | Regla Vinculada | Mensaje Literal en Pantalla (Extraído de Pruebas Reales) |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Generación exitosa del Itemplan PIN.** | `MSG-FIJ-9200` | **Modal Interactivo de Éxito** + Toast Superior | `201 Created` | [RN-FIJ-039](../../../../../01_glosario/reglas_negocio/fija.md) | `"Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."` |
| **Agotamiento del cupo máximo por subproyecto.** | `MSG-FIJ-038A` | **Alerta Modal Bloqueante** | `400 Bad Request` | [RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología) | `"El subproyecto superó el límite de creación de itemplan para el subproyecto."` |
| **Proyección de Fecha Prevista calculada según SLA.** | `MSG-FIJ-038B` | Notificación Informativa Reactiva | `200 OK` | [RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología) | `"Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."` |
| **Omisión de Fecha Prevista de Ejecución.** | `MSG-FIJ-9202` | Alerta de Validación de Formulario | `422 Unprocessable` | [RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología) | `"Debe ingresar la fecha prevista de ejecución."` |
| **Omisión de Subproyecto o Central obligatorios.** | `MSG-FIJ-9203` | Alerta de Validación de Formulario | `422 Unprocessable` | [RN-FIJ-036](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto) | `"Seleccionar subproyecto"` |
| **Error en almacenamiento de archivo de sustento.** | `MSG-FIJ-9204` | Alerta de Error de Servidor | `500 Server Error` | [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) | `"Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador."` |
| **Intento de acceso durante ventana de mantenimiento.** | `MSG-GLO-001` | Pantalla de Bloqueo / Redirección | `503 Service Unavail` | [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) | `"El registro de Itemplan se encuentra temporalmente suspendido por mantenimiento programado."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC):** Exige sesión activa con Permiso DB `92` (`Registro Obra PIN`) o `REF-604` (`Registro Obra PIN Sin Rest. Zona`), restringidos al Gestor TDP.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad y Auditoría Transaccional):** Toda creación de Itemplan y adjudicación de contrata debe registrar estampa de tiempo, IP y usuario gestor en `log_planobra`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Tipología Estricta PIN):** Todo Itemplan registrado desde esta consola se clasifica exclusivamente como Planta Interna (`idTipoPlanta = 2`).
* **[RN-FIJ-036](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto) (Cascada Reactiva Determinística):** La selección de la Central resuelve automáticamente Zonal, Jefatura (costeo MO), EECC y conforma el Nombre del Plan concatenando el campo Lugar.
* **[RN-FIJ-037](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-037-asignación-restricción-y-flexibilidad-de-empresa-colaboradora-eecc-por-zona-y-trazabilidad-geográfica) (Gobernanza Territorial de EECC):** En modo estándar fija la contrata natural de la central; en modo sin restricción de zona (`?zona=true`), libera el selector para libre asignación nacional.
* **[RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología) (Control Preventivo de Cupo y Proyección de Fecha):** Control presupuestal bloqueante que impide crear Itemplans en subproyectos que hayan alcanzado su cupo límite anual (`MSG-FIJ-038A`), y calcula la fecha meta de ejecución según SLA normativo (`MSG-FIJ-038B`).
* **[RN-FIJ-039](../../../../../01_glosario/reglas_negocio/fija.md) (Generación de Código Itemplan PIN):** Emisión transaccional del identificador unívoco de 10 dígitos y asignación del estado inicial `PRE-DISEÑO` (`Pre-Diseño` [ID: `1`]) con despliegue de confirmación modal (`MSG-FIJ-9200`).

---

## 8. Desacoplamiento de Capacidades Funcionales (Historias de Usuario INVEST)

Para la modernización arquitectural, el módulo se descompone en 3 historias de usuario atómicas:

### 8.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Despliegue de Modal "AGREGAR PLAN OBRA" y Resolución Territorial de Central y EECC [`HU-FIJ-255`]
* **Propósito:** Proveer la interfaz base y el modal reactivo "AGREGAR PLAN OBRA", gestionando la selección de proyecto, subproyecto dependiente y central técnica con la cascada determinística de Zonal y la conmutación de modo para EECC (fijada en modo estándar vs libre en modo Sin Rest. Zona).
* **Alcance UI/Backend:** Botón `#btnOpenModalAdd`, modal `#modalRegistrarPlanobra`, selectores en cascada, endpoints de catálogos y resolución territorial a partir de [fija_catalogo_centrales.csv](../../../../../01_glosario/insumos/fija/fija_catalogo_centrales.csv).
* 📌 *Traza Legacy:* Reemplaza `/regindPI`, `/getEECCPI`, `/getZonalPI` en `C_planobra_pi.php`.

#### Capacidad 2: Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos [`HU-FIJ-256`]
* **Propósito:** Capturar los datos operativos del proyecto PIN, incluyendo el campo obligatorio Lugar con la concatenación automática hacia el Nombre del Plan, selectores de fecha de inicio y previsión, y campos opcionales (Itemplan Planta Externa y carga de archivos).
* **Alcance UI/Backend:** Formulario `#formAddPlanobra`, lógica reactiva de concatenación de texto, selectores de fecha (`datepicker`), validador de adjuntos y persistencia temporal multipart.
* 📌 *Traza Legacy:* Reemplaza los componentes del formulario en `v_registro_individual_pi.php`.

#### Capacidad 3: Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal [`HU-FIJ-257`]
* **Propósito:** Validar de forma bloqueante que el subproyecto disponga de cupo de creación ([RN-FIJ-038](../../../../../01_glosario/reglas_negocio/fija.md#rn-fij-038-control-preventivo-de-cupo-por-fase-proyección-de-fecha-por-sla-y-estado-inicial-variable-según-tipología)), procesar la creación transaccional del Itemplan en estado Pre-Diseño [ID: 1], desplegar el modal de confirmación exitosa con el código generado ([RN-FIJ-039](../../../../../01_glosario/reglas_negocio/fija.md)) y reflejarlo en la cabecera superior.
* **Alcance Backend/UI:** Endpoint transaccional POST `/addPlanobraPI` / `createPlanobraPI`, validación de cupos atómica, asignación de clave única, modal de éxito `#modalExitoRegistro` y notificación superior de plataforma.
* 📌 *Traza Legacy:* Reemplaza `addPlanobraPI` en `C_planobra_pi.php`.

### 8.2 Criterios de Aceptación (Formato Gherkin BDD)

```gherkin
Característica: Registro y Alta Individual de Obra de Planta Interna (Registro Obra PIN)

  Escenario: Alta exitosa de Itemplan PIN en Modalidad Estándar Con Restricción de Zona
    Dado que el Gestor de Integratel con Permiso DB 92 accede a la consola "/regindPI"
    Cuando pulsa el botón "AGREGAR PLAN OBRA"
    Y selecciona un Proyecto PIN y un Subproyecto con cupo disponible
    Y selecciona la Central "AR1E - 15 DE ENERO"
    Entonces el sistema autocompleta la Zonal "AREQUIPA" en modo solo lectura
    Y asigna de forma automática y bloqueada la EECC natural "DOMINION"
    Cuando ingresa en Lugar "SALA DE TRANSMISIÓN PISO 1"
    Entonces el sistema autocompleta el Nombre del Plan como "15 DE ENERO - SALA DE TRANSMISIÓN PISO 1"
    Cuando ingresa la Fecha de Inicio, la Fecha Prevista de Ejecución y pulsa "Save Changes"
    Entonces el sistema crea el nuevo Itemplan PIN en estado "Pre-Diseño"
    Y despliega el modal de éxito: "Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."
    Y muestra el código en la notificación superior de la plataforma.

  Escenario: Alta de Itemplan PIN en Modalidad Sin Restricción de Zona con EECC alternativa
    Dado que el Gestor de Integratel con Permiso REF-604 accede a la consola "/regindPI?zona=true"
    Cuando pulsa el botón "AGREGAR PLAN OBRA"
    Y selecciona la Central "AR1E - 15 DE ENERO"
    Entonces el sistema autocompleta la Zonal "AREQUIPA"
    Pero deja el selector de EMPRESA COLABORADORA desbloqueado para libre selección
    Cuando el Gestor selecciona la EECC "LARI"
    Y completa los campos requeridos y confirma el guardado
    Entonces el sistema registra el Itemplan PIN con la contrata "LARI"
    Y registra la auditoría de bypass territorial en la bitácora "log_planobra".

  Escenario: Bloqueo transaccional por cupo máximo de subproyecto agotado
    Dado que el Gestor selecciona un Subproyecto que ya alcanzó su límite máximo de Itemplans configurados
    Cuando intenta confirmar el registro pulsando "Save Changes"
    Entonces el sistema bloquea inmediatamente la creación
    Y despliega la alerta modal: "El subproyecto superó el límite de creación de itemplan para el subproyecto."
    Y no genera ningún código de Itemplan en la base de datos.
```

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación técnica de Registro Individual PI (`regindPI`). |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica bajo estándar de 8 secciones Docs-as-Code. |
| `2.1.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Actualización y formalización exhaustiva con base en pruebas funcionales reales y catálogo de centrales: formalización del rol Gestor TDP exclusivo; incorporación de la Matriz de Gobernanza RBAC completa (16 perfiles Permiso 92 y 9 perfiles REF-604); alineación formal con las reglas oficiales RN-FIJ-038 y RN-FIJ-039; corrección estructural integral del Diagrama de Secuencia E2E (autonumber limpio sin duplicidad de numeración y delimitación E2E completa); reconstrucción de la Matriz de Excepciones y Mensajes Oficiales (SSOT) con 7 códigos y mensajes literales completos; especificación del botón "AGREGAR PLAN OBRA" y modal interactivo; detalle de los 11 campos y concatenación de Lugar al Nombre del Plan; vinculación con Hito 9.1 de [planta_interna.md](planta_interna.md) e insumo [fija_catalogo_centrales.csv](../../../../../01_glosario/insumos/fija/fija_catalogo_centrales.csv). |
| `2.2.0` | 2026-11-11 | Antigravity AI / Analista Funcional | Alineación con `planta_interna.md`: formalización exclusiva de `PRE-DISEÑO` (`Pre-Diseño` [ID: `1`]) como estado inicial del Itemplan PIN, eliminando el término inexistente `Generado` asociado al estado de obra. |
