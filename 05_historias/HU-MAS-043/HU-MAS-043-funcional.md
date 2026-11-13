---
id: HU-MAS-043
title: "Especificación Funcional: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-043 -- Especificación Funcional: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas Financieros y Auditores de Control (TDP / GETEC / Finanzas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/getBandejaSolOpexRobotDespliegue`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres OPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa la consola operativa y financiera para el monitoreo, consulta reactiva y filtrado multicriterio de solicitudes de **Orden de Compra bajo gasto corriente (OPEX)** retenidas en la **Bandeja de Quiebres Presupuestales**. Permite a los Analistas de GETEC y Supervisores Financieros auditar una grilla especializada de 26 columnas que expone la estructura de imputación contable propia de gastos de operación: Centro de Costos (CECO), Cuenta Contable, Área Funcional y denominación de la Línea OPEX, aislando completamente las estructuras de inversión de capital (CAPEX/PEP). Asimismo, incorpora controles de gobernanza de datos comerciales (B2B vs Masivo), cálculo en tiempo real de costos transaccionales y la habilitación contextual de acciones resolutivas para destrabar la generación de órdenes de compra en SAP sin afectar los cierres contables mensuales.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC o Supervisor Financiero OPEX (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
* **Quiero:** Consultar y filtrar las solicitudes de compra OPEX retenidas por quiebre de fondos (segmentando por Gerencia, Promotor y Responsable), visualizando la combinatoria contable completa (CECO, Cuenta, Área Funcional y Línea OPEX) y el motivo de quiebre oficial.
* **Para:** Identificar con precisión las obras con déficit en su asignación de gasto operativo o desalineaciones contables, priorizando su regularización presupuestal o devolución operativa sin frenar los procesos de atención de compras en SAP.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista Financiero GETEC** | `ROLE_ANALISTA_GETEC` | Consulta y filtrado multicriterio, evaluación de imputaciones contables y preparación de dictámenes resolutivos. |
| **Supervisor Financiero OPEX** | `ROLE_SUPERVISOR_FINANZAS` | Supervisión global de bolsas OPEX, visado de excepciones y ejecución de liberaciones administrativas directas. |
| **Gestor Integratel** | `ROLE_GESTOR_INTEGRATEL` | Consulta informativa de solo lectura para el seguimiento de solicitudes de empresas contratistas. |
| **Auditor Contable** | `ROLE_AUDITOR_FINANCIERO` | Fiscalización de combinatorias de gasto corriente, CECOs y líneas de presupuesto operativo. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe contar con una sesión activa autenticada con un rol facultado para la gestión de gasto operativo OPEX.
2. Las solicitudes deben pertenecer a subproyectos clasificados bajo financiamiento de gasto corriente (`OPEX`) y registrar una retención o quiebre presupuestal activo.
3. El usuario debe poseer asignados los atributos de visibilidad comercial correspondientes (B2B o Masivo/Residencial).

### 3.2 Disparadores
* El usuario navega hacia el módulo administrativo de quiebres presupuestales OPEX o presiona el botón **Mostrar Bandeja** (`btnMostrarBandeja`) tras definir criterios de búsqueda.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Parametrización"]
        start_node(["🟢 Inicio: Acceso a Quiebres OPEX"]) --> check_auth{"¿Usuario Autenticado y Autorizado?"}
        check_auth -- "No" --> show_err["🚫 Acceso Denegado MSG-MAS-QBO-002"]
        show_err --> end_blocked(["🔴 Fin: Acceso Bloqueado"])
        check_auth -- "Sí" --> check_b2b{"¿Perfil Exclusivo B2B?"}
        check_b2b -- "Sí" --> lock_promotor["🔒 Fijar y Bloquear Promotor B2B en cboFiltroPromotor"]
        check_b2b -- "No" --> load_catalogs["📋 Cargar Catálogos Generales (Gerencia, Promotor, Responsable)"]
        lock_promotor --> wait_input["⏳ Esperar Interacción del Usuario"]
        load_catalogs --> wait_input
    end

    subgraph S2 ["2. Búsqueda y Recuperación"]
        wait_input --> click_search["👆 Clic en btnMostrarBandeja"]
        click_search --> show_spinner["⏳ Activar Indicador spnCargandoBandejaOpex"]
        show_spinner --> execute_query["🔍 Consultar Solicitudes OPEX en Quiebre"]
        execute_query --> check_records{"¿Se encontraron registros?"}
        check_records -- "No" --> show_empty["ℹ️ Mostrar Grilla Vacía con Mensaje MSG-MAS-ERR-001"]
        show_empty --> end_empty(["🔴 Fin: Sin Resultados"])
        check_records -- "Sí" --> render_table["📊 Renderizar Grilla con 26 Columnas Contables"]
    end

    subgraph S3 ["3. Interacción y Acciones Contextuales"]
        render_table --> user_action{"¿Acción del Analista en Fila?"}
        user_action -- "Liberar / Reasignar" --> open_liberar["🪟 Abrir Diálogo de Liberación y Combinatoria Contable"]
        user_action -- "Devolver Obra" --> open_rollback["↩️ Abrir Diálogo de Devolución a Pre-Liquidación"]
        user_action -- "Ver Acta PDF" --> open_pdf["📄 Visualizar Acta de Certificación en Nueva Pestaña"]
        user_action -- "Liberación Directa" --> open_admin["⚡ Abrir Confirmación de Liberación Administrativa"]
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Inicialización y Aplicación de Gobernanza B2B
1. El usuario accede a la ruta de Quiebres Presupuestales OPEX.
2. El sistema valida las credenciales y atributos de seguridad. Si el usuario cuenta con el atributo restrictivo de promotor B2B, el control `cboFiltroPromotor` se fija de manera inmutable con dicho promotor y se deshabilita para evitar consultas fuera de su jurisdicción.
3. Se cargan asíncronamente los catálogos de Gerencias y Responsables de obra.

