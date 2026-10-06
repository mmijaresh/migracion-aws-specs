---
flow_id: FL-FIJ-ADM-025
parent_flow: FL-FIJ-PADRE-217
name: "Flujo de Bandeja Quiebres Itemplan Madre"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
permission_db_id: 406
route: /getQuiebresMadre
controller: controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php
view: views/vf_itemaplan_madre/v_bandeja_solicitud_habilitacion_presupuestal_madre.php
participants:
  - sub_gestor
  - sub_eecc
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
---

# Flujo de Bandeja Quiebres Itemplan Madre (`/getQuiebresMadre`)

> **Identificador del Flujo:** `FL-FIJ-ADM-025`  
> **Flujo Padre:** `FL-FIJ-PADRE-217` (`Administrativo Orden de Compra`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Ruta Backend / Endpoint:** `/getQuiebresMadre` (`controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php`)  
> **Vista Principal HTML:** `views/vf_itemaplan_madre/v_bandeja_solicitud_habilitacion_presupuestal_madre.php`  
> **Script JS de Eventos:** `public/js/js_itempla_madre/jsBandejaSolHabPresupuestal.js`  
> **Permiso RBAC DB:** `ID: 406` (Padre: `298` - `ID_MODULO_ADMINISTRATIVO`)  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, auditoría operacional y desensamblado transaccional profundo para la capacidad de negocio **Bandeja de Solicitud de Habilitación Presupuestal Itemplan Madre** (`/getQuiebresMadre`). Este módulo administra el ciclo de vida de las solicitudes de habilitación presupuestal para proyectos macro (Itemplan Madre), permitiendo la filtración multicriterio, gestión con comentarios de aprobación, liquidación transaccional vinculada a PEP1 de 20 caracteres y la emisión automatizada de Solicitudes de Orden de Compra (OC).

### 1.2 Alcance
Aplica a los analistas presupuestales de proyectos macro, gestores de contratos e Itemplan Madre, supervisores de finanzas y el módulo orquestador de Plan Obra 2.0 / HubLean.

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Consulta y Filtros"]
        st_start(["🟢 Inicio: Acceso a Bandeja Habilitación Presupuestal Madre"]) --> act_init["📋 Cargar Consola y Validar Permiso RBAC 406"]
        act_init --> act_filter["Formularios Filtros (#selectEstado, #txtSolicitud, #txtItemplan)"]
        act_filter --> act_fetch["⚡ Ejecutar Consulta de Solicitudes (#btnConsultar / filtrarTablaHG)"]
        act_fetch --> act_render["📊 Desplegar Expedientes Madre en Grilla (#contTabla / #data-table)"]
    end

    subgraph sub_actions ["2. Modales Operativos y Dictamen de Solicitud"]
        act_render --> gw_choice{"¿Estado Actual y Acción Seleccionada?"}
        
        gw_choice -->|Solicitud Pendiente| act_m_gest["✏️ Abrir Modal Gestionar Solicitud (#modalGestion)"]
        gw_choice -->|Solicitud Gestionada| act_m_liq["🟢 Abrir Modal Liquidar Solicitud (#modalLiquidacion)"]
        gw_choice -->|Ver Observación| act_m_com["👁️ Abrir Modal Comentario (#modalComentario)"]
    end

    subgraph sub_exec ["3. Procesamiento y Mutaciones Backend"]
        act_m_gest --> act_save_gest["⚡ Registrar Comentario y Cambiar a Estado GESTIONADO (gestionarSolicitud)"]
        act_m_liq --> act_save_liq["⚡ Validar PEP1 y Generar Solicitud OC Madre (liquidarSolicitud)"]
        
        act_save_gest --> act_update_db["💾 Actualizar Registro en solicitud_habilitacion_presupuestal"]
        act_save_liq --> act_gen_oc["💾 Generar Solicitud de Orden de Compra y Atender Expediente"]
    end

    subgraph sub_end ["4. Notificación y Cierre"]
        act_update_db --> act_refresh["📊 Actualizar Grilla de Solicitudes Madre (#contTabla)"]
        act_gen_oc --> act_refresh
        act_refresh --> st_end(["🔴 Fin: Gestión Habilitación Presupuestal Finalizada"])
    end
```

### 2.2 Diagrama de Secuencia End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Analista Presupuestal Itemplan Madre
    participant UI as Consola Habilitación Presupuestal Madre
    participant JS as Gestor Eventos Pantalla
    participant Ctrl as Controlador Habilitación Madre
    participant Model as Servicio Datos Itemplan Madre
    participant DB as Registro Obra 2.0

    Gestor->>UI: 1. Ingresa a la consola de gestión (/getQuiebresMadre)
    UI->>Ctrl: 2. Cargar vista principal y consultar permisos RBAC (298/406)
    Ctrl->>Model: 3. Consultar solicitudes de habilitación presupuestal pendientes
    Model->>DB: 4. Leer registros en tabla solicitud_habilitacion_presupuestal
    DB-->>Model: 5. Retornar dataset de expedientes madre
    Model-->>Ctrl: 6. Formatear HTML de la tabla consulta
    Ctrl-->>UI: 7. Desplegar pantalla principal con grilla (#contTabla)

    alt Gestionar Solicitud Pendiente (#modalGestion)
        Gestor->>UI: 8. Clic en icono 'Gestionar' (abrirModalGestion)
        UI->>Gestor: 9. Desplegar modal (#modalGestion) con campo #comentario
        Gestor->>UI: 10. Ingresa comentario de aprobación y confirma 'Gestionar'
        UI->>JS: 11. Invocar gestionarSolicitud() con confirmación de usuario
        JS->>Ctrl: 12. Transmitir actualización a estado GESTIONADO (estado 3)
        Ctrl->>Model: 13. Actualizar registro de solicitud con comentario
        Model->>DB: 14. Modificar registro y guardar auditoría de usuario
        DB-->>Model: 15. Confirmar actualización transaccional
        Model-->>Ctrl: 16. Retornar grilla de solicitudes actualizada
        Ctrl-->>JS: 17. Responder confirmación de exito
        JS-->>UI: 18. Actualizar #contTabla y cerrar modal (#modalGestion)
    end

    alt Liquidar Solicitud y Emitir OC (#modalLiquidacion)
        Gestor->>UI: 19. Clic en icono 'Liquidar' (abrirModalLiquidacion)
        UI->>Gestor: 20. Desplegar modal (#modalLiquidacion) con campo de entrada #pep1
        Gestor->>UI: 21. Ingresa PEP1 de 20 caracteres y confirma 'Liquidar'
        UI->>JS: 22. Validar formato PEP1 e invocar liquidarSolicitud()
        JS->>Ctrl: 23. Transmitir solicitud de liquidación con PEP1
        Ctrl->>Model: 24. Verificar que no exista OC previa y crear Solicitud OC Madre
        Model->>DB: 25. Registrar Solicitud OC y cambiar estado a ATENDIDO (estado 2)
        DB-->>Ctrl: 26. Confirmar transacción de liquidación
        Ctrl-->>UI: 27. Notificar éxito operacional y actualizar consola (#contTabla)
    end
```

---

## 3. Desglose de Componentes de Interfaz, Modales y Eventos JS

### 3.1 Componentes de Interfaz UI

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Texto en Pantalla | Evento JS / Función Asociada | Uso y Lógica de Negocio |
| :--- | :--- | :--- | :--- | :--- |
| `#selectEstado` | Select Dropdown | `ESTADO` | `filtrarTablaHG()` | Filtra expedientes por estado (`PENDIENTE` = 1, `GESTIONADO` = 3, `ATENDIDO` = 2). |
| `#txtSolicitud` | Input Text | `SOLICITUD` | `filtrarTablaHG()` | Filtro exacto por código de solicitud de habilitación. |
| `#txtItemplan` | Input Text | `ITEMPLAN MADRE` | `filtrarTablaHG()` | Filtro por código de Itemplan Madre asociado. |
| `button.btn-success` | Button | `CONSULTAR` | `onclick="filtrarTablaHG()"` | Ejecuta la consulta filtrada mediante envío a `filtrarTablaSolHabPresuMadre`. |
| `#contTabla` | Div Contenedor | `GRILLA DE SOLICITUDES` | `initDataTable('#data-table')` | Renderiza la tabla HTML de solicitudes con columnas de carta PDF, CUI, costo y acciones. |

### 3.2 Modales Operativos y Disparadores Transaccionales

| Elemento / Modal UI | ID Selector | Disparador / Evento JS | Método Backend del Controlador | Payload / Parámetros Transmitidos |
| :--- | :--- | :--- | :--- | :--- |
| **Modal Gestionar Solicitud** | `#modalGestion` | `abrirModalGestion` / `gestionarSolicitud` | `gestionarSolicitud` | `solicitud` (`codigo_solicitud_glob`), `comentario` (`#comentario`) |
| **Modal Liquidar Solicitud** | `#modalLiquidacion` | `abrirModalLiquidacion` / `liquidarSolicitud` | `liquidarSolicitud` | `solicitud` (`codigo_solicitud_glob`), `pep1` (`#pep1`) |
| **Modal Comentario** | `#modalComentario` | `abrirModalComentario` | N/A (Solo Lectura) | Muestra `#comentario2` deshabilitado con el detalle registrado |

---

## 4. Desensamblado Transaccional y Efectos Secundarios en Base de Datos

### 4.1 Método `gestionarSolicitud()`
1. **Validaciones Previas:** Verifica sesión activa de usuario (`idPersonaSession`), código de solicitud válido y comentario no nulo.
2. **Control de Estado:** Exige que la solicitud se encuentre en `estado = 1` (`PENDIENTE`).
3. **Mutación de Datos:** Invoca `m_bandeja_sol_habilitacion_presupuestal->updateSolicitud()`, modificando `estado = 3` (`GESTIONADO`), registrando `comentario_gestionado`, `fecha_gestionado` y el ID del usuario gestor.

### 4.2 Método `liquidarSolicitud()`
1. **Validaciones Previas:** Valida sesión activa, código de solicitud y formato estricto de `pep1` (exactamente 20 caracteres).
2. **Control de Estado:** Exige que la solicitud esté en `estado = 3` (`GESTIONADO`).
3. **Verificación de Inexistencia de OC:** Revisa que el Itemplan Madre no cuente con una solicitud previa de Orden de Compra.
4. **Emisión OC Madre:** Invoca `m_utils->generarSolicitudCreaItemPlanMadre($itemplan_m, $pep1)` para registrar la transacción presupuestal.
5. **Finalización Expediente:** Actualiza la solicitud a `estado = 2` (`ATENDIDO`), guardando `pep1`, `fecha_atencion` e `id_usuario_atencion`.

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción y Control Enforzado en Backend |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control de Acceso RBAC | Verificación estricta del permiso DB `406` mediante `$this->lib_utils->getHTMLPermisos($permisos, 298, 406, 2)`. Si no cuenta con permiso, redirige a `login`. |
| **`RN-GLO-002`** | Trazabilidad de Auditoría | Log inmutable de usuario y marca de tiempo en la gestión y atención de habilitaciones presupuestales. |
| **`RN-FIJ-001`** | Integridad Presupuestal Madre | Exigencia de formato PEP1 de 20 caracteres y validación de ausencia de solicitudes de OC preexistentes antes de emitir la liquidación. |
| **`RN-FIJ-002`** | Tramado Solicitud OC | Generación automatizada de la solicitud de Orden de Compra para Itemplan Madre al completar la liquidación. |
