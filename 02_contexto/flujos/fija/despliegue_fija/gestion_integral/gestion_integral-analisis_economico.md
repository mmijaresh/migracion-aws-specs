---
flow_id: "FL-FIJ-RT-GESTION-INTEGRAL-ANALISIS-ECONOMICO"
name: "Flujo de Análisis Económico y Ajuste Presupuestal de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
legacy_trace:
  route: "/pqt_consulta#modalEditMontos"
  permission_db_id: 201
  controller: "controllers/cf_pqt_plan_obra/C_consulta.php"
  legacy_view: "views/vf_pqt_plan_obra/v_consulta.php"
  legacy_model: "models/mf_utils/M_utils.php"
participants:
  - "GESTOR DE OBRA / ANALISTA DE OPERACIONES [ID: 92]"
  - "ANALISTA DE LIQUIDACIÓN Y COSTOS [ID: 110]"
  - "SUPERVISOR DE OPERACIONES TDP [ID: 129]"
  - "SISTEMA ORQUESTADOR HUBLEAN"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-003"
  - "RN-FIJ-053"
---

# Flujo de Análisis Económico y Ajuste Presupuestal de Obra (`/pqt_consulta#modalEditMontos`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION-INTEGRAL-ANALISIS-ECONOMICO`  
> **Flujo Orquestador Padre:** [`consulta_obras_itemplan.md`](./consulta_obras_itemplan.md)  
> **Dominio de Negocio:** `fija` | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php` -> `openModalMontosEdit()`, `actualizarCostosObraUnitario()`  
> **Modelo Backend Transaccional:** `models/mf_utils/M_utils.php` -> `updateCostosUnitarioObra()`  
> **Vista de Interfaz de Usuario:** `views/vf_pqt_plan_obra/v_consulta.php` (`#modalEditMontos`)  
> **Permiso DB Asociado:** `201` (`Gestion de Obra`, Módulo Paquetizado `2`, Menú Padre `237`)  
> **Estado:** `IN_REVIEW (Flujo Homologado y Validado SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar el procedimiento funcional y operativo del **Análisis Económico y Ajuste Presupuestal de Costos Unitarios de Obra**, accesible desde la grilla de consulta de obras (`/pqt_consulta`) mediante la acción de fila `#openModalMontosEdit` y su formulario modal `#modalEditMontos`. Este flujo garantiza que cualquier modificación en las partidas presupuestales de Mano de Obra (MO) y Materiales (MAT) de un Itemplan respete estrictamente los techos financieros de cotización aprobados, los mínimos de baremos paquetizados, la ausencia de órdenes de compra pendientes y la cobertura íntegra de planillas de obra activas, registrando cada cambio en la bitácora inmutable de auditoría `log_edit_monto_obra`.

### 1.2 Matriz RACI de Responsabilidades
| Actividad Operativa / Hito | Gestor de Obra [ID: 92] | Analista de Costos [ID: 110] | Supervisor TDP [ID: 129] | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|
| **1. Apertura y Validación de Precondiciones de Obra** | **A / R** | C | I | **S** (Valida bloqueos VR, Exceso, OC y Reloj) |
| **2. Evaluación de Estructura de Costos Actuales (MO / MAT)** | **R** | **A** | C | **S** (Calcula costo total y techos presupuestales) |
| **3. Captura y Balanceo de Nuevos Importes Unitarios** | **R** | **A** | I | **S** (Ajusta reactivamente MAT según saldo total) |
| **4. Validación de Techo de Cotización y Mínimo Paquetizado** | I | **A** | C | **S** (Aplica candados de no sobrecosto y baremo MO) |
| **5. Persistencia Atómica y Auditoría de Variación** | I | C | **A** | **S** (Transacción SQL, log inmutable y solicitud OC) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Reglas Bloqueantes de Entrada
Para habilitar la edición de montos presupuestales en `#modalEditMontos`, el Itemplan debe cumplir las siguientes condiciones evaluadas al abrir el formulario:
1. **Sesión Activa:** El usuario debe contar con autenticación corporativa válida y Permiso DB `201` (`Gestion de Obra`).
2. **Cero Solicitudes de Vale de Reserva (VR) Pendientes:** El Itemplan no debe presentar solicitudes de vales de reserva en trámite en el subsistema de logística de materiales.
3. **Cero Solicitudes de Exceso de Obra Pendientes:** No deben existir solicitudes de exceso presupuestal activas para el Itemplan en la bandeja de excesos de obra.
4. **Cero Solicitudes de Orden de Compra Pendientes:** No deben existir solicitudes de OC en estado pendiente en la bandeja de órdenes de compra.
5. **Cero Paradas de Reloj Activas:** El cronómetro operacional de la obra no debe estar suspendido por parada de reloj en el módulo de seguimiento de plazos.
6. **Estado de Solicitud OC:** La obra debe contar con su solicitud de Orden de Compra atendida (`po.estado_sol_oc = 'ATENDIDO'`) y no registrar solicitudes de certificación en curso (`po.solicitud_oc_certi IS NULL`).

