---
id: HU-MAS-045
title: "Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
successor_stories:
  - "HU-MAS-044"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/openModalLiberarSol"
target_architecture:
  frontend: "Angular 18+ (Subcomponent / Reactive Selection Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-045 -- Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy:** `/getBandejaQuiebreOpex` (Permiso DB: `337`) $\longrightarrow$ `/openModalLiberarSol`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente reactivo y servicio REST de inspección presupuestal para consultar y seleccionar de forma unívoca y mutuamente excluyente las **combinatorias contables autorizadas** (Centro de Costos / CECO, Cuenta Contable, Área Funcional y Línea OPEX) para una obra en quiebre de gasto corriente. Diseñado como subcomponente modular dentro del modal de liberación (`HU-MAS-044`), proporciona a los Analistas de GETEC y Supervisores Financieros:
1. La consulta dinámica de combinatorias habilitadas para el subproyecto y la fase activa del Itemplan, aisladas estrictamente de elementos PEP de inversión (`RN-MAS-010`).
2. El cálculo en tiempo real del presupuesto asignado y del **saldo disponible proyectado** por Línea OPEX (`RN-MAS-022`), alertando visualmente en color verde si existe disponibilidad para amparar el costo requerido, o en rojo si resulta deficitario.
3. El soporte de selección unívoca en modo regular (`flg_reg_item_capex_opex != 2`) mediante casillas de verificación excluyentes con resaltado visual (`#aee4ae`), o la captura de campos libres cuando el subproyecto está tipificado con registro contable manual (`flg_reg_item_capex_opex == 2`).
4. La inhabilitación forzada de la opción de cambio de cuenta cuando la solicitud a liberar es de tipo certificación (`tipo_solicitud == 3`), garantizando que las liquidaciones mantengan su imputación original sin distorsiones en los cierres contables mensuales.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC o Supervisor Financiero OPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Consultar en tiempo real las combinatorias contables autorizadas para el Itemplan según su subproyecto y fase activa, visualizando el presupuesto y saldo disponible proyectado por Línea OPEX, y seleccionando de forma unívoca la estructura contable de reasignación (o ingresándola en modo manual).
* **Para:** Prevenir la imputación de gastos en líneas OPEX deficitarias o combinatorias no habilitadas por finanzas, asegurando la consistencia entre CECO, Cuenta, Área Funcional y Fase antes de confirmar la liberación de la compra.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Consulta operativa y selección de combinatorias contables.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Revisión de saldos proyectados y aprobación de reasignaciones.
* **Scope OAuth2 Requerido:**
  * `mas_despliegue:quiebres_opex:read_combinatorias`
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "OPEX"`

### 2.2 Reglas de Negocio Vinculadas
* `RN-MAS-010`: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX (combinatorias exclusivas de gasto corriente: CECO, Cuenta Contable, AF y Línea OPEX; prohíbe PEPs).
* `RN-MAS-022`: Disponibilidad Presupuestal OPEX (verificación de saldo disponible proyectado $\ge$ costo requerido).
* `RN-MAS-024`: Consistencia Contable OPEX y Unicidad de OC (las combinatorias deben pertenecer al catálogo activo de la fase de la obra en `subproyecto_lineaopex_combinatoria`).
* **Regla de Bloqueo en Certificación:** Si `tipo_solicitud == 3`, se inhabilita el cambio de cuenta contable forzando la opción "LIBERAR" y emitiendo el mensaje `MSG-MAS-INF-045`.
* `RN-GLO-001`: Secuencia Obligatoria de Estados del Itemplan e Integridad de Ciclo de Vida.
* `RN-GLO-002`: Prerrequisito de autenticación, rol activo RBAC y scope JWT.

### 2.3 Matriz de Mensajería Oficial (SSOT)
| Código Mensaje | Tipo | Texto Oficial | Disparador / Contexto |
|---|---|---|---|
| `MSG-MAS-SUC-045` | Éxito | `"Combinatorias autorizadas de Línea OPEX y saldos proyectados cargados exitosamente."` | Consulta ejecutada con datos satisfactorios. |
| `MSG-MAS-QBO-005` | Advertencia | `"Debe seleccionar una linea opex para guardar."` | El usuario intenta confirmar en modo manual sin seleccionar Línea OPEX. |
| `MSG-MAS-QBO-006` | Advertencia | `"No hay cuenta nueva a asignar."` | Modo regular con opción "CAMBIAR CUENTA" pero sin ninguna casilla marcada. |
| `MSG-MAS-QBO-007` | Advertencia | `"Solo se puede asignar una cuenta."` | Intento de selección múltiple (bloqueado por diseño reactivo). |
| `MSG-MAS-INF-045` | Informativo | `"Las solicitudes de certificación no permiten modificación de combinatoria contable."` | Se despliega en el modal cuando la solicitud es de certificación. |

---

## 3. Comportamiento de Interfaz y Criterios de Aceptación (BDD)

### 3.1 Componentes de Interfaz To-Be
* **`pnlCombinatoriasAutorizadas` (Panel Contenedor):** Contenedor reactivo que aloja la grilla de combinatorias regulares o el formulario manual.
* **`tblCombinatoriasOpex` (Grilla de Selección Regular):** Tabla con 8 columnas: CECO, Cuenta Contable, Área Funcional, Fase, Presupuesto, Disp. Proyectado, Línea OPEX y Selección.
* **`chkSeleccionarCombinatoria` (Checkbox Excluyente):** Casilla por fila que al marcarse desmarca automáticamente las demás y resalta la fila en color verde claro (`#aee4ae`).
* **`lblDispProyectadoFila` (Etiqueta de Saldo Proyectado):** Formateada en `S/ #,##0.00`, en color verde si ampara el costo o en rojo si resulta insuficiente.
* **`pnlModoManualContable` (Panel de Entrada Libre):** Activo solo si el subproyecto tiene `flg_reg_item_capex_opex == 2`, conteniendo `txtManualCeco`, `txtManualCuenta`, `txtManualAreaFuncional` y `cboManualLineaOpex`.
* **`spnCargandoCombinatorias` (Indicador de Progreso):** Spinner durante la llamada al servicio de combinatorias.

