---
id: HU-PAN-012
title: "Especificación Funcional: Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-011
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-018
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-012 -- Especificación Funcional: Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-012`
* **Título:** Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Detalle Consulta Individual
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-011` (Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo)
* **Flujo Oficial Asociado:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-012-input.md` y el flujo oficial `FLUJO-PAN-002`, formalizando la consola de 4 pestañas de solo lectura (`Licencia`, `En Obra`, `Liquidado`, `Terminado`), el sub-modal de comprobantes de pago de licencia, el modal de `Bitácora de Situaciones` con descarga segura de sustentos, el consolidado de partidas de cierre y los estados vacíos oficiales (`MSG-PAN-016`, `MSG-PAN-017`, `MSG-PAN-018`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea / Supervisor Técnico:** Para auditar de forma cronológica e integral las cuatro etapas del ciclo de vida de una obra hija (`Licencia`, `En Obra`, `Liquidado` y `Terminado`), revisando trámites municipales por estación técnica, el historial completo de la bitácora de situaciones con descarga de evidencias y el consolidado de partidas de cierre.
  * **Especialista de Licencias / Gestor Municipal:** Para consultar la relación de expedientes tramitados ante entidades públicas o municipales por cada estación técnica, verificando números de expediente, distritos y vigencias, descargando sustentos digitales y revisando los comprobantes de pago vinculados.
  * **Gestor de Empresa Colaboradora (EECC):** Para revisar el avance histórico de sus obras adjudicadas, cotejando reportes de situaciones de campo y expedientes municipales sin riesgo de alterar documentos.
  * **Auditor Técnico / Control de Calidad:** Para fiscalizar sustentos de liquidación, coherencia temporal de los eventos de bitácora e inmutabilidad de comprobantes y expedientes de licencia.
* **Quiero:** Disponer en la sección inferior **"Gestionar Obra — Situación actual de la obra"** de la pantalla de Detalle Consulta Individual (`HU-PAN-011`) de una consola modular de navegación de solo lectura con cuatro pestañas (**`Licencia`**, **`En Obra`**, **`Liquidado`** y **`Terminado`**), permitiendo alternar libremente entre ellas sin recargar la página; consultar en **`Licencia`** las sub-pestañas por estación técnica con su tabla de expedientes, descarga de sustento y sub-modal de comprobantes de pago; consultar en **`En Obra`** la tabla de avance y abrir el modal **"Bitácora de Situaciones"** con historial inalterable y descarga directa de evidencias desde almacenamiento cloud; consultar en **`Liquidado`** el resumen de pre-liquidación con acceso al visor de evidencias (`HU-PAN-010`); y consultar en **`Terminado`** el consolidado de partidas ejecutadas y el costo total acumulado de las órdenes de pedido por estación; garantizando absoluta idempotencia y excluyendo toda acción de alta, edición, carga o aprobación legacy.
* **Para:** Centralizar la trazabilidad documental, operativa y regulatoria de cada obra en una única interfaz de auditoría histórica, asegurando la inmutabilidad de la información y erradicando las mutaciones silenciosas del sistema anterior.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea / Supervisor Técnico** | Nacional (todas las obras hijas en cualquier estado) | Navegar por las 4 pestañas, consultar expedientes/comprobantes, abrir Bitácora de Situaciones, revisar partidas de cierre y descargar sustentos. | Solo lectura estricta; sin altas, ediciones, cargas de archivos ni aprobaciones. |
| **Especialista de Licencias / Gestor Municipal** | Nacional | Revisar sub-pestañas de estaciones en `Licencia`, consultar expedientes y comprobantes de pago y descargar documentos oficiales. | Solo lectura estricta; sin alta/eliminación de entidades ni validación manual de comprobantes. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre obras hijas asignadas a su contrata (`RN-GLO-002`) | Auditar las 4 pestañas, consultar bitácora de situaciones y descargar sustentos de sus obras adjudicadas. | Acceso y descargas bloqueadas para obras de otras contratas (`MSG-ERR-001`). |
| **Auditor Técnico / Control de Calidad** | Nacional (todas las contratas) | Fiscalizar cronología de bitácoras, comprobantes de licencia, evidencias y consolidado de partidas de cierre. | Solo lectura estricta; cero facultades de modificación. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Cada Itemplan Hijo de PangeaCo atraviesa cuatro hitos documentales y operativos visibles en la sección inferior de su ficha individual: la gestión de permisos ante entidades públicas o distritales (**`Licencia`**), la ejecución física en campo con registro de contingencias (**`En Obra`**), la conformidad de pruebas y entrega de sustentos (**`Liquidado`**) y el cierre técnico con consolidación de partidas valorizadas (**`Terminado`**).

En el sistema legacy, esta sección mezclaba la consulta histórica con controles operativos de escritura (botones para agregar entidades, editar expedientes, cargar comprobantes, registrar nuevas bitácoras con archivos ZIP/RAR, liquidar la obra, editar POs o aprobar propuestas). En la arquitectura target, la sección se transforma en una consola ejecutiva 100% de solo lectura (`RN-PAN-005`), disponible para todas las obras del repositorio histórico sin importar su estado (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN OBRA`, `LIQUIDADO`, `TERMINADO` o `CERTIFICADO`). Por defecto se resalta la pestaña coincidente con la etapa actual del plan (`RN-PAN-018`), manteniendo habilitada la navegación libre entre las cuatro pestañas para auditoría integral.

