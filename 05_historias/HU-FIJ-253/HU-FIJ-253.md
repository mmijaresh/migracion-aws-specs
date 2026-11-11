---
id: "HU-FIJ-253"
title: "Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-252"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Material)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: "2026-11-11"
---

# HU-FIJ-253 -- Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código de Historia** | `HU-FIJ-253` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Planta Interna) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `planta_interna` (`despliegue_fija`) |
| **Módulo Funcional** | HubLean -> Planta Interna -> Bandeja de Validación PIN (`/bandejaValidacion`) |
| **Flujo Origen** | `FL-FIJ-RT-BANDEJAVALIDACION` ([bandeja_validacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md)) |
| **Actores Autorizados** | Gestor de Integratel (TDP) (Perfiles técnicos con Permiso DB ID 99) |
| **Perfiles Bloqueados (SoD)** | Empresas Colaboradoras (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_REDES_CONTRATAS` [107]) |
| **Permiso RBAC / DB ID** | Permiso DB ID `99` (`Bandeja Validación PIN`) |
| **Scope OAuth2** | `fija:validacion_pin:read` |
| **Estado de Entrega** | `Generated` |

### Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil técnico de supervisión y calidad autorizado con Permiso DB ID 99,
* **Quiero:** Disponer en la columna ACCIÓN de la grilla de validación de dos botones de inspección especializados: (1) Botón de ícono "$" para abrir el modal "AUDITORÍA DE PARTIDAS PTR" (erradicando totalmente la palabra legacy "EDITAR" en To-Be) y consultar la tabla analítica "PTRs Asociadas" con 9 columnas destacando en amarillo las cantidades inicial y final; y (2) Botón de ícono de carpeta para abrir el modal "Evidencias" y descargar directamente los respaldos técnicos (informes de reflectometría, pruebas de enlace y panel fotográfico),
* **Para:** Constatar la conformidad física y económica de las labores ejecutadas en sala técnica, fiscalizar las variaciones de metrado preliquidadas frente a lo cotizado inicialmente, y respaldar documentalmente la viabilidad de la liquidación antes de dictaminar la obra, eliminando rótulos equívocos que sugieran edición transaccional.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Control de Acceso RBAC y Segregación SoD:** Acceso reservado exclusivamente a los 10 perfiles técnicos autorizados de Telefónica/Integratel con Permiso DB ID 99 (`DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_GESTOR` [145], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `CALIDAD_JEFE` [158], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]). Las empresas colaboradoras (EECC) tienen acceso bloqueado bajo segregación de funciones. En caso de intento no autorizado se deniega con HTTP 403. | `MSG-FIJ-754` |
| `RN-GLO-002` | Trazabilidad | **Integridad y Trazabilidad Transaccional:** Toda consulta de partidas y descarga de evidencias genera registro inmutable en los logs de auditoría pasiva, conservando marca temporal, usuario, Itemplan y código de PTR. | N/A |
| `RN-FIJ-001` | Integridad | **Validación de Itemplan y Estado Operativo:** Las órdenes y expedientes consultados deben pertenecer a obras en estado operativo `Pre Liquidado` en base de datos. | `MSG-FIJ-751` |
| `RN-FIJ-011` | Dominio | **Flujo Directo de Planta Interna PIN:** La auditoría comprende peticiones de trabajo (PTR) y entregables ejecutados en salas técnicas y centrales de Red Fija. | N/A |
| `RN-FIJ-015` | Segmentación | **Segmentación Estricta de Planta Interna:** Las partidas y evidencias pertenecen unívocamente al ámbito técnico de Planta Interna (`idTipoPlanta = 2`). | N/A |
| `RN-FIJ-017` | Integridad UI | **Carácter Informativo Pasivo y Erradicación del Rótulo "EDITAR":** En la arquitectura To-Be se elimina totalmente la palabra "EDITAR" tanto del título del modal (`AUDITORÍA DE PARTIDAS PTR`) como de la etiqueta del botón de acción (`Ver Partidas`). La funcionalidad es estrictamente de consulta y fiscalización pasiva, garantizando cero mutaciones en base de datos para evitar confusión operativa. | N/A |
| `RN-FIJ-019` | Calidad | **Auditoría Obligatoria de Metrados y Sustentos:** La inspección visual de las variaciones de metrado (`CANTIDAD INICIAL` vs `CANTIDAD FINAL` con fondo amarillo) y la descarga/verificación documental de evidencias son requisitos previos y obligatorios antes de dictaminar la obra (`HU-FIJ-254`). | `MSG-FIJ-755` |

### Mensajería Oficial Vinculada (SSOT)

* `MSG-FIJ-691` [Seguridad]: "Su sesión ha expirado, ingrese nuevamente al sistema."
* `MSG-FIJ-725` [Error / No Encontrado]: "El archivo de evidencia técnica no se encuentra disponible para descarga."
* `MSG-FIJ-751` [Informativo]: "No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados."
* `MSG-FIJ-754` [Seguridad]: "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."
* `MSG-FIJ-755` [Informativo]: "Partidas de la orden recuperadas satisfactoriamente para auditoría."

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2 (ABAC)

* **Scope OAuth2 Requerido:** `fija:validacion_pin:read`
* **Permiso DB Mapeado:** Permiso DB ID `99` (`Bandeja Validación PIN`)
* **Claims JWT Evaluados:**
  * `custom:segmento == "FIJA"`
  * `custom:modulo == "PLANTA_INTERNA"`
  * `custom:tipo_usuario == "INTERNO_TDP"`
* **Políticas SoD:** Si el usuario pertenece a una contrata (`custom:tipo_usuario == "EECC"` o role ID 127/107), el backend rechaza de forma inmediata la solicitud con HTTP 403 Forbidden (`MSG-FIJ-754`).

### 3.2 Contratos REST OpenAPI 3.0 (Spring Boot 3)

#### Endpoint 1: Consulta de Partidas de PTR para Auditoría

```http
GET /api/v1/fija/planta-interna/validaciones/{itemplan}/partidas
Authorization: Bearer <JWT>
Accept: application/json
```

* **Parámetros de Ruta:** `itemplan` (String, 10 caracteres, ej: `2026-01004523`).
* **Códigos de Respuesta:**
  * `200 OK`: Retorna `ConsultaPartidasPtrResponseDTO` con lista de PTRs y detalle de 9 columnas por actividad.
  * `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-691`).
  * `403 Forbidden`: Sin permiso DB 99 o usuario contrata EECC (`MSG-FIJ-754`).
  * `404 Not Found`: Itemplan no existe o no se encuentra en estado `Pre Liquidado`.

#### Endpoint 2: Consulta de Evidencias Técnicas

```http
GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias
Authorization: Bearer <JWT>
Accept: application/json
```

* **Parámetros de Ruta:** `itemplan` (String, 10 caracteres).
* **Códigos de Respuesta:**
  * `200 OK`: Retorna `List<EvidenciaTecnicaResponseDTO>` con metadatos de entregables asociados a la estación PIN.
  * `403 Forbidden`: Acceso no autorizado (`MSG-FIJ-754`).
  * `404 Not Found`: No existen evidencias vinculadas al expediente.

#### Endpoint 3: Generación de Presigned URL Segura de Descarga (AWS S3)

```http
GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias/{idEvidencia}/url-descarga
Authorization: Bearer <JWT>
Accept: application/json
```

* **Parámetros de Ruta:** `itemplan` (String), `idEvidencia` (Long).
* **Códigos de Respuesta:**
  * `200 OK`: Retorna `PresignedUrlResponseDTO` con URL prefirmada temporal (TTL 15 minutos).
  * `404 Not Found`: Archivo no localizado en S3 (`MSG-FIJ-725`).

### 3.3 Modelo Relacional y Persistencia (PostgreSQL Aurora Serverless v2)

Tablas principales involucradas en la consulta de auditoría pasiva:

* `planobra`: Maestro de expedientes de obra (campos clave: `itemplan`, `id_estado_plan`, `id_subproyecto`, `id_tipo_planta`).
* `po`: Peticiones de trabajo / órdenes asociadas a la obra (campos: `codigo_po`, `itemplan`, `costo_total`, `estado_po`).
* `detalle_po`: Desglose de actividades y partidas cotizadas/liquidadas (campos: `codigo_po`, `codigo_partida`, `cantidad_inicial`, `cantidad_final`, `costo_mo`, `costo_mat`, `total`).
* `partida`: Catálogo normalizado de actividades de Red Fija (campos: `codigo_partida`, `descripcion`, `precio_base`, `baremo`, `precio_kit`).
* `evidencia_obra`: Expedientes y entregables cargados por la EECC (campos: `id_evidencia`, `itemplan`, `estacion`, `nombre_archivo`, `s3_key`, `tipo_archivo`, `fecha_carga`).

### 3.4 Almacenamiento Documental y Eventos Asíncronos

* **AWS S3 Bucket:** `s3://integratel-fija-evidencias-prod/planta-interna/{itemplan}/`
* **Broker Apache Kafka (AWS MSK):** Registro pasivo en tópico `telecom.fija.auditoria.validacion.v1` con evento `AuditoriaConsultaPartidasEvent` para trazabilidad de fiscalización.

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-253 @smoke @partidas_audit
Escenario: Auditoría visual de partidas en modal sin término EDITAR (Solo Lectura)
  Dado que el gestor de Integratel con scope "fija:validacion_pin:read" visualiza una obra en estado "Pre Liquidado"
  Cuando hace clic en el ícono de dólar "$" de la columna ACCIÓN
  Entonces el sistema abre el diálogo modal "mdlConsultaPtr" con el título "AUDITORÍA DE PARTIDAS PTR"
  Y la interfaz no renderiza la palabra "EDITAR" ni en el título ni en ningún botón de acción
  Y visualiza el código de PTR "2026-2131300004" y el monto total liquidado "2,112.30"
  Y al presionar el botón de acción "Ver Partidas" despliega la tabla "PTRs Asociadas"
  Y las columnas "CANTIDAD INICIAL" y "CANTIDAD FINAL" se presentan destacadas con fondo amarillo sólido
  Y todos los campos de precios, baremos y cantidades permanecen en modo estrictamente de solo lectura sin posibilidad de mutación
  Y al hacer clic en "btnAceptarPartidas" el diálogo se cierra retornando a la grilla de validación.

@HU-FIJ-253 @happy_path @evidencias_download
Escenario: Consulta y descarga conforme de archivos de evidencia técnica
  Dado que el gestor pulsa el ícono de carpeta en la columna ACCIÓN de la grilla
  Cuando se despliega el diálogo modal "mdlEvidencias" con título "Evidencias"
  Entonces visualiza la tabla estructurada en 3 columnas: "NRO", "ESTACION" y "EVIDENCIA"
  Y la columna ESTACION muestra el identificador "PIN"
  Y la columna EVIDENCIA expone enlaces interactivos "Descargar Evidencia 1"
  Y al hacer clic en un enlace de descarga, el sistema genera la URL segura y descarga el archivo técnico al equipo local.

@HU-FIJ-253 @negative @missing_evidence
Escenario: Alerta visual ante archivo de evidencia técnica no disponible en repositorio
  Dado que el gestor hace clic en un enlace de descarga de evidencia cuyo archivo físico no existe en el almacenamiento
  Cuando el servidor responde HTTP 404 Not Found
  Entonces el frontend captura el error y despliega la notificación toast "MSG-FIJ-725"
  Y el diálogo modal "mdlEvidencias" permanece abierto permitiendo al usuario intentar la descarga de otros entregables.
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)

