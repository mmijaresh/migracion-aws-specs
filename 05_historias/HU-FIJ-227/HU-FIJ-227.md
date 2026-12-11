---
id: HU-FIJ-227
title: "Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos"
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
  - RN-FIJ-015
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatDialog / Angular Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  object_storage: "AWS S3 (Cartas Oficiales PDF)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-227 — Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-227` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Modales en Fila de Bandeja (`#modalEditarCartaMadre` e `#modalItemplanHijos`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) [Titular exclusivo] |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_REGISTRO` (ID `285`) |
| **Scopes OAuth2** | `fija:registro_itemplan_madre:edit`, `fija:registro_itemplan_madre:read_children`, `fija:analisis_economico:read` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Disponer de las acciones en fila de la grilla principal `/banIMadre` para: (1) abrir el modal interactivo de edición con el campo fecha de recepción bloqueado (solo lectura), modificar los metadatos de cliente, carta, nombre, CUI, monto, prioridad y reemplazar opcionalmente el archivo PDF oficial (máximo 40 MB); y (2) abrir el modal de organigrama jerárquico para auditar los Itemplan Hijos generados para la emisión y pago de POs de Mano de Obra (MO) y Materiales (excluyendo diseño), totalizando los costos acumulados por tramo y accediendo al análisis económico,
* **Para:** Mantener actualizada la trazabilidad documental y administrativa de la obra pública ante adendas u oficios complementarios, y auditar la ejecución física y económica de los tramos hijos sin desvirtuar el principio de desacoplamiento entre diseño y obra civil.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles oficiales autorizados. De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `285`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido el acceso a la edición de cartas o a la auditoría jerárquica de obras madre. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** Toda modificación de metadatos o reemplazo de PDF registra en bitácora inmutable: usuario responsable (`usu_upd`), marca de tiempo UTC (`fecha_upd`) y diferencias (`delta`). | N/A |
| `RN-FIJ-015` | Jerarquía / Financiero | **Inspección Jerárquica de Obras Hijas para Pagos de MO y Materiales:** La acción `Ver ItemPlan Hijo` despliega exclusivamente los Itemplans hijos generados para la emisión y pago de POs de Mano de Obra y Materiales, totalizando acumulados independientes. | N/A |
| `RN-FIJ-018` | Arquitectura de Negocio | **Desacoplamiento de Diseño y Obra en Obra Pública:** El Itemplan Madre tramita exclusivamente el expediente de diseño de alta ingeniería (estudio de suelos, expediente técnico, licencias especiales MTC). Los hijos tramitan y liquidan la obra civil física. | N/A |
| `RN-FIJ-019` | Integridad Documental | **Integridad y Restricciones de Cartas PDF:** La actualización de carta exige que el archivo binario sea estrictamente formato `.pdf` con un tamaño máximo de **40 MB** (`MSG-FIJ-664`), almacenado en S3. | `MSG-FIJ-664` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-664` [Bloqueante]: *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."*
* `MSG-FIJ-665` [Bloqueante]: *"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."*
* `MSG-FIJ-666` [Éxito]: *"El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope para Edición:** `fija:registro_itemplan_madre:edit`
* **Scope para Consulta de Obras Hijas:** `fija:registro_itemplan_madre:read_children`
* **Scope para Acceso al Análisis Económico:** `fija:analisis_economico:read`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:edit')")` y `@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:read_children')")`.

### 3.2 Contratos REST OpenAPI 3.0

#### 1. Endpoint de Edición y Actualización de Carta (PUT Multipart):
```http
PUT /api/v1/obras-publicas/itemplan-madre/{codigoMadre}
Authorization: Bearer <JWT>
Content-Type: multipart/form-data
Accept: application/json
```
* **Form-Data Parts:**
  * `datos` *(application/json, obligatorio)*: DTO JSON `ActualizarItemplanMadreRequestDTO`.
  * `cartaPdf` *(application/pdf, opcional)*: Archivo binario de carta oficial (máx. 40 MB).

```java
public record ActualizarItemplanMadreRequestDTO(
    @NotBlank String nombreCliente,
    @NotBlank String numeroCarta,
    @NotBlank String nombreMadre,
    @NotBlank(message = "MSG-FIJ-665") String cui,
    @NotNull @Positive BigDecimal monto,
    @NotNull PrioridadEnum prioridad
) {}
```

#### 2. Endpoint de Consulta de Obras Hijas (GET):
```http
GET /api/v1/obras-publicas/itemplan-madre/{codigoMadre}/hijos
Authorization: Bearer <JWT>
Accept: application/json
```

