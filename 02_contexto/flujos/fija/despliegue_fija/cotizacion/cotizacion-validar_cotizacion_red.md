---
flow_id: "FL-FIJ-RT-VALCOTI"
name: "Flujo Oficial de Validación de Cotización RED"
domain: fija
bounded_context: cotizacion
application: Plan Obra 2.0 / HubLean
version: "2.0.0"
status: "APROBADO"
permission_db_id: 115
route: "/valCoti"
controller: "controllers/cf_cotizacion/C_validar_cotizacion.php"
view: "vf_cotizacion/v_validar_cotizacion.php"
model: "mf_cotizacion/m_validar_cotizacion.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-042"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP (ID: 92)"
  - "EMPRESA COLABORADORA (EECC - INFORMADO)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-VAL-01"
  - "RN-VAL-02"
  - "RN-VAL-03"
  - "RN-VAL-04"
---

# Flujo Oficial de Validación de Cotización RED

> **Identificador del Flujo:** `FL-FIJ-RT-VALCOTI` (Alias Operativo: `getValidarCotizacion`)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `cotizacion`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso ID:** `115` (`VALIDAR COTIZACION RED`) | **Ruta:** `/valCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-042`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-VAL-01`, `RN-VAL-02`, `RN-VAL-03`, `RN-VAL-04`  
> **Estado:** `APROBADO (Homologado con Entorno 2.0 y Pruebas Reales de Campo)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa, funcional y técnica oficial para la capacidad de negocio **Validación de Cotización RED** (`/valCoti`). Gobierna la consola de evaluación técnico-económica de los expedientes de obra cotizados y remitidos por las contratas desde el módulo de Registro de Cotización RED (`/reCoti`). Abarca la auditoría documental del archivo de evidencia/necesidad adjunto, la revisión de los importes de Mano de Obra (MO) y Materiales (MAT), y la ejecución del dictamen formal del expediente mediante tres caminos de validación mutuamente excluyentes: Devolución a la contrata para subsanación, Aprobación con emisión automática de Solicitud de Creación de Orden de Compra (OC), o Rechazo con cancelación definitiva del Itemplan.

### 1.2 Actor Responsable del Módulo

