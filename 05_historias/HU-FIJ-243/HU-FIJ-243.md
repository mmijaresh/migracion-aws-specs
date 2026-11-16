---
id: HU-FIJ-243
title: "Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md"
parent_epic: "HL-133"
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-017
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
  object_storage: "Amazon S3"
  event_broker: "Apache Kafka (AWS MSK)"
---

# HU-FIJ-243 -- Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Operador de Empresa Colaboradora (EECC) o Gestor de Redes e Ingeniería de Integratel (TDP) autorizado con Permiso DB ID 96 (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`).
* **Quiero:** Acceder a la bandeja de cotización de Planta Interna (`/bandejaCotizacion`), aplicar criterios de búsqueda mediante 4 filtros selectivos superiores (Subproyecto, Zonal, Mes Previsto de Ejecución, Usuario) y un buscador reactivo en tiempo real con debounce de 300 ms, y visualizar la grilla paginada a 15 registros por vista que expone la columna inicial de Evidencia (archivo preliminar de alta), 11 columnas con cabecera técnica y la columna final VER LOG con ícono de lupa, contando con aislamiento estricto por contrata para usuarios de EECC.
* **Para:** Identificar de manera ágil y ordenada las obras de Planta Interna pendientes de formulación económica, descargar oportunamente los archivos de sustento técnico preliminar cargados en el alta y contar con un punto de acceso centralizado para auditar el historial de la obra o registrar partidas de cotización en la estación técnica PIN.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Bloqueante]: Control de Acceso RBAC y Segregación de Roles. El acceso a la Bandeja de Cotización PIN exige contar obligatoriamente con el Permiso DB ID 96 (`Bandeja Cotización PIN`) y el scope OAuth2 `fija:cotizacion_pin:read`. En caso contrario, el sistema bloquea el ingreso y emite `MSG-FIJ-722`. Si el token caduca, emite `MSG-FIJ-691`.
* `RN-GLO-002` [Validación]: Integridad y Trazabilidad Transaccional. Las consultas a la bandeja y descargas de sustentos técnicos preservan la estampa de auditoría (usuario, rol, dirección IP, fecha/hora) y no modifican el estado transaccional del expediente de obra.
* `RN-FIJ-001` [Validación]: Validación de Itemplan y Estado Operativo. La bandeja lista exclusivamente expedientes en estado operativo apto para formulación o re-cotización presupuestal (`PRE-DISEÑO` [`ID 1`], o `DISEÑO` [`ID 2`] con cotización/PTR rechazada desde la Bandeja de Aprobación PIN).
* `RN-FIJ-011` [Validación]: Flujo Directo de Planta Interna PIN. Las obras catalogadas bajo la estación PIN corresponden a infraestructura interna de central y no demandan tramitación de licencias municipales de vía pública; al recibir cotización y aprobación avanzan directamente a la solicitud de pedido de Orden de Compra (OC).
* `RN-FIJ-017` [Bloqueante]: Aislamiento Territorial y Seguridad por Contrata (ABAC). Cuando el usuario autenticado pertenece a una Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]), el backend aplica automáticamente la restricción `eecc_id = token.getClaim("eecc_id")`. Si un operador de EECC no posee contrata asociada en sus claims, se deniega la consulta con `MSG-FIJ-721`.
* `RN-FIJ-020` [Transición]: Enlace Bidireccional con Detalle de Obra. El código de Itemplan desplegado en la grilla actúa como hipervínculo interactivo hacia la consola de Detalle de Obra (`/detalleIP?item=[CÓDIGO_ITEMPLAN]`), habilitando la transición operativa para el registro de partidas en la estación técnica PIN (`HU-FIJ-245`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (OAuth2 / ABAC):**
  * Scope JWT requerido: `fija:cotizacion_pin:read` (homologado con Permiso DB ID 96).
  * Perfiles autorizados: `TERRITORIO_INGENIERIA_CONTRATAS` (127), `TERRITORIO_INGENIERIA_PIN_GESTOR` (144), `TERRITORIO_INGENIERIA_GESTOR` (145), `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `TERRITORIO_INGENIERIA_JEFE` (132), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149).
  * Aislamiento por Contrata: El backend extrae el claim `custom:eecc_id` del token JWT; si está presente, inyecta el filtro obligatorio `WHERE po.id_empresa_colab = :eeccId`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/cotizaciones`: Retorna el conjunto paginado de obras con filtros dinámicos (Subproyecto, Zonal, Mes Previsto, Usuario, Buscador) y metadatos de evidencia preliminar.
  * `GET /api/v1/fija/planta-interna/cotizaciones/catalogos-filtros`: Retorna listas de subproyectos, zonales, meses y gestores para los selectores superiores.
  * `GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/evidencia-url`: Genera URL prefirmada de lectura (Presigned S3 URL) con TTL de 15 minutos para descarga segura del archivo de sustento técnico preliminar.
* **Modelo Relacional (DDL PostgreSQL):**
  * Tablas impactadas: `fija_planta_interna.planobra`, `fija_catalogo.subproyecto`, `fija_catalogo.central`, `fija_catalogo.zonal`, `fija_catalogo.empresa_colaboradora`, `fija_catalogo.usuario`, `fija_planta_interna.evidencia_alta_pin`.
  * Índices B-Tree: `idx_planobra_pin_eecc_estado` en `(id_empresa_colab, id_estado_plan)` y `idx_planobra_pin_subproy_zonal` en `(id_subproyecto, id_zonal)`.
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `fija.planta_interna.cotizaciones.v1`
  * Evento: `com.telecom.fija.pin.cotizacion.consultada` (registro de auditoría de accesos y descargas de evidencia).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-243 @smoke @happy_path
Escenario: Carga inicial de la bandeja y despliegue de columnas con aislamiento de contrata
  Dado que el usuario de la EECC "DOMINION" autenticado con Permiso DB ID 96 accede a "/bandejaCotizacion"
  Cuando el sistema resuelve las credenciales del token JWT
  Entonces filtra mandatoriamente las obras asignadas a la empresa colaboradora "DOMINION"
  Y renderiza la grilla "tblBandejaCotizacionPin" configurada a 15 registros por vista
  Y despliega la columna inicial "Evidencia" y las 11 columnas con cabecera técnica:
    | ITEMPLAN | PROYECTO | SUBPROYECTO | NOMBRE | MDF/NODO | ZONAL | EECC | FEC. INICIO | FEC. PREV. EJECUCION | ESTADO | ADELANTO FEC |
  Y presenta la columna final "VER LOG" conteniendo un botón interactivo con ícono de lupa
  Y muestra el código de cada Itemplan formateado como hipervínculo hacia "/detalleIP".

@HU-FIJ-243 @happy_path @download
Escenario: Descarga exitosa de archivo de evidencia preliminar desde la primera columna
  Dado que el usuario visualiza en la grilla el Itemplan "26-9913427334" que posee archivo de sustento técnico preliminar
  Cuando hace clic sobre el ícono de documento en la columna "Evidencia"
  Entonces el sistema solicita una URL prefirmada al microservicio de almacenamiento Amazon S3
  Y dispara la descarga del archivo en el navegador web del usuario sin recargar la página ni perder los filtros.

@HU-FIJ-243 @negative @validation
Escenario: Búsqueda reactiva con filtros sin registros coincidentes
  Dado que el gestor aplica el filtro de Subproyecto "APAGADOS 2026" y Zonal "AREQUIPA"
  Cuando no existen obras de Planta Interna que satisfagan los criterios combinados
  Entonces la grilla oculta las filas de datos
  Y despliega el mensaje informativo "MSG-FIJ-723": "No se encontraron obras de Planta Interna que coincidan con los filtros aplicados."

@HU-FIJ-243 @negative @security
Escenario: Bloqueo de acceso por token carente de Permiso DB ID 96
  Dado que un usuario sin Permiso DB ID 96 ni scope "fija:cotizacion_pin:read" intenta acceder a "/bandejaCotizacion"
  Cuando el interceptor de seguridad evalúa los privilegios
  Entonces deniega el acceso a la vista con código de error HTTP 403 Forbidden
  Y despliega la alerta de seguridad "MSG-FIJ-722": "Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta backend para la consulta paginada $\le 250\text{ ms}$ en $p95$. Generación de URL prefirmada S3 $\le 150\text{ ms}$. Operador debounce en buscador rápido fijado en $300\text{ ms}$ para optimización de renderizado en cliente.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración backend (Spring Boot / MockMvc / Testcontainers) $\ge 85\%$; pruebas de componentes Angular 18+ (Jasmine / Karma) $\ge 85\%$.
* **DoR Checklist (Definition of Ready):**
  - [x] Reglas de negocio oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-011`, `RN-FIJ-017` y `RN-FIJ-020` homologadas en SSOT.
  - [x] Matriz de perfiles RBAC (9 perfiles técnicos) y contrato OAuth2 definidos.
  - [x] Flujo de procesos `FL-FIJ-RT-BANDEJACOTIZACION` aprobado y alineado.
  - [x] Contratos OpenAPI 3.0, modelo relacional DDL y eventos Kafka documentados.
* **DoD Checklist (Definition of Done):**
  - [ ] Interfaz reactiva Angular 18+ con 4 filtros superiores, buscador reactivo, paginador a 15 registros y tabla interactiva implementada.
  - [ ] Aislamiento ABAC por `eecc_id` validado rigurosamente en pruebas unitarias e integración.
  - [ ] Generación y descarga de archivos de sustento técnico vía presigned URLs Amazon S3 probada.
  - [ ] Calidad de código validada mediante SonarQube con 0 vulnerabilidades (Quality Gate Passed) y desplegado en ambiente de Staging.
