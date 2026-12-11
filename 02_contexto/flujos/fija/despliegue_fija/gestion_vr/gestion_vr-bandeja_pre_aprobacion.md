---
flow_id: "FL-FIJ-RT-PREAPROB"
name: "Flujo Oficial de Proceso: Bandeja de Pre-Aprobación (preAprob)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-217"
    - "HU-FIJ-218"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories:
    - "HU-FIJ-211"
    - "HU-FIJ-212"
legacy_trace:
  route: "preAprob"
  permission_db_id: 12
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_bandeja_pre_aprob.php"
  view: "views/vf_liquidacion/v_bandeja_pre_aprob.php"
  comment: "Cambiar estado de PO_MAT a Pre-Aprobado para que se vuelva a consultar pep2-grafo"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-029"
  - "RN-FIJ-030"
  - "RN-FIJ-031"
---

# Flujo Oficial de Proceso: Bandeja de Pre-Aprobación (`preAprob`)

> **Identificador del Flujo:** `FL-FIJ-RT-PREAPROB`  
> **Propósito Operativo:** Consola de evaluación técnica y pre-aprobación formal para órdenes de trabajo (PTR/PO) de materiales que quedaron pendientes o sin asignación presupuestal completa, permitiendo transicionar su estado a "PRE-APROBADO" para disparar la asignación o reasignación automática de Elemento PEP (PEP 2) y Grafo SAP, habilitando su pase directo a la Bandeja de Aprobación CAPEX.  
> **Ruta Canónica de Entrada:** `preAprob` (Permiso DB: `12` - Bandeja Pre Aprob, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  
> **Glosarios y Catálogos Relacionados:** [Bandeja de Aprobación CAPEX](gestion_vr-bandeja_aprobacion.md) | [Catálogo Maestro de Perfiles y Permisos](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md) | [Glosario Dominio Fija](../../../../../01_glosario/dominios/fija.md) | [Reglas de Negocio Fija](../../../../../01_glosario/reglas_negocio/fija.md) | [Glosario Usuarios y Roles](../../../../../01_glosario/dominios/usuarios.md)

---

## 1. Identificación, Gobernanza RACI y Matriz de Perfiles (SoD)

### 1.1 Rol Responsable Exclusivo del Módulo (Operador Humano)
La operativa de la **Bandeja de Pre-Aprobación (`preAprob`)** está gobernada de forma exclusiva por el **Gestor de Integratel (TDP)**:
* **Facultad Operativa Exclusiva:** Es el único operador facultado para evaluar las órdenes de materiales que presentan rezago presupuestal o carecen de imputación PEP/Grafo, validar los importes y ejecutar la pre-aprobación formal en el sistema.
* **Segregación Estricta con Contratas (SoD):** Las Empresas Colaboradoras (EE.CC.) **no tienen acceso, visibilidad ni atribución operativa** en esta consola (`SOD-FIJ-001`). Su labor se limita a recibir la orden una vez aprobada y despachada en las etapas posteriores.

---

### 1.2 Matriz Oficial de Perfiles Activos con Acceso a `preAprob` (Permiso DB 12 - SSOT)
Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 12` (`Bandeja Pre Aprob` / ruta `preAprob`) está habilitado estrictamente para los siguientes **perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol RACI | Alcance Operativo en `preAprob` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | **A / R (Operador Principal)** | Gestor de Integratel (TDP). Evaluación técnica y confirmación de pre-aprobación de órdenes de materiales. | `fija:preaprob:execute`, `fija:grafo:reassign`, `fija:materiales:audit` |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | **S (Soporte Especializado)** | Soporte técnico zonal. Asistencia operativa y resolución de órdenes con quiebre de pre-aprobación. | `fija:preaprob:execute`, `fija:grafo:reassign`, `fija:support:manage` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija y Móvil | **S (Soporte Despliegue)** | Soporte transversal de despliegue. Monitoreo de órdenes de materiales sin grafo asignado. | `fija:preaprob:execute`, `fija:grafo:reassign`, `fija:support:manage` |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | **S (Super-Usuario Operativo)** | Soporte TI nivel 2. Reintento de tramas y atención de incidencias en sincronización SAP. | `fija:admin:soporte`, `fija:preaprob:execute` |
| `4` | **`ADMINISTRADOR`** | Administración y Seguridad | **C (Gobierno Global)** | Control de gobernanza, auditoría global y parametrización de catálogos maestros. | `fija:admin:global`, `fija:system:audit` |
| `92` | **`GESTOR DE OBRA`** | Territorio e Ingeniería PEX | **A / R (Gestor Obra)** | Supervisión de avance y pre-aprobación de paquetes de órdenes prioritarias de obra. | `fija:preaprob:execute`, `fija:materiales:audit` |
| `45` | **`CAP`** | Control y Auditoría Presupuestal | **C (Auditor Presupuestal)** | Verificación de bolsas presupuestales previas a la imputación de PEP 2 y Grafo. | `fija:presupuesto:read`, `fija:pep:validate` |

---

### 1.3 Matriz de Segregación de Funciones (SoD) y Perfiles Excluidos
El diseño de seguridad del módulo `preAprob` aplica estrictamente las políticas de Segregación de Funciones (Separation of Duties - SoD):

| Perfil / Rol Excluido | Justificación de Riesgo y Regla SoD | Comportamiento del Sistema ante Intento de Acceso |
|:---|:---|:---|
| **`JEFE DE OBRA EECC`** (ID: 91) | **Conflicto de Interés:** Las empresas colaboradoras no pueden auto-aprobarse órdenes de materiales que ellas mismas ejecutan. | Bloqueo perimetral HTTP 403 Forbidden. Registro de evento de seguridad y redirección al portal de contratas. |
| **`TECNICO EECC`** (ID: 37 / 62) | **Violación de Privilegio:** Cuadrillas operativas de campo carecen de competencias de certificación y control financiero. | Bloqueo perimetral HTTP 403 Forbidden sin exposición de datos ni contratos backend. |
| **`CONSULTOR COTIZACIONES`** (ID: 35) | **Separación de Ciclo de Vida:** El cotizador solo formula presupuestos en fase previa; no certifica ejecución ni pre-aprueba POs. | Acceso denegado a nivel de API Gateway (`MSG-FIJ-632`). |

---

## 2. Objetivo y Regla de Negocio Principal

### 2.1 Objetivo Funcional
Habilitar la pre-aprobación formal de las Peticiones de Trabajo / Órdenes (PO) de materiales que quedaron pendientes de certificación o que no lograron la asignación presupuestal completa en instancias previas.

### 2.2 Efecto Funcional Clave de la Pre-Aprobación (Reasignación de PEP 2 y Grafo)
Al accionar el botón de pre-aprobación en la primera columna de la grilla interactiva, el sistema ejecuta una mutación de estado con fuerte impacto arquitectural:
1. **Transición de Estado Operativo:** Modifica el estado de la PO de materiales formalmente a **"PRE-APROBADO"** (`estado_po = 2` / `'Pre'`).
2. **Disparo del Motor de Asignación / Reasignación:** La transición dispara de forma automatizada el proceso interno de negocio que **asigna o reasigna nuevamente una PEP 2 (Elemento PEP) y un Grafo SAP** a la orden de trabajo (`RN-FIJ-030`, `RN-FIJ-031`).
3. **Reserva Presupuestal:** Invoca el procedimiento de imputación y carga de presupuesto de materiales (`loadPresupuestoMatOnePtr`).

---

### 2.3 Enlace Directo con la Bandeja de Aprobación CAPEX (`/liqui`)
El módulo de pre-aprobación actúa como la compuerta de preparación hacia la [Bandeja de Aprobación CAPEX](gestion_vr-bandeja_aprobacion.md):

```
┌────────────────────────────────────────────────────────┐
│ Bandeja de Pre-Aprobación (/preAprob)                  │
│ • PO Pendiente de Materiales                           │
│ • Clic en Pre-Aprobar -> Estado: "PRE-APROBADO"        │
│ • Proceso Interno: Asignación de PEP 2 y Grafo         │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Cumplimiento de la Triple Condición Simultánea)
        │ 1. PEP 2 Asociada
        │ 2. Grafo SAP Asociado
        │ 3. Estado PO: "Pre-aprobado"
        │
