---
id: "HU-FIJ-034"
title: "Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-033"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "AWS S3"
---

# HU-FIJ-034 — Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md)  
> **Documentos Relacionados:** [HU-FIJ-034-funcional.md](HU-FIJ-034-funcional.md) | [HU-FIJ-034-tecnica.md](HU-FIJ-034-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir el formulario de cotización individual (`FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`) desde un Sisego en estado `PDT COTIZACIÓN`, revisar la tabla inferior de detalle técnico de solo lectura (17 columnas), completar los 24 campos técnicos y económicos aplicando automáticamente las reglas de `¿EBC?`, campos bloqueados (`REQUIERE SEIA`, `REQUIERE APROBACION MML, MTC`), `REQUIERE APROBACION INC(PMA)` (cálculo de `105`/`210` días y recargo automático de `25,000` en zona rural), selección de una de las 13 opciones de `TIPO DISEÑO`, selector restringido a `0` en `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` y sumatoria automática en `COSTO TOTAL S./`, cargar los 3 archivos adjuntos obligatorios de hasta `40 MB` (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), registrar `COMENTARIO` y confirmar `"Sí, guardar los datos"` al pulsar `ENVIAR COTIZACION`,
* **Para:** Formalizar con precisión técnica, económica y documental la cotización individual del Sisego y enviarla a estado `PDT CONFIRMACIÓN` hacia la *Bandeja Validación Cotización Sisegos* del Gestor TDP antes de su transmisión a Web Smart.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Integridad]: Exige sesión activa y scope autorizado `fija:cotizacion_sisego:write` con coincidencia de `custom:eecc_id`. Los 17 campos de la tabla inferior `tblDetalleTecnicoSisego` y la cabecera `CL` son estrictamente inmutables y de solo lectura. Sesión caducada retorna `MSG-FIJ-761`; falta de permisos retorna `MSG-FIJ-762`.
* `RN-GLO-002` [Seguridad / SoD]: La EECC formula y envía la cotización; queda prohibida la auto-aprobación. El envío transiciona el expediente a `PDT CONFIRMACIÓN` para su revisión y dictamen exclusivo del Gestor TDP en la *Bandeja Validación Cotización Sisegos* (`/getBandejaValidCotizacion`).
* `RN-FIJ-001` [Transición / Bloqueante]: Solo se permite abrir, registrar y enviar cotizaciones para Sisegos cuyo estado vigente sea `PDT COTIZACIÓN`. Al confirmar `"Sí, guardar los datos"`, el registro pasa a `PDT CONFIRMACIÓN`, desaparece el control de edición en `HU-FIJ-033` y `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` permanecen vacías hasta la atención TDP.
* `RN-FIJ-002` [Integración / Flujo]: Ninguna cotización individual se transmite directamente a Web Smart desde este formulario; toda propuesta ingresa obligatoriamente a la *Bandeja Validación Cotización Sisegos*.
* `RN-FIJ-013` [Validación / Negocio]: `TIPO DISEÑO` exige seleccionar una de las 13 opciones oficiales (`AP`, `Creación AP`, `Traslado`, `Fibra Oscura`, `Clúster`, `Clúster de Edificio`, `Habilitación`, `Estudio de Campo`, `UM`, `UM Edificio`, `Obra Civil`, `Media Potencia`, `Estudio KTB`), gobernando variaciones posteriores del flujo (restricción de materiales del LMCM, licencias, presencia de fibra óptica o trabajo exclusivo de obra civil).
* `RN-FIJ-015` [Bloqueante]: Exige obligatoriamente los 3 archivos adjuntos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), cada uno con tamaño `<= 40 MB`. La ausencia de campos obligatorios o adjuntos retorna `MSG-FIJ-764`; exceder `40 MB` retorna `MSG-FIJ-768`.
* `RN-FIJ-017` [Seguridad / ABAC]: Impide que una EECC acceda, consulte o envíe cotizaciones para códigos `CL` asignados a otra contrata (`MSG-FIJ-762`).
* `RN-FIJ-019` [Cálculo / Bloqueante]: `REQUIERE APROBACION INC(PMA) = SI` ajusta `DURACIÓN (DÍAS)` a `105` y asigna `25,000` en `COSTO ADICIONALES ZONA RURAL S./`; `INC(PMA) = NO` asigna hasta `210` días y `0` de recargo rural. `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` solo admite el valor `0`. `REQUIERE SEIA` y `REQUIERE APROBACION MML, MTC` permanecen bloqueados. `COSTO TOTAL S./` se calcula automáticamente como `COSTO MANO DE OBRA + COSTO MATERIALES + COSTO OBRA CIVIL + COSTO ADICIONALES ZONA RURAL S./`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scope requerido: `SCOPE_fija:cotizacion_sisego:write` (perfil único autorizado `TERRITORIO_INGENIERIA_CONTRATAS`, ID `127`).
  * Claims evaluados en servidor: `custom:segmento == "FIJA"`, `custom:tipo_actor == "EECC"` y `custom:eecc_id == cotizacion.id_empresa_colab` (prevención OWASP API1 BOLA/IDOR y API5 BFLA).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}` — Carga ficha técnica de 17 columnas (solo lectura), catálogos del formulario (tipos de red, nodos MDF, estaciones base EBC, 13 tipos de diseño) y estado habilitado (`200 OK`, `401`, `403`, `404`, `409`).
  * `POST /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/adjuntos/presigned-url` — Emisión opcional de URL prefirmada S3 (recomendación CoE para archivos `<= 40 MB` con checksum SHA-256 y `SSE-S3`, superando el tope REST general de 25 MB) (`200 OK`, `400`, `403`, `409`).
  * `POST /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/enviar` — Envío transaccional `multipart/form-data` (o referencias S3 prefirmadas) con los 24 campos, recálculo autoritativo en backend de `duracionDias`, `costoAdicionalesZonaRural` y `costoTotal`, validación de 3 adjuntos `<= 40 MB` y transición ACID a `PDT CONFIRMACIÓN` (`200 OK`, `400`, `401`, `403`, `404`, `409`, `413`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_sisego` (actualización de costos y estado a `PDT CONFIRMACIÓN`), `fija.cotizacion_sisego_detalle` (24 campos técnicos/económicos), `fija.cotizacion_sisego_ficha_tecnica` (17 columnas inmutables), `fija.cotizacion_sisego_adjunto` (3 sustentos S3) y `fija.cotizacion_sisego_outbox` (patrón Transactional Outbox sobre Aurora Writer Endpoint).
