---
id: HU-PAN-003
title: "Especificación Funcional: Trazabilidad Histórica de Transición de Estados de Obra Madre"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-003 -- Especificación Funcional: Trazabilidad Histórica de Transición de Estados de Obra Madre

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-003`
* **Título:** Trazabilidad Histórica de Transición de Estados de Obra Madre
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre
* **Prioridad:** Media
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre)
* **Flujo Oficial Asociado:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-003-input.md`, incorporando orden cronológico ascendente, paginación ligera de 10 registros por página, estandarización con guion (`-`) para motivos sin causal formal y alineación del mensaje vacío oficial `MSG-PAN-026`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea (Supervisor Técnico / Administrador):** Para inspeccionar la línea de tiempo inmutable y cronología completa de cambios de estado de cualquier obra madre a nivel nacional, auditando qué usuario autorizó cada transición, en qué fecha y hora exacta, y revisando los motivos o comentarios consignados.
  * **Gestor de Empresa Colaboradora (EECC):** Para auditar el historial de estados de las obras madre asignadas a su contrata, verificando las fechas de paso a liquidado, terminado, en certificación o certificado y las observaciones de la supervisión técnica.
  * **Auditor de Procesos / Auditoría Externa:** Para verificar la conformidad del ciclo de vida de la obra madre, confirmar la secuencia estricta de transiciones sin saltos no autorizados y analizar motivos de cancelación u observaciones críticas con fines de cumplimiento, sin facultades de alteración operativa.
* **Quiero:** Desplegar desde la bandeja principal de obras madre una vista modal interactiva e inmutable que exhiba la relación cronológica completa de transiciones de estado en **orden cronológico ascendente** (desde `REGISTRADO` hasta el estado más reciente), mostrando estado alcanzado, fecha y hora exacta, usuario responsable, motivo (estandarizado con guion `-` cuando no aplique causal formal) y comentarios detallados, con paginación ligera de **10 registros por página** y cierre rápido hacia la bandeja de origen.
* **Para:** Garantizar la trazabilidad forense, gobernanza y transparencia total del ciclo de vida de despliegue de telecomunicaciones en la nueva plataforma cloud, aportando evidencia inmutable del responsable y momento exacto de cada transición bajo una arquitectura estrictamente de solo lectura.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea (Supervisor / Admin)** | Nacional (todas las Obras Madre) | Abrir modal "LOG DE ESTADOS", navegar páginas (10/pág.) y auditar transiciones. | Solo lectura; sin alterar estados ni editar/eliminar historial. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre Obras Madre de su contrata (`RN-GLO-002`) | Consultar el historial de estados de sus obras asignadas. | Acceso bloqueado sobre obras de otras contratas (`MSG-ERR-001`). |
| **Auditor de Procesos / Auditoría Externa** | Nacional (todas las contratas) | Auditoría forense completa de secuencia, usuarios, motivos y comentarios. | Solo lectura estricta; cero facultades de alteración operativa. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Cada Obra Madre de PangeaCo atraviesa un ciclo de vida estructurado (`REGISTRADO` $\rightarrow$ `LIQUIDADO` $\rightarrow$ `TERMINADO` $\rightarrow$ `EN CERTIFICACIÓN` $\rightarrow$ `CERTIFICADO`, o `CANCELADO` en escenarios de anulación administrativa). Para fines de control de gestión, auditoría interna y resolución de controversias contractuales, se requiere una bitácora histórica e inalterable accesible desde la bandeja principal (`HU-PAN-001`) mediante el botón **"Ver log item madre"** (icono de lupa).

La consulta está habilitada para cualquier obra madre histórica independientemente de su estado actual. Como mejora respecto al sistema anterior, el nuevo modal ordena los eventos en **secuencia cronológica ascendente** (facilitando la lectura natural del ciclo de vida desde su origen), incorpora **paginación ligera a 10 registros por página** y estandariza con un guion (`-`) las celdas de motivo donde no exista una causal formal.

