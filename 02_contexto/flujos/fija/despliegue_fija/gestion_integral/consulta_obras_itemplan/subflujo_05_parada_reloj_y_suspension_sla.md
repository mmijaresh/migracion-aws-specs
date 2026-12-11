---
flow_id: "FL-FIJ-RT-REG-PARALIZACION-PQT"
name: "Sub-Flujo de Parada de Reloj, Paralización y Suspensión de Plazos SLA"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/regParalizacionPqt"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_plan_obra/C_consulta.php"
  view: "vf_pqt_plan_obra/v_consulta.php"
  model: "mf_pqt_plan_obra/m_pqt_consulta.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-009"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Parada de Reloj y Suspensión de SLA Operativo (`/pqt_paradaReloj`)

> **Identificador del Flujo:** `FL-FIJ-RT-PQT-PARADA-RELOJ`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_parada_reloj_ip_esta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/pqt_paradaReloj`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-012`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar el registro, control y aprobación de eventos de **Parada de Reloj** sobre expedientes de obra de Red Fija desde la consola de Consulta de Obras (`/pqt_consulta`), suspendiendo formalmente el cómputo de días del Acuerdo de Nivel de Servicio (SLA) contractual ante causales de fuerza mayor o demoras externas no imputables a la contratista adjudicada.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra / Supervisor TDP [92] | Empresa Colaboradora / EECC [91] | Administrador / Soporte TI [4 / 101] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Parada de Reloj (`/pqt_paradaReloj`)** | **A** | **R** | I | **S** (Valida permisos y despliega historial de paradas) |
| **2. Registro de Solicitud de Parada (Estado 1: INICIO)** | C | **A / R** | I | **S** (Guarda solicitud y almacena sustento en servidor) |
| **3. Cierre y Finalización de Parada (Estado 2: FINALIZADO)** | C | **A / R** | I | **S** (Registra fecha fin al levantarse el impedimento) |
| **4. Aprobación o Rechazo de Parada (Estados 3 y 4)** | **A / R** | I | I | **S** (Deduce días en `planobra` o imputa mora) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Válida:** Permiso DB `201` (`Gestion de Obra`) activo en el perfil del usuario.
2. **Itemplan en Ejecución:** Obra registrada en la tabla `planobra` en estado operativo compatible (Diseño, Licencia, En Obra o Terminado).
3. **Evidencia Digital:** Archivo de sustento obligatorio (.ZIP o .RAR) con peso máximo de 30MB.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **SELECT** | `parada_reloj_itemplan_estacion` | Registro histórico de solicitudes de parada por obra y estación técnica. |
| **SELECT** | `motivo_parada_reloj` | Catálogo oficial de causales de congelamiento de SLA. |
| **SELECT** | `estado_parada_reloj` | Estados de la parada: `1: INICIO`, `2: FINALIZADO`, `3: APROBADO`, `4: RECHAZADO`. |
| **INSERT** | `parada_reloj_itemplan_estacion` | Alta de nueva solicitud de congelamiento de plazos. |
| **UPDATE** | `parada_reloj_itemplan_estacion` | Actualización de fecha fin, comentarios y cambio de estado de atención. |
| **UPDATE** | `planobra` | Deducción formal de días congelados en el campo `dias_parada_reloj`. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
| ID Estación | Denominación Estación | Área Operativa | Tipo de Documentación Asociada |
|:---:|---|:---:|---|
| `1` | TOTAL PLANTA | Global / PEP | Bolsa presupuestal general |
| `2` | COAXIAL | Red HFC / Acceso | Planos de derivación, taps y montantes |
| `3` | FO ALIMENTACIÓN | Transporte Óptico | Fibras troncales y anillos |
| `4` | FO DISTRIBUCIÓN / DISEÑO | Distribución Óptica | Partida estándar `10001-3` / diseño |
| `5` | FIBRA ÓPTICA (FO) | Planta Externa / Riser | Cajas NAP, empalmes y fusión de hilos |
| `6` | LICENCIAS | Gestión Municipal | Autorizaciones de zanja y vías |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Ciclo de Vida de la Parada de Reloj

