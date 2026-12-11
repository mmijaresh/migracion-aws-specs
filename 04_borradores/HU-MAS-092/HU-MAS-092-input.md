---
id: "HU-MAS-092"
title: "Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  endpoint: "/SolicitudOcBolsa/listar"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Filter Form / Dynamic Badges)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-092`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-092` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Gestor Móvil Telefónica (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a una bandeja especializada para filtrar y consultar exclusivamente el universo de solicitudes de Orden de Compra en modalidad Grupal / Bolsa retenidas en quiebre presupuestal o administrativo (`flg_quiebre = 1`), visualizando de manera inmediata los motivos, justificaciones, fechas de desvío y métricas financieras de cada bolsa. (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar oportunamente las contingencias presupuestarias que impiden el avance hacia compras formales en SAP ERP, priorizando las bolsas con déficit de fondos para su regularización económica y posterior liberación transaccional. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_SUPERVISOR_FINANZAS` (Permiso Legacy DB ID `453`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`, `custom:permiso_quiebres_oc == "true"`.
* **Comportamiento en Frontend (Angular 18+):** 
  * Vista protegida mediante guardia de enrutamiento `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:solicitud_oc_grupal:quiebre:read`.
  * La opción de menú "Bandeja Quiebres OC Grupal" se renderiza condicionalmente con directiva `*hasPermission="'mas_despliegue:solicitud_oc_grupal:quiebre:read'"`. Si el usuario carece del permiso, no se despliega el menú y el acceso por URL directa redirige a la pantalla de login con advertencia visual (`MSG-MAS-OCG-003`).
* **Comportamiento en Backend (Spring Boot 3):**
  * Endpoint `POST /api/v1/solicitudes-oc-bolsa/quiebres/search` protegido con anotación:
    `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre:read')")`.
  * Retorno de código HTTP `403 Forbidden` ante tokens no autorizados.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el despliegue de obras móviles y planta interna de Más Despliegue, cuando una solicitud de Orden de Compra en modalidad Grupal (Bolsa) es enviada a quiebre preventivo desde la Bandeja Regular (`HU-MAS-091`) debido a falta de saldo en elementos PEP (CAPEX) o insuficiencia en la combinatoria CECO/Cuenta/Línea OPEX (OPEX), la solicitud se desvía fijando `flg_quiebre = 1`. Esta bandeja permite al equipo financiero de GETEC inspeccionar centralizadamente todas las solicitudes en esta condición. (✅ Entregado)
