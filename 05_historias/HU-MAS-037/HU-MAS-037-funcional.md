---
id: HU-MAS-037
title: "Especificación Funcional: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-037 -- Especificación Funcional: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Negocio (TDP / GETEC / Finanzas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\rightarrow$ `/getBandejaSolPdtPptRobot`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa la consola operativa unificada para la consulta, monitoreo y filtrado multicriterio de las solicitudes de **Orden de Compra CAPEX** (Creación, Edición y Certificación) que han sido pausadas en su ciclo regular debido a insuficiencia presupuestal en las estructuras PEP de SAP ERP (`RN-MAS-022`), por falta de evidencias técnicas o por excesos en umbrales de tolerancia de adendas. La bandeja brinda a los Analistas de GETEC y Supervisores de Finanzas una vista exhaustiva con 25 columnas de auditoría financiera, comparación inmediata entre el costo requerido y el saldo disponible en SAP, y segmentación por Gerencia, Promotor y Responsable con estricta gobernanza de aislamiento de clientes B2B (`RN-MAS-010`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista de GETEC o Supervisor de Finanzas CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
* **Quiero:** Consultar, filtrar por Gerencia, Promotor y Responsable, y visualizar la totalidad de solicitudes de Orden de Compra detenidas por quiebre de fondos en proyectos CAPEX, analizando en una cuadrícula detallada el costo requerido, el saldo SAP disponible y el motivo de excepción.
* **Para:** Diagnosticar oportunamente el déficit presupuestal en las estructuras PEP 1 y PEP 2 de SAP, identificar quiebres documentales o discrepancias porcentuales y priorizar los expedientes para su regularización financiera o retorno operativo con plena trazabilidad institucional (`RN-MAS-010`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista GETEC** | `ROLE_ANALISTA_GETEC` | Consulta de la bandeja, evaluación del déficit presupuestal en SAP y ejecución de acciones de dictamen (liberación con/sin cambio de PEP, regularización documental, rollback). |
| **Supervisor de Finanzas** | `ROLE_SUPERVISOR_FINANZAS` | Aprobación de excepciones de financiamiento, análisis de bolsas de capital y ejecución de liberaciones administrativas directas. |
| **Gestor Integratel** | `ROLE_GESTOR_INTEGRATEL` | Consulta y seguimiento visual del estado de las solicitudes en quiebre (modo solo lectura). |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y autenticada con permisos de consulta en la Bandeja de Quiebres CAPEX.
2. La solicitud u obra debe encontrarse registrada con bandera activa de quiebre presupuestal bajo proyectos financiados con fondos de capital (CAPEX).

### 3.2 Disparadores
* El usuario accede al menú de navegación `Administrativo > Quiebres Presupuestales CAPEX` o pulsa el botón `btnMostrarBandeja` tras parametrizar los selectores de búsqueda.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Ingreso y Gobernanza de Acceso"]
        start_node(["🟢 Inicio: Acceso a Bandeja de Quiebres CAPEX"]) --> check_auth{"¿Usuario Autenticado y Autorizado?"}
        check_auth -- "No" --> err_403["🔴 Acceso Denegado: MSG-MAS-QBR-002"]
        check_auth -- "Sí" --> check_b2b{"¿Perfil Exclusivo B2B?"}
        check_b2b -- "Sí" --> lock_b2b["🔒 Fijar y bloquear selector Promotor en cliente B2B"]
        check_b2b -- "No" --> check_except_b2b{"¿Perfil Excluye B2B?"}
        check_except_b2b -- "Sí" --> exclude_b2b["🚫 Excluir promotores B2B del catálogo"]
        check_except_b2b -- "No" --> init_filters["📋 Cargar Catálogos Completos de Filtro"]
    end

    subgraph S2 ["2. Filtrado y Consulta Asíncrona"]
        lock_b2b --> apply_filters["📝 Parametrizar Gerencia / Promotor / Responsable"]
        exclude_b2b --> apply_filters
        init_filters --> apply_filters
        apply_filters --> click_search["👆 Clic en btnMostrarBandeja"]
        click_search --> show_spn["⏳ Activar Indicador de Carga spnCargandoBandeja"]
        show_spn --> query_backend["⚙️ Consultar Solicitudes con Quiebre Activo"]
    end

    subgraph S3 ["3. Renderizado y Acciones Contextuales"]
        query_backend --> check_results{"¿Existen registros coincidentes?"}
        check_results -- "No" --> show_empty["ℹ️ MSG-MAS-ERR-001: Sin registros en quiebre"]
        check_results -- "Sí" --> render_grid["📊 Renderizar Grilla tblSolicitudesQuiebreCapex (25 columnas)"]
        render_grid --> highlight_sap["💡 Resaltar Saldo SAP en Verde y Costo Requerido"]
        highlight_sap --> enable_actions["⚡ Habilitar Iconos Contextuales: Liberar, Regularizar, Rollback"]
        enable_actions --> end_node(["🔴 Fin: Bandeja de Quiebres CAPEX Activa"])
        show_empty --> end_node
        err_403 --> end_node
    end
```

---

## 5. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Inicialización de la Consola y Evaluación de Gobernanza B2B
* **Acción:** El usuario ingresa a la vista de la bandeja. El sistema valida sus permisos de seguridad.
* **Comprobación de Segmentación B2B (`RN-MAS-010`):**
  * Si el usuario posee perfil restrictivo de visualización B2B, el selector `cboFiltroPromotor` se inicializa fijando de forma predeterminada el cliente corporativo y queda deshabilitado en solo lectura.
  * Si el usuario cuenta con perfil que excluye B2B, el selector despliega únicamente promotores residenciales o masivos.
  * Si cuenta con perfil global, se habilitan todos los promotores sin restricciones.

### Paso 2: Selección de Criterios y Disparo de Búsqueda
* **Acción:** El operador puede parametrizar opcionalmente:
  1. `cboFiltroGerencia`: Selección múltiple de gerencias técnicas ejecutoras.
  2. `cboFiltroPromotor`: Promotor comercial de la obra.
  3. `cboFiltroResponsable`: Gestor asignado al Itemplan.
* **Disparo:** El usuario presiona `btnMostrarBandeja`. Se activa el indicador de carga reactivo `spnCargandoBandeja` y se deshabilita el botón durante el tiempo de respuesta.

### Paso 3: Renderizado de la Cuadrícula y Análisis de Déficit SAP
* **Acción:** El sistema presenta la grilla `tblSolicitudesQuiebreCapex` conteniendo las 25 columnas de detalle:
  * *Datos de Obra e Identificación:* Acciones, Gestor, Responsable, Gerencia, Promotor, Fecha Quiebre, Itemplan, Proyecto, Subproyecto, Contratista (EECC).
  * *Datos de Solicitud de Compra:* Código Solicitud, Tipo de Transacción (Creación, Edición, Certificación), Estado Solicitud, Motivo de Quiebre, Comentario.
  * *Auditoría Presupuestal:* Costo Total Mano de Obra, Último Costo OC, Costo Requerido ($\text{Costo MO} - \text{Último Costo OC}$), Monto Disponible SAP, Código PEP 1, Código PEP 2, Cesta, Orden de Compra.
  * *Trazabilidad de Quiebre:* Usuario que derivó a quiebre, Fecha exacta de derivación.
* **Regla Visual:** El saldo disponible en SAP ERP se resalta en color verde para facilitar la rápida identificación de fondos liberados recientemente en SAP.
* **Acciones Contextuales por Fila:**
  * `icnAccionLiberar`: Abre el diálogo para dictaminar la liberación con o sin cambio de PEP (`HU-MAS-038`).
  * `icnAccionRegularizarEvi`: Se resalta para solicitudes con motivos de falta de sustento técnico (motivos 103 y 114) para cargar el expediente (.zip) (`HU-MAS-039`).
  * `icnAccionRollback`: Permite devolver la obra a pre-liquidado cuando la solicitud no es procedente (`HU-MAS-040`).
  * `icnAccionDescargarActa`: Permite descargar el Acta de Certificación en PDF si cuenta con ella.

---

## 6. Catálogo de Componentes de Interfaz

| Identificador Componente | Tipo de Control | Ubicación / Contexto | Descripción Funcional y Comportamiento |
|---|---|---|---|
| `pnlFiltrosQuiebreCapex` | Panel contenedor | Cabecera superior | Contenedor colapsable con diseño en cuadrícula para los selectores de búsqueda. |
| `cboFiltroGerencia` | Selector desplegable | `pnlFiltrosQuiebreCapex` | Filtra por Gerencia técnica. Admite selección múltiple. |
| `cboFiltroPromotor` | Selector desplegable | `pnlFiltrosQuiebreCapex` | Filtra por Promotor comercial. Gobernado por perfilamiento ABAC B2B. |
| `cboFiltroResponsable` | Selector desplegable con búsqueda | `pnlFiltrosQuiebreCapex` | Filtra por usuario gestor asignado al expediente. Soporta autocompletado. |
| `btnMostrarBandeja` | Botón primario de acción | `pnlFiltrosQuiebreCapex` | Ejecuta la consulta de la bandeja y cálculo de saldos. Muestra spinner. |
| `btnIrLiberacionMasiva` | Botón de navegación secundaria | Cabecera superior | Enlace hacia la consola de liberación masiva en pestaña nueva. |
| `tblSolicitudesQuiebreCapex` | Grilla de datos paginada | Cuerpo principal | Cuadrícula con 25 columnas de detalle operativo y financiero. |
| `lblCostoRequerido` | Etiqueta en celda | `tblSolicitudesQuiebreCapex` | Despliega el cálculo del costo requerido con formato monetario `S/ #,##0.00`. |
| `lblMontoDisponibleSap` | Etiqueta en celda | `tblSolicitudesQuiebreCapex` | Despliega el saldo disponible en SAP resaltado en color verde. |
| `icnAccionLiberar` | Icono interactivo en fila | Columna Acciones | Dispara el modal de liberación de quiebre. |
| `icnAccionRegularizarEvi` | Icono interactivo en fila | Columna Acciones | Dispara el modal de regularización de evidencias (.zip) en motivos 103/114. |
| `icnAccionRollback` | Icono interactivo en fila | Columna Acciones | Dispara el diálogo de devolución a pre-liquidado. |
| `icnAccionDescargarActa` | Icono interactivo en fila | Columna Acciones | Descarga el Acta de Certificación en PDF. |
| `spnCargandoBandeja` | Indicador de progreso (Spinner) | Overlay sobre botón y grilla | Visible durante la ejecución de consultas hacia el backend. |
| `tstNotificacionQuiebres` | Notificación flotante (Toast) | Esquina superior derecha | Presenta feedback de éxito, advertencia o error en pantalla. |

---

## 7. Matriz de Mensajes y Notificaciones al Usuario

| Código de Mensaje | Evento Disparador | Tipo de Mensaje | Texto Literal Desplegado en Interfaz |
|---|---|---|---|
| `MSG-MAS-SUC-037` | Carga exitosa de solicitudes en quiebre | Éxito (Verde) | *"Bandeja de solicitudes en quiebre CAPEX consultada exitosamente. Se encontraron {total} registros."* |
| `MSG-MAS-ERR-001` | Consulta sin registros coincidentes para los filtros aplicados | Información (Azul) | *"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."* |
| `MSG-MAS-QBR-001` | Sesión inactiva o expirada | Seguridad (Rojo) | *"Su sesión ha expirado, por favor vuelva a logearse."* |
| `MSG-MAS-QBR-002` | Acceso sin permisos suficientes | Bloqueo (Rojo) | *"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres CAPEX."* |
| `MSG-MAS-INF-001` | Petición asíncrona en curso con conciliación SAP | Informativo (Gris) | *"Consultando solicitudes en quiebre y conciliando saldos disponibles con SAP ERP..."* |

---

## 8. Reglas de Negocio Funcionales Vinculadas

* **`RN-MAS-010` (Imputación Condicional y Excluyente OPEX vs CAPEX):** La consola gestiona exclusivamente proyectos de inversión (CAPEX) asociados a estructuras PEP 1 y PEP 2 de SAP.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1):** La retención de la orden en quiebre responde a que el costo requerido supera el saldo temporal disponible en SAP ERP.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Ausencia de Quiebres):** Las obras en quiebre no pueden avanzar de estado hasta que se resuelva su dictamen en esta bandeja.
* **`RN-MAS-028` (Bifurcación de Solicitudes y Derivación a Quiebres):** Las solicitudes en quiebre se segregan de la bandeja activa regular para evaluación técnica y financiera por GETEC.
* **`RN-GLO-001` y `RN-GLO-002`:** Trazabilidad inmutable de estados y autenticación bajo roles autorizados.

