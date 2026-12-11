---
id: HU-FIJ-226
title: "Registro y Alta de Itemplan Madre con y sin Restricción de Zona"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-225
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-016
  - RN-FIJ-017
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Google Maps JS SDK)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  object_storage: "AWS S3 (Cartas Oficiales PDF)"
  event_broker: "Apache Kafka (AWS MSK)"
  external_services: "Google Maps Platform (Geocoding API)"
last_updated: 2026-10-20
---

# HU-FIJ-226 — Registro y Alta de Itemplan Madre con y sin Restricción de Zona

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-226` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Formularios de Alta (`/getItemplanMadre` y `/getItemplanMadre?zona=true`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) [Titular exclusivo] |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_REGISTRO` (ID `285`) |
| **Scopes OAuth2** | `fija:registro_itemplan_madre:write`, `fija:registro_itemplan_madre:unrestricted_zone` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Registrar y dar de alta un nuevo expediente de Itemplan Madre correspondiente al proyecto Obras Públicas, obligando a la georreferenciación cartográfica en Google Maps sin tipeo manual de coordenadas, adjuntando la carta oficial en formato PDF de hasta 40 MB, resolviendo la asignación de Empresa Colaboradora de forma automática por central (MDF) o mediante selección manual libre según la modalidad de acceso, y recibiendo la confirmación mediante un pop-up modal interactivo con check verde que despliega el código generado (`M-AA-MM-XXX`),
* **Para:** Viabilizar la apertura administrativa y presupuestal de macroproyectos de infraestructura pública, garantizar la precisión geográfica de las obras, resguardar la documentación digital oficial y habilitar la posterior vinculación de tramos de obra física hijas.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles oficiales autorizados. De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** La petición `POST` multipart debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `285`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido el acceso a los formularios de alta de Itemplan Madre. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** Toda creación de Itemplan Madre persiste inmutablemente: usuario creador, marca de tiempo oficial UTC, coordenadas, EECC y hash documental de la carta en `itemplan_madre_log`. | N/A |
| `RN-FIJ-016` | Bloqueante / Cartografía | **Georreferenciación Cartográfica Obligatoria sin Tipeo Manual:** En el formulario de alta, el sistema prohíbe el tipeo manual de coordenadas. El usuario debe hacer clic directamente sobre el mapa de Google Maps, derivando automáticamente coordenadas X/Y y ubigeo. Si se omite, emite `MSG-FIJ-668`. | `MSG-FIJ-668` |
| `RN-FIJ-017` | Lógica Dinámica | **Régimen de Asignación de EECC por Parámetro de Zona:**<br>1. *Ruta estándar (`/getItemplanMadre`):* La EECC queda bloqueada y se autocompleta según la central técnica (MDF) de cobertura.<br>2. *Ruta sin restricción (`/getItemplanMadre?zona=true`):* El campo EECC se habilita como menú desplegable para selección manual libre por el Gestor TDP. | N/A |
| `RN-FIJ-019` | Integridad Documental | **Integridad y Restricciones de Cartas PDF:** La carga de la carta en PDF es obligatoria (`MSG-FIJ-669`). El archivo debe ser un binario `.pdf` válido con un tamaño máximo de **40 MB** (`MSG-FIJ-664`), almacenado en S3. | `MSG-FIJ-664`, `MSG-FIJ-669` |
| `RN-FIJ-020` | Integridad de Datos | **Parámetros Fijos y Nomenclatura Canónica:** El campo `PROYECTO` está fijado e inmutable en `OBRAS PUBLICAS` y la `FASE` se bloquea en el año fiscal en curso (`2026`). El código generado responde estrictamente a la estructura canónica `M-AA-MM-XXX`. | `MSG-FIJ-667` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-664` [Bloqueante]: *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."*
* `MSG-FIJ-665` [Bloqueante]: *"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."*
* `MSG-FIJ-667` [Éxito]: *"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"*
* `MSG-FIJ-668` [Bloqueante]: *"Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."*
* `MSG-FIJ-669` [Bloqueante]: *"La carga de la Carta Oficial en formato PDF es obligatoria para dar de alta el Itemplan Madre."*
* `MSG-FIJ-670` [Bloqueante]: *"El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope para Alta Estándar:** `fija:registro_itemplan_madre:write`
* **Scope para Alta Sin Restricción de Zona:** `fija:registro_itemplan_madre:unrestricted_zone`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:write')")`
* **Evaluación Condicional en Servicio:** Si el flag `sinRestriccionZona == true`, se valida que el usuario posea el scope `fija:registro_itemplan_madre:unrestricted_zone` o pertenezca a los roles `132`, `106` o `149`.

