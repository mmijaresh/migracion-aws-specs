---
id: "HU-FIJ-291"
title: "Especificación Funcional: Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-290"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-VR-001"
  - "RN-FIJ-VR-002"
  - "RN-FIJ-VR-003"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-291 — Especificación Funcional: Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento

> **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-291` |
| **Título Funcional** | Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento |
| **Módulo del Sistema** | Gestión VR / Bandeja Solicitud VR (`/getBandejaSolicitudVr`) |
| **Perfil Responsable (RACI)** | Gestor de Integratel (TDP) para despacho RPA y rechazo; Rol Exclusivo `DESPLIEGUE_SOPORTE` (ID `106`) para validación manual directa |
| **Permiso de Sistema** | Permiso de Acceso ID `128` (`Bandeja Solicitud VR`, Agrupador Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-GETBANDEJASOLICITUDVR` ([gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md)) |
| **Historia Precedente** | `HU-FIJ-290` (Consulta y Filtrado Multicriterio en Bandeja Solicitud VR) |
| **Historias Consecuentes** | `HU-FIJ-215` y `HU-FIJ-216` (Bandeja de Atención Solicitud VR para auditoría externa) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor de Integratel (TDP) o Analista Senior de Soporte de Despliegue (`DESPLIEGUE_SOPORTE`),  
**QUIERO** accionar el botón principal de gestión de materiales (`btnGestionarMateriales`) sobre una solicitud de la bandeja para abrir el diálogo modal `mdlGestionMateriales` con su tabla interna de 10 columnas, activar el despacho al robot RPA en la columna `CHECK RPA` cuando corresponda a movimientos de `ADICIONAR` o `DEVOLUCION` (permaneciendo sin control interactivo en `MODIFICAR`), registrar rechazos manuales motivados en la columna `RECHAZAR`, ejecutar la validación manual directa mediante la casilla `VALIDAR` exclusivamente cuando cuente con autorización de soporte senior, y confirmar cada operación a través de sus diálogos de advertencia y retroalimentación estandarizados,  
**PARA** asegurar la segregación estricta de funciones en la aprobación manual de materiales de Planta Fija, resguardar la trazabilidad auditable de cada rechazo, habilitar el despacho selectivo de partidas hacia el robot RPA y consolidar de forma atómica el estado final de la solicitud al resolverse el 100% de sus partidas.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

Cada solicitud de Vale de Reserva generada por una Empresa Colaboradora puede contener una o múltiples partidas de materiales con distintos tipos de movimiento (`ADICIONAR`, `DEVOLUCION`, `MODIFICAR`). Para dictaminar su destino operativo en la Bandeja Solicitud VR, el gestor ingresa al modal `mdlGestionMateriales`, donde convergen tres canales de resolución mutuamente excluyentes por partida:

1. **Canal Automatizado — Despacho a Robot RPA (`CHECK RPA` - `RN-FIJ-VR-002`):**
   - **Movimientos `ADICIONAR` y `DEVOLUCION`:** Exponen un control interactivo en la columna `CHECK RPA` para que el gestor autorice explícitamente la derivación de la partida hacia el agente automatizado (`RPASAPUSER`).
   - **Movimientos `MODIFICAR`:** La celda `CHECK RPA` se muestra vacía (sin control interactivo), dado que estas transacciones operan pre-automatizadas al 100% desde su registro (`RPA 100%`).
2. **Canal Manual — Rechazo Motivado (`RECHAZAR`):**
   - Abierto a **todo gestor autorizado** con Permiso `128`.
   - Requiere ingresar obligatoriamente el sustento técnico en el campo multilínea `txtRechazar` antes de confirmar (`MSG-FIJ-VR-010`).
   - El ingreso de un motivo de rechazo sobre una partida es mutuamente excluyente con su validación manual.
3. **Canal Manual — Validación Directa Exclusiva (`VALIDAR` - `RN-FIJ-VR-001`):**
   - Reservado **exclusivamente** al rol `DESPLIEGUE_SOPORTE` (ID `106`; en línea base AS-IS restringido nominalmente a los analistas `JROMERO` y `AROMANI`).
   - Para cualquier gestor estándar sin dicha atribución, la celda `VALIDAR` se presenta completamente vacía (sin casilla de selección), aplicando control preventivo Poka-Yoke.

