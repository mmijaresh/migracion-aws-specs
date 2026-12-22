---
id: "HU-FIJ-299"
title: "Especificación Funcional: Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-039"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-299 — Especificación Funcional: Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `BANDEJA CONSULTA COTIZACION DE RED` (`/bandejaCotizacionRed`)  
> **Flujo Origen:** [`FL-FIJ-RT-BANDEJACOTIZACIONRED`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-299.md](HU-FIJ-299.md) | [HU-FIJ-299-tecnica.md](HU-FIJ-299-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con visibilidad transversal sobre toda la cartera de Planta Fija o Empresa Colaboradora (EECC) con visibilidad acotada a los ItemPlan de su propia contrata,
* **Quiero:** Accionar desde la columna `ACCIONES` de la grilla de consulta (`HU-FIJ-039`): (1) la **descarga en un archivo comprimido `.zip`** de las evidencias y sustentos de cotización subidos por la EECC únicamente en los estados a partir de `COTIZADO` (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`) con validación controlada de disponibilidad documental, y (2) el modal de solo lectura **`Historial de acciones`** disponible en todos los estados (incluido `PDT. COTIZAR`) con sus 4 columnas exactas (`FECHA`, `USUARIO`, `ACCION` / `ACCIÓN`, `COMENTARIO`) ordenadas del movimiento más reciente al más antiguo y control de cierre `X`,
* **Para:** Auditar íntegramente los archivos de sustento cargados por la EECC mediante descarga directa en `.zip` y consultar la línea de tiempo completa de derivaciones, actualizaciones de monto, envíos, devoluciones (rollback), aprobaciones y rechazos de cada ItemPlan sin alterar la operación ni los criterios de búsqueda vigentes.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo, Premisas por Estado y Alcance

Para auditar el ciclo completo de una cotización de red de Planta Fija, los gestores de Integratel (TDP) y las Empresas Colaboradoras (EECC) necesitan inspeccionar desde cada fila de `BANDEJA CONSULTA COTIZACION DE RED` tanto los sustentos documentales cargados por la EECC como el detalle cronológico de cada movimiento ejecutado entre *Registro Cotización Red* y *Validar Cotización Red* (`ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `ENVIO DE COTIZACION`, `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`, `RECHAZO DE COTIZACION`).

En producción y en el modelo objetivo **TO-BE**, el control de evidencias de cada fila empaqueta y descarga en un **archivo comprimido `.zip`** los sustentos cargados por la EECC desde el repositorio documental seguro. *(Aclaración operativa sobre pruebas en ambiente de desarrollo: el error `404` observado durante la validación en desarrollo se produjo únicamente porque dicho ambiente no almacena ni replica los archivos físicos de producción; en TO-BE, además de entregar el paquete `.zip` desde el repositorio documental, toda ausencia excepcional de archivo se intercepta controladamente mostrando `MSG-FIJ-078` sin redirigir a una página de error sin manejo).*

* **Premisas Funcionales de Visibilidad por Situación (`SITUACIÓN`):**
  * **Control de Descarga de Evidencias (`btnVerEvidencia`):** Visible y habilitado únicamente en los estados donde la EECC ya adjuntó sustentos de cotización: **`COTIZADO`**, **`PDT. VALIDAR`**, **`APROBADO`**, **`DEVUELTO`** y **`CANCELAR COTIZACION`**. Permanece **oculto en `PDT. COTIZAR`**.
  * **Control de Historial de Acciones (`btnVerHistorial`):** Visible y habilitado en **todos los estados**, incluido **`PDT. COTIZAR`** (donde ya existen eventos previos como `ACTUALIZACION DE MONTO` y `ENVIO A EECC` — `"Se cambio la cotizacion a EECC."`).
  * **Preservación de Contexto Operativo:** Tras descargar el paquete `.zip` o cerrar el modal `Historial de acciones` mediante `btnCerrarHistorial` (`X`), el usuario retorna inmediatamente a la grilla de `HU-FIJ-039` conservando intactos sus filtros activos, página vigente y estado de la obra.
* **Dentro del Alcance:**
  * Renderizado condicional por estado de los dos controles de solo lectura en la columna `ACCIONES` (`btnVerHistorial` y `btnVerEvidencia`).
  * Empaquetado y descarga directa en `.zip` de las evidencias subidas por la EECC con validación previa de disponibilidad y notificación controlada `MSG-FIJ-078` ante ausencia documental.
  * Despliegue del modal de solo lectura `Historial de acciones` (`mdlHistorialAcciones`) con cierre `X`, tabla interna de 4 columnas exactas (`FECHA`, `USUARIO`, `ACCION` / `ACCIÓN`, `COMENTARIO`) ordenadas descendentemente y lectura multilínea sin truncamiento de comentarios de devolución y rechazo.
  * Control de acceso dual (TDP transversal y EECC aislada a sus propios ItemPlan).
* **Fuera del Alcance:**
  * La carga inicial automática, los 7 filtros superiores, la cascada `PROYECTO` → `SUBPROYECTO`, la corrección TO-BE de `USUARIO COTIZACION` y la exportación de la grilla principal de 15 columnas (cubiertos en `HU-FIJ-039`).
  * La carga, modificación o eliminación de archivos de evidencia (pertenece a *Registro Cotización Red*).
  * La aprobación, devolución o rechazo de cotizaciones (pertenece a *Validar Cotización Red*).

### 2.2 Matriz de Controles de Acciones por Fila y Modal (Estándar Java/.NET)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `btnVerHistorial` | Botón de Fila (Col. `ACCIONES`) | Sí | Primera acción de fila: consulta de bitácora de movimientos (`onClick`). | Visible en **todos los estados** (incluido `PDT. COTIZAR`). Activa `spnCargaAccion` y abre `mdlHistorialAcciones` con la bitácora del ItemPlan. |
| `btnVerEvidencia` | Botón de Fila (Col. `ACCIONES`) | Condicional | Segunda acción de fila: control de descarga de evidencias en `.zip` (`onClick`). | Visible únicamente en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION` (**oculto en `PDT. COTIZAR`**). Empaqueta y descarga en **`.zip`** los archivos subidos por la EECC; ante ausencia excepcional de archivos notifica `MSG-FIJ-078` sin abandonar la grilla ni exponer página `404` sin manejo. |
| `mdlHistorialAcciones` | Ventana Modal Solo Lectura | Sí | Contenedor modal con título literal **`Historial de acciones`**. | Bloquea el fondo mientras se audita la bitácora; al cerrarse preserva filtros, búsqueda rápida y paginación activa de `HU-FIJ-039`. |
| `btnCerrarHistorial` | Botón de Cierre | Sí | Control de cierre **`X`** ubicado en la cabecera del modal (`onClick`). | Cierra `mdlHistorialAcciones` y retorna el foco a la grilla principal sin ejecutar mutaciones. |
| `tblHistorialAcciones` | Grilla Interna (4 Columnas) | Sí | Despliega los eventos históricos del ItemPlan ordenados del más reciente al más antiguo. | Renderiza estrictamente **4 columnas** en orden fijo: `FECHA`, `USUARIO`, `ACCION` *(To-Be: `ACCIÓN`)*, `COMENTARIO`. No admite edición ni borrado. |
| `spnCargaAccion` | Indicador de Carga | No | Retroalimentación activa mientras se recupera el historial o se empaqueta el `.zip`. | Deshabilita momentáneamente el control disparado para prevenir clics duplicados en vuelo. |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa incidentes de sesión, permisos, fallo de historial o ausencia documental. | Despliega los mensajes oficiales `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-076` o `MSG-FIJ-078`. |

### 2.3 Matriz de Columnas del Modal `Historial de acciones` (`tblHistorialAcciones` — 4 Columnas Exactas)

| N° | Cabecera Oficial (As-Is / Normalización To-Be) | Identificador Control | Tipo / Formato | Comportamiento y Ejemplos Reales Corroborados |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`FECHA`** | `lblHistFecha` | Fecha y hora (`dd/mm/aaaa hh:mm:ss`) | Marca temporal exacta del evento (ej. `19/08/2026 10:54:05`, `19/08/2026 10:34:32`, `04/08/2026 22:06:44`). Ordenamiento **descendente** por defecto (evento más reciente en la primera fila superior). |
| **2** | **`USUARIO`** | `lblHistUsuario` | Texto (Solo Lectura) | Nombre completo del actor que ejecutó el movimiento, sea Gestor TDP o usuario EECC (ej. `JEANCARLO RODRIGUEZ OTINIANO`, `GREGORIO RODRIGUEZ ZORRILLA`). |
| **3** | **`ACCION`** *(To-Be: `ACCIÓN`)* | `lblHistAccion` | Catálogo de Eventos (Solo Lectura) | Evento inmutable de auditoría: `ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `ENVIO DE COTIZACION`, `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`, `RECHAZO DE COTIZACION`. |
| **4** | **`COMENTARIO`** | `lblHistComentario` | Texto Descriptivo Multilínea | Detalle o sustento íntegro del movimiento sin truncamiento (ej. `"Aprobado"`, `"Se envio la cotizacion para revision."`, `"Se cambio la cotizacion a EECC."`, `"Actualizacion de monto MO/MAT y duracion."`, así como el motivo registrado en devoluciones y rechazos). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual de Solo Lectura: 9 Perfiles TDP + 1 Perfil EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para la consola `BANDEJA CONSULTA COTIZACION DE RED` (Permiso `432` — *Consulta Cotizacion RED*), los **10 perfiles autorizados** para ejecutar la descarga de evidencias `.zip` y auditar el modal `Historial de acciones` son:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones (Solo Lectura) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue y Apagados | Gestor TDP | `fija:consulta_cotizacion_red:read` | Descarga de evidencias `.zip` y auditoría del historial cronológico sobre toda la cartera de Planta Fija. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Verificación documental `.zip` y seguimiento de transiciones y comentarios de cotización de red. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Supervisión territorial de sustentos cargados por EECC y auditoría de `Historial de acciones`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Soporte operativo, inspección de paquetes `.zip` y revisión de motivos de devolución y rechazo. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Control ejecutivo de tiempos de atención, trazabilidad de eventos y verificación de evidencias. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta documental y auditoría de historial para obras de Planta Externa y HFC. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:consulta_cotizacion_red:read` | Verificación de sustentos `.zip` e historial de movimientos en jurisdicción O&M. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_cotizacion_red:read` | Soporte transversal de flujo, verificación de disponibilidad documental y seguimiento de eventos. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría integral de bitácoras de cotización y validación de evidencias documentales. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_cotizacion_red:read` | Descarga de evidencias `.zip` y consulta de `Historial de acciones` **acotada estrictamente a los ItemPlan asignados a su propia Empresa Colaboradora**, incluyendo lectura de motivos de devolución y rechazo emitidos por TDP. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Carácter Estrictamente de Solo Lectura (`RN-FIJ-017`):** Ninguno de los 10 perfiles autorizados puede cargar, reemplazar o eliminar archivos de evidencia ni insertar, editar o suprimir registros de `Historial de acciones` desde esta bandeja. La carga documental reside exclusivamente en *Registro Cotización Red* y los dictámenes de aprobación, devolución o rechazo en *Validar Cotización Red*.
* **Aislamiento de Cartera entre Contratistas (`RN-FIJ-018`):** Los usuarios con perfil `TERRITORIO_INGENIERIA_CONTRATAS` (EECC) únicamente pueden descargar paquetes `.zip` y consultar la bitácora de ItemPlan pertenecientes a su propia contrata. Todo intento de acceso hacia un ItemPlan asignado a otra EECC es bloqueado de manera inmediata retornando `MSG-GLO-002`.
* **Bloqueo Perimetral de Acceso (`RN-GLO-001`):** Cualquier operador sin sesión vigente recibe `MSG-GLO-001`; cualquier perfil sin los scopes autorizados de consulta recibe `MSG-GLO-002`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Dual de Consulta | Exige sesión autenticada y scope autorizado (`fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte`) tanto para descarga documental `.zip` como para consulta del modal de bitácora. | Seguridad / Bloqueante |
| `RN-GLO-002` | Bitácora Cronológica Inmutable Descendente | `mdlHistorialAcciones` despliega todos los movimientos históricos del ItemPlan en modo solo lectura, ordenados estrictamente del más reciente al más antiguo por `FECHA`. | Auditoría |
| `RN-FIJ-015` | Descarga de Evidencias en `.zip` por Estado y Control de Disponibilidad | `btnVerEvidencia` se oculta en `PDT. COTIZAR` y se habilita desde `COTIZADO` en adelante (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`). Empaqueta y descarga en `.zip` los archivos subidos por la EECC; si excepcionalmente no existen archivos disponibles, notifica `MSG-FIJ-078` sin exponer página `404` sin manejo. | Integridad / Documental |
| `RN-FIJ-016` | Visibilidad de Motivos de Rollback y Rechazo | Todo evento `DEVOLUCION DE COTIZACION` (rollback) o `RECHAZO DE COTIZACION` exhibe en la columna `COMENTARIO` el sustento íntegro registrado por el Gestor TDP. | Auditoría / Negocio |
| `RN-FIJ-017` | Carácter Estrictamente de Solo Lectura | Ni la descarga de evidencias ni el modal de historial admiten edición, carga, reemplazo ni eliminación desde este módulo. | Seguridad |
| `RN-FIJ-018` | Aislamiento ABAC entre Contratas | El servicio valida la pertenencia de empresa del usuario autenticado contra el ItemPlan solicitado; una EECC no puede descargar evidencias ni consultar historiales de expedientes asignados a otra contrata. | Seguridad / ABAC |

