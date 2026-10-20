---
id: HU-FIJ-222
title: "Especificación Funcional: Consulta y Filtrado de ItemPlan Madre Observados"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-222 — Especificación Funcional: Consulta y Filtrado de ItemPlan Madre Observados

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Obras Públicas → Bandeja de Observación de ItemPlan Madre (`/banIMadreObs`)  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Épica Relacionada:** `HL-133` (Mantenimiento de Obras Públicas)
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) con perfil habilitado para Obras Públicas,
* **Quiero:** Consultar y filtrar el catálogo consolidado de expedientes de ItemPlan Madre que registran observaciones por rechazo técnico en validación, inspeccionando sus 14 columnas de datos y accediendo a la lista de obras hijas exclusivamente mediante el ícono de retorno con flecha circular,
* **Para:** Identificar con precisión las obras macro que requieren subsanación técnica y coordinar el levantamiento de observaciones sin permitir alteraciones indebidas desde la vista consolidada.

---

## 2. Contexto Operativo y Alcance de Negocio

El subproyecto de Obras Públicas centraliza proyectos de alta envergadura donde Telefónica del Perú interactúa con entidades mandantes (MTC, ATU, Gobiernos Regionales y Municipalidades). Durante la ejecución de los proyectos, los expedientes técnicos de las obras hijas asociadas al ItemPlan Madre se someten a un proceso bipartito de evaluación en la Bandeja de Validación (`/banIMadreVali`):
1. **Frente Técnico de Diseño:** Validación de planos, metrados, cálculos estructurales y especificaciones técnicas.
2. **Frente Técnico de Operación:** Validación de interferencias en planta externa, trazados en vía pública y factibilidad de campo.

Si una obra hija recibe un dictamen formal de **`RECHAZAR`** en cualquiera de estos dos frentes (o en ambos), el ItemPlan Madre es derivado automáticamente a la **Bandeja de Observación de ItemPlan Madre** (`/banIMadreObs`).

### Alcance de la Microhistoria `HU-FIJ-222`:
* **Dentro del Alcance:**
  * Acceso seguro a la bandeja principal `/banIMadreObs` condicionado al permiso y perfil del usuario.
  * Filtro superior por código canónico de ItemPlan Madre (`M-AA-MM-XXX`).
  * Despliegue de la grilla de datos con sus 14 columnas oficiales completas.
  * Navegación exclusiva mediante el ícono de flecha circular en la Columna 1 para derivar al modal de obras hijas (`HU-FIJ-223`).
  * Controles utilitarios de tabla: buscador reactivo en cliente, paginador fijo por defecto en 15 filas, ordenamiento por columnas (sorting), impresión y exportación de datos.
  * Restricción multi-tenant por contrata: si el usuario es una Empresa Colaboradora (EECC), visualiza exclusivamente las obras asignadas a su contrata.
