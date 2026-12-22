---
id: "HU-FIJ-303"
title: "Especificación Funcional: Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-303 — Especificación Funcional: Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `REGISTRAR COTIZACION` (`/reCoti`)  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) | **Subflujo:** [`FL-FIJ-SUB-040-05`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-303.md](HU-FIJ-303.md) | [HU-FIJ-303-tecnica.md](HU-FIJ-303-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — 14 perfiles SSOT del módulo) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir desde la acción de historial de la columna `HISTORIAL` de `REGISTRAR COTIZACION` el modal de solo lectura titulado **`Historial de acciones`** con control de cierre `X` y sus **4 columnas exactas** (`FECHA` en formato 24h `dd/mm/aaaa hh:mm:ss`, `USUARIO`, `ACCION` / `ACCIÓN` y `COMENTARIO`), homologado con `Consulta Cotización Red` e incorporando el nuevo evento TO-BE **`COTIZADO`** al guardar la cotización,
* **Para:** Auditar directamente desde la consola de registro la secuencia cronológica de derivaciones (`ENVIO A EECC`), actualizaciones (`ACTUALIZACION DE MONTO`), guardados (`COTIZADO` en TO-BE) y motivos de devolución mientras el ItemPlan permanece en `/reCoti`.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Mientras un ItemPlan permanece visible en la consola `REGISTRAR COTIZACION` (`/reCoti`) bajo cualquiera de sus situaciones vigentes (`SIN EVIDENCIA`, `CON EVIDENCIA`, `DEVUELTO` o `APROBADO`), tanto el Gestor de Integratel (TDP) como la Empresa Colaboradora (EECC) necesitan verificar la cronología exacta de custodia y modificaciones económicas: cuándo fue derivado a la contrata (`ENVIO A EECC`), si existieron actualizaciones de montos (`ACTUALIZACION DE MONTO`), cuándo fue guardada la cotización y qué observaciones motivaron una devolución previa.

* **Brecha AS-IS Corroborada y Mejora Obligatoria TO-BE:**
  * La evidencia real de pantalla corrobora que en el comportamiento AS-IS, incluso sobre filas que ya figuran en estado `CON EVIDENCIA`, el modal `Historial de acciones` únicamente despliega `ENVIO A EECC` y `ACTUALIZACION DE MONTO`, omitiendo el registro del guardado de cotización.
  * En el modelo objetivo **TO-BE**, el modal incorpora obligatoriamente el evento **`COTIZADO`**, generado automáticamente al accionar `Guardar` en el registro de cotización (`HU-FIJ-300`), y homologa la ortografía de la cabecera `ACCION` a **`ACCIÓN`**.
* **Alcance Post-Envío (Frontera entre `/reCoti` y `Consulta Cotización Red`):**
  * Una vez que el ItemPlan se cotiza y se remite formalmente a validación (`HU-FIJ-302`), desaparece de la grilla de `/reCoti`; por consiguiente, el evento `ENVIO DE COTIZACION` y los movimientos posteriores del ciclo de validación se consultan desde `Consulta Cotización Red` (`HU-FIJ-299`), que comparte el mismo diálogo modal homologado de 4 columnas.
* **Paso Previo en la Operación:** El usuario visualiza el ItemPlan dentro de la grilla de 16 columnas de `REGISTRAR COTIZACION` (`HU-FIJ-040`).
* **Paso Posterior en la Operación:** Tras revisar la bitácora cronológica, el operador cierra `mdlHistorialAcciones` mediante el control `X` (`btnCerrarHistorial`) y retorna a la grilla sin alterar filtros, paginación ni el estado operativo del ItemPlan.
* **Dentro del Alcance:**
  * Activación del control de historial (`btnVerHistorial`) en todas las filas vigentes dentro de `/reCoti` (`SIN EVIDENCIA`, `CON EVIDENCIA`, `DEVUELTO`, `APROBADO`) para todo usuario autorizado sobre el ItemPlan.
  * Despliegue del diálogo modal reutilizable y de solo lectura `Historial de acciones` (`mdlHistorialAcciones`) con control de cierre `X` y 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) ordenadas cronológicamente de forma descendente en formato 24 horas (`dd/mm/aaaa hh:mm:ss`).
  * Manejo controlado del estado sin registros previos y de fallos de comunicación (`MSG-FIJ-076`), así como el aislamiento de visibilidad EECC (`RN-GLO-001`).
