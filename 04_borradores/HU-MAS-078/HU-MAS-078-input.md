---
id: "HU-MAS-078"
title: "Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-SPG"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/subproyecto_pep_grafo.md"
parent_epic: "HL-134"
prerequisites: []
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
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Form Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-078`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-SPG`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-078` (✅ Entregado)
* **Título de la Historia:** Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una grilla tabular interactiva la matriz relacional entre elementos PEP 2 y números de Grafo de Operación SAP WBS, disponer de la vista de parametrización PEP 1 por subproyecto, y registrar o actualizar las vinculaciones mediante un diálogo modal (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la correcta alineación entre la estructura técnica de subproyectos y la estructura de grafos de red en SAP PS, asegurando que las órdenes de compra emitidas sobre obras móviles se liquiden en la operación exacta correspondiente (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura y Consulta:** `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
  * **Escritura y Mantenimiento:** `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:pep_grafo:read` (para consulta) y `mas_despliegue:presupuesto:pep_grafo:write` (para alta y edición).
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Pestaña principal `tabPepGrafo` y pestaña complementaria `tabPep1Subproyecto` protegidas por directivas `*hasPermission`. Modal reactivo `mdlAddPepGrafo` con validaciones de formato WBS y numérico de grafo.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `/api/v1/mas-despliegue/presupuesto/pep-grafo` (GET, POST, PUT) protegidos con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_grafo:read')")` y `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_grafo:write')")`. Valida existencia y unicidad de la tupla en `pep2_grafo`. Responde HTTP 409 Conflict si la relación ya existe y HTTP 400 ante formatos inválidos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos móviles de Más Despliegue (**CAPEX**), cada subproyecto requiere una posición de inversión de nivel 2 (**PEP 2**) vinculada a un número de **Grafo de Operación** de SAP PS para canalizar costos y materiales en el ERP corporativo. Esta consola permite al gestor de despliegue y a finanzas configurar y custodiar este enlace maestro.
* **Paso previo en la operación:** Creación del elemento PEP 1 en SAP y parametrización del subproyecto móvil.
* **Paso posterior en la operación:** Asignación automática o manual de Itemplans a grafos para liquidación de compras (`HU-MAS-079`) y emisión de órdenes de compra.
* **Premisas de Estado:** Registros activos en `pep2_grafo` y `pep1_subpro`.
* 🚫 **Fuera de Alcance:**
  * Supervisión individual de obras e Itemplans asignados (atendido en `HU-MAS-079`).
  * Modificación de grafos directamente en SAP ERP.
  * Presupuestos operativos OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `tab`, `lbl`, `txt`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `tabPepGrafo` | Pestaña de Navegación | **Sí** | Conmuta la vista a la matriz de relaciones PEP 2 - Grafo SAP. Dispara `tabChange`. | Despliega grilla `tblPepGrafo` y controles de filtrado. | ✅ Entregado |
