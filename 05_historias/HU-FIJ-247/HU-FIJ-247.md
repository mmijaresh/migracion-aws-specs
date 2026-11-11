---
id: HU-FIJ-247
title: "Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-246
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-019
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3"
last_updated: 2026-11-11
---

# HU-FIJ-247 — Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Redes de Integratel (TDP) autorizado (`DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], con Permiso DB ID 103 y scope `fija:po_rechazadas:write`).
* **Quiero:** Acceder desde la Bandeja de PTR Rechazadas a la pantalla operativa "EDITAR PTR: [CÓDIGO_PTR]", visualizar el catálogo superior de actividades y la tabla inferior con las partidas preexistentes de la orden, seleccionar nuevas actividades mediante casillas CHECK, eliminar partidas improcedentes mediante el ícono de tacho de basura, modificar las cantidades en tiempo real recalculando automáticamente los montos de Mano de Obra (MO), Materiales (MAT) y Total acumulado según precios y baremos contractuales, y al pulsar "Guardar", desplegar el modal "SOLICITUD EXCESO" para adjuntar obligatoriamente el archivo probatorio de sustento técnico y registrar el comentario explicativo antes de confirmar la actualización.
* **Para:** Reajustar técnicamente la composición y volumetría presupuestal de la orden desestimada garantizando la exactitud tarifaria, el estricto respaldo documental de la modificación y la formalización automática de la Solicitud de Exceso para su oportuna tramitación financiera downstream.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS` ([bandeja_po_rechazadas_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md)), Capacidad 2: Edición de Partidas de PTR con Sustento y Comentario Obligatorio.
* **Dentro del Alcance:**
  * Transición operativa desde la grilla de la Bandeja de PTR Rechazadas (`HU-FIJ-246`) hacia la pantalla de edición (`/bandejaRechazados/editar?ptr=...`).
  * Tabla superior `tblCatalogoActividades`: Catálogo de 34 actividades técnicas autorizadas de Planta Interna con buscador reactivo, paginación configurable (por defecto 5 filas), columnas de actividad, baremo, costo de kit de materiales y casilla `CHECK`.
  * Tabla inferior `tblCotizacionPtr`: Desglose dinámico precargado con las partidas existentes de la PTR rechazada, edición reactiva de la columna `CANTIDAD`, recálculo algorítmico inmediato de `COSTO MO`, `COSTO MAT` y `TOTAL`, y eliminación individual mediante botón con ícono de tacho rojo (`ACCIÓN`).
  * Consolidación económica automática al pie de la tabla con la sumatoria global en `TOTAL:S/. [Importe]`.
  * Validación previa al guardado (`btnGuardarPtr`) verificando que la tabla registre al menos una partida y que todas las cantidades sean valores válidos mayores a cero.
  * Despliegue del modal bloqueante `mdlSolicitudExceso` ("SOLICITUD EXCESO") con cargador de archivo probatorio `fupEvidenciaExceso` (PDF, Excel, ZIP, imágenes) y área de justificación `txtComentarioExceso` (mínimo 10 caracteres).
  * Validaciones obligatorias de sustento y comentario conforme a `RN-FIJ-016` con alertas bloqueantes ante omisiones (`MSG-FIJ-734`).
  * Persistencia atómica de las partidas modificadas, actualización de totales de MO y MAT de la PTR, carga segura del sustento documental en Amazon S3, generación de la Solicitud de Exceso en base de datos y registro inmutable en la bitácora de auditoría.
* **Fuera del Alcance:**
  * Consulta y filtrado multicriterio de órdenes rechazadas en la bandeja principal (cubierto en `HU-FIJ-246`).
  * Evaluación, dictamen resolutivo y compuerta lógica de bloqueo anti-orfandad para obras en estados avanzados (`Terminado`, `En Certificación`, `Certificado`) en la Bandeja de Excesos (cubierto en `HU-FIJ-248`).
  * Creación y cotización original de PTR en el flujo regular de obras nuevas (cubierto en `HU-FIJ-245`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Edición y reconfiguración de partidas reservada exclusivamente a perfiles técnicos autorizados de Redes TDP (Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `DESPLIEGUE_SOPORTE`). Prohibición tajante a contratas EECC (`TERRITORIO_INGENIERIA_CONTRATAS`). | Seguridad / Bloqueante | `MSG-FIJ-731` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El archivo de sustento técnico cargado, el comentario justificativo y el detalle de partidas modificadas se registran de forma inmutable en la bitácora transaccional con estampa de tiempo UTC y usuario autenticado. | Auditoría / Inmutable | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La PTR intervenida debe encontrarse en estado rechazado (`estado = '01'`) y pertenecer a un Itemplan activo de Planta Interna. | Integridad de Datos | `MSG-FIJ-704` |
| `RN-FIJ-015` | Segmentación PIN | Las actividades y partidas modificadas pertenecen exclusivamente al catálogo de tareas técnicas de Planta Interna (`idTipoPlanta = 2`). | Dominio Técnico | — |
| `RN-FIJ-016` | Obligatoriedad de Sustento en Modificaciones | Ninguna reconfiguración de partidas de PTR rechazada puede persistirse sin adjuntar obligatoriamente el archivo probatorio de sustento y registrar una justificación textual explicativa (mínimo 10 caracteres). | Validación Bloqueante | `MSG-FIJ-734` |
| `RN-FIJ-019` | Formulación Matemática de Costos | Los cómputos reactivos deben respetar estrictamente: MO = PRECIO * BAREMO * CANTIDAD, MAT = PRECIO KIT * CANTIDAD, TOTAL = MO + MAT y TOTAL CONSOLIDADO = sumatoria de TOTAL de cada partida. | Consistencia Matemática | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-734`: *"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."* (Validación bloqueante si se intenta confirmar el modal sin adjuntar archivo o con comentario vacío).
* `MSG-FIJ-704`: *"Debe completar todos los campos obligatorios del formulario"* (Validación bloqueante si se ingresa cantidad nula, vacía o menor o igual a cero en la tabla de partidas).
* `MSG-FIJ-731`: *"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."* (Bloqueo de seguridad al detectar un usuario sin el rol o scope requerido).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Caducidad del token OAuth2/JWT).
* `MSG-FIJ-735`: *"Solicitud de exceso generada exitosamente con código [CÓDIGO_SOLICITUD]."* (Notificación de confirmación tras el registro y persistencia de la PTR editada con solicitud de exceso).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:po_rechazadas:write` (Permiso DB ID 103). Perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `DESPLIEGUE_SOPORTE` (106). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/ptr/{ptr}/partidas`: Consulta de la composición actual de partidas de la PTR rechazada con precios, baremos, cantidades y totales.
    * *Respuestas:* `200 OK` (Detalle de partidas), `403 Forbidden` (`MSG-FIJ-731`), `404 Not Found` (PTR no existe o no está rechazada).
  * `GET /api/v1/fija/planta-interna/ptr/{ptr}/catalogo-actividades`: Consulta paginada y filtrada del catálogo de actividades de Planta Interna disponibles para selección.
    * *Query Params:* `search`, `page`, `size` (default 5).
    * *Respuestas:* `200 OK` (Lista paginada de actividades).
  * `POST /api/v1/fija/planta-interna/ptr/{ptr}/sustento/presigned-url`: Generación de URL prefirmada de Amazon S3 para la carga directa y segura del archivo técnico de sustento.
    * *Request Body:* `{"nombreArchivo": "sustento_replanteo_pin.pdf", "mimeType": "application/pdf", "tamanoBytes": 2048576}`.
    * *Respuestas:* `200 OK` (`uploadUrl`, `s3Key`, `expiracionSegundos`), `400 Bad Request` (Tipo MIME o tamaño no permitido), `403 Forbidden`.
  * `POST /api/v1/fija/planta-interna/ptr/{ptr}/partidas`: Guardado atómico de la nueva composición de partidas, validación de sustento en S3, recálculo de importes, generación de Solicitud de Exceso y registro de bitácora.
    * *Request Body:* `GuardarPartidasPtrRequestDto` con `partidas`, `s3KeySustento`, `nombreArchivoSustento` y `comentarioJustificacion`.
    * *Respuestas:* `200 OK` (`MSG-FIJ-735`, código de solicitud de exceso), `400 Bad Request` (`MSG-FIJ-734`, `MSG-FIJ-704`), `403 Forbidden` (`MSG-FIJ-731`), `404 Not Found`, `409 Conflict`.
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora):**
  * `fija.ptr_planta_interna`: Cabecera de la PTR (`codigo_ptr`, `itemplan`, `valor_material`, `valor_mo`, `total_ptr`, `estado_ptr`).
  * `fija.detalle_ptr_cotizacion`: Detalle de partidas activas de la PTR (`id_detalle`, `codigo_ptr`, `id_actividad`, `descripcion_actividad`, `precio_unitario`, `baremo`, `cantidad`, `costo_mo`, `precio_kit`, `costo_mat`, `total_partida`, `estado_registro`).
  * `fija.solicitud_exceso`: Registro formal de la Solicitud de Exceso derivada (`id_solicitud`, `codigo_solicitud`, `codigo_ptr`, `itemplan`, `monto_exceso`, `estado_solicitud`, `usuario_creacion`, `fecha_creacion`).
  * `fija.sustento_ptr_archivo`: Metadatos del documento de sustento (`id_sustento`, `codigo_ptr`, `id_solicitud`, `s3_key`, `nombre_archivo`, `mime_type`, `tamano_bytes`, `usuario_creacion`, `fecha_subida`).
  * `fija.log_planobra`: Bitácora inmutable de eventos transaccionales (`id_log`, `itemplan`, `codigo_ptr`, `accion`, `usuario`, `fecha_registro`, `comentario`, `payload_snapshot`).
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.fija.planta_interna.excesos.v1`
  * Evento: `com.telecom.fija.planta_interna.PtrModificadaExcesoEvent` (emite `codigoPtr`, `itemplan`, `codigoSolicitudExceso`, `montoPrevio`, `montoNuevo`, `montoExceso`, `s3KeySustento`, `usuario`, `fechaRegistro`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-247 @smoke @happy_path
Escenario: Edición conforme de partidas, recálculo automático y confirmación de Solicitud de Exceso
  Dado que el gestor técnico de TDP con scope "fija:po_rechazadas:write" accede a la pantalla "EDITAR PTR: 2019-25060013"
  Y visualiza en la tabla inferior la partida existente "TECHNICAL SITE SURVEY RESIDENCIAL" con Total "129.57"
  Cuando busca en el catálogo superior la actividad "AMPLIACION MDF" y marca su casilla CHECK
  Entonces la actividad se incorpora inmediatamente a la tabla inferior de cotización
  Cuando ingresa en el campo CANTIDAD el valor "4"
  Entonces el sistema computa reactivamente:
    * COSTO MO  = 45.77 * 11 * 4 = 2013.88
    * COSTO MAT = 2828.57 * 4    = 11314.28
    * TOTAL     = 2013.88 + 11314.28 = 13328.16
  Y actualiza la sumatoria global consolidada en "TOTAL:S/. 13457.73"
  Cuando pulsa el botón primario "Guardar"
  Entonces el sistema despliega el modal interactivo "SOLICITUD EXCESO"
  Cuando adjunta el archivo técnico "sustento_replanteo_pin.pdf" en "fupEvidenciaExceso"
  E ingresa en "txtComentarioExceso" el texto "Ampliación de MDF por requerimiento de capacidad en sala técnica"
  Y pulsa el botón "Si, generar Solicitud!"
  Entonces el backend persiste la nueva composición de partidas de la PTR
  Y genera la Solicitud de Exceso correspondiente
  Y registra la auditoría inmutable en log_planobra
  Y emite el mensaje de confirmación "MSG-FIJ-735".

@HU-FIJ-247 @negative @validation
Escenario: Bloqueo de confirmación por omisión de evidencia o comentario en el modal
  Dado que el gestor modificó las partidas y tiene abierto el modal "SOLICITUD EXCESO"
  Cuando intenta presionar "Si, generar Solicitud!" sin adjuntar archivo o con el comentario vacío
  Entonces el sistema bloquea inmediatamente el envío
  Y despliega la alerta de validación "MSG-FIJ-734"
  Y no realiza ninguna invocación de mutación al backend ni genera la solicitud de exceso.

@HU-FIJ-247 @functional @deletion
Escenario: Eliminación de partida desde la tabla inferior y recálculo automático
  Dado que la tabla inferior contiene la partida "TECHNICAL SITE SURVEY RESIDENCIAL" con total "129.57"
  Cuando el gestor hace clic en el ícono de tacho de basura en círculo rojo de dicha fila
  Entonces la partida se remueve inmediatamente de la tabla inferior
  Y la casilla CHECK correspondiente en el catálogo superior se desmarca
  Y el TOTAL consolidado se actualiza descontando el importe de la partida eliminada.

@HU-FIJ-247 @alternative @cancel
Escenario: Cancelación desde el modal de solicitud de exceso
  Dado que el gestor se encuentra en el modal "SOLICITUD EXCESO"
  Cuando pulsa el botón secundario "Cancel"
  Entonces el modal se cierra inmediatamente
  Y la pantalla de edición se mantiene activa con las partidas editadas sin persistir transacciones en base de datos.

@HU-FIJ-247 @negative @security
Escenario: Bloqueo de acceso y edición a perfiles no autorizados
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a la ruta de edición de PTR
  Cuando el sistema evalúa sus credenciales y scopes de seguridad
  Entonces bloquea el acceso con código HTTP 403 Forbidden
  Y despliega la notificación de advertencia "MSG-FIJ-731".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y SLAs:**
  * Tiempo de respuesta de endpoints de consulta de partidas y catálogo: $< 250\text{ ms}$ en percentil 95 ($p95$).
  * Generación de URL prefirmada S3 y confirmación atómica transaccional: $< 500\text{ ms}$ en $p95$.
  * Recálculo reactivo en cliente (Angular Signals): $< 16\text{ ms}$ (ejecución síncrona a 60 fps sin parpadeo).
* **Seguridad y Resiliencia:**
  * Control de acceso basado en RBAC estricto conforme a políticas SoD (`RN-GLO-001`).
  * Validación de tipo MIME real (inspección de magic bytes en backend) y tamaño máximo de sustento de 25 MB en S3.
  * Preservación de aislamiento transaccional `READ_COMMITTED` para evitar lecturas sucias durante el recálculo y guardado.
* **Criterios Definition of Ready (DoR):**
  * Especificación funcional y técnica alineada con evidencias reales de producción (`Editar PTR.png` y `Sustento y comentario.png`).
  * Catálogo de 34 actividades y tarifas de Planta Interna conciliadas con el tarifario contractual.
  * Reglas de negocio catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-019`) y mensajes homologados.
* **Criterios Definition of Done (DoD):**
  * Cobertura de pruebas unitarias y de integración $\ge 85\%$ en frontend y backend.
  * Suite de 5 escenarios BDD Gherkin automatizados en verde.
  * Escaneo estático de código sin vulnerabilidades críticas ni bloqueantes en SonarQube (Quality Gate Passed).
  * Entregables Docs-as-Code generados con validación Poka-Yoke completa y visores HTML con badges sincronizados.
