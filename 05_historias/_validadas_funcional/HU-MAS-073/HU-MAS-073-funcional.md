# HU-MAS-073: Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP
## Especificación Funcional

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal de Requerimiento
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Consultar, filtrar por códigos PEP 1 o PEP 2 y auditar en una grilla interactiva las métricas financieras sincronizadas desde las transacciones WBS de SAP PS (Presupuesto, Real, Comprometido, Plan Restante, Disponible SAP, Saldo Proyectado, Margen de Maniobra y Categoría),
* **Para:** Supervisar en tiempo real la disponibilidad presupuestaria y capacidad de gasto de los proyectos de inversión CAPEX en Más Despliegue, detectando desbalances financieros y previniendo la derivación no programada de cotizaciones hacia quiebres presupuestales.

### 1.2 Propósito Estratégico y Justificación de Negocio
En los proyectos de infraestructura financiados bajo modalidad de capitalización (**CAPEX**), los elementos PEP 1 representan la unidad financiera contenedora asignada por Telefónica en el módulo de proyectos de SAP (SAP PS). Cada orden de compra de obra emitida por Más Despliegue consume fondos de dicha bolsa presupuestal.

Esta consola provee una visión analítica consolidada y en tiempo real que integra los saldos oficiales de SAP con las políticas internas de holgura presupuestaria (Margen de Maniobra). Permite a los analistas de control financiero auditar la liquidez de cada proyecto, anticipar riesgos de desfinanciamiento y tomar decisiones oportunas antes de autorizar la emisión de pedidos y compromisos de compra.

---

## 2. Alcance Operativo y Bounded Context

