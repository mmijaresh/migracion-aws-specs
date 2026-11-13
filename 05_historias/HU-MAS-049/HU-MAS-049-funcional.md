---
id: HU-MAS-049
title: "Especificación Funcional: Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-049 -- Especificación Funcional: Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Supervisores Financieros CAPEX (TDP / GETEC / Integratel).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy de Referencia:** `/getBoPep` (Permiso: `320`) $\longrightarrow$ `/filtroPepBolsa`  
> **Sistema Target:** Consola Unificada de Gestión Presupuestal CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa la consola interactiva de consulta, filtrado multicriterio y auditoría de **Bolsas Presupuestales PEP** para proyectos de inversión de capital (**CAPEX**) en Más Despliegue. En el modelo operacional de infraestructura, ninguna obra ni orden de compra puede emitirse sin la cobertura de un contenedor presupuestal formalizado en SAP (código PEP). La consola permite a los analistas financieros de GETEC y gestores técnicos monitorear la vigencia de los códigos PEP 1 y PEP 2 asignados a cada combinatoria de Subproyecto, Estación técnica y Fase anual, calculando en tiempo real los días operativos restantes antes de su vencimiento para prevenir contingencias por falta de fondos o caducidad presupuestal.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC / Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
* **Quiero:** Consultar y filtrar por Proyecto, Subproyecto, PEP 1 y PEP 2 el inventario de Bolsas PEP vigentes e inactivas, evaluando en una grilla interactiva sus combinatorias de estación, fase, tipo de área y días operativos restantes.
* **Para:** Monitorear la vigencia de las bolsas WBS de SAP antes de autorizar órdenes de compra, detectando riesgos de caducidad para gestionar extensiones presupuestales y evitar bloqueos en obras CAPEX.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista GETEC (Finanzas)** | `ROLE_ANALISTA_GETEC` | Monitoreo continuo de bolsas presupuestales, aplicación de filtros multicriterio, evaluación de alertas de vencimiento y solicitud de ampliación de fondos. |
| **Supervisor Financiero CAPEX** | `ROLE_SUPERVISOR_FINANZAS` | Autorización de partidas presupuestales y auditoría de bolsas vigentes e inactivas. |
| **Gestor Integratel / Móvil** | `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL` | Consulta de bolsas disponibles para imputación de nuevas órdenes de trabajo y verificación de códigos PEP por estación técnica. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe contar con una sesión activa autenticada y permisos asignados para el módulo de presupuesto de Más Despliegue.
2. Deben existir macroproyectos y subproyectos CAPEX activos configurados en los catálogos del sistema.
3. Las estructuras PEP deben provenir de los planes de inversión registrados en el ERP corporativo (SAP PS).

