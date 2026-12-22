---
id: "HU-FIJ-308"
title: "Especificación Funcional: Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-043"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-002"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-308 — Especificación Funcional: Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACIÓN MAYORISTA` (`/getValidarCotizacionPex`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-308.md](HU-FIJ-308.md) | [HU-FIJ-308-tecnica.md](HU-FIJ-308-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado dentro de los 7 perfiles exclusivos de `VALIDAR COTIZACIÓN MAYORISTA`,
* **Quiero:** Abrir desde la columna `ACCIONES` el modal adaptable **`APROBAR COTIZACION`** (To-Be: `APROBAR COTIZACIÓN`) que, sin exigir validación presupuestal automática a nivel de subproyecto, me permita asociar directamente al `ITEM PLAN`: (a) en obras **CAPEX** (`HL MAYORISTA CAPEX`), ingresando manualmente **`PEP2`** (`P-0000-00-0000-00000-000`) y **`GRAFO`** (`000000000000`) con tabla auxiliar **`LISTA DE PEPS`** (5 columnas), o (b) en obras **OPEX** (`HL MAYORISTA OPEX`), ingresando manualmente o seleccionando en **`LISTA DE COMBINATORIAS`** (8 columnas) con autocompletado y limpieza bidireccional sobre **`LÍNEA OPEX`**, **`CECO`**, **`CUENTA`** y **`AREA FUNCIONAL`**, confirmar en el diálogo intermedio (`"Esta seguro de validar el itemplan?"` — `SI` / `NO`) y recibir la confirmación final estandarizada con el código `ITEM PLAN`,
* **Para:** Imputar de forma directa y explícita la estructura financiera CAPEX u OPEX al `ITEM PLAN` mayorista al aprobar su cotización, retirarlo inmediatamente de la bandeja de pendientes y emitir la solicitud automática de creación de Orden de Compra (`CREACION OC`) considerando exclusivamente el monto de Mano de Obra (`MONTO MO`).

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

A diferencia de `Validar Cotización Red` (`HU-FIJ-305`), donde el sistema valida automáticamente si el subproyecto posee PEP o línea OPEX configurada para la fase vigente, en **`VALIDAR COTIZACIÓN MAYORISTA`** dicha validación automática no aplica debido a la naturaleza financiera del negocio Mayorista. En su lugar, al accionar `btnAprobarCotizacion` sobre una obra pendiente (`HU-FIJ-043`), el Gestor TDP debe asignar directamente los parámetros financieros dentro del modal **`APROBAR COTIZACION`** (To-Be: `APROBAR COTIZACIÓN`), cuya vista se adapta automáticamente al tipo de subproyecto (`HL MAYORISTA CAPEX` o `HL MAYORISTA OPEX`).

* **Dentro del Alcance:**
  * Apertura del modal adaptable `mdlAprobarCotizacionMayorista` en Modo CAPEX o Modo OPEX según el subproyecto de la fila.
  * **Modo CAPEX:** Campos editables `PEP2` y `GRAFO` con sus placeholders guía y grilla auxiliar `LISTA DE PEPS` (5 columnas, buscador, selector `15 Filas`, impresión, pantalla completa y descarga).
  * **Modo OPEX:** 4 campos superiores (`LÍNEA OPEX`, `CECO`, `CUENTA`, `AREA FUNCIONAL`) y grilla `LISTA DE COMBINATORIAS` (8 columnas) con casilla de selección excluyente que autocompleta o limpia bidireccionalmente los 4 campos (`RN-FIJ-016`).
  * Validación obligatoria de completitud (`MSG-FIJ-844`), diálogo intermedio de confirmación (`"Esta seguro de validar el itemplan?"` — `SI` / `NO`), diálogo final estandarizado con código `ITEM PLAN` (`MSG-FIJ-846`), retiro inmediato de la fila de la grilla y disparo de la solicitud `CREACION OC` únicamente por `MONTO MO` (`RN-FIJ-019`).
* **Fuera del Alcance:**
  * La carga directa de la grilla de 15 columnas, descarga `.zip` de evidencias y los flujos de devolución o rechazo (`HU-FIJ-043`).
  * La validación presupuestal automática a nivel de subproyecto para proyectos no mayoristas (`HU-FIJ-305`).