┌────────────────────────────────────────────────────────┐
│ Bandeja de Aprobación CAPEX (/liqui)                   │
│ • PO Visible y Lista para Auditoría                    │
│ • Gestor TDP Asigna Vale de Reserva (VR de 7 dígitos)  │
│ • Pase Definitivo a "EN OBRA"                          │
└────────────────────────────────────────────────────────┘
```

Una vez que la orden adquiere PEP 2 y Grafo, y al encontrarse en estado `Pre-aprobado`, satisface automáticamente la **triple condición obligatoria de visibilidad** requerida por la Bandeja de Aprobación CAPEX, quedando habilitada para que el Gestor TDP le asigne el Vale de Reserva de 7 dígitos numéricos.

---

## 3. Filtros Superiores de Búsqueda (Reciclaje y Depuración AS IS vs. TO BE)

Este módulo recicla la estructura de filtros de la Bandeja de Aprobación CAPEX para garantizar coherencia en la experiencia de usuario (UX). En el modelo objetivo (TO BE) se depuran los filtros redundantes del sistema heredado.

### 3.1 Filtros Vigentes en el Modelo Objetivo (TO BE)

| N° | Control de Filtro | Tipo de Control UI | Fuente de Datos / Opciones | Comportamiento y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`SUB PROYECTO`** | Menú Desplegable (`Select2`) | Catálogo oficial de Subproyectos activos | Permite seleccionar el subproyecto técnico específico de Planta Fija. |
| **2** | **`EECC`** | Menú Desplegable (`Select2`) | Catálogo de Empresas Colaboradoras | Filtra las órdenes asignadas a una contrata específica (ej. COBRA, DOMINION, LARI). |
| **3** | **`FASE`** | Menú Desplegable (`Select2`) | Fases anuales activas (ej. 2026) | Filtra por el año presupuestal / fase operativa de la obra. |
| **4** | **`ZONAL`** | Menú Desplegable (`Select2`) | Catálogo de Zonales territoriales | Filtra por demarcación territorial técnica (ej. LIMA OESTE, TRUJILLO, LIMA ESTE). |
| **5** | **`MES PREVISTO EJECUCIÓN`** | Menú Desplegable (`Select2`) | Meses del año (`ENE` a `DIC`) | Acota la consulta según el mes de ejecución programado. |
| **6** | **`AÑO`** | Menú Desplegable (`Select2`) | Serie cronológica anual | Filtra por el año de creación / registro del ItemPlan. |
| **7** | **Botón Azul `"Buscar"`** | Botón de Acción Principal | Disparador HTTP / AJAX | Ejecuta la consulta aplicando los filtros seleccionados, refrescando la grilla interactiva. |

---

### 3.2 Filtros Eliminados en el TO BE (Obsoletos y Redundantes del AS IS)

| Filtro AS IS Eliminado | Opciones AS IS | Causa de Obsolescencia y Justificación de Depuración (TO BE) |
|:---|:---:|:---|
| **`CON ITEM PLAN`** | `SÍ` / `NO` | **Redundante:** Toda PO gestionada en esta bandeja pertenece de forma obligatoria a un ItemPlan formalmente registrado. |
| **`ESTADO`** | `001`, `002`, `003` | **Redundante:** La bandeja es un punto de entrada especializado previo a la pre-aprobación; no requiere segmentación múltiple de estados en la cabecera. |
| **`ÁREA`** | `MAT` / `MO` | **Redundante:** El módulo opera exclusivamente sobre órdenes de **Materiales (`MAT`)**. La mano de obra (`MO`) cuenta con su propio circuito independiente. |

---

## 4. Estructura de la Grilla Principal (`preAprob`)

### 4.1 Controles Superiores de la Tabla
* **Buscador Rápido Interno (`Buscar registros...`):** Filtrado instantáneo reactivo sobre cualquier columna visible de la tabla.
* **Selector de Paginación Fija:** Paginador desplegable con valor por defecto de **`15 Filas`** (opciones ampliables a 30, 45 o Todo).
* **Botones Utilitarios de Cabecera:**
  - **Imprimir:** Genera la vista normalizada de impresión del listado.
  - **Pantalla Completa (Full Screen):** Maximiza el área de trabajo de la grilla.
  - **Exportación / Descarga:** Exporta la vista filtrada en formato de hoja de cálculo.

---

### 4.2 Especificación Integral de Columnas de la Tabla Principal (16 Columnas AS IS / 14 Columnas TO BE)

Las columnas de la tabla principal corresponden a la estructura reciclada y homologada con la Bandeja de Aprobación CAPEX:

| N° | Columna de la Grilla | Tipo de Dato | Valor / Ejemplo | Justificación Operativa y Clasificación (AS IS vs TO BE) |
|:---:|:---|:---|:---|:---|
| **1** | **`ACCIÓN`** *(Sin encabezado visible)* | Botón Interactivo | Ícono circular con check | **Botón de Pre-Aprobación:** Dispara el modal de confirmación para cambiar el estado a "PRE-APROBADO" y reasignar PEP 2 y Grafo. |
| **2** | **`PO`** | Alfanumérico | `2020-011301193` | Código identificador de la Petición de Trabajo / PO de materiales. |
| **3** | **`ITEM PLAN`** | Alfanumérico | `19-0111100492` | Código unívoco del proyecto / obra asociada en PlanObra. |
| **4** | **`MONTO MAT`** | Numérico Decimal | `1675.51` | Importe económico acumulado de los materiales cargados en la PO. |
| **5** | **`MONTO MO`** | Texto / Guion | `-` | **Depuración TO BE:** Muestra guion (`"-"`) por ser órdenes exclusivas de materiales. En el TO BE esta columna obsoleta se elimina de la grilla. |
| **6** | **`SUB PROY`** | Alfanumérico | `PARTICIONES SATURACION` | Subproyecto técnico específico de Planta Fija al que pertenece la obra. |
| **7** | **`ZONAL`** | Alfanumérico | `LIMA OESTE`, `TRUJILLO` | Ámbito geográfico / demarcación zonal asignada. |
| **8** | **`EECC`** | Alfanumérico | `COBRA`, `DOMINION` | Razón social de la Empresa Colaboradora (contratista) asignada. |
| **9** | **`FASE`** | Alfanumérico | Año calendario (ej. 2026) | Año operativo y presupuestal de la obra. |
| **10** | **`FEC SOL.`** | Fecha y Hora | `2020-02-10 12:05:43` | Marca temporal oficial de solicitud y registro de la orden. |
| **11** | **`TPO. ESP`** | Alfanumérico | `838:59` | Tiempo de espera acumulado (horas transcurridas) heredado del sistema legacy. |
| **12** | **`MES. PREVISTO`** | Alfanumérico | `ENE`, `FEB`, etc. | Mes programado para la ejecución física en terreno. |
| **13** | **`AÑO. PREVISTO`** | Alfanumérico | Año numérico (ej. 2026) | **Corrección Poka-Yoke TO BE:** En el sistema AS IS presentaba error de codificación en cabecera como `"AÃ±O. PREVISTO"`; se corrige formalmente a **`"AÑO. PREVISTO"`**. |
| **14** | **`AREA`** | Alfanumérico | `MAT_COAX`, `MAT_FO` | Código técnico de especialidad de materiales de la orden. |
| **15** | **`TIPO`** | Alfanumérico | Valor fijo: `MAT` | **Depuración TO BE:** Tipificación del recurso asociado a la orden. En el TO BE esta columna se retira formalmente de la grilla principal, ya que la bandeja procesa exclusivamente órdenes de materiales y nunca Mano de Obra (MO), resultando un dato completamente redundante. |
| **16** | **`ESTADO`** | Texto | Valor vigente: `Pre` | Estado operativo de la orden en la bandeja. |

---

## 5. Flujo Interactivo de Pre-Aprobación (Paso a Paso de Modales)

El flujo interactivo de pre-aprobación se ejecuta a través de dos pasos estrictos con diálogo de seguridad y confirmación de éxito:

```
[Grilla preAprob - Fila de PO] 
        │
        ▼ (Clic en Ícono Circular con Check en Columna 1)
