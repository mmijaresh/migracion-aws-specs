---
id: HU-FIJ-248
title: "Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-246
  - HU-FIJ-247
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
  - RN-FIJ-017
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

# HU-FIJ-248 — Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], scope `fija:po_rechazadas:write`).
* **Quiero:** Procesar internamente a nivel de backend la confirmación de la orden reconfigurada desde el modal de solicitud de exceso, validando de forma previa e inmutable que el Itemplan no se encuentre en fases finales cerradas ("Terminado", "En Certificación", "Certificado"), calcular el diferencial económico del exceso, persistir atómicamente la actualización de partidas de la PTR, insertar el registro de la Solicitud de Exceso en estado PENDIENTE tipo "EDIC. PIN" y asentar la trazabilidad documental en bitácora.
* **Para:** Prevenir el vacío funcional crítico de orfandad administrativa que desincroniza la contabilidad financiera con SAP ERP al intentar tramitar excesos sobre obras con liquidación o certificación concluida, garantizando que el incremento presupuestal se genere únicamente sobre expedientes en fases operativas viables.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS` ([bandeja_po_rechazadas_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md)), Hito de Mantenimiento Excepcional PIN (`/bandejaRechazados`).
* **Dentro del Alcance:**
  * Intercepción de seguridad backend y evaluación del estado operativo del Itemplan en `fija.planobra` previo a cualquier mutación de datos.
  * Activación de la **Salvaguarda Arquitectural Anti-Orfandad (`RN-FIJ-017`)**: Rechazo transaccional atómico con `HTTP 409 Conflict` y código `MSG-FIJ-737` si el Itemplan se encuentra en `Terminado`, `En Certificación` o `Certificado`.
  * En fases operativas viables (`Pre-Diseño`, `Diseño`, `En Obra`, `Pre Liquidado`):
    * Cálculo matemático del diferencial económico del exceso ($\Delta \text{Costo} = \text{Costo Solicitado} - \text{Costo Actual}$) conforme a `RN-FIJ-019`.
    * Actualización atómica de metrados, costos y partidas en `fija.ptr_x_actividades` y cabecera en `fija.ptr_planta_interna`.
    * Inserción del registro formal en `fija.solicitud_exceso` con `tipo_solicitud = 'EDIC. PIN'`, `estacion = 'PIN'`, `estado = 'PENDIENTE'` y `origen = 'MANTENIMIENTO_RECHAZADAS'`.
    * Persistencia de metadatos de evidencia en AWS S3 y registro inmutable en `fija.log_planobra`.
    * Publicación del evento de dominio Kafka `telecom.fija.planta_interna.exceso.v1` (`com.telecom.fija.planta_interna.ExcesoSolicitadoEvent`).
    * Retorno de confirmación exitosa con código de solicitud correlativo (`MSG-FIJ-736`).
* **Fuera del Alcance:**
  * **Módulo de Obras Nuevas:** Las bandejas, filtros y circuitos de aprobación de Obras Nuevas pertenecen a otro módulo funcional desacoplado.
  * **Visualización y Dictamen Externo del Exceso:** La consulta, aprobación o rechazo de la Solicitud de Exceso se realiza fuera de esta bandeja, en el módulo corporativo de gestión de excesos.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Operación reservada exclusivamente a personal interno de Redes TDP (Permiso DB ID 103). Prohibición absoluta a contratas EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]). | Seguridad / Bloqueante | `MSG-FIJ-731` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El disparo de la Solicitud de Exceso debe registrar de forma inmutable en `log_planobra` el usuario gestor, montos recalculados, código de exceso y sustento documental. | Auditoría / Inmutable | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse activo en el maestro de obras de Red Fija (`planobra`). | Integridad de Entidad | — |
| `RN-FIJ-015` | Segmentación PIN | La orden intervenida pertenece a Planta Interna (`idTipoPlanta = 2`). En `solicitud_exceso` se persiste con Estación `PIN` y Tipo Solicitud `EDIC. PIN`. | Dominio Operativo | — |
| `RN-FIJ-017` | Inmutabilidad de Obras Cerradas (Salvaguarda Anti-Orfandad) | Queda terminantemente prohibido generar solicitudes de exceso o editar PTRs en obras con estado `Terminado`, `En Certificación` o `Certificado`. | **Poka-Yoke Crítica** | `MSG-FIJ-737` |
| `RN-FIJ-019` | Formulación Matemática del Exceso | El importe del exceso se determina como el delta entre el nuevo costo total y el costo base previo: $\Delta \text{Costo} = \max(0, \text{Costo Solicitado} - \text{Costo Actual})$. | Consistencia Matemática | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-736`: *"PTR modificada exitosamente. Se generó la Solicitud de Exceso: {cod_exceso}."* (Confirmación de registro con código correlativo único).
* `MSG-FIJ-737`: *"Operación bloqueada: No se permite modificar PTRs en obras con estado Terminado, En Certificación o Certificado."* (Salvaguarda arquitectural anti-orfandad).
* `MSG-FIJ-734`: *"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."* (Validación bloqueante de requisitos de guardado).
* `MSG-FIJ-731`: *"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."* (Falta de perfil o scope de autorización).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Token JWT caducado o inválido).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:po_rechazadas:write` (Permiso DB ID 103). Roles asignados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `DESPLIEGUE_SOPORTE` (106). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `POST /api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso`: Endpoint transaccional multipart para validación anti-orfandad, recálculo económico, actualización de PTR, inserción en cola de excesos y auditoría.
    * *Path Param:* `ptr` (formato alfanumérico regex `^[0-9]{4}-[0-9]{8,10}$`).
    * *Request (Multipart/form-data):*
      * `data` (application/json): DTO con lista de partidas modificadas (`idActividad`, `cantidad`, `precio`, `baremo`, `precioKit`), costo actual y comentario justificativo.
      * `file` (multipart/form-data): Archivo binario de sustento técnico (PDF, XLSX, PNG, JPG).
    * *Respuestas:* `200 OK` (Transacción exitosa y código de exceso), `400 Bad Request` (`MSG-FIJ-734`), `403 Forbidden` (`MSG-FIJ-731`), `404 Not Found` (PTR u obra no encontrada), `409 Conflict` (`MSG-FIJ-737` - Salvaguarda anti-orfandad activada).
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora Serverless v2):**
  * `fija.planobra`: Verificación de estado del Itemplan para la salvaguarda anti-orfandad.
  * `fija.ptr_planta_interna`: Actualización de importes `valor_mo`, `valor_material` y `total_ptr`.
  * `fija.ptr_x_actividades`: Persistencia de las partidas y metrados reconfigurados.
  * `fija.solicitud_exceso`: Inserción de la solicitud (`codigo_exceso`, `itemplan`, `ptr`, `tipo_solicitud`, `estacion`, `tipo_area`, `costo_actual`, `costo_solicitado`, `monto_excedente`, `estado`, `origen`, `archivo_sustento`, `comentario`).
  * `fija.log_planobra`: Estampa inmutable de trazabilidad y auditoría.
* **Eventos Asíncronos (Amazon MSK / Apache Kafka):**
  * Tópico: `telecom.fija.planta_interna.exceso.v1`
  * Evento: `com.telecom.fija.planta_interna.ExcesoSolicitadoEvent` (payload con `codigoExceso`, `itemplan`, `ptr`, `estacion`, `tipoArea`, `montoExcedente`, `usuario`, `timestamp`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-248 @smoke @happy_path
Escenario: Ejecución interna conforme de exceso en obra en fase operativa temprana
  Dado que el gestor confirmó la edición de la PTR "2026-1681300147" vinculada al Itemplan "26-2124649727"
  Y el Itemplan se encuentra en estado "Pre Liquidado" (fase temprana viable)
  Cuando el backend procesa el guardado con exceso
  Entonces valida que la fase operativa permite la tramitación presupuestal
  Y actualiza atómicamente los costos de la PTR
  Y persiste un registro en "solicitud_exceso" con tipo "EDIC. PIN", estación "PIN" y estado "PENDIENTE"
  Y registra la auditoría inmutable en "log_planobra" con usuario, montos y sustento técnico
  Y retorna el mensaje de éxito "MSG-FIJ-736" con el código unívoco de la solicitud
  Y el frontend despliega la confirmación toast y cierra el modal de edición.

@HU-FIJ-248 @negative @poka_yoke_orphan
Escenario: Activación de salvaguarda arquitectural anti-orfandad en obra cerrada
  Dado que una PTR pertenece a un Itemplan que alcanzó el estado "Terminado", "En Certificación" o "Certificado"
  Cuando se envía la solicitud de guardado con exceso al microservicio
  Entonces el interceptor backend activa la salvaguarda anti-orfandad bajo la regla RN-FIJ-017
  Y cancela de forma inmediata la transacción emitiendo HTTP 409 Conflict
  Y no genera ningún registro en "solicitud_exceso" ni modifica los importes en base de datos
  Y el frontend despliega el diálogo "mdlBloqueoAntiOrfandad" con la alerta "MSG-FIJ-737"
  Y previene la desincronización de saldos contables y contractuales con SAP ERP.

@HU-FIJ-248 @negative @security
Escenario: Bloqueo de invocación para perfiles no autorizados
  Dado que un usuario sin el scope "fija:po_rechazadas:write" intenta ejecutar el comando de guardado con exceso
  Cuando envía la petición al servicio REST
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y emite la notificación de seguridad "MSG-FIJ-731".

@HU-FIJ-248 @negative @validation
Escenario: Bloqueo por omisión de sustento documental o comentario justificativo
  Dado que el gestor intenta enviar la solicitud de guardado omitiendo el archivo adjunto o el comentario técnico
  Cuando la petición arriba al microservicio
  Entonces el validador de payload rechaza la operación con HTTP 400 Bad Request
  Y retorna el código de validación "MSG-FIJ-734" sin generar registros de exceso.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y SLA:** Tiempo de respuesta transaccional backend $< 500\text{ ms}$ en $p95$ para persistencia atómica y carga de sustento a AWS S3. Emisión de evento Kafka confirmada con `acks=all` en $< 150\text{ ms}$.
* **NFR Integridad y Concurrencia:** Aislamiento transaccional `READ_COMMITTED` con bloqueo pesimista condicional (`SELECT FOR UPDATE`) sobre la fila de `fija.planobra` para impedir modificaciones concurrentes durante la evaluación de la salvaguarda anti-orfandad.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración en backend $\ge 85\%$ (`@WebMvcTest`, `@DataJpaTest`).
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-FIJ-017`, `RN-FIJ-019`), mensajes oficiales desduplicados, contratos OpenAPI 3.0 multipart y modelo relacional alineados a lineamientos de arquitectura empresarial.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y suite documental completa generada en `05_historias/HU-FIJ-248/` con estado `Generated`.
