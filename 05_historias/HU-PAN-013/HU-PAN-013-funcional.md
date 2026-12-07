---
id: HU-PAN-013
title: "Especificación Funcional: Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre"
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-007
  - RN-PAN-019
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-013 -- Especificación Funcional: Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-003` Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-013`
* **Título:** Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Bandeja Validación de Obras
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio)
* **Flujo Oficial Asociado:** [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md) (`FLUJO-PAN-003`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-013-input.md` y el flujo oficial `FLUJO-PAN-003`, formalizando la bandeja de solo lectura de obras pre-liquidadas, el cálculo consolidado de órdenes vigentes (`RN-PAN-006`), la clasificación de `Estado Nivel` y alertas de quiebre (`RN-PAN-007`), la descarga directa de pruebas y actas desde almacenamiento cloud y la integración con los modales de auditoría (`HU-PAN-010`, `HU-PAN-012`, `HU-PAN-014`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Validador Técnico / Gestor Pangea:** Para consultar de manera centralizada la relación de obras hijas en etapa de pre-liquidación técnica, auditando el nivel de validación alcanzado (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`), verificando el monto total consolidado de sus órdenes de pedido vigentes, fiscalizando las alertas de quiebre histórico con sus motivos de rechazo y descargando directamente las evidencias de pruebas de estación y actas oficiales custodiadas en almacenamiento cloud.
  * **Empresa Colaboradora (EECC):** Para supervisar el estado de validación técnica asignado a sus obras ejecutadas en pre-liquidación, identificando oportunamente aquellas con dictamen de rechazo o alerta de quiebre para conocer las causales históricas observadas, sin riesgo de alteración documental.
  * **Auditor Técnico / Jefatura de Obra:** Para realizar la trazabilidad y fiscalización integral de los antecedentes de liquidación técnica, garantizando la inmutabilidad de los costos consolidados, la consistencia de los dictámenes por nivel y la custodia inalterable de expedientes de pruebas y actas oficiales.
* **Quiero:** Disponer de una bandeja especializada de consulta histórica y auditoría operativa que liste de forma paginada las obras en estado `Pre-Liquidado`, visibilizando su Obra Madre (`Item plan Madre` e `IPM Nombre`), `Nombre Plan`, `Subproyecto`, `EECC`, `Estado Obra`, `Estado Nivel`, el monto `Total` consolidado de órdenes de pedido vigentes de Materiales (`MAT`) y Mano de Obra (`MO`) excluyendo órdenes canceladas o anuladas, el indicador interactivo de alerta de quiebre histórico (motivo, usuario y fecha), los botones de descarga directa de evidencias de pruebas de estación y actas oficiales desde almacenamiento cloud, los accesos a los modales de `Bitácora de Situaciones` (`HU-PAN-012`), `Evidencia de Campo` (`HU-PAN-010`), `Detalle General de Partidas` y `Observación` (`HU-PAN-014`), el buscador rápido y las opciones de exportación (`Excel`, `CSV`, `PDF`); en un entorno 100% de solo lectura e idempotente que excluya cualquier acción mutativa legacy.
* **Para:** Centralizar la supervisión y auditoría del proceso de validación técnica en una consola ágil, transparente e inmutable, permitiendo a gestores y contratistas fiscalizar niveles de aprobación y quiebres históricos sin generar escrituras ni alteraciones accidentales en el repositorio histórico.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Validador Técnico / Gestor Pangea** | Nacional (todas las obras hijas en `Pre-Liquidado`) | Consultar y filtrar la bandeja, inspeccionar alertas de quiebre, descargar pruebas/actas, abrir modales de auditoría (`HU-PAN-010`, `HU-PAN-012`, `HU-PAN-014`) y exportar grilla. | Solo lectura estricta; sin aprobar/rechazar niveles, cargar actas ni editar observaciones o cotizaciones. |
| **Empresa Colaboradora (EECC)** | Exclusivo sobre obras pre-liquidadas asignadas a su contrata (`RN-GLO-002`) | Supervisar estado de nivel, revisar motivos de quiebre, descargar pruebas/actas de sus obras, abrir modales de auditoría y exportar su vista filtrada. | Acceso y descargas denegados para obras de otras contratas (`MSG-ERR-001`). |
| **Auditor Técnico / Jefatura de Obra** | Nacional (todas las contratas) | Fiscalizar montos consolidados, niveles de validación, historial de quiebres, evidencias, bitácoras y partidas, así como exportar reportes. | Solo lectura estricta; cero facultades de modificación. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En los proyectos de infraestructura FTTH y cableado de edificios de PangeaCo, una vez concluida la ejecución física en campo (`En Obra`), el Itemplan Hijo ingresa a la etapa de pre-liquidación técnica (`Pre-Liquidado`). Durante esta fase, los validadores técnicos revisan los reportes de reflectometría, sustentos fotográficos y partidas valorizadas para emitir conformidad en dos instancias (`Nivel 1` y `Nivel 2`) antes del cierre definitivo (`Terminado`).

