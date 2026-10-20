---
id: HU-FIJ-223
title: "Especificación Funcional: Inspección de Hijos y Habilitación Condicional de Edición"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-223 — Especificación Funcional: Inspección de Hijos y Habilitación Condicional de Edición

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Obras Públicas → Modal de Desglose de Hijos Observados (`#modalItemplanHijos`)  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Épica Relacionada:** `HL-133` (Mantenimiento de Obras Públicas)  
> **Prerrequisito Funcional:** `HU-FIJ-222` (Consulta y Filtrado en Bandeja Principal)
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) con perfil habilitado para Obras Públicas,
* **Quiero:** Abrir el modal de inspección detallada de obras hijas vinculadas a un ItemPlan Madre observado para auditar sus 10 columnas oficiales, visualizar los costos de Mano de Obra y Materiales con fila de totales al pie, y disponer del lápiz interactivo de edición única y exclusivamente en el frente que registró rechazo en validación (Diseño, Operación o ambos), además de acceder al desglose económico mediante el botón `$`,
* **Para:** Concentrar el análisis y subsanación técnica en los componentes no conformes sin alterar frentes aprobados y garantizar el control presupuestal de cada tramo constructivo.

---

## 2. Contexto Operativo y Alcance de Negocio

Un expediente macro de Obra Pública (ItemPlan Madre) agrupa múltiples tramos constructivos o sectores físicos de red ejecutados por proyectos e ingeniería de Itemplans hijos. Durante la fase de validación en la Bandeja de Validación (`/banIMadreVali`), cada tramo hijo es calificado de forma independiente en dos frentes técnicos especializados:
1. **Frente de Diseño:** Valida metrados, especificaciones técnicas, replanteos y partidas de ingeniería.
2. **Frente de Operación:** Valida interferencias en vía pública, permisos municipales y trazados en planta externa.

Cuando uno o más hijos reciben el dictamen formal de **`RECHAZAR`**, el expediente madre ingresa a la Bandeja de Observación (`HU-FIJ-222`). Desde dicha bandeja, al pulsar el ícono de flecha circular, se dispara el presente modal (`HU-FIJ-223`), cuya función operativa esencial es exponer el inventario de tramos y gobernar la habilitación selectiva de permisos de edición según el dictamen previo.

### Alcance de la Microhistoria `HU-FIJ-223`:
* **Dentro del Alcance:**
  * Despliegue del diálogo modal centrado `#modalItemplanHijosObs` con título contextual que identifica el código de la obra madre.
  * Carga asíncrona de las obras hijas en una grilla estructurada de 10 columnas oficiales.
  * Estado operativo inmutable de los hijos fijado en **`Diseño Ejecutado`**.
  * Habilitación condicional del ícono de lápiz según la regla `RN-FIJ-017`:
    * Si el hijo fue rechazado únicamente en Diseño: se muestra el lápiz solo en la columna `DISEÑO`.
    * Si el hijo fue rechazado únicamente en Operación: se muestra el lápiz solo en la columna `OPERACIÓN`.
    * Si fue rechazado en ambos frentes: ambas columnas muestran su lápiz interactivo de forma independiente.
    * Si un frente resultó aprobado o conforme: permanece en modo solo lectura sin lápiz.
  * Botón interactivo de Análisis Económico (`$`): evalúa el permiso del usuario para redirigir a la vista de auditoría de costos (`RN-FIJ-020`).
  * Fila de totales al pie de tabla: totaliza de forma matemática y reactiva los importes de Mano de Obra (MO), Materiales (MAT) y el Gran Total.
