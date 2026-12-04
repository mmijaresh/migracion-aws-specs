---
id: "HU-FIJ-221"
title: "Especificación Funcional: Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-076"
  - "RN-FIJ-077"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-221 — Especificación Funcional: Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE

> **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`)  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-221` |
| **Título Funcional** | Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE |
| **Módulo del Sistema** | Gestión VR / Solicitud de Gestión de Vale de Reserva (`getSolicitudVR`) |
| **Perfil Responsable (RACI)** | Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) — Supervisión TDP: `TERRITORIO_INGENIERIA_GESTOR` |
| **Permiso de Sistema** | Permiso de Base de Datos ID `125` (`getSolicitudVR`, Permiso Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-GETSOLICITUDVR` ([gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md)) |
| **Historia Precedente** | `HU-FIJ-220` (Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo) |
| **Historia Consecuente** | `HU-FIJ-290` / `HU-FIJ-215` (Bandeja de Validación de Solicitudes VR y Bandeja de Excesos) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Ingeniero Residente o Gestor de Materiales de la Empresa Colaboradora (EECC),  
**QUIERO** presionar el botón principal "Aceptar" al pie de la grilla de materiales configurada para evaluar transaccionalmente el tope presupuestal de la orden de trabajo (PTR), derivando a tres escenarios operativos excluyentes con mensajes saneados y profesionales:
1. **Escenario A (Solicitud de Exceso Pendiente de Aprobación):** Bloqueo informativo preventivo si la orden ya posee una solicitud de ampliación de costo en trámite.
2. **Escenario B (No se puede procesar la solicitud - Exceso):** Despliegue del diálogo modal de ampliación de costo con desglose económico, adjuntando obligatoriamente el sustento en archivo Excel (hasta 40 MB en Amazon S3) y la justificación técnica.
3. **Escenario C (¿Está seguro de realizar esta acción?):** Modal de confirmación estándar con cabecera roja cuando la variación no supera el presupuesto cotizado.  
Culminando en ambos casos exitosos en la entrega del código único correlativo de solicitud y el reseteo automático integral del formulario TO BE,  
**PARA** salvaguardar la gobernanza presupuestal sobre el monto cotizado de obra, impedir dobles trámites concurrentes de sobrecosto y garantizar una experiencia de usuario estandarizada, profesional y libre de errores ortográficos heredados del sistema legacy.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

La culminación del dimensionamiento de materiales en la consola de Solicitud de Vale de Reserva (`/getSolicitudVR`) representa el hito de compromiso financiero y contractual entre la Empresa Colaboradora y Telefónica del Perú. Tras configurar adiciones, devoluciones, modificaciones o kits en la grilla (`HU-FIJ-220`), el sistema evalúa la viabilidad económica comparando el nuevo importe resultante frente al monto cotizado inicial aprobado en la orden de trabajo:

```
                                [ Clic en botón "Aceptar" al pie de grilla ]
                                                     │
                                       ¿Tiene exceso en trámite?
                                    ├─── Sí ──► [ Escenario A: Bloqueo Informativo MSG-FIJ-647 ]
                                    └─── No
                                          │
                               ¿Nuevo Monto > Monto Cotizado?
                                    ├─── Sí ──► [ Escenario B: Modal Exceso + Excel S3 (Máx 40MB) + Justificación ]
                                    └─── No ──► [ Escenario C: Modal Confirmación Estándar Cabecera Roja ]
                                                     │
                                                     ▼
                                      [ Registro Transaccional Exitoso ]
                                                     │
                                                     ▼
                                      [ Modal Código Solicitud: 201936029 ]
                                                     │
                                                     ▼
                                   [ Cierre y Reseteo Automático TO BE ]
```

### Principios de Saneamiento Editorial y Calidad TO BE
El sistema heredado (AS IS) exponía ventanas modales con severas faltas gramaticales y ortográficas (*"debido ah que"*, *"excedeen"*, omisión sistemática de tildes, ausencia de signos de apertura `¿` / `¡` y redacción redundante como *"Registro realizado, correcto / correcto"*). La especificación TO BE implementa un estándar de calidad riguroso alineado con las normas de la Real Academia Española (RAE), unificando los flujos de confirmación y simplificando el cierre mediante un único diálogo limpio con entrega de código y reseteo automático de la interfaz.

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Actores Autorizados

| Rol / Perfil Funcional | Código / ID | Responsabilidad en la Evaluación y Envío |
| :--- | :---: | :--- |
| **`TERRITORIO_INGENIERIA_CONTRATAS`** | `127` | **Operador Principal (EECC):** Dispara la evaluación con "Aceptar", sustenta excesos adjuntando archivo Excel y comentario, o confirma solicitudes estándar. |
| **`TERRITORIO_INGENIERIA_GESTOR`** | `145` | **Supervisión TDP:** Auditoría de montos cotizados, validación de sustentos y recepción en bandeja downstream. |
| **`DESPLIEGUE_SOPORTE`** | `106` | **Soporte Operativo:** Verificación de bolsas presupuestales y diagnóstico de excepciones transaccionales. |

### 3.2 Segregación de Responsabilidades y Reglas de Control
- **No Concurrencia de Excesos (`RN-FIJ-076`):** Una orden con solicitud de exceso pendiente no puede admitir nuevas gestiones de sobrecosto ni alteraciones hasta que el Gestor TDP resuelva el trámite previo.
- **Sustento Documental Obligatorio (`RN-FIJ-077`):** Todo sobrecosto requiere evidencia técnica auditable en formato Excel ($\le 40$ MB) y comentario descriptivo. No se permite la generación de excesos vacíos o sin justificación.
- **Segregación SoD (`RN-GLO-002`):** La contrata solicita la ampliación de costo o el vale de reserva, pero bajo ninguna circunstancia puede auto-aprobar sus propias solicitudes.

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Registro exitoso de solicitud estándar sin exceso con modal de cabecera roja y entrega de código (Escenario C - Happy Path)
- **Dado que** la contrata configuró movimientos de materiales dentro del presupuesto cotizado de la orden,
- **Cuando** presiona el botón principal `"Aceptar"` al pie de la grilla de materiales,
- **Entonces** el sistema valida que no existe exceso económico ni trámites pendientes,
- **Y** despliega el modal emergente `mdlConfirmacionEstandar` con franja superior en rojo sólido (`#ff0000`), exhibiendo:
  - Título destacado: `"¿Está seguro de realizar esta acción?"`
  - Texto descriptivo: `"Al aceptar, se registrará el formulario."`
  - Botón secundario blanco: `"Cerrar"`
  - Botón primario azul marino: `"Aceptar"`
- **Cuando** la contrata presiona el botón `"Aceptar"`,
- **Entonces** el sistema persiste la solicitud en base de datos generando el código correlativo oficial (ej. `"201936029"`),
- **Y** despliega el diálogo emergente de cierre `mdlCodigoSolicitud` mostrando `"Código de Solicitud: 201936029"`,
- **Cuando** el usuario presiona el botón `"Aceptar"` en dicho diálogo,
- **Entonces** la pantalla se limpia y resetea automáticamente retornando a su estado inicial vacío.

### Escenario 2: Registro exitoso de solicitud con exceso presupuestal y evidencia Excel de 40 MB (Escenario B)
- **Dado que** la contrata configuró adiciones de materiales que provocan un incremento económico que supera el monto cotizado inicial,
- **Y** la orden de trabajo no registra solicitudes de exceso previas pendientes,
- **Cuando** presiona el botón `"Aceptar"` al pie de la grilla de materiales,
- **Entonces** se despliega el diálogo modal `mdlExcesoPresupuestal` con el título `"No se puede procesar la solicitud"`,
- **Y** el cuerpo del modal exhibe el desglose financiero exacto:
  - `"No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Cotizado]"`
  - `"Monto Cotizado Material: S/. [Monto Cotizado]"`
  - `"Monto Consumido: S/. [Monto Consumido]"`
  - `"Nueva Solicitud: S/. [Nuevo Total]"`
  - `"Exceso: S/. [Monto Exceso]"`
  - `"¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"`
- **Cuando** la contrata adjunta un archivo Excel válido (`.xlsx` o `.xls`) de hasta 40 MB en `fupEvidenciaExcel` bajo la etiqueta `"SUBIR EVIDENCIA EXCESO"`,
- **Y** digita una justificación técnica obligatoria en `txtComentarioExceso`,
- **Y** presiona el botón azul marino `"¡Sí, generar solicitud!"`,
- **Entonces** el archivo se almacena en el bucket Amazon S3 de evidencias de exceso,
- **Y** el sistema registra la Solicitud de Ampliación de Costo en estado pendiente para el Gestor TDP,
- **Y** despliega el modal de confirmación unificado exhibiendo el código correlativo asignado,
- **Y** al cerrar la confirmación, el formulario completo se resetea automáticamente.

### Escenario 3: Bloqueo informativo preventivo por solicitud de exceso pendiente de aprobación (Escenario A)
- **Dado que** la orden de trabajo (PTR) seleccionada registra una Solicitud de Exceso previa en estado pendiente de aprobación,
- **Cuando** la contrata presiona el botón `"Aceptar"` al pie de la grilla de materiales,
- **Entonces** el sistema interrumpe de inmediato la transacción de guardado,
- **Y** despliega la ventana modal `mdlMensajeInformativo` con icono de admiración en círculo naranja (`!`), título `"Mensaje Informativo"` y texto oficial `MSG-FIJ-647`:
  $$\text{"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."}$$
- **Cuando** el usuario presiona el botón `"OK"` (`#3085d6`),
- **Entonces** el modal se cierra retornando a la grilla de materiales intacta, sin alterar la base de datos ni persistir ningún cambio.

### Escenario 4: Validación de obligatoriedad y restricción de tamaño en archivo Excel de exceso
- **Dado que** se encuentra abierto el modal de exceso presupuestal `mdlExcesoPresupuestal`,
- **Cuando** el usuario intenta adjuntar un archivo con extensión no permitida (ej. `.pdf`, `.zip`) o con peso superior a 40 MB,
- **Entonces** el componente `fupEvidenciaExcel` rechaza el archivo emitiendo una alerta visual reactiva,
- **Y** el botón `"¡Sí, generar solicitud!"` permanece deshabilitado hasta que se adjunte un archivo Excel válido ($\le 40$ MB) y se complete el comentario.

### Escenario 5: Cancelación de la solicitud en modal de confirmación estándar
- **Dado que** se encuentra desplegado el modal de confirmación estándar `mdlConfirmacionEstandar`,
- **Cuando** el usuario presiona el botón blanco `"Cerrar"` o la tecla física `ESC`,
- **Entonces** la ventana modal se cierra de inmediato,
- **Y** la grilla de materiales y los campos de cabecera preservan sus valores digitados sin persistir ningún registro en base de datos.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Control Disparador Principal (Pie de Grilla)

| Control UI | Identificador UI | Tipo de Componente | Ubicación / Estilo | Función Operativa |
| :--- | :--- | :--- | :--- | :--- |
| Botón Aceptar | `btnAceptar` | Botón de acción primario | Centrado al pie de la grilla de materiales (`#004f71`) | Dispara la evaluación presupuestal en el backend y deriva al modal correspondiente (Escenario A, B o C). |

### 5.2 Escenario A: Modal de Bloqueo por Exceso Pendiente (`mdlMensajeInformativo`)

| Control UI | Identificador UI | Tipo de Componente | Formato / Texto Oficial TO BE | Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| Diálogo Modal | `mdlMensajeInformativo` | Ventana emergente SweetAlert | Icono circular de admiración naranja (`!`) | Modal bloqueante informativo. |
| Título Modal | `lblTituloInformativo` | Etiqueta de encabezado | **`"Mensaje Informativo"`** | Encabezado estándar. |
| Mensaje Informativo | `lblMensajeInformativo` | Bloque de texto central | **`"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."`** (`MSG-FIJ-647`) | Notificación de bloqueo que sanea la falta ortográfica AS IS (*"debido ah"*). |
| Botón de Cierre | `btnOkInformativo` | Botón primario azul | **`"OK"`** (color `#3085d6`) | Cierra el diálogo y retorna a la grilla sin persistir datos. |

### 5.3 Escenario B: Modal de Exceso Presupuestal / Ampliación de Costo (`mdlExcesoPresupuestal`)

| Control UI | Identificador UI | Tipo de Componente | Formato / Texto Oficial TO BE | Comportamiento y Reglas |
| :--- | :--- | :--- | :--- | :--- |
| Diálogo Modal | `mdlExcesoPresupuestal` | Ventana emergente estructurada | Icono de admiración naranja (`!`) | Contenedor de formalización de ampliación de costo. |
| Título Modal | `lblTituloExceso` | Etiqueta de encabezado | **`"No se puede procesar la solicitud"`** | Encabezado oficial TO BE. |
| Desglose Financiero | `lblDesgloseExceso` | Bloque informativo estructurado | Desglose económico comparativo de 6 líneas con importes monetarios en soles (`S/. #,##0.00`) | Exposición comparativa de: Monto Cotizado, Consumido, Nueva Solicitud y Exceso resultante. |
| Subida de Evidencia | `fupEvidenciaExcel` | Selector de archivo (File Upload) | Etiqueta roja: **`"SUBIR EVIDENCIA EXCESO"`**, botón **`"Elegir archivo"`** | Admite exclusivamente `.xlsx` y `.xls`. Tamaño máximo: **40 MB** (`RN-FIJ-077`). Persiste en S3. |
| Comentario Técnico | `txtComentarioExceso` | Área de texto editable (TextArea) | Fondo amarillo tenue, placeholder: **`"Ingresar comentario..."`** | Justificación técnica obligatoria de la ampliación. |
| Botón Confirmar Exceso | `btnGenerarSolicitudExceso` | Botón de acción primario | **`"¡Sí, generar solicitud!"`** (Azul marino) | Valida archivo y comentario, enviando la solicitud a S3 y base de datos. |
| Botón Cancelar Exceso | `btnCancelarExceso` | Botón secundario | **`"Cancelar"`** (Blanco con borde gris) | Descarta la solicitud de exceso y retorna a la grilla activa. |

### 5.4 Escenario C: Modal de Confirmación Estándar sin Exceso (`mdlConfirmacionEstandar`)

| Control UI | Identificador UI | Tipo de Componente | Formato / Texto Oficial TO BE | Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| Diálogo Modal | `mdlConfirmacionEstandar` | Ventana modal con franja superior | Cabecera roja sólida (`#ff0000`) | Modal de confirmación previa a la persistencia. |
| Título Encabezado | `lblTituloConfirmacion` | Texto blanco destacado | **`"¿Está seguro de realizar esta acción?"`** | Pregunta de advertencia estándar. |
| Subtítulo Explicativo | `lblSubtituloConfirmacion` | Texto descriptivo | **`"Al aceptar, se registrará el formulario."`** | Aclaración del impacto transaccional. |
| Botón Cerrar | `btnCerrarConfirmacion` | Botón secundario | **`"Cerrar"`** (Blanco con borde gris) | Cancela la operación y retorna a la grilla sin cambios. |
| Botón Aceptar | `btnAceptarConfirmacion` | Botón primario | **`"Aceptar"`** (Azul marino `#004f71`) | Confirma el registro transaccional en base de datos. |

### 5.5 Diálogo Unificado de Cierre y Entrega de Código (`mdlCodigoSolicitud`)

| Control UI | Identificador UI | Tipo de Componente | Formato / Texto Oficial TO BE | Comportamiento TO BE |
| :--- | :--- | :--- | :--- | :--- |
| Diálogo Modal | `mdlCodigoSolicitud` | Ventana emergente limpia | Backdrop atenuado con tarjeta central | Presenta el identificador único tras persistencia exitosa. |
| Etiqueta Código | `lblEtiquetaCodigo` | Texto descriptivo | **`"Código de Solicitud:"`** | Identificador de etiqueta unificada. |
| Número Correlativo | `lblNumeroSolicitud` | Badge destacado | Formato numérico oficial (ej. **`"201936029"`**) | Número correlativo unívoco persistido en base de datos. |
| Botón Aceptar y Reset | `btnCerrarCodigo` | Botón primario de cierre | **`"Aceptar"`** (Azul marino) | Cierra el diálogo y dispara el reseteo automático total del formulario (`resetForm()`). |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Montos | Los códigos de ItemPlan, PTR y los montos cotizados originales son inmutables durante toda la evaluación transaccional. |
| `RN-GLO-002` | Segregación SoD / RBAC | La Empresa Colaboradora (`EECC`) genera la solicitud pero no puede auto-aprobarla ni en la bandeja de VR ni en la de excesos. |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden de trabajo debe encontrarse en estado `"Aprobado"` con Vale de Reserva válido de 7 dígitos y pertenecer a la contrata autenticada. |
| `RN-FIJ-076` | Bloqueo Transaccional por Solicitud de Exceso Pendiente | Si la PTR cuenta con una Solicitud de Exceso en estado no validado, el sistema interrumpe el registro desplegando el modal informativo `MSG-FIJ-647`. |
| `RN-FIJ-077` | Generación de Solicitud de Exceso con Sustento Excel de 40 MB y Justificación Técnica | Toda solicitud cuyo nuevo monto supere el monto cotizado inicial de materiales exige generar una Solicitud de Ampliación de Costo con archivo Excel obligatorio ($\le 40$ MB en Amazon S3) y justificación técnica en comentario. |

---

## 7. Catálogo Oficial de Mensajes (SSOT Desduplicada: AS IS vs. TO BE)

| Código Mensaje | Tipo | Texto AS IS (Heredado de Asset con Erratas) | Texto Oficial TO BE (Redacción y Ortografía RAE) | Justificación de Saneamiento |
| :---: | :---: | :--- | :--- | :--- |
| **`MSG-FIJ-647`** | Bloqueo | `"No se pueden aplicar los cambios, debido ah que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."` | **`"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."`** | Corrección de errata gramatical (*"debido ah"* a *"debido a"*), eliminación de coma innecesaria y aplicación de tildes normativas. |
| **`MSG-FIJ-648`** | Advertencia | `"No se pudo procesar la Solicitud / No se puede registrar la po de Material debido ah que excedeen S/.[Monto]... ¿Desea Generar una Solicitud de Ampliacion de Costo de Obra por: S/.[Monto]?"` | **`"No se puede procesar la solicitud: No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Cotizado]. ¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"`** | Normalización de acrónimo (*"po"* a *"PO"*), corrección de agramaticalidad (*"ah que excedeen"* a *"a que excede en"*) y tildes oficiales. |
| **`MSG-FIJ-649`** | Confirmación | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se registrará el formulario"` | **`"¿Está seguro de realizar esta acción? Al aceptar, se registrará el formulario."`** | Uso de mayúsculas y minúsculas normativas y puntuación de cierre de oración. |
| **`MSG-FIJ-650`** | Éxito | Múltiples ventanas redundantes con texto *"Registro realizado, correcto / correcto"* | **`"Operación Exitosa: Se registró la solicitud correctamente. Código de Solicitud: [NRO_SOLICITUD]"`** | Consolidación en un diálogo unificado con entrega del código correlativo y reseteo automático del formulario. |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Grilla Configurada (HU-FIJ-220)"]) --> ClickAceptar["Contrata presiona botón 'Aceptar' al pie de la grilla"]
    ClickAceptar --> EvalBackend["Evaluación Transaccional en Backend"]
    
    EvalBackend --> CheckExcesoPrevio{"¿Tiene Solicitud de Exceso<br/>pendiente de aprobación?<br/>(RN-FIJ-076)"}
    
    CheckExcesoPrevio -- Sí --> ModalBloqueo["Desplegar mdlMensajeInformativo (Escenario A)<br/>MSG-FIJ-647: No se pueden aplicar los cambios..."]
    ModalBloqueo --> ClickOkBloqueo["Usuario presiona 'OK'"]
    ClickOkBloqueo --> RetornoGrilla["Cerrar modal y mantener grilla activa sin persistir"]
    
    CheckExcesoPrevio -- No --> CheckPresupuesto{"¿Nuevo Monto Materiales ><br/>Monto Cotizado Inicial?<br/>(RN-FIJ-077)"}
    
    CheckPresupuesto -- Sí (Supera Presupuesto) --> ModalExceso["Desplegar mdlExcesoPresupuestal (Escenario B)<br/>Mostrar desglose económico y cálculo de exceso"]
    ModalExceso --> UserDecisionExceso{"Acción en Modal Exceso"}
    
    UserDecisionExceso -- Clic en 'Cancelar' --> RetornoGrilla
    
    UserDecisionExceso -- Clic en '¡Sí, generar solicitud!' --> ValidateInputs{"¿Adjuntó Excel (.xlsx/.xls <= 40 MB)<br/>y comentario técnico?"}
    ValidateInputs -- No --> ErrorValidacion["🔴 Alerta reactiva: Archivo y comentario obligatorios"]
    ErrorValidacion --> ModalExceso
    
    ValidateInputs -- Sí --> UploadS3["Subir evidencia a Amazon S3<br/>Registrar Solicitud de Exceso en base de datos"]
    UploadS3 --> ShowCodigoB["Desplegar modal unificado con Código de Solicitud"]
    
    CheckPresupuesto -- No (Dentro de Presupuesto) --> ModalEstandar["Desplegar mdlConfirmacionEstandar (Escenario C)<br/>Cabecera roja: ¿Está seguro de realizar esta acción?"]
    ModalEstandar --> UserDecisionEstandar{"Acción en Confirmación"}
    
    UserDecisionEstandar -- Clic en 'Cerrar' --> RetornoGrilla
    
    UserDecisionEstandar -- Clic en 'Aceptar' --> PersistEstandar["Persistir solicitud en solicitud_vale_reserva<br/>Generar código correlativo oficial"]
    PersistEstandar --> ShowCodigoC["Desplegar modal unificado con Código de Solicitud"]
    
    ShowCodigoB --> ResetForm["Usuario presiona 'Aceptar'<br/>Ejecutar resetForm() integral TO BE"]
    ShowCodigoC --> ResetForm
    ResetForm --> EndFlow(["🟢 Formulario en Estado Inicial Vacío"])
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-219: Consulta de ItemPlan y Autocompletado Logístico     │
│ • Búsqueda reactiva automática sin botón de consulta            │
│ • Selección de PTR aprobada con VR y resolución Centro PR02     │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-220: Grilla de Materiales y Kit Material                 │
│ • Configuración de tipos: Seleccionar, Adicionar, Devolución    │
│ • Cálculo reactivo de sobrante e indicador total: [importe]     │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Clic en botón "Aceptar")
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-221: Evaluación Transaccional y Cierre TO BE             │
│ • Escenario A: Bloqueo informativo por exceso pendiente         │
│ • Escenario B: Modal de ampliación de costo con Excel en S3     │
│ • Escenario C: Confirmación estándar con cabecera roja          │
│ • Cierre unificado con código correlativo y reseteo total       │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Solicitud Generada)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-290 / HU-FIJ-215: Bandeja Solicitud VR / Bandeja Excesos │
│ • Recepción downstream para validación y despacho de materiales │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Escenario A: Solicitud de Exceso Pendiente de Aprobación
Modal informativo que bloquea el registro si la orden cuenta con una solicitud de ampliación de costo previa no validada:

