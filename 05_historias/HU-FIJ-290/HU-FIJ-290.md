---
id: "HU-FIJ-290"
title: "Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
  - "HU-FIJ-221"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
  - "RN-FIJ-035"
  - "RN-FIJ-078"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / Reactive Forms / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Virtual Threads / JPA Specifications)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2 Reader)"
last_updated: "2026-12-02"
---

# HU-FIJ-290 — Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-290` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETBANDEJASOLICITUDVR` |
| **Ruta del Flujo** | [gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md) |
| **Historias Precedentes** | `HU-FIJ-219`, `HU-FIJ-220` y `HU-FIJ-221` (Emisión de Solicitudes VR por Contrata) |
| **Historias Consecuentes** | `HU-FIJ-291` (Modal de Atención de Materiales y Dictamen) y `HU-FIJ-292` (Modal de Edición de `VR ROBOT`) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Gestor de Integratel (TDP) autorizado en el módulo de Gestión de Vales de Reserva,  
**QUIERO** acceder a la consola Bandeja Solicitud VR (`/getBandejaSolicitudVr`), aplicar obligatoriamente al menos un criterio de filtrado (`Jefatura`, `EECC`, `Fase`, `Tipo de Solicitud`, `Estado de Atención` o `ItemPlan`) para habilitar la consulta sin sobrecargar la plataforma (`RN-FIJ-078`), y visualizar la grilla interactiva de 21 columnas con el diagnóstico de automatización (`RPA 100%` / `CHECK RPA PENDIENTE`), el contador dinámico de tiempo de atención (`HH:MM:SS`), los tipos de movimiento concatenados y los controles de acción condicionados por perfil y autorización de usuario (`RN-FIJ-079`),  
**PARA** auditar, priorizar y monitorear el flujo de resolución de las solicitudes de cambio de materiales generadas por las Empresas Colaboradoras sobre órdenes con Vale de Reserva asignado, supervisando la actividad del agente automatizado (`RPASAPUSER`) y garantizando la segregación estricta de privilegios.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Acceso gobernado por Permiso `128` para los 16 perfiles activos de Integratel (TDP) con bloqueo perimetral SoD a Empresas Colaboradoras (`RN-FIJ-026`, `MSG-FIJ-VR-001`).
  - Panel superior de filtros `pnlFiltrosSolicitudVr` con 6 criterios (`cboJefatura`, `cboEecc`, `cboFase`, `cboTipoSolicitud`, `cboEstadoAtencion`, `txtItemPlan`) y botón `btnConsultar`.
  - Regla de filtro obligatorio (`RN-FIJ-078`): bloqueo preventivo en frontend y backend cuando no se selecciona ningún criterio, manteniendo la grilla en estado vacío (`"No data available in table"`).
  - Grilla interactiva `tblBandejaSolicitudVr` de 21 columnas con paginación configurable (`10`, `15` por defecto, `25`, `50`, `100` filas), buscador rápido en memoria (`txtBuscarRegistros`, debounce 300 ms), contador dinámico `HH:MM:SS`, tipos de solicitud concatenados y diagnóstico `ESTADO RPA` (`RPA 100%` / `CHECK RPA PENDIENTE`).
  - Visibilidad condicional en columna `ACCIÓN` (`RN-FIJ-079`): un único control (`btnGestionarMateriales` hacia `HU-FIJ-291`) para gestores estándar; dos controles simultáneos (`btnGestionarMateriales` y `btnEditarVrRobot` hacia `HU-FIJ-292`) exclusivamente para usuarios especiales autorizados (`JROMERO` / `AROMANI` en línea base AS-IS, con recomendación CoE Seguridad de migrar al scope RBAC `fija:vr:robot:update` en TO-BE, pendiente de confirmación de negocio).