```mermaid
flowchart TD
    subgraph Fase1["Fase 1: Apertura de Consola"]
        A1["Clic en icono de Paradas de Reloj en grilla de consulta"] --> A2["Consultar solicitudes históricas de parada de reloj"]
        A2 --> A3["Cargar tabla histórica de paradas de reloj"]
    end

    subgraph Fase2["Fase 2: Registro y Finalización por Contrata"]
        A3 --> B1{"¿Acción de la EECC?"}
        B1 -- "Nueva Parada" --> B2["Modal: Estación, Motivo, Fecha Inicio y Archivo de Sustento"]
        B2 --> B3["Registrar nueva solicitud en estado Inicial"]
        B1 -- "Finalizar Parada" --> B4["Ingresar Fecha Fin y comentario de levantamiento"]
        B4 --> B5["Actualizar estado a Finalizado por Contrata"]
    end

    subgraph Fase3["Fase 3: Dictamen de Supervisión Telefónica"]
        B5 --> C1{"Dictamen del Supervisor TDP"}
        C1 -- "Aprobar Parada" --> C2["Aprobar solicitud y deducir días en plan de obra"]
        C1 -- "Rechazar Parada" --> C3["Rechazar solicitud e imputar penalidad por mora"]
        C2 & C3 --> C4["Notificar resolución y actualizar bitácora de auditoría"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Gestor accede a consola de Parada de Reloj"] --> nodo_eval_data{"¿Registra paradas anteriores?"}
    
    nodo_eval_data -- "No" --> nodo_empty_view["Desplegar tabla estructurada vacía"]
    nodo_eval_data -- "Sí" --> nodo_render_table["Renderizar solicitudes previas con insignias de estado"]
    
    nodo_empty_view & nodo_render_table --> nodo_op_usuario{"¿Qué operación ejecuta el usuario?"}
    
    nodo_op_usuario -- "Nueva Parada (EECC)" --> nodo_form_reg["Ingresar estación, motivo, fecha inicio y adjuntar evidencia"]
    nodo_form_reg --> nodo_eval_file{"¿Archivo de sustento presente y válido?"}
    nodo_eval_file -- "No" --> nodo_err_file["🔴 Error en archivo adjunto"]
    nodo_eval_file -- "Sí" --> nodo_guarda_sol["Registrar solicitud de parada en estado Inicial"]
    
    nodo_op_usuario -- "Finalizar (EECC)" --> nodo_form_fin["Ingresar fecha fin de paralización"]
    nodo_form_fin --> nodo_guarda_fin["Actualizar solicitud a estado Finalizado"]
    
    nodo_op_usuario -- "Aprobar (TDP)" --> nodo_proc_aprob["Aprobar solicitud y deducir días transcurridos en SLA"]
    
    nodo_op_usuario -- "Rechazar (TDP)" --> nodo_proc_rech["Rechazar solicitud de parada por improcedente"]
    
    nodo_guarda_sol & nodo_guarda_fin & nodo_proc_aprob & nodo_proc_rech --> nodo_notify_ok["Refrescar consola y confirmar operación"]
    nodo_notify_ok --> nodo_end_ok["🔴 Fin de Operación"]
    nodo_err_file --> nodo_end_err["🔴 Fin con Error"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Contrata EECC [91]
    actor SUP as Supervisor TDP [92]
    participant UI as Consola Web de Parada de Reloj
    participant BE as Orquestador Backend de Gestión de Obra
    participant MReloj as Gestor de Paradas de Reloj
    participant DB as Base de Datos

    EECC->>UI: 1. Accede a consola de paradas de reloj de la obra
    UI->>BE: 2. Solicitar historial de solicitudes de parada
    BE->>MReloj: 3. Consultar paradas registradas para el Itemplan
    MReloj->>DB: 4. Consultar registros de parada por estación y estado
    DB-->>MReloj: 5. Retorna listado de solicitudes
    MReloj-->>BE: 6. Dataset de paradas
    BE-->>UI: 7. Despliega grilla estructurada de paradas
    
    EECC->>UI: 8. Solicita nueva parada con motivo y archivo comprimido
    UI->>BE: 9. Transmitir formulario de solicitud de parada
    BE->>DB: 10. Registrar nueva solicitud en estado Inicial
    BE-->>UI: 11. Notifica registro exitoso y refresca grilla
    
    EECC->>UI: 12. Registra fin de paralización con fecha de término
    UI->>BE: 13. Transmitir levantamiento de impedimento
    BE->>DB: 14. Actualizar solicitud a estado Finalizado
    BE-->>UI: 15. Confirma finalización de la parada
    
    SUP->>UI: 16. Evalúa solicitud y pulsa Aprobar Parada
    UI->>BE: 17. Confirmar aprobación formal de parada
    BE->>DB: 18. Actualizar solicitud a estado Aprobado
    BE->>DB: 19. Deducir días congelados en el SLA del plan de obra
    BE-->>UI: 20. Confirma deducción de días en SLA de la obra
    UI-->>SUP: 21. Despliega confirmación de actualización exitosa
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `[href*="pqt_paradaReloj"]` | Enlace / Icono Grilla | `<i class="zmdi zmdi-timer-off" title="Paradas de Reloj"></i>` | Navega a `/pqt_paradaReloj?item=[ITEMPLAN]`. |
| `#btnNuevaParada` | Botón Primario | Registrar Parada de Reloj | Abre el modal flotante de solicitud de suspensión. |
| `#cmbEstacion` | Dropdown Select2 | Estación | Selecciona la estación operativa afectada (FO, COAXIAL, etc.). |
| `#cmbMotivo` | Dropdown Select2 | Motivo Parada | Causal catalogada de suspensión (Permisos, Red Eléctrica, etc.). |
| `#fileEvidencia` | Input File | Evidencia (.ZIP / .RAR) | Sustento probatorio digital (máximo 30MB). |
| `#btnFinalizarParada` | Botón Acción Fila | Finalizar Parada | Habilita registrar la fecha fin de la detención. |
| `#btnAprobarParada` | Botón Acción Fila | Aprobar Parada | Acción del supervisor TDP para validar la deducción de días en SLA. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_pqt_plan_obra/C_parada_reloj_ip_esta.php`
- **Vista Legacy:** `vf_pqt_plan_obra/v_parada_reloj_ip_esta.php`
- **Modelo SQL Legacy:** `mf_pqt_plan_obra/M_parada_reloj.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Falta evidencia en parada** | `MSG-FIJ-005A` | `Sin archivo adjunto` | Integridad Documental | Bloqueo de formulario | Debe seleccionar un archivo para guardar la parada de reloj |
| **Exceso de peso en adjunto** | `MSG-FIJ-005B` | `filesize > 30MB` | Control de Almacenamiento | Rechazo de carga | El archivo no puede pesar más de 30MB |
| **Fecha fin menor a fecha inicio**| `MSG-FIJ-005C` | `fechaFin < fechaInicio` | Validación Cronológica | Bloqueo transaccional | La fecha de finalización no puede ser menor a la de inicio |
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión a caducado, actualizar la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las paradas de reloj aplican sobre obras en estados de despliegue activo sin alterar su estado principal.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda acción de solicitud, finalización o aprobación exige sesión activa y credenciales RBAC.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Las paradas se asocian de forma indivisible al código inmutable del Itemplan y a su estación técnica.
* **`RN-FIJ-012` (Regla de Parada de Reloj y Congelamiento de SLA):** La aprobación por supervisión TDP descuenta formalmente los días efectivos transcurridos de la métrica de penalidad contractual.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión de Parada de Reloj y Congelamiento de SLA [HU-FIJ-022]
* **Propósito Operativo:** Proveer la plataforma de registro, control de justificaciones probatorias y resolución de paradas de reloj por estación técnica, deduciendo automáticamente los días justificados de la fecha límite contractual en la tabla `planobra`.
* **Criterios de Entrada:** Usuario autenticado con rol EECC o Supervisor TDP con Permiso DB `201`. Navegación desde la grilla de consulta hacia la consola de parada de reloj.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Registro de Suspensión de Plazos:** La contrata ingresa estación, motivo catalogado, fecha inicial y archivo sustento (.ZIP <= 30MB), guardando en estado `INICIO` (1).
  - **Eje 2: Cierre Operativo:** Al levantarse la causal, la contrata ingresa fecha fin pasando a estado `FINALIZADO` (2).
  - **Eje 3: Resolución de Supervisión y Deducción SLA:** El supervisor TDP aprueba (3) deduciendo `DATEDIFF` en `planobra.dias_parada_reloj` o rechaza (4) imputando la demora al plazo de entrega.
