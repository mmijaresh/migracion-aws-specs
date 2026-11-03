---
flow_id: "FL-FIJ-RT-ACTUALIZAR-COSTOS-OBRA-UNITARIO"
name: "Sub-Flujo de Análisis Económico y Ajuste de Montos PO/MO"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/actualizarCostosObraUnitario"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_plan_obra/C_consulta.php"
  view: "vf_pqt_plan_obra/v_consulta.php"
  model: "mf_pqt_plan_obra/m_pqt_consulta.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-004"
  - "RN-FIJ-011"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Análisis Económico y Ajuste de Montos PO/MO (`/actualizarCostosObraUnitario`)

> **Identificador del Flujo:** `FL-FIJ-RT-ACTUALIZAR-COSTOS-OBRA-UNITARIO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/actualizarCostosObraUnitario`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-004`, `RN-FIJ-011`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Especificar con precisión operativa y funcional el procedimiento de consulta de la matriz de costos presupuestales y la actualización controlada de los montos valorizados de Mano de Obra (MO) y Materiales (MAT) de una obra desde la consola de Consulta de Obras (`/pqt_consulta`), asegurando que no se vulneren techos de cotización, mínimos paquetizados ni compromisos de Órdenes de Compra vigentes.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Analista Financiero / Gestor de Obra | Jefe de Despliegue | Empresa Colaboradora (EECC) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Apertura de Análisis Económico** | **R** | A | I | **S** (Consulta costos actuales en `planobra`) |
| **2. Evaluación de Techos Presupuestales y POs Activas** | **R** | A | I | **S** (Verifica techos presupuestales y planillas activas) |
| **3. Persistencia Transaccional** | **R** | **A** | I | **S** (Actualiza costos en base de datos con integridad atómica) |
| **4. Recálculo Automático de Planillas de Obra (PO)** | I | A | I | **S** (Actualiza montos en `planobra_po`) |
| **5. Auditoría de Trazabilidad** | I | I | I | **S** (Inserta registro inmutable en `log_planobra`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Activa:** Usuario con sesión válida y Permiso DB `201` (`Gestion de Obra`).
2. **Itemplan Válido:** Código inmutable de obra existente en la tabla `planobra`.
3. **Ausencia de Solicitudes de Exceso Pendientes:** La obra no debe contar con solicitudes de exceso presupuestal abiertas.
4. **Respeto a Techos Financieros:** Los montos ingresados deben respetar la sumatoria de Órdenes de Compra vigentes y el techo de cotización de la obra.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **SELECT** | `planobra` | Lectura de `costo_unitario_mo` y `costo_unitario_mat`. |
| **SELECT** | `subproyecto`, `cotizacion_alcance_robot` | Verificación de bandera paquetizada y costo total de cotización. |
| **SELECT** | `pqt_baremo_x_subpro_x_partida_mo`, `pqt_preciario` | Cálculo de baremos mínimos para proyectos paquetizados. |
| **SELECT** | `planobra_po`, `planobra_po_detalle` | Sumatoria de importes de PO activas por área (MO / MAT). |
| **UPDATE** | `planobra` | Actualización de `costo_unitario_mo` y `costo_unitario_mat`. |
| **INSERT** | `log_planobra` | Auditoría de actualización de costos unitarios. |
| **UPDATE** | `planobra_po` | Recálculo de totales de Órdenes de Compra asociadas. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
| Código Estación | Nombre Oficial | Tipología de Despliegue | Criterio de Control Operativo |
|---|---|---|---|
| `1` | FO (Fibra Óptica) | Red Externa / Transporte | Tendido troncal, distribución y empalmes |
| `2` | COAXIAL | Red de Distribución HFC | Amplificadores, taps y cableado coaxial |
| `3` | OC (Obras Civiles) | Infraestructura Subterránea/Aérea | Canalizaciones, cámaras, postes y zanjas |
| `4` | UM (Última Milla) | Acceso de Abonado | Acometidas domiciliarias y rosetas ópticas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consulta Presupuestal, Validación de Techos y Persistencia

```mermaid
flowchart TD
    subgraph Fase1["Fase 1: Consulta de Costos Actuales"]
        A1["Clic en icono de Análisis Económico"] --> A2["Consultar costos unitarios vigentes en plan de obra"]
        A2 --> A3["Renderizar modal con valores precargados"]
    end

    subgraph Fase2["Fase 2: Edición y Validación en Cliente y Servidor"]
        A3 --> B1["Usuario ingresa nuevos importes de Mano de Obra y Materiales"]
        B1 --> B2["Confirmar actualización de costos en formulario"]
        B2 --> B3{"¿Tiene exceso activo?"}
        B3 -- "Sí" --> B4["Bloqueo: Solicitud de exceso pendiente"]
        B3 -- "No" --> B5{"¿Subproyecto Paquetizado?"}
        B5 -- "Sí" --> B6{"¿Costo MO nuevo >= Total MO Paquetizado?"}
        B6 -- "No" --> B7["Bloqueo: Menor al paquetizado"]
        B6 -- "Sí" --> B8{"¿MO + MAT nuevo <= Cotización?"}
        B8 -- "No" --> B9["Bloqueo: Supera cotización"]
        B8 -- "Sí" --> B10["Continuar evaluación"]
        B5 -- "No" --> B10
        B10 --> B11{"¿Costo MO nuevo >= Sumatoria PO MO activas?"}
        B11 -- "No" --> B12["Bloqueo: Menor a PO MO"]
        B11 -- "Sí" --> B13["Validación conforme"]
    end

    subgraph Fase3["Fase 3: Persistencia Transaccional y Recálculo"]
        B13 --> C1["Iniciar persistencia transaccional"]
        C1 --> C2["Actualizar importes unitarios en plan de obra"]
        C2 --> C3["Registrar evento en bitácora inmutable de auditoría"]
        C3 --> C4["Recalcular montos de planillas de obra asociadas"]
        C4 --> C5["Consolidar cambios definitivamente en base de datos"]
        C5 --> C6["Retornar confirmación de éxito y refrescar grilla"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Clic en icono Análisis Económico"] --> nodo_get_montos["Recuperar costos unitarios de Mano de Obra y Materiales"]
    nodo_get_montos --> nodo_open_modal["Desplegar modal con importes vigentes de la obra"]
    nodo_open_modal --> nodo_user_input["Gestor ingresa nuevos montos y confirma actualización"]
    
    nodo_user_input --> nodo_trans_post["Transmitir solicitud de actualización de costos unitarios"]
    nodo_trans_post --> nodo_eval_session{"¿Sesión activa y Permiso DB 201?"}
    
    nodo_eval_session -- "No" --> nodo_err_auth["🔴 Redirigir a Pantalla de Autenticación"]
    nodo_eval_session -- "Sí" --> nodo_eval_excess{"¿Tiene Solicitud de Exceso Activa?"}
    
    nodo_eval_excess -- "Sí" --> nodo_err_excess["🔴 No se puede editar costos. Tiene una solicitud de exceso activa."]
    nodo_eval_excess -- "No" --> nodo_eval_pqt{"¿Es Subproyecto Paquetizado?"}
    
    nodo_eval_pqt -- "Sí" --> nodo_eval_pqt_mo{"¿Costo MO supera el techo paquetizado?"}
    nodo_eval_pqt_mo -- "Sí" --> nodo_err_pqt["🔴 No puede superar el costo de la cotización."]
    nodo_eval_pqt_mo -- "No" --> nodo_eval_po_mo
    
    nodo_eval_pqt -- "No" --> nodo_eval_po_mo{"¿Costo MO es menor a la suma de POs de MO activas?"}
    
    nodo_eval_po_mo -- "Menor" --> nodo_err_po_mo["🔴 El nuevo costo no puede ser menor al costo total de las PO de MO."]
    nodo_eval_po_mo -- "Conforme" --> nodo_db_trans["Iniciar persistencia transaccional en base de datos"]
    
    nodo_db_trans --> nodo_guarda_po["Actualizar costos unitarios en el plan de obra"]
    nodo_guarda_po --> nodo_registra_log["Asentar evento de actualización en bitácora de auditoría"]
    nodo_registra_log --> nodo_db_commit["Consolidar cambios definitivamente en base de datos"]
    
    nodo_db_commit --> nodo_notify_ok["Retornar confirmación de actualización exitosa"]
    nodo_notify_ok --> nodo_end_ok["🔴 Fin: Costos Actualizados"]
    
    nodo_err_excess --> nodo_end_err["🔴 Fin con Error"]
    nodo_err_pqt --> nodo_end_err
    nodo_err_po_mo --> nodo_end_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra [92]
    participant UI as Consola Web de Consulta
    participant BE as Orquestador Backend de Costos
    participant MUtils as Gestor Presupuestal
    participant MCons as Gestor de Planillas
    participant DB as Base de Datos

    U->>UI: 1. Selecciona acción de análisis económico de obra
    UI->>BE: 2. Solicitar costos vigentes de Mano de Obra y Materiales
    BE->>MUtils: 3. Consultar datos financieros de la obra
    MUtils->>DB: 4. Consultar costos unitarios en plan de obra
    DB-->>MUtils: 5. Retorna costos vigentes
    MUtils-->>BE: 6. Dataset con costos actuales
    BE-->>UI: 7. Despliega modal con valores vigentes
    
    U->>UI: 8. Modifica montos propuestos y confirma cambios
    UI->>BE: 9. Transmitir nuevos importes unitarios para validación
    
    BE->>MUtils: 10. Validar si existen solicitudes de exceso activas
    MUtils->>DB: 11. Consultar estado de solicitudes de exceso
    DB-->>MUtils: 12. Conteo de excesos activos
    
    BE->>MCons: 13. Consultar sumatoria de planillas de obra activas
    BE->>DB: 14. Consultar totales de planillas aprobadas
    DB-->>BE: 15. Retorna sumatoria de planillas vigentes
    
    BE->>DB: 16. Iniciar persistencia atómica en base de datos
    BE->>MUtils: 17. Solicitar actualización de costos unitarios
    MUtils->>DB: 18. Actualizar importes unitarios en plan de obra
    BE->>DB: 19. Asentar evento en bitácora inmutable de auditoría
    BE->>DB: 20. Consolidar cambios definitivamente en base de datos
    BE-->>UI: 21. Confirma actualización exitosa
    UI-->>U: 22. Cierra modal y refresca grilla de obras
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `[onclick*="getAnalisisEconomico"]` | Icono Acción Grilla | `Análisis Económico` | Abre el modal `#modalEditMontos` pasando el identificador de obra. |
| `#modalEditMontos` | Ventana Modal | `Análisis Económico de Obra` | Formulario para consultar y editar el costo presupuestal de la obra. |
| `#txtCostoMoEdit` | Input Numérico | `Costo Mano de Obra (MO)` | Campo editable para registrar el nuevo importe MO propuesto. |
| `#txtCostoMatEdit` | Input Numérico | `Costo Materiales (MAT)` | Campo editable para registrar el nuevo importe Materiales propuesto. |
| `#btnGuardarMontos` | Botón Acción | `Guardar Cambios` | Transmite los nuevos importes unitarios para su validación y persistencia. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_pqt_plan_obra/C_consulta.php`
- **Vista Legacy:** `vf_pqt_plan_obra/v_consulta.php`
- **Modelos SQL Legacy:** `mf_pqt_plan_obra/m_pqt_consulta.php` y `mf_utils/m_utils.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión expirada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo preventivo | Vuelva a refrescar la pagina. |
| **Permiso insuficiente** | `MSG-GLO-001` | `AUTH_PERM_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |
| **Solicitud de exceso activa** | `MSG-FIJ-002A` | `EXCESS_PENDING` | Control de Presupuesto | Bloqueo de edición | Tiene una solicitud de exceso pendiente, verificar. |
| **Costo MO menor al paquetizado** | `MSG-FIJ-002B` | `PQT_UNDER_MIN` | Control Presupuestal PQT | Bloqueo de guardado | Verificar el costo MO, no puede ser menor al monto paquetizado. |
| **Costo total supera cotización** | `MSG-FIJ-002C` | `EXCEEDS_COTIZACION` | Validación Financiera | Rechazo de actualización | El costo de la obra sobrepaso al de la cotización. |
| **Costo MAT menor a POs activas** | `MSG-FIJ-002D` | `MAT_UNDER_PO` | Integridad de Compromisos | Bloqueo transaccional | El monto MAT ingresado no puede ser menor al monto de las PO MAT |
| **Costo MO menor a POs activas** | `MSG-FIJ-002E` | `MO_UNDER_PO` | Integridad de Compromisos | Bloqueo transaccional | El monto MO ingresado no puede ser menor al monto de las PO MO |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** La actualización de costos unitarios se restringe a obras en fases constructivas previas a la liquidación final.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Exige sesión activa y Permiso DB `201` (`Gestion de Obra`).
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo ajuste presupuestal se referencia bajo el código oficial e inmutable del Itemplan.
* **`RN-FIJ-004` (Límites Presupuestales y Techos de Cotización):** Los costos unitarios no pueden superar el techo económico de la cotización aprobada ni ubicarse por debajo del baremo paquetizado.
* **`RN-FIJ-011` (Consistencia con Compromisos de Órdenes de Compra):** Los nuevos montos unitarios no pueden ser inferiores a la suma de las planillas de obra activas comprometidas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Análisis Económico y Ajuste Presupuestal de Costos Unitarios [HU-FIJ-022]
* **Propósito Operativo:** Proveer la interfaz modal interactiva y los servicios backend transaccionales para consultar y ajustar de manera controlada los costos presupuestales unitarios de Mano de Obra y Materiales en obras de Red Fija, validando techos de cotización, baremos paquetizados y compromisos contractuales vigentes.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `201`. Selección de la acción de análisis económico en la grilla de obras. Formulario modal con valores numéricos positivos para Mano de Obra y Materiales.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Previa de Excesos:** Comprueba que no existan solicitudes de exceso pendientes para el Itemplan.
  - **Eje 2: Validación de Techos y Pisos Financieros:** Valida que el nuevo costo MO no sea menor al baremo paquetizado y que la sumatoria no exceda la cotización oficial ni sea inferior a las POs activas de MO y MAT.
  - **Eje 3: Mutación Transaccional y Recálculo:** Inicia la persistencia atómica en base de datos, actualiza `planobra`, registra el evento en `log_planobra`, recalcula los totales de las planillas de obra afectadas y consolida definitivamente los cambios.
* **Resultado y Efecto de Negocio:** Presupuestos de obra actualizados y consistentes, prevención de desfinanciamiento o compromisos contractuales descubiertos, y trazabilidad total de variaciones de costos.
* 📌 **Traza Legacy de Verificación:** Métodos `openModalMontosEdit()` y `actualizarCostosObraUnitario()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, modelos `models/mf_pqt_plan_obra/m_pqt_consulta.php` y `models/mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Gestión de Órdenes de Compra (PO):** Los nuevos costos unitarios condicionan la capacidad de generar adendas o nuevas POs de Mano de Obra o Materiales.
2. **Módulo de Liquidación de Obra:** Las valorizaciones finales se contrastan contra los costos actualizados en `planobra`.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Actualización Exitosa de Costos Unitarios
* **Dado que** un Analista Financiero con Permiso DB `201` abre el modal de análisis económico para un Itemplan sin excesos pendientes,
* **Cuando** ingresa un nuevo costo de MO y MAT que respeta los mínimos de POs vigentes y techos de cotización, y pulsa "Guardar Cambios",
* **Entonces** el sistema actualiza los importes unitarios en `planobra`, registra el log de auditoría, recalcula las planillas asociadas y notifica que se actualizó correctamente.

#### Escenario 2: Bloqueo por Costo MO Inferior a POs Activas
* **Dado que** el Itemplan tiene Órdenes de Compra de MO activas por un total de S/ 15,000.00,
* **Cuando** el usuario intenta registrar un costo MO nuevo de S/ 12,000.00,
* **Entonces** el sistema aborta la transacción y muestra el mensaje: `\"El monto MO ingresado no puede ser menor al monto de las PO MO\"`.
