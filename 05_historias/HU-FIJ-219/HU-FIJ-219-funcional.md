---
id: "HU-FIJ-219"
title: "Especificación Funcional: Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-212"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-023"
  - "RN-FIJ-074"
  - "RN-FIJ-075"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-219 — Especificación Funcional: Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo

> **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`)  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-219` |
| **Título Funcional** | Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo |
| **Módulo del Sistema** | Gestión VR / Solicitud de Gestión de Vale de Reserva (`getSolicitudVR`) |
| **Perfil Responsable (RACI)** | Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) — Supervisión TDP: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` |
| **Permiso de Sistema** | Permiso de Base de Datos ID `125` (`getSolicitudVR`, Permiso Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-GETSOLICITUDVR` ([gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md)) |
| **Historias Precedentes** | `HU-USR-001` (Autenticación y Perfilamiento), `HU-FIJ-212` (Aprobación y Asignación de VR en CAPEX) |
| **Historias Consecuentes** | `HU-FIJ-220` (Gestión de Grilla de Materiales de Obra) y `HU-FIJ-221` (Validación Presupuestal y Envío de Solicitud) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Ingeniero Residente o Gestor de Materiales de la Empresa Colaboradora (EECC),  
**QUIERO** ingresar el código de ItemPlan asignado en la consola de Solicitud VR (sin requerir presionar ningún botón de búsqueda interactivo, ejecutando el sistema una consulta automática reactiva que valide la existencia de órdenes de materiales aprobadas con Vale de Reserva y compruebe que no existan solicitudes VR previas pendientes de validación), seleccionar la orden correspondiente en el desplegable y visualizar de inmediato los metadatos logísticos autocompletados (Vale de Reserva, EECC, Jefatura, Centro PR02 y Almacén),  
**PARA** certificar la elegibilidad operativa de la orden de trabajo, prevenir solicitudes duplicadas o concurrentes mediante bloqueo preventivo y cargar con precisión los parámetros logísticos oficiales antes de gestionar movimientos de materiales para la obra.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

Cuando una orden de trabajo (PTR/PO) de materiales en Planta Fija se encuentra en ejecución, frecuentemente surgen variaciones técnicas en terreno (ajustes de metrado, requerimientos de tramos adicionales de fibra o devolución de excedentes). Para canalizar formalmente estos ajustes hacia el almacén central de Telefónica, la contrata debe formular una **Solicitud de Vale de Reserva (VR)**.

La consola `/getSolicitudVR` constituye la puerta de entrada operativa:
1. **Consulta Reactiva Sin Botón de Búsqueda:** A diferencia de otras bandejas del sistema, la interfaz no cuenta con un botón interactivo de búsqueda (`btnBuscarItemplan`). Al colocar o digitar el código de ItemPlan en el campo de texto, el sistema activa automáticamente la búsqueda reactiva en backend.
2. **Control Preventivo de No Concurrencia (`RN-FIJ-074`):** Antes de permitir cualquier interacción, el sistema valida si el ItemPlan registra una solicitud de VR previa en estado no validado en la *"Bandeja Solicitud Vale Reserva"*. De existir una solicitud en curso, se interrumpe inmediatamente el flujo desplegando un diálogo modal bloqueante (`mdlAlertaBloqueoVr`) con el mensaje oficial `MSG-FIJ-641`.
3. **Filtro Estricto de Elegibilidad de Órdenes (`RN-FIJ-001`, `RN-FIJ-023`):** Solo son elegibles y se listan en el selector de órdenes aquellas PTRs de materiales que cumplan simultáneamente con:
   - Estado operativo `"Aprobado"` (`estado_po = 3`).
   - Vale de Reserva formalmente asignado de exactamente 7 dígitos numéricos (ej. `6020036`).
