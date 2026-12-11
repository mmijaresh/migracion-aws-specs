---
id: HU-PAN-002
title: "Especificación Funcional: Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-002 -- Especificación Funcional: Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-002`
* **Título:** Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre)
* **Flujo Oficial Asociado:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-002-input.md`, incorporando paginación interna a 10 registros por página, regla de acumulador económico dinámico (`RN-PAN-002`) y descarga estrictamente unitaria de evidencias. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea (Supervisor Técnico / Administrador):** Para auditar el desglose completo de obras hijas subordinadas a cualquier obra madre a nivel nacional, revisando cantidades ejecutadas, costos unitarios, montos acumulados y evidencias documentales y fotográficas de campo.
  * **Gestor de Empresa Colaboradora (EECC):** Para consultar el avance físico, el valor liquidado y las evidencias de campo de las obras hijas pertenecientes exclusivamente a las obras madre asignadas a su contrata.
  * **Auditor de Procesos / Auditoría Externa:** Para verificar la conciliación entre el avance físico de obras hijas terminadas o certificadas y la certificación económica macro de la obra madre, accediendo a los sustentos técnicos en almacenamiento cloud sin facultades de alteración operativa.
* **Quiero:** Desplegar desde la bandeja principal de obras madre una vista modal interactiva con paginación interna de **10 registros por página** que exhiba la relación jerárquica de todos los Itemplans Hijos asociados con sus cantidades terminadas, precios unitarios pactados, montos calculados y el acumulador consolidado dinámico (*"Sumatoria de terminados"* o *"Sumatoria de certificados"* cuando la totalidad de hijas estén certificadas), con capacidad de abrir un visor secundario para inspeccionar y descargar individualmente cada archivo de evidencia técnica y fotográfica de campo.
* **Para:** Garantizar la transparencia, integridad y trazabilidad técnica del despliegue de telecomunicaciones en la nueva plataforma cloud, permitiendo corroborar el sustento documental y físico de cada intervención en campo bajo una arquitectura estrictamente de solo lectura, paginación optimizada y cero impacto sobre los datos históricos.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea (Supervisor / Admin)** | Nacional (cualquier Obra Madre) | Abrir modal de hijas, paginar (10/pág.), ver acumulador dinámico, abrir modal de evidencias y descargar archivos unitarios. | Solo lectura; sin validación, carga ni edición de montos o evidencias. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre Obras Madre asignadas a su contrata (`RN-GLO-002`) | Abrir modal de hijas de sus obras y descargar unitariamente sus evidencias. | Acceso denegado sobre obras de otras contratas (`MSG-ERR-001`). |
| **Auditor de Procesos / Auditoría Externa** | Nacional (todas las contratas) | Auditoría completa de conciliación física/económica y descarga unitaria de sustentos. | Solo lectura estricta; cero facultades de alteración operativa. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el modelo jerárquico de despliegue de PangeaCo, la **Obra Madre (`Itemplan Madre`)** agrupa administrativa, contractual y financieramente múltiples intervenciones físicas en campo denominadas **Itemplans Hijas (`Itemplan Hija`)**. Mientras la obra madre gobierna la Orden de Compra y las Actas de Certificación, las obras hijas consolidan las cantidades ejecutadas, los precios unitarios y el sustento fotográfico/documental de las contratas.

Desde la bandeja principal (`HU-PAN-001`), al pulsar el botón de acción de obras hijas (icono de almacén/bodega) o el indicador numérico de conteo de hijas, se abre el modal de solo lectura **ITEMPLANS HIJAS**. Este componente mejora el comportamiento legacy al incorporar paginación interna de **10 registros por página** (clave para obras madre con alto volumen de hijas como `M-EXT-24-10-002` con 61 hijas) y un **acumulador económico dinámico** que conmuta automáticamente a *"Sumatoria de certificados"* cuando la totalidad de las hijas están certificadas, evitando que muestre `0.00` como ocurría en el sistema anterior.

### 2.2 Matriz de Controles — Modal Principal "ITEMPLANS HIJAS"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra el título fijo **"ITEMPLANS HIJAS"** acompañado del código de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-12-001`). |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción | No | Cierra el modal de Itemplans Hijas y retorna el foco a la bandeja principal (`HU-PAN-001`). |
| **Grilla: ITEMPLAN** | Texto alfanumérico | Solo lectura | Código identificador único de la obra hija (ej. `24-5521390639`, `24-5561791023`). |
| **Grilla: FECHA REGISTRO** | Fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Marca temporal de creación o alta cronológica de la obra hija (ej. `2024-12-11 15:47:44`). |
| **Grilla: ESTADO** | Etiqueta informativa | Solo lectura | Estado operativo del plan de la obra hija (ej. `TERMINADO`, `CERTIFICADO`, `EN OBRA`, `REGISTRADO`). |
| **Grilla: CANTIDAD** | Valor numérico decimal | Solo lectura | Cantidad total de unidades de obra o metrado ejecutado en campo (ej. `8.00`, `66.00`, `16.00`, `30.00`). |
| **Grilla: PRECIO** | Valor monetario | Solo lectura | Tarifa unitaria o preciario contractual pactado para la actividad (ej. `43.41`). |
| **Grilla: MONTO** | Valor monetario | Solo lectura | Importe económico calculado de la obra hija (`Cantidad * Precio`, ej. `347.28`, `2865.06`). |
| **Grilla: Evidencia** | Botón de acción por fila | No aplica | Abre la ventana modal secundaria **"Evidencia"** con el listado de archivos de sustento del Itemplan Hijo correspondiente. |
| **Paginación Interna del Modal** | Controles de paginación | No | Configurada estrictamente a **10 registros por página**, con indicador de rango y controles de avance/retroceso para navegar volúmenes altos de hijas. |
| **Pie: Acumulador "TOTAL"** | Valor monetario consolidado | Solo lectura | Calcula dinámicamente el consolidado global sobre **todas** las hijas de la Obra Madre: suma de `TERMINADO`, o suma de `CERTIFICADO` si el 100% de hijas están certificadas (ej. `S/. 5,686.71`), o `0.00` en estados mixtos sin terminados (`RN-PAN-002`). |
| **Pie: Leyenda del Total** | Microtexto explicativo dinámico | Solo lectura | Exhibe *"Sumatoria de terminados"* cuando totaliza obras terminadas, o *"Sumatoria de certificados"* cuando la totalidad de hijas está en estado `CERTIFICADO`. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra el modal y devuelve el foco a la bandeja principal. |

