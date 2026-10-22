---
id: HU-FIJ-227
title: "Especificación Funcional: Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: Medium
last_updated: 2026-10-20
---

# HU-FIJ-227 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-227`  
> **Título:** Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-225` (Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Disponer de las acciones en fila de la grilla principal `/banIMadre` para: (1) abrir el modal interactivo de edición con el campo fecha de recepción bloqueado (solo lectura), modificar los metadatos de cliente, carta, nombre, CUI, monto, prioridad y reemplazar opcionalmente el archivo PDF oficial (máximo 40 MB); y (2) abrir el modal de organigrama jerárquico para auditar los Itemplan Hijos generados para la emisión y pago de POs de Mano de Obra (MO) y Materiales (excluyendo diseño), totalizando los costos acumulados por tramo y accediendo al análisis económico,
* **Para:** Mantener actualizada la trazabilidad documental y administrativa de la obra pública ante adendas u oficios complementarios, y auditar la ejecución física y económica de los tramos hijos sin desvirtuar el principio de desacoplamiento entre diseño y obra civil.

---

## 2. Contexto Operativo y Alcance de Negocio

En el ciclo de vida de una Obra Pública, tras el registro inicial del Itemplan Madre (`HU-FIJ-226`), ocurren dos eventos operativos fundamentales:
1. **Mutaciones Contractuales o Documentales:** Las entidades públicas solicitantes (Ministerios, Gobiernos Regionales, Concesionarias) emiten adendas, ampliaciones presupuestales, rectificaciones de número de oficio o nuevas cartas digitales. El Gestor TDP requiere modificar los metadatos de la obra madre y reemplazar el documento PDF resguardado, manteniendo estrictamente inalterable la fecha legal de recepción original para propósitos de auditoría legal.
2. **Supervisión de la Ejecución Física (Obras Hijas):** Para materializar la obra civil en campo, se generan múltiples obras hijas vinculadas a la madre (`RN-FIJ-015`). Bajo la arquitectura de negocio de Obras Públicas (`RN-FIJ-018`), el expediente madre administra exclusivamente el diseño de alta ingeniería, mientras que los hijos canalizan las órdenes de compra (POs) y pagos de Mano de Obra y Materiales. El Gestor debe inspeccionar estos hijos en un organigrama tabular consolidado con sus costos acumulados y acceder al detalle económico de cada tramo.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Despliegue del modal de edición de carta (`mdlEditarCartaMadre`) desde el ícono de lápiz de cada fila en `/banIMadre`.
  * Bloqueo inmutable de la fecha de recepción histórica (`lblFecRecepcion`), imposibilitando su modificación.
  * Modificación de metadatos: entidad cliente, número de carta/oficio, denominación de obra, CUI, presupuesto referencial y prioridad.
  * Carga opcional de un nuevo archivo digital de carta en formato `.pdf` con validación de peso máximo de 40 MB (`RN-FIJ-019`).
  * Validación obligatoria del CUI (`MSG-FIJ-665`) antes de confirmar la actualización.
  * Emisión de mensaje toast de éxito (`MSG-FIJ-666`) y actualización reactiva de la grilla principal.
  * Despliegue del modal de jerarquía de hijos (`mdlItemplanHijos`) desde el ícono de organigrama de cada fila en `/banIMadre`.
  * Grilla de 7 columnas oficiales detallando cada tramo hijo: Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado de Plan, Costo Materiales y Costo Mano de Obra (`RN-FIJ-015`).
  * Cálculo y visualización reactiva de los totalizadores de Mano de Obra y Materiales en el pie de tabla.
  * Enlace interactivo en cada fila para navegar hacia el análisis económico de la obra hija (`/getAnalisisEconomico?itemplan=[itemplan]`).
  * Restricción y exclusión de acceso a contratistas colaboradoras (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * Modificación de coordenadas satelitales o cartografía del mapa (inmutables tras el alta).
  * Liquidación técnica o certificación de partidas de campo (gestionadas en módulos posteriores).
  * Creación o alta de nuevos Itemplans Hijos (gestionada en flujos de diseño y asignación técnica).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`mdl`, `frm`, `txt`, `lbl`, `cbo`, `fup`, `btn`, `tbl`, `spn`).

### 3.1 Modal Edición de Carta de Itemplan Madre (`mdlEditarCartaMadre`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlEditarCartaMadre` | Diálogo Modal | Sí | Ventana emergente que contiene el formulario de edición de metadatos y reemplazo de PDF. | Despliegue con backdrop bloqueante. Cierre por tecla Escape o botón de descarte. |
| `lblFecRecepcion` | Cuadro de Texto / Etiqueta | Sí | Muestra la fecha original de recepción legal de la solicitud. | **Bloqueado para edición (solo lectura inmutable).** Muestra la fecha histórica en formato `YYYY-MM-DD`. |
| `txtNombreCliente` | Cuadro de Texto | Sí | Modifica el nombre de la entidad pública mandante. Evento `onInput`. | Entrada de texto requerida. Sanitización automática de espacios en blanco. |
| `txtNumeroCarta` | Cuadro de Texto | Sí | Actualiza el número formal de oficio o expediente oficial. Evento `onInput`. | Entrada alfanumérica requerida. Límite de 100 caracteres. |
| `txtNombreMadre` | Cuadro de Texto | Sí | Permite ajustar la denominación descriptiva de la obra pública. Evento `onInput`. | Entrada alfanumérica requerida. Límite de 250 caracteres. |
| `txtCui` | Cuadro de Texto | Sí | Permite actualizar el Código Único de Inversión del Estado Peruano. Evento `onInput`. | Entrada alfanumérica requerida (`RN-FIJ-018`). Si se deja en blanco emite `MSG-FIJ-665`. |
| `fupActualizarCarta` | Selector de Archivo | No | Selector opcional para reemplazar el archivo PDF oficial. Evento `onChange`. | **Exclusivo archivos `.pdf` con tamaño máximo de 40 MB** (`RN-FIJ-019`). Si no es PDF o excede 40 MB emite `MSG-FIJ-664`. |
| `txtMonto` | Cuadro de Texto / Moneda | Sí | Permite actualizar el presupuesto monetario base de la obra. Evento `onInput`. | Valor numérico positivo con máscara de soles y dos decimales. Requerido. |
| `cboPrioridad` | Selector Desplegable | Sí | Actualiza la prioridad presupuestal del expediente. Evento `onChange`. | Opciones disponibles: `SI` y `NO`. |
| `btnActualizarCarta` | Botón Primario | Sí | Valida campos requeridos y despacha la actualización. Evento `onClick`. | Botón transaccional. Activa indicador de carga `spnActualizar` durante el procesamiento. |
| `btnCancelarCarta` | Botón Secundario | Sí | Cierra la ventana modal descartando cualquier modificación realizada. Evento `onClick`. | Cierra el modal sin guardar cambios y restaura el formulario a su estado original. |