### 3.2 Contrato REST OpenAPI 3.0

```http
POST /api/v1/obras-publicas/itemplan-madre
Authorization: Bearer <JWT>
Content-Type: multipart/form-data
Accept: application/json
```

#### Form-Data Parts:
* `datos` *(application/json, obligatorio)*: Objeto JSON `CrearItemplanMadreRequestDTO`.
* `cartaPdf` *(application/pdf, obligatorio)*: Archivo binario de carta oficial (máx. 40 MB).

#### Request DTO (Java 21 Record):
```java
public record CrearItemplanMadreRequestDTO(
    @NotNull(message = "MSG-FIJ-670") Long subproyectoId,
    @NotBlank(message = "MSG-FIJ-670") String nombreObra,
    @NotNull(message = "MSG-FIJ-670") @Positive BigDecimal monto,
    @NotNull PrioridadEnum prioridad,
    @NotBlank(message = "MSG-FIJ-665") String cui,
    @NotBlank String nombreCliente,
    @NotBlank String numeroCarta,
    @NotNull LocalDate fechaRecepcion,
    @NotNull(message = "MSG-FIJ-668") Double coordX,
    @NotNull(message = "MSG-FIJ-668") Double coordY,
    @NotBlank String departamento,
    @NotBlank String provincia,
    @NotBlank String distrito,
    Long eeccId,
    boolean sinRestriccionZona
) {}
```

#### Códigos de Respuesta HTTP:
* `201 Created`: Retorna `ItemplanMadreCreadoResponseDTO` con código generado `M-AA-MM-XXX`.
* `400 Bad Request`: Validaciones de negocio fallidas (`MSG-FIJ-664`, `MSG-FIJ-665`, `MSG-FIJ-668`, `MSG-FIJ-669`, `MSG-FIJ-670`).
* `401 Unauthorized`: Token ausente o expirado (`MSG-FIJ-691`).
* `403 Forbidden`: Sin privilegios o rol contrata excluido (`MSG-FIJ-692`).
* `422 Unprocessable Entity`: Coordenadas fuera de cobertura geográfica nacional.
* `500 Internal Server Error`: Fallo transaccional en Aurora PostgreSQL o carga a S3.

#### Response Payload (`201 Created`):
```json
{
  "itemplanMadre": "M-26-10-016",
  "codigoMensaje": "MSG-FIJ-667",
  "mensaje": "Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016",
  "nombreArchivoPdf": "Carta_M-26-10-016.pdf",
  "eeccAsignada": "TECHTRONIC",
  "estado": "Registrado",
  "timestamp": "2026-10-19T17:55:00Z"
}
```

### 3.3 Evento de Dominio Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.itemplan-madre-creado.v1`
* **Partition Key:** `itemplanMadre`
* **Payload Evento:**
```json
{
  "eventId": "c71a39d2-938b-4b11-a8cf-89104ef91b72",
  "eventType": "ITEMPLAN_MADRE_CREADO",
  "timestamp": "2026-10-19T17:55:00Z",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "subproyectoId": 25,
    "nombrePlan": "MEJORAMIENTO AV BRASIL",
    "monto": 150000.00,
    "cui": "2541890",
    "eeccId": 18,
    "coordenadas": { "x": -77.0428, "y": -12.0833 },
    "gestorUsuario": "C99812",
    "sinRestriccionZona": false
  }
}
```

