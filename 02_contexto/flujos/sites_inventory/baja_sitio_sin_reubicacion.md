---
flow_id: FLUJO-SIT-BAJA-NR
name: Flujo Oficial de Baja de Sitio sin Reubicación (NR / Desmontaje)
domain: sites_inventory
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Solicitante
  - Comité Evaluador (Planning, Transporte, Desempeño, Calidad, Regulatorio, Contratos, Operaciones)
  - Gestor de Desmontaje
  - HubLean (Sistema Orquestador)
---

# Flujo Oficial de Baja de Sitio sin Reubicación (NR / Desmontaje)

> **Identificador del Flujo:** `FLUJO-SIT-BAJA-NR`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DE BAJA DE SITIO (NR) - Versión 1.0`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Describir y gobernar el proceso de desincorporación, desmontaje físico y baja definitiva de un sitio del inventario activo sin sustitución de cobertura (`NR`), desde el ingreso de la solicitud con sustento obligatorio hasta la asignación de la `Fecha de Baja de Sitio` y la actualización automática del sitio a `Inactivo` e `Inoperativo`.

### 1.2 Alcance
Aplica al **Gestor Solicitante**, a las áreas integrantes del **Comité Evaluador** (Planning, Transporte, Desempeño, Calidad y Desempeño, Regulatorio, Contratos y/u Operaciones), al **Gestor de Desmontaje** y a la plataforma **HubLean - Site Inventory**.

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Solicitante | Comité Evaluador | Gestor de Desmontaje | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **Creación de Solicitud de Baja (NR)** | **A / R** | I | - | C |
| **Selección de Comité Evaluador** | **A / R** | I | - | C |
| **Carga de Sustento Obligatorio** | **A / R** | - | - | C |
| **Actualización de Renta (Infra/Piso/Servidumbre)** | **A / R** | - | - | C |
| **Revisión y Veredicto Individual** | I | **A / R** | - | C |
| **Evaluación Unánime del Comité** | - | **A / R** | I | C |
| **Atención de Requerimiento de Baja** | I | I | **A / R** | C |
| **Registro de Fecha de Baja de Sitio** | I | - | **A / R** | C |
| **Inactivación Global del Sitio** | I | I | I | **A / R** |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_solicitante ["Actor: Gestor Solicitante"]
        start_node(["🟢 Inicio: Solicitud Baja NR"])
        act_sol_baja["📋 Clic en SOL. BAJA SITIO<br>(Formulario Crear Req. Baja)"]
        act_fill_data["📋 Ingresar Código Único (C.U.)<br>(Switch Reubicación: INACTIVO)"]
        act_select_comite["📋 Seleccionar Áreas del Comité Evaluador<br>(Planning, Transporte, Calidad, etc.)"]
        act_upload_sustento["📋 Cargar Sustento Obligatorio<br>(.pdf, .doc, .xlsx máx 10MB)"]
        act_edit_renta["📋 Opcional: Actualizar Renta<br>(Infraestructura, Piso, Servidumbre)"]
        act_save_sol["📋 Guardar Solicitud<br>(Genera BAJA-NR-AAAAMM-######)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_en_eval["🏷️ Etapa: Solicitud de Baja<br>Estado: EN EVALUACIÓN"]
        gw_eval_unanimidad{"❓ ¿Veredicto Unánime<br>del Comité Evaluador?"}
        st_observado["🏷️ Estado: OBSERVADO<br>(Permanece en Solicitud de Baja)"]
        st_desaprobado["🏷️ Estado: DESAPROBADO<br>(Fin del Proceso sin Desmontaje)"]
        st_pendiente["🏷️ Etapa: Gestión Req. Baja<br>Estado: PENDIENTE"]
        st_finalizado["🏷️ Etapa: Gestión Req. Baja<br>Estado: FINALIZADO"]
        act_auto_inact["⚙️ Actualización Automática del Sitio:<br>• Estado Global: INACTIVO<br>• Operatividad Global: INOPERATIVO"]
    end

    subgraph sub_comite ["Actor: Comité Evaluador (Multi-Área)"]
        act_rev_planning["📋 Revisión Área: Planning<br>(Aprobar / Observar / Desaprobar)"]
        act_rev_transporte["📋 Revisión Área: Transporte<br>(Aprobar / Observar / Desaprobar)"]
        act_rev_calidad["📋 Revisión Área: Calidad y Desempeño<br>(Aprobar / Observar / Desaprobar)"]
        act_rev_regulatorio["📋 Revisión Área: Regulatorio<br>(Aprobar / Observar / Desaprobar)"]
        act_rev_contratos["📋 Revisión Área: Contratos / Legal<br>(Aprobar / Observar / Desaprobar)"]
        act_rev_operaciones["📋 Revisión Área: Operaciones<br>(Aprobar / Observar / Desaprobar)"]
    end

    subgraph sub_desmontaje ["Actor: Gestor de Desmontaje"]
        act_atender_req["📋 Clic en Acción: Atender<br>(Ventana Validar Código Solicitud)"]
        act_reg_fecha_baja["📋 Registrar Fecha de Baja de Sitio"]
        act_validar_cierre["📋 Clic en VALIDAR<br>(Confirmación de Desmontaje)"]
    end

    %% Secuencia Inicial
    start_node --> act_sol_baja
    act_sol_baja --> act_fill_data
    act_fill_data --> act_select_comite
    act_select_comite --> act_upload_sustento
    act_upload_sustento --> act_edit_renta
    act_edit_renta --> act_save_sol
    act_save_sol --> st_en_eval

    %% Distribución al Comité
    st_en_eval --> act_rev_planning
    st_en_eval --> act_rev_transporte
    st_en_eval --> act_rev_calidad
    st_en_eval --> act_rev_regulatorio
    st_en_eval --> act_rev_contratos
    st_en_eval --> act_rev_operaciones

    act_rev_planning --> gw_eval_unanimidad
    act_rev_transporte --> gw_eval_unanimidad
    act_rev_calidad --> gw_eval_unanimidad
    act_rev_regulatorio --> gw_eval_unanimidad
    act_rev_contratos --> gw_eval_unanimidad
    act_rev_operaciones --> gw_eval_unanimidad

    %% Decisiones de la Compuerta Unánime
    gw_eval_unanimidad -->|Todos Aprueban| st_pendiente
    gw_eval_unanimidad -->|Al menos uno Observa| st_observado
    gw_eval_unanimidad -->|Al menos uno Desaprueba| st_desaprobado

    st_observado -.->|Subsanación de Observaciones| st_en_eval

    %% Atención y Desmontaje
    st_pendiente --> act_atender_req
    act_atender_req --> act_reg_fecha_baja
    act_reg_fecha_baja --> act_validar_cierre
    act_validar_cierre --> st_finalizado
    st_finalizado --> act_auto_inact
    act_auto_inact --> end_node(["🔴 Fin del Flujo"])
```

---

## 3. Matriz de Estados y Transiciones

| Estado del Requerimiento | Etapa en HubLean | Responsable Activo | Evento Disparador | Regla / Condición | Estado Resultante |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EN EVALUACIÓN` | Solicitud de Baja | Comité Evaluador | Gestor Solicitante guarda el requerimiento `BAJA-NR-AAAAMM-######`. | Requiere sustento obligatorio y selección de al menos 1 área evaluadora. | `EN EVALUACIÓN` |
| `OBSERVADO` | Solicitud de Baja | Gestor Solicitante | Al menos un integrante del Comité emite veredicto `Observar`. | Bloquea el avance a Desmontaje hasta subsanación documental. | `EN EVALUACIÓN` |
| `DESAPROBADO` | Solicitud de Baja | Gestor Solicitante | Al menos un integrante del Comité emite veredicto `Desaprobar`. | Rechazo definitivo; el proceso concluye sin desmontaje. | `DESAPROBADO` |
| `PENDIENTE` | Gestión Req. Baja | Gestor de Desmontaje | El 100% de las áreas designadas emiten veredicto `Aprobar`. | Unanimidad total del Comité Evaluador (`RN-SIT-011`). | `PENDIENTE` |
| `FINALIZADO` | Gestión Req. Baja | HubLean / Sistema | Gestor de Desmontaje registra `Fecha de Baja de Sitio` y valida. | El sistema actualiza el sitio a Inactivo / Inoperativo (`RN-SIT-012`). | `FINALIZADO` |

---

## 4. Procedimiento Operativo Detallado

### 4.1 Creación de Solicitud de Baja NR (Gestor Solicitante)
1. Ingresar al módulo `Baja De Sitio` y hacer clic en el botón `SOL. BAJA SITIO`.
2. Digitar el `Código Único` (ej: `SM00639`); el sistema autocompleta Nombre de Estación, Estado Global y Operatividad Global.
3. Verificar que el switch **`¿Es una reubicación?`** permanezca **DESACTIVADO**.
4. Seleccionar en el campo **`Comité evaluador`** a las áreas que deben evaluar la baja.
5. Cargar el archivo **`Sustento (Baja)`** (obligatorio, hasta 10 MB).
6. Opcionalmente editar datos contractuales de renta de Infraestructura, Piso o Servidumbre de Paso.
7. Clic en `Guardar`: se genera el código `BAJA-NR-AAAAMM-######` en estado `EN EVALUACIÓN`.

### 4.2 Revisión y Veredicto del Comité Evaluador
1. Cada integrante del comité accede desde el listado a los tres puntos de la fila y selecciona `Histórico solicitud` para revisar el sustento.
2. Emite su veredicto seleccionando `Aprobar`, `Observar` o `Desaprobar`:
   - **Todos Aprueban:** La solicitud transiciona a Etapa `Gestión de Requerimiento de Baja` en estado `PENDIENTE`.
   - **Uno Observa:** Pasa a `OBSERVADO` en la misma etapa.
   - **Uno Desaprueba:** Pasa a `DESAPROBADO` terminando el proceso.

### 4.3 Atención y Cierre del Desmontaje (Gestor de Desmontaje)
1. El Gestor de Desmontaje ingresa a la solicitud en estado `PENDIENTE` y selecciona la acción `Atender`.
2. En la ventana emergente, registra en el campo obligatorio la **`Fecha de Baja de Sitio`** (fecha efectiva de retiro en campo).
3. Clic en `VALIDAR`: el sistema confirma `Req. alta atendido, se atendió la baja sitio` y pasa a `FINALIZADO`.
4. El sistema ejecuta el job de actualización: en el módulo Códigos Únicos, el sitio queda con **Estado Global = Inactivo** y **Operatividad Global = Inoperativo**.