* **Fuera del Alcance:**
  * Desglose detallado de las obras hijas y sus costos (cubierto en `HU-FIJ-223`).
  * Edición o registro de comentarios técnicos de observación (cubierto en `HU-FIJ-224`).
  * Edición directa de campos del ItemPlan Madre desde la grilla principal (terminantemente prohibido por la regla `RN-FIJ-016`).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta el estándar corporativo de controles web con nomenclatura canónica de prefijos (`txt`, `btn`, `cbo`, `tbl`, `icn`, `bdg`, `pnl`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `pnlFiltros` | Contenedor Panel | Sí | Agrupa los controles superiores de búsqueda y filtrado. | Disposición horizontal superior con tarjeta visual destacada. |
| `txtItemplanMadre` | Cuadro de Texto | No | Captura el código del ItemPlan Madre para búsqueda puntual. Evento `onKeyUp.enter` o clic en `btnConsultar`. | Acepta estructura canónica `M-AA-MM-XXX`. Si se ingresan caracteres inválidos, emite advertencia `MSG-FIJ-651`. |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta asíncrona hacia el servidor. Evento `onClick`. | Permanece habilitado. Despliega indicador visual de carga durante la llamada. |
| `txtBuscar` | Cuadro de Texto | No | Filtro reactivo en cliente sobre la grilla visible. Evento `onInput`. | Filtra en tiempo real sobre las 14 columnas de la tabla sin requerir peticiones al servidor. |
| `cboPaginacion` | Selector Desplegable | Sí | Controla el número de filas mostradas por vista. Evento `onChange`. | Fijo por defecto en `15 Filas`. Opciones permitidas: 15, 25, 50 y 100 filas. |
| `tblItemplanMadreObs` | Grilla de Datos | Sí | Muestra el listado de expedientes observados en 14 columnas. | Admite ordenamiento por columnas (sorting), filas alternadas y paginación reactiva. |
| `icnVerHijos` | Ícono de Acción en Fila | Sí | Despliega el modal de inspección de obras hijas. Evento `onClick`. | Ícono exclusivo de flecha circular en Columna 1. Abre el modal correspondiente a `HU-FIJ-223`. |
| `btnImprimir` | Botón Utilitario | No | Prepara la grilla para impresión física o PDF. Evento `onClick`. | Invoca el diálogo de impresión con estilos optimizados de hoja de estilo. |
| `btnPantallaCompleta` | Botón Utilitario | No | Expande la grilla al área completa de pantalla. Evento `onClick`. | Alterna el modo expandido para facilitar la visualización de las 14 columnas. |
| `btnDescargar` | Botón Utilitario | No | Exporta los registros mostrados a hoja de cálculo. Evento `onClick`. | Descarga el archivo estructurado con las 14 columnas oficiales de la grilla. |

---

## 4. Detalle de las 14 Columnas Oficiales de la Grilla Principal

Conforme al estándar del proceso homologado en producción, la grilla `tblItemplanMadreObs` se compone exactamente de las siguientes 14 columnas:

| N° Columna | Nombre de Cabecera | Tipo de Dato | Formato Visual | Descripción Funcional y Regla Asociada |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Acción** | Componente Interactivo | Ícono de Flecha Circular | **Invariante Crítica (`RN-FIJ-016`):** Muestra **única y exclusivamente** el ícono de retorno con flecha circular (*"Ver hijo de Itemplan Madre"*). Queda terminantemente prohibido mostrar ícono de lápiz o botones de edición en la tabla principal. Al pulsar el ícono, abre el modal de hijos (`HU-FIJ-223`). |
| **2** | **ITEMPLAN MADRE** | Alfanumérico | `M-AA-MM-XXX` | Código único e inmutable del expediente madre de obra pública (ej. `M-26-10-016`). |
| **3** | **ITEMPLAN HIJOS** | Numérico Entero | `0..N` | Cantidad total de tramos o proyectos hijos vinculados a la obra macro. |
| **4** | **NOMBRE** | Texto | Texto Libre | Denominación descriptiva oficial de la obra pública asignada por la entidad. |
| **5** | **PROYECTO** | Texto | Fijo | Muestra invariablemente el texto `OBRAS PUBLICAS`. |
| **6** | **SUB PROYECTO** | Texto | Nombre Catálogo | Subproyecto de obra pública asignado (ej. `MTC`, `ATU`, `MUNI LIMA`). |
| **7** | **PRIORIDAD** | Estado / Badge | `SI` (Rojo) / `NO` (Gris) | Distintivo visual que resalta obras macro de atención urgente por cronograma. |
| **8** | **MONTO** | Numérico Decimal | `S/ #,##0.00` | Presupuesto total asignado a la obra pública en moneda nacional (soles). |
| **9** | **SOLICITUD** | Alfanumérico | Texto | Identificador unívoco de la solicitud presupuestal asociada al expediente. |
| **10** | **ORDEN DE COMPRA** | Alfanumérico | Numérico SAP | Número formal de Orden de Compra emitido en SAP (si la obra cuenta con OC). |
| **11** | **EECC** | Texto | Razón Social | Empresa Colaboradora adjudicada para la ejecución de los trabajos. |
| **12** | **ENCARGADO** | Texto | Nombre y Apellido | Gestor técnico o supervisor de ingeniería de Telefónica responsable del control. |
| **13** | **NÚMERO DE CARTA** | Texto | Alfanumérico Oficial | Número de oficio, carta o requerimiento formal remitido por la entidad mandante. |
| **14** | **FECHA DE RECEPCIÓN** | Fecha | `DD/MM/YYYY` | Fecha formal de ingreso del expediente técnico al sistema de gestión. |

---

## 5. Reglas de Negocio Oficiales y Validación Algorítmica

### `RN-GLO-001`: Control de Acceso Centralizado RBAC
* **Condición:** El acceso a la bandeja `/banIMadreObs` se encuentra restringido a usuarios con sesión activa que pertenezcan a los perfiles oficiales autorizados:
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`)
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`)
  * `DESPLIEGUE_SOPORTE` (ID `106`)
  * `TI_SOPORTE` (ID `149`)