### 2.1 Bounded Context y Dominio
* **Dominio Funcional:** Más Despliegue (`mas_despliegue`).
* **Subdominio / Bounded Context:** Administrativo / Presupuesto y Finanzas CAPEX (`presupuesto`).
* **Módulo Operativo:** Margen PEP y Saldos SAP (`margen_pep`).
* **Flujo Maestro:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP` (Margen PEP y Monitoreo de Saldos SAP).

### 2.2 Fronteras del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance (In Scope):**
  * Consulta general paginada de métricas financieras de elementos PEP 1 en proyectos CAPEX.
  * Visualización comparativa multidimensional: Presupuesto, Gasto Real, Comprometido, Plan Restante, Saldo Disponible SAP y Saldo Proyectado con Margen.
  * Cálculo dinámico de negocio: Saldo Proyectado = Disponible SAP + Margen de Maniobra.
  * Filtro dinámico por código de elemento PEP 1 y PEP 2.
  * Formateo monetario en Soles (S/ #,##0.00) y manejo de estados nulos ("SIN PRESUPUESTO", "SIN SAP", "SIN MARGEN ASIGNADO", "SIN TIPO").
  * Semáforo de riesgo visual sobre la columna Saldo Proyectado (Verde, Ámbar, Rojo).
  * Disparadores modales contextuales para derivar hacia la asignación de margen (`HU-MAS-074`) o tipificación (`HU-MAS-075`).
* **Fuera del Alcance (Out of Scope):**
  * Mutación o ajuste del monto de margen de maniobra (gobernado en `HU-MAS-074`).
  * Reclasificación o asignación de tipo de margen (gobernado en `HU-MAS-075`).
  * Imputaciones operativas de gasto corriente OPEX (gobernadas por líneas base y combinatorias contables).
  * Modificación directa de saldos contables dentro de los libros de SAP ERP.

---

## 3. Desglose Exhaustivo de Componentes de Interfaz

### 3.1 Estándar de Controles UI
La consola adopta el estándar institucional y la nomenclatura canónica de controles:

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa | Comportamiento y Validación |
| :--- | :--- | :---: | :--- | :--- |
| `pnlFiltrosMargenPep` | Panel Contenedor | **Sí** | Aloja los controles de búsqueda superior. | Tarjeta superior estilizada con layout responsivo. |
| `txtFiltroPep1` | Entrada de Texto | **No** | Filtra por código alfanumérico del elemento PEP 1. | Búsqueda por coincidencia exacta o prefijo de código WBS. |
| `txtFiltroPep2` | Entrada de Texto | **No** | Filtra por código de elemento PEP 2 secundario. | Entrada alfanumérica opcional. |
| `btnFiltrarMargenPep` | Botón Principal | **Sí** | Ejecuta la consulta filtrada en el servidor. | Activa indicador de carga y refresca la grilla de saldos. |
| `btnLimpiarFiltrosMargenPep` | Botón Secundario | **No** | Restablece los filtros de búsqueda a su estado inicial. | Limpia las cajas de texto y recarga la totalidad de registros. |
| `tblSaldosMargenPep` | Grilla de Datos | **Sí** | Despliega las métricas presupuestales y de margen por PEP. | Tabla paginada (10, 25, 50, 100) con ordenamiento y resaltado semáforo. |
| `lblItemNumeroPep` | Etiqueta en Fila | **Sí** | Número ordinal correlativo de la fila. | Conteo visual secuencial ascendente. |
| `lblPep1` | Etiqueta en Fila | **Sí** | Código oficial del elemento PEP 1 en SAP. | Formato destacado monospace (ej. `P-2026-001`). |
| `lblPresupuestoSap` | Etiqueta Monetaria | **Sí** | Muestra el presupuesto total asignado en SAP. | Moneda `S/ #,##0.00`. Si no existe valor muestra `"SIN PRESUPUESTO"`. |
| `lblMontoRealSap` | Etiqueta Monetaria | **Sí** | Muestra el gasto real devengado en SAP. | Formato moneda `S/ #,##0.00`. |
| `lblMontoComprometidoSap` | Etiqueta Monetaria | **Sí** | Muestra el importe de compromisos vigentes (órdenes de compra). | Formato moneda `S/ #,##0.00`. |
| `lblMontoPlanresSap` | Etiqueta Monetaria | **Sí** | Muestra el plan de orden restante reportado por SAP. | Formato moneda `S/ #,##0.00`. |
| `lblMontoDisponibleSap` | Etiqueta Monetaria | **Sí** | Saldo disponible neto registrado en SAP WBS. | Formato moneda `S/ #,##0.00`. |
| `lblMontoTemporalProyectado` | Etiqueta Monetaria | **Sí** | Saldo proyectado incorporando margen de maniobra. | Semáforo: Verde (> 15%), Ámbar (<= 15%), Rojo (<= 0). Si nulo: `"SIN SAP"`. |
| `lblMontoMargenManiobra` | Etiqueta Monetaria | **Sí** | Holgura de margen autorizada en el sistema. | Formato moneda `S/ #,##0.00`. Si es nulo muestra `"SIN MARGEN ASIGNADO"`. |
| `bdgTipoMargen` | Badge Semántico | **Sí** | Indica la categoría operativa asignada al margen del PEP. | Badge azul (`ESTÁNDAR`), ámbar (`EXCEPCIÓN`), gris (`SIN TIPO`). |
| `icnAccionAsignarMargen` | Icono Interactivo | **No** | Abre el formulario modal para ajustar el monto de margen. | Dispara navegación hacia la funcionalidad de asignación (`HU-MAS-074`). |
| `icnAccionTipoMargen` | Icono Interactivo | **No** | Abre el formulario modal para clasificar la tipología del PEP. | Dispara navegación hacia la funcionalidad de tipificación (`HU-MAS-075`). |
| `spnCargandoMargenPep` | Indicador de Progreso | **No** | Informa el procesamiento de la consulta asíncrona. | Spinner visual sobre la grilla durante la obtención de datos. |
| `tstNotificacionMargenPep` | Notificación Toast | **No** | Despliega notificaciones de éxito o advertencias del sistema. | Toast temporal en la esquina superior derecha. |

---

## 4. Reglas de Negocio Oficiales y Mensajería del Sistema

### 4.1 Catálogo de Reglas de Negocio (SSOT)
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):**  
  Las estructuras de Margen PEP y transacciones WBS son de uso exclusivo para proyectos de inversión de capital (CAPEX). No aplican ni se vinculan a cuentas operativas de gasto corriente OPEX.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales y Saldo Proyectado con Margen):**  
  El techo de gasto disponible para autorizar órdenes de compra en Más Despliegue se calcula bajo la fórmula oficial:
  $$\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen de Maniobra}$$
  Si el monto de una orden de compra en curso supera este techo proyectado, la transacción se bloquea automáticamente y se canaliza a la Bandeja de Quiebres CAPEX.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal en Tiempo Real):**  
  Toda cotización, validación y certificación de obra en Más Despliegue consulta en tiempo real el saldo disponible proyectado del elemento PEP 1 antes de permitir transiciones de estado hacia adelante en el ciclo de vida de la obra.
* **`RN-GLO-001` (Auditoría Inmutable de Transacciones):**  
  Toda consulta almacena trazas de acceso con identificación de usuario y estampa de tiempo para auditorías de cumplimiento financiero.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):**  
  El acceso a la consola exige una sesión activa con los roles `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL` o `ROLE_ADMINISTRADOR`, y posesión del permiso de lectura correspondiente.

### 4.2 Mensajería Oficial del Sistema
* `MSG-MAS-SUC-073`: *"Métricas presupuestales y saldos SAP consultados exitosamente. Se encontraron {total} registros."*  
  *Tipo:* Notificación Informativa / Toast Verde.