### 2.2 Inventario de Entidades y Tablas del Dominio Afectadas
| Entidad / Tabla | Tipo de Operación | Atributos Críticos Afectados | Propósito Operativo |
|---|:---:|---|---|
| `planobra` | Consultar Registros / Actualizar Registros | `costo_unitario_mo_crea_oc`, `costo_unitario_mat_crea_oc`, `costo_unitario_mo`, `costo_unitario_mat` | Maestro de obra donde residen los costos unitarios de Mano de Obra y Materiales. |
| `subproyecto` | Consultar Registros | `idSubProyecto`, `subProyectoDesc` | Identificación del subproyecto y tipología presupuestal. |
| `log_edit_monto_obra` | Registrar Transacción | `itemplan`, `id_usuario`, `fecha_registro`, `costo_mo_actual`, `costo_mat_actual`, `costo_mo_nuevo`, `costo_mat_nuevo` | Bitácora inmutable de auditoría para cada variación de costos aprobada. |
| `solicitud_orden_compra` | Registrar Transacción | `itemplan`, `tipo_solicitud`, `costo_unitario_mo` | Generación automática de solicitud de edición de OC ante variación de costos. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Modal de Ajuste Presupuestal de Costos de Obra (`#modalEditMontos`)
1. **Fase 1 (Invocación y Verificación de Candados):**  
   Desde la grilla de consulta de obras, el usuario pulsa el botón de acción en fila (`openModalMontosEdit`). El sistema verifica en tiempo real que el Itemplan no cuente con VR pendientes, excesos presupuestales en trámite, solicitudes de OC abiertas ni paradas de reloj activas.
2. **Fase 2 (Despliegue y Visualización de Costos Base):**  
   Superados los candados, se despliega el modal `#modalEditMontos`. La interfaz presenta en campos de solo lectura (`disabled`) el costo actual de Mano de Obra (`#costoMoActual`), costo actual de Materiales (`#costoMatActual`) y la sumatoria consolidada (`#costoTotalActual`).
3. **Fase 3 (Ingreso de Nuevos Importes y Balanceo Automático):**  
   El usuario ingresa el nuevo valor propuesto para Mano de Obra (`#costoMoNuevo`) o Materiales (`#costoMatNuevo`). La función reactiva de interfaz calcula en tiempo real la contraparte para preservar el presupuesto total o permitir el reajuste proporcional de partidas.
4. **Fase 4 (Evaluación de Reglas de Negocio Financieras):**  
   Al presionar el botón `#btnActualizarMontos`, el sistema valida:
   - Que los valores ingresados no sean nulos ni negativos.
   - Que para obras paquetizadas (`paquetizado_fg = 2`), el nuevo costo de Mano de Obra no sea inferior al monto paquetizado mínimo de baremo (`total_mo_pqt`).
   - Que la sumatoria total (`costoMatNuevo + costoMoNuevo`) no exceda el costo total cotizado y aprobado de la obra (`costo_total_cotizacion`).
   - Que no existan solicitudes de exceso generadas concurrentemente.
