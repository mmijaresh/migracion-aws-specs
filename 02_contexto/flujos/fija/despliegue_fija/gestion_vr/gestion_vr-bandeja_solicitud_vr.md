---
flow_id: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
name: "Flujo Oficial de Proceso: Bandeja Solicitud Vale Reserva (getBandejaSolicitudVr)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-290"
    - "HU-FIJ-291"
    - "HU-FIJ-292"
  antecessor_stories:
    - "HU-FIJ-219"
    - "HU-FIJ-220"
  successor_stories:
    - "HU-FIJ-215"
    - "HU-FIJ-216"
legacy_trace:
  route: "getBandejaSolicitudVr"
  permission_db_id: 128
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php"
  view: "views/vf_liquidacion/v_bandeja_solicitud_vr.php"
  comment: "Bandeja de gestión, auditoría, asignación a RPA y validación manual de solicitudes de Vale de Reserva"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
  - "RN-FIJ-028"
  - "RN-FIJ-035"
  - "RN-FIJ-078"
  - "RN-FIJ-079"
  - "RN-FIJ-VR-001"
  - "RN-FIJ-VR-002"
  - "RN-FIJ-VR-003"
  - "RN-FIJ-VR-004"
  - "RN-FIJ-VR-005"
---

# Flujo Oficial de Proceso: Bandeja Solicitud Vale Reserva (`getBandejaSolicitudVr`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Propósito Operativo:** Administrar la supervisión, filtrado, asignación automatizada a robot RPA y resolución manual (validación o rechazo) de las solicitudes de modificación, adición y devolución de materiales emitidas sobre Peticiones de Trabajo (PTR/PO) con Vale de Reserva (VR) asignado en proyectos de Planta Fija, garantizando la segregación estricta de funciones para la validación manual y la integridad del estado consolidado de atención.  
> **Ruta Canónica de Entrada:** `getBandejaSolicitudVr` (Permiso DB: `128` - Bandeja Solicitud VR, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  

---

## 1. Identificación, Gobernanza RACI y Alcance del Módulo

### 1.1 Ficha Técnica de Navegación y Permisos

| Parámetro | Valor Técnico / Operativo | Descripción y Especificación |
|---|---|---|
| **Ruta del Módulo** | `getBandejaSolicitudVr` | Punto de entrada del menú principal en HubLean / PlanObra. |
| **Identificador Permiso DB** | `128` | Clave foránea en matriz de perfiles (`hasPermiso == 128`). |
| **Permiso Agrupador Padre** | `229` | Agrupador macro de navegación: *"Gestión VR"*. |
| **Controlador Legacy** | `C_bandeja_solicitud_vr.php` | Lógica PHP de consulta, asignación RPA, mutación y validación. |
| **Vista Legacy** | `v_bandeja_solicitud_vr.php` | Interfaz gráfica con grilla de 21 columnas y modales operativos. |
| **Arquitectura TO BE** | Angular 18+ / Spring Boot 3 | Microservicio reactivo con persistencia en Amazon Aurora PostgreSQL. |

### 1.2 Actores y Responsabilidades Operativas

El módulo cuenta con una gobernanza de roles estrictamente diferenciada:

1. **Gestor de Integratel (TDP) - Responsable Principal:**
   - Rol operador principal de la bandeja.
   - Facultado para realizar consultas, aplicar filtros, auditar las solicitudes emitidas por la Empresa Colaboradora (EECC), activar el marcado de envío al robot RPA y gestionar el rechazo manual de materiales no procedentes.
2. **Rol Exclusivo para Validación Manual (`despliegue_soporte`):**
   - Perfil de soporte técnico senior de despliegue (ej. J. Romero, A. Romaní).
   - **Exclusividad Operativa:** Es el **único rol facultado para marcar la casilla `VALIDAR`** dentro del modal de detalle de materiales para aprobar manualmente un requerimiento.
   - **Restricción:** Para cualquier gestor que no posea el perfil `despliegue_soporte`, la casilla de verificación `VALIDAR` permanece bloqueada, deshabilitada o inaccesible, impidiendo la aprobación no autorizada.
3. **Rechazo Manual Abierto a Gestores:**
   - **Cualquier gestor con acceso autorizado al módulo** está facultado para rechazar un material digitando obligatoriamente el sustento de la negativa en la columna `RECHAZAR`.
4. **Restricción Especial para Edición de `VR ROBOT` (`btnEditarVrRobot` - `RN-FIJ-079`):**
   - **Comportamiento AS-IS (Línea Base Legacy):** En la base de datos relacional del sistema legacy, la visualización y ejecución del botón táctico inferior de la columna `ACCIÓN` (`btnEditarVrRobot`) no depende únicamente del rol asignado, sino que está restringida nominalmente a nivel de base de datos a dos (2) usuarios autorizados específicos: **`JROMERO`** y **`AROMANI`**. Cualquier otro usuario con Permiso 128 visualiza únicamente un (1) botón (`btnGestionarMateriales`).
   - **Evolución Arquitectural TO-BE:** En el arquetipo Cloud (OAuth2 / RBAC), el cableado de usuarios nominales en base de datos se identifica como un hallazgo frente a los lineamientos de seguridad. Se propone gobernar esta capacidad mediante un scope/permiso RBAC granular (`fija:vr:robot:update` / `ROLE_VR_ROBOT_ADMIN`), manteniéndose la decisión sujeta a la definición oficial del equipo de producto/negocio de Integratel.
5. **Actor Automatizado Complementario (Robot RPA / `RPASAPUSER`):**
   - Agente de software desatendido encargado de procesar de manera automatizada en SAP/Sirope las solicitudes que se encuentren marcadas con `CHECK RPA`.
   - **Identidad de Sistema y Ejecución:** En la base de datos opera bajo la cuenta técnica `RPASAPUSER` (o `RPA SAP USER`). No realiza inicio de sesión (login) interactivo en la interfaz web ni dispone de perfiles RBAC en la herramienta (figura en la tabla de usuarios como inactivo y sin perfiles asociados).
   - **Consumo Directo de API y Trazabilidad:** Consume directamente los endpoints/APIs de backend para la orquestación con SAP y queda registrado en la bitácora de atenciones de VR, en el Detalle del ItemPlan y en el `LOG PO` como el usuario que procesa los materiales o traslada la PO/PTR a estado de aprobación tras la atención del Vale de Reserva.

### 1.3 Matriz Oficial de Perfiles Activos con Acceso a `getBandejaSolicitudVr` (Permiso DB 128 - SSOT)

Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 128` (`Bandeja Solicitud VR` / ruta `getBandejaSolicitudVr`) se encuentra habilitado para los siguientes **perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol RACI | Alcance Operativo en `getBandejaSolicitudVr` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | **R / A (Gestor Apagados)** | Gestor de proyectos de apagado de centrales y migración tecnológica. Consulta, auditoría de partidas, marcado RPA y rechazo manual. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `105` | **`DESPLIEGUE_ENERGIA_GESTOR`** | Despliegue Red Fija y Móvil | **R / A (Gestor Energía)** | Gestor de infraestructura de energía y climatización. Consulta y rechazo de materiales de estaciones de energía. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `108` | **`DESPLIEGUE_MOVIL_GESTOR`** | Despliegue Red Fija y Móvil | **R / A (Gestor Móvil)** | Gestor de despliegue móvil en coubicaciones fijas. Consulta y auditoría de materiales asociados a radiobases fijas. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | **R / A (Gestor Redes)** | Gestor de proyectos de red de acceso y transporte fijo. Consulta, marcado RPA y rechazo con sustento. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | **R / A (Gestor Sisegos)** | Gestor territorial PEX de proyectos corporativos SISEGO / B2B. Auditoría de solicitudes VR y rechazo formal. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | **R / A (Gestor Edificios)** | Gestor de despliegue vertical (edificios y condominios). Consulta y rechazo de materiales no conformes. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | **R / A (Operador Principal)** | Gestor de Integratel (TDP). Operador principal de la bandeja: auditoría integral, marcado manual RPA, rechazo y actualización de VR ROBOT. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject`, `fija:vr:robot:update` |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | **S (Soporte Especializado)** | Soporte técnico territorial PEX. Diagnóstico de solicitudes en quiebre, auditoría de partidas y edición de VR ROBOT. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject`, `fija:vr:robot:update` |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | **A (Jefatura de Ingeniería)** | Jefatura territorial de ingeniería. Supervisión ejecutiva de solicitudes de materiales, auditoría de avance y control de tiempos. | `fija:vr:read`, `fija:vr:audit:view`, `fija:vr:reject` |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | **R / A (Gestor Territorial)** | Gestión territorial PEX. Auditoría de solicitudes de contratas a su cargo y rechazo de partidas. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | **R / A (Certificador PEX)** | Certificación técnica. Validación de metrados y auditoría de materiales en adición/devolución. | `fija:vr:read`, `fija:vr:reject`, `fija:materiales:audit` |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | **R / A (Operaciones HFC)** | Gestión de operaciones y mantenimiento de infraestructura HFC/FTTH. Auditoría y gestión de solicitudes de materiales de planta externa. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento (O&M) | **R / A (Gestor O&M)** | Gestor de Operación y Mantenimiento de la región Nororiente. Auditoría territorial de solicitudes de materiales. | `fija:vr:read`, `fija:vr:rpa:assign`, `fija:vr:reject` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | **A / R (ROL EXCLUSIVO PARA VALIDACIÓN MANUAL)** | Soporte técnico senior de despliegue. **Único rol con facultad para marcar la casilla `VALIDAR`** y aprobar manualmente materiales en el modal (`RN-FIJ-VR-001`). Además puede auditar, rechazar y editar VR ROBOT. | `fija:vr:read`, `fija:vr:manual:validate`, `fija:vr:reject`, `fija:vr:rpa:assign`, `fija:vr:robot:update` |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | **S (Super-Usuario Operativo)** | Soporte TI nivel 2. Monitoreo de tramas, auditoría de consistencia de datos y actualización técnica de VR ROBOT. | `fija:admin:soporte`, `fija:vr:read`, `fija:vr:robot:update` |
| `4` | **`ADMINISTRADOR`** | Administración y Seguridad | **C (Gobierno Global)** | Control de gobernanza, auditoría global y parametrización de catálogos maestros en base de datos. | `fija:admin:global`, `fija:system:audit` |

> [!IMPORTANT]
> **Segregación Estricta en Validación Manual (`RN-FIJ-VR-001`):** De los 15 perfiles activos con acceso al módulo, **únicamente el rol `106` (`DESPLIEGUE_SOPORTE`) tiene habilitada la casilla `VALIDAR`** dentro del modal de detalle de materiales. El resto de perfiles pueden consultar, derivar a robot (`CHECK RPA`) o rechazar con sustento obligatorio (`RECHAZAR`), pero tienen bloqueada la aprobación manual directa.

> [!NOTE]
> **Identidad del Agente Automatizado RPA (`RPASAPUSER`):**
> - **Inexistencia de Perfil Web / Permiso RBAC:** En la base de datos relacional no existe el permiso `SVC-RPA` ni el perfil `SERVICE_RPA_PLANOBRA`. El usuario del robot (`RPASAPUSER` / `RPA SAP USER`) figura formalmente en estado **INACTIVO** y **sin perfiles RBAC asignados** en la herramienta PlanObra.
> - **Consumo Directo por API (Sin Login Interactivo):** El robot no inicia sesión interactiva en la interfaz web ni valida tokens de sesión de usuario humano; consume directamente endpoints y servicios backend de integración con SAP ERP.
> - **Asiento de Trazabilidad en Logs e Itemplan:** A pesar de estar catalogado como inactivo y sin roles web, el backend estampa explícitamente a `RPASAPUSER` como el autor de las transacciones automatizadas en las atenciones de VR, en el Detalle del ItemPlan y en el `LOG PO` (por ejemplo, al encolar o cambiar la PO/PTR de materiales al estado *"En Aprobación"* y al registrar la asignación del Vale de Reserva).
> - **Modelo Target AWS (Spring Boot 3 / M2M):** En la arquitectura destino, este canal se formaliza como autenticación Machine-to-Machine (M2M) mediante OAuth2 Client Credentials o ingesta asíncrona vía Amazon MSK (Kafka), preservando a `RPASAPUSER` como valor de auditoría (`audit_user`) para salvaguardar la continuidad operativa y la trazabilidad histórica.

### 1.4 Matriz RACI

| Actividad Operativa / Capacidad | Gestor TDP General | Gestor `despliegue_soporte` | Empresa Colaboradora (EECC) | Robot RPA | Core Engine / BD |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Consulta y filtrado de solicitudes VR** | **R** / **A** | **R** / **A** | I | N/A | C |
| **2. Marcado manual de envío a RPA (`CHECK RPA`)** | **R** / **A** | **R** / **A** | I | I | C |
| **3. Procesamiento automatizado de movimientos en SAP** | I | I | I | **R** / **A** | C |
| **4. Rechazo manual de materiales con sustento** | **R** / **A** | **R** / **A** | I | N/A | C |
| **5. Validación manual de materiales (`VALIDAR`)** | I (Bloqueado) | **R** / **A** (Exclusivo) | I | N/A | C |
| **6. Actualización manual de `VR ROBOT` (7 dígitos)** | **R** / **A** | **R** / **A** | I | I | C |
| **7. Consolidación atómica de estado al 100%** | I | I | I | N/A | **R** / **A** |

*Leyenda: R: Responsable de la ejecución | A: Aprobador final | C: Consultado | I: Informado | N/A: No Aplica*

---

## 2. Objetivo y Reglas de Estado de Atención de la Solicitud

### 2.1 Propósito Operacional

Permitir a los gestores de Integratel auditar y dictaminar las solicitudes de cambio de materiales (**Adición**, **Devolución** o **Modificación**) emitidas por las Empresas Colaboradoras sobre órdenes de trabajo (PTR/PO) que ya cuentan con un Vale de Reserva (VR) formal de 7 dígitos numéricos, decidiendo si se derivan a la atención automática por Robot RPA o se dictaminan manualmente en la plataforma.

### 2.2 Estados Consolidados de Atención (Columna `ESTADO`)

El estado de la solicitud refleja la situación operativa de la totalidad de sus partidas:

1. **`ATENCIÓN PENDIENTE`:**
   - Ningún movimiento o ítem de material de la solicitud ha sido gestionado todavía (estado inicial al ser creada la solicitud por la EECC).
2. **`ATENCIÓN PARCIAL`:**
   - En solicitudes que contienen múltiples movimientos o ítems (ej. una Adición combinada con una Modificación o Devolución), al menos un ítem fue validado favorablemente y otro fue rechazado, o se encuentra en dictamen mixto.
3. **`ATENCIÓN RECHAZADA`:**
   - La totalidad de los movimientos e ítems de la solicitud fueron rechazados formalmente con su respectivo sustento.
4. **`ATENCIÓN TOTAL`:**
   - La totalidad de los movimientos e ítems de la solicitud fueron atendidos y validados favorablemente (vía RPA o validación manual conforme).

### 2.3 Regla de Transición Consolidada (Comportamiento AS IS vs. TO BE)

- **Comportamiento Operativo Actual (AS IS):**
  * El estado general de la solicitud se mantiene invariablemente como `ATENCIÓN PENDIENTE` mientras exista al menos un ítem o movimiento sin gestionar dentro del modal.
  * **El estado general de la fila se actualiza recién cuando se ha terminado de gestionar el 100% de los movimientos** contenidos en la solicitud. En ese instante, el sistema evalúa el consolidado de resoluciones individuales y asigna el estado final (`ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA`).
- **Evolución Objetivo (TO BE):**
  * Se mantiene la regla de cierre consolidado al 100% para preservar la compatibilidad con los sistemas downstream (SAP, Logística y Órdenes de Compra).
  * Se añade un indicador de progreso en tiempo real (`X de Y ítems gestionados`) tanto en la grilla principal como en la cabecera del modal para evitar ambigüedades operativas.

---

## 3. Filtros Superiores de Búsqueda

La cabecera del módulo cuenta con un panel superior de filtros multidimensionales:

| Control de Filtro | Tipo de Elemento | Opciones / Catálogo Asociado | Valor por Defecto / Comportamiento |
|---|---|---|---|
| **Seleccionar Jefatura** | Dropdown con buscador predictivo | Catálogo territorial de jefaturas (Arequipa, Ayacucho, Cajamarca, Chiclayo, Chimbote, Cuzco, Huancayo, Huánuco, Huaraz, Ica, Iquitos, Juliaca, Lima, Piura, Puno, Tacna, Tarapoto, Trujillo, Tumbes). | Vacío (Muestra todas las jefaturas territoriales). |
| **Seleccionar EECC** | Dropdown con buscador predictivo | Catálogo de Empresas Colaboradoras activas (ANDRADE RGC, AP WIRELESS, ATC, CAMPERU, COBRA, DOMINION, EZENTIS, LARI, LITEYCA, etc.). | Vacío (Muestra todas las contratas asignadas). |
| **Seleccionar FASE** | Dropdown de selección simple | Catálogo de fases operativas anuales (2023, 2024, 2025, 2026, etc.). | Vacío (Permite seleccionar cualquier año operativo). |
| **Seleccionar Tipo de Solicitud** | Dropdown de selección simple | `Adicionar`, `Devolucion`, `Modificar`. | Vacío (Permite consultar todos los tipos de movimiento). |
| **Seleccionar Estado Atencion** | Dropdown de selección simple | `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total`. | Vacío (Permite consultar todos los estados de atención). |
| **ItemPlan** | Campo de texto libre | Código alfanumérico identificador de la obra (ej. `26-7987999620`). | Vacío (Búsqueda puntual por coincidencia exacta o prefijo). |
| **Botón "CONSULTAR"** | Botón de acción principal | Disparador de petición HTTP GET / POST al backend. | **Regla Obligatoria (`RN-FIJ-078`):** Exige seleccionar o digitar obligatoriamente al menos un (1) filtro de búsqueda. Si no se aplica ningún criterio, el sistema no ejecuta la consulta y la grilla permanece vacía (`No data available in table`). |

---

## 4. Estructura de la Grilla Principal (`getBandejaSolicitudVr`)

### 4.1 Controles de Navegación y Paginación

- **Buscador Rápido Dinámico:** Campo de texto *"Buscar registros..."* que filtra en memoria del cliente por cualquier coincidencia de texto visible.
- **Selector de Paginación:** Menú desplegable configurable con opciones `10`, `15`, `25`, `50`, `100` filas por vista (por defecto: `15 Filas`).

### 4.2 Catálogo de Columnas de la Tabla Principal (21 Columnas)

| # | Nombre de Columna | Tipo de Dato | Origen / Formato | Propósito y Comportamiento Operativo |
|---:|---|---|---|---|
| 1 | **ACCIÓN** | Controles UI | 1 o 2 Botones interactivos según autorización (`RN-FIJ-079`) | **Botón Superior (`btnGestionarMateriales` - Ícono Edición):** Habilitado para todos los usuarios con Permiso 128. Abre el Modal de Atención y Validación de Materiales (`HU-FIJ-291`). **Botón Inferior (`btnEditarVrRobot` - Ícono Herramienta):** Renderizado **exclusivamente para usuarios autorizados** (`JROMERO` y `AROMANI` en AS-IS / rol administrador VR Robot en TO-BE). Abre el Modal de Actualización de `VR ROBOT` (`HU-FIJ-292`). |
| 2 | **PTR** | Alfanumérico | `ptr.codigo` | Código de la Petición de Trabajo / Orden de materiales (ej. `202602140012`). |
| 3 | **ITEMPLAN** | Alfanumérico | `planobra.itemplan` | Código identificador de la obra en Planta Fija (ej. `26-7987999620`). |
| 4 | **CODIGO** | Numérico | `solicitud_vr.codigo` | Identificador correlativo único de la solicitud de VR (ej. `201935988`). |
| 5 | **VR** | Numérico (7 Dígitos) | `solicitud_vr.vr` | Código actual del Vale de Reserva asignado a la PTR (ej. `6023036`). |
| 6 | **VR ROBOT** | Numérico (7 Dígitos) | `solicitud_vr.vr_robot` | Código de Vale de Reserva asignado o actualizado por/para el robot RPA. |
| 7 | **JEFATURA** | Texto | `jefatura.descripcion` | Jefatura territorial a la que pertenece la obra (ej. `Arequipa`). |
| 8 | **EECC** | Texto | `empresacolab.nombre` | Razón social de la Empresa Colaboradora ejecutora (ej. `COBRA`). |
| 9 | **FASE** | Numérico | `fase.fase` | Año de la fase del despliegue (ej. `2026`). |
| 10 | **TIPO SOLICITUD** | Texto | `tipo_solicitud` | Tipo de movimiento solicitado. Si la solicitud agrupa varios tipos, se muestran concatenados por coma (ej. `ADICIONAR,MODIFICAR`). |
| 11 | **ESTADO RPA** | Etiqueta | `estado_rpa` | Estado de automatización: `RPA 100%` (listo para bot) o `CHECK RPA PENDIENTE` (requiere activación manual). |
| 12 | **TIEMPO ATENCIÓN** | Formato Tiempo | `HH:MM:SS` | Contador dinámico que mide el tiempo transcurrido desde la creación de la solicitud. |
| 13 | **USUARIO VALIDACIÓN** | Texto | `usuario.nombre` | Nombre o usuario del gestor que ejecutó la validación o dictamen manual. |
| 14 | **FECHA REGISTRO** | Datetime | `YYYY-MM-DD HH:MM:SS` | Fecha y hora en que la contrata generó la solicitud en el sistema. |
| 15 | **FECHA ATENCIÓN** | Datetime | `YYYY-MM-DD HH:MM:SS` | Fecha y hora en que se completó formalmente el dictamen de la solicitud. |
| 16 | **ESTADO** | Etiqueta Estado | `estado_atencion` | Estado consolidado: `ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA` o `ATENCIÓN TOTAL`. |
| 17 | **PEP1** | Alfanumérico | `elemento_pep1` | Código de Elemento PEP nivel 1 de imputación contable. |
| 18 | **PEP2** | Alfanumérico | `elemento_pep2` | Código de Elemento PEP nivel 2 presupuestal asignado a la obra. |
| 19 | **GRAFO** | Alfanumérico | `grafo.codigo` | Código de grafo de operaciones SAP. |
| 20 | **PROYECTO** | Texto | `proyecto.nombre` | Nombre o identificador del proyecto macro de inversión. |
| 21 | **SUBPROYECTO** | Texto | `subproyecto.nombre`| Nombre del subproyecto técnico específico. |

---

## 5. Acción 1: Modal de Gestión y Atención de Materiales (Botón Superior de ACCIÓN)

### 5.1 Encabezado y Controles del Modal

- **Encabezado Dinámico:** Muestra el código de la obra en el formato: `"Itemplan: [CÓDIGO_ITEMPLAN]"` (ej. `Itemplan: 26-7987999620`).
- **Controles Superiores:** Buscador dinámico interno *"Buscar registros..."* y selector de visualización *"15 Filas"*.
- **Controles Inferiores:** Botón de confirmación *"Aceptar"* y botón de cierre *"Cerrar"*.

### 5.2 Estructura de la Tabla Interna del Modal (10 Columnas)

| # | Nombre de Columna | Tipo de Control | Descripción y Regla de Negocio Operativa |
|---:|---|---|---|
| 1 | **CHECK RPA** | Ícono / Botón Interactivo | Control interactivo para habilitar que el robot RPA procese el ítem de forma automatizada en `ADICIONAR` y `DEVOLUCION`. En `MODIFICAR`, la celda se presenta vacía sin control interactivo al estar automatizada al 100% de origen (`RN-FIJ-VR-002`). |
| 2 | **PTR** | Texto de Solo Lectura | Código identificador de la PTR/PO asociada (ej. `2026-1991300067`). |
| 3 | **CÓDIGO** | Texto de Solo Lectura | Código identificador único de la solicitud de VR (ej. `201936029`). |
| 4 | **CÓDIGO MATERIAL** | Texto de Solo Lectura | Código SAP del material compuesto por hasta 11 dígitos numéricos (ej. `10402570070`). |
| 5 | **MATERIAL** | Texto de Solo Lectura | Denominación técnica oficial del material (ej. `troba hfc marca harmonic`). |
| 6 | **CANTIDAD** | Numérico | Cantidad solicitada sujeta a adición, devolución o modificación (ej. `1`, `32`, `0`). |
| 7 | **TIPO SOLICITUD** | Etiqueta | Clasificación del movimiento individual: `ADICIONAR`, `DEVOLUCION` o `MODIFICAR`. |
| 8 | **VR** | Numérico (7 Dígitos) | Número de Vale de Reserva asociado actualmente (ej. `6123443`). |
| 9 | **RECHAZAR** | Cuadro de Texto Multilínea (`textarea`) | Área de texto multilínea para ingresar el sustento obligatorio de rechazo. **Habilitado para cualquier gestor con acceso al módulo.** |
| 10 | **VALIDAR** | Casilla de Selección | Checkbox `[ ]` de aprobación manual directa. **Renderizado condicional exclusivo para usuarios con el rol `despliegue_soporte` (`JROMERO` / `AROMANI` en AS-IS). Para gestores estándar, la celda permanece completamente vacía (`RN-FIJ-VR-001`).** |

### 5.3 Flujo Operativo A: Envío a Robot RPA (`CHECK RPA`)

#### Regla de Control Interactivo según Tipo de Movimiento
- **Solicitudes de Tipo `MODIFICAR`:**
  * La celda de la columna `CHECK RPA` permanece **completamente vacía (sin control interactivo)**, ya que estas transacciones operan pre-automatizadas de origen al 100% para el bot RPA.
  * En la grilla principal, la solicitud se lista con estado RPA: `RPA 100%`.
- **Solicitudes de Tipo `ADICIONAR` y `DEVOLUCION`:**
  * La columna presenta un **ícono interactivo circular de check**.
  * Requiere que el Gestor TDP **haga clic en el ícono** para autorizar la delegación al robot.
  * Mientras no se active, la solicitud figura en la grilla principal como `CHECK RPA PENDIENTE`.

#### Protocolo de Confirmación y Retroalimentación
1. El gestor marca o confirma la casilla `CHECK RPA` y acciona el botón *"Aceptar"*.
2. El sistema despliega el diálogo modal de confirmación de advertencia:
   - **Título:** `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"` (Franja roja superior).
   - **Subtítulo:** `"Al aceptar, se confirmará que este material podrá enviar el robot."`
   - **Opciones:** Botón *"Cerrar"* (cancela la operación) y botón *"Aceptar"* (confirma el envío).
3. Tras pulsar *"Aceptar"*, el sistema procesa la asignación y responde:
   - **Mensaje AS IS:** Diálogo SweetAlert con check verde de éxito: `"se asigno el material: [CODIGO_SOLICITUD]para el robot"` / `"correcto"` con botón *"OK"*.
   - **Estandarización TO BE:** Notificación formal estandarizada: *"El material de la Solicitud [CODIGO_SOLICITUD] ha sido derivado exitosamente al robot RPA para su procesamiento en SAP."*

### 5.4 Flujo Operativo B: Atención Manual (Validar o Rechazar)

#### Protocolo de Rechazo Manual (Habilitado para Todo Gestor)
1. Cualquier gestor autorizado ingresa el motivo mandatorio en la columna `RECHAZAR` para las partidas no procedentes.
2. Si el gestor intenta rechazar sin ingresar texto en la columna, el sistema bloquea el guardado exigiendo el sustento de rechazo.
3. El gestor acciona *"Aceptar"*.

#### Protocolo de Validación Manual (Exclusivo Rol `despliegue_soporte`)
1. Únicamente los usuarios que cuenten con el rol `despliegue_soporte` (ej. analistas de soporte técnico senior como `JROMERO` o `AROMANI`) tienen habilitada la casilla `VALIDAR`.
2. Para cualquier otro gestor que no disponga de dicha atribución (`RN-FIJ-VR-001`), la celda permanece completamente vacía (sin renderizar ninguna casilla de selección), impidiendo visual y operativamente la aprobación manual directa.
3. El usuario autorizado marca el checkbox `VALIDAR` en las partidas conformes y acciona *"Aceptar"*.

#### Protocolo de Confirmación de Atención Manual
1. Al accionar *"Aceptar"*, se despliega el diálogo modal de advertencia:
   - **Título:** `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"` (Franja roja superior).
   - **Subtítulo:** `"Al validar, ya no podrá modificar"`
   - **Opciones:** Botón *"Cerrar"* y botón *"Aceptar"*.
2. Al confirmar *"Aceptar"*:
   - **Mensaje AS IS:** Diálogo SweetAlert con check verde de éxito: `"ingreso correcto"` / `"correcto"` con botón *"OK"*.
   - **Estandarización TO BE:** Notificación formal unificada indicando: *"La atención manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."*

---

## 6. Acción 2: Modal de Actualización de VR ROBOT (Botón Inferior de ACCIÓN)

### 6.1 Encabezado y Campo de Entrada

Al accionar el botón inferior de la columna `ACCIÓN` (ícono de herramienta / configuración), se despliega una ventana modal modalizada:

- **Encabezado:** `"Itemplan: [CÓDIGO_ITEMPLAN], PTR: [CÓDIGO_PTR], CODIGO: [CÓDIGO_SOLICITUD]"`
- **Campo de Formulario:** Campo editable denominado `"VR ROBOT"`.
- **Regla de Validación Estricta de Formato (`RN-FIJ-VR-004`):**
  * Debe contener de manera estricta **7 dígitos numéricos** (expresión regular: `^[0-9]{7}$`).
  * Se rechaza cualquier valor con caracteres alfabéticos, espacios, caracteres especiales o longitud distinta a 7 dígitos.
- **Controles del Modal:** Botón *"Aceptar"* y botón *"Cerrar"*.

### 6.2 Protocolo de Confirmación y Persistencia

1. El gestor digita el nuevo código de 7 dígitos y acciona el botón *"Aceptar"*.
2. El sistema despliega el diálogo modal de confirmación:
   - **Mensaje:** `"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."`
   - **Opciones:** Botón *"SI"* (confirma) y botón *"NO"* (cancela y retorna al formulario).
3. Al seleccionar *"SI"*:
   - El sistema persiste el nuevo valor en base de datos (`solicitud_vr.vr_robot`).
   - Cierra el modal y actualiza en caliente el valor en la columna `VR ROBOT` de la grilla principal.
   - **Mensaje AS IS:** Diálogo SweetAlert con check de éxito: `"Se actualizo codigo de robot correctamente"` / `"correcto"` con botón *"OK"*.
   - **Estandarización TO BE:** El sistema muestra una notificación formal de éxito: *"Se actualizó el código de robot correctamente para la Solicitud [CODIGO_SOLICITUD]."*

---

## 7. Diagramas del Proceso (Mermaid Nativo)

### 7.1 Flujograma de Decisión y Atención Operativa (`flowchart TD`)

```mermaid
flowchart TD
    subgraph G1 ["1. Navegación y Filtros Superiores"]
        A(["🟢 Inicio: Acceso a getBandejaSolicitudVr"]) --> B{"¿Sesión Activa y Permiso DB 128?"}
        B -- "No" --> C["🔴 Acceso Denegado / Redirección Login"]
        B -- "Sí" --> D["📋 Cargar Consola y Filtros (Jefatura, EECC, Fase, Tipo, Estado, Itemplan)"]
        D --> E{"¿Al menos 1 criterio de filtro aplicado? (RN-FIJ-078)"}
        E -- "No" --> E1["⚠️ Bloquear Consulta: Tabla Vacía (No data available in table)"]
        E -- "Sí" --> E2["🔍 Gestor TDP Clic en CONSULTAR"]
        E2 --> F["📊 Renderizar Grilla Principal (21 Columnas, 15 Filas/Página)"]
    end

    subgraph G2 ["2. Bifurcación de Acciones en Grilla"]
        F --> G1_SUB{"¿Usuario Autorizado Especial? (JROMERO / AROMANI en AS-IS, RN-FIJ-079)"}
        G1_SUB -- "No (Usuario Estándar)" --> G_STD["🔘 Renderizar únicamente Botón Superior: btnGestionarMateriales"]
        G1_SUB -- "Sí (Usuario Especial)" --> G_ESP["🔘 Renderizar 2 Botones: btnGestionarMateriales y btnEditarVrRobot"]
        G_STD --> H["🪟 Abrir Modal Detalle: Itemplan [CODIGO_ITEMPLAN]"]
        G_ESP --> G{"Selección de Acción"}
        G -- "Botón Superior: Gestión Materiales" --> H
        G -- "Botón Inferior: Editar VR ROBOT" --> I["⚙️ Abrir Modal Edición VR ROBOT"]
    end

    subgraph G3 ["3. Modal Acción 1: Gestión de Materiales (10 Columnas)"]
        H --> J{"¿Tipo de Movimiento del Ítem?"}
        J -- "MODIFICAR" --> K["🤖 Sistema Marca Automáticamente CHECK RPA (RPA 100%)"]
        J -- "ADICIONAR o DEVOLUCION" --> L["👤 Check RPA Desmarcado (CHECK RPA PENDIENTE)"]
        
        K --> M{"¿Canal de Resolución?"}
        L --> M
        
        M -- "Canal RPA: Enviar a Robot" --> N["☑️ Gestor Marca CHECK RPA y Clic en Aceptar"]
        N --> O["⚠️ Modal Advertencia: ¿Está seguro? Se confirma envío al robot"]
        O -- "Confirmar" --> P["✅ Éxito: Material derivado a robot RPA"]
        
        M -- "Canal Manual: Rechazar" --> Q["✍️ Gestor Ingresa Motivo Mandatorio en RECHAZAR"]
        Q --> R["⚠️ Modal Advertencia: ¿Está seguro? Ya no podrá modificar"]
        R -- "Confirmar" --> S["❌ Ítem Rechazado Formalmente"]
        
        M -- "Canal Manual: Validar" --> T{"¿Usuario Posee Rol despliegue_soporte?"}
        T -- "No" --> U["🚫 Checkbox VALIDAR Bloqueado / Permiso Insuficiente"]
        T -- "Sí" --> V["☑️ Soporte Marca Casilla VALIDAR y Clic en Aceptar"]
        V --> W["⚠️ Modal Advertencia: ¿Está seguro? Ya no podrá modificar"]
        W -- "Confirmar" --> X["✅ Ítem Validado Favorablemente"]
    end

    subgraph G4 ["4. Consolidación de Estado de Solicitud (Regla 100%)"]
        P --> Y{"¿100% de Ítems Gestionados en Solicitud?"}
        S --> Y
        X --> Y
        Y -- "No (Quedan ítems pendientes)" --> Z["⏳ Mantener Estado ATENCIÓN PENDIENTE"]
        Y -- "Sí (Todos dictaminados)" --> AA{"Evaluar Resultado Consolidado"}
        AA -- "100% Validados" --> AB["🟢 Asignar ATENCIÓN TOTAL"]
        AA -- "Mixto (Validados + Rechazados)" --> AC["🟡 Asignar ATENCIÓN PARCIAL"]
        AA -- "100% Rechazados" --> AD["🔴 Asignar ATENCIÓN RECHAZADA"]
    end

    subgraph G5 ["5. Modal Acción 2: Actualización de VR ROBOT"]
        I --> AE["⌨️ Gestor Ingresa Nuevo Código VR ROBOT"]
        AE --> AF{"¿Formato Válido? (Exactamente 7 Dígitos Numéricos)"}
        AF -- "No" --> AG["🔴 Alerta: Formato inválido, debe ingresar 7 dígitos numéricos"]
        AF -- "Sí" --> AH["❓ Modal: ¿Está seguro de actualizar el VR de robot? (SI / NO)"]
        AH -- "NO" --> I
        AH -- "SI" --> AI["💾 Persistir VR ROBOT en BD y Actualizar Columna en Grilla"]
        AI --> AJ["✅ Notificación de Éxito TO BE"]
    end

    AB --> AK["🔄 Refrescar Grilla Principal"]
    AC --> AK
    AD --> AK
    AJ --> AK
    AK --> AL(["🔴 Fin del Flujo Operativo"])
    C --> AL
```

### 7.2 Diagrama de Secuencia E2E (`sequenceDiagram`)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP / Soporte
    participant UI as Consola Web (getBandejaSolicitudVr)
    participant Ctrl as API Gateway / Controlador VR
    participant Svc as Servicio Gestión VR (Spring Boot)
    participant DB as Amazon Aurora PostgreSQL
    participant Bot as Robot RPA / Cola SAP

    Note over Gestor,UI: 1. Acceso y Filtrado de Solicitudes
    Gestor->>UI: Navega a getBandejaSolicitudVr
    UI->>Ctrl: GET /api/v1/fija/gestion-vr/bandeja-solicitudes (filtros)
    Ctrl->>Svc: consultarSolicitudesVr(filtros)
    Svc->>DB: SELECT * FROM vr_solicitud WHERE fase = 2026 ...
    DB-->>Svc: Dataset de solicitudes (21 columnas)
    Svc-->>Ctrl: DTO consolidado con estados RPA y tiempos
    Ctrl-->>UI: 200 OK con registros de bandeja
    UI->>Gestor: Renderiza grilla con 21 columnas y paginador

    Note over Gestor,UI: 2. Apertura de Modal Acción 1 (Atención Materiales)
    Gestor->>UI: Clic en botón superior de fila (Acción 1)
    UI->>Ctrl: GET /api/v1/fija/gestion-vr/solicitudes/{codigo}/materiales
    Ctrl->>Svc: obtenerDetalleMaterialesSolicitud(codigo)
    Svc->>DB: SELECT * FROM vr_solicitud_detalle WHERE id_solicitud = ?
    DB-->>Svc: Lista de materiales con tipo de solicitud
    Svc-->>Ctrl: DTO materiales (marca CHECK RPA si MODIFICAR)
    Ctrl-->>UI: 200 OK con partidas del modal
    UI->>Gestor: Despliega modal Itemplan: [CODIGO] (10 columnas)

    alt Caso A: Asignación a Robot RPA (Automático en Modificar / Manual en Adicionar-Devolver)
        Gestor->>UI: Confirma CHECK RPA activo y pulsa Aceptar
        UI->>Gestor: Muestra modal confirmación: ¿Está seguro? Se enviará al robot
        Gestor->>UI: Clic en botón Aceptar
        UI->>Ctrl: POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/asignar-rpa
        Ctrl->>Svc: derivarSolicitudRobot(codigo, items)
        Svc->>DB: UPDATE vr_solicitud_detalle SET check_rpa = true, estado_rpa = 'RPA 100%'
        Svc->>Bot: Publicar evento Kafka / Encolar orden en cola RPA
        DB-->>Svc: Persistencia confirmada
        Svc-->>Ctrl: Resultado exitoso
        Ctrl-->>UI: 200 OK
        UI->>Gestor: Muestra mensaje de éxito (material derivado a robot)
    else Caso B: Validación Manual (Exclusivo rol despliegue_soporte)
        alt Usuario NO posee rol despliegue_soporte
            UI-->>Gestor: Checkbox VALIDAR deshabilitado (Lectura)
        else Usuario posee rol despliegue_soporte
            Gestor->>UI: Marca checkbox VALIDAR en partidas conformes y pulsa Aceptar
            UI->>Gestor: Muestra modal confirmación: ¿Está seguro? Ya no podrá modificar
            Gestor->>UI: Clic en botón Aceptar
            UI->>Ctrl: POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/validar-manual
            Ctrl->>Svc: validarPartidasManualmente(codigo, items, usuario)
            Svc->>DB: UPDATE vr_solicitud_detalle SET estado_item = 'VALIDADO', usuario_val = ?
            Svc->>Svc: evaluarCierreTotal(codigo)
            opt Si 100% de ítems dictaminados
                Svc->>DB: UPDATE vr_solicitud SET estado = [ATENCION_TOTAL | PARCIAL]
            end
            DB-->>Svc: Transacción confirmada
            Svc-->>Ctrl: DTO de respuesta con nuevo estado consolidado
            Ctrl-->>UI: 200 OK
            UI->>Gestor: Muestra modal de éxito y refresca grilla
        end
    else Caso C: Rechazo Manual (Cualquier Gestor Autorizado)
        Gestor->>UI: Ingresa sustento mandatorio en columna RECHAZAR y pulsa Aceptar
        UI->>Gestor: Muestra modal confirmación: ¿Está seguro? Ya no podrá modificar
        Gestor->>UI: Clic en botón Aceptar
        UI->>Ctrl: POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/rechazar-manual
        Ctrl->>Svc: rechazarPartidasManualmente(codigo, items, motivo, usuario)
        Svc->>DB: UPDATE vr_solicitud_detalle SET estado_item = 'RECHAZADO', motivo_rechazo = ?
        Svc->>Svc: evaluarCierreTotal(codigo)
        opt Si 100% de ítems dictaminados
            Svc->>DB: UPDATE vr_solicitud SET estado = [ATENCION_RECHAZADA | PARCIAL]
        end
        DB-->>Svc: Transacción confirmada
        Svc-->>Ctrl: 200 OK
        Ctrl-->>UI: Notificación de rechazo procesado
        UI->>Gestor: Muestra mensaje de éxito y refresca grilla
    end

    Note over Gestor,UI: 3. Apertura de Modal Acción 2 (Actualización VR ROBOT)
    Gestor->>UI: Clic en botón inferior de fila (Acción 2)
    UI->>Gestor: Despliega modal Itemplan, PTR, CODIGO con input editable VR ROBOT
    Gestor->>UI: Ingresa nuevo VR (7 dígitos) y pulsa Aceptar
    UI->>UI: Valida expresión regular ^[0-9]{7}$
    UI->>Gestor: Muestra modal: ¿Está seguro de actualizar el VR de robot? (SI / NO)
    Gestor->>UI: Clic en SI
    UI->>Ctrl: PUT /api/v1/fija/gestion-vr/solicitudes/{codigo}/vr-robot
    Ctrl->>Svc: actualizarVrRobot(codigo, nuevoVr)
    Svc->>DB: UPDATE vr_solicitud SET vr_robot = ? WHERE codigo = ?
    DB-->>Svc: Actualización exitosa
    Svc-->>Ctrl: DTO confirmación con nuevo VR
    Ctrl-->>UI: 200 OK
    UI->>UI: Actualiza columna VR ROBOT en fila de la grilla
    UI->>Gestor: Cierra modal y despliega confirmación de éxito
```

---

### 7.3 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de la descomposición nuclear del flujo `FL-FIJ-RT-GETBANDEJASOLICITUDVR` conforme a los estándares IEEE 29148 e INVEST, se formalizan las siguientes **3 Historias de Usuario atómicas**, gestionadas en `04_borradores/` y catalogadas en `matriz_fija.csv`:

| ID Historia | Capacidad Operativa Atómica | Alcance y Responsabilidad Funcional | Tipo de Flujo | Estado |
|:---:|---|---|---|:---:|
| **`HU-FIJ-290`** | **Consulta y Filtrado Multicriterio en Bandeja Solicitud VR** | Acceso para Gestores de Integratel TDP con Permiso DB 128 (`fija:vr:read`), panel de 6 filtros con fase actual `2026` por defecto, grilla de 21 columnas con estado RPA (`RPA 100%` / `CHECK RPA PENDIENTE`), contador de tiempo de atención (`HH:MM:SS`), estados consolidados y dos controles de acción en fila (`btnGestionarMateriales` y `btnEditarVrRobot`). | Frontend / Operativo | `Draft` |
| **`HU-FIJ-291`** | **Modal de Atención de Materiales, Despacho RPA y Validación Exclusiva** | Acción superior de fila (`btnGestionarMateriales`): despliegue de modal de 10 columnas, activación diferenciada de `CHECK RPA` (automático en `MODIFICAR` y manual en `ADICIONAR`/`DEVOLUCION`), **validación manual exclusiva para rol `despliegue_soporte` (`RN-FIJ-VR-001`)**, rechazo manual con sustento obligatorio abierto a todo gestor, y actualización de estado consolidado únicamente al completar el 100% de ítems dictaminados (`RN-FIJ-VR-003`). | Frontend / Transaccional | `Draft` |
| **`HU-FIJ-292`** | **Modal de Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT** | Acción inferior de fila (`btnEditarVrRobot`): despliegue de modal contextual, validación estricta de máscara de exactamente 7 dígitos numéricos (`^[0-9]{7}$` / `RN-FIJ-VR-004`), diálogo de doble confirmación con botones SI/NO, persistencia en base de datos y actualización reactiva en caliente de la columna `VR ROBOT` en grilla sin recargar página. | Frontend / Operativo | `Draft` |

---

## 8. Reglas de Negocio Vinculadas y Catálogo Oficial de Mensajes (SSOT)

### 8.1 Matriz de Reglas de Negocio Oficiales

| Código de Regla | Denominación Oficial | Enunciado Normativo y Lógica de Decisión |
|---|---|---|
| **`RN-GLO-001`** | Auditoría Transaccional Inmutable | Toda operación de marcado RPA, rechazo manual, validación o cambio de VR ROBOT debe asentar un registro inmutable con usuario, timestamp y valores previos/nuevos en la bitácora de auditoría. |
| **`RN-GLO-002`** | Autenticación y Perfil Activo | El acceso al módulo exige sesión activa debidamente autenticada con posesión del Permiso DB `128` (Bandeja Solicitud VR) bajo el agrupador `229`. |
| **`RN-FIJ-023`** | Formato de Vale de Reserva | Todo código de Vale de Reserva (VR y VR ROBOT) debe ser numérico estricto de exactamente 7 dígitos (`^[0-9]{7}$`). |
| **`RN-FIJ-026`** | Segregación de Funciones (SoD) | La Empresa Colaboradora que genera la solicitud en `getSolicitudVR` no tiene acceso a este módulo y queda expresamente prohibida de auto-auditarse o validarse. |
| **`RN-FIJ-027`** | Determinación de Estado Consolidado | El estado consolidado de la solicitud (`TOTAL`, `PARCIAL`, `RECHAZADA`) se determina de forma agregada a partir del dictamen individual de todas las partidas que la componen. |
| **`RN-FIJ-028`** | Trazabilidad Granular por Material | Cada ítem de material de una solicitud cuenta con su propio registro de estado, responsable de validación, fecha y motivo de rechazo si aplica. |
| **`RN-FIJ-035`** | Correlativo Único de Solicitud | Toda solicitud de VR dispone de un código numérico correlativo único anual generado al registrarse, el cual actúa como llave de auditoría inter-módulos. |
| **`RN-FIJ-078`** | Obligatoriedad de Criterio de Filtrado | Para consultar la bandeja de solicitudes VR, es mandatorio aplicar al menos un (1) filtro (`Jefatura`, `EECC`, `Fase`, `Tipo`, `Estado` o `ItemPlan`). Si no se selecciona ningún criterio, el sistema no ejecuta la consulta masiva y no retorna datos (`No data available in table`). |
| **`RN-FIJ-079`** | Restricción Exclusiva de Visibilidad para Edición VR ROBOT | La visualización y acción del botón inferior `btnEditarVrRobot` en la columna ACCIÓN está restringida en el legacy AS-IS a dos (2) usuarios específicos en BD (`JROMERO` y `AROMANI`). En TO-BE se propone gobernar bajo scope RBAC (`fija:vr:robot:update`), sujeto a definición oficial de negocio. |
| **`RN-FIJ-VR-001`** | Segregación de Validación vs. Rechazo Manual | La validación manual en el modal de detalle (`VALIDAR`) es exclusiva para usuarios con el rol `despliegue_soporte`. El rechazo manual está disponible para cualquier gestor autorizado con acceso al módulo. |
| **`RN-FIJ-VR-002`** | Activación Diferenciada de `CHECK RPA` | Los movimientos de tipo `MODIFICAR` se activan automáticamente con `CHECK RPA` (`RPA 100%`). Los movimientos de `ADICIONAR` y `DEVOLUCION` requieren activación manual por el Gestor TDP (`CHECK RPA PENDIENTE`). |
| **`RN-FIJ-VR-003`** | Inmutabilidad de Estado Consolidado AS IS | La solicitud permanece en estado `ATENCIÓN PENDIENTE` mientras existan partidas sin gestionar. El estado consolidado se calcula y actualiza únicamente cuando el 100% de las partidas ha sido resuelto. |
| **`RN-FIJ-VR-004`** | Validación Estricta de `VR ROBOT` | El campo `VR ROBOT` dentro del modal de la Acción 2 no admite valores vacíos, nulos, alfanuméricos ni longitudes distintas de 7 dígitos numéricos. |
| **`RN-FIJ-VR-005`** | Estandarización de Feedback TO BE | Todos los diálogos de éxito deben presentar una estructura unificada que identifique de forma unívoca el código de solicitud, la acción ejecutada y el nuevo estado o valor resultante. |

### 8.2 Catálogo Oficial de Mensajes del Sistema (SSOT)

| Código Mensaje | Canal / Disparador | Tipo de Notificación | Texto Literal AS IS / TO BE | Significado de Negocio |
|---|---|---|---|---|
| **`MSG-FIJ-VR-001`** | Acceso a Bandeja | Error de Bloqueo | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR."* | El usuario carece del Permiso DB 128. |
| **`MSG-FIJ-VR-002`** | Consulta Filtros | Informativo | *"No se encontraron solicitudes de Vale de Reserva coincidentes con los filtros seleccionados."* | Búsqueda sin resultados en base de datos. |
| **`MSG-FIJ-VR-003`** | Modal Acción 1 | Confirmación Advertencia | *"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se confirma que este material podrá enviar el robot."* | Diálogo previo al envío de partidas a la cola del bot RPA. |
| **`MSG-FIJ-VR-004`** | Modal Acción 1 (RPA) | Éxito AS IS | *"se asigno el material: [CODIGO_SOLICITUD]para el robot / correcto"* | Confirmación SweetAlert de asignación de partidas al bot RPA. |
| **`MSG-FIJ-VR-005`** | Modal Acción 1 (RPA) | Éxito TO BE | *"Los materiales de la Solicitud [CODIGO_SOLICITUD] han sido asignados exitosamente al Robot RPA."* | Notificación estandarizada para el modelo objetivo. |
| **`MSG-FIJ-VR-006`** | Modal Acción 1 (Manual) | Confirmación Advertencia | *"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al validar, ya no podrá modificar"* | Diálogo previo a registrar la validación manual. |
| **`MSG-FIJ-VR-007`** | Modal Acción 1 (Manual) | Éxito AS IS | *"ingreso correcto / correcto"* | Confirmación SweetAlert legacy de dictamen manual exitoso. |
| **`MSG-FIJ-VR-008`** | Modal Acción 1 (Manual) | Éxito TO BE | *"La atención manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."* | Notificación estandarizada para atención manual. |
| **`MSG-FIJ-VR-009`** | Modal Acción 1 (Validar) | Validación Negocio | *"La validación manual de partidas requiere contar con el rol exclusivo de despliegue_soporte."* | Usuario sin rol `despliegue_soporte` intenta validar. |
| **`MSG-FIJ-VR-010`** | Modal Acción 1 (Rechazo) | Validación Negocio | *"Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar."* | Gestor intenta rechazar sin justificación textual. |
| **`MSG-FIJ-VR-011`** | Modal Acción 2 (Input) | Validación Formato | *"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."* | Longitud o caracteres no conformes con `^[0-9]{7}$`. |
| **`MSG-FIJ-VR-012`** | Modal Acción 2 (Confirm) | Confirmación Pregunta | *"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."* | Diálogo de doble confirmación con botones SI / NO. |
| **`MSG-FIJ-VR-013`** | Modal Acción 2 (Éxito) | Éxito TO BE | *"El Vale de Reserva del Robot para la Solicitud [CODIGO_SOLICITUD] ha sido actualizado a [VR_ROBOT]."* | Notificación formal de éxito al persistir el nuevo VR. |
| **`MSG-FIJ-VR-014`** | Backend Transaccional | Error de Sistema | *"Error transaccional al actualizar la solicitud en base de datos. Se cancelaron los cambios."* | Falla de consistencia en el microservicio o base de datos. |
| **`MSG-FIJ-VR-015`** | Evaluación Consolidada | Informativo Grilla | *"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."* | Notificación de actualización de estado general en grilla. |

---

## 9. Criterios de Aceptación para Historias de Usuario (INVEST - Formato Gherkin)

### Escenario 1: Filtrado y despliegue multidimensional de solicitudes con cálculo de tiempos
- **Dado que** un Gestor de Integratel con Permiso DB 128 accede a `getBandejaSolicitudVr`,
- **Cuando** selecciona la Fase `2026`, la Jefatura `Arequipa` y pulsa el botón *"CONSULTAR"*,
- **Entonces** el sistema recupera las solicitudes coincidentes y renderiza la grilla con 21 columnas, presentando para cada registro el contador de tiempo de atención en formato `HH:MM:SS` y el estado RPA correspondiente.

### Escenario 2: Asignación automática de `CHECK RPA` para movimientos de Modificación
- **Dado que** una solicitud contiene materiales registrados con tipo de solicitud `MODIFICAR`,
- **Cuando** el Gestor TDP abre el modal de gestión de materiales (botón superior de Acción),
- **Entonces** el sistema marca automáticamente la casilla `CHECK RPA` de esas partidas, y en la grilla principal muestra el estado `RPA 100%`.

### Escenario 3: Marcado manual de `CHECK RPA` para Adición y Devolución
- **Dado que** una solicitud contiene materiales registrados con tipo de solicitud `ADICIONAR` o `DEVOLUCION`,
- **Cuando** el Gestor TDP abre el modal de gestión de materiales,
- **Entonces** las casillas `CHECK RPA` se muestran desmarcadas por defecto con estado `CHECK RPA PENDIENTE`, requiriendo que el gestor las active manualmente para habilitar su despacho al robot RPA.

### Escenario 4: Validación manual exclusiva por usuario con rol `despliegue_soporte`
- **Dado que** un usuario que posee el rol `despliegue_soporte` abre el modal de gestión de materiales,
- **Cuando** marca la casilla `VALIDAR` sobre una partida conforme, pulsa *"Aceptar"* y confirma el diálogo de advertencia,
- **Entonces** el sistema registra la validación favorable de la partida, consigna su identificador como usuario de validación y muestra la confirmación exitosa.

### Escenario 5: Bloqueo de validación manual para usuarios sin rol `despliegue_soporte`
- **Dado que** un Gestor TDP que no posee el rol `despliegue_soporte` abre el modal de gestión de materiales,
- **Cuando** visualiza la grilla del modal,
- **Entonces** la columna `VALIDAR` permanece bloqueada y no operable, impidiendo la aprobación manual indebida.

### Escenario 6: Rechazo manual de partida con sustento obligatorio por cualquier gestor
- **Dado que** cualquier gestor autorizado con acceso al módulo abre el modal de gestión de materiales,
- **Cuando** digita el sustento técnico en el campo `RECHAZAR` de una partida, pulsa *"Aceptar"* y confirma el diálogo de advertencia,
- **Entonces** el sistema registra el rechazo formal de la partida almacenando el motivo de rechazo en la bitácora.

### Escenario 7: Actualización de estado consolidado únicamente al completar el 100% de movimientos
- **Dado que** una solicitud de VR cuenta con 3 partidas de materiales y se encuentra en estado `ATENCIÓN PENDIENTE`,
- **Cuando** el gestor valida o rechaza únicamente 2 de las 3 partidas,
- **Entonces** la solicitud se mantiene invariablemente en estado `ATENCIÓN PENDIENTE`, y recién al dictaminar la tercera partida el sistema calcula el resultado consolidado y actualiza la fila a `ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA`.

### Escenario 8: Actualización de `VR ROBOT` con validación estricta de 7 dígitos numéricos
- **Dado que** un Gestor TDP pulsa el botón inferior de Acción sobre una solicitud,
- **Cuando** ingresa el código `6023037` (7 dígitos numéricos), pulsa *"Aceptar"* y confirma con *"SI"* el modal de advertencia,
- **Entonces** el sistema persiste el nuevo valor en la base de datos, cierra el modal y actualiza en caliente la columna `VR ROBOT` de la grilla principal.

### Escenario 9: Rechazo de actualización de `VR ROBOT` por formato inválido
- **Dado que** un Gestor TDP abre el modal de edición de `VR ROBOT`,
- **Cuando** ingresa un valor con letras (ej. `VR12345`) o una longitud distinta de 7 dígitos (ej. `12345`),
- **Entonces** el sistema bloquea el guardado y despliega el mensaje de error: *"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."*

### Escenario 10: Consulta bloqueada por omisión de filtros de búsqueda (RN-FIJ-078)
- **Dado que** un Gestor TDP accede a `getBandejaSolicitudVr`,
- **Cuando** presiona el botón *"CONSULTAR"* sin haber seleccionado ninguna Jefatura, EECC, Fase, Tipo, Estado ni haber digitado un ItemPlan,
- **Entonces** el sistema bloquea la ejecución de la consulta a base de datos y la grilla se mantiene vacía con el mensaje *"No data available in table"*.

### Escenario 11: Visualización diferenciada de botones en columna ACCIÓN según perfil y autorización (RN-FIJ-079)
- **Dado que** un usuario estándar con Permiso DB 128 consulta la bandeja,
- **Cuando** se renderizan las filas de solicitudes en la grilla principal,
- **Entonces** en la columna ACCIÓN se despliega únicamente el botón superior `btnGestionarMateriales` (icono edición).
- **Pero dado que** el usuario autenticado corresponde a un usuario especial autorizado (`JROMERO` o `AROMANI` en AS-IS / usuario con permiso `fija:vr:robot:update` en TO-BE),
- **Entonces** en la columna ACCIÓN se despliegan simultáneamente los dos botones: `btnGestionarMateriales` (superior) y `btnEditarVrRobot` (inferior).

---

## 10. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|---|:---:|---|---|
| **1.0.0** | 2026-10-15 | Equipo de Arquitectura | Versión inicial preliminar del flujo base para Bandeja de Solicitud VR (`getBandejaSolicitudVr`). |
| **2.0.0** | 2026-11-19 | Equipo de Arquitectura y Especificaciones Funcionales | Reestructuración integral y normalización a estándar oficial TO BE: (1) Incorporación formal del rol Gestor de Integratel (TDP) como responsable principal y del Robot RPA como actor automatizado.; (2) Definición estricta de la segregación de perfiles: exclusividad del rol `despliegue_soporte` para la validación manual (`VALIDAR`) frente al rechazo manual habilitado para todo gestor autorizado.; (3) Especificación del comportamiento diferenciado de `CHECK RPA`: marcado automático para `MODIFICAR` (`RPA 100%`) vs. marcado manual para `ADICIONAR` y `DEVOLUCION` (`CHECK RPA PENDIENTE`).; (4) Formalización de la regla AS IS de cálculo de estado consolidado (`ATENCIÓN PENDIENTE` inmutable hasta completar el 100% de movimientos dictaminados).; (5) Detalle exhaustivo de la grilla principal con sus 21 columnas y del modal de Acción 1 con sus 10 columnas internas.; (6) Detalle del modal de Acción 2 para actualización de `VR ROBOT` con validación estricta de 7 dígitos numéricos (`^[0-9]{7}$`) y doble confirmación.; (7) Inclusión de diagramas de proceso nativos en Mermaid (`flowchart TD` y `sequenceDiagram`), catálogo SSOT de mensajes de control y criterios de aceptación Gherkin (INVEST). |
| **2.1.0** | 2026-11-27 | Equipo de Arquitectura y Especificaciones Funcionales | Incorporación de reglas RN-FIJ-078 y RN-FIJ-079: (1) Obligatoriedad de aplicar al menos un (1) filtro para ejecutar consulta en bandeja evitando sobrecarga en base de datos; (2) Formalización del comportamiento condicional de la columna ACCIÓN (1 botón para usuario general vs 2 botones con `btnEditarVrRobot` restringido en AS-IS nominalmente a `JROMERO` y `AROMANI`, con recomendación TO-BE de scope RBAC); (3) Actualización de flujograma de decisión y criterios BDD. |
