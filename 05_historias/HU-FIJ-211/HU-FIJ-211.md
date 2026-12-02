---
id: "HU-FIJ-211"
title: "Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / JPA Specifications)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-02"
---

# HU-FIJ-211 — Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-211` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUI` ([gestion_vr-bandeja_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_CAPEX` (ID `11`, Padre `229`) |
| **Scopes OAuth2** | `fija:capex:approve`, `fija:materiales:audit` |
| **Documentos Hermanos** | [HU-FIJ-211-funcional.md](HU-FIJ-211-funcional.md) \| [HU-FIJ-211-tecnica.md](HU-FIJ-211-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con atribuciones de fiscalización en la Bandeja de Aprobación CAPEX (`/liqui`),
* **Quiero:** Acceder a la consola `/liqui`, consultar la grilla consolidada de órdenes de trabajo (PTR/PO) de materiales que satisfagan simultáneamente la triple condición de visibilidad (PEP 2 asignada, Grafo técnico asociado y estado Pre-aprobado), aplicando filtros de cabecera TO BE (Subproyecto, EECC, Fase, Zonal, Mes Previsto y Año) con herramientas reactivas de tabla,
* **Para:** Auditar, fiscalizar y priorizar ágilmente las órdenes de materiales elegibles para asignación de Vale de Reserva (VR), identificando además quiebres o trazas de procesamiento del robot RPA (`RPASAPUSER`) para asegurar la oportuna ejecución física en campo.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** Los códigos de ItemPlan, PTR/PO, PEP 2 y Grafo son de estricta solo lectura en la grilla y no pueden ser alterados. | N/A |
| `RN-GLO-002` | Seguridad | **Segregación SoD:** Acceso exclusivo a usuarios con Permiso DB 11 y scope `fija:capex:approve`. Bloqueo perimetral estricto a contratas EECC (`SOD-FIJ-001`). | `MSG-FIJ-617` |
| `RN-FIJ-001` | Consistencia | **Integridad de Expediente:** Toda PO listada pertenece a un ItemPlan formalmente registrado en PlanObra en cualquier estado operativo no posterior a `En Obra` (`En Aprobación` no es obligatorio; `Pre-Liquidado` valida automáticamente ausencia de VR o materiales pendientes). | N/A |
| `RN-FIJ-005` | Filtro / Negocio | **Triple Condición Obligatoria de Visibilidad:** Solo se listan órdenes que cumplan simultáneamente: (1) PEP 2 válida y distinta de `"SIN CONFIGURACIÓN"`, (2) Grafo SAP asignado, y (3) `estado_po` igual a `Pre-aprobado` (`Pre` / `2`). | N/A |

---

## Sección 3: Contratos de Interfaz, API y Componentes UI

### 3.1 Controles de Cabecera y Grilla TO BE (Angular 18+)

| Control UI | Tipo | Función y Validación Reactiva |
| :--- | :--- | :--- |
| `cboSubProyecto` | Selector Select2 | Filtra por subproyecto técnico activo de Planta Fija. |
| `cboEecc` | Selector Select2 | Filtra por Empresa Colaboradora (catálogo de 13 contratas). |
| `cboFase` | Selector Select2 | Filtra por año operativo/presupuestal (ej. 2026). |
| `cboZonal` | Selector Select2 | Filtra por demarcación territorial zonal (Lima Norte, Arequipa, etc.). |
| `cboMesPrevisto` | Selector Select2 | Filtra por mes de ejecución programada (`ENE` a `DIC`). |
| `cboAnio` | Selector Select2 | Filtra por año cronológico de registro del ItemPlan. |
| `btnBuscar` | Botón Acción | Disparador HTTP/AJAX que recarga la grilla aplicando los filtros activos. |
| `txtBuscarRegistros`| Input Búsqueda | Búsqueda reactiva en memoria cliente con `debounceTime(300ms)`. |
| `cboPaginacion` | Selector Paginado | Paginación configurable: 15 (defecto), 30, 45 o Todo. |
| `tblAprobacionCapex`| Grilla 24 Col. | Tabla interactiva con sorting en cabeceras y renderizado condicional. |
| `colAccion` | Celda Dual | **Normalización TO BE:** Columna 1 titulada formalmente como **"ACCIÓN"** con botones `btnAprobarVr` superior y `btnDescargarEvidencia` inferior. |

### 3.2 Endpoint REST de Consulta (Spring Boot 3)
* **Método y Ruta:** `GET /api/v1/fija/gestion-vr/capex/ordenes`
* **Query Params:** `subProyecto`, `eeccId`, `fase`, `zonalId`, `mesPrevisto`, `anio`, `search`, `page`, `size`, `sort`.
* **Seguridad:** JWT Bearer con scope `fija:capex:approve`. Bloqueo perimetral para contratas (`SOD-FIJ-001`).

---

## Sección 4: Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-211 @gestion_vr @bandeja_capex @despliegue_fija
Característica: Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad

  @smoke @happy_path
  Escenario: Carga inicial de la grilla bajo la triple condición obligatoria de visibilidad
    Dado que el Gestor TDP con Permiso DB 11 y scope "fija:capex:approve" accede a "/liqui"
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

## Sección 5: Diagramas del Sistema, Evidencias Visuales y Trazabilidad

### 5.1 Diagrama de Navegación Operativa (Mermaid Nativo)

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

### 5.2 Referencias a Evidencias Visuales Locales
* **Panel de Filtros:** ![Filtros](assets/Filtros.png)
* **Grilla Principal:** ![Grilla Principal](assets/Grilla%20principal.png)

### 5.3 Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Docs-as-Code) | Generación inicial oficial del entregable unificado HU-FIJ-211 con frontmatter YAML oficial, especificación funcional y técnica desacoplada. |
