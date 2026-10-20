---
id: HU-FIJ-223
title: "Inspección de Hijos y Habilitación Condicional de Edición"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-222
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-017
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / MatDialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: 2026-10-20
---

# HU-FIJ-223 — Inspección de Hijos y Habilitación Condicional de Edición

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-223` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Modal de Desglose de Hijos Observados (`#modalItemplanHijos`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md)) |
| **Actores Principales** | Empresa Colaboradora (EECC) / Gestor de Integratel (TDP) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE` (ID `300`) |
| **Scopes OAuth2** | `fija:observacion_itemplan_madre:read`, `fija:analisis_economico:read` |

### Declaración de la Historia de Usuario
* **Como:** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) con perfil habilitado en Obras Públicas,
* **Quiero:** Abrir el modal de inspección detallada de obras hijas vinculadas a un ItemPlan Madre observado para auditar sus 10 columnas oficiales, visualizar los costos de Mano de Obra y Materiales con fila de totales al pie, y disponer del lápiz interactivo de edición única y exclusivamente en el frente que registró rechazo en validación (Diseño, Operación o ambos), además de acceder al desglose económico mediante el botón `$`,
* **Para:** Concentrar el análisis y subsanación técnica en los componentes no conformes sin alterar frentes aprobados y garantizar el control presupuestal de cada tramo constructivo.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** El usuario debe poseer token JWT válido emitido para perfiles oficiales autorizados (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). De lo contrario, se bloquea el acceso con HTTP 403. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Toda petición asíncrona debe contener la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante | **Control de Acceso por Módulo:** Requiere el permiso DB `300`. Si el usuario es contrata (`ID 127`), el microservicio restringe la visualización exclusivamente a los tramos ejecutados por su propia empresa colaboradora. | `MSG-FIJ-692` |
| `RN-FIJ-017` | Lógica de Control UI | **Habilitación Condicional de Lápiz por Frente Rechazado:** El ícono de lápiz se muestra **única y exclusivamente** sobre la columna que registró rechazo en la Bandeja de Validación (`/banIMadreVali`):<br>1. *Solo rechazo en Diseño:* La columna `DISEÑO` muestra lápiz; la columna `OPERACIÓN` permanece en modo lectura sin lápiz.<br>2. *Solo rechazo en Operación:* La columna `OPERACIÓN` muestra lápiz; la columna `DISEÑO` permanece en modo lectura sin lápiz.<br>3. *Rechazo en ambos frentes:* Tanto `DISEÑO` como `OPERACIÓN` muestran lápiz de forma independiente.<br>4. *Frentes conformes:* No muestran lápiz bajo ninguna circunstancia. | N/A |
| `RN-FIJ-020` | Seguridad / ABAC | **Acceso Restringido a Análisis Económico:** La interacción con el botón `$` requiere que el usuario posea el permiso *"Analisis Economico"* y scope `fija:analisis_economico:read`. Con el permiso activo, redirige a `/getAnalisisEconomico?itemplan=[codigo]`; en su ausencia, deniega el acceso. | `MSG-FIJ-692` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-681` [Error]: *"Hubo problemas al mostrar datos solicitados"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad y Scopes OAuth2
* **Scope para Inspección Modal:** `fija:observacion_itemplan_madre:read`
* **Scope para Análisis Económico:** `fija:analisis_economico:read`
* **Evaluación en Frontend (Angular 18+):** 
  * Directiva `*hasPermission="'fija:observacion_itemplan_madre:read'"` sobre el modal `mdlItemplanHijosObs`.
  * Pipe/getter reactivo `canEditDiseno(hijo)` y `canEditOperacion(hijo)` evaluando las banderas booleanas de rechazo para renderizar el lápiz.
  * Directiva `*hasPermission="'fija:analisis_economico:read'"` en el botón `btnAnalisisEconomico` (`$`).

### 3.2 Contrato REST OpenAPI 3.0

```http
GET /api/v1/obras-publicas/itemplan-madre/{itemplanMadre}/hijos-observados
Authorization: Bearer <JWT>
Accept: application/json
```

#### Path Parameter:
* `itemplanMadre` *(String, obligatorio)*: Código de la obra macro (ej: `M-26-10-016`).