---

## 9. Escenarios de Aceptación BDD (Gherkin)

### Escenario 1: Consulta Exitosa de Solicitudes en Quiebre CAPEX (Happy Path)
* **Dado que** el Analista de GETEC con perfil autorizado accede a la ruta de quiebres presupuestales CAPEX,
* **Cuando** hace clic en el botón `btnMostrarBandeja` sin seleccionar filtros restrictivos,
* **Entonces** el sistema consulta las solicitudes en quiebre y renderiza la grilla `tblSolicitudesQuiebreCapex`,
* **Y** despliega las 25 columnas de detalle mostrando el saldo disponible en SAP resaltado en verde,
* **Y** emite la notificación `MSG-MAS-SUC-037`: *"Bandeja de solicitudes en quiebre CAPEX consultada exitosamente. Se encontraron {total} registros."*.

### Escenario 2: Restricción Automática de Selector para Perfil B2B
* **Dado que** el usuario autenticado cuenta con el perfil `VIEW_ONLY_B2B`,
* **Cuando** se inicializa la bandeja de quiebres CAPEX,
* **Entonces** el selector `cboFiltroPromotor` se fija de forma automática en el promotor corporativo B2B asignado,
* **Y** queda bloqueado en modo solo lectura, impidiendo la selección de proyectos residenciales.

### Escenario 3: Consulta sin Registros Coincidentes
* **Dado que** el operador aplica un filtro por una Gerencia sin expedientes en quiebre,
* **Cuando** pulsa `btnMostrarBandeja`,
* **Entonces** la grilla presenta el mensaje informativo `MSG-MAS-ERR-001`: *"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."*.

---

## 10. Consideraciones de Usabilidad y Accesibilidad

1. **Diseño de Grilla de Alta Densidad:** Al manejar 25 columnas de información financiera y técnica, la grilla cuenta con desplazamiento horizontal fluido (`overflow-x: auto`), fijación de la columna de acciones a la izquierda (`sticky column`) y cabeceras ordenables.
2. **Código de Colores Semántico:** Los saldos disponibles de SAP se muestran en color verde para destacar fondos existentes; los costos requeridos con déficit se destacan en rojo o ámbar.
3. **Paginación Adaptativa:** El selector de tamaño de página permite visualizar 10, 25, 50 o 100 registros por pantalla, recordando la preferencia del usuario en el almacenamiento local de sesión.
4. **Navegación Fluida por Teclado:** Se soporta navegación por teclado para los selectores desplegables y acceso directo mediante atajos a los filtros principales.