5. **Fase 5 (Persistencia Transaccional y Emisión de Solicitud de OC):**  
   El backend ejecuta la transacción atómica: actualiza los costos unitarios en `planobra`, genera automáticamente la solicitud de edición de Orden de Compra (CAPEX u OPEX), inserta el registro histórico en `log_edit_monto_obra` y confirma la operación al usuario, recargando la vista operativa.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)
```mermaid
flowchart TD
    subgraph INICIO["🟢 Acceso y Verificación Operativa"]
        A["Usuario pulsa Editar Montos en Grilla de Obras"] --> B{"¿Sesión Activa y Permiso DB 201?"}
        B -- "No" --> C["Redirigir a Pantalla de Autenticación"]
        B -- "Sí" --> D["Validar Candados Operativos de la Obra"]
    end

    subgraph CANDADOS["🔒 Comprobación de Candados Bloqueantes"]
        D --> E{"¿Existen Solicitudes VR, Exceso, OC o Parada de Reloj?"}
        E -- "Sí" --> F["Mostrar Alerta Bloqueante y Detener Proceso"]
        E -- "No" --> G["Abrir Formulario Modal modalEditMontos"]
    end

    subgraph EDICION["📝 Captura y Validación de Partidas Presupuestales"]
        G --> H["Cargar Costos Actuales MO, MAT y Total en Pantalla"]
        H --> I["Usuario ingresa Costo MO Nuevo y Costo MAT Nuevo"]
        I --> J{"¿Costos válidos y no negativos?"}
        J -- "No" --> K["Mostrar Mensaje de Error en Formulario"]
        J -- "Sí" --> L{"¿Costo MO respeta Baremo Paquetizado y Techo Cotización?"}
        L -- "No" --> M["Rechazar Ajuste por Exceso Presupuestal"]
        L -- "Sí" --> N["Confirmar Registro mediante Botón Actualizar"]
    end

    subgraph PERSISTENCIA["💾 Persistencia Transaccional y Auditoría"]
        N --> O["Iniciar Transacción Atómica en Base de Datos"]
        O --> P["Actualizar Costos Unitarios en planobra"]
        P --> Q["Generar Solicitud de Edición de OC"]
        Q --> R["Registrar Detalle Histórico en log_edit_monto_obra"]
        R --> S["Confirmar Transacción y Recargar Grilla"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra [ID: 92]
    participant UI as Consola de Obras (v_consulta)
    participant Modal as Modal Editar Montos (modalEditMontos)
    participant Backend as Controlador Consulta (C_consulta)
    participant Modelo as Modelo de Utilidades (M_utils)
    participant BD as Repositorio Base de Datos (PlanObra)

    Gestor->>UI: Pulsa acción de análisis y edición de montos en fila de Itemplan
    UI->>Backend: Solicita validación de precondiciones de obra
    Backend->>Modelo: Ejecuta comprobación de VR, Excesos, OC y Paradas de Reloj
    Modelo->>BD: Consulta estado en tablas transaccionales
    BD-->>Modelo: Retorna indicadores de control en cero
    Modelo-->>Backend: Confirma ausencia de bloqueos operativos
    Backend-->>UI: Retorna respuesta satisfactoria
    UI->>Modal: Despliega modal con costos actuales de MO y MAT
    Gestor->>Modal: Ingresa nuevo costo de Mano de Obra y Materiales
    Gestor->>Modal: Pulsa botón de confirmación de actualización
    Modal->>Backend: Envía solicitud con nuevos costos unitarios propuestos
    Backend->>Modelo: Ejecuta actualización transaccional de costos de obra
    Modelo->>BD: Inicia transacción y actualiza planobra
    Modelo->>BD: Genera solicitud de edición de orden de compra
    Modelo->>BD: Registra bitácora inmutable en log_edit_monto_obra
    BD-->>Modelo: Confirma persistencia exitosa
    Modelo-->>Backend: Retorna resultado satisfactorio de actualización
    Backend-->>UI: Notifica actualización correcta de costos
    UI-->>Gestor: Despliega mensaje de éxito y actualiza datos en pantalla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo de Control | Origen de Datos / Entidad | Comportamiento y Validación |
|---|---|---|---|
| `#openModalMontosEdit` | Botón Dinámico de Grilla | `data-itemplan`, `data-costo_unitario_mo`, `data-costo_unitario_mat` | Disparador por fila que envía el código de obra y valores base para abrir el modal. |
| `#modalEditMontos` | Ventana Modal Emergente | Contenedor de formulario de edición | Diálogo estático que aloja los campos de ajuste presupuestal. |
| `#costoMoActual` | Campo de Texto Deshabilitado | `planobra.costo_unitario_mo` | Muestra el importe unitario actual de Mano de Obra. |
| `#costoMatActual` | Campo de Texto Deshabilitado | `planobra.costo_unitario_mat` | Muestra el importe unitario actual de Materiales. |
| `#costoTotalActual` | Campo de Texto Deshabilitado | Cálculo reactivo (`costoMoActual + costoMatActual`) | Muestra el presupuesto unitario consolidado vigente. |
| `#costoMoNuevo` | Campo de Texto Numérico | Entrada directa de usuario | Captura el nuevo monto de Mano de Obra con validación en tiempo real. |
| `#costoMatNuevo` | Campo de Texto Numérico | Entrada de usuario / Saldo automático | Captura el nuevo monto de Materiales ajustado reactivamente. |
| `#costoTotalNuevo` | Campo de Texto Numérico | Sumatoria de nuevos valores | Muestra la nueva sumatoria de costos proyectada. |
| `#btnActualizarMontos` | Botón de Acción Principal | Disparador de persistencia | Ejecuta validaciones funcionales y despacha la transacción backend. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Obra con solicitud de Vale de Reserva pendiente | `MSG-FIJ-022A` | `ERR_VR_PENDIENTE` | Gestión de Materiales y Logística | Bloqueo de apertura de formulario modal | "Tiene una solicitud VR pendiente, verificar." |
| Obra con solicitud de exceso presupuestal en trámite | `MSG-FIJ-022B` | `ERR_EXCESO_PENDIENTE` | Control Financiero de Obras | Bloqueo de apertura de formulario modal | "Tiene una solicitud de exceso pendiente, verificar." |
| Obra con solicitud de Orden de Compra en proceso | `MSG-FIJ-022C` | `ERR_OC_PENDIENTE` | Compras y Certificaciones TDP | Bloqueo de apertura de formulario modal | "Tiene una solicitud orden de compra pendiente, verificar." |
| Obra con cronómetro en parada de reloj activa | `MSG-FIJ-022D` | `ERR_PARADA_RELOJ_ACTIVA` | Jefatura de Despliegue Fija | Bloqueo de apertura de formulario modal | "Tiene una para de reloj activa, verificar." |
| Costo de Mano de Obra inferior al baremo paquetizado | `MSG-FIJ-022E` | `ERR_COSTO_MO_MENOR_PQT` | Ingeniería y Presupuestos Fija | Aborto de transacción y retención de modal | "Verificar el costo MO, no puede ser menor al monto paquetizado." |
| Costo acumulado excede el presupuesto de cotización | `MSG-FIJ-022F` | `ERR_COSTO_EXCEDE_COTIZACION` | Control de Costos y Capex | Aborto de transacción y retención de modal | "El costo de la obra sobrepaso al de la cotización." |
| Ingreso de valores vacíos o negativos en partidas | `MSG-FIJ-022G` | `ERR_VALOR_COSTO_INVALIDO` | Operaciones y Validación Fija | Validación en cliente y retención de botón | "verificar los costos: Ingresar costos válidos" |
| Falla en generación de Orden de Compra o saldo PEP | `MSG-FIJ-022H` | `ERR_OC_PEP_INSUFICIENTE` | Administración Financiera SAP | Reversión automática de transacción SQL | "No se pudo generar la orden de compra, verificar presupuesto en la pep." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** La actualización de costos de obra unitarios únicamente se habilita para obras en estados previos a la liquidación final formal.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al análisis y modificación presupuestal exige sesión autenticada con permiso DB `201` (`Gestion de Obra`).
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda operación económica debe ejecutarse sobre un código de Itemplan registrado, vigente y debidamente vinculado a su estructura territorial.
* **RN-FIJ-003 (Verificación de Tolerancia y Edición de OC):** Cuando la actualización de costos unitarios altera los valores base de la obra, el sistema dispara automáticamente la solicitud de edición de Orden de Compra hacia los sistemas financieros.
* **RN-FIJ-053 (Restricción Bloqueante por Solicitud de Exceso Pendiente):** Se prohíbe terminantemente realizar ajustes presupuestales en obras que cuenten con solicitudes de exceso presupuestal pendientes de dictamen.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Análisis Económico y Ajuste Presupuestal de Costos Unitarios (`HU-FIJ-022`)
* **Propósito Operativo:** Proveer la consola modal interactiva y los servicios backend transaccionales para validar candados operativos, calcular equilibrios de partidas y actualizar de forma atómica los costos de Mano de Obra y Materiales de una obra en red fija.
* **Criterios de Entrada:**
  - Código de Itemplan válido y seleccionado desde la grilla de consulta de obras.
  - Usuario autenticado con Permiso DB `201`.
  - Ausencia de solicitudes abiertas de VR, exceso, OC y paradas de reloj.
  - Importes de MO y MAT mayores a cero ingresados en el formulario.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verifica que el costo de Mano de Obra no descienda por debajo de los baremos mínimos de obras paquetizadas.
  - Comprueba que la suma de partidas no sobrepase el techo económico cotizado formalmente.
  - Ejecuta la actualización atómica en `planobra`, emite la solicitud de ajuste de Orden de Compra y registra la auditoría inmutable en `log_edit_monto_obra`.