- **Gestor de Integratel (TDP - ID: 92):** Rol único facultado para operar y gestionar esta bandeja de validación. Es el responsable exclusivo de auditar el sustento técnico cargado por la contrata, verificar la coherencia de los costos presupuestados frente al alcance de la obra, y emitir la decisión resolutiva (Devolver, Aprobar o Rechazar).
- **Empresa Colaboradora (EECC):** Actúa como actor informado / receptor en caso de devolución del expediente, debiendo consultar los motivos registrados para corregir montos o documentación en la bandeja de registro.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/dominios/usuarios.md`](../../../../01_glosario/dominios/usuarios.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR INTEGRATEL (TDP - ID: 92) | EMPRESA COLABORADORA (EECC) | HubLean Core / Backend |
| :--- | :---: | :---: | :---: |
| **1. Consulta y Filtrado de Bandeja (/valCoti)** | **A / R** | - | **C** (Valida Permiso DB 115) |
| **2. Descarga y Auditoría de Evidencias Adjuntas** | **A / R** | - | **A** (Recupera archivo de sustento) |
| **3. Ejecutar Devolución de Cotización (Opción 1)** | **A / R** | **I** (Recibe expediente para subsanar) | **A / R** (Transiciona a bandeja /reCoti y registra log) |
| **4. Ejecutar Aprobación de Cotización (Opción 2)** | **A / R** | **I** (Notificado de aprobación) | **A / R** (Genera Solicitud de Creación de OC y actualiza BD) |
| **5. Ejecutar Rechazo de Cotización (Opción 3)** | **A / R** | **I** (Notificado de cancelación) | **A / R** (Conmuta Itemplan a Cancelado y cierra proceso) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Integratel (TDP) | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:cotizacion:validate` |
| `sub_eecc` | Contratista | `EECC / JEFE DE OBRA` | **I** | `fija:cotizacion:view` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:cotizacion:orchestrate` |

---

## 2. Componentes de Interfaz y Tabla Principal de Registros

### 2.1 Filtros Superiores de Búsqueda
Permiten acotar la lista de cotizaciones pendientes de revisión:
- **`ItemPlan`:** Caja de texto libre para buscar directamente por código de obra específico (ej: `26-6610200259`).
- **`EECC`:** Selector desplegable para filtrar por Empresa Colaboradora ejecutante.
- **`Proyecto`:** Selector desplegable del catálogo maestro de proyectos macro (ej: `CABLEADO DE EDIFICIOS`, `PLANTA EXTERNA`).
- **`SubProyecto`:** Selector desplegable para filtrar por el subproyecto específico.
- **Botón `BUSCAR`:** Ejecuta la consulta en el servidor aplicando los filtros seleccionados y refresca la grilla inferior.

### 2.2 Controles de Tabla DataTables
- **Buscador Rápido:** Input reactivo `Buscar registros...` para filtrado en tiempo real en todas las columnas.
- **Selector de Paginación:** Menú desplegable con opción predeterminada de `15 Filas` (opciones: 15, 30, 50, 100).
- **Botones de Utilidad:** `Imprimir` (vista de impresión simplificada), `Pantalla completa` (expansión visual total) y `Descargar` (exportación a Excel / CSV).

### 2.3 Matriz Canónica de Columnas de la Tabla Principal (14 Columnas Exactas)

| Nro. | Encabezado en Grilla | Tipo de Componente | Significado Funcional y Lógica de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | *(Sin título en cabecera)* | Botón / Ícono Descarga | Ícono de carpeta con flecha para descargar directamente el archivo de evidencia/necesidad adjuntado por la EECC durante la cotización. |
| **2** | `ITEM PLAN` | Texto | Código único alfanumérico identificador del proyecto en Red Fija (ej. `26-6610200259`). |
| **3** | `MONTO MO` | Moneda (S/.) | Importe cotizado para Mano de Obra remitido por la contrata. |
| **4** | `MONTO MAT` | Moneda (S/.) | Importe cotizado para Materiales remitido por la contrata. |
| **5** | `MONTO TOTAL` | Moneda (S/.) | Sumatoria total de la cotización (`MONTO MO + MONTO MAT`). |
| **6** | `PROYECTO` | Texto | Nombre descriptivo del macroproyecto al que pertenece la obra. |
| **7** | `SUB PROYECTO` | Texto | Nombre descriptivo del subproyecto específico. |
| **8** | `EECC` | Texto | Razón social o denominación de la Empresa Colaboradora que presentó la cotización. |
| **9** | `JEFATURA` | Texto | Jefatura zonal territorial responsable de la demarcación geográfica. |
| **10** | `REGIÓN` | Texto | Clasificación geográfica operativa: `LIMA` o `PROVINCIA`. |
| **11** | `ESTADO PLAN` | Badge / Texto | Estado operativo actual del Itemplan en el ciclo de vida (ej. `Pre Registro`). |
| **12** | `FECHA ENVÍO` | Timestamp | Fecha y hora en la que la EECC despachó la cotización a validación (`YYYY-MM-DD HH:MM:SS`). |
| **13** | `USUARIO ENVÍO` | Texto | Código o nombre del usuario de la contrata que efectuó el envío desde `/reCoti`. |
| **14** | *(Sin título en cabecera)* | Grupo de Botones Action | Contiene los 3 botones operativos para emitir la decisión resolutiva: Devolver (flecha curva), Aprobar (check `✓`) y Rechazar (bloqueo `⊘`). |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo de Proceso de Negocio E2E (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Ingesta de Cotización"]
        st_start(["🟢 Inicio: Cotización Despachada desde Registro Cotización RED (/reCoti)"]) --> act_ingreso["Expediente ingresa a Bandeja de Validación (/valCoti)"]
    end

    subgraph sub_tdp ["2. Gestor Integratel (TDP - ID: 92)"]
        act_ingreso --> act_filtros["Aplicar Filtros de Búsqueda (ItemPlan, EECC, Proyecto, SubProyecto)"]
        act_filtros --> act_consulta["Consultar y Listar Expedientes Pendientes"]
        act_consulta --> act_download["Clic en ícono carpeta: Descargar y auditar archivo de evidencia adjunto"]
        
        act_download --> gw_decision{"❓ Dictamen del Gestor TDP<br>(Selección de Camino Operativo)"}

        %% Camino 1: Devolver
        gw_decision -- "Opción 1: Devolver Cotización" --> act_click_dev["Clic en ícono de flecha curva hacia atrás"]
        act_click_dev --> modal_dev["Desplegar Modal 'Motivo de devolución'<br>Instrucción: Ingrese el motivo de la devolución para continuar"]
        modal_dev --> act_input_dev["Digitar motivo obligatorio en textarea"]
        act_input_dev --> gw_conf_dev{"❓ Confirmación Modal"}
        gw_conf_dev -- "Cancel" --> act_consulta
        gw_conf_dev -- "Sí, devolver!" --> act_proc_dev["Ejecutar Devolución de Expediente (RN-VAL-01)"]

        %% Camino 2: Aprobar
        gw_decision -- "Opción 2: Aprobar Cotización" --> act_click_app["Clic en ícono de check (✓)"]
        act_click_app --> modal_app["Desplegar Modal de Confirmación:<br>¿Está seguro de aprobar la Cotización?<br>Recuerde que una vez aprobada la cotización no podrá revertir!"]
        modal_app --> gw_conf_app{"❓ Confirmación Modal"}
        gw_conf_app -- "Cancel" --> act_consulta
        gw_conf_app -- "Sí, aprobar!" --> act_proc_app["Ejecutar Aprobación y Disparo de OC (RN-VAL-02)"]

        %% Camino 3: Rechazar
        gw_decision -- "Opción 3: Rechazar Cotización" --> act_click_rec["Clic en ícono de bloqueo (⊘)"]
        act_click_rec --> modal_rec["Desplegar Modal 'Motivo de rechazo'<br>Instrucción: Ingrese el motivo del rechazo para continuar"]
        modal_rec --> act_input_rec["Digitar justificación obligatoria en textarea"]
        act_input_rec --> gw_conf_rec{"❓ Confirmación Modal"}
        gw_conf_rec -- "Cancel" --> act_consulta
        gw_conf_rec -- "Sí, rechazar!" --> act_proc_rec["Ejecutar Rechazo Definitivo (RN-VAL-03)"]
    end

    subgraph sub_backend ["3. HubLean Core / Orquestador Backend"]
        %% Impacto Devolver
        act_proc_dev --> act_db_dev["Actualizar cotizacion_analisis (estado = DEVUELTO)<br>Retirar de /valCoti y retornar a /reCoti<br>Registrar evento en Historial de Acciones"]
        act_db_dev --> end_dev(["🔴 Expediente Devuelto a la EECC"])

        %% Impacto Aprobar
        act_proc_app --> act_db_app["Actualizar cotizacion_analisis (estado = APROBADO)<br>Retirar de /valCoti<br>Generar Solicitud de Creación de OC en SAP<br>Transicionar Itemplan a PENDIENTE DE OC / DISEÑO<br>Registrar evento en Historial de Acciones"]
        act_db_app --> end_app(["🔴 Cotización Aprobada y Solicitud OC Creada"])

        %% Impacto Rechazar
        act_proc_rec --> act_db_rec["Actualizar cotizacion_analisis (estado = RECHAZADO)<br>Retirar de /valCoti<br>Conmutar ESTADO PLAN de Pre Registro a CANCELADO<br>Culminar definitivamente el proceso de obra<br>Registrar evento en Historial de Acciones"]
        act_db_rec --> end_rec(["🔴 Obra Cancelada Definitivamente"])
    end
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP - ID: 92)
    participant UI as Vista Bandeja (v_validar_cotizacion)
    participant MOD as Ventanas Modales (Devolución / Aprobación / Rechazo)
    participant BE as Backend Controller (C_validar_cotizacion)
    participant DB as Base de Datos (cotizacion_analisis / planobra)
    participant SAP as Módulo Solicitudes OC / SAP ERP
    actor EECC as Empresa Colaboradora (EECC)

    TDP->>UI: 1. Consulta bandeja aplicando filtros superiores (ItemPlan, EECC, Proyecto, SubProyecto)
    UI->>BE: 2. GET /valCoti con parámetros de búsqueda
    BE->>DB: 3. Consulta cotizaciones en estado PENDIENTE DE VALIDACIÓN
    DB-->>BE: 4. Retorna dataset de obras con montos, fechas y usuarios de envío
    BE-->>UI: 5. Renderiza tabla de 14 columnas

    opt Descarga y Revisión de Evidencia
        TDP->>UI: 6. Clic en ícono carpeta de columna inicial
        UI->>BE: 7. GET /descargarEvidencia (itemplan)
        BE-->>TDP: 8. Descarga archivo de evidencia/necesidad (.pdf / .zip / .xlsx)
    end

    alt Opción 1: Devolver Cotización (RN-VAL-01)
        TDP->>UI: 9. Clic en ícono flecha curva (Devolver)
        UI->>MOD: 10. Despliega modal 'Motivo de devolución'
        TDP->>MOD: 11. Ingresa motivo obligatorio y presiona 'Sí, devolver!'
        MOD->>BE: 12. POST /devolverCotizacion (itemplan, motivo)
        BE->>DB: 13. Actualiza cotizacion_analisis (estado=3) y escribe log_cotizacion
        BE-->>UI: 14. Retira Itemplan de la bandeja /valCoti
        Note over DB,EECC: El expediente regresa a la bandeja /reCoti para que la EECC lo subsane y vuelva a enviar
    else Opción 2: Aceptar / Aprobar Cotización (RN-VAL-02)
        TDP->>UI: 15. Clic en ícono check (Aprobar)
        UI->>MOD: 16. Despliega modal de advertencia irreversible
        TDP->>MOD: 17. Presiona 'Sí, aprobar!'
        MOD->>BE: 18. POST /aprobarCotizacion (itemplan)
        BE->>DB: 19. Actualiza cotizacion_analisis (estado=2) y costos en planobra
        BE->>SAP: 20. Genera automáticamente Solicitud de Creación de OC (solicitud_orden_compra)
        BE->>DB: 21. Transiciona Itemplan a PENDIENTE DE OC y registra log_cotizacion
        BE-->>UI: 22. Retira Itemplan de la bandeja /valCoti y confirma generación de OC
    else Opción 3: Rechazar Cotización (RN-VAL-03)
        TDP->>UI: 23. Clic en ícono de bloqueo (Rechazar)
        UI->>MOD: 24. Despliega modal 'Motivo de rechazo'
        TDP->>MOD: 25. Ingresa justificación obligatoria y presiona 'Sí, rechazar!'
        MOD->>BE: 26. POST /rechazarCotizacion (itemplan, motivo)
        BE->>DB: 27. Actualiza cotizacion_analisis (estado=RECHAZADO)
        BE->>DB: 28. Conmuta planobra ESTADO PLAN a CANCELADO (idEstadoPlan=6)
        BE->>DB: 29. Registra motivo de rechazo en log_cotizacion
        BE-->>UI: 30. Retira Itemplan de la bandeja y notifica fin definitivo del proceso
    end
```