### 3.2 Disparadores
* El usuario accede a la ruta del menú `/presupuesto/bolsas-pep` o pulsa el botón **Filtrar** (`btnFiltrarBolsaPep`) tras definir criterios de búsqueda.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Carga de Filtros en Cascada"]
        start_node(["🟢 Inicio: Acceso a Consola de Bolsas PEP"]) --> load_projects["📋 Cargar Catálogo de Macroproyectos en cboFiltroProyecto"]
        load_projects --> select_project{"¿Usuario Selecciona Proyecto?"}
        select_project -- "Sí" --> load_subprojects["🔄 Cargar Subproyectos Dependientes en cboFiltroSubproyecto"]
        select_project -- "No" --> wait_criteria["⏳ Esperar Criterios Opcionales (PEP 1, PEP 2)"]
        load_subprojects --> wait_criteria
    end

    subgraph S2 ["2. Disparo de Búsqueda"]
        wait_criteria --> click_filter["👆 Clic en btnFiltrarBolsaPep"]
        click_filter --> execute_query["⚙️ Consultar Inventario de Bolsas PEP"]
    end

    subgraph S3 ["3. Cálculo Algorítmico y Renderizado"]
        execute_query --> calc_days["🧮 Calcular Días Operativos: Fecha Programación - Fecha Actual"]
        calc_days --> eval_status{"¿Días Operativos?"}
        eval_status -- "> 30 Días" --> tag_green["🟢 Resaltar Celda en Verde (Vigente Holgada)"]
        eval_status -- "1 a 30 Días" --> tag_amber["🟡 Resaltar Celda en Ámbar (Próxima a Vencer)"]
        eval_status -- "<= 0 Días" --> tag_red["🔴 Resaltar Celda en Rojo (Vencida / Bloqueada)"]
        tag_green --> render_table["📊 Renderizar Grilla con 12 Columnas Oficiales"]
        tag_amber --> render_table
        tag_red --> render_table
    end

    subgraph S4 ["4. Feedback y Navegación"]
        render_table --> emit_msg["🎉 Notificar MSG-MAS-SUC-049"]
        emit_msg --> end_node(["🔴 Fin: Grilla Lista para Auditoría o Acciones Posteriores"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Acceso a la Consola y Selectores Dinámicos
1. El usuario navega hacia la consola `/presupuesto/bolsas-pep`.
2. El sistema valida sus credenciales y puebla el selector desplegable `cboFiltroProyecto` con los proyectos CAPEX vigentes.
3. Si el usuario selecciona un macroproyecto, el sistema actualiza automáticamente las opciones del selector dependiente `cboFiltroSubproyecto`, garantizando coherencia en el árbol de inversión.

### Paso 2: Configuración de Criterios y Filtrado
1. El usuario puede ingresar opcionalmente fragmentos alfanuméricos en `txtFiltroPep1` y `txtFiltroPep2` para búsquedas exactas o parciales.
2. Al pulsar `btnFiltrarBolsaPep`, el sistema bloquea temporalmente los controles y activa el indicador de carga `spnCargandoBolsasPep`.

### Paso 3: Cálculo Dinámico y Semáforo de Días Operativos
1. Para cada registro retornado, el sistema calcula la diferencia entre la fecha de programación límite y la fecha del día:
   $$\text{Días Operativos} = \text{Fecha Límite Programada} - \text{Fecha Actual}$$
2. Aplica las siguientes reglas visuales:
   * **Verde:** Más de 30 días restantes (bolsa operativa sin riesgo de caducidad).
   * **Ámbar:** Entre 1 y 30 días restantes (bolsa próxima a vencer; alerta preventiva para el analista).
   * **Rojo:** 0 o menos días (bolsa caducada; queda automáticamente bloqueada para asociar nuevas órdenes de compra).

### Paso 4: Despliegue de Resultados y Auditoría
1. La grilla `tblBolsasPep` despliega las 12 columnas oficiales: Acción, Proyecto, Subproyecto, Estación Técnica, Fase Anual, Elemento PEP 1, Fecha de Programación, Estado Operativo, Días Operativos, Tipo de Área, Usuario de Registro y Fecha de Registro.
2. Se emite la notificación toast `MSG-MAS-SUC-049` informando el total de bolsas localizadas.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Dictamina que la gestión de Bolsas PEP aplica exclusivamente a proyectos de inversión (**CAPEX**), respondiendo al catálogo WBS de SAP PS y prohibiendo su uso en gastos operativos.
* **`RN-MAS-013` -- Gobernanza de Bolsas Presupuestales PEP:** Toda orden de compra CAPEX debe imputarse obligatoriamente a una bolsa PEP activa, con fecha de programación vigente y cuyo tipo de área coincida con la naturaleza de la orden (`MAT` para materiales, `MO` para mano de obra o `MAT Y MO` para ambos).
* **`RN-MAS-016` -- Control de Días Operativos y Vencimiento:** Las bolsas con días operativos $\le 0$ quedan bloqueadas para nuevas cotizaciones u órdenes de compra, requiriendo extensión de vigencia autorizada por GETEC.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados y Trazabilidad:** Todo registro de bolsa refleja de forma inmutable al usuario creador y la fecha-hora exacta de alta.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige sesión activa y pertenencia a perfiles autorizados de gestión económica y técnica.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-049` | Éxito | `"Bolsas PEP consultadas exitosamente. Se encontraron {total} registros."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-PEP-001` | Error / Sesión | `"Su sesión ha caducado, actualizar la página."` | Redirección inmediata a login o banner de alerta en pantalla. |
| `MSG-MAS-PEP-002` | Seguridad | `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."` | Pantalla de bloqueo por permisos insuficientes. |
| `MSG-MAS-ERR-001` | Informativo | `"No se encontraron bolsas PEP para los criterios de búsqueda especificados."` | Alerta informativa en la grilla sin registros. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`pnlFiltrosBolsaPep` (Panel Contenedor):**
  * *Estructura:* Tarjeta superior responsiva con disposición en cuadrícula (Proyecto, Subproyecto, PEP 1, PEP 2 y botones de acción).
* **`cboFiltroProyecto` (Selector Desplegable):**
  * *Comportamiento:* Permite seleccionar un macroproyecto CAPEX. Al cambiar, dispara la recarga reactiva de `cboFiltroSubproyecto`.
* **`cboFiltroSubproyecto` (Selector Desplegable Dependiente):**
  * *Comportamiento:* Filtrado dinámico por subproyecto técnico. Se deshabilita mientras no se seleccione un proyecto o muestra todas las opciones si el proyecto está vacío.
* **`txtFiltroPep1` y `txtFiltroPep2` (Entradas de Texto):**
  * *Comportamiento:* Entradas alfanuméricas con placeholder indicativo de formato WBS (ej. `P-00045612-01-01`).
* **`btnFiltrarBolsaPep` (Botón Principal):**
  * *Comportamiento:* Botón primario azul con icono de lupa. Activa el spinner `spnCargandoBolsasPep` durante la consulta.
* **`tblBolsasPep` (Grilla de Datos Principal):**
  * *Estructura:* Tabla interactiva de 12 columnas con soporte de paginación configurable (10, 25, 50, 100) y ordenamiento por cabeceras.
* **`lblDiasOperativos` y `bdgEstadoBolsa` (Indicadores Visuales en Fila):**
  * *Comportamiento:* Etiquetas coloreadas según estado y días restantes (semáforo verde/ámbar/rojo).

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-049 @smoke @happy_path
Escenario: Consulta general exitosa de bolsas PEP CAPEX sin filtros restrictivos
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:bolsa_pep:read" accede a la consola de Bolsas PEP
  Cuando pulsa sobre el botón "Filtrar" sin seleccionar criterios específicos
  Entonces el sistema consulta las bolsas registradas en "bolsa_pep"
  Y renderiza la grilla de resultados con las 12 columnas oficiales de auditoría
  Y calcula en tiempo real los días operativos restantes para cada bolsa respecto a la fecha actual
  Y despliega el mensaje de éxito "MSG-MAS-SUC-049"

@HU-MAS-049 @happy_path @cascade_filter
Escenario: Filtrado en cascada de Subproyectos al seleccionar un Proyecto
  Dado que el usuario se encuentra en la consola de Bolsas PEP
  Cuando selecciona el proyecto "PLAN MOVIL 2026" en el selector "cboFiltroProyecto"
  Entonces el sistema dispara la consulta dependiente de subproyectos
  Y puebla reactivamente el selector "cboFiltroSubproyecto" con los subproyectos pertenecientes a dicho proyecto

@HU-MAS-049 @business_rule @expired_alert
Escenario: Detección y resaltado visual de bolsas PEP vencidas
  Dado que una bolsa PEP cuenta con una fecha de programación anterior a la fecha actual
  Cuando la grilla de datos renderiza el registro
  Entonces calcula un valor de días operativos menor o igual a cero
  Y resalta la celda en color rojo de advertencia indicando caducidad de vigencia según "RN-MAS-016"

@HU-MAS-049 @security @unauthorized
Escenario: Intento de consulta de bolsas PEP sin permisos autorizados
  Dado que un usuario sin el scope "mas_despliegue:presupuesto:bolsa_pep:read" intenta acceder a la consola
  Cuando el enrutador o el backend evalúa la petición
  Entonces responde con código HTTP 403 Forbidden
  Y redirige a la pantalla de acceso denegado mostrando el mensaje "MSG-MAS-PEP-002"
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Base:** [`Configuración y Datos Maestros (HU-MAS-010)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md) — Provee los catálogos de proyectos y subproyectos.
* **Módulo Siguiente:** [`Registro Unitario de Bolsa PEP (HU-MAS-050)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-050/HU-MAS-050.md) — Acción para crear una nueva bolsa desde el encabezado de esta consola.
* **Módulo Siguiente:** [`Carga Masiva Excel de Bolsas PEP (HU-MAS-051)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-051/HU-MAS-051.md) — Acción para importar lotes masivos.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md).