4. **Resolución Determinística de Centro y Almacén (`RN-FIJ-075`):** Al seleccionar la orden en el selector, el sistema autocompleta los datos territoriales y logísticos: el Centro logístico se fija determinísticamente en `PR02` y el Almacén se deduce cruzando la Empresa Colaboradora con la Jefatura territorial desde el catálogo maestro (ej. `DOMINION` + `AREQUIPA` $\rightarrow$ Almacén `BD30`).
5. **Apertura Downstream hacia la Grilla de Materiales:** Al completar satisfactoriamente la selección de la orden, emergen los paneles inferiores de la grilla de materiales (`HU-FIJ-220`), permitiendo configurar partidas para adición, modificación o devolución.

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Actores Autorizados y Perfilamiento
El acceso y operación en el módulo de Solicitud VR está regulado por el Permiso de Base de Datos ID `125`:

| Rol / Perfil Funcional | Código / ID | Responsabilidad en la Solicitud VR |
| :--- | :---: | :--- |
| **`TERRITORIO_INGENIERIA_CONTRATAS`** | `127` | **Operador Principal (EECC):** Ingreso del ItemPlan, selección de PTR aprobada y formulación de la solicitud de materiales. |
| **`TERRITORIO_INGENIERIA_GESTOR`** | `145` | **Supervisión TDP:** Consulta, auditoría técnica y seguimiento de las solicitudes formuladas. |
| **`TERRITORIO_PEX_GESTOR`** | `124` | **Gestor de Planta Externa:** Consulta de disponibilidad de materiales y avance de obras PEX. |
| **`TERRITORIO_INGENIERIA_SOPORTE`** | `126` | **Soporte Zonal:** Asistencia técnica y resolución de inconsistencias en catálogos de almacén. |
| **`DESPLIEGUE_SOPORTE`** | `106` | **Soporte Despliegue:** Monitoreo transversal de solicitudes VR en obras de despliegue. |

### 3.2 Segregación de Tenencia Multi-Empresa (ABAC / `RN-GLO-002`)
En cumplimiento de la regla corporativa `RN-GLO-002`:
- **Aislamiento por Contrata:** Los usuarios con perfil contratista (`TERRITORIO_INGENIERIA_CONTRATAS`) solo pueden consultar y formular solicitudes sobre ItemPlans asignados a su propia Empresa Colaboradora.
- **Validación Perimetral:** Si un usuario intenta ingresar un ItemPlan perteneciente a otra contrata, el sistema bloquea la operación emitiendo el mensaje `MSG-GLO-002` y denegando la carga de datos.

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Consulta automática de ItemPlan, selección de PTR y autocompletado logístico (Happy Path)
- **Dado que** un usuario de la Empresa Colaboradora (EECC) con Permiso ID `125` accede a la consola `/getSolicitudVR`,
- **Y** el ItemPlan `"26-7987999620"` pertenece a su contrata `"DOMINION"` y no registra solicitudes VR previas pendientes de atención,
- **Cuando** el usuario ingresa el código `"26-7987999620"` en el campo `"txtItemplan"` sin requerir pulsar ningún botón de búsqueda,
- **Entonces** el sistema ejecuta de forma automática la consulta reactiva en segundo plano,
- **Y** el selector `"cboPtr"` se habilita listando la orden de materiales aprobada `"2026-700100030 (FO)"`,
- **Cuando** el usuario selecciona la orden `"2026-700100030 (FO)"` en `"cboPtr"`,
- **Entonces** el campo `"lblVr"` se autocompleta con el Vale de Reserva `"6020036"`,
- **Y** el campo `"lblEecc"` muestra `"DOMINION"`,
- **Y** el campo `"lblJefatura"` muestra `"AREQUIPA"`,
- **Y** el campo `"lblCentro"` muestra el valor fijo `"PR02"`,
- **Y** el campo `"lblAlmacen"` muestra determinísticamente `"BD30"`,
- **Y** todos los campos autocompletados se presentan en modo solo lectura (`readonly`),
- **Y** se despliega la grilla inferior de materiales para la obra (`HU-FIJ-220`).

