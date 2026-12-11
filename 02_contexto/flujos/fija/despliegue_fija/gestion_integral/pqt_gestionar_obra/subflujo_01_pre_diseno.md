---
flow_id: "FL-FIJ-RT-OBT-FORM-PRE-DISENO"
name: "Sub-Flujo Estación Pre-Diseño de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
child_flows: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-011"
participants:
  - "Proyectista de Red Perfil DISENO [9]"
  - "Gestor de Obra TDP Perfil GESTOR VIP [10]"
  - "Administrador del Sistema Perfil ADMINISTRADOR [4]"
  - "HubLean Core / Sistema PlanObra"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories:
    - "HU-FIJ-023"
legacy_trace:
  route: "/obtFormularioPreDiseno"
  controller: "cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php"
  permission_db_id: 203
  rag_collection: "code_docs_fija"
---

# Sub-Flujo Estación Pre-Diseño de Obra (`/obtFormularioPreDiseno`)

> **Identificador Único:** `FL-FIJ-RT-OBT-FORM-PRE-DISENO`  
> **Propósito Operativo:** Registro de viabilidad técnica preliminar, verificación de traza inicial o capacidad de planta interna, y adjudicación de fechas de compromiso para la Estación 1 (Pre-Diseño) en el ciclo de vida de obra de Red Fija.  
> **Ruta Principal:** `/obtFormularioPreDiseno` (Permiso DB: `203`)  
> **Dominio de Negocio:** `fija` | **Subdominio:** `despliegue_fija`  
> **Flujo Orquestador Padre:** [`pqt_gestionar_obra.md`](../pqt_gestionar_obra.md)  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento técnico y operativo de evaluación de factibilidad, verificación de traza física inicial y registro de adjudicación técnica en la **Estación 1: Pre-Diseño** del ciclo constructivo de Red Fija. El subflujo gobierna la captura de fechas tentativas de atención técnica en tecnologías Coaxial y Fibra Óptica (FO), la verificación de asignación de Empresa Colaboradora de diseño y central distribuidora (MDF), y la habilitación del expediente preliminar para su posterior pase a la estación formal de Diseño de Ingeniería.

En proyectos de **Planta Interna (PIN)**, la estación valida la existencia de espacio en racks, bandejas y capacidad libre en el Distribuidor de Fibra Óptica (ODF). En iniciativas de **Planta Externa (PEX)**, certifica la traza de canalización preliminar y el radio de cobertura proyectado.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Proyectista de Red Perfil DISENO [9] | Gestor Obra TDP Perfil GESTOR VIP [10] | Supervisor EECC Diseño | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Formulario y Validación RBAC** | **A / R** | **R** | I | **S** (Valida Permiso DB 203) |
| **2. Evaluación de Viabilidad y Tecnologías (Coaxial / FO)** | **A / R** | **C** | **R** | **S** (Recupera parámetros de obra) |
| **3. Asignación de Fechas Previstas de Atención** | **R** | **A** | **C** | **S** (Aplica validaciones de calendario) |
| **4. Adjudicación y Confirmación de Pre-Diseño** | **A / R** | **R** | I | **S** (Actualiza estado transaccional) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Seguridad
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa en la plataforma PlanObra / HubLean.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación mandatoria del Permiso DB 203: "Form. Pre Diseño" (Módulo Paquetizado de Red Fija, Menú Padre ID: 246). Perfiles autorizados: Administrador Perfil ADMINISTRADOR [4], Proyectista de Red Perfil DISENO [9], Gestor VIP Perfil GESTOR VIP [10], Analista de Operaciones Perfil TELEFONICA DUO [16], Gestor CAP Perfil CAP [45].
3. **Itemplan Existente y Activo (`RN-FIJ-001`):** Código de obra registrado en `planobra`, con estado operativo apto para la fase de inicio.
4. **Parámetros Tecnológicos de Obra:** Identificación obligatoria de los indicadores de red `has_coax` (presencia de infraestructura coaxial) y `has_fo` (presencia de infraestructura de fibra óptica).

### 2.2 Catálogos de Dominio Aplicables
* **Catálogo de Empresas Colaboradoras (`empresacolab`):** Entidades ejecutoras acreditadas para el levantamiento de ingeniería y diseño técnico.
* **Catálogo de Centrales y Nodos de Red (`central`):** Infraestructura de cabecera técnica y distribuidores principales (MDF).
* **Catálogo de Subproyectos (`subproyecto`):** Tipologías de inversión y despliegue asignadas al Itemplan.
* **Catálogo de Estaciones Operativas del Ciclo de Vida:**
  - `Estación 1: Pre-Diseño` (Estación de arranque y evaluación de viabilidad).
  - `Estación 2: Diseño` (Estación sucesora de modelación de ingeniería).

