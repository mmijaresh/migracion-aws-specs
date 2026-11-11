---
id: HU-FIJ-245
title: "Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-243
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-011
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
last_updated: 2026-11-11
---

# HU-FIJ-245 — Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Operador de Empresa Colaboradora (EECC) autorizado (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], scope `fija:cotizacion_pin:write`).
* **Quiero:** Acceder desde la Bandeja de Cotización al Detalle del Itemplan, seleccionar el área técnica de Mano de Obra (`MO_PIN`) bajo la estación "PIN", ingresar a la pantalla "CREACION PTR DEL ITEMPLAN", seleccionar actividades desde el catálogo superior mediante casillas de verificación (CHECK), registrar las cantidades requeridas calculando en tiempo real los costos de Mano de Obra, Materiales y Total consolidado, y guardar la propuesta para generar la Petición de Trabajo (PTR).
* **Para:** Formular con exactitud técnica y tarifaria la cotización económica de la PTR de Planta Interna, garantizando la correcta integración de baremos y kits de materiales homologados, reflejando la PTR generada en su etapa inicial "No Aprobado" dentro del detalle de obra (transicionando el Itemplan a estado `DISEÑO`) y encolándola automáticamente en la Bandeja de Aprobación PIN para el dictamen del Gestor TDP.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACION` ([bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md)), Hito 9.2: Cotización de la Obra.
* **Dentro del Alcance:**
  * Transición de navegación desde la grilla de la Bandeja de Cotización (`HU-FIJ-243`) hacia la vista de Detalle de Itemplan (`/detalleIP?item=...`).
  * Despliegue de la barra de progresión de etapas de la PTR/Estación (*stepper* de 7 etapas) y tarjeta técnica de la estación `PIN` con sus subdivisiones `MAT_PIN` y `MO_PIN`.
  * Apertura de la consola "CREACION PTR DEL ITEMPLAN" al accionar el acceso `MO_PIN`.
  * Grilla superior `tblCatalogoActividades`: Catálogo de tareas técnicas con buscador en tiempo real, paginación configurable (por defecto 5 filas), columnas de actividad, baremo, costo de kit de materiales y casilla interactiva `CHECK`.
  * Grilla inferior `tblCotizacionPtr`: Desglose dinámico de partidas seleccionadas con edición reactiva de la columna `CANTIDAD`, recálculo algorítmico inmediato de `COSTO MO`, `COSTO MAT` y `TOTAL`, y eliminación individual mediante botón con ícono de tacho rojo (`ACCIÓN`).
  * Consolidación económica automática al pie de la tabla con la sumatoria global en `TOTAL: S/`.
  * Transacción de guardado (`btnGuardarPtr`), autogeneración del código unívoco correlativo de la PTR (formato `[AÑO]-[CORRELATIVO]`), transición del Itemplan a `DISEÑO` (`ID 2`), retorno a `/detalleIP` con renderizado de la tarjeta de PTR en etapa inicial `No Aprobado`, e inserción del evento en la bitácora transaccional.
  * Encolado downstream en la Bandeja de Aprobación PIN para fiscalización del Gestor TDP.
* **Fuera del Alcance:**
  * Cotización independiente en el área `MAT_PIN`: Los materiales se integran como kit estandarizado dentro de cada partida técnica de Planta Interna.
  * Evaluación, aprobación o rechazo de la cotización generada (atendido en `HU-FIJ-240`, `HU-FIJ-241` y `HU-FIJ-242`).
  * Generación de órdenes de compra (OC) o trámites de licencias de interferencia de vías.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Formulación, ingreso de partidas y guardado de PTR restringido a la contrata titular asignada a la obra (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], scope `fija:cotizacion_pin:write`). Perfiles TDP operan en modo solo lectura. | Seguridad / Bloqueante | `MSG-FIJ-722` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El guardado de la cotización persiste la estampa de tiempo, usuario de contrata y desglose económico en la bitácora transaccional de auditoría. | Auditoría | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse en estado `PRE-DISEÑO` (`ID 1`), o en estado `DISEÑO` (`ID 2`) con cotización/PTR rechazada desde la Bandeja de Aprobación PIN, para permitir la apertura y registro de partidas de cotización. | Integridad de Datos | `MSG-FIJ-728` |
| `RN-FIJ-002` | Integración Automática de Materiales en PIN | Toda partida técnica de Planta Interna integra su kit de materiales homologado en tarifario (`PRECIO KIT`). El costo de materiales se computa automáticamente como `PRECIO KIT * CANTIDAD`. | Modelo de Costos | — |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | La PTR generada avanza en circuito cerrado hacia la Bandeja de Aprobación PIN sin requerir permisos o licencias municipales. | Dominio Operativo | — |
| `RN-FIJ-020` | Enlace Bidireccional con Detalle de Obra | Al confirmar la cotización, el Itemplan transiciona a `DISEÑO` (`ID 2`) y el sistema retorna automáticamente a la consola `/detalleIP`, insertando la tarjeta de la PTR bajo la etapa `No Aprobado`. | Navegabilidad / UX | `MSG-FIJ-726` |

### Mensajería Oficial del Sistema
* `MSG-FIJ-722`: *"Acceso denegado: No cuenta con permisos para formular cotizaciones de PTR."* (Intento de acceso o guardado por perfil no autorizado).
* `MSG-FIJ-726`: *"Operación exitosa: Se generó la PTR [CÓDIGO_PTR] para el Itemplan [CÓDIGO_ITEMPLAN] correctamente."* (Guardado exitoso y código correlativo asignado).
* `MSG-FIJ-727`: *"Debe ingresar una cantidad mayor a cero para las partidas seleccionadas."* (Validación bloqueante cuando una cantidad es nula, vacía o menor o igual a cero).
* `MSG-FIJ-728`: *"Debe seleccionar al menos una actividad del catálogo para generar la cotización de la PTR."* (Validación bloqueante si se pulsa "Guardar" con la tabla de cotización vacía).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:cotizacion_pin:write` para contratas y `fija:cotizacion_pin:read` para supervisión TDP (Permiso DB ID 96). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (debe coincidir con la EECC asignada al Itemplan).
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `POST /api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/ptrs`: Alta transaccional de la PTR y registro de su desglose de partidas.
    * *Path Param:* `itemplan` (formato regex `^[0-9]{2}-[0-9]{10}$`).
    * *Request Body:* Objeto JSON con lista de partidas, cantidades, precios unitarios, baremos y kits de materiales.
    * *Respuestas:* `201 Created` (PTR generada y consolidada), `400 Bad Request` (`MSG-FIJ-727`, `MSG-FIJ-728`), `403 Forbidden` (`MSG-FIJ-722`), `404 Not Found` (Obra no existe), `409 Conflict` (Estado no válido o PTR concurrente activa).
  * `GET /api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/catalogo-actividades`: Consulta paginada y filtrada del catálogo de actividades técnicas para la estación PIN.
    * *Query Params:* `search`, `page`, `size`.
    * *Respuestas:* `200 OK` (Paginación de actividades homologadas con baremo y costo kit).
  * `GET /api/v1/fija/planta-interna/obras/{itemplan}/detalle`: Consulta consolidada de datos generales, estado del ciclo de vida y estaciones técnicas para la pantalla intermedia `/detalleIP`.
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora):**
  * `fija.planobra`: Maestro general de obras (validación de existencia, estado y contrata asignada).
  * `fija.ptr_planta_interna`: Cabecera de la Petición de Trabajo (`codigo_ptr`, `itemplan`, `id_area`, `valor_material`, `valor_mo`, `total_ptr`, `estado_ptr`).
  * `fija.detalle_ptr_cotizacion`: Desglose de partidas (`id_detalle`, `codigo_ptr`, `id_partida`, `descripcion_actividad`, `precio_unitario`, `baremo`, `cantidad`, `costo_mo`, `precio_kit`, `costo_mat`, `total_partida`).
  * `fija.actividad_catalogo_pin`: Catálogo de actividades y tarifas de Planta Interna.
  * `fija.log_planobra`: Bitácora de trazabilidad transaccional.
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.fija.planta_interna.ptr.v1`
  * Evento: `com.telecom.fija.planta_interna.PtrCreadaEvent` (emite payload con `itemplan`, `codigoPtr`, `idArea`, `idEmpresaColab`, importes de MO/MAT/Total, usuario y estampa temporal).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-245 @smoke @happy_path
Escenario: Navegación desde Detalle Itemplan y apertura de la consola de creación de PTR
  Dado que el operador de la EECC con scope "fija:cotizacion_pin:write" visualiza la pantalla "/detalleIP?item=26-9913427334"
  Cuando pulsa sobre el botón "MO_PIN" dentro de la tarjeta de la estación "PIN"
  Entonces el sistema navega a la pantalla "CREACION PTR DEL ITEMPLAN: 26-9913427334"
  Y despliega la tabla superior "tblCatalogoActividades" con paginación de 5 filas por defecto
  Y muestra la tabla inferior "tblCotizacionPtr" vacía con totalizador "TOTAL: S/ 0.00".

@HU-FIJ-245 @happy_path @calculation
Escenario: Selección de actividad técnica, ingreso de cantidad y cálculo en tiempo real
  Dado que el operador visualiza la actividad "ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M" en el catálogo
  Y la actividad registra Precio base 43.19, Baremo 7.5 y Costo Kit 857.61
  Cuando marca la casilla "CHECK" de dicha fila
  Entonces la actividad se incorpora de forma inmediata a la tabla inferior como partida de cotización
  Cuando ingresa el valor "2" en el campo CANTIDAD
  Entonces el sistema ejecuta reactivamente los siguientes cómputos:
    * COSTO MO  = 43.19 * 7.5 * 2 = 647.85
    * COSTO MAT = 857.61 * 2       = 1715.22
    * TOTAL     = 647.85 + 1715.22 = 2363.07
  Y actualiza la sumatoria global al pie de la tabla a "TOTAL: S/ 2,363.07".

@HU-FIJ-245 @happy_path @delete
Escenario: Eliminación de partida desde la grilla de cotización
  Dado que la tabla inferior contiene una partida agregada con total "2363.07"
  Cuando el operador pulsa el botón con ícono de tacho rojo en la columna ACCIÓN
  Entonces la partida es removida inmediatamente de la tabla inferior
  Y la casilla "CHECK" de la actividad en el catálogo superior se desmarca automáticamente
  Y el consolidado al pie de la tabla se recalcula a "TOTAL: S/ 0.00".

@HU-FIJ-245 @happy_path @save
Escenario: Guardado exitoso de cotización, persistencia y renderizado en Detalle de Itemplan
  Dado que la tabla inferior registra partidas con cantidades válidas mayores a cero
  Cuando el operador pulsa el botón primario "Guardar"
  Entonces el backend persiste la PTR con código correlativo único "2026-00192837"
  Y emite el evento asíncrono "PtrCreadaEvent" hacia Kafka
  Y redirige la navegación a la pantalla "DETALLE ITEMPLAN"
  Y en el área "MO_PIN" de la estación "PIN" renderiza la tarjeta de la PTR "2026-00192837" bajo la etapa de PTR "No Aprobado"
  Y la orden queda encolada en la Bandeja de Aprobación PIN para dictamen del Gestor TDP.

@HU-FIJ-245 @negative @validation
Escenario: Intento de guardado sin partidas seleccionadas o con cantidades en cero
  Dado que el operador se encuentra en la pantalla de cotización sin partidas en la tabla inferior
  Cuando pulsa el botón "Guardar"
  Entonces el sistema bloquea la transacción
  Y despliega la notificación de advertencia "MSG-FIJ-728".

@HU-FIJ-245 @negative @security
Escenario: Bloqueo de formulación a perfiles sin scope de escritura
  Dado que un usuario sin scope "fija:cotizacion_pin:write" intenta invocar el guardado de la PTR
  Cuando el sistema evalúa sus permisos
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y muestra la alerta de seguridad "MSG-FIJ-722".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y NFR SLA:** Cómputo matemático en cliente Angular reactivo $< 16\text{ ms}$ (60 FPS sin parpadeo). Tiempo de respuesta del endpoint de persistencia `POST .../ptrs` $< 400\text{ ms}$ en $p95$. Carga del catálogo de actividades $< 250\text{ ms}$.
* **Seguridad y Auditoría:** Autenticación estricta con token JWT emitido por AWS Cognito. Validación ABAC de pertenencia de la contrata titular al Itemplan. Auditoría transaccional de creación registrada en `fija.log_planobra`.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en Spring Boot 3 (`MockMvc`, `DataJpaTest`) y frontend Angular 18 (`Karma`, `Jasmine`).
* **DoR (Definition of Ready):** Especificación funcional y técnica completas, fórmulas algorítmicas homologadas con tarifario corporativo, roles y scopes definidos, wireframes ASCII y capturas de producción vinculadas.
* **DoD (Definition of Done):** Pruebas BDD automatizadas en verde, análisis SonarQube con 0 vulnerabilidades (Quality Gate Passed), contrato OpenAPI 3.0 validado, evento Kafka documentado y suite de entregables generada en `05_historias/HU-FIJ-245/` con status `Generated`.
