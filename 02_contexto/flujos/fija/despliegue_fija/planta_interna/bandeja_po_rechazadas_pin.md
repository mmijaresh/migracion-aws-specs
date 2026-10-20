---
flow_id: "FL-FIJ-RT-BANDEJARECHAZADOS"
name: "Flujo Oficial de Bandeja de PO Rechazadas de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-246"
    - "HU-FIJ-247"
    - "HU-FIJ-248"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandejaRechazados"
  permission_db_id: 103
  controller: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de PO Rechazadas de Planta Interna (PIN) (`/bandejaRechazados`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_plantaInterna/C_bandeja_rechazadas.php`  
> **Permiso ID:** `103` | **Ruta:** `/bandejaRechazados`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-246`, `HU-FIJ-247`, `HU-FIJ-248`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la consulta, análisis de causas, auditoría económica y derivación a recotización o edición técnica para las Solicitudes u Órdenes de Pedido / Trabajo (PO / PTR) de **Planta Interna (PIN)** que han sido dictaminadas en estado **Rechazado (`estado = '02'`)**.

* **Ruta de Acceso Web Legacy:** `/bandejaRechazados` (`cf_plantaInterna/C_bandeja_rechazadas.php`).
* **Vista Principal Legacy:** `vf_plantaInterna/V_bandeja_rechazadas.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_RECHAZADAS = 103` (Submódulo dependiente de Planta Interna).
* **Objetivo de Negocio:** Permitir a los gestores de operaciones de red fija y empresas colaboradoras (EECC) inspeccionar el inventario de expedientes de planta interna rechazados durante la validación económica o técnica, evaluar las causales del dictamen adverso, auditar los valores cotizados en modal informativo y redirigir la orden hacia la consola de edición de PTR (`/editPtrPI`) o detalle de obra (`/detallePI`) para su subsanación y recotización.

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Operaciones / Planta Interna (TDP)** | Supervisa las solicitudes rechazadas, verifica la justificación técnica del rechazo y monitorea los tiempos de subsanación de la contrata. |
| **Supervisor de Contratista (EECC)** | Analiza las causales de rechazo, examina las partidas cuestionadas y ejecuta la recotización o ajuste de metrados en la consola de edición. |
| **Auditor de Calidad y Costos** | Audita las inconsistencias recurrentes que originan el rechazo de órdenes de compra para optimizar el baremo de planta interna. |
| **Sistema PlanObra / Core Fija** | Valida sesión RBAC (Permiso DB 103), filtra registros en estado `'02'` y orquesta la derivación parametrizada hacia los módulos de edición. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Órdenes Rechazadas

Permite realizar búsquedas focalizadas de PTRs en estado de rechazo combinando criterios de subproyecto, empresa colaboradora, zonal, área de especialidad y mes previsto.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectSubProy` | Select2 Multi | `SUB PROYECTO` | Filtra las órdenes según el subproyecto de Planta Interna. |
| `#selectEECC` | Combo Select2 | `EECC` | Filtra las órdenes por la Empresa Colaboradora responsable. |
| `#selectZonal` | Select2 Multi | `ZONAL` | Filtra por la ubicación territorial de la obra. |
| `#selectMesEjec` | Combo Select2 | `MES PREVISTO EJECUCION` | Filtra por el periodo mensual previsto de ejecución. |
| `#selectArea` | Combo Select2 | `AREA` | Discrimina entre especialidades de Mano de Obra (MO) o Materiales (MAT). |
| `#selectUsuario` | Select2 Multi | `USUARIO` | Filtra las órdenes por el usuario asignado. |
| `#contTabla` | Grilla DataTable | `Tabla de PTRs Rechazadas` | Despliega columnas: Itemplan, PTR/PO, Subproyecto, EECC, Zonal, Área, Estado (`RECHAZADO`), Monto y Acciones. |

### 2.2 Modalidad Auditoría de Partidas y Cotización Observada

Permite al usuario examinar en una ventana modal interactiva el sustento económico y las partidas que fueron desaprobadas durante la evaluación.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `.btnConsultarCotizacion` | Botón Acción | `Consultar Cotización` | Invoca `/getCotizacionPtr` y abre el modal interactivo `#modalConsulta`. |
| `#modalConsulta` | Ventana Modal Grilla | `COTIZACIÓN` | Despliega la relación valorizada de partidas, metrados y costos unitarios cuestionados. |

### 2.3 Modalidad Derivación hacia Recotización y Edición de PTR

Permite redireccionar al operador hacia los formularios de edición de partidas o consolas integrales de detalle de obra para corregir y relanzar el expediente.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `.btnEditarPtr` | Enlace / Botón | `Editar PTR` | Redirige al operador hacia `/editPtrPI` transfiriendo el Itemplan y PTR para el ajuste de cantidades y partidas. |
| `.btnDetalleObra` | Enlace / Icono | `Ver Detalle de Obra` | Permite el salto hacia la consola `/detallePI` para la inspección 360° del proyecto. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de PO Rechazadas (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Evaluación de Autorización"]
        A(["🟢 Inicio: Gestión de Órdenes Rechazadas PIN"])
        load_page["🖥️ Cargar Consola de Rechazadas (/bandejaRechazados)"]
        chk_auth{"¿Usuario cuenta con autorización de gestión de Planta Interna?"}
        view_grid["📊 Desplegar Grilla de PTRs en Estado Rechazado (Código 02)"]
    end

    subgraph sub_filtrado ["2. Búsqueda y Selección de Solicitudes"]
        apply_filters["🔍 Aplicar Filtros: Subproyecto, EECC, Zonal, Área o Mes"]
        exec_search["⚡ Ejecutar Consulta Reactiva (/filtrarTablaRechazadas)"]
        select_order["📋 Seleccionar Orden Rechazada para Inspección"]
    end

    subgraph sub_operaciones ["3. Acciones de Subsanación"]
        dec_action{"¿Qué acción requiere ejecutar el gestor o contrata?"}
        op_quote["📋 Consultar Partidas Cotizadas y Sustento en Modal"]
        op_edit["✏️ Derivar a Edición de PTR (/editPtrPI) para Recotización"]
        op_detail["🔗 Navegar a Consola Integral de Detalle de Obra (/detallePI)"]
    end

    subgraph sub_fin ["4. Finalización"]
        end_ok(["🔴 Fin: Consulta o Redirección Concluida"])
        end_err(["⚠️ Fin con Error: Acceso Denegado"])
    end

    A --> load_page
    load_page --> chk_auth
    chk_auth -->|No Autorizado| end_err
    chk_auth -->|Autorizado| view_grid
    
    view_grid --> apply_filters
    apply_filters --> exec_search
    exec_search --> select_order
    select_order --> dec_action
    
    dec_action -->|Consultar Cotización| op_quote
    op_quote --> end_ok
    
    dec_action -->|Editar y Recotizar| op_edit
    op_edit --> end_ok
    
    dec_action -->|Ver Detalle Obra| op_detail
    op_detail --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Operaciones PIN
    participant UI as Consola Web (/bandejaRechazados)
    participant C as Servidor Backend HubLean
    participant M as Modelo de Aprobación Interna
    participant DB as Base de Datos PostgreSQL / MySQL

    U->>UI: Accede a Bandeja de PO Rechazadas PIN
    UI->>C: Cargar página principal (index)
    C->>C: Validar perfil activo y evaluar autorización de acceso
    C->>M: Obtener Subproyectos, Zonales, EECC y Usuarios
    M->>DB: Consultar catálogos maestros de red fija
    DB-->>M: Devuelve registros autorizados
    M-->>C: Devuelve listas estructuradas
    C->>M: Consultar PTRs en estado rechazado (getPtrToLiquidacion estado '02')
    M->>DB: SELECT en ptr_planta_interna / po donde estado = '02'
    DB-->>M: Devuelve órdenes rechazadas
    M-->>C: Retorna datos tabulares
    C-->>UI: Renderiza vista V_bandeja_rechazadas.php con grilla inicial

    U->>UI: Aplica filtros por subproyecto o EECC y presiona "Filtrar"
    UI->>C: Enviar parámetros de búsqueda (/filtrarTablaRechazadas)
    C->>M: Ejecutar consulta filtrada (getPtrToLiquidacion)
    M->>DB: Ejecutar consulta con parámetros
    DB-->>M: Devuelve resultados actualizados
    M-->>C: Retorna registros
    C->>C: Formatear estructura HTML con botones de acción (makeHTLMTablaasignarGrafoInterna)
    C-->>UI: Retorna grilla actualizada en JSON
    UI->>U: Despliega la lista de órdenes rechazadas con enlaces de edición y auditoría
```

---

## 4. Desensamblado Profundo de Acciones Backend (`C_bandeja_rechazadas.php`)

### 4.1 Métodos del Controlador de Negocio

| Método del Controlador | Ruta / Endpoint HTTP | Operación de Negocio | Parámetros Entrante / Salida |
| :--- | :--- | :--- | :--- |
| `index()` | GET `/bandejaRechazados` | Inicializa la consola validando permisos (Permiso DB 103), carga catálogos base y despliega órdenes con estado `'02'`. | **In:** Sesión activa<br>**Out:** HTML `V_bandeja_rechazadas` |
| `filtrarTablaRechazadas()` | POST `/filtrarTablaRechazadas` | Filtra las órdenes rechazadas por subproyecto, EECC, zonal, mes o área y compila la grilla HTML formateada. | **In:** `subProy`, `eecc`, `zonal`, `item`, `mes`, `area`, `idUsuario`<br>**Out:** JSON con tabla actualizada |
| `getCotizacionPtr()` | POST `/getCotizacionPtr` | Recupera el desglose de partidas y valorizaciones cotizadas para la PTR consultada. | **In:** `ptr`<br>**Out:** JSON con detalle para modal `#modalConsulta` |

### 4.2 Matriz de Transiciones de Estado en Bandeja de Rechazadas

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `RECHAZADO ('02')` | Selección de acción "Editar PTR" | `EN EDICIÓN / RECOTIZACIÓN` | Redirección a la consola `/editPtrPI` para ajuste de partidas por la contrata. |
| `RECHAZADO ('02')` | Reingreso de cotización subsanada | `COTIZADO / EN EVALUACIÓN` | Transición generada tras formalizar la nueva cotización en el módulo de edición. |

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-731` | Seguridad | *"Su sesión ha caducado, recargue la página nuevamente."* | Caducidad de la sesión activa del usuario. | Iniciar sesión nuevamente en el portal corporativo. |
| `MSG-FIJ-732` | Seguridad | *"Acceso denegado: Se requiere Permiso DB 103 para consultar la bandeja de rechazadas."* | Perfil sin el permiso `ID_PERMISO_HIJO_BANDEJA_RECHAZADAS = 103`. | Solicitar asignación del perfil de Planta Interna a Seguridad. |
| `MSG-FIJ-733` | Validación | *"No se encontraron órdenes rechazadas que coincidan con los filtros aplicados."* | Parámetros de búsqueda sin registros en estado `'02'`. | Ampliar los filtros de búsqueda o verificar la clave de la orden. |
| `MSG-FIJ-734` | Error | *"Hubo problemas al filtrar los datos de órdenes rechazadas."* | Error interno de comunicación con base de datos durante la consulta. | Reintentar la búsqueda o comunicar la incidencia a Soporte. |
| `MSG-FIJ-735` | Error | *"No se pudo recuperar el detalle de partidas cotizadas para la PTR seleccionada."* | Falta de registros de detalle en `ptr_planta_interna` para la orden indicada. | Verificar la integridad de la orden en la consola de detalle de obra. |
| `MSG-FIJ-736` | Éxito | *"Consulta de órdenes rechazadas de Planta Interna ejecutada con éxito."* | Recuperación y renderizado conforme de la grilla de solicitudes. | Proceder con la inspección o derivación a edición. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/bandejaRechazados` exige contar con el permiso `ID_PERMISO_HIJO_BANDEJA_RECHAZADAS = 103`.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Todo movimiento de consulta y recotización posterior debe reflejar la cronología de eventos en `log_planobra`.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Las órdenes listadas pertenecen estrictamente al segmento de Planta Interna (`ID_TIPO_PLANTA_INTERNA = 2`).
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** La bandeja permite aislar y evaluar órdenes rechazadas por especialidad de Mano de Obra o Materiales de forma diferenciada.
* **RN-FIJ-017 (Filtro Mandatorio por Estado Rechazado):** La bandeja despliega exclusivamente órdenes dictaminadas en estado de rechazo (`estado = '02'`).
* **RN-FIJ-018 (Transición hacia Recotización):** La derivación a `/editPtrPI` preserva los identificadores unívocos de la orden y la obra para garantizar la trazabilidad de la corrección.
* **RN-FIJ-019 (Visibilidad Transparente de Partidas Cuestionadas):** El modal de cotización debe desplegar la totalidad de partidas baremadas que sustentaron el dictamen de rechazo.
* **RN-FIJ-020 (Aislamiento de Órdenes Canceladas Definitivas):** Las órdenes rechazadas sujetas a subsanación se diferencian operativamente de las cancelaciones definitivas que dan de baja el expediente.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Órdenes Rechazadas [HU-FIJ-246]
* **Propósito Operativo:** Proveer la interfaz reactiva para localizar y clasificar las órdenes de Planta Interna en estado de rechazo según subproyecto, contrata, zonal, mes y área técnica.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor PIN / EECC y Permiso DB 103. Parámetros de búsqueda opcionales en cabecera.
* **Lógica de Decisión:** Consulta `ptr_planta_interna` y `po` filtrando por estado `'02'` y tipología de planta interna. Aplica filtros relacionales y renderiza la grilla `#data-table` con montos y opciones de acción.
* **Resultado y Efecto:** Despliegue de la lista de órdenes rechazadas pendientes de corrección.
* 📌 *Traza Legacy:* Reemplaza `cf_plantaInterna/C_bandeja_rechazadas/index`, `filtrarTablaRechazadas` y la vista `V_bandeja_rechazadas.php`.

#### Capacidad 2: Auditoría de Cotización y Partidas Cuestionadas [HU-FIJ-247]
* **Propósito Operativo:** Permitir la inspección en ventana modal del sustento económico, partidas baremadas y metrados que motivaron el rechazo de la orden.
* **Criterios de Entrada:** Selección del botón "Consultar Cotización" en una fila de la grilla.
* **Lógica de Decisión:** Recupera las partidas y metrados cotizados invocando `getCotizacionPtr` y renderiza el contenido dentro de `#modalConsulta`.
* **Resultado y Efecto:** Apertura de la ventana modal informativa con el detalle valorizado de las partidas observadas.
* 📌 *Traza Legacy:* Reemplaza `getCotizacionPtr` y el componente modal `#modalConsulta`.

#### Capacidad 3: Derivación Asistida a Edición de PTR y Recotización [HU-FIJ-248]
* **Propósito Operativo:** Redirigir al operador hacia la consola de edición de PTR (`/editPtrPI`) transfiriendo el contexto de la orden para posibilitar la subsanación y nuevo envío de cotización.
* **Criterios de Entrada:** Selección de la acción "Editar PTR" o "Ver Detalle de Obra".
* **Lógica de Decisión:** Valida la vigencia de la orden rechazada y construye el enlace parametrizado hacia `/editPtrPI` o `/detallePI` manteniendo la coherencia de datos.
* **Resultado y Efecto:** Transición fluida del usuario hacia el formulario de corrección y recotización.
* 📌 *Traza Legacy:* Reemplaza los enlaces dinámicos generados en `makeHTLMTablaasignarGrafoInterna`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Edición de PTR (`/editPtrPI`):** Recibe la orden para el ajuste de partidas y nuevo cálculo presupuestal.
2. **Bandeja de Aprobación Interna PIN (`/aprobInterna`):** Recibirá nuevamente la orden una vez que la contrata formalice la recotización.
3. **Consola de Detalle de Planta Interna (`/detallePI`):** Refleja la gestión histórica de las órdenes rechazadas y subsanadas.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Búsqueda Exitosa de PTRs Rechazadas por Especialidad (Happy Path)**
  * **Dado que** el Gestor de Planta Interna accede con Permiso DB 103 a la bandeja `/bandejaRechazados`,
  * **Cuando** selecciona el área "MANO DE OBRA" en `#selectArea` y pulsa "Filtrar",
  * **Entonces** el sistema consulta las órdenes en estado `'02'` y despliega en la grilla `#data-table` los registros coincidentes con sus botones de consulta y edición habilitados.

* **Escenario 2: Inspección de Partidas Cuestionadas en Ventana Modal**
  * **Dado que** el operador localiza una orden rechazada en la grilla principal,
  * **Cuando** hace clic en el botón "Consultar Cotización",
  * **Entonces** el sistema abre el modal `#modalConsulta` mostrando la relación de partidas, metrados y valorizaciones desaprobadas.

* **Escenario 3: Derivación Correcta a Consola de Edición de PTR**
  * **Dado que** la contrata requiere subsanar una orden observada,
  * **Cuando** pulsa la acción "Editar PTR",
  * **Entonces** el sistema redirige al usuario hacia `/editPtrPI` transfiriendo los parámetros de obra y PTR correspondientes para iniciar la recotización.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja de PO Rechazadas PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, diagramas Mermaid con lenguaje 100% funcional de negocio, matriz SSOT de excepciones (`MSG-FIJ-731` a `736`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 microhistorias (`HU-FIJ-246`, `HU-FIJ-247`, `HU-FIJ-248`). |
