---
id: HU-FIJ-225
title: "Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre"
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
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Signals / Reactive Forms / MatTable)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  object_storage: "AWS S3 (Cartas Oficiales PDF)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-225 — Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-225` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Bandeja de Registro de Itemplan Madre (`/banIMadre`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) [Titular exclusivo] |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_REGISTRO` (ID `285`) |
| **Scope OAuth2** | `fija:registro_itemplan_madre:read` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Consultar y filtrar el catálogo consolidado de expedientes macro de Itemplan Madre del proyecto Obras Públicas, visualizando su grilla oficial de 17 columnas con controles de paginación a 15 filas, búsqueda reactiva, exportación, acceso a las modalidades de alta y descarga directa de cartas oficiales en formato PDF desde la primera columna de la grilla,
* **Para:** Centralizar la auditoría técnica y administrativa de las obras públicas macro, supervisar la asignación de EECCs, elementos PEP, órdenes de compra y obras hijas vinculadas, garantizando una consulta eficiente previa al registro o edición de expedientes.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con perfiles oficiales autorizados. Si el token carece de un rol válido, el sistema emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Toda petición al microservicio debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Seguridad / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `285`. Las Empresas Colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS`, ID `127`) tienen prohibido el acceso a la bandeja `/banIMadre`. La operación es exclusiva de personal TDP/Integratel. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** Toda consulta, filtrado y descarga de cartas oficiales en PDF debe persistir en bitácora inmutable: usuario solicitante, IP de origen, marca de tiempo UTC y expediente consultado. | N/A |
| `RN-FIJ-019` | Integridad Documental | **Integridad y Restricciones de Cartas PDF:** La descarga de cartas oficiales se realiza de forma segura desde el almacenamiento documental S3 para archivos binarios válidos en formato `.pdf`. Si el expediente carece de documento cargado, el sistema interrumpe la descarga y emite la advertencia `MSG-FIJ-663`. | `MSG-FIJ-663` |
| `RN-FIJ-020` | Formato de Datos | **Parámetros Fijos y Nomenclatura Canónica:** En la grilla, la columna `PROYECTO` muestra inmutablemente el valor `OBRAS PUBLICAS`. Los códigos de Itemplan Madre deben cumplir estrictamente la estructura canónica `M-AA-MM-XXX`. | `MSG-FIJ-661` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-661` [Advertencia]: *"El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."*
* `MSG-FIJ-662` [Informativo]: *"No se encontraron expedientes de Itemplan Madre para el código consultado."*
* `MSG-FIJ-663` [Advertencia]: *"SIN PDF PARA DESCARGAR"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:registro_itemplan_madre:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:read')")`
* **Claims ABAC Evaluados:** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`, `custom:jefatura` (filtro zonal para perfiles 130 y 145).

### 3.2 Contratos REST OpenAPI 3.0

#### A. Consulta Paginada de Expedientes Madre
```http
GET /api/v1/obras-publicas/itemplan-madre?itemplanMadre={codigo}&page={page}&size={size}&sort={sort}
Authorization: Bearer <JWT>
Accept: application/json
```

##### Query Parameters:
* `itemplanMadre` *(String, opcional)*: Código canónico de búsqueda (ej: `M-26-10-016`). Valida patrón `^M-[0-9]{2}-[0-9]{2}-[0-9]{3}$`.
* `page` *(Integer, opcional, default: 0)*: Índice de página.
* `size` *(Integer, opcional, default: 15)*: Cantidad de registros por página (15 por defecto).
* `sort` *(String, opcional, default: "fechaRecepcion,desc")*: Criterio de ordenamiento.

##### Códigos de Respuesta HTTP:
* `200 OK`: Retorna `PagedModel<ItemplanMadreDTO>`.
* `400 Bad Request`: Parámetro con formato inválido (`MSG-FIJ-661`).
* `401 Unauthorized`: Token ausente o expirado (`MSG-FIJ-691`).
* `403 Forbidden`: Perfil no autorizado o contrata excluida (`MSG-FIJ-692`).
* `500 Internal Server Error`: Error de base de datos Aurora PostgreSQL.

##### Payload de Respuesta (`200 OK`):
```json
{
  "content": [
    {
      "itemplanMadre": "M-26-10-016",
      "cui": "2498120",
      "cantidadHijos": 4,
      "nombrePlan": "REUBICACION DE REDES AV JAVIER PRADO",
      "pep": "P/26/1001/01",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDADES",
      "prioridad": "SI",
      "monto": 450000.00,
      "solicitud": "SOL-2026-0045",
      "ordenCompra": "4500891234",
      "eecc": "DOMINION PERU S.A.C.",
      "encargado": "CARLOS ALVARADO",
      "numeroCarta": "OF-2026-MML-091",
      "fechaRecepcion": "2026-02-15",
      "estado": "Registrado",
      "tienePdf": true,
      "nombreArchivoPdf": "Carta_M-26-10-016.pdf"
    }
  ],
  "page": {
    "size": 15,
    "totalElements": 1,
    "totalPages": 1,
    "number": 0
  }
}
```

#### B. Generación de URL Pre-firmada para Descarga de Carta PDF
```http
GET /api/v1/obras-publicas/itemplan-madre/{itemplanMadre}/carta-pdf
Authorization: Bearer <JWT>
Accept: application/json
```

##### Códigos de Respuesta HTTP:
* `200 OK`: Retorna URL pre-firmada S3 con expiración de 5 minutos.
* `404 Not Found`: No existe carta PDF adjunta (`MSG-FIJ-663`).

##### Payload de Respuesta (`200 OK`):
```json
{
  "itemplanMadre": "M-26-10-016",
  "downloadUrl": "https://s3.amazonaws.com/bucket-obras-publicas/cartas/Carta_M-26-10-016.pdf?X-Amz-Signature=...",
  "expiresInSeconds": 300,
  "fileName": "Carta_M-26-10-016.pdf"
}
```

### 3.3 Modelo Relacional Optimizado (PostgreSQL Aurora)

```sql
SELECT 
    m.itemplan_madre,
    m.cui,
    COUNT(h.itemplan) AS cantidad_hijos,
    m.nombre_madre AS nombre_plan,
    m.pep,
    'OBRAS PUBLICAS' AS proyecto,
    sp.nombre_subproyecto AS subproyecto,
    m.prioridad,
    m.monto,
    m.solicitud_oc AS solicitud,
    m.orden_compra,
    e.nombre_eecc AS eecc,
    u.nombre_completo AS encargado,
    m.numero_carta,
    m.fecha_recepcion,
    m.estado,
    CASE WHEN m.ruta_carta_pdf IS NOT NULL AND m.ruta_carta_pdf <> '' THEN TRUE ELSE FALSE END AS tiene_pdf,
    m.nombre_archivo_pdf