---

## 4. Reglas de Negocio y Flujos de Decisión (Los 3 Caminos de Validación)

Para cada registro listado en la grilla, el Gestor de Integratel (TDP) dispone de tres caminos resolutivos excluyentes ubicados en la columna final de acciones:

```text
                                  ┌───────────────────────────────────────────────┐
                                  │      BANDEJA DE VALIDACIÓN COTIZACIÓN RED     │
                                  │            (/valCoti - Gestor TDP)            │
                                  └──────────────────────┬────────────────────────┘
                                                         │
                         ┌───────────────────────────────┼───────────────────────────────┐
                         │                               │                               │
                         ▼                               ▼                               ▼
               ┌───────────────────┐           ┌───────────────────┐           ┌───────────────────┐
               │    OPCIÓN 1:      │           │    OPCIÓN 2:      │           │    OPCIÓN 3:      │
               │DEVOLVER COTIZACIÓN│           │ APROBAR COTIZACIÓN│           │RECHAZAR COTIZACIÓN│
               │   (Flecha Curva)  │           │     (Check ✓)     │           │   (Bloqueo ⊘)     │
               └─────────┬─────────┘           └─────────┬─────────┘           └─────────┬─────────┘
                         │                               │                               │
                         ▼                               ▼                               ▼
                 Modal de Motivo                 Modal Advertencia               Modal de Motivo
                 (Texto Oblig.)                  (Irreversible)                  (Texto Oblig.)
                         │                               │                               │
                         ▼                               ▼                               ▼
                 Retorna a Bandeja               Genera Solicitud OC             ESTADO PLAN conmuta
                 /reCoti para que                Automática y avanza             a CANCELADO (Fin
                 la EECC subsane                 el flujo de la obra             definitivo de obra)
```