* **Fuera del Alcance:**
  * La consulta general, filtrado y exportación de la grilla principal de 16 columnas (`HU-FIJ-040`).
  * Las mutaciones de registro de cotización (`HU-FIJ-300`), derivación de custodia a EECC (`HU-FIJ-301`) o envío formal a validación (`HU-FIJ-302`).
  * La auditoría de eventos posteriores al retiro de `/reCoti` y la descarga de evidencias ZIP en `Consulta Cotización Red` (`HU-FIJ-299`).

### 2.2 Matriz de Controles de Interfaz y Comportamiento Reactivo

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
| :--- | :--- | :---: | :--- | :--- |
| `btnVerHistorial` | Botón de Fila (Col. `HISTORIAL`) | Sí | Acción de consulta de historial disponible en todas las filas vigentes (`onClick`). | Solicita la bitácora del ItemPlan seleccionado y abre `mdlHistorialAcciones` en modo solo lectura. |
| `mdlHistorialAcciones` | Ventana Modal Solo Lectura | Sí | Título literal **`Historial de acciones`**. | Bloquea el fondo mientras se consulta; al cerrarse conserva intactos los filtros activos y paginación de `HU-FIJ-040`. |
| `btnCerrarHistorial` | Botón de Cierre | Sí | Control literal **`X`** (`onClick`). | Cierra `mdlHistorialAcciones` sin invocar escrituras ni modificar el estado del ItemPlan. |
| `tblHistorialAcciones` | Grilla Interna (4 Columnas) | Sí | Despliega los movimientos cronológicos del ItemPlan. | Presenta exactamente **4 columnas** en orden fijo: `FECHA`, `USUARIO`, `ACCION` *(To-Be: `ACCIÓN`)* y `COMENTARIO`. Si no existen eventos previos muestra una fila neutral informativa (`"Sin registros"`). |
| `lblHistFecha` | Celda Fecha/Hora | Sí | Columna `FECHA`: formato 24h `dd/mm/aaaa hh:mm:ss` (ej. `17/11/2026 13:50:37`). | Ordenamiento cronológico descendente (evento más reciente primero), sin indicador `AM/PM`. |
| `lblHistUsuario` | Celda Solo Lectura | Sí | Columna `USUARIO`: nombre completo del actor (ej. `JOSE GARAYCOCHEA GARAYCOCHEA`). | Solo lectura; refleja exactamente al autor responsable de cada acción registrada. |
| `lblHistAccion` | Celda Solo Lectura | Sí | Columna As-Is `ACCION` (To-Be: `ACCIÓN`): catálogo tipificado de eventos (`ENVIO A EECC`, `ACTUALIZACION DE MONTO`, `COTIZADO` en TO-BE, `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`). | Solo lectura; identifica sin ambigüedad cada hito del ciclo. |
| `lblHistComentario` | Celda Texto Descriptivo | No | Columna `COMENTARIO`: detalle circunstanciado (ej. `"Se cambio la cotizacion a EECC."`, `"Actualizacion de monto MO/MAT y duracion."`, motivos íntegros de devolución). | Solo lectura con soporte multilínea para textos extensos de observación. |
| `spnCargaHistorial` | Indicador de Carga | No | Retroalimentación visual mientras se recupera la bitácora. | Se muestra durante la petición y se oculta al renderizar la tabla o al notificar error. |
| `tstNotificacionAlerta` | Notificación Toast | No | Aviso controlado ante fallo de comunicación (`MSG-FIJ-076`) o bloqueo de acceso (`MSG-GLO-002`). | Mantiene completamente operativa la grilla principal si falla la petición. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Vista Dual TDP y EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `REGISTRAR COTIZACION` (`/reCoti`), los **15 perfiles autorizados** (14 perfiles TDP + 1 perfil EECC) son:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en el Modal |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:registro_cotizacion_red:write` | Consulta del historial completo de cualquier ItemPlan vigente en `/reCoti`. |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Inspección cronológica de derivaciones, montos y eventos `COTIZADO` en obras PIN. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Auditoría territorial de tiempos de derivación, guardado y devoluciones. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Verificación de movimientos históricos para soporte operativo. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión de trazabilidad de cotizaciones y seguimiento de devoluciones. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Revisión de cadena de custodia y acciones en obras de Planta Externa. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Verificación histórica de ajustes de monto y eventos de cotización. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Seguimiento cronológico de cotizaciones PEX/HFC. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Auditoría de movimientos de cotizaciones O&M Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión cronológica de derivaciones y cambios de monto O&M. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:registro_cotizacion_red:write` | Inspección de historial en obras de planificación y transporte. |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | Gestor TDP | `fija:registro_cotizacion_red:write` | Verificación de trazabilidad en cotizaciones de proyectos mayoristas. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte transversal y auditoría de flujo en `/reCoti`. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría integral de plataforma y verificación de bitácoras. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_registro_cotizacion_red:write` | Consulta estrictamente acotada al historial de ItemPlan asignados a su propia Empresa Colaboradora. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Solo Lectura e Inmutabilidad de Auditoría (`RN-GLO-002`):** Ningún perfil (ni TDP ni EECC, ni siquiera soporte TI) puede editar, eliminar o alterar los registros desplegados dentro de `mdlHistorialAcciones`. La bitácora constituye una pista de auditoría de solo lectura.
* **Aislamiento Estricto entre Empresas Colaboradoras (`RN-GLO-001`):** El perfil `TERRITORIO_INGENIERIA_CONTRATAS` únicamente puede auditar el historial de los ItemPlan asignados a su propia contrata. Todo intento de acceder al historial de un ItemPlan perteneciente a otra empresa colaboradora es bloqueado con `MSG-GLO-002`.
* **Separación de Responsabilidades del Ciclo de Cotización:** Esta capacidad provee únicamente inspección cronológica; las acciones de registro de partidas/evidencias (`HU-FIJ-300`), derivación exclusiva TDP (`HU-FIJ-301`), envío formal a validación (`HU-FIJ-302`) y dictamen en `Validar Cotización Red` permanecen segregadas en sus respectivas capacidades.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica / Validación de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC y Aislamiento EECC | Exige sesión autenticada vigente con scope autorizado del módulo (`fija:registro_cotizacion_red:write`, `fija:admin:soporte` o `fija:eecc_registro_cotizacion_red:write`). Para usuarios EECC verifica obligatoriamente en servidor la pertenencia del ItemPlan a su propia empresa colaboradora antes de exponer la bitácora. | Seguridad / ABAC |
| `RN-GLO-002` | Bitácora Inmutable Homologada (Incluye `COTIZADO` TO-BE) | Expone en modo solo lectura e inmutable todos los eventos cronológicos del ciclo mientras el ItemPlan permanece en `/reCoti` (`ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `COTIZADO` al guardar en Etapa 3, `DEVOLUCION DE COTIZACION` y `APROBACION DE COTIZACION`), ordenados del más reciente al más antiguo en formato 24h `dd/mm/aaaa hh:mm:ss` y homologados con `Consulta Cotización Red` (`HU-FIJ-299`). | Auditoría / TO-BE |