* **Paso previo en la operación:** El gestor de obra detectó una contingencia presupuestaria o administrativa en la Bandeja Regular y ejecutó la acción "Enviar a Quiebre" (`HU-MAS-091`), registrando causal y comentario. (✅ Entregado)
* **Paso posterior en la operación:** El analista financiero de GETEC audita la composición de obras hijas (`HU-MAS-093`), gestiona la ampliación de fondos con Finanzas y procede con el dictamen de liberación transaccional (`HU-MAS-094`). (✅ Entregado)
* **Premisas de Estado:**
  * La solicitud debe tener activa la condición `flg_quiebre = 1` en `planobra_bolsa`. (✅ Entregado)
  * El usuario debe contar con privilegios RBAC asignados para el módulo de quiebres grupales. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El desglose modal de obras hijas subordinadas (gobernado por `HU-MAS-093`).
  * La ejecución transaccional de liberación del quiebre (gobernada por `HU-MAS-094`).
  * La atención o emisión formal de OC ante SAP ERP (gobernada por `HU-MAS-086`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosQuiebre` | Panel Contenedor (`mat-card`) | **Sí** | Agrupa los criterios de filtrado superior de la bandeja de quiebres. | Estructura responsiva con diseño CSS Grid/Flexbox; incluye título y botones de acción. | ✅ Entregado |
| `txtFiltroSolicitud` | Cuadro de Texto (`mat-input`) | No | Captura código correlativo de solicitud en quiebre para búsqueda exacta. | Alfanumérico, máx. 14 caracteres. Limpia caracteres especiales en evento `(input)`. | ✅ Entregado |
| `txtFiltroIpBolsa` | Cuadro de Texto (`mat-input`) | No | Captura código de Itemplan Grupal para acotar la consulta. | Alfanumérico, longitud máxima 12 caracteres. | ✅ Entregado |
| `cboFiltroEstado` | Selector Desplegable (`mat-select`) | No | Permite filtrar por estado de solicitud. | Carga asíncrona de estados. Por defecto preselecciona "Todos los Estados en Quiebre". | ✅ Entregado |
| `btnBuscarQuiebres` | Botón de Acción (`mat-flat-button`) | **Sí** | Dispara la consulta paginada de solicitudes forzando `flg_quiebre: 1` en `(click)`. | Deshabilita el formulario y activa `spnCargaBandeja` durante la invocación HTTP. | ✅ Entregado |
| `btnLimpiarFiltros` | Botón de Acción (`mat-stroked-button`) | No | Restablece los filtros a sus valores predeterminados en `(click)`. | Resetea el `FormGroup` reactivo y ejecuta recarga limpia de la primera página. | ✅ Entregado |
| `tblBandejaQuiebres` | Grilla DataTable (`mat-table`) | **Sí** | Visualiza el dataset paginado de solicitudes grupales retenidas en quiebre. | Paginación serverSide (10, 25, 50 reg), ordenamiento por columnas y renderizado reactivo. | ✅ Entregado |
| `tblColAcciones` | Contenedor de Acciones en Celda | **Sí** | Agrupa botones interactivos por cada fila de solicitud. | Contiene `btnLiberarFila`, `btnVerHijosFila` y `btnVerLogFila`. | ✅ Entregado |
| `btnLiberarFila` | Botón Icono (`mat-icon-button`) | **Sí** | Inicia el flujo resolutivo de liberación de la solicitud en `(click)`. | Icono `assignment_return` con tooltip `"Liberar Quiebre de Solicitud"`. Dispara modal `HU-MAS-094`. | ✅ Entregado |
| `btnVerHijosFila` | Botón Icono (`mat-icon-button`) | **Sí** | Despliega el desglose financiero de obras hijas en `(click)`. | Icono `visibility` con tooltip `"Ver Detalle de Obras Hijas"`. Dispara modal `HU-MAS-093`. | ✅ Entregado |
| `btnVerLogFila` | Botón Icono (`mat-icon-button`) | **Sí** | Abre modal de trazabilidad histórica de la solicitud en `(click)`. | Icono `history` con tooltip `"Ver Log de Movimientos e Historial"`. | ✅ Entregado |
| `lblColMotivoQuiebre` | Texto Destacado en Celda | **Sí** | Muestra el motivo formal catalogado de quiebre (`flg_tipo = 7`). | Resaltado en negrita y color ámbar oscuro para rápida identificación visual. | ✅ Entregado |
| `lblColComentarioQuiebre` | Texto en Celda con Tooltip | No | Muestra la justificación textual registrada al enviar a quiebre. | Trunca textos largos con elipsis (`text-overflow: ellipsis`) y tooltip con texto completo. | ✅ Entregado |
| `lblColFechaQuiebre` | Texto Fecha en Celda | **Sí** | Muestra el timestamp en que la solicitud ingresó a quiebre. | Formato `dd/MM/yyyy HH:mm:ss` con pipe `date`. | ✅ Entregado |
| `lblColCostoTotal` | Numérico Moneda en Celda | **Sí** | Muestra el costo total acumulado cotizado de la bolsa. | Formateado a moneda nacional Soles con 3 decimales (`es-PE`, pipe `currency`). | ✅ Entregado |
| `bdgColEstado` | Badge de Estado (`mat-chip`) | **Sí** | Muestra el estado operativo de la solicitud. | Badge con estilo rojo/advertencia (`bg-danger`) indicando `EN QUIEBRE`. | ✅ Entregado |
| `bdgColTipoPpt` | Badge Informativo (`mat-chip`) | **Sí** | Distingue si la bolsa es financiada con fondos de capital o gasto. | Muestra `CAPEX` (chip azul) u `OPEX` (chip verde) según la imputación de la bolsa. | ✅ Entregado |
| `spnCargaBandeja` | Rueda de Progreso (`mat-progress-spinner`) | No | Señalizador visual de carga asíncrona de datos. | Se muestra centrado durante la petición de red y bloquea interacción de la grilla. | ✅ Entregado |
| `tstNotificacion` | Componente Toast (`MatSnackBar`) | No | Presenta avisos flotantes de información o error. | Duración paramétrica de 4000ms con botón de cierre manual. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El dataset debe exponer claramente la naturaleza presupuestaria (`CAPEX` vs `OPEX`) para que GETEC oriente la auditoría hacia elementos PEP o combinatorias CECO/Cuenta. | Informativo / Segmentación |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las solicitudes expuestas en la bandeja corresponden a Itemplans de modalidad Bolsa (`planobra_bolsa`), gobernando a sus obras hijas subordinadas. | Consistencia de Datos |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Costo Mínimo | Permite a GETEC evaluar el costo acumulado de la solicitud contra la disponibilidad presupuestaria reportada en SAP ERP. | Evaluación Financiera |
| `RN-MAS-024` | Control de Quiebres en Circuitos Masivos de Compra | Las solicitudes que figuran en esta bandeja (`flg_quiebre = 1`) quedan terminantemente excluidas del procesamiento en la interfaz de Atención Masiva hasta ser liberadas. | Bloqueante / Integridad |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Trazabilidad Inmutable | La grilla sólo refleja solicitudes en estado de quiebre activo y conserva el historial inmutable de movimientos en auditoría. | Auditoría / Filtrado |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT (Permiso 453) | Es mandatorio que el operador cuente con sesión JWT válida y scope `mas_despliegue:solicitud_oc_grupal:quiebre:read`. En caso contrario, se bloquea el acceso. | Bloqueante / Seguridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-003`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."`
  * `MSG-MAS-OCG-005`: `"Solicitud Grupal inválido."`
  * `MSG-MAS-OCG-006`: `"Itemplan Grupal inválido."`
  * `MSG-MAS-OCG-013`: `"Hubo un error al traer la información de la Solicitud Grupal."`
* **Mensaje Informativo de Cero Resultados:**
  * `MSG-MAS-OCG-014`: `"No se encontraron solicitudes de bolsa en situación de quiebre para los filtros aplicados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`). A continuación se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosQuiebre` (Panel Contenedor `mat-card`):**
  * *Función Operativa:* Agrupar de forma ordenada y compacta los filtros de entrada de la bandeja en la parte superior de la vista.
  * *Evento / Acción Disparadora:* Inicializa en estado expandido al cargar la vista.
  * *Validación y Reglas:* Mantiene sincronizado el `FormGroup` reactivo `frmFiltrosQuiebre`.
  * *Feedback Visual:* Sombra sutil con elevación `mat-elevation-z2` y diseño responsive para adaptarse a pantallas de analistas financieros.
* **`txtFiltroSolicitud` y `txtFiltroIpBolsa` (Inputs Alfanuméricos):**
  * *Función Operativa:* Permitir la búsqueda puntual de una solicitud en quiebre por su correlativo o por el código del Itemplan contenedor.
  * *Evento / Acción Disparadora:* `(input)` y `(keyup.enter)` para disparar búsqueda reactiva directa.
  * *Validación:* Conversión automática a mayúsculas y eliminación de espacios en blanco en los extremos.
* **`btnBuscarQuiebres` (Botón Primario `mat-flat-button`):**
  * *Función Operativa:* Ejecutar la petición HTTP POST hacia el microservicio enviando el payload con los filtros activos y el parámetro forzado `flg_quiebre: 1`.
  * *Evento / Acción Disparadora:* `(click)` del usuario o tecla `Enter` en cualquier input del formulario.
  * *Feedback Visual:* Despliega icono giratorio dentro del botón durante la invocación y desactiva controles para prevenir dobles envíos.
* **`tblBandejaQuiebres` (Grilla Reactiva `mat-table`):**
  * *Función Operativa:* Desplegar la lista de bolsas en quiebre, formateando importes a 3 decimales, resaltando motivos de quiebre en tipografía ámbar/rojo y desplegando botones contextuales de acción en cada fila.
  * *Evento / Acción Disparadora:* `(page)` para cambiar de página o cambiar tamaño de página en el `mat-paginator`; `(sortChange)` para ordenar columnas.
  * *Feedback Visual:* Celdas vacías renderizan guion `-`. Hover sutil en filas (`background-color: #f8fafc`). Si no hay registros, despliega fila especial con mensaje `MSG-MAS-OCG-014`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diseño de pantalla completa basado en Angular Material, compuesto por cabecera de página con breadcrumb de navegación (`Inicio > Administrativo > Bandeja Quiebres OC Grupal`), panel de filtros `pnlFiltrosQuiebre` y tabla principal `tblBandejaQuiebres` con paginador integrado al pie.