* **Resultado y Efecto de Negocio:** Auditoría transparente de tiempos de ejecución, eliminación de penalidades indebidas a contratistas y precisión en métricas de cumplimiento de cronogramas.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `solicitarParadaReloj()`, `finalizarParadaReloj()` y `aprobarParadaReloj()` en `controllers/cf_pqt_plan_obra/C_parada_reloj_ip_esta.php`, vista `views/vf_pqt_plan_obra/v_parada_reloj_ip_esta.php` y modelo `models/mf_pqt_plan_obra/M_parada_reloj.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Liquidación y Facturación de Contratistas:** Se deducen los días de penalidad aprobados al momento de liquidar la obra.
2. **Tableros de Control de SLA Gerenciales:** Muestran el tiempo efectivo neto de ejecución descontando las paradas aprobadas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro de Parada de Reloj Conforme por la Contrata
* **Dado que** una Empresa Colaboradora detecta una interferencia municipal que detiene el tendido de fibra óptica,
* **Cuando** ingresa a `/pqt_paradaReloj`, selecciona la estación `"FIBRA ÓPTICA"`, causal catalogada y adjunta informe en archivo `.zip`,
* **Entonces** el sistema persiste la solicitud en estado `1: INICIO`, almacena el archivo en el servidor y confirma: `"Se registró la parada de reloj correctamente"`.

#### Escenario 2: Aprobación y Deducción de Días en SLA por Supervisor TDP
* **Dado que** una parada de reloj finalizada registra 15 días de detención justificada,
* **Cuando** el Supervisor TDP pulsa `"Aprobar Parada"`,
* **Entonces** el sistema conmuta la solicitud a estado `3: APROBADO`, incrementa `planobra.dias_parada_reloj` en 15 días y actualiza los cronogramas oficiales de la obra.
