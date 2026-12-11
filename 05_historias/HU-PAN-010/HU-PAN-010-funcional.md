---
id: HU-PAN-010
title: "Especificación Funcional: Consulta y Descarga de Evidencias de Campo del Itemplan Hijo"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-016
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-010 -- Especificación Funcional: Consulta y Descarga de Evidencias de Campo del Itemplan Hijo

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-010`
* **Título:** Consulta y Descarga de Evidencias de Campo del Itemplan Hijo
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio)
* **Flujo Oficial Asociado:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-010-input.md` y el flujo oficial `FLUJO-PAN-002`, formalizando el modal de 7 columnas de auditoría documental (`RN-PAN-016`), descarga unitaria directa y segura desde almacenamiento cloud, normalización con guion (`-`) para metadatos opcionales pendientes y estado vacío oficial `MSG-PAN-014`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea / Supervisor Técnico:** Para acceder y consultar la relación histórica de evidencias documentales y fotográficas registradas para una obra hija, verificando fechas de carga, actualización y validación técnica, y descargando de forma directa y segura los archivos custodiados en el almacenamiento cloud como sustento de liquidación o auditoría de campo.
  * **Gestor de Empresa Colaboradora (EECC):** Para revisar el estado de validación técnica y descargar los sustentos probatorios de las obras asignadas a su contrata, confirmando que la documentación remitida se encuentre debidamente archivada.
  * **Auditor Técnico / Control de Calidad:** Para fiscalizar los registros probatorios de culminación de trabajos en campo, cotejando el usuario emisor y el validador técnico junto con sus respectivas estampas de tiempo.
* **Quiero:** Disponer de una interfaz modal interactiva (**"Evidencia"**) invocada desde la columna de acciones de la bandeja principal (`HU-PAN-007`) mediante la acción **"Evidencia"**, que permita consultar la tabla de evidencias de campo vinculadas a la obra exponiendo el correlativo numérico (`#`), una acción de descarga directa hacia el archivo original en almacenamiento cloud (documentos digitales, archivos comprimidos e imágenes), la fecha y hora de registro, la fecha y hora de última actualización, el nombre completo del usuario que cargó el archivo, el nombre completo del usuario validador técnico y la fecha y hora de validación; presentando un estado vacío informativo (`MSG-PAN-014`) cuando no existan archivos asociados y garantizando un entorno 100% de solo lectura e idempotente sin controles de carga, validación, edición ni eliminación.
* **Para:** Proporcionar acceso ágil, seguro e inmutable a los sustentos documentales y fotográficos de las obras ejecutadas, agilizando las auditorías técnicas de liquidación, eliminando dependencias manuales de solicitud de archivos y asegurando que las consultas no alteren los registros ni los archivos custodiados en la nube.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea / Supervisor Técnico** | Nacional (todas las obras hijas activas) | Abrir modal "Evidencia", auditar metadatos de carga/validación y descargar archivos individuales. | Solo lectura estricta; sin carga de nuevos archivos, sin validación técnica ni eliminación. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre obras hijas asignadas a su contrata (`RN-GLO-002`) | Consultar metadatos y descargar sustentos probatorios de las obras de su contrata. | Acceso y descarga bloqueados sobre obras de otras contratas (`MSG-ERR-001`). |
| **Auditor Técnico / Control de Calidad** | Nacional (todas las contratas) | Fiscalizar evidencias, usuarios emisores/validadores, marcas temporales y descargar respaldos. | Solo lectura estricta; cero facultades operativas de modificación. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Durante la ejecución física en campo y pre-liquidación de un Itemplan Hijo en PangeaCo, las Empresas Colaboradoras y supervisores respaldan los trabajos realizados mediante archivos probatorios (planos de replanteo, protocolos de pruebas de potencia, actas de recepción de campo, fotografías de cableado vertical/horizontal y reportes de certificación técnica), los cuales son revisados y validados por supervisión técnica antes del cierre de liquidación.