### 3.4 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Estructura de la tabla itemplan_madre
CREATE TABLE IF NOT EXISTS itemplan_madre (
    id BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL UNIQUE,
    proyecto VARCHAR(50) DEFAULT 'OBRAS PUBLICAS' NOT NULL,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyecto(id),
    fase INT DEFAULT 2026 NOT NULL,
    nombre_madre VARCHAR(255) NOT NULL,
    monto NUMERIC(15,2) NOT NULL,
    prioridad VARCHAR(2) DEFAULT 'NO' NOT NULL CHECK (prioridad IN ('SI', 'NO')),
    cui VARCHAR(50) NOT NULL,
    nombre_cliente VARCHAR(255) NOT NULL,
    numero_carta VARCHAR(100) NOT NULL,
    fecha_recepcion DATE NOT NULL,
    coord_x NUMERIC(12,8) NOT NULL,
    coord_y NUMERIC(12,8) NOT NULL,
    departamento VARCHAR(100) NOT NULL,
    provincia VARCHAR(100) NOT NULL,
    distrito VARCHAR(100) NOT NULL,
    mdf_id BIGINT REFERENCES central(id),
    eecc_id BIGINT NOT NULL REFERENCES eecc(id),
    sin_restriccion_zona BOOLEAN DEFAULT FALSE NOT NULL,
    ruta_carta_pdf VARCHAR(500) NOT NULL,
    nombre_archivo_pdf VARCHAR(255) NOT NULL,
    estado VARCHAR(50) DEFAULT 'Registrado' NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
);

CREATE INDEX idx_itemplan_madre_num ON itemplan_madre (itemplan_madre);
CREATE INDEX idx_itemplan_madre_subp ON itemplan_madre (subproyecto_id);
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-226 @smoke @happy_path
Escenario: Alta exitosa de Itemplan Madre estándar con georreferenciación y autocompletado de EECC por MDF
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" accede a la ruta estándar "/getItemplanMadre"
  Y el formulario presenta los campos "txtProyecto" en "OBRAS PUBLICAS" y "txtFase" en "2026" bloqueados
  Cuando selecciona el subproyecto "MUNICIPALIDADES", ingresa el nombre "MEJORAMIENTO AV BRASIL", monto "150000.00", prioridad "SI", CUI "2541890", cliente "MUNICIPALIDAD DE LIMA" y número de carta "OF-2026-001"
  Y adjunta un archivo PDF válido de 12 MB en "fupCartaPdf"
  Y hace clic sobre el mapa interactivo "pnlMapa" en un punto geográfico de Lima
  Entonces el sistema autocompleta las coordenadas X/Y y el ubigeo sin permitir edición manual
  Y el campo "txtEecc" se muestra bloqueado autocompletando automáticamente la contrata "TECHTRONIC" asignada al MDF de la central
  Cuando presiona el botón "btnRegistrar"
  Entonces el microservicio persiste el registro generando el código canónico "M-26-10-016"
  Y almacena el archivo PDF en el repositorio documental S3
  Y despliega el pop-up modal "mdlConfirmacionExito" con check verde mostrando el mensaje oficial "MSG-FIJ-667": "Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016"
  Cuando el usuario presiona el botón "btnOkPopup"
  Entonces el sistema redirige automáticamente a la bandeja principal "/banIMadre"

@HU-FIJ-226 @happy_path @sin_restriccion_zona
Escenario: Alta exitosa de Itemplan Madre sin restricción de zona con selección manual libre de EECC
  Dado que el Gestor con perfil "TERRITORIO_INGENIERIA_JEFE" accede a la ruta "/getItemplanMadre?zona=true"
  Cuando completa los campos requeridos y marca un punto en el mapa interactivo "pnlMapa"
  Entonces el sistema autocompleta las coordenadas y demarcación política
  Y habilita el campo de Empresa Colaboradora como menú desplegable interactivo "cboEecc"
  Cuando el Gestor selecciona manualmente una contrata distinta del catálogo de EECC activas (ej: "COBRA PERU")
  Y presiona el botón "btnRegistrar"
  Entonces el sistema procesa el alta asignando la contrata seleccionada manualmente
  Y despliega el pop-up modal de éxito con el código canónico generado