### 2.3 Catálogo Maestro de 28 Estaciones Técnicas del Dominio Fija
La estación de Pre-Diseño evalúa la pertinencia de las partidas constructivas iniciales dentro del Catálogo Maestro de 28 Estaciones homologadas en Red Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC (Parámetro Amplificadores) |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido, empalmes y Trobas HFC) |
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
| 20 | `LICENCIA` | Gestión y seguimiento de autorizaciones municipales |
| 21 | `PERMISOS` | Permisos privados y servidumbres |
| 22 | `POSTES` | Postes y apoyos aéreos |
| 23 | `CANALIZACION` | Zanjado y ductería subterránea |
| 24 | `CAMARAS` | Cámaras y buzones de registro |
| 25 | `EQUIPOS` | Equipamiento activo y pasivo |
| 26 | `PRE LIQUIDACION` | Conciliación de obra ejecutada |
| 27 | `LIQUIDACION` | Cierre financiero de partidas |
| 28 | `CERTIFICACION` | Aceptación definitiva y facturación |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Evaluación Técnica y Adjudicación de Pre-Diseño
1. **Acceso al Formulario de Estación:** El usuario selecciona la Estación 1 (Pre-Diseño) en la consola de gestión integral de obra (`pqt_gestionarObra`), invocando la vista interactiva mediante el enlace `/obtFormularioPreDiseno`.
2. **Carga y Verificación de Atributos de Obra:** El sistema recupera los datos base del Itemplan, desplegando en modo solo lectura el Subproyecto (`#selectSubAdju`), la Central o MDF (`#selectCentral`) y la Empresa Colaboradora de diseño (`#selectEECCDiseno`).
3. **Condicionamiento Dinámico por Tecnología de Red:**
   - Si la obra contempla tecnología Coaxial (`has_coax = 1`), se activa y visualiza el panel `#divCoaxial`, habilitando el calendario de fecha de atención técnica `#idFechaPreAtencionCoax`.
   - Si la obra contempla tecnología de Fibra Óptica (`has_fo = 1`), se activa y visualiza el panel `#divFO`, habilitando el calendario de fecha de atención técnica `#idFechaPreAtencionFo`.
   - Si alguna de las tecnologías no aplica a la obra, el contenedor correspondiente se oculta y sus reglas de validación se desactivan dinámicamente.