#### Códigos de Respuesta HTTP:
* `200 OK`: Retorna `ItemplanMadreHijosObsResponseDTO`.
* `400 Bad Request`: Parámetro con formato inválido.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-691`).
* `403 Forbidden`: Sin scope o permiso DB 300 (`MSG-FIJ-692`).
* `404 Not Found`: ItemPlan Madre inexistente o sin hijos vinculados.
* `500 Internal Server Error`: Fallo de base de datos (`MSG-FIJ-681`).

#### Payload de Respuesta (200 OK):
```json
{
  "itemplanMadre": "M-26-10-016",
  "nombreMadre": "REUBICACION DE REDES AV JAVIER PRADO",
  "hijos": [
    {
      "itemplan": "26-1549101018",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MTC",
      "eecc": "DOMINION PERU S.A.C.",
      "estado": "Diseño Ejecutado",
      "costoMo": 12500.00,
      "costoMat": 8900.50,
      "costoTotal": 21400.50,
      "rechazadoDiseno": true,
      "rechazadoOperacion": false,
      "observacionDiseno": "Metrado de canalización excede el perfil autorizado",
      "observacionOperacion": null
    }
  ],
  "totales": {
    "totalMo": 12500.00,
    "totalMat": 8900.50,
    "granTotal": 21400.50
  }
}
```

### 3.3 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Estructura de consulta de hijos y estados de rechazo
SELECT 
    p.itemplan,
    p.proyecto,
    sp.nombre_subproyecto AS subproyecto,
    e.nombre_eecc AS eecc,
    p.estado,
    p.costo_mo,
    p.costo_mat,
    (p.costo_mo + p.costo_mat) AS costo_total,
    CASE WHEN v.estado_di = 'RECHAZAR' AND v.subsanado = FALSE THEN TRUE ELSE FALSE END AS rechazado_diseno,
    CASE WHEN v.estado_ope = 'RECHAZAR' AND v.subsanado = FALSE THEN TRUE ELSE FALSE END AS rechazado_operacion
FROM planobra p
INNER JOIN itemplan_madre m ON m.id = p.id_madre
INNER JOIN subproyecto sp ON sp.id = p.subproyecto_id
INNER JOIN eecc e ON e.id = p.eecc_id
LEFT JOIN itemplan_vali_madre v ON v.itemplan = p.itemplan
WHERE m.itemplan_madre = :itemplanMadre
ORDER BY p.itemplan ASC;
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-223 @smoke @happy_path
Escenario: Apertura exitosa del modal con grilla de 10 columnas y fila de totales
  Dado que el usuario autenticado pulsa el ícono de retorno con flecha circular de un ItemPlan Madre observado
  Cuando el modal "mdlItemplanHijosObs" se abre en pantalla
  Entonces el sistema renderiza la grilla de 10 columnas con la totalidad de obras hijas vinculadas
  Y cada fila presenta el estado inmutable "Diseño Ejecutado"
  Y el pie de tabla presenta la fila de totales acumulando Mano de Obra, Materiales y Gran Total

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación exclusiva de lápiz en Diseño por rechazo puntual
  Dado que una obra hija registró dictamen "RECHAZAR" únicamente en el frente de Diseño
  Cuando el usuario visualiza la fila de dicha obra en el modal
  Entonces la columna "DISEÑO" muestra el ícono de lápiz "icnEditarDiseno"
  Y la columna "OPERACIÓN" permanece en modo lectura sin ícono de lápiz

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación exclusiva de lápiz en Operación por rechazo puntual
  Dado que una obra hija registró dictamen "RECHAZAR" únicamente en el frente de Operación
  Cuando el usuario visualiza la fila de dicha obra en el modal
  Entonces la columna "OPERACIÓN" muestra el ícono de lápiz "icnEditarOperacion"
  Y la columna "DISEÑO" permanece en modo lectura sin ícono de lápiz

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación independiente de ambos lápices por rechazo bipartito
  Dado que una obra hija fue rechazada tanto en Diseño como en Operación en la validación técnica
  Cuando el usuario visualiza la fila correspondiente en el modal
  Entonces la columna "DISEÑO" muestra su lápiz interactivo independiente "icnEditarDiseno"
  Y la columna "OPERACIÓN" muestra su lápiz interactivo independiente "icnEditarOperacion"

@HU-FIJ-223 @security @analisis_economico
Escenario: Acceso autorizado al módulo de Análisis Económico
  Dado que el usuario cuenta con el scope "fija:analisis_economico:read"
  Cuando pulsa el botón "$" en la fila de un Itemplan hijo
  Entonces el sistema abre en una nueva pestaña la ruta "/getAnalisisEconomico?itemplan=[codigo]"
  Y expone la auditoría de costos y partidas asignadas

@HU-FIJ-223 @negative @error_service
Escenario: Manejo controlado de fallos en el servicio de consulta de obras hijas
  Dado que ocurre una caída temporal en la conexión hacia la base de datos
  Cuando el sistema intenta recuperar los hijos observados de la obra madre
  Entonces despliega la alerta de error "MSG-FIJ-681": "Hubo problemas al mostrar datos solicitados"
  Y mantiene el modal en estado controlado permitiendo reintentar la operación
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de renderizado modal y respuesta del endpoint menor a 250 ms en percentil 95 ($p95$) para expedientes con hasta 50 obras hijas vinculadas.
* **Integridad Financiera:** Precisión decimal en totales monetarios usando representación `BigDecimal` (Java) y dos decimales redondeados con `RoundingMode.HALF_UP`.
* **UX / Accesibilidad:** Soporte de cierre modal con tecla `Escape` o clic en backdrop, garantizando la preservación del foco en la grilla principal.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de habilitación condicional (`RN-FIJ-017`) y análisis económico (`RN-FIJ-020`) formalizadas en el glosario SSOT.
- [x] Contrato REST OpenAPI y DTOs estructurados sin ambigüedad.
- [x] Prerrequisito `HU-FIJ-222` completado y en estado `Generated`.
- [x] Escenarios BDD definidos y aprobados para automatización en QA.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de frontend (Angular signals/dialog) y backend (Spring Boot) con cobertura $\ge 85\%$.
- [ ] Verificación de pruebas automatizadas en verde para los 6 escenarios BDD Gherkin.
- [ ] Escaneo SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Aprobación funcional en ambiente de Staging por el Product Owner.
