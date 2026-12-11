---
id: HU-PAN-006
title: "Especificación Funcional: Descarga y Visualización de Documentos de Actas Oficiales de Obra"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-012
  - RN-GLO-002
  - RN-GLO-005
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-006 -- Especificación Funcional: Descarga y Visualización de Documentos de Actas Oficiales de Obra

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-006`
* **Título:** Descarga y Visualización de Documentos de Actas Oficiales de Obra
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre
* **Prioridad:** Media
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre)
* **Flujo Oficial Asociado:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-006-input.md`, formalizando la descarga directa sin modal intermedio (`.pdf`, `.zip`, `.rar`), el estado deshabilitado "Sin Acta" con tooltip `MSG-PAN-003`, la nomenclatura normalizada `Acta_{codigo_obra_madre}.{ext}`, la regla `RN-PAN-012` y el catálogo completo de mensajería (`MSG-PAN-007`, `MSG-PAN-003`, `MSG-PAN-008`, `MSG-ERR-001`, `MSG-PAN-005`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras / Control de Despliegue Pangea:** Para acceder y descargar de manera ágil el documento oficial de acta de obra en formato digital como respaldo técnico ante revisiones contractuales o auditorías de campo.
  * **Gestor de Empresa Colaboradora (EECC):** Para descargar y verificar el expediente del acta de obra debidamente certificada correspondiente a los proyectos asignados a su contrata.
  * **Jefatura de Obra / Gerencia:** Para fiscalizar y disponer del documento probatorio que sustenta las liquidaciones económicas y los pagos autorizados hacia las contratas.
  * **Auditor Técnico / Control de Calidad:** Para cotejar la inmutabilidad documental del acta archivada frente a las firmas registradas en el circuito de aprobación (`HU-PAN-004`).
* **Quiero:** Disponer en la bandeja principal de obras madre (`HU-PAN-001`) de una acción directa de descarga que permita obtener el archivo del Acta Oficial de Obra (en formato `.pdf` o archivo comprimido histórico `.zip` / `.rar`) custodiado en el repositorio de almacenamiento cloud de la plataforma, contando con validación automática de disponibilidad que mantenga el botón habilitado cuando la obra posea acta emitida o muestre un estado deshabilitado con indicador **"Sin Acta"** y tooltip explicativo cuando el expediente aún no haya sido generado, aplicando controles de seguridad multitenant y garantizando una descarga directa 100% de solo lectura que preserve la inmutabilidad del archivo original sin requerir modales de previsualización intermedia.
* **Para:** Proporcionar acceso inmediato, seguro y confiable al sustento legal y contractual de culminación de las obras, eliminando trámites manuales de solicitud de archivos, previniendo la alteración o pérdida de documentación histórica y asegurando que las descargas no provoquen efectos secundarios sobre el repositorio cloud ni sobre el estado operativo de las obras en AWS.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras / Control de Despliegue Pangea** | Nacional (todas las Obras Madre) | Consultar disponibilidad y descargar directamente el archivo de Acta Oficial de Obra. | Solo lectura; sin facultades para cargar, reemplazar ni eliminar actas. |
| **Jefatura de Obra / Gerencia** | Nacional (todas las Obras Madre) | Descargar el documento probatorio del acta oficial para fiscalización de liquidaciones. | Solo lectura estricta; sin edición ni alteración documental. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre Obras Madre asignadas a su contrata (`RN-GLO-002`) | Descargar las actas oficiales emitidas correspondientes a las obras de su empresa colaboradora. | Bloqueo inmediato al intentar descargar actas de obras pertenecientes a otras contratas (`MSG-ERR-001`). |
| **Auditor Técnico / Control de Calidad** | Nacional (todas las contratas) | Descargar el expediente oficial para cotejar consistencia documental frente al log de firmas (`HU-PAN-004`). | Cero facultades de carga, modificación o depuración de archivos. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el modelo operativo de PangeaCo, una vez culminada la ejecución técnica de las obras hijas y completada la liquidación de partidas en campo, se formaliza el Acta Oficial de Obra a nivel de la Obra Madre (`RN-PAN-002`). Este documento oficial respalda el cumplimiento de los estándares de ingeniería y habilita la posterior certificación económica de la Orden de Compra. Tras completarse la cadena jerárquica de firmas multinivel (Empresa Colaboradora, Jefatura de Obra y Gerencia, `RN-PAN-003` / `RN-GLO-005`), el expediente digital queda custodiado en el repositorio de almacenamiento cloud.

Desde la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`), cada fila de la grilla exhibe el control de descarga de acta en la columna de acciones. Si la obra cuenta con acta emitida, el botón aparece activo y al pulsarlo dispara la descarga directa del documento hacia el navegador del usuario —conservando su formato original (`.pdf`, o `.zip` / `.rar` en expedientes históricos legados) bajo la nomenclatura normalizada `Acta_{codigo_obra_madre}.{ext}`— sin abrir ningún modal de previsualización intermedia. Si la obra se encuentra en estados preliminares (`REGISTRADO`, `LIQUIDADO`) o aún no cuenta con acta emitida, el control se presenta deshabilitado con el indicador **"Sin Acta"** y tooltip explicativo (`MSG-PAN-003`), evitando peticiones fallidas. El usuario permanece en la bandeja principal (`HU-PAN-001`) con sus filtros intactos para continuar auditando otras obras o abrir los modales complementarios (`HU-PAN-002`, `HU-PAN-003`, `HU-PAN-004`, `HU-PAN-005`).

### 2.2 Matriz de Controles y Comportamiento de Pantalla

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Botón "Descargar Acta"** | Botón de acción (ícono de descarga) | No aplica | Ubicado en la columna de acciones de cada fila de la bandeja principal (`HU-PAN-001`). Se presenta activo cuando la Obra Madre cuenta con acta oficial emitida; al pulsarlo inicia la descarga directa y segura del archivo hacia el equipo local sin abrir modal intermedio. |
| **Bandeja: Indicador "Sin Acta" (Deshabilitado)** | Botón deshabilitado / Indicador de estado | No aplica | Cuando la Obra Madre no registra acta oficial emitida en el repositorio (`RN-PAN-012`), el control permanece deshabilitado e impide el clic, evitando invocaciones innecesarias. |
| **Bandeja: Tooltip de Ayuda Flotante** | Microtexto informativo contextual | No | Sobre botón activo muestra `"Descargar acta oficial"`. Sobre botón inactivo muestra el mensaje oficial `MSG-PAN-003`: *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."* |
| **Notificación: Alerta de Descarga en Progreso** | Notificación flotante temporal (Toast) | No | Al pulsar el botón habilitado, muestra temporalmente el mensaje oficial `MSG-PAN-007` confirmando el inicio de la transferencia segura del documento. |
| **Documento: Archivo de Acta Descargado** | Archivo digital (`.pdf`, `.zip`, `.rar`) | **Sí** | Transferencia directa al navegador conservando la extensión original del archivo custodiado (predominantemente `.pdf`, o `.zip` / `.rar` en expedientes históricos), con nomenclatura normalizada `Acta_{codigo_obra_madre}.{ext}` sin modal de previsualización intermedia. |
| **Notificación: Alerta de Documento No Disponible** | Notificación flotante de advertencia (Toast) | No | Si el expediente no se encuentra accesible en el repositorio cloud o el enlace temporal caducó, despliega el mensaje oficial `MSG-PAN-008` sin romper la navegación ni perder los filtros de la bandeja. |
| **Control de Acceso Multitenant (EECC)** | Validación de seguridad en sesión | **Sí** | Verifica de forma transparente que la Obra Madre pertenezca a la Empresa Colaboradora autenticada antes de autorizar la descarga; de lo contrario deniega la operación con `MSG-ERR-001`. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Formularios o mecanismos para cargar, subir o registrar nuevas actas firmadas.
* Sustitución, edición o reemplazo de archivos de actas previamente custodiados.
* Circuito de firma digital y auditoría de aprobaciones multinivel (alcance de `HU-PAN-004`).
* Validación y aprobación de costos de certificación asociados al acta.
* Emisión o modificación de solicitudes de Órdenes de Compra (alcance de `HU-PAN-005` y módulos financieros).
* Proceso de cancelación de obras o carga de sustentos de baja.
* Eliminación física o depuración de expedientes documentales en el repositorio cloud.
* Visor o modal embebido de previsualización previa de documentos (descarga directa confirmada).

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Integridad / Certificación | El Acta Oficial de Obra se emite y consolida exclusivamente sobre la Obra Madre como respaldo contractual de sus obras hijas. |
| **`RN-PAN-003`** | Aprobación Multinivel para Acta IP Madre | Gobernanza / Aprobación | El documento oficial descargable corresponde al expediente formal generado tras completarse la cadena jerárquica de firmas (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`). |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La verificación de disponibilidad y la descarga del acta son 100% de solo lectura e idempotentes, sin alterar el estado de la obra ni modificar el archivo custodiado. |
| **`RN-PAN-012`** | Disponibilidad y Descarga Segura de Documento de Acta Oficial | Disponibilidad / Seguridad | La descarga directa requiere existencia previa del expediente en almacenamiento cloud. En obras sin acta emitida, el control se muestra deshabilitado ("Sin Acta") con tooltip `MSG-PAN-003`. Opera de manera directa y transparente para formatos `.pdf`, `.zip` y `.rar`. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios de Empresa Colaboradora (`EECC`) únicamente pueden descargar actas de obras asignadas a su contrata. Los perfiles centrales, jefatura, gerencia y auditoría tienen acceso nacional. |
| **`RN-GLO-005`** | Circuito Universal Jerárquico de Firmas Digitales | Gobernanza / Secuencia | El expediente de acta oficial descargable presupone la conformidad previa de todas las instancias del circuito jerárquico de firmas autorizadas. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-007`** | Éxito / Informativo (Toast) | *"Iniciando descarga segura del documento de acta oficial..."* | Al pulsar el botón habilitado `"Descargar Acta"` y confirmarse el inicio de la descarga directa. |
| **`MSG-PAN-003`** | Informativo / Bloqueo UI (Tooltip) | *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."* | Al posicionar el cursor sobre el control deshabilitado `"Sin Acta"` en obras sin expediente emitido. |
| **`MSG-PAN-008`** | Advertencia / Error (Toast) | *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."* | Cuando el archivo registrado no existe en almacenamiento cloud o el enlace temporal de descarga ha caducado. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar o descargar el documento de acta de esta obra."* | Al detectar sesión expirada, perfil sin permisos o intento de usuario EECC de descargar el acta de otra contrata (`RN-GLO-002`). |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* | Cuando la solicitud del enlace de descarga excede el tiempo máximo de respuesta permitido. |

> **Nota de Consistencia Funcional:** No aplica modal de confirmación previo a la descarga ni modal de previsualización intermedia, ya que la operación es una descarga directa de solo lectura que no muta datos.

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Validación Visual en Bandeja HU-PAN-001"]
        start_node(["🟢 Inicio: Usuario visualiza fila de Obra Madre en HU-PAN-001"])
        check_has_acta{"¿La Obra Madre cuenta con<br>acta oficial emitida (RN-PAN-012)?"}
        show_disabled["Mostrar control deshabilitado Sin Acta con tooltip MSG-PAN-003"]
        act_click["Usuario pulsa botón activo Descargar Acta"]
    end

    subgraph S2 ["2. Seguridad Multitenant y Disponibilidad Cloud"]
        check_auth{"¿Sesión activa y Obra Madre<br>autorizada (RN-GLO-002)?"}
        err_auth["Bloquear acción y notificar MSG-ERR-001"]
        check_timeout{"¿Respuesta dentro<br>del tiempo límite?"}
        err_timeout["Notificar alerta MSG-PAN-005 para reintento"]
        check_cloud{"¿Archivo accesible en<br>almacenamiento cloud?"}
        err_cloud["Desplegar toast de advertencia MSG-PAN-008 sin salir de la bandeja"]
    end

    subgraph S3 ["3. Descarga Directa sin Modal Intermedio"]
        show_toast["Mostrar toast informativo MSG-PAN-007"]
        trigger_dl["Iniciar descarga directa de Acta_codigo.ext (.pdf / .zip / .rar)"]
        end_node(["🔴 Fin: Usuario permanece en bandeja principal HU-PAN-001"])
    end

    start_node --> check_has_acta
    check_has_acta -- "No" --> show_disabled --> end_node
    check_has_acta -- "Sí" --> act_click --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> check_timeout
    check_timeout -- "No" --> err_timeout --> end_node
    check_timeout -- "Sí" --> check_cloud
    check_cloud -- "No" --> err_cloud --> end_node
    check_cloud -- "Sí" --> show_toast --> trigger_dl --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Estados del Control de Descarga en la Columna de Acciones

| Condición de la Obra Madre | Estado del Control | Texto / Tooltip | Resultado de Interacción |
| :--- | :--- | :--- | :--- |
| **Obra con Acta Oficial Emitida** (`.pdf`, `.zip`, `.rar`) | Habilitado (activo) | `"Descargar acta oficial"` | Muestra toast `MSG-PAN-007` e inicia descarga directa de `Acta_{codigo_obra_madre}.{ext}` sin abrir modal intermedio. |
| **Obra sin Acta Emitida** (ej. `REGISTRADO`, `LIQUIDADO`, en aprobación) | Deshabilitado (`Sin Acta`) | `MSG-PAN-003` (*"El documento de acta oficial aún no ha sido emitido..."*) | No ejecuta peticiones ni altera la pantalla. |
| **Acta Registrada pero Inaccesible en Cloud** | Habilitado $\rightarrow$ Error controlado | Alerta flotante `MSG-PAN-008` | Informa indisponibilidad temporal manteniendo intacta la bandeja y los filtros aplicados. |

### 5.2 Reglas de Nomenclatura y Continuidad de Navegación
1. **Nomenclatura Normalizada:** Todo archivo descargado adopta el nombre estandarizado `Acta_{codigo_obra_madre}.{ext}` (ej. `Acta_M-EXT-24-12-001.pdf`, `Acta_M-EXT-23-08-014.zip`), preservando íntegramente el contenido binario y la extensión del archivo original.
2. **Cero Interrupción de Flujo:** La descarga no abre nuevas pestañas vacías ni modales bloqueantes; el usuario permanece en la bandeja principal (`HU-PAN-001`) con el foco y filtros preservados.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Descarga exitosa de Acta PDF** | Obra Madre `M-EXT-24-12-001` en estado `CERTIFICADO` con archivo `.pdf` custodiado en cloud. | Despliega toast `MSG-PAN-007` y descarga directamente `Acta_M-EXT-24-12-001.pdf` sin modal intermedio. |
| **Descarga exitosa de expediente histórico comprimido** | Obra Madre histórica `M-EXT-23-08-014` cuyo expediente archivado es `.zip` o `.rar`. | Descarga directamente `Acta_M-EXT-23-08-014.zip` (o `.rar`) conservando el formato original de manera transparente. |
| **Obra Madre sin acta emitida** | Obra en fase `REGISTRADO` o `LIQUIDADO` sin expediente emitido (`RN-PAN-012`). | El botón de descarga se renderiza deshabilitado ("Sin Acta") y exhibe tooltip `MSG-PAN-003`. |
| **Archivo faltante o enlace temporal expirado** | Registro indica acta existente pero el objeto no está disponible en almacenamiento cloud o el enlace caducó. | Muestra toast de advertencia `MSG-PAN-008` sin cerrar ni recargar la bandeja principal. |
| **Usuario EECC intenta descargar acta de otra contrata** | Invocación directa sobre Obra Madre de otra Empresa Colaboradora (`RN-GLO-002`). | El sistema bloquea la descarga y despliega el mensaje oficial `MSG-ERR-001`. |
| **Reutilización desde bandejas administrativas** | Invocación del mismo flujo de descarga desde la bandeja de Solicitudes OC (`HU-PAN-015`/`HU-PAN-016`) o Aprobación de Actas (`HU-PAN-018`). | Aplica exactamente las mismas reglas `RN-PAN-012` y `RN-GLO-002`, manteniendo comportamiento homogéneo. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-006 @smoke @happy_path
Scenario: Descarga directa del Acta Oficial de Obra en formato PDF
  Given que el usuario autenticado visualiza la bandeja principal de Consulta Itemplan Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" cuenta con un acta oficial emitida en formato ".pdf"
  When presiona el botón "Descargar Acta" en la fila de "M-EXT-24-12-001"
  Then el sistema muestra la notificación temporal "MSG-PAN-007"
  And descarga directamente el archivo "Acta_M-EXT-24-12-001.pdf" sin abrir modal de previsualización intermedia
  And mantiene al usuario en la bandeja principal con sus filtros intactos

@HU-PAN-006 @happy_path @legacy_archive
Scenario: Descarga transparente de acta histórica en formato comprimido (.zip o .rar)
  Given que la Obra Madre "M-EXT-23-08-014" posee un expediente de acta oficial en formato ".zip"
  When el usuario presiona el botón "Descargar Acta"
  Then el sistema muestra la notificación temporal "MSG-PAN-007"
  And descarga directamente el archivo "Acta_M-EXT-23-08-014.zip" preservando su extensión y contenido original

@HU-PAN-006 @negative @disabled_control
Scenario: Control deshabilitado "Sin Acta" y tooltip MSG-PAN-003 cuando la obra carece de acta
  Given que la Obra Madre "M-EXT-24-11-020" se encuentra en estado "LIQUIDADO" y no registra acta oficial emitida
  When el usuario inspecciona la columna de acciones y posiciona el cursor sobre el indicador de acta
  Then el botón se muestra deshabilitado con el indicador "Sin Acta"
  And exhibe el tooltip explicativo con el mensaje oficial "MSG-PAN-003"

@HU-PAN-006 @negative @cloud_unavailable
Scenario: Notificación controlada MSG-PAN-008 cuando el documento no está disponible en cloud
  Given que la Obra Madre "M-EXT-24-12-001" tiene indicador de acta pero el archivo no se encuentra accesible en almacenamiento cloud
  When el usuario presiona el botón "Descargar Acta"
  Then el sistema despliega una alerta flotante con el mensaje oficial "MSG-PAN-008"
  And conserva la sesión y navegación activa en la bandeja principal

@HU-PAN-006 @negative @security
Scenario: Denegación de descarga de acta a usuario EECC sobre Obra Madre ajena
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta descargar el documento de acta de una Obra Madre asignada a "CONTRATA_B"
  Then el sistema bloquea la descarga y muestra el mensaje oficial "MSG-ERR-001"

@HU-PAN-006 @negative @timeout
Scenario: Manejo amigable ante demora excesiva al solicitar el documento de acta
  Given que el servicio de consulta y almacenamiento cloud supera el tiempo máximo permitido
  When el usuario intenta descargar el acta oficial de "M-EXT-24-12-001"
  Then el sistema muestra la alerta amigable con el mensaje oficial "MSG-PAN-005" y permite reintentar
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Disparador de Descarga de Acta en Bandeja Principal As-Is

![Disparador de Descarga de Acta en Bandeja Principal As-Is](assets/listado_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Vista panorámica de la consola principal de Consulta de Obra Madre (`HU-PAN-001`). En la columna `"ACCIÓN"` de cada fila se ubica la botonera de acciones incluyendo el control de descarga de acta oficial para las obras que disponen de expediente registrado. En la arquitectura To-Be se conserva esta ubicación incorporando el estado deshabilitado explícito (`"Sin Acta"`) y el tooltip contextual `MSG-PAN-003` para obras sin acta emitida.

### Referencia Visual 02: Circuito de Aprobación de Acta que Origina el Documento Oficial

![Circuito de Aprobación de Acta que Origina el Documento Oficial](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Ventana modal de auditoría de firmas de acta (`HU-PAN-004`) correspondiente a la Obra Madre. Exhibe la secuencia multinivel de aprobaciones (Empresa Colaboradora, Jefatura de Obra y Gerencia) cuya culminación da origen al expediente oficial descargable a través de `HU-PAN-006`, asegurando plena coherencia entre la bitácora de firmas y el documento descargado.
* **Brecha / Mockup To-Be:** Pendiente adjuntar enlace a diseño To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación, roles RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-001`:** `HU-PAN-002` (Itemplans Hijas y Evidencias), `HU-PAN-003` (Log de Estados), `HU-PAN-004` (Log de Aprobación de Actas), `HU-PAN-005` (Log Solicitudes OC).
* **Historias Consumidoras del Mecanismo de Descarga:** `HU-PAN-017` (Detalle de Posiciones SAP y vínculo de certificación) y `HU-PAN-018` (Bandeja de Aprobación de Actas de Obra Madre).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 7 / Index 6)
  * Especificación Técnica SDD: [HU-PAN-006-tecnica.md](HU-PAN-006-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Descarga directa sin modal de previsualización intermedia confirmada para formatos `.pdf`, `.zip` y `.rar` con nomenclatura `Acta_{codigo_obra_madre}.{ext}`.
- [x] Reglas `RN-PAN-002`, `RN-PAN-003`, `RN-PAN-005`, `RN-PAN-012`, `RN-GLO-002`, `RN-GLO-005` y catálogo completo de mensajes (`MSG-PAN-007`, `MSG-PAN-003`, `MSG-PAN-008`, `MSG-ERR-001`, `MSG-PAN-005`) verificados contra el SSOT.
- [x] Estado deshabilitado `"Sin Acta"` con tooltip contextual y exclusiones estrictas de solo lectura delimitadas.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando descarga directa `.pdf`/`.zip`/`.rar`, estado deshabilitado `"Sin Acta"` (`MSG-PAN-003`), indisponibilidad cloud (`MSG-PAN-008`) y timeout (`MSG-PAN-005`).
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) y preservación de filtros de `HU-PAN-001` tras la descarga.
- [ ] Validación funcional aprobada por Product Owner y equipo revisor de Integratel.
