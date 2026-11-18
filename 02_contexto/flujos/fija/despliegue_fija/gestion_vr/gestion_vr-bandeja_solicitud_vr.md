---
flow_id: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
name: "Flujo Oficial de Proceso: Bandeja de Solicitud VR (getBandejaSolicitudVr)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-290"
    - "HU-FIJ-291"
legacy_trace:
  route: "getBandejaSolicitudVr"
  permission_db_id: 128
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_bandeja_solicitud_vr.php"
  view: "views/vf_liquidacion/v_bandeja_solicitud_vr.php"
  comment: "Bandeja de atención, consulta y validación de solicitudes de Vale de Reserva (VR)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-032"
  - "RN-FIJ-033"
  - "RN-FIJ-035"
---

# Flujo Oficial de Proceso: Bandeja de Solicitud VR (`getBandejaSolicitudVr`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Propósito Operativo:** Administrar la supervisión, filtrado, auditoría de partidas y validación o rechazo de solicitudes de Vale de Reserva (VR) de adición y devolución de materiales generadas por empresas colaboradoras o gestores de obra, asegurando la actualización del estado de atención de la obra, el recálculo presupuestal y la interoperabilidad con robots RPA de abastecimiento.  
> **Ruta Canónica de Entrada:** `getBandejaSolicitudVr` (Permiso DB: `128` - Bandeja Solicitud VR, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Permitir a los analistas de liquidación examinar los requerimientos de adición o devolución de materiales vinculados a vales de reserva de obras en curso, garantizando la verificación técnica de cantidades frente a kits autorizados, dictamen a nivel de partida individual y recálculo presupuestal de la orden de pedido.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Validador de Liquidación | Gestor de Obra / EECC | HubLean Core Engine | Repositorio Base de Datos |
|---|:---:|:---:|:---:|:---:|
| **1. Filtrado y supervisión de solicitudes VR** | **R** | I | **A** | C |
| **2. Inspección de materiales en modal (#modalCheck)** | **R** | C | **A** | I |
| **3. Dictamen de aprobación o rechazo de partida** | **A** | I | **R** | C |
| **4. Actualización atómica de orden y auditoría** | I | I | **A** | **R** |

*Leyenda: R: Responsable ejecutor | A: Aprobador final | C: Consultado | I: Informado*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con sesión activa y autenticada (`RN-GLO-001`).
2. **Autorización RBAC:** Requiere perfil asignado con el identificador formal de permiso de bandeja de solicitud VR (`Permiso DB 128`, `RN-GLO-002`).
3. **Segregación SoD:** La empresa colaboradora que genera la solicitud en `getSolicitudVR` no puede auto-aprobarse en esta bandeja (`SOD-FIJ-001`).

### 2.2 Catálogos de Dominio y Mapeo de Parámetros
| Campo / Parámetro | Catálogo Origen | Tipo de Dato | Propósito Operacional |
|---|---|---|---|
| `cmbJefatura` | Catálogo Jefaturas SAP (`jefatura_sap`) | Numérico | Filtro territorial por jefatura responsable de la obra. |
| `cmbEcc` | Catálogo Contratas (`empresacolab`) | Numérico | Filtro por Empresa Colaboradora ejecutora del trabajo. |
| `selectFase` | Catálogo Fases Anuales (`fase`) | Numérico | Ciclo de ejecución anual del proyecto de planta fija. |
| `cmbTipoAtencion` | Catálogo Estados de Atención | Numérico | Filtra solicitudes en estado Pendiente, Parcial, Total o Rechazada. |
| `txtItemPlan` | Maestro de Obras (`planobra`) | Alfanumérico | Búsqueda puntual por código único de obra. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Consulta y Filtrado Multidimensional
1. **Paso 1 (Acceso a la Consola):** El usuario navega hacia `getBandejaSolicitudVr`. El sistema verifica la sesión y el perfil con Permiso DB 128.
2. **Paso 2 (Carga de Maestros):** Se inicializan los filtros por Jefatura, Empresa Colaboradora, Tipo de Solicitud, Fase, Tipo de Atención e Itemplan.
3. **Paso 3 (Consulta Dinámica):** El analista selecciona los criterios y acciona el botón de consulta. El sistema recupera el consolidado de solicitudes calculando los indicadores de atención (Pendiente, Parcial, Rechazada o Total) y tiempos transcurridos.

### 3.2 Operativa de Auditoría y Dictamen de Materiales
1. **Paso 1 (Apertura de Expediente):** El operador localiza la solicitud y acciona el control de inspección sobre la fila.
2. **Paso 2 (Despliegue de Partidas):** Se abre la ventana modal con la lista de materiales solicitados, mostrando código de material, descripción, cantidad solicitada, cantidad devuelta/adicional y observaciones.
3. **Paso 3 (Resolución de Partidas):** El analista marca las casillas de aprobación o introduce observaciones de rechazo para cada partida.
4. **Paso 4 (Persistencia Atómica):** Al confirmar el dictamen, el sistema ejecuta la actualización transaccional:
   - Actualiza el estado de las partidas y de la solicitud general.
   - Si es devolución, recalcula el costo de la orden de pedido.
   - Registra el asiento de trazabilidad en la bitácora de auditoría.
5. **Paso 5 (Cierre y Notificación):** Se notifica el resultado exitoso y se actualiza la grilla de la bandeja.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_filtro ["1. Filtrado y Exploración de Solicitudes"]
        A(["🟢 Inicio: Acceso a getBandejaSolicitudVr"]) --> check_auth{"¿Cuenta con Permiso Autorizado?"}
        check_auth -- "No" --> denied["🔴 Bloqueo: Acceso Denegado"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola y Filtros (Jefatura, EECC, Fase, Tipo)"]
        load_console --> apply_filters["🔍 Configurar Criterios y Clic en Consultar"]
        apply_filters --> req_query["📡 Consultar Solicitudes Agrupadas"]
        req_query --> render_grid["📊 Renderizar Grilla Principal (#data-table)"]
    end

    subgraph sub_dictamen ["2. Dictamen y Validación de Materiales"]
        render_grid --> select_sol["👉 Clic en Inspeccionar Solicitud en Fila"]
        select_sol --> req_modal["📡 Recuperar Detalle de Materiales de la Solicitud"]
        req_modal --> open_modal["🪟 Desplegar Ventana Modal de Validación (#modalCheck)"]
        open_modal --> mark_items["✏️ Dictaminar Partidas (Aprobar / Rechazar)"]
        mark_items --> confirm_save["⚡ Clic en Guardar Dictamen"]
        confirm_save --> start_tx["💾 Iniciar Transacción Atómica de Validación"]
        start_tx --> persist_status["⚙️ Actualizar Estado de Partidas y Solicitud"]
        persist_status --> recalc_cost["💰 Recalcular Costo Total de la Orden de Pedido"]
        recalc_cost --> save_audit["📝 Registrar Asiento en Bitácora de Auditoría"]
        save_audit --> commit_tx["✅ Confirmar Transacción de Persistencia"]
    end

    commit_tx --> notify_ok["🔔 Notificación de Dictamen Exitoso"]
    notify_ok --> close_modal["❌ Cerrar Ventana Modal"]
    close_modal --> refresh_table["🔄 Refrescar Grilla de Solicitudes"]
    refresh_table --> end_flow(["🔴 Fin: Dictamen de Solicitud Registrado"])
    denied --> end_flow
```

### 4.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Validador as Analista de Liquidación
    participant UI as Consola Web (getBandejaSolicitudVr)
    participant Ctrl as Controlador Backend
    participant Svc as Servicio de Liquidaciones
    participant DB as Repositorio BD (Aurora / MySQL)

    Validador->>UI: 1. Navega hacia getBandejaSolicitudVr
    UI->>Ctrl: 2. Solicitar inicialización de bandeja
    Ctrl->>Ctrl: 3. Validar sesión activa y perfil RBAC (Permiso DB 128)
    Ctrl->>Svc: 4. Cargar catálogos de filtro
    Svc->>DB: 5. Recuperar listas maestras
    DB-->>Svc: 6. Retornar datos
    Svc-->>Ctrl: 7. Consolidar catálogos
    Ctrl-->>UI: 8. Renderizar vista y controles operativos

    Validador->>UI: 9. Selecciona filtros y presiona Consultar
    UI->>Ctrl: 10. Enviar parámetros de búsqueda
    Ctrl->>Svc: 11. Ejecutar consulta de solicitudes VR
    Svc->>DB: 12. Consultar registros agrupados
    DB-->>Svc: 13. Retornar dataset de solicitudes
    Svc-->>Ctrl: 14. Formatear grilla con semáforos de atención
    Ctrl-->>UI: 15. Renderizar grilla interactiva (#data-table)

    Validador->>UI: 16. Clic en botón de inspección de una solicitud
    UI->>Ctrl: 17. Solicitar detalle de materiales (id_solicitud, itemplan, ptr)
    Ctrl->>Svc: 18. Consultar partidas de la solicitud
    Svc->>DB: 19. Recuperar detalle de materiales
    DB-->>Svc: 20. Retornar registros
    Svc-->>Ctrl: 21. Construir detalle de validación
    Ctrl-->>UI: 22. Desplegar ventana modal (#modalCheck)

    Validador->>UI: 23. Dictamina partidas y pulsa Guardar
    UI->>Ctrl: 24. Enviar dictamen confirmado (array_items, observaciones)
    Ctrl->>Svc: 25. Procesar validación transaccional
    Svc->>DB: 26. Iniciar transacción atómica
    Svc->>DB: 27. Actualizar partidas y estado de solicitud
    Svc->>DB: 28. Recalcular costo total de orden
    Svc->>DB: 29. Asentar registro en bitácora de auditoría
    Svc->>DB: 30. Confirmar transacción atómica
    DB-->>Svc: 31. Confirmación de persistencia
    Svc-->>Ctrl: 32. Resultado favorable
    Ctrl-->>UI: 33. Respuesta exitosa
    UI->>Validador: 34. Mensaje de éxito, cierre de modal y refresco de grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#contTabla` | Contenedor HTML | Renderizado asíncrono | Aloja la tabla dinámica `#data-table`. |
| `#data-table` | Grilla DataTable | Servicio de solicitudes VR | Despliega solicitudes con columnas de Obra, PTR, VR, Jefatura, EECC, Estado de Atención y Acciones. |
| `#cmbJefatura` | Dropdown Select2 | Catálogo Jefaturas SAP | Filtro territorial por jefatura responsable. |
| `#cmbEcc` | Dropdown Select2 | Catálogo Contratas | Filtro por Empresa Colaboradora ejecutora. |
| `#selectFase` | Dropdown Select2 | Catálogo Fases Anuales | Filtro por ciclo operativo del despliegue. |
| `#cmbTipoAtencion` | Dropdown Select2 | Estados de Atención | Filtra por Atención Pendiente, Parcial, Total o Rechazada. |
| `#modalCheck` | Ventana Modal | Componente de Dictamen | Despliega la grilla de partidas para validación individual de materiales. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o credenciales expiradas al acceder | `MSG-FIJ-651` | `index` / session == null | SEGURIDAD / RBAC | Redirección inmediata a pantalla de login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario carece de permisos de bandeja de solicitud en su perfil | `MSG-FIJ-652` | `index` / hasPermiso == false | SEGURIDAD / RBAC | Denegación perimetral con bloqueo de pantalla | "Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR." |
| Búsqueda sin registros coincidentes bajo los filtros | `MSG-FIJ-653` | `getTabla` / count == 0 | LIQUIDACIÓN / LOGÍSTICA | Grilla vacía informando sin resultados | "No se encontraron solicitudes coincidentes." |
| Intento de enviar dictamen sin seleccionar partidas | `MSG-FIJ-654` | `validarVR` / count == 0 | LIQUIDACIÓN / VALIDADOR | Alerta de validación en pantalla | "Debe seleccionar al menos una partida para dictaminar." |
| Falla durante la actualización transaccional de materiales | `MSG-FIJ-655` | `validarVR` / db_error == 1 | SISTEMAS / SOPORTE | Cancelación de cambios y notificación de error | "Error al procesar el dictamen de materiales en base de datos." |
| Dictamen registrado y procesado exitosamente | `MSG-FIJ-656` | `validarVR` / success == 1 | LIQUIDACIÓN / CONTROL | Notificación Toast de éxito y actualización de grilla | "El dictamen de materiales ha sido procesado exitosamente." |
---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de dictamen y mutación de materiales debe registrar asiento inmutable en la bitácora de auditoría.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** El acceso a la bandeja exige sesión activa debidamente autenticada y autorizada con Permiso DB 128.
* **RN-FIJ-023 (Formato Obligatorio de Vale de Reserva):** Los códigos de VR asociados deben corresponder a 7 dígitos numéricos válidos.
* **RN-FIJ-032 (No Concurrencia de Solicitudes VR sin Atender):** No se admiten registros concurrentes que colisionen con solicitudes previas en evaluación.
* **RN-FIJ-033 (Restricción de Solicitud sobre Estaciones Liquidadas):** No se autorizan adiciones sobre estaciones que registren avance al 100%.
* **RN-FIJ-035 (Generación de Código Correlativo Único de Solicitud):** Toda solicitud procesada debe asociar su código correlativo único anual para trazabilidad.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multidimensional de Solicitudes VR (`HU-FIJ-290`)
* **Propósito Operativo:** Proporcionar al área de Liquidación y Control una consola interactiva para explorar, filtrar y priorizar las solicitudes de vales de reserva pendientes de atención.
* **Criterios de Entrada:** Parámetros de consulta en los selectores superiores (Jefatura, EECC, Fase, Tipo Atención, Itemplan).
* **Lógica de Decisión y Reglas de Negocio:** Validar sesión RBAC autorizada. Consultar solicitudes activas calculando de forma dinámica los contadores de materiales validados, rechazados y pendientes para dictaminar el estado de atención de la obra.
* **Resultado y Efecto de Negocio:** Renderizado dinámico de la grilla de solicitudes consolidada.
* 📌 *Traza Legacy de Verificación:* Endpoints asociados en `C_bandeja_solicitud_vr.php`.

#### Capacidad 2: Inspección y Dictamen Transaccional de Materiales VR (`HU-FIJ-291`)
* **Propósito Operativo:** Dictaminar la validez técnica de cada partida de material solicitada en ventana modal, impactando de forma atómica sobre la orden de pedido y asentando la trazabilidad.
* **Criterios de Entrada:** Selección de solicitud en grilla y matriz de estados por partida ingresada en modal.
* **Lógica de Decisión y Reglas de Negocio:** Abrir bloque transaccional protegido. Registrar la aprobación o rechazo de cantidades, recalcular el costo total de la orden de pedido y asentar el asiento en la bitácora de auditoría.
* **Resultado y Efecto de Negocio:** Mutación confirmada de las partidas, actualización del estado general de la solicitud y refresco de grilla.
* 📌 *Traza Legacy de Verificación:* Métodos transaccionales de dictamen en `C_bandeja_solicitud_vr.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Gestión de Órdenes de Compra (PROI-806):** Asegura que las partidas de materiales reflejen las cantidades netas autorizadas.
* **Almacenes y Logística SAP:** Las solicitudes validadas liberan las reservas para despacho o reingreso en almacén.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Dictamen Conforme de Materiales):**
  * *Dado que* un Analista de Liquidación inspecciona una solicitud en el modal `#modalCheck`,
  * *Cuando* marca la validación para las partidas conformes y confirma el guardado,
  * *Entonces* el sistema ejecuta la transacción actualizando las cantidades aprobadas, recalcula el costo de la orden y refresca la grilla.
* **Escenario de Excepción (Sin Partidas Seleccionadas):**
  * *Dado que* se remite una petición de guardado sin ítems seleccionados,
  * *Cuando* el servicio procesa la solicitud,
  * *Entonces* el sistema aborta la transacción y notifica el mensaje `MSG-FIJ-654`: *"Debe seleccionar al menos una partida para dictaminar"*.