### 3.2 Escenarios BDD Gherkin

```gherkin
@HU-MAS-045 @smoke @happy_path
Escenario: Carga y selección unívoca de combinatoria contable OPEX en modo regular
  Dado que el analista abre el modal de liberación para una solicitud de creación OPEX de un subproyecto regular
  Cuando el subcomponente consulta las combinatorias autorizadas para el Itemplan
  Entonces renderiza la grilla con las columnas CECO, Cuenta, AF, Fase, Presupuesto, Disp. Proyectado y Línea OPEX
  Y cuando el usuario marca la casilla de verificación de la fila con CECO "PE102030" y Línea "MANTENIMIENTO_FO"
  Entonces dicha fila se resalta en verde
  Y se desmarcan automáticamente las demás filas de la grilla
  Y los datos contables quedan asociados al formulario de liberación

@HU-MAS-045 @negative @no_selection
Escenario: Bloqueo por confirmar cambio de cuenta sin seleccionar ninguna combinatoria
  Dado que el usuario tiene activo el modo cambiar cuenta en un subproyecto regular
  Cuando intenta confirmar la operación sin haber marcado ningún checkbox en la grilla
  Entonces el sistema detiene el avance
  Y muestra la alerta oficial "MSG-MAS-QBO-006"

@HU-MAS-045 @business_rule @certification_lock
Escenario: Inhabilitación automática de cambio de cuenta en solicitudes de certificación
  Dado que la solicitud a liberar es de tipo Certificación (tipo_solicitud == 3)
  Cuando se despliega el modal de liberación
  Entonces la opción "CAMBIAR CUENTA" queda oculta e inhabilitada
  Y se muestra el mensaje informativo "MSG-MAS-INF-045"
  Y el sistema fuerza la modalidad "LIBERAR" para preservar la imputación contable original
```

---

## 4. Arquitectura y Especificación Técnica Target

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `GET /api/v1/mas-despliegue/opex/quiebres/{itemplan}/combinatorias`
* **Path Parameters:**
  * `itemplan` (string, pattern: `^[0-9]{2}-[0-9]{10}$`)