### 3.2 Modal Inspección de Jerarquía de Obras Hijas (`mdlItemplanHijos`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlItemplanHijos` | Diálogo Modal | Sí | Ventana emergente que despliega el desglose de Itemplans Hijos vinculados. | Modal de ancho extendido con backdrop oscuro y spinner de carga inicial. |
| `tblItemplanHijos` | Grilla DataTable | Sí | Despliega los Itemplans hijos asociados generados para el pago de POs de MO y Materiales. | Grilla de 7 columnas oficiales con ordenamiento por cabecera y formateo monetario. |
| `btnAnalisisEconomico` | Botón / Enlace por Fila | Sí | Redirige al módulo de Análisis Económico de la obra hija seleccionada. Evento `onClick`. | Enlace parametrizado hacia `/getAnalisisEconomico?itemplan=[itemplan]`. |
| `lblTotalMateriales` | Etiqueta de Texto | Sí | Muestra el costo total acumulado de materiales de todas las obras hijas vinculadas. | Cálculo reactivo de la sumatoria de la columna `Costo Materiales`, formateado en `S/`. |
| `lblTotalManoObra` | Etiqueta de Texto | Sí | Muestra el costo total acumulado de mano de obra de todas las obras hijas vinculadas. | Cálculo reactivo de la sumatoria de la columna `Costo Mano de Obra`, formateado en `S/`. |
| `btnCerrarModalHijos` | Botón Secundario | Sí | Cierra la ventana modal de obras hijas y retorna el foco a la bandeja. Evento `onClick`. | Cierra el modal sin alterar la grilla principal ni recargar datos innecesariamente. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con perfiles autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente se emite `HTTP 403 Forbidden`.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** La solicitud de actualización o consulta exige token Bearer JWT íntegro y vigente con claims de segmento Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso DB `285` gobierna las acciones de edición e inspección de expedientes madre. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido el acceso a la consola de gestión y edición bajo política de Segregación de Funciones (SoD).
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Toda modificación de metadatos o sustitución del archivo PDF registra inmutablemente: fecha/hora oficial UTC, usuario del Gestor responsable y valores diferenciales (delta) en la bitácora de auditoría.
* **`RN-FIJ-015` (Inspección Jerárquica de Obras Hijas para Pagos de MO y Materiales):** La acción `Ver ItemPlan Hijo` despliega exclusivamente los Itemplans hijos generados para la emisión y pago de POs de Mano de Obra y Materiales, consolidando importes independientes para salvaguardar el control presupuestal de la obra civil.
* **`RN-FIJ-018` (Desacoplamiento de Diseño y Obra en Obra Pública):** El Itemplan Madre tramita exclusivamente el expediente de diseño de alta ingeniería (estudio de suelos, expediente técnico, licencias especiales MTC). Los hijos tramitan y liquidan la obra civil física de zanja, tendido y empalme.
* **`RN-FIJ-019` (Integridad y Restricciones de Cartas PDF):** Si se reemplaza la carta oficial, el archivo debe ser estrictamente un binario `.pdf` válido con un tamaño máximo permitido de **40 MB** (`MSG-FIJ-664`), almacenado de forma segura en el repositorio documental.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-664` | Bloqueante | *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."* | El usuario intenta cargar un archivo con extensión distinta a PDF o con peso superior a 40 MB al actualizar la carta. |
| `MSG-FIJ-665` | Bloqueante | *"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."* | Intento de guardar la edición dejando el campo `txtCui` en blanco. |
| `MSG-FIJ-666` | Éxito | *"El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."* | Confirmación exitosa de la actualización de metadatos y/o reemplazo del archivo PDF. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT durante la interacción con los modales. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso de un perfil no autorizado o contratista excluida (EECC). |

---

## 5. Flujos Operativos Funcionales

### 5.1 Flujo Operativo: Edición de Carta y Metadatos de Itemplan Madre

```mermaid
flowchart TD
    StartEdit(["🟢 Inicio: Clic en ícono de lápiz (icnEditarCarta) en /banIMadre"]) --> OpenModalEdit["Abrir modal mdlEditarCartaMadre"]
    OpenModalEdit --> RenderFields["Mostrar datos cargados y lblFecRecepcion bloqueado en solo lectura"]
    
    RenderFields --> UserModifies["Gestor modifica metadatos: Cliente, Carta, Nombre, CUI, Monto, Prioridad"]
    UserModifies --> CheckReplacePDF{"¿Desea reemplazar el PDF oficial?"}
    
    CheckReplacePDF -- Sí --> SelectFile["Seleccionar archivo en fupActualizarCarta"]
    SelectFile --> ValidateFile{"¿Es archivo PDF y tamaño <= 40 MB? (RN-FIJ-019)"}
    ValidateFile -- No --> AlertInvalidPDF["Alerta MSG-FIJ-664: Archivo no válido o mayor a 40 MB"]
    AlertInvalidPDF --> SelectFile
    ValidateFile -- Sí --> AttachValidPDF["Archivo PDF preparado para reemplazo"]
    AttachValidPDF --> ClickSave["Gestor hace clic en botón 'Actualizar'"]
    
    CheckReplacePDF -- No --> ClickSave
    
    ClickSave --> ValidateCUI{"¿Campo CUI está completo? (RN-FIJ-018)"}
    ValidateCUI -- No --> AlertCUIRequired["Alerta MSG-FIJ-665: CUI requerido"]
    AlertCUIRequired --> UserModifies
    
    ValidateCUI -- Sí --> ProcessUpdate["Actualizar metadatos y reemplazar PDF si aplica (RN-FIJ-002)"]
    ProcessUpdate --> ShowToastSuccess["Desplegar notificación toast MSG-FIJ-666"]
    ShowToastSuccess --> CloseModalEdit["Cerrar modal mdlEditarCartaMadre"]
    CloseModalEdit --> RefreshGrid["Refrescar reactivamente fila en grilla /banIMadre"]
    RefreshGrid --> EndEdit(["🟢 Fin: Expediente madre actualizado"])