### 2.2 Matriz de Controles — Contenedor Modal Común, Confirmación Intermedia y Modo CAPEX

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `mdlAprobarCotizacionMayorista` | Ventana Modal Adaptable | Sí | Título As-Is `APROBAR COTIZACION` *(To-Be: `APROBAR COTIZACIÓN`)*. | Conmuta su estructura entre Modo CAPEX (`HL MAYORISTA CAPEX`) y Modo OPEX (`HL MAYORISTA OPEX`). |
| `btnCerrarAprobarModal` | Botón de Cierre | Sí | Control `X` (`onClick`). | Cierra el modal sin guardar imputación ni aprobar la obra. |
| `frmAprobarCapex` | Formulario Reactivo | Sí (CAPEX) | Agrupa la imputación manual CAPEX (`onSubmit`). | Verifica que `txtPep2` y `txtGrafo` tengan contenido antes de abrir confirmación (`MSG-FIJ-844`). |
| `txtPep2` | Cuadro de Texto | Sí (CAPEX) | Etiqueta `PEP2` (`onInput`). | Ingreso manual del código Elemento PEP 2; placeholder `P-0000-00-0000-00000-000`. |
| `txtGrafo` | Cuadro de Texto | Sí (CAPEX) | Etiqueta `GRAFO` (`onInput`). | Ingreso manual del código de Grafo SAP; placeholder `000000000000` (12 ceros). |
| `tblListaPeps` | Grilla Interna CAPEX (5 Col.) | Sí (CAPEX) | Sección `LISTA DE PEPS` con buscador `"Buscar registros..."`, selector `"15 Filas"`, Imprimir, Pantalla Completa y Descarga. | **5 columnas exactas:** `ITEMPLAN`, `PEP2`, `GRAFO`, `ÁREA`, `ACCIÓN`. Estado vacío literal: `"Ningún dato disponible en esta tabla"` / `"Mostrando 0 de 0 de un total de 0 registros"`. |
| `btnAceptarAprobacion` | Botón de Acción Principal | Sí | Rotulado `Aceptar` (`onClick`). | Valida completitud del modo activo (`MSG-FIJ-844`) y abre el diálogo intermedio `dlgConfirmarValidacionMayorista`. |
| `dlgConfirmarValidacionMayorista` | Diálogo de Confirmación | Sí | Confirmación previa a la persistencia. | Título As-Is: `"Esta seguro de validar el itemplan?"` *(To-Be: `¿Está seguro de validar el ItemPlan?`)*; subtítulo `"Asegurese de validar la información"`; botones `SI` y `NO`. |
| `btnConfirmarSiValidar` / `btnCancelarNoValidar` | Botones de Diálogo | Sí | `SI` ejecuta la aprobación; `NO` regresa al modal (`onClick`). | Al confirmar `SI`, activa `spnAprobandoMayorista`, asocia el presupuesto, retira la fila y despliega `dlgResultadoValidacionMayorista`. |
| `dlgResultadoValidacionMayorista` | Diálogo de Éxito | Sí | Informa culminación del proceso (`MSG-FIJ-846`). | As-Is: `"Aviso"` / `"Se valido correctamente."` / botón `OK`. **TO-BE:** incorpora explícitamente el código `ITEM PLAN` procesado. |