### 4.2 Catálogo Oficial de Mensajes (SSOT Desduplicada)

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Sesión expirada al accionar `btnVerHistorial` o `btnVerEvidencia`. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Perfil sin scope autorizado o intento de una EECC de acceder a un ItemPlan de otra contrata. |
| `MSG-FIJ-076` | Error Operativo | `"No se pudo obtener el historial."` | Fallo de comunicación o error inesperado al recuperar la bitácora del modal `Historial de acciones`. |
| `MSG-FIJ-078` | Remediación Documental | `"El archivo de evidencia de cotización no se encuentra disponible en el servidor."` | Ausencia excepcional de archivos físicos de evidencia al accionar `btnVerEvidencia` (evita página `404` sin manejo). |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Selección de Acción por Fila en Columna ACCIONES"]
        A(["🟢 Inicio: Usuario visualiza grilla de HU-FIJ-039"]) --> B{"¿Sesión vigente y scope autorizado?"}
        B -- "No (Caducada)" --> C["Notificar MSG-GLO-001 y redirigir a autenticación"]
        B -- "No (Sin permiso / Otra EECC)" --> D["Bloquear solicitud y notificar MSG-GLO-002"]
        B -- "Sí" --> E{"¿Acción seleccionada en columna ACCIONES?"}
    end

    subgraph S2 ["2. Auditoría en Modal Historial de acciones (Todos los estados)"]
        E -- "btnVerHistorial (Todos los estados, incluido PDT. COTIZAR)" --> F["Activar spnCargaAccion y consultar bitácora del ItemPlan"]
        F --> G{"¿Bitácora recuperada correctamente?"}
        G -- "No" --> H["Notificar MSG-FIJ-076 en tstNotificacionAlerta"]
        G -- "Sí" --> I["Abrir mdlHistorialAcciones con 4 columnas ordenadas descendentemente por FECHA"]
        I --> J["Revisar eventos y comentarios completos de devolución/rechazo"]
        J --> K["Accionar btnCerrarHistorial (X) preservando filtros y paginación"]
    end

    subgraph S3 ["3. Descarga de Evidencias en ZIP (Solo desde COTIZADO en adelante)"]
        E -- "btnVerEvidencia (Oculto en PDT. COTIZAR)" --> L{"¿Situación distinta de PDT. COTIZAR?"}
        L -- "No" --> M["Control oculto en interfaz y operación bloqueada"]
        L -- "Sí" --> N["Activar spnCargaAccion y verificar archivos en repositorio documental"]
        N --> O{"¿Existen archivos físicos disponibles?"}
        O -- "No" --> P["Interceptar ausencia sin página 404 y mostrar MSG-FIJ-078"]
        O -- "Sí" --> Q["Empaquetar y descargar archivo comprimido .zip con sustentos de la EECC"]
    end

    C --> Z(["🔴 Fin: Sesión Requerida"])
    D --> Y(["🔴 Fin: Acceso Denegado"])
    H --> X(["🔴 Fin: Retorno a Grilla Principal"])
    K --> X
    M --> X
    P --> X
    Q --> X
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado de Acciones en Fila (`PDT. COTIZAR` vs. `COTIZADO` en adelante):**
  * En filas con `SITUACIÓN = PDT. COTIZAR`, la columna `ACCIONES` presenta exclusivamente `btnVerHistorial`, manteniendo oculto `btnVerEvidencia`.
  * En filas con `SITUACIÓN` en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` o `CANCELAR COTIZACION`, la columna `ACCIONES` presenta ambos controles (`btnVerHistorial` y `btnVerEvidencia`).
* **Estado Cargando (`spnCargaAccion`):** Al accionar cualquiera de los dos controles, se despliega `spnCargaAccion` y se bloquean envíos duplicados mientras el servicio recupera la bitácora o valida y empaqueta los archivos `.zip`.
* **Estado Modal Abierto (`mdlHistorialAcciones`):** Diálogo modal de solo lectura con cabecera literal `Historial de acciones`, control de cierre `X` (`btnCerrarHistorial`) y tabla responsiva `tblHistorialAcciones` de 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) con ajuste de texto multilínea y desplazamiento vertical cuando existen numerosos movimientos.
* **Estado Descarga `.zip` Completada:** El navegador inicia directamente la descarga del archivo comprimido `.zip` con los sustentos subidos por la EECC sin abrir pestañas rotas ni perder el estado actual de la bandeja.
* **Estado Error Controlado (`tstNotificacionAlerta`):** Ante ausencia excepcional de evidencias (`MSG-FIJ-078`), fallo de comunicación de bitácora (`MSG-FIJ-076`), sesión expirada (`MSG-GLO-001`) o restricción de permisos/contrata (`MSG-GLO-002`), se presenta la alerta correspondiente preservando la grilla operativa.

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría Completa de un ItemPlan Aprobado por Gestor TDP:** Un Gestor TDP localiza un expediente en estado `APROBADO` en la grilla principal, acciona `btnVerHistorial` y visualiza en `mdlHistorialAcciones` los 4 movimientos ordenados del más reciente al más antiguo: `19/08/2026 10:54:05` (`APROBACION DE COTIZACION` — `"Aprobado"`), `19/08/2026 10:34:32` (`ENVIO DE COTIZACION` — `"Se envio la cotizacion para revision."`), `04/08/2026 22:06:44` (`ENVIO A EECC` — `"Se cambio la cotizacion a EECC."`) y `04/08/2026 22:06:44` (`ACTUALIZACION DE MONTO` — `"Actualizacion de monto MO/MAT y duracion."`). Luego cierra el modal con `X` y acciona `btnVerEvidencia` para descargar en `.zip` los sustentos cargados por la EECC.
2. **Revisión de Motivo de Devolución por Empresa Colaboradora (EECC):** Un operador EECC filtra sus expedientes en estado `DEVUELTO`, abre `Historial de acciones` y lee en `COMENTARIO` del evento `DEVOLUCION DE COTIZACION` la observación completa registrada por el Gestor TDP para proceder con la subsanación en *Registro Cotización Red*.
3. **Consulta de Derivación Inicial en `PDT. COTIZAR`:** Un usuario ubica una obra recién derivada en `PDT. COTIZAR`, comprueba que `btnVerEvidencia` no se muestra en la fila y acciona `btnVerHistorial` para verificar la fecha y el Gestor TDP que registró `ACTUALIZACION DE MONTO` y `ENVIO A EECC`.
4. **Incidencia Controlada por Ausencia Documental:** Al accionar `btnVerEvidencia` sobre una cotización cuyos archivos físicos no existen en el repositorio documental, el sistema evita mostrar una página `404` sin manejo y despliega la notificación `MSG-FIJ-078` manteniendo activa la bandeja.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-299 @cotizacion @consulta_cotizacion_red
Característica: Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red
  Como Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizado
  Quiero descargar en archivo .zip las evidencias de cotización desde COTIZADO y auditar el modal Historial de acciones en todos los estados
  Para verificar los sustentos documentales cargados por la EECC y la trazabilidad cronológica completa de cada ItemPlan

  @smoke @happy_path
  Escenario: Apertura exitosa del modal Historial de acciones ordenado descendentemente y descarga en ZIP de evidencias en COTIZADO
    Dado que un usuario EECC o Gestor TDP visualiza un ItemPlan en estado "COTIZADO" en "BANDEJA CONSULTA COTIZACION DE RED"
    Cuando pulsa "btnVerHistorial" en la columna "ACCIONES"
    Entonces se despliega "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X" y las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
    Y muestra el movimiento más reciente en la primera fila superior
    Cuando pulsa "btnVerEvidencia" sobre el mismo registro cuyas evidencias existen en el repositorio documental
    Entonces el sistema empaqueta y descarga un archivo comprimido ".zip" con los archivos de evidencia subidos por la EECC.

  @happy_path @audit
  Escenario: Visualización íntegra de comentarios de devolución o rechazo en Historial de acciones
    Dado que un ItemPlan transitó a estado "DEVUELTO" o "CANCELAR COTIZACION" tras un dictamen del Gestor TDP
    Cuando el Gestor TDP o la EECC propietaria acciona "btnVerHistorial"
    Entonces el modal "mdlHistorialAcciones" muestra en la fila superior el evento "DEVOLUCION DE COTIZACION" o "RECHAZO DE COTIZACION"
    Y la columna "COMENTARIO" exhibe el sustento completo ingresado por el Gestor TDP en modo de solo lectura.

  @negative @validation
  Escenario: Manejo controlado cuando una cotización no posee archivos de evidencia disponibles en el repositorio documental
    Dado que un registro en estado "COTIZADO" tiene referencia documental pero los archivos no existen físicamente en el servidor S3
    Cuando el usuario acciona "btnVerEvidencia"
    Entonces el sistema intercepta la ausencia sin redirigir a una página 404 sin manejo
    Y muestra la notificación controlada "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

  @negative @business_rule
  Escenario: Ausencia de botón de evidencia en PDT. COTIZAR y bloqueo de acceso cruzado entre EECC
    Dado que existe un ItemPlan en estado "PDT. COTIZAR" en la grilla
    Entonces la columna "ACCIONES" muestra únicamente "btnVerHistorial" y oculta "btnVerEvidencia"
    Y si un usuario EECC intenta consultar el historial o evidencia de un ItemPlan perteneciente a otra contrata
    Entonces el backend rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

  @negative @resilience
  Escenario: Notificación controlada ante fallo al recuperar el historial de acciones
    Dado que ocurre un error de comunicación al consultar la bitácora de un ItemPlan
    Cuando el usuario acciona "btnVerHistorial"
    Entonces el sistema muestra la notificación "MSG-FIJ-076": "No se pudo obtener el historial."
    Y mantiene la grilla principal operativa sin perder los filtros vigentes.

  @alternative @cancel
  Escenario: Cierre del modal Historial de acciones preservando la grilla principal
    Dado que el usuario tiene abierto "mdlHistorialAcciones" sobre una búsqueda previamente filtrada
    Cuando acciona el botón de cierre "X" ("btnCerrarHistorial")
    Entonces el modal se cierra sin ejecutar cambios en servidor
    Y la grilla principal conserva exactamente los mismos filtros y página activa.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `Historial de acciones` sobre la Grilla `BANDEJA CONSULTA COTIZACION DE RED`

![Modal Historial de acciones - BANDEJA CONSULTA COTIZACION DE RED](assets/Historial%20de%20acciones.png)

* **Hallazgos Corroborados en la Captura Real:**
  * Título literal **`Historial de acciones`** y control de cierre **`X`** en la parte superior derecha del modal.
  * Estructura exacta de **4 columnas**: `FECHA`, `USUARIO`, `ACCION` *(normalizado en To-Be a `ACCIÓN`)* y `COMENTARIO`.
  * Ordenamiento cronológico estrictamente **descendente** (más reciente en la parte superior):
    1. `19/08/2026 10:54:05` | `JEANCARLO RODRIGUEZ OTINIANO` | `APROBACION DE COTIZACION` | `Aprobado`
    2. `19/08/2026 10:34:32` | `GREGORIO RODRIGUEZ ZORRILLA` | `ENVIO DE COTIZACION` | `Se envio la cotizacion para revision.`
    3. `04/08/2026 22:06:44` | `JEANCARLO RODRIGUEZ OTINIANO` | `ENVIO A EECC` | `Se cambio la cotizacion a EECC.`
    4. `04/08/2026 22:06:44` | `JEANCARLO RODRIGUEZ OTINIANO` | `ACTUALIZACION DE MONTO` | `Actualizacion de monto MO/MAT y duracion.`
  * Coexistencia en la grilla de fondo (estado `APROBADO`) de ambos controles en la columna `ACCIONES` y preservación del pie de grilla `Showing 16 to 30 of 9,545 entries` con paginación activa.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC/ABAC) y `HU-FIJ-039` (Consulta con carga inicial, 7 filtros en cascada, corrección `USUARIO COTIZACION`, grilla de 15 columnas y exportación en `BANDEJA CONSULTA COTIZACION DE RED`).
* **Historias Relacionadas del Ciclo:** `HU-FIJ-040` / `HU-FIJ-300` / `HU-FIJ-302` (*Registro Cotización Red*, donde la EECC carga las evidencias y envía a validación) y `HU-FIJ-042` / `HU-FIJ-304` (*Validar Cotización Red*, donde el Gestor TDP registra aprobación, devolución o rechazo).
* **Flujo Origen:** [cotizacion-consulta_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional

- [x] Acceso dual de solo lectura (9 perfiles TDP + 1 perfil EECC `TERRITORIO_INGENIERIA_CONTRATAS` con aislamiento `RN-FIJ-018`) documentado en Matriz SoD.
- [x] Regla de visibilidad por estado verificada (`btnVerEvidencia` oculto en `PDT. COTIZAR` y habilitado desde `COTIZADO` descargando `.zip`; `btnVerHistorial` visible en todos los estados).
- [x] Modal `Historial de acciones` de 4 columnas exactas y orden descendente corroborado contra la evidencia visual real (`assets/Historial de acciones.png`).
- [x] Frontera funcional respetada estrictamente: vocabulario exclusivamente de negocio e interfaz operativa, sin detalles técnicos de persistencia ni estética visual.
- [x] Cero rutas absolutas; todos los enlaces internos, flujos y evidencias visuales son 100% relativos.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Modo Limpio) de la especificación funcional `HU-FIJ-299` basada en `HU-FIJ-299-input.md`, flujo `FL-FIJ-RT-BANDEJACOTIZACIONRED` y evidencia corroborada `Historial de acciones.png`. |
