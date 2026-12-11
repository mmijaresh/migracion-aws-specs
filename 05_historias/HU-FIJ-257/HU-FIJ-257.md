---
id: HU-FIJ-257
title: "Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-255
  - HU-FIJ-256
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-038
  - RN-FIJ-039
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

# HU-FIJ-257 — Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado para el alta de proyectos de Planta Interna (perfiles técnicos oficiales con Permiso DB ID 92: `TERRITORIO_INGENIERIA_PIN_GESTOR` [ID 144], `TERRITORIO_INGENIERIA_GESTOR` [ID 145], `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], `TERRITORIO_INGENIERIA_SOPORTE` [ID 126], `TERRITORIO_INGENIERIA_JEFE` [ID 132], `TI_SOPORTE` [ID 149], `DESPLIEGUE_APAGADOS_GESTOR` [ID 104], `MAYORISTA_GESTOR` [ID 113], `OYM_NORORIENTE_GESTOR` [ID 115], `CALIDAD_BUCLE_GESTOR` [ID 154], `CALIDAD_SBEFLM_GESTOR` [ID 155], `CALIDAD_BUCLE_GESTOR_APROBADOR` [ID 156], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [ID 157], `CALIDAD_JEFE` [ID 158]; o con Permiso REF-604 para modalidad sin restricción zonal).
* **Quiero:** Presionar el botón "Save Changes" (`#btnSavePlanobra`) en el formulario modal "AGREGAR PLAN OBRA" para validar de forma bloqueante que el subproyecto disponga de cupo suficiente de creación anual (abortando la transacción con alerta modal si el límite fue alcanzado), emitir de forma transaccional el código unívoco correlativo de Itemplan PIN (`YY-XXXXXXXXXX`, 13 caracteres), persistir la obra en estado inicial "Pre-Diseño" (ID 1), registrar la trazabilidad inmutable en la bitácora de auditoría y desplegar el diálogo modal interactivo de confirmación de registro con botón "OK" (`mdlConfirmacionRegistro`) y la notificación superior de plataforma.
* **Para:** Garantizar el cumplimiento del presupuesto anual de obras de Planta Interna, impedir la sobreasignación de capacidad técnica, asegurar la integridad referencial del expediente y encolar la obra automáticamente hacia la Bandeja de Cotización PIN (`HU-FIJ-243`) para la intervención de la Empresa Colaboradora asignada.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-REGINDPI` ([registro_individual_planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md)), Hito 9.1 de Planta Interna (`/regindPI` y `/regindPI?zona=true`).
* **Dentro del Alcance:**
  * Disparador operativo del botón "Save Changes" (`#btnSavePlanobra`) del modal `#modalRegistrarPlanobra`.
  * Validación bloqueante de cupo por subproyecto en fase anual activa (`RN-FIJ-038`): verificación de saldo disponible frente a cupo máximo (`cantFactor`).
  * Despliegue de alerta modal bloqueante `#modalAlertaCupo` con mensaje oficial `MSG-FIJ-038A` ante cupo superado, impidiendo la generación de código y manteniendo los datos ingresados en el formulario.
  * Generación atómica del código unívoco de Itemplan PIN (`YY-XXXXXXXXXX`, 13 caracteres) según `RN-FIJ-039`.
  * Persistencia ACID en base de datos: inserción en `planobra` con estado inicial `Pre-Diseño` [ID: 1], tipología `Planta Interna` (`idTipoPlanta = 2`), vinculación de Central, Zonal, EECC, Lugar, Fechas y Nombre del Plan concatenado.
  * Migración de archivos de sustento desde staging temporal hacia almacenamiento permanente S3 y vinculación en el registro de obra.
  * Asentamiento inmutable en la bitácora transaccional `log_planobra` con usuario, timestamp y flag de modalidad de asignación geográfica.
  * Despliegue del modal de confirmación exitosa `#modalExitoRegistro` (`mdlConfirmacionRegistro`) con botón "OK" y mensaje `MSG-FIJ-9200`.
  * Publicación de evento Kafka de integración en el tópico `fija.obra.creada.v1`.
  * Notificación reactiva superior (toast/banner) en la cabecera de la aplicación y encolamiento a la Bandeja de Cotización PIN (`HU-FIJ-243`).
* **Fuera del Alcance:**
  * Despliegue del modal base y selección en cascada de Proyecto, Subproyecto, Central, Zonal y EECC (cubiertos en `HU-FIJ-255`).
  * Captura de Lugar, concatenación reactiva de Nombre del Plan, selectores de fechas y subida de archivos adjuntos temporales (cubiertos en `HU-FIJ-256`).
  * Cotización técnica y valorización de partidas por la Empresa Colaboradora en la Bandeja de Cotización PIN (cubiertas en `HU-FIJ-243`).
  * Emisión de Órdenes de Compra en SAP ERP (Hitos 9.8 y 9.9).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Alta de obra reservada estrictamente a personal interno de Integratel (TDP) con Permiso DB ID 92 (`fija:pin:gestor`) o REF-604 (`fija:pin:nacional`). Bloqueo absoluto a empresas contratistas (EECC). | Seguridad / Bloqueante | `MSG-GLO-001` |