* `MSG-MAS-MAR-001`: *"Su sesión ha caducado, actualizar la página."*  
  *Tipo:* Alerta de Sesión (Seguridad).
* `MSG-MAS-MAR-002`: *"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."*  
  *Tipo:* Alerta de Autorización (Seguridad).
* `MSG-MAS-ERR-073`: *"No se encontraron registros de saldos SAP para los criterios de búsqueda especificados."*  
  *Tipo:* Notificación de Búsqueda Vacía.

---

## 5. Flujo Operativo y Navegación Paso a Paso

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Acceso a la Consola de Supervisión"]
        A(["🟢 Inicio: Acceso a Margen PEP"]) --> B{"❓ ¿Sesión Activa y Permisos?"}
        B -- "No" --> C["🔴 Error: MSG-MAS-MAR-001 / 002"]
        B -- "Sí" --> D["Cargar Consola: /presupuesto/margen-pep"]
    end

    subgraph Paso2 ["Paso 2: Consolidación y Visualización de Métricas"]
        D --> E["Obtener Saldos WBS SAP + Márgenes HubLean"]
        E --> F["Calcular Saldo Proyectado = Disponible SAP + Margen"]
        F --> G["Evaluar Semáforo de Disponibilidad"]
        G --> H["Renderizar Tabla tblSaldosMargenPep"]
        H --> I["Mostrar Notificación MSG-MAS-SUC-073"]
    end

    subgraph Paso3 ["Paso 3: Búsqueda y Navegación Contextual"]
        H --> J{"❓ ¿Acción del Analista?"}
        J -- "Filtrar por PEP1 o PEP2" --> K["Digitar Código y Clic en Filtrar"]
        K --> E

        J -- "Asignar / Modificar Margen" --> L["Clic en Icono Margen: Derivar a HU-MAS-074"]
        J -- "Tipificar Categoría de Margen" --> M["Clic en Icono Tipo: Derivar a HU-MAS-075"]
    end

    H --> N(["🔴 Fin: Consulta Realizada"])
```

---

## 6. Casos de Uso y Matriz de Interacciones

### 6.1 Matriz de Casos de Uso
| Caso de Uso | Disparador | Actores | Flujo Principal | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01: Consulta General de Saldos** | Acceso a la ruta de la consola. | Analista GETEC / Supervisor Finanzas | Consulta de métricas consolidadas y despliegue en tabla paginada. | Grilla cargada con saldos, márgenes y semáforos de riesgo. |
| **CU-02: Búsqueda por Elemento PEP 1** | Ingreso de código en `txtFiltroPep1` y clic en "Filtrar". | Analista GETEC / Supervisor Finanzas | Búsqueda filtrada en backend por código PEP 1 exacto o parcial. | Grilla actualizada con las filas coincidentes. |
| **CU-03: Visualización de Elementos Sin Sincronización** | Carga de PEPs recién creados sin saldos en SAP. | Analista GETEC / Supervisor Finanzas | Identificación de valores nulos y aplicación de textos de contingencia. | Despliegue de textos "SIN PRESUPUESTO" y "SIN SAP". |
| **CU-04: Transición hacia Ajuste de Margen** | Clic en `icnAccionAsignarMargen`. | Analista GETEC / Supervisor Finanzas | Apertura del diálogo modal de configuración de margen (`HU-MAS-074`). | Modal emergente con datos del PEP seleccionado. |
| **CU-05: Transición hacia Tipificación de Margen** | Clic en `icnAccionTipoMargen`. | Analista GETEC / Supervisor Finanzas | Apertura del diálogo modal de clasificación de margen (`HU-MAS-075`). | Modal emergente para seleccionar categoría. |

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-MAS-073 @smoke @happy_path
Escenario: Consulta general exitosa de métricas financieras y saldos SAP por PEP
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y permisos de lectura está autenticado
  Cuando accede a la ruta de la consola de Margen PEP "/presupuesto/margen-pep"
  Entonces el sistema valida satisfactoriamente sus privilegios de acceso
  Y despliega la tabla "tblSaldosMargenPep" con el listado de saldos SAP y márgenes de maniobra
  Y presenta las columnas PEP, PRESUPUESTO, REAL, COMPROMETIDO, PLANRES, DISPONIBLE, DISP. PROYECTADO, MARGEN, TIPO y ACCIÓN
  Y emite la notificación informativa "MSG-MAS-SUC-073" con el recuento total de registros encontrados

@HU-MAS-073 @happy_path @filtering
Escenario: Filtrado dinámico por código de elemento PEP 1
  Dado que el usuario se encuentra visualizando la grilla de saldos
  Cuando escribe "P-2026-001" en el campo "txtFiltroPep1" y pulsa "btnFiltrarMargenPep"
  Entonces el sistema procesa la búsqueda
  Y actualiza la grilla mostrando únicamente los registros que coinciden con el criterio indicado
  Y mantiene los cálculos dinámicos de saldo proyectado conforme a la regla "RN-MAS-013"

@HU-MAS-073 @happy_path @null_values
Escenario: Formateo visual de registros sin información de SAP o sin margen asignado
  Dado que un elemento PEP 1 no cuenta aún con sincronización de saldos en SAP o no tiene margen configurado
  Cuando se renderiza su fila en la tabla "tblSaldosMargenPep"
  Entonces en la columna PRESUPUESTO se visualiza el texto "SIN PRESUPUESTO"
  Y en la columna DISPONIBLE PROYECTADO se visualiza "SIN SAP"
  Y en la columna MARGEN DE MANIOBRA se visualiza "SIN MARGEN ASIGNADO"
  Y en la columna TIPO se despliega el badge gris "SIN TIPO"

@HU-MAS-073 @negative @security
Escenario: Rechazo de acceso por sesión caducada
  Dado que la sesión de usuario ha expirado
  Cuando intenta consultar la información en la consola de Margen PEP
  Entonces el sistema bloquea la operación respondiendo HTTP 401 Unauthorized
  Y redirige hacia la pantalla de autenticación mostrando el mensaje "MSG-MAS-MAR-001"

@HU-MAS-073 @negative @authorization
Escenario: Rechazo de acceso por privilegios insuficientes
  Dado que un usuario autenticado carece del permiso para consultar Margen PEP
  Cuando intenta acceder a la consola
  Entonces el sistema intercepta la petición respondiendo HTTP 403 Forbidden
  Y despliega el mensaje de restricción "MSG-MAS-MAR-002"

@HU-MAS-073 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de saldos PEP
  Dado que el analista ingresa un código inexistente en el filtro de búsqueda
  Cuando hace clic en el botón "btnFiltrarMargenPep"
  Entonces la grilla se presenta vacía y se despliega la notificación informativa "MSG-MAS-ERR-073"
```