```java
public record ItemplanHijosConsolidadoResponseDTO(
    String itemplanMadre,
    BigDecimal totalCostoMateriales,
    BigDecimal totalCostoManoObra,
    List<ItemplanHijoItemDTO> hijos
) {}

public record ItemplanHijoItemDTO(
    String itemplan,
    String proyecto,
    String subproyecto,
    String eecc,
    String estadoPlan,
    BigDecimal costoMateriales,
    BigDecimal costoManoObra
) {}
```

### 3.3 Evento de Dominio Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.itemplan-madre-actualizado.v1`
* **Partition Key:** `codigoMadre`
* **Payload Evento:**
```json
{
  "eventId": "f3b890a1-54cd-4e20-8012-78d10b9821ef",
  "eventType": "ITEMPLAN_MADRE_ACTUALIZADO",
  "timestamp": "2026-10-19T18:10:00Z",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "nombreMadre": "AMPLIACION COLECTOR NORTE",
    "monto": 185000.00,
    "cui": "2541890",
    "prioridad": "SI",
    "seActualizoPdf": true,
    "gestorUsuario": "C99812"
  }
}
```

### 3.4 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Actualización de la entidad itemplan_madre
-- La fecha de recepción (fecha_recepcion) NUNCA se actualiza por esta vía (inmutable)
UPDATE itemplan_madre
SET nombre_cliente = :nombreCliente,
    numero_carta = :numeroCarta,
    nombre_madre = :nombreMadre,
    cui = :cui,
    monto = :monto,
    prioridad = :prioridad,
    ruta_carta_pdf = COALESCE(:nuevaRutaS3, ruta_carta_pdf),
    nombre_archivo_pdf = COALESCE(:nuevoNombrePdf, nombre_archivo_pdf),
    usuario_actualizacion = :usuario,
    fecha_actualizacion = CURRENT_TIMESTAMP
WHERE itemplan_madre = :codigoMadre;

-- Consulta jerárquica de obras hijas para pago de POs de MO y Materiales (RN-FIJ-015, RN-FIJ-018)
SELECT 
    po.itemplan,
    p.proyecto_desc AS proyecto,
    sp.subproyecto_desc AS subproyecto,
    e.nombre_eecc AS eecc,
    po.estado_plan,
    COALESCE(SUM(CASE WHEN po_tipo.tipo_costo = 'MATERIALES' THEN pod.monto_total ELSE 0 END), 0.00) AS costo_materiales,
    COALESCE(SUM(CASE WHEN po_tipo.tipo_costo = 'MANO_OBRA' THEN pod.monto_total ELSE 0 END), 0.00) AS costo_mano_obra
FROM planobra po
JOIN subproyecto sp ON po.id_subproyecto = sp.id
JOIN proyecto p ON sp.id_proyecto = p.id
JOIN eecc e ON po.id_eecc = e.id
LEFT JOIN orden_compra_po pod ON pod.itemplan = po.itemplan
LEFT JOIN catalogo_tipo_po po_tipo ON pod.id_tipo_po = po_tipo.id
WHERE po.itemplan_madre = :codigoMadre
GROUP BY po.itemplan, p.proyecto_desc, sp.subproyecto_desc, e.nombre_eecc, po.estado_plan
ORDER BY po.itemplan ASC;
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-227 @smoke @happy_path @edit
Escenario: Edición exitosa de metadatos de Itemplan Madre con fecha de recepción bloqueada
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" pulsa el ícono de lápiz "icnEditarCarta" en una fila de la bandeja "/banIMadre"
  Cuando el sistema abre el diálogo modal "mdlEditarCartaMadre"
  Entonces el campo "lblFecRecepcion" se muestra bloqueado para edición en modo solo lectura con su fecha histórica inalterable
  Cuando el Gestor modifica el campo "txtNombreMadre" a "AMPLIACION COLECTOR NORTE", actualiza "txtMonto" a "185000.00", selecciona "cboPrioridad" en "SI" y mantiene el CUI válido
  Y presiona el botón "btnActualizarCarta"
  Entonces el microservicio backend persiste los cambios en la base de datos y registra la traza de auditoría con el usuario responsable
  Y despliega la notificación toast oficial "MSG-FIJ-666": "El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."
  Y cierra el diálogo modal refrescando los valores en la grilla principal

