---
id: "HU-FIJ-295"
title: "Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-16"
---

# HU-FIJ-295 — Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO

> **Estado:** `Validado_Funcional`  
> **Dominio:** `fija` (Planta Interna — PIN) | **Épica:** `HL-133`  
> **Flujo Origen:** [`FL-FIJ-RT-GETCOTIZACIONPINSISEGO`](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md)  
> **Documentos Relacionados:** [HU-FIJ-295-funcional.md](HU-FIJ-295-funcional.md) | [HU-FIJ-295-tecnica.md](HU-FIJ-295-tecnica.md) | [Visor Funcional HTML](HU-FIJ-295-funcional.html) | [Visor Técnico HTML](HU-FIJ-295-tecnica.html)

---

## Sección 1: Historia de Usuario

| Atributo | Detalle |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-295` |
| **Módulo Funcional** | HubLean → Planta Interna (PIN) → `COTIZACIÓN SISEGO / PIN` (`/getCotizacionPinSisego`) |
| **Naturaleza Operativa** | Módulo **exclusivamente de consulta y trazabilidad (Solo Lectura)** |
| **Actores Autorizados** | Gestor de Integratel (TDP) (`DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) |
| **Scopes OAuth2** | `fija:pin_sisego:read` (TDP) / `fija:eecc_pin_sisego:read` (EECC) |

### Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o usuario de Empresa Colaboradora (EECC) autorizado en Planta Interna (PIN),
* **Quiero:** Acceder a la consola de solo lectura `COTIZACIÓN SISEGO / PIN`, filtrar las solicitudes recibidas desde Web Smart mediante los 4 selectores superiores (`SUB PROYECTO` cerrado a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`, `SITUACIÓN` con `PDT COTIZACIÓN` y `PDT APROBACIÓN`, `EECC` y `JEFATURA`) accionando el botón `CONSULTAR`, y auditar la grilla de 13 columnas con buscador dinámico, paginación configurable (`15`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación a `Excel` / `CSV`,
* **Para:** Monitorear con trazabilidad completa el estado de avance de las cotizaciones de Sisegos de Planta Interna —distinguiendo los registros en `PDT COTIZACIÓN` que aún no poseen `ITEMPLAN` de aquellos ya cotizados por un operador o `ROBOT COTIZACION`— sin exponer operaciones de cotización directa, aprobación ni rechazo desde esta bandeja.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición Lógica y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad / Bloqueante | **Inmutabilidad y Control RBAC:** Los códigos `CODIGO` (`CL-XXXXXX`), `SISEGO` e `ITEMPLAN` son de estricta solo lectura. El acceso exige autenticación JWT vigente y scope autorizado. | `MSG-FIJ-9210` / `MSG-FIJ-9211` |
| `RN-GLO-002` | Seguridad / Bloqueante | **Naturaleza Exclusiva de Consulta (Solo Lectura):** Habilita acceso dual (Gestor TDP y EECC) únicamente para consulta, trazabilidad y exportación. No permite cotizar, aprobar ni rechazar desde esta vista. | `MSG-FIJ-9211` |
| `RN-FIJ-001` | Negocio / Integridad | **Consistencia de Estado e ItemPlan:** En `PDT COTIZACIÓN` el registro proviene de Web Smart sin `ITEMPLAN`, sin `FECHA ENVIO COTIZACIÓN` y sin `USUARIO ENVIO COTIZACIÓN`. En `PDT APROBACION` y `APROBADO` exhibe `ITEMPLAN`, fecha de envío y usuario (`ROBOT COTIZACION` u operador). En `RECHAZADO` los campos de envío pueden figurar vacíos si el rechazo fue previo al envío de cotización. | `MSG-FIJ-9212` |
| `RN-FIJ-011` | Validación / Filtro | **Segmentación Comercial PIN:** El selector `cboSubProyecto` admite exclusivamente 3 categorías comerciales: `EMPRESAS`, `NEGOCIO` y `MAYORISTA`. | N/A |
| `RN-FIJ-013` | Integración | **Integridad de Trama Web Smart:** Preserva el código comercial `CL-` + 6 dígitos (`CODIGO`) y el código `SISEGO` recibidos de origen, tolerando celdas vacías en `TIPO SISEGO` e `ITEMPLAN` cuando corresponda. | N/A |
| `RN-FIJ-017` | Seguridad / ABAC | **Aislamiento por Empresa Colaboradora:** Si `custom:tipo_actor == "EECC"`, el backend fuerza el filtrado obligatorio por `custom:eecc_id` y fija el selector `cboEecc` en la interfaz para impedir visibilidad de otras contratistas. | `MSG-FIJ-9211` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-9210` [Seguridad]: `"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."`
* `MSG-FIJ-9211` [Seguridad]: `"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."`
* `MSG-FIJ-9212` [Informativo]: `"No se encontraron cotizaciones PIN - SISEGO que coincidan con los criterios seleccionados."`
* `MSG-FIJ-9214` [Error]: `"Ocurrió un error al exportar los registros de la bandeja. Intente nuevamente."`

---

## Sección 3: Especificación Técnica (Cloud Target AWS)

### 3.1 Seguridad, Roles y Scopes OAuth2 / ABAC
* **Scopes OAuth2:** `fija:pin_sisego:read` (TDP) | `fija:eecc_pin_sisego:read` (EECC).
* **Claims ABAC:** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`), `custom:eecc_id` (obligatorio para EECC).
* **Protección Frontend / Backend:** `PermissionGuard` + `*hasPermission` en Angular 18+; `@PreAuthorize` en Spring Boot 3.

### 3.2 Endpoints REST OpenAPI 3.0
* `GET /api/v1/fija/planta-interna/cotizaciones-sisego` — Consulta paginada y filtrada (`subProyecto`, `situacion`, `eeccId`, `jefatura`, `search`, `page`, `size`, `sort`).
* `GET /api/v1/fija/planta-interna/cotizaciones-sisego/catalogos` — Carga de catálogos de cabecera (`EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `PDT COTIZACIÓN`/`PDT APROBACIÓN`, EECC activas y Jefaturas).
* `GET /api/v1/fija/planta-interna/cotizaciones-sisego/export` — Exportación asíncrona/streaming en formato `XLSX` o `CSV` (`format=XLSX|CSV`).