### Regla de Consolidación Atómica al 100% (`RN-FIJ-VR-003`)
- Mientras quede al menos una partida de la solicitud sin dictaminar, la fila en la bandeja principal (`HU-FIJ-290`) conserva invariablemente el estado `ATENCIÓN PENDIENTE`.
- Únicamente cuando se ha resuelto el 100% de las partidas de la solicitud, el sistema evalúa el agregado de dictámenes y actualiza el estado general:
  - **100% aprobadas/validadas:** `ATENCIÓN TOTAL`.
  - **Resultado mixto (aprobadas + rechazadas):** `ATENCIÓN PARCIAL`.
  - **100% rechazadas:** `ATENCIÓN RECHAZADA`.

---

## 3. Actores y Matriz de Responsabilidades (SoD)

| Actor / Perfil Funcional | ID Perfil | Despacho RPA (`CHECK RPA`) | Rechazo con Sustento (`RECHAZAR`) | Validación Manual (`VALIDAR`) |
| :--- | :---: | :---: | :---: | :---: |
| **Gestores TDP Generales** (13 perfiles con Permiso `128`) | Varios | Permitido (`ADICIONAR` / `DEVOLUCION`) | Permitido (sustento obligatorio) | **Bloqueado** (celda vacía sin control) |
| **Soporte Senior (`DESPLIEGUE_SOPORTE`)** | `106` | Permitido (`ADICIONAR` / `DEVOLUCION`) | Permitido (sustento obligatorio) | **Exclusivo Autorizado** (casilla interactiva) |
| **Soporte TI / Administrador** | `149`, `4` | Auditoría y soporte | Auditoría y soporte | Solo según privilegio asignado |
| **Contratas Colaboradoras (EECC)** | `127` | Bloqueado (SoD) | Bloqueado (SoD) | Bloqueado (SoD) |

> **Nota de Evolución de Seguridad (`RN-FIJ-VR-001` / `RN-FIJ-079`):** En la línea base AS-IS la casilla `VALIDAR` está vinculada nominalmente a los usuarios `JROMERO` y `AROMANI`. En la arquitectura TO-BE esta capacidad se gobierna bajo autorización formal del perfil `DESPLIEGUE_SOPORTE` (sujeto a confirmación final de Integratel/TDP entre mantener lista nominal o migrar a asignación por perfil RBAC).

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Apertura exitosa del modal de atención con encabezado dinámico de obra
- **Dado que** un Gestor TDP autorizado selecciona la acción `btnGestionarMateriales` en una solicitud de la bandeja (`HU-FIJ-290`),
- **Cuando** se despliega el diálogo modal `mdlGestionMateriales`,
- **Entonces** muestra el encabezado `"Itemplan: [CÓDIGO_ITEMPLAN]"` (ej. `Itemplan: 26-6960383674`),
- **Y** presenta el buscador rápido interno `txtBuscarRegistrosModal`, el selector de paginación `cboPaginacionModal`, la tabla `tblDetalleMateriales` de 10 columnas y los controles `"Aceptar"` y `"Cerrar"`.

### Escenario 2: Despacho RPA en solicitudes de `ADICIONAR` y `DEVOLUCION` con doble confirmación
- **Dado que** el gestor abre el modal de una solicitud con partidas de tipo `"ADICIONAR"` o `"DEVOLUCION"`,
- **Cuando** verifica la columna `CHECK RPA`, constata la presencia del control interactivo `btnCheckRpa`,
- **Y** activa el control sobre la partida y presiona `"Aceptar"` (`btnAceptarGestion`),
- **Entonces** el sistema despliega el diálogo de advertencia `mdlAdvertenciaCheckRpa` con título `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"` y el texto oficial TO-BE `MSG-FIJ-VR-003` (`"Al aceptar, se confirmará que este material podrá ser procesado por el robot RPA."`),
- **Cuando** el gestor confirma presionando `"Aceptar"`,
- **Entonces** el sistema deriva la partida a la cola del robot RPA y despliega la notificación de éxito `mdlExitoCheckRpa` con `MSG-FIJ-VR-005` (`"Se asignó el material de la solicitud [CODIGO_SOLICITUD] para el robot RPA exitosamente."`),
- **Y** al pulsar `"OK"` cierra el diálogo.

### Escenario 3: Celda `CHECK RPA` vacía en solicitudes de tipo `MODIFICAR` (`RN-FIJ-VR-002`)
- **Dado que** el gestor abre el modal de una solicitud compuesta por partidas de tipo `"MODIFICAR"`,
- **Cuando** examina la columna `CHECK RPA`,
- **Entonces** la celda se presenta completamente vacía y sin control interactivo, dado que dichas partidas operan pre-automatizadas al 100% para el robot RPA.