### 2.3 Matriz de Controles — Modal Secundario "Evidencia"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera: Título "Evidencia"** | Texto de cabecera | Solo lectura | Muestra **"Evidencia"** junto con el código del Itemplan Hijo consultado (ej. `ItemPlan: 24-5521390639`). |
| **Cabecera: Botón "X"** | Botón de acción | No | Cierra el visor secundario manteniendo abierto el modal de Itemplans Hijas en segundo plano. |
| **Columna Correlativo (`#`)** | Texto numérico secuencial | Solo lectura | Número correlativo del registro de evidencia (`1`, `2`, `3`...). |
| **Columna Descarga** | Botón de descarga unitaria | No aplica | Genera un enlace temporal seguro hacia almacenamiento cloud para descargar **individualmente** el archivo de sustento (`.pdf`, `.zip`, `.rar`, imágenes). |
| **Columna Fecha de registro** | Fecha y hora | Solo lectura | Momento exacto en que el archivo fue cargado a la plataforma. |
| **Columna Fecha de actualización** | Fecha y hora | Solo lectura | Fecha de última actualización del registro documental. |
| **Columna Usuario** | Texto en mayúsculas | Solo lectura | Nombre y apellidos completos del usuario operativo que registró el archivo. |
| **Columna U. Validado** | Texto descriptivo | Solo lectura | Nombre del supervisor técnico que validó la evidencia; si no registra validación, se muestra vacío o guion (`-`). |
| **Columna F. Validado** | Fecha y hora | Solo lectura | Marca temporal de validación técnica; si no fue validado, se muestra vacío o guion (`-`). |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra el visor de evidencias y retorna al modal de Itemplans Hijas. |