### Escenario 2: Bloqueo preventivo por solicitud VR previa pendiente de validación (RN-FIJ-074)
- **Dado que** el ItemPlan `"26-7987999620"` posee una solicitud previa de VR en estado no validado en la `"Bandeja Solicitud Vale Reserva"`,
- **Cuando** el usuario ingresa el código `"26-7987999620"` en `"txtItemplan"`,
- **Entonces** el sistema detecta de forma automática la existencia del trámite pendiente,
- **Y** bloquea inmediatamente la continuidad del flujo sin requerir presionar ningún botón,
- **Y** despliega la ventana modal de advertencia `"mdlAlertaBloqueoVr"` con el mensaje exacto `"MSG-FIJ-641"`: `'TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA".'`,
- **Cuando** el usuario hace clic en el botón `"btnOkAlerta"`,
- **Entonces** se cierra la ventana modal manteniendo el foco en `"txtItemplan"`,
- **Y** el selector `"cboPtr"` permanece limpio y la grilla de materiales deshabilitada.

### Escenario 3: Notificación informativa ante ItemPlan sin PTRs aprobadas con Vale de Reserva
- **Dado que** el ItemPlan `"26-1122334455"` no registra órdenes de trabajo de materiales en estado `"Aprobado"` con VR de 7 dígitos,
- **Cuando** el usuario ingresa el código `"26-1122334455"` en `"txtItemplan"`,
- **Entonces** el selector `"cboPtr"` permanece deshabilitado mostrando el texto `"Seleccionar Ptr"`,
- **Y** el sistema emite la notificación informativa `"MSG-FIJ-642"`: `"El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."`,
- **Y** los campos `"lblVr"`, `"lblEecc"`, `"lblJefatura"`, `"lblCentro"` y `"lblAlmacen"` permanecen en blanco.

### Escenario 4: Limpieza reactiva instantánea al borrar el código de ItemPlan
- **Dado que** la cabecera operativa muestra los datos logísticos de la orden `"2026-700100030 (FO)"` y su VR `"6020036"`,
- **Cuando** el usuario borra o limpia el valor del campo `"txtItemplan"`,
- **Entonces** los campos `"lblVr"`, `"lblEecc"`, `"lblJefatura"`, `"lblCentro"`, `"lblAlmacen"` y el selector `"cboPtr"` se limpian y deshabilitan de forma reactiva instantánea,
- **Y** la grilla inferior de materiales se oculta inmediatamente liberando el estado de la vista.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Panel Superior de Cabecera Logística (`pnlCabeceraLogistica`)

| Control UI | Tipo de Componente | Obligatorio | Formato / Valores | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- | :--- |
| `txtItemplan` | Cuadro de texto / Input | **Sí** | Alfanumérico (ej. `26-7987999620`) | **Sin botón de búsqueda interactivo**. Dispara la consulta automática reactiva al completar el código (`onInput` con debounce o `onBlur`/`Enter`). |
| `cboPtr` | Selector desplegable | **Sí** | Código PTR y Área: `AAAA-NNNNNNNNN (ESP)` | Se puebla reactivamente con las órdenes en estado `"Aprobado"` con VR de 7 dígitos (ej. `2026-700100030 (FO)`). Valor inicial: `"Seleccionar Ptr"`. |
| `lblVr` | Campo de salida / Readonly | **Sí** | Numérico de 7 dígitos (ej. `6020036`) | Se autocompleta inmediatamente al seleccionar la orden en `cboPtr`. Inmutable. |
| `lblEecc` | Campo de salida / Readonly | **Sí** | Razón social (ej. `DOMINION`) | Razón social de la contrata asociada al ItemPlan. Inmutable. |
| `lblJefatura` | Campo de salida / Readonly | **Sí** | Nombre de jefatura (ej. `AREQUIPA`) | Demarcación territorial técnica del proyecto. Inmutable. |
| `lblCentro` | Campo de salida / Readonly | **Sí** | Valor fijo determinístico: **`PR02`** | Centro logístico oficial de Planta Fija (`RN-FIJ-075`). Inmutable. |
| `lblAlmacen` | Campo de salida / Readonly | **Sí** | Código alfanumérico (ej. `BD30`) | Almacén asignado determinísticamente cruzando EECC y Jefatura bajo Centro PR02 (`RN-FIJ-075`). Inmutable. |

### 5.2 Componentes Modales de Alerta Preventiva

