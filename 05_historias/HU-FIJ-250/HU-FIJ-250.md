---
id: HU-FIJ-250
title: "Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-249
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-015
  - RN-FIJ-017
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3"
last_updated: 2026-11-11
---

# HU-FIJ-250 — Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) autorizados (perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149]).
* **Quiero:** Auditar analíticamente en la grilla principal los importes acumulados de Costo Materiales (`COSTO MAT`), Costo Mano de Obra (`COSTO MO`) y Total consolidado, comprobar la coherencia de la columna `FEC. EJEC.` exclusivamente como Fecha Prevista de Ejecución planificada, asociar cada registro a sus campos de trazabilidad (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`) y visualizar el identificador numérico interno de estado de la PTR.
* **Para:** Conciliar los importes valorizados de la obra con los compromisos contractuales de las contratas, supervisar los plazos límites de culminación sin distorsiones semánticas y verificar la integridad matemática previa a la preliquidación en sala técnica.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES` ([bandeja_ptr_interna_pendiente_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md)), Hito de Monitoreo Pasivo de Obras en Ejecución PIN (`/bandPendientes`).
* **Dentro del Alcance:**
  * Desglose financiero estructurado en 3 columnas monetarias: Costo Materiales (`COSTO MAT`), Costo Mano de Obra (`COSTO MO`) y Costo Total Consolidado (`TOTAL`).
  * Validación y aseguramiento algorítmico de la formulación matemática estricta ($\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$) bajo `RN-FIJ-019`.
  * Visualización y gobernanza semántica de la columna `FEC. EJEC.` normada bajo `RN-FIJ-018`: refleja estrictamente la Fecha Prevista de Ejecución planificada en cronograma y nunca la fecha de pase o transición al estado "EN OBRA".
  * Exposición del identificador numérico interno del subestado de la PTR (`ESTADO` = 1 para PTRs activas en obras en estado `EN OBRA`).
  * Exposición de las 11 columnas operativas con cabecera oficial homologada (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`, `FEC. EJEC.`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `ESTADO`).
  * Formato monetario en Soles peruanos (`PEN`) con dos decimales y alineación a la derecha para inspección visual comparativa.
* **Fuera del Alcance:**
  * Filtros de cabecera superiores (Proyecto, Subproyecto autocompletable, Itemplan) y selector de Tipo Planta deprecado (abarcados en `HU-FIJ-249`).
  * Modificación transaccional de importes, partidas o metrados (la bandeja opera bajo inmutabilidad de solo lectura según `RN-FIJ-017`).
  * Herramientas utilitarias de exportación a Excel / CSV e impresión física (abarcadas en `HU-FIJ-251`).
  * Trámites de preliquidación o liquidación de obra (gestionados en bandeja de validación PIN `HU-FIJ-252` a `HU-FIJ-254`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Acceso reservado exclusivamente a los 5 perfiles con Permiso DB ID 65 (`Bandeja Pendiente PIN`). En EECC, la consulta se circunscribe a las órdenes asignadas a su contrata (`custom:eecc_id`). | Seguridad / Bloqueante | `MSG-FIJ-742` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Los registros de costos y fechas provienen de las tablas maestras de PTRs y partidas sin manipulaciones intermedias, registrando traza de auditoría en logs. | Integridad de Datos | — |
| `RN-FIJ-001` | Validación de Itemplan y Existencia Operativa | Las órdenes consultadas pertenecen a Itemplans válidos y formalizados en el maestro de obras de Red Fija (`planobra`). | Integridad de Entidad | — |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Las PTRs listadas corresponden a actividades en centrales, salas técnicas cerradas y recintos MDF sin tramitación municipal ni vía pública. | Dominio Operativo | — |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Todas las órdenes desplegadas pertenecen exclusivamente a tipología de Planta Interna (`idTipoPlanta = 2`), garantizando homogeneidad técnica. | Segmentación de Dominio | — |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja opera como un tablero de solo lectura. Queda prohibida la inclusión de hipervínculos navegables o botones de mutación en la grilla. | Poka-Yoke de Interfaz | — |
| `RN-FIJ-018` | Semántica de la Fecha Prevista de Ejecución | La columna `FEC. EJEC.` refleja **únicamente la Fecha Prevista de Ejecución planificada**. No representa ni debe confundirse con la fecha de transición al estado "EN OBRA". | **Regla Semántica Crítica** | — |
| `RN-FIJ-019` | Integridad y Formulación Matemática de Totales | El importe de la columna `TOTAL` debe ser exactamente igual a: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$. Cualquier inconsistencia de redondeo es normalizada por el backend. | Consistencia Matemática | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-746`: *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* (Confirmación de recuperación de datos).
* `MSG-FIJ-744`: *"Ocurrió un error al compilar los registros de la bandeja de pendientes."* (Error en base de datos o servicio).
* `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* (Sin coincidencias).
* `MSG-FIJ-742`: *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* (Seguridad RBAC).
* `MSG-FIJ-741`: *"Su sesión ha caducado, recargue la página nuevamente."* (Token JWT caducado).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:ptr_pendiente_pin:read` (homologado con Permiso DB ID 65). Roles autorizados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `TERRITORIO_INGENIERIA_CONTRATAS` (127), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149). Atributos ABAC: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, y en caso de contratas `custom:eecc_id == id_empresa_colab`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/pendientes`: Endpoint paginado para consulta de grilla con los 11 campos proyectados.
    * *Query Params:* `page` (default: 0), `size` (default: 15), `sort` (default: `fechaPrevistaEjecucion,desc`), `proyectoId`, `subProyectoId`, `itemplan`.
    * *Filtro Inmutable Backend:* `idTipoPlanta = 2` (`RN-FIJ-015`), `po.id_estado_plan = 3` (`EN OBRA`) y `p.estado_ptr_id = 1` (PTR activa) fijados por el servicio de negocio.
    * *Respuestas:* `200 OK` (PagedModel con lista de `PtrPendientePinDto`), `400 Bad Request` (Parámetros inválidos), `401 Unauthorized` (`MSG-FIJ-741`), `403 Forbidden` (`MSG-FIJ-742`), `500 Internal Server Error` (`MSG-FIJ-744`).
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora Serverless v2):**
  * `fija.ptr_planta_interna`: Cabecera de la PTR (`ptr`, `itemplan`, `rango_ptr`, `costo_materiales`, `costo_mano_obra`, `costo_total`, `fecha_prevista_ejecucion`, `estado_ptr_id`).
  * `fija.planobra`: Maestro de obras (`itemplan`, `id_subproyecto`, `id_central`, `id_zonal`, `id_empresa_colab`, `id_tipo_planta`, `id_estado_plan`).
  * `fija.subproyecto`: Catálogo de subproyectos (`id_subproyecto`, `sub_proyecto_desc`, `id_proyecto`).
  * `fija.central`: Salas técnicas y MDF (`id_central`, `codigo_central`, `central_desc`).
  * `fija.zonal`: Ámbitos zonales territoriales (`id_zonal`, `zonal_desc`).
  * `fija.empresa_colaboradora`: Contratas colaboradoras (`id_empresa_colab`, `empresa_colab_desc`).
* **Eventos Asíncronos (Amazon MSK / Apache Kafka):**
  * Tópico de Auditoría: `telecom.fija.planta_interna.auditoria.v1`
  * Evento de Consulta: `com.telecom.fija.planta_interna.PtrPendienteConsultadaEvent` (emisión ligera para trazabilidad de acceso a datos económicos en `RN-GLO-002`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-250 @smoke @happy_path
Escenario: Verificación de la Fecha Prevista de Ejecución y Consolidación de Costos con datos reales
  Dado que el gestor visualiza la PTR "2025-960600001" vinculada al Itemplan "25-5476731912" en la grilla principal
  Cuando audita los valores de la fila
  Entonces comprueba que la columna "FEC. EJEC." muestra la Fecha Prevista de Ejecución planificada "2025-11-03"
  Y no muestra ninguna referencia a la fecha de pase o transición a obra
  Y comprueba que "COSTO MAT" es "9,450.00" y "COSTO MO" es "30,041.60"
  Y constata que la columna "TOTAL" es exactamente "39,491.60" cumpliendo la fórmula de RN-FIJ-019
  Y verifica que la columna "MDF/NODO" indique "CUYA-YAURI" y la Zonal sea "CUZCO"
  Y verifica que la Empresa Colaboradora indique "LARI"
  Y verifica que la columna "ESTADO" presenta el ID numérico interno "1".

@HU-FIJ-250 @negative @arithmetic_consistency
Escenario: Normalización de consistencia matemática en consolidado de costos
  Dado que el microservicio compila los registros de órdenes de Planta Interna desde base de datos
  Cuando un registro presenta una discrepancia de centavos entre la sumatoria de materiales más mano de obra y el total registrado
  Entonces el backend ejecuta la normalización aritmética conforme a RN-FIJ-019 fijando TOTAL = COSTO MAT + COSTO MO
  Y expone en el DTO los importes garantizando que la columna TOTAL coincida con la suma exacta
  Y el frontend despliega los montos alineados a la derecha con formato PEN "1.2-2".

@HU-FIJ-250 @negative @security
Escenario: Bloqueo de acceso por falta de Permiso DB 65
  Dado que un usuario autenticado carece del rol o scope "fija:ptr_pendiente_pin:read"
  Cuando intenta consultar el servicio de órdenes de Planta Interna
  Entonces el sistema responde con HTTP 403 Forbidden
  Y retorna el mensaje de seguridad "MSG-FIJ-742".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y SLA:** Tiempo de respuesta backend $< 250\text{ ms}$ en $p95$ para consultas paginadas de 15 registros. Renderizado de la grilla en frontend $< 100\text{ ms}$ tras la recepción del DTO.
* **NFR Precisión Aritmética:** Los tipos de datos en capa de servicio y persistencia deben utilizar obligatoriamente `java.math.BigDecimal` con escala de 2 decimales y redondeo bancario `RoundingMode.HALF_UP` para evitar pérdidas de precisión de punto flotante IEEE 754.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de cálculo matemático y serialización de fechas ISO 8601.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-FIJ-018`, `RN-FIJ-019`), mensajes oficiales vinculados, inputs validados y trazabilidad de campos de 11 columnas homologada.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y suite documental completa generada en `05_historias/HU-FIJ-250/` con estado `Generated`.
