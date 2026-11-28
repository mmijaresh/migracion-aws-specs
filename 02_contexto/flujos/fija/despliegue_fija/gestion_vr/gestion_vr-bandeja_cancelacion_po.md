---
flow_id: "FL-FIJ-RT-CANCELPO"
name: "Flujo Oficial de Proceso: Bandeja Cancelación PO (cancelPO)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.1.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-293"
    - "HU-FIJ-294"
  antecessor_stories:
    - "HU-FIJ-028"
  successor_stories: []
legacy_trace:
  route: "cancelPO"
  permission_db_id: 149
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_bandeja_cancelacion_po.php"
  view: "views/vf_liquidacion/v_bandeja_cancelacion_po.php"
  comment: "Bandeja de auditoría y aprobación de cancelación definitiva de PO de materiales en estado Pre-cancelado"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-053"
  - "RN-FIJ-054"
  - "RN-FIJ-055"
  - "RN-FIJ-080"
  - "RN-FIJ-081"
  - "RN-FIJ-VR-010"
  - "RN-FIJ-VR-011"
  - "RN-FIJ-VR-012"
  - "RN-FIJ-VR-013"
  - "RN-FIJ-VR-014"
---

# Flujo Oficial de Proceso: Bandeja Cancelación PO (`cancelPO`)