### Escenario 4: Columna `VALIDAR` completamente vacía para gestores estándar (`RN-FIJ-VR-001`)
- **Dado que** un gestor estándar con Permiso `128` (sin perfil `DESPLIEGUE_SOPORTE`) abre el modal de atención de materiales,
- **Cuando** visualiza la tabla `tblDetalleMateriales` para cualquiera de los tres tipos de solicitud (`ADICIONAR`, `DEVOLUCION` o `MODIFICAR`),
- **Entonces** la columna `VALIDAR` permanece completamente vacía en todas las filas sin renderizar casillas de selección, impidiendo visual y operativamente la aprobación manual directa.

### Escenario 5: Validación manual directa exclusiva por `DESPLIEGUE_SOPORTE` con doble confirmación
- **Dado que** un usuario autorizado de soporte senior (`DESPLIEGUE_SOPORTE` / `JROMERO` / `AROMANI`) abre el modal de atención,
- **Cuando** marca la casilla `chkValidar` sobre una partida conforme y presiona `"Aceptar"`,
- **Entonces** el sistema despliega el diálogo de advertencia `mdlAdvertenciaValidarManual` con título `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"` y texto oficial TO-BE `MSG-FIJ-VR-006` (`"Al validar, ya no podrá modificar la solicitud. ¿Está seguro de continuar?"`),
- **Cuando** confirma presionando `"Aceptar"`,
- **Entonces** el sistema registra la aprobación manual auditable y despliega la notificación de éxito `mdlExitoValidarManual` con `MSG-FIJ-VR-008` (`"La atención y validación manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."`).

### Escenario 6: Rechazo manual motivado y bloqueo por sustento vacío (`MSG-FIJ-VR-010`)
- **Dado que** cualquier gestor autorizado desea rechazar una partida no procedente,
- **Cuando** digita el sustento técnico en `txtRechazar` y confirma la operación,
- **Entonces** la casilla de validación (si existiese) queda excluida para esa fila y el sistema registra formalmente el rechazo con el motivo ingresado,
- **Pero si** intenta confirmar un rechazo dejando `txtRechazar` vacío o solo con espacios,
- **Entonces** el sistema bloquea el guardado y emite `MSG-FIJ-VR-010`: `"Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar."`.

### Escenario 7: Actualización consolidada del estado general únicamente al 100% (`RN-FIJ-VR-003`)
- **Dado que** una solicitud en estado `"ATENCIÓN PENDIENTE"` contiene 6 partidas de tipo `DEVOLUCION`,
- **Cuando** el operador dictamina 5 de las 6 partidas,
- **Entonces** la solicitud mantiene invariablemente el estado `"ATENCIÓN PENDIENTE"` en la bandeja principal (`HU-FIJ-290`),
- **Y cuando** se dictamina la sexta y última partida,
- **Entonces** el sistema recalcula el consolidado, actualiza el estado general a `"ATENCIÓN TOTAL"`, `"ATENCIÓN PARCIAL"` o `"ATENCIÓN RECHAZADA"` y emite `MSG-FIJ-VR-015`.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Controles del Modal de Atención de Materiales (`mdlGestionMateriales`)