* **Comportamiento ante Incumplimiento:** Si un usuario no autenticado o con perfil no autorizado intenta ingresar, el sistema interrumpe la navegación y retorna la alerta `MSG-FIJ-692` (*"Acceso denegado: No cuenta con el permiso requerido para esta acción."*).

### `RN-GLO-002`: Autenticación Mandatoria mediante Token JWT
* **Condición:** Toda comunicación entre la interfaz de usuario y los servicios de backend debe incluir un token Bearer JWT válido en la cabecera `Authorization`.
* **Comportamiento ante Caducidad:** Si el token expira o es revocado durante la sesión, el sistema finaliza la operación y despliega el mensaje `MSG-FIJ-691` (*"Su sesión ha expirado, ingrese nuevamente al sistema."*), redirigiendo al portal de autenticación.

### `RN-FIJ-001`: Control de Acceso Específico por Módulo y SoD
* **Condición:** El usuario debe contar con el permiso de base de datos `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300`.
* **Regla de Segregación por Empresa (Multi-tenant):**
  * Para usuarios con perfil de Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS`), el sistema filtra de manera estricta y transparente los registros correspondientes a su empresa colaboradora.
  * Para usuarios Gestores TDP y Soporte, el sistema permite visualizar las obras de todas las contratas a nivel nacional o regional.

### `RN-FIJ-015`: Condición de Ingreso por Derivación desde Validación
* **Condición:** La bandeja `/banIMadreObs` no permite la creación libre de expedientes. Lista **exclusivamente** aquellos ItemPlan Madre que tengan al menos una obra hija con registro de rechazo técnico (`RECHAZAR` en Diseño, `RECHAZAR` en Operación o `RECHAZAR` en ambos) generado desde la Bandeja de Validación (`/banIMadreVali`).
* **Comportamiento ante Cero Coincidencias:** Si para los filtros aplicados no existen obras macro con observaciones activas, el sistema muestra la grilla vacía con el mensaje `MSG-FIJ-653`.

### `RN-FIJ-016`: Navegación Exclusiva por Flecha Circular en Grilla Principal
* **Condición de Integridad de Interfaz:** La Columna 1 ("Acción") de la grilla principal debe renderizar exclusivamente el ícono interactivo de flecha circular (*"Ver hijo de Itemplan Madre"*).
* **Restricción Expresa:** Queda terminantemente prohibido incluir íconos de lápiz, botones de borrado o controles de edición directa sobre la tabla principal. La gestión de observaciones se canaliza estrictamente dentro del modal secundario de hijos (`HU-FIJ-223`).

---

## 6. Catálogo Oficial de Mensajería y Excepciones

| Código Mensaje | Tipo | Texto Oficial en Pantalla | Causa de Disparo | Acción Esperada del Usuario |
| :--- | :---: | :--- | :--- | :--- |
| `MSG-FIJ-651` | Advertencia | *"Debe ingresar un código de ItemPlan Madre válido para consultar."* | El usuario ingresa un código que no cumple con el formato `M-AA-MM-XXX` o caracteres extraños. | Corregir el formato del código en el campo de texto antes de presionar Consultar. |
| `MSG-FIJ-653` | Informativo | *"No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."* | No existen obras macro derivadas por rechazo que coincidan con los criterios de búsqueda. | Verificar el código ingresado o comprobar si la obra ya fue subsanada en validación. |
| `MSG-FIJ-681` | Error | *"Hubo problemas al mostrar datos solicitados"* | Interrupción de comunicación con los servicios o fallo temporal de red. | Reintentar la consulta o comunicarse con la mesa de ayuda de soporte TI. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token de sesión por inactividad. | Reingresar credenciales en el portal centralizado. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso sin permiso DB 300 o sin scope autorizado. | Solicitar la asignación del rol al administrador de accesos. |

---

## 7. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Usuario accede a /banIMadreObs"]) --> AuthCheck{"¿Posee permiso DB 300 y scope válido?"}
    
    AuthCheck -- "No" --> Denied["⚠️ Alerta MSG-FIJ-692: Acceso Denegado"]
    Denied --> EndDenied(["🔴 Fin: Redirección al Inicio"])
    
    AuthCheck -- "Sí" --> CheckRole{"¿Perfil del Usuario?"}
    CheckRole -- "EECC (Contrata)" --> FilterEECC["Aplicar filtro obligatorio por EECC del usuario"]
    CheckRole -- "Gestor TDP / Soporte" --> FilterAll["Permitir consulta global de todas las EECC"]
    
    FilterEECC --> LoadGrid["Consultar ItemPlan Madre con hijos en estado de rechazo (RN-FIJ-015)"]
    FilterAll --> LoadGrid
    
    LoadGrid --> HasRecords{"¿Existen obras observadas?"}
    HasRecords -- "No" --> EmptyMsg["ℹ️ Mensaje MSG-FIJ-653: Sin registros coincidentes"]
    EmptyMsg --> WaitAction["Esperar nuevos criterios de consulta"]
    
    HasRecords -- "Sí" --> RenderGrid["Renderizar Grilla con 14 columnas oficiales"]
    RenderGrid --> CheckCol1["Columna 1: Renderizar EXCLUSIVAMENTE ícono de flecha circular (RN-FIJ-016)"]
    CheckCol1 --> UserInteraction{"¿Qué acción ejecuta el operador?"}
    
    UserInteraction -- "Buscar por Código Específico" --> EnterCode["Ingresar código en txtItemplanMadre y presionar btnConsultar"]
    EnterCode --> ValidateSyntax{"¿Formato canónico M-AA-MM-XXX?"}
    ValidateSyntax -- "No" --> AlertFormat["⚠️ Alerta MSG-FIJ-651: Formato no válido"]
    AlertFormat --> WaitAction
    ValidateSyntax -- "Sí" --> LoadGrid
    
    UserInteraction -- "Filtrar en Caliente" --> FastFilter["Ingresar texto en txtBuscar"]
    FastFilter --> ReactFilter["Filtrar reactivamente sobre las 14 columnas en cliente"]
    
    UserInteraction -- "Inspeccionar Hijos Observados" --> ClickCircle["Clic en ícono de flecha circular 'Ver hijo de Itemplan Madre'"]
    ClickCircle --> OpenModal["Abrir Modal: Itemplan Hijos del Itemplan Madre (HU-FIJ-223)"]
    OpenModal --> EndSuccess(["🟢 Fin: Traspaso a HU-FIJ-223"])
```