* **Resultado y Efecto de Negocio:** Presupuestos unitarios alineados a la ejecución constructiva real, prevención de desfinanciamiento o compromisos contractuales descubiertos, y trazabilidad total de variaciones presupuestales.
* 📌 **Traza Legacy de Verificación:** Métodos `openModalMontosEdit()` y `actualizarCostosObraUnitario()` en `cf_pqt_plan_obra/C_consulta.php`, modelo `M_utils.php` (`updateCostosUnitarioObra`), vista `v_consulta.php` (`#modalEditMontos`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Emisión y Certificación de Órdenes de Compra:** Los nuevos costos unitarios fijan el límite presupuestal para la generación de adendas o certificaciones de planillas de obra.
2. **Módulo de Liquidación Administrativa:** La valorización final de cierre de obra se audita y valida contra los costos registrados en `planobra`.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* un Gestor de Obra con Permiso DB `201` consulta un Itemplan activo sin solicitudes pendientes ni paradas de reloj,  
  *cuando* abre `#modalEditMontos`, ingresa un nuevo costo de MO y MAT que respeta los baremos mínimos y el techo de cotización, y presiona `#btnActualizarMontos`,  
  *entonces* el sistema actualiza los importes en `planobra`, registra el movimiento en `log_edit_monto_obra`, emite la solicitud de edición de OC y confirma en pantalla con el mensaje "Costos Actualizados correctamente".
* **Escenario de Excepción por Exceso de Techo de Cotización:**  
  *Dado que* el Itemplan tiene un techo de cotización de S/ 25,000.00,  
  *cuando* el usuario intenta registrar un total proyectado de S/ 28,000.00,  
  *entonces* el sistema bloquea la persistencia, retiene el formulario abierto y presenta el mensaje `MSG-FIJ-022F` ("El costo de la obra sobrepaso al de la cotización.").