| Identificador UI | Tipo de Componente | Obligatorio | Formato / Valores | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| `mdlGestionMateriales` | Diálogo modal principal | Sí | Encabezado: `"Itemplan: [CÓDIGO_ITEMPLAN]"` | Contenedor bloqueante para dictaminar las partidas de una solicitud VR. |
| `txtBuscarRegistrosModal` | Campo de búsqueda rápida | No | Texto libre (retardo 300 ms) | Filtra en memoria sobre las filas cargadas en el modal. |
| `cboPaginacionModal` | Selector de paginación | Sí | `10`, `15` (defecto), `25`, `50` filas | Ajusta la cantidad de partidas visibles por página dentro del modal. |
| `btnCheckRpa` | Control interactivo de fila | No | Columna 1 (`CHECK RPA`) | Presente únicamente en `ADICIONAR` y `DEVOLUCION`; celda vacía en `MODIFICAR` (`RN-FIJ-VR-002`). |
| `lblPtr` | Texto solo lectura | Sí | Columna 2 (`PTR`) | Código identificador de la orden de materiales (ej. `2026-1991300067`). |
| `lblCodigo` | Texto solo lectura | Sí | Columna 3 (`CÓDIGO`) | Correlativo único de solicitud VR (ej. `201936029`). |
| `lblCodigoMaterial` | Texto solo lectura | Sí | Columna 4 (`CÓDIGO MATERIAL`) | Código SAP del material de hasta 11 dígitos (ej. `10402570070`). |
| `lblMaterial` | Texto solo lectura | Sí | Columna 5 (`MATERIAL`) | Denominación técnica oficial del material. |
| `lblCantidad` | Numérico solo lectura | Sí | Columna 6 (`CANTIDAD`) | Cantidad solicitada sujeta al movimiento. |
| `lblTipoSolicitud` | Etiqueta solo lectura | Sí | Columna 7 (`TIPO SOLICITUD`) | Clasificación del movimiento: `ADICIONAR`, `DEVOLUCION` o `MODIFICAR`. |
| `lblVr` | Numérico solo lectura | Sí | Columna 8 (`VR`) | Número vigente de Vale de Reserva (7 dígitos). |
| `txtRechazar` | Área de texto multilínea | Condicional | Columna 9 (`RECHAZAR`) | Habilitado para todo gestor autorizado. Obligatorio si se rechaza la partida; excluye validación simultánea en la misma fila. |
| `chkValidar` | Casilla de selección | No | Columna 10 (`VALIDAR`) | Renderizada exclusivamente para `DESPLIEGUE_SOPORTE` (`RN-FIJ-VR-001`). Celda vacía para usuarios estándar. |
| `btnAceptarGestion` | Botón de acción primario | Sí | Etiqueta `"Aceptar"` | Dispara el diálogo de confirmación correspondiente según la acción marcada. |
| `btnCerrarGestion` | Botón de acción secundario | Sí | Etiqueta `"Cerrar"` | Descarta selecciones no confirmadas y retorna a la bandeja principal. |

### 5.2 Diálogos Secundarios de Confirmación y Retroalimentación

| Identificador UI | Tipo de Diálogo | Disparador Operativo | Botones | Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| `mdlAdvertenciaCheckRpa` | Diálogo de advertencia | Clic en `btnAceptarGestion` con `CHECK RPA` seleccionado | `"Cerrar"` / `"Aceptar"` | Exhibe confirmación previa al despacho al robot RPA (`MSG-FIJ-VR-003`). |
| `mdlExitoCheckRpa` | Notificación de éxito | Confirmación exitosa de despacho RPA | `"OK"` | Informa asignación de la solicitud al robot RPA (`MSG-FIJ-VR-005`). |
| `mdlAdvertenciaValidarManual` | Diálogo de advertencia | Clic en `btnAceptarGestion` con validación o rechazo manual | `"Cerrar"` / `"Aceptar"` | Advierte irreversibilidad del dictamen manual (`MSG-FIJ-VR-006`). |
| `mdlExitoValidarManual` | Notificación de éxito | Confirmación exitosa de validación o rechazo manual | `"OK"` | Informa registro definitivo del dictamen (`MSG-FIJ-VR-008`) y refresca bandeja si alcanzó el 100%. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transaccional Inmutable | Toda asignación RPA, validación manual o rechazo registra usuario autor, marca temporal, estado previo y estado resultante. |
| `RN-GLO-002` | Autenticación y Perfil Activo | Operación sujeta a sesión autenticada con Permiso `128` y bloqueo SoD a contratas EECC. |
| `RN-FIJ-VR-001` | Segregación Estricta en Validación Manual | La casilla `VALIDAR` se renderiza y habilita únicamente para el rol `DESPLIEGUE_SOPORTE` (`JROMERO` / `AROMANI` en línea base AS-IS). El rechazo motivado permanece habilitado para todo gestor autorizado. |
| `RN-FIJ-VR-002` | Activación Diferenciada de `CHECK RPA` | Control interactivo visible en `ADICIONAR` y `DEVOLUCION`; celda vacía sin control en `MODIFICAR` por pre-automatización de origen. |
| `RN-FIJ-VR-003` | Inmutabilidad de Estado Consolidado (Regla 100%) | La solicitud conserva estado `ATENCIÓN PENDIENTE` hasta dictaminar el 100% de sus partidas, instante en el que se calcula el estado final (`ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA`). |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO-BE | Todos los textos de confirmación y éxito se sanean ortográfica y gramaticalmente respecto a las erratas heredadas del sistema legacy. |
| `RN-FIJ-079` | Restricción de Autorización Especial | Alineación estricta entre permisos autorizados y renderizado de controles críticos de aprobación en la interfaz. |