```

### 5.2 Flujo Operativo: Inspección Jerárquica de Obras Hijas

```mermaid
flowchart TD
    StartHijos(["🟢 Inicio: Clic en ícono de organigrama (icnVerHijos) en /banIMadre"]) --> OpenModalHijos["Abrir modal mdlItemplanHijos"]
    OpenModalHijos --> QueryChildren["Consultar obras hijas vinculadas para POs de MO y Materiales (RN-FIJ-015)"]
    QueryChildren --> RenderTable["Desplegar grilla tblItemplanHijos con 7 columnas oficiales"]
    
    RenderTable --> CalcTotals["Calcular sumatoria reactiva de Costo Materiales y Costo Mano de Obra"]
    CalcTotals --> DisplayTotals["Mostrar acumulados consolidados en lblTotalMateriales y lblTotalManoObra"]
    
    DisplayTotals --> UserAction{"¿Acción del Gestor?"}
    
    UserAction -- "Clic en Enlace Económico" --> GoAnalisis["Navegar a /getAnalisisEconomico?itemplan=[itemplan]"]
    GoAnalisis --> DisplayDetail["Auditar desglose pormenorizado de partidas de la obra hija"]
    
    UserAction -- "Clic en Cerrar" --> CloseModalHijos["Cerrar modal mdlItemplanHijos"]
    CloseModalHijos --> ReturnToGrid["Retornar foco a la grilla principal /banIMadre"]
    ReturnToGrid --> EndHijos(["🟢 Fin: Auditoría jerárquica finalizada"])