FROM itemplan_madre m
INNER JOIN subproyecto sp ON sp.id = m.subproyecto_id
LEFT JOIN eecc e ON e.id = m.eecc_id
LEFT JOIN usuario u ON u.id = m.usuario_responsable_id
LEFT JOIN planobra h ON h.id_madre = m.id AND h.estado <> 'CANCELADO'
WHERE (:itemplanMadre IS NULL OR m.itemplan_madre = :itemplanMadre)
GROUP BY m.id, m.itemplan_madre, m.cui, m.nombre_madre, m.pep, sp.nombre_subproyecto,
         m.prioridad, m.monto, m.solicitud_oc, m.orden_compra, e.nombre_eecc,
         u.nombre_completo, m.numero_carta, m.fecha_recepcion, m.estado,
         m.ruta_carta_pdf, m.nombre_archivo_pdf
ORDER BY m.fecha_recepcion DESC
LIMIT :size OFFSET :offset;
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-225 @smoke @happy_path
Escenario: Carga inicial exitosa de la bandeja principal con grilla de 17 columnas
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 285 y scope "fija:registro_itemplan_madre:read"
  Cuando navega a la ruta de la bandeja "/banIMadre"
  Entonces el sistema consulta al microservicio backend y renderiza la grilla de datos
  Y despliega las 17 columnas oficiales: Acciones, ITEMPLAN MADRE, CUI, ITEMPLAN HIJOS, NOMBRE PLAN, PEP, PROYECTO, SUB PROYECTO, PRIORIDAD, MONTO, SOLICITUD, ORDEN DE COMPRA, EECC, ENCARGADO, NÚMERO DE CARTA, FECHA DE RECEPCIÓN y ESTADO
  Y la columna PROYECTO muestra el valor fijo "OBRAS PUBLICAS"
  Y el paginador se inicializa con el valor predeterminado de 15 filas por página
  Y se visualizan los botones de alta "Nuevo ItemPlan Madre" y "Nuevo ItemPlan Madre (Sin Rest. Zona)"