---

## 7. Catálogo Oficial de Mensajes (Saneamiento AS-IS vs. TO-BE)

| Código Mensaje | Evento Disparador | Texto Literal AS-IS (Evidencias) | Texto Oficial Saneado TO-BE |
| :---: | :--- | :--- | :--- |
| **`MSG-FIJ-VR-003`** | Advertencia previa a despacho RPA | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se confirmará que este material podrá enviar el robot."` | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se confirmará que este material podrá ser procesado por el robot RPA."` |
| **`MSG-FIJ-VR-005`** | Éxito tras despacho RPA | `"se asigno el material: [CODIGO]para el robot"` / `"correcto"` | `"Se asignó el material de la solicitud [CODIGO_SOLICITUD] para el robot RPA exitosamente."` |
| **`MSG-FIJ-VR-006`** | Advertencia previa a validación manual | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al validar, ya no podrá modificar"` | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al validar, ya no podrá modificar la solicitud. ¿Está seguro de continuar?"` |
| **`MSG-FIJ-VR-008`** | Éxito tras validación manual | `"ingreso correcto"` / `"correcto"` | `"La atención y validación manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."` |
| **`MSG-FIJ-VR-010`** | Intento de rechazo sin sustento | Validación de bloqueo en cliente | `"Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar."` |
| **`MSG-FIJ-VR-015`** | Cierre consolidado al 100% | Actualización directa de cabecera | `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."` |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor pulsa btnGestionarMateriales (HU-FIJ-290)"]) --> OpenModal["Abrir mdlGestionMateriales<br/>Encabezado: Itemplan [CÓDIGO] + Tabla 10 columnas"]
    
    OpenModal --> RenderControls["Aplicar reglas de visibilidad por fila y rol:<br/>- CHECK RPA solo en ADICIONAR / DEVOLUCION (RN-FIJ-VR-002)<br/>- VALIDAR solo para DESPLIEGUE_SOPORTE (RN-FIJ-VR-001)"]
    
    RenderControls --> ChooseChannel{"Canal de Resolución Elegido"}
    
    ChooseChannel -- Canal RPA (CHECK RPA) --> ClickRpa["Activar btnCheckRpa y pulsar 'Aceptar'"]
    ClickRpa --> ConfirmRpa{"mdlAdvertenciaCheckRpa (MSG-FIJ-VR-003)<br/>¿Confirma envío al robot?"}
    ConfirmRpa -- Cerrar --> RenderControls
    ConfirmRpa -- Aceptar --> ExecRpa["Encolar partida para robot RPA<br/>Mostrar mdlExitoCheckRpa (MSG-FIJ-VR-005)"]
    
    ChooseChannel -- Canal Manual: Validar (Exclusivo Soporte) --> ClickValidar["Marcar chkValidar y pulsar 'Aceptar'"]
    ClickValidar --> ConfirmManual{"mdlAdvertenciaValidarManual (MSG-FIJ-VR-006)<br/>¿Confirma dictamen irreversible?"}
    ConfirmManual -- Cerrar --> RenderControls
    ConfirmManual -- Aceptar --> ExecValidar["Registrar validación manual auditable<br/>Mostrar mdlExitoValidarManual (MSG-FIJ-VR-008)"]
    
    ChooseChannel -- Canal Manual: Rechazar (Todo Gestor) --> InputRechazo["Ingresar motivo en txtRechazar y pulsar 'Aceptar'"]
    InputRechazo --> CheckMotivo{"¿Motivo no vacío?"}
    CheckMotivo -- No --> WarnMotivo["🔴 Bloquear guardado: MSG-FIJ-VR-010<br/>Sustento obligatorio"]
    WarnMotivo --> RenderControls
    CheckMotivo -- Sí --> ConfirmRechazo{"mdlAdvertenciaValidarManual (MSG-FIJ-VR-006)<br/>¿Confirma rechazo definitivo?"}
    ConfirmRechazo -- Cerrar --> RenderControls
    ConfirmRechazo -- Aceptar --> ExecRechazo["Registrar rechazo con sustento<br/>Mostrar confirmación de éxito"]
    
    ExecRpa --> Check100{"¿100% de partidas dictaminadas?<br/>(RN-FIJ-VR-003)"}
    ExecValidar --> Check100
    ExecRechazo --> Check100
    
    Check100 -- No --> KeepPending["Mantener cabecera en ATENCIÓN PENDIENTE"]
    Check100 -- Sí --> Consolidate["Calcular estado consolidado:<br/>ATENCIÓN TOTAL / PARCIAL / RECHAZADA<br/>Notificar MSG-FIJ-VR-015"]
    
    KeepPending --> EndFlow(["🟢 Retorno a Bandeja Solicitud VR"])
    Consolidate --> EndFlow
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-290: Consulta y Filtrado en Bandeja Solicitud VR         │
│ • Grilla de 21 columnas con diagnóstico RPA y tiempo HH:MM:SS   │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Clic en btnGestionarMateriales)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-291: Modal de Atención de Materiales y Dictamen          │
│ • Tabla interna de 10 columnas con encabezado Itemplan          │
│ • CHECK RPA diferenciado (ADICIONAR / DEVOLUCION vs MODIFICAR)  │
│ • VALIDAR exclusivo DESPLIEGUE_SOPORTE (RN-FIJ-VR-001)          │
│ • RECHAZAR abierto a todo gestor con sustento obligatorio       │
│ • Consolidación atómica al 100% (RN-FIJ-VR-003)                 │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Estado consolidado al 100%)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-215 / HU-FIJ-216: Bandeja de Atención Solicitud VR       │
│ • Auditoría y trazabilidad externa de solicitudes atendidas     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Modal `ADICIONAR` — Usuario Estándar vs. Usuario Especial
![Detalle Adicionar Usuario Estándar](assets/Detalle%20Adicionar.png)
*Figura 1: Solicitud tipo `ADICIONAR` en sesión de usuario estándar (control `CHECK RPA` visible, `RECHAZAR` habilitado, columna `VALIDAR` completamente vacía).*