### 4.2 Catálogo Oficial de Mensajes del Sistema (SSOT)

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Expiración de sesión activa al solicitar el historial del ItemPlan. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Perfil sin autorización del módulo o intento de un usuario EECC de consultar el historial de un ItemPlan asignado a otra contrata. |
| `MSG-FIJ-076` | Error | `"No se pudo obtener el historial."` | Error de comunicación o fallo técnico del servicio al recuperar los movimientos de la bitácora. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo desde Grilla REGISTRAR COTIZACION"]
        A(["🟢 Inicio: Usuario visualiza ItemPlan en REGISTRAR COTIZACION"]) --> B["Accionar btnVerHistorial en columna HISTORIAL"]
        B --> C{"¿Sesión activa?"}
        C -- "No" --> D["🔴 Redirigir a inicio de sesión: MSG-GLO-001"]
        C -- "Sí" --> E{"¿Scope válido y pertenencia EECC autorizada?"}
        E -- "No" --> F["🔴 Bloqueo de acceso: MSG-GLO-002"]
    end

    subgraph S2 ["2. Consulta Cronológica y Despliegue del Modal"]
        E -- "Sí" --> G["Mostrar spnCargaHistorial y recuperar bitácora descendente"]
        G --> H{"¿Consulta respondida con éxito?"}
        H -- "No" --> I["Notificar MSG-FIJ-076 en tstNotificacionAlerta sin bloquear grilla"]
        H -- "Sí" --> J["Abrir mdlHistorialAcciones titulado Historial de acciones"]
        J --> K{"¿Existen eventos registrados?"}
        K -- "Sí" --> L["Renderizar tblHistorialAcciones (4 columnas: FECHA 24h, USUARIO, ACCIÓN, COMENTARIO) incluyendo COTIZADO TO-BE"]
        K -- "No" --> M["Mostrar estado vacío informativo: Sin registros"]
    end

    subgraph S3 ["3. Cierre y Preservación de Contexto"]
        L --> N["Operador audita secuencia de derivaciones, montos y devoluciones"]
        M --> N
        N --> O["Accionar control X (btnCerrarHistorial)"]
        O --> P(["🔴 Fin: Modal cerrado conservando filtros y paginación de HU-FIJ-040"])
    end

    I --> Q(["🔴 Fin: Grilla principal operativa"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estructura Reutilizable Homologada:** Diálogo modal de solo lectura compartido funcionalmente con `Consulta Cotización Red` (`HU-FIJ-299`) para garantizar identidad exacta entre `REGISTRAR COTIZACION` y `BANDEJA CONSULTA COTIZACION DE RED`.
* **Estado Cargando:** Al accionar `btnVerHistorial`, activa `spnCargaHistorial` y evita invocaciones duplicadas mientras se obtiene la bitácora del ItemPlan.
* **Estado Con Eventos Registrados:** Despliega `mdlHistorialAcciones` con cabecera literal `Historial de acciones`, control de cierre `X` (`btnCerrarHistorial`) y la tabla `tblHistorialAcciones` de 4 columnas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) con el movimiento más reciente en la primera fila, fechas en formato 24 horas `dd/mm/aaaa hh:mm:ss` y soporte multilínea para comentarios de devolución.
* **Estado Sin Registros Previos:** Si un ItemPlan recién ingresado aún no registra eventos históricos, presenta las 4 cabeceras oficiales y una única fila informativa neutral indicando `"Sin registros"`.
* **Estado Error de Comunicación / Acceso Denegado:** Muestra `tstNotificacionAlerta` con `MSG-FIJ-076` o `MSG-GLO-002` sin cerrar ni reiniciar la consola `REGISTRAR COTIZACION`.
* **Cierre del Modal:** Al accionar `btnCerrarHistorial` (`X`), cierra el diálogo de forma inmediata manteniendo intactos los criterios de búsqueda, página activa y filas visibles en `HU-FIJ-040`.

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría de Derivación y Cotización Guardada por Gestor TDP:** Un Gestor TDP consulta un ItemPlan en situación `CON EVIDENCIA` dentro de `REGISTRAR COTIZACION`, pulsa `btnVerHistorial` en la columna `HISTORIAL` y verifica en `mdlHistorialAcciones` el orden cronológico descendente: primero `COTIZADO` (TO-BE, registrado por la contrata al pulsar `Guardar`), seguido por `ENVIO A EECC` (`"Se cambio la cotizacion a EECC."`) y `ACTUALIZACION DE MONTO` (`"Actualizacion de monto MO/MAT y duracion."`), todos con marca temporal 24h `dd/mm/aaaa hh:mm:ss`.
2. **Revisión de Motivo de Devolución por EECC:** Un operador de `COMFICA` (`TERRITORIO_INGENIERIA_CONTRATAS`) identifica una fila en estado `DEVUELTO` dentro de su cartera, abre `Historial de acciones` y lee en la columna `COMENTARIO` del evento `DEVOLUCION DE COTIZACION` la observación exacta emitida por el validador TDP para subsanar la cotización antes de volver a guardarla.
3. **Resiliencia ante Fallo de Red:** Un operador pulsa `btnVerHistorial` durante una interrupción momentánea del servicio de consulta; el sistema muestra `MSG-FIJ-076` (`"No se pudo obtener el historial."`) y permite continuar trabajando en la grilla principal sin perder los filtros ingresados.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-303 @cotizacion @registrar_cotizacion
Característica: Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización
  Como Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizada
  Quiero abrir el modal de solo lectura Historial de acciones con sus 4 columnas homologadas desde REGISTRAR COTIZACION
  Para auditar derivaciones, actualizaciones de monto, eventos COTIZADO (TO-BE) y devoluciones mientras el ItemPlan permanece en /reCoti

  @smoke @happy_path
  Escenario: Visualización exitosa del modal Historial de acciones con sus 4 columnas homologadas
    Dado que un Gestor TDP o usuario EECC visualiza un ItemPlan vigente en "REGISTRAR COTIZACION"
    Cuando pulsa "btnVerHistorial" en la columna "HISTORIAL"
    Entonces se abre "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X"
    Y despliega "tblHistorialAcciones" con las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
    Y muestra los eventos vigentes ("ACTUALIZACION DE MONTO", "ENVIO A EECC" y "COTIZADO" en TO-BE) ordenados descendentemente en formato 24h "dd/mm/aaaa hh:mm:ss".

  @negative @validation
  Escenario: Notificación controlada ante error de comunicación al recuperar el historial
    Dado que ocurre un error técnico al consultar la bitácora del ItemPlan
    Cuando el usuario pulsa "btnVerHistorial"
    Entonces el sistema notifica "MSG-FIJ-076": "No se pudo obtener el historial." sin bloquear la grilla principal.

  @negative @business_rule
  Escenario: Bloqueo de consulta de historial de un ItemPlan asignado a otra Empresa Colaboradora
    Dado que un usuario EECC intenta consultar el historial de un ItemPlan perteneciente a otra contrata
    Cuando el servidor evalúa la pertenencia de empresa colaboradora del usuario autenticado
    Entonces rechaza la solicitud y retorna "MSG-GLO-002".

  @alternative @cancel
  Escenario: Cierre del modal Historial de acciones preservando la grilla de registro
    Dado que el usuario tiene abierto "mdlHistorialAcciones"
    Cuando pulsa el control "X" ("btnCerrarHistorial")
    Entonces el modal se cierra sin ejecutar cambios en servidor y mantiene intactos los filtros activos de la grilla.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `Historial de acciones` en `REGISTRAR COTIZACION` (`/reCoti`)
![Modal Historial de acciones en REGISTRAR COTIZACION](assets/Historial%20de%20acciones.png)

* **Hallazgos Corroborados en Pantalla Real:**
  * Título literal del modal: `Historial de acciones` con control de cierre `X` en la esquina superior derecha.
  * Estructura exacta de 4 columnas As-Is: `FECHA`, `USUARIO`, `ACCION` *(homologada a `ACCIÓN` en To-Be)* y `COMENTARIO`.
  * Formato horario 24h `dd/mm/aaaa hh:mm:ss` sin `AM/PM`, evidenciado en `17/11/2026 13:50:37`.
  * Ejemplos reales de movimientos: `ENVIO A EECC` con comentario `"Se cambio la cotizacion a EECC."` y `ACTUALIZACION DE MONTO` con comentario `"Actualizacion de monto MO/MAT y duracion."`, ejecutados por `JOSE GARAYCOCHEA GARAYCOCHEA`.
  * Confirmación de brecha AS-IS: aun cuando las filas de la grilla de fondo ya presentan estado `CON EVIDENCIA` (junto a filas `DEVUELTO` y `APROBADO`), el modal no registraba el evento de guardado de cotización, brecha que se corrige en TO-BE con el evento **`COTIZADO`** (`HU-FIJ-300`).
  * Control de historial disponible en todas las filas vigentes de la columna `HISTORIAL` de `REGISTRAR COTIZACION`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y perfilamiento RBAC), `HU-FIJ-040` (Consulta de Vista Dual y Grilla de 16 Columnas en `REGISTRAR COTIZACION`).