┌────────────────────────────────────────────────────────┐
│ PASO 1: Modal de Advertencia y Confirmación            │
│ • Título: "Esta seguro de actualizar el estado a       │
│   Preaprobado?"                                        │
│ • Subtítulo: "Asegurese de validar la informacion      │
│   seleccionada!"                                       │
│ • Botón Confirmar (Azul Oscuro): "Si, actualizar       │
│   estado!"                                             │
│ • Botón Cancelar (Blanco): "Cancel"                    │
└────────────────────────────────────────────────────────┘
        │
        ├─► [Clic en "Cancel"] ──► Cierra modal sin cambios
        │
        ▼ (Clic en "Si, actualizar estado!")
┌────────────────────────────────────────────────────────┐
│ PROCESAMIENTO BACKEND (Transacción Atómica ACID)       │
│ 1. Mutación de Estado: planobra_po -> "PRE-APROBADO"   │
│ 2. Disparo Interno: Asignación de PEP 2 y Grafo SAP    │
│ 3. Carga Presupuestal: loadPresupuestoMatOnePtr        │
│ 4. Bitácora de Auditoría en log_planobra_po            │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Respuesta Exitosa del Servidor)
┌────────────────────────────────────────────────────────┐
│ PASO 2: Modal de Confirmación de Éxito                 │
│ • Ícono: Check Verde                                   │
│ • Mensaje: "Operacion Exitosa."                        │
│ • Botón de Cierre (Azul): "OK"                         │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Clic en "OK")
┌────────────────────────────────────────────────────────┐
│ CIERRE Y TRANSICIÓN DOWNSTREAM                         │
│ • Cierre definitivo de la ventana modal                │
│ • Actualización reactiva de la grilla preAprob         │
│ • La orden queda habilitada en Bandeja CAPEX (/liqui)  │
└────────────────────────────────────────────────────────┘
```

### 5.1 Paso 1: Disparo y Modal de Confirmación
1. **Disparador:** El Gestor TDP localiza la orden y hace clic en el **botón circular con check** de la primera columna (`ACCIÓN`).
2. **Despliegue de Ventana Modal de Advertencia:** Se despliega una ventana modal interactiva (SweetAlert) con los siguientes contenidos oficiales:
   * **Título Principal:** `"Esta seguro de actualizar el estado a Preaprobado?"`
   * **Subtítulo / Advertencia:** `"Asegurese de validar la informacion seleccionada!"`
   * **Botón de Confirmación (Azul Oscuro):** `"Si, actualizar estado!"`
   * **Botón de Cancelación (Blanco):** `"Cancel"` (aborta la operación, cierra el modal y mantiene el estado intacto).

---

### 5.2 Paso 2: Procesamiento Transaccional y Reasignación de PEP 2 y Grafo
Al hacer clic en `"Si, actualizar estado!"`, el frontend envía una solicitud HTTP POST asíncrona hacia el endpoint de pre-aprobación (`/updtTo01` en legado, `/api/v1/fija/gestion-vr/pre-aprobar` en Spring Boot 3 target):

1. **Mutación de Estado a "PRE-APROBADO":**
   * Actualiza `planobra_po.estado_po = 2` (equivalente textual `'Pre'` o `PRE-APROBADO`).
   * Para registros polimórficos de Web Unificada, actualiza `web_unificada_det.estado = '01'`.
2. **Disparo Automático de Asignación de PEP 2 y Grafo:**
   * Invoca el procedimiento `getGrafoOnePTR` / `execGetGrafosOnePtr` para evaluar y enlazar la estructura PEP 2 y Grafo SAP correspondiente a la orden.
3. **Reserva y Carga Presupuestal:**
   * Ejecuta `loadPresupuestoMatOnePtr` para reservar el presupuesto de materiales y sincronizar los saldos contables en SAP.
4. **Inserción de Bitácora de Auditoría e Historial de Estados:**
   * Registra el evento en `log_planobra_po` con el usuario de sesión de Integratel (TDP), fecha y hora exacta (`NOW()`). Esto alimenta directamente la consulta de detalle de la PO, reflejando en la tabla de Historial de Estados el registro: `ESTADO = "PRE-APROBADO"`, `FECHA = YYYY-MM-DD HH:mm:ss` y `USUARIO = [Nombre Usuario]` (ej. `HUBLEAN SOPORTE`).

---

### 5.3 Paso 3: Modal de Éxito y Pase a la Bandeja de Aprobación CAPEX
Inmediatamente confirmada la transacción en backend:
1. **Despliegue del Modal de Éxito:** Se muestra la ventana modal con ícono de check verde:
   * **Mensaje Oficial:** `"Operacion Exitosa."`
   * **Botón de Cierre (Azul):** `"OK"`
2. **Cierre y Actualización:** Al pulsar `"OK"`, la ventana modal se cierra definitivamente y la fila pre-aprobada se remueve o actualiza reactivamente en la grilla.
3. **Pase a Bandeja CAPEX:** Con el estado `PRE-APROBADO` y los atributos de PEP 2 y Grafo ya asignados, la orden satisface la triple condición de entrada y queda inmediatamente disponible para ser atendida en la **Bandeja de Aprobación CAPEX (`/liqui`)** para la asignación de su Vale de Reserva de 7 dígitos.

---

## 6. Diagramas de Proceso (Mermaid Nativo)

### 6.1 Diagrama de Navegación y Flujo Operativo (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph G1 ["1. Acceso y Filtrado en Consola preAprob"]
        A(["🟢 Inicio: Acceso a /preAprob"]) --> rbac{"¿Cuenta con Permiso DB 12?"}
        rbac -- "No" --> blk_sod["🔴 Bloqueo SoD: HTTP 403 Forbidden"]
        rbac -- "Sí" --> load_view["📋 Cargar Consola y Grilla de POs Pendientes"]
        load_view --> apply_filters["⚙️ Aplicar Filtros TO BE: Subproyecto, EECC, Fase, Zonal, Mes, Año"]
        apply_filters --> btn_search["🔍 Clic en Botón Buscar -> Renderizar Grilla"]
        btn_search --> load_view
    end

    subgraph G2 ["2. Paso 1: Disparo y Confirmación de Pre-Aprobación"]
        load_view --> click_check["🔘 Clic en Botón Circular con Check (Columna 1)"]
        click_check --> modal_warn["⚠️ Modal SweetAlert: ¿Esta seguro de actualizar el estado a Preaprobado?"]
        modal_warn -- "Cancel" --> load_view
        modal_warn -- "Si, actualizar estado!" --> tx_start["💾 Iniciar Transacción en Backend"]
    end

    subgraph G3 ["3. Paso 2: Procesamiento y Reasignación de PEP y Grafo"]
        tx_start --> upd_status["⚙️ Actualizar Estado de PO a PRE-APROBADO (estado_po = 2)"]
        upd_status --> assign_pep_grafo["🔄 Disparar Proceso Interno: Asignar/Reasignar PEP 2 y Grafo SAP"]
        assign_pep_grafo --> reserve_budget["💰 Cargar Presupuesto de Materiales: loadPresupuestoMatOnePtr"]
        reserve_budget --> log_audit["📝 Insertar Registro de Auditoría en log_planobra_po"]
        log_audit --> tx_commit["✅ Confirmar Transacción (Commit)"]
    end

    subgraph G4 ["4. Paso 3: Modal de Éxito y Pase a Bandeja CAPEX"]
        tx_commit --> modal_ok["✨ Modal de Éxito: 'Operacion Exitosa.' (Botón OK)"]
        modal_ok --> click_ok["👆 Clic en Botón OK"]
        click_ok --> refresh_grid["🔄 Cerrar Modal y Actualizar Grilla preAprob"]
        refresh_grid --> pass_capex["🚀 Orden Habilitada en Bandeja CAPEX (/liqui) con Triple Condición"]
        pass_capex --> end_flow(["🔴 Fin del Flujo de Pre-Aprobación"])
        blk_sod --> end_flow
    end
```