* **Manejo de Estado Reactivo:** Uso de Signals de Angular 18+ para gestionar el estado de carga (`isLoading = signal(false)`), la lista de solicitudes (`solicitudes = signal<SolicitudQuiebre[]>([])`) y la paginación (`totalRegistros = signal(0)`).
* **Flujo de Interacción:** El analista financiero ingresa a la bandeja, visualiza automáticamente las solicitudes en quiebre cargadas por defecto, o aplica filtros por Itemplan/Solicitud. Identifica visualmente la causa del quiebre en la columna "MOTIVO QUIEBRE", inspecciona el detalle de hijos pulsando el botón `btnVerHijosFila` o inicia la liberación transaccional pulsando `btnLiberarFila`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-092 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes de bolsa en quiebre presupuestal
  Dado que el Analista de GETEC cuenta con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:solicitud_oc_grupal:quiebre:read"
  Y existen solicitudes grupales con "flg_quiebre = 1" en el sistema
  Cuando accede a la ruta "/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal" y presiona "Consultar"
  Entonces el sistema ejecuta la consulta paginada serverSide con el parámetro "flg_quiebre = 1"
  Y despliega en "tblBandejaQuiebres" la grilla con las columnas "SOLICITUD", "ITEMPLAN GRUPAL", "MOTIVO QUIEBRE", "COMENTARIO QUIEBRE", "FECHA QUIEBRE", "PROVEEDOR", "CONTRATO MARCO", "# IP INDIVIDUALES", "COSTO TOTAL", "ESTADO" y "TIPO PRESUPUESTO"
  Y para cada fila se visualizan habilitados los botones "Liberar Solicitud", "Ver Hijos" y "Log de Movimientos"

