---
id: "HU-FIJ-207"
title: "Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (liquiOpex)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Angular Material)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: "2026-12-02"
---

# HU-FIJ-207 — Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (`liquiOpex`)

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-207` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUIOPEX` ([gestion_vr-bandeja_aprobacion_opex.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_OPEX` (ID `296`, Padre `229`) |
| **Scope OAuth2** | `fija:opex:approve` |
| **Documentos Hermanos** | [HU-FIJ-207-funcional.md](HU-FIJ-207-funcional.md) \| [HU-FIJ-207-tecnica.md](HU-FIJ-207-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con permiso asignado para la gestión de proyectos OPEX,
* **Quiero:** Visualizar de manera centralizada la grilla interactiva de 14 columnas (iniciando con la columna normalizada "ACCIÓN" que contiene los accesos operativos para asignación de Vale de Reserva y descarga de evidencias de materiales en Excel) con todas las órdenes de trabajo (PTR/PO) de materiales pertenecientes a proyectos OPEX en estado estrictamente "Pre-aprobado" vinculadas a ItemPlans en cualquier estado operativo no posterior a "En Obra", aplicando filtros en tiempo real mediante el buscador dinámico, configurando el volumen de paginación y utilizando controles utilitarios de impresión y exportación,
* **Para:** Priorizar, auditar y fiscalizar de forma inmediata las órdenes de materiales que requieren aprobación financiera y técnica antes de su ejecución física en campo, evitando cuellos de botella en la asignación de recursos operativos.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Inmutabilidad de Identificadores y Secuencia de Estados:** Los códigos de ItemPlan y PTR/PO son inmutables durante la consulta. La bandeja recupera órdenes vinculadas a ItemPlans en cualquier estado operativo no posterior a "En Obra". | `MSG-FIJ-601` |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** Acceso restringido exclusivamente a usuarios autenticados con rol TDP y scope `fija:opex:approve`. Bloqueo perimetral estricto (HTTP 403) para Empresas Colaboradoras (`SOD-FIJ-001`). | `MSG-FIJ-607` |
| `RN-FIJ-001` | Bloqueante | **Validación de Itemplan y Estado Operativo:** La orden PTR/PO asociada debe encontrarse estrictamente en estado "Pre-aprobado" y el ItemPlan matriz en cualquier estado operativo no posterior a "En Obra" (no es obligatorio que el ItemPlan esté en "En Aprobación"; al pasar a "Pre-Liquidado" el sistema valida que no existan VR ni materiales pendientes). | N/A |
| `RN-FIJ-005` | Visualización | **Verificación y Reserva Presupuestal OPEX:** Solo se listan órdenes del tipo materiales (`MAT`) imputadas a bolsas financieras de gasto operativo (CECO, Cuenta Contable y Área Funcional). | N/A |

### Mensajería Oficial Vinculada
* `MSG-FIJ-601` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente."*
* `MSG-FIJ-607` [Seguridad]: *"Acceso denegado: El usuario no cuenta con atribuciones para operar la Bandeja de Aprobación OPEX."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:opex:approve`
* **Políticas SoD y ABAC:**
  * Si el usuario pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS` u homólogos), el API Gateway bloquea la petición con HTTP 403 Forbidden (`SOD-FIJ-001`).
  * Para gestores TDP, la consulta delimita territorialmente según el claim `custom:jefatura` (si aplica) o visualiza a nivel nacional.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
GET /api/v1/fija/gestion-vr/opex/aprobaciones/pendientes?search={termino}&page={page}&size={size}&sort={prop,dir}
Authorization: Bearer <JWT>
Accept: application/json
```

#### Parámetros de Consulta (Query Params)
* `search` *(opcional)*: Término de búsqueda rápida en cliente / servidor.
* `page` *(opcional, defecto: 0)*: Índice de página base 0.
* `size` *(opcional, defecto: 15)*: Tamaño de página (15, 30, 45, Todo).
* `sort` *(opcional, defecto: "itemplan,desc")*: Propiedad y sentido de ordenamiento.

#### Códigos de Respuesta HTTP
* `200 OK`: Retorna `PageResponseDTO<OpexAprobacionResumenDTO>` con los 14 atributos normalizados.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-601`).
* `403 Forbidden`: Ausencia de scope `fija:opex:approve` o intento de acceso desde contrata (`MSG-FIJ-607`).
* `500 Internal Server Error`: Falla transaccional en Aurora PostgreSQL.

### 3.3 Modelo de Datos Relacional (PostgreSQL Aurora)
* **Tablas Impactadas en Consulta:** `planobra`, `planobra_po`, `subproyecto`, `proyecto`, `empresacolab`, `estacion`, `fase`, `cuenta_opex_pex`.
* **Condición de Filtrado SQL:**
  ```sql
  WHERE po.estado_po = 2 
    AND p.idEstadoPlan NOT IN (/* Estados posteriores a En Obra: Pre-Liquidado, Terminado, Cerrado, Cancelado */)
    AND po.flg_tipo_area = 1
  ```

---

## Sección 4: Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-207 @smoke @happy_path
Escenario: Carga y renderizado exitoso de la grilla de aprobación OPEX con cabecera ACCIÓN
  Dado que un Gestor de Integratel (TDP) con permiso DB 296 y scope "fija:opex:approve" accede a la ruta "/liquiOpex"
  Cuando la bandeja finaliza su consulta asíncrona al backend
  Entonces el sistema renderiza la grilla "tblAprobacionOpex" con exactamente 14 columnas
  Y la primera columna se titula formalmente como "ACCIÓN" (sustituyendo la cabecera vacía del AS IS)
  Y cada fila presenta los dos botones operativos interactivos "btnAprobarVr" y "btnDescargarEvidencia"
  Y presenta las órdenes en estado estrictamente "Pre-aprobado" pertenecientes a ItemPlans en cualquier estado operativo no posterior a "En Obra"
  Y el selector "cboPaginacion" se inicializa en "15 Registros".

@HU-FIJ-207 @happy_path @search
Escenario: Filtrado en tiempo real con buscador dinámico
  Dado que la bandeja muestra múltiples registros en la grilla
  Cuando el gestor digita "26-00012345678" en el campo "txtBuscarRegistros"
  Entonces la tabla filtra de manera inmediata en memoria cliente mostrando únicamente las filas que coincidan con dicho ItemPlan
  Y recalcula el total de filas visibles.

@HU-FIJ-207 @negative @security
Escenario: Bloqueo de acceso perimetral para usuarios de contratas (EECC)
  Dado que un usuario perteneciente a una Empresa Colaboradora intenta ingresar a "/liquiOpex"
  Cuando el sistema valida sus credenciales y scopes JWT
  Entonces el API Gateway intercepta la petición retornando HTTP 403 Forbidden
  Y el frontend redirige a la vista de error mostrando el mensaje oficial "MSG-FIJ-607".

@HU-FIJ-207 @alternative @pagination
Escenario: Modificación del tamaño de página a renderizado completo
  Dado que el gestor visualiza la grilla paginada a 15 registros
  Cuando selecciona la opción "Todo" en el combo "cboPaginacion"
  Entonces la grilla expande la visualización renderizando la totalidad de registros coincidentes sin paginador.
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### Requisitos No Funcionales (NFR)
* **SLA de Rendimiento:** Tiempo de respuesta backend $< 300\text{ ms}$ en $p95$ para consultas paginadas de 15 a 45 registros.
* **Seguridad y SoD:** Cumplimiento de la política `SOD-FIJ-001` que prohíbe el acceso a usuarios de contratistas y perfiles deprecados.
* **Resiliencia UI:** Filtrado reactivo en cliente mediante operadores RxJS con `debounceTime(300)` para optimizar la CPU del navegador.

### Criterios de Aceptación de Preparación (DoR - Definition of Ready)
* [x] Insumo funcional revisado y catalogado en `04_borradores/HU-FIJ-207/HU-FIJ-207-input.md`.
* [x] Flujo de procesos de referencia validado en `02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md`.
* [x] Reglas de negocio catalogadas en `01_glosario/reglas_negocio/fija.md`.

### Criterios de Aceptación de Entrega (DoD - Definition of Done)
* [x] Suite completa generada: `HU-FIJ-207.md`, `HU-FIJ-207-funcional.md`, `HU-FIJ-207-funcional.html`, `HU-FIJ-207-tecnica.md` y `HU-FIJ-207-tecnica.html`.
* [x] Evidencias visuales copiadas localmente en `assets/`.
* [x] 100% de enlaces e imágenes verificados en rutas relativas portables.
* [x] Cero código HTML en documentos Markdown.