---

### 4.1 Opción 1: Devolver Cotización (`RN-VAL-01`)
- **Disparador Operativo:** Clic en el ícono de flecha curva hacia atrás en la columna de acciones.
- **Interacción Modal:**
  - Despliega una ventana modal con el encabezado formal:
    $$\text{Motivo de devolución}$$
  - Instrucción literal en pantalla:
    > *"Ingrese el motivo de la devolución para continuar:"*
  - Campo de Entrada: Área de texto (`textarea`) de ingreso obligatorio. Si el usuario intenta confirmar con el campo vacío, el sistema bloquea la acción notificando la exigencia del sustento.
  - Botones de Acción: `[ Sí, devolver! ]` y `[ Cancel ]`.
- **Efecto de Negocio y Transaccional:**
  1. Al presionar `Sí, devolver!`, el `Itemplan` **desaparece de inmediato de esta bandeja de validación** (`/valCoti`).
  2. El expediente **regresa a la bandeja anterior ("Registro de Cotización RED" - `/reCoti`)**.
  3. La columna `SITUACIÓN` en la bandeja de registro conmuta al estado:
     $$\text{DEVUELTO}$$
  4. La Empresa Colaboradora (EECC) visualiza el expediente devuelto, consulta el motivo registrado en el modal de Historial, y queda facultada para corregir los montos (MO/MAT), reemplazar el archivo de evidencia y despacharlo nuevamente a validación.