### Paso 2: Selección de Criterios y Disparo de Consulta
1. El usuario puede seleccionar combinaciones de Gerencia, Promotor y Gestor Responsable, o consultar la totalidad de solicitudes dejando los filtros en blanco.
2. Al pulsar `btnMostrarBandeja`, el sistema desactiva el botón y despliega la animación de carga `spnCargandoBandejaOpex`.
3. El sistema recupera el conjunto de solicitudes de gasto corriente que presentan déficit en su Línea OPEX o desalineación contable.

### Paso 3: Renderizado de la Grilla de Análisis Contable
1. Se despliega la grilla de datos `tblSolicitudesQuiebreOpex` con 26 columnas de análisis:
   * **Control y Trazabilidad:** Iconos de Acción, Gestor, Identificador de Obra (Itemplan), Código de Solicitud, Fecha de Quiebre, Responsable, Usuario Quiebre.
   * **Estado y Clasificación:** Tipo de Transacción (Creación, Edición o Certificación), Estado Operativo, Gerencia, Promotor Comercial, Proyecto, Subproyecto, Código de Central de Mantenimiento (CM), Empresa Colaboradora (EECC).
   * **Cifras Financieras:** Número de Orden de Compra previa, Importe de Orden de Compra, Importe Final de la Transacción.
   * **Imputación Contable OPEX:** Denominación de la Línea OPEX, Centro de Costos (CECO), Cuenta Contable, Área Funcional.
   * **Detalle de Excepción:** Motivo Oficial de Quiebre, Comentario Justificativo, Última Fecha de Registro del Robot y Motivo del Robot.
2. Se emite la notificación de éxito `MSG-MAS-SUC-043` indicando el total de registros localizados.

### Paso 4: Disponibilidad de Acciones Contextuales
1. Cada fila presenta controles interactivos condicionados por el tipo de solicitud y los permisos del operador:
   * **Icono de Liberación:** Permite evaluar y reasignar la combinatoria contable de gasto.
   * **Icono de Devolución:** Habilita el retorno a pre-liquidación cuando el quiebre es insubsanable.
   * **Descarga de Acta:** Abre el documento probatorio en PDF en caso de trámites de certificación.
   * **Liberación Administrativa:** Habilitada exclusivamente para supervisores financieros para resolución directa.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-003` -- Datos Mandatorios para Atención de Creación de OC:** Garantiza que toda solicitud desbloqueada cuente con los datos contractuales completos para su posterior procesamiento en SAP.
* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Establece que la bandeja gobierna de forma exclusiva requerimientos de gasto operativo (**OPEX**), validando la correlación estricta entre Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX, prohibiendo la mezcla con elementos PEP de inversión.
* **`RN-MAS-022` -- Disponibilidad Presupuestal OPEX:** Dictamina que la condición de quiebre se produce cuando el costo requerido supera el saldo proyectado de la Línea OPEX asociada a la fase activa.
* **`RN-MAS-024` -- Consistencia Contable OPEX y Unicidad de OC:** Bloquea el avance operativo de la obra mientras mantenga activa la condición de quiebre, asegurando que toda resolución formal remueva la restricción.
* **`RN-MAS-028` -- Bifurcación de Solicitudes y Derivación a Quiebres:** Mantiene las solicitudes observadas en pausa administrativa hasta que el área financiera dictamine su resolución.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados e Integridad de Ciclo de Vida:** Asegura la coherencia de estados de la obra sin regresiones arbitrarias.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Controla el acceso mediante perfiles y atributos de seguridad, asegurando la compartimentación de datos comerciales B2B.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-043` | Éxito | `"Bandeja de solicitudes en quiebre OPEX consultada exitosamente. Se encontraron {total} registros."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBO-001` | Error / Sesión | `"Su sesión ha expirado, ingrese nuevamente al sistema."` | Diálogo modal bloqueante con redirección inmediata al portal de autenticación. |
| `MSG-MAS-QBO-002` | Error / Acceso | `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres OPEX."` | Banner de advertencia en pantalla completa y bloqueo de navegación. |
| `MSG-MAS-ERR-001` | Informativo | `"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."` | Mensaje descriptivo centrado en el cuerpo de la grilla de datos vacía. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`pnlFiltrosQuiebreOpex` (Panel de Filtros Superiores):**
  * *Estructura:* Tarjeta con distribución responsiva de 3 selectores y botones de acción.
