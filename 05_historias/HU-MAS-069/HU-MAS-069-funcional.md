---
id: "HU-MAS-069-funcional"
code: "HU-MAS-069"
title: "Especificación Funcional: Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base"
status: Validado_Funcional
last_updated: "2026-11-19"
version: "1.0.0"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
author: "Carlos Alvarado"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
---

# HU-MAS-069: Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base

> **Documento:** Especificación Funcional de Detalle  
> **Sistema Destino:** Plan Obra 2.1 / HubLean / Más Despliegue  
> **Módulo:** Administrativo / Presupuesto y Finanzas OPEX  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md`)  

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal (Como / Quiero / Para)
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Acceder a una consola centralizada de administración para consultar, filtrar por descripción y fase anual, y visualizar en una grilla interactiva el catálogo maestro de Líneas OPEX base activas, disponiendo además de la descarga directa del catálogo completo en formato CSV,
* **Para:** Custodiar y auditar la parametrización de las líneas de gasto operativo corporativo que rigen la imputación presupuestaria en Más Despliegue, asegurando que contratas colaboradoras y áreas gestoras cuenten con la estructura homologada requerida para cotizaciones y órdenes de trabajo (`RN-MAS-022`).

### 1.2 Justificación de Negocio
La Línea OPEX representa el concepto primario sobre el cual se desglosan las partidas de gasto corriente operativo (Mano de Obra, Mantenimiento Preventivo y Correctivo, Adecuaciones de Infraestructura). Disponer de una consola ágil y confiable permite a los analistas financieros supervisar el universo de líneas aprobadas, filtrar rápidamente por año operativo y proveer a las empresas colaboradoras (EECC) el listado homologado para evitar cotizaciones bajo conceptos no autorizados.

---

## 2. Alcance Operativo y Contexto de Uso

### 2.1 Contexto de Uso Operativo
1. **Punto de Entrada:** El usuario autenticado navega a través del menú administrativo a la ruta `/presupuesto/linea-opex`.
2. **Interacción con la Consola:**
   - Visualiza inmediatamente la grilla con el catálogo de Líneas OPEX activas registradas en el sistema.
   - Aplica filtros combinados mediante el cuadro de búsqueda por descripción y el selector desplegable de fase anual.
   - Presiona el botón de exportación CSV para descargar el catálogo completo consolidado.
   - Dispone del botón de acción para invocar el registro de nuevas líneas (cuya funcionalidad interactiva se formaliza en `HU-MAS-070`).
3. **Punto de Salida:** Obtención del archivo descargado en el equipo local o navegación hacia otros módulos presupuestales.

### 2.2 Delimitación del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance:**
  - Consulta interactiva y visualización paginada del catálogo de Líneas OPEX activas.
  - Filtrado reactivo insensible a mayúsculas/minúsculas por coincidencia de texto en la descripción.
  - Filtrado por fase anual u opción "Todas las Fases".
  - Botón de limpieza rápida de filtros y restablecimiento del catálogo.
  - Exportación directa de la lista en formato estándar CSV delimitado por punto y coma.
  - Despliegue de badges semánticos de estado y tooltip de auditoría por fila.
* 🚫 **Fuera del Alcance:**
  - Registro interactivo unitario de nueva línea (cubierto en `HU-MAS-070`).
  - Asignación de montos presupuestarios monetarios por fase anual (cubierto en `HU-MAS-065` a `HU-MAS-068`).
  - Configuración de combinatorias contables CECO/Cuenta (cubierto en `HU-MAS-058` a `HU-MAS-060`).
  - Obras y proyectos de inversión de capital CAPEX.

---

## 3. Matriz de Componentes de Interfaz y Comportamiento UI

> Todos los identificadores de control se adhieren a la nomenclatura canónica de prefijos (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `spn`, `tst`, `bdg`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
| :--- | :---: | :---: | :--- | :--- |
| `pnlFiltrosLineaOpex` | Panel Contenedor | **Sí** | Agrupa los controles de filtrado y acciones superiores. | Tarjeta elevada con distribución responsiva en dos filas. |
| `txtFiltroDescripcion` | Cuadro de Texto | **No** | Búsqueda por coincidencia en la descripción de la línea. Eventos `input`, `blur`. | Texto libre con botón de borrado rápido (*clear icon*). Insensible a mayúsculas. |
| `cboFiltroFase` | Selector Desplegable | **No** | Filtra por año operativo asociado. Evento `selectionChange`. | Muestra fases activas (ej. 2024, 2025, 2026) y opción *"Todas las Fases"*. |
| `btnFiltrarLineaOpex` | Botón Primario | **Sí** | Dispara la consulta filtrada. Evento `onClick`. | Activa spinner de carga y refresca los datos de la grilla. |
| `btnLimpiarFiltros` | Botón Secundario | **No** | Restaura filtros a valores por defecto. Evento `onClick`. | Limpia el cuadro de texto y restablece el selector de fase. |
| `btnAbrirModalAddLineaOpex` | Botón Acción Modal | **No** | Abre diálogo de alta de nueva línea. Evento `onClick`. | Visible para usuarios con permisos de creación (`HU-MAS-070`). |
| `btnExportarCsvLineaOpex` | Botón Exportación | **No** | Descarga el archivo `LineaOpex.csv`. Evento `onClick`. | Deshabilita temporalmente el botón durante la descarga y emite toast de confirmación. |
| `tblLineasOpex` | Grilla de Datos | **Sí** | Despliega las líneas OPEX base registradas. | Paginación reactiva (10, 25, 50, 100) y ordenamiento por columnas. |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Correlativo ordinal (`NRO`). | Secuencia numérica ascendente calculada en cliente. |
| `lblDescripcionLineaOpex` | Etiqueta en Fila | **Sí** | Denominación descriptiva de la Línea OPEX. | Tipografía destacada con truncamiento elíptico en anchos reducidos. |
| `lblFaseLineaOpex` | Etiqueta en Fila | **Sí** | Año fiscal o fase operativa. | Formato numérico de 4 dígitos (ej. `2026`). |
| `bdgEstadoLineaOpex` | Badge Semántico | **Sí** | Señalizador de estado operativo. | Badge verde para `ACTIVO` (1) o gris para `INACTIVO` (0). |
| `icnAccionVerDetalle` | Icono Interactivo | **No** | Muestra datos de auditoría del registro. Evento `onClick`. | Tooltip con identificador de usuario creador y fecha de registro. |
| `spnCargandoLineasOpex` | Indicador de Carga | **No** | Informa el estado de consulta asíncrona. | Spinner circular superpuesto en la grilla durante peticiones. |
| `tstNotificacionLineaOpex` | Notificación Toast | **No** | Notifica resultados de búsqueda o descarga. | Toast emergente en esquina superior derecha. |

---

## 4. Reglas de Negocio Oficiales y Mensajería de Error

### 4.1 Catálogo Oficial de Reglas Aplicables

1. **`RN-MAS-010` — Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:**
   - El catálogo de Líneas OPEX gobierna estrictamente partidas de gasto corriente operativo. No debe asociarse a proyectos capitalizables ni elementos PEP.
2. **`RN-MAS-022` — Validación Presupuestal OPEX y Raíz Jerárquica:**
   - Cada Línea OPEX base constituye el registro primario obligatorio requerido para la apertura de techos presupuestarios anuales y la parametrización de subproyectos.
3. **`RN-GLO-001` — Auditoría Inmutable y Registro de Trazabilidad:**
   - La visualización y exportación de líneas preserva la autoría original (`id_usuario_registro`) y timestamp del servidor.
4. **`RN-GLO-002` — Prerrequisito de Autenticación y Rol Activo:**
   - Exige sesión activa y posesión del scope `mas_despliegue:presupuesto:linea_opex:read` respaldado en roles autorizados (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`).