---

## 8. Matriz de Trazabilidad y Dependencias

| Elemento Origen | Identificador | Relación Funcional | Impacto |
| :--- | :--- | :--- | :--- |
| **Épica Padre** | `HL-134` | Marco de mantenimiento de presupuestos y enlaces operativos. | Agrupación estratégica de funcionalidades. |
| **Historia Hija / Sucesor** | `HU-MAS-074` | Asignación y Ajuste de Margen de Maniobra por PEP. | Se invoca desde el icono de acción de margen de esta consola. |
| **Historia Hija / Sucesor** | `HU-MAS-075` | Clasificación y Tipificación de Margen PEP. | Se invoca desde el icono de acción de tipo de esta consola. |
| **Proceso Antecesor** | `HU-MAS-049` | Registro y Alta de Bolsas PEP. | Provee el universo inicial de elementos PEP 1. |
| **Regla de Negocio** | `RN-MAS-010` | Exclusión presupuestaria CAPEX vs OPEX. | Limita el margen exclusivamente a elementos de inversión WBS. |
| **Regla de Negocio** | `RN-MAS-013` | Gobernanza de Bolsas y Techo Proyectado. | Determina el cálculo matemático de saldo disponible para OCs. |

---

## 9. Supuestos de Negocio y Precondiciones

1. **Sincronización SAP:** Se asume la existencia de procesos de sincronización periódica (batch o tiempo real) que actualizan las tablas de saldos WBS de SAP PS hacia la base de datos de Más Despliegue.
2. **Moneda Base:** Todas las cifras monetarias se expresan en moneda nacional (PEN - Soles) bajo el formato estándar `S/ #,##0.00`.
3. **Consistencia Operativa:** El Saldo Proyectado representa una holgura transaccional y no altera los registros contables oficiales en SAP.

---

## 10. Criterios de Calidad y Definición de Terminado (DoD Funcional)

* [x] Redacción 100% funcional sin referencias a tablas físicas, código SQL, JPA o DDL.
* [x] Nombres de controles estandarizados bajo prefijos Java/.NET (`pnl`, `txt`, `btn`, `tbl`, `lbl`, `bdg`, `icn`).
* [x] Criterios BDD Gherkin que cubren caminos felices, filtrado, valores nulos, sesiones expiradas y autorizaciones fallidas.
* [x] Trazabilidad completa con las historias de ajuste de margen (`HU-MAS-074`) y tipificación (`HU-MAS-075`).
* [x] Aislamiento del dominio Más Despliegue (`mas_despliegue`) sin contaminación cruzada.