* **Response DTO (`CombinatoriasOpexResponse`):**
  ```json
  {
    "itemplan": "26-0003322114",
    "subproyecto": "MANTENIMIENTO FO PLANTA EXTERNA",
    "faseActiva": 2026,
    "modoManual": false,
    "permiteCambioCuenta": true,
    "combinatorias": [
      {
        "idCombinatoria": 104,
        "ceco": "PE102030",
        "cuentaContable": "6220101000",
        "areaFuncional": "1001",
        "fase": 2026,
        "presupuesto": 150000.00,
        "disponibleProyectado": 45800.50,
        "idLineaOpex": 14,
        "denominacionLinea": "MANTENIMIENTO_FO",
        "tieneSaldoSuficiente": true
      },
      {
        "idCombinatoria": 105,
        "ceco": "PE102031",
        "cuentaContable": "6220102000",
        "areaFuncional": "1002",
        "fase": 2026,
        "presupuesto": 80000.00,
        "disponibleProyectado": 1200.00,
        "idLineaOpex": 15,
        "denominacionLinea": "EMERGENCIAS_RED",
        "tieneSaldoSuficiente": false
      }
    ]
  }
  ```

### 4.2 Modelo de Consulta en Aurora PostgreSQL
```sql
SELECT slo.id_combinatoria,
       slo.ceco,
       slo.cuenta_contable,
       slo.area_funcional,
       slo.fase,
       slo.monto_presupuesto,
       slo.monto_disponible_proyectado,
       lo.id_linea_opex,
       lo.denominacion_linea,
       (slo.monto_disponible_proyectado >= ocs.costo_unitario_oc) AS tiene_saldo_suficiente,
       sp.flg_reg_item_capex_opex
  FROM planobra po
  JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
  JOIN subproyecto_lineaopex_combinatoria slo 
    ON sp.id_subproyecto = slo.id_subproyecto 
   AND po.id_fase = slo.id_fase
  JOIN linea_opex lo ON slo.id_linea_opex = lo.id_linea_opex
  JOIN orden_compra_solicitud ocs 
    ON po.itemplan = ocs.itemplan 
   AND ocs.estado IN (1, 2)
 WHERE po.itemplan = :itemplan
   AND slo.estado_activo = TRUE
 ORDER BY slo.monto_disponible_proyectado DESC;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as "Analista GETEC / Finanzas"
    participant Modal as "Modal Liberar (Angular 18+)"
    participant SubComponent as "Subcomponente Combinatorias"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Analista->>Modal: "1. Abre modal de liberación para Itemplan"
    Modal->>SubComponent: "2. Inicializa subcomponente con Itemplan"
    SubComponent->>Gateway: "3. GET /api/v1/.../{itemplan}/combinatorias (Bearer JWT)"
    Gateway->>Gateway: "4. Valida JWT & scope 'mas_despliegue:quiebres_opex:read_combinatorias'"
    Gateway->>MS: "5. Reenvía petición"
    activate MS
    MS->>DB: "6. Consulta combinatorias autorizadas y saldos proyectados de la fase"
    DB-->>MS: "7. Dataset de combinatorias contables"
    MS-->>Gateway: "8. HTTP 200 OK (CombinatoriasOpexResponse)"
    deactivate MS
    Gateway-->>SubComponent: "9. HTTP 200 OK JSON"
    SubComponent->>SubComponent: "10. Renderiza tblCombinatoriasOpex con semáforo de saldos"
    Analista->>SubComponent: "11. Marca checkbox de combinatoria con saldo"
    SubComponent->>SubComponent: "12. Resalta fila en verde y desmarca las demás"
    SubComponent-->>Modal: "13. Emite evento con CECO, Cuenta, AF e idLineaOpex"
    Modal-->>Analista: "14. Formulario listo para confirmar liberación"
```

---

## 6. Trazabilidad y Dependencias
* **Historias Precedentes:** [`HU-MAS-043`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX).
* **Historias Sucesoras:** [`HU-MAS-044`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md) (Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE).
* **Matriz de Operaciones:** Consolidado en fila 46 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv).

