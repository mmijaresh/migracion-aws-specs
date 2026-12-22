---
id: "HU-FIJ-304"
title: "Especificación Funcional: Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-VAL-04"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-304 — Especificación Funcional: Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACION`  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-304.md](HU-FIJ-304.md) | [HU-FIJ-304-tecnica.md](HU-FIJ-304-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 17 perfiles TDP del catálogo oficial, excluyendo por completo a las Empresas Colaboradoras),
* **Quiero:** Accionar desde la primera columna (`EVIDENCIA` en TO-BE, sin encabezado en AS-IS) de la grilla `VALIDAR COTIZACION` el control de descarga documental (`btnVerEvidencia`) para **descargar en un archivo comprimido `.zip`** todos los archivos de sustento técnico-económico subidos por la Empresa Colaboradora (EECC), con validación previa controlada de disponibilidad en el repositorio documental,
* **Para:** Auditar íntegramente los archivos remitidos por la EECC y contrastar su concordancia con los importes `MONTO MO` y `MONTO MAT` cotizados antes de emitir un dictamen de aprobación (`HU-FIJ-305`), devolución (`HU-FIJ-306`) o rechazo (`HU-FIJ-307`), manteniendo intactos los filtros, paginación y estado del expediente.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Toda cotización de Red Fija remitida por una Empresa Colaboradora (EECC) desde `REGISTRAR COTIZACION` (`HU-FIJ-300` / `HU-FIJ-302`) ingresa a la bandeja `VALIDAR COTIZACION` (`HU-FIJ-042`) respaldada por uno o más documentos de sustento técnico-económico (memorias de cálculo, planos, croquis, cuadros de metrados o sustentos de partidas). Antes de dictaminar la propuesta económica, el Gestor de Integratel (TDP) debe fiscalizar dichos archivos para verificar que los trabajos y metrados sustentados correspondan fielmente con los importes `MONTO MO`, `MONTO MAT` y `MONTO TOTAL` desplegados en la fila.

* **Comportamiento Funcional en Producción y Modelo Objetivo (TO-BE):**
  * **Columna normalizada `EVIDENCIA` (`RN-VAL-04`):** En la versión actual (AS-IS) la primera columna de la grilla `VALIDAR COTIZACION` carece de título de cabecera y presenta el control de descarga sobre cada fila pendiente. En el modelo objetivo TO-BE dicha columna adopta el encabezado explícito **`EVIDENCIA`** y agrupa la descarga bajo el control `btnVerEvidencia`.
  * **Empaquetado integral en `.zip`:** Al accionar `btnVerEvidencia`, el sistema valida la autorización exclusiva TDP y la disponibilidad física de los archivos en el repositorio documental corporativo (Amazon S3), empaqueta todos los sustentos remitidos por la EECC en un único archivo comprimido `.zip` y dispara su descarga directa al equipo del operador.
  * **Manejo controlado de ausencia documental:** En entornos de prueba sin archivos replicados podía producirse una respuesta `404` sin manejo que interrumpía la navegación del usuario. En el modelo objetivo TO-BE el sistema controla cualquier ausencia excepcional de archivos mostrando una notificación emergente con `MSG-FIJ-078` sin abandonar la pantalla ni romper la sesión.
  * **Operación no destructiva:** La descarga del paquete `.zip` no modifica el estado del `ItemPlan`, no altera `USUARIO ENVIO` ni `FECHA ENVIO`, y conserva intactos los criterios de filtrado, la página actual y el registro visualizado en la grilla para que el gestor continúe inmediatamente hacia `ACCIONES`.
* **Dentro del Alcance:**
  * Control de acceso exclusivo para los 17 perfiles TDP autorizados (bloqueo estricto para cualquier perfil EECC).
  * Control por fila `btnVerEvidencia` en la Columna 1 (`EVIDENCIA`) de `tblValidarCotizacionRed`, indicador de carga `spnDescargaEvidencia` y notificación `tstNotificacionAlerta`.
  * Validación previa de disponibilidad documental en repositorio seguro y descarga directa del paquete comprimido `.zip`.
  * Manejo controlado de errores de sesión expirada (`MSG-FIJ-841`), acceso denegado (`MSG-FIJ-842`) y evidencia no disponible (`MSG-FIJ-078`).
  * Preservación de filtros, buscador interno, paginación y estado pendiente del expediente tras completar o cancelar la descarga local.
* **Fuera del Alcance:**
  * La consulta general, cascada de 4 filtros y exportación de la grilla de 14 columnas de `VALIDAR COTIZACION` (`HU-FIJ-042`).
  * La ejecución de los 3 dictámenes resolutivos de la columna `ACCIONES`: Aprobación con validación CAPEX/OPEX y solicitud de OC (`HU-FIJ-305`), Devolución como rollback (`HU-FIJ-306`) y Rechazo (`HU-FIJ-307`).
  * La carga, reemplazo o eliminación de archivos de evidencia (exclusivo del módulo `REGISTRAR COTIZACION` — `HU-FIJ-300`).

### 2.2 Matriz de Controles UI y Comportamiento de Pantalla

> **Estándar de Nomenclatura UI:** Los controles utilizan la convención corporativa de prefijos funcionales (`btn`, `spn`, `tst`, `tbl`).

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `btnVerEvidencia` | Botón de Fila (Columna 1 — `EVIDENCIA`) | Sí | Acción de descarga documental por expediente en `tblValidarCotizacionRed` (`onClick`). | Valida sesión activa y autorización exclusiva TDP, consulta disponibilidad de sustentos en el repositorio documental, activa `spnDescargaEvidencia` e inicia la descarga directa del archivo comprimido `.zip` sin alterar el estado del expediente. |
| `spnDescargaEvidencia` | Indicador de Carga por Fila | No | Señaliza descarga y empaquetado en progreso sobre la fila accionada. | Se muestra al pulsar `btnVerEvidencia` y bloquea clics duplicados en esa misma fila hasta completar la descarga o recibir una alerta controlada. |
| `tstNotificacionAlerta` | Notificación Emergente (Toast) | No | Informa falta de disponibilidad documental o incidencias de acceso/sesión. | Despliega los mensajes oficiales `MSG-FIJ-841`, `MSG-FIJ-842` o `MSG-FIJ-078` sin redirigir a pantallas de error ni limpiar la grilla. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 17 Perfiles SSOT, 0 Perfiles EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `VALIDAR COTIZACION`, la descarga de evidencias remitidas por las EECC está reservada **exclusivamente a 17 perfiles internos de Integratel (TDP)** (15 perfiles operativos de gestión, 1 perfil de soporte TI y 1 perfil de auditoría SoD):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones en Descarga de Evidencias |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga paquete `.zip` de evidencias para auditar metrados y montos antes de dictaminar. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga y revisa sustentos técnico-económicos en obras de despliegue de redes. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga y fiscaliza expedientes documentales de cotizaciones de red remitidas por EECC. |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga sustentos en `.zip` de cotizaciones de infraestructura vertical. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga evidencias territoriales para contrastar partidas frente a `MONTO MO` y `MONTO MAT`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga evidencias de respaldo para soporte operativo de la bandeja de validación. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga paquetes `.zip` para supervisión técnica y revisión de jefatura. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga y audita evidencias documentales de cotizaciones de Planta Externa. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga sustentos económicos para contraste con partidas cotizadas antes de aprobación. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga evidencias de cotizaciones de operaciones PEX / HFC. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga evidencias de expedientes O&M en jurisdicción Centro Lima. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga evidencias de expedientes O&M en jurisdicción Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga sustentos en `.zip` para supervisión y aprobación en O&M. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga sustentos de cotizaciones de proyectos de planificación, accesos y transporte. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_red:write` | Descarga evidencias para soporte transversal y verificación de expedientes pendientes. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Descarga evidencias con fines de soporte técnico integral y diagnóstico documental. |
| `161` | **`SEGOPE_SOD_ANALISTA`** | Soporte Operativo, RPA y SoD | Auditor SoD (TDP) | `fija:sod_validar_cotizacion:audit` | **Solo auditoría documental:** habilitado para descargar el `.zip` de evidencias y auditar cumplimiento SoD, **sin facultad para ejecutar dictámenes** en `ACCIONES`. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusión Mandatoria de Empresas Colaboradoras (`RN-GLO-001`):** Ningún usuario de Empresa Colaboradora (EECC) puede acceder a la descarga documental desde `VALIDAR COTIZACION`. La EECC carga y verifica sus propios sustentos exclusivamente dentro de `REGISTRAR COTIZACION` (`HU-FIJ-300`). Todo intento directo de consumo por una cuenta EECC es bloqueado inmediatamente con `MSG-FIJ-842`.
* **Separación entre Carga Documental y Auditoría Documental:** Quien sube los documentos (EECC) no opera sobre la bandeja de validación; el Gestor TDP únicamente descarga en modo solo lectura para auditar los archivos, sin poder modificarlos ni reemplazarlos.
* **Habilitación de Auditoría SoD sin Mutación:** El perfil `SEGOPE_SOD_ANALISTA` puede descargar las evidencias `.zip` para verificar la suficiencia documental de los expedientes en revisión, manteniéndose impedido de aprobar, devolver o rechazar cotizaciones.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica y Comportamiento | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Acceso Documental Exclusivo TDP | Solo usuarios con sesión activa, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope autorizado (`fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit`) pueden descargar evidencias desde `VALIDAR COTIZACION`. Cualquier solicitud EECC o no autorizada es bloqueada con `MSG-FIJ-842`. | Seguridad / Bloqueante |
| `RN-VAL-04` | Descarga en `.zip` desde Columna `EVIDENCIA` y Control de Disponibilidad | Expone el control documental `btnVerEvidencia` bajo la columna `EVIDENCIA` (TO-BE), verifica la disponibilidad previa de los archivos subidos por la EECC en el repositorio documental, empaqueta y descarga todos los sustentos en un único archivo comprimido `.zip` sin mutar el estado del expediente ni los filtros de la grilla, y despliega `MSG-FIJ-078` ante ausencia excepcional (evitando páginas `404` sin manejo). | Integridad / Negocio |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha expirado, ingrese nuevamente!!"` | Expiración de sesión al accionar `btnVerEvidencia`. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."` | Intento de descarga por un usuario EECC o un perfil TDP sin autorización asignada. |
| `MSG-FIJ-078` | Alerta | `"El archivo de evidencia de cotización no se encuentra disponible en el servidor."` | Ausencia excepcional de archivos físicos de evidencia para el `ItemPlan` seleccionado en el repositorio documental. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Selección de Expediente y Validación de Acceso TDP"]
        A(["🟢 Inicio: Gestor TDP visualiza grilla VALIDAR COTIZACION"]) --> B["Localizar ItemPlan pendiente y pulsar btnVerEvidencia en columna EVIDENCIA"]
        B --> C{"¿Sesión activa?"}
        C -- "No" --> C1["🔴 Mostrar MSG-FIJ-841 y redirigir a inicio de sesión"]
        C -- "Sí" --> D{"¿Usuario es TDP con scope autorizado?"}
        D -- "No (Incluye EECC)" --> D1["🔴 Bloqueo de Acceso: MSG-FIJ-842 en tstNotificacionAlerta"]
    end

    subgraph S2 ["2. Verificación Documental y Empaquetado ZIP"]
        D -- "Sí" --> E["Activar spnDescargaEvidencia en la fila y deshabilitar clics duplicados"]
        E --> F{"¿Existen archivos de evidencia disponibles en repositorio documental?"}
        F -- "No" --> F1["Ocultar spinner y mostrar MSG-FIJ-078 en tstNotificacionAlerta sin romper navegación"]
        F -- "Sí" --> G["Empaquetar archivos remitidos por la EECC en paquete comprimido .zip"]
        G --> H["Iniciar descarga directa del archivo .zip en el navegador y ocultar spinner"]
    end

    subgraph S3 ["3. Auditoría y Continuidad Operativa"]
        H --> I["Conservar intactos filtros activos, paginación y estado pendiente del ItemPlan"]
        I --> J["Gestor TDP audita sustentos frente a MONTO MO y MONTO MAT"]
        J --> K(["🔴 Fin: Expediente auditado listo para dictamen en ACCIONES"])
        F1 --> I
    end
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Reposo en Grilla:** Cada fila pendiente de `tblValidarCotizacionRed` exhibe en la Columna 1 (con encabezado explícito **`EVIDENCIA`** en TO-BE) el control interactivo `btnVerEvidencia` acompañado de un texto de ayuda descriptivo (tooltip) indicando la descarga del paquete `.zip` de evidencias de cotización.
* **Estado Descargando:** Al accionar `btnVerEvidencia`, la celda correspondiente muestra `spnDescargaEvidencia` y bloquea temporalmente nuevos clics sobre esa misma fila hasta que el navegador reciba el flujo del archivo `.zip` o se reporte un aviso controlado, permitiendo al usuario mantener visibilidad del resto de la grilla.
* **Estado Descarga Exitosa:** El navegador descarga directamente el archivo comprimido `evidencias_<ItemPlan>.zip` sin abrir pestañas vacías ni recargar la vista; los 4 filtros superiores, el texto en `"Buscar registros..."`, la página actual y las 14 columnas permanecen intactos.
* **Estado Evidencia No Disponible (Excepcional):** Si el expediente carece de binarios físicos disponibles en el repositorio documental, `spnDescargaEvidencia` se detiene y `tstNotificacionAlerta` presenta el aviso controlado `MSG-FIJ-078`, evitando la navegación a una página `404` sin manejo.
* **Estado Sesión Expirada / Acceso Denegado:** Se detiene el indicador de carga y se presenta `MSG-FIJ-841` (con redirección a inicio de sesión) o `MSG-FIJ-842` (acceso exclusivo TDP).

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría Documental Previa a Aprobación:** Un Gestor TDP filtra `PLAN MONETIZACION 2025` en `VALIDAR COTIZACION`, ubica el `ItemPlan` `25-1112420249` (`MONTO MO = 1,006.87`, `MONTO MAT = 56.40`, `MONTO TOTAL = 1,063.27`, enviado por `cgutierrez3` el `06/01/2026`), pulsa `btnVerEvidencia` en la columna `EVIDENCIA`, descarga el archivo `.zip`, verifica en su equipo la memoria de cálculo y planos remitidos por `DOMINION` y, confirmada la concordancia económica, procede inmediatamente a la columna `ACCIONES` sin haber perdido sus filtros ni su posición en la página.
2. **Detección Controlada de Evidencia Ausente:** Ante un expediente de prueba o un caso excepcional sin archivo físico disponible en el repositorio documental, el Gestor TDP pulsa `btnVerEvidencia`; en lugar de navegar a una página `404` sin manejo, permanece en la grilla y visualiza la notificación `MSG-FIJ-078` para coordinar la regularización o devolución a la EECC.
3. **Bloqueo Perimetral a Contratista (EECC):** Un usuario perteneciente a una Empresa Colaboradora intenta invocar directamente el servicio de descarga de evidencias de validación; el sistema valida su identidad y bloquea el acceso devolviendo `MSG-FIJ-842`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-304 @cotizacion @validar_cotizacion_red
Característica: Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red
  Como Gestor de Integratel (TDP) autorizado en VALIDAR COTIZACION
  Quiero descargar en formato comprimido ZIP los archivos de sustento subidos por la EECC desde la columna EVIDENCIA
  Para auditar íntegramente el expediente y contrastar su concordancia con MONTO MO y MONTO MAT antes de dictaminar

  @smoke @happy_path
  Escenario: Descarga exitosa en archivo ZIP de evidencias desde la columna EVIDENCIA
    Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION" cuyas evidencias existen en S3
    Cuando pulsa "btnVerEvidencia" en la columna "EVIDENCIA"
    Entonces el sistema valida la disponibilidad y descarga un archivo comprimido ".zip" con los archivos subidos por la EECC sin alterar los filtros activos ni el estado del ItemPlan.

  @negative @validation
  Escenario: Notificación controlada cuando no existen archivos de evidencia disponibles en el repositorio
    Dado que un expediente carece de archivos físicos disponibles en el repositorio documental S3
    Cuando el Gestor TDP acciona "btnVerEvidencia"
    Entonces el sistema evita una página 404 sin manejo y despliega "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

  @negative @business_rule
  Escenario: Bloqueo de descarga documental para perfil EECC
    Dado que un usuario con "custom:tipo_actor" igual a "EECC" intenta consumir el endpoint de evidencias de validación
    Cuando el servidor evalúa el token OAuth2
    Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842".

  @negative @security
  Escenario: Bloqueo de descarga ante sesión expirada del Gestor TDP
    Dado que la sesión de un Gestor TDP en "VALIDAR COTIZACION" ha expirado
    Cuando acciona "btnVerEvidencia" en la columna "EVIDENCIA"
    Entonces el sistema detiene el indicador de carga, despliega "MSG-FIJ-841": "Su sesión ha expirado, ingrese nuevamente!!" y redirige al inicio de sesión.

  @alternative @cancel
  Escenario: Preservación de filtros y paginación tras descargar o cancelar la descarga local del paquete ZIP
    Dado que el Gestor TDP aplicó filtros en "VALIDAR COTIZACION" y accionó "btnVerEvidencia"
    Cuando completa o cancela el guardado local del archivo ".zip" en el navegador
    Entonces la grilla conserva intactos los filtros, página y expediente seleccionado en estado pendiente.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Primera Columna de Evidencias en `VALIDAR COTIZACION`
![Primera Columna de Evidencias en VALIDAR COTIZACION](assets/Evidencia%20primera%20columna.png)

* **Hallazgos Corroborados en la Captura:**
  * Pantalla `VALIDAR COTIZACION` mostrando los 4 filtros superiores (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`), botón `Buscar`, buscador rápido `"Buscar registros..."`, paginador `15 Registros` y controles utilitarios de impresión, pantalla completa y exportación.
  * Presencia del control de descarga documental (`btnVerEvidencia`) en la primera columna (sin encabezado en AS-IS; renombrada explícitamente como **`EVIDENCIA`** en TO-BE) sobre la totalidad de filas pendientes (ej. `25-1112420249`, `25-1365196657`, `25-1384212582`, `25-1637036300`, `25-2217611772`, `25-6244826629`), junto a los montos `MONTO MO`, `MONTO MAT`, `MONTO TOTAL` y la columna de `ACCIONES` al extremo derecho.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:**
  * `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC / ABAC).
  * `HU-FIJ-042` (Consulta exclusiva TDP, 4 filtros en cascada y grilla de 14 columnas en `VALIDAR COTIZACION`).
* **Historias Relacionadas (Upstream y Downstream):**
  * Upstream: `HU-FIJ-300` (Registro de cotización y carga de evidencias en `REGISTRAR COTIZACION`) y `HU-FIJ-302` (Envío formal a `VALIDAR COTIZACION`).
  * Downstream: `HU-FIJ-305` (Aprobación con validación CAPEX/OPEX y solicitud de OC por `MONTO MO`), `HU-FIJ-306` (Devolución a EECC) y `HU-FIJ-307` (Rechazo de cotización).
* **Flujos de Proceso:** [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md) y [subflujo_02_auditoria_descarga_expediente_evidencias.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Exclusividad TDP documentada con los 17 perfiles oficiales SSOT y 0 perfiles EECC (`RN-GLO-001`).
- [x] Comportamiento de descarga `.zip` en producción/TO-BE y manejo controlado `MSG-FIJ-078` ante ausencia de archivos (`RN-VAL-04`).
- [x] Matriz de controles UI alineada a nomenclatura corporativa (`btnVerEvidencia`, `spnDescargaEvidencia`, `tstNotificacionAlerta`).
- [x] Cero referencias a entidades físicas de persistencia, implementación de base de datos, código legacy ni detalles estéticos de interfaz.
- [x] Cero rutas absolutas; evidencia visual vinculada de forma 100% relativa (`assets/Evidencia%20primera%20columna.png`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-304` basada en `HU-FIJ-304-input.md`, flujo `FL-FIJ-RT-VALCOTI` y evidencia corroborada (`Evidencia primera columna.png`). |