| Control UI | Tipo de Componente | Formato / Texto Exacto | Función Operativa |
| :--- | :--- | :--- | :--- |
| `mdlAlertaBloqueoVr` | Diálogo modal emergente | SweetAlert con fondo bloqueante | Desplegado cuando el ItemPlan tiene una solicitud VR pendiente de atención en bandeja. |
| `lblTextoAlerta` | Etiqueta de texto | **`"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN \"BANDEJA SOLICITUD VALE RESERVA\"."`** | Texto literal de alerta bloqueante (`MSG-FIJ-641`). |
| `btnOkAlerta` | Botón primario de cierre | **`"OK"`** (Color azul corporativo) | Cierra el diálogo modal y restituye el foco en `txtItemplan`. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan, PTR/PO y Vale de Reserva son inmutables durante toda la interacción de consulta y autocompletado logístico. |
| `RN-GLO-002` | Segregación de Funciones y Tenencia (ABAC) | La contrata EECC solo puede consultar y operar ItemPlans asignados a su razón social. Intento de consulta de obras ajenas genera bloqueo inmediato. |
| `RN-FIJ-001` | Validación de Itemplan y Estado Aprobado | El ItemPlan debe existir y la orden de materiales debe encontrarse formalmente en estado `"Aprobado"` (`estado_po = 3`). |
| `RN-FIJ-023` | Precondición de Vale de Reserva de 7 Dígitos | La PTR de materiales debe contar con un código de Vale de Reserva válido de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). |
| `RN-FIJ-074` | No Concurrencia de Solicitudes VR Pendientes | Si el ItemPlan o PTR registra una solicitud VR previa en estado no validado en *"Bandeja Solicitud Vale Reserva"*, se bloquea la carga desplegando `MSG-FIJ-641`. |
| `RN-FIJ-075` | Resolución Determinística de Centro y Almacén | El Centro logístico se fija mandatoriamente en `PR02`. El Almacén se deduce cruzando la contrata (EECC) y la Jefatura territorial desde el Catálogo Maestro de Almacenes. |

---

