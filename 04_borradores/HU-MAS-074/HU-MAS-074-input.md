---
id: "HU-MAS-074"
title: "Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/margen_pep.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-073"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMargenPep"
  permission_db_id: 323
  endpoint: "/addmargenPep"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-074`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-074` (✅ Entregado)
* **Título de la Historia:** Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir un diálogo modal interactivo para ingresar o modificar el importe de Margen de Maniobra de un elemento PEP 1 específico, previsualizando el recálculo dinámico del Saldo Proyectado ($\text{Saldo Disponible SAP} + \text{Margen}$) y confirmando su persistencia en la base de datos (✅ Entregado)
* **Valor / Beneficio (Para):** Flexibilizar de forma gobernada el techo de autorización para obras de capitalización CAPEX ante desviaciones técnicas menores o cotizaciones de emergencia, evitando bloqueos operativos inmediatos en la validación de órdenes de compra (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:margen_pep:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `mdlAddMargenPep` con formulario `frmAddMargenPep`. Máscara monetaria con dos decimales en `txtModalMontoMargen`. Cálculo reactivo instantáneo del saldo proyectado en `lblModalSaldoProyectadoCalculado`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/margen-pep/{idPepBolsa}/margen` (PUT/POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:margen_pep:write')")`. Valida que el monto sea numérico $\ge 0$. Actualiza `margen` en `pep1_margen`, recalculando los saldos proyectados. Responde HTTP 422 Unprocessable Entity ante importes inválidos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando una obra de Más Despliegue requiere ser cotizada o liquidada y el saldo disponible estricto en SAP WBS es ligeramente insuficiente para cubrir la totalidad de partidas, Finanzas autoriza un Margen de Maniobra temporal para viabilizar la compra sin tener que esperar una ampliación presupuestal mayor en SAP ERP.
* **Paso previo en la operación:** Consulta de la grilla de saldos (`HU-MAS-073`) y clic en el icono de acción de margen `icnAccionAsignarMargen`.
* **Paso posterior en la operación:** Disponibilidad inmediata del nuevo saldo proyectado para admitir la aprobación de cotizaciones en `Consulta +Despliegue` o evitar el desvío a quiebres en `Bandeja Validación`.
* **Premisas de Estado:** Registro del PEP 1 existente en `pep1_margen` con conexión activa hacia el dataset de SAP.
* 🚫 **Fuera de Alcance:**
  * Categorización o cambio de tipología del margen (atendido en `HU-MAS-075`).
  * Creación o baja lógica de elementos PEP (atendido en `HU-MAS-050` y `HU-MAS-052`).
  * Modificación de presupuestos operativos OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `lbl`, `txt`, `btn`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlAddMargenPep` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para la asignación/ajuste del margen de maniobra. | Bloquea backdrop; descarte con botón Cancelar o tecla Escape. | ✅ Entregado |
| `frmAddMargenPep` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones del campo monetario. | Inválido hasta que el monto sea numérico y $\ge 0$. | ✅ Entregado |
| `lblModalPep1` | Etiqueta Informativa en Modal | **Sí** | Muestra el código del elemento PEP 1 en configuración. | Formato destacado monospace. | ✅ Entregado |
| `lblModalSaldoDisponibleSap` | Etiqueta Monetaria en Modal | **Sí** | Exhibe el saldo neto disponible reportado por SAP WBS. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `txtModalMontoMargen` | Cuadro de Texto / Input Numérico | **Sí** | Captura el valor del margen de maniobra en Soles (S/). Dispara `input`, `blur`. | Máscara monetaria de 2 decimales; valida que el valor sea numérico $\ge 0$. | ✅ Entregado |
| `lblModalSaldoProyectadoCalculado` | Etiqueta Dinámica en Modal | **Sí** | Exhibe la suma proyectada en tiempo real: $\text{Disponible} + \text{Margen}$. | Recálculo instantáneo reactivo en verde o azul. | ✅ Entregado |
| `dlgConfirmarMargenPep` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita antes de enviar la actualización. | Mensaje `MSG-MAS-CNF-074` con botones "Aceptar" y "Cancelar". | ✅ Entregado |
| `btnGuardarMargenPep` | Botón de Acción Principal | **Sí** | Abre diálogo de confirmación y transmite los datos al backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado. | ✅ Entregado |
| `btnCancelarMargenPep` | Botón de Descarte | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Descarta cambios y restaura la vista de la consola previa. | ✅ Entregado |
| `lblErrorMontoInvalido` | Etiqueta de Error en Modal | **No** | Muestra mensaje de error si el monto no es válido o es negativo. | Texto en color rojo bajo el input (`MSG-MAS-ERR-074`). | ✅ Entregado |
| `spnGuardandoMargenPep` | Indicador de Progreso | **No** | Informa el estado de persistencia asíncrona en base de datos. | Spinner integrado sobre el botón de guardado. | ✅ Entregado |
| `tstResultadoMargenPep` | Notificación Toast | **No** | Feedback visual de confirmación o error en pantalla. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-074`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Margen de Maniobra aplica exclusivamente a elementos de inversión CAPEX (`pep1_margen`). Queda prohibida su aplicación sobre cuentas operativas OPEX. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Techo Proyectado | El motor de autorización presupuestal evalúa: $\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen}$. El monto del margen debe ser un valor $\ge 0$. | Control Financiero Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | Al modificar el margen, el nuevo saldo disponible proyectado entra en vigencia de forma inmediata para el motor de aprobación de obras en Más Despliegue. | Consistencia Transaccional |
| `RN-GLO-001` | Auditoría Inmutable | Toda actualización en `pep1_margen` registra el timestamp del servidor y el usuario ejecutor obtenido del token JWT. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles con scope `mas_despliegue:presupuesto:margen_pep:write`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-074`  
  *Texto oficial:* `"Margen de maniobra registrado exitosamente para el elemento PEP {pep1}."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-074`  
  *Texto oficial:* `"¿Está seguro de asignar un margen de maniobra de S/ {margen} al elemento PEP {pep1}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-MAR-001`: `"Su sesión ha caducado, actualizar la página."`
  * `MSG-MAS-MAR-002`: `"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."`
  * `MSG-MAS-MAR-003`: `"Error al registrar el margen de maniobra."`
  * `MSG-MAS-ERR-074`: `"El monto de margen de maniobra debe ser un valor numérico mayor o igual a cero."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlAddMargenPep` (Diálogo Modal):**
  * *Función Operativa:* Aloja el formulario emergente para captura y recálculo del margen de maniobra.
  * *Evento / Acción Disparadora:* Invocado al pulsar `icnAccionAsignarMargen` en una fila de la grilla principal.
  * *Feedback Visual:* Modal centrado con cabecera dinámica "Asignar Margen de Maniobra - {pep1}".
