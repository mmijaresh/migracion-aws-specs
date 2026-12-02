---
id: "HU-FIJ-211"
title: "Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-211 — Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones de fiscalización en la Bandeja de Aprobación CAPEX (`/liqui`),
* **Quiero:** Acceder a la consola de aprobación de órdenes de inversión (CAPEX), consultar la grilla interactiva de Peticiones de Trabajo (PTR/PO) de materiales que satisfagan obligatoriamente la triple condición de visibilidad (PEP 2 configurada, Grafo técnico asociado y estado Pre-aprobado), aplicando filtros de cabecera TO BE (Subproyecto, EECC, Fase, Zonal, Mes Previsto y Año), junto a un buscador reactivo interno, paginación configurable y utilitarios de exportación e impresión,
* **Para:** Auditar, fiscalizar y priorizar ágilmente las órdenes de materiales elegibles para asignación de Vale de Reserva (VR), identificando además quiebres o trazas de procesamiento del robot RPA (`RPASAPUSER`) para asegurar la oportuna ejecución física en campo.

---

## 2. Contexto Operativo y Alcance de Negocio

En proyectos de infraestructura de telecomunicaciones financiados bajo gasto de capital (CAPEX), las órdenes de trabajo de materiales (PTR/PO) requieren validación previa de imputación contable a Elementos PEP de nivel 2 y Grafos SAP antes de su aprobación definitiva. La bandeja `/liqui` actúa como la consola central donde el Gestor TDP audita el universo de órdenes pre-aprobadas.

Esta microhistoria (`HU-FIJ-211`) gobierna el ciclo completo de consulta, visualización tabular de 24 columnas, filtrado multicriterio superior, búsqueda reactiva en memoria cliente y monitoreo de las trazas diagnósticas emitidas por el robot RPA.

### Alcance de la Microhistoria `HU-FIJ-211`:

* **Dentro del Alcance:**
  * Control de acceso y evaluación de seguridad con Permiso DB 11 (`fija:capex:approve`).
  * Aplicación estricta de la **Triple Condición Obligatoria de Visibilidad**:
    1. `PEP 2`: Debe contar con Elemento PEP nivel 2 asignado y distinto de `"SIN CONFIGURACIÓN"`.
    2. `Grafo`: Debe contar con código de Grafo técnico SAP asociado.
    3. `Estado PO`: La orden debe encontrarse **estrictamente en estado `Pre-aprobado` (`Pre` / `2`)**.
  * **Variabilidad de Estado del ItemPlan:** Visualización transparente del estado operativo del ItemPlan vinculado en la columna `ESTADO PLAN`, el cual puede encontrarse en **cualquier estado operativo que no sea posterior a `En Obra`** (ej. `Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`). El estado `En Aprobación` no es obligatorio, ya que al pasar el ItemPlan a `Pre-Liquidado` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
  * Panel de filtros superiores de cabecera depurado TO BE: Subproyecto (`cboSubProyecto`), EECC (`cboEecc`), Fase (`cboFase`), Zonal (`cboZonal`), Mes Previsto (`cboMesPrevisto`), Año (`cboAnio`) y botón disparador `btnBuscar`.
  * Grilla principal de **24 columnas TO BE** con normalización de la cabecera de la columna 1 como **`"ACCIÓN"`** (en el AS IS se encontraba vacía).
  * Alojamientos en celda de acción dual: botón superior `btnAprobarVr` (para apertura del modal de captura de VR, `HU-FIJ-213`) y botón inferior `btnDescargarEvidencia` (para descarga de Excel de materiales en layout SAP, `HU-FIJ-212`).
  * Columnas de trazabilidad y monitoreo RPA: `F. ENVÍO ROBOT` (`lblFEnvioRobot`) y `ÚLTIMO MENSAJE ROBOT` (`lblUltimoMsgRobot`) para auditar la actividad de `RPASAPUSER`.
  * Herramientas de tabla: Buscador rápido en tiempo real (`txtBuscarRegistros`) con debounce de 300 ms, selector de paginación fija (15 por defecto, 30, 45, Todo), botón de pantalla completa (`btnFullScreen`), imprimir (`btnPrint`) y exportación a Excel (`btnExportExcel`).