## 7. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-641` | Bloqueo / Advertencia | **`"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN \"BANDEJA SOLICITUD VALE RESERVA\"."`** | Modal `mdlAlertaBloqueoVr` al detectar solicitud VR previa en curso (`RN-FIJ-074`). |
| `MSG-FIJ-642` | Informativo | *"El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."* | Notificación emitida cuando el ItemPlan no posee órdenes elegibles con VR. |
| `MSG-GLO-002` | Seguridad | *"Acceso no autorizado: No cuenta con permisos para operar solicitudes de Vale de Reserva sobre este ItemPlan."* | Bloqueo perimetral por violación de tenencia EECC (`RN-GLO-002`). |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario EECC ingresa a /getSolicitudVR"]) --> InputItemPlan["Digita código de ItemPlan en txtItemplan<br/>(Sin requerir botón de búsqueda)"]
    InputItemPlan --> CheckTenant{"¿ItemPlan pertenece a la EECC?<br/>(RN-GLO-002 / ABAC)"}
    
    CheckTenant -- No --> BlockTenant["🔴 MSG-GLO-002: Acceso Denegado<br/>Bloqueo de consulta"]
    
    CheckTenant -- Sí --> QueryBackend["Búsqueda reactiva automática en backend"]
    QueryBackend --> CheckPendingVR{"¿Tiene solicitud VR pendiente en bandeja?<br/>(RN-FIJ-074)"}
    
    CheckPendingVR -- Sí --> ShowLockModal["Desplegar Modal mdlAlertaBloqueoVr<br/>MSG-FIJ-641: TIENE SOLICITUD PENDIENTE DE VALIDACIÓN"]
    ShowLockModal --> ClickOkLock["Usuario presiona botón 'OK'"]
    ClickOkLock --> ResetFocus["Cierra modal y mantiene foco en txtItemplan<br/>Grilla deshabilitada"]
    
    CheckPendingVR -- No --> CheckPtrEligible{"¿Existen PTRs de materiales en estado 'Aprobado'<br/>con VR de 7 dígitos? (RN-FIJ-001, RN-FIJ-023)"}
    
    CheckPtrEligible -- No --> ShowNoPtr["Notificación informativa: MSG-FIJ-642<br/>cboPtr permanece inactivo"]
    
    CheckPtrEligible -- Sí --> PopulatePtr["Poblar desplegable cboPtr con órdenes elegibles<br/>ej. 2026-700100030 (FO)"]
    PopulatePtr --> SelectPtr["Usuario selecciona orden en cboPtr"]
    
    SelectPtr --> AutoComplete["Autocompletar en modo solo lectura:<br/>- lblVr = 6020036<br/>- lblEecc = DOMINION<br/>- lblJefatura = AREQUIPA<br/>- lblCentro = PR02 (RN-FIJ-075)<br/>- lblAlmacen = BD30 (RN-FIJ-075)"]
    
    AutoComplete --> EnableMaterialGrid["Desplegar grilla inferior de materiales (HU-FIJ-220)<br/>Habilitar botón 'nuevo material'"]
    EnableMaterialGrid --> EndFlow(["🟢 Cabecera Lista para Gestión de Materiales"])
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-212 / HU-FIJ-214: Aprobación CAPEX con Asignación de VR  │
│ • La orden de materiales cuenta con estado "Aprobado" y VR      │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-219: Consulta de ItemPlan y Autocompletado Logístico     │
│ • Consulta reactiva sin botón de búsqueda                       │
│ • Bloqueo preventivo ante solicitudes VR pendientes (RN-FIJ-074)│
│ • Selección de PTR aprobada y autocompletado PR02 / Almacén     │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Selección exitosa de PTR)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-220: Grilla de Materiales de Obra y Selección Movimiento │
│ • Despliegue de 8 columnas operativas de materiales             │
│ • Acciones: Adicionar, Modificar, Devolver y "nuevo material"   │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼ (Confirmación y Envío)
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-221: Validación Exceso Presupuestal y Envío Solicitud VR │
│ • Control presupuestal de exceso (carga evidencias hasta 40 MB) │
│ • Emisión formal de la solicitud hacia la bandeja de validación │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Estructura de Cabecera y Ausencia de Botón de Búsqueda
La siguiente captura corrobora el diseño en dos filas de la cabecera operativa y la ausencia absoluta de botones para buscar Itemplan:

![Cabecera Logística y Ausencia de Botón de Búsqueda](assets/Filtros.png)

*Figura 1: Cabecera bajo el título `"SOLICITUD VR"` con campos `Itemplan`, `PTR` (`"Seleccionar Ptr"`), `VR`, `EECC`, `Jefatura`, `Centro` y `Almacen`. Se verifica que no existe botón de búsqueda de Itemplan.*

### 10.2 Modal de Bloqueo Preventivo por Solicitud VR Pendiente
La siguiente evidencia ilustra el diálogo modal emergente de bloqueo ante solicitudes previas en curso:

![Modal de Alerta Bloqueo Preventivo](assets/Mensaje%20de%20solicitud%20pendiente.png)

*Figura 2: Diálogo modal bloqueante (`mdlAlertaBloqueoVr`) con el texto exacto `"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN \"BANDEJA SOLICITUD VALE RESERVA\"."` y botón `"OK"`.*

### 10.3 Carga Automática de Datos Logísticos y Grilla de Materiales
Las siguientes evidencias muestran los metadatos autocompletados tras seleccionar la PTR aprobada y el despliegue de materiales para la obra:

![Metadatos Autocompletados y Tabla Parte 1](assets/Tabla%20materiales%20-%20part1.png)

*Figura 3: Datos reales autocompletados: Itemplan `26-7987999620`, PTR `2026-700100030 (FO)`, VR `6020036`, EECC `DOMINION`, Jefatura `AREQUIPA`, Centro `PR02`, Almacén `BD30` y despliegue de las 8 columnas de materiales.*

![Tabla de Materiales Parte 2 y Botón Aceptar](assets/Tabla%20materiales%20-%20part2.png)

*Figura 4: Continuidad de la grilla de materiales y botón `"Aceptar"` en la base del formulario.*