En la arquitectura target sobre AWS, el modal **"Evidencia"** opera exclusivamente como visor de auditoría y descarga 100% de solo lectura (`RN-PAN-005`), erradicando los mecanismos mutativos del sistema legacy (zonas de arrastre/carga de archivos y botones de validación). La acción **"Evidencia"** se habilita desde la bandeja principal (`HU-PAN-007`) para todas las obras hijas que **no** se encuentren en estado cancelado (`RN-PAN-016`). Al concluir la consulta o descarga, el cierre del modal devuelve al usuario a la bandeja principal preservando sus filtros y paginación.

### 2.2 Matriz de Controles y Columnas del Modal "Evidencia"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Acción "Evidencia"** | Botón de acción por fila | Sí | Ubicado en la columna de acciones de la bandeja principal (`HU-PAN-007`). Habilitado para obras hijas activas (no canceladas). Abre el modal de evidencias de la obra seleccionada. |
| **Cabecera: Título "Evidencia"** | Encabezado modal informativo | Sí | Muestra el título fijo **"Evidencia"**. |
| **Cabecera: Subtítulo Código Itemplan** | Texto informativo | Sí | Exhibe el código identificador de 13 caracteres de la obra hija consultada (ej. `25-5592500052`). |
| **Cabecera: Botón Cerrar ("X")** | Botón de cierre | Sí | Cierra el modal y retorna el foco a la bandeja principal (`HU-PAN-007`) sin perder los filtros ni la página activa. |
| **Tabla: Columna `#` (Correlativo)** | Texto numérico secuencial | Sí | Número correlativo consecutivo (`1`, `2`, `3`...) asignado a cada evidencia listada para la obra. |
| **Tabla: Columna `Descarga` (Botón "Descargar Evidencia")** | Botón de acción por fila | Sí | Transfiere directamente al dispositivo del usuario el archivo custodiado en almacenamiento cloud conservando su formato original (`.pdf`, `.zip`, `.rar` o imagen) mediante canal seguro, mostrando la notificación `MSG-PAN-007`. |
| **Tabla: Columna `Fecha de registro`** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Sí | Marca temporal exacta de carga inicial del archivo (ej. `2025-03-27 12:41:25`). |
| **Tabla: Columna `Fecha de actualizacion`** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | No | Marca temporal de última actualización del registro (ej. `2025-03-28 13:57:59`), o guion (`-`) cuando no existan modificaciones posteriores. |
| **Tabla: Columna `Usuario`** | Texto en mayúsculas | Sí | Nombre completo del usuario que cargó la evidencia normalizado en mayúsculas (ej. `IVONNE NOELINA`). |
| **Tabla: Columna `U. Validado`** | Texto en mayúsculas | No | Nombre completo del supervisor o validador técnico que dio conformidad, o guion (`-`) si permanece pendiente de validación. |
| **Tabla: Columna `F. Validado`** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | No | Marca temporal exacta de la validación técnica, o guion (`-`) si la evidencia aún no ha sido validada. |
| **Contenedor Estado Vacío** | Aviso informativo central | No | Cuando la obra no registra evidencias asociadas, reemplaza la tabla por un aviso centrado con el mensaje oficial `MSG-PAN-014`. |
| **Pie: Botón "Cerrar"** | Botón secundario | Sí | Cierra el modal y devuelve el foco a la bandeja de origen conservando su contexto intacto. |
| **Control Multitenant EECC** | Validación transparente de seguridad | Sí | Valida en servidor la pertenencia de la obra a la contrata del usuario antes de desplegar la tabla o habilitar la descarga (`RN-GLO-002`). |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Zona de carga o arrastre de archivos (*dropzone*) y controles para subir nuevas evidencias documentales o fotográficas.
* Botón o acción operativa **"Validar"** del sistema legacy para otorgar conformidad técnica.
* Edición, reemplazo, renombramiento o alteración de archivos custodiados.
* Eliminación lógica o física de evidencias del repositorio cloud.
* Descarga masiva o empaquetado en lote de evidencias de múltiples obras en un único archivo comprimido.
* Consulta de la Bitácora de Situaciones de campo de la fase `En Obra` (cubierta por `HU-PAN-012`).

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Las evidencias consultadas corresponden inequívocamente al Itemplan Hijo seleccionado, manteniendo trazabilidad hacia su Obra Madre rectora. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La consulta y descarga de evidencias son 100% de solo lectura e idempotentes; cero alteraciones de estado y cero modificaciones sobre los archivos en la nube. |
| **`RN-PAN-016`** | Consulta y Descarga Segura de Evidencias de Campo del Itemplan Hijo | Auditoría / Disponibilidad | Habilitado para obras no canceladas; presenta la tabla de 7 columnas con metadatos de carga y validación, guiones (`-`) en campos no informados, descarga unitaria segura y estado vacío `MSG-PAN-014`, excluyendo controles de carga o validación. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Usuarios `EECC` solo consultan y descargan evidencias de obras asignadas a su contrata; perfiles centrales y auditoría acceden a nivel nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-007`** | Informativo (Éxito / Inicio Descarga) | *"Iniciando descarga segura del documento..."* | Notificación flotante al disparar la descarga directa de una evidencia disponible. *(Nota de alineación: variante contextual operativa de `MSG-PAN-007` del catálogo del dominio `pangeaco`).* |
| **`MSG-PAN-014`** | Informativo (Estado Vacío) | *"El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."* | Cuando la obra hija no cuenta con archivos de evidencia vinculados. |
| **`MSG-PAN-004`** | Advertencia (Archivo No Disponible) | *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* | Cuando el registro existe en el catálogo histórico pero el archivo no puede recuperarse desde almacenamiento cloud. |
| **`MSG-PAN-009`** | Validación (Formato Código) | *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* | Cuando se invoca la consulta con un identificador de obra hija de formato inválido. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* | Ante demora o degradación que supere el tiempo máximo de respuesta. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar o descargar las evidencias de esta obra."* | Cuando falla la autorización multitenant EECC o el usuario carece de permisos vigentes. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Validación de Seguridad"]
        start_node(["🟢 Inicio: Clic en Evidencia desde HU-PAN-007"])
        check_auth{"¿Sesión activa y Obra Hija<br>autorizada (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear apertura"]
        check_active{"¿Obra Hija en estado<br>activo (no cancelada)?"}
        block_cancel["Acción no disponible para obras canceladas (RN-PAN-016)"]
    end

    subgraph S2 ["2. Consulta de Metadatos de Evidencias"]
        fetch_list["Consultar lista cronológica de evidencias del Itemplan Hijo"]
        check_rows{"¿Existen evidencias<br>registradas?"}
        show_empty["Desplegar modal con estado vacío oficial MSG-PAN-014"]
        render_table["Renderizar tabla de 7 columnas normalizando campos pendientes con '-'"]
    end

    subgraph S3 ["3. Descarga Directa Segura y Cierre"]
        opt_dl{"¿Usuario pulsa Descargar<br>Evidencia en una fila?"}
        check_cloud{"¿Archivo disponible en<br>almacenamiento cloud?"}
        err_s3["Mostrar alerta MSG-PAN-004 manteniendo el modal abierto"]
        start_dl["Notificar MSG-PAN-007 e iniciar descarga directa segura"]
        close_modal["Pulsar botón Cerrar o control X"]
        end_node(["🔴 Fin: Retorno a HU-PAN-007 conservando filtros y página"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> check_active
    check_active -- "No" --> block_cancel --> end_node
    check_active -- "Sí" --> fetch_list --> check_rows
    check_rows -- "No" --> show_empty --> close_modal
    check_rows -- "Sí" --> render_table --> opt_dl
    opt_dl -- "No" --> close_modal
    opt_dl -- "Sí" --> check_cloud
    check_cloud -- "No" --> err_s3 --> opt_dl
    check_cloud -- "Sí" --> start_dl --> opt_dl
    close_modal --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Tabla de Evidencias (`ItemPlan: 25-5592500052`)

| # | Descarga | Fecha de registro | Fecha de actualizacion | Usuario | U. Validado | F. Validado |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `1` | Descargar Evidencia | `2025-03-27 12:41:25` | `2025-03-28 13:57:59` | `IVONNE NOELINA` | `-` | `-` |
| `2` | Descargar Evidencia | `2025-03-29 09:15:10` | `-` | `IVONNE NOELINA` | `FERNANDO LOZADA` | `2025-03-30 16:40:00` |

### 5.2 Estados de Interfaz Esperados
1. **Estado con Evidencias:** Modal `"Evidencia"` con subtítulo del código de Itemplan, tabla de 7 columnas de solo lectura, guiones (`-`) en columnas opcionales no pobladas y botón de descarga directa por fila.
2. **Estado Vacío:** Si la obra no registra archivos, el cuerpo del modal muestra únicamente el mensaje centrado `MSG-PAN-014` y el botón `"Cerrar"`, sin zona de carga de archivos.
3. **Contingencia en Descarga:** Si un archivo no existe en almacenamiento cloud, la alerta `MSG-PAN-004` se muestra sobre el modal sin cerrarlo ni redirigir a pantallas de error externas.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Evidencia cargada y aún pendiente de validación técnica** | Registro #1 de `25-5592500052` posee fecha de registro y actualización pero sin validador asignado. | Muestra `IVONNE NOELINA` en `Usuario`, sus estampas temporales y guion (`-`) en `U. Validado` y `F. Validado`; permite descargar el archivo normalmente. |
| **Evidencia en formato `.pdf`, `.zip`, `.rar` o imagen** | Archivo probatorio comprimido o fotográfico en el repositorio cloud. | La descarga directa conserva el nombre y extensión originales del archivo tras notificar `MSG-PAN-007`. |
| **Obra hija sin evidencias registradas** | Obra en etapa temprana (`REGISTRADO` o `DISEÑO`) sin archivos asociados. | El modal se abre limpiamente mostrando el mensaje oficial `MSG-PAN-014`. |
| **Obra hija en estado `CANCELADO`** | Fila de obra cancelada en `HU-PAN-007`. | La acción `"Evidencia"` permanece deshabilitada o no expuesta conforme a `RN-PAN-016`. |
| **Archivo ausente en almacenamiento cloud** | Metadato presente pero objeto físico no encontrado en nube. | Se despliega la advertencia controlada `MSG-PAN-004` permitiendo consultar/descargar otras evidencias del modal. |
| **Usuario EECC intenta acceder a obra de otra contrata** | Solicitud fuera del ámbito de la contrata del usuario autenticado. | Se bloquea tanto el listado como la descarga mostrando `MSG-ERR-001`. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-010 @smoke @happy_path
Scenario: Visualización de evidencias con metadatos de auditoría y descarga directa segura
  Given que el usuario ha accedido a la bandeja de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo activo "25-5592500052" posee una evidencia registrada el "2025-03-27 12:41:25" por "IVONNE NOELINA" pendiente de validación
  When pulsa la acción "Evidencia" en la fila del Itemplan "25-5592500052"
  Then el sistema abre el modal "Evidencia" con subtítulo "25-5592500052" sin controles de carga ni botones de validación
  And exhibe las 7 columnas "#", "Descarga", "Fecha de registro", "Fecha de actualizacion", "Usuario", "U. Validado" y "F. Validado"
  And despliega "-" en "U. Validado" y "F. Validado"
  When el usuario pulsa "Descargar Evidencia" en la fila #1
  Then visualiza la notificación "MSG-PAN-007" y el navegador descarga directamente el archivo en su formato original

@HU-PAN-010 @happy_path @validated_evidence
Scenario: Visualización de evidencia con validación técnica completada y retorno limpio
  Given que un Itemplan Hijo posee una evidencia validada por "FERNANDO LOZADA" el "2025-03-30 16:40:00" sin fecha de actualización posterior
  When el usuario abre el modal "Evidencia"
  Then visualiza "-" en "Fecha de actualizacion", "FERNANDO LOZADA" en "U. Validado" y "2025-03-30 16:40:00" en "F. Validado"
  And al pulsar "Cerrar" retorna a la bandeja principal (HU-PAN-007) preservando sus filtros y paginación

@HU-PAN-010 @negative @empty
Scenario: Estado vacío informativo cuando la obra hija no registra evidencias
  Given que el Itemplan Hijo activo "25-5592500099" no posee archivos de evidencia registrados
  When el usuario abre el modal "Evidencia"
  Then visualiza el mensaje oficial "MSG-PAN-014" y el botón "Cerrar"

@HU-PAN-010 @negative @storage
Scenario: Manejo controlado cuando el archivo no está disponible en almacenamiento cloud
  Given que el archivo correspondiente a la evidencia #1 no existe en el repositorio cloud
  When el usuario pulsa "Descargar Evidencia"
  Then el sistema muestra la advertencia oficial "MSG-PAN-004" manteniendo el modal operativo

@HU-PAN-010 @negative @security
Scenario: Bloqueo de consulta y descarga para usuario EECC de otra contrata
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta consultar o descargar evidencias de un Itemplan Hijo perteneciente a "CONTRATA_B"
  Then el sistema deniega la acción y presenta el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Disparador de Evidencias en Bandeja Principal de Consulta de Itemplan

![Bandeja Principal de Consulta de Itemplan y Disparador Evidencia](assets/listado_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura de la bandeja principal de Consulta de Itemplan (`HU-PAN-007`) donde cada fila de obra hija activa expone la acción `"Evidencia"` en la columna de acciones para invocar el modal de evidencias.

### Referencia Visual 02: Modal As-Is de Evidencias de Campo con Metadatos de Validación

![Modal As-Is de Evidencias de Campo](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_evidencias_itemplan_gestion_obra_pangeaco.png](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is del modal `"Evidencia"` para `25-5592500052`, mostrando las 7 columnas (`#`, `Descarga`, `Fecha de registro`, `Fecha de actualizacion`, `Usuario`, `U. Validado`, `F. Validado`), el registro #1 cargado por `IVONNE NOELINA` el `2025-03-27 12:41:25` con actualización `2025-03-28 13:57:59`, y el botón `"Cerrar"`. En la versión To-Be los campos opcionales vacíos se normalizan con guion (`-`) y la descarga se atiende de forma directa y segura desde almacenamiento cloud.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipo To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Reutilización Inter-Historia:** Comparte contrato funcional y componente de visor de evidencias con `HU-PAN-002` (acceso desde Obra Madre) y `HU-PAN-013` (acceso desde Bandeja de Validación).
* **Historias Hermanas en `HL-PAN-002`:** `HU-PAN-008` (Log de Estados), `HU-PAN-009` (Estaciones y PO), `HU-PAN-011` (Ficha Integral y Mapa Interactivo), `HU-PAN-012` (Pestañas de Ciclo de Vida y Bitácora de Situaciones).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 11)
  * Especificación Técnica SDD: [HU-PAN-010-tecnica.md](HU-PAN-010-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Estructura del modal de 7 columnas, descarga directa unitaria, normalización con guion (`-`) y restricción para obras no canceladas confirmados en `HU-PAN-010-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-016`, `RN-GLO-002` y mensajes `MSG-PAN-007`, `MSG-PAN-004`, `MSG-PAN-014`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas (zona de carga, validación técnica, edición, eliminación, descarga masiva) delimitadas expresamente.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando las 7 columnas, guion `-` en metadatos opcionales, descarga directa con `MSG-PAN-007`, contingencia `MSG-PAN-004` y estado vacío `MSG-PAN-014`.
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) y supresión total de controles de subida o validación (`RN-PAN-005`).
- [ ] Validación funcional aprobada por Product Owner e Integratel.