---

### 4.2 Opción 2: Aceptar / Aprobar Cotización (`RN-VAL-02`)
- **Disparador Operativo:** Clic en el ícono de check (`✓`) en la columna de acciones.
- **Interacción Modal:**
  - Despliega una ventana modal de advertencia preventiva con el mensaje literal:
    > *"¿Está seguro de aprobar la Cotización? Recuerde que una vez aprobada la cotización no podrá revertir!"*
  - Botones de Acción: `[ Sí, aprobar! ]` y `[ Cancel ]`.
- **Efecto de Negocio y Transaccional:**
  1. Al confirmar con `Sí, aprobar!`, el `Itemplan` **desaparece de esta bandeja de validación**.
  2. La cotización se consolida formalmente en estado `APROBADO` (`idEstadoCotizacion = 2`), bloqueando cualquier edición posterior de montos o archivos.
  3. El sistema **genera automáticamente la Solicitud de Creación de Orden de Compra (OC)** en la tabla `solicitud_orden_compra` para su atención en SAP ERP.
  4. El `Itemplan` actualiza sus costos consolidados de Mano de Obra y Materiales en `planobra`, y transiciona al estado operativo correspondiente según la tipología de obra (`PENDIENTE DE OC` o `DISEÑO`), prosiguiendo con el ciclo de vida normal de despliegue.

---

### 4.3 Opción 3: Rechazar Cotización (`RN-VAL-03`)
- **Disparador Operativo:** Clic en el ícono de bloqueo (`⊘`) en la columna de acciones.
- **Interacción Modal:**
  - Despliega una ventana modal con el encabezado formal:
    $$\text{Motivo de rechazo}$$
  - Instrucción literal en pantalla:
    > *"Ingrese el motivo del rechazo para continuar:"*
  - Campo de Entrada: Área de texto (`textarea`) de ingreso obligatorio donde el Gestor TDP debe justificar técnicamente el motivo por el cual la obra no es viable o no continuará.
  - Botones de Acción: `[ Sí, rechazar! ]` y `[ Cancel ]`.
- **Efecto de Negocio y Transaccional:**
  1. Al presionar `Sí, rechazar!`, el `Itemplan` **desaparece de la bandeja de validación**.
  2. **Culmina definitivamente el proceso de la obra**: El `ESTADO PLAN` del Itemplan conmuta de `Pre Registro` al estado terminal:
     $$\text{CANCELADO}$$
  3. La obra queda inhabilitada para cualquier tramitación posterior en el sistema (no admite nueva cotización, ni diseño, ni emisión de OC), preservando en la bitácora de auditoría el motivo y el usuario responsable del rechazo.

---

### 4.4 Descarga y Auditoría de Evidencias (`RN-VAL-04`)
- **Disparador Operativo:** Clic en el ícono de carpeta con flecha ubicado en la primera columna (columna inicial sin título de cabecera).
- **Comportamiento del Sistema:**
  - Consulta en el repositorio de archivos (`/uploads/evidencias/[itemplan]/`) el documento adjuntado por la EECC durante la formulación de la propuesta.
  - Inicia la descarga directa del expediente de sustento (formatos `.pdf`, `.zip`, `.rar` o `.xlsx`) sin alterar el estado del registro, permitiendo al gestor auditar los planos, metrados y presupuestos antes de emitir su decisión.

---

## 5. Trazabilidad e Historial de Acciones

Toda resolución adoptada por el Gestor TDP en la bandeja de validación inyecta un registro inmutable en la bitácora de auditoría (`log_cotizacion`), la cual es consultable desde el modal de Historial tanto en `/reCoti` como en las consolas de seguimiento de obra:

| Decisión Adoptada | Acción Registrada en Bitácora | Usuario Responsable | Comentario Almacenado en Historial | Impacto en Máquina de Estados |
| :--- | :--- | :--- | :--- | :--- |
| **Devolver Cotización** | `DEVOLUCION DE COTIZACION` | Gestor TDP (ID: 92) | Texto literal ingresado en el modal `Motivo de devolución`. | Retorna a `/reCoti`, situación pasa a `DEVUELTO`. |
| **Aprobar Cotización** | `APROBACION DE COTIZACION` | Gestor TDP (ID: 92) | `"Aprobado"` (o comentario de conformidad del gestor). | Genera Solicitud de OC, transiciona a `PENDIENTE DE OC`. |
| **Rechazar Cotización** | `RECHAZO DE COTIZACION` | Gestor TDP (ID: 92) | Texto literal ingresado en el modal `Motivo de rechazo`. | `ESTADO PLAN` pasa a `CANCELADO` (Fin de proceso). |

---

## 6. Reglas de Negocio Vinculadas

### `RN-VAL-01`: Protocolo de Devolución de Cotización a la Contrata
- **Descripción:** La devolución exige el registro obligatorio de un texto explicativo no vacío en el modal `Motivo de devolución`. La confirmación transiciona la cotización al estado `DEVUELTO` (`idEstadoCotizacion = 3`), retira el registro de `/valCoti`, lo retorna a la bandeja `/reCoti` y habilita a la EECC para su edición y reenvío.
- **Tipo:** Control Transaccional / Devolución de Flujo.
- **Mensaje:** `MSG-VAL-001`.

### `RN-VAL-02`: Aprobación Irreversible de Cotización y Generación de OC
- **Descripción:** La aprobación de la cotización es irreversible y exige la confirmación previa del modal de advertencia. La transacción consolida los costos de MO y MAT en `planobra`, actualiza la cotización a `APROBADO` (`idEstadoCotizacion = 2`), retira la obra de `/valCoti` y genera automáticamente la Solicitud de Creación de Orden de Compra (OC) en SAP ERP.
- **Tipo:** Transición de Estado / Disparo Asíncrono de Integración.
- **Mensaje:** `MSG-VAL-002`.

### `RN-VAL-03`: Rechazo Definitivo y Cancelación de Obra
- **Descripción:** El rechazo de la cotización exige el registro obligatorio de la justificación técnica en el modal `Motivo de rechazo`. La confirmación retira el expediente de la bandeja y conmuta el `ESTADO PLAN` del Itemplan directamente de `Pre Registro` a `Cancelado` (`idEstadoPlan = 6`), culminando definitivamente el proceso y bloqueando cualquier acción operativa ulterior.
- **Tipo:** Terminación de Proceso / Inactivación de Obra.
- **Mensaje:** `MSG-VAL-003`.

### `RN-VAL-04`: Auditoría Previa Mandatoria de Evidencias de Cotización
- **Descripción:** El sistema garantiza el acceso irrestricto de descarga de los archivos de sustento adjuntados por la contrata mediante el ícono de carpeta de la primera columna. La evaluación del Gestor TDP debe fundamentarse en la correspondencia entre los metrados del archivo descargado y los importes registrados en la grilla.
- **Tipo:** Auditoría Técnica y Control Documental.
- **Mensaje:** `MSG-VAL-004`.

### `RN-GLO-001`: Control de Acceso RBAC y Permiso 115
- **Descripción:** El acceso a la consola `/valCoti` exige la presencia activa del Permiso DB `115` (`VALIDAR COTIZACION RED`, subordinado al Permiso Padre `224` - Módulo Paquetizado `2`). Perfiles no autorizados son denegados con error 403.
- **Tipo:** Seguridad y Gobernanza de Acceso.
- **Mensaje:** `MSG-GLO-001`.

### `RN-GLO-002`: Autenticación y Token JWT
- **Descripción:** Toda petición asíncrona de consulta o resolución debe validar la sesión activa del usuario o el token JWT verificado en las cabeceras de autorización.
- **Tipo:** Autenticación.
- **Mensaje:** `MSG-GLO-002`.

### `RN-FIJ-001`: Validación de Ítem Plan y Estado Operativo
- **Descripción:** El Itemplan debe encontrarse en estado inicial `PRE-REGISTRO` y registrar una cotización enviada por la contrata para ser elegible de validación.
- **Tipo:** Ciclo de Vida del Itemplan.
- **Mensaje:** `MSG-FIJ-001`.

### `RN-FIJ-002`: Aprobación Obligatoria de Cotización por Integratel
- **Descripción:** Ningún Itemplan de Red Fija puede tramitar Solicitud de OC en SAP si su cotización no cuenta con la aprobación expresa del Gestor TDP en esta bandeja.
- **Tipo:** Control Financiero / Bloqueante.
- **Mensaje:** `MSG-FIJ-002`.