```

---

## 6. Prototipos de Pantalla y Estados UI (To-Be)

### 6.1 Modal Edición de Carta de Itemplan Madre (`mdlEditarCartaMadre`)

```text
+------------------------------------------------------------------------------------+
|  EDITAR CARTA Y METADATOS DE ITEMPLAN MADRE: M-26-10-016                           |
+------------------------------------------------------------------------------------+
|  FEC. RECEPCIÓN:    [ 15/02/2026                                              (X)] |
|  NOMBRE CLIENTE:    [ MUNICIPALIDAD METROPOLITANA DE LIMA                        ] |
|  NÚMERO CARTA:      [ OF-2026-MML-001-ADENDA                                     ] |
|  NOMBRE MADRE:      [ AMPLIACION COLECTOR NORTE Y DESVIO RED                     ] |
|  CUI:               [ 2541890                                                    ] |
|  MONTO (S/):        [ 185,000.00                                                 ] |
|  PRIORIDAD:         [ SI                                                       v ] |
|                                                                                    |
|  ACTUALIZAR CARTA (PDF): (Opcional)                                                |
|  [ Seleccionar archivo ] Adenda_Oficial_2026.pdf (18 MB)                           |
|  [OK] Archivo PDF listo para reemplazar la carta previa en el repositorio.         |
+------------------------------------------------------------------------------------+
|                                             [ Cancelar ]            [ Actualizar ] |
+------------------------------------------------------------------------------------+
  Leyenda: (X) = Campo inmutable de solo lectura (fecha legal de recepción original).