* **Almacenamiento S3 y Eventos Asíncronos (Amazon MSK):**
  * Bucket `telecom-fija-cotizaciones-<env>-us-east-1` (Block Public Access, `SSE-S3`, claves con UUID no predecible y escaneo antimalware GuardDuty).
  * Publicación vía Transactional Outbox en tópico `fija.cotizacion.sisego-enviada.v1` (CloudEvents v1.0, DLT `fija.cotizacion.sisego-enviada.v1.dlt`) para sincronización con `HU-FIJ-033` y *Bandeja Validación Cotización Sisegos* (`HU-FIJ-037`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-034 @smoke @happy_path
Escenario: Registro y envío exitoso con regla INC(PMA)=SI, recálculo automático y 3 adjuntos válidos
  Dado que la EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" y scope "fija:cotizacion_sisego:write" abre "FORMULARIO - CL-480672 (SISEGO PRINCIPAL / RESPALDO)" desde un registro en "PDT COTIZACIÓN"
  Y visualiza la tabla técnica inferior "tblDetalleTecnicoSisego" con las 17 columnas en solo lectura
  Cuando selecciona "SI" en "cboRequiereAprobIncPma"
  Entonces "txtDuracionDias" se ajusta automáticamente a "105" y "txtCostoAdicionalesZonaRural" se autocompleta con "25,000"
  Cuando completa los campos obligatorios, selecciona una de las 13 opciones de "cboTipoDiseno", ingresa "COSTO OBRA CIVIL", "COSTO MATERIALES" y "COSTO MANO DE OBRA"
  Entonces "txtCostoTotal" suma automáticamente obra civil, materiales, mano de obra y "25,000" de zona rural
  Cuando adjunta "fupPerfil", "fupSisegoCotizado" y "fupRutasKmz" menores o iguales a 40 MB, pulsa "btnEnviarCotizacion" y confirma "Sí, guardar los datos"
  Entonces el sistema guarda la cotización, transiciona el estado a "PDT CONFIRMACIÓN", muestra "MSG-FIJ-770" y al pulsar "OK" redirige a la bandeja inicial.

@HU-FIJ-034 @negative @validation
Escenario: Bloqueo por archivo adjunto que supera 40 MB o ausencia de adjuntos obligatorios
  Dado que la EECC completa el formulario de cotización individual
  Cuando intenta cargar en "fupRutasKmz" un archivo de 45 MB
  Entonces el sistema rechaza el archivo y muestra "MSG-FIJ-768"
  Cuando intenta pulsar "btnEnviarCotizacion" sin haber adjuntado los 3 archivos obligatorios
  Entonces el sistema bloquea el envío y muestra "MSG-FIJ-764".

@HU-FIJ-034 @negative @business_rule
Escenario: Verificación de reglas automáticas INC(PMA)=NO, campos bloqueados y restricción de Expediente en 0
  Dado que la EECC abre el formulario de cotización individual
  Entonces los campos "cboRequiereSeia" y "txtRequiereAprobMmlMtc" se encuentran bloqueados automáticamente
  Y "cboCostoExpedienteEiaCiraPmea" solo permite seleccionar el valor "0"
  Cuando selecciona "NO" en "cboRequiereAprobIncPma"
  Entonces "txtDuracionDias" se ajusta hasta "210" días y "txtCostoAdicionalesZonaRural" no agrega el recargo de "25,000"
  Y si el usuario intenta enviar una cotización cuyo estado ya no es "PDT COTIZACIÓN" o pertenece a otra EECC, el backend rechaza la petición con HTTP 403 ("MSG-FIJ-762") o HTTP 409 según corresponda.

@HU-FIJ-034 @alternative @cancel
Escenario: Cancelación del diálogo de confirmación preservando el estado PDT COTIZACIÓN
  Dado que la EECC completó el formulario, adjuntó los 3 archivos obligatorios y pulsó "btnEnviarCotizacion"
  Cuando se despliega "dlgConfirmarEnvioCotizacion" ("MSG-FIJ-769") y el usuario presiona cancelar ("btnCancelarEnvio")
  Entonces el sistema cierra el diálogo sin enviar ni persistir la cotización
  Y mantiene el registro en estado "PDT COTIZACIÓN" permitiendo seguir editando el formulario.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Carga inicial del formulario (`GET /{codigoCl}`) $< 350\text{ ms}$ en $p95$; envío transaccional con 3 archivos de hasta `40 MB` c/u mediante subida streaming / S3 Presigned URLs $< 6\text{ s}$ (validación y persistencia DB $< 400\text{ ms}$ en $p95$).
* **Seguridad CoE:** Enforcing ABAC (`custom:eecc_id`) y prevención de *Mass Assignment* recalculando `COSTO TOTAL S./`, `COSTO ADICIONALES ZONA RURAL S./` y `DURACIÓN (DÍAS)` en el servidor; verificación de *magic bytes* / MIME y bloqueo de extensiones ejecutables (`.exe`, `.bat`, `.vbs`, `.cab`, `.scr`, `.ps1`, `.js`, `.sh`); almacenamiento en S3 privado con prefijos UUID; errores RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con las 4 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-013`, `RN-FIJ-015`, `RN-FIJ-017`, `RN-FIJ-019` y mensajes `MSG-FIJ-761`, `MSG-FIJ-762`, `MSG-FIJ-764`, `MSG-FIJ-768`, `MSG-FIJ-769`, `MSG-FIJ-770` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, verificación de recálculo autoritativo y bloqueo de concurrencia optimista, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