---

## 7. Integración Asíncrona y Sistemas Externos

- **Generación Automática de Solicitud de OC en SAP ERP:** Al confirmarse la aprobación (`RN-VAL-02`), el backend genera un registro en `solicitud_orden_compra` con tipo `CREACION_OC` y estado inicial `PENDIENTE`, asignando la cesta presupuestal y el código PEP correspondiente para su atención por ROBOTOC o GETEC.
- **Sincronización con FastData / Kafka (Arquitectura Target):** El dictamen de validación emite eventos a los tópicos correspondientes:
  * Aprobación: evento al tópico `fija.cotizacion.approved.v1` conteniendo el Itemplan, montos aprobados y el ID de Solicitud de OC.
  * Devolución: evento al tópico `fija.cotizacion.returned.v1` con el motivo de devolución para notificación a la contrata.
  * Rechazo: evento al tópico `fija.itemplan.cancelled.v1` para la liberación presupuestal y baja en sistemas corporativos.

---

## 8. Especificación Transaccional, Consultas SQL y Entidades de Base de Datos

### 8.1 Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas / Consultadas | Descripción del Impacto |
| :--- | :---: | :--- | :--- |
| `planobra` | `UPDATE` | `costo_unitario_mo`, `costo_unitario_mat`, `idEstadoPlan` | Actualización de costos en aprobación, o conmutación a `Cancelado` (6) en rechazo. |
| `cotizacion_analisis` | `UPDATE` | `idEstadoCotizacion`, `fecha_valida`, `usuario_valida`, `motivo_rechazo` | Actualización de estado: 2 (Aprobado), 3 (Devuelto), 4 (Rechazado). |
| `solicitud_orden_compra` | `INSERT` | `codigo_solicitud`, `itemplan`, `idEmpresaColab`, `monto`, `tipo_solicitud`, `estado` | Generación automática de solicitud de OC al aprobar (`RN-VAL-02`). |
| `evidencias_cotizacion` | `SELECT` | `itemplan`, `ruta_archivo`, `nombre_archivo` | Recuperación del archivo descargable mediante el ícono de carpeta. |
| `log_cotizacion` | `INSERT` | `itemplan`, `fecha_registro`, `idUsuario`, `accion`, `comentario` | Bitácora inmutable de eventos para auditoría de la decisión adoptada. |

### 8.2 Consultas SQL Clave por Camino de Validación