### 3.3 Persistencia e Integraciones
* **Tablas PostgreSQL Aurora (Lectura):** `cotizacion_pin_sisego` (`LEFT JOIN` con `planobra` por `itemplan`), `subproyecto`, `central`, `empresacolab`, `jefatura_zonal`.
* **Origen de Datos Externo:** Ingesta previa desde **Web Smart** (trama `CODIGO` `CL-XXXXXX` + `SISEGO`).
* **Eventos Kafka (AWS MSK):** Operación de solo lectura; **no emite eventos de mutación de dominio**.

---

## Sección 4: Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-295 @smoke @happy_path
Característica: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO

  @smoke @happy_path
  Escenario: Consulta de solicitudes pendientes de cotización provenientes de Web Smart sin ItemPlan
    Dado que un Gestor de Integratel (TDP) con scope "fija:pin_sisego:read" accede a la Bandeja Cotización PIN - SISEGO
    Cuando selecciona "EMPRESAS" en "cboSubProyecto" y "PDT COTIZACIÓN" en "cboSituacion" y pulsa "btnConsultar"
    Entonces el sistema despliega "tblCotizacionPinSisego" con exactamente 13 columnas y paginación por defecto de "15 Registros"
    Y presenta las solicitudes en "PDT COTIZACIÓN" con su "CODIGO" ("CL-XXXXXX"), "SISEGO" y la columna "ITEMPLAN" vacía sin errores
    Y no habilita acciones de cotización, aprobación ni rechazo.

  @happy_path @eecc_isolation
  Escenario: Aislamiento por Empresa Colaboradora y visualización de cotizaciones enviadas
    Dado que un usuario EECC de "COBRA" con scope "fija:eecc_pin_sisego:read" consulta la bandeja con situación "PDT APROBACIÓN"
    Cuando el backend aplica el claim ABAC "custom:eecc_id"
    Entonces el sistema retorna únicamente registros asignados a "COBRA"
    Y muestra "ITEMPLAN", "FECHA ENVIO COTIZACIÓN" (YYYY-MM-DD HH:MM:SS), "USUARIO ENVIO COTIZACIÓN" (operador o "ROBOT COTIZACION") y "ESTADO".

  @negative @validation
  Escenario: Consulta sin resultados coincidentes y opciones cerradas de Subproyecto
    Dado que el usuario accede a la bandeja y verifica que "cboSubProyecto" ofrece únicamente "EMPRESAS", "NEGOCIO" y "MAYORISTA"
    Cuando consulta una combinación sin registros coincidentes
    Entonces el sistema limpia la grilla y muestra "MSG-FIJ-9212".

  @negative @security
  Escenario: Bloqueo de acceso a usuario sin scope autorizado
    Dado que un usuario autenticado carece de los scopes "fija:pin_sisego:read" y "fija:eecc_pin_sisego:read"
    Cuando intenta consultar la bandeja
    Entonces el backend retorna HTTP 403 Forbidden con el código "MSG-FIJ-9211".
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFRs)
* **Rendimiento:** Latencia p95 $\le$ `400 ms` en `GET /cotizaciones-sisego` mediante índices compuestos sobre `(estado, subproyecto_segmento, id_empresa_colab, jefatura)`.
* **Disponibilidad y Observabilidad:** Métricas Micrometer, trazabilidad OpenTelemetry y health checks `/actuator/health` (Readiness/Liveness).
* **Seguridad:** Validación JWT + ABAC en servidor (`custom:eecc_id`), prevención de inyección SQL vía JPA/Criteria parametrizado y sanitización contra CSV/Excel Formula Injection en exportaciones.
* **Portabilidad y Codificación:** Respuestas JSON y exportaciones CSV/XLSX estrictamente en UTF-8.

### 5.2 Criterios DoR y DoD
* **DoR (Cumplido):** Flujo origen [`cotizacion_pin_sisego.md`](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md) aprobado, captura real [Filtros y grilla principal.png](assets/Filtros%20y%20grilla%20principal.png) validada y contratos REST definidos.
* **DoD:** Implementación Angular 18+ y Spring Boot 3 con cobertura de pruebas unitarias e integración $\ge$ 80%, pruebas de aislamiento ABAC para EECC, exportación verificada sin errores de encoding y cero vulnerabilidades críticas en escaneo DevSecOps.
