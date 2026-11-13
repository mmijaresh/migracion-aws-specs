---
id: HU-MAS-043
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-016"
  - "HU-MAS-029"
successor_stories:
  - "HU-MAS-044"
  - "HU-MAS-045"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/getBandejaSolOpexRobotDespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Angular Material Data Tables)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-043 -- Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy:** `/getBandejaQuiebreOpex` (Permiso DB: `337`) $\longrightarrow$ `/getBandejaSolOpexRobotDespliegue`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la consola unificada de monitoreo, consulta reactiva y filtrado multicriterio para solicitudes de **Orden de Compra bajo gasto corriente (OPEX)** retenidas en la **Bandeja de Quiebres Presupuestales** (`flg_presupuesto_oc IN (1, 2, 3)`). Proporciona a los Analistas de GETEC y Supervisores Financieros una herramienta de auditoría de 26 columnas que expone la imputación contable específica de gasto operativo (Centro de Costos / CECO, Cuenta Contable, Área Funcional y Línea OPEX), aislando estrictamente la lógica de elementos PEP propios de proyectos de capital (CAPEX) conforme a `RN-MAS-010`. La bandeja incorpora gobernanza de datos B2B por perfilamiento ABAC (`RN-GLO-002`), cálculo en tiempo real de saldos proyectados de Línea OPEX (`RN-MAS-022`) y la habilitación contextual de acciones resolutivas (liberación con reasignación contable, rollback a pre-liquidación o cancelación administrativa) para destrabar la atención en SAP sin retrasar los cierres contables mensuales.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC o Supervisor Financiero OPEX (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
* **Quiero:** Consultar y filtrar las solicitudes de compra OPEX retenidas por quiebre de fondos (segmentando por Gerencia, Promotor y Responsable), visualizando la combinatoria contable completa (CECO, Cuenta, Área Funcional y Línea OPEX) y el motivo de quiebre oficial.
* **Para:** Identificar con precisión las obras con déficit en su asignación de gasto operativo o desalineaciones contables, priorizando su regularización presupuestal o devolución operativa sin frenar los procesos de atención de compras en SAP.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Consulta operativa, filtrado multicriterio y preparación de resoluciones de quiebre OPEX.
  * `ROLE_SUPERVISOR_FINANZAS`: Supervisión financiera, consulta global y habilitación de liberaciones administrativas.
  * `ROLE_GESTOR_INTEGRATEL`: Consulta informativa de solo lectura para seguimiento de expedientes.
* **Scope OAuth2 Requerido:**
  * `mas_despliegue:quiebres_opex:read`
* **Políticas de Control de Acceso Basadas en Atributos (ABAC):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "OPEX"`
  * `custom:b2b_access`:
    * `VIEW_ONLY_B2B`: El selector `cboFiltroPromotor` se fija de forma automática con el promotor B2B asignado al usuario y se inhabilita para prevenir consultas fuera de su ámbito comercial.
    * `VIEW_ALL_DATA_EXCEPT_B2B`: El catálogo del selector `cboFiltroPromotor` excluye automáticamente a todos los promotores categorizados como B2B.

### 2.2 Reglas de Negocio Vinculadas
* `RN-MAS-003`: Datos Mandatorios para Atención de Creación de OC (asegura la consistencia de los datos para la posterior atención en SAP).
* `RN-MAS-010`: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX (gobierna exclusivamente gasto operativo: CECO, Cuenta Contable, Área Funcional y Línea OPEX; prohíbe PEPs).
* `RN-MAS-022`: Disponibilidad Presupuestal OPEX (valida saldos disponibles proyectados frente al costo de la solicitud).
* `RN-MAS-024`: Consistencia Contable OPEX y Unicidad de OC (`flg_presupuesto_oc IN (1,2,3)` bloquea la obra hasta su liberación formal).
* `RN-MAS-028`: Bifurcación de Solicitudes y Derivación a Quiebres (pausa operativa en bandeja de quiebres hasta dictamen resolutivo).
* `RN-GLO-001`: Secuencia Obligatoria de Estados del Itemplan e Integridad de Ciclo de Vida.
* `RN-GLO-002`: Prerrequisito de autenticación, rol activo RBAC y scope JWT.

### 2.3 Matriz de Mensajería Oficial (SSOT)
| Código Mensaje | Tipo | Texto Oficial | Disparador / Contexto |
|---|---|---|---|
| `MSG-MAS-SUC-043` | Éxito | `"Bandeja de solicitudes en quiebre OPEX consultada exitosamente. Se encontraron {total} registros."` | Consulta ejecutada con resultados satisfactorios. |
| `MSG-MAS-QBO-001` | Error / Sesión | `"Su sesión ha expirado, ingrese nuevamente al sistema."` | Token JWT expirado o inválido. |
| `MSG-MAS-QBO-002` | Error / Acceso | `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres OPEX."` | Usuario sin scope `mas_despliegue:quiebres_opex:read`. |
| `MSG-MAS-ERR-001` | Informativo | `"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."` | Búsqueda sin coincidencias en base de datos. |

---

## 3. Comportamiento de Interfaz y Criterios de Aceptación (BDD)

### 3.1 Componentes de Interfaz To-Be
* **`pnlFiltrosQuiebreOpex` (Panel de Filtros):** Contenedor superior con diseño en cuadrícula responsiva que aloja los selectores de búsqueda.
* **`cboFiltroGerencia` (Selector Desplegable):** Permite filtrar por Gerencia de operaciones.
* **`cboFiltroPromotor` (Selector Desplegable):** Filtrado por promotor comercial, condicionado por atributos ABAC de seguridad B2B.
* **`cboFiltroResponsable` (Selector Desplegable):** Filtrado por gestor o responsable del Itemplan con búsqueda predictiva.
* **`btnMostrarBandeja` (Botón Principal):** Transmite los parámetros de búsqueda y activa `spnCargandoBandejaOpex`.
* **`tblSolicitudesQuiebreOpex` (Grilla de 26 Columnas):** MatTable con paginación (10, 25, 50, 100), ordenamiento por cabecera y visualización estructurada de CECO, Cuenta, Área Funcional, Línea OPEX e importes.
* **Acciones por Fila:**
  * `icnAccionLiberarOpex`: Abre el diálogo modal de liberación y selección de combinatoria contable (`HU-MAS-044`).
  * `icnAccionRollbackOpex`: Dispara el diálogo de devolución de obra a pre-liquidado (`HU-MAS-046`).
  * `icnAccionDescargarActaOpex`: Abre en nueva pestaña el acta de certificación técnica en PDF.
  * `icnAccionLiberarAdmOpex`: Acción de liberación administrativa directa para supervisores autorizados (`HU-MAS-048`).

### 3.2 Escenarios BDD Gherkin

```gherkin
@HU-MAS-043 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes en quiebre OPEX sin filtros restrictivos
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:quiebres_opex:read" accede a la consola de quiebres OPEX
  Cuando pulsa sobre el botón "Mostrar Bandeja" sin seleccionar filtros
  Entonces el sistema consulta las obras con bandera de quiebre activa bajo modalidad OPEX
  Y renderiza la grilla de resultados con las 26 columnas de detalle operativo
  Y exhibe la Línea OPEX, Centro de Costos, Cuenta Contable y Área Funcional para cada registro
  Y despliega el mensaje de éxito "MSG-MAS-SUC-043"

@HU-MAS-043 @security @abac @b2b
Escenario: Restricción automática de filtro promotor para usuario con perfil exclusivo B2B
  Dado que el usuario autenticado posee el atributo de seguridad "VIEW_ONLY_B2B"
  Cuando se carga la interfaz de la bandeja de quiebres OPEX
  Entonces el selector "cboFiltroPromotor" se fija automáticamente con el promotor B2B correspondiente
  Y queda bloqueado en modo solo lectura impidiendo la selección de proyectos residenciales o masivos

@HU-MAS-043 @negative @no_results
Escenario: Consulta de quiebres OPEX sin registros coincidentes
  Dado que el usuario aplica filtros por una Gerencia y Promotor que no registran obras en quiebre
  Cuando presiona "Mostrar Bandeja"
  Entonces el sistema retorna una lista vacía
  Y despliega en la grilla el mensaje "MSG-MAS-ERR-001" sin generar errores de interfaz

@HU-MAS-043 @security @unauthorized
Escenario: Intento de acceso sin permisos suficientes
  Dado que un usuario sin el rol ni el scope "mas_despliegue:quiebres_opex:read" intenta acceder a la ruta de quiebres OPEX
  Cuando el enrutador de Angular o el backend procesa la solicitud
  Entonces el sistema bloquea el acceso con código HTTP 403 Forbidden
  Y redirige a la pantalla de acceso denegado mostrando el mensaje "MSG-MAS-QBO-002"
```

---

## 4. Arquitectura y Especificación Técnica Target

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `GET /api/v1/mas-despliegue/opex/quiebres`
* **Query Parameters:**
  * `idGerencia` (opcional, integer)
  * `idPromotor` (opcional, integer)
  * `idResponsable` (opcional, integer)
  * `page` (default: 0, integer)
  * `size` (default: 25, integer)
  * `sort` (default: "fechaQuiebre,desc", string)
* **Response DTO (`PageResponse<SolicitudQuiebreOpexDto>`):**
  ```json
  {
    "content": [
      {
        "itemplan": "26-0009988112",
        "codigoSolicitud": "SOL-OPX-2026-00192",
        "fechaQuiebre": "2026-11-10T09:30:00Z",
        "gestor": "INTEGRATEL",
        "responsable": "ALVARADO, CARLOS",
        "usuarioQuiebre": "SISTEMA_ROBOT",
        "tipoTransaccion": "CREACION_OC",
        "estadoSolicitud": "PENDIENTE_OC",
        "gerencia": "GERENCIA DESPLIEGUE MOVIL",
        "promotor": "PROMOTOR_B2B_LIMA",
        "proyecto": "PROYECTO FIBRA EMPRESARIAL",
        "subproyecto": "FTTH B2B URBANO",
        "cm": "CM-SUR-01",
        "eecc": "COBRA PERU S.A.",
        "ordenCompra": null,
        "importeOc": 15420.50,
        "importeFinal": 15420.50,
        "lineaOpex": "L-OPX-FTTH-2026",
        "ceco": "PE100458",
        "cuentaContable": "63110020",
        "areaFuncional": "AF_OPERACIONAL",
        "motivoQuiebre": "SIN SALDO LINEA OPEX",
        "comentario": "Costo de solicitud supera saldo disponible proyectado",
        "ultimaFechaRegistroRobot": "2026-11-10T09:30:15Z",
        "motivoRobot": "DEFICIT_PRESUPUESTAL_OPEX",
        "tieneActaPdf": false,
        "flgPresupuestoOc": 1
      }
    ],
    "page": 0,
    "size": 25,
    "totalElements": 1,
    "totalPages": 1,
    "last": true
  }
  ```

### 4.2 Modelo de Consulta y Persistencia en Aurora PostgreSQL
La consulta se ejecuta sobre una vista indexada o query relacional optimizada en **Amazon Aurora PostgreSQL**:
```sql
SELECT po.itemplan,
       ocs.codigo_solicitud,
       ocs.fecha_quiebre,
       po.gestor,
       u.nombre_completo AS responsable,
       ocs.usuario_quiebre,
       ocs.tipo_solicitud,
       ep.estado_plan_desc,
       g.gerencia_desc,
       p.promotor_desc,
       pry.proyecto_desc,
       sp.subproyecto_desc,
       po.codigo_cm,
       ec.empresa_colab_desc,
       po.orden_compra,
       ocs.costo_unitario_oc,
       ocs.costo_final_transaccion,
       lo.denominacion_linea AS linea_opex,
       cc.codigo_ceco,
       cc.cuenta_contable,
       cc.area_funcional,
       mq.descripcion_motivo,
       ocs.comentario_quiebre,
       ocs.fecha_registro_robot,
       ocs.motivo_robot,
       po.flg_presupuesto_oc
  FROM planobra po
  JOIN orden_compra_solicitud ocs ON po.itemplan = ocs.itemplan
  JOIN estado_plan ep ON po.id_estado_plan = ep.id_estado_plan
  JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
  JOIN proyecto pry ON sp.id_proyecto = pry.id_proyecto
  JOIN empresa_colaboradora ec ON po.id_empresa_colab = ec.id_empresa_colab
  LEFT JOIN configuracion_contable_opex cc ON po.id_subproyecto = cc.id_subproyecto
  LEFT JOIN linea_opex lo ON cc.id_linea_opex = lo.id_linea_opex
  LEFT JOIN gerencia g ON sp.id_gerencia = g.id_gerencia
  LEFT JOIN promotor p ON po.id_promotor = p.id_promotor
  LEFT JOIN usuario u ON po.id_usuario_responsable = u.id_usuario
  LEFT JOIN motivo_quiebre mq ON ocs.id_motivo_quiebre = mq.id_motivo_quiebre
 WHERE po.flg_presupuesto_oc IN (1, 2, 3)
   AND pry.tipo_financiamiento = 'OPEX'
   AND (:idGerencia IS NULL OR sp.id_gerencia = :idGerencia)
   AND (:idPromotor IS NULL OR po.id_promotor = :idPromotor)
   AND (:idResponsable IS NULL OR po.id_usuario_responsable = :idResponsable)
 ORDER BY ocs.fecha_quiebre DESC;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as "Analista GETEC / Supervisor Finanzas"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Analista->>UI: "1. Accede a Bandeja Quiebres OPEX (/quiebres-opex)"
    UI->>Gateway: "2. GET /api/v1/mas-despliegue/catalogos/quiebres-opex (Bearer JWT)"
    Gateway->>Gateway: "3. Valida JWT & scope 'mas_despliegue:quiebres_opex:read'"
    Gateway->>MS: "4. Solicita catálogos con claims ABAC del usuario"
    MS->>DB: "5. Carga Gerencias, Promotores y Responsables"
    DB-->>MS: "6. Retorna catálogos"
    MS-->>UI: "7. Catálogos cargados (Aplica filtro B2B si corresponde)"
    
    Analista->>UI: "8. Selecciona filtros y pulsa 'Mostrar Bandeja'"
    UI->>UI: "9. Activa spinner de carga spnCargandoBandejaOpex"
    UI->>Gateway: "10. GET /api/v1/mas-despliegue/opex/quiebres?params... (Bearer JWT)"
    Gateway->>MS: "11. Reenvía consulta parametrizada"
    MS->>DB: "12. Consulta solicitudes en quiebre OPEX con 26 columnas contables"
    DB-->>MS: "13. Dataset relacional paginado"
    MS-->>Gateway: "14. HTTP 200 OK (PageResponse<SolicitudQuiebreOpexDto>)"
    Gateway-->>UI: "15. HTTP 200 OK JSON"
    UI->>UI: "16. Renderiza grilla tblSolicitudesQuiebreOpex y desactiva spinner"
    UI-->>Analista: "17. Muestra resultados y toast MSG-MAS-SUC-043"
```

---

## 6. Trazabilidad y Dependencias
* **Historias Precedentes:**
  * [`HU-MAS-016`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-016/HU-MAS-016.md): Validación y Aprobación Técnica de Obras y Liquidaciones OPEX.
  * [`HU-MAS-029`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-029/HU-MAS-029.md): Bandeja de Consulta y Gestión de Solicitudes de Orden de Compra OPEX.
* **Historias Sucesoras:**
  * [`HU-MAS-044`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md): Dictamen de Liberación Presupuestal y Reasignación Contable OPEX.
  * [`HU-MAS-045`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045.md): Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX.
* **Matriz de Operaciones:** Consolidado en fila 44 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv).