| `RN-GLO-002` | Integridad y Auditoría Transaccional | Todo registro de Itemplan genera un asiento inmutable en `log_planobra` con identificador de usuario, marca de tiempo ISO 8601, IP de origen y marca de excepción zonal si aplica. | Auditoría / Inmutable | — |
| `RN-FIJ-001` | Tipología Estricta Planta Interna | Todo expediente creado en este módulo debe clasificarse obligatoriamente con `idTipoPlanta = 2` (Planta Interna). | Integridad de Dominio | — |
| `RN-FIJ-038` | Control Preventivo de Cupo por Subproyecto | El sistema evalúa: $\text{Itemplans Creados} \ge \text{Cupo Máximo Configurado}$. Si la condición se cumple, se interrumpe inmediatamente el guardado, se aborta la transacción y se despliega alerta modal. | Control Presupuestal / Bloqueante | `MSG-FIJ-038A` |
| `RN-FIJ-039` | Generación de Código Itemplan PIN y Confirmación | Generación transaccional del código correlativo unívoco de 13 caracteres (`YY-XXXXXXXXXX`), asignación del estado inicial `Pre-Diseño` (ID: 1), despliegue de modal con botón OK y notificación en banner superior. | Transaccional / Máquina de Estados | `MSG-FIJ-9200` |