@HU-FIJ-225 @happy_path @filter
Escenario: Filtrado exitoso por código canónico de Itemplan Madre
  Dado que el Gestor de Integratel se encuentra en la bandeja "/banIMadre"
  Cuando ingresa el código canónico "M-26-10-016" en el campo "txtItemplanMadre" y presiona "btnConsultar"
  Entonces el sistema ejecuta la consulta filtrada en base de datos
  Y renderiza únicamente el registro correspondiente al expediente "M-26-10-016"
  Y muestra la cantidad exacta de obras hijas vinculadas en el badge correspondiente

@HU-FIJ-225 @happy_path @download_pdf
Escenario: Descarga exitosa de carta oficial en PDF desde la grilla
  Dado que un expediente de la grilla cuenta con una carta PDF cargada previamente
  Cuando el Gestor presiona el ícono "icnDescargarPdf" en la columna Acciones
  Entonces el sistema solicita la descarga segura del documento almacenado en S3
  Y el navegador descarga el archivo oficial con la denominación "Carta_M-26-10-016.pdf"

@HU-FIJ-225 @negative @no_pdf
Escenario: Advertencia al intentar descargar carta de expediente sin PDF adjunto
  Dado que un expediente de la grilla no cuenta con archivo PDF de carta asociado
  Cuando el Gestor presiona el ícono "icnDescargarPdf" de dicha fila
  Entonces el sistema interrumpe la solicitud de descarga
  Y despliega la notificación de advertencia oficial "MSG-FIJ-663": "SIN PDF PARA DESCARGAR"

@HU-FIJ-225 @negative @validation
Escenario: Validación de sintaxis en el código de Itemplan Madre
  Dado que el Gestor ingresa un valor con formato no canónico como "ITEM-999" en "txtItemplanMadre"
  Cuando presiona el botón "btnConsultar" o pulsa Enter
  Entonces el sistema bloquea la ejecución de la consulta al servidor
  Y despliega la notificación de advertencia "MSG-FIJ-661": "El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."

@HU-FIJ-225 @negative @not_found
Escenario: Búsqueda sin registros coincidentes en base de datos
  Dado que el Gestor consulta un código de Itemplan Madre canónico válido "M-26-12-999" que no existe en el sistema
  Cuando presiona el botón "btnConsultar"
  Entonces el microservicio retorna una respuesta vacía
  Y la grilla muestra el mensaje informativo "MSG-FIJ-662": "No se encontraron expedientes de Itemplan Madre para el código consultado."

@HU-FIJ-225 @security @forbidden
Escenario: Bloqueo de acceso por exclusión de perfil de Contratista (EECC)
  Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a la ruta "/banIMadre"
  Cuando el sistema evalúa los permisos de acceso del usuario
  Entonces deniega el acceso aplicando la política de Segregación de Funciones (SoD) y RN-FIJ-001
  Y retorna el error HTTP 403 Forbidden impidiendo la visualización de la bandeja
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta de consulta paginada menor a 350 ms en percentil 95 ($p95$) sobre volúmenes de hasta 100,000 registros en Aurora PostgreSQL.
* **Seguridad Documental:** Generación de URLs pre-firmadas temporales de Amazon S3 con TTL estricto de 300 segundos, evitando la exposición pública de buckets documentales.
* **Disponibilidad:** 99.9% de uptime para el microservicio `ms-obras-publicas-fija` bajo despliegue Multi-AZ en Amazon EKS.
* **UX y Accesibilidad:** Grilla totalmente reactiva con ordenamiento, filtrado en cliente sin parpadeo y compatibilidad en resoluciones desde 1366x768 píxeles.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de exclusión SoD (`RN-FIJ-001`), descarga documental (`RN-FIJ-019`) y nomenclatura canónica (`RN-FIJ-020`) formalizadas en el glosario SSOT.
- [x] Contrato REST OpenAPI 3.0 documentado con paginación estándar Spring HATEOAS / PagedModel.
- [x] 7 Escenarios BDD Gherkin homologados con QA.
- [x] Cero dependencias bloqueantes de historias previas (`prerequisites: []`).

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias en Spring Boot 3 y Angular 18+ con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 7 escenarios BDD en verde.
- [ ] Análisis de seguridad y calidad SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Verificación de descarga segura de cartas PDF mediante integración con Amazon S3.
- [ ] Aprobación funcional en ambiente de Staging por el Gestor TDP titular.