| `pnlFiltrosPepGrafo` | Panel Contenedor | **Sí** | Agrupa los filtros de búsqueda superior y botón de alta. | Tarjeta superior con elevación y layout responsivo. | ✅ Entregado |
| `txtFiltroPep2` | Cuadro de Texto | **No** | Filtra por código de elemento PEP 2 WBS. Dispara `input`, `blur`. | Búsqueda por coincidencia alfanumérica. | ✅ Entregado |
| `txtFiltroGrafoSap` | Cuadro de Texto Numérico | **No** | Filtra por número de Grafo de Operación SAP. Dispara `input`, `blur`. | Solo números; busca coincidencias de grafo. | ✅ Entregado |
| `btnFiltrarPepGrafo` | Botón de Acción Principal | **Sí** | Dispara la consulta filtrada en base de datos. Dispara `onClick`. | Activa spinner de carga y refresca `tblPepGrafo`. | ✅ Entregado |
| `btnLimpiarFiltrosPepGrafo` | Botón de Acción Secundaria | **No** | Restablece los filtros a valores iniciales. Dispara `onClick`. | Limpia campos y recarga listado completo. | ✅ Entregado |
| `btnAbrirModalAddPepGrafo` | Botón de Acción Modal | **No** | Abre el diálogo `#modalAddPepGrafo` en modo creación. Dispara `onClick`. | Visible para usuarios con permisos de escritura. | ✅ Entregado |
| `tblPepGrafo` | Grilla de Datos (MatTable) | **Sí** | Despliega las relaciones PEP 2 y Grafo SAP registradas. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50 registros) con ordenamiento por cabeceras. | ✅ Entregado |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número secuencial ordinal de fila. | Conteo correlativo ascendente. | ✅ Entregado |
| `lblPep2` | Etiqueta en Fila | **Sí** | Código de la posición PEP 2 WBS. | Tipografía destacada monospace (ej. `P-2026-001-01-001`). | ✅ Entregado |
| `lblGrafoSap` | Etiqueta Numérica en Fila | **Sí** | Número de Grafo de Operación registrado en SAP PS. | Formato numérico destacado (ej. `400012345`). | ✅ Entregado |
| `icnEditarPepGrafo` | Icono Interactivo en Fila | **No** | Abre el modal en modo edición (`flgAction = 2`). Dispara `onClick`. | Carga datos de la fila en `frmAddPepGrafo`. | ✅ Entregado |
| `tabPep1Subproyecto` | Pestaña de Navegación | **No** | Conmuta a la auditoría de PEP 1 por Subproyecto (`pep1_subpro`). Dispara `tabChange`. | Despliega grilla `tblPep1Subproyecto`. | ✅ Entregado |
| `tblPep1Subproyecto` | Grilla de Datos (MatTable) | **No** | Despliega la correspondencia PEP 1 por área y estación. | Columnas: `SUBPROYECTO`, `ESTACION`, `AREA`, `PEP 1`, `FASE`. | ✅ Entregado |
| `mdlAddPepGrafo` | Diálogo Modal (MatDialog) | **Sí** | Ventana modal para vincular o actualizar un PEP 2 y Grafo SAP. | Bloquea backdrop; cierre mediante Cancelar o Escape. | ✅ Entregado |
| `frmAddPepGrafo` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones del enlace. | Inválido hasta ingresar PEP 2 y Grafo SAP válidos. | ✅ Entregado |
| `txtModalPep2` | Entrada de Texto en Modal | **Sí** | Captura el código PEP 2 WBS. Dispara `input`, `blur`. | Alfanumérico, valida formato WBS con 3 dígitos finales (`RN-MAS-017`). | ✅ Entregado |
| `txtModalGrafoSap` | Entrada Numérica en Modal | **Sí** | Captura el número de Grafo de Operación SAP. Dispara `input`, `blur`. | Solo números, longitud de 6 a 12 dígitos, obligatorio. | ✅ Entregado |
| `dlgConfirmarPepGrafo` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita al operador antes de guardar. | Mensaje `MSG-MAS-CNF-078` con botones "Aceptar" y "Cancelar". | ✅ Entregado |
| `btnGuardarPepGrafo` | Botón de Acción en Modal | **Sí** | Dispara confirmación y transmite la petición al backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado. | ✅ Entregado |
| `btnCancelarPepGrafo` | Botón de Descarte en Modal | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Descarta cambios y restaura vista previa. | ✅ Entregado |
| `spnCargandoPepGrafo` | Indicador de Progreso | **No** | Informa el estado de consulta o persistencia asíncrona. | Spinner integrado sobre la grilla o botón modal. | ✅ Entregado |
| `tstNotificacionPepGrafo`| Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o fallidas. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La matriz de PEPs y Grafos gobierna exclusivamente obras de capitalización CAPEX con estructura WBS en SAP PS. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Estructuras WBS | El elemento PEP 2 debe subordinarse a un PEP 1 contenedor válido y activo. | Jerarquía Presupuestal |
| `RN-MAS-017` | Inicialización del Correlativo Base PEP 2 (001) | La terminación del correlativo de la posición PEP 2 debe respetar estrictamente el formato numérico de tres dígitos con relleno de ceros a la izquierda (ej. `001`, `002`), garantizando integridad en SAP PS. | Integridad de Formato Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo registro o actualización en `pep2_grafo` persiste `id_usuario_registro` y timestamp del servidor. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión de los scopes `mas_despliegue:presupuesto:pep_grafo:read` o `:write` según la acción. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-078`  
  *Texto oficial:* `"Relación PEP 2 y Grafo SAP registrada/actualizada exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-078`  
  *Texto oficial:* `"¿Está seguro de asociar el elemento PEP 2 {pep2} al Grafo SAP {grafo}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-SPG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-SPG-002`: `"Error al consultar la matriz de Subproyectos, PEPs y Grafos."`
  * `MSG-MAS-ERR-078`: `"El código PEP 2 debe cumplir con el formato oficial WBS y el Grafo SAP debe ser numérico."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`tabPepGrafo` (Pestaña Principal):**
  * *Función Operativa:* Presenta la matriz de posiciones secundarias de inversión vinculadas a grafos.
  * *Feedback Visual:* Subrayado activo y actualización automática de grilla.
* **`txtFiltroPep2` y `txtFiltroGrafoSap` (Campos de Entrada):**
  * *Función Operativa:* Permiten acotar la grilla buscando por posición WBS o número de operación SAP.
  * *Validación:* Restricción de caracteres numéricos en el filtro de grafo.
* **`btnAbrirModalAddPepGrafo` (Botón de Acción Modal):**
  * *Función Operativa:* Abre `mdlAddPepGrafo` con formulario en blanco en modo creación.
  * *Feedback Visual:* Modal centrado con foco en `txtModalPep2`.
* **`tblPepGrafo` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 4 columnas la relación maestro PEP 2 - Grafo:
    1. *NRO:* Contador secuencial.
    2. *PEP 2:* Código de la posición secundaria WBS.
    3. *GRAFO SAP:* Número de grafo de operación.
    4. *ACCIÓN:* Icono interactivo `icnEditarPepGrafo`.
* **`mdlAddPepGrafo` (Diálogo Modal):**
  * *Función Operativa:* Formulario para crear o actualizar el enlace entre el PEP 2 y el Grafo SAP.
  * *Comportamiento:* Si es creación, ambos campos están editables; si es edición, `txtModalPep2` se presenta de solo lectura.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con breadcrumb (`Inicio > Presupuesto > Matriz Subproyecto, PEP y Grafo`), contenedor de pestañas para alternar entre "PEP 2 y Grafos" y "PEP 1 por Subproyecto", barra de filtros horizontal y tabla paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`pepGrafos = signal<PepGrafo[]>([])`), control de loading y paginador estándar.
* **Flujo de Interacción:**
  1. El usuario accede a `/presupuesto/subproyecto-pep-grafo`.
  2. El sistema valida el token JWT y scope RBAC, consultando el endpoint GET.
  3. La grilla `tblPepGrafo` se puebla con los registros vigentes de `pep2_grafo`.
  4. Para dar de alta un nuevo enlace, pulsa "Vincular PEP 2 a Grafo". Se abre `mdlAddPepGrafo`.
  5. Completa el código PEP 2 y el número de Grafo SAP, y presiona "Guardar".
  6. Al confirmar en el diálogo `dlgConfirmarPepGrafo`, el backend valida la no duplicidad y el formato WBS (`RN-MAS-017`).
  7. Si es válido, persiste en `pep2_grafo`, cierra el modal, muestra el toast `MSG-MAS-SUC-078` y actualiza la grilla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-078 @smoke @happy_path
Escenario: Consulta general exitosa de la matriz PEP 2 y Grafo SAP
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_grafo:read" está autenticado
  Cuando accede a la ruta "/presupuesto/subproyecto-pep-grafo"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblPepGrafo" con las asociaciones vigentes
  Y muestra las columnas NRO, PEP 2, GRAFO SAP y ACCIÓN

@HU-MAS-078 @happy_path @create
Escenario: Registro exitoso de nueva relación PEP 2 y Grafo de Operación SAP
  Dado que el operador abrió el modal "mdlAddPepGrafo" en modo creación
  Cuando ingresa el código "P-2026-001-01-001" en "txtModalPep2"
  Y escribe el número de grafo "4000889911" en "txtModalGrafoSap"
  Y presiona el botón "btnGuardarPepGrafo"
  Y confirma la operación en el diálogo "dlgConfirmarPepGrafo"
  Entonces el sistema valida el formato de 3 dígitos del correlativo PEP 2 según "RN-MAS-017"
  Y persiste el registro en la entidad "pep2_grafo"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-078"
  Y actualiza la grilla reflejando la nueva asociación registrada

@HU-MAS-078 @happy_path @update
Escenario: Actualización de número de Grafo SAP para un PEP 2 existente
  Dado que existe una asociación para el PEP 2 "P-2026-001-01-001" con grafo "4000111122"
  Cuando el operador pulsa el icono de edición en dicha fila
  Entonces se abre el modal "mdlAddPepGrafo" mostrando el PEP 2 en modo solo lectura
  Cuando actualiza el número de grafo a "4000999988" y confirma el formulario
  Entonces el sistema actualiza el registro en "pep2_grafo"
  Y cierra el modal y despliega la confirmación "MSG-MAS-SUC-078"
  Y la grilla muestra el nuevo número de grafo actualizado

@HU-MAS-078 @negative @validation
Escenario: Validación de formato estricto de correlativo PEP 2
  Dado que el usuario tiene abierto el formulario en el modal "mdlAddPepGrafo"
  Cuando ingresa un código PEP 2 que no termina en 3 dígitos numéricos o deja el grafo vacío
  Entonces el formulario marca los campos como inválidos
  Y muestra la alerta reactiva "MSG-MAS-ERR-078"
  Y el botón "btnGuardarPepGrafo" permanece deshabilitado

@HU-MAS-078 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin guardar cambios
  Dado que el operador ingresó datos en el modal de asociación
  Cuando presiona el botón "btnCancelarPepGrafo" o la tecla Escape
  Entonces el diálogo se cierra inmediatamente
  Y la base de datos no sufre alteraciones
```
