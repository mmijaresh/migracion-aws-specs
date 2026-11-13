---
id: "HU-MAS-092"
title: "Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  endpoint: "/SolicitudOcBolsa/listar"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Filter Form / Dynamic Badges)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  analysis: 8.00
  development: 10.00
  architecture: 2.00
  testing: 4.00
  total: 24.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-092

## Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-092`
* **Título:** Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** Ninguno (Punto de entrada de contingencias presupuestales)
* **Estimación:** **8.00 Story Points** (24.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Analista GETEC (Finanzas / Gestión Económica) / Gestor Móvil Telefónica.
* **Quiero:** Acceder a una bandeja especializada para filtrar y consultar exclusivamente el universo de solicitudes de Orden de Compra en modalidad Grupal / Bolsa retenidas en quiebre presupuestal o administrativo (`flg_quiebre = 1`), visualizando de manera inmediata los motivos, justificaciones, fechas de desvío y métricas financieras de cada bolsa.
* **Para:** Identificar oportunamente las contingencias presupuestarias que impiden el avance hacia compras formales en SAP ERP, priorizando las bolsas con déficit de fondos para su regularización económica y posterior liberación transaccional.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre:read` (Permiso DB Legacy 453).
* **Claims Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`, `custom:permiso_quiebres_oc == "true"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Consola web interactiva en Angular 18+ con formulario reactivo de búsqueda multicriterio (`pnlFiltrosQuiebre`) con campos por Código de Solicitud (`txtFiltroSolicitud`), Itemplan Contenedor (`txtFiltroIpBolsa`) y Estado de Solicitud (`cboFiltroEstado`).
  * Consulta paginada serverSide que fuerza en la consulta de backend la condición de retención presupuestal activa (`flg_quiebre = 1`).
  * Despliegue de grilla tabular con 12 columnas informativas, formateo de moneda a 3 decimales (`es-PE`), destaque tipográfico del motivo de quiebre y badges dinámicos para Estado (`EN QUIEBRE`) y Tipo de Presupuesto (`CAPEX` / `OPEX`).
  * Habilitación de acciones por fila: "Liberar Solicitud" (`btnLiberarFila`, enlaza a `HU-MAS-094`), "Ver Hijos" (`btnVerHijosFila`, enlaza a `HU-MAS-093`) y "Ver Log" (`btnVerLogFila`).
  * Mensaje de cortesía ante cero resultados (`MSG-MAS-OCG-014`) y control de acceso estricto con redirección y aviso ante falta de privilegios (`MSG-MAS-OCG-003`).
* **Fuera del Alcance:**
  * Desglose jerárquico de obras hijas en ventana modal (atendido en `HU-MAS-093`).
  * Ejecución del dictamen de liberación transaccional (atendido en `HU-MAS-094`).
  * Gestión de órdenes de compra regulares no retenidas en quiebre (atendidas en `HU-MAS-088`).

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El dataset expone de forma diferenciada la naturaleza contable (`CAPEX` con badge azul u `OPEX` con badge verde) para orientar el análisis hacia elementos PEP o combinatorias CECO/Cuenta. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las filas corresponden estrictamente a contenedores macro de bolsa (`planobra_bolsa`), agrupando solidariamente a sus obras secundarias. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Costo Mínimo | Permite a GETEC cotejar el costo acumulado cotizado de la bolsa contra los saldos presupuestales disponibles en SAP ERP. |
| `RN-MAS-024` | Control de Quiebres en Circuitos Masivos de Compra | Las solicitudes presentes en esta consola (`flg_quiebre = 1`) quedan excluidas del procesamiento en Atención Masiva hasta su resolución formal. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Trazabilidad Inmutable | La consulta refleja exclusivamente expedientes con quiebre vigente y preserva la trazabilidad histórica de auditoría. |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT (Permiso 453) | Requiere sesión activa con el scope `mas_despliegue:solicitud_oc_grupal:quiebre:read`. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-092 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes de bolsa en quiebre presupuestal
  Dado que el Analista de GETEC cuenta con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:solicitud_oc_grupal:quiebre:read"
  Y existen solicitudes grupales con "flg_quiebre = 1" en el sistema
  Cuando accede a la ruta "/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal" y presiona "Consultar"
  Entonces el sistema ejecuta la consulta paginada serverSide con el parámetro "flg_quiebre = 1"
  Y despliega en "tblBandejaQuiebres" la grilla con las columnas "SOLICITUD", "ITEMPLAN GRUPAL", "MOTIVO QUIEBRE", "COMENTARIO QUIEBRE", "FECHA QUIEBRE", "PROVEEDOR", "CONTRATO MARCO", "# IP INDIVIDUALES", "COSTO TOTAL", "ESTADO" y "TIPO PRESUPUESTO"
  Y para cada fila se visualizan habilitados los botones "Liberar Solicitud", "Ver Hijos" y "Log de Movimientos"

@HU-MAS-092 @negative @security
Escenario: Bloqueo de acceso por ausencia de privilegios RBAC / OAuth2
  Dado que un usuario autenticado carece del scope "mas_despliegue:solicitud_oc_grupal:quiebre:read"
  Cuando intenta navegar directamente hacia la URL de la Bandeja de Quiebres
  Entonces el sistema intercepta la navegación mediante el guardia de seguridad
  Y bloquea el acceso mostrando la notificación oficial "MSG-MAS-OCG-003"
  Y redirige al usuario a la pantalla de login o página de inicio

@HU-MAS-092 @alternative @empty_results
Escenario: Consulta sin resultados coincidentes con los filtros aplicados
  Dado que el analista ingresa un código de solicitud inexistente en "txtFiltroSolicitud"
  Cuando hace clic en "Consultar"
  Entonces el sistema consulta el backend y retorna cero registros
  Y despliega en la grilla el mensaje "MSG-MAS-OCG-014" ("No se encontraron solicitudes de bolsa en situación de quiebre para los filtros aplicados.")
  Y oculta los controles de paginación interactiva

@HU-MAS-092 @alternative @clean_filters
Escenario: Restablecimiento y limpieza de filtros de búsqueda
  Dado que el analista tiene valores ingresados en los filtros de búsqueda
  Cuando hace clic en el botón "Limpiar Filtros" ("btnLimpiarFiltros")
  Entonces el sistema restablece todos los campos a su estado vacío inicial
  Y recarga automáticamente la grilla con el universo general de solicitudes en quiebre
```

---

## 4. Contratos de Datos y Especificación Técnica

### 4.1 Endpoint REST
* **Método y Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/search`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Request Body (`BusquedaSolicitudesQuiebreRequest`):**
  ```json
  {
    "codigoSolicitud": "SOL-BOL-2026-0001",
    "itemplanBolsa": "26-0110900010",
    "idEstado": null,
    "page": 0,
    "size": 10,
    "sortBy": "fechaQuiebre",
    "sortDirection": "DESC"
  }
  ```
* **Response Body (`PageResponse<SolicitudQuiebreItemResponse>`):**
  ```json
  {
    "content": [
      {
        "idSolicitud": 1045,
        "codigoSolicitud": "SOL-BOL-2026-0001",
        "itemplanBolsa": "26-0110900010",
        "idMotivoQuiebre": 42,
        "motivoQuiebreDescripcion": "DÉFICIT PRESUPUESTAL SAP PS",
        "comentarioQuiebre": "Saldo insuficiente en elemento PEP P-2026-FO-LIMA-01.",
        "fechaQuiebre": "2026-11-11T19:35:00Z",
        "usuarioQuiebre": "CARLOS.ALVARADO",
        "proveedor": "COBRA PERU S.A.",
        "contratoMarco": "CM-2024-FO-01",
        "hijosAprobados": 12,
        "totalHijos": 12,
        "costoTotal": 45280.500,
        "costoSap": null,
        "estadoSolicitud": "EN QUIEBRE",
        "tipoPresupuesto": "CAPEX"
      }
    ],
    "pageNumber": 0,
    "pageSize": 10,
    "totalElements": 1,
    "totalPages": 1,
    "last": true
  }
  ```

---

## 5. Matriz de Trazabilidad y Dependencias

* **Historias Antecesoras:** [`HU-MAS-091`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-091/HU-MAS-091.md) (Desvío Preventivo y Retención por Quiebre Presupuestal).
* **Historias Sucesoras Directas:**
  * [`HU-MAS-093`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-093/HU-MAS-093-input.md) (Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Quiebre).
  * [`HU-MAS-094`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-094/HU-MAS-094-input.md) (Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre).
* **Políticas Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`.