* **Fuera del Alcance:**
  * La descarga y procesamiento del archivo Excel de materiales con layout SAP de 16 columnas (gobernado en `HU-FIJ-212`).
  * El modal interactivo de ingreso y validación del Vale de Reserva de 7 dígitos (gobernado en `HU-FIJ-213`).
  * La transacción atómica de aprobación y orquestación externa a SIOM/SISEGO (gobernada en `HU-FIJ-214`).
  * Las órdenes de mano de obra (MO) que operan en bandejas de liquidación independientes.

---

## 3. Gobernanza, Perfilamiento SoD y Coexistencia (Humano & RPA)

### 3.1 Perfiles Oficiales Autorizados (Permiso DB 11 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Responsabilidad en el Módulo | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Operador Principal (Gestor TDP) | `fija:capex:approve`, `fija:materiales:audit` |
| `124` | `TERRITORIO_PEX_GESTOR` | Territorio e Ingeniería PEX | Gestor Territorial PEX | `fija:capex:approve`, `fija:materiales:audit` |
| `150` | `TERRITORIO_PEX_CERTIFICADOR` | Territorio e Ingeniería PEX | Certificador PEX | `fija:capex:approve`, `fija:materiales:audit` |
| `151` | `TERRITORIO_PEX_HFC_OPERACIONES` | Territorio e Ingeniería PEX | Operaciones HFC/FTTH | `fija:capex:approve`, `fija:materiales:audit` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Soporte Especializado Zonal | `fija:capex:approve`, `fija:materiales:audit` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Soporte Transversal Despliegue | `fija:capex:approve`, `fija:support:manage` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Super-Usuario Operativo TI | `fija:admin:soporte`, `fija:capex:approve` |
| `4` | `ADMINISTRADOR` | Administración y Seguridad | Gobierno Global y Auditoría | `fija:admin:global`, `fija:system:audit` |

### 3.2 Actor Automatizado Complementario: Robot RPA (`RPASAPUSER`)
* El sistema convive con un agente automatizado (`RPASAPUSER`) que gestiona lotes de órdenes de manera desatendida vía API/M2M en SAP.
* En base de datos figura en estado inactivo y sin perfiles web interactivos, pero estampa su traza diagnóstica en las columnas 23 y 24 de la grilla (`F. ENVÍO ROBOT` y `ÚLTIMO MENSAJE ROBOT`), permitiendo al Gestor TDP fiscalizar órdenes con quiebre o rechazadas por SAP.

### 3.3 Matriz de Segregación de Funciones (SoD)

* **Empresas Colaboradoras (EECC):** Bloqueo perimetral estricto (`SOD-FIJ-001`). Los perfiles `JEFE DE OBRA EECC` (`91`/`92`), `TECNICO EECC` (`37`/`62`) y `CONSULTOR COTIZACIONES` (`35`) tienen acceso totalmente denegado (HTTP 403 Forbidden). La auditoría y fiscalización previa al Vale de Reserva es potestad exclusiva del mandante Telefónica del Perú.

---

## 4. Diagrama de Navegación e Interacción Operativa

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación, SoD y Acceso al Módulo (/liqui)"]
        A(["🟢 Inicio: Acceso a /liqui"]) --> B{"¿Usuario posee Permiso DB 11 y Scope fija:capex:approve?"}
        B -- "No (EECC o no autorizado)" --> C["🔴 Bloqueo SoD: HTTP 403 + Mostrar MSG-FIJ-617"]
        B -- "Sí" --> D["Cargar consola y evaluar filtros de cabecera TO BE"]
    end

    subgraph S2 ["2. Consulta y Motor de Filtrado con Triple Condición"]
        D --> E["Gestor selecciona filtros: Subproyecto, EECC, Fase, Zonal, Mes, Año"]
        E --> F["Clic en botón 'Buscar' (btnBuscar)"]
        F --> G["Ejecutar consulta backend aplicando Triple Condición"]
        G --> H{"¿Cumple simultáneamente: PEP 2 válida + Grafo SAP + Estado PO == 'Pre'?"}
        H -- "No" --> I["Descartar registro del dataset"]
        H -- "Sí" --> J["Incluir en dataset resultante (ItemPlan con estado variable)"]
    end

    subgraph S3 ["3. Renderizado de Grilla y Herramientas Reactivas"]
        J --> K["Renderizar grilla tblAprobacionCapex con 24 columnas"]
        K --> L["Columna 1 formalizada como 'ACCIÓN' (btnAprobarVr y btnDescargarEvidencia)"]
        K --> M["Visualización de columnas RPA: F. ENVÍO ROBOT y ÚLTIMO MENSAJE ROBOT"]
        K --> N["Gestor tipea en txtBuscarRegistros (Filtrado instantáneo debounce 300ms)"]
        K --> O["Paginación reactiva (15 por defecto, 30, 45, Todo)"]
        K --> P["Acciones Utilitarias: Pantalla Completa, Imprimir o Exportar Excel"]
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