### 2.2 Matriz de Controles y Campos por Pestaña y Modal

#### A. Navegación General y Pestaña `Licencia` + Sub-modal `Comprobantes de Pago`

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera: "Gestionar Obra"** | Encabezado de bloque | Sí | Muestra **"Gestionar Obra — Situación actual de la obra"** y aloja la barra de pestañas del ciclo de vida. |
| **Barra de Pestañas de Ciclo de Vida** | Navegación por pestañas | Sí | Expone `Licencia`, `En Obra`, `Liquidado` y `Terminado`. Selecciona inicialmente la pestaña correspondiente al estado actual de la obra (`RN-PAN-018`) y permite alternar sin recargar la página. |
| **Licencia: Sub-pestañas de Estación** | Navegación por estaciones | Sí | Lista las estaciones técnicas configuradas para la obra (ej. `Fibra Óptica FO`) para inspeccionar sus expedientes. |
| **Licencia: Columna `Nro`** | Entero correlativo | Sí | Número secuencial del expediente tramitado en la estación seleccionada (`1`, `2`...). |
| **Licencia: Columna `Entidad`** | Texto descriptivo | Sí | Organismo público, municipal o concesionaria del trámite (ej. `MTC GESTION`, `MD - Municipalidad Distrital`, `PROVIAS`). |
| **Licencia: Columna `Expediente`** | Código / Enlace descarga | Sí | Código formal del expediente (ej. `608-2022`). Si posee sustento digital, habilita descarga directa desde almacenamiento cloud notificando `MSG-PAN-007`; si no posee archivo, muestra solo texto. |
| **Licencia: Columna `Tipo`** | Texto descriptivo | No | Clasificación del trámite (ej. `Carta de Inicio / Ordenanza`, `Licencia Local / Municipal`), o guion (`-`) si no está tipificado. |
| **Licencia: Columna `Distrito`** | Texto de jurisdicción | No | Distrito correspondiente a la demarcación del permiso (ej. `PUEBLO LIBRE`, `SAN ISIDRO`), o guion (`-`). |
| **Licencia: Columnas `Fec. Inicio` y `Fec. Fin`** | Fecha (`YYYY-MM-DD`) | No | Fechas de inicio/presentación y vigencia/culminación del permiso, o guion (`-`) si no constan. |
| **Licencia: Columna `Acción` ("Abrir Comprobante")** | Botón de acción por fila | Sí | Disponible cuando el expediente cuenta con comprobantes vinculados; despliega el sub-modal **"Comprobantes de Pago de Licencia"**. |
| **Sub-modal Comprobantes: Cabecera** | Encabezado modal | Sí | Muestra **"Comprobantes de Pago de Licencia"** junto con el código de obra, estación y número de expediente. |
| **Sub-modal Comprobantes: `# Comprobante`** | Código alfanumérico | Sí | Número formal del recibo o comprobante de pago (ej. `003-0338526`). |
| **Sub-modal Comprobantes: `Fecha Emisión`** | Fecha (`YYYY-MM-DD`) | Sí | Fecha de emisión del comprobante de pago. |
| **Sub-modal Comprobantes: `Monto`** | Importe monetario (S/.) | Sí | Monto pagado por tasa o derecho administrativo formateado en Soles (ej. `S/. 5.50`). |
| **Sub-modal Comprobantes: `Valida Comp.`** | Indicador de solo lectura | Sí | Estado de validación técnica del comprobante (ej. `Validado` / `Pendiente`, no editable). |
| **Sub-modal Comprobantes: `Preliq. Admin.`** | Indicador de solo lectura | Sí | Estado de preliquidación administrativa del comprobante (ej. `Preliquidado` / `Pendiente`, no editable). |
| **Sub-modal Comprobantes: `Acción / Descarga`** | Botón de descarga | Sí | Descarga directa del sustento digital (PDF o escaneo) desde almacenamiento cloud notificando `MSG-PAN-007`. |