### 2.4 Alcance Excluido (Fuera de Alcance)
* Componente de carga o zona de arrastre (*uploader / dropzone*) para adjuntar nuevas evidencias.
* Botón interactivo de validación técnica de evidencias (`Validar`).
* Botón y flujo transaccional de *"Validar Costo"* o generación de solicitudes de certificación de Orden de Compra desde el modal.
* Creación, asociación o desvinculación manual de obras hijas respecto a una Obra Madre.
* Edición de metrados, cantidades, precios unitarios o estados de las obras hijas.
* Descarga masiva en un único archivo comprimido (`.zip`) de las evidencias de múltiples hijas: se preserva exclusivamente la **descarga unitaria** por archivo.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad | Toda obra hija listada en el modal pertenece fehacientemente a la Obra Madre invocada (`M-EXT-YY-MM-XXX`), cuya identificación figura en cabecera. |
| **`RN-PAN-002`** | Certificación Económica Centralizada y Acumulador Dinámico | Cálculo / Económica | El acumulador del modal evalúa el universo total de hijas de la Obra Madre:<br>1) Con hijas en `TERMINADO`: totaliza montos de terminadas con leyenda *"Sumatoria de terminados"*.<br>2) Con 100% de hijas en `CERTIFICADO`: totaliza montos de todas las certificadas con leyenda *"Sumatoria de certificados"*.<br>3) En estados mixtos sin terminadas ni 100% certificadas: muestra `0.00`. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La consulta de hijas, paginación interna, cálculo del acumulador y descarga unitaria de evidencias son 100% de solo lectura e idempotentes. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios `EECC` solo pueden consultar hijas y evidencias de Obras Madre asignadas a su contrata. Gestor Pangea, Administrador y Auditoría poseen visibilidad nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-002`** | Informativo (Estado Vacío) | *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."* | Al abrir el modal para una Obra Madre sin obras hijas vinculadas. |
| **`MSG-PAN-004`** | Advertencia (Archivo No Disponible) | *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* | Al intentar descargar una evidencia cuyo archivo físico no se encuentra disponible en almacenamiento cloud. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta de hijas o evidencias excede el umbral preventivo de espera. |
| **`MSG-PAN-014`** | Informativo (Estado Vacío) | *"El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."* | Al abrir el modal de evidencias de una obra hija sin archivos registrados. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."* | Cuando la sesión expiró o un usuario EECC intenta consultar una obra ajena a su contrata. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Validación RBAC"]
        start_node(["🟢 Inicio: Clic en Ver Itemplans Hijas desde HU-PAN-001"])
        check_auth{"¿Sesión activa y Obra Madre<br>autorizada para el usuario?"}
        err_auth["Mostrar MSG-ERR-001 y bloquear apertura"]
    end

    subgraph S2 ["2. Modal de Itemplans Hijas (Paginado 10/pág.)"]
        load_hijas["Consultar hijas paginadas (10/pág.) y calcular acumulador global"]
        check_hijas{"¿Posee Itemplans<br>Hijas asociadas?"}
        msg_empty_hijas["Mostrar estado vacío MSG-PAN-002 y Total 0.00"]
        eval_acc{"¿Evaluación del<br>acumulador RN-PAN-002?"}
        acc_term["Mostrar suma TERMINADO + 'Sumatoria de terminados'"]
        acc_cert["Mostrar suma CERTIFICADO + 'Sumatoria de certificados'"]
        acc_zero["Mostrar 0.00 + 'Sumatoria de terminados'"]
        render_modal["Renderizar grilla de 7 columnas + paginación interna"]
    end

    subgraph S3 ["3. Visor Secundario de Evidencias (Solo Lectura)"]
        opt_evid{"¿Usuario pulsa<br>Evidencia en una fila?"}
        load_evid["Consultar listado de evidencias del Itemplan Hijo"]
        check_evid{"¿Registra archivos<br>de evidencia?"}
        msg_no_evid["Mostrar estado vacío MSG-PAN-014"]
        render_evid["Mostrar grilla de evidencias con metadatos de auditoría"]
        opt_dl{"¿Pulsa Descarga<br>unitaria?"}
        check_file{"¿Archivo disponible en<br>almacenamiento cloud?"}
        msg_no_file["Notificar MSG-PAN-004 sin cerrar el visor"]
        dl_file["Descargar archivo individual mediante enlace temporal seguro"]
        end_node(["🔴 Fin: Cierre de modales y retorno a HU-PAN-001"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> load_hijas --> check_hijas
    check_hijas -- "No" --> msg_empty_hijas --> end_node
    check_hijas -- "Sí" --> eval_acc
    eval_acc -- "Existen TERMINADO" --> acc_term --> render_modal
    eval_acc -- "100% CERTIFICADO" --> acc_cert --> render_modal
    eval_acc -- "Otros / Mixto sin terminados" --> acc_zero --> render_modal

    render_modal --> opt_evid
    opt_evid -- "No (Cerrar)" --> end_node
    opt_evid -- "Sí" --> load_evid --> check_evid
    check_evid -- "No" --> msg_no_evid --> render_modal
    check_evid -- "Sí" --> render_evid --> opt_dl
    opt_dl -- "No (Cerrar visor)" --> render_modal
    opt_dl -- "Sí" --> check_file
    check_file -- "No" --> msg_no_file --> render_evid
    check_file -- "Sí" --> dl_file --> render_evid
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Matriz de Comportamiento del Acumulador Dinámico (`RN-PAN-002`)

| Composición de Estados de las Hijas (Universo Total de la Obra Madre) | Valor Mostrado en `TOTAL` | Leyenda Mostrada |
| :--- | :--- | :--- |
| Al menos 1 hija en estado `TERMINADO` (con o sin otros estados) | Sumatoria de `MONTO` de las hijas en `TERMINADO` | *"Sumatoria de terminados"* |
| 100% de las hijas en estado `CERTIFICADO` (ej. `M-EXT-24-12-001`, 5 de 5 certificadas) | Sumatoria de `MONTO` de todas las hijas (`S/. 5,686.71`) | *"Sumatoria de certificados"* |
| Estados mixtos sin ninguna en `TERMINADO` y sin 100% en `CERTIFICADO` (ej. `REGISTRADO` + `EN OBRA`) | `S/. 0.00` | *"Sumatoria de terminados"* |
| 0 hijas asociadas (`MSG-PAN-002`) | `S/. 0.00` | *"Sumatoria de terminados"* |

### 5.2 Estados de Interfaz Esperados
1. **Modal de Hijas Paginado:** 7 columnas fijas, control de paginación a 10 registros por página en el pie de la tabla y bloque de total dinámico invariante al navegar entre páginas.
2. **Modal de Evidencias Superpuesto:** Al cerrar el visor de evidencias (`X` o botón `Cerrar`), el modal de Itemplans Hijas conserva la página actual seleccionada sin recargar innecesariamente.
3. **Resiliencia en Descarga:** Si un archivo específico no está disponible en almacenamiento cloud (`MSG-PAN-004`), solo se notifica el aviso sobre esa descarga manteniendo disponible el resto de la lista.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Obra Madre con 61 hijas (`M-EXT-24-10-002`)** | El usuario abre el modal de hijas. | Presenta 7 páginas (6 páginas de 10 registros y 1 página de 1 registro). El acumulador al pie refleja la sumatoria global de las 61 hijas sin variar al paginar. |
| **Obra Madre con 100% hijas certificadas (`M-EXT-24-12-001`)** | Las 5 hijas están en estado `CERTIFICADO`. | Corrige la limitación legacy (que mostraba `0`) exhibiendo `S/. 5,686.71` con la leyenda *"Sumatoria de certificados"*. |
| **Obra Madre con 0 hijas** | Contador en bandeja igual a `0`. | El modal se despliega limpio mostrando el mensaje informativo `MSG-PAN-002`. |
| **Hija sin evidencias de campo** | El usuario pulsa el botón `Evidencia` en una hija sin archivos. | El modal secundario se abre mostrando el mensaje informativo `MSG-PAN-014`. |
| **Evidencia sin validación técnica** | Archivo cargado pero aún no validado por supervisor. | Las columnas `U. Validado` y `F. Validado` se exhiben vacías o con guion (`-`), permitiendo igualmente la descarga unitaria. |
| **Fallo puntual en archivo cloud** | Objeto eliminado o inaccesible en almacenamiento cloud. | Se muestra el mensaje `MSG-PAN-004` sin cerrar ni bloquear el modal de evidencias. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-002 @smoke @happy_path
Scenario: Apertura del modal de Itemplans Hijas con 100% de hijas certificadas y acumulador dinámico
  Given que el usuario ha accedido a la bandeja de Consulta Itemplan Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" tiene 5 Itemplans Hijas todas en estado "CERTIFICADO" por un total de S/. 5,686.71
  When presiona el botón de acción "Ver Itemplans Hijas" de la fila "M-EXT-24-12-001"
  Then el sistema despliega el modal "ITEMPLANS HIJAS" con el encabezado "ItemPlan: M-EXT-24-12-001"
  And presenta las 7 columnas en modo solo lectura con paginación interna de 10 registros por página
  And exhibe al pie "TOTAL: S/. 5,686.71" acompañado de la leyenda "Sumatoria de certificados"

@HU-PAN-002 @happy_path @pagination
Scenario: Paginación interna de 10 registros preservando el acumulador global de terminados
  Given que la Obra Madre "M-EXT-24-10-002" registra 61 Itemplans Hijas de las cuales 15 están en estado "TERMINADO" sumando S/. 9,840.50
  When el usuario abre el modal de Itemplans Hijas y avanza a la página 2
  Then la grilla exhibe los registros 11 al 20 de la Obra Madre
  And mantiene visible el total global "S/. 9,840.50" con la leyenda "Sumatoria de terminados"

@HU-PAN-002 @happy_path @evidence
Scenario: Consulta de visor secundario y descarga unitaria de evidencia de campo
  Given que el usuario visualiza el listado de Itemplans Hijas de "M-EXT-24-12-001"
  When presiona el botón "Evidencia" en la fila del Itemplan Hijo "24-5521390639"
  Then se abre el modal "Evidencia" con el código "ItemPlan: 24-5521390639"
  And muestra las columnas "#", "Descarga", "Fecha de registro", "Fecha de actualizacion", "Usuario", "U. Validado" y "F. Validado"
  And no incluye controles de carga de archivos, botón de validación ni descarga masiva ZIP
  When pulsa el botón de descarga de la fila 1
  Then el navegador inicia la descarga individual del archivo desde almacenamiento cloud

@HU-PAN-002 @negative @empty
Scenario: Visualización de estado vacío cuando la Obra Madre no tiene obras hijas
  Given que la Obra Madre "M-EXT-24-12-099" no posee Itemplans Hijas asociadas
  When el usuario abre el modal de Itemplans Hijas
  Then el modal muestra el mensaje oficial "MSG-PAN-002"

@HU-PAN-002 @negative @empty_evidence
Scenario: Visualización de estado vacío cuando el Itemplan Hijo no registra evidencias
  Given que el Itemplan Hijo "24-5521399999" no tiene evidencias registradas
  When el usuario pulsa el botón "Evidencia" sobre dicha fila
  Then el visor secundario muestra el mensaje oficial "MSG-PAN-014"

@HU-PAN-002 @negative @storage
Scenario: Manejo controlado cuando un archivo de evidencia no está disponible en almacenamiento cloud
  Given que el usuario visualiza las evidencias del Itemplan Hijo "24-5521390639"
  And el archivo de la fila 2 no se encuentra disponible temporalmente en almacenamiento cloud
  When presiona el botón de descarga de la fila 2
  Then el sistema despliega el mensaje oficial "MSG-PAN-004" y mantiene abierto el visor

@HU-PAN-002 @negative @security
Scenario: Restricción multitenant para usuario EECC sobre obras de otra contrata
  Given que el usuario posee perfil "Gestor de Empresa Colaboradora (EECC)" de "CONTRATA_A"
  When intenta acceder a las obras hijas o evidencias de una Obra Madre perteneciente a "CONTRATA_B"
  Then el sistema bloquea la consulta y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Modal de Itemplans Hijas de la Obra Madre (Sistema Actual As-Is)

![Modal de Itemplans Hijas de la Obra Madre PangeaCo](assets/modal_itemplan_hijos_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [modal_itemplan_hijos_gestion_obra_madre_pangeaco.png](assets/modal_itemplan_hijos_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Ventana modal legacy "ITEMPLANS HIJAS" para `M-EXT-24-12-001` mostrando las 7 columnas (`ITEMPLAN`, `FECHA REGISTRO`, `ESTADO`, `CANTIDAD`, `PRECIO`, `MONTO`, `Evidencia`), 5 obras hijas en estado `CERTIFICADO` y el acumulador legacy en `0`. En el sistema To-Be se incorpora paginación interna de 10 registros por página y el acumulador dinámico que consolida `S/. 5,686.71` con la leyenda *"Sumatoria de certificados"*.

### Referencia Visual 02: Disparador en Bandeja Principal de Consulta de Obra Madre (Sistema Actual As-Is)

![Bandeja Principal con Disparador de Itemplans Hijas](assets/listado_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Muestra el icono de almacén/bodega en la columna `ACCIÓN` y el contador `ITEMPLAN HIJOS` como disparadores del modal de desglose jerárquico.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockups Figma To-Be con paginación de 10 registros y visor de evidencias alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre).
* **Dependencia Compartida:** Dominio `usuarios` (RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-001`:** `HU-PAN-003` (Log de Estados), `HU-PAN-004` (Firmas de Acta), `HU-PAN-005` (Log Solicitudes OC), `HU-PAN-006` (Descarga de Acta Oficial).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 2)
  * Especificación Técnica SDD: [HU-PAN-002-tecnica.md](HU-PAN-002-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Reglas del acumulador dinámico (`RN-PAN-002`), paginación interna (10 registros/página) y descarga estrictamente unitaria confirmadas con el analista funcional.
- [x] Matriz de columnas de ambos modales ("ITEMPLANS HIJAS" y "Evidencia") y exclusiones de solo lectura definidas.
- [x] Catálogo de mensajes (`MSG-PAN-002`, `MSG-PAN-004`, `MSG-PAN-005`, `MSG-PAN-014`, `MSG-ERR-001`) validado en SSOT.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde verificando los 3 casos del acumulador dinámico y paginación sobre obras con >10 hijas.
- [ ] Descarga unitaria desde almacenamiento cloud verificada incluyendo el escenario de archivo ausente (`MSG-PAN-004`).
- [ ] Confirmada ausencia total de cargadores de archivos, botones de validación y descarga ZIP masiva.
- [ ] Validación funcional firmada por Product Owner e Integratel.