Nomenclatura formal estandarizada Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `lbl`, `bdg`).

### 5.1 Panel de Filtros Superiores (TO BE)

| Identificador Control | Tipo | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Negocio |
|---|---|:---:|---|---|
| `cboSubProyecto` | Selector `Select2` | No | Filtra por subproyecto técnico. Evento `onChange`. | Despliega catálogo de subproyectos activos de Planta Fija. |
| `cboEecc` | Selector `Select2` | No | Filtra por Empresa Colaboradora. Evento `onChange`. | Despliega catálogo de 13 contratas (COBRA, LARI, etc.). |
| `cboFase` | Selector `Select2` | No | Filtra por fase presupuestal. Evento `onChange`. | Lista años operativos vigentes (ej. 2026). |
| `cboZonal` | Selector `Select2` | No | Filtra por demarcación territorial. Evento `onChange`. | Catálogo de Zonales técnicas (Lima Norte, Arequipa, etc.). |
| `cboMesPrevisto` | Selector `Select2` | No | Filtra por mes programado. Evento `onChange`. | Meses del calendario (`ENE` a `DIC`). |
| `cboAnio` | Selector `Select2` | No | Filtra por año de registro. Evento `onChange`. | Serie cronológica anual de proyectos. |
| `btnBuscar` | Botón Principal | Sí | Disparador HTTP/AJAX. Dispara `onClick`. | Aplica la combinación de filtros y recarga la grilla. |

> **Depuración TO BE de Filtros AS IS Eliminados:** Se erradican `CON ITEM PLAN` (redundante, no existen órdenes huérfanas), `ESTADO` (redundante, siempre ingresan en `Pre`) y `ÁREA` (redundante, la bandeja opera únicamente sobre materiales `MAT`).

### 5.2 Estructura de la Grilla Principal (24 Columnas TO BE)

