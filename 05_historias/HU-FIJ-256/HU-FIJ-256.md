---
id: HU-FIJ-256
title: "Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-255
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-036
  - RN-FIJ-038
  - RN-GLO-006
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3 (Presigned URLs)"
last_updated: 2026-11-11
---

# HU-FIJ-256 — Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado para el alta de obras de Planta Interna (perfiles técnicos oficiales con Permiso DB ID 92: `TERRITORIO_INGENIERIA_PIN_GESTOR` [ID 144], `TERRITORIO_INGENIERIA_GESTOR` [ID 145], `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], `TERRITORIO_INGENIERIA_SOPORTE` [ID 126], `TERRITORIO_INGENIERIA_JEFE` [ID 132], `TI_SOPORTE` [ID 149], `DESPLIEGUE_APAGADOS_GESTOR` [ID 104], `MAYORISTA_GESTOR` [ID 113], `OYM_NORORIENTE_GESTOR` [ID 115], `CALIDAD_BUCLE_GESTOR` [ID 154], `CALIDAD_SBEFLM_GESTOR` [ID 155], `CALIDAD_BUCLE_GESTOR_APROBADOR` [ID 156], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [ID 157], `CALIDAD_JEFE` [ID 158]; o con Permiso REF-604 en modalidad sin restricción zonal).
* **Quiero:** Completar en el modal interactivo "AGREGAR PLAN OBRA" los parámetros técnicos del proyecto:
  1. Seleccionar la fase presupuestal (`cboFase`) y el mes previsto de ejecución (`cboMes`).
  2. Ingresar la sala, piso o ambiente físico en el campo obligatorio Lugar (`txtLugar`), detonando la concatenación reactiva inmediata en el campo de solo lectura Nombre del Plan (`txtNombrePlan`) bajo el formato `[Central] - [Lugar]`.
  3. Seleccionar la fecha de inicio (`dtpFechaInicio`) y obtener la fecha prevista de ejecución (`dtpFechaPrevistaFin`) precalculada automáticamente sumando los días del SLA normativo del subproyecto (SLA estándar de 30 días calendario o específico), permitiendo su ajuste manual fundamentado.
  4. Vincular opcionalmente un código referencial de Itemplan de Planta Externa (`txtItemplanPe`) y adjuntar la documentación técnica probatoria (`uplArchivoEvidencia`, archivos PDF, ZIP, XLSX, DWG hasta 10 MB) vía carga directa y segura con S3 Presigned URL.
  5. Contar con el control para cerrar o cancelar el formulario (`btnCloseModal`) restableciendo el estado sin persistencia en base de datos.
* **Para:** Estandarizar la identificación operativa del plan de obra, garantizar la programación temporal según los estándares normativos de SLA corporativo y conformar el expediente documental preliminar previo a la reserva de cupo y persistencia formal de la obra en el sistema.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-REGINDPI` (registro_individual_planta_interna.md), Hito 9.1 de Planta Interna (`/regindPI`).
* **Dentro del Alcance:**
  * Componentes UI para la captura técnica en `#modalRegistrarPlanobra`: `cboFase`, `cboMes`, `txtLugar`, `txtNombrePlan`, `dtpFechaInicio`, `dtpFechaPrevistaFin`, `txtItemplanPe`, `uplArchivoEvidencia`, y `btnCloseModal`.
  * Lógica reactiva de concatenación determinística en `txtNombrePlan` conforme a `RN-FIJ-036`: $\text{Nombre del Plan} = \text{[Central]} + \text{" - "} + \text{[Lugar]}$.
  * Proyección algorítmica de la fecha prevista de ejecución conforme a `RN-FIJ-038`: $\text{Fecha Prevista} = \text{Fecha Inicio} + \text{SLA Días}$ (SLA estándar de 30 días calendario) con despliegue de notificación informativa reactiva `MSG-FIJ-038B`.
  * Validación de fechas operativas: restricción de fechas retroactivas superiores a 30 días calendario respecto a la fecha actual y coherencia cronológica ($\text{Fecha Prevista} \ge \text{Fecha Inicio}$).
  * Carga y validación en staging de archivo técnico de sustento probatorio: validación de tamaño ($\le 10\text{ MB}$, `RN-GLO-006`), extensión autorizada y generación de S3 Presigned URL temporal (`RN-GLO-002`).
  * Botón de cierre y cancelación (`btnCloseModal`): restablece los formularios reactivos y aborta la transacción sin persistencia.
  * Botón "Save changes" (`btnSavePlanobra`): evalúa la completitud de los campos obligatorios técnicos previo al paso transaccional de cupo y persistencia definitiva.
