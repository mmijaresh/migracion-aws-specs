---
id: HU-FIJ-234
title: "Especificación Funcional: Consulta Multicriterio y Grilla Principal de ItemPlan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Funcional: HU-FIJ-234 — Consulta Multicriterio y Grilla Principal de ItemPlan Madre

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizado con perfil operativo en Fija (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE` o `TERRITORIO_INGENIERIA_CONTRATAS`).
* **Quiero:** Acceder a la consola `/getConsultaItemMadre` para buscar obras macro mediante el ingreso de un código individual o una lista separada por comas de hasta un máximo estricto de 15 códigos de ItemPlan Madre (`M-AA-MM-XXX`), visualizando los resultados en una grilla de 18 columnas oficiales paginada a 15 filas, controles utilitarios de filtrado en cliente, exportación e impresión, y una columna de acciones dinámicas cuyos botones se adaptan de forma estricta según el estado operativo de la obra y el perfil RBAC del usuario.
* **Para:** Auditar de manera ágil, centralizada y 360° el estado de tramitación, imputación presupuestal (PEP), órdenes de compra y ciclo constructivo de los proyectos macro de Obras Públicas, garantizando el aislamiento SoD entre personal TDP y contratistas externas.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

La consola de consulta de ItemPlan Madre constituye la ventana de seguimiento 360° para la totalidad de obras públicas en red fija. Permite localizar obras macro mediante códigos específicos sin saturar los recursos de consulta, garantizando una visualización inicial limpia con grilla vacía (*"Showing 0 to 0 of 0 entries"*) que se puebla exclusivamente tras accionar la búsqueda manual.

### 2.1 Matriz de Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `txtItemplanMadre` | Cuadro de Texto | Sí | Captura código individual o lista de hasta 15 códigos separados por coma (`M-AA-MM-XXX`). Evento `onKeyUp.enter` o clic en `btnConsultar`. | Validación reactiva de límite: si supera 15 códigos emite advertencia `MSG-FIJ-697` y bloquea la consulta (`RN-FIJ-016`). Limpieza automática de espacios (`trim`). |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta al servidor. Evento `onClick`. | Habilitado si `txtItemplanMadre` contiene al menos un código válido. Muestra indicador `spnCargaConsulta` durante la petición. |
| `txtBuscarRegistros` | Cuadro de Texto | No | Filtrado reactivo en caliente sobre las 18 columnas de la grilla en el cliente. Evento `onInput`. | Filtra instantáneamente en la grilla cargada en memoria sin relanzar peticiones. |
| `cboPaginacion` | Selector Desplegable | Sí | Control del número de filas visibles por página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones configuradas de 15, 25, 50 y 100 registros. |
| `btnImprimir` | Botón Utilitario | No | Genera vista formateada para impresión física o PDF. Evento `onClick`. | Dispara el diálogo nativo de impresión del navegador con estilos optimizados para reporte tabular. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Alterna modo fullscreen reactivo sobre el panel contenedor `pnlGrillaConsultaMadre`. |
| `btnDescargarReporte` | Botón Utilitario | No | Exporta los registros visualizados a formato Excel/CSV. Evento `onClick`. | Genera archivo estructurado con las 18 columnas oficiales de la grilla. |
| `tblItemplanMadreConsulta` | Grilla DataTable | Sí | Renderiza el listado de ItemPlan Madre consultados en 18 columnas oficiales. | Carga inicial vacía ("Showing 0 to 0 of 0 entries"). Paginación reactiva, ordenamiento por columnas y renderizado dinámico de acciones. |
| `icnAccionesFila` | Grupo de Íconos | Sí | Barra interactiva de acciones en Columna 1. Evento `onClick`. | Evalúa el estado del ItemPlan Madre: en `CANCELADO` restringe a solo 4 botones; en EECC oculta cancelación y gestión; en `TERMINADO`/`CERTIFICADO` habilita reportes especializados (`RN-FIJ-001`). |
| `bdgEstadoMadre` | Badge de Estado | Sí | Indicador visual del estado del Itemplan Madre (Columna 18). | Presenta color semántico según estado (`Registrado`, `Diseño`, `Terminado`, `En Certificación`, `Certificado`, `Cancelado`). |
| `bdgPrioridad` | Badge de Estado | Sí | Indicador de prioridad presupuestal (Columna 11). | Muestra condicionalmente `SI` (destacado) o `NO` (neutro). |
| `bdgEstadoOc` | Badge de Estado | Sí | Indicador de estado de la Orden de Compra en SAP (Columna 6). | Muestra badges: `PENDIENTE`, `ATENDIDA`, `CANCELADA`. |
| `spnCargaConsulta` | Indicador de Carga | No | Indicador visual de comunicación asíncrona. | Activo durante la ejecución de la consulta y recarga de la grilla. |
| `pnlFiltrosConsulta` | Panel Contenedor | Sí | Agrupa el campo de búsqueda de códigos y botón de consulta. | Contenedor superior con diseño adaptativo. |
| `pnlGrillaConsultaMadre` | Panel Contenedor | Sí | Contenedor principal de la tabla, búsqueda interna, selector de filas y botones utilitarios. | Soporta alternancia de pantalla completa y visualización responsiva. |

### 2.2 Estructura Canónica de las 18 Columnas Oficiales

1. **`ACCIÓN`:** Barra de acciones dinámicas habilitadas según la matriz de estados del ItemPlan Madre y el rol del usuario.
2. **`ITEMPLAN MADRE`:** Código identificador canónico único de la obra macro (`M-AA-MM-XXX`).
3. **`CUI`:** Código Único de Inversión emitido por el Estado Peruano.
4. **`ITEMPLAN HIJOS`:** Cantidad total de obras hijas vinculadas al ItemPlan Madre.
5. **`ORDEN COMPRA`:** Número oficial de la Orden de Compra tramitada ante el ERP corporativo.
6. **`ESTADO OC`:** Estado actual de la Orden de Compra (`PENDIENTE`, `ATENDIDA`, `CANCELADA`).
7. **`NOMBRE`:** Denominación o nombre descriptivo de la obra pública.
8. **`PEP`:** Código del Elemento PEP financiero imputado.
9. **`PROYECTO`:** Proyecto corporativo fijado estrictamente en `OBRAS PUBLICAS`.
10. **`SUBPROYECTO`:** Subproyecto específico (Municipalidades, Gobiernos Regionales, etc.).
11. **`PRIORIDAD`:** Indicador visual de prioridad presupuestal (`SI` / `NO`).
12. **`MONTO`:** Monto económico consolidado de la obra pública en moneda nacional (`S/`).
13. **`SOLICITUD`:** Identificador formal de la solicitud de Orden de Compra asociada.
14. **`EECC`:** Empresa Colaboradora asignada para la ejecución técnica.
15. **`ENCARGADO`:** Nombre o usuario del Gestor responsable de la obra.
16. **`NÚMERO DE CARTA`:** Número oficial del oficio o carta remitida por la entidad solicitante.
17. **`FECHA DE RECEPCIÓN`:** Fecha formal de recepción física o digital de la carta oficial (`YYYY-MM-DD`).
18. **`ESTADO`:** Estado operativo del ItemPlan Madre dentro de su ciclo de vida.

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Autenticación y Autorización Centralizada):** El acceso a `/getConsultaItemMadre` exige sesión activa mediante token de seguridad con permiso de lectura de consulta de ItemPlan Madre (Permiso Base 292). La ausencia o caducidad del permiso emite `MSG-FIJ-691` o `MSG-FIJ-692`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda consulta ejecutada, exportación a Excel e impresión genera un registro inmutable en bitácora de auditoría con identificación de usuario, fecha, hora e IP.
* **`RN-FIJ-001` (Control de Acceso RBAC y Segregación SoD):** Si el usuario pertenece a una Empresa Colaboradora (EECC), la consulta restringe los resultados exclusivamente a sus obras asignadas. Por segregación de funciones, la EECC tiene permanentemente ocultos y bloqueados los botones de cancelación y gestión de obra pública.
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** La consulta de expedientes preserva la consistencia referencial con las bitácoras históricas de estados, firmas y órdenes de compra.
* **`RN-FIJ-015` (Validación Atómica de Itemplan Hijos en Grilla):** La columna `ITEMPLAN HIJOS` y los montos consolidados reflejan fielmente la cantidad y la sumatoria financiera de las obras hijas asociadas.
* **`RN-FIJ-016` (Límite de Parámetros Masivos en Consulta):** El filtro `txtItemplanMadre` acepta un máximo estricto de **hasta 15 códigos de ItemPlan Madre** separados por comas (`M-AA-MM-XXX`). Si el usuario ingresa 16 o más códigos, el sistema bloquea preventivamente el envío y notifica mediante `MSG-FIJ-697`.

### 3.2 Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-697`: *"Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."*

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Proceso Operativo de Consulta

```mermaid
flowchart TD
    Start(["🟢 Inicio: Usuario accede a /getConsultaItemMadre"]) --> CheckAuth{"¿Posee permiso de consulta (292)?"}
    
    CheckAuth -- No --> Denied["🔴 Acceso Denegado: MSG-FIJ-692"]
    Denied --> EndDenied(["🔴 Fin: Redirección al Inicio"])
    
    CheckAuth -- Sí --> InitView["Cargar Bandeja con Grilla Vacía (0 entries)"]
    InitView --> UserInput["Ingresar código individual o hasta 15 códigos separados por coma"]
    UserInput --> ClickSearch["Presionar botón 'btnConsultar'"]
    
    ClickSearch --> ValCount{"¿Cantidad de códigos <= 15?"}
    ValCount -- No --> BlockSearch["🔴 Bloquear consulta y emitir MSG-FIJ-697"]
    BlockSearch --> UserInput
    
    ValCount -- Sí --> ExecSearch["Consultar registros y evaluar perfil del usuario"]
    ExecSearch --> CheckEECC{"¿Usuario es Empresa Colaboradora (EECC)?"}
    
    CheckEECC -- Sí --> FilterEECC["Filtrar exclusivamente obras asignadas a la contrata"]
    FilterEECC --> RenderGrid["Renderizar Grilla de 18 Columnas paginada a 15 Filas"]
    
    CheckEECC -- No --> RenderGrid
    
    RenderGrid --> ActionEval{"Evaluar estado de la obra para acciones dinámicas"}
    
    ActionEval -- "Registrado" --> ActsReg["Acciones: Descargar Carta, Ver Hijos, Log OC, Log Movimientos y Cancelar"]
    ActionEval -- "CANCELADO" --> ActsCanc["Acciones: ÚNICAMENTE 4 botones (Carta, Log OC, Movimientos, Hijos)"]
    ActionEval -- "Diseño" --> ActsDis["Acciones: Descargar Carta, Ver Hijos, Log OC, Log Movimientos"]
    ActionEval -- "TERMINADO" --> ActsTerm["Acciones: Reporte Diseños Excel, Reportes IP Hijo, Descargar Montos y consulta"]
    ActionEval -- "En Certificación / Certificado" --> ActsCert["Acciones: Ver Acta PDF, Acciones de Terminado y Botón Gestión"]
    
    ActsReg --> FinalView["Visualización y Auditoría Completa"]
    ActsCanc --> FinalView
    ActsDis --> FinalView
    ActsTerm --> FinalView
    ActsCert --> FinalView
    
    FinalView --> EndSuccess(["🟢 Fin del Flujo Operativo"])
```

### 4.2 Máquina de Estados y Modulación de Acciones Dinámicas

```mermaid
stateDiagram-v2
    [*] --> Registrado: Alta de Obra
    Registrado --> Diseno: Atención de Orden de Compra
    Diseno --> Terminado: Ejecución y Cierre Técnico
    Terminado --> EnCertificacion: Solicitud de Certificación
    EnCertificacion --> Certificado: Conformidad Económica Final
    
    Registrado --> Cancelado: Cancelación Controlada
    Diseno --> Cancelado: Cancelación en Quiebre
    
    note right of Cancelado
      Bloqueo de Modificación:
      Únicamente 4 botones visibles
      (Carta, Log OC, Log Movimientos, Ver Hijos)
    end note
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura Visual de la Bandeja Principal
La pantalla se estructura en tres secciones funcionales jerárquicas:
1. **Panel Superior de Búsqueda (`pnlFiltrosConsulta`):**
   * Etiqueta descriptiva `ITEMPLAN MADRE:` y campo `txtItemplanMadre` con texto de ayuda (*"Ingrese código o lista separada por comas ej: M-26-08-067, M-26-07-081..."*).
   * Botón primario `btnConsultar` con spinner integrado `spnCargaConsulta`.
2. **Barra Utilitaria Superior de Grilla:**
   * Lado izquierdo: Selector `cboPaginacion` fijo en `15 Filas`.
   * Lado central: Cuadro `txtBuscarRegistros` para filtrado reactivo del lado cliente.
   * Lado derecho: Botones utilitarios `btnImprimir`, `btnPantallaCompleta` y `btnDescargarReporte`.
3. **Grilla Principal de Datos (`tblItemplanMadreConsulta`):**
   * Tabla interactiva de 18 columnas con ordenamiento ascendente y descendente por cabecera.
   * Cebreado suave de filas y resaltado en hover.
   * Paginador inferior con información de posición (*"Mostrando registros del 1 al N de un total de M"*).

### 5.2 Matriz de Acciones Dinámicas por Fila (`icnAccionesFila`)

| Estado de la Obra | Botones Operativos Habilitados en Columna `ACCIÓN` | Restricciones de Perfil (SoD) |
|---|---|---|
| **`Registrado`** | 1. Descargar Carta (PDF)<br>2. Ver ItemPlan Hijos<br>3. Ver Log OC<br>4. Ver Log de Movimientos (`Log OP` / `Log Firmas`)<br>5. Cancelar ItemPlan Madre (ícono rojo) | Para EECC: Se oculta obligatoriamente el botón de Cancelar (`RN-FIJ-001`). |
| **`CANCELADO`** | **ÚNICAMENTE 4 botones:**<br>1. Descargar Carta<br>2. Ver Log OC<br>3. Ver Log de Movimientos<br>4. Ver ItemPlan Hijos | Bloqueo absoluto de cualquier otra acción u opción de gestión. |
| **`Diseño` / `Diseño Ejecutado`** | 1. Descargar Carta<br>2. Ver ItemPlan Hijos<br>3. Ver Log OC<br>4. Ver Log de Movimientos | Sin acceso a cancelación directa ni gestión de obra pública. |
| **`TERMINADO`** | 1. Descargar Carta<br>2. Reporte Diseños Excel<br>3. Ver ItemPlan Hijos<br>4. Ver Log OC<br>5. Ver Log de Movimientos<br>6. Botón Celeste `REPORTES ITEMPLAN HIJO`<br>7. Botón Verde `DESCARGAR` (desglose de montos) | Acceso a reportes especializados de cierre técnico. |
| **`En Certificación`** | 1. Acciones habilitadas en `TERMINADO`<br>2. Ver Acta de Certificación (PDF)<br>3. Botón `Gestión` (ícono edificios) | Para EECC: Se oculta obligatoriamente el botón de Gestión (`RN-FIJ-001`). Para TDP: Requiere permiso de Gestión. |
| **`CERTIFICADO`** | Totalidad de botones de `En Certificación` con acceso integral a auditoría económica final. | Misma regla de segregación para EECC. |

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Búsqueda Multicriterio de Códigos Específicos
1. El usuario accede a la ruta `/getConsultaItemMadre` y observa la bandeja con la grilla inicialmente vacía (*"Showing 0 to 0 of 0 entries"*).
2. En el campo `txtItemplanMadre`, ingresa tres códigos separados por coma: `M-26-08-067, M-26-07-081, M-26-10-053`.
3. Presiona la tecla Enter o hace clic en el botón `btnConsultar`.
4. El sistema valida que la lista no exceda 15 códigos, presenta el indicador de carga y renderiza en la tabla los 3 registros correspondientes en las 18 columnas oficiales.
5. El usuario puede ordenar por cualquier columna o cambiar la visualización a pantalla completa mediante `btnPantallaCompleta`.

### Escenario 2: Intento de Búsqueda con Más de 15 Códigos
1. El usuario pega una lista de 18 códigos en el campo `txtItemplanMadre`.
2. Al intentar consultar mediante `btnConsultar`, el validador en cliente intercepta la acción.
3. El campo se resalta con indicación de error y el sistema despliega el mensaje oficial `MSG-FIJ-697`: *"Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."*
4. La petición al servidor no se emite, protegiendo los recursos de consulta.

### Escenario 3: Consulta por Empresa Colaboradora (EECC)
1. El usuario con perfil de contrata ingresa a la bandeja.
2. Al ejecutar una búsqueda de obras, el sistema detecta su perfil y aplica de forma automática la restricción territorial por su empresa asignada.
3. En los resultados visualizados, la columna de acciones muestra únicamente los íconos de consulta y descarga técnica, manteniendo completamente ocultos los botones de cancelación y de gestión de obra pública.

### Escenario 4: Auditoría de Obra en Estado Cancelado
1. La consulta arroja una obra en estado `CANCELADO`.
2. En la Columna 18, el badge de estado se presenta en color rojo con el texto `Cancelado`.
3. En la Columna 1 (`ACCIÓN`), el sistema presenta estrictamente 4 botones: Descargar Carta, Ver Log OC, Ver Log de Movimientos y Ver ItemPlan Hijos.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-234 @smoke @happy_path
Escenario: Consulta exitosa de hasta 15 códigos de ItemPlan Madre en bandeja principal
  Dado que el usuario con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y permiso de consulta está autenticado
  Y accede a la ruta "/getConsultaItemMadre" visualizando la grilla inicialmente vacía con "Showing 0 to 0 of 0 entries"
  Cuando ingresa en "txtItemplanMadre" los códigos "M-26-08-067, M-26-07-081, M-26-10-053" y pulsa el botón "btnConsultar"
  Entonces el sistema valida que no exceda el límite de 15 códigos
  Y consulta al servidor retornando los registros correspondientes
  Y renderiza la tabla "tblItemplanMadreConsulta" con 18 columnas oficiales paginada por defecto a 15 filas
  Y muestra en la columna de acción los botones operativos correspondientes al estado de cada obra

@HU-FIJ-234 @negative @validation
Escenario: Bloqueo de consulta por exceder el límite de 15 códigos de ItemPlan Madre
  Dado que el usuario ingresa 16 o más códigos separados por coma en el campo "txtItemplanMadre"
  Cuando presiona la tecla Enter o hace clic en el botón "btnConsultar"
  Entonces el sistema bloquea el envío de la petición hacia el servidor
  Y resalta el campo "txtItemplanMadre" con indicación de error
  Y despliega la alerta oficial "MSG-FIJ-697": "Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."

@HU-FIJ-234 @security @sod
Escenario: Restricción de visualización y acciones para Empresa Colaboradora (EECC)
  Dado que el usuario autenticado posee el perfil "TERRITORIO_INGENIERIA_CONTRATAS"
  Cuando consulta la lista de ItemPlan Madre en la bandeja
  Entonces el sistema aplica automáticamente el filtro de contrata retornando únicamente sus obras asignadas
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

@HU-FIJ-234 @ui @filter
Escenario: Filtrado reactivo en caliente sobre la grilla en el cliente
  Dado que la grilla "tblItemplanMadreConsulta" tiene cargados 10 registros de obras
  Cuando el usuario escribe "SAN ISIDRO" en el campo "txtBuscarRegistros"
  Entonces el sistema filtra en caliente las filas visibles en pantalla mostrando solo aquellas que contienen dicho término
  Y actualiza la información del paginador sin realizar nuevas peticiones al servidor
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Consola Legacy:** `/getConsultaItemMadre` / `/banIMadreCon` (Controlador `C_bandeja_consulta.php`).
* **Comportamiento As-Is Identificado:**
  * La consulta rápida admitía códigos libres sin validación preventiva de longitud, lo que generaba peticiones pesadas y latencia en base de datos.
  * La grilla histórica presentaba disparidad de columnas y falta de estandarización en la adaptación de botones de acción en función del estado `CANCELADO`.
* **Mejora To-Be Implementada:**
  * Estandarización a 18 columnas exactas con paginación limpia a 15 filas.
  * Inicialización en blanco con cero peticiones automáticas para máxima velocidad de respuesta.
  * Regla estricta de 4 botones para el estado cancelado y aislamiento SoD para contratas.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-BANIMADRECON` (Consulta de Itemplan Madre y Gestión de Obra Pública).
* **Historias Hermanas:**
  * `HU-FIJ-235`: Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada (disparada al pulsar los íconos de modales o cancelación en la columna de acciones).
  * `HU-FIJ-236`: Sub-Módulo de Gestión de Obra Pública (disparada al pulsar el botón de gestión en estados `En Certificación` o `CERTIFICADO`).
* **Dependencias de Dominio Transversal:**
  * Módulo `usuarios` para la resolución de perfiles RBAC y datos de Empresa Colaboradora.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:**
  - [x] Especificación de campos, controles y eventos disparadores completada con nomenclatura Java/.NET.
  - [x] Catálogo de reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016` y mensajes asociados incorporados.
  - [x] Diagramas Mermaid validados con sintaxis poka-yoke.
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación.

* **DoD Funcional:**
  - [ ] Interfaz de usuario validada en Angular 18+ cumpliendo con las 18 columnas oficiales.
  - [ ] Paginación por defecto en 15 filas y buscador en memoria verificado por QA.
  - [ ] Límite de 15 códigos de búsqueda probado funcionalmente con despliegue de `MSG-FIJ-697`.
  - [ ] Aislamiento SoD para el perfil de contratas verificado en ambiente integrado.