```sql
-- 1. Consulta de la Bandeja Principal (/valCoti)
SELECT 
    ec_ev.ruta_archivo AS archivo_evidencia,
    po.itemplan,
    ca.monto_mo,
    ca.monto_mat,
    (ca.monto_mo + ca.monto_mat) AS monto_total,
    p.proyectoDesc AS proyecto,
    sp.subProyectoDesc AS sub_proyecto,
    ec.empresaColabDesc AS eecc,
    c.jefatura,
    c.region,
    ep.estadoPlanDesc AS estado_plan,
    ca.fecha_envio,
    u.usuario AS usuario_envio
FROM cotizacion_analisis ca
INNER JOIN planobra po ON po.itemplan = ca.itemplan
INNER JOIN subproyecto sp ON sp.idSubProyecto = po.idSubProyecto
INNER JOIN proyecto p ON p.idProyecto = sp.idProyecto
INNER JOIN empresacolab ec ON ec.idEmpresaColab = po.idEmpresaColab
INNER JOIN central c ON c.idCentral = po.idCentral
INNER JOIN estadoplan ep ON ep.idEstadoPlan = po.idEstadoPlan
INNER JOIN usuario u ON u.idUsuario = ca.usuario_envio
LEFT JOIN evidencias_cotizacion ec_ev ON ec_ev.itemplan = ca.itemplan
WHERE ca.idEstadoCotizacion = 1 -- Pendiente de Validación
  AND po.idEstadoPlan = 1       -- Pre Registro
  AND (:itemplanFilter IS NULL OR po.itemplan = :itemplanFilter)
  AND (:idEmpresaColabFilter IS NULL OR po.idEmpresaColab = :idEmpresaColabFilter)
  AND (:idProyectoFilter IS NULL OR p.idProyecto = :idProyectoFilter)
  AND (:idSubProyectoFilter IS NULL OR sp.idSubProyecto = :idSubProyectoFilter);

-- 2. Opción 1: Devolver Cotización (RN-VAL-01)
UPDATE cotizacion_analisis 
SET idEstadoCotizacion = 3, -- Devuelto
    motivo_rechazo = :motivoDevolucion,
    fecha_valida = NOW(),
    usuario_valida = :idUsuarioSesion
WHERE itemplan = :itemplan;

INSERT INTO log_cotizacion (itemplan, fecha_registro, idUsuario, accion, comentario)
VALUES (:itemplan, NOW(), :idUsuarioSesion, 'DEVOLUCION DE COTIZACION', :motivoDevolucion);

-- 3. Opción 2: Aprobar Cotización y Disparo de Solicitud de OC (RN-VAL-02)
UPDATE cotizacion_analisis 
SET idEstadoCotizacion = 2, -- Aprobado
    fecha_valida = NOW(),
    usuario_valida = :idUsuarioSesion
WHERE itemplan = :itemplan;

UPDATE planobra 
SET costo_unitario_mo = :montoMo,
    costo_unitario_mat = :montoMat,
    idEstadoPlan = 2 -- Pendiente de OC / Diseño
WHERE itemplan = :itemplan;

INSERT INTO solicitud_orden_compra (
    codigo_solicitud, itemplan, idEmpresaColab, monto, tipo_solicitud, estado, fecha_registro, usuario_registro
) VALUES (
    :codigoSolicitudGenerado, :itemplan, :idEmpresaColab, :montoTotal, 'CREACION_OC', 'PENDIENTE', NOW(), :idUsuarioSesion
);

INSERT INTO log_cotizacion (itemplan, fecha_registro, idUsuario, accion, comentario)
VALUES (:itemplan, NOW(), :idUsuarioSesion, 'APROBACION DE COTIZACION', 'Aprobado');

-- 4. Opción 3: Rechazar Cotización y Cancelación de Obra (RN-VAL-03)
UPDATE cotizacion_analisis 
SET idEstadoCotizacion = 4, -- Rechazado Terminal
    motivo_rechazo = :motivoRechazo,
    fecha_valida = NOW(),
    usuario_valida = :idUsuarioSesion
WHERE itemplan = :itemplan;

UPDATE planobra 
SET idEstadoPlan = 6 -- CANCELADO
WHERE itemplan = :itemplan;

INSERT INTO log_cotizacion (itemplan, fecha_registro, idUsuario, accion, comentario)
VALUES (:itemplan, NOW(), :idUsuarioSesion, 'RECHAZO DE COTIZACION', :motivoRechazo);
```

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar la correspondencia físico-lógica con el sistema legacy PlanObra 2.0 (AS-IS), garantizando que los equipos de ingeniería y arquitectura target dispongan de los identificadores exactos extraídos del código fuente de producción.

- **Ruta HTTP Real:** `http://po.localhost/obra2.0/valCoti` (Método: `getValidarCotizacion`)
- **ID Permiso DB:** `115` (`VALIDAR COTIZACION RED`, Padre ID: `224`, Módulo Paquetizado: `2`)
- **Controlador Backend:** `C_validar_cotizacion.php` (`application/controllers/cf_cotizacion/`)
- **Vista Física UI:** `v_validar_cotizacion.php` (`application/views/vf_cotizacion/`)
- **Modelo SQL Backend:** `m_validar_cotizacion.php` (`application/models/mf_cotizacion/`)
- **Mapeo de Métodos y Funciones del Controlador Legacy:**
  * `getValidarCotizacion()` / `index()`: Valida sesión y permisos (224, 115, 2), recupera solicitudes en `Pre Registro` pendientes de validación y renderiza la pantalla.
  * `descargarArchivoEvidencia()`: Gestiona el enlace de la columna inicial para servir el archivo físico almacenado en `/uploads/evidencias/<itemplan>/`.
  * `devolverCotizacion()`: Procesa la Opción 1 recibiendo el motivo en textarea, actualizando la cotización a estado devuelto y registrando la traza en auditoría.
  * `aprobarCotizacion()`: Procesa la Opción 2 tras confirmar el modal, actualiza costos de obra e invoca la creación de la Solicitud de OC en SAP.
  * `rechazarCotizacion()`: Procesa la Opción 3 recibiendo la justificación, cancelando el Itemplan (`idEstadoPlan = 6`) y culminando la obra.
- **Componentes Javascript del Cliente:**
  * Inicialización DataTables sobre `#data-table` con ordenamiento por `FECHA ENVÍO` y paginación de 15 filas.
  * Modales interactivos (SweetAlert / Bootstrap Modal) configurados para solicitar los motivos de devolución/rechazo y la advertencia irreversible de aprobación.