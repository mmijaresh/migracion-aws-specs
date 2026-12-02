---
id: "HU-FIJ-292"
title: "Especificación Funcional: Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT"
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
  - "RN-FIJ-023"
  - "RN-FIJ-VR-004"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-292 — Especificación Funcional: Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT

> **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-292` |
| **Título Funcional** | Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT |
| **Módulo del Sistema** | Gestión VR / Bandeja Solicitud VR (`/getBandejaSolicitudVr`) |
| **Perfil Responsable (RACI)** | Gestor Especializado de Integratel (TDP) con atribución de `VR ROBOT` (usuarios nominales `JROMERO` y `AROMANI` en línea base AS-IS; rol autorizado en TO-BE) |
| **Permiso de Sistema** | Permiso de Acceso ID `128` + Autorización Especial `RN-FIJ-079` |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-GETBANDEJASOLICITUDVR` ([gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md)) |
| **Historia Precedente** | `HU-FIJ-290` (Consulta y Filtrado Multicriterio en Bandeja Solicitud VR) |
| **Historia Hermana** | `HU-FIJ-291` (Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor Especializado de Integratel (TDP) con atribución autorizada para administrar códigos de Vale de Reserva del robot RPA,  
**QUIERO** accionar el botón secundario `btnEditarVrRobot` sobre una solicitud en la bandeja para abrir el diálogo modal `mdlEditarVrRobot` con el encabezado tricompuesto (`Itemplan, PTR, CODIGO`), digitar el nuevo código `VR ROBOT` bajo validación estricta de exactamente 7 dígitos numéricos, confirmar la advertencia mediante el diálogo con opciones `"SI"` y `"NO"`, y registrar el cambio con notificación de éxito y refresco inmediato en la grilla principal sin recargar la página,  
**PARA** rectificar o alinear oportunamente el Vale de Reserva que el agente automatizado (`RPASAPUSER`) consume al ejecutar transacciones en SAP, resolviendo quiebres de sincronización bajo control estricto de auditoría y segregación de privilegios.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

En la operación cotidiana de Planta Fija, una solicitud de Vale de Reserva derivada al canal automatizado puede presentar divergencias entre el código de reserva originalmente asociado y el código requerido por el robot RPA (`RPASAPUSER`) tras regularizaciones logísticas en SAP.

Para corregir dichos quiebres sin cancelar la solicitud completa ni retrabajar el pedido de la contrata, la consola `/getBandejaSolicitudVr` provee un modal focalizado de edición del campo `VR ROBOT` con tres controles de gobernanza:
1. **Acceso Exclusivo (`RN-FIJ-079`):** Solo los operadores con atribución explícita visualizan el disparador `btnEditarVrRobot` y pueden ejecutar la actualización.
2. **Validación Estricta de Máscara (`RN-FIJ-023`, `RN-FIJ-VR-004`):** El código ingresado debe cumplir exactamente 7 dígitos numéricos (`0-9`), rechazando cualquier valor vacío, alfanumérico, con espacios o longitud distinta.
3. **Doble Confirmación y Refresco en Caliente (`RN-FIJ-VR-005`):** Antes de confirmar la modificación, un diálogo de advertencia exige validación expresa (`"SI"` / `"NO"`), y tras la confirmación actualiza de forma instantánea el valor en la columna `VR ROBOT` de la grilla principal y registra la traza auditable del valor previo y nuevo (`RN-GLO-001`).

---

## 3. Actores, Segregación de Funciones (SoD) y Definición Pendiente

| Actor / Perfil Funcional | Visibilidad de `btnEditarVrRobot` | Ejecución de Actualización `VR ROBOT` | Observación de Gobernanza |
| :--- | :---: | :---: | :--- |
| **Usuario Especial Autorizado (`JROMERO`, `AROMANI` en AS-IS / Rol Autorizado TO-BE)** | Visible | Permitido | Único grupo facultado para sobreescribir el código `VR ROBOT` (`RN-FIJ-079`). |
| **Gestores TDP Estándar (Permiso `128`)** | Oculto | Bloqueado | Solo acceden al botón de gestión de materiales (`HU-FIJ-291`). |
| **Empresas Colaboradoras (EECC)** | Bloqueado (SoD) | Bloqueado (SoD) | Sin acceso al módulo ni a ninguna de sus acciones (`RN-GLO-002`). |

> **Definición de Negocio Pendiente (Integratel / TDP) — `RN-FIJ-079`:** Negocio debe confirmar formalmente si en el entorno TO-BE se preservará una lista blanca nominal exclusiva (`JROMERO`, `AROMANI`) o si el privilegio se gestionará mediante asignación de rol/permiso RBAC al equipo de soporte técnico (`DESPLIEGUE_SOPORTE`).

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Actualización exitosa de `VR ROBOT` con confirmación y refresco en caliente (Happy Path)
- **Dado que** un usuario autorizado (`JROMERO`, `AROMANI` en AS-IS o rol autorizado en TO-BE) acciona `btnEditarVrRobot` sobre la solicitud `"201935466"` en la bandeja (`HU-FIJ-290`),
- **Cuando** se despliega el modal `mdlEditarVrRobot`,
- **Entonces** muestra el encabezado contextual tricompuesto `"Itemplan: 23-4311811784, PTR: 2023-031300728, CODIGO: 201935466"`, la etiqueta `"VR ROBOT"`, el campo editable `txtVrRobot` y los botones `"Aceptar"` y `"Cerrar"`,
- **Cuando** el gestor digita el código de 7 dígitos `"6124350"` en `txtVrRobot` y presiona `"Aceptar"` (`btnAceptarVrRobot`),
- **Entonces** el sistema valida la máscara y despliega el diálogo confirmatorio `mdlConfirmacionVrRobot` con el texto oficial TO-BE: `"¿Está seguro de actualizar el VR de robot? Asegúrese de validar la información."` y botones `"SI"` y `"NO"`,
- **Cuando** el gestor confirma seleccionando `"SI"` (`btnSiActualizarVrRobot`),
- **Entonces** el sistema registra la actualización y su bitácora de auditoría,
- **Y** cierra automáticamente `mdlEditarVrRobot`,
- **Y** despliega el diálogo de éxito `mdlExitoVrRobot` con el mensaje TO-BE `"Se actualizó el código de robot correctamente. El Vale de Reserva del Robot para la Solicitud 201935466 ha sido actualizado a 6124350."` y botón `"OK"`,
- **Y** actualiza en caliente el valor `"6124350"` en la columna `VR ROBOT` de la grilla principal sin recargar la página.

### Escenario 2: Bloqueo por formato inválido o longitud distinta a 7 dígitos (`RN-FIJ-VR-004`)
- **Dado que** el gestor se encuentra en el modal `mdlEditarVrRobot`,
- **Cuando** ingresa un valor vacío, con menos o más de 7 dígitos (ej. `"12345"` o `"12345678"`) o intenta introducir caracteres no numéricos,
- **Y** presiona el botón `"Aceptar"` (`btnAceptarVrRobot`),
- **Entonces** el sistema impide abrir el diálogo de confirmación,
- **Y** presenta la alerta de validación `MSG-FIJ-VR-011`: `"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."`.

### Escenario 3: Cancelación en el diálogo de confirmación mediante `"NO"`
- **Dado que** el gestor digitó `"6124350"` y visualiza el diálogo de confirmación `mdlConfirmacionVrRobot`,
- **Cuando** presiona el botón `"NO"` (`btnNoActualizarVrRobot`),
- **Entonces** el diálogo de advertencia se cierra sin realizar cambios,
- **Y** `mdlEditarVrRobot` permanece abierto conservando el valor `"6124350"` en `txtVrRobot` para permitir su corrección.

### Escenario 4: Descarte desde el botón `"Cerrar"` del modal principal
- **Dado que** el modal `mdlEditarVrRobot` está abierto con un valor digitado,
- **Cuando** el usuario presiona `"Cerrar"` (`btnCerrarVrRobot`),
- **Entonces** el modal se cierra de inmediato sin invocar confirmación ni modificar la fila en la grilla principal.

### Escenario 5: Bloqueo de acceso para usuarios sin atribución especial (`RN-FIJ-079`)
- **Dado que** un gestor estándar con Permiso `128` sin atribución especial consulta `/getBandejaSolicitudVr`,
- **Cuando** examina la columna `ACCIÓN`,
- **Entonces** el botón `btnEditarVrRobot` no se renderiza en la interfaz y cualquier intento directo de ejecución es rechazado por el sistema por insuficiencia de privilegios.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

| Identificador UI | Tipo de Componente | Obligatorio | Formato / Valores | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| `btnEditarVrRobot` | Botón de acción en fila | Sí | Disparador secundario en columna `ACCIÓN` | Exclusivo para usuarios autorizados (`RN-FIJ-079`). Abre `mdlEditarVrRobot`. |
| `mdlEditarVrRobot` | Diálogo modal principal | Sí | Modal bloqueante centrado | Contenedor del formulario de actualización de `VR ROBOT`. |
| `lblEncabezadoVrRobot` | Etiqueta de contexto | Sí | `"Itemplan: [ITEMPLAN], PTR: [PTR], CODIGO: [CODIGO]"` | Encabezado tricompuesto de solo lectura para verificación contextual de la solicitud. |
| `lblTituloVrRobot` | Etiqueta de campo | Sí | `"VR ROBOT"` | Identifica el campo editable de entrada. |
| `txtVrRobot` | Campo de texto numérico | Sí | Exactamente 7 dígitos (`0-9`) | Foco automático al abrir el modal; bloquea letras, espacios y símbolos (`RN-FIJ-VR-004`). |
| `btnAceptarVrRobot` | Botón primario | Sí | Etiqueta `"Aceptar"` | Valida máscara de 7 dígitos; si cumple abre `mdlConfirmacionVrRobot`; si falla emite `MSG-FIJ-VR-011`. |
| `btnCerrarVrRobot` | Botón secundario | Sí | Etiqueta `"Cerrar"` | Descarta cambios y cierra `mdlEditarVrRobot`. |
| `mdlConfirmacionVrRobot` | Diálogo de confirmación | Sí | Texto oficial TO-BE de advertencia | Presenta pregunta confirmatoria con opciones `"SI"` y `"NO"`. |
| `btnSiActualizarVrRobot` | Botón de confirmación | Sí | Etiqueta `"SI"` | Ejecuta la actualización del `VR ROBOT` y cierra ambos modales tras éxito. |
| `btnNoActualizarVrRobot` | Botón de cancelación | Sí | Etiqueta `"NO"` | Cierra solo el diálogo de advertencia y conserva `mdlEditarVrRobot` abierto. |
| `mdlExitoVrRobot` | Diálogo de éxito | Sí | Notificación oficial TO-BE | Confirma la persistencia exitosa del nuevo código y ofrece botón `"OK"`. |
| `btnOkExitoVrRobot` | Botón de cierre de éxito | Sí | Etiqueta `"OK"` | Finaliza la interacción retornando el control a la grilla ya actualizada en caliente. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transaccional Inmutable | Toda modificación de `VR ROBOT` registra usuario autor, marca temporal, valor previo y valor actualizado. |
| `RN-GLO-002` | Segregación SoD | Operación reservada a personal de Integratel (TDP); bloqueo total a contratas colaboradoras (EECC). |
| `RN-FIJ-023` | Formato Oficial de Vale de Reserva | Todo Vale de Reserva debe cumplir estrictamente con 7 dígitos numéricos (`0-9`). |
| `RN-FIJ-VR-004` | Validación Estricta de `VR ROBOT` | Impide valores vacíos, alfanuméricos, especiales o con longitud distinta de 7 dígitos, emitiendo `MSG-FIJ-VR-011`. |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO-BE | Saneamiento ortográfico y gramatical de diálogos de confirmación y éxito respecto a los textos heredados del legacy. |
| `RN-FIJ-079` | Restricción Exclusiva de Visibilidad y Ejecución | En AS-IS restringido nominalmente a `JROMERO` y `AROMANI`; en TO-BE sujeto a gobierno por autorización específica tras definición de negocio. |

---

## 7. Catálogo Oficial de Mensajes (Saneamiento AS-IS vs. TO-BE)

| Código / Evento | Tipo | Texto Literal AS-IS (Evidencias) | Texto Oficial Saneado TO-BE |
| :--- | :---: | :--- | :--- |
| **`MSG-FIJ-VR-011`** (Formato inválido) | Error / Validación | Bloqueo / validación en cliente | `"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."` |
| **`MSG-FIJ-VR-012`** (Confirmación previa) | Advertencia | `"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."` | `"¿Está seguro de actualizar el VR de robot? Asegúrese de validar la información."` |
| **`MSG-FIJ-VR-013`** (Confirmación exitosa) | Éxito | `"Se actualizo codigo de robot correctamente"` / `"correcto"` | `"Se actualizó el código de robot correctamente. El Vale de Reserva del Robot para la Solicitud [CODIGO_SOLICITUD] ha sido actualizado a [VR_ROBOT]."` |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario Especial pulsa btnEditarVrRobot (HU-FIJ-290)"]) --> OpenModal["Abrir mdlEditarVrRobot<br/>Encabezado: Itemplan, PTR, CODIGO + Campo txtVrRobot"]
    OpenModal --> UserAction{"Acción en Modal"}
    
    UserAction -- Clic en 'Cerrar' --> CloseClean["Cerrar modal sin cambios"]
    CloseClean --> EndFlow(["🟢 Retorno a Bandeja Solicitud VR"])
    
    UserAction -- Digita código y pulsa 'Aceptar' --> ValidateMask{"¿Cumple exactamente 7 dígitos<br/>numéricos? (RN-FIJ-VR-004)"}
    
    ValidateMask -- No --> ShowError["🔴 Mostrar MSG-FIJ-VR-011<br/>Bloquear avance a confirmación"]
    ShowError --> OpenModal
    
    ValidateMask -- Sí --> OpenConfirm["Desplegar mdlConfirmacionVrRobot<br/>MSG-FIJ-VR-012: ¿Está seguro de actualizar el VR de robot?"]
    OpenConfirm --> ConfirmChoice{"Respuesta del Gestor"}
    
    ConfirmChoice -- Clic en 'NO' --> OpenModal
    
    ConfirmChoice -- Clic en 'SI' --> PersistVr["Persistir nuevo VR ROBOT y registrar auditoría (RN-GLO-001)"]
    PersistVr --> UpdateGrid["Cerrar mdlEditarVrRobot<br/>Actualizar columna VR ROBOT en caliente en la grilla"]
    UpdateGrid --> ShowSuccess["Desplegar mdlExitoVrRobot (MSG-FIJ-VR-013)<br/>Botón 'OK'"]
    ShowSuccess --> EndFlow
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-290: Consulta y Filtrado en Bandeja Solicitud VR         │
│ • Renderizado condicional de btnEditarVrRobot (RN-FIJ-079)      │
└───────────────────────────────┬─────────────────────────────────┘
                                │ (Clic en btnEditarVrRobot)
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-292: Modal de Captura y Actualización de VR ROBOT        │
│ • Encabezado tricompuesto: Itemplan, PTR, CODIGO                │
│ • Validación de máscara estricta de 7 dígitos (RN-FIJ-VR-004)   │
│ • Doble confirmación (SI / NO) y actualización en caliente      │
└───────────────────────────────┬─────────────────────────────────┘
                                │ (VR ROBOT sincronizado)
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ Robot RPA (RPASAPUSER) / Procesamiento Automatizado SAP ERP     │
│ • Consumo del nuevo VR ROBOT en ejecución automatizada          │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Modal de Captura de `VR ROBOT` (`mdlEditarVrRobot`)
![Modal Editar VR Robot](assets/Edit%20VR%20Robot.png)
*Figura 1: Ventana modal `mdlEditarVrRobot` mostrando encabezado contextual tricompuesto (`Itemplan`, `PTR`, `CODIGO`), campo de entrada `VR ROBOT` y botones `"Aceptar"` y `"Cerrar"`.*

### 10.2 Diálogo de Confirmación Previa (`mdlConfirmacionVrRobot`)
![Diálogo Confirmación VR Robot](assets/Mensaje%20de%20validación.png)
*Figura 2: Diálogo de advertencia previo a la actualización con opciones `"SI"` y `"NO"`.*

### 10.3 Diálogo de Confirmación Exitosa y Refresco de Grilla (`mdlExitoVrRobot`)
![Diálogo Éxito VR Robot](assets/Mensaje%20de%20confirmación.png)
*Figura 3: Diálogo de éxito tras actualizar el código de robot, con el modal principal cerrado y la fila actualizada en segundo plano.*