| N° | Columna | Identificador Control | Tipo | Descripción de Negocio y Regla |
|:---:|---|---|---|---|
| **1** | **`ACCIÓN`** | `colAccion` / `pnlAccion` | Celda Dual | **Normalización TO BE:** Cabecera titulada como "ACCIÓN" (en AS IS estaba vacía). Contiene `btnAprobarVr` superior (captura VR, `HU-FIJ-213`) y `btnDescargarEvidencia` inferior (descarga Excel materiales, `HU-FIJ-212`). |
| **2** | **`PTR`** | `lblPtr` | Texto | Código unívoco de la orden de trabajo (PO de materiales). |
| **3** | **`ITEMPLAN`** | `lblItemPlan` | Texto | Código de obra de 13 caracteres en formato `XX-XXXXXXXXXX`. |
| **4** | **`ESTADO PLAN`** | `bdgEstadoPlan` | Badge | Estado operativo actual del ItemPlan (cualquier estado no posterior a `En Obra`: `Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`). |
| **5** | **`PEP 2`** | `lblPep2` | Texto | Elemento PEP de nivel 2 imputado (garantizado no nulo). |
| **6** | **`GRAFO`** | `lblGrafo` | Texto | Código técnico de Grafo SAP asignado. |
| **7** | **`SUB PROYECTO`** | `lblSubProyecto` | Texto | Subproyecto específico al que pertenece la obra. |
| **8** | **`ZONAL`** | `lblZonal` | Texto | Demarcación territorial técnica asignada. |
| **9** | **`EECC`** | `lblEecc` | Texto | Razón social de la Empresa Colaboradora asignada. |
| **10** | **`FASE`** | `lblFase` | Numérico | Año presupuestal y operativo de ejecución. |
| **11** | **`PER`** | `lblPer` | Texto | Indicador heredado de plan de obra. |
| **12** | **`FEC. SOL.`** | `lblFecSol` | Fecha | Marca temporal de registro de la PO (`DD/MM/AAAA HH:MM`). |
| **13** | **`TIPO ESP.`** | `lblTipoEsp` | Texto | Especialidad técnica heredada. |
| **14** | **`MES PREVISTO`**| `lblMesPrevisto` | Texto | Mes programado de ejecución en campo (`ENE` a `DIC`). |
| **15** | **`AÑO PREVISTO`**| `lblAnioPrevisto` | Numérico | Año programado de ejecución. |
| **16** | **`ÁREA`** | `lblArea` | Texto | Especialidad técnica de materiales (ej. `MAT_FO`). |
| **17** | **`TIPO`** | `lblTipo` | Texto | Tipo de recurso: valor constante `MAT` (Materiales). |
| **18** | **`VALOR MAT.`** | `lblValorMat` | Moneda | Importe monetario acumulado de materiales (`S/ #,##0.00`). |
| **19** | **`ESTADO`** | `bdgEstado` | Badge | Estado operativo de la PO: valor constante `Pre` (Pre-aprobado). |
| **20** | **`PRIORIZADO`** | `bdgPriorizado` | Badge | Indicador de urgencia comercial / estratégica (`SÍ` / `NO`). |
| **21** | **`NUEVO MODELO`**| `bdgNuevoModelo` | Badge | Identificador de metodología de costeo (`SÍ` / `NO`). |
| **22** | **`CON LICENCIA`** | `bdgConLicencia` | Badge | Permisos municipales requeridos (`SÍ` / `NO`). |
| **23** | **`F. ENVÍO ROBOT`**| `lblFEnvioRobot` | Fecha | Marca temporal de intento de atención por robot RPA. |
| **24** | **`ÚLTIMO MENSAJE ROBOT`**| `lblUltimoMsgRobot` | Texto | Traza diagnóstica retornada por el robot RPA `RPASAPUSER`. |