```

### 6.2 Modal Inspección de Jerarquía de Obras Hijas (`mdlItemplanHijos`)

```text
+--------------------------------------------------------------------------------------------------------------------+
|  DESGLOSE DE OBRAS HIJAS VINCULADAS: M-26-10-016                                                                   |
|  Expediente de Diseño: MEJORAMIENTO AV BRASIL · CUI: 2541890 · EECC Madre: TECHTRONIC                              |
+--------------------------------------------------------------------------------------------------------------------+
|  Itemplan Hijo   | Proyecto       | Subproyecto      | EECC        | Estado Plan | Costo MAT (S/) | Costo MO (S/)  |
|------------------+----------------+------------------+-------------+-------------+----------------+----------------|
|  26-3510900001   | OBRAS PUBLICAS | MUNICIPALIDADES  | TECHTRONIC  | En Obra     |      42,500.00 |      28,300.00 | [$]
|  26-3510900002   | OBRAS PUBLICAS | MUNICIPALIDADES  | TECHTRONIC  | Terminado   |      51,200.00 |      34,150.00 | [$]
|  26-3510900003   | OBRAS PUBLICAS | MUNICIPALIDADES  | TECHTRONIC  | En Aprobac. |      18,400.00 |      12,200.00 | [$]
+--------------------------------------------------------------------------------------------------------------------+
|  TOTALES ACUMULADOS DE LA OBRA CIVIL:                        TOTAL MAT: S/ 112,100.00 |  TOTAL MO: S/ 74,650.00    |
+--------------------------------------------------------------------------------------------------------------------+
|  Acciones: [$] = Ver Análisis Económico                                                                 [ Cerrar ] |
+--------------------------------------------------------------------------------------------------------------------+
```

---

## 7. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Actualización de Metadatos y Reemplazo de Carta PDF
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Usuario autenticado en `/banIMadre`.
* **Paso a Paso:**
  1. El Gestor localiza el expediente `M-26-10-016` en la grilla y pula el ícono de lápiz `icnEditarCarta`.
  2. Se abre el diálogo modal `mdlEditarCartaMadre`.
  3. Constata que `lblFecRecepcion` se encuentra inalterable en modo solo lectura (`15/02/2026`).
  4. Modifica el nombre de la madre a `"AMPLIACION COLECTOR NORTE Y DESVIO RED"` e incrementa el monto a `185000.00`.
  5. En `fupActualizarCarta`, adjunta el archivo `"Adenda_Oficial_2026.pdf"` de 18 MB.
  6. Presiona el botón `btnActualizarCarta`.
  7. El sistema valida las reglas de negocio, reemplaza la carta en el repositorio documental y actualiza los metadatos.
  8. Se emite la notificación toast `MSG-FIJ-666`: *"El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."*.
  9. El modal se cierra y la fila en la bandeja se actualiza de forma reactiva.

### Caso de Uso 2: Intento de Guardar con CUI Vacío
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. En el modal de edición, el Gestor borra accidentalmente el valor del control `txtCui`.
  2. Presiona el botón `btnActualizarCarta`.
  3. El sistema intercepta el envío y emite la alerta `MSG-FIJ-665`: *"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."*.
  4. La transacción se cancela y el foco retorna al campo CUI.

### Caso de Uso 3: Auditoría Jerárquica de Obras Hijas y Acceso a Análisis Económico
* **Actor:** Jefe de Ingeniería TDP (`ID 132`).
* **Paso a Paso:**
  1. En `/banIMadre`, el Jefe pulsa el ícono de organigrama `icnVerHijos` sobre la fila del expediente macro.
  2. Se abre el modal `mdlItemplanHijos` desplegando los tres tramos hijos asociados.
  3. Revisa la columna de Costo Materiales (`S/ 112,100.00`) y Costo Mano de Obra (`S/ 74,650.00`) en el pie de tabla.
  4. Para auditar los baremos del tramo `26-3510900001`, pulsa el ícono `btnAnalisisEconomico`.
  5. El sistema abre en una nueva pestaña el módulo de análisis económico de dicha obra hija.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-227 @smoke @happy_path @edit
Escenario: Edición exitosa de metadatos de Itemplan Madre con fecha de recepción bloqueada
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" pulsa el ícono de lápiz "icnEditarCarta" en una fila de la bandeja "/banIMadre"
  Cuando el sistema abre el diálogo modal "mdlEditarCartaMadre"
  Entonces el campo "lblFecRecepcion" se muestra bloqueado para edición en modo solo lectura con su fecha histórica inalterable
  Cuando el Gestor modifica el campo "txtNombreMadre" a "AMPLIACION COLECTOR NORTE", actualiza "txtMonto" a "185000.00", selecciona "cboPrioridad" en "SI" y mantiene el CUI válido
  Y presiona el botón "btnActualizarCarta"
  Entonces el microservicio backend persiste los cambios en la base de datos y registra la traza de auditoría con el usuario responsable
  Y despliega la notificación toast oficial "MSG-FIJ-666": "El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."
  Y cierra el diálogo modal refrescando los valores en la grilla principal

@HU-FIJ-227 @happy_path @replace_pdf
Escenario: Reemplazo exitoso del archivo PDF de carta oficial en modal de edición
  Dado que el Gestor se encuentra en el modal "mdlEditarCartaMadre"
  Cuando selecciona un nuevo archivo PDF válido de 18 MB en "fupActualizarCarta"
  Y presiona el botón "btnActualizarCarta"
  Entonces el sistema valida el tipo MIME y tamaño menor o igual a 40 MB
  Y reemplaza el archivo digital en el almacenamiento de objetos S3
  Y actualiza la referencia documental del expediente en base de datos
  Y emite el mensaje de confirmación oficial "MSG-FIJ-666"

@HU-FIJ-227 @negative @validation_pdf
Escenario: Error al intentar reemplazar la carta con un archivo no válido o mayor a 40 MB
  Dado que el Gestor selecciona un archivo con extensión ".xlsx" o un archivo PDF de 48 MB en "fupActualizarCarta"
  Cuando el control evalúa el archivo adjunto
  Entonces bloquea la selección y limpia el control
  Y despliega el mensaje de error oficial "MSG-FIJ-664": "El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."

@HU-FIJ-227 @negative @validation_cui
Escenario: Bloqueo de actualización por dejar el campo CUI vacío
  Dado que el Gestor borra el contenido del campo "txtCui" dejándolo en blanco
  Cuando presiona el botón "btnActualizarCarta"
  Entonces el sistema bloquea el envío transaccional
  Y despliega la notificación bloqueante oficial "MSG-FIJ-665": "El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."

@HU-FIJ-227 @alternative @cancel_edit
Escenario: Cancelación de la edición y descarte de cambios
  Dado que el Gestor realizó modificaciones sobre los campos del modal de edición
  Cuando presiona el botón "btnCancelarCarta" o la tecla Escape
  Entonces el diálogo modal se cierra de inmediato
  Y ningún cambio es persistido en base de datos ni en almacenamiento S3
  Y la fila en la grilla principal conserva sus valores previos intactos

@HU-FIJ-227 @happy_path @view_children
Escenario: Inspección jerárquica exitosa de Itemplans Hijos para pago de POs de MO y Materiales
  Dado que el Gestor pulsa el ícono de organigrama "icnVerHijos" ("Ver ItemPlan Hijo") en una fila de la bandeja "/banIMadre"
  Cuando el sistema abre la ventana modal "mdlItemplanHijos"
  Entonces consulta en backend y despliega la grilla de 7 columnas oficiales listando los tramos hijos vinculados
  Y cada fila muestra su código de Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado de Plan, Costo Materiales y Costo Mano de Obra
  Y el pie de tabla calcula reactivamente la sumatoria total en "lblTotalMateriales" y "lblTotalManoObra"
  Y cada fila dispone del enlace "btnAnalisisEconomico" para navegar al desglose pormenorizado en "/getAnalisisEconomico?itemplan=[itemplan]"

@HU-FIJ-227 @security @forbidden
Escenario: Bloqueo de mutación a usuarios sin atribuciones de edición
  Dado que un usuario sin el scope "fija:registro_itemplan_madre:edit" intenta enviar una petición PUT de actualización
  Cuando el microservicio backend intercepta la solicitud
  Entonces deniega la transacción retornando el código HTTP 403 Forbidden
```