@HU-FIJ-227 @happy_path @replace_pdf
Escenario: Reemplazo exitoso del archivo PDF de carta oficial en modal de edición
  Dado que el Gestor se encuentra en el modal "mdlEditarCartaMadre"
  Cuando selecciona un nuevo archivo PDF válido de 18 MB en "fupActualizarCarta"
  Y presiona el botón "btnActualizarCarta"
  Entonces el sistema valida el tipo MIME y tamaño menor o igual a 40 MB
  Y reemplaza el archivo digital en el almacenamiento de objetos S3
  Y actualiza la referencia documental del expediente en base de datos
  Y emite el mensaje de confirmación oficial "MSG-FIJ-666"

@HU-FIJ-227 @negative @validation_pdf
Escenario: Error al intentar reemplazar la carta con un archivo no válido o mayor a 40 MB
  Dado que el Gestor selecciona un archivo con extensión ".xlsx" o un archivo PDF de 48 MB en "fupActualizarCarta"
  Cuando el control evalúa el archivo adjunto
  Entonces bloquea la selección y limpia el control
  Y despliega el mensaje de error oficial "MSG-FIJ-664": "El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."

@HU-FIJ-227 @negative @validation_cui
Escenario: Bloqueo de actualización por dejar el campo CUI vacío
  Dado que el Gestor borra el contenido del campo "txtCui" dejándolo en blanco
  Cuando presiona el botón "btnActualizarCarta"
  Entonces el sistema bloquea el envío transaccional
  Y despliega la notificación bloqueante oficial "MSG-FIJ-665": "El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."

@HU-FIJ-227 @alternative @cancel_edit
Escenario: Cancelación de la edición y descarte de cambios
  Dado que el Gestor realizó modificaciones sobre los campos del modal de edición
  Cuando presiona el botón "btnCancelarCarta" o la tecla Escape
  Entonces el diálogo modal se cierra de inmediato
  Y ningún cambio es persistido en base de datos ni en almacenamiento S3
  Y la fila en la grilla principal conserva sus valores previos intactos

@HU-FIJ-227 @happy_path @view_children
Escenario: Inspección jerárquica exitosa de Itemplans Hijos para pago de POs de MO y Materiales
  Dado que el Gestor pulsa el ícono de organigrama "icnVerHijos" ("Ver ItemPlan Hijo") en una fila de la bandeja "/banIMadre"
  Cuando el sistema abre la ventana modal "mdlItemplanHijos"
  Entonces consulta en backend y despliega la grilla de 7 columnas oficiales listando los tramos hijos vinculados
  Y cada fila muestra su código de Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado de Plan, Costo Materiales y Costo Mano de Obra
  Y el pie de tabla calcula reactivamente la sumatoria total en "lblTotalMateriales" y "lblTotalManoObra"
  Y cada fila dispone del enlace "btnAnalisisEconomico" para navegar al desglose pormenorizado en "/getAnalisisEconomico?itemplan=[itemplan]"

@HU-FIJ-227 @security @forbidden
Escenario: Bloqueo de mutación a usuarios sin atribuciones de edición
  Dado que un usuario sin el scope "fija:registro_itemplan_madre:edit" intenta enviar una petición PUT de actualización
  Cuando el microservicio backend intercepta la solicitud
  Entonces deniega la transacción retornando el código HTTP 403 Forbidden
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta transaccional para la mutación de metadatos menor a 800 ms ($p95$). Respuesta para la consulta y cálculo de costos acumulados de obras hijas menor a 600 ms ($p95$).
* **Seguridad Documental:** Si se adjunta un nuevo archivo PDF en `fupActualizarCarta`, se valida la firma binaria real (Magic Numbers: `%PDF-`) antes de invocar la API de Amazon S3 con versionado y SSE-KMS.
* **Integridad Legal:** El campo fecha de recepción (`fecha_recepcion`) es estrictamente inmutable; el microservicio rechaza cualquier payload que intente alterar este atributo.
* **Idempotencia:** Cabecera `X-Correlation-ID` en el request `PUT` para evitar doble procesamiento accidental.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de jerarquía de obras hijas (`RN-FIJ-015`), desacoplamiento diseño/obra (`RN-FIJ-018`) y cartas PDF (`RN-FIJ-019`) homologadas en SSOT.
- [x] Contratos OpenAPI para `PUT` (Multipart) y `GET` (Obras Hijas) documentados.
- [x] Prerrequisito `HU-FIJ-225` completado y en estado `Generated`.
- [x] 7 Escenarios BDD Gherkin automatizables en QA.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de controladores, servicios y DTOs con Mockito/JUnit 5 (cobertura $\ge 85\%$).
- [ ] Pruebas de integración con `@SpringBootTest`, Amazon S3 (LocalStack) y PostgreSQL (Testcontainers).
- [ ] Verificación de los 7 escenarios BDD automatizados en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Aprobación en ambiente de Staging por el Gestor TDP titular.