---

### 6.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Integratel)
    participant UI as Consola Web (/preAprob - Angular 18)
    participant GW as API Gateway / Auth (Spring Boot 3)
    participant Svc as Servicio Pre-Aprobación
    participant SAP as Motor PEP-Grafo / SAP ERP
    participant DB as Repositorio BD (Aurora PostgreSQL)
    participant CapexUI as Bandeja CAPEX (/liqui)

    Gestor->>UI: 1. Accede a /preAprob con credenciales autorizadas
    UI->>GW: 2. GET /api/v1/fija/gestion-vr/pre-aprob/ordenes (Filtros TO BE)
    GW->>GW: 3. Validar Permiso DB 12 y Scopes JWT (fija:preaprob:execute)
    GW->>Svc: 4. Consultar dataset de órdenes de materiales pendientes
    Svc->>DB: 5. SELECT * FROM planobra_po WHERE estado_po NOT IN (2, 3)
    DB-->>Svc: 6. Retorna órdenes con rezago presupuestal
    Svc-->>UI: 7. Renderiza grilla con 14 columnas TO BE y botón check en columna 1

    Gestor->>UI: 8. Clic en botón circular con check de una orden
    UI->>UI: 9. Despliega Modal: "Esta seguro de actualizar el estado a Preaprobado?"
    Gestor->>UI: 10. Presiona "Si, actualizar estado!"
    UI->>GW: 11. POST /api/v1/fija/gestion-vr/pre-aprobar (payload: id_ptr, itemplan)
    GW->>Svc: 12. Iniciar Transacción ACID de Pre-Aprobación
    Svc->>DB: 13. UPDATE planobra_po SET estado_po = 2 ('Pre')
    Svc->>SAP: 14. Disparar asignación/reasignación de PEP 2 y Grafo
    SAP-->>Svc: 15. Retorna Elemento PEP 2 y Grafo asignado
    Svc->>DB: 16. UPDATE planobra_po SET pep2 = ..., grafo = ...
    Svc->>DB: 17. Ejecutar loadPresupuestoMatOnePtr (Reserva Presupuestal)
    Svc->>DB: 18. INSERT INTO log_planobra_po (controlador: 'BANDEJA PRE APROB', usuario TDP)
    Svc->>DB: 19. COMMIT Transacción
    Svc-->>UI: 20. HTTP 200 OK { status: 'SUCCESS', mensaje: 'Operacion Exitosa.' }
    UI->>UI: 21. Despliega Modal con Check Verde: "Operacion Exitosa." (Botón OK)
    Gestor->>UI: 22. Clic en "OK"
    UI->>UI: 23. Cierra modal y remueve fila de la grilla preAprob
    Note over Svc,CapexUI: La orden satisface la Triple Condición (PEP 2 + Grafo + Pre)
    CapexUI->>CapexUI: 24. Orden listada y disponible en Bandeja CAPEX (/liqui) para VR