---

## 8. Experiencia de Usuario y Comportamiento de Pantalla To-Be (Angular 18+)

### 8.1 Disposición Visual y Layout
* **Cabecera Funcional:** Presenta el título del módulo *"Bandeja de Observación de ItemPlan Madre"*, con panel de filtros superior integrado (`pnlFiltros`) que contiene el control de búsqueda por código `txtItemplanMadre` y el botón primario `btnConsultar`.
* **Barra de Herramientas de Grilla:** Ubicada inmediatamente sobre la tabla. Alinea a la izquierda el selector de densidad `cboPaginacion` (predeterminado en 15 filas) y a la derecha el cuadro de búsqueda rápida `txtBuscar` junto a la botonera utilitaria (imprimir, pantalla completa y descargar).
* **Contenedor de Tabla:** Tabla responsiva estructurada con `mat-table` con scroll horizontal suave para alojar las 14 columnas sin compresión de datos.

### 8.2 Comportamiento y Feedback Reactivo
* **Carga Inicial Asíncrona:** Durante la recuperación de expedientes, la grilla despliega un indicador visual de carga (spinner reactivo) y desactiva temporalmente el botón `btnConsultar` para prevenir solicitudes concurrentes.
* **Buscador en Tiempo Real:** El input `txtBuscar` opera mediante una suscripción reactiva (`debounceTime: 250ms`), filtrando instantáneamente sobre el dataset cargado en memoria sin saturar el servidor.
* **Interacción en Columna de Acciones:** Al posicionar el cursor sobre el ícono de flecha circular `icnVerHijos`, el sistema muestra un tooltip descriptivo: *"Ver hijo de Itemplan Madre"*. Al hacer clic, se activa una transición modal fluida con backdrop oscuro que bloquea el fondo.

---