#### B. Pestaña `En Obra` + Modal `Bitácora de Situaciones`

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **En Obra: Tabla de Resumen Operativo** | Grilla de solo lectura | Sí | Expone la fila de la obra con 6 columnas: `ACCIÓN`, `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EMPRESA COLABORADORA` y `ESTADO`. |
| **En Obra: Acción "Bitácora de Situaciones"** | Botón de acción por fila | Sí | Ubicado en la columna `ACCIÓN`. Abre el modal **"Bitácora de Situaciones"** en modalidad estrictamente de solo lectura. |
| **Modal Bitácora: Cabecera** | Encabezado modal | Sí | Muestra **"Bitácora de Situaciones"**, el código del Itemplan consultado y su indicador de estado. |
| **Modal Bitácora: Columna `NRO`** | Entero correlativo | Sí | Secuencia cronológica del evento reportado (`1`, `2`...). |
| **Modal Bitácora: Columna `ITEMPLAN`** | Código de obra | Sí | Identificador de 13 caracteres de la obra hija asociada. |
| **Modal Bitácora: Columna `DESCRIPCIÓN`** | Texto estandarizado | Sí | Denominación técnica de la situación según catálogo oficial (ej. `Sin Elemento de Red en Planta (Cto, Spliter)`, `Ductos internos del edificio Obstruidos`, `Terminado con Potencia`). |
| **Modal Bitácora: Columna `COMENTARIO`** | Texto libre | No | Observaciones o detalle registrado por el gestor en campo, o guion (`-`) si no se registró comentario. |
| **Modal Bitácora: Columna `EVIDENCIA`** | Enlace descarga / Texto | Sí | Si el evento posee archivo adjunto, muestra **"Descargar Evidencia"** para descarga directa (`.zip`, `.rar`, `.pdf`) desde almacenamiento cloud; si no posee archivo, muestra `"Sin archivo"`. |
| **Modal Bitácora: Columna `FECHA REGISTRO`** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Sí | Estampa cronológica exacta del registro del evento. |
| **Modal Bitácora: Columna `USUARIO REGISTRO`** | Texto identificatorio | Sí | Nombre completo o identificador del usuario que registró el evento en bitácora. |
| **Modal Bitácora: Botón "Cerrar"** | Botón secundario | Sí | Cierra la ventana emergente y retorna el foco a la pestaña `En Obra`. |

