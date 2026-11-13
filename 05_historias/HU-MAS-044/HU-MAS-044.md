---
id: HU-MAS-044
title: "Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
  - "HU-MAS-045"
successor_stories:
  - "HU-MAS-046"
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
  endpoint: "/liberarSolicitudOpexRobotRPADespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialogs)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-044 -- Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy:** `/getBandejaQuiebreOpex` (Permiso DB: `337`) $\longrightarrow$ `/liberarSolicitudOpexRobotRPADespliegue`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el servicio transaccional y la experiencia de usuario para emitir el dictamen resolutivo de liberación presupuestal para solicitudes de **Orden de Compra bajo gasto corriente (OPEX)** retenidas en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2, 3)`). Permite a los Analistas de GETEC y Supervisores Financieros evaluar la solicitud y determinar la modalidad de salida:
1. **Modalidad "SOLO LIBERAR":** Mantiene la combinatoria contable preexistente cuando se confirma la inyección o rebalanceo de fondos en la Línea OPEX actual (`RN-MAS-022`).
2. **Modalidad "CAMBIAR CUENTA":** Permite seleccionar una nueva combinatoria contable autorizada para el subproyecto (Centro de Costos / CECO, Cuenta Contable, Área Funcional y Línea OPEX) con saldo proyectado suficiente (`RN-MAS-010`). En solicitudes de certificación (`tipo_solicitud == 3`), esta modalidad se restringe automáticamente por consistencia contable.
3. **Resolución Automática SBE:** Si la obra corresponde a un contrato marco **SBE** (`id_contrato_padre = 1`), el sistema consulta obligatoriamente el catálogo maestro `cuenta_x_producto` para resolver e imputar el código de producto homólogo en SAP. Si no existe correlación, la transacción se aborta con el mensaje de bloqueo `MSG-MAS-QBO-010`.
4. **Mutación Atómica y Auditoría:** Actualiza de forma indivisible la solicitud, asienta `planobra.flg_presupuesto_oc = NULL` y `planobra.flg_liberacion = 1` (`RN-MAS-024`), y registra la traza inmutable en `log_bandeja_quiebre` (`RN-MAS-028`, `RN-GLO-001`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC o Supervisor Financiero OPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una solicitud en quiebre presupuestal OPEX y dictaminar su liberación (manteniendo la cuenta o reasignando una nueva combinatoria contable con saldo disponible), resolviendo automáticamente el producto contable en contratos SBE.
* **Para:** Restablecer la continuidad operativa de la compra corriente en SAP ERP, asegurar la correcta imputación en el centro de costos operativo y evitar inconsistencias en la facturación y pago a empresas colaboradoras.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Evaluación operativa y emisión de dictamen de liberación.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Aprobación y visado de reasignaciones contables de gasto corriente.
* **Scope OAuth2 Requerido:**
  * `mas_despliegue:quiebres_opex:liberar`
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "OPEX"`

### 2.2 Reglas de Negocio Vinculadas
* `RN-MAS-003`: Datos Mandatorios para Atención de Creación de OC (conciliación previa a SAP).
* `RN-MAS-010`: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX (CECO, Cuenta Contable, Área Funcional y Línea OPEX; prohibido elementos PEP).
* `RN-MAS-022`: Disponibilidad Presupuestal OPEX (saldo proyectado $\ge$ costo requerido).
* `RN-MAS-024`: Consistencia Contable OPEX y Unicidad de OC (`flg_presupuesto_oc = NULL`, `flg_liberacion = 1`).
* **Regla de Vinculación SBE:** Si `id_contrato_padre = 1`, se resuelve obligatoriamente `cuenta_x_producto.id_producto`. Si no existe homólogo, la transacción se interrumpe emitiendo `MSG-MAS-QBO-010`.
* `RN-MAS-028`: Bifurcación de Solicitudes y Derivación a Quiebres (auditoría con tipo `'LIBERADO'`).
* `RN-GLO-001`: Secuencia Obligatoria de Estados del Itemplan e Integridad de Ciclo de Vida.
* `RN-GLO-002`: Prerrequisito de autenticación, rol activo RBAC y scope JWT.

### 2.3 Matriz de Mensajería Oficial (SSOT)
| Código Mensaje | Tipo | Texto Oficial | Disparador / Contexto |
|---|---|---|---|
| `MSG-MAS-SUC-044` | Éxito | `"La solicitud {codigoSolicitud} de la obra {itemplan} ha sido liberada exitosamente."` | Liberación transaccional confirmada en base de datos. |
| `MSG-MAS-QBO-003` | Advertencia | `"Debe seleccionar una acción para guardar."` | El analista intenta confirmar sin marcar opción en el grupo de radio buttons. |
| `MSG-MAS-QBO-004` | Advertencia | `"Debe ingresar una cuenta, CECO y área funcional para guardar."` | Opción "CAMBIAR CUENTA" marcada pero campos contables incompletos. |
| `MSG-MAS-QBO-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Identificador de solicitud inexistente o desincronizado. |
| `MSG-MAS-QBO-010` | Error / Bloqueo | `"No se encontró el id producto asociado a la cuenta."` | Contrato SBE sin correlación en catálogo maestro `cuenta_x_producto`. |
| `MSG-MAS-CNF-044` | Confirmación | `"¿Está seguro de proceder con la liberación de la solicitud OPEX {codigoSolicitud} bajo la modalidad seleccionada?"` | Diálogo modal previo al envío transaccional. |

---

## 3. Comportamiento de Interfaz y Criterios de Aceptación (BDD)

### 3.1 Componentes de Interfaz To-Be
* **`mdlLiberarSolicitudOpex` (Modal Dialog):** Contenedor principal centrado (650px de ancho) con bloqueo de fondo.
* **`rdoModalidadLiberarOpex` (Grupo de Radio Buttons):**
  * `rdoOpcionCambiarCuentaOpex`: Etiqueta "CAMBIAR CUENTA" (valor `'S'`). Habilita la selección de nueva combinatoria contable. Oculto si la solicitud es de certificación (`tipo_solicitud == 3`).
  * `rdoOpcionSoloLiberarOpex`: Etiqueta "LIBERAR" (valor `'P'`). Mantiene la combinatoria existente. Marcado por defecto en certificaciones.
* **`pnlCuentaContableOpex` (Panel Condicional):** Expande la combinatoria contable seleccionada desde el subcomponente (`HU-MAS-045`).
* **`btnAceptarLiberarOpex` (Botón Principal):** Dispara la mutación atómica, muestra `spnProcesandoLiberacionOpex` y bloquea la interfaz.
* **`btnCancelarLiberarOpex` (Botón Secundario):** Cierra el modal sin alterar datos.

### 3.2 Escenarios BDD Gherkin

```gherkin
@HU-MAS-044 @smoke @happy_path
Escenario: Liberación exitosa de solicitud OPEX con reasignación de combinatoria contable
  Dado que la solicitud "2026-07-00321" de la obra "26-0003322114" está en quiebre OPEX por falta de saldo en Línea OPEX
  Y el analista autenticado con scope "mas_despliegue:quiebres_opex:liberar" abre el modal de liberación
  Cuando selecciona la opción "CAMBIAR CUENTA"
  Y asocia la combinatoria válida con CECO "PE102030", Cuenta "6220101000", AF "1001" y Línea OPEX "MANTENIMIENTO_FO"
  Y presiona el botón "Aceptar"
  Entonces el backend actualiza la solicitud de compra con la nueva estructura contable
  Y limpia la bandera "flg_presupuesto_oc = NULL" y setea "flg_liberacion = 1" en el plan de obra
  Y registra la traza de auditoría con tipo "LIBERADO"
  Y cierra el modal emitiendo la notificación de éxito "MSG-MAS-SUC-044"

@HU-MAS-044 @happy_path @sbe_mapping
Escenario: Resolución automática de id_producto para obra con contrato padre SBE
  Dado que la obra pertenece al contrato padre SBE (id_contrato_padre = 1)
  Cuando el analista confirma el cambio de cuenta contable a "6220103000"
  Entonces el backend consulta la tabla "cuenta_x_producto"
  Y obtiene el código de producto homólogo "5000045046" asignándolo a la solicitud
  Y completa la transacción exitosamente

@HU-MAS-044 @negative @sbe_mapping_error
Escenario: Bloqueo de liberación en contrato SBE por cuenta sin producto homólogo
  Dado que la obra pertenece a un contrato padre SBE
  Cuando el analista ingresa una cuenta contable que no existe en el catálogo maestro "cuenta_x_producto"
  Entonces el sistema interrumpe la transacción en base de datos
  Y retorna el mensaje de error "MSG-MAS-QBO-010" impidiendo la liberación

@HU-MAS-044 @alternative @cancel
Escenario: Cancelación de la acción de liberación en el modal
  Dado que el analista abrió el modal de liberación OPEX
  Cuando pulsa el botón "Cancelar"
  Entonces el diálogo modal se cierra sin persistir cambios en base de datos
```

---

## 4. Arquitectura y Especificación Técnica Target

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `POST /api/v1/mas-despliegue/opex/quiebres/liberar`
* **Request DTO (`LiberarSolicitudOpexRequest`):**
  ```json
  {
    "codigoSolicitud": "2026-07-00321",
    "itemplan": "26-0003322114",
    "accion": "CAMBIAR_CUENTA",
    "ceco": "PE102030",
    "cuentaContable": "6220101000",
    "areaFuncional": "1001",
    "idLineaOpex": 14
  }
  ```
* **Response DTO (`LiberarSolicitudOpexResponse`):**
  ```json
  {
    "codigoSolicitud": "2026-07-00321",
    "itemplan": "26-0003322114",
    "estadoLiberacion": "LIBERADO",
    "modalidad": "CAMBIAR_CUENTA",
    "idProductoHomologo": "5000045046",
    "flgPresupuestoOcLimpio": true,
    "timestamp": "2026-11-11T15:15:00Z",
    "mensaje": "La solicitud 2026-07-00321 de la obra 26-0003322114 ha sido liberada exitosamente."
  }
  ```

### 4.2 Modelo de Datos y Transaccionalidad ACID
La operación se encapsula bajo `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)`:
```sql
BEGIN;
-- 1. Bloqueo pesimista del registro del Itemplan
SELECT * FROM planobra WHERE itemplan = :itemplan FOR UPDATE;

-- 2. Si aplica cambio de cuenta y contrato padre es SBE (id_contrato_padre = 1), resolver id_producto
-- SELECT id_producto FROM cuenta_x_producto WHERE cuenta_contable = :cuentaContable;

-- 3. Actualizar la solicitud de compra con la nueva imputación
UPDATE orden_compra_solicitud
   SET ceco = COALESCE(:ceco, ceco),
       cuenta_contable = COALESCE(:cuentaContable, cuenta_contable),
       area_funcional = COALESCE(:areaFuncional, area_funcional),
       id_linea_opex = COALESCE(:idLineaOpex, id_linea_opex),
       id_producto = :idProductoHomologo,
       fecha_modificacion = CURRENT_TIMESTAMP,
       usuario_modificacion = :usuarioAuditoria
 WHERE codigo_solicitud = :codigoSolicitud;

-- 4. Limpiar bandera de quiebre y marcar liberación en planobra (RN-MAS-024)
UPDATE planobra
   SET flg_presupuesto_oc = NULL,
       flg_liberacion = 1,
       fecha_modificacion = CURRENT_TIMESTAMP,
       usuario_modificacion = :usuarioAuditoria
 WHERE itemplan = :itemplan;

-- 5. Registrar traza inmutable en log_bandeja_quiebre (RN-MAS-028)
INSERT INTO log_bandeja_quiebre (
    itemplan, codigo_solicitud, tipo_liberacion, modulo,
    ceco, cuenta_contable, area_funcional, id_linea_opex,
    usuario_registro, fecha_registro
) VALUES (
    :itemplan, :codigoSolicitud, 'LIBERADO', 'MAS DESPLIEGUE OPEX',
    :ceco, :cuentaContable, :areaFuncional, :idLineaOpex,
    :usuarioAuditoria, CURRENT_TIMESTAMP
);
COMMIT;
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

    Analista->>UI: "1. Clic en 'Liberar Solicitud' (icnAccionLiberarOpex)"
    UI-->>Analista: "2. Despliega modal de liberación (mdlLiberarSolicitudOpex)"
    Analista->>UI: "3. Selecciona 'CAMBIAR CUENTA', asocia combinatoria y pulsa Aceptar"
    UI->>UI: "4. Activa spinner spnProcesandoLiberacionOpex"
    UI->>Gateway: "5. POST /api/v1/mas-despliegue/opex/quiebres/liberar (JSON + JWT)"
    Gateway->>Gateway: "6. Valida token y scope 'mas_despliegue:quiebres_opex:liberar'"
    Gateway->>MS: "7. Reenvía petición con claims verificados"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "8. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE"
    opt Es Contrato Padre SBE (id_contrato_padre = 1)
        MS->>DB: "9. SELECT id_producto FROM cuenta_x_producto WHERE cuenta = ?"
        alt Cuenta sin homólogo
            DB-->>MS: "10. Retorna null"
            MS-->>Gateway: "11. HTTP 400 Bad Request (MSG-MAS-QBO-010)"
            Gateway-->>UI: "12. Muestra error y cancela"
        end
    end
    MS->>DB: "13. UPDATE orden_compra_solicitud (imputación contable + id_producto)"
    MS->>DB: "14. UPDATE planobra SET flg_presupuesto_oc = NULL, flg_liberacion = 1"
    MS->>DB: "15. INSERT INTO log_bandeja_quiebre (auditoría inmutable)"
    DB-->>MS: "16. Confirmación de transacción (COMMIT)"
    deactivate MS

    MS-->>Gateway: "17. HTTP 200 OK (LiberarSolicitudOpexResponse)"
    Gateway-->>UI: "18. HTTP 200 OK JSON"
    UI-->>Analista: "19. Cierra modal, remueve fila y muestra MSG-MAS-SUC-044"
```

---

## 6. Trazabilidad y Dependencias
* **Historias Precedentes:**
  * [`HU-MAS-043`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md): Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX.
  * [`HU-MAS-045`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045.md): Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX.
* **Historias Sucesoras:**
  * [`HU-MAS-046`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-046/HU-MAS-046.md): Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado.
* **Matriz de Operaciones:** Consolidado en fila 45 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv).

