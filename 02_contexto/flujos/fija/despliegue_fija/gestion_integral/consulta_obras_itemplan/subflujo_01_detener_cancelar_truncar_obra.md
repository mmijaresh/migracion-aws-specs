---
flow_id: "FL-FIJ-RT-PQT-DETENER-ITEMPLAN"
name: "Sub-Flujo de Detención, Cancelación y Truncado de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/pqt_detenerItemplan"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_plan_obra/C_consulta.php"
  legacy_view: "vf_pqt_plan_obra/v_consulta.php"
  legacy_model: "mf_pqt_plan_obra/m_pqt_consulta.php"
participants:
  - "GESTOR DE OBRA [92] / ANALISTA DE OPERACIONES [129]"
  - "JEFE DE OBRA EECC [91]"
  - "ADMINISTRADOR [4] / SOPORTE TI [101]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-011"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Detención, Cancelación y Truncado de Obra (`/pqt_detenerItemplan`)

> **Identificador del Flujo:** `FL-FIJ-RT-PQT-DETENER-ITEMPLAN`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/pqt_detenerItemplan`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-011`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar la ejecución de transacciones de cambio forzoso de ciclo de vida sobre expedientes de obra de Red Fija desde la consola de Consulta de Obras (`/pqt_consulta`), procesando tres operaciones operativas especializadas:
1. **Suspensión Temporal (`suspender`):** Pausa operativa transitoria que preserva el estado técnico anterior en `estado_ant_suspendido`, manteniendo activas las órdenes de compra (PO/OC).
2. **Cancelación Definitiva (`cancelar`):** Anulación permanente del expediente de obra, exigiendo validación previa de inexistencia de solicitudes de OC en trámite en SAP (`countSolPdt == 0`), cancelando las POs asociadas en `planobra_po` y emitiendo solicitudes de anulación en SAP.
3. **Truncado de Obra (`truncar`):** Detención irreversible por imposibilidad técnica, social o física insuperable, salvaguardando los metrados ejecutados y registrando el subestado en `control_trunco_situacion`.
4. **Reanudación y Reversión:** Permite reanudar obras suspendidas (`/pqt_reanudarItemplan`) y revertir obras truncadas a su estado de origen (`/revertirTruncoObra`).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | GESTOR DE OBRA [92] / ANALISTA DE OPERACIONES [129] | JEFE DE OBRA EECC [91] | ADMINISTRADOR [4] / SOPORTE TI [101] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Modal Adaptativo (`abrirModalDetener`)** | **A / R** | C | I | **S** (Configura título, inputs y motivos según acción) |
| **2. Carga de Motivo, Comentario y Evidencia Digital** | **A / R** | C | I | **S** (Valida formulario multipart y adjunto obligatorio) |
| **3. Validación Poka-Yoke de Solicitudes OC en SAP** | I | I | I | **S** (Ejecuta `getCountSolPdtCreaEdi` y bloquea si hay OCs) |
| **4. Persistencia Transaccional** | **A / R** | I | **A** | **S** (Actualiza `planobra`, cancela POs e inserta logs) |
| **5. Reanudación o Reversión de Obra** | **A / R** | C | **A** | **S** (Restaura estado previo y limpia banderas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Usuario con sesión activa en la plataforma y Permiso DB `201` (`Gestion de Obra`).
2. **Expediente Localizado:** Código inmutable de Itemplan (13 dígitos) existente en la tabla `planobra`.
3. **Estado Permitido:** Obra en estado elegible para detención (Pre-Registro, Pre-Diseño, Diseño, En Licencia, En Aprobación, En Obra). No aplica para obras ya terminadas o certificadas.
4. **Archivo de Sustento Físico:** Adjunto digital obligatorio (formatos: PDF, DOC, JPG, JPEG, PNG, tamaño máximo 20MB).

### 2.2 Inventario de Tablas de Base de Datos

| Tipo Operación | Tabla MySQL | Descripción de Uso en el Subflujo |
|:---:|---|---|
| **SELECT** | `planobra` | Lectura de estado actual (`estado_plan`), subproyecto, EECC y datos de obra. |
| **SELECT** | `solicitud_orden_compra` / `itemplan_solicitud_orden_compra` | Poka-yoke de verificación de OCs pendientes (`tipo_solicitud IN (1,2)` y `estado = 1`). |
| **SELECT** | `motivo` | Catálogo oficial de motivos de cancelación, suspensión y truncado. |
| **SELECT** | `control_trunco_situacion` | Historial de estados anteriores para habilitar reversiones de truncado. |
| **UPDATE** | `planobra` | Actualización de estado de obra, motivo (`motivo_id`), `descripcion`, `ruta_archivo`, `trunco_situacion` y `estado_ant_suspendido`. |
| **UPDATE** | `planobra_po` | Cancelación masiva de POs de Mano de Obra y Materiales (`estado_po = 7`) al cancelar la obra. |
| **INSERT** | `log_planobra` | Registro inmutable de auditoría del cambio de estado. |
| **INSERT** | `control_trunco_situacion` | Bitácora de situación trunca (`trunco_situacion_old`, `trunco_situacion_new`). |
| **INSERT** | `log_bandeja_quiebre` | Registro de eventos de liberación presupuestal ante cancelaciones. |

### 2.3 Catálogo de Motivos Catalogados
* **Motivos de Cancelación Definitiva:** Desistimiento comercial del cliente, duplicidad de expediente, error en dimensionamiento inicial, inviabilidad económica.
* **Motivos de Truncado:** Imposibilidad física insuperable, negativa absoluta de paso municipal o vecinal, destrucción de infraestructura existente, litigio de servidumbre.
* **Motivos de Suspensión Temporal:** Paralización por trámite de licencias, interferencias con obras de terceros, veda municipal temporal, falta de materiales importados.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Captura de Motivo, Comentario y Carga de Evidencia Digital

```mermaid
flowchart TD
    subgraph Fase1["Fase 1: Disparo de Modal Adaptativo (#modalDetenerPlanObra)"]
        A1["Usuario pulsa icono en grilla de consulta"] --> A2{"¿Qué acción selecciona?"}
        A2 -- "data-accion='cancelar'" --> A3["Modal: CANCELAR ITEMPLAN<br>Carga motivos de cancelación"]
        A2 -- "data-accion='truncar'" --> A4["Modal: TRUNCAR ITEMPLAN<br>Carga motivos de obra trunca"]
        A2 -- "data-accion='suspender'" --> A5["Modal: SUSPENDER ITEMPLAN<br>Carga motivos de suspensión"]
    end

    subgraph Fase2["Fase 2: Diligenciamiento y Validación Frontend"]
        A3 & A4 & A5 --> B1["Completar selector #selectMotivo"]
        B1 --> B2["Redactar justificación técnica en #txtComentario"]
        B2 --> B3["Adjuntar archivo probatorio en #fEvidenciaDetener"]
        B3 --> B4["Clic en botón [Aceptar] (#btnAceptar)"]
        B4 --> B5{"¿Formulario completo?"}
        B5 -- "No" --> B6["Resaltar campos obligatorios en rojo"]
        B6 --> B1
        B5 -- "Sí" --> B7["POST multipart a /pqt_detenerItemplan"]
    end

    subgraph Fase3["Fase 3: Procesamiento Transaccional Backend"]
        B7 --> C1["Iniciar persistencia transaccional"]
        C1 --> C2{"¿Acción solicitada?"}
        C2 -- "suspender" --> C3["Conmutar estado a SUSPENDIDO<br>Guardar estado técnico previo"]
        C2 -- "cancelar" --> C4{"¿OC pendiente en SAP?"}
        C4 -- "Sí" --> C5["Interrupción preventiva y alerta MSG-FIJ-001A"]
        C4 -- "No" --> C6["Conmutar estado a CANCELADO<br>Cancelar planillas de obra activas"]
        C2 -- "truncar" --> C7["Conmutar estado a TRUNCO<br>Registrar situación trunca"]
        C3 & C6 & C7 --> C8["Almacenar sustento digital<br>Registrar evento en bitácora de auditoría<br>Consolidar cambios definitivamente"]
        C8 --> C9["Retornar confirmación de éxito y refrescar grilla"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Gestor pulsa acción en fila de Itemplan"] --> nodo_accion{"Identificar acción seleccionada"}
    
    nodo_accion -- "cancelar" --> nodo_open_canc["Abrir modal adaptativo con título CANCELAR"]
    nodo_accion -- "truncar" --> nodo_open_trun["Abrir modal adaptativo con título TRUNCAR"]
    nodo_accion -- "suspender" --> nodo_open_susp["Abrir modal adaptativo con título SUSPENDER"]
    
    nodo_open_canc & nodo_open_trun & nodo_open_susp --> nodo_fill_form["Ingresar motivo catalogado, justificación y archivo de sustento"]
    nodo_fill_form --> nodo_submit["Transmitir formulario de detención de obra"]
    
    nodo_submit --> nodo_eval_file{"¿Archivo de evidencia válido y presente?"}
    nodo_eval_file -- "No" --> nodo_err_file["🔴 Debe cargar la evidencia."]
    
    nodo_eval_file -- "Sí" --> nodo_eval_action{"Evaluar acción solicitada"}
    
    nodo_eval_action -- "cancelar" --> nodo_eval_oc{"¿Existen solicitudes OC pendientes en SAP?"}
    nodo_eval_oc -- "Sí (> 0)" --> nodo_err_oc["🔴 No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."]
    nodo_eval_oc -- "No (= 0)" --> nodo_cancel_exec["Actualizar plan de obra a CANCELADO<br>Cancelar planillas de obra activas<br>Registrar liberación de fondos"]
    
    nodo_eval_action -- "suspender" --> nodo_susp_exec["Actualizar plan de obra a SUSPENDIDO<br>Guardar estado técnico anterior"]
    
    nodo_eval_action -- "truncar" --> nodo_trun_exec["Actualizar plan de obra a TRUNCO<br>Registrar control de situación trunca<br>Preservar metrados ejecutados"]
    
    nodo_cancel_exec & nodo_susp_exec & nodo_trun_exec --> nodo_guarda_file["Almacenar sustento digital en el servidor<br>Registrar evento en bitácora de auditoría<br>Consolidar cambios definitivamente"]
    
    nodo_guarda_file --> nodo_notify_ok["Retornar confirmación de éxito y refrescar grilla"]
    nodo_notify_ok --> nodo_end_ok["🔴 Fin de Operación"]
    nodo_err_file --> nodo_end_err["🔴 Fin con Error"]
    nodo_err_oc --> nodo_end_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra [92]
    participant UI as Consola Web de Consulta de Obras
    participant BE as Orquestador Backend de Gestión de Obra
    participant MCons as Gestor de Consultas de Obra
    participant MPo as Gestor de Planillas de Obra
    participant DB as Base de Datos

    U->>UI: 1. Selecciona acción operativa (cancelar / truncar / suspender)
    UI->>UI: 2. Renderiza modal adaptativo con catálogo de motivos
    U->>UI: 3. Selecciona motivo, redacta justificación, adjunta evidencia y confirma
    UI->>BE: 4. Transmitir solicitud de detención de obra con archivo adjunto
    
    BE->>BE: 5. Validar sesión activa y presencia de evidencia digital
    BE->>DB: 6. Iniciar persistencia atómica en base de datos

    alt Acción = Cancelar
        BE->>MCons: 7. Consultar si existen solicitudes de OC pendientes en SAP
        BE->>DB: 8. Consultar solicitudes activas de creación o edición de OC
        DB-->>BE: 9. Retorna conteo de solicitudes pendientes
        alt Hay OC pendientes (> 0)
            BE->>DB: 10. Revertir cambios transaccionales
            BE-->>UI: 11. Error: "No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."
        else Sin OCs pendientes (= 0)
            BE->>MPo: 12. Cancelar planillas de obra activas
            BE->>DB: 13. Actualizar estado de planillas a cancelado
            BE->>DB: 14. Actualizar estado de obra a Cancelado
        end
    else Acción = Suspender
        BE->>DB: 15. Actualizar estado de obra a Suspendido preservando estado técnico anterior
    else Acción = Truncar
        BE->>DB: 16. Registrar control de situación trunca y conmutar estado a Trunco
    end

    BE->>BE: 17. Almacenar archivo probatorio en repositorio digital
    BE->>DB: 18. Asentar evento de cambio de estado en bitácora inmutable
    BE->>DB: 19. Consolidar cambios definitivamente en base de datos
    BE-->>UI: 20. Confirma actualización exitosa del expediente
    UI-->>U: 21. Notifica confirmación y refresca grilla de obras
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `[data-accion="cancelar"]` | Icono Acción Grilla | `<i class="zmdi zmdi-close" title="Cancelar Itemplan"></i>` | Abre modal adaptativo con título `"CANCELAR ITEMPLAN: [Código]"` cargando motivos de cancelación definitiva. |
| `[data-accion="truncar"]` | Icono Acción Grilla | `<i class="zmdi zmdi-scissors" title="Truncar Itemplan"></i>` | Abre modal adaptativo con título `"TRUNCAR ITEMPLAN: [Código]"` cargando motivos de obra trunca. |
| `[data-accion="suspender"]` | Icono Acción Grilla | `<i class="zmdi zmdi-pause" title="Suspender Itemplan"></i>` | Abre modal adaptativo con título `"SUSPENDER ITEMPLAN: [Código]"` cargando motivos de suspensión temporal. |
| `#modalDetenerPlanObra` | Ventana Modal | Formulario de Suspensión / Cancelación / Truncado | Ventana flotante única cuya cabecera `#tmDetenerPlanObra` se adapta dinámicamente según la acción elegida. |
| `#selectMotivo` | Desplegable Select2 | Motivo | Permite seleccionar la causal oficial catalogada de cancelación, truncado o suspensión. |
| `#txtComentario` | Textarea | Comentario | Permite redactar la justificación operativa detallada de la medida tomada. |
| `#fEvidenciaDetener` | Input File | Evidencia | Permite adjuntar el sustento documental (formatos permitidos: PDF, DOC, JPG, JPEG, PNG). |
| `#btnAceptar` | Botón Primario | Aceptar | Dispara el envío AJAX multipart a `/pqt_detenerItemplan`. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_pqt_plan_obra/C_consulta.php`
- **Vista Legacy:** `vf_pqt_plan_obra/v_consulta.php`
- **Modelos SQL Legacy:** `mf_pqt_plan_obra/m_pqt_consulta.php` y `mf_pqt_plan_obra/m_pqt_planobra.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **OC pendiente bloquea cancelación** | `MSG-FIJ-001A` | `countSolPdt > 0` | Control Presupuestal / SAP | Bloqueo transaccional | No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención. |
| **Falta evidencia en detención** | `MSG-FIJ-001B` | `Sin archivo adjunto` | Integridad Documental | Bloqueo de formulario | Debe cargar la evidencia. |
| **Itemplan no detectado** | `MSG-FIJ-001C` | `itemplan == null` | Validación de Parámetros | Excepción en servidor | Hubo un error al traer la info del itemplan!! |
| **Fallo en anulación OPEX** | `MSG-FIJ-001D` | `codigoSolicitud == null` | Integración SAP | Excepción transaccional | No se a generado la solicitud de anulación, verificar. |
| **Sesión expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión a caducado, actualizar la página |
| **Permiso insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las obras detenidas respetan la máquina de estados oficial, conmutando a `SUSPENDIDO` (6), `CANCELADO` (6) o `TRUNCO` (10).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** El acceso al endpoint de detención exige sesión activa y Permiso DB `201`.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo registro se referencia mediante su código único de Itemplan inmutable a lo largo de todo el ciclo de vida.
* **`RN-FIJ-010` (Hitos Secuenciales de Planta Externa y Liquidación):** Obras en estado `TERMINADO` o `CERTIFICADO` no admiten detención ni cancelación por cierre contable.
* **`RN-FIJ-011` (Restricción de Cancelación por Órdenes de Compra Activas):** No se permite solicitar la cancelación ni el truncado de una obra si registra solicitudes de OC de creación o edición pendientes de atención en SAP (`countSolPdt > 0`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión de Suspensión, Cancelación Definitiva y Truncado de Obras [HU-FIJ-022]
* **Propósito Operativo:** Proveer la interfaz modal interactiva y los servicios backend transaccionales para procesar de forma controlada la detención de obras de Red Fija (suspensión temporal, anulación definitiva o cierre trunco), salvaguardando la integridad presupuestal frente a SAP y manteniendo la bitácora inmutable del expediente.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `201`. Selección de la acción en la grilla (`cancelar`, `truncar`, `suspender`). Formulario con motivo seleccionado, comentario obligatorio y evidencia digital adjunta.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Poka-Yoke de Compromisos Financieros:** Si la acción es `cancelar`, consulta la existencia de solicitudes de OC en trámite. Si existen solicitudes de OC pendientes, aborta con `MSG-FIJ-001A`.
  - **Eje 2: Mutación de Estado y Cancelación de Órdenes:** Inicia la persistencia atómica en base de datos. Si es suspensión, asigna estado Suspendido [ID: 6] y guarda `estado_ant_suspendido`. Si es cancelación, asigna estado Cancelado [ID: 6] y cancela las POs en `planobra_po`. Si es truncado, asigna estado Trunco [ID: 10] y persiste en `control_trunco_situacion`.
  - **Eje 3: Almacenamiento Físico y Auditoría:** Sube el archivo adjunto a `uploads/detener_plan_obra/` e inserta la bitácora en `log_planobra`.
* **Resultado y Efecto de Negocio:** Conmutación atómica de estado de obra en base de datos, protección contra inconsistencias en SAP, y disponibilidad de evidencia para auditorías operativas.
* 📌 **Traza Legacy de Verificación:** Métodos `detenerItemplan()`, `reanudarItemplan()` y `revertirTruncoObra()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, vista `views/vf_pqt_plan_obra/v_consulta.php` y modelos `models/mf_pqt_plan_obra/m_pqt_consulta.php` y `models/mf_pqt_plan_obra/m_pqt_planobra.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Gestión de Obra (`/pqt_gestionarObra`):** Deshabilita la edición de partidas si la obra pasa a cancelada o suspendida.
2. **ERP SAP (Órdenes de Compra):** Procesa la anulación de reservas presupuestales liberando fondos PEP.
3. **Módulo de Asignación de Recursos:** Desasigna contratas y cuadrillas de obras canceladas o truncadas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Bloqueo de Cancelación por Orden de Compra Pendiente en SAP
* **Dado que** un Gestor de Obra con Permiso DB `201` selecciona la acción `"Cancelar"` para un Itemplan que registra solicitudes de OC pendientes (`countSolPdt > 0`),
* **Cuando** completa el formulario y pulsa `"Aceptar"`,
* **Entonces** el sistema cancela la transacción, ejecuta un ROLLBACK y notifica: `"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."`.

#### Escenario 2: Suspensión Temporal Exitosa con Respaldo de Estado Previo
* **Dado que** una obra en estado `"En Obra"` requiere paralización transitoria por veda municipal,
* **Cuando** el gestor selecciona `"Suspender"`, adjunta la notificación municipal en PDF y confirma la acción,
* **Entonces** el sistema actualiza `planobra` al estado Suspendido [ID: 6], guarda el estado anterior en `estado_ant_suspendido`, sube el archivo a `uploads/detener_plan_obra/` e inserta el evento en `log_planobra`.

#### Escenario 3: Truncado de Obra Preservando Metrados Ejecutados
* **Dado que** un expediente presenta negativa vecinal absoluta e insuperable,
* **Cuando** el usuario confirma la acción `"Truncar"` adjuntando el acta notarial,
* **Entonces** el sistema conmuta la obra a estado `10` (`TRUNCO`), registra el subestado en `control_trunco_situacion` y preserva los metrados ya ejecutados para su liquidación parcial.

#### Escenario 4: Reversión Exitosa de Obra Trunca
* **Dado que** se levantó el impedimento legal de una obra previamente truncada,
* **Cuando** el usuario pulsa `"Revertir Trunco"` e ingresa la justificación en `#modalRevertirTrunco`,
* **Entonces** el sistema procesa la solicitud de reversión de obra trunca, consulta `trunco_situacion_old`, restaura el estado previo en `planobra` y confirma `"Se revirtió el estado trunco correctamente"`.
