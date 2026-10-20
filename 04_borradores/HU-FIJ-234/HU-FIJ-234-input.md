---
id: "HU-FIJ-234"
title: "Consulta Multicriterio y Grilla Principal de ItemPlan Madre"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADRECON"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
legacy_reference:
  route: "/getConsultaItemMadre"
  permission_db_id: 292
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_consulta.php::consultaTablaItemplanMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-234`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRECON`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-234` (✅ Entregado)
* **Título de la Historia:** Consulta Multicriterio y Grilla Principal de ItemPlan Madre (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Bandeja de Consulta de ItemPlan Madre (`/getConsultaItemMadre` / `/banIMadreCon`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola `/getConsultaItemMadre` para buscar obras macro mediante el ingreso de un código individual o una lista separada por comas de hasta un máximo de 15 códigos de ItemPlan Madre (`M-AA-MM-XXX`), visualizando los resultados en una grilla de 18 columnas con paginación a 15 filas, controles utilitarios y una columna de acciones dinámicas cuyos botones se habilitan o restringen de forma estricta según el estado operativo de la obra y el perfil RBAC del usuario, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar de manera ágil, centralizada y 360° el estado de tramitación, imputación presupuestal (PEP), órdenes de compra y ciclo constructivo de los proyectos macro de Obras Públicas, garantizando el aislamiento SoD entre personal TDP y contratistas externas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Operativo Total. Búsqueda individual y masiva (hasta 15 códigos), visualización de 18 columnas y barra de acciones completa según estado.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Operativo Total con visualización de obras de su jurisdicción territorial.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte Técnico. Diagnóstico de expedientes y consulta de obras a nivel nacional.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Consulta de obras macro y auditoría de redes planta externa y HFC.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`) / `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Super-Usuario Operativo con acceso irrestricto de consulta.
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Consulta Restringida. Visualiza exclusivamente las obras madre donde la contrata figura asignada (`custom:eecc_id`). **Segregación SoD:** Tiene bloqueados y ocultos los botones de cancelación y gestión de obra pública (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:consulta_itemplan_madre:read` (Permiso DB Base `292`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`. Para contratas (`ID 127`), evalúa `custom:eecc_id == itemplan_madre.id_empresa_colab`.
* **Comportamiento en Frontend (Angular 18+):** Acceso a la ruta `/getConsultaItemMadre` gobernado por la directiva estructural `*hasPermission="'fija:consulta_itemplan_madre:read'"`. Si el token carece del scope, el sistema bloquea el renderizado y redirige a la vista principal.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/obras-publicas/consulta-madre` resguardado mediante anotación `@PreAuthorize("hasAuthority('fija:consulta_itemplan_madre:read')")`. Si el token no cuenta con el permiso, retorna `HTTP 403 Forbidden` (`MSG-FIJ-692`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La consola de consulta de Itemplan Madre constituye la ventana de seguimiento 360° para la totalidad de obras públicas. Permite localizar obras macro mediante códigos específicos sin saturar la base de datos, garantizando una visualización limpia e inicial con grilla vacía (*"Showing 0 to 0 of 0 entries"*) que se puebla exclusivamente tras accionar la búsqueda manual (`RN-FIJ-016`).
* **Paso previo en la operación:** Registro previo del ItemPlan Madre en la bandeja de alta (`HU-FIJ-226`) o existencia de obras macro en ejecución, liquidación o certificación en el ecosistema HubLean.
* **Paso posterior en la operación:** El operador interactúa con la columna `ACCIÓN` para inspeccionar hijos, revisar bitácoras o solicitar la cancelación (`HU-FIJ-235`), o acceder al sub-módulo de Gestión de Obra Pública si la obra se encuentra en fase de certificación (`HU-FIJ-236`).
* **Premisas de Estado:** La grilla carga inicialmente vacía. Al buscar, despliega obras en cualquiera de los estados del ciclo de vida (`Registrado`, `Diseño`, `Diseño Ejecutado`, `Terminado`, `En Certificación`, `Certificado`, `Cancelado`), adaptando reactivamente los botones visibles por fila.
* 🚫 **Fuera de Alcance:** La apertura de modales de auditoría de hijos y la transacción de cancelación (delegado a `HU-FIJ-235`), la tramitación de convenios y carga de facturación contable en `/getGestionObraPublica` (delegado a `HU-FIJ-236`), y el alta inicial de nuevos registros en la bandeja de registro.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan obligatoriamente la convención de prefijos Java/.NET (`txt`, `btn`, `tbl`, `cbo`, `lbl`, `bdg`, `pnl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplanMadre` | Cuadro de Texto | Sí | Captura código individual o lista de hasta 15 códigos separados por coma (`M-AA-MM-XXX`). Evento `onKeyUp.enter` o clic en `btnConsultar`. | Validación reactiva de límite: si supera 15 códigos emite advertencia `MSG-FIJ-697` y bloquea la consulta (`RN-FIJ-016`). Limpieza automática de espacios (`trim`). | ✅ Entregado |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta al backend. Evento `onClick`. | Habilitado si `txtItemplanMadre` contiene al menos un código válido. Muestra spinner `spnCargaConsulta` durante la petición. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto | No | Filtrado reactivo en caliente sobre las 18 columnas de la grilla en el cliente. Evento `onInput`. | Filtra instantáneamente en la grilla cargada en memoria sin relanzar peticiones HTTP. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control del número de filas visibles por página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones configuradas de 15, 25, 50 y 100 registros. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista formateada para impresión física o PDF. Evento `onClick`. | Dispara el diálogo nativo de impresión del navegador con estilos optimizados para reporte tabular. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Alterna modo fullscreen reactivo sobre el contenedor `pnlGrillaConsultaMadre`. | ✅ Entregado |
| `btnDescargarReporte` | Botón Utilitario | No | Exporta los registros visualizados a formato Excel/CSV. Evento `onClick`. | Genera archivo estructurado con las 18 columnas oficiales de la grilla. | ✅ Entregado |
| `tblItemplanMadreConsulta` | Grilla DataTable | Sí | Renderiza el listado de ItemPlan Madre consultados en 18 columnas oficiales. | Carga inicial vacía ("Showing 0 to 0 of 0 entries"). Paginación reactiva, ordenamiento por columnas y renderizado dinámico de acciones. | ✅ Entregado |
| `icnAccionesFila` | Grupo de Íconos | Sí | Barra interactiva de acciones en Columna 1. Evento `onClick`. | Evalúa el estado del ItemPlan Madre: en `CANCELADO` restringe a solo 4 botones; en EECC oculta cancelación y gestión; en `Terminado`/`Certificado` habilita reportes especializados (`RN-FIJ-001`). | ✅ Entregado |
| `bdgEstadoMadre` | Badge de Estado | Sí | Indicador visual del estado del Itemplan Madre (Columna 18). | Presenta color semántico según estado (`Registrado` [Azul Claro], `Diseño` [Azul], `Terminado` [Amarillo], `En Certificación` [Naranja], `Certificado` [Verde], `Cancelado` [Rojo]). | ✅ Entregado |
| `bdgPrioridad` | Badge de Estado | Sí | Indicador de prioridad presupuestal (Columna 11). | Muestra condicionalmente `SI` (rojo/destacado) o `NO` (gris). | ✅ Entregado |
| `bdgEstadoOc` | Badge de Estado | Sí | Indicador de estado de la Orden de Compra en SAP (Columna 6). | Muestra badges: `PENDIENTE`, `ATENDIDA`, `CANCELADA`. | ✅ Entregado |
| `spnCargaConsulta` | Spinner de Progreso | No | Indicador visual de comunicación asíncrona con el backend. | Activo durante la ejecución de la consulta HTTP y recarga de la grilla. | ✅ Entregado |
| `pnlFiltrosConsulta` | Panel Contenedor | Sí | Agrupa el campo de búsqueda de códigos y botón de consulta. | Contenedor superior con diseño responsivo. | ✅ Entregado |
| `pnlGrillaConsultaMadre` | Panel Contenedor | Sí | Contenedor principal de la tabla, búsqueda interna, selector de filas y botones utilitarios. | Soporta alternancia de pantalla completa y visualización adaptativa. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Todo acceso a la consulta requiere sesión activa con token JWT vigente y claims verificados. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda búsqueda, visualización y exportación genera registros auditables en bitácoras de acceso. | Auditoría / Inmutable |
| `RN-FIJ-001` | Control de Acceso RBAC y Segregación SoD | El acceso a `/getConsultaItemMadre` requiere Permiso DB 292. Si el usuario es EECC (`ID 127`), solo visualiza sus obras y tiene bloqueados y ocultos los botones de cancelación y gestión. | Gobernanza / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | La consulta de expedientes preserva la consistencia referencial con las bitácoras `Log OP`, `Log Firmas` y `Log OC`. | Trazabilidad |
| `RN-FIJ-015` | Validación Atómica de Itemplan Hijos en Grilla | La columna `ITEMPLAN HIJOS` y los montos consolidados reflejan fielmente la cantidad y sumatoria de las obras hijas asociadas en base de datos. | Integridad Financiera |
| `RN-FIJ-016` | Límite de Parámetros Masivos en Consulta | El filtro `txtItemplanMadre` acepta un máximo estricto de **hasta 15 códigos de ItemPlan Madre** separados por coma (`M-AA-MM-XXX`). Si se ingresan más de 15, bloquea el envío. | Rendimiento / Control de Carga |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Pérdida o caducidad del token de autenticación).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento de acceso no autorizado sin Permiso DB 292 o scope requerido).
  * `MSG-FIJ-697`: `"Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."` (Ingreso de más de 15 códigos en el campo de texto de consulta).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtItemplanMadre` (Cuadro de Texto Alfanumérico):**
  * *Función Operativa:* Captura uno o múltiples códigos de ItemPlan Madre para búsqueda focalizada sin disparar consultas full-table scan.
  * *Evento / Acción Disparadora:* Evento `onKeyUp.enter` o activación mediante `btnConsultar`.
  * *Validación y Reglas Asociadas:* Valida que los códigos sigan el patrón canónico `M-AA-MM-XXX` y que la lista no exceda 15 elementos separados por comas (`RN-FIJ-016`). Si se supera el límite, despliega toast de advertencia `MSG-FIJ-697` y desactiva el botón de consulta.
  * *Feedback Visual al Usuario:* Resaltado del campo con borde de alerta preventiva si contiene entradas no conformes.

* **`btnConsultar` (Botón Primario de Búsqueda):**
  * *Función Operativa:* Ejecuta la petición asíncrona hacia el backend con los parámetros ingresados.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Requiere al menos un código válido en `txtItemplanMadre`.
  * *Feedback Visual al Usuario:* Muestra el indicador `spnCargaConsulta` y deshabilita temporalmente el botón para prevenir solicitudes duplicadas.

* **`tblItemplanMadreConsulta` (DataTable Reactivo de 18 Columnas):**
  * *Función Operativa:* Despliega los resultados de la consulta en una estructura tabular de 18 columnas oficiales:
    `1. ACCIÓN`, `2. ITEMPLAN MADRE`, `3. CUI`, `4. ITEMPLAN HIJOS`, `5. ORDEN COMPRA`, `6. ESTADO OC`, `7. NOMBRE`, `8. PEP`, `9. PROYECTO`, `10. SUBPROYECTO`, `11. PRIORIDAD`, `12. MONTO`, `13. SOLICITUD`, `14. EECC`, `15. ENCARGADO`, `16. NÚMERO DE CARTA`, `17. FECHA DE RECEPCIÓN`, `18. ESTADO`.
  * *Evento / Acción Disparadora:* Eventos `onSort` al hacer clic en cabeceras de columna y `onPageChange` mediante la paginación.
  * *Validación y Reglas Asociadas:* En estado inicial se muestra vacía (*"Showing 0 to 0 of 0 entries"*). Los montos se formatean con símbolo de moneda `S/` y dos decimales.
  * *Feedback Visual al Usuario:* Alternancia de filas (cebreado), resaltado en hover y badges con colores semánticos por estado.

* **`icnAccionesFila` (Columna de Acciones Dinámicas por Estado):**
  * *Función Operativa:* Renderiza el conjunto de íconos operacionales permitidos para cada obra según su estado:
    1. *Estado `Registrado`:* Descargar Carta, Ver ItemPlan Hijos, Ver Log OC, Ver Log de Movimientos, Cancelar ItemPlan Madre (ícono rojo).
    2. *Estado `CANCELADO`:* **ÚNICAMENTE 4 botones:** Descargar Carta, Ver Log OC, Ver Log de Movimientos, Ver ItemPlan Hijos.
    3. *Estado `Diseño` / `Diseño Ejecutado`:* Descargar Carta, Ver ItemPlan Hijos, Ver Log OC, Ver Log de Movimientos.
    4. *Estado `TERMINADO`:* Descargar Carta, Reporte Diseños Excel, Ver ItemPlan Hijos, Ver Log OC, Ver Log de Movimientos, Botón Celeste `REPORTES ITEMPLAN HIJO`, Botón Verde `DESCARGAR` (desglose montos).
    5. *Estado `En Certificación`:* Totalidad de acciones de Terminado + Ver Acta de Certificación (PDF) + Botón `Gestión` (ícono de edificios, evaluando permiso *"Gestión IP Madre"*).
    6. *Estado `CERTIFICADO`:* Totalidad de acciones habilitadas en En Certificación con acceso a gestión económica final.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono seleccionado.
  * *Validación y Reglas Asociadas:* Para usuarios EECC, se ocultan de forma obligatoria los botones de cancelar y gestión (`RN-FIJ-001`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diseño basado en Angular Material / HubLean Design System. La parte superior aloja el panel de filtros (`pnlFiltrosConsulta`), seguido de la barra de utilitarios (búsqueda en grilla, selector de 15 filas, botones de impresión, pantalla completa y descarga), culminando en la grilla principal `tblItemplanMadreConsulta`.
* **Manejo de Estado Reactivo:** Implementado mediante Angular Signals (`signal`, `computed`) para el estado de la grilla y Reactive Forms (`FormGroup`, `FormControl`) para el formulario de búsqueda con validadores sincrónicos (`Validators.pattern`, validador personalizado de máximo 15 códigos).
* **Flujo de Interacción:**
  1. El operador ingresa a `/getConsultaItemMadre` y visualiza la grilla inicialmente vacía.
  2. Escribe uno o varios códigos (hasta 15) en `txtItemplanMadre` y pulsa Enter o clic en `btnConsultar`.
  3. El sistema valida el parámetro, presenta el spinner de carga y renderiza los registros coincidentes en la grilla.
  4. El operador utiliza `txtBuscarRegistros` para filtrar resultados en memoria o pulsa los íconos de la columna `ACCIÓN` para auditar o gestionar la obra.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-234 @smoke @happy_path
Escenario: Consulta exitosa de hasta 15 códigos de ItemPlan Madre en bandeja principal
  Dado que el usuario con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y scope "fija:consulta_itemplan_madre:read" está autenticado
  Y accede a la ruta "/getConsultaItemMadre" visualizando la grilla inicialmente vacía con "Showing 0 to 0 of 0 entries"
  Cuando ingresa en "txtItemplanMadre" los códigos "M-26-08-067, M-26-07-081, M-26-10-053" y pulsa el botón "btnConsultar"
  Entonces el sistema valida que no exceda el límite de 15 códigos
  Y consulta al backend retornando los registros correspondientes
  Y renderiza la tabla "tblItemplanMadreConsulta" con 18 columnas oficiales paginada por defecto a 15 filas
  Y muestra en la columna de acción los botones operativos correspondientes al estado de cada obra

@HU-FIJ-234 @negative @validation
Escenario: Bloqueo de consulta por exceder el límite de 15 códigos de ItemPlan Madre
  Dado que el usuario ingresa 16 o más códigos separados por coma en el campo "txtItemplanMadre"
  Cuando presiona la tecla Enter o hace clic en el botón "btnConsultar"
  Entonces el sistema bloquea el envío de la petición HTTP hacia el servidor
  Y resalta el campo "txtItemplanMadre" con indicación de error
  Y despliega la alerta oficial "MSG-FIJ-697": "Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."

@HU-FIJ-234 @security @sod
Escenario: Restricción de visualización y acciones para Empresa Colaboradora (EECC)
  Dado que el usuario autenticado posee el perfil "TERRITORIO_INGENIERIA_CONTRATAS"
  Cuando consulta la lista de ItemPlan Madre en la bandeja
  Entonces el sistema aplica automáticamente el filtro territorial "custom:eecc_id" retornando únicamente sus obras asignadas
  Y oculta de forma mandatoria los botones de cancelar obra e ingreso a gestión de obra pública en la columna de acciones

@HU-FIJ-234 @business_rule @state_matrix
Escenario: Restricción estricta de acciones dinámicas en estado CANCELADO
  Dado que el resultado de la consulta incluye un ItemPlan Madre en estado "CANCELADO"
  Cuando se renderiza la fila correspondiente en la grilla principal
  Entonces el sistema restringe la columna "ACCIÓN" a mostrar ÚNICAMENTE 4 botones:
    | Botón de Acción |
    | Descargar Carta |
    | Ver Log OC |
    | Ver Log de Movimientos |
    | Ver ItemPlan Hijos |
  Y bloquea u oculta cualquier otra acción operativa sobre la fila
```
