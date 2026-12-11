---
flow_id: "FL-FIJ-RT-GESTION-OBRA"
name: "Flujo Maestro de Gestión de Obra e Itemplan"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-023"
legacy_trace:
  route: "pqt_gestionarObra"
  permission_db_id: 201
  controller: "application/controllers/cf_pqt_plan_obra/C_gestionobra.php"
child_flows:
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_01_pre_diseno.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_02_diseno.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_03_en_licencia.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_04_en_aprobacion.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_05_en_obra_siom.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_06_pre_liquidado.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_07_en_validacion.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_08_terminado.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_09_en_certificacion.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra/subflujo_10_certificado.md"
participants:
  - "Gestor de Obra / Supervisor EECC [ID: 92]"
  - "Analista de Operaciones TDP [ID: 129]"
  - "HubLean / Plan Obra 2.0 (Sistema Orquestador)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-011"
  - "RN-FIJ-012"
---
# Flujo Maestro de Gestión de Obra e Itemplan (`pqt_gestionarObra`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION-OBRA`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-PQT-CONSULTA`](./consulta_obras_itemplan.md)  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_pqt_plan_obra/C_gestionobra.php` -> `index()`  
> **Ruta Endpoint AJAX:** `[/pqt_gestionarObra]` | **Progreso en Pipeline:** `100%`  
> **Estado:** `VALIDATED (Flujo Maestro Orquestador)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso modela y gobierna la **Consola Unificada de Gestión de Obra (`pqt_gestionarObra`)**, la cual actúa como la barra de navegación secuencial y orquestador nuclear del ciclo de vida de un Itemplan en red fija. Provee la trazabilidad de avance en tiempo real a través de 10 estaciones operativas, desplegando formularios y modales especializados para cada etapa constructiva, licencias, certificaciones y liquidaciones.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra / EECC [ID: 92] | Analista Operaciones TDP [ID: 129] | HubLean Core (Sistema) |
|---|:---:|:---:|:---:|
| **1. Acceso a Consola de Gestión (`pqt_gestionarObra`)** | **A / R** | I | **S** (Valida permisos y estado) |
| **2. Transición y Avance de Estaciones (1..10)** | **A / R** | A | **S** (Verifica secuencialidad) |
| **3. Carga y Validación de Expedientes Digitales** | **A / R** | C | **S** (Sincroniza evidencias) |
| **4. Aprobación y Certificación de Obra** | C | **A / R** | **S** (Genera integración SAP) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** Identificador de usuario válido en sesión con permiso DB `201` (`cf_pqt_plan_obra`).
2. **Itemplan Válido:** Código de obra existente en la tabla `planobra` no marcado con borrado lógico.

### 2.2 Catálogo Maestro de Estaciones Operativas del Ciclo de Vida (10 Estaciones Canónicas)
| N° | Estación Operativa | Subflujo Nuclear Asociado | Endpoint / Formulario Backend | Lógica Funcional |
|:---:|---|---|---|---|
| 01 | **1. Pre Diseño** | [`subflujo_01_pre_diseno.md`](./pqt_gestionar_obra/subflujo_01_pre_diseno.md) | `/obtFormularioPreDiseno` | Registro inicial de viabilidad y coordenadas técnicas |
| 02 | **2. Diseño** | [`subflujo_02_diseno.md`](./pqt_gestionar_obra/subflujo_02_diseno.md) | `/obtFormularioDiseno` | Carga de expediente técnico y planos de trazado |
| 03 | **3. En Licencia** | [`subflujo_03_en_licencia.md`](./pqt_gestionar_obra/subflujo_03_en_licencia.md) | `/obtFormularioEnLicencia` | Gestión de permisos municipales e institucionales |
| 04 | **4. En Aprobación** | [`subflujo_04_en_aprobacion.md`](./pqt_gestionar_obra/subflujo_04_en_aprobacion.md) | `/obtFormularioEnAprobacion` | Visto bueno formal de ingeniería y presupuesto |
| 05 | **5. En Obra (SIOM)** | [`subflujo_05_en_obra_siom.md`](./pqt_gestionar_obra/subflujo_05_en_obra_siom.md) | `/obtFormularioEnObra` | Ejecución física de tendido y sincronización con SIOM |
| 06 | **6. Pre Liquidado** | [`subflujo_06_pre_liquidado.md`](./pqt_gestionar_obra/subflujo_06_pre_liquidado.md) | `/obtFormularioPreLiquidado` | Conciliación de materiales y mano de obra ejecutada |
| 07 | **7. En Validación** | [`subflujo_07_en_validacion.md`](./pqt_gestionar_obra/subflujo_07_en_validacion.md) | `/obtFormularioEnValidacion` | Auditoría de calidad de campo y pruebas de continuidad |
| 08 | **8. Terminado** | [`subflujo_08_terminado.md`](./pqt_gestionar_obra/subflujo_08_terminado.md) | `/obtFormularioTerminado` | Cierre constructivo y entrega formal de infraestructura |
| 09 | **9. En Certificacion** | [`subflujo_09_en_certificacion.md`](./pqt_gestionar_obra/subflujo_09_en_certificacion.md) | `/obtFormularioEnCertificacion` | Aprobación financiera y expedición de hojas de entrada |
| 10 | **10. Certificado** | [`subflujo_10_certificado.md`](./pqt_gestionar_obra/subflujo_10_certificado.md) | `/obtFormularioCertificado` | Cierre contable definitivo y registro en SAP |

### 2.3 Catálogo Maestro de 28 Estaciones Técnicas del Dominio Fija
El orquestador de ciclo de vida interactúa de forma transversal con el Catálogo Maestro de **28 Estaciones Técnicas** homologadas en el dominio Fija para la categorización y liquidación de partidas constructivas:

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

### 3.1 Operativa de Navegación entre Estaciones
1. **Paso 1 (Ingreso a la Obra):** El usuario ingresa a `pqt_gestionarObra` suministrando el código de Itemplan en parámetro URL (`?item=...`).
2. **Paso 2 (Evaluación de Estado):** El orquestador backend evalúa el estado del Itemplan en `planobra` y `control_estado_itemplan`.
3. **Paso 3 (Construcción Dinámica de Barra):** Se renderiza la barra interactiva de 10 estaciones, habilitando las completadas y la activa en color distintivo.
4. **Paso 4 (Selección de Pestaña de Estación):** El usuario pulsa una estación autorizada, invocando asíncronamente el contenedor del formulario correspondiente.
5. **Paso 5 (Validación y Transición):** Al completar y guardar el formulario de la estación activa, se actualiza el porcentaje de avance y se desbloquea la siguiente estación.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)
```mermaid
flowchart TD
    subgraph INICIO["🟢 Acceso a Consola de Gestión"]
        A["Acceso a pqt_gestionarObra?item=..."] --> B{"¿Sesión activa y Permiso DB 201?"}
        B -- "No" --> C["Redirigir a Login"]
        B -- "Sí" --> D["Recuperar Itemplan y Estados Previos"]
    end

    subgraph PROCESO["⚙️ Evaluación y Despliegue de Estaciones"]
        D --> E{"¿Itemplan Existe en planobra?"}
        E -- "No" --> F["Mostrar Mensaje de Error MSG-FIJ-023A"]
        E -- "Sí" --> G["Renderizar Barra Canónica de 10 Estaciones"]
        G --> H["Cargar Pestaña de Estación Activa"]
    end

    subgraph PERSISTENCIA["💾 Orquestación de Subflujos"]
        H --> I["Subflujos 01 al 10 según Estación Seleccionada"]
        I --> J["Actualizar Historial y Porcentaje de Avance"]
        J --> K["Habilitar Siguiente Estación en Secuencia"]
    end

    subgraph FIN["🔴 Cierre Operativo"]
        K --> L["Obra Actualizada Exitosamente"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra [ID: 92]
    participant UI as Consola Gestion Obra (v_gestion_obra)
    participant Orquestador as Controlador Backend (C_gestionobra)
    participant BD as Base de Datos (PlanObra)

    Gestor->>UI: Ingresa a pqt_gestionarObra?item=...
    UI->>Orquestador: Solicita inicialización de obra (valida permisos)
    Orquestador->>BD: Consulta datos de obra y estaciones en control_estado_itemplan
    BD-->>Orquestador: Retorna estado actual y avance registrado
    Orquestador-->>UI: Despliega barra interactiva de 10 estaciones y vista activa
    Gestor->>UI: Selecciona pestaña de estación técnica
    UI->>Orquestador: Invoca formulario de estación específica
    Orquestador-->>UI: Carga componentes de interfaz del subflujo asociado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#barraProgresoEstaciones` | Contenedor Visual Dinámico | 10 Estaciones de Obra | Resalta estaciones completadas, activa y bloquea posteriores |
| `#lblItemplan` | Etiqueta de Datos | `planobra.itemplan` | Muestra código de obra en cabecera |
| `#lblProyectoSubproyecto` | Etiqueta de Datos | `proyecto.proyectoDesc` / `subproyecto.subProyectoDesc` | Muestra proyecto y subproyecto de la obra |
| `#lblEstadoObra` | Badge de Estado | `estadoplan.estadoPlanDesc` | Indica estado actual de la obra con código de color |
| `#contenedorFormularioEstacion` | Contenedor Dinámico AJAX | Subflujos 01..10 | Carga la vista del subflujo correspondiente al pulsar pestaña |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Itemplan inexistente en base de datos | `MSG-FIJ-023A` | `ERR_ITEMPLAN_NOT_FOUND` | Soporte Operaciones Red Fija | Bloqueo de consola y redirección | "No se encontró la información de la obra ingresada." |
| Obra con paralización activa | `MSG-FIJ-023B` | `WARN_OBRA_PARALIZADA` | Gestión y Control de Obras | Alerta preventiva e inhabilitación de edición | "La obra se encuentra actualmente en estado Paralizado." |
| Intento de salto de estación sin completar previa | `MSG-FIJ-023C` | `ERR_ESTACION_SEQ_VIOLATION` | Control de Calidad Red Fija | Bloqueo de navegación de estación | "Debe completar la estación previa antes de avanzar." |
| Sesión de usuario expirada o inválida | `MSG-FIJ-023D` | `ERR_AUTH_EXPIRED` | Seguridad y Accesos TI | Redirección a portal de autenticación | "Su sesión ha expirado. Inicie sesión nuevamente." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo cambio de estado de estación debe registrarse en las bitácoras inmutables del sistema.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Requiere sesión autenticada con perfil operativo y permiso DB `201`.
* **RN-FIJ-001 (Validación de Itemplan de Red Fija):** La obra debe pertenecer al portafolio activo de proyectos y subproyectos de fija.
* **RN-FIJ-010 (Transición Secuencial de Estaciones):** Un Itemplan no puede avanzar a una estación superior sin antes haber completado y registrado la estación inmediata anterior en `control_estado_itemplan`.
* **RN-FIJ-011 (Manejo de Estados Especiales):** Si una obra ingresa a estado Suspendido, Trunco o Cancelado, la barra de progreso resalta la estación previa activa con color distintivo.
* **RN-FIJ-012 (Validación de Paralización Activa):** Si el Itemplan posee registros de paralización activos, se bloquea la interacción en la estación actual.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo
#### Capacidad 1: Orquestación Visual del Avance de Obra (`HU-FIJ-023`)
* **Propósito Operativo:** Presentar al usuario la barra de ciclo de vida de la obra con acceso granular a las 10 estaciones.
* **Criterios de Entrada:** Código de Itemplan válido y permisos operativos activos.
* **Lógica de Decisión y Reglas de Negocio:** Evalúa estados de estación cumplidos en `control_estado_itemplan` y renderiza el formulario activo.
* **Resultado y Efecto de Negocio:** Visibilidad integral y control transaccional del avance de obra en red fija.
* 📌 *Traza Legacy de Verificación:* Método `index()` y `makeBarraEstadoItemPlan()` en `C_gestionobra.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los formularios embebidos impactan directamente en la emisión de Órdenes de Pedido (POs), solicitud de licencias municipales, apertura de obras en SIOM y certificación en SAP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* un Gestor de Obra con Permiso DB `201` consulta un Itemplan activo en estado 'En Obra', *cuando* accede a `pqt_gestionarObra`, *entonces* el sistema despliega la barra interactiva con las estaciones 1 a 4 completadas, la estación 5 activa y carga el formulario de SIOM.
* **Escenario de Excepción:** *Dado que* el Itemplan consultado no existe en `planobra`, *cuando* se intenta acceder a `pqt_gestionarObra`, *entonces* el sistema bloquea la carga y presenta el mensaje `MSG-FIJ-023A`.