```

---

### 6.3 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de la descomposición nuclear del flujo `FL-FIJ-RT-PREAPROB` conforme a los estándares IEEE 29148 e INVEST, se formalizan las siguientes **2 Historias de Usuario atómicas**, gestionadas en `04_borradores/` y catalogadas en `matriz_fija.csv`:

| ID Historia | Capacidad Operativa Atómica | Alcance y Responsabilidad Funcional | Tipo de Flujo | Estado |
|:---:|---|---|---|:---:|
| **`HU-FIJ-217`** | **Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación** | Acceso exclusivo para Gestores de Integratel TDP con Permiso DB 12 (`fija:preaprob:execute`), panel superior de filtros TO BE (Subproyecto, EECC, Fase=2026, Zonal, Mes, Año), grilla interactiva de 14 columnas TO BE (depuradas columnas AS IS redundantes `MONTO MO` y `TIPO`, ya que en esta consola se gestionan exclusivamente órdenes de materiales y nunca Mano de Obra) con corrección léxica de cabecera `AÑO. PREVISTO`, buscador rápido dinámico, selector de paginación y exportación a Excel. | Frontend / Operativo | `Draft` |
| **`HU-FIJ-218`** | **Pre-Aprobación Transaccional, Reasignación de PEP/Grafo y Habilitación Downstream** | Acción sobre la fila (`btnAccionPreAprobar`): modales exactos de advertencia y confirmación (*"Esta seguro de actualizar el estado a Preaprobado?"*, *"Operacion Exitosa."* / `MSG-FIJ-636`), mutación atómica a `PRE-APROBADO` (`estado_po = 2`), reasignación de Elemento PEP 2 y Grafo SAP, reserva presupuestal (`loadPresupuestoMatOnePtr`), bitácora en `log_planobra_po` y habilitación inmediata en Bandeja CAPEX (`/liqui`) por cumplimiento de la triple condición. | Frontend / Transaccional | `Draft` |

---

## 7. Reglas de Negocio Vinculadas y Mensajería Oficial (SSOT)

### 7.1 Reglas de Negocio Aplicables
* **`RN-GLO-001` (Inmutabilidad de Identificadores):** Los códigos correlativos de PO y de ItemPlan son inmutables durante todo el ciclo de vida de la pre-aprobación.
* **`RN-GLO-002` (Autorización RBAC y Segregación SoD):** Solo usuarios con sesión activa y Permiso DB `12` pueden operar el módulo. Contratistas bloqueadas perimetralmente (`SOD-FIJ-001`).
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo — NO confundir con estado de PTR/PO):** Para pasar una PTR/PO al estado `"Pre-aprobado"` (`estado_po = 2`), el **ItemPlan** matriz **NO está obligado a encontrarse en estado `"En Aprobación"`**; puede estar en **cualquier estado operativo que no sea posterior a `"En Obra"`** (ej. `"Pre Registro"`, `"Diseño"`, `"En Licencia"`, `"En Aprobación"`, `"En Obra"`), ya que al pasar el ItemPlan a **`"Pre-Liquidado"`** el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
* **`RN-FIJ-005` (Verificación y Reserva Presupuestal):** La pre-aprobación exige verificar e imputar disponibilidad presupuestal antes de remitir la orden a la aprobación definitiva.
* **`RN-FIJ-023` (Máscara de Vale de Reserva):** Prepara la orden para recibir el código de VR de exactamente 7 dígitos numéricos en la fase posterior.
* **`RN-FIJ-029` (Precondición de Orden de Compra):** Las órdenes elegibles deben contar con Solicitud de OC atendida (`ATENDIDO`) y sin paralizaciones técnicas bloqueantes.
* **`RN-FIJ-030` (Transición a Estado Preaprobado):** Actualización formal a `estado_po = 2` (`'Pre'`) y disparo del recálculo de grafos (`getGrafoOnePTR`).
* **`RN-FIJ-031` (Asignación Automática de Presupuesto):** Invocación mandatoria de `loadPresupuestoMatOnePtr` para reservar presupuesto de materiales.

---

### 7.2 Catálogo Oficial de Mensajes de Interfaz (SSOT)

| Código Mensaje | Tipo | Texto Literal en Interfaz | Condición de Disparo |
|:---:|:---:|:---|:---|
| **`MSG-FIJ-631`** | Bloqueo | `"Su sesión ha caducado, actualizar la página"` | Expiración del token JWT de sesión. |
| **`MSG-FIJ-632`** | Seguridad | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."` | Intento de acceso sin Permiso DB `12` o por parte de una contrata. |
| **`MSG-FIJ-634`** | Error | `"Error al asociar Grafo"` | Excepción técnica al ejecutar la reasignación de grafo o PEP en base de datos. |
| **`MSG-FIJ-636`** | Éxito | `"Operacion Exitosa."` | Confirmación transaccional exitosa de pre-aprobación y reasignación de PEP/Grafo. |

