---
id: "HU-FIJ-218"
title: "Especificación Funcional: Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-217"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-025"
  - "RN-FIJ-057"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-218 — Especificación Funcional: Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream

> **Módulo:** HubLean → Gestión VR → Bandeja de Pre-Aprobación (`/preAprob`)  
> **Flujo Origen:** `FL-FIJ-RT-PREAPROB`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-218` |
| **Título Funcional** | Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream |
| **Módulo del Sistema** | Gestión VR / Bandeja de Pre-Aprobación de Materiales (`/preAprob`) |
| **Perfil Responsable (RACI)** | Gestor de Integratel (TDP) — Roles: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`, `GESTOR DE OBRA`, `CAP` |
| **Permiso de Sistema** | Permiso de Base de Datos ID `12` (`Bandeja Pre Aprob`, Permiso Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-PREAPROB` ([gestion_vr-bandeja_pre_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md)) |
| **Historia Precedente** | `HU-FIJ-217` (Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación) |
| **Historias Consecuentes** | `HU-FIJ-211` / `HU-FIJ-213` (Bandeja de Aprobación CAPEX en `/liqui` y Asignación de Vale de Reserva) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor de Integratel (TDP) de Territorio e Ingeniería de Planta Fija,  
**QUIERO** hacer clic en el botón circular con check de una orden de trabajo de materiales en la grilla de `/preAprob`, visualizar el diálogo modal de advertencia ("Esta seguro de actualizar el estado a Preaprobado?"), confirmar la acción presionando "Si, actualizar estado!", y ejecutar la transacción atómica que eleva el estado a "PRE-APROBADO", dispara automáticamente la reasignación de Elemento PEP 2 y Grafo SAP, reserva el presupuesto de materiales y registra el cambio en la bitácora inmutable de la orden, visualizando el modal de éxito ("Operacion Exitosa.") con botón "OK",  
**PARA** certificar técnica y presupuestalmente la orden de materiales, garantizando que satisfaga de inmediato la triple condición obligatoria de visibilidad para transicionar aguas abajo hacia la Bandeja de Aprobación CAPEX (`/liqui`), donde el gestor procederá con la asignación formal del Vale de Reserva de 7 dígitos.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

En el ciclo de vida de las Peticiones de Trabajo (PO/PTR) de materiales en Planta Fija, existen órdenes que no logran la imputación presupuestal completa durante su formulación inicial o que experimentan rezago contable, quedando retenidas sin Elemento PEP o sin Grafo de operaciones asignados en SAP.

La **Pre-Aprobación Transaccional** constituye el mecanismo formal de desbloqueo:
1. **Doble Diálogo Modal de Seguridad:** La operación cuenta con una compuerta humana consciente en dos fases (Advertencia previa con confirmación explícita y posterior diálogo de éxito con botón OK), impidiendo mutaciones accidentales.
2. **Mutación y Re-enrutamiento Financiero Automático:** Al confirmar la acción, el sistema transiciona el estado operativo de la orden a **"PRE-APROBADO"** y dispara de forma automatizada la reasignación de:
   - **Elemento PEP 2:** Estructura de imputación contable y financiera de segundo nivel.
   - **Grafo de Operaciones SAP:** Red de actividades y programación logística requerida por el ERP central.
   - **Carga y Reserva Presupuestal:** Verificación e imputación del importe valorizado de materiales.
3. **Registro Inmutable en el Historial de la Orden:** Toda pre-aprobación estampa de inmediato un asiento formal en el historial de estados de la orden, exponiendo el estado `"PRE-APROBADO"`, la fecha y hora exacta del servidor y el usuario responsable en sesión (ej. `"HUBLEAN SOPORTE"`).
4. **Habilitación Inmediata Downstream (Triple Condición CAPEX):** Al consolidar la pre-aprobación, la orden cumple de forma simultánea con:
   - `PEP 2 asociada`
   - `Grafo SAP asociado`
   - `Estado: "Pre-aprobado"`
   
   Con ello, la orden desaparece reactivamente de la bandeja `/preAprob` y se vuelve visible automáticamente en la [Bandeja de Aprobación CAPEX](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md) (`/liqui`), lista para que el Gestor TDP le asigne el Vale de Reserva de 7 dígitos (`HU-FIJ-213`, `HU-FIJ-214`).

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Actores Autorizados (Gestión Exclusiva TDP)
La confirmación de la pre-aprobación está restringida exclusivamente a operadores humanos autorizados de Telefónica del Perú / Integratel con el Permiso de Sistema ID `12`:

| Rol / Perfil Funcional | Código / ID | Responsabilidad en la Pre-Aprobación |
| :--- | :---: | :--- |
| **`TERRITORIO_INGENIERIA_GESTOR`** | `145` | **Operador Principal:** Evaluación técnica, validación de importes y confirmación de la pre-aprobación. |
| **`TERRITORIO_INGENIERIA_SOPORTE`** | `126` | **Soporte Zonal:** Resolución de órdenes con quiebre de pre-aprobación en provincias y Lima. |
| **`DESPLIEGUE_SOPORTE`** | `106` | **Soporte Despliegue:** Monitoreo y pre-aprobación de paquetes de órdenes de materiales sin grafo asignado. |
| **`TI_SOPORTE`** | `149` | **Soporte de Sistemas:** Atención técnica ante incidencias en la integración con SAP. |
| **`ADMINISTRADOR`** | `4` | **Gobierno Global:** Supervisión transversal y auditoría de transacciones. |
| **`GESTOR DE OBRA`** | `92` | **Gestor de Campo:** Pre-aprobación de órdenes prioritarias para continuidad de obras. |
| **`CAP`** | `45` | **Control Presupuestal:** Verificación de bolsas presupuestales previas a la imputación. |

### 3.2 Segregación de Funciones Estricta (SoD) con Empresas Colaboradoras
Conforme a `RN-GLO-002` y la regla de segregación `SOD-FIJ-001`:
- **Bloqueo a Contratas:** Ningún usuario perteneciente a contratas (`JEFE DE OBRA EECC`, `TECNICO EECC`, `CONSULTOR COTIZACIONES`) puede pre-aprobar órdenes de materiales.
- **Respuesta Perimetral:** Cualquier intento de invocar la acción transaccional sin los privilegios requeridos es rechazado de inmediato con el mensaje `MSG-FIJ-632`.

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Flujo completo de pre-aprobación exitosa y habilitación downstream (Happy Path)
- **Dado que** un Gestor de Integratel autenticado con Permiso ID `12` visualiza la orden de materiales `"2020-011301193"` (ItemPlan `"19-0111100492"`) en estado `"Pendiente"` en la grilla `/preAprob`,
- **Cuando** hace clic sobre el botón circular con check de la primera columna (`ACCIÓN`),
- **Entonces** se despliega el diálogo modal de advertencia `mdlConfirmacionPreAprob` con icono de admiración en círculo naranja, mostrando el título `"Esta seguro de actualizar el estado a Preaprobado?"`, el subtítulo `"Asegurese de validar la informacion seleccionada!"` y los botones `"Si, actualizar estado!"` y `"Cancel"`,
- **Cuando** el gestor hace clic en el botón primario `"Si, actualizar estado!"`,
- **Entonces** el sistema ejecuta la transacción atómica,
- **Y** transiciona el estado operativo de la orden a `"PRE-APROBADO"`,
- **Y** reasigna automáticamente el Elemento PEP 2 y el Grafo SAP a la orden de trabajo,
- **Y** reserva el presupuesto de materiales correspondiente,
- **Y** registra el asiento inmutable en el historial de estados de la orden con el estado `"PRE-APROBADO"`, la marca temporal del servidor y el usuario en sesión,
- **Y** despliega el modal de éxito `mdlExitoPreAprob` con icono de check verde, el mensaje exacto `"Operacion Exitosa."` y el botón `"OK"`,
- **Cuando** el gestor presiona el botón `"OK"`,
- **Entonces** el modal se cierra fluidamente,
- **Y** la fila de la orden pre-aprobada se remueve de forma reactiva de la grilla de `/preAprob`,
- **Y** la orden queda inmediatamente visible y habilitada en la Bandeja de Aprobación CAPEX (`/liqui`) para asignación de Vale de Reserva.

### Escenario 2: Cancelación voluntaria en el diálogo modal de advertencia
- **Dado que** el gestor tiene desplegado el diálogo modal de advertencia `mdlConfirmacionPreAprob`,
- **Cuando** presiona el botón secundario `"Cancel"` o pulsa la tecla física `ESC`,
- **Entonces** el diálogo modal se cierra de forma inmediata sin realizar ninguna modificación,
- **Y** la orden permanece en su estado original `"Pendiente"` en la grilla `/preAprob`,
- **Y** no se realiza ningún registro en la bitácora de auditoría.

### Escenario 3: Verificación de trazabilidad e historial de auditoría de la orden
- **Dado que** la orden de materiales fue pre-aprobada exitosamente por el usuario `"HUBLEAN SOPORTE"`,
- **Cuando** un usuario auditor consulta la tabla de historial de estados de dicha orden (`tblHistorialEstadoPo`),
- **Entonces** la tabla refleja un nuevo registro inmutable conteniendo:
  - `ESTADO`: `"PRE-APROBADO"`.
  - `FECHA`: Timestamp exacto del servidor (formato `YYYY-MM-DD HH:mm:ss`).
  - `USUARIO`: Identificador o nombre del operador (ej. `"HUBLEAN SOPORTE"`).

### Escenario 4: Manejo de falla e inconsistencia en la asignación de Grafo SAP
- **Dado que** el gestor confirma la pre-aprobación en el modal,
- **Cuando** el motor de integración SAP reporta un fallo de conexión o imposibilidad de asignar el Grafo técnico,
- **Entonces** el sistema aborta la transacción y ejecuta una reversión total (rollback),
- **Y** la orden mantiene su estado original sin cambios en la estructura contable,
- **Y** despliega una notificación de error con el mensaje oficial `MSG-FIJ-634`: `"Error al asociar Grafo"`.

---

## 5. Especificación Detallada de Controles y Reglas de Interfaz

### 5.1 Componentes del Modal de Advertencia (Paso 1: `mdlConfirmacionPreAprob`)

| Control UI | Tipo de Componente | Formato / Texto Exacto | Función Operativa |
| :--- | :--- | :--- | :--- |
| `btnAccionPreAprobar` | Botón interactivo de fila | Icono circular con check | Ubicado en la columna 1 de la grilla `/preAprob`. Captura los datos de la orden y abre el diálogo modal. |
| `mdlConfirmacionPreAprob` | Ventana modal emergente | SweetAlert con fondo atenuado | Bloquea la interacción con la pantalla de fondo mientras espera la decisión del usuario. |
| `lblIconoAdvertencia` | Icono gráfico | Signo de admiración (`!`) en círculo naranja | Alerta visual de criticidad operativa. |
| `lblTituloAdvertencia` | Etiqueta de texto | **`"Esta seguro de actualizar el estado a Preaprobado?"`** | Rótulo principal del diálogo modal. |
| `lblSubtituloAdvertencia` | Etiqueta de texto | **`"Asegurese de validar la informacion seleccionada!"`** | Advertencia secundaria orientada a validar la selección antes de confirmar. |
| `btnCancelarPreAprob` | Botón de acción secundario | **`"Cancel"`** (estilo blanco con borde gris) | Descarta la operación y cierra el diálogo sin efectuar alteraciones. |
| `btnConfirmarPreAprob` | Botón de acción primario | **`"Si, actualizar estado!"`** (color azul marino `#0b4369`) | Confirma la pre-aprobación e inicia el procesamiento transaccional en backend. |
| `spnPreAprobacion` | Indicador de progreso | Spinner animado superpuesto | Inhabilita los botones del modal para prevenir peticiones duplicadas durante el procesamiento. |

### 5.2 Componentes del Modal de Confirmación de Éxito (Paso 2: `mdlExitoPreAprob`)

| Control UI | Tipo de Componente | Formato / Texto Exacto | Función Operativa |
| :--- | :--- | :--- | :--- |
| `mdlExitoPreAprob` | Ventana modal emergente | SweetAlert centrado | Desplegado únicamente tras recibir respuesta exitosa del backend. |
| `lblIconoExito` | Icono gráfico | Check (`✓`) en círculo verde | Indicador visual de confirmación satisfactoria. |
| `lblMensajeExito` | Etiqueta de texto | **`"Operacion Exitosa."`** (`MSG-FIJ-636`) | Mensaje oficial literal (concluido con punto). |
| `btnOkExito` | Botón de acción único | **`"OK"`** (color azul corporativo `#3085d6`) | Cierra el diálogo modal y desencadena la remoción reactiva de la fila en la grilla. |

### 5.3 Componentes del Historial de Estados de la PO (`tblHistorialEstadoPo`)

| Columna / Control | Formato de Visualización | Ejemplo de Dato | Regla de Presentación |
| :--- | :--- | :--- | :--- |
| `lblColEstado` | Texto en mayúsculas | **`"PRE-APROBADO"`** | Muestra el estado operativo formal alcanzado. Inmutable. |
| `lblColFecha` | Fecha y hora | `2026-11-26 16:41:25` | Marca temporal oficial registrada por el servidor. |
| `lblColUsuario` | Texto alfanumérico | `"HUBLEAN SOPORTE"` | Identificador del usuario autenticado que ejecutó la transacción. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Claves Maestras | Los códigos identificadores de la orden de compra (`PO`), `ItemPlan` y datos de cabecera son estrictamente inmutables durante toda la transacción de pre-aprobación. |
| `RN-GLO-002` | Segregación de Funciones (SoD) | La pre-aprobación de materiales es una atribución exclusiva de colaboradores autorizados de Telefónica (Permiso ID `12`). Las empresas contratistas tienen bloqueo perimetral total (`SOD-FIJ-001`). |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden PTR/PO debe encontrarse en estado susceptible de pre-aprobación (órdenes ya liquidadas, canceladas o aprobadas son excluidas) y pertenecer a un ItemPlan en **cualquier estado operativo que no sea posterior a `"En Obra"`** (el estado `"En Aprobación"` no es obligatorio; al pasar a `"Pre-Liquidado"` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación). No confundir el estado de la PTR/PO con el estado del ItemPlan. |
| `RN-FIJ-005` | Verificación Presupuestal de Materiales | La pre-aprobación ejecuta la reserva formal del importe de materiales en la bolsa presupuestal asignada al proyecto. |
| `RN-FIJ-025` | Auditoría y Trazabilidad Transaccional PO | Es mandatorio asentar un registro inmutable en la bitácora de la orden, almacenando identificador, estado `"PRE-APROBADO"`, marca temporal y usuario en sesión. |
| `RN-FIJ-057` | Control de Imputación Presupuestal por PEP 2 y Grafo | La pre-aprobación dispara obligatoriamente la reasignación de Elemento PEP 2 y Grafo SAP para completar la estructura técnica requerida por el ERP central. |

---

## 7. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-636` | Éxito | **`"Operacion Exitosa."`** | Desplegado en el modal de confirmación `mdlExitoPreAprob` tras completar la transacción. |
| `MSG-FIJ-634` | Error | **`"Error al asociar Grafo"`** | Desplegado en notificación flotante cuando el motor de grafos SAP rechaza o no encuentra imputación técnica. |
| `MSG-FIJ-631` | Advertencia | *"Su sesión ha caducado, actualizar la página"* | Notificación emitida si la sesión del operador expira antes de confirmar el diálogo modal. |
| `MSG-FIJ-632` | Seguridad | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."* | Emitido si un usuario sin atribuciones intenta forzar la invocación transaccional. |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario en /preAprob"]) --> ClickPreAprob["Clic en botón circular con check de la PO"]
    ClickPreAprob --> CheckPermiso{"¿Cuenta con Permiso DB ID 12?<br/>(RN-GLO-002 / SoD)"}
    
    CheckPermiso -- No (EECC o No Autorizado) --> BlockSecurity["🔴 MSG-FIJ-632: Acceso Denegado<br/>Bloqueo transaccional perimetral"]
    
    CheckPermiso -- Sí --> OpenModalWarning["Desplegar Modal de Advertencia (mdlConfirmacionPreAprob)<br/>- Título: 'Esta seguro de actualizar el estado a Preaprobado?'<br/>- Subtítulo: 'Asegurese de validar la informacion seleccionada!'"]
    
    OpenModalWarning --> UserDecision{"Decisión del Gestor TDP"}
    
    UserDecision -- Clic en 'Cancel' o Tecla ESC --> CloseNoChange["Cerrar diálogo modal<br/>Sin cambios en datos ni bitácora"]
    CloseNoChange --> ReturnGrid(["🟢 Retorno a grilla /preAprob"])
    
    UserDecision -- Clic en 'Si, actualizar estado!' --> StartTx["Activar spinner y bloquear controles<br/>Invocar transacción en backend"]
    
    StartTx --> ProcessBackend{"Procesamiento Backend Atómico"}
    
    ProcessBackend -- Falla en Grafo / SAP --> RollbackTx["Ejecutar reversión total (Rollback)<br/>Preservar estado original"]
    RollbackTx --> ShowError["🔴 Notificación flotante: MSG-FIJ-634<br/>'Error al asociar Grafo'"]
    ShowError --> ReturnGrid
    
    ProcessBackend -- Éxito Total --> CommitTx["1. Mutar estado de PO a 'PRE-APROBADO'<br/>2. Reasignar Elemento PEP 2 y Grafo SAP<br/>3. Reservar presupuesto de materiales<br/>4. Estampar asiento inmutable en historial de estados"]
    
    CommitTx --> OpenModalSuccess["Desplegar Modal de Éxito (mdlExitoPreAprob)<br/>- Icono: Check verde<br/>- Mensaje: 'Operacion Exitosa.'<br/>- Botón: 'OK'"]
    
    OpenModalSuccess --> ClickOk["Gestor presiona botón 'OK'"]
    ClickOk --> CloseSuccessModal["Cerrar diálogo emergente"]
    CloseSuccessModal --> RemoveRow["Remover reactivamente la fila de /preAprob"]
    RemoveRow --> EnableDownstream["Habilitar orden en Bandeja CAPEX (/liqui)<br/>Triple condición de visibilidad cumplida"]
    EnableDownstream --> EndFlow(["🟢 Orden Lista para Asignación de Vale de Reserva"])