> **Depuración de Columna AS IS:** Se eliminó la columna `VALOR MO` (que mostraba siempre S/. 0.00 en el AS IS), ya que este módulo gestiona exclusivamente materiales.

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan, PTR/PO, PEP 2 y Grafo son de estricta solo lectura en la grilla y no pueden ser alterados. | Integridad |
| `RN-GLO-002` | Segregación SoD | Acceso exclusivo a usuarios con Permiso DB 11 y scope `fija:capex:approve`. Bloqueo perimetral a contratas EECC. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Integridad de Expediente | Toda PO listada pertenece a un ItemPlan formalmente registrado en PlanObra en cualquier estado operativo no posterior a `En Obra` (`En Aprobación` no es obligatorio; `Pre-Liquidado` valida automáticamente ausencia de VR o materiales pendientes). | Consistencia |
| `RN-FIJ-005` | Triple Condición de Visibilidad | Solo se listan órdenes con PEP 2 != null, Grafo != null y estado_po = 'Pre' (`2`). | Filtro / Negocio |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Contexto de Activación |
|---|---|:---:|---|
| `MSG-FIJ-617` | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación."` | Error | Bloqueo perimetral para contratas o usuarios sin Permiso DB 11. |
| `MSG-FIJ-612` | `"Su sesión ha caducado, actualizar la página"` | Advertencia | Expiración de token JWT de sesión durante la navegación. |
| `MSG-FIJ-INF-001` | `"No se encontraron órdenes CAPEX que cumplan con los criterios de búsqueda seleccionados."` | Informativo | Consulta sin registros coincidentes en la base de datos. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-211 @gestion_vr @bandeja_capex @despliegue_fija
Característica: Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad
  Como Gestor de Integratel (TDP) con Permiso DB 11 en la Bandeja de Aprobación CAPEX (/liqui)
  Quiero consultar y filtrar las órdenes de materiales que cumplan con la triple condición obligatoria
  Para auditar los expedientes técnicos, supervisar el robot RPA y priorizar la asignación del Vale de Reserva

  Antecedentes:
    Dado que el usuario ha iniciado sesión como Gestor TDP con credenciales activas y Permiso DB 11
    Y se encuentra en la consola "/liqui" con el scope "fija:capex:approve"

  @smoke @happy_path
  Escenario: Carga inicial de la grilla bajo la triple condición obligatoria de visibilidad
    Cuando el sistema consulta el repositorio de órdenes CAPEX
    Entonces despliega la grilla "tblAprobacionCapex" con 24 columnas estructuradas
    Y la columna 1 se titula obligatoriamente como "ACCIÓN" alojando los botones duales "btnAprobarVr" y "btnDescargarEvidencia"
    Y la grilla lista únicamente registros que satisfacen simultáneamente:
      | Atributo | Validación Mandatoria |
      | PEP 2 | po.pep2 no es nulo, no está vacío y es distinto de "SIN CONFIGURACIÓN" |
      | Grafo | po.grafo no es nulo y no está vacío |
      | Estado PO | estado_po es estrictamente "Pre" (Pre-aprobado / 2) |
    Y permite visualizar la columna "ESTADO PLAN" con estados variables de obra
    Y configura la paginación reactiva en 15 registros por defecto.

  @filtering @multicriterio
  Escenario: Filtrado multicriterio superior y búsqueda reactiva en tiempo real
    Dado que la bandeja "/liqui" presenta órdenes cargadas
    Cuando el gestor selecciona "FTTH BARRANCA" en "cboSubProyecto"
    Y selecciona "COBRA" en "cboEecc"
    Y pulsa el botón "btnBuscar"
    Entonces el backend actualiza la grilla mostrando solo órdenes coincidentes
    Y cuando el gestor escribe "2026-0303" en el buscador reactivo "txtBuscarRegistros"
    Entonces la tabla filtra en memoria cliente sin recargar la página mostrando las filas que contienen dicha cadena.

  @rpa @diagnostico
  Escenario: Fiscalización de trazas diagnósticas emitidas por el robot RPA
    Dado que existen órdenes procesadas por el agente automatizado "RPASAPUSER"
    Cuando el gestor revisa las columnas de diagnóstico en la grilla
    Entonces visualiza en "lblFEnvioRobot" la marca temporal exacta del procesamiento
    Y visualiza en "lblUltimoMsgRobot" la traza descriptiva del bot (ej. "No se encontró el elemento")
    Permitiendo la detección inmediata de quiebres para su atención manual.

  @negative @security_sod
  Escenario: Bloqueo perimetral a usuarios de contratas EECC
    Dado que un usuario con perfil "JEFE DE OBRA EECC" o "TECNICO EECC" intenta acceder a "/liqui"
    Cuando emite la solicitud de navegación o invoca el endpoint de consulta
    Entonces el API Gateway intercepta la llamada por carecer del scope "fija:capex:approve"
    Y retorna código de error HTTP 403 Forbidden
    Y el frontend despliega el mensaje de seguridad "MSG-FIJ-617": "Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación."
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

Las capturas de pantalla de la bandeja de aprobación CAPEX se encuentran almacenadas localmente:

### 9.1 Panel de Filtros Superiores (AS IS con Depuración TO BE)
Visualización del panel de filtros del sistema legado, donde se identifican los selectores vigentes y los eliminados en el TO BE (`CON ITEM PLAN`, `ESTADO`, `ÁREA`):

![Filtros Superiores](assets/Filtros.png)

### 9.2 Grilla Principal y Columna Dual de Acción (Normalización "ACCIÓN")
Estructura tabular donde se evidencia la cabecera vacía del AS IS que en el TO BE se rotula formalmente como `"ACCIÓN"`, junto a los botones de aprobación de VR y descarga de evidencias:

![Grilla Principal](assets/Grilla%20principal.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional basada en `HU-FIJ-211-input.md` y flujo `FL-FIJ-RT-LIQUI`. Formalización de la triple condición de visibilidad, normalización de la cabecera "ACCIÓN", depuración de filtros obsoletos y especificación de columnas RPA. |