* **Tiempo de Respuesta (SLA):** Despliegue de modal de partidas y evidencias $< 300\text{ ms}$ en percentil 95 ($p95$). Generación de URL prefirmada S3 $< 200\text{ ms}$.
* **Concurrencia:** Soporte de hasta 100 consultas simultáneas de gestores TDP sin degradación de rendimiento sobre Aurora PostgreSQL.
* **Seguridad y Cifrado:** Transferencia cifrada vía TLS 1.3. Enlaces prefirmados S3 con firma SigV4 y expiración forzosa en 15 minutos (900 segundos).
* **Compatibilidad Visual:** Modales con diseño responsivo adaptable desde resoluciones de 1366x768 píxeles con desplazamiento horizontal en tablas de alta densidad.

### 5.2 Definición de Preparado (Definition of Ready - DoR)

* [x] Reglas de negocio catalogadas y validadas en SSOT (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-011`, `RN-FIJ-015`, `RN-FIJ-017`, `RN-FIJ-019`).
* [x] Flujo de procesos de referencia homologado en `02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md`.
* [x] Evidencias visuales reales de producción integradas y trazadas en `assets/`.
* [x] Contratos OpenAPI 3.0 definidos y alineados con las directivas CoE de Gobierno API.

### 5.3 Definición de Terminado (Definition of Done - DoD)

* [x] Pruebas unitarias backend (Spring Boot 3) y frontend (Angular 18+) con cobertura $\ge 85\%$.
* [x] Pruebas de integración para endpoints de consulta y servicio de generación de presigned URLs S3.
* [x] Verificación Poka-Yoke de erradicación total de la palabra "EDITAR" en todas las etiquetas y textos To-Be.
* [x] Escaneo estático de seguridad y calidad (SonarQube) sin vulnerabilidades críticas ni bloqueantes.
* [x] Validación y aprobación por el equipo de Analistas Funcionales de Integratel.