```

---

## 9. Interacción con Historias Hermanas y Habilitación Downstream

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-217: Consulta y Filtrado en Bandeja de Pre-Aprobación    │
│ • Gestor localiza la orden pendiente en grilla de 14 columnas   │
│ • Clic en botón circular con check de la columna 1              │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼ (Disparo de Diálogo Modal)
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-218: Pre-Aprobación Transaccional y Reasignación SAP     │
│ • Modal de Advertencia: "¿Esta seguro de actualizar el estado?" │
│ • Confirmación "Si, actualizar estado!"                         │
│ • Mutación de estado de PO a "PRE-APROBADO"                     │
│ • Reasignación automática de Elemento PEP 2 y Grafo SAP         │
│ • Reserva presupuestal e inserción inmutable en bitácora        │
│ • Modal de Éxito: "Operacion Exitosa." y botón "OK"             │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼ (Triple Condición Obligatoria Cumplida)
                                 │ 1. PEP 2 asignada
                                 │ 2. Grafo SAP asignado
                                 │ 3. Estado: "Pre-aprobado"
                                 │
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-211 / HU-FIJ-213: Bandeja de Aprobación CAPEX (/liqui)   │
│ • La orden se lista de forma inmediata en la bandeja CAPEX      │
│ • Gestor TDP le asigna el Vale de Reserva de 7 dígitos          │
│ • Transición definitiva de la orden hacia "EN OBRA"             │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Modal de Advertencia y Confirmación (Paso 1)
La siguiente evidencia ilustra el diálogo SweetAlert de advertencia previo a la mutación:

![Modal de Validación Paso 1](assets/Mensaje%20de%20validación.png)

*Figura 1: Diálogo modal emergente de advertencia (`mdlConfirmacionPreAprob`) con icono de admiración en círculo naranja, título `"Esta seguro de actualizar el estado a Preaprobado?"`, subtítulo `"Asegurese de validar la informacion seleccionada!"` y botones `"Si, actualizar estado!"` y `"Cancel"`.*

### 10.2 Modal de Confirmación de Éxito (Paso 2)
La siguiente evidencia documenta el diálogo modal de confirmación satisfactoria tras completar la transacción:

![Modal de Éxito Paso 2](assets/Mensaje%20de%20confirmación.png)

*Figura 2: Diálogo modal emergente de confirmación de éxito (`mdlExitoPreAprob`) con icono de check verde, mensaje literal `"Operacion Exitosa."` y botón de cierre `"OK"`.*

### 10.3 Registro Inmutable en el Historial de Estados de la PO
La siguiente evidencia corrobora el asiento formal generado en la bitácora de la orden de trabajo:

![Historial de Estados de la PO](assets/Cambio%20de%20estado%20PO.png)

*Figura 3: Grilla de auditoría interna de la orden (`tblHistorialEstadoPo`), donde se aprecia el registro formal con columna `ESTADO` en `"PRE-APROBADO"`, `FECHA` con timestamp oficial y `USUARIO` en sesión responsable de la operación (ej. `"HUBLEAN SOPORTE"`).*