### 2.3 Matriz de Controles — Modo OPEX (`LISTA DE COMBINATORIAS` con Autocompletado Bidireccional)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmAprobarOpex` | Formulario Reactivo | Sí (OPEX) | Agrupa los 4 campos de imputación OPEX (`onSubmit`). | Admite ingreso manual o selección desde tabla; bloquea confirmación si falta algún campo (`MSG-FIJ-844`). |
| `txtLineaOpex` | Cuadro de Texto | Sí (OPEX) | Etiqueta `LÍNEA OPEX` (`onInput`). | Ej. `SIN LINEA`. Editable manualmente o autocompletado desde `tblListaCombinatorias`. |
| `txtCeco` | Cuadro de Texto | Sí (OPEX) | Etiqueta `CECO` (`onInput`). | Ej. `55000641`. Editable manualmente o autocompletado desde `tblListaCombinatorias`. |
| `txtCuenta` | Cuadro de Texto | Sí (OPEX) | Etiqueta `CUENTA` (`onInput`). | Ej. `6220104000`. Editable manualmente o autocompletado desde `tblListaCombinatorias`. |
| `txtAreaFuncional` | Cuadro de Texto | Sí (OPEX) | Etiqueta As-Is `AREA FUNCIONAL` *(To-Be: `ÁREA FUNCIONAL`)* (`onInput`). | Ej. `90020020`. Editable manualmente o autocompletado desde `tblListaCombinatorias`. |
| `tblListaCombinatorias` | Grilla Interna OPEX (8 Col.) | Sí (OPEX) | Sección `LISTA DE COMBINATORIAS` con `"Buscar registros..."`, `"15 Filas"`, Imprimir, Pantalla Completa, Descarga y pie `Mostrando X de Y de un total de Z registros`. | **8 columnas exactas:** `CECO`, `CUENTA`, `AREA FUNCIONAL`, `MONTO` (tolera saldo negativo ej. `-604817.91`), `FASE` (ej. `2023`), `LINEA OPEX` (`SIN LINEA`), `ESTADO` (`ACTIVO`), `ACCIÓN`. |
| `chkSeleccionarCombinatoria` | Casilla de Selección Excluyente | No | Control por fila en columna `ACCIÓN` (`onChange`). | **Interacción bidireccional (`RN-FIJ-016`):** al marcar una fila, autocompleta `txtLineaOpex`, `txtCeco`, `txtCuenta` y `txtAreaFuncional`; al desmarcarla, limpia los 4 campos dejándolos vacíos. |
| `spnAprobandoMayorista` / `tstNotificacionAlerta` | Spinner y Notificación | No | Feedback durante la aprobación y alertas `MSG-FIJ-844` / `MSG-FIJ-846`. | Bloquea clics duplicados mientras finaliza la operación. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 0 Perfiles EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `VALIDAR COTIZACIÓN MAYORISTA` (Permiso funcional `420`), únicamente los **7 perfiles internos de Integratel (TDP)** pueden aprobar e imputar presupuesto en el modal `APROBAR COTIZACION`:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | **Gestor TDP (Principal)** | `fija:validar_cotizacion_mayorista:write` | **Operador Principal:** Asocia `PEP2`/`GRAFO` (CAPEX) o combinatoria `OPEX` al `ITEM PLAN` y confirma la aprobación mayorista. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Evalúa y aprueba cotizaciones mayoristas imputando su estructura presupuestal directa. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Soporte operativo y asociación presupuestal en obras del proyecto `MAYORISTA`. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Supervisión jerárquica y dictamen aprobatorio de obras CAPEX y OPEX mayoristas. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Validación técnica de planta externa y aprobación presupuestal mayorista. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Soporte transversal del flujo de aprobación y verificación de solicitud de OC. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría integral de aprobaciones y soporte técnico sobre la consola mayorista. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusividad Absoluta del Gestor TDP (`RN-GLO-001`):** Las Empresas Colaboradoras (EECC) quedan estrictamente bloqueadas (`MSG-FIJ-842`); la EECC únicamente formula y envía la cotización en `REGISTRAR COTIZACIÓN` (`HU-FIJ-300` / `HU-FIJ-302`), nunca puede auto-aprobarla ni asignar estructuras CAPEX/OPEX.
* **Trazabilidad de Aprobación e Integridad Financiera (`RN-GLO-002`, `RN-FIJ-019`):** El usuario TDP que confirma `SI` queda registrado como responsable de la aprobación y de la imputación financiera, preservando intactos los datos originales de `FECHA ENVIO` y `USUARIO ENVIO` de la EECC y emitiendo la solicitud de OC estrictamente por `MONTO MO`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo los 7 perfiles TDP con scope `fija:validar_cotizacion_mayorista:write` (o `fija:admin:soporte`) pueden operar el modal de aprobación mayorista. | Seguridad / Bloqueante |
| `RN-GLO-002` | Auditoría e Integridad de Trazabilidad | Registra la aprobación y la imputación CAPEX/OPEX asociada conservando `FECHA ENVIO` y `USUARIO ENVIO` en `Historial de acciones` y `Consulta Cotización Red`. | Auditoría |
| `RN-FIJ-002` | Asociación Presupuestal Directa sin Validación Automática | No valida automáticamente presupuesto a nivel de subproyecto; exige completar `PEP2` y `GRAFO` (CAPEX) o `LÍNEA OPEX`, `CECO`, `CUENTA` y `AREA FUNCIONAL` (OPEX) (`MSG-FIJ-844`). | Negocio / Bloqueante |
| `RN-FIJ-016` | Autocompletado y Limpieza Bidireccional OPEX | Marcar una fila en `LISTA DE COMBINATORIAS` puebla automáticamente los 4 campos superiores OPEX; desmarcarla los deja vacíos. | UX / Reactividad |
| `RN-FIJ-019` | Solicitud de OC Exclusivamente por `MONTO MO` | Al aprobarse la cotización se genera una solicitud `CREACION OC` en estado `PENDIENTE` considerando exclusivamente `MONTO MO` y excluyendo `MONTO MAT`. | Financiero |
| `RN-FIJ-020` | Confirmación Estandarizada TO-BE con `ITEM PLAN` | El diálogo final de confirmación incluye explícitamente el código `ITEM PLAN` aprobado (`MSG-FIJ-846`). | Usabilidad / TO-BE |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."` | Expiración de sesión al abrir o confirmar el modal. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista."` | Intento de acceso o aprobación por un perfil EECC o no autorizado. |
| `MSG-FIJ-843` | Informativo | `"Ningún dato disponible en esta tabla"` | Cuando `LISTA DE PEPS` o `LISTA DE COMBINATORIAS` no contiene filas. |
| `MSG-FIJ-844` | Validación | `"Debe ingresar o seleccionar los datos presupuestales requeridos para aprobar la cotización."` | Al pulsar `Aceptar` con campos CAPEX u OPEX vacíos. |
| `MSG-FIJ-846` | Éxito (TO-BE) | `"Operación Exitosa: Se aprobó la cotización del ItemPlan [ITEM PLAN] con los datos presupuestales asociados."` *(As-Is: `"Aviso — Se valido correctamente."`)* | Confirmación `SI` completada en `dlgConfirmarValidacionMayorista`. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura Adaptable del Modal APROBAR COTIZACION"]
        A(["🟢 Inicio: Gestor TDP acciona Aprobar cotización en HU-FIJ-043"]) --> B{"¿Sesión activa y perfil TDP autorizado?"}
        B -- "No (Incluye EECC)" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-842"]
        B -- "Sí" --> D{"¿Modalidad presupuestal del SUB PROYECTO?"}
    end

    subgraph S2 ["2. Imputación Presupuestal Directa (Sin Validación Automática por Subproyecto)"]
        D -- "CAPEX (HL MAYORISTA CAPEX)" --> E["Mostrar PEP2, GRAFO y tabla auxiliar LISTA DE PEPS (5 columnas)"]
        E --> F["Ingresar manualmente PEP2 y GRAFO"]
        D -- "OPEX (HL MAYORISTA OPEX)" --> G["Mostrar LÍNEA OPEX, CECO, CUENTA, AREA FUNCIONAL y LISTA DE COMBINATORIAS (8 columnas)"]
        G --> H{"¿Cómo completa los datos OPEX?"}
        H -- "Marcar casilla en ACCIÓN" --> I["Autocompletar los 4 campos superiores (desmarcar los limpia)"]
        H -- "Ingreso manual" --> J["Digitar los 4 campos OPEX directamente"]
        F --> K["Pulsar botón Aceptar (btnAceptarAprobacion)"]
        I --> K
        J --> K
    end

    subgraph S3 ["3. Validación, Confirmación Intermedia y Emisión de Solicitud OC"]
        K --> L{"¿Datos presupuestales completos?"}
        L -- "No" --> M["Mostrar alerta MSG-FIJ-844"]
        M --> D
        L -- "Sí" --> N["Desplegar diálogo: ¿Está seguro de validar el ItemPlan? (SI / NO)"]
        N -- "NO" --> O["Volver al modal manteniendo datos"]
        N -- "SI" --> P["Asociar presupuesto al ITEM PLAN, generar CREACION OC solo por MONTO MO y retirar fila"]
        P --> Q["Mostrar confirmación MSG-FIJ-846 con código ITEM PLAN y botón OK"]
        Q --> R(["🔴 Fin: Cotización Mayorista Aprobada"])
    end

    C --> S(["🔴 Fin: Acceso Denegado"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Modal CAPEX:** Encabezado `APROBAR COTIZACIÓN` con cierre `X`, dos campos superiores (`PEP2` con guía `P-0000-00-0000-00000-000` y `GRAFO` con guía `000000000000`), bloque inferior `LISTA DE PEPS` (5 columnas con estado vacío `"Ningún dato disponible en esta tabla"`) y botón inferior `Aceptar`.
* **Modal OPEX:** Encabezado `APROBAR COTIZACIÓN` con cierre `X`, cuatro campos superiores (`LÍNEA OPEX`, `CECO`, `CUENTA`, `ÁREA FUNCIONAL`), bloque inferior `LISTA DE COMBINATORIAS` (8 columnas con casilla excluyente en `ACCIÓN` sincronizada reactivamente) y botón inferior `Aceptar`.
* **Diálogo Intermedio:** Presenta `"¿Está seguro de validar el ItemPlan?"` con subtítulo `"Asegúrese de validar la información"` y acciones `SI` / `NO`.
* **Estado Cargando y Confirmación Final:** Muestra indicador `spnAprobandoMayorista` evitando envíos duplicados y despliega `dlgResultadoValidacionMayorista` con `MSG-FIJ-846` incluyendo el código `ITEM PLAN` aprobado y botón `OK`, retirando inmediatamente la fila de la bandeja.

---

## 7. Escenarios Operativos de Referencia

1. **Aprobación Mayorista CAPEX:** Un `MAYORISTA_GESTOR` selecciona una obra `HL MAYORISTA CAPEX`, pulsa aprobar, visualiza `LISTA DE PEPS` vacía, ingresa manualmente `PEP2` y `GRAFO`, pulsa `Aceptar`, confirma `SI` y recibe `MSG-FIJ-846`, generando la solicitud `CREACION OC` únicamente por `MONTO MO`.
2. **Aprobación Mayorista OPEX por Selección:** El gestor abre una obra `HL MAYORISTA OPEX`, marca la combinatoria `55000641` / `6220104000` / `90020020` / `SIN LINEA` en `LISTA DE COMBINATORIAS`, comprueba el autocompletado de los 4 campos, pulsa `Aceptar`, confirma `SI`, pulsa `OK` y observa el retiro inmediato del `ITEM PLAN` de la grilla.
3. **Corrección de Selección OPEX:** Si el gestor desmarca la casilla seleccionada, los 4 campos superiores se vacían automáticamente; si intenta pulsar `Aceptar` sin volver a seleccionar o digitar, recibe `MSG-FIJ-844`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-308 @cotizacion @mayorista
Característica: Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (CAPEX y OPEX)
  Como Gestor de Integratel (TDP) autorizado en VALIDAR COTIZACIÓN MAYORISTA
  Quiero asociar directamente los datos CAPEX u OPEX en el modal APROBAR COTIZACIÓN
  Para aprobar obras MAYORISTA sin validación automática por subproyecto y generar la solicitud de OC por MONTO MO

  @smoke @happy_path
  Escenario: Aprobación CAPEX con ingreso manual de PEP2 y GRAFO y aprobación OPEX con autocompletado desde LISTA DE COMBINATORIAS
    Dado que un Gestor TDP acciona "btnAprobarCotizacion" sobre una obra MAYORISTA tipo CAPEX
    Entonces "mdlAprobarCotizacionMayorista" muestra "txtPep2" (placeholder "P-0000-00-0000-00000-000"), "txtGrafo" (placeholder "000000000000") y "tblListaPeps" con 5 columnas ("ITEMPLAN", "PEP2", "GRAFO", "ÁREA", "ACCIÓN")
    Cuando digita "PEP2" y "GRAFO", pulsa "btnAceptarAprobacion" ("Aceptar") y confirma "SI" en "dlgConfirmarValidacionMayorista" ("Esta seguro de validar el itemplan?")
    Entonces el sistema asocia directamente ambos valores al "ITEM PLAN" sin exigir validación automática por subproyecto, genera la solicitud "CREACION OC" únicamente por "MONTO MO", muestra "dlgResultadoValidacionMayorista" ("MSG-FIJ-846" con código "ITEM PLAN" y botón "OK") y retira la fila de la grilla
    Y para una obra MAYORISTA tipo OPEX, al marcar la casilla "chkSeleccionarCombinatoria" de "tblListaCombinatorias" (8 columnas), se autocompletan "txtLineaOpex", "txtCeco", "txtCuenta" y "txtAreaFuncional"
    Y al pulsar "Aceptar" y confirmar "SI" asocia la combinatoria OPEX al "ITEM PLAN" mostrando "MSG-FIJ-846".

  @negative @validation
  Escenario: Bloqueo al pulsar Aceptar con datos presupuestales CAPEX u OPEX incompletos
    Dado que el Gestor TDP abrió "mdlAprobarCotizacionMayorista"
    Cuando deja vacío "txtPep2" o "txtGrafo" (en modo CAPEX) o alguno de los 4 campos OPEX (en modo OPEX) y pulsa "btnAceptarAprobacion"
    Entonces el sistema bloquea la confirmación y despliega "MSG-FIJ-844".

  @negative @business_rule
  Escenario: Limpieza bidireccional al desmarcar una combinatoria OPEX y bloqueo de acceso EECC
    Dado que el Gestor TDP marcó una combinatoria en "tblListaCombinatorias" autocompletando "txtLineaOpex", "txtCeco", "txtCuenta" y "txtAreaFuncional"
    Cuando vuelve a accionar "chkSeleccionarCombinatoria" para desmarcar dicha fila
    Entonces los 4 campos superiores vuelven a quedar vacíos automáticamente
    Y cualquier intento de un usuario EECC por invocar el servicio de aprobación mayorista es rechazado con HTTP 403 ("MSG-FIJ-842").

  @alternative @cancel
  Escenario: Cierre del modal mediante X o cancelación con NO en el diálogo intermedio
    Dado que el Gestor TDP ingresó datos o marcó una combinatoria dentro de "mdlAprobarCotizacionMayorista"
    Cuando pulsa "btnCerrarAprobarModal" ("X") o pulsa "NO" ("btnCancelarNoValidar") en "dlgConfirmarValidacionMayorista"
    Entonces el sistema no asocia presupuesto ni aprueba el "ITEM PLAN", manteniéndolo pendiente en la grilla principal.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `APROBAR COTIZACION` — Modo CAPEX (`PEP2`, `GRAFO` y `LISTA DE PEPS`)
![Modal APROBAR COTIZACION Modo CAPEX](assets/Modal%20Capex.png)

### 9.2 Modal `APROBAR COTIZACION` — Modo OPEX (`LISTA DE COMBINATORIAS` con Casilla)
![Modal APROBAR COTIZACION Modo OPEX](assets/Modal%20Opex.png)

### 9.3 Diálogo Intermedio de Confirmación (`Esta seguro de validar el itemplan?`)
![Diálogo Intermedio de Validación](assets/Mensaje%20de%20validaci%C3%B3n.png)

### 9.4 Diálogo de Confirmación Exitosa y Retiro de Fila de la Grilla
![Diálogo de Confirmación Exitosa](assets/Mensaje%20de%20confirmaci%C3%B3n.png)

### 9.5 Referencia de Solicitud `CREACION OC` en `GESTION DE OBRA` (`RN-FIJ-019`)
![Referencia de Solicitud OC en Gestión de Obra](assets/Generaci%C3%B3n%20de%20solicitud%20-%20Gesti%C3%B3n%20de%20obra.png)

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación OAuth2 / perfiles RBAC) y `HU-FIJ-043` (Bandeja directa `VALIDAR COTIZACIÓN MAYORISTA` de 15 columnas).
* **Historias Relacionadas:** `HU-FIJ-305` (Validación presupuestal automática CAPEX/OPEX en proyectos no mayoristas), `HU-FIJ-039` (Trazabilidad en `Consulta Cotización Red`).
* **Flujo Origen:** [mayorista.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso exclusivo TDP (7 perfiles autorizados, 0 perfiles EECC) documentado con Matriz SoD.
- [x] Modos CAPEX (`PEP2`, `GRAFO`, `LISTA DE PEPS` 5 col.) y OPEX (`LÍNEA OPEX`, `CECO`, `CUENTA`, `AREA FUNCIONAL`, `LISTA DE COMBINATORIAS` 8 col. con autocompletado bidireccional) corroborados contra las 5 evidencias visuales.
- [x] Regla financiera `RN-FIJ-019` (solicitud `CREACION OC` exclusivamente por `MONTO MO`) y estandarización TO-BE `MSG-FIJ-846` documentadas.
- [x] Cero referencias técnicas de almacenamiento físico, tablas técnicas, colores de UI o rutas absolutas.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-308` basada en `HU-FIJ-308-input.md`, flujo `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX` y las 5 evidencias visuales corroboradas. |
