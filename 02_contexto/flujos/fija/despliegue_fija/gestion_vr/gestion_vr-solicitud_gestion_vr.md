---
flow_id: "FL-FIJ-RT-GETSOLICITUDVR"
name: "Flujo Oficial de Proceso: Solicitud VR / Solicitud Gestión VR (getSolicitudVR)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-219"
    - "HU-FIJ-220"
    - "HU-FIJ-221"
  antecessor_stories:
    - "HU-FIJ-208"
    - "HU-FIJ-212"
  successor_stories:
    - "HU-FIJ-215"
    - "HU-FIJ-290"
legacy_trace:
  route: "getSolicitudVR"
  permission_db_id: 125
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_solicitud_Vr.php"
  view: "views/vf_liquidacion/v_solicitud_Vr.php"
  comment: "Registro de solicitud de modificación/adición/devolución de materiales para Vale de Reserva"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
  object_storage: "Amazon S3 (Evidencias Excel de Exceso - Máx. 40 MB)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-032"
  - "RN-FIJ-033"
  - "RN-FIJ-035"
  - "RN-FIJ-037"
---

# Flujo Oficial de Proceso: Solicitud VR / Solicitud Gestión VR (`getSolicitudVR`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Propósito Operativo:** Consola operativa que permite a la Empresa Colaboradora (EECC) registrar solicitudes de **Adición**, **Modificación** o **Devolución** de materiales sobre órdenes de trabajo (PTR/PO) en estado "Aprobado" que ya cuentan con un Vale de Reserva (VR) de 7 dígitos asignado, integrando control presupuestal con derivación a solicitud de exceso y validaciones diferenciadas de bloqueo.  
> **Ruta Canónica de Entrada:** `getSolicitudVR` (Permiso DB: `125` - Solicitud Gestión VR, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  
> **Glosarios y Catálogos Relacionados:** [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md) | [Catálogo Maestro de Perfiles y Permisos](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md) | [Bandeja de Aprobación CAPEX](gestion_vr-bandeja_aprobacion.md) | [Bandeja de Atención de Solicitudes](gestion_vr-bandeja_atencion_solicitud.md) | [Glosario Dominio Fija](../../../../../01_glosario/dominios/fija.md) | [Reglas de Negocio Fija](../../../../../01_glosario/reglas_negocio/fija.md)

---

## 1. Identificación, Gobernanza RACI y Matriz de Perfiles (SoD)

### 1.1 Rol Responsable Principal del Módulo
La operación del módulo **Solicitud VR (`getSolicitudVR`)** recae de forma principal sobre la **Empresa Colaboradora (EECC)**:
* **Responsabilidad Operativa:** Gestionar las solicitudes de **Adición**, **Modificación** o **Devolución** de materiales asociados a una PTR/PO en ejecución que ya cuenta con un Vale de Reserva (VR) atendido, incluyendo la carga de sustento documental cuando las modificaciones generan un exceso presupuestal.
* **Ámbito de Datos:** La EECC opera estrictamente sobre los ItemPlans y órdenes asignadas a su razón social.

---

### 1.2 Matriz Oficial de Perfiles Activos con Acceso a `getSolicitudVR` (Permiso DB 125 - SSOT)
Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 125` (`Solicitud Gestión VR` / ruta `getSolicitudVR`) se gobierna bajo los siguientes **perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol RACI | Alcance Operativo en `getSolicitudVR` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Territorio e Ingeniería PEX (EECC) | **R / A (Operador Principal)** | Empresa Colaboradora (EECC). Consulta ItemPlans asignados, ajusta materiales (Adición/Devolución/Modificación) y emite solicitudes VR o de exceso. | `fija:vr:request:create`, `fija:materiales:read`, `fija:exceso:request` |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX (TDP) | **C / I (Supervisión TDP)** | Gestor de Integratel (TDP). Consulta, acompañamiento operativo y posterior evaluación de excesos en bandeja correspondiente. | `fija:vr:request:read`, `fija:vr:request:create`, `fija:materiales:read` |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX (TDP) | **C / I (Gestor Territorial)** | Supervisión territorial de requerimientos de materiales sobre obras PEX en ejecución. | `fija:vr:request:read`, `fija:vr:request:create` |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX (TDP) | **S (Soporte Especializado)** | Soporte técnico zonal para incidencias de kits de materiales o bloqueos de PTR. | `fija:vr:request:read`, `fija:support:manage` |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX (TDP) | **I (Jefatura)** | Monitoreo de desviaciones de materiales y ampliaciones de costo en su ámbito territorial. | `fija:vr:request:read` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija y Móvil | **S (Soporte Despliegue)** | Soporte transversal ante quiebres de catálogo de almacenes o kits de estación. | `fija:vr:request:read`, `fija:support:manage` |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | **S (Soporte TI)** | Soporte técnico nivel 2 para diagnóstico de persistencia y trazabilidad de solicitudes. | `fija:admin:soporte`, `fija:vr:request:read` |

---

### 1.3 Segregación de Funciones (SoD) entre Emisión y Aprobación
El diseño del circuito de materiales separa estrictamente la emisión de la aprobación:
* **Emisión (`getSolicitudVR`):** Ejecutada por la **EECC** (`TERRITORIO_INGENIERIA_CONTRATAS`).
* **Validación de Solicitud VR Estándar:** Ejecutada exclusivamente por personal de Integratel (TDP) / Logística en la `"Bandeja Solicitud Vale Reserva"` ([`gestion_vr-bandeja_atencion_solicitud.md`](gestion_vr-bandeja_atencion_solicitud.md)).
* **Aprobación de Solicitud de Exceso Presupuestal:** Ejecutada exclusivamente por el **Gestor de Integratel (TDP)** en la `"Bandeja de Excesos"`. La EECC nunca puede auto-aprobar sus solicitudes de VR ni sus solicitudes de ampliación de costo.

---

## 2. Objetivo, Condición de Ingreso y Validaciones de Bloqueo Diferenciadas

### 2.1 Objetivo del Módulo
Permitir a la Empresa Colaboradora (EECC) emitir solicitudes formales de **Adición**, **Modificación** o **Devolución** de materiales sobre una PTR/PO de materiales perteneciente a un ItemPlan en ejecución.

### 2.2 Condición de Entrada Obligatoria (Regla de Visibilidad de PTR)
Para que una PTR/PO pueda ser seleccionada y operada en este módulo debe cumplir de manera obligatoria dos requisitos simultáneos:
1. **Estado "Aprobado":** La PTR/PO de materiales debe encontrarse formalmente en estado `"Aprobado"` (`estado_po = 3`).
2. **Vale de Reserva (VR) Asignado:** La orden debe contar con un código de Vale de Reserva (VR) válido de **7 dígitos numéricos** previamente asignado (`RN-FIJ-023`).

> **Comportamiento ante Incumplimiento:** Si el ItemPlan ingresado no posee PTRs en estado `"Aprobado"` (por ejemplo, si sus órdenes continúan en estado `"Pre Aprobado"` o `"Registrado"` sin VR asignado), el menú desplegable **PTR** no listará opciones operables.

---

### 2.3 Matriz Diferenciada de Bloqueos Independientes (Poka-Yoke de Concurrencia)
El módulo aplica **dos mecanismos de bloqueo completamente independientes** que actúan en momentos distintos del flujo y dependen de bandejas aprobadoras diferentes:

| Dimensión | Bloqueo 1: Solicitud VR Previa Pendiente | Bloqueo 2: Solicitud de Exceso Pendiente |
|---|---|---|
| **Momento de Evaluación** | Al ingresar el **ItemPlan** o seleccionar la **PTR** (antes de cargar la grilla). | Al pulsar el botón **"Aceptar"** tras configurar cambios en la grilla (Escenario A). |
| **Causa del Bloqueo** | Existe una solicitud de modificación/adición/devolución de VR anterior aún sin validar/atender. | Existe una solicitud de ampliación de costo (exceso presupuestal) en trámite sin aprobación. |
| **Mensaje Exacto en Pantalla** | `"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA"."` | `"No se pueden aplicar los cambios debido al que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."` |
| **Título / Control del Modal** | Alerta modal con botón `"OK"`. | Modal `"Mensaje Informativo"` con botón `"OK"`. |
| **Efecto Operativo** | Bloquea la carga de la grilla de materiales y detiene la consulta. | Bloquea el registro de los cambios de la grilla sin alterar la base de datos. |
| **Bandeja que Desbloquea** | **`Bandeja Solicitud Vale Reserva`** (atención logística / TDP). | **`Bandeja de Excesos`** (aprobación del Gestor TDP). |
| **Regla de Negocio** | No se permite registrar una nueva solicitud VR sobre la misma PTR hasta atender la previa (`RN-FIJ-032`). | La solicitud de exceso debe ser atendida/aprobada previamente por el Gestor TDP para poder generar la solicitud VR. |

---

## 3. Sección Superior de Consulta y Autocompletado

La cabecera operativa del formulario se compone de **7 campos** con carga automática contextual tras seleccionar la PTR:

| N° | Campo de Cabecera | Modo de Interacción | Fuente de Datos y Regla de Autocompletado |
|:---:|:---|:---|:---|
| **1** | **`Itemplan`** | Texto editable | La EECC coloca el código identificador del ItemPlan. **No existe botón de búsqueda (`btnBuscarItemplan`)**: el sistema evalúa y busca automáticamente de forma reactiva si existen órdenes PTR/PO de materiales en estado "Aprobado" con Vale de Reserva asignado y valida que no existan solicitudes VR previas pendientes (`RN-FIJ-074`). |
| **2** | **`PTR`** | Menú desplegable | Lista exclusivamente las PTR/PO de materiales en estado `"Aprobado"` asociadas al ItemPlan. Al seleccionar una PTR sin bloqueo VR pendiente, autocompleta los campos 3 a 7 y despliega la grilla inferior de materiales. |
| **3** | **`VR`** | Solo lectura (bloqueado) | Se autocompleta con el código de **7 dígitos numéricos** del Vale de Reserva asignado a la PTR seleccionada (ej. `6013045`). |
| **4** | **`EECC`** | Solo lectura (bloqueado) | Se autocompleta con la razón social de la Empresa Colaboradora asignada al ItemPlan (ej. `DOMINION`, `LARI`). |
| **5** | **`Jefatura`** | Solo lectura (bloqueado) | Se autocompleta con la jefatura territorial del ItemPlan (ej. `AREQUIPA`, `HUANUCO`, `LIMA`). |
| **6** | **`Centro`** | Solo lectura (bloqueado) | Se autocompleta de forma fija con el centro logístico corporativo de Planta Fija: **`PR02`**. |
| **7** | **`Almacén`** | Solo lectura (bloqueado) | Se autocompleta determinísticamente cruzando la **EECC** y la **Jefatura** bajo el centro `PR02` conforme al [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md) (ej. `BD30`, `AJ25`, `BP24`). |

---

## 4. Sección Inferior: Grilla de "Materiales Para la obra"

### 4.1 Controles de Cabecera, Pie de Grilla y Depuración TO BE
* **Indicador Económico Dinámico:** Muestra en tiempo real en la parte superior de la grilla (bajo los títulos en magenta "Materiales" y "Para la obra") el costo total acumulado o delta calculado: `"total: [Importe]"` (ej. `total: 719.36`). Se recalcula automáticamente ante cada modificación de cantidad o incorporación de nuevo material.
* **Botón `"nuevo material"`:** Ubicado en el margen superior izquierdo de la grilla (texto literal en minúsculas), permite abrir el catálogo maestro ("KIT MATERIAL") para incorporar materiales no presentes inicialmente en la PTR/PO.
* **Botón Principal de Envío `"Aceptar"` (Depuración AS IS vs. TO BE):**
  * **AS IS:** La interfaz mostraba un botón `"Aceptar"` duplicado en la cabecera superior y otro al pie de la grilla.
  * **TO BE:** Se depura el botón redundante de la cabecera y se conserva únicamente el botón principal **`"Aceptar"`** ubicado al pie de la grilla, asegurando que el usuario confirme el envío solo tras revisar y configurar los movimientos de materiales.

---

### 4.2 Flujo del Botón "NUEVO MATERIAL" y Modal "KIT MATERIAL"
1. Al pulsar **`"NUEVO MATERIAL"`**, el sistema despliega la ventana modal **`"KIT MATERIAL"`** cargando el catálogo completo de materiales disponibles para la obra/estación.
2. **Estructura Tabular del Modal `"KIT MATERIAL"`:**

| Columna | Tipo de Dato / Control | Descripción |
|:---|:---|:---|
| **`NRO`** | Numérico correlativo | Índice secuencial de la fila en el catálogo. |
| **`CODIGO`** | Alfanumérico (SAP) | Código maestro SAP del material. |
| **`MATERIAL`** | Texto descriptivo | Descripción técnica normalizada del material. |
| **`SELECCIONAR`** | Casilla de verificación (`Checkbox`) | Permite marcar uno o múltiples materiales para incorporar a la solicitud. |

3. **Controles del Modal:** Botón **`"Cerrar"`** (cancela y cierra la ventana) y botón **`"Aceptar"`** (confirma la incorporación).
4. **Confirmación e Inserción en Grilla:** Al seleccionar materiales y pulsar `"Aceptar"`, el sistema despliega la alerta de confirmación **`"Se ingreso material para la solicitud"`** (con botón **`"OK"`**) e inserta los ítems seleccionados en la grilla principal con **`CANTIDAD PARA OBRA` inicializada en `0.00`**, listos para configurar su operación (ej. `Adicionar`).

---

### 4.3 Estructura de Columnas de la Grilla Principal de Materiales (8 Columnas)

| N° | Columna de Grilla | Tipo de Dato / Control | Regla de Comportamiento y Negocio |
|:---:|:---|:---|:---|
| **1** | **`NRO`** | Numérico correlativo | Número de orden secuencial del material en la tabla. |
| **2** | **`CODIGO`** | Alfanumérico (SAP) | Código identificador SAP del material. |
| **3** | **`MATERIAL`** | Texto descriptivo | Descripción técnica del material. |
| **4** | **`COSTO MATERIAL`** | Numérico Decimal | Precio unitario oficial vigente asignado al material. |
| **5** | **`CANTIDAD PARA OBRA`** | Numérico Decimal | Cantidad inicial aprobada/asignada en la PO (o `0.00` para ítems agregados vía `"NUEVO MATERIAL"`). |
| **6** | **`CANTIDAD SOBRANTE`** | Numérico Calculado | Cantidad final resultante calculada en tiempo real según el `TIPO` de movimiento y la `CANTIDAD` ingresada. |
| **7** | **`TIPO`** | Menú desplegable por fila | Selector de operación de movimiento: `Seleccionar`, `Adicionar`, `Devolucion` o `Modificar`. |
| **8** | **`CANTIDAD`** | Input numérico editable | Cantidad física digitada por la EECC para adicionar, devolver o establecer como nuevo valor. |

---

### 4.4 Reglas de Cálculo en Tiempo Real según `TIPO` de Movimiento

| Opción en `TIPO` | Acción Operativa | Fórmula de Cálculo de `CANTIDAD SOBRANTE` | Validación de Negocio |
|:---|:---|:---|:---|
| **`Seleccionar`** | Sin movimiento | `CANTIDAD SOBRANTE = CANTIDAD PARA OBRA` | La fila no genera cambio ni se incluye en el delta de la solicitud. |
| **`Adicionar`** | Incremento de material | `CANTIDAD SOBRANTE = CANTIDAD PARA OBRA + CANTIDAD` | Requiere `CANTIDAD > 0`. Impacta al alza en el `"Para la obra Total"`. |
| **`Devolucion`** | Reintegro de material a almacén | `CANTIDAD SOBRANTE = CANTIDAD PARA OBRA - CANTIDAD` | Requiere `0 < CANTIDAD <= CANTIDAD PARA OBRA` (no admite saldo negativo). |
| **`Modificar`** | Reemplazo directo de metrado | `CANTIDAD SOBRANTE = CANTIDAD` | Establece directamente el nuevo volumen final requerido del ítem. |

---

## 5. Reglas de Negocio y Escenarios al Pulsar "Aceptar" (AS IS vs. TO BE)

Al presionar el botón principal **`"Aceptar"`** al pie de la grilla, el motor transaccional evalúa en cascada las validaciones de bloqueo y presupuesto derivando el flujo hacia uno de tres escenarios excluyentes:

```
[Clic en Botón "Aceptar" al pie de la grilla]
        │
        ▼
┌─────────────────────────────────────────────────────────────┐
│ VALIDACIÓN 1: ¿Tiene Solicitud de Exceso Pendiente?         │
└─────────────────────────────────────────────────────────────┘
        │
        ├─► [SÍ] ──► ESCENARIO A: Bloqueo Independiente
        │            • Modal "Mensaje Informativo" + Botón "OK"
        │            • Requiere atención previa en Bandeja de Excesos
        │
        ▼ [NO]
┌─────────────────────────────────────────────────────────────┐
│ VALIDACIÓN 2: ¿Nuevo Total supera Monto Cotizado Inicial?   │
└─────────────────────────────────────────────────────────────┘
        │
        ├─► [SÍ] ──► ESCENARIO B: Flujo con Exceso Presupuestal
        │            • Modal "No se puede procesar la Solicitud!"
        │            • Desglose financiero + Evidencia Excel (<=40MB)
        │              + Comentario obligatorio
        │            • Botón "Si, generar Solicitud" / "Cancel"
        │            • TO BE: Modal unificado (Éxito + Código) + Reset
        │
        ▼ [NO]
┌─────────────────────────────────────────────────────────────┐
│ ESCENARIO C: Flujo Estándar sin Exceso                      │
│ • Modal "¿ESTAS SEGURO DE REALIZAR ESTA ACCION?"            │
│ • Botón "Aceptar" / "Cancelar"                              │
│ • TO BE: Modal unificado (Éxito + Código) + Reset automático│
└─────────────────────────────────────────────────────────────┘
```

### 5.1 Escenario A: Bloqueo Independiente por Solicitud de Exceso Pendiente
* **Condición de Disparo:** La PTR/PO consultada ya posee una solicitud de ampliación de costo (exceso presupuestal) en estado pendiente de aprobación por el Gestor TDP. Este control es independiente del bloqueo de entrada de la `"Bandeja Solicitud Vale Reserva"`.
* **Comportamiento del Sistema:** Bloquea el procesamiento de cambios y despliega el modal **`"Mensaje Informativo"`**:
  * **Texto Exacto:** `"No se pueden aplicar los cambios debido al que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."`
  * **Control:** Botón **`"OK"`** (cierra la alerta sin persistir cambios).
* **Regla de Negocio:** La solicitud de exceso pendiente debe ser previamente atendida/aprobada por el Gestor TDP en la bandeja de excesos para habilitar nuevamente la emisión de la solicitud VR.

---

### 5.2 Escenario B: Flujo con Exceso Presupuestal (Supera el Monto Cotizado Inicial)
* **Condición de Disparo:** Las adiciones o modificaciones configuradas provocan que el nuevo monto total de materiales supere el monto cotizado inicial aprobado para la obra.
* **Despliegue de Modal de Exceso (`"No se puede procesar la Solicitud!"`):** Presenta obligatoriamente el desglose económico completo:
  * `"No se puede registrar la PO de Material debido a que excede en [Monto Exceso] el Monto Cotizado Material: S/. [Monto Inicial]"`
  * `"Monto Consumido: S/. [Monto Consumido]"`
  * `"Nueva Solicitud: S/. [Nuevo Total]"`
  * `"¿Desea Generar una Solicitud de Ampliacion de Costo de Obra por: S/. [Monto Exceso]?"`
* **Campos Obligatorios del Modal de Exceso:**
  1. **`SUBIR EVIDENCIA EN EXCEL` (`Cargar archivo`):** Adjuntar obligatoriamente el archivo de sustento de partidas y materiales. **Tamaño máximo permitido por archivo: `40 MB`** (persistido en Amazon S3 en la arquitectura target).
  2. **`Ingresar Comentario...`:** Campo de texto obligatorio con la justificación técnica del exceso presupuestal.
* **Controles del Modal:** Botón de confirmación **`"Si, generar Solicitud"`** y botón de cancelación **`"Cancel"`**.
* **Evolución AS IS vs. TO BE al Confirmar:**
  * **Comportamiento AS IS:** Mostraba la alerta genérica `"Se realizó la Operación! Asegurese de validar la informacion"` (botón `"OK"`), pero **no limpiaba ni recargaba la pantalla**, dejando los datos cargados en el formulario y propiciando reenvíos accidentales.
  * **Comportamiento Objetivo (TO BE):** Al confirmar la generación de la solicitud de exceso, el sistema emite el **modal unificado de cierre** con el mensaje estandarizado de confirmación exitosa y el **código de solicitud generado**; al pulsar aceptar, **recarga y limpia automáticamente el formulario completo** retornando a la vista inicial vacía.

---

### 5.3 Escenario C: Flujo Estándar sin Exceso (Dentro del Presupuesto Cotizado)
* **Condición de Disparo:** Los movimientos de materiales (ej. devoluciones o modificaciones que no sobrepasan el monto cotizado inicial) cumplen el límite presupuestal vigente.
* **Despliegue de Modal de Confirmación:**
  * **Título:** `"¿ESTAS SEGURO DE REALIZAR ESTA ACCION?"`
  * **Subtítulo:** `"Al aceptar, se registrará el formulario."`
  * **Controles:** Botón **`"Cancelar"`** (aborta el envío y mantiene los datos en pantalla) y botón **`"Aceptar"`** (ejecuta la persistencia).
* **Evolución AS IS vs. TO BE al Confirmar:**
  * **Comportamiento AS IS:** Desplegaba un modal básico únicamente con el texto `"codigo [NRO_SOLICITUD]"` (ej. `202600007`) y botón `"Cerrar"`, carente de mensaje formal de éxito y sin limpieza garantizada en todos los escenarios.
  * **Comportamiento Objetivo (TO BE):** Aplica la directiva de estandarización unificada detallada en la Sección 5.4.

---

### 5.4 Directiva Transversal TO BE: Estandarización de Mensajes y Reseteo Automático
Con el fin de eliminar inconsistencias visuales y errores operativos de doble envío presentes en el legado, todos los cierres exitosos del módulo (tanto Escenario B con exceso como Escenario C estándar) deben cumplir obligatoriamente tres criterios en el modelo objetivo (TO BE):
1. **Mensaje Estandarizado de Confirmación:** Presentar una confirmación explícita e inequívoca de éxito (ej. `"Operación Exitosa: Se registró la solicitud correctamente."`).
2. **Código Único de Solicitud en el Mismo Modal:** Presentar en el mismo diálogo el código correlativo generado para seguimiento (ej. `"Código de Solicitud: [NRO_SOLICITUD]"`).
3. **Reseteo y Limpieza Automática:** Al cerrar o pulsar `"OK"` / `"Aceptar"` en el modal de cierre, el frontend debe **limpiar y vaciar automáticamente** todos los campos de cabecera (`Itemplan`, `PTR`, `VR`, `EECC`, `Jefatura`, `Centro`, `Almacén`), reiniciar el indicador `"Para la obra Total"` y ocultar/vaciar la grilla de materiales, dejando la pantalla lista para una nueva consulta.

---

## 6. Diagramas de Proceso (Mermaid Nativo)

### 6.1 Diagrama de Navegación y Flujo Operativo (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph G1 ["1. Consulta de ItemPlan, Condición de Entrada y Bloqueo VR"]
        A(["🟢 Inicio: EECC accede a /getSolicitudVR"]) --> rbac{"¿Cuenta con Permiso DB 125?"}
        rbac -- "No" --> blk_auth["🔴 Bloqueo RBAC: Redirección a Login"]
        rbac -- "Sí" --> input_ip["⌨️ Ingresar código de ItemPlan y presionar Enter"]
        input_ip --> chk_vr_pend{"¿Tiene Solicitud VR previa pendiente de validación?"}
        chk_vr_pend -- "Sí" --> blk_vr["⚠️ Alerta: TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN BANDEJA SOLICITUD VALE RESERVA"]
        blk_vr --> input_ip
        chk_vr_pend -- "No" --> load_ptr{"¿Existen PTRs en estado Aprobado con VR de 7 dígitos?"}
        load_ptr -- "No" --> empty_ptr["🚫 Desplegable PTR vacío (No operable)"]
        empty_ptr --> input_ip
        load_ptr -- "Sí" --> sel_ptr["📋 Seleccionar PTR y autocompletar VR, EECC, Jefatura, PR02 y Almacén"]
    end

    subgraph G2 ["2. Gestión de Grilla de Materiales y Kit Material"]
        sel_ptr --> show_grid["📊 Desplegar grilla Materiales Para la obra y Total dinámico"]
        show_grid --> opt_new{"¿Requiere incorporar material nuevo?"}
        opt_new -- "Sí" --> open_kit["📦 Abrir modal KIT MATERIAL y seleccionar ítems"]
        open_kit --> add_kit["✅ Alerta: Se ingreso material para la solicitud (Cant. Obra = 0.00)"]
        add_kit --> edit_rows["✏️ Configurar TIPO (Adicionar/Devolver/Modificar) y CANTIDAD"]
        opt_new -- "No" --> edit_rows
        edit_rows --> calc_live["🧮 Recalcular CANTIDAD SOBRANTE y Para la obra Total en tiempo real"]
        calc_live --> click_accept["⚡ Clic en botón Aceptar al pie de la grilla"]
    end

    subgraph G3 ["3. Validación de Exceso y Ramificación de Escenarios"]
        click_accept --> chk_exc_pend{"¿Tiene Solicitud de Exceso Pendiente?"}
        chk_exc_pend -- "Sí (Escenario A)" --> blk_exc["🚫 Modal Mensaje Informativo: Cuenta con Solicitud de Exceso Pendiente"]
        blk_exc --> show_grid
        chk_exc_pend -- "No" --> chk_budget{"¿Nuevo Total supera el Monto Cotizado Inicial?"}

        chk_budget -- "Sí (Escenario B)" --> modal_exc["⚠️ Modal: No se puede procesar la Solicitud! (Desglose financiero)"]
        modal_exc --> fill_exc["📎 Adjuntar Evidencia Excel (Máx 40 MB) y Comentario obligatorio"]
        fill_exc --> conf_exc{"¿Confirmar Si, generar Solicitud?"}
        conf_exc -- "Cancel" --> show_grid
        conf_exc -- "Si, generar Solicitud" --> save_exc["💾 Persistir Solicitud de Exceso y Evidencia S3"]

        chk_budget -- "No (Escenario C)" --> modal_std["❓ Modal: ¿ESTAS SEGURO DE REALIZAR ESTA ACCION?"]
        modal_std -- "Cancelar" --> show_grid
        modal_std -- "Aceptar" --> save_std["💾 Persistir Solicitud VR en solicitud_vale_reserva"]
    end

    subgraph G4 ["4. Cierre Estandarizado y Reseteo Automático TO BE"]
        save_exc --> modal_done["✨ Modal Unificado TO BE: Operación Exitosa + Código de Solicitud generado"]
        save_std --> modal_done
        modal_done --> reset_ui["🔄 Al cerrar: Limpiar y vaciar automáticamente cabecera y grilla"]
        reset_ui --> end_ok(["🔴 Fin del Flujo: Consola lista para nueva consulta"])
        blk_auth --> end_ok
    end
```

---

### 6.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Consola Web (/getSolicitudVR - Angular 18)
    participant GW as API Gateway / Auth (Spring Boot 3)
    participant Svc as Servicio Solicitud VR
    participant Cat as Catálogo Almacenes SSOT
    participant DB as Repositorio BD (Aurora PostgreSQL)
    participant S3 as Almacenamiento Evidencias (Amazon S3)

    EECC->>UI: 1. Ingresa código de ItemPlan y presiona Enter
    UI->>GW: 2. GET /api/v1/fija/gestion-vr/itemplans/{itemplan}/ptrs-aprobadas
    GW->>GW: 3. Validar Permiso DB 125 y Scope fija:vr:request:create
    GW->>Svc: 4. Consultar PTRs y validar bloqueo de solicitud VR pendiente
    Svc->>DB: 5. Verificar solicitudes VR pendientes (flg_estado IS NULL)
    alt Existe Solicitud VR Pendiente
        DB-->>Svc: Conteo > 0
        Svc-->>UI: HTTP 409 Conflict (MSG-FIJ-641)
        UI-->>EECC: Alerta: TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN BANDEJA SOLICITUD VALE RESERVA
    else Sin Solicitud VR Pendiente
        Svc->>DB: 6. Consultar PTRs en estado Aprobado (estado_po = 3) con VR de 7 dígitos
        DB-->>Svc: 7. Retorna lista de PTRs elegibles
        Svc-->>UI: 8. Poblar desplegable PTR
        EECC->>UI: 9. Selecciona PTR del menú desplegable
        UI->>GW: 10. GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales
        GW->>Svc: 11. Obtener cabecera logística y grilla de materiales
        Svc->>Cat: 12. Resolver Almacén por cruce EECC x Jefatura bajo Centro PR02
        Cat-->>Svc: 13. Retorna Centro PR02 y código de Almacén (ej. BD30)
        Svc->>DB: 14. Consultar materiales aprobados y monto cotizado inicial
        DB-->>Svc: 15. Retorna detalle de materiales
        Svc-->>UI: 16. Autocompletar VR, EECC, Jefatura, PR02, Almacén y renderizar grilla
    end

    opt Incorporar Nuevo Material
        EECC->>UI: 17. Clic en botón NUEVO MATERIAL
        UI->>Svc: 18. GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}
        Svc-->>UI: 19. Desplegar modal KIT MATERIAL
        EECC->>UI: 20. Marca checkboxes y pulsa Aceptar
        UI-->>EECC: 21. Mensaje "Se ingreso material para la solicitud" e inserta filas con Cant. Obra = 0.00
    end

    EECC->>UI: 22. Configura TIPO (Adicionar/Devolver/Modificar) y CANTIDAD
    UI->>UI: 23. Recalcula CANTIDAD SOBRANTE y Para la obra Total en tiempo real
    EECC->>UI: 24. Clic en botón Aceptar al pie de la grilla
    UI->>GW: 25. POST /api/v1/fija/gestion-vr/solicitudes/validar
    GW->>Svc: 26. Evaluar bloqueo por exceso pendiente y tope presupuestal
    Svc->>DB: 27. Verificar existencia de solicitud de exceso pendiente

    alt Escenario A: Existe Solicitud de Exceso Pendiente
        DB-->>Svc: Exceso pendiente detectado
        Svc-->>UI: HTTP 409 Conflict (MSG-FIJ-647)
        UI-->>EECC: Modal Mensaje Informativo: Cuenta con Solicitud de Exceso Pendiente de Aprobacion
    else Escenario B: Excede Monto Cotizado Inicial
        Svc-->>UI: HTTP 200 { requiereExceso: true, desgloseFinanciero }
        UI-->>EECC: Modal "No se puede procesar la Solicitud!" con desglose
        EECC->>UI: 28. Adjunta Evidencia Excel (Máx 40 MB), ingresa Comentario y pulsa "Si, generar Solicitud"
        UI->>GW: 29. POST /api/v1/fija/gestion-vr/solicitudes-exceso (multipart/form-data)
        GW->>Svc: 30. Subir archivo a S3 y registrar solicitud de exceso
        Svc->>S3: 31. PUT objeto evidencia Excel
        Svc->>DB: 32. INSERT solicitud de exceso y generar código correlativo
        Svc-->>UI: 33. HTTP 201 Created { mensajeEstandar, codigoSolicitud }
        UI-->>EECC: 34. Modal Unificado TO BE (Éxito + Código) y limpieza total del formulario al cerrar
    else Escenario C: Dentro del Presupuesto Cotizado
        Svc-->>UI: HTTP 200 { requiereExceso: false }
        UI-->>EECC: Modal "¿ESTAS SEGURO DE REALIZAR ESTA ACCION?"
        EECC->>UI: 35. Pulsa botón Aceptar
        UI->>GW: 36. POST /api/v1/fija/gestion-vr/solicitudes
        GW->>Svc: 37. Generar correlativo y persistir batch en solicitud_vale_reserva
        Svc->>DB: 38. INSERT BATCH solicitud_vale_reserva
        Svc-->>UI: 39. HTTP 201 Created { mensajeEstandar, codigoSolicitud }
        UI-->>EECC: 40. Modal Unificado TO BE (Éxito + Código) y limpieza total del formulario al cerrar
    end
```

---

### 6.3 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de las capacidades operativas y compuertas lógicas definidas en el presente flujo (`FL-FIJ-RT-GETSOLICITUDVR`), se formalizan tres historias de usuario nucleares atómicas bajo estándar INVEST:

| ID Historia | Capacidad Funcional Nuclear | Tipo de Flujo | Complejidad | Actor Principal | Reglas Asociadas |
|---|---|---|:---:|---|---|
| **`HU-FIJ-219`** | Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo | Frontend / Operativo | Media | Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-074`, `RN-FIJ-075` |
| **`HU-FIJ-220`** | Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación | Frontend / Operativo | Media | Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-058`, `RN-FIJ-VR-CALC` |
| **`HU-FIJ-221`** | Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE | Frontend / Transaccional | Alta | Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-076`, `RN-FIJ-077` |

---

## 7. Reglas de Negocio Vinculadas y Catálogo Oficial de Mensajes (SSOT)

### 7.1 Reglas de Negocio Aplicables
* **`RN-GLO-001` (Inmutabilidad de Identificadores):** Los códigos de ItemPlan, PTR/PO y Vale de Reserva son inmutables durante la emisión de solicitudes de modificación, adición o devolución.
* **`RN-GLO-002` (Autorización RBAC y Segregación SoD):** El acceso exige Permiso DB `125` (`getSolicitudVR`). La EECC emite la solicitud pero nunca puede aprobarla en las bandejas downstream.
* **`RN-FIJ-077` (Generación de Solicitud de Exceso con Sustento Excel de 40 MB y Justificación):** Toda adición o modificación que supere el monto cotizado inicial de materiales exige obligatoriamente generar una Solicitud de Ampliación de Costo (Exceso) respaldada con evidencia Excel (máx. 40 MB) y comentario técnico.
* **`RN-FIJ-023` (Precondición de Vale de Reserva de 7 Dígitos):** Solo son elegibles PTRs en estado `"Aprobado"` que ya cuenten con un código VR válido de 7 dígitos numéricos.
* **`RN-FIJ-074` (No Concurrencia de Solicitudes VR Pendientes):** Bloquea nuevas solicitudes VR sobre una PTR mientras exista una solicitud previa sin validar en `"Bandeja Solicitud Vale Reserva"`.
* **`RN-FIJ-076` (Bloqueo Transaccional por Solicitud de Exceso Pendiente):** Bloquea el registro de cambios de materiales mientras exista una solicitud de exceso pendiente de aprobación por el Gestor TDP.
* **`RN-FIJ-035` (Código Correlativo Único y Cierre Estandarizado TO BE):** Todo registro exitoso genera un código correlativo único presentado en un modal unificado junto al mensaje estándar de éxito, disparando el reseteo automático del formulario al cerrar.
* **`RN-FIJ-075` (Resolución Determinística de Centro y Almacén):** Centro logístico fijo `PR02` y almacén resuelto automáticamente por cruce Jefatura x EECC desde el [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md).

---

### 7.2 Catálogo Oficial de Mensajes de Interfaz (SSOT Desduplicada)

| Código Mensaje | Tipo | Texto AS IS (Heredado de Asset) | Texto Oficial TO BE (Redacción y Ortografía RAE) | Condición de Disparo |
|:---:|:---:|:---|:---|:---|
| **`MSG-FIJ-641`** | Bloqueo | `"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA"."` | `"Tiene una solicitud pendiente de validación en la Bandeja Solicitud Vale Reserva."` | Al consultar un ItemPlan/PTR con una solicitud VR previa sin validar. |
| **`MSG-FIJ-646`** | Éxito | `"Se ingreso material para la solicitud"` | `"Se ingresó el material para la solicitud."` | Al confirmar la adición de nuevos materiales desde el modal `"KIT MATERIAL"`. |
| **`MSG-FIJ-647`** | Bloqueo | `"No se pueden aplicar los cambios, debido ah que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."` | `"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."` | Escenario A: Al pulsar `"Aceptar"` existiendo una solicitud de exceso pendiente de aprobación (saneada errata *"ah"*). |
| **`MSG-FIJ-648`** | Advertencia | `"No se pudo procesar la Solicitud / No se puede registrar la po de Material debido ah que excedeen S/.[Monto]"` | `"No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Inicial]. ¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"` | Escenario B: Al pulsar `"Aceptar"` cuando el nuevo total supera el presupuesto cotizado inicial. |
| **`MSG-FIJ-649`** | Confirmación | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se registrará el formulario"` | `"¿Está seguro de realizar esta acción? Al aceptar, se registrará el formulario."` | Escenario C: Confirmación previa al guardado estándar sin exceso presupuestal. |
| **`MSG-FIJ-650`** | Éxito | N/A (Evolución de confirmación múltiple) | `"Operación Exitosa: Se registró la solicitud correctamente. Código de Solicitud: [NRO_SOLICITUD]"` | Cierre unificado TO BE para Escenarios B y C, seguido de limpieza automática del formulario. |

---

## 8. Criterios de Aceptación para Historias de Usuario (INVEST - Formato Gherkin)

### Escenario 1: Consulta de PTR Aprobada con VR de 7 Dígitos y Autocompletado Logístico
```gherkin
@consulta @autocompletado @condicion_entrada
Escenario: Carga exitosa de PTR aprobada con VR y resolución determinística de almacén
  Dado que un usuario de la Empresa Colaboradora (EECC) accede a "/getSolicitudVR" con Permiso DB 125
  Cuando coloca un código de ItemPlan sin solicitudes VR pendientes (sin requerir botón de búsqueda)
  Entonces el menú desplegable "PTR" lista únicamente las PTR/PO de materiales en estado "Aprobado" con VR de 7 dígitos asignado
  Cuando selecciona una PTR válida del desplegable
  Entonces el sistema autocompleta los campos de solo lectura "VR" (7 dígitos), "EECC", "Jefatura", "Centro" ("PR02") y "Almacén" según el Catálogo Maestro
  Y despliega la grilla inferior "Materiales Para la obra" junto con el indicador dinámico "Para la obra Total".
```

### Escenario 2: Bloqueo en Consulta por Solicitud VR Previa Pendiente
```gherkin
@bloqueo @solicitud_vr_pendiente
Escenario: Impedimento de carga al existir una solicitud VR pendiente en Bandeja Solicitud Vale Reserva
  Dado que un ItemPlan/PTR posee una solicitud VR previa sin validar en "Bandeja Solicitud Vale Reserva"
  Cuando la EECC ingresa el ItemPlan y presiona Enter o selecciona la PTR
  Entonces el sistema bloquea la carga de la grilla de materiales
  Y despliega la alerta modal exacta: 'TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA".' con botón "OK".
```

### Escenario 3: Incorporación de Kit Material y Cálculo Dinámico de Operaciones
```gherkin
@grilla @kit_material @calculos
Escenario: Adición de nuevo material y cálculo en tiempo real de Cantidad Sobrante
  Dado que la EECC visualiza la grilla "Materiales Para la obra"
  Cuando pulsa "NUEVO MATERIAL", selecciona un ítem en el modal "KIT MATERIAL" y pulsa "Aceptar"
  Entonces se muestra el mensaje "Se ingreso material para la solicitud" y el ítem se agrega con CANTIDAD PARA OBRA igual a 0.00
  Cuando selecciona en la columna TIPO las operaciones "Adicionar", "Devolver" o "Modificar" e ingresa una CANTIDAD válida
  Entonces la columna CANTIDAD SOBRANTE y el indicador superior "Para la obra Total" se recalculan en tiempo real conforme a las fórmulas oficiales.
```

### Escenario 4: Bloqueo Independiente por Solicitud de Exceso Pendiente (Escenario A)
```gherkin
@bloqueo @exceso_pendiente @escenario_a
Escenario: Bloqueo al confirmar cambios cuando existe una solicitud de exceso en trámite
  Dado que la PTR consultada no tiene solicitud VR pendiente pero sí registra una Solicitud de Exceso Pendiente de Aprobación
  Cuando la EECC configura ajustes en la grilla y presiona el botón "Aceptar" al pie de la tabla
  Entonces el sistema impide el registro y despliega el modal "Mensaje Informativo"
  Y presenta el mensaje exacto: "No se pueden aplicar los cambios debido al que cuenta con una Solicitud de Exceso Pendiente de Aprobacion." con botón "OK".
```

### Escenario 5: Flujo con Exceso Presupuestal, Evidencia Obligatoria y Reseteo TO BE (Escenario B)
```gherkin
@exceso_presupuestal @evidencia_40mb @escenario_b @tobe
Escenario: Generación de solicitud de ampliación de costo con sustento Excel y limpieza automática
  Dado que las adiciones de materiales superan el monto cotizado inicial de la obra y no existen excesos pendientes
  Cuando la EECC presiona el botón "Aceptar" al pie de la grilla
  Entonces se despliega el modal "No se puede procesar la Solicitud!" con el desglose financiero exacto (Exceso, Monto Cotizado, Monto Consumido y Nueva Solicitud)
  Cuando la EECC adjunta la evidencia obligatoria en Excel (<= 40 MB), ingresa el comentario técnico obligatorio y pulsa "Si, generar Solicitud"
  Entonces el sistema registra la solicitud de exceso
  Y despliega el modal unificado TO BE mostrando el mensaje estándar de éxito y el código de solicitud generado
  Y al cerrar el modal limpia y vacía automáticamente todos los campos y la grilla retornando a la vista inicial.
```

### Escenario 6: Flujo Estándar sin Exceso con Modal Unificado y Reseteo TO BE (Escenario C)
```gherkin
@estandar @devolucion @escenario_c @tobe
Escenario: Registro de solicitud dentro del presupuesto con confirmación unificada y limpieza automática
  Dado que la EECC registra una devolución o modificación que no excede el monto cotizado inicial
  Cuando presiona el botón "Aceptar" al pie de la grilla
  Entonces se despliega el modal "¿ESTAS SEGURO DE REALIZAR ESTA ACCION?" con subtítulo "Al aceptar, se registrará el formulario."
  Cuando pulsa "Aceptar"
  Entonces el sistema persiste la solicitud VR y genera el código correlativo único
  Y despliega el modal unificado TO BE con el mensaje estándar de confirmación exitosa y el código de solicitud generado en la misma ventana
  Y al cerrar dicho modal refresca y vacía automáticamente toda la pantalla para una nueva consulta.
```

---

## 9. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|:---:|:---:|:---:|---|
| **1.0.0** | 2026-11-05 | Equipo de Arquitectura | Borrador inicial del flujo heredado sobre ruta `/getSolicitudVR`. |
| **2.0.0** | 2026-11-17 | Equipo de Arquitectura & Antigravity | Reestructuración integral y normalización a estándar oficial TO BE: (1) Delimitación del rol responsable Empresa Colaboradora (EECC) y matriz RBAC DB 125 con segregación SoD; (2) Formalización de condición de entrada obligatoria (PTR en estado Aprobado con VR de 7 dígitos); (3) Diferenciación explícita entre bloqueo por solicitud VR pendiente en Bandeja Solicitud Vale Reserva y bloqueo independiente por solicitud de exceso pendiente; (4) Especificación de los 7 campos de cabecera con autocompletado de Centro PR02 y Almacén desde el Catálogo Maestro; (5) Detalle de grilla de 8 columnas, modal KIT MATERIAL, fórmulas de Adicionar/Devolver/Modificar y depuración del botón Aceptar redundante en cabecera; (6) Especificación completa de Escenarios A, B (exceso con evidencia Excel máx. 40 MB y comentario obligatorio) y C; (7) Estandarización unificada de mensajes de éxito con código de solicitud generado y reseteo automático del formulario en el TO BE. |