## 9. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-222 @smoke @happy_path
Escenario: Acceso exitoso y renderizado inicial de las 14 columnas
  Dado que el usuario autenticado cuenta con el perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y permiso DB 300
  Cuando ingresa a la ruta "/banIMadreObs"
  Entonces el sistema carga la bandeja mostrando sus 14 columnas oficiales
  Y la primera columna "Acción" muestra únicamente el ícono de retorno con flecha circular
  Y ninguna fila de la grilla principal muestra botón ni ícono de lápiz de edición
  Y la tabla presenta la paginación fija de 15 filas por defecto

@HU-FIJ-222 @happy_path @multi_tenant
Escenario: Restricción de visualización por empresa colaboradora (EECC)
  Dado que el usuario autenticado cuenta con el perfil "TERRITORIO_INGENIERIA_CONTRATAS" asignado a "DOMINION"
  Cuando consulta la bandeja de observaciones
  Entonces el sistema retorna únicamente los expedientes de ItemPlan Madre cuya columna "EECC" es "DOMINION"
  Y no se muestran expedientes correspondientes a otras contratas

@HU-FIJ-222 @happy_path @filter
Escenario: Filtrado puntual por código canónico de ItemPlan Madre
  Dado que el operador se encuentra en la bandeja "/banIMadreObs"
  Cuando ingresa el código "M-26-10-016" en el control "txtItemplanMadre" y presiona "btnConsultar"
  Entonces el sistema ejecuta la búsqueda asíncrona en el servidor
  Y renderiza exclusivamente la fila correspondiente al código "M-26-10-016"
  Y expone la cantidad de Itemplan hijos asociados y el monto total asignado

@HU-FIJ-222 @negative @validation
Escenario: Bloqueo de consulta por código con formato inválido
  Dado que el usuario ingresa "MADRE_2026_ERR" en "txtItemplanMadre"
  Cuando pulsa el botón "btnConsultar"
  Entonces el sistema detecta que la estructura no coincide con "M-AA-MM-XXX"
  Y bloquea la ejecución de la consulta
  Y despliega la alerta modal "MSG-FIJ-651": "Debe ingresar un código de ItemPlan Madre válido para consultar."
  Y mantiene los registros previos en la grilla sin alteración

@HU-FIJ-222 @negative @not_found
Escenario: Búsqueda de obra macro sin observaciones registradas
  Dado que el usuario consulta un código canónico "M-26-10-888" que no posee rechazos en validación
  Cuando pulsa el botón "btnConsultar"
  Entonces el backend retorna un listado vacío de resultados
  Y el sistema despliega el mensaje informativo "MSG-FIJ-653": "No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."

@HU-FIJ-222 @security @access_denied
Escenario: Intento de acceso sin perfil ni permiso DB 300
  Dado que un usuario sin el permiso "ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE" intenta navegar a "/banIMadreObs"
  Cuando se inicializa el componente web
  Entonces el sistema cancela la carga de la vista
  Y despliega la alerta "MSG-FIJ-692": "Acceso denegado: No cuenta con el permiso requerido para esta acción."
  Y redirige la navegación hacia la pantalla de inicio
```

---

## 10. Trazabilidad, Dependencias y Quality Gates Funcionales

### 10.1 Matriz de Trazabilidad Funcional
* **Macroproceso Origen:** Proceso 119 de `matriz_fija.csv` (Bandeja de Observaciones ItemPlan Madre).
* **Épica Principal:** `HL-133` (Mantenimiento de Proyectos de Obras Públicas).
* **Flujo Relacionado:** `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md)).
* **Historias Sucesoras Directas:**
  * `HU-FIJ-223`: Inspección de Hijos y Habilitación Condicional de Edición por Frente Rechazado.
  * `HU-FIJ-224`: Registro de Sustento Técnico y Circuito de Notificación para Subsanación.

### 10.2 Quality Gates Funcionales
1. **Verificación de Invariante de Interfaz:** Inspección visual y automatizada confirmando que la Columna 1 solo renderiza la flecha circular y que no existe ningún ícono de lápiz en la tabla principal.
2. **Homologación de Datos:** Coincidencia exacta de las 14 columnas oficiales contra el catálogo legado de Plan Obra 2.0.
3. **Validación de Segregación:** Pruebas de caja negra asegurando que un usuario de contrata A jamás visualice registros de contrata B.