#### C. Pestañas `Liquidado` y `Terminado`, Estados Vacíos y Seguridad

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Liquidado: Tabla de Resumen de Liquidación** | Grilla de solo lectura | Sí | Expone el resumen de la obra (`ACCIÓN`, `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EMPRESA COLABORADORA`, `ESTADO`). La columna `ACCIÓN` invoca el modal de evidencias de campo de solo lectura (`HU-PAN-010`). |
| **Terminado: Sub-pestañas y Grilla de Partidas** | Panel estructurado por estación | Sí | Muestra las estaciones ancla vinculadas a la obra y, por cada estación, el consolidado tabular de partidas ejecutadas y valorizadas para el cierre técnico. |
| **Terminado: Métrica Costo Total Actual de PO** | Métrica monetaria destacada | Sí | Presenta el valor económico acumulado de las órdenes de pedido finalizadas: `"Costo Total Actual de la PO: S/. {monto}"`. |
| **Estados Vacíos Informativos** | Contenedor de aviso | No | Muestra `MSG-PAN-016` (sin expedientes de licencias), `MSG-PAN-017` (sin eventos en bitácora de situaciones) y `MSG-PAN-018` (sin comprobantes de pago). |
| **Control Multitenant EECC** | Validación transparente de seguridad | Sí | Restringe la consulta y descarga a obras asignadas a la contrata del usuario `EECC` (`RN-GLO-002`), bloqueando accesos indebidos con `MSG-ERR-001`. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Botón **"Agregar Entidad"** y modal de vinculación de nuevas entidades de licencia.
* Botón **"Guardar Expediente"**, campos editables de expediente/vigencia y cargador de archivos de sustento.
* Botón **"Eliminar Entidad"** o supresión de expedientes municipales.
* Formularios o modales para registrar comprobantes de pago y casillas editables de validación o preliquidación administrativa.
* Sección/formulario **"REGISTRAR BITÁCORA"** dentro del modal de situaciones (selector, comentarios, carga de archivos ZIP/RAR y botón `"ACEPTAR"`).
* Botón operativo **"Liquidar la Obra"** en las tablas de avance.
* Modal de **"Edición de PO"**, opción `"Agregar"` partidas y recálculo de costos.
* Botón **"APROBAR PROPUESTA"**, cargador `"Adjuntar Expediente"` y enlace operativo `"OBSERVAR"`.
* Actualización silenciosa legacy del estado de la obra a `TERMINADO` al consultar la pantalla.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Mantiene el vínculo y trazabilidad histórica de todos los expedientes, bitácoras y partidas del Itemplan Hijo hacia su Obra Madre rectora. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | Navegación de pestañas, apertura de modales y descargas 100% de solo lectura e idempotentes; cero mutaciones ni efectos secundarios en base de datos. |
| **`RN-PAN-018`** | Consulta de Pestañas de Ciclo de Vida y Bitácora de Situaciones | Auditoría / Ciclo de Vida | Selección inicial contextual por estado con navegación libre por `Licencia`, `En Obra`, `Liquidado` y `Terminado`, acceso a sub-modal de comprobantes y modal de bitácora con descarga segura, consolidado de partidas de cierre y exclusión de acciones mutativas legacy. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Usuarios `EECC` solo consultan y descargan información de obras asignadas a su contrata; perfiles centrales, especialistas y auditores tienen visibilidad nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-007`** | Informativo (Inicio Descarga) | *"Iniciando descarga segura del documento..."* | Al disparar la descarga de un expediente, comprobante de pago o evidencia de bitácora disponible. |
| **`MSG-PAN-016`** | Informativo (Estado Vacío) | *"La obra seleccionada no registra expedientes de licencias municipales en el repositorio histórico."* | Cuando la obra o estación consultada no posee expedientes de licencias registrados. |
| **`MSG-PAN-017`** | Informativo (Estado Vacío) | *"La obra seleccionada no registra situaciones reportadas en su bitácora de campo."* | Cuando el modal de Bitácora de Situaciones no cuenta con eventos históricos. |
| **`MSG-PAN-018`** | Informativo (Estado Vacío) | *"El expediente seleccionado no cuenta con comprobantes de pago de licencias registrados."* | Cuando el expediente seleccionado no registra comprobantes de pago asociados. |
| **`MSG-PAN-004`** | Advertencia (Archivo No Disponible) | *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* | Cuando un archivo adjunto de expediente, comprobante o bitácora no se encuentra disponible en almacenamiento cloud. |
| **`MSG-PAN-009`** | Validación (Formato Código) | *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* | Cuando se invoca el servicio con un identificador de obra inválido. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* | Ante demora que exceda el tiempo máximo de respuesta del servidor. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* | Ante incumplimiento de segregación multitenant EECC o falta de permisos vigentes. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Contenedor Gestionar Obra (desde HU-PAN-011)"]
        start_node(["🟢 Inicio: Acceso a sección Gestionar Obra"])
        init_tab["Resaltar pestaña según estado actual (RN-PAN-018)"]
        select_tab{"¿Qué pestaña de ciclo<br>de vida selecciona el usuario?"}
    end

    subgraph S2 ["2. Auditoría de Pestañas y Modales Read-Only"]
        tab_lic["Pestaña Licencia: Seleccionar estación técnica"]
        check_lic{"¿Registra expedientes?"}
        empty_lic["Mostrar aviso oficial MSG-PAN-016"]
        view_lic["Ver expedientes, descargar sustento o abrir Comprobantes (MSG-PAN-018 si vacío)"]

        tab_obra["Pestaña En Obra: Ver tabla resumen y pulsar Bitácora de Situaciones"]
        check_bit{"¿Registra situaciones?"}
        empty_bit["Mostrar aviso oficial MSG-PAN-017"]
        view_bit["Ver cronología de situaciones y descargar evidencia (MSG-PAN-007 / MSG-PAN-004)"]

        tab_liq["Pestaña Liquidado: Ver resumen y abrir Evidencias de Campo (HU-PAN-010)"]
        tab_term["Pestaña Terminado: Seleccionar estación y auditar partidas + Costo Total PO"]
        end_node(["🔴 Fin: Auditoría de Ciclo de Vida Completada"])
    end

    start_node --> init_tab --> select_tab
    select_tab -- "Licencia" --> tab_lic --> check_lic
    check_lic -- "No" --> empty_lic --> end_node
    check_lic -- "Sí" --> view_lic --> end_node

    select_tab -- "En Obra" --> tab_obra --> check_bit
    check_bit -- "No" --> empty_bit --> end_node
    check_bit -- "Sí" --> view_bit --> end_node

    select_tab -- "Liquidado" --> tab_liq --> end_node
    select_tab -- "Terminado" --> tab_term --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Modal "Bitácora de Situaciones" (`ItemPlan: 25-5592500056`)

| NRO | ITEMPLAN | DESCRIPCIÓN | COMENTARIO | EVIDENCIA | FECHA REGISTRO | USUARIO REGISTRO |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `1` | `25-5592500056` | `Ductos internos del edificio Obstruidos` | `Se coordinó despeje con administración del edificio` | `Descargar Evidencia` | `2025-03-28 11:20:15` | `CARLOS MENDOZA` |
| `2` | `25-5592500056` | `Terminado con Potencia` | `-` | `Sin archivo` | `2025-03-31 14:10:00` | `IVONNE NOELINA` |

### 5.2 Ejemplo Referencial de Pestaña "Licencia" y Sub-modal "Comprobantes"

| Nro | Entidad | Expediente | Tipo | Distrito | Fec. Inicio | Fec. Fin | Acción |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| `1` | `MD - Municipalidad Distrital` | `608-2022` (Descarga) | `Licencia Local / Municipal` | `SURQUILLO` | `2025-03-10` | `2025-04-10` | `Abrir Comprobante` |

### 5.3 Estados de Interfaz Esperados
1. **Selección Inicial Contextual:** Al ingresar desde `HU-PAN-011`, la pestaña correspondiente al estado actual aparece seleccionada inicialmente, permitiendo cambiar libremente a las otras tres pestañas sin recargar la vista completa.
2. **Estados Vacíos Controlados:** Cada pestaña/modal sin registros muestra su mensaje oficial (`MSG-PAN-016`, `MSG-PAN-017` o `MSG-PAN-018`) sin formularios de creación.
3. **Contingencia en Descargas Cloud:** Ante ausencia física de un documento en almacenamiento cloud, la alerta `MSG-PAN-004` se presenta sin cerrar el modal activo ni perder el contexto de auditoría.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Navegación libre por todas las pestañas en obra certificada** | Obra `25-5592500056` en estado `CERTIFICADO`. | Permite alternar entre `Licencia`, `En Obra`, `Liquidado` y `Terminado` para auditar su historial completo sin alterar estado (`RN-PAN-005`). |
| **Expediente de licencia sin archivo adjunto ni comprobantes** | Registro de expediente sin PDF digital y con cero comprobantes. | Columna `Expediente` muestra solo texto; si se consulta comprobantes presenta estado vacío `MSG-PAN-018`. |
| **Situación de bitácora sin comentario ni evidencia adjunta** | Evento registrado solo con descripción de catálogo. | Muestra `-` en `COMENTARIO` y `"Sin archivo"` en `EVIDENCIA`. |
| **Archivo de sustento no disponible en almacenamiento cloud** | Metadato presente pero archivo no disponible en nube. | Despliega advertencia `MSG-PAN-004` manteniendo el modal o pestaña operativo. |
| **Obra sin expedientes de licencia ni situaciones en campo** | Obra en etapa temprana sin trámites ni reportes. | Muestra `MSG-PAN-016` en `Licencia` y `MSG-PAN-017` en `Bitácora de Situaciones`. |
| **Usuario EECC consulta obra de otra contrata** | Solicitud fuera del ámbito de la empresa colaboradora del usuario. | Deniega la consulta de pestañas y descargas presentando `MSG-ERR-001` (`RN-GLO-002`). |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-012 @smoke @happy_path
Scenario: Consulta de Bitácora de Situaciones y descarga de archivo de evidencia
  Given que el usuario visualiza la pantalla "DETALLE CONSULTA" (HU-PAN-011) del Itemplan "25-5592500056"
  When selecciona la pestaña "En Obra" y pulsa "Bitácora de Situaciones"
  Then visualiza el modal "Bitácora de Situaciones" con las columnas "NRO", "ITEMPLAN", "DESCRIPCIÓN", "COMENTARIO", "EVIDENCIA", "FECHA REGISTRO" y "USUARIO REGISTRO"
  And confirma la ausencia del formulario "REGISTRAR BITÁCORA" y de controles de subida de archivos
  When pulsa "Descargar Evidencia" en el registro #1
  Then visualiza la notificación "MSG-PAN-007" e inicia la descarga directa del archivo adjunto
  And al pulsar "Cerrar" retorna a la pestaña "En Obra"

@HU-PAN-012 @happy_path @licencias_comprobantes
Scenario: Revisión de expedientes por estación en Licencia y apertura del sub-modal de comprobantes
  Given que la obra "25-5592500056" cuenta con expedientes municipales y comprobantes de pago en la estación "Fibra Óptica FO"
  When el usuario selecciona la pestaña "Licencia" y la estación "Fibra Óptica FO"
  Then visualiza la tabla de expedientes con "Nro", "Entidad", "Expediente", "Tipo", "Distrito", "Fec. Inicio", "Fec. Fin" y "Acción"
  When pulsa "Abrir Comprobante" en el expediente "608-2022"
  Then visualiza el sub-modal "Comprobantes de Pago de Licencia" con "# Comprobante", "Fecha Emisión", "Monto", "Valida Comp.", "Preliq. Admin." y descarga directa en solo lectura

@HU-PAN-012 @happy_path @liquidado_terminado
Scenario: Auditoría de pestañas Liquidado y Terminado en modo solo lectura
  Given que el usuario se encuentra en "Gestionar Obra" del Itemplan "25-5592500056"
  When selecciona la pestaña "Liquidado"
  Then visualiza el resumen operativo con acceso de solo lectura al visor de evidencias de campo (HU-PAN-010) y sin el botón "Liquidar la Obra"
  When selecciona la pestaña "Terminado"
  Then visualiza las estaciones ancla con la grilla consolidada de partidas ejecutadas y la métrica "Costo Total Actual de la PO: S/. {monto}" sin botones de aprobación ni edición de PO

@HU-PAN-012 @negative @empty
Scenario: Manejo de estados vacíos oficiales en licencias, comprobantes y bitácora
  Given que una obra hija no registra expedientes de licencia ni situaciones en bitácora
  When el usuario consulta la pestaña "Licencia"
  Then visualiza el mensaje oficial "MSG-PAN-016"
  When abre el modal "Bitácora de Situaciones"
  Then visualiza el mensaje oficial "MSG-PAN-017"

@HU-PAN-012 @negative @storage
Scenario: Advertencia controlada MSG-PAN-004 ante archivo ausente en almacenamiento cloud
  Given que el archivo adjunto de un evento en Bitácora de Situaciones no se encuentra en almacenamiento cloud
  When el usuario pulsa "Descargar Evidencia"
  Then el sistema muestra la advertencia oficial "MSG-PAN-004" manteniendo abierto el modal

@HU-PAN-012 @negative @security
Scenario: Bloqueo multitenant para usuario EECC sobre pestañas y descargas de otra contrata
  Given que el usuario pertenece a "CONTRATA_A"
  When intenta consultar pestañas o descargar documentos de una obra de "CONTRATA_B"
  Then el sistema deniega la operación mostrando el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Sección "Gestionar Obra — Situación actual de la obra" con Barra de Pestañas As-Is

![Sección de Pestañas de Ciclo de Vida As-Is](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)

* **Archivo Local:** [detalle_consulta_individual_gestion_obra_pangeaco.png](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is de `"DETALLE CONSULTA"` para el Itemplan `25-5592500056`. En la sección inferior se observa `"Gestionar Obra — Situación actual de la obra"` con las cuatro pestañas (`Licencia`, `En Obra`, `Liquidado`, `Terminado`) y la tabla de resumen operativo en `En Obra` con el disparador de `"Bitácora de Situaciones"`.

### Referencia Visual 02: Patrón Modal Tabular con Descarga Segura desde Almacenamiento Cloud As-Is

![Patrón Modal Tabular de Auditoría y Descarga As-Is](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_evidencias_itemplan_gestion_obra_pangeaco.png](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Modal de referencia que ilustra el estándar de grilla de auditoría con fecha, usuario y acción de descarga directa desde almacenamiento cloud, replicado en el modal de `Bitácora de Situaciones` y en el sub-modal de `Comprobantes de Pago de Licencia`.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipo To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito / Anfitriona:** `HU-PAN-011` (Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo).
* **Reutilización Inter-Historia:** La pestaña `Liquidado` reutiliza el visor de evidencias de campo de `HU-PAN-010`, y el modal de `Bitácora de Situaciones` es reutilizable desde la Bandeja de Validación (`HU-PAN-013`).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-002`:** `HU-PAN-007` (Bandeja Principal), `HU-PAN-008` (Log de Estados), `HU-PAN-009` (Estaciones y PO), `HU-PAN-010` (Evidencias de Campo), `HU-PAN-011` (Ficha Integral y Mapa).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 13)
  * Especificación Técnica SDD: [HU-PAN-012-tecnica.md](HU-PAN-012-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Comportamiento de las 4 pestañas (`Licencia`, `En Obra`, `Liquidado`, `Terminado`), sub-modal de comprobantes y modal de Bitácora de Situaciones confirmados en `HU-PAN-012-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-018`, `RN-GLO-002` y mensajes `MSG-PAN-016`, `MSG-PAN-017`, `MSG-PAN-018`, `MSG-PAN-004`, `MSG-PAN-007`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas legacy (altas, ediciones, validaciones manuales, registro de bitácoras, aprobaciones y liquidaciones) delimitadas expresamente.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde verificando navegación libre por las 4 pestañas, descargas seguras (`MSG-PAN-007` / `MSG-PAN-004`), estados vacíos (`MSG-PAN-016`, `MSG-PAN-017`, `MSG-PAN-018`) y consolidado de partidas en `Terminado`.
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) e inmutabilidad estricta (`RN-PAN-005`).
- [ ] Validación funcional aprobada por Product Owner e Integratel.