### Mensajería Oficial del Sistema
* `MSG-FIJ-9200`: *"Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."* (Modal de confirmación interactivo de éxito con botón OK).
* `MSG-FIJ-038A`: *"El subproyecto superó el límite de creación de itemplan para el subproyecto."* (Alerta modal bloqueante por cupo de subproyecto agotado).
* `MSG-FIJ-038B`: *"Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."* (Notificación informativa sobre cálculo predictivo de plazos).
* `MSG-FIJ-9202`: *"Debe ingresar la fecha prevista de ejecución."* (Alerta de validación reactiva de formulario).
* `MSG-FIJ-9203`: *"Seleccionar subproyecto"* (Alerta de validación por campo requerido omitido).
* `MSG-FIJ-9204`: *"Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador."* (Error en procesamiento de adjuntos en storage S3).
* `MSG-GLO-001`: *"El registro de Itemplan se encuentra temporalmente suspendido por mantenimiento programado."* (Alerta global por ventana de mantenimiento o falta de sesión autorizada).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere Permiso DB ID 92 (`fija:pin:gestor`) o REF-604 (`fija:pin:nacional`). Token JWT con claims `sub`, `roles`, `scope`. Denegación absoluta a roles de contratistas EECC.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/fija/obras` (Alias canónico: `POST /obras`).
    * Códigos de Retorno: `201 Created` (Itemplan emitido satisfactoriamente), `400 Bad Request` (Cupo agotado con `MSG-FIJ-038A`), `401 Unauthorized` (Token JWT ausente o expirado), `403 Forbidden` (Perfil no autorizado o SoD EECC), `422 Unprocessable Entity` (Campos obligatorios incompletos), `500 Internal Server Error` (Falla de persistencia transaccional).
* **Modelo Relacional (DDL SQL - Amazon Aurora PostgreSQL):**
  * `fija.planobra`: Inserción de registro maestro con PK `itemplan` (varchar 13), `id_proyecto`, `id_subproyecto`, `id_central`, `id_zonal`, `id_empresa_colab`, `lugar`, `nombre_plan`, `fecha_inicio`, `fecha_prev_ejec`, `id_estado_plan` (1 = Pre-Diseño), `id_tipo_planta` (2 = Planta Interna), `itemplan_pe`, `ruta_archivo_sustento`.
  * `fija.subproyecto_cupo_fase`: Control y reserva atómica de cupos anuales con actualización concurrente segura (`FOR UPDATE`).
  * `fija.secuencia_itemplan`: Generador de secuencia atómica para formato `YY-XXXXXXXXXX`.
  * `fija.log_planobra`: Inserción de bitácora de auditoría transaccional con `id_usuario`, `fecha_registro`, `accion`, `detalle`, `es_excepcion_zona`.
* **Eventos Asíncronos Kafka:**
  * Tópico: `fija.obra.creada.v1`
  * Esquema de Evento: `ObraCreadaEvent` conteniendo `eventoId`, `timestamp`, `itemplan`, `idTipoPlanta: 2`, `idSubproyecto`, `idCentral`, `idZonal`, `idEmpresaColab`, `idEstadoPlan: 1`, `nombrePlan`, `esModalidadSinZona`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-257 @smoke @happy_path
Scenario: Registro exitoso de obra de Planta Interna con cupo disponible
  Given el Gestor de Integratel con scope "fija:pin:gestor" ha completado los datos territoriales y tecnicos en el modal "AGREGAR PLAN OBRA"
  And el subproyecto seleccionado dispone de saldo de cupos en la fase anual activa
  When pulsa el boton "Save Changes" ("#btnSavePlanobra")
  Then el backend descuenta una unidad del cupo disponible del subproyecto
  And genera atomicamente el codigo de Itemplan PIN con formato "26-0000000189" de 13 caracteres
  And persiste la obra en estado inicial "Pre-Diseño" (idEstadoPlan = 1) con tipologia Planta Interna (idTipoPlanta = 2)
  And inserta el registro inmutable en la bitacora "log_planobra"
  And publica el evento de dominio en el topico Kafka "fija.obra.creada.v1"
  And retorna el codigo HTTP 201 Created
  And despliega el dialogo modal interactivo de confirmacion "mdlConfirmacionRegistro" con boton "OK" mostrando:
    """
    Operación exitosa: Se registró el nuevo plan de obra con el código 26-0000000189 correctamente.
    """
  And muestra el codigo de Itemplan creado en el banner de notificacion superior de la plataforma.

@HU-FIJ-257 @negative @cupo_superado
Scenario: Bloqueo transaccional por cupo anual de subproyecto agotado (RN-FIJ-038)
  Given el Gestor de Integratel ha seleccionado un subproyecto cuyo cupo maximo anual configurado ya fue alcanzado
  When pulsa el boton "Save Changes" ("#btnSavePlanobra")
  Then el backend detecta que la cantidad de itemplans activos iguala o supera el cupo maximo
  And interrumpe de inmediato la transaccion sin generar codigo de Itemplan ni insertar registros en base de datos
  And retorna el codigo de error HTTP 400 Bad Request con codigo "MSG-FIJ-038A"
  And despliega la alerta modal bloqueante "#modalAlertaCupo" con el mensaje literal:
    """
    El subproyecto superó el límite de creación de itemplan para el subproyecto.
    """
  And mantiene abierto el modal "AGREGAR PLAN OBRA" con los datos intactos para permitir cambiar el subproyecto.

@HU-FIJ-257 @validation @campos_incompletos
Scenario: Rechazo de solicitud por omision de campos mandatorios
  Given el Gestor ha omitido seleccionar la Central o ingresar la Fecha Prevista de Ejecucion
  When pulsa el boton "Save Changes" ("#btnSavePlanobra")
  Then el frontend resalta visualmente los campos omitidos en rojo
  And cancela el envio de la peticion HTTP
  And despliega la notificacion reactiva "Debe ingresar la fecha prevista de ejecución." ("MSG-FIJ-9202").

@HU-FIJ-257 @alternative @sin_restriccion_zona
Scenario: Auditoria transaccional de registro bajo modalidad Sin Restriccion Zonal
  Given el Gestor de Integratel con scope "fija:pin:nacional" (Permiso REF-604) opera en "/regindPI?zona=true"
  And selecciono una EECC alternativa no asociada a la central territorial
  When confirma el guardado mediante "Save Changes" ("#btnSavePlanobra")
  Then el sistema registra exitosamente la obra en "planobra"
  And graba en "log_planobra" el flag es_excepcion_zona en verdadero junto a la traza del usuario autorizador
  And despliega el modal de exito con el codigo generado de 13 caracteres.

@HU-FIJ-257 @security @bloqueo_eecc
Scenario: Bloqueo de creacion a usuarios contratistas EECC (SoD)
  Given un usuario autenticado perteneciente a una contrata colaboradora (perfiles 127 o 107)
  When intenta emitir una solicitud POST hacia "/api/v1/fija/obras"
  Then el gateway de seguridad API intercepta la solicitud y retorna HTTP 403 Forbidden
  And no ejecuta ninguna validacion de cupos ni alteracion de datos.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta transaccional para la creación y persistencia completa $< 600\text{ ms}$ en $p95$. Subida y migración de adjuntos a S3 $< 1.5\text{ s}$.
* **Concurrencia y Aislamiento:** Transacción con nivel de aislamiento `READ COMMITTED` con bloqueo pesimista `SELECT ... FOR UPDATE` sobre la fila de cupo de subproyecto para prevenir condiciones de carrera concurrentes entre gestores.
* **Trazabilidad y Observabilidad:** Emisión de métricas Micrometer `fija.obras.creadas.total`, `fija.obras.cupo_rechazado.total` y logs estructurados con MDC (`traceId`, `itemplan`, `subproyecto`).
* **DoR Checklist (Definition of Ready):**
  * Reglas de negocio catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-038`, `RN-FIJ-039`) validadas en SSOT de Red Fija.
  * Formato unívoco de código de Itemplan PIN (`YY-XXXXXXXXXX`, 13 caracteres) y estados iniciales aprobados por la arquitectura funcional.
  * Evidencias visuales de pruebas reales (`assets/Limite de itemplan para el SUB.png`, `assets/Registro exitoso.png`) verificadas.
  * Contrato OpenAPI 3.0 y DDL relacional alineados al arquetipo Spring Boot 3 y Aurora PostgreSQL.
* **DoD Checklist (Definition of Done):**
  * Pruebas automatizadas unitarias y de integración backend y frontend con cobertura $\ge 85\%$.
  * Validación de persistencia transaccional y rollback completo ante fallas de S3 o base de datos.
  * Quality Gate de análisis estático SonarQube aprobado sin vulnerabilidades ni code smells críticos.
  * Entregables Markdown y visores interactivos HTML generados cumpliendo estándares Docs-as-Code.