![Mensaje Solicitud de Exceso Pendiente](assets/Mensaje%20solicitud%20de%20exceso%20pendiente.png)

*Figura 1: Diálogo modal SweetAlert con icono central naranja (`!`), título `"Mensaje Informativo"` y notificación de bloqueo preventivo.*

### 10.2 Escenario B: Modal de Exceso Presupuestal y Ampliación de Costo
Modal desplegado cuando la variación excede el presupuesto cotizado, requiriendo evidencia Excel y justificación:

![Mensaje de Generación de Exceso](assets/Mensaje%20de%20generación%20de%20exceso.png)

*Figura 2: Modal con desglose de importes comparativos, subida de evidencia Excel (máx. 40 MB), área de comentario técnico y botones de acción.*

### 10.3 Confirmación Intermedia de Exceso AS IS
Evidencia de la confirmación intermedia con icono de check verde tras enviar la solicitud de exceso:

![Confirmación Generación de Exceso](assets/Mensaje%20de%20confirmación%20generación%20de%20exceso.png)

*Figura 3: Diálogo intermedio AS IS `"Se realizó la operación"` con recomendación de validar información.*

### 10.4 Escenario C: Confirmación Estándar sin Exceso (Cabecera Roja)
Modal con cabecera en rojo brillante desplegado cuando la solicitud no excede el monto cotizado:

![Mensaje de Validación Estándar](assets/Mensaje%20de%20validación.png)

*Figura 4: Ventana modal con cabecera roja `#ff0000`, título `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"` y botones `"Cerrar"` / `"Aceptar"`.*

### 10.5 Confirmación Estándar Intermedia AS IS
Evidencia de confirmación estándar con redacción heredada redundante:

![Mensaje de Confirmación Estándar](assets/Mensaje%20de%20confirmación.png)

*Figura 5: Diálogo intermedio AS IS `"Registro realizado, correcto / correcto"` con check verde.*

### 10.6 Entrega de Código Correlativo de Solicitud
Modal final que exhibe el identificador único generado tras la persistencia en base de datos:

![Código de Solicitud](assets/Mensaje%20Codigo%20de%20solicitud.png)

*Figura 6: Diálogo emergente que exhibe la etiqueta `"código:"` seguido del correlativo generado (ej. `"201936029"`).*

### 10.7 Cálculo Previo en Grilla de Materiales
Estado de la grilla de materiales configurada previo al clic en el botón `"Aceptar"`:

![Cálculo Previo de Grilla](assets/Calculo%20previo.png)

*Figura 7: Partidas configuradas con indicador `"total: 719.36"` antes de la evaluación presupuestal.*