- **Fuera del Alcance:**
  - Gestión transaccional de partidas, despacho RPA, validación exclusiva y rechazo con sustento dentro del modal (cubierta en `HU-FIJ-291`).
  - Captura, validación de máscara de 7 dígitos y persistencia de `VR ROBOT` (cubierta en `HU-FIJ-292`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario accede a /getBandejaSolicitudVr"]) --> CheckAccess{"¿Posee Permiso 128 y<br/>no es perfil EECC?<br/>(RN-GLO-002 / RN-FIJ-026)"}
    
    CheckAccess -- No --> DenyAccess["🔴 Bloqueo de acceso<br/>MSG-FIJ-VR-001: Acceso denegado"]
    DenyAccess --> EndBlocked(["🔴 Fin de Sesión Denegada"])
    
    CheckAccess -- Sí --> LoadFilters["Renderizar pnlFiltrosSolicitudVr (6 filtros vacíos)<br/>Grilla inicial vacía: No data available in table"]
    LoadFilters --> ClickConsultar["Gestor presiona botón 'CONSULTAR'"]
    
    ClickConsultar --> CheckMinFilter{"¿Aplicó al menos un (1) filtro?<br/>(RN-FIJ-078)"}
    CheckMinFilter -- No --> KeepEmpty["Bloquear petición al servidor<br/>Mantener grilla vacía (No data available in table)"]
    KeepEmpty --> LoadFilters
    
    CheckMinFilter -- Sí --> QuerySolicitudes["Ejecutar consulta filtrada de solicitudes VR"]
    QuerySolicitudes --> HasResults{"¿Existen coincidencias?"}
    
    HasResults -- No --> ShowNoResults["Desplegar MSG-FIJ-VR-002<br/>Grilla sin filas"]
    ShowNoResults --> LoadFilters
    
    HasResults -- Sí --> CheckSpecialUser{"¿Usuario con autorización especial<br/>VR ROBOT? (RN-FIJ-079)"}
    
    CheckSpecialUser -- No (Usuario Estándar) --> RenderOneBtn["Renderizar grilla de 21 columnas<br/>Columna ACCIÓN: solo btnGestionarMateriales"]
    CheckSpecialUser -- Sí (JROMERO / AROMANI o Permiso RBAC) --> RenderTwoBtns["Renderizar grilla de 21 columnas<br/>Columna ACCIÓN: btnGestionarMateriales + btnEditarVrRobot"]
    
    RenderOneBtn --> ActionSelect{"Acción elegida por el Gestor"}
    RenderTwoBtns --> ActionSelect
    
    ActionSelect -- Clic en btnGestionarMateriales --> OpenModal291["Abrir Modal de Atención de Materiales (HU-FIJ-291)"]
    ActionSelect -- Clic en btnEditarVrRobot --> OpenModal292["Abrir Modal de Actualización VR ROBOT (HU-FIJ-292)"]
    
    OpenModal291 --> EndFlow(["🟢 Fin de Interacción en Bandeja"])
    OpenModal292 --> EndFlow
```

---

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Bloqueo preventivo de consulta por omisión de filtros de búsqueda (`RN-FIJ-078`)
- **Dado que** un Gestor TDP autorizado con permiso `128` accede a `/getBandejaSolicitudVr`,
- **Cuando** la pantalla carga con los 6 filtros vacíos y el gestor presiona `btnConsultar` sin ingresar criterios,
- **Entonces** el sistema bloquea la ejecución de la petición al backend,
- **Y** la grilla `tblBandejaSolicitudVr` permanece vacía mostrando `"No data available in table"`.

### Escenario 2: Consulta exitosa aplicando al menos un criterio de filtrado (Happy Path)
- **Dado que** el gestor se encuentra en `/getBandejaSolicitudVr`,
- **Cuando** selecciona `"Atencion Pendiente"` en `cboEstadoAtencion` y presiona `btnConsultar`,
- **Entonces** el sistema despliega las solicitudes coincidentes en `tblBandejaSolicitudVr` con sus 21 columnas completas, estado RPA (`RPA 100%` / `CHECK RPA PENDIENTE`) y contador dinámico `HH:MM:SS`.

### Escenario 3: Renderizado de grilla para usuario estándar (un solo botón en columna `ACCIÓN`)
- **Dado que** un gestor estándar con permiso `128` sin autorización especial de `VR ROBOT` ejecuta una consulta con resultados,
- **Cuando** se renderizan las filas en `tblBandejaSolicitudVr`,
- **Entonces** la columna `ACCIÓN` muestra únicamente el botón principal `btnGestionarMateriales`,
- **Y** el botón secundario `btnEditarVrRobot` permanece oculto y fuera del DOM.

### Escenario 4: Renderizado de grilla para usuario especial autorizado (dos botones en columna `ACCIÓN` - `RN-FIJ-079`)
- **Dado que** el usuario autenticado posee la autorización especial (`JROMERO` / `AROMANI` en AS-IS o scope `fija:vr:robot:update` en TO-BE),
- **Cuando** consulta la bandeja y se despliegan resultados en `tblBandejaSolicitudVr`,
- **Entonces** en la columna `ACCIÓN` se despliegan simultáneamente `btnGestionarMateriales` (hacia `HU-FIJ-291`) y `btnEditarVrRobot` (hacia `HU-FIJ-292`).

### Escenario 5: Búsqueda puntual por ItemPlan y filtrado rápido en cliente
- **Dado que** el gestor ingresa `"26-7987999620"` en `txtItemPlan` y acciona `btnConsultar`,
- **Entonces** la tabla presenta exclusivamente las solicitudes asociadas a dicha obra y permite filtrado rápido en memoria mediante `txtBuscarRegistros`.

### Escenario 6: Bloqueo perimetral para Empresas Colaboradoras (`RN-FIJ-026`)
- **Dado que** un usuario perteneciente a una contrata EECC intenta acceder a `/getBandejaSolicitudVr`,
- **Cuando** el sistema evalúa sus privilegios,
- **Entonces** retorna HTTP `403 Forbidden` y emite el mensaje oficial `MSG-FIJ-VR-001` bloqueando la consola.

---

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría e Inmutabilidad de Identificadores | Los códigos de ItemPlan, PTR, Solicitud y VR expuestos en la grilla son de solo lectura. |
| `RN-GLO-002` | Autenticación y Perfil Activo | Acceso regulado por Permiso `128` y scopes OAuth2, respetando demarcación territorial si aplica. |
| `RN-FIJ-023` | Formato de Vale de Reserva | Los campos `VR` y `VR ROBOT` corresponden a códigos numéricos de 7 dígitos. |
| `RN-FIJ-026` | Segregación SoD | Contratas EECC que emiten solicitudes tienen bloqueado el acceso a la bandeja de supervisión. |
| `RN-FIJ-027` | Determinación de Estado Consolidado | El estado general refleja el dictamen agregado al completarse el 100% de las partidas de la solicitud. |
| `RN-FIJ-035` | Correlativo Único de Solicitud | Código correlativo numérico único por solicitud que agrupa sus tipos de movimiento concatenados. |
| `RN-FIJ-078` | Obligatoriedad de Criterio de Filtrado en Consulta | Exige al menos 1 filtro de búsqueda antes de consultar; ante omisión mantiene la grilla en `"No data available in table"`. |
| `RN-FIJ-079` | Restricción Exclusiva de Visibilidad para Edición VR ROBOT | En AS-IS exclusivo para `JROMERO` y `AROMANI`; en TO-BE se recomienda scope RBAC `fija:vr:robot:update` sujeto a definición de negocio. |

### 3.2 Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-VR-001` | Seguridad | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR."` | Intento de acceso sin permiso `128` o desde perfil de contrata EECC. |
| `MSG-FIJ-VR-002` | Informativo | `"No se encontraron solicitudes de Vale de Reserva coincidentes con los filtros seleccionados."` | Consulta válida con filtros aplicados que retorna 0 filas. |
| `MSG-FIJ-VR-015` | Éxito | `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."` | Actualización consolidada reflejada tras cerrar dictámenes en `HU-FIJ-291`. |
| Leyenda Preventiva | Estado Inicial | `"No data available in table"` | Estado inicial de tabla al cargar o presionar `CONSULTAR` sin filtros (`RN-FIJ-078`). |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contratos de API REST (OpenAPI 3.0)
- `GET /api/v1/fija/gestion-vr/bandeja-solicitudes/filtros`: Devuelve catálogos de Jefaturas, EECC, Fases, Tipos de Solicitud, Estados de Atención y bandera `capabilities.can_edit_vr_robot`.
- `GET /api/v1/fija/gestion-vr/bandeja-solicitudes`: Consulta multicriterio paginada (`@Transactional(readOnly = true)` sobre Aurora Reader Endpoint). Exige al menos 1 parámetro de filtro (`400 Bad Request` con `ERR_FILTRO_OBLIGATORIO` ante omisión) y bloquea roles EECC (`403 Forbidden`).

### 4.2 Modelo de Datos y Proyección (PostgreSQL 16 Aurora)
- Vista consolidada `fija_gestion_vr.vw_bandeja_solicitud_vr` con proyección de las 21 columnas, agregación `STRING_AGG` para `TIPO SOLICITUD`, cálculo de `ESTADO RPA` y tiempo transcurrido en segundos.
- Índices compuestos (`idx_svr_estado_fase_jef`, `idx_svr_eecc_estado`, `idx_svr_itemplan_po`) para garantizar P95 < 250 ms.

### 4.3 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Navegador)
    participant Angular as SPA Angular 18+ (Signals)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Aurora PostgreSQL 16 (Reader)

    Gestor->>Angular: Ingresa a /getBandejaSolicitudVr
    Angular->>APIGW: GET /bandeja-solicitudes/filtros
    Backend-->>Angular: 200 OK (Catálogos + capabilities)
    Angular-->>Gestor: 6 filtros vacíos + "No data available in table"

    Gestor->>Angular: Aplica al menos 1 filtro y pulsa "CONSULTAR"
    Angular->>APIGW: GET /bandeja-solicitudes?estadoAtencion=ATENCION_PENDIENTE&page=0&size=15
    APIGW->>Backend: Validar JWT + SoD (No EECC) + FiltroObligatorioValidator
    Backend->>Aurora: SELECT vw_bandeja_solicitud_vr
    Aurora-->>Backend: Proyección paginada de 21 columnas
    Backend-->>Angular: 200 OK (PageResponse + can_edit_vr_robot)
    Angular-->>Gestor: Renderiza grilla con 1 o 2 botones en ACCIÓN (RN-FIJ-079)
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad y Dependencias
- **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`).
- **Flujo Madre:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR` ([gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md)).
- **Permiso de Sistema:** Permiso de Base de Datos ID `128` (`Bandeja Solicitud VR`, Padre `229`).
- **Predecesoras:** `HU-FIJ-219`, `HU-FIJ-220`, `HU-FIJ-221`.
- **Sucesoras:** `HU-FIJ-291` (Modal de Atención de Materiales) y `HU-FIJ-292` (Modal de Edición de `VR ROBOT`).

### 5.2 Galería de Evidencias Visuales Locales

#### Cabecera de Filtros y Grilla Inicial Vacía (`RN-FIJ-078`)
![Cabecera de Filtros y Estado Inicial](assets/Filtros.png)
*Figura 1: Panel superior con 6 criterios de búsqueda y tabla vacía (`No data available in table`) antes de aplicar filtros.*

#### Grilla Principal para Usuario Estándar
![Grilla Principal Usuario Estándar](assets/Grilla%20principal.png)
*Figura 2: Grilla de 21 columnas mostrando un único botón táctico (`btnGestionarMateriales`) en la columna `ACCIÓN`.*

#### Grilla Principal para Usuario Especial Autorizado (`RN-FIJ-079`)
![Grilla Principal Usuario Especial](assets/Grilla%20principal%20-%20usuario%20especial.png)
*Figura 3: Grilla de 21 columnas mostrando simultáneamente los dos botones tácticos (`btnGestionarMateriales` y `btnEditarVrRobot`).*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-290-funcional.md](HU-FIJ-290-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-290-funcional.html](HU-FIJ-290-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-290-tecnica.md](HU-FIJ-290-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + Aurora Reader + Angular 18+).
- [HU-FIJ-290-tecnica.html](HU-FIJ-290-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