* **`txtModalMontoMargen` (Input Numérico):**
  * *Función Operativa:* Captura el importe en Soles del margen de tolerancia.
  * *Validación:* Números positivos o cero, formato con dos decimales.
  * *Feedback Visual:* Formato monetario automático con separadores de miles al desenfocar (`blur`).
* **`lblModalSaldoProyectadoCalculado` (Etiqueta de Saldo Proyectado):**
  * *Función Operativa:* Muestra instantáneamente el resultado de sumar el saldo disponible en SAP y el margen ingresado.
  * *Feedback Visual:* Si el total es mayor a cero, texto en verde; si es menor o igual a cero, texto en ámbar.
* **`btnGuardarMargenPep` (Botón de Acción):**
  * *Función Operativa:* Dispara la apertura del diálogo de confirmación `dlgConfirmarMargenPep` y la posterior actualización en base de datos.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Feedback Visual:* Muestra el spinner `spnGuardandoMargenPep` e inhabilita interacciones concurrentes.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal reactivo compacto con sección informativa superior (PEP y Saldo SAP), campo de entrada central para el margen y visualizador de saldo proyectado destacado en la parte inferior.
* **Manejo de Estado Reactivo:** Formulario reactivo `FormBuilder` con Signals para el cálculo reactivo instantáneo del saldo proyectado.
* **Flujo de Interacción:**
  1. El analista pulsa el icono de margen en una fila de `tblSaldosMargenPep` (`HU-MAS-073`).
  2. Se abre `mdlAddMargenPep` precargando el PEP, el saldo disponible SAP y el margen actual.
  3. El usuario escribe el nuevo importe de margen.
  4. La etiqueta `lblModalSaldoProyectadoCalculado` actualiza instantáneamente su valor.
  5. Al hacer clic en "Guardar", se abre el diálogo de confirmación con el mensaje `MSG-MAS-CNF-074`.
  6. Al confirmar, el sistema envía la petición PUT al backend Genesis.
  7. El backend actualiza `pep1_margen`, recalcula los saldos, cierra el modal, muestra el toast de éxito `MSG-MAS-SUC-074` y recarga la grilla principal reflejando los nuevos valores.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-074 @smoke @happy_path
Escenario: Asignación exitosa de nuevo margen de maniobra para elemento PEP 1
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:margen_pep:write" está autenticado
  Y abrió el modal "mdlAddMargenPep" para el PEP "P-2026-001" con saldo disponible SAP de S/ 10,000.00
  Cuando ingresa el monto "5000.00" en "txtModalMontoMargen"
  Entonces el sistema calcula reactivamente el saldo proyectado en "S/ 15,000.00" en "lblModalSaldoProyectadoCalculado"
  Cuando presiona el botón "btnGuardarMargenPep" y confirma el diálogo "dlgConfirmarMargenPep"
  Entonces el sistema persiste el nuevo margen en "pep1_margen"
  Y cierra el modal de margen
  Y despliega la notificación toast de éxito "MSG-MAS-SUC-074"
  Y la grilla principal actualiza la columna MARGEN y DISP. PROYECTADO reflejando los nuevos valores

@HU-MAS-074 @happy_path @update
Escenario: Reducción o puesta a cero del margen de maniobra
  Dado que un elemento PEP cuenta con un margen asignado de S/ 8,000.00
  Cuando el analista abre el modal, ingresa "0.00" en el campo de margen y confirma la operación
  Entonces el sistema actualiza el registro fijando el margen en cero
  Y el saldo proyectado queda igualado al saldo disponible en SAP
  Y emite el mensaje oficial de éxito "MSG-MAS-SUC-074"

@HU-MAS-074 @negative @validation
Escenario: Bloqueo por ingreso de monto negativo o texto inválido
  Dado que el analista tiene abierto el modal "mdlAddMargenPep"
  Cuando ingresa un valor negativo "-2500" o caracteres alfabéticos en "txtModalMontoMargen"
  Entonces el formulario marca el campo como inválido
  Y muestra la alerta reactiva "lblErrorMontoInvalido" con el mensaje oficial "MSG-MAS-ERR-074"
  Y el botón "btnGuardarMargenPep" se mantiene deshabilitado

@HU-MAS-074 @alternative @cancel
Escenario: Cancelación voluntaria del ajuste de margen sin persistir
  Dado que el analista modificó el valor de margen en el modal
  Cuando presiona el botón "btnCancelarMargenPep" o la tecla Escape
  Entonces el diálogo se cierra inmediatamente
  Y la base de datos no sufre alteraciones, preservando el margen previo
```