![Detalle Adicionar Usuario Especial](assets/Detalle%20Adicionar%20-%20usuario%20especial.png)
*Figura 2: Solicitud tipo `ADICIONAR` en sesión de usuario autorizado `DESPLIEGUE_SOPORTE`, exhibiendo la casilla interactiva en `VALIDAR`.*

### 10.2 Modal `DEVOLUCION` — Usuario Estándar vs. Usuario Especial
![Detalle Devolver Usuario Estándar](assets/Detalle%20Devolver.png)
*Figura 3: Solicitud de 6 partidas tipo `DEVOLUCION` en sesión de usuario estándar (columna `VALIDAR` vacía en todas las filas).*

![Detalle Devolver Usuario Especial](assets/Detalle%20Devolver%20-%20usuario%20especial.png)
*Figura 4: Solicitud de 6 partidas tipo `DEVOLUCION` en sesión de usuario autorizado, habilitando la casilla `VALIDAR` por partida.*

### 10.3 Modal `MODIFICAR` — Usuario Estándar vs. Usuario Especial
![Detalle Modificar Usuario Estándar](assets/Detalle%20Modificar.png)
*Figura 5: Solicitud tipo `MODIFICAR` en sesión de usuario estándar (celda `CHECK RPA` vacía por pre-automatización y columna `VALIDAR` vacía).*

![Detalle Modificar Usuario Especial](assets/Detalle%20Modificar%20-%20usuario%20especial.png)
*Figura 6: Solicitud tipo `MODIFICAR` en sesión de usuario autorizado (celda `CHECK RPA` vacía y casilla `VALIDAR` habilitada).*

### 10.4 Diálogos de Advertencia y Confirmación (`CHECK RPA` y Validación Manual)
![Advertencia Check RPA](assets/Mensaje%20de%20validación%20check%20rpa.png)
*Figura 7: Diálogo modal de advertencia previo al despacho de la partida al robot RPA (`mdlAdvertenciaCheckRpa`).*

![Confirmación Check RPA](assets/Mensaje%20confirmación%20check%20rpa.png)
*Figura 8: Diálogo de éxito tras asignar el material al robot RPA (`mdlExitoCheckRpa`).*

![Advertencia Validación Manual](assets/Mensaje%20validación.png)
*Figura 9: Diálogo modal de advertencia de irreversibilidad previo a la validación manual (`mdlAdvertenciaValidarManual`).*

![Confirmación Validación Manual](assets/Mensaje%20confirmación.png)
*Figura 10: Diálogo de éxito tras registrar la validación manual (`mdlExitoValidarManual`).*
