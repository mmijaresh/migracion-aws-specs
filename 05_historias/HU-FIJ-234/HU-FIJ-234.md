---
id: HU-FIJ-234
title: "Consulta Multicriterio y Grilla Principal de ItemPlan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Angular Signals / DataTable)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-234 — Consulta Multicriterio y Grilla Principal de ItemPlan Madre

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizado con perfil operativo en Fija (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE` o `TERRITORIO_INGENIERIA_CONTRATAS`).
* **Quiero:** Acceder a la consola de consulta `/getConsultaItemMadre` para buscar obras macro mediante el ingreso de un código individual o una lista separada por comas de hasta un máximo estricto de 15 códigos de ItemPlan Madre (`M-AA-MM-XXX`), visualizando los resultados en una grilla reactiva de 18 columnas oficiales paginada a 15 filas, con controles utilitarios de filtrado interno, exportación e impresión, y una columna de acciones dinámicas cuyos botones operativos se adaptan de forma estricta según el estado de la obra y el perfil RBAC del usuario.
* **Para:** Auditar de manera ágil, centralizada y 360° el estado de tramitación, imputación presupuestal (PEP), órdenes de compra y ciclo constructivo de los proyectos macro de Obras Públicas, garantizando el aislamiento SoD entre personal TDP y contratistas externas.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANIMADRECON` ([consulta_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md)), Capacidad 1: Consulta Multicriterio y Grilla de ItemPlan Madre.
* **Dentro del Alcance:**
  * Carga inicial de la bandeja `/getConsultaItemMadre` con grilla vacía (*"Showing 0 to 0 of 0 entries"*).
  * Captura y validación del parámetro de búsqueda rápida `txtItemplanMadre` (individual o masivo hasta 15 códigos separados por coma).
  * Validación preventiva de límite en cliente y backend (`RN-FIJ-016`, emitiendo `MSG-FIJ-697`).
  * Consulta paginada y optimizada contra PostgreSQL Aurora Serverless v2.
  * Renderizado de la grilla DataTable de 18 columnas oficiales paginada por defecto a 15 registros.
  * Filtrado reactivo en caliente sobre la grilla en el cliente mediante `txtBuscarRegistros`.
  * Barra de acciones dinámicas (`icnAccionesFila`) adaptada por estado (`Registrado`, `CANCELADO` con solo 4 botones, `Diseño`, `TERMINADO`, `En Certificación` y `CERTIFICADO`).
  * Segregación SoD estricta para EECC: filtrado automático por contrata (`custom:eecc_id`) y ocultamiento de botones de cancelación y gestión de obra pública (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * Modales de auditoría de hijos y cancelación controlada (delegado formalmente a `HU-FIJ-235`).
  * Sub-Módulo de Gestión de Obra Pública `/getGestionObraPublica` (delegado formalmente a `HU-FIJ-236`).
  * Registro y alta de nuevos ItemPlan Madre (cubierto en `HU-FIJ-226`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Todo acceso a la consola `/getConsultaItemMadre` requiere un token JWT válido con scope `fija:consulta_itemplan_madre:read` (Permiso DB Base 292). Tokens inválidos o expirados retornan `HTTP 401 Unauthorized` o `HTTP 403 Forbidden`. | Seguridad | `MSG-FIJ-691` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda búsqueda ejecutada, exportación a Excel e impresión genera un registro inmutable en bitácora de auditoría con `user_id`, marca temporal `UTC-5`, IP de origen y parámetros consultados. | Auditoría | — |
| `RN-FIJ-001` | Control de Acceso RBAC y Segregación SoD | Si el usuario posee el perfil `TERRITORIO_INGENIERIA_CONTRATAS` (ID 127), el sistema inyecta forzosamente el filtro `itemplan_madre.id_empresa_colab == custom:eecc_id` y oculta/bloquea en el frontend los botones de cancelación y gestión de obra pública. | Gobernanza / SoD | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Los registros de la grilla reflejan el estado actualizado preservando la consistencia referencial con las bitácoras `Log OP`, `Log Firmas` y `Log OC`. | Trazabilidad | — |
| `RN-FIJ-015` | Validación Atómica de Itemplan Hijos en Grilla | La columna `ITEMPLAN HIJOS` y el monto total de la obra consolidan la sumatoria de las obras hijas asociadas en base de datos. | Integridad Financiera | — |
| `RN-FIJ-016` | Límite de Parámetros Masivos en Consulta | El filtro `txtItemplanMadre` admite un máximo estricto de **hasta 15 códigos de ItemPlan Madre** (`M-AA-MM-XXX`) separados por comas. Si se ingresan 16 o más códigos, el sistema bloquea la petición y emite advertencia oficial. | Rendimiento / Control Carga | `MSG-FIJ-697` |

### Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-697`: *"Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."*

---

## 3. Especificación Técnica

### 3.1 Seguridad, Roles y Scopes JWT
* **Scope OAuth2:** `fija:consulta_itemplan_madre:read` (asociado a Permiso DB Legacy `292`).
* **Perfiles Autorizados:**
  * TDP: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID 130), `TERRITORIO_INGENIERIA_GESTOR` (ID 145), `TERRITORIO_INGENIERIA_SOPORTE` (ID 126), `TERRITORIO_PEX_HFC_OPERACIONES` (ID 151), `DESPLIEGUE_SOPORTE` (ID 106), `TI_SOPORTE` (ID 149).
  * EECC: `TERRITORIO_INGENIERIA_CONTRATAS` (ID 127) con restricción por claim `custom:eecc_id`.

### 3.2 Contrato de Servicio OpenAPI (Spring Boot 3 / Java 21)
* **Endpoint:** `POST /api/v1/obras-publicas/consulta-madre`
* **Cabeceras:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`.
* **Payload Request:**
```json
{
  "codigos": ["M-26-08-067", "M-26-07-081", "M-26-10-053"],
  "page": 0,
  "size": 15,
  "sortBy": "itemplanMadre",
  "sortDirection": "ASC"
}
```
* **Payload Response (HTTP 200 OK):**
```json
{
  "content": [
    {
      "itemplanMadre": "M-26-08-067",
      "cui": "2498112",
      "itemplanHijosCount": 4,
      "ordenCompra": "4500128912",
      "estadoOc": "ATENDIDA",
      "nombre": "REUBICACION REDES AV JAVIER PRADO",
      "pep": "P-26-00123-01",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDAD DE SAN ISIDRO",
      "prioridad": true,
      "monto": 145800.50,
      "solicitudOc": "SOL-2026-00451",
      "eecc": "COBRA PERU S.A.",
      "encargado": "JUAN PEREZ",
      "numeroCarta": "OF-2026-0451-MSI",
      "fechaRecepcion": "2026-03-15",
      "estado": "TERMINADO",
      "accionesPermitidas": [
        "DESCARGAR_CARTA",
        "REPORTE_DISENOS_EXCEL",
        "VER_HIJOS",
        "VER_LOG_OC",
        "VER_LOG_MOVIMIENTOS",
        "REPORTES_ITEMPLAN_HIJO",
        "DESCARGAR_MONTOS"
      ]
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 1,
  "totalPages": 1,
  "first": true,
  "last": true
}
```

### 3.3 Modelo de Base de Datos (PostgreSQL Aurora)
* **Tablas Consultadas:** `itemplan_madre`, `solicitud_orden_compra_madre`, `planobra`, `empresa_colaboradora`, `subproyecto`, `usuario`.
* **Índices de Optimización:**
  * `CREATE INDEX idx_itemplan_madre_codigo ON itemplan_madre(itemplan_madre);`
  * `CREATE INDEX idx_itemplan_madre_eecc ON itemplan_madre(id_empresa_colab);`
  * `CREATE INDEX idx_itemplan_madre_estado ON itemplan_madre(estado);`

---

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
@HU-FIJ-234 @smoke @happy_path
Escenario: Consulta exitosa de hasta 15 códigos de ItemPlan Madre en bandeja principal
  Dado que el usuario con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y scope "fija:consulta_itemplan_madre:read" está autenticado
  Y accede a la ruta "/getConsultaItemMadre" visualizando la grilla inicialmente vacía con "Showing 0 to 0 of 0 entries"
  Cuando ingresa en "txtItemplanMadre" los códigos "M-26-08-067, M-26-07-081, M-26-10-053" y pulsa el botón "btnConsultar"
  Entonces el sistema valida que no exceda el límite de 15 códigos
  Y consulta al backend retornando los registros correspondientes
  Y renderiza la tabla "tblItemplanMadreConsulta" con 18 columnas oficiales paginada por defecto a 15 filas
  Y muestra en la columna de acción los botones operativos correspondientes al estado de cada obra

@HU-FIJ-234 @negative @validation
Escenario: Bloqueo de consulta por exceder el límite de 15 códigos de ItemPlan Madre
  Dado que el usuario ingresa 16 o más códigos separados por coma en el campo "txtItemplanMadre"
  Cuando presiona la tecla Enter o hace clic en el botón "btnConsultar"
  Entonces el sistema bloquea el envío de la petición HTTP hacia el servidor
  Y resalta el campo "txtItemplanMadre" con indicación de error
  Y despliega la alerta oficial "MSG-FIJ-697": "Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."

@HU-FIJ-234 @security @sod
Escenario: Restricción de visualización y acciones para Empresa Colaboradora (EECC)
  Dado que el usuario autenticado posee el perfil "TERRITORIO_INGENIERIA_CONTRATAS"
  Cuando consulta la lista de ItemPlan Madre en la bandeja
  Entonces el sistema aplica automáticamente el filtro territorial "custom:eecc_id" retornando únicamente sus obras asignadas
  Y oculta de forma mandatoria los botones de cancelar obra e ingreso a gestión de obra pública en la columna de acciones

@HU-FIJ-234 @business_rule @state_matrix
Escenario: Restricción estricta de acciones dinámicas en estado CANCELADO
  Dado que el resultado de la consulta incluye un ItemPlan Madre en estado "CANCELADO"
  Cuando se renderiza la fila correspondiente en la grilla principal
  Entonces el sistema restringe la columna "ACCIÓN" a mostrar ÚNICAMENTE 4 botones:
    | Botón de Acción |
    | Descargar Carta |
    | Ver Log OC |
    | Ver Log de Movimientos |
    | Ver ItemPlan Hijos |
  Y bloquea u oculta cualquier otra acción operativa sobre la fila
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Rendimiento:** Tiempo de respuesta del endpoint de búsqueda inferior a 500 ms para búsquedas de hasta 15 códigos, aprovechando los índices en `itemplan_madre`.
* **Carga Inicial:** Carga ultraligera de la página inicial en menos de 300 ms sin ejecutar consultas a base de datos (grilla vacía *zero-query initialization*).
* **Usabilidad:** Filtrado reactivo en cliente sobre la grilla instantáneo (< 50 ms) mediante Angular Signals.
* **Seguridad:** Cumplimiento de SoD estricto según perfil JWT; prevención de inyecciones SQL en listas de códigos mediante parámetros tipados (`IN (:codigos)`).

### 5.2 Definition of Ready (DoR)
- [x] Flujo de negocio homologado en `02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md`.
- [x] Reglas de negocio identificadas y catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`).
- [x] Contrato REST OpenAPI y DTOs definidos sin endpoints legacy `php`.
- [x] Criterios BDD Gherkin estructurados en escenarios positivos, negativos y de segregación.

### 5.3 Definition of Done (DoD)
- [ ] Componentes Angular 18+ implementados con Reactive Forms y directiva `*hasPermission`.
- [ ] Grilla de 18 columnas con paginación a 15 filas y buscador interno implementada.
- [ ] Endpoint Spring Boot 3 probado con cobertura de pruebas unitarias $\ge 85\%$.
- [ ] Verificación de aislamiento SoD para EECC ejecutada en pruebas automatizadas.
- [ ] Aprobación de QA y Product Owner en entorno Staging.