* **Historias Relacionadas:**
  * `HU-FIJ-300` (Registro de cotización por partidas y generación del nuevo evento TO-BE `COTIZADO`).
  * `HU-FIJ-301` (Derivación manual de custodia a EECC que asienta el evento `ENVIO A EECC`).
  * `HU-FIJ-302` (Envío formal a validación que retira la obra de `/reCoti` y asienta `ENVIO DE COTIZACION`).
  * `HU-FIJ-299` (Modal homologado `Historial de acciones` en `Consulta Cotización Red`, donde se audita el historial posterior al envío).
* **Flujo Origen y Subflujo:** [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) y [subflujo_05_auditoria_historial_modal.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional

- [x] Acceso dual autorizado para los 14 perfiles TDP y el perfil EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) con aislamiento `RN-GLO-001` y matriz SoD documentada.
- [x] Modal `Historial de acciones` con 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`), formato 24h `dd/mm/aaaa hh:mm:ss`, evento TO-BE `COTIZADO` y alcance post-envío hacia `HU-FIJ-299` completamente especificados.
- [x] Cero referencias a entidades físicas de base de datos, estructuras técnicas de persistencia, controladores legacy ni detalles estéticos o colores de interfaz.
- [x] Cero rutas absolutas; evidencia visual `assets/Historial%20de%20acciones.png` y enlaces inter-documentales 100% relativos.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-303` basada en `HU-FIJ-303-input.md`, flujo `FL-FIJ-RT-RECOTI` (`subflujo_05_auditoria_historial_modal.md`) y la evidencia corroborada (`Historial de acciones.png`). |