### 2.2 Matriz de Controles y Columnas del Modal "LOG DE ESTADOS"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Botón "Ver log item madre"** | Botón de acción (icono de lupa) | No aplica | Disparador ubicado en la columna de acciones de `HU-PAN-001`. Solicita los registros históricos y abre el modal. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija **"LOG DE ESTADOS"**. |
| **Cabecera: Subtítulo Código Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo `"ItemPlan: "` seguido del código de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-10-002`). |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción | No | Cierra la ventana modal y devuelve el foco a la bandeja principal (`HU-PAN-001`). |
| **Grilla: ESTADO** | Etiqueta informativa | Solo lectura | Denominación del estado operativo alcanzado en cada transición (ej. `REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`, `CANCELADO`). |
| **Grilla: FECHA** | Fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Marca temporal exacta del evento histórico (ej. `2025-03-31 14:53:11`, `2025-04-01 16:53:55`). |
| **Grilla: USUARIO** | Texto en mayúsculas | Solo lectura | Nombre y apellidos completos del usuario responsable del cambio (ej. `JORGE VASQUEZ`, `ALONSO CORNELIO FUENTES`, `FERNANDO LOZADA`, `PERCY JOSIAS RAMOS`). |
| **Grilla: MOTIVO** | Texto descriptivo | Solo lectura | Causal específica del cambio cuando aplica (ej. motivos de cancelación o devolución). Se estandariza exhibiendo un **guion (`-`)** cuando no aplique causal formal. |
| **Grilla: COMENTARIO** | Texto descriptivo / Observaciones | Solo lectura | Observación libre consignada durante la transición (ej. `"CANCELADO A SOLICITUD DE OWEN POR Jenny Guerrero Ynga"`). Si no existe comentario, se muestra celda vacía o guion (`-`). |
| **Ordenamiento Cronológico** | Regla de presentación | Solo lectura | **Ascendente por defecto** (desde el estado inicial `REGISTRADO` hasta el estado más reciente). |
| **Paginación Interna del Modal** | Controles de paginación | No | Paginación ligera configurada a **10 registros por página** con selector de página y controles de avance/retroceso. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra el modal y retorna a la bandeja principal de obras madre. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Formularios o controles para forzar cambios manuales de estado de la Obra Madre.
* Edición, modificación o eliminación de registros históricos de transiciones pasadas (bitácora 100% inmutable).
* Controles para registrar comentarios, observaciones o notas extemporáneas sobre transiciones ya ejecutadas.
* Flujos transaccionales de cancelación o reactivación de Obras Madre desde este modal.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad | La bitácora audita exclusivamente el ciclo de vida macro de la Obra Madre (`M-EXT-YY-MM-XXX`) y no mezcla transiciones de obras hijas ni de otros dominios. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La consulta, paginación y cierre del modal de log de estados son 100% de solo lectura e idempotentes, sin alterar ningún dato histórico. |
| **`RN-GLO-001`** | Secuencia Obligatoria de Estados del Itemplan | Trazabilidad / Auditoría | Las transiciones expuestas en orden cronológico ascendente reflejan el ciclo de vida oficial (`REGISTRADO` $\rightarrow$ `LIQUIDADO` $\rightarrow$ `TERMINADO` $\rightarrow$ `EN CERTIFICACIÓN` $\rightarrow$ `CERTIFICADO` o `CANCELADO`), permitiendo auditar el cumplimiento o quiebre de la secuencia. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios `EECC` solo pueden abrir el historial de Obras Madre asignadas a su contrata. Los perfiles corporativos y de auditoría tienen acceso nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-026`** | Informativo (Estado Vacío) | *"La Obra Madre seleccionada no registra transiciones de estado en la bitácora histórica."* | Cuando por inconsistencia histórica la Obra Madre no registra eventos en el log de estados. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta supera el umbral preventivo de espera configurado. |
| **`MSG-PAN-001`** | Informativo (Referencia Bandeja) | *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."* | Contexto heredado de búsqueda en la bandeja principal (`HU-PAN-001`). |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."* | Al detectar sesión caducada o intento de acceso de una EECC sobre una obra ajena. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Validación de Seguridad"]
        start_node(["🟢 Inicio: Clic en Ver log item madre desde HU-PAN-001"])
        check_auth{"¿Sesión activa y Obra Madre<br>autorizada (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear apertura"]
    end

    subgraph S2 ["2. Consulta Cronológica e Inmutable"]
        fetch_log["Consultar bitácora de estados ordenada cronológicamente ascendente (10/pág.)"]
        check_timeout{"¿Respuesta dentro<br>del tiempo límite?"}
        err_timeout["Notificar MSG-PAN-005 y permitir reintento"]
        check_rows{"¿Existen eventos<br>registrados?"}
        show_empty["Desplegar modal con mensaje oficial MSG-PAN-026"]
    end

    subgraph S3 ["3. Visualización Forense y Cierre"]
        normalize_fields["Estandarizar celdas de MOTIVO sin causal formal con guion '-'"]
        render_modal["Desplegar modal LOG DE ESTADOS (5 columnas + paginación 10/pág.)"]
        opt_page{"¿Usuario navega entre<br>páginas del historial?"}
        load_next["Cargar página solicitada manteniendo orden ascendente"]
        close_modal["Pulsar botón Cerrar o icono X"]
        end_node(["🔴 Fin: Retorno a la bandeja principal HU-PAN-001"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> fetch_log --> check_timeout
    check_timeout -- "No" --> err_timeout --> end_node
    check_timeout -- "Sí" --> check_rows
    check_rows -- "No" --> show_empty --> close_modal
    check_rows -- "Sí" --> normalize_fields --> render_modal --> opt_page
    opt_page -- "Sí" --> load_next --> render_modal
    opt_page -- "No" --> close_modal --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Secuencia Esperada en la Bitácora Cronológica (Orden Ascendente)

| Orden | Estado Observable | Motivo Típico | Comentario de Ejemplo |
| :---: | :--- | :--- | :--- |
| 1 | `REGISTRADO` | `-` | Alta inicial de la Obra Madre. |
| 2 | `LIQUIDADO` | `-` | Liquidación física de obras hijas asociadas. |
| 3 | `TERMINADO` | `-` | Validación técnica de la liquidación. |
| 4 | `EN CERTIFICACIÓN` | `-` | Inicio de circuito de firmas del Acta. |
| 5 | `CERTIFICADO` *(o `CANCELADO`)* | `-` *(o causal formal de cancelación)* | `"CANCELADO A SOLICITUD DE OWEN POR Jenny Guerrero Ynga"` *(cuando aplica)*. |

### 5.2 Estados de Interfaz Esperados
1. **Estado con Historial:** Tabla limpia con 5 columnas (`ESTADO`, `FECHA`, `USUARIO`, `MOTIVO`, `COMENTARIO`), orden ascendente desde `REGISTRADO`, guion (`-`) en motivos sin causal formal y controles de paginación a 10 registros por página.
2. **Estado Vacío:** Si la obra madre carece de filas en la bitácora, muestra el mensaje informativo `MSG-PAN-026` junto con el botón `Cerrar`.
3. **Retorno Limpio:** Al cerrar el modal (`X` o `Cerrar`), la bandeja principal (`HU-PAN-001`) preserva exactamente los filtros y la página en que se encontraba el usuario.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Obra en estado `CERTIFICADO`** | Obra completó las 5 transiciones regulares. | Se muestran las 5 filas en orden ascendente desde `REGISTRADO` hasta `CERTIFICADO`; la columna `MOTIVO` exhibe `-` en transiciones regulares sin causal formal. |
| **Obra en estado `CANCELADO`** | Obra fue cancelada con causal y observación. | El último registro cronológico muestra `CANCELADO`, el motivo formal de cancelación y el comentario ingresado por el responsable. |
| **Bitácora con más de 10 eventos** | Obra con devoluciones múltiples (ej. 14 transiciones). | Se activa la paginación ligera de 10 registros por página conservando el orden cronológico ascendente entre páginas. |
| **Bitácora vacía por inconsistencia legacy** | Obra existe en bandeja pero sin registros de log. | El modal abre sin error de pantalla y exhibe el estado vacío oficial `MSG-PAN-026`. |
| **Usuario EECC consulta obra de otra contrata** | Petición manipulada o fuera de ámbito. | El sistema bloquea la apertura mostrando `MSG-ERR-001`. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-003 @smoke @happy_path
Scenario: Visualización del Log de Estados en orden cronológico ascendente con motivo estandarizado
  Given que el usuario ha accedido a la bandeja de Consulta Itemplan Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" registra transiciones desde "REGISTRADO" hasta "CERTIFICADO"
  When presiona el botón "Ver log item madre" de la fila correspondiente
  Then el sistema abre el modal "LOG DE ESTADOS" con el subtítulo "ItemPlan: M-EXT-24-12-001"
  And presenta las columnas "ESTADO", "FECHA", "USUARIO", "MOTIVO" y "COMENTARIO" en modo solo lectura
  And ordena las filas cronológicamente de forma ascendente desde "REGISTRADO" hasta el estado más reciente
  And muestra un guion "-" en la columna "MOTIVO" para las transiciones regulares sin causal formal

@HU-PAN-003 @happy_path @cancelled
Scenario: Auditoría de Obra Madre cancelada con motivo y comentario detallado
  Given que la Obra Madre "M-EXT-24-10-002" registra una transición a estado "CANCELADO" con comentario registrado
  When el usuario abre el modal "LOG DE ESTADOS" de dicha obra
  Then visualiza el registro de cancelación con el estado "CANCELADO", su fecha y hora exacta, el usuario en mayúsculas, el motivo y el comentario completo

@HU-PAN-003 @happy_path @pagination
Scenario: Paginación ligera de 10 registros por página en historiales extensos
  Given que la Obra Madre "M-EXT-24-08-015" cuenta con 14 transiciones históricas
  When el usuario abre el modal "LOG DE ESTADOS"
  Then visualiza los primeros 10 registros en la página 1 y los 4 restantes en la página 2 en orden cronológico ascendente
  And al pulsar "Cerrar" retorna a la bandeja principal sin perder los filtros aplicados

@HU-PAN-003 @negative @empty
Scenario: Visualización de estado vacío cuando no existen transiciones registradas
  Given que la Obra Madre "M-EXT-24-01-000" no posee eventos en la bitácora histórica
  When el usuario presiona "Ver log item madre"
  Then el modal despliega el mensaje informativo oficial "MSG-PAN-026"

@HU-PAN-003 @negative @security
Scenario: Denegación de acceso a usuario EECC sobre bitácora de Obra Madre de otra contrata
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta consultar el log de estados de una Obra Madre asignada a "CONTRATA_B"
  Then el sistema bloquea la consulta y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Modal As-Is de Log de Estados de Obra Madre

![Modal As-Is de Log de Estados de Obra Madre](assets/modal_log_estados_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [modal_log_estados_gestion_obra_madre_pangeaco.png](assets/modal_log_estados_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Modal legacy "LOG DE ESTADOS" mostrando la cabecera con el código de Obra Madre, el botón `X`, la tabla de 5 columnas (`ESTADO`, `FECHA`, `USUARIO`, `MOTIVO`, `COMENTARIO`) y el botón `Cerrar`. En el nuevo sistema se incorpora orden cronológico ascendente por defecto, paginación ligera de 10 registros por página y estandarización con guion (`-`) cuando no exista motivo formal.

### Referencia Visual 02: Disparador en Bandeja Principal (Sistema Actual As-Is)

![Disparador de Log de Estados en Bandeja Principal](assets/listado_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Exhibe el botón con icono de lupa ("Ver log item madre") en la columna `ACCIÓN` de cada fila.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockup Figma To-Be alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre).
* **Dependencia Compartida:** Dominio `usuarios` (RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-001`:** `HU-PAN-002` (Itemplans Hijas), `HU-PAN-004` (Firmas de Acta), `HU-PAN-005` (Log Solicitudes OC), `HU-PAN-006` (Descarga de Acta Oficial).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 3)
  * Especificación Técnica SDD: [HU-PAN-003-tecnica.md](HU-PAN-003-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Orden cronológico ascendente, paginación ligera (10 registros/página) y estandarización de guion (`-`) en `MOTIVO` validados por el analista funcional.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-026`, `MSG-PAN-005`, `MSG-ERR-001` verificados contra SSOT.
- [x] Exclusiones de solo lectura e inmutabilidad forense claramente delimitadas.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando orden ascendente, motivo con guion `-`, paginación 10/pág. y estado vacío `MSG-PAN-026`.
- [ ] Confirmada segregación multitenant EECC y ausencia total de acciones de edición o cambio de estado.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