---

## 9. Matriz de Trazabilidad y Dependencias

| Elemento | Relación | Detalle y Código Asociado |
| :--- | :---: | :--- |
| **Épica Madre** | Contenedor | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Historia Antecesora** | Prerrequisito | `HU-FIJ-225` (Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre) |
| **Historia Hermana** | Complemento | `HU-FIJ-226` (Registro y Alta de Itemplan Madre con y sin Restricción de Zona) |
| **Historia Sucesora** | Continuidad | `HU-FIJ-237` (Gestión y Asignación de Obras Hijas de Planta Externa) |
| **Flujo de Negocio** | Origen | `FL-FIJ-RT-BANIMADRE` ([bandeja_registro_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md)) |
| **Glosario del Dominio** | SSOT | [fija.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/fija.md) |
| **Reglas de Negocio** | SSOT | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-018`, `RN-FIJ-019` |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

1. **Gate 1: Inmutabilidad de la Fecha de Recepción Legal:** El control `lblFecRecepcion` se renderiza inalterable en solo lectura; bajo ninguna circunstancia se permite su edición para salvaguardar la auditoría jurídica del expediente.
2. **Gate 2: Validación Estricta de Reemplazo Documental:** Si se adjunta un nuevo archivo, este debe ser estrictamente en formato PDF con un peso máximo de 40 MB (`RN-FIJ-019`), emitiendo `MSG-FIJ-664` ante incumplimiento.
3. **Gate 3: Totalizadores Financieros Reactivos:** El modal de inspección de obras hijas calcula de forma instantánea y exacta la sumatoria de costos de Materiales y Mano de Obra en `S/` (`RN-FIJ-015`).
4. **Gate 4: Desacoplamiento de Diseño y Obra Civil:** Los hijos exhiben exclusivamente las órdenes y costos correspondientes a obra civil física, sin contaminar el expediente pericial de diseño de la madre (`RN-FIJ-018`).