4. **Ingreso de Cronograma Estimado:** El operador selecciona las fechas límites previstas para la atención en campo de cada frente tecnológico activo.
5. **Validación y Adjudicación Transaccional:** El operador pulsa el botón `#btnAdjudica`. El sistema valida la integridad de los datos ingresados, despliega la confirmación operativa e invoca el registro de adjudicación técnica, concluyendo la etapa de Pre-Diseño y habilitando la transición hacia la estación de Diseño (`RN-FIJ-010`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Flujo Operacional de la Estación Pre-Diseño (Flowchart)

```mermaid
flowchart TD
    subgraph sub_acceso ["1. Acceso y Validación de Privilegios"]
        start_node(["🟢 Inicio: Clic en Estación Pre-Diseño en Barra de Gestión"])
        act_valida_permiso{"¿Usuario cuenta con Permiso DB 203?"}
        act_deniega_acceso["🚫 Desplegar Notificación de Permiso Denegado"]
        act_carga_datos["📥 Recuperar Información Técnica del Itemplan"]
    end

    subgraph sub_evaluacion ["2. Parametrización y Condicionamiento Tecnológico"]
        act_render_base["📋 Renderizar Subproyecto, Central MDF y EECC de Diseño"]
        act_eval_coax{"¿Obra cuenta con Red Coaxial?"}
        act_activa_coax["📻 Habilitar Panel Coaxial y Fecha Prevista"]
        act_eval_fo{"¿Obra cuenta con Red Fibra Óptica?"}
        act_activa_fo["🌐 Habilitar Panel Fibra Óptica y Fecha Prevista"]
        act_captura_fechas["📅 Capturar Fechas de Atención de Campo"]
    end

    subgraph sub_adjudicacion ["3. Adjudicación y Transición de Ciclo de Vida"]
        act_valida_campos{"¿Fechas requeridas diligenciadas conforme?"}
        act_solicita_correccion["⚠️ Notificar Fechas Faltantes en Formulario"]
        act_confirma_modal["📋 Solicitar Confirmación de Adjudicación Técnica"]
        act_registra_adjudicacion["💾 Registrar Adjudicación de Pre-Diseño y Habilitar Estación Diseño"]
        end_node(["🔴 Fin: Pre-Diseño Adjudicado y Habilitado para Diseño"])
    end

    start_node --> act_valida_permiso
    act_valida_permiso -- "No" --> act_deniega_acceso
    act_valida_permiso -- "Sí" --> act_carga_datos
    act_carga_datos --> act_render_base
    act_render_base --> act_eval_coax

    act_eval_coax -- "Sí" --> act_activa_coax
    act_eval_coax -- "No" --> act_eval_fo
    act_activa_coax --> act_eval_fo

    act_eval_fo -- "Sí" --> act_activa_fo
    act_eval_fo -- "No" --> act_captura_fechas
    act_activa_fo --> act_captura_fechas

    act_captura_fechas --> act_valida_campos
    act_valida_campos -- "No" --> act_solicita_correccion
    act_solicita_correccion --> act_captura_fechas
    act_valida_campos -- "Sí" --> act_confirma_modal
    act_confirma_modal --> act_registra_adjudicacion
    act_registra_adjudicacion --> end_node
```

### 4.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Proyectista as Proyectista de Red (Perfil DISENO)
    participant Consola as Consola de Gestión de Obra
    participant Formulario as Formulario Pre-Diseño
    participant Backend as Núcleo Transaccional PlanObra
    participant Maestro as Registro de Estados de Obra

    Proyectista ->> Consola: Clic en Estación 1: Pre-Diseño
    Consola ->> Formulario: Invocación de vista de adjudicación (/obtFormularioPreDiseno)
    Formulario ->> Backend: Consultar parámetros técnicos de obra (Itemplan, Coax, FO)
    Backend -->> Formulario: Retornar Subproyecto, Central MDF y Empresa Colaboradora
    Formulario ->> Formulario: Condicionar visibilidad de paneles Coaxial y FO
    Formulario -->> Proyectista: Desplegar interfaz con selectores y fechas de atención
    Proyectista ->> Formulario: Ingresar fecha prevista de atención técnica
    Proyectista ->> Formulario: Clic en botón Registrar Adjudicación (#btnAdjudica)
    Formulario ->> Formulario: Validar campos obligatorios de calendario
    Formulario ->> Backend: Enviar confirmación de adjudicación técnica
    Backend ->> Maestro: Actualizar estado de estación y registrar hito en bitácora
    Maestro -->> Backend: Confirmación de actualización exitosa
    Backend -->> Formulario: Respuesta conforme de registro
    Formulario -->> Proyectista: Notificar adjudicación exitosa y refrescar consola
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Selectores y Campos del Formulario

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|:---|:---|:---|:---|
| `#selectSubAdju` | Selector Desplegable | SUB PROYECTO | Despliega el subproyecto asignado a la obra (modo lectura). |
| `#selectCentral` | Selector Desplegable | MDF | Despliega la central técnica / MDF de red fija asociada a la obra. |
| `#selectEECCDiseno` | Selector Desplegable | EECC DISEÑO | Empresa colaboradora designada para la formulación del diseño. |
| `#idFechaPreAtencionCoax` | Selector de Fecha (Datepicker) | FECHA PREV. DE ATENCION COAXIAL | Fecha proyectada de atención y viabilidad técnica para red coaxial. |
| `#idFechaPreAtencionFo` | Selector de Fecha (Datepicker) | FECHA PREV. DE ATENCION FO | Fecha proyectada de atención y viabilidad técnica para fibra óptica. |
| `#btnAdjudica` | Botón de Acción Principal | Aceptar / Adjudicar | Procesa y confirma la adjudicación técnica del expediente preliminar. |

### 5.2 Contenedores Dinámicos y Paneles Tecnológicos

| Contenedor HTML | Tipo de Control | Regla de Visualización | Función Operativa |
|:---|:---|:---|:---|
| `#divCoaxial` | Contenedor de Grupo | Activo si `has_coax = 1` | Agrupa el calendario y controles para la tecnología Coaxial. |
| `#divFO` | Contenedor de Grupo | Activo si `has_fo = 1` | Agrupa el calendario y controles para la tecnología Fibra Óptica. |
| `#mensajeForm` | Contenedor de Validación | Permanente | Visualiza mensajes de error y advertencias de formulario. |

### 5.3 Diálogos y Modales de Interacción

| Selector Modal | Tipo de Modal | Propósito de Negocio |
|:---|:---|:---|
| `#guardarAdjudicacion` | Modal de Confirmación | Solicita confirmación formal al usuario antes de registrar la adjudicación definitiva. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Omisión de fecha prevista en tecnología Coaxial activa | `MSG-FIJ-022A` | `ERR_VALIDATION_FECHA_COAX` | Proyectos e Ingeniería Red Fija | Bloqueo de envío de formulario | "(*) Debe seleccionar una fecha Coaxial." |
| Omisión de fecha prevista en tecnología FO activa | `MSG-FIJ-022B` | `ERR_VALIDATION_FECHA_FO` | Proyectos e Ingeniería Red Fija | Bloqueo de envío de formulario | "(*) Debe seleccionar una fecha FO." |
| Intento de acceso sin Permiso DB 203 | `MSG-FIJ-022C` | `ERR_AUTH_FORBIDDEN` | Seguridad y Accesos TI | Denegación de acceso y renderizado de vista restrictiva | "No cuenta con los permisos necesarios para acceder al módulo de Pre-Diseño." |
| Falla de enlace o tiempo de espera en el registro de adjudicación | `MSG-FIJ-022D` | `ERR_ADJUDICA_NETWORK_FAIL` | Soporte Técnico PlanObra | Alerta flotante de excepción técnica | "Comuníquese con alguna persona a cargo :(" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Auditoría Transaccional Obligatoria:** Todo registro de fechas de compromiso y avance de la estación de Pre-Diseño debe persistirse en las tablas de auditoría del sistema con usuario y marca temporal.
* **`RN-GLO-002` - Prerrequisito de Autenticación y Rol Activo:** El operador requiere sesión activa y privilegios asignados al Permiso DB `203` para acceder a la gestión de la estación.
* **`RN-FIJ-001` - Validación de Ítem Plan y Estado Operativo:** La obra debe existir en `planobra` y encontrarse en condiciones operativas válidas para iniciar el circuito de diseño.
* **`RN-FIJ-010` - Hitos Secuenciales Obligatorios de Planta Externa (PEXT):** Para obras de red externa, la conclusión conforme de la fase de Pre-Diseño y la adjudicación de compromisos es requisito precedente para dar inicio a la estación formal de Diseño técnico.
* **`RN-FIJ-011` - Flujo Directo de Planta Interna (PIN):** En proyectos de Planta Interna, el Pre-Diseño ratifica la viabilidad en salas técnicas y ODF sin requerir certificaciones de servidumbres de vía pública.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Adjudicación Técnica y Viabilidad de Estación Pre-Diseño (`HU-FIJ-022`)
* **Propósito Operativo:** Facilitar la evaluación preliminar de viabilidad técnica y el registro de fechas comprometidas de atención para las redes Coaxial y Fibra Óptica en la Estación 1 de Red Fija.
* **Criterios de Entrada:** Parámetros de obra válidos (`itemplan`), indicadores de presencia tecnológica (`has_coax`, `has_fo`) y sesión con Permiso DB `203`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Recupera los datos de asignación de EECC, Subproyecto y Central técnica.
  - Habilita dinámicamente los campos de fecha según las tecnologías presentes en la obra (`#divCoaxial`, `#divFO`).
  - Exige de forma obligatoria el diligenciamiento de fechas de atención para las redes activas (`MSG-FIJ-022A`, `MSG-FIJ-022B`).
  - Procesa la confirmación de adjudicación técnica y habilita la transición del ciclo de vida hacia la Estación 2: Diseño (`RN-FIJ-010`).
* **Resultado y Efecto de Negocio:** Habilitación formal de la obra para el equipo de diseño técnico con cronograma preliminar validado.
* 📌 *Traza Legacy de Verificación:* Controlador `cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php` y vista `vf_pqt_gestion_obra_pre_diseno/v_pre_diseno.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Estación 2: Diseño (`subflujo_02_diseno.md` / `HU-FIJ-023`):** Consume los compromisos de fecha y habilitación de la obra para proceder con la carga de planos, cálculos de ingeniería y expedientes técnicos formales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1: Diligenciamiento y Adjudicación Exitosa de Pre-Diseño (Happy Path)**
  - *Dado* que un Proyectista de Red con Permiso DB `203` accede a la Estación 1 de un Itemplan activo con tecnología de Fibra Óptica (`has_fo = 1`).
  - *Cuando* el sistema presenta los datos de la central y contrata, y el usuario ingresa una fecha válida en `#idFechaPreAtencionFo` y presiona `#btnAdjudica`.
  - *Entonces* el sistema valida los datos, despliega el modal de confirmación `#guardarAdjudicacion` y registra la adjudicación conforme, habilitando la siguiente estación.
* **Escenario 2: Bloqueo por Falta de Fechas de Atención Requeridas**
  - *Dado* que el Itemplan posee tecnología Coaxial activa (`has_coax = 1`).
  - *Cuando* el usuario intenta confirmar la adjudicación dejando vacío el campo `#idFechaPreAtencionCoax`.
  - *Entonces* el sistema bloquea la transacción y presenta el mensaje `"(*) Debe seleccionar una fecha Coaxial."` en `#mensajeForm`.