* **Fuera del Alcance:**
  * Redacción, edición o guardado del texto del comentario técnico de observación (cubierto exclusivamente en `HU-FIJ-224`).
  * Modificación de partidas económicas o presupuestales dentro de este modal.

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz del modal adopta la nomenclatura corporativa estándar con prefijos (`mdl`, `lbl`, `tbl`, `icn`, `btn`, `bdg`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlItemplanHijosObs` | Diálogo Modal | Sí | Contenedor principal del desglose de obras hijas. | Ventana emergente con backdrop oscuro bloqueante y botón de cierre en cabecera. |
| `lblTituloModal` | Etiqueta de Texto | Sí | Muestra el título y código de la obra madre inspeccionada. | Texto solo lectura con formato: `Detalle Itemplan Hijos de: [CÓDIGO MADRE]`. |
| `tblHijosObs` | Grilla DataTable Modal | Sí | Despliega las obras hijas en 10 columnas oficiales con fila de totales. | Renderizado reactivo con scroll vertical y formateo numérico monetario. |
| `lblItemplanHijo` | Etiqueta en Celda | Sí | Identificador canónico del Itemplan hijo (`AA-XXXXXXXXXX`). | Texto en Columna 4 con formato monoespaciado. |
| `bdgEstadoHijo` | Distintivo / Badge | Sí | Refleja el estado operativo de la obra hija. | Fijado e inmutable en `Diseño Ejecutado`. Color verde azulado de estado técnico. |
| `icnEditarDiseno` | Ícono Interactivo | Condicional | Abre el formulario de sustento técnico de Diseño (`HU-FIJ-224`). Evento `onClick`. | **Regla RN-FIJ-017:** Se renderiza **únicamente** si el frente Diseño fue evaluado como `RECHAZAR`. De lo contrario, se oculta mostrando solo el texto descriptivo. |
| `icnEditarOperacion` | Ícono Interactivo | Condicional | Abre el formulario de sustento técnico de Operación (`HU-FIJ-224`). Evento `onClick`. | **Regla RN-FIJ-017:** Se renderiza **únicamente** si el frente Operación fue evaluado como `RECHAZAR`. De lo contrario, se oculta mostrando solo el texto descriptivo. |
| `btnAnalisisEconomico` | Botón Ícono en Celda | Sí | Redirige al Análisis Económico de la obra hija (`$`). Evento `onClick`. | **Regla RN-FIJ-020:** Requiere permiso *"Analisis Economico"*. Si está autorizado, redirige a `/getAnalisisEconomico?itemplan=[codigo]`; si no, emite advertencia. |
| `lblCostoMo` | Etiqueta Numérica | Sí | Importe acumulado de Mano de Obra por tramo. | Formato monetario `S/ #,##0.00`. |
| `lblCostoMat` | Etiqueta Numérica | Sí | Importe acumulado de Materiales por tramo. | Formato monetario `S/ #,##0.00`. |
| `lblCostoTotal` | Etiqueta Numérica | Sí | Sumatoria de MO + Materiales por fila. | Formato monetario `S/ #,##0.00`. |
| `lblTotalMo` | Etiqueta en Pie | Sí | Sumatoria consolidada de Mano de Obra de todos los hijos. | Cálculo matemático acumulativo reactivo. |
| `lblTotalMat` | Etiqueta en Pie | Sí | Sumatoria consolidada de Materiales de todos los hijos. | Cálculo matemático acumulativo reactivo. |
| `lblGranTotal` | Etiqueta en Pie | Sí | Total general consolidado del ItemPlan Madre. | Sumatoria matemática reactiva de MO + Materiales de todos los hijos. |
| `btnCerrarModal` | Botón Secundario | Sí | Cierra el modal de hijos. Evento `onClick` o tecla Escape. | Descarta el modal y devuelve el foco a la grilla principal de `HU-FIJ-222`. |

---

## 4. Detalle de las 10 Columnas Oficiales y Fila de Totales

El modal `mdlItemplanHijosObs` presenta estrictamente las siguientes 10 columnas en su grilla interior:

| N° Columna | Nombre de Cabecera | Tipo de Dato | Formato Visual | Descripción Funcional y Regla Asociada |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **DISEÑO** | Estado y Acción | Texto + Ícono Condicional | Muestra el estado del frente de diseño. Si fue rechazado en validación, expone el ícono de lápiz `icnEditarDiseno` para registrar o consultar la observación (`RN-FIJ-017`). Si no fue rechazado, permanece en modo lectura. |
| **2** | **OPERACIÓN** | Estado y Acción | Texto + Ícono Condicional | Muestra el estado del frente operativo. Si fue rechazado en validación, expone el ícono de lápiz `icnEditarOperacion` para registrar o consultar la observación (`RN-FIJ-017`). Si no fue rechazado, permanece en modo lectura. |
| **3** | **$** | Componente de Acción | Botón Ícono Moneda | Botón de redirección hacia el módulo de Análisis Económico (`RN-FIJ-020`). Abre `/getAnalisisEconomico?itemplan=[codigo]` para auditar el detalle de partidas. |
| **4** | **ITEMPLAN** | Alfanumérico | `AA-XXXXXXXXXX` | Código unívoco del tramo de obra hija (ej: `26-1549101018`). |
| **5** | **PROYECTO** | Texto Fijo | `OBRAS PUBLICAS` | Denominación del macroproyecto institucional. |
| **6** | **SUBPROYECTO** | Texto | Nombre Catálogo | Subproyecto específico al que pertenece el tramo constructivo (ej: `MTC`). |
| **7** | **EECC** | Texto | Razón Social | Empresa Colaboradora responsable de la ejecución del tramo. |
| **8** | **ESTADO** | Estado Fijo | `Diseño Ejecutado` | Estado técnico formal del Itemplan hijo, fijado e inmutable durante la gestión de observaciones. |
| **9** | **COSTO MATERIALES** | Moneda (S/) | `S/ #,##0.00` | Costo acumulado de materiales requeridos para el tramo. |
| **10** | **COSTO MANO DE OBRA** | Moneda (S/) | `S/ #,##0.00` | Costo acumulado de mano de obra requerido para el tramo. |

### Fila de Totales al Pie de Tabla:
Al final de la grilla se ubica una fila estática destacada que consolida los importes de la totalidad de hijos vinculados:
* Celdas 1 a 8: Etiqueta combinada en negrita: `TOTAL ACUMULADO`.
* Celda 9: Sumatoria matemática de la columna `COSTO MATERIALES`.
* Celda 10: Sumatoria matemática de la columna `COSTO MANO DE OBRA`.
* Columna de Cierre: `GRAN TOTAL` que refleja el presupuesto global de obra física del expediente.

---

## 5. Reglas de Negocio Oficiales (SSOT)

### `RN-GLO-001`: Control de Acceso Centralizado RBAC
* **Condición:** Exige autenticación activa con perfiles autorizados (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`).
* **Segregación:** Las contratas solo pueden inspeccionar hijos de obras madre donde se encuentren formalmente adjudicadas.

### `RN-GLO-002`: Autenticación Mandatoria mediante Token JWT
* **Condición:** Toda llamada de recuperación de obras hijas requiere token Bearer JWT vigente con claims de segmento Fija y módulo Obras Públicas.

### `RN-FIJ-001`: Control de Acceso por Módulo
* **Condición:** El usuario debe poseer el permiso DB `300` (`ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE`).

### `RN-FIJ-017`: Habilitación Condicional del Lápiz por Frente Rechazado
* **Condición de Lógica Operativa:** El ícono interactivo de lápiz se renderiza **únicamente** en la columna cuyo frente técnico fue calificado como `RECHAZAR` durante la validación previa en `/banIMadreVali`:
  1. *Caso 1 (Rechazo exclusivo en DISEÑO):* La columna `DISEÑO` renderiza el lápiz `icnEditarDiseno`. La columna `OPERACIÓN` permanece bloqueada en solo lectura sin lápiz.
  2. *Caso 2 (Rechazo exclusivo en OPERACIÓN):* La columna `OPERACIÓN` renderiza el lápiz `icnEditarOperacion`. La columna `DISEÑO` permanece bloqueada en solo lectura sin lápiz.
  3. *Caso 3 (Rechazo en AMBOS frentes):* Tanto `DISEÑO` como `OPERACIÓN` renderizan de manera independiente sus respectivos lápices interactivos.
  4. *Caso 4 (Frente Conforme o Aprobado):* Bajo ninguna circunstancia se muestra lápiz en frentes que no presentan rechazo.

### `RN-FIJ-020`: Acceso Restringido al Análisis Económico
* **Condición:** El botón `$` en la Columna 3 exige la posesión del permiso formal *"Analisis Economico"* y scope `fija:analisis_economico:read`.
* **Comportamiento:** Si el usuario cuenta con el permiso, el sistema abre la vista `/getAnalisisEconomico?itemplan=[codigo]` en una pestaña nueva. Si carece del permiso, se deniega la navegación y se muestra una notificación de advertencia.

---

## 6. Catálogo Oficial de Mensajería y Excepciones

| Código Mensaje | Tipo | Texto Oficial en Pantalla | Causa de Disparo | Acción Esperada del Usuario |
| :--- | :---: | :--- | :--- | :--- |
| `MSG-FIJ-681` | Error | *"Hubo problemas al mostrar datos solicitados"* | Fallo en la comunicación con el microservicio o error de consulta de obras hijas. | Reintentar la apertura del modal o verificar la conexión a la red corporativa. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT de sesión mientras el modal se encontraba abierto. | Reautenticarse en el portal institucional. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de presionar el botón `$` sin el permiso de Análisis Económico (`RN-FIJ-020`). | Solicitar el rol correspondiente a la jefatura de ingeniería. |

---

## 7. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Clic en flecha circular de HU-FIJ-222"]) --> AuthCheck{"¿Posee permiso DB 300 y scope válido?"}
    
    AuthCheck -- "No" --> Denied["⚠️ Alerta MSG-FIJ-692: Acceso Denegado"]
    Denied --> EndDenied(["🔴 Fin: Cierre"])
    
    AuthCheck -- "Sí" --> LoadHijos["Cargar obras hijas de la Madre desde el backend"]
    LoadHijos --> CheckSuccess{"¿Carga exitosa?"}
    
    CheckSuccess -- "No" --> AlertError["⚠️ Alerta MSG-FIJ-681: Error al mostrar datos"]
    AlertError --> EndDenied
    
    CheckSuccess -- "Sí" --> RenderModal["Abrir Modal: mdlItemplanHijosObs (10 columnas)"]
    RenderModal --> SetStateFixed["Fijar Estado Operativo de cada hijo en: 'Diseño Ejecutado'"]
    SetStateFixed --> CalcTotals["Calcular fila de totales al pie: Mano de Obra, Materiales y Gran Total"]
    
    CalcTotals --> EvalFrontRejection{"Evaluar dictamen de rechazo previo en cada tramo (RN-FIJ-017)"}
    
    EvalFrontRejection -- "Solo rechazado en DISEÑO" --> PencilDisOnly["Renderizar lápiz ÚNICAMENTE en columna DISEÑO (Operación bloqueada)"]
    EvalFrontRejection -- "Solo rechazado en OPERACIÓN" --> PencilOpeOnly["Renderizar lápiz ÚNICAMENTE en columna OPERACIÓN (Diseño bloqueado)"]
    EvalFrontRejection -- "Rechazado en AMBOS frentes" --> PencilBoth["Renderizar lápiz en AMBAS columnas de forma independiente"]
    
    PencilDisOnly --> UserAction{"¿Qué acción ejecuta el operador?"}
    PencilOpeOnly --> UserAction
    PencilBoth --> UserAction
    
    UserAction -- "Auditar Costos ($)" --> CheckEcoPerm{"¿Posee permiso 'Analisis Economico' (RN-FIJ-020)?"}
    CheckEcoPerm -- "Sí" --> RedirectEco["Redirigir a /getAnalisisEconomico?itemplan=[codigo]"]
    CheckEcoPerm -- "No" --> DenyEco["Alerta MSG-FIJ-692: Permiso Requerido"]
    
    UserAction -- "Clic en lápiz de DISEÑO" --> OpenObsDis["Abrir Modal: OBSERVACIÓN DE DISEÑO (HU-FIJ-224)"]
    UserAction -- "Clic en lápiz de OPERACIÓN" --> OpenObsOpe["Abrir Modal: OBSERVACIÓN DE OPERACIÓN (HU-FIJ-224)"]
    UserAction -- "Cerrar Modal" --> CloseModal["Cerrar diálogo y retornar a la grilla principal"]
    
    OpenObsDis --> EndSuccess(["🟢 Fin: Traspaso a HU-FIJ-224"])
    OpenObsOpe --> EndSuccess
    CloseModal --> EndSuccess
    RedirectEco --> EndSuccess
```

---

## 8. Experiencia de Usuario y Comportamiento de Pantalla To-Be (Angular 18+)

### 8.1 Disposición Visual del Modal
* **Cabecera (`lblTituloModal`):** Barra superior con fondo diferenciado que muestra el código del ItemPlan Madre inspeccionado, el subproyecto y el botón de aspa de cierre rápido `btnCerrarModal`.
* **Cuerpo Central (`tblHijosObs`):** Tabla interactiva de 10 columnas con barras de desplazamiento horizontal y vertical. Las celdas de importe presentan alineación numérica a la derecha y formato de moneda peruana (`S/`).
* **Pie de Tabla:** Fila destacada con sombreado gris tenue que exhibe en negrita la sumatoria de Mano de Obra, Materiales y el Gran Total consolidado.
* **Barra de Acciones Inferior:** Botón secundario *"Cerrar"* que descarta el componente modal y restituye el foco en la fila correspondiente de la grilla principal.

### 8.2 Comportamiento y Reglas Reactivas en Angular
* **Evaluación Dinámica de Lápices:** En la plantilla HTML de Angular, las celdas de las columnas 1 y 2 evalúan expresiones reactivas:
  * Columna Diseño: Si `hijo.rechazadoDiseno == true`, renderiza `button.icnEditarDiseno`; de lo contrario, muestra texto estático `"Conforme"`.
  * Columna Operación: Si `hijo.rechazadoOperacion == true`, renderiza `button.icnEditarOperacion`; de lo contrario, muestra texto estático `"Conforme"`.
* **Cálculo Reactivo de Totales:** La fila de totales se computa mediante un Angular Signal (`computed()`), recalculando de forma instantánea ante cualquier actualización de la colección de hijos sin llamadas adicionales al backend.

---

## 9. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-223 @smoke @happy_path
Escenario: Apertura exitosa del modal de hijos con grilla de 10 columnas y fila de totales
  Dado que el usuario autenticado pulsa el ícono de retorno con flecha circular de un ItemPlan Madre observado
  Cuando el modal "mdlItemplanHijosObs" se despliega en pantalla
  Entonces el sistema renderiza la grilla de 10 columnas con la totalidad de obras hijas vinculadas
  Y cada fila presenta el estado inmutable "Diseño Ejecutado"
  Y el pie de tabla presenta la fila de totales consolidando Mano de Obra, Materiales y Gran Total

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación exclusiva de lápiz en Diseño por rechazo puntual
  Dado que una obra hija registró dictamen "RECHAZAR" únicamente en el frente de Diseño
  Cuando el usuario visualiza la fila de dicha obra en el modal
  Entonces la columna "DISEÑO" muestra el ícono de lápiz "icnEditarDiseno"
  Y la columna "OPERACIÓN" permanece en modo lectura sin ícono de lápiz

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación exclusiva de lápiz en Operación por rechazo puntual
  Dado que una obra hija registró dictamen "RECHAZAR" únicamente en el frente de Operación
  Cuando el usuario visualiza la fila de dicha obra en el modal
  Entonces la columna "OPERACIÓN" muestra el ícono de lápiz "icnEditarOperacion"
  Y la columna "DISEÑO" permanece en modo lectura sin ícono de lápiz

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación independiente de ambos lápices por rechazo bipartito
  Dado que una obra hija fue rechazada tanto en Diseño como en Operación en la validación técnica
  Cuando el usuario visualiza la fila correspondiente en el modal
  Entonces la columna "DISEÑO" muestra su lápiz interactivo independiente "icnEditarDiseno"
  Y la columna "OPERACIÓN" muestra su lápiz interactivo independiente "icnEditarOperacion"

@HU-FIJ-223 @security @analisis_economico
Escenario: Acceso autorizado al módulo de Análisis Económico
  Dado que el usuario cuenta con el scope "fija:analisis_economico:read"
  Cuando pulsa el botón "$" en la fila de un Itemplan hijo
  Entonces el sistema abre en una nueva pestaña la ruta "/getAnalisisEconomico?itemplan=[codigo]"
  Y expone la auditoría de costos y partidas asignadas

@HU-FIJ-223 @negative @error_service
Escenario: Manejo controlado de fallos en el servicio de consulta de obras hijas
  Dado que ocurre una interrupción de conectividad con el microservicio durante la apertura del modal
  Cuando el sistema intenta recuperar los hijos observados de la obra madre
  Entonces despliega la alerta de error "MSG-FIJ-681": "Hubo problemas al mostrar datos solicitados"
  Y mantiene el diálogo en estado controlado permitiendo reintentar la operación
```

---

## 10. Trazabilidad, Dependencias y Quality Gates Funcionales

### 10.1 Matriz de Trazabilidad Funcional
* **Macroproceso Origen:** Proceso 120 de `matriz_fija.csv` (Inspección de Hijos y Habilitación Condicional de Edición).
* **Épica Principal:** `HL-133` (Mantenimiento de Proyectos de Obras Públicas).
* **Flujo Relacionado:** `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md)).
* **Historia Precedente:** `HU-FIJ-222` (Consulta y Filtrado en Bandeja Principal).
* **Historia Sucesora:** `HU-FIJ-224` (Registro de Sustento Técnico y Circuito de Notificación para Subsanación).

### 10.2 Quality Gates Funcionales
1. **Comprobación de Aislamiento de Lápices:** Pruebas de regresión automatizadas que verifiquen que un hijo sin rechazo jamás exponga el lápiz interactivo en ninguna columna.
2. **Validación de Integridad Numérica:** Verificación de que la suma de las columnas individuales coincida exactamente al céntimo con los valores expuestos en la fila de totales al pie.
3. **Control de Navegación Segura:** Confirmación de que el botón `$` bloquee el acceso si el usuario carece del permiso de Análisis Económico.
