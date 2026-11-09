---
flow_id: "FL-FIJ-RT-ABRIR-EVIDENCIA-FOTOS"
name: "Sub-Flujo de Consulta y Validación de Evidencias Fotográficas AWS S3"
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
  route: "/abrirEvidenciaFotos"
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
  - "RN-FIJ-008"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Inspección de Evidencias Fotográficas en Repositorio Cloud (`/abrirEvidenciaFotos`)

> **Identificador del Flujo:** `FL-FIJ-RT-ABRIR-EVIDENCIA-FOTOS`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/abrirEvidenciaFotos`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar la consulta, inspección visual y descarga del repositorio probatorio de evidencias fotográficas de avance físico, calidad y liquidación de obras de Red Fija almacenadas en la nube, accesible desde la consola de Consulta de Obras (`/pqt_consulta`), garantizando la trazabilidad inmutable del acceso a la documentación gráfica de los proyectos.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra / Analista [92 / 129] | Empresa Colaboradora / EECC [91] | Administrador / Soporte TI [4 / 101] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Consulta de Evidencias** | **A / R** | C | I | **S** (Valida permisos institucionales y código de obra) |
| **2. Registro Inmutable en Bitácora de Consulta** | I | I | I | **S** (Registra evento de auditoría con fecha y usuario) |
| **3. Generación de Credenciales de Acceso Seguro** | I | I | I | **S** (Emite enlaces de acceso temporal protegido) |
| **4. Visualización en Pantalla y Descarga Consolidada** | **A / R** | C | I | **S** (Estructura galería por estación y comprime en ZIP) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Activa:** Usuario con credenciales vigentes y perfil autorizado bajo Permiso DB `201` (`Gestion de Obra`).
2. **Itemplan Válido:** Expediente de obra registrado en el maestro general de proyectos.
3. **Disponibilidad de Repositorio Cloud:** Conectividad operativa con los repositorios de objetos digitales en la nube.

### 2.2 Entidades de Negocio y Repositorios de Información
| Entidad / Repositorio | Ámbito de Dominio | Función Operacional en el Proceso |
|---|---|---|
| `siom_obra_evidencia` | Repositorio de Evidencias Digitales | Registro maestro de metadatos de fotografías probatorias (clasificación por estación, fechas de captura y vínculos cloud). |
| `log_trazabilidad_firma_digital` | Bitácora de Auditoría y Trazabilidad | Registro inmutable de eventos de acceso, visualización y descarga de expedientes fotográficos. |
| `estacion` | Catálogo Maestro de Infraestructura | Relación de estaciones técnicas y tipologías constructivas homologadas. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
| Código Estación | Nombre Oficial | Tipología de Despliegue | Criterio de Control Operativo |
|---|---|---|---|
| `1` | FO (Fibra Óptica) | Red Externa / Transporte | Tendido troncal, distribución y empalmes |
| `2` | COAXIAL | Red de Distribución HFC | Amplificadores, taps y cableado coaxial |
| `3` | OC (Obras Civiles) | Infraestructura Subterránea/Aérea | Canalizaciones, cámaras, postes y zanjas |
| `4` | UM (Última Milla) | Acceso de Abonado | Acometidas domiciliarias y rosetas ópticas |
| `5` | ENLACE | Core / Transmisión | Conectividad entre nodos y centrales |
| `6` | ALIMENTACION | Infraestructura Eléctrica | Tableros, rectificadores y grupos electrógenos |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Inspección y Descarga de Evidencias de Obra

#### Paso 1 (Contextualización e Invocación)
El Gestor de Obra o Auditor localiza el expediente en la grilla principal de consulta y pulsa la acción de visualización de evidencias fotográficas para activar la revisión documental.

#### Paso 2 (Auditoría y Recuperación de Galería)
El sistema valida la existencia de la obra y registra de forma inmutable el evento de consulta en la bitácora de auditoría. Si la obra cuenta con material fotográfico, el sistema solicita los enlaces de acceso seguro con vigencia temporal controlada para proteger la integridad de los archivos.

#### Paso 3 (Inspección por Estación Técnica y Descarga Consolidada)
Se despliega la galería organizada por estación técnica constructiva (Fibra Óptica, Coaxial, Obras Civiles, etc.). El usuario puede inspeccionar fotografías individuales en alta resolución o solicitar la descarga del expediente probatorio consolidado en un único archivo comprimido ZIP.

```mermaid
flowchart TD
    subgraph Fase1 ["Fase 1: Solicitud de Acceso a Evidencias"]
        A1(["Gestor selecciona expediente en grilla"]) --> A2(["Disparo de consulta de evidencias fotográficas"])
        A2 --> A3(["Validación de permisos y parámetros del proyecto"])
    end

    subgraph Fase2 ["Fase 2: Auditoría y Obtención de Vínculos Seguros"]
        A3 --> B1(["Registro del evento en bitácora de trazabilidad"])
        B1 --> B2(["Búsqueda de archivos fotográficos del expediente"])
        B2 --> B3{"¿El expediente cuenta con fotos registradas?"}
        B3 -- "No" --> B4(["Generación de notificación informativa de ausencia de fotos"])
        B3 -- "Sí" --> B5(["Generación de enlaces de acceso seguro con caducidad temporal"])
        B5 --> B6(["Actualización de credenciales de acceso a objetos en la nube"])
    end

    subgraph Fase3 ["Fase 3: Visualización de Galería y Descarga"]
        B4 & B6 --> C1(["Estructuración de tabla de evidencias por estación técnica"])
        C1 --> C2(["Despliegue de consola modal de visualización"])
        C2 --> C3{"¿El usuario solicita descarga masiva?"}
        C3 -- "Sí" --> C4(["Generación y entrega del expediente comprimido ZIP"])
        C3 -- "No" --> C5(["Inspección interactiva de imágenes individuales en el navegador"])
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Gestor pulsa icono de Evidencia en la fila de obra"]) --> val_ip{"¿Identificador de obra válido?"}
    
    val_ip -- "No" --> err_ip(["🔴 Notificar error en recepción de identificador de obra"])
    
    val_ip -- "Sí" --> audit_reg(["Registrar evento de consulta en bitácora de trazabilidad"])
    audit_reg --> qry_fotos(["Consultar inventario de evidencias fotográficas del proyecto"])
    
    qry_fotos --> chk_fotos{"¿Registra fotografías en el repositorio?"}
    
    chk_fotos -- "No" --> empty_msg(["Estructurar catálogo visual con mensaje: No se encontraron evidencias cargadas"])
    chk_fotos -- "Sí" --> gen_links(["Generar enlaces seguros de visualización temporal en repositorio cloud"])
    
    gen_links --> sync_links(["Actualizar credenciales de acceso temporal en repositorio de evidencias"])
    sync_links --> build_galeria(["Organizar galería documental por número, estación técnica y enlace visual"])
    
    empty_msg & build_galeria --> show_modal(["Desplegar ventana modal de inspección de evidencias en pantalla"])
    show_modal --> end_ok(["🟢 Fin de la consulta de evidencias"])
    err_ip --> end_err(["🔴 Fin de proceso con observación"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Auditor [92]
    participant Consola as Consola de Gestión Integral
    participant Orquestador as Orquestador de Procesos de Despliegue
    participant Auditoria as Bitácora de Trazabilidad
    participant Repositorio as Repositorio Maestro de Evidencias
    participant RepositorioCloud as Repositorio en la Nube (AWS S3 / OBS)

    Gestor->>Consola: 1. Selecciona opción Ver Evidencias Fotográficas
    Consola->>Orquestador: 2. Solicita apertura de expediente fotográfico de la obra
    Orquestador->>Auditoria: 3. Registra evento de consulta con usuario y fecha
    Orquestador->>Repositorio: 4. Consulta metadatos de fotos y estaciones asociadas
    Repositorio-->>Orquestador: 5. Retorna listado de archivos por estación
    Orquestador->>RepositorioCloud: 6. Solicita enlaces temporales con firma digital de seguridad
    RepositorioCloud-->>Orquestador: 7. Retorna credenciales temporales de visualización
    Orquestador->>Repositorio: 8. Actualiza enlaces temporales en catálogo de evidencias
    Orquestador-->>Consola: 9. Entrega galería estructurada por estación técnica
    Consola-->>Gestor: 10. Despliega ventana interactiva de evidencias y opción de descarga ZIP
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `[onclick*="abrirEvidenciaFotos"]` | Botón / Icono de Grilla | Código de Itemplan de la fila seleccionada | Invoca la apertura del expediente fotográfico; valida que el identificador de obra esté presente. |
| `#modalEvidenciaAws` | Contenedor Modal | Plantilla de visualización de evidencias | Ventana modal emergente que aloja la galería de fotos organizadas por estación constructiva. |
| `#tb_evidencia` | Grilla de Resultados | Catálogo de fotografías asociadas al Itemplan | Muestra columnas de N° de Orden, Estación Técnica y Enlace de Inspección; si no hay fotos, muestra aviso informativo. |
| `[onclick*="zipItemPlan"]` | Botón de Acción | Repositorio de fotos del proyecto | Empaqueta la totalidad de archivos gráficos de la obra en un archivo comprimido ZIP para su resguardo local. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Identificador de obra no provisto** | `MSG-FIJ-003A` | `itemplan == null` | Validación de Parámetros | Interrupción controlada | Hubo un error al recibir el itemplan. |
| **Ausencia de fotografías en repositorio** | `MSG-FIJ-003B` | `count(fotos) == 0` | Gestión Documental | Presentación informativa en grilla | No se encontraron evidencias cargadas |
| **Sesión de usuario inactiva o expirada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo transaccional preventivo | Su sesión a caducado, actualizar la página |
| **Atribuciones operativas no autorizadas** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Restricción de acceso | Redirige automáticamente a la pantalla de login |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las evidencias fotográficas respaldan el cumplimiento de hitos para las transiciones a los estados En Obra, Terminado y Certificado.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La consulta y descarga de archivos fotográficos exige que el usuario cuente con sesión válida y que cada acceso quede registrado en la bitácora inmutable.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo archivo probatorio y su trazabilidad histórica se indexa obligatoriamente bajo el código único e inmutable del Itemplan.
* **`RN-FIJ-010` (Hitos Secuenciales de Planta Externa y Liquidación):** La liquidación técnica y certificación de obra física requiere obligatoriamente evidencia fotográfica por cada estación técnica constructiva ejecutada.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Inspección y Descarga de Evidencias Fotográficas en Cloud [HU-FIJ-022]
* **Propósito Operativo:** Proporcionar al equipo de gestión y auditoría una consola de visualización e inspección documental de fotografías de obra almacenadas en la nube, organizadas por estación técnica y protegidas mediante enlaces de acceso temporal seguro, garantizando la auditoría de cada consulta y permitiendo la descarga de expedientes consolidados en lote.
* **Criterios de Entrada:** Usuario autenticado con rol Gestor de Obra o Auditor con Permiso DB `201`. Selección de la acción de evidencias fotográficas en la grilla de consulta de obras.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Auditoría y Registro de Acceso:** Registra un evento inmutable en la bitácora de trazabilidad con identificación de usuario, fecha y tipología de consulta (CAPEX/OPEX).
  - **Eje 2: Consulta y Generación Segura de Enlaces:** Recupera los metadatos de las fotografías registradas, solicita la generación de credenciales de acceso temporal protegido con fecha de caducidad y estructura la galería por estación técnica.
  - **Eje 3: Resguardo y Descarga Consolidada:** Habilita la inspección individual de fotografías y, ante solicitud del usuario, empaqueta los archivos de todas las estaciones en un expediente único comprimido en formato ZIP.
* **Resultado y Efecto de Negocio:** Transparencia operacional en la fiscalización de obras, verificación inmediata de la calidad constructiva ejecutada por la contrata, mitigación de riesgos de fraude y cumplimiento de requerimientos de contraloría corporativa.
* 📌 **Traza Legacy de Verificación:** Métodos `abrirEvidenciaFotos()`, `tablaEvidenciaAws()` y `zipItemPlan()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, vista `views/vf_pqt_plan_obra/v_consulta.php` y modelo `models/mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Liquidación y Certificación de Obra:** Las áreas de liquidación validan la existencia y conformidad de fotografías antes de autorizar actas de recepción de obra.
2. **Supervisión de Calidad en Planta:** Permite a la inspección técnica auditar que la contratista haya cumplido las normas de tendido, canalización y montaje según manuales de ingeniería.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa de Evidencias Fotográficas por Estación
* **Dado que** un Auditor con Permiso DB `201` consulta una obra que cuenta con fotografías registradas en las estaciones Fibra Óptica y Licencias,
* **Cuando** selecciona la opción de evidencias fotográficas en la consola,
* **Entonces** el sistema registra el evento en la bitácora de auditoría, genera los enlaces seguros y despliega la galería modal clasificando las fotografías por estación técnica con enlaces funcionales.

#### Escenario 2: Notificación Informativa ante Obra sin Fotografías
* **Dado que** el operador consulta un expediente de obra que aún no cuenta con fotografías registradas en el repositorio,
* **Cuando** solicita la apertura de la ventana de evidencias,
* **Entonces** el sistema presenta la grilla de resultados con el aviso: `"No se encontraron evidencias cargadas"`.