@HU-FIJ-226 @negative @validation_map
Escenario: Bloqueo de registro por omitir la marcación en el mapa interactivo
  Dado que el Gestor completa todos los campos del formulario pero no hace clic en el mapa interactivo
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema bloquea el envío transaccional
  Y despliega la alerta de validación oficial "MSG-FIJ-668": "Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."

@HU-FIJ-226 @negative @validation_pdf_required
Escenario: Bloqueo de registro por omitir la carga obligatoria de la carta en PDF
  Dado que el Gestor completó los metadatos y ubicó el proyecto en el mapa pero no adjuntó archivo en "fupCartaPdf"
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema bloquea la transacción
  Y despliega la notificación de bloqueo oficial "MSG-FIJ-669": "La carga de la Carta Oficial en formato PDF es obligatoria para dar de alta el Itemplan Madre."

@HU-FIJ-226 @negative @validation_pdf_size
Escenario: Error al adjuntar archivo no PDF o con tamaño superior a 40 MB
  Dado que el Gestor intenta cargar un archivo con extensión ".docx" o un archivo PDF de 52 MB en "fupCartaPdf"
  Cuando el componente evalúa el archivo seleccionado
  Entonces rechaza el documento y limpia el control
  Y despliega la notificación de error oficial "MSG-FIJ-664": "El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."

@HU-FIJ-226 @negative @validation_cui
Escenario: Bloqueo de registro por omisión del Código Único de Inversión (CUI)
  Dado que el Gestor deja el campo "txtCui" vacío
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema resalta el control en rojo
  Y despliega la alerta bloqueante oficial "MSG-FIJ-665": "El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."

@HU-FIJ-226 @negative @validation_required
Escenario: Bloqueo por campos requeridos incompletos
  Dado que el Gestor omite el Subproyecto, el Nombre de la Obra o el Monto
  Cuando presiona el botón "btnRegistrar"
  Entonces el sistema bloquea la persistencia
  Y emite el mensaje oficial "MSG-FIJ-670": "El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."

@HU-FIJ-226 @alternative @cancel
Escenario: Cancelación de la operación de alta y descarte de cambios
  Dado que el Gestor se encuentra completando el formulario de alta
  Cuando presiona el botón secundario "btnCancelar"
  Entonces el sistema descarta los datos ingresados sin persistir información
  Y redirige de inmediato a la bandeja principal "/banIMadre"

@HU-FIJ-226 @security @forbidden
Escenario: Bloqueo de acceso por intento de ingreso de usuario de Contratista (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/getItemplanMadre"
  Cuando el enrutador evalúa los privilegios del token JWT
  Entonces deniega el acceso con error HTTP 403 Forbidden y redirige a la vista principal
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta transaccional para registro y almacenamiento documental menor a 1.5 segundos ($p95$) para archivos PDF de hasta 40 MB.
* **Seguridad Documental:** Subida a S3 mediante streaming con multipart upload y verificación de tipo MIME real por firma binaria (Magic Numbers: `%PDF-`).
* **Concurrencia:** Generación atómica del código canónico `M-AA-MM-XXX` mediante secuencia PostgreSQL para evitar colisiones en registros concurrentes.
* **Idempotencia:** Cabecera `X-Correlation-ID` para evitar altas duplicadas accidentales por doble clic del operador.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de georreferenciación (`RN-FIJ-016`), régimen de EECC (`RN-FIJ-017`), cartas PDF (`RN-FIJ-019`) y nomenclatura canónica (`RN-FIJ-020`) homologadas en SSOT.
- [x] Contrato REST Multipart OpenAPI formalizado con validaciones Jakarta.
- [x] Prerrequisito `HU-FIJ-225` completado y en estado `Generated`.
- [x] 9 Escenarios BDD Gherkin automatizables en QA.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de controladores, servicios y validadores con Mockito/JUnit 5 (cobertura $\ge 85\%$).
- [ ] Pruebas de integración con `@SpringBootTest`, S3 local (LocalStack) y Testcontainers PostgreSQL.
- [ ] Verificación de los 9 escenarios BDD automatizados en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Aprobación en ambiente de Staging por el Gestor TDP titular.
