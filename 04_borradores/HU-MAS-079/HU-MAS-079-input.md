---
id: "HU-MAS-079"
title: "Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-SPG"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/subproyecto_pep_grafo.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-078"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-017"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mspg"
  permission_db_id: 319
  endpoint: "/mspg"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Low"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-079`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-SPG`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-079` (✅ Entregado)
* **Título de la Historia:** Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por Itemplan, PEP 2 o Grafo, y auditar en una grilla dedicada el mapeo individual de obras físicas asignadas a grafos de red en SAP PS (✅ Entregado)
* **Valor / Beneficio (Para):** Verificar la trazabilidad de imputación contable de cada Itemplan antes de la transmisión de tramas de liquidación, adendas o certificaciones a SAP ERP, garantizando que los consumos reales se carguen exactamente en el grafo de obra asignado (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:itemplan_grafo:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Pestaña de navegación `tabItemplanGrafo` con grilla paginada de alto rendimiento y filtros multicriterio en caliente.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/itemplan-grafo` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:itemplan_grafo:read')")`. Realiza consulta uniendo `itemplan_pep2_grafo` con los metadatos de obra y subproyecto. Responde HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando una obra de Planta Interna o Despliegue Móvil concluye su fase de ejecución y pasa a liquidación, HubLean debe reportar a SAP la posición PEP y el Grafo WBS donde se devenga el gasto. Esta bandeja permite supervisar qué grafo está gobernando cada Itemplan individual.
* **Paso previo en la operación:** Registro del Itemplan en `Registro Obra Pin` y vinculación a un subproyecto con matriz PEP 2 - Grafo configurada (`HU-MAS-078`).
* **Paso posterior en la operación:** Atención de adendas de edición (`HU-MAS-023`) y liquidación con emisión de certificaciones hacia SAP ERP.
* **Premisas de Estado:** Obras registradas en el sistema con Itemplan formalizado.
* 🚫 **Fuera de Alcance:**
  * Configuración de la matriz maestra de PEP 2 y Grafos (atendido en `HU-MAS-078`).
  * Edición manual arbitraria del grafo de una obra ya liquidada o cerrada.
  * Obras operativas OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`tab`, `pnl`, `lbl`, `txt`, `btn`, `tbl`, `spn`, `tst`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `tabItemplanGrafo` | Pestaña de Navegación | **Sí** | Conmuta la vista hacia la grilla de asignación Itemplan - Grafo. Dispara `tabChange`. | Despliega grilla `tblItemplanGrafo` y controles de filtrado. | ✅ Entregado |
| `pnlFiltrosItemplanGrafo` | Panel Contenedor | **Sí** | Agrupa los filtros de búsqueda por Itemplan, PEP 2 y Grafo SAP. | Tarjeta superior estilizada con layout responsivo. | ✅ Entregado |
| `txtFiltroItemplan` | Cuadro de Texto | **No** | Filtra por código de obra Itemplan. Dispara `input`, `blur`. | Formato alfanumérico (ej. `26-3510900001`). | ✅ Entregado |
| `txtFiltroItemPep2` | Cuadro de Texto | **No** | Filtra por elemento PEP 2 asignado a la obra. Dispara `input`, `blur`. | Búsqueda por coincidencia en código WBS. | ✅ Entregado |
| `txtFiltroItemGrafo` | Cuadro de Texto Numérico | **No** | Filtra por número de Grafo SAP imputado. Dispara `input`, `blur`. | Solo dígitos numéricos. | ✅ Entregado |
| `btnFiltrarItemplanGrafo` | Botón de Acción Principal | **Sí** | Dispara la consulta filtrada en base de datos. Dispara `onClick`. | Activa spinner y actualiza datos de `tblItemplanGrafo`. | ✅ Entregado |
| `btnLimpiarFiltrosItemplan` | Botón de Acción Secundaria | **No** | Restablece los filtros a valores vacíos. Dispara `onClick`. | Limpia inputs y recarga el listado completo. | ✅ Entregado |
| `tblItemplanGrafo` | Grilla de Datos (MatTable) | **Sí** | Despliega las obras y su mapeo de grafos de liquidación. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100 registros), con ordenamiento y badges. | ✅ Entregado |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número secuencial de fila. | Conteo correlativo ascendente. | ✅ Entregado |
| `lblItemplan` | Etiqueta en Fila | **Sí** | Código único de la obra en Más Despliegue. | Formato destacado monospace. | ✅ Entregado |
| `lblItemPep2` | Etiqueta en Fila | **Sí** | Código PEP 2 asociado a la obra. | Formato monospace WBS. | ✅ Entregado |
| `lblItemGrafoSap` | Etiqueta Numérica en Fila | **Sí** | Número de Grafo de Operación asignado en SAP PS. | Formato numérico destacado. | ✅ Entregado |
| `lblSubproyectoObra` | Etiqueta en Fila | **Sí** | Nombre del Subproyecto móvil contenedor. | Texto en tipografía secundaria con tooltip. | ✅ Entregado |
| `bdgEstadoObra` | Badge Semántico en Fila | **Sí** | Estado del ciclo de vida del Itemplan. | Colores semánticos (`EN OBRA`, `PRE-LIQUIDADO`, `TERMINADO`). | ✅ Entregado |
| `spnCargandoItemplanGrafo` | Indicador de Progreso | **No** | Informa el estado de consulta asíncrona de obras. | Spinner circular integrado sobre la grilla. | ✅ Entregado |
| `tstNotificacionItemplanGrafo`| Notificación Toast | **No** | Muestra mensajes flotantes informativos en pantalla. | Despliegue temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El mapeo de obras a grafos aplica con exclusividad a proyectos de inversión de capital CAPEX. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Consistencia WBS | Cada Itemplan hereda la estructura de grafo del subproyecto y bolsa a la que pertenece. | Jerarquía de Datos |
| `RN-MAS-017` | Inicialización de Correlativo Base PEP 2 (001) | La posición PEP 2 asociada al Itemplan debe mantener la nomenclatura WBS normalizada de 3 dígitos. | Integridad de Datos |
| `RN-GLO-001` | Auditoría Inmutable | Todo acceso y visualización de imputaciones queda registrado en la auditoría del sistema. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:itemplan_grafo:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-079`  
  *Texto oficial:* `"Mapeo de Itemplans a Grafos SAP consultado exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-SPG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-ERR-079`: `"No se encontraron registros de asignación Itemplan-Grafo para los criterios especificados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`tabItemplanGrafo` (Pestaña de Navegación):**
  * *Función Operativa:* Permite auditar el inventario de obras asociadas a grafos.
  * *Feedback Visual:* Marcador activo y recarga reactiva de datos.