---

## 8. Criterios de Aceptación para Historias de Usuario (INVEST - Formato Gherkin)

### Escenario 1: Filtrado y Visualización de Órdenes Pendientes de Materiales
```gherkin
@consulta @filtros_tobe @preaprob
Escenario: Consulta de órdenes de materiales pendientes con filtros depurados
  Dado que el Gestor de Integratel (TDP) se encuentra autenticado con Permiso DB 12 en "/preAprob"
  Cuando selecciona filtros por Subproyecto y EECC y presiona el botón azul "Buscar"
  Entonces el sistema ejecuta la consulta y despliega la grilla de 14 columnas TO BE (sin columnas redundantes "MONTO MO" ni "TIPO")
  Y la columna 1 muestra el botón circular con check de pre-aprobación
  Y la columna "AÑO. PREVISTO" se presenta con la codificación de caracteres corregida sin errores léxicos
  Y se excluyen los filtros obsoletos "Con Item Plan", "Estado" y "Área".
```

### Escenario 2: Flujo Interactivo de Pre-Aprobación y Transición a Pre-Aprobado
```gherkin
@transaccion @preaprobacion @modales
Escenario: Confirmación de pre-aprobación mediante modales exactos de advertencia y éxito
  Dado que el Gestor TDP localiza una orden de materiales en la grilla "/preAprob"
  Cuando hace clic en el botón circular con check de la columna 1
  Entonces se despliega la ventana modal SweetAlert de advertencia con:
    | Campo Modal | Texto Oficial |
    | Titulo | "Esta seguro de actualizar el estado a Preaprobado?" |
    | Subtitulo | "Asegurese de validar la informacion seleccionada!" |
    | Boton Confirmar | "Si, actualizar estado!" |
    | Boton Cancelar | "Cancel" |
  Cuando el usuario presiona "Si, actualizar estado!"
  Entonces el sistema actualiza la PO a estado "PRE-APROBADO" (estado_po = 2)
  Y despliega la modal con check verde y el mensaje exacto "Operacion Exitosa." con botón azul "OK"
  Y al presionar "OK" se cierra el modal y se actualiza la grilla.
```