> **Identificador del Flujo:** `FL-FIJ-RT-CANCELPO`  
> **Propósito Operativo:** Administrar la supervisión, auditoría de motivos/observaciones y aprobación de la cancelación definitiva de Peticiones de Trabajo / Órdenes de Pedido (PO) de materiales que fueron colocadas en estado `Pre-cancelado` desde el Detalle del ItemPlan, garantizando la liberación presupuestal de los materiales, la inmutabilidad de la bitácora (`LOG PO`) y la trazabilidad del gestor autorizador.  
> **Ruta Canónica de Entrada:** `cancelPO` (Permiso DB: `149` - Bandeja Cancelación PO, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  

---

## 1. Identificación, Gobernanza RACI y Alcance del Módulo

### 1.1 Ficha Técnica de Navegación y Permisos

| Parámetro | Valor Técnico / Operativo | Descripción y Especificación |
|---|---|---|
| **Ruta Canónica** | `cancelPO` | Punto de entrada en la estructura de navegación del sistema PlanObra / HubLean. |
| **Identificador Permiso DB** | `149` | Permiso requerido en matriz de perfiles RBAC (`hasPermiso == 149`). |
| **Permiso Agrupador Padre** | `229` | Módulo contenedor de alto nivel: *"Gestión VR"*. |
| **Controlador Legacy** | `C_bandeja_cancelacion_po.php` | Controlador PHP encargado de la consulta y persistencia de cancelación. |
| **Vista Legacy** | `v_bandeja_cancelacion_po.php` | Interfaz gráfica de filtrado, grilla de 15 columnas y modales de confirmación. |
| **Arquitectura TO BE** | Angular 18+ / Spring Boot 3 | Microservicio de gestión de órdenes y persistencia en Amazon Aurora PostgreSQL. |

### 1.2 Actor / Responsable Exclusivo del Módulo

- **Rol Responsable Único: Gestor de Integratel (TDP):**
  * Es el **único operador humano facultado** para ingresar a la bandeja, revisar el motivo y la observación registrados durante la pre-cancelación de la orden, y validar su anulación formal.
- **Exclusión Estricta de la Empresa Colaboradora (EECC):**
  * La Empresa Colaboradora (EECC) no tiene acceso ni opera esta bandeja. Las contratas solo pueden solicitar la anulación desde el flujo de gestión de obra si tienen habilitada dicha función, pero la auditoría y decisión de cancelación definitiva recae de manera exclusiva en el Gestor TDP para salvaguardar el presupuesto de materiales.

### 1.3 Matriz Oficial de Perfiles Activos con Acceso a `cancelPO` (Permiso DB 149 - SSOT)

Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 149` (`Bandeja Cancelación PO` / ruta `cancelPO`) se encuentra habilitado para los siguientes **perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol RACI | Alcance Operativo en `cancelPO` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | **R / A (Gestor Territorial)** | Gestor territorial PEX. Auditoría de motivo/observación y aprobación formal de cancelación de POs de materiales bajo su jurisdicción. | `fija:po:cancel:read`, `fija:po:cancel:approve` |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | **R / A (Certificador PEX)** | Certificador técnico de obra. Verificación de no ejecución ni consumo de partidas y aprobación de cancelación definitiva. | `fija:po:cancel:read`, `fija:po:cancel:approve` |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | **R / A (Operaciones HFC)** | Gestión de operaciones y mantenimiento HFC/FTTH. Auditoría de solicitudes de baja técnica de POs de materiales en planta externa. | `fija:po:cancel:read`, `fija:po:cancel:approve` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | **A / R (Soporte Despliegue)** | Soporte transversal de despliegue. Auditoría de cancelaciones en órdenes complejas, resolución de contingencias y aprobación de la anulación. | `fija:po:cancel:read`, `fija:po:cancel:approve`, `fija:support:manage` |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | **S (Super-Usuario Operativo)** | Soporte TI nivel 2. Control técnico de consistencia de estados, verificación de desvinculación presupuestal y auditoría de bitácora `LOG PO`. | `fija:admin:soporte`, `fija:po:cancel:read`, `fija:po:cancel:approve` |
| `4` | **`ADMINISTRADOR`** | Administración y Seguridad | **C (Gobierno Global)** | Control de gobernanza, auditoría global y parametrización de catálogos maestros en base de datos. | `fija:admin:global`, `fija:system:audit` |

> [!NOTE]
> **Exclusión Total de Contratas (SoD):** Ningún perfil perteneciente a la Empresa Colaboradora (ej. `127` `TERRITORIO_INGENIERIA_CONTRATAS`) cuenta con asignación sobre el Permiso DB 149. La cancelación definitiva de POs de materiales constituye una facultad exclusiva de los gestores de Telefónica (TDP).

### 1.4 Matriz RACI

| Actividad Operativa / Fase | Gestor TDP (Integratel) | Empresa Colaboradora (EECC) | Core Engine (Backend) | Auditoría / Base de Datos |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de anulación desde Detalle ItemPlan** | C | **R** / **A** | **R** | C |
| **2. Encolamiento automático en estado `Pre-cancelado`** | I | I | **R** / **A** | **R** |
| **3. Filtrado y exploración de POs pre-canceladas** | **R** / **A** | I (Sin Acceso) | **R** | C |
| **4. Auditoría de Motivo, Observación y Valor Material** | **R** / **A** | I | **R** | I |
| **5. Aprobación transaccional de cancelación definitiva** | **R** / **A** | I | **R** | C |
| **6. Asiento inmutable en bitácora `LOG PO` del ItemPlan** | I | I | **R** / **A** | **R** |
| **7. Liberación del compromiso presupuestal y reservas** | I | I | **R** / **A** | **R** |

*Leyenda: R: Responsable de la ejecución | A: Aprobador final | C: Consultado | I: Informado*

---

## 2. Objetivo y Reglas de Entrada (Condición de Visibilidad)

### 2.1 Propósito Operacional

Proveer una consola de control centralizada donde el Gestor de Integratel pueda examinar detalladamente la justificación técnica de las órdenes de materiales que se solicitaron anular, verificando el motivo, los comentarios de soporte y el impacto económico para aprobar su cancelación definitiva en la plataforma.

### 2.2 Origen y Regla de Visibilidad (Disparador desde Detalle de Obra)

1. **Disparador en Detalle del ItemPlan:**
   - La pre-cancelación no se origina en esta bandeja, sino en la consola del **"Detalle del ItemPlan"** (o módulo de gestión de órdenes de obra).
   - Cuando un usuario acciona el comando de cancelación sobre una **PO de Materiales**, el sistema exige de forma mandatoria:
     * Un **Motivo** formal seleccionado desde el catálogo maestro (ej. `SIN NECESIDAD DE MATERIAL`, `CANCELADO`, `Por Solicitud de Telefónica`).
     * Una **Observación / Comentario** detallado que sustente técnicamente la decisión (ej. `no se requiere material`, `A SOLICITUD DE COBRA`).
2. **Encolamiento Diferenciado de PO de Materiales (`RN-FIJ-VR-010`):**
   - A diferencia de las órdenes de Mano de Obra (MO) u otras tipologías operativas que pueden anularse de forma directa según su regla de flujo, **toda PO de materiales solicitada para anulación no transiciona directamente al estado "CANCELADO"**.
   - El sistema conmuta automáticamente la PO al estado operativo intermedio **`Pre-cancelado`** y la encola de inmediato en la *"Bandeja Cancelación PO"* para auditoría humana del Gestor TDP.
3. **Criterios de Pertenencia y Visibilidad en la Bandeja:**
   - Para que una orden aparezca visible en esta bandeja debe cumplir copulativamente:
     * Pertenecer a una orden de materiales (`TIPO = 'MAT'`).
     * Encontrarse en estado operativo `Pre-cancelado`.
     * Contar con motivo, observación y usuario de pre-cancelación registrados.

---

## 3. Filtros Superiores de Búsqueda

La consola cuenta con un panel superior de filtrado estructurado:

| Campo de Filtro | Tipo de Componente | Catálogo / Opciones Asociadas | Comportamiento y Valor por Defecto |
|---|---|---|---|
| **SUB PROYECTO** | Menú desplegable con buscador predictivo | Catálogo maestro de subproyectos de Planta Fija. | Vacío (Muestra todos los subproyectos). Permite teclear para auto-completar. |
| **EECC** | Menú desplegable con buscador predictivo | Catálogo de Empresas Colaboradoras activas (ANDRADE RGC, AP WIRELESS, ATC, CAMPERU, COBRA, DOMINION, EZENTIS, LARI, LITEYCA, etc.). | Vacío (Muestra todas las contratas). |
| **FASE** | Menú desplegable de selección simple | Catálogo de fases anuales de inversión (2023, 2024, 2025, 2026, etc.). | **Preselecciona por defecto la fase actual (ej. `2026`).** |
| **ZONAL** | Menú desplegable con buscador predictivo | Catálogo territorial de zonales de planta fija (Lima, Zonal Norte, Zonal Sur, Zonal Centro, etc.). | Vacío (Muestra todas las zonales). |
| **Botón "Buscar"** | Botón de acción principal | Ejecuta petición asíncrona hacia el backend. | Aplica los filtros seleccionados y recarga los registros en la grilla principal. |

---

## 4. Estructura de la Grilla Principal (`cancelPO`)

### 4.1 Controles de Navegación, Paginación y Utilidades

- **Buscador Rápido Dinámico:** Campo de texto *"Buscar registros..."* que filtra en tiempo real sobre cualquier término visible en la tabla (ItemPlan, PO, Motivo, EECC, etc.).
- **Selector de Paginación Configurable:** Desplegable con opciones de visualización:
  * `15 Registros` (Configuración por defecto).
  * `30 Registros`.
  * `45 Registros`.
  * `Todo` (Renderizado completo de la consulta).
- **Botones Utilitarios de Cabecera:**
  * **Imprimir:** Genera la vista optimizada de impresión para auditorías físicas.
  * **Pantalla Completa (Full Screen):** Maximiza el área de visualización de la grilla en el monitor.
  * **Excel (`.xlsx`):** Descarga el archivo de hoja de cálculo con la totalidad de registros coincidentes.
  * **CSV (`.csv`):** Exporta los datos en formato delimitado por comas para conciliaciones analíticas.

### 4.2 Catálogo de Columnas de la Tabla Principal (13 Columnas TO-BE / 15 Columnas AS-IS)

> [!NOTE]
> **Depuración de Columnas Redundantes TO-BE (`RN-FIJ-080`):** En el sistema legacy (AS-IS) existían 15 columnas en la grilla. Para el modelo objetivo (TO-BE), se eliminan formalmente las columnas **`TIPO`** (fija siempre en `MAT`) y **`ESTADO`** (fija siempre en `Pre-cancelado`), ya que el 100% de los registros que ingresan y se listan en esta bandeja pertenecen indefectiblemente al recurso materiales y se encuentran en estado pre-cancelado por condición de encolamiento (`RN-FIJ-VR-010`). Mostrar columnas con valores estáticos e invariantes carece de sentido operativo y genera ruido visual innecesario en la pantalla.

| # | Nombre de Columna | Tipo de Dato | Origen / Formato | Propósito y Comportamiento Operativo |
|---:|---|---|---|---|
| 1 | **ACCIÓN** | Control UI | Botón interactivo (Ícono circular con "X") | Control único que abre el modal de confirmación para ejecutar la aprobación de la cancelación de la PO. |
| 2 | **PO** | Alfanumérico | `ptr.codigo` | Código identificador de la Petición de Trabajo / PO de materiales (ej. `2026-101360387`). |
| 3 | **ITEMPLAN** | Alfanumérico | `planobra.itemplan` | Código identificador único de la obra en Planta Fija (ej. `26-9938563197`). |
| 4 | **MOTIVO** | Texto | `motivo.descripcion` | Causal tipificada al pre-cancelar la orden (ej. `SIN NECESIDAD DE MATERIAL`, `CANCELADO`, `Por Solicitud de Telefónica`). |
| 5 | **OBSERVACIÓN** | Texto | `po_cancelacion.observacion` | Sustento o comentario detallado ingresado por el solicitante (ej. `no se requiere material`, `A SOLICITUD DE COBRA`). |
| 6 | **USU. PRECAN.** | Texto | `usuario.nombre_completo` | Nombre completo del usuario que solicitó la anulación en el Detalle del ItemPlan. |
| 7 | **FECHA DE REGISTRO** | Datetime | `YYYY-MM-DD HH:MM:SS` | **Fecha y hora de creación/alta original de la PO de materiales en su log histórico.** No corresponde a la fecha de creación del ItemPlan ni a la fecha de la solicitud de pre-cancelación (`RN-FIJ-VR-012`). |
| 8 | **SUB PROY** | Texto | `subproyecto.nombre` | Subproyecto técnico asignado a la obra. |
| 9 | **ZONAL** | Texto | `zonal.descripcion` | Demarcación zonal territorial a la que pertenece la orden. |
| 10 | **EECC** | Texto | `empresacolab.nombre` | Razón social de la Empresa Colaboradora ejecutora. |
| 11 | **FASE** | Numérico | `fase.fase` | Año operativo de la fase del despliegue (ej. `2026`). |
| 12 | **AREA** | Texto | `area.codigo` | Código de área técnica de materiales (ej. `MAT_FO`, `MAT_COAX`, `MAT_FUENTE`). |
| 13 | **VALOR MAT** | Moneda | `S/ #,##0.00` | Importe económico acumulado de los materiales valorizados en la PO. |

---

## 5. Flujo Interactivo de Aprobación de Cancelación (Columna ACCIÓN)

### 5.1 Alcance Unidireccional de la Acción (Solo Aprobación)

- **Principio de Operación Unidireccional (`RN-FIJ-VR-011`):**
  * Esta bandeja funciona **estrictamente como un visor de auditoría y validador de cancelación**.
  * **No existe funcionalidad de rechazo**, desestimación ni mecanismo de reversión para retornar la PO hacia un estado previo (como `Aprobado` o `Pre-aprobado`).
  * Si la cancelación no debe proceder por motivos técnicos u operativos, la orden se mantiene en la bandeja pendiente de resolución o se coordina administrativamente la regularización presupuestal.

### 5.2 Paso 1: Diálogo Modal de Confirmación

1. El Gestor TDP localiza la orden en la grilla y pulsa el botón interactivo de la columna **ACCIÓN** (ícono circular con "X").
2. El sistema despliega una ventana modal de advertencia destacada:
   - **Título:** `"¿Está seguro de realizar esta acción?"`
   - **Subtítulo:** `"Al aceptar, se cancelará la PO."` (en el asset AS-IS: `"Al aceptar, se cancelará el PO."`).
   - **Controles:**
     * Botón `"Cerrar"`: Aborta la operación, cierra la ventana modal y no altera los datos de la orden.
     * Botón `"Aceptar"`: Dispara la solicitud transaccional hacia el backend para procesar la baja definitiva.

### 5.3 Paso 2: Diálogo Modal de Éxito y Transición de Estado (AS IS vs. TO BE)

Al accionar el botón *"Aceptar"*, el microservicio procesa la cancelación atómica y retorna la respuesta:

- **Comportamiento Actual (AS IS):**
  * Despliega un diálogo modal genérico con ícono de verificación:
    - Título: `"Success"`
    - Mensaje: `"Se actualiz&oacute; correctamente!!"` (con entidad HTML sin escapar y doble exclamación informal).
    - Control: Botón `"OK"`.
  * *Observación de Calidad:* No especifica el identificador de la PO ni el ItemPlan intervenido, y exhibe defectos de codificación de caracteres en el mensaje.
- **Estandarización Objetivo (TO BE - `RN-FIJ-VR-014`):**
  * Se estandariza el diálogo modal o notificación Toast para incluir la traza completa de la operación:
    - Mensaje: `"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."`
    - Control: Botón `"Aceptar"` o autocierre con feedback visual.

### 5.4 Efecto en el Sistema y Trazabilidad Transaccional (`LOG PO`)

Una vez confirmada la cancelación en base de datos, el sistema ejecuta de manera atómica:

1. **Remoción de la Bandeja:**
   - La orden deja de cumplir la condición `estado = 'Pre-cancelado'` y **desaparece automáticamente de la grilla** de pendientes al refrescarse la vista.
2. **Mutación de Estado de la PO:**
   - El estado de la orden de materiales conmuta formalmente de `"Pre-cancelado"` a **`"CANCELADO"`**.
3. **Liberación Presupuestal y Reservas:**
   - El importe económico (`VALOR MAT`) es desvinculado de los compromisos presupuestales del proyecto y las reservas de materiales en almacenes o sistemas de aprovisionamiento son liberadas.
4. **Asiento Inmutable en Bitácora (`LOG PO` - `RN-FIJ-VR-013`):**
   - En la pestaña o sección `LOG PO` del módulo "Detalle del ItemPlan", se inserta de forma automática un nuevo registro histórico con los siguientes atributos:
     * **Estado:** `CANCELADO`.
     * **Fecha y Hora:** Timestamp exacto del momento en que el Gestor TDP pulsó *"Aceptar"*.
     * **Usuario:** Nombre completo y código de sesión del Gestor TDP que validó la cancelación.
     * **Motivo y Observación:** Copia inmutable del motivo y observación justificados originalmente durante la pre-cancelación.

---

## 6. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Flujograma de Ciclo de Vida y Decisión Operativa (`flowchart TD`)

```mermaid
flowchart TD
    subgraph G1 ["1. Origen: Detalle del ItemPlan"]
        A(["🟢 Inicio: Obra en Ejecución"]) --> B["Detalle del ItemPlan: Gestión de POs"]
        B --> C{"¿Usuario Solicita Cancelar PO de Materiales?"}
        C -- "No" --> D["Continuar Operación Normal"]
        C -- "Sí" --> E["📝 Exigir Captura Obligatoria: Motivo y Observación"]
        E --> F["⚙️ Sistema Conmuta PO a Estado Pre-cancelado"]
        F --> G["📬 Encolar Automáticamente en Bandeja Cancelación PO"]
    end

    subgraph G2 ["2. Navegación y Filtros en cancelPO"]
        G --> H(["🟢 Gestor TDP Accede a cancelPO"])
        H --> I{"¿Sesión Activa y Permiso DB 149?"}
        I -- "No" --> J["🔴 Acceso Denegado / Bloqueo"]
        I -- "Sí" --> K["📋 Cargar Filtros (Subproyecto, EECC, Fase=2026, Zonal)"]
        K --> L["🔍 Gestor Aplica Criterios y Clic en Buscar"]
        L --> M["📊 Renderizar Grilla (13 Columnas TO-BE, 15 Filas/Pág, Exportadores)"]
    end

    subgraph G3 ["3. Auditoría e Inspección de la Orden"]
        M --> N["👀 Auditar Motivo, Observación, Usu. Precan. y Valor Mat."]
        N --> O["ℹ️ Constatar Fecha de Registro como Alta Original de la PO"]
        O --> P{"¿Proceder con Cancelación Definitiva?"}
        P -- "No Cancelar" --> Q["⏸️ Mantener en Bandeja (Sin Acción / No Existe Botón Rechazar)"]
        P -- "Aprobar Cancelación" --> R["👉 Clic en Botón ACCIÓN (Ícono Circular con X)"]
    end

    subgraph G4 ["4. Confirmación y Transacción Atómica"]
        R --> S["⚠️ Modal Advertencia: ¿Está seguro? Al aceptar se cancelará la PO"]
        S --> T{"¿Confirmación del Gestor?"}
        T -- "Cancelar" --> M
        T -- "Aceptar" --> U["💾 Iniciar Transacción Atómica de Cancelación"]
        U --> V["⚙️ Mutar Estado de PO a CANCELADO"]
        V --> W["💰 Liberar Compromiso Presupuestal y Reservas"]
        W --> X["📝 Insertar Asiento Inmutable en LOG PO del ItemPlan"]
        X --> Y["✅ Confirmar Transacción en BD"]
    end

    Y --> Z["🔔 Modal de Éxito TO BE: Cancelación de PO aprobada exitosamente"]
    Z --> AA["🔄 Refrescar Grilla: Registro pre-cancelado desaparece"]
    AA --> AB(["🔴 Fin del Flujo Operativo"])
    J --> AB
    D --> AB
```

### 6.2 Diagrama de Secuencia E2E (`sequenceDiagram`)

```mermaid
sequenceDiagram
    autonumber
    actor Solicitante as Usuario Detalle ItemPlan
    actor Gestor as Gestor Integratel (TDP)
    participant UI_Plan as Consola Detalle ItemPlan
    participant UI_Can as Consola Web (cancelPO)
    participant Ctrl as API Gateway / Controlador PO
    participant Svc as Servicio Gestión PO (Spring Boot)
    participant DB as Amazon Aurora PostgreSQL
    participant Presupuesto as Downstream Presupuesto / SAP

    Note over Solicitante,DB: 1. Fase Previa: Solicitud de Pre-Cancelación
    Solicitante->>UI_Plan: Solicita anular PO de materiales
    UI_Plan->>Solicitante: Exige Motivo y Observación
    Solicitante->>UI_Plan: Ingresa datos y confirma
    UI_Plan->>Ctrl: POST /api/v1/fija/po/{codigo_po}/pre-cancelar
    Ctrl->>Svc: precancelarPoMateriales(codigo_po, motivo, obs, usuario)
    Svc->>DB: UPDATE po SET estado = 'Pre-cancelado', motivo = ?, obs = ?
    DB-->>Svc: Persistencia confirmada
    Svc-->>Ctrl: PO en estado Pre-cancelado
    Ctrl-->>UI_Plan: Notificación de orden enviada a bandeja de aprobación

    Note over Gestor,UI_Can: 2. Consulta y Filtrado en cancelPO
    Gestor->>UI_Can: Accede a cancelPO
    UI_Can->>Ctrl: GET /api/v1/fija/po/bandeja-cancelacion (filtros, fase=2026)
    Ctrl->>Svc: consultarPosPrecanceladas(filtros)
    Svc->>DB: SELECT * FROM vista_po_cancelacion WHERE estado = 'Pre-cancelado' ...
    DB-->>Svc: Dataset de órdenes pre-canceladas (13 columnas TO-BE)
    Svc-->>Ctrl: DTO de órdenes formateado
    Ctrl-->>UI_Can: 200 OK con registros de órdenes
    UI_Can->>Gestor: Renderiza grilla con 13 columnas y botones utilitarios

    Note over Gestor,UI_Can: 3. Aprobación de la Cancelación Definitiva
    Gestor->>UI_Can: Clic en botón ACCIÓN (Ícono circular rojo con X)
    UI_Can->>Gestor: Despliega modal: ¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO
    Gestor->>UI_Can: Clic en botón Aceptar
    UI_Can->>Ctrl: POST /api/v1/fija/po/{codigo_po}/aprobar-cancelacion
    Ctrl->>Svc: cancelarPoDefinitiva(codigo_po, gestor_tdp)

    activate Svc
    Note over Svc,DB: Transacción Atómica de Cancelación
    Svc->>DB: UPDATE po SET estado = 'CANCELADO' WHERE codigo_po = ?
    Svc->>DB: INSERT INTO log_po (codigo_po, estado, fecha, usuario, motivo, observacion) VALUES (?, 'CANCELADO', NOW(), ?, ?, ?)
    Svc->>Presupuesto: Liberar compromiso económico (VALOR MAT) y reservas
    Presupuesto-->>Svc: Compromiso liberado
    DB-->>Svc: Transacción confirmada exitosamente
    deactivate Svc

    Svc-->>Ctrl: Resultado favorable con DTO de cancelación
    Ctrl-->>UI_Can: 200 OK
    UI_Can->>Gestor: Muestra modal de éxito TO BE con código de PO cancelada
    UI_Can->>UI_Can: Remueve la orden de la grilla de pendientes
```

---

### 6.3 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de la descomposición nuclear del flujo `FL-FIJ-RT-CANCELPO` conforme a los estándares IEEE 29148 e INVEST, se formalizan las siguientes **2 Historias de Usuario atómicas**, gestionadas en `04_borradores/` y catalogadas en `matriz_fija.csv`:

| ID Historia | Capacidad Operativa Atómica | Alcance y Responsabilidad Funcional | Tipo de Flujo | Estado |
|:---:|---|---|---|:---:|
| **`HU-FIJ-293`** | **Consulta y Filtrado Multicriterio en Bandeja Cancelación PO** | Acceso exclusivo para Gestores de Integratel TDP con Permiso DB 149 (`fija:po:cancel:read`), panel superior de 4 filtros con fase actual `2026` por defecto, grilla interactiva de 13 columnas operativas TO-BE (depurando formalmente TIPO y ESTADO por RN-FIJ-080) con distinción semántica de `FECHA DE REGISTRO` como alta original de la PO (`RN-FIJ-VR-012`), buscador rápido en tiempo real, selector de paginación y exportadores utilitarios a Excel y CSV. | Frontend / Operativo | `Draft` |
| **`HU-FIJ-294`** | **Aprobación Transaccional de Cancelación Definitiva con Asiento en LOG PO** | Acción sobre la fila (`btnAccionCancelar`): despliegue de modal de advertencia, confirmación unidireccional sin rechazo (`RN-FIJ-VR-011`), mutación atómica a `CANCELADO`, liberación presupuestal y de reservas (`RN-FIJ-054`), asiento inmutable en la bitácora `LOG PO` del Detalle del ItemPlan (`RN-FIJ-VR-013`), feedback formal TO BE con código explícito de la PO (`RN-FIJ-VR-014` / `MSG-FIJ-606`) y remoción reactiva de la fila en grilla. | Frontend / Transaccional | `Draft` |

---

## 7. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Identificador Funcional | Origen de Datos / Dependencia | Propósito y Comportamiento en Pantalla |
|---|---|---|---|
| **Contenedor Principal** | `#contTabla` | Renderizado reactivo Angular | Aloja y actualiza la estructura de la grilla de órdenes pre-canceladas. |
| **Grilla Principal** | `#data-table` | Endpoint `/bandeja-cancelacion` | Despliega las 13 columnas operativas TO-BE con ordenamiento dinámico por cabecera (excluyendo TIPO y ESTADO según RN-FIJ-080). |
| **Buscador Rápido** | `#inputSearch` | Evento input en cliente | Filtra en tiempo real los registros visibles sin recargar la página. |
| **Selector Paginación** | `#selectPagination` | Configuración de grilla | Alterna entre 15, 30, 45 filas o vista total de datos. |
| **Filtro Subproyecto** | `#selectSubProy` | Catálogo `subproyecto` | Menú desplegable con autocompletado para delimitar por subproyecto. |
| **Filtro EECC** | `#selectEECC` | Catálogo `empresacolab` | Menú desplegable para filtrar por contrata responsable. |
| **Filtro Fase** | `#selectFase` | Catálogo `fase` | Menú desplegable con preselección automática de la fase operativa actual. |
| **Filtro Zonal** | `#selectZonal` | Catálogo `zonal` | Menú desplegable predictivo para filtrar por demarcación territorial. |
| **Botón de Búsqueda** | `#btnBuscar` | Disparador de consulta | Ejecuta la búsqueda en backend aplicando los criterios combinados. |
| **Botón Acción Cancelar** | `#btnAccionCancelar` | Evento click en fila | Despliega el modal de advertencia para confirmar la anulación definitiva. |
| **Modal Advertencia** | `#modalConfirmCancel` | Componente Modal de Diálogo | Solicita la confirmación explícita con botones *"Cancelar"* y *"Aceptar"*. |
| **Modal Éxito TO BE** | `#modalSuccessCancel` | Componente Feedback Visual | Presenta el mensaje formal de éxito integrando el código de la PO cancelada. |
| **Exportador Excel** | `#btnExportExcel` | Librería XLSX / Backend | Genera y descarga el archivo `.xlsx` con la totalidad de registros. |
| **Exportador CSV** | `#btnExportCsv` | Generador CSV delimitado | Descarga el reporte tabular plano para auditorías externas. |

---

## 8. Matriz de Excepciones y Respuestas de Control (SSOT)

| Código de Mensaje | Evento / Disparador | Canal / Tipo Notificación | Texto Literal del Mensaje (AS IS / TO BE) | Significado Operativo y Acción del Sistema |
|---|---|---|---|---|
| **`MSG-FIJ-601`** | Acceso al Módulo | Pantalla / Bloqueo | *"Su sesión ha expirado, ingrese nuevamente."* | Sesión inactiva o token JWT caducado. Redirige al login de la plataforma. |
| **`MSG-FIJ-602`** | Validación RBAC | Modal / Alerta | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Cancelación PO."* | Usuario no dispone del Permiso DB 149. Bloquea el renderizado de la consola. |
| **`MSG-FIJ-603`** | Consulta de Grilla | Informativo en Tabla | *"No se encontraron registros coincidentes con los filtros aplicados."* | La búsqueda no arrojó órdenes en estado `Pre-cancelado` bajo los filtros. |
| **`MSG-FIJ-604`** | Procesar Cancelación | Modal / Advertencia | *"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."* | Diálogo de advertencia previo a la ejecución de la baja definitiva. |
| **`MSG-FIJ-605`** | Confirmación Exitosa | Modal Éxito AS IS | *"Success / Se actualiz&oacute; correctamente!!"* | Mensaje genérico de éxito sin código de orden y con defecto de codificación HTML en la operativa actual. |
| **`MSG-FIJ-606`** | Confirmación Exitosa | Modal Éxito TO BE | *"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."* | Mensaje formal unificado con traza unívoca para el modelo objetivo. |
| **`MSG-FIJ-607`** | Transacción BD | Toast / Error Crítico | *"Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios."* | Falla de consistencia en el backend. Ejecuta rollback y no altera la PO. |
| **`MSG-FIJ-608`** | Validación Estado PO | Modal / Bloqueo | *"La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."* | Concurrencia operativa donde la PO cambió de estado antes de pulsar Aceptar. |
| **`MSG-FIJ-609`** | Integración Presupuesto | Toast / Advertencia | *"La orden fue cancelada en plataforma pero se detectó demora en la sincronización con presupuesto SAP."* | Alerta de conciliación asíncrona hacia sistemas contables. |
| **`MSG-FIJ-610`** | Exportación Datos | Notificación Sistema | *"Generando archivo de exportación con [CANTIDAD] registros coincidentes."* | Feedback visual durante la descarga de archivos Excel y CSV. |

---

## 9. Reglas de Negocio Vinculadas (SSOT)

### 9.1 Matriz de Reglas Oficiales

| Código de Regla | Denominación Oficial | Enunciado Normativo y Lógica de Decisión |
|---|---|---|
| **`RN-GLO-001`** | Auditoría Transaccional Obligatoria | Toda operación de cambio de estado sobre una orden debe registrar asiento inmutable en la bitácora con usuario, timestamp y estado anterior/nuevo. |
| **`RN-GLO-002`** | Autenticación y Perfil Activo | El acceso a `cancelPO` requiere sesión autenticada activa y posesión del Permiso DB `149` (Bandeja Cancelación PO) bajo el agrupador `229`. |
| **`RN-FIJ-001`** | Inmutabilidad de Estados Liquidados | Queda terminantemente prohibido cancelar órdenes de materiales que ya se encuentren en estado de liquidación, certificación firme o consumidas físicamente. |
| **`RN-FIJ-053`** | Justificación Obligatoria de Cancelación | Toda solicitud de anulación de PO de materiales debe contener mandatoriamente un motivo formal tipificado y un texto de observación técnica explicativa. |
| **`RN-FIJ-054`** | Liberación de Compromiso Financiero | La cancelación definitiva de una PO de materiales debe desvincular inmediatamente los montos comprometidos de la cuenta del proyecto y liberar las reservas asociadas. |
| **`RN-FIJ-055`** | Registro de Trazabilidad y Contexto | La bitácora histórica de la orden debe almacenar de manera permanente el identificador del gestor que autorizó la baja definitiva. |
| **`RN-FIJ-080`** | Depuración de Columnas Redundantes TIPO y ESTADO en Bandeja Cancelación PO | En la grilla principal y reportes exportables de cancelPO, se eliminan las columnas TIPO (MAT) y ESTADO (Pre-cancelado), reduciendo la grilla a 13 columnas operativas al ser valores 100% invariantes y redundantes. |
| **`RN-FIJ-081`** | Encolamiento Exclusivo de PO de Materiales en Pre-cancelado | Toda solicitud de anulación de una PO de materiales emitida desde el Detalle del ItemPlan transiciona automáticamente a Pre-cancelado y se encola en cancelPO con motivo y observación obligatorios para aprobación TDP. |
| **`RN-FIJ-VR-010`** | Encolamiento de PO Materiales en Pre-cancelado | A diferencia de otras tipologías de órdenes, las POs de materiales solicitadas para anulación desde el Detalle del ItemPlan transicionan automáticamente a `Pre-cancelado` y se encolan en esta bandeja. |
| **`RN-FIJ-VR-011`** | Flujo Unidireccional sin Rechazo ni Reversión | La bandeja opera con alcance unidireccional exclusivo: solo admite la aprobación de la cancelación de la PO. No existe botón ni mecanismo de rechazo o reactivación en la interfaz. |
| **`RN-FIJ-VR-012`** | Definición Semántica de Fecha de Registro | La columna `FECHA DE REGISTRO` corresponde estrictamente a la fecha y hora de creación/alta original de la PO en su log histórico, no a la fecha del ItemPlan ni a la fecha de la pre-cancelación. |
| **`RN-FIJ-VR-013`** | Trazabilidad Atómica en `LOG PO` del ItemPlan | La aprobación de la cancelación debe insertar un nuevo hito inmutable `CANCELADO` en la sección `LOG PO` del Detalle del ItemPlan con la estampa temporal y el nombre del Gestor TDP. |
| **`RN-FIJ-VR-014`** | Estandarización de Retroalimentación TO BE | El modal de confirmación exitosa debe exhibir explícitamente el código de la PO cancelada para asegurar la confirmación visual unívoca de la operación realizada. |

---

## 10. Criterios de Aceptación para Historias de Usuario (INVEST - Formato Gherkin)

### Escenario 1: Filtrado y consulta de órdenes pre-canceladas con fase actual por defecto
- **Dado que** un Gestor de Integratel con Permiso DB 149 accede a la ruta `cancelPO`,
- **Cuando** la consola finaliza su renderizado inicial,
- **Entonces** el sistema preselecciona automáticamente la Fase actual (ej. `2026`) en el filtro superior,
- **Y cuando** el gestor selecciona un subproyecto específico y pulsa *"Buscar"*,
- **Entonces** la grilla presenta únicamente órdenes de materiales en estado `Pre-cancelado` asociadas a dichos criterios, desplegando las 13 columnas operativas oficiales TO-BE (omitiendo TIPO y ESTADO por RN-FIJ-080) y el selector de paginación en `15 Registros`.

### Escenario 2: Aprobación exitosa de cancelación de PO de materiales con notificación estandarizada
- **Dado que** el Gestor TDP localiza en la grilla una PO de materiales en estado `Pre-cancelado` (ej. `2026-101360387`),
- **Cuando** hace clic en el botón de la columna `ACCIÓN` (ícono circular con "X"),
- **Entonces** se despliega el modal de advertencia: *"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."*,
- **Y cuando** el gestor pulsa el botón *"Aceptar"*,
- **Entonces** el sistema procesa la anulación en base de datos, muta el estado de la PO a `CANCELADO`, remueve la fila de la grilla de pendientes y despliega el modal de éxito TO BE con el mensaje: *"Operación Exitosa: Se aprobó la cancelación de la PO 2026-101360387 correctamente."*.

### Escenario 3: Trazabilidad inmutable en la bitácora `LOG PO` del Detalle de Obra
- **Dado que** se aprobó formalmente la cancelación de una PO de materiales desde esta bandeja,
- **Cuando** cualquier usuario autorizado consulta la pestaña `LOG PO` en el módulo "Detalle del ItemPlan",
- **Entonces** constata la existencia del nuevo registro con estado `CANCELADO`, reflejando la fecha y hora exacta de la validación, el nombre completo del Gestor TDP responsable y el motivo u observación heredados de la pre-cancelación.

### Escenario 4: Auditoría temporal distinguiendo Fecha de Registro original de la PO
- **Dado que** una orden de materiales fue creada originalmente el `2026-01-15 10:30:00` y su pre-cancelación fue solicitada el `2026-02-14 18:45:00`,
- **Cuando** el Gestor TDP visualiza la fila en la grilla principal de `cancelPO`,
- **Entonces** la columna `FECHA DE REGISTRO` muestra de manera inequívoca `2026-01-15 10:30:00` (fecha de alta original en su log histórico), garantizando la correcta evaluación de la antigüedad de la orden.

### Escenario 5: Operativa unidireccional sin opción de rechazo o reversión
- **Dado que** el Gestor TDP audita una PO de materiales pre-cancelada en la grilla,
- **Cuando** inspecciona los controles interactivos disponibles para la orden,
- **Entonces** constata que el único control disponible es el botón de aprobación de cancelación en la columna `ACCIÓN`, sin que existan opciones ni botones para rechazar la solicitud o revertir la orden al estado `Aprobado`.

### Escenario 6: Exportación de datos de órdenes pre-canceladas a Excel y CSV
- **Dado que** el Gestor TDP obtiene un conjunto de órdenes pre-canceladas en la grilla,
- **Cuando** hace clic en el botón utilitario *"Excel (.xlsx)"* o *"CSV (.csv)"*,
- **Entonces** el sistema genera y descarga de forma inmediata el archivo que consolida la totalidad de las 13 columnas operativas visibles TO-BE para auditoría presupuestal y conciliación de almacenes.

---

## 11. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|:---:|:---:|:---:|---|
| **1.0.0** | 2026-10-15 | Equipo de Arquitectura | Borrador inicial del flujo base sobre la ruta `/cancelPO`. |
| **2.0.0** | 2026-11-19 | Equipo de Arquitectura y Especificaciones Funcionales | Reestructuración integral y normalización a estándar oficial TO BE: (1) Formalización del rol exclusivo del Gestor de Integratel (TDP) y exclusión de acceso a la EECC; (2) Detalle de la condición de entrada desde el Detalle del ItemPlan exigiendo motivo y observación obligatorios; (3) Especificación del encolamiento diferenciado de órdenes de materiales en estado `Pre-cancelado` (RN-FIJ-VR-010); (4) Definición del flujo unidireccional estricto (solo aprobación de cancelación, sin rechazo ni reversión - RN-FIJ-VR-011); (5) Aclaración semántica de la columna `FECHA DE REGISTRO` como fecha de alta original de la PO en su log histórico (RN-FIJ-VR-012); (6) Detalle exhaustivo de la grilla con selector de paginación y exportadores; (7) Estandarización del modal de confirmación exitosa en el modelo TO BE integrando el código explícito de la PO (RN-FIJ-VR-014); (8) Documentación del impacto atómico en la pestaña `LOG PO` del Detalle del ItemPlan (RN-FIJ-VR-013) y diagramas Mermaid nativos (Flowchart y Sequence). |
| **2.1.0** | 2026-11-27 | Equipo de Arquitectura y Especificaciones Funcionales | Depuración y optimización de grilla principal cancelPO: Eliminación formal de las columnas redundantes TIPO (MAT) y ESTADO (Pre-cancelado) conforme a RN-FIJ-080, reduciendo la grilla operativa a 13 columnas; incorporación formal de RN-FIJ-080 y RN-FIJ-081. |
