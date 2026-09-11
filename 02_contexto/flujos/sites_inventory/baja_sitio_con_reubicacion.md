---
flow_id: FLUJO-SIT-BAJA-R
name: Flujo Oficial de Baja de Sitio con Reubicación (R)
domain: sites_inventory
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Solicitante
  - Gestor Reubicador
  - Comité de Revisión (Planning, Transporte, Calidad, Regulatorio, Contratos, Operaciones)
  - Torrero / Gestor TDP
  - HubLean (Sistema Orquestador)
---

# Flujo Oficial de Baja de Sitio con Reubicación (R)

> **Identificador del Flujo:** `FLUJO-SIT-BAJA-R`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO BAJA DE SITIO (R) - Versión 1.0`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Describir y formalizar el proceso de Baja de Sitio con Reubicación (`R`), en el cual la baja de una estación activa origina automáticamente un nuevo **Requerimiento de Alta** en el proceso de **Búsqueda y Saneamiento (B&S)** para garantizar la continuidad del servicio, culminando con el cierre automático de la solicitud de baja cuando el nuevo sitio alcanza la Puesta en Servicio (`P.E.S.`).

### 1.2 Alcance
Aplica al **Gestor Solicitante**, al **Gestor Reubicador**, al **Comité de Revisión**, al **Torrero**, al **Gestor TDP** y a la plataforma **HubLean - Site Inventory**.

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Solicitante | Gestor Reubicador | Comité de Revisión | Torrero / Gestor TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Creación de Solicitud de Baja (R)** | **A / R** | I | - | - | C |
| **Carga de Sustento de Reubicación** | **A / R** | I | - | - | C |
| **Evaluación y Designación de Comité** | I | **A / R** | - | - | C |
| **Revisión y Conformidad del Comité** | I | I | **A / R** | - | C |
| **Generación Automática de Req. Alta (B&S)** | I | I | I | I | **A / R** |
| **Ejecución del Proceso B&S (Fases 1 a 8)** | - | C | - | **A / R** | C |
| **Aprobación de Carta de Inicio y Fecha P.E.S.** | I | I | - | **A / R** | C |
| **Cierre Automático de la Baja de Sitio** | I | I | I | I | **A / R** |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_solicitante ["Actor: Gestor Solicitante"]
        start_node(["🟢 Inicio: Solicitud Baja R"])
        act_sol_baja["📋 Clic en SOL. BAJA SITIO<br>(Digitar Código Único Actual)"]
        act_switch_reub["🔘 Activar Switch: ¿Es una reubicación?<br>(Habilita Sustento Reubicación)"]
        act_upload_sust["📋 Cargar Sustento de Reubicación<br>(.pdf, .doc, .xlsx máx 10MB)"]
        act_save_sol["📋 Guardar Solicitud<br>(Genera BAJA-R-AAAAMM-######)"]
    end

    subgraph sub_reubicador ["Actor: Gestor Reubicador"]
        act_eval_sol["📋 Evaluar Solicitud de Baja R<br>(Detalle y Sustento Técnico)"]
        gw_eval_reub{"❓ ¿Decisión del Gestor Reubicador?"}
        act_select_comite["📋 Designar Integrantes del Comité de Revisión<br>(Planning, Transporte, Calidad, etc.)"]
        st_rechazado_reub["🏷️ Estado: RECHAZADO / DESAPROBADO<br>(Fin del Proceso sin Reubicación)"]
    end

    subgraph sub_comite ["Actor: Comité de Revisión"]
        act_rev_comite["📋 Revisión de Solicitud por Áreas Designadas<br>(Acción: Revisión / Observar)"]
        gw_comite_unanimidad{"❓ ¿Conformidad Unánime<br>del Comité de Revisión?"}
        st_comite_obs["🏷️ Estado: OBSERVADO<br>(A la espera de subsanación)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_en_eval["🏷️ Etapa: Solicitud de Baja<br>Estado: EN EVALUACIÓN"]
        st_en_revision["🏷️ Etapa: Comité de Revisión<br>Estado: EN REVISIÓN"]
        st_creado_alta["🏷️ Etapa: Gestión Req. Alta<br>Estado: CREADO<br>(Enlace a B&S con Código Anterior)"]
        act_auto_pes_detect["⚙️ Detección Automática de Cierre B&S:<br>Gestor TDP registra Fecha P.E.S."]
        st_finalizado["🏷️ Estado: FINALIZADO<br>(Cierre Automático de Solicitud de Baja)"]
    end

    subgraph sub_bys ["Proceso Relacionado: Búsqueda y Saneamiento (B&S)"]
        act_exec_bys["🏗️ Ejecución de 8 Fases de B&S<br>(Torrero y Gestor TDP)"]
        act_gen_cod_reem["🏷️ Asignación de Nuevo Código Único:<br>Nombre Estación + Sufijo '_REEM'"]
        act_finalizar_imp["🏁 Estado: Finalizado Implementación<br>(Carta de Inicio Aprobada y Fecha P.E.S.)"]
    end

    %% Secuencia Inicial
    start_node --> act_sol_baja
    act_sol_baja --> act_switch_reub
    act_switch_reub --> act_upload_sust
    act_upload_sust --> act_save_sol
    act_save_sol --> st_en_eval

    %% Evaluación del Gestor Reubicador
    st_en_eval --> act_eval_sol
    act_eval_sol --> gw_eval_reub
    gw_eval_reub -->|Aprobar| act_select_comite
    gw_eval_reub -->|Rechazar| st_rechazado_reub
    gw_eval_reub -->|Observar| st_en_eval

    act_select_comite --> st_en_revision

    %% Revisión del Comité
    st_en_revision --> act_rev_comite
    act_rev_comite --> gw_comite_unanimidad
    gw_comite_unanimidad -->|Todos Aprueban Revisado| st_creado_alta
    gw_comite_unanimidad -->|Al menos uno Observa| st_comite_obs
    st_comite_obs -.->|Subsanación| st_en_revision

    %% Disparo de Búsqueda y Saneamiento
    st_creado_alta --> act_exec_bys
    act_exec_bys --> act_gen_cod_reem
    act_gen_cod_reem --> act_finalizar_imp

    %% Sincronización y Cierre Automático
    act_finalizar_imp --> act_auto_pes_detect
    act_auto_pes_detect --> st_finalizado
    st_finalizado --> end_node(["🔴 Fin del Flujo"])
```

---

## 3. Matriz de Estados y Transiciones

| Estado de la Baja | Etapa en HubLean | Responsable Activo | Evento Disparador | Condición / Regla | Estado Siguiente |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EN EVALUACIÓN` | Solicitud de Baja | Gestor Reubicador | Gestor Solicitante guarda con switch de reubicación activo. | Nomenclatura `BAJA-R-AAAAMM-######` y sustento obligatorio (`RN-SIT-013`). | `EN EVALUACIÓN` |
| `EN REVISIÓN` | Comité de Revisión | Comité de Revisión | Gestor Reubicador aprueba y selecciona integrantes del comité. | Traslado de responsabilidad multi-área (`Planning`, `Transporte`, etc.). | `EN REVISIÓN` |
| `OBSERVADO` | Comité de Revisión | Gestor Reubicador | Un integrante del comité o el reubicador observa la solicitud. | Permanece en la etapa hasta subsanar sustento técnico. | `EN REVISIÓN` |
| `DESAPROBADO` | Solicitud de Baja | Gestor Solicitante | Gestor Reubicador rechaza la solicitud. | Fin del proceso sin originar Requerimiento de Alta. | `DESAPROBADO` |
| `CREADO` | Gestión Req. Alta | HubLean / B&S | 100% de los integrantes del comité emiten veredicto `Revisado`. | Creación automática de Req. de Alta en B&S (`RN-SIT-010`). | `En Proceso B&S` |
| `FINALIZADO` | Baja de Sitio | HubLean / Sistema | Gestor TDP registra la Fecha `P.E.S.` en B&S. | Detección automática de `Finalizado Implementación` (`RN-SIT-015`). | `FINALIZADO` |

---

## 4. Procedimiento Operativo Detallado

### 4.1 Creación de Solicitud de Baja R (Gestor Solicitante)
1. Ingresar al módulo `Baja De Sitio` y hacer clic en `SOL. BAJA SITIO`.
2. Digitar el `Código Único` (ej: `SM00484`); el sistema autocompleta los datos del sitio.
3. Activar obligatoriamente el interruptor **`¿Es una reubicación?`**.
4. Cargar el archivo **`Sustento (Reubicación)`** (obligatorio, hasta 10 MB).
5. Guardar la solicitud: se genera el código `BAJA-R-AAAAMM-######` en estado `EN EVALUACIÓN` a cargo del `Gestor Reubicador`.

### 4.2 Evaluación y Designación de Comité (Gestor Reubicador)
1. El Gestor Reubicador evalúa la justificación técnica de reubicación.
2. Si es conforme, hace clic en `Aprobar` y selecciona en el campo **`Comité revisión`** a las áreas técnicas responsables.
3. La solicitud pasa al estado `EN REVISIÓN`.

### 4.3 Validación Unánime del Comité de Revisión
1. Cada integrante designado revisa la solicitud en el `Histórico solicitud` y hace clic en `Revisión` $\rightarrow$ `Enviar`.
2. Cuando todas las áreas han emitido su revisión aprobatoria, el sistema HubLean crea automáticamente un nuevo **Requerimiento de Alta** en el módulo Búsqueda & Saneamiento.

### 4.4 Proceso de Búsqueda y Saneamiento y Generación de Nuevo Código Único
1. El Requerimiento de Alta generado conserva el Código Único anterior como referencia y sigue las 8 fases estándar de B&S (`FLUJO-SIT-BYS`).
2. El nuevo Código Único generado para el candidato reubicado adopta el nombre de estación original con el sufijo **`_REEM`** (ej: `SM00681 — REP_SAN_FERNANDO_REEM`, según `RN-SIT-014`).

### 4.5 Cierre Automático de la Baja por P.E.S.
1. Cuando el Gestor TDP aprueba la Carta de Inicio y registra la Fecha de Puesta en Servicio (**`P.E.S.`**), el Requerimiento de Alta alcanza el estado `Finalizado Implementación`.
2. HubLean detecta este hito y actualiza de forma automática el estado de la solicitud original `BAJA-R-…` a **`FINALIZADO`**, concluyendo el ciclo de reubicación.