### Escenario 3: Reasignación de PEP 2 / Grafo y Habilitación para Bandeja CAPEX
```gherkin
@integracion @pep_grafo @downstream_capex
Escenario: Asignación de PEP 2 y Grafo tras pre-aprobación y pase a Bandeja CAPEX
  Dado que una PO de materiales transiciona exitosamente a "PRE-APROBADO" en "/preAprob"
  Cuando el backend procesa el evento
  Entonces ejecuta de forma automática la asignación o reasignación de PEP 2 y Grafo SAP
  Y ejecuta la reserva de presupuesto mediante "loadPresupuestoMatOnePtr"
  Y persiste la auditoría en "log_planobra_po"
  Y al cumplir simultáneamente con PEP 2, Grafo y estado Pre-aprobado
  Entonces la orden queda automáticamente habilitada y visible en la Bandeja de Aprobación CAPEX ("/liqui") para la posterior asignación de su Vale de Reserva.
```

### Escenario 4: Cancelación de la Operación en Modal de Advertencia
```gherkin
@cancelacion @sin_cambios
Escenario: Aborto de la pre-aprobación sin mutación de estado
  Dado que el operador abre el modal de advertencia "Esta seguro de actualizar el estado a Preaprobado?"
  Cuando presiona el botón blanco "Cancel"
  Entonces el modal se cierra inmediatamente
  Y la orden permanece en su estado original sin mutaciones en base de datos.
```