* **`cboFiltroGerencia` (Selector de Gerencia):**
  * *Comportamiento:* Carga asíncrona de gerencias técnicas con opción de selección múltiple.
* **`cboFiltroPromotor` (Selector de Promotor Comercial):**
  * *Comportamiento:* Condicionado por ABAC: si el usuario es `VIEW_ONLY_B2B`, se bloquea fijando el promotor corporativo; si es `VIEW_ALL_DATA_EXCEPT_B2B`, excluye promotores corporativos.
* **`cboFiltroResponsable` (Selector de Responsable):**
  * *Comportamiento:* Búsqueda reactiva con autocompletado por nombres y apellidos del gestor.
* **`btnMostrarBandeja` (Botón Principal de Búsqueda):**
  * *Comportamiento:* Deshabilita el control durante la consulta y despliega `spnCargandoBandejaOpex`.
* **`btnIrLiberacionMasivaOpex` (Botón Secundario de Navegación):**
  * *Comportamiento:* Enlace externo que abre en pestaña nueva la consola de atención masiva de gasto operativo.
* **`tblSolicitudesQuiebreOpex` (Grilla de Solicitudes OPEX):**
  * *Estructura:* Tabla interactiva con paginador (10, 25, 50, 100), ordenamiento por columnas y formateo monetario en nuevos soles (`S/ #,##0.00`).
* **Acciones Contextuales en Fila:**
  * `icnAccionLiberarOpex`: Icono de candado abierto para iniciar la liberación con reasignación.
  * `icnAccionRollbackOpex`: Icono de retorno para devolver la obra a pre-liquidación.
  * `icnAccionDescargarActaOpex`: Icono de archivo PDF para visualizar el acta técnica.
  * `icnAccionLiberarAdmOpex`: Icono de autorización especial para supervisores financieros.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-043 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes en quiebre OPEX sin filtros restrictivos
  Dado que el analista de GETEC con perfil autorizado accede a la consola de quiebres OPEX
  Cuando pulsa sobre el botón "Mostrar Bandeja" sin seleccionar filtros
  Entonces el sistema consulta las obras con bandera de quiebre activa bajo modalidad OPEX
  Y renderiza la grilla de resultados con las 26 columnas de detalle operativo
  Y exhibe la Línea OPEX, Centro de Costos, Cuenta Contable y Área Funcional para cada registro
  Y despliega el mensaje de éxito "MSG-MAS-SUC-043"

@HU-MAS-043 @security @abac @b2b
Escenario: Restricción automática de filtro promotor para usuario con perfil exclusivo B2B
  Dado que el usuario autenticado posee el atributo de seguridad "VIEW_ONLY_B2B"
  Cuando se carga la interfaz de la bandeja de quiebres OPEX
  Entonces el selector "cboFiltroPromotor" se fija automáticamente con el promotor B2B correspondiente
  Y queda bloqueado en modo solo lectura impidiendo la selección de proyectos residenciales o masivos

@HU-MAS-043 @negative @no_results
Escenario: Consulta de quiebres OPEX sin registros coincidentes
  Dado que el usuario aplica filtros por una Gerencia y Promotor que no registran obras en quiebre
  Cuando presiona "Mostrar Bandeja"
  Entonces el sistema retorna una lista vacía
  Y despliega en la grilla el mensaje "MSG-MAS-ERR-001" sin generar errores de interfaz

@HU-MAS-043 @security @unauthorized
Escenario: Intento de acceso sin permisos suficientes
  Dado que un usuario sin atribuciones suficientes intenta acceder a la ruta de quiebres OPEX
  Cuando el sistema procesa la solicitud
  Entonces bloquea el acceso con código HTTP 403 Forbidden
  Y muestra el mensaje de acceso denegado "MSG-MAS-QBO-002"
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Precedente:** [`Validación y Aprobación Técnica OPEX (HU-MAS-016)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-016/HU-MAS-016.md) — Obras técnicas derivadas a contingencia presupuestal.
* **Módulo Sucesor:** [`Liberación y Reasignación Contable OPEX (HU-MAS-044)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md) — Acción de liberación resolutiva de las solicitudes listadas en la bandeja.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