* **`txtFiltroItemplan` (Input de Búsqueda):**
  * *Función Operativa:* Búsqueda por código de obra específico.
  * *Evento / Acción Disparadora:* `input`, `blur`, tecla `Enter`.
* **`tblItemplanGrafo` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 6 columnas el detalle de asignación:
    1. *NRO:* Contador secuencial.
    2. *ITEMPLAN:* Código oficial de la obra.
    3. *SUBPROYECTO:* Nombre del subproyecto móvil.
    4. *PEP 2:* Posición WBS secundaria.
    5. *GRAFO SAP:* Número de grafo de operación.
    6. *ESTADO OBRA:* Badge semántico de situación.
  * *Feedback Visual:* Resaltado al pasar el cursor y paginación Material.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Integrada en la consola de matriz relacional (`/presupuesto/subproyecto-pep-grafo`), bajo la pestaña "Itemplan y Grafos". Panel de filtros superior y grilla paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`itemplanGrafos = signal<ItemplanGrafo[]>([])`), control de loading y paginador estándar.
* **Flujo de Interacción:**
  1. El usuario accede a la consola y pulsa la pestaña "Itemplan y Grafos".
  2. El sistema valida el token JWT y scope RBAC, consultando el endpoint GET.
  3. La grilla `tblItemplanGrafo` se puebla con el mapeo de obras.
  4. Para localizar una obra, el usuario digita el código de Itemplan en `txtFiltroItemplan` y presiona "Filtrar".
  5. El sistema actualiza la grilla y muestra el toast `MSG-MAS-SUC-079` con el número de coincidencias.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-079 @smoke @happy_path
Escenario: Consulta general exitosa de la asignación de Itemplans a Grafos SAP
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:itemplan_grafo:read" está autenticado
  Cuando accede a la pestaña "Itemplan y Grafos" en la consola de matriz relacional
  Entonces el sistema valida los privilegios de acceso
  Y despliega la grilla "tblItemplanGrafo" con el mapeo de obras
  Y muestra las columnas NRO, ITEMPLAN, SUBPROYECTO, PEP 2, GRAFO SAP y ESTADO OBRA
  Y emite la notificación oficial "MSG-MAS-SUC-079" con el recuento total de registros

@HU-MAS-079 @happy_path @filtering
Escenario: Filtrado de asignación por código de Itemplan específico
  Dado que el operador se encuentra en la grilla de Itemplans y Grafos
  Cuando ingresa el código "26-3510900001" en "txtFiltroItemplan" y presiona "btnFiltrarItemplanGrafo"
  Entonces el sistema consulta al backend Genesis con dicho parámetro
  Y actualiza la grilla mostrando únicamente el registro de la obra "26-3510900001" con su PEP 2 y Grafo asociado

@HU-MAS-079 @negative @security
Escenario: Bloqueo de acceso por sesión caducada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar la grilla de Itemplans y Grafos
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige a la pantalla de login mostrando el mensaje oficial "MSG-MAS-SPG-001"

@HU-MAS-079 @alternative @empty
Escenario: Búsqueda sin coincidencias en el mapeo de obras
  Dado que el usuario ingresa un Itemplan inexistente en el filtro
  Cuando presiona "btnFiltrarItemplanGrafo"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-079"
```