### Escenario 5: Segregación SoD para Empresas Colaboradoras (EE.CC.)
```gherkin
@seguridad @sod @bloqueo_eecc
Escenario: Bloqueo de acceso perimetral a contratas colaboradoras
  Dado que un usuario con perfil de Empresa Colaboradora intenta navegar a "/preAprob"
  O emite una petición POST hacia el endpoint de pre-aprobación
  Entonces el API Gateway intercepta la solicitud
  Y verifica la ausencia del Permiso DB 12 y el scope "fija:preaprob:execute"
  Y deniega el acceso con HTTP 403 Forbidden y mensaje "MSG-FIJ-632"
  Y redirige al usuario a su portal autorizado sin exponer datos operativos.
```

---

## 9. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|:---:|:---:|:---:|---|
| **1.0.0** | 2026-11-05 | Equipo de Arquitectura | Borrador inicial del flujo heredado sobre ruta `/preAprob`. |
| **2.0.0** | 2026-11-16 | Equipo de Arquitectura & Antigravity | Reestructuración integral y normalización a estándar oficial TO BE: (1) Delimitación exclusiva del rol Gestor de Integratel (TDP) y segregación perimetral SoD para EE.CC.; (2) Definición formal del objetivo de pre-aprobación y su efecto funcional de reasignación automática de PEP 2 y Grafo SAP; (3) Mapeo del enlace aguas abajo con la Bandeja de Aprobación CAPEX (/liqui) habilitando la orden al cumplir la triple condición; (4) Reciclaje y depuración de filtros superiores eliminando 'Con Item Plan', 'Estado' y 'Área'; (5) Especificación de la grilla de 14 columnas TO BE con retiro de 'Monto MO' y 'Tipo' (exclusivo para PO de materiales) y corrección léxica de cabecera 'AÑO. PREVISTO'; (6) Especificación textual exacta de los modales de confirmación ('Esta seguro de actualizar el estado a Preaprobado?', 'Si, actualizar estado!') y de éxito ('Operacion Exitosa.', 'OK'); (7) Diagramas Mermaid nativos (Flowchart y Sequence) y matriz de perfiles DB 12. |