* **Fuera del Alcance:**
  * Selección de Proyecto, Subproyecto, Central y resolución territorial de Zonal y EECC (cubiertos en `HU-FIJ-255`).
  * Validación bloqueante de cupo anual por subproyecto, correlativo de 10 dígitos e inserción transaccional definitiva en `planobra` (cubiertos en `HU-FIJ-257`).
  * Bandeja de cotización de obra PIN por parte de la contratista EECC (Hito 9.2, `HU-FIJ-243`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Acceso reservado a personal técnico autorizado de TDP con Permiso DB ID 92 (`fija:pin:gestor`) o Permiso REF-604 (`fija:pin:nacional`). Bloqueo absoluto a contratistas EECC por principio de Segregación de Funciones. | Seguridad / Bloqueante | `MSG-GLO-001` |
| `RN-GLO-002` | Integridad y Auditoría de Adjuntos | Todo archivo probatorio adjuntado debe validarse en servidor, calculando su hash SHA-256, verificando su firma MIME y almacenándose en staging temporal de S3 con metadata de usuario y marca de tiempo. | Auditoría / Integridad | `MSG-FIJ-9204` |
| `RN-FIJ-001` | Tipología Estricta PIN | Los parámetros técnicos capturados corresponden de forma inmutable a la tipología de Planta Interna (`idTipoPlanta = 2`), orientados a intervenciones físicas dentro de salas técnicas y recintos MDF. | Integridad de Dominio | — |
| `RN-FIJ-036` | Concatenación Determinística de Nombre de Plan | El campo `txtNombrePlan` se construye dinámicamente mediante la fórmula $\text{[Central]} + \text{" - "} + \text{[Lugar]}$. Es de solo lectura y se actualiza en tiempo real al ingresar caracteres en `txtLugar` (longitud máx. 100 caracteres). | Automatización de Formulario | — |
| `RN-FIJ-038` | Proyección Automática de Fecha por SLA | Al seleccionar `dtpFechaInicio`, el sistema consulta el plazo normativo del subproyecto (por defecto SLA estándar de 30 días calendario) y calcula $\text{dtpFechaPrevistaFin} = \text{dtpFechaInicio} + \text{SLA}$. Despliega alerta informativa `MSG-FIJ-038B`. | Lógica de Negocio / Temporal | `MSG-FIJ-038B` |
| `RN-GLO-006` | Estándar de Archivos y Límites de Carga | El componente de carga `uplArchivoEvidencia` admite exclusivamente archivos en formatos `.pdf`, `.zip`, `.xlsx`, `.dwg` con un tamaño máximo individual de 10 MB (10,485,760 bytes). | Validación de Infraestructura | `MSG-FIJ-9205` |

### Mensajería Oficial del Sistema
* `MSG-FIJ-038B`: *"Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."* (Notificación informativa reactiva tras el cálculo automático).
* `MSG-FIJ-9202`: *"Debe ingresar la fecha prevista de ejecución."* (Alerta de validación ante omisión de fecha prevista).
* `MSG-FIJ-9204`: *"Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador."* (Error en la persistencia o generación de URL firmada S3).
* `MSG-FIJ-9205`: *"El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido."* (Validación de tamaño o extensión de adjunto probatorio).
* `MSG-GLO-001`: *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."* (Falta de privilegios RBAC).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere Permiso DB ID 92 (`fija:pin:gestor`) o Permiso REF-604 (`fija:pin:nacional`). Token Bearer JWT validado con Spring Security OAuth2 Resource Server.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/fija/subproyectos/{idSubproyecto}/sla-normativo`: Consulta el plazo normativo en días calendario configurado para el subproyecto (Retorno: 200 OK con `{ idSubproyecto, diasSla, tipologia }` / 404 Not Found).
  * `POST /api/v1/fija/archivos/presigned-upload`: Genera una URL firmada de Amazon S3 (HTTP PUT) para carga directa de archivo probatorio desde el navegador cliente (Retorno: 200 OK con `{ uploadUrl, fileKey, tempFileId, expiresInSeconds }` / 400 Bad Request / 403 Forbidden).
  * `POST /api/v1/fija/planta-interna/validar-parametros-tecnicos`: Valida de forma integral los parámetros técnicos ingresados (fechas, concatenación, existencia de Itemplan PEX, archivo en staging) previo al guardado (Retorno: 200 OK con `{ valido: true }` / 422 Unprocessable Entity con detalle RFC 7807).
* **Modelo Relacional (DDL SQL):** Tablas impactadas:
  * `fija.subproyecto_sla`: Consulta del plazo SLA normativo por subproyecto.
  * `fija.archivo_adjunto_obra`: Registro preliminar de archivo de sustento en staging (`temp_file_id`, `s3_key`, `nombre_original`, `file_size`, `sha256_hash`, `content_type`, `usuario_creacion`).
  * `fija.planobra`: Campos preparados para persistencia en `HU-FIJ-257` (`lugar`, `nombre_plan`, `fecha_inicio`, `fecha_prev_ejec`, `itemplan_pe`, `fase_anual`, `mes_previsto`).
* **Almacenamiento de Objetos (Amazon S3):**
  * Bucket: `s3://telecom-fija-expedientes-prod/staging/pin/{yyyy}/{mm}/{tempFileId}/`
  * Cifrado: SSE-S3 / SSE-KMS con clave administrada por AWS.
  * Expiración de URL firmada: 15 minutos (900 segundos).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-256 @smoke @happy_path
Scenario: Concatenación reactiva de Lugar y Nombre del Plan
  Given que el Gestor TDP tiene desplegado el modal "AGREGAR PLAN OBRA" con la Central "AR1E - 15 DE ENERO" seleccionada
  When ingresa en el campo LUGAR el texto "SALA DE TRANSMISIÓN PISO 2"
  Then el campo NOMBRE DEL PLAN se actualiza en tiempo real con el valor "15 DE ENERO - SALA DE TRANSMISIÓN PISO 2"
  And el campo NOMBRE DEL PLAN permanece en modo de solo lectura sin permitir edición directa manual

@HU-FIJ-256 @happy_path
Scenario: Proyección automática de Fecha Prevista de Ejecución según SLA normativo de 30 días
  Given que el Gestor ha seleccionado un Subproyecto cuyo SLA normativo configurado es de 30 días calendario
  When selecciona en el calendario de FECHA DE INICIO la fecha "2026-11-10"
  Then el sistema proyecta y autocompleta en FECHA PREVISTA DE EJECUCIÓN la fecha "2026-12-10"
  And despliega la notificación informativa reactiva "MSG-FIJ-038B: Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."
  And mantiene el campo FECHA PREVISTA editable para ajustes manuales autorizados

@HU-FIJ-256 @validation @negative
Scenario: Rechazo de carga de archivo probatorio superior al límite de 10 MB
  Given que el Gestor se encuentra en la sección de CARGA DE ARCHIVO del modal
  When intenta seleccionar un archivo "Plano_Central_General.dwg" con un peso de 14.5 MB
  Then el sistema bloquea inmediatamente la subida antes del envío a la red
  And despliega la alerta visual "MSG-FIJ-9205: El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido."
  And no genera ninguna URL firmada en Amazon S3

@HU-FIJ-256 @validation @negative
Scenario: Validación bloqueante ante omisión de Fecha Prevista de Ejecución
  Given que el Gestor completó el campo LUGAR y la FECHA DE INICIO
  When borra el valor de FECHA PREVISTA DE EJECUCIÓN e intenta pulsar "Save changes"
  Then el sistema interrumpe la operación de guardado
  And marca el control en estado de error visual
  And despliega la alerta de validación "MSG-FIJ-9202: Debe ingresar la fecha prevista de ejecución."

@HU-FIJ-256 @happy_path
Scenario: Cierre del modal y cancelación de formulario sin persistencia
  Given que el Gestor completó datos técnicos parciales en el modal "AGREGAR PLAN OBRA"
  When pulsa el botón "Close" (#btnCloseModal)
  Then la ventana modal se cierra de forma inmediata
  And se restablece el estado de los controles reactivos a sus valores iniciales
  And no se registra ninguna inserción ni alteración en base de datos ni en Amazon S3
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Latencia y Rendimiento UI:**
  * Concatenación reactiva en tiempo real con latencia inferior a $16\text{ ms}$ ($60\text{ fps}$) mediante suscripciones desacopladas de Angular Reactive Forms.
  * Consulta del endpoint de SLA normativo en menos de $150\text{ ms}$ en percentil $p95$.
  * Generación de URL firmada S3 en menos de $200\text{ ms}$.
* **Seguridad de Archivos:** Validación estricta de encabezados mágicos (Magic Bytes) en backend para mitigar suplantación de extensiones MIME (`Content-Type Spoofing`).
* **Resiliencia:** Carga directa a S3 vía Presigned URL para evitar cuellos de botella en la memoria heap de los contenedores Spring Boot ECS Fargate.

### 5.2 Criterios de Preparación (Definition of Ready - DoR)
* [x] Catálogo de subproyectos con SLA normativo formalizado en base de datos.
* [x] Política IAM y bucket Amazon S3 configurado con CORS habilitado para cargas HTTP PUT desde el dominio web institucional.
* [x] Reglas de negocio `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-036`, `RN-FIJ-038` y `RN-GLO-006` validadas en el SSOT.

### 5.3 Criterios de Aceptación y Terminación (Definition of Done - DoD)
* [x] Cobertura de pruebas unitarias (Karma/Jasmine en Angular y JUnit 5 en Spring Boot) $\ge 85\%$.
* [x] Pruebas BDD Cucumber/Gherkin automatizadas y aprobadas en pipeline CI/CD.
* [x] Escaneo estático de código SonarQube sin vulnerabilidades (Quality Gate Passed, Security Hotspots = 0).
* [x] Verificación Poka-Yoke: cero tags HTML en Markdown, cero tabuladores, diagramas Mermaid con sintaxis estricta.