@HU-MAS-092 @negative @security
Escenario: Bloqueo de acceso por ausencia de privilegios RBAC / OAuth2
  Dado que un usuario autenticado carece del scope "mas_despliegue:solicitud_oc_grupal:quiebre:read"
  Cuando intenta navegar directamente hacia la URL de la Bandeja de Quiebres
  Entonces el sistema intercepta la navegación mediante el guardia de seguridad
  Y bloquea el acceso mostrando la notificación oficial "MSG-MAS-OCG-003"
  Y redirige al usuario a la pantalla de login o página de inicio

@HU-MAS-092 @alternative @empty_results
Escenario: Consulta sin resultados coincidentes con los filtros aplicados
  Dado que el analista ingresa un código de solicitud inexistente en "txtFiltroSolicitud"
  Cuando hace clic en "Consultar"
  Entonces el sistema consulta el backend y retorna cero registros
  Y despliega en la grilla el mensaje "MSG-MAS-OCG-014" ("No se encontraron solicitudes de bolsa en situación de quiebre para los filtros aplicados.")
  Y oculta los controles de paginación interactiva

@HU-MAS-092 @alternative @clean_filters
Escenario: Restablecimiento y limpieza de filtros de búsqueda
  Dado que el analista tiene valores ingresados en los filtros de búsqueda
  Cuando hace clic en el botón "Limpiar Filtros" ("btnLimpiarFiltros")
  Entonces el sistema restablece todos los campos a su estado vacío inicial
  Y recarga automáticamente la grilla con el universo general de solicitudes en quiebre
```