### 4.2 Matriz de Mensajería Oficial (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Comportamiento en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-SUC-069` | Éxito | *"Catálogo de Líneas OPEX consultado exitosamente. Se encontraron {total} registros."* | Notificación Toast verde al completar la consulta con datos. |
| `MSG-MAS-LIN-001` | Error Seguridad | *"Su sesión ha expirado, ingrese nuevamente."* | Modal de alerta y redirección automática a la pantalla de login. |
| `MSG-MAS-LIN-002` | Error Autorización | *"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX."* | Pantalla de bloqueo con código HTTP 403 Forbidden. |
| `MSG-MAS-ERR-069` | Informativo | *"No se encontraron Líneas OPEX para los criterios de búsqueda especificados."* | Mensaje vacío en grilla con sugerencia de limpiar filtros. |
| `MSG-MAS-EXP-069` | Éxito Descarga | *"Archivo de catálogo de Líneas OPEX generado y descargado exitosamente."* | Notificación Toast azul tras iniciar la descarga del archivo CSV. |

---

## 5. Flujo Operativo y Diagrama de Navegación de Usuario

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Privilegios"]
        start_node(["🟢 Inicio: Acceso a /presupuesto/linea-opex"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> show_err_auth["🔴 Alerta MSG-MAS-LIN-001: Sesión Expirada"]
        show_err_auth --> redirect_login["🚪 Redirigir a Login"]
        check_auth -- "Sí" --> check_scope{"❓ ¿Posee scope linea_opex:read?"}
        check_scope -- "No" --> show_err_scope["🔴 Alerta MSG-MAS-LIN-002: Acceso Denegado (403)"]
        show_err_scope --> redirect_login
        check_scope -- "Sí" --> load_console["📋 Cargar Consola: Renderizar pnlFiltrosLineaOpex y tblLineasOpex"]
    end

    subgraph S2 ["2. Consulta y Filtrado Interactivo"]
        load_console --> user_action{"❓ ¿Acción Solicitada?"}
        user_action -- "Filtrar por texto / fase" --> apply_filters["📝 Ingresar texto en txtFiltroDescripcion o seleccionar cboFiltroFase"]
        apply_filters --> click_filter["👆 Clic en btnFiltrarLineaOpex"]
        click_filter --> query_backend["⚙️ Consulta asíncrona al backend con criterios"]
        query_backend --> check_results{"❓ ¿Se encontraron registros?"}
        check_results -- "No" --> show_empty["ℹ️ Mensaje MSG-MAS-ERR-069: Sin coincidencias"]
        show_empty --> load_console
        check_results -- "Sí" --> render_grid["📊 Actualizar tblLineasOpex con datos"]
        render_grid --> show_toast_success["🎉 Desplegar MSG-MAS-SUC-069"]
        show_toast_success --> load_console

        user_action -- "Limpiar Filtros" --> click_clear["👆 Clic en btnLimpiarFiltros"]
        click_clear --> reset_inputs["🔄 Restaurar campos de filtro a valores iniciales"]
        reset_inputs --> load_console
    end

    subgraph S3 ["3. Exportación y Salida"]
        user_action -- "Descargar CSV" --> click_export["📥 Clic en btnExportarCsvLineaOpex"]
        click_export --> download_csv["⚙️ Iniciar descarga de LineaOpex.csv"]
        download_csv --> show_toast_exp["🎉 Notificación MSG-MAS-EXP-069"]
        show_toast_exp --> end_node(["🔴 Fin: Operación Concluida"])
    end
```

---

## 6. Prototipos de Pantalla y Estados de Interfaz To-Be

### 6.1 Barra Superior y Panel de Filtros (`pnlFiltrosLineaOpex`)
* **Breadcrumb:** `Inicio > Módulos Administrativos > Presupuesto > Catálogo de Líneas OPEX`.
* **Botones de Cabecera:**
  - Botón verde/azul `+ Agregar Línea OPEX` (`btnAbrirModalAddLineaOpex`).
  - Botón blanco con borde `Descargar CSV` (`btnExportarCsvLineaOpex`).
* **Controles de Filtrado:**
  - Campo de texto `Buscar por descripción...` (`txtFiltroDescripcion`).
  - Desplegable `Fase Anual` con opciones: *Todas*, *2024*, *2025*, *2026* (`cboFiltroFase`).
  - Botón primario `Filtrar` (`btnFiltrarLineaOpex`) y botón secundario `Limpiar` (`btnLimpiarFiltros`).

### 6.2 Grilla Principal de Datos (`tblLineasOpex`)
* **Columnas:**
  1. `NRO`: Correlativo (1, 2, 3...).
  2. `LÍNEA OPEX`: Denominación en texto destacado (ej. *"ENERGIA Y CLIMA LIMA"*, *"TRANSMISION Y FIBRA"*).
  3. `FASE`: Año fiscal de imputación (ej. `2026`).
  4. `ESTADO`: Badge en verde `ACTIVO`.
  5. `ACCIÓN`: Botón icono de información que despliega un tooltip con: *"Creado por: calvarado | Fecha: 2026-01-15 10:30 UTC"*.
* **Paginador Inferior:** Selector de tamaño de página (10, 25, 50 registros) y botones de navegación.

### 6.3 Estado Vacío (Empty State)
* Cuando la búsqueda no arroja coincidencias: gráfico de lupa neutro, título *"No se encontraron resultados"* y mensaje `"No se encontraron Líneas OPEX para los criterios de búsqueda especificados."` con botón directo para limpiar filtros.

---

## 7. Casos de Uso y Escenarios Operativos Detallados

### 7.1 Caso de Uso CU-01: Consulta General al Iniciar Jornada (Happy Path)
* **Actor:** Analista GETEC.
* **Precondición:** Usuario autenticado con rol y scope autorizados.
* **Flujo Principal:**
  1. El analista accede a `/presupuesto/linea-opex`.
  2. La pantalla carga automáticamente las 25 primeras líneas OPEX activas ordenadas alfabéticamente.
  3. El sistema muestra la notificación toast `MSG-MAS-SUC-069` indicando el total de líneas registradas.
  4. El analista visualiza los nombres y fases de cada línea para verificar su vigencia.

### 7.2 Caso de Uso CU-02: Búsqueda Específica por Denominación y Fase
* **Actor:** Supervisor Financiero.
* **Escenario:** El supervisor necesita revisar las líneas de transmisión asociadas al año 2026.
* **Flujo:**
  1. Ingresa el texto *"FIBRA"* en `txtFiltroDescripcion`.
  2. Selecciona *"2026"* en `cboFiltroFase`.
  3. Pulsa `btnFiltrarLineaOpex`.
  4. La grilla se refresca en menos de 200 ms mostrando únicamente las 3 líneas que cumplen ambos criterios.

### 7.3 Caso de Uso CU-03: Descarga de Catálogo para Contratas Colaboradoras
* **Actor:** Gestor Integratel.
* **Escenario:** El gestor necesita entregar a la contrata colaboradora el listado homologado de conceptos de gasto.
* **Flujo:**
  1. Hace clic en `btnExportarCsvLineaOpex`.
  2. El navegador descarga inmediatamente el archivo `LineaOpex.csv`.
  3. El sistema despliega el toast `MSG-MAS-EXP-069`.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-069 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo maestro de Líneas OPEX Base
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex"
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblLineasOpex" con el catálogo de líneas OPEX activas
  Y muestra las columnas NRO, LÍNEA OPEX, FASE, ESTADO y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-069" con el total de registros recuperados

@HU-MAS-069 @happy_path @filtering
Escenario: Filtrado de Líneas OPEX por descripción y fase anual
  Dado que el usuario se encuentra en la consola de Líneas OPEX
  Cuando ingresa "MANTENIMIENTO" en "txtFiltroDescripcion", selecciona "2026" en "cboFiltroFase" y presiona "btnFiltrarLineaOpex"
  Entonces el sistema transmite los criterios al backend Genesis
  Y actualiza la grilla mostrando únicamente los registros que contengan "MANTENIMIENTO" en su descripción correspondientes a la fase 2026

@HU-MAS-069 @happy_path @export
Escenario: Exportación exitosa del catálogo de Líneas OPEX en formato CSV
  Dado que el usuario visualiza el catálogo de Líneas OPEX en la grilla
  Cuando presiona el botón "btnExportarCsvLineaOpex"
  Entonces el sistema solicita la generación del archivo al endpoint correspondiente
  Y genera el archivo de descarga "LineaOpex.csv" con las columnas ID_LINEA_OPEX, DESCRIPCION, FASE y ESTADO
  Y despliega la notificación toast "MSG-MAS-EXP-069"

@HU-MAS-069 @negative @security
Escenario: Bloqueo de acceso a usuario no autenticado o con sesión expirada
  Dado que la sesión del usuario ha caducado
  Cuando intenta acceder o interactuar con la consola de Líneas OPEX
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login mostrando el mensaje oficial "MSG-MAS-LIN-001"

@HU-MAS-069 @negative @authorization
Escenario: Bloqueo de acceso por falta de permisos requeridos
  Dado que un usuario autenticado no cuenta con el rol o scope para administrar Líneas OPEX
  Cuando intenta ingresar a la ruta "/presupuesto/linea-opex"
  Entonces el sistema intercepta la navegación con código HTTP 403 Forbidden
  Y bloquea el despliegue de la interfaz mostrando el mensaje oficial "MSG-MAS-LIN-002"

@HU-MAS-069 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de Líneas OPEX
  Dado que el usuario ingresa un término de búsqueda inexistente en el filtro
  Cuando presiona "btnFiltrarLineaOpex"
  Entonces la grilla se visualiza sin filas y despliega el mensaje informativo "MSG-MAS-ERR-069"
```

---

## 9. Dependencias Funcionales y Trazabilidad de Procesos

* **Historias Antecesoras / Prerrequisitos:** Ninguna (esta historia constituye la raíz maestra del catálogo).
* **Historias Sucesoras / Vinculadas:**
  - `HU-MAS-070`: Registro Unitario Interactivo de Nueva Línea OPEX Base (modal disparado desde esta consola).
  - `HU-MAS-065`: Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual (utiliza estas líneas como base).
  - `HU-MAS-061`: Mantenimiento y Configuración de Enlaces Subproyecto - Línea OPEX (enlaza estas líneas a subproyectos).
* **Trazabilidad Macro:** Épica `HL-134` (Mantenimiento de Presupuestos OPEX) en `02_contexto/matrices/matriz_mas_despliegue.csv`.

---

## 10. Métricas de Éxito y Quality Gates Funcionales

1. **Latencia Operativa:** Tiempo de carga y renderizado de la grilla inferior a 300 ms en redes corporativas estándar.
2. **Disponibilidad del Catálogo:** 100% de consistencia entre los registros visualizados y las líneas habilitadas para cotización en obras móviles.
3. **Usabilidad y Accesibilidad:** Navegabilidad por teclado completa en la grilla y contraste tipográfico conforme a WCAG 2.1 AA.