En el sistema anterior, la **Bandeja Validación de Obras** combinaba la visualización de registros con controles operativos de escritura (aprobar nivel, rechazar con retroceso de estado a `En Obra`, cargar actas oficiales, editar observaciones, subir archivos comprimidos de evidencia y editar cotizaciones). En la plataforma target, esta consola se desacopla como una vista de auditoría histórica 100% de solo lectura e idempotente (`RN-PAN-005`), garantizando la integridad de los montos consolidados (`RN-PAN-006`) y la consulta ágil de quiebres y sustentos documentales sin efectos secundarios.

### 2.2 Matriz de Controles y Campos en Pantalla

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera de Pantalla: "VALIDACIÓN"** | Encabezado de sección | Sí | Muestra el título principal `"VALIDACIÓN"` acompañado de la ruta de navegación contextual `Panel > Validación`. |
| **Buscador General Rápido** | Campo de texto de búsqueda | No | Filtra los registros de la grilla por criterios libres (código de Itemplan, nombre del plan, Obra Madre, subproyecto o contrata). |
| **Selector de Registros por Página** | Lista desplegable | Sí | Permite definir el tamaño de página de la grilla (`10`, `25`, `50` o `100` registros por bloque). |
| **Botonera de Exportación** | Grupo de botones de descarga | No | Genera y descarga la vista visible o filtrada de la bandeja en formatos estándar `Excel`, `CSV` o `PDF`, respetando el ámbito de seguridad del usuario. |
| **Columna `Acción`** | Contenedor de acciones por fila | Sí | Agrupa los controles de auditoría y descarga habilitados para cada obra: alerta de quiebre (condicional), descarga de pruebas (condicional), descarga de acta (condicional), bitácora de situaciones, evidencia de campo, detalle de partidas y observación. |
| **Acción: Alerta de Quiebre Histórico** | Indicador interactivo de alerta | No | Visible únicamente cuando la obra registra un quiebre técnico histórico activo (`RN-PAN-007`). Al interactuar o posicionar el cursor, despliega el motivo detallado del rechazo, el usuario responsable y la fecha del incidente. Si no existe quiebre, no se muestra. |
| **Acción: Descargar Evidencia de Pruebas** | Botón de descarga | No | Visible y activo cuando la obra posee reporte de pruebas de reflectometría o conectividad custodiado en almacenamiento cloud. Inicia la descarga directa al navegador; si el archivo no está disponible, notifica `MSG-PAN-020`. Si no existe registro de pruebas, se oculta o deshabilita. |
| **Acción: Descargar Acta de Obra** | Botón de descarga | No | Visible cuando la obra posee documento oficial de acta de culminación custodiado en almacenamiento cloud. Inicia la descarga directa al navegador; ante indisponibilidad del archivo, notifica `MSG-PAN-020`. Si no cuenta con acta, no se muestra. |
| **Acción: "Bitácora de Situaciones"** | Botón de acción por fila | Sí | Abre el modal transversal de solo lectura `"Bitácora de Situaciones"` (`HU-PAN-012`) con la cronología de reportes de campo y descarga de adjuntos. |
| **Acción: "Evidencia de Campo"** | Botón de acción por fila | Sí | Abre el modal transversal de solo lectura `"Evidencias"` (`HU-PAN-010`) con fotografías y documentos de campo, usuario de carga, fecha y validaciones. |
| **Acción: "Ver Detalle de Partidas"** | Botón de acción por fila | Sí | Abre el modal `"Detalle General"` (`HU-PAN-014`) con el desglose de partidas de mano de obra, cantidades efectivas y no efectivas. |
| **Acción: "Ver Observación"** | Botón de acción por fila | Sí | Abre el modal `"OBSERVACIÓN"` (`HU-PAN-014`) en modalidad solo lectura con el comentario técnico registrado en bandeja. |
| **Columna `Itemplan`** | Texto alfanumérico | Sí | Código identificador de 13 caracteres de la obra hija (ej. `22-2130726983`). |
| **Columna `Item plan Madre`** | Texto alfanumérico | Sí | Código identificador de la Obra Madre rectora vinculada (`RN-PAN-001`, ej. `M-EXT-22-04-001`), o guion (`-`) si no registra madre. |
| **Columna `Nombre Plan`** | Texto descriptivo | Sí | Denominación comercial o técnica de la obra hija (ej. `LONDRES 166`). |
| **Columna `IPM Nombre`** | Texto descriptivo | No | Denominación formal de la Obra Madre asociada, o guion (`-`) si no está registrada. |
| **Columna `Subproyecto`** | Texto descriptivo | Sí | Subproyecto técnico al que pertenece la obra (ej. `PANGEA C.E RESIDENCIAL OVERLAY - INTEGRAL`). |
| **Columna `EECC`** | Texto descriptivo | Sí | Razón social de la Empresa Colaboradora responsable de la ejecución (ej. `HF TELECOM`, `HUAWEI`, `COMFICA`). |
| **Columna `Estado Obra`** | Texto descriptivo | Sí | Estado operativo de la obra dentro del ciclo de vida (acotado a `Pre-Liquidado` en esta bandeja). |
| **Columna `Estado Nivel`** | Indicador de estado | Sí | Nivel de validación técnica alcanzado (`RN-PAN-007`): `PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2` o `RECHAZADO`. |
| **Columna `Total`** | Métrica monetaria (S/.) | Sí | Costo total consolidado de la obra en Soles (ej. `S/. 2,939.43`), sumando los montos finales de las órdenes vigentes `MAT` y `MO` y excluyendo estrictamente órdenes canceladas o anuladas (`RN-PAN-006`). |
| **Paginador Numérico e Información de Registros** | Control de paginación | Sí | Exhibe el rango mostrado y total general (`"Mostrando registros del X al Y de un total de Z registros"`) junto a la navegación entre páginas. |
| **Estado Vacío Informativo** | Contenedor de aviso | No | Despliega `MSG-PAN-019` cuando no existen obras pre-liquidadas o la búsqueda no retorna coincidencias. |
| **Control de Acceso Multitenant (EECC)** | Validación de seguridad | Sí | Filtra automáticamente los registros según la empresa colaboradora del usuario autenticado (`RN-GLO-002`). |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Botón **"Validar Itemplan"** y modal de confirmación para ejecutar el pase operativo de `Nivel 1` a `Nivel 2`.
* Botón **"Rechazar Itemplan"**, captura de motivo de rechazo y acción de retroceso operativo al estado `En Obra`.
* Botón **"Cargar Acta"** y cargador de archivos para subir nuevas actas oficiales.
* Formulario modal editable para registrar o modificar observaciones técnicas en bandeja (incluyendo botón `"Aceptar"`).
* Zona de arrastre / cargador de archivos y botón `"Guardar"` para adjuntar nuevas evidencias fotográficas o comprimidas.
* Casillas interactivas de verificación o controles para validar individualmente evidencias.
* Botón **"Editar Cotización"** y actualización de kits o partidas de órdenes de pedido.
* Contenido interno de los modales `"Detalle General"` de partidas y `"OBSERVACIÓN"`, especificados formalmente en `HU-PAN-014`.
* Efectos secundarios de escritura o cambios automáticos de estado al consultar la bandeja.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Expone explícitamente el código y nombre de la Obra Madre rectora en cada fila del Itemplan Hijo listado. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La carga de la bandeja, consulta de quiebres, exportación y descarga de pruebas o actas son 100% de solo lectura e idempotentes; cero efectos secundarios. |
| **`RN-PAN-006`** | Consolidación de Costo Total Excluyendo POs Canceladas | Cálculo Financiero | El valor de `Total` suma los montos finales de las órdenes de pedido vigentes de Materiales (`MAT`) y Mano de Obra (`MO`), excluyendo órdenes canceladas o anuladas. |
| **`RN-PAN-007`** | Clasificación de Estado de Nivel e Indicador de Quiebre | Auditoría / Visualización | Clasifica el nivel en `PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2` o `RECHAZADO`, y exhibe alerta con motivo, usuario y fecha cuando existe quiebre histórico activo. |
| **`RN-PAN-019`** | Consulta de Bandeja de Validación, Niveles y Quiebres | Auditoría Operativa | Define la presentación en solo lectura de obras en `Pre-Liquidado`, cálculo consolidado, alertas de quiebre, descargas cloud directas de pruebas/actas y accesos a modales transversales (`HU-PAN-010`, `HU-PAN-012`, `HU-PAN-014`), suprimiendo mutaciones legacy. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Usuarios de una Empresa Colaboradora solo consultan y descargan sustentos de obras asignadas a su contrata; roles centrales y auditores disponen de cobertura nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-019`** | Informativo (Estado Vacío) | *"No se registran obras en proceso de validación técnica en el repositorio histórico."* | Cuando no existen obras en pre-liquidación o la búsqueda rápida no arroja resultados. |
| **`MSG-PAN-020`** | Advertencia (Archivo No Disponible) | *"El archivo de prueba técnica o acta de obra solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* | Cuando el archivo de evidencia de pruebas o acta de obra no se encuentra disponible en almacenamiento cloud al invocar su descarga directa. |
| **`MSG-PAN-004`** | Advertencia (Archivo No Disponible) | *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* | Ante indisponibilidad de archivo al invocar descargas desde los modales transversales de evidencias (`HU-PAN-010`) o bitácora (`HU-PAN-012`). |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Ante demora que exceda el tiempo máximo de respuesta del servidor. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* | Ante incumplimiento de segregación multitenant por contrata o permisos insuficientes. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Bandeja de Validación de Obras (Solo Lectura)"]
        start_node(["🟢 Inicio: Acceso a Gestión de Obra > Bandeja Validación de Obras"])
        act_cargar["Cargar obras en estado Pre-Liquidado con filtro EECC (RN-GLO-002) y Total vigente (RN-PAN-006)"]
        check_data{"¿Existen obras<br>coincidentes?"}
        empty_state["Desplegar estado vacío oficial MSG-PAN-019"]
        check_quiebre{"¿La obra registra<br>quiebre histórico?"}
        show_quiebre["Mostrar alerta interactiva con motivo, usuario y fecha (RN-PAN-007)"]
        select_action{"¿Qué acción realiza<br>el usuario?"}
    end

    subgraph S2 ["2. Auditoría, Descargas Cloud y Exportación"]
        act_dl["Descargar Evidencia de Pruebas o Acta desde almacenamiento cloud (MSG-PAN-020 si ausente)"]
        act_bitacora["Abrir modal Bitácora de Situaciones (HU-PAN-012)"]
        act_evidencia["Abrir modal Evidencia de Campo (HU-PAN-010)"]
        act_partidas["Abrir modal Detalle General de Partidas (HU-PAN-014)"]
        act_obs["Abrir modal Observación en solo lectura (HU-PAN-014)"]
        act_export["Exportar bandeja visible o filtrada (Excel, CSV o PDF)"]
        end_node(["🔴 Fin: Auditoría en Bandeja Completada"])
    end

    start_node --> act_cargar --> check_data
    check_data -- "No" --> empty_state --> end_node
    check_data -- "Sí" --> check_quiebre
    check_quiebre -- "Sí" --> show_quiebre --> select_action
    check_quiebre -- "No" --> select_action

    select_action -- "Pruebas / Acta" --> act_dl --> end_node
    select_action -- "Bitácora" --> act_bitacora --> end_node
    select_action -- "Evidencias" --> act_evidencia --> end_node
    select_action -- "Detalle Partidas" --> act_partidas --> end_node
    select_action -- "Observación" --> act_obs --> end_node
    select_action -- "Exportar" --> act_export --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Grilla "VALIDACIÓN" (Solo Lectura)

| Acción (Solo Lectura) | Itemplan | Item plan Madre | Nombre Plan | IPM Nombre | Subproyecto | EECC | Estado Obra | Estado Nivel | Total |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| Pruebas, Bitácora, Evidencia, Partidas, Obs. | `22-2130726983` | `M-EXT-22-04-001` | `LONDRES 166` | `FTTH RESIDENCIAL LIMA SUR` | `PANGEA C.E RESIDENCIAL OVERLAY - INTEGRAL` | `HF TELECOM` | `Pre-Liquidado` | `VALIDADO NIVEL 1` | `S/. 2,939.43` |
| Alerta Quiebre, Pruebas, Bitácora, Evidencia, Partidas, Obs. | `22-2132851309` | `-` | `AVELLANAS 194` | `-` | `PANGEA C.E RESIDENCIAL OVERLAY - INTEGRAL` | `HF TELECOM` | `Pre-Liquidado` | `RECHAZADO` | `S/. 2,084.31` |
| Bitácora, Evidencia, Partidas, Obs. | `22-3211100075` | `-` | `ADECUACIONES PANGEA` | `-` | `PANGEA ADECUACIONES FTTH` | `COMFICA` | `Pre-Liquidado` | `PENDIENTE` | `S/. 16,284.57` |

### 5.2 Estados de Interfaz Esperados
1. **Indicadores Condicionales en Columna `Acción`:** Los controles de alerta de quiebre, descarga de pruebas y descarga de acta se habilitan exclusivamente cuando la obra cuenta con el dato o archivo correspondiente; los accesos a `Bitácora`, `Evidencia`, `Detalle de Partidas` y `Observación` permanecen siempre disponibles en modo solo lectura.
2. **Detalle de Alerta de Quiebre:** Presenta en un cuadro informativo legible el motivo textual del rechazo histórico, el nombre del usuario responsable y la fecha/hora de registro sin permitir edición.
3. **Contingencia en Descargas Directas:** Ante ausencia física de un archivo de pruebas o acta en almacenamiento cloud, el aviso `MSG-PAN-020` se muestra sin perder la página ni los filtros aplicados en la bandeja.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Exclusión de POs canceladas en columna `Total`** | Itemplan con 2 POs vigentes (`S/. 2,000.00` + `S/. 939.43`) y 1 PO cancelada (`S/. 1,500.00`). | Muestra exactamente `S/. 2,939.43` en `Total` descartando la orden cancelada (`RN-PAN-006`). |
| **Obra hija sin Obra Madre registrada** | Registro histórico sin código ni nombre de Obra Madre. | Muestra guion (`-`) en las columnas `Item plan Madre` e `IPM Nombre` sin romper la grilla. |
| **Obra con quiebre histórico activo** | Registro con indicador de quiebre y motivo registrado. | Despliega indicador interactivo de alerta en la columna `Acción` exponiendo motivo, usuario y fecha (`RN-PAN-007`). |
| **Obra sin pruebas de estación ni acta cargada** | Obra pre-liquidada sin archivos asociados en repositorio. | Oculta o deshabilita los botones de descarga directa manteniendo operativos los accesos a los modales de auditoría. |
| **Archivo de pruebas o acta ausente en la nube** | Metadato presente pero archivo no disponible en almacenamiento cloud. | Muestra el mensaje de advertencia oficial `MSG-PAN-020` sin recargar la bandeja. |
| **Búsqueda rápida sin coincidencias** | Usuario ingresa un texto que no corresponde a ninguna obra pre-liquidada. | Presenta estado vacío con el mensaje oficial `MSG-PAN-019`. |
| **Aislamiento multitenant para usuario EECC** | Usuario de `HF TELECOM` accede a la bandeja y solicita exportación. | Visualiza y exporta exclusivamente las obras asignadas a `HF TELECOM`; cualquier acceso forzado a obras de otra contrata devuelve `MSG-ERR-001`. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-013 @smoke @happy_path
Scenario: Visualización paginada de la Bandeja de Validación en solo lectura
  Given que el usuario con rol "Validador Técnico" accede a "Gestión de Obra > Bandeja Validación de Obras"
  When el sistema carga el listado de obras en estado "Pre-Liquidado"
  Then visualiza las columnas "Acción", "Itemplan", "Item plan Madre", "Nombre Plan", "IPM Nombre", "Subproyecto", "EECC", "Estado Obra", "Estado Nivel" y "Total"
  And confirma que no existen controles para validar nivel, rechazar obra, cargar acta, editar observaciones ni modificar cotizaciones (RN-PAN-005)
  And dispone del buscador rápido, selector de registros por página, paginador y exportación en Excel, CSV y PDF

@HU-PAN-013 @happy_path @calculo
Scenario: Cálculo consolidado de la columna Total excluyendo órdenes de pedido canceladas
  Given que la obra "22-2130726983" registra órdenes vigentes de Materiales y Mano de Obra por S/. 2,939.43 y una orden anulada por S/. 850.00
  When el usuario consulta la fila correspondiente en la bandeja
  Then la columna "Total" muestra exactamente "S/. 2,939.43" en cumplimiento de RN-PAN-006

@HU-PAN-013 @happy_path @quiebre
Scenario: Inspección de alerta de quiebre histórico con causal, usuario y fecha
  Given que la obra "22-2132851309" registra un quiebre histórico activo en el repositorio
  When el usuario interactúa con el indicador de alerta de quiebre en la columna "Acción"
  Then visualiza el motivo del rechazo histórico, el usuario responsable y la fecha de ocurrencia (RN-PAN-007)

@HU-PAN-013 @happy_path @descarga
Scenario: Descarga directa de Evidencia de Pruebas y Acta de Obra desde almacenamiento cloud
  Given que la obra "22-2130726983" posee archivo de pruebas de estación y documento de acta registrados y disponibles
  When el usuario pulsa "Descargar Evidencia de Pruebas" o "Descargar Acta de Obra"
  Then el navegador inicia la descarga directa del documento sin modificar el estado de la obra

@HU-PAN-013 @happy_path @modales
Scenario: Navegación a modales transversales y especializados desde la columna Acción
  Given que el usuario visualiza una obra en la Bandeja de Validación
  When pulsa respectivamente "Bitácora de Situaciones", "Evidencia de Campo", "Ver Detalle de Partidas" o "Ver Observación"
  Then se despliegan los modales de solo lectura correspondientes a HU-PAN-012, HU-PAN-010 y HU-PAN-014

@HU-PAN-013 @negative @empty
Scenario: Estado vacío oficial MSG-PAN-019 ante consulta sin registros
  Given que no existen obras pre-liquidadas que coincidan con el criterio ingresado en el buscador rápido
  When la grilla actualiza los resultados
  Then el sistema despliega el mensaje oficial "MSG-PAN-019"

@HU-PAN-013 @negative @storage
Scenario: Archivo de pruebas o acta indisponible en almacenamiento cloud muestra MSG-PAN-020
  Given que una obra posee referencia de archivo de pruebas o acta pero el documento no se encuentra disponible en la nube
  When el usuario pulsa el botón de descarga directa
  Then el sistema muestra la advertencia oficial "MSG-PAN-020" manteniendo el contexto de la bandeja

@HU-PAN-013 @negative @security
Scenario: Bloqueo multitenant por Empresa Colaboradora en bandeja y descargas
  Given que el usuario pertenece a la Empresa Colaboradora "HF TELECOM"
  When consulta la Bandeja de Validación
  Then visualiza exclusivamente obras asignadas a "HF TELECOM"
  And cualquier intento de acceso o descarga sobre obras de otra contrata es bloqueado con "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja de Validación de Obras en Sistema Legacy As-Is

![Bandeja de Validación de Obras As-Is](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_bandeja_validacion_gestion_obra_pangeaco.png](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is de la pantalla `"VALIDACIÓN"` (`Gestión de Obra > Bandeja Validación de Obras`). Se aprecia la grilla tabular con las columnas `Acción`, `Itemplan`, `Item plan Madre`, `Nombre Plan`, `IPM Nombre`, `Subproyecto`, `EECC`, `Estado Obra`, `Estado Nivel` (`VALIDADO NIVEL 1`, `PENDIENTE`) y `Total`, junto con el buscador rápido superior, botones de exportación (`PDF`, `Excel`, `CSV`) y paginador inferior. En la migración To-Be se conservan la estructura tabular, descargas directas, alerta de quiebre y accesos a los modales de solo lectura, suprimiendo todas las acciones legacy de validación, rechazo, carga de actas y edición.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipo To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio).
* **Reutilización y Enlace Inter-Historia:**
  * `HU-PAN-010`: Modal de Evidencia de Campo en solo lectura.
  * `HU-PAN-012`: Modal de Bitácora de Situaciones en solo lectura.
  * `HU-PAN-014`: Modales de Detalle General de Partidas Efectivas/No Efectivas y Observación de Validación en solo lectura.
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md) (`FLUJO-PAN-003`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 14)
  * Especificación Técnica SDD: [HU-PAN-013-tecnica.md](HU-PAN-013-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Estructura de columnas, filtros rápidos, exportación (`Excel`, `CSV`, `PDF`), alerta de quiebre y descargas directas confirmadas en `HU-PAN-013-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-006`, `RN-PAN-007`, `RN-PAN-019`, `RN-GLO-002` y mensajes `MSG-PAN-019`, `MSG-PAN-020`, `MSG-PAN-004`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas legacy (validar nivel, rechazar a `En Obra`, cargar actas, editar observaciones, subir evidencias y editar cotizaciones) delimitadas expresamente.
- [x] Evidencia visual As-Is copiada localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde verificando grilla paginada, cálculo `Total` sin POs canceladas (`RN-PAN-006`), alerta de quiebre (`RN-PAN-007`), descargas cloud (`MSG-PAN-020`), estado vacío (`MSG-PAN-019`) y apertura de modales (`HU-PAN-010`, `HU-PAN-012`, `HU-PAN-014`).
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) e inmutabilidad estricta (`RN-PAN-005`).
- [ ] Validación funcional aprobada por Product Owner e Integratel.
