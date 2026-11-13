# Especificación Funcional: HU-MAS-094

## Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-094`
* **Título:** Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 8.00 Story Points (24.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En el circuito de compras de Más Despliegue, una solicitud de Orden de Compra en modalidad de **Bolsa (Itemplan Grupal)** retenida en quiebre presupuestal (`flg_quiebre = 1`) permanece suspendida e inaccesible para los procesos regulares de compras. Dicha retención se origina principalmente por insuficiencia de fondos en elementos PEP (CAPEX) o en la combinatoria CECO/Cuenta/Línea OPEX (OPEX).

Una vez que el equipo de **GETEC (Gestión Económica / Finanzas)** audita la composición de las obras hijas (`HU-MAS-093`) y gestiona con Finanzas Corporativas la inyección presupuestaria requerida en SAP ERP (ampliación de saldo PEP o adenda contractual), es indispensable emitir el **Dictamen Resolutivo de Liberación**.

La **Liberación Transaccional de Quiebre** provee una acción interactiva controlada y atómica que:
1. Permite al analista o supervisor financiero dictaminar formalmente la resolución del quiebre.
2. Restituye el estado operativo de la solicitud a `PENDIENTE` (`estado = 1`) y desactiva la condición de retención (`flg_quiebre = 0`) en el Itemplan contenedor.
3. Registra de forma inmutable la justificación, fecha y usuario de la liberación en la bitácora histórica (`log_solicitud_oc_bolsa`, tipo de movimiento 5) y en el registro de quiebres (`log_bandeja_quiebres_bolsa`).
4. Reincorpora automáticamente la bolsa a la cola de la **Bandeja Regular** (`HU-MAS-088`) y a la consola de **Atención Masiva** (`HU-MAS-085`), dejándola expedita para la conciliación y emisión de la Orden de Compra en SAP ERP (`HU-MAS-086`).

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas / Gestión Económica):** Ejecuta la liberación una vez confirmada la disponibilidad de saldo en SAP ERP.
* **Supervisor de Finanzas:** Aprueba y audita las liberaciones de expedientes de alto importe presupuestal.
* **Gestor Móvil Telefónica / Gestor Integratel:** Es informado de la reactivación de la solicitud de bolsa para coordinar el inicio de despliegue en campo.
* **Administrador del Sistema:** Supervisa la consistencia de las transiciones operativas y los registros de auditoría.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Acción contextual de fila `btnLiberarFila` en la Bandeja de Quiebres (`HU-MAS-092`).
  * Diálogo modal de confirmación interactiva `dlgConfirmarLiberacion` (estilo SweetAlert2) con advertencia explícita y campo opcional de justificación (`txtComentarioLiberacion`).
  * Validación de premisas de estado: verificar que la bolsa esté en quiebre activo (`flg_quiebre = 1`) y no se encuentre en condición cancelada o terminada.
  * Transacción atómica que actualiza la bolsa, la solicitud y los registros de bitácora de auditoría.
  * Notificación toast de éxito (`MSG-MAS-OCG-012`) y remoción reactiva de la fila en la bandeja de quiebres sin requerir recarga total de la pantalla.
* **Fuera del Alcance:**
  * Emisión directa de la Orden de Compra en SAP ERP (atendido en `HU-MAS-086`).
  * Edición o alteración de los costos unitarios cotizados de las obras hijas.

---

## 3. Diagramas de Flujo y Casos de Uso

### 3.1 Flujo Funcional de Liberación de Quiebre

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador en Bandeja de Quiebres (HU-MAS-092)"]) --> ClicLiberar["Pulsa botón 'Liberar Solicitud' en fila en quiebre"]
    ClicLiberar --> ValidarPermiso{"¿Cuenta con scope de liberación?"}
    
    ValidarPermiso -- "No" --> AlertaSeguridad["Notificar: MSG-MAS-OCG-003<br>(Acceso denegado)"]
    AlertaSeguridad --> FinBloqueo(["🔴 Fin con Error"])
    
    ValidarPermiso -- "Sí" --> AbrirDialogoConfirmacion["Abre diálogo modal 'dlgConfirmarLiberacion'"]
    AbrirDialogoConfirmacion --> MostrarDatosBolsa["Despliega código de solicitud, Itemplan y advertencia"]
    MostrarDatosBolsa --> IngresarNota["Operador puede ingresar nota de regularización SAP"]
    
    IngresarNota --> DecisionOperador{"¿Confirma la liberación?"}
    DecisionOperador -- "No (Cancelar)" --> CerrarDialogo["Cierra diálogo y permanece en la grilla sin cambios"]
    CerrarDialogo --> FinCancelado(["🟢 Fin: Operación Cancelada"])
    
    DecisionOperador -- "Sí (Aceptar)" --> DeshabilitarBoton["Deshabilita botón y muestra spinner 'spnEjecutandoLiberacion'"]
    DeshabilitarBoton --> EjecutarTransaccion["Invoca servicio transaccional de liberación en backend"]
    
    EjecutarTransaccion --> ValidarEstadoBolsa{"¿Bolsa en quiebre activo y no terminada?"}
    ValidarEstadoBolsa -- "No" --> ErrorEstado["Notificar: MSG-MAS-OCG-009<br>(Estado de Itemplan inválido)"]
    ErrorEstado --> FinError(["🔴 Fin con Error"])
    
    ValidarEstadoBolsa -- "Sí" --> AplicarMutaciones["Actualiza flg_quiebre=0, estado=PENDIENTE y registra bitácora"]
    AplicarMutaciones --> NotificarExito["Muestra notificación toast: MSG-MAS-OCG-012<br>('La solicitud ha sido liberada exitosamente.')"]
    NotificarExito --> RemoverFila["Remueve reactivamente la fila de la Bandeja de Quiebres"]
    RemoverFila --> ReincorporarRegular["Solicitud reaparece como PENDIENTE en Bandeja Regular"]
    ReincorporarRegular --> FinExito(["🟢 Fin: Solicitud Liberada"])
```

### 3.2 Diagrama de Casos de Uso del Negocio

```mermaid
flowchart LR
    subgraph Actores ["Actores de Negocio"]
        Analista["Analista GETEC (Finanzas)"]
        Supervisor["Supervisor de Finanzas"]
        Gestor["Gestor Móvil (Informed)"]
    end

    subgraph Modulo ["Liberación Transaccional de Quiebre (HU-MAS-094)"]
        UC1["Iniciar Liberación desde Fila en Quiebre"]
        UC2["Revisar Datos de Solicitud en Diálogo"]
        UC3["Documentar Nota de Regularización SAP"]
        UC4["Confirmar Dictamen de Liberación"]
        UC5["Cancelar Operación sin Mutaciones"]
    end

    Analista --> UC1
    Supervisor --> UC1
    UC1 --> UC2
    UC2 --> UC3
    UC3 --> UC4
    UC2 --> UC5
    UC4 --> Gestor
```

---

## 4. Reglas de Negocio Funcionales

| Código Regla | Nombre de Regla | Descripción Funcional y Comportamiento Esperado |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La liberación transaccional restituye la bolsa preservando íntegramente su configuración de imputación (PEP 2 en CAPEX o CECO/Cuenta/Línea en OPEX). |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Al liberar la bolsa contenedora, se levanta solidariamente la retención sobre todas las obras secundarias asociadas, habilitando su tramitación formal. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Costo Mínimo | El dictamen de liberación exige que los fondos requeridos hayan sido asegurados y cargados en SAP ERP previamente por el área financiera. |
| `RN-MAS-024` | Control de Quiebres en Circuitos Masivos de Compra | Al transicionar `flg_quiebre` de `1` a `0`, la solicitud queda inmediatamente disponible para ser seleccionada y procesada en la consola de Atención Masiva. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Trazabilidad Inmutable | La liberación muta atómicamente la solicitud al estado `1` (`PENDIENTE`), insertando la traza histórica con `tipo_movimiento = 5` (`LIBERACION_QUIEBRE`) y `flg_accion = 2` en auditoría. |
| `RN-GLO-002` | Control de Acceso y Perfilamiento | Solo los usuarios con rol de analista o supervisor de finanzas y el scope correspondiente pueden dictaminar la liberación. |

---

## 5. Definición de Interfaz y Comportamiento de Usuario (UI/UX)

### 5.1 Estructura del Diálogo Modal Confirmatorio (`dlgConfirmarLiberacion`)
* **Tipo:** Diálogo modal interactivo centrado (estilo SweetAlert2 / MatDialog) con fondo bloqueante (`disableClose: true`).
* **Encabezado:** Ícono de confirmación en color verde/ámbar con título *"Confirmación de Liberación de Quiebre"* (`lblTituloDialogo`).
* **Mensaje Central (`lblMensajeConfirmacion`):**
  * *"¿Está seguro de dictaminar la liberación de la solicitud de bolsa seleccionada?"* (`MSG-MAS-OCG-016`).
  * Resumen de datos clave: Código de Solicitud (ej. `SOL-BOL-2026-0001`) e Itemplan Grupal (ej. `26-0110900010`).
  * Advertencia operativa: *"La solicitud volverá al estado PENDIENTE y reaparecerá en la Bandeja Regular para su atención masiva."*
* **Área de Justificación Opcional (`txtComentarioLiberacion`):** Cuadro de texto multilínea (máximo 250 caracteres con contador en tiempo real) para registrar notas de regularización (ej. *Ampliación de crédito aprobada en SAP PS bajo ID SOL-PEP-442*).
* **Controles de Acción en Pie:**
  * **Botón Confirmar (`btnAceptarLiberacion`):** Botón verde destacado con texto *"Sí, Liberar Solicitud"*. Al pulsar, activa spinner `spnEjecutandoLiberacion` y bloquea la interfaz para prevenir dobles clics.
  * **Botón Cancelar (`btnCancelarLiberacion`):** Botón gris neutro con texto *"Cancelar"*, descarta el diálogo sin llamadas al servidor.

### 5.2 Notificación y Actualización Reactiva
* **Notificación Toast de Éxito (`tstNotificacionExito`):** Al concluir la llamada HTTP con éxito, el diálogo se cierra y se presenta una notificación flotante en tono verde con el mensaje oficial `MSG-MAS-OCG-012` (*"La solicitud ha sido liberada exitosamente."*).
* **Remoción Reactiva de Fila:** La fila correspondiente en `tblBandejaQuiebres` se desvanece y se remueve de forma automática sin necesidad de recargar toda la página.

---

## 6. Catálogo de Mensajes al Usuario

| Código Mensaje | Nivel / Tipo | Texto del Mensaje al Usuario | Causa / Contexto de Disparo |
|---|:---:|---|---|
| `MSG-MAS-OCG-012` | Éxito | "La solicitud ha sido liberada exitosamente." | Confirmación oficial tras completar la transacción atómica de liberación en base de datos. |
| `MSG-MAS-OCG-016` | Confirmación | "¿Está seguro de dictaminar la liberación de la solicitud de bolsa seleccionada?" | Pregunta de advertencia dentro del diálogo modal interactivo. |
| `MSG-MAS-OCG-003` | Error / Seguridad | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal." | Usuario sin el scope `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`. |
| `MSG-MAS-OCG-009` | Error | "Estado de Itemplan Grupal inválido." | Intento de liberar una bolsa que no se encuentra en quiebre o está en condición terminada/cancelada. |
| `MSG-MAS-OCG-005` | Error | "Solicitud Grupal inválido." | El identificador de la solicitud carece de formato o correlativo válido. |
| `MSG-MAS-OCG-013` | Error | "Hubo un error al traer la información de la Solicitud Grupal." | Error de comunicación o falla en el servicio backend. |

---

## 7. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
Característica: Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal
  Como Analista de GETEC o Supervisor de Finanzas
  Quiero dictaminar y confirmar la liberación transaccional de una solicitud de bolsa retenida en quiebre
  Para reincorporarla al estado PENDIENTE y habilitar su atención masiva formal ante SAP ERP

  @HU-MAS-094 @smoke @happy_path
  Escenario: Liberación transaccional exitosa de solicitud de bolsa en quiebre
    Dado que el Analista de GETEC visualiza la solicitud en quiebre "SOL-BOL-2026-0001" en la bandeja
    Y cuenta con el permiso formal para dictaminar liberaciones
    Cuando hace clic en el botón "Liberar Solicitud" en la fila correspondiente
    Entonces el sistema abre el diálogo modal "dlgConfirmarLiberacion"
    Y presenta la advertencia "¿Está seguro de dictaminar la liberación de la solicitud de bolsa seleccionada?"
    Cuando el operador pulsa el botón "Sí, Liberar Solicitud"
    Entonces el sistema ejecuta la transacción atómica en el backend
    Y restituye la solicitud al estado "PENDIENTE" con tipo de movimiento "LIBERACION_QUIEBRE"
    Y desactiva la condición de quiebre en el Itemplan contenedor
    Y muestra la notificación de éxito oficial "La solicitud ha sido liberada exitosamente."
    Y retira reactivamente la fila de la Bandeja de Quiebres

  @HU-MAS-094 @seguridad @bloqueo
  Escenario: Bloqueo de liberación por falta de privilegios
    Dado que un usuario sin el scope "mas_despliegue:solicitud_oc_grupal:quiebre:liberar" intenta invocar la acción
    Cuando se evalúan los privilegios de seguridad
    Entonces el sistema bloquea la acción informando "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."
    Y no ejecuta mutaciones en el sistema

  @HU-MAS-094 @validacion @estado_invalido
  Escenario: Rechazo de liberación para bolsa en condición no apta
    Dado que una solicitud de bolsa se encuentra en estado "TERMINADO" o "CANCELADO"
    Cuando se envía la orden de liberación transaccional
    Entonces el sistema rechaza la operación informando "Estado de Itemplan Grupal inválido."
    Y preserva intacto el estado en base de datos

  @HU-MAS-094 @cancelacion
  Escenario: Cancelación de la confirmación de liberación
    Dado que el analista abrió el diálogo confirmatorio de liberación
    Cuando presiona el botón "Cancelar" o pulsa la tecla Escape
    Entonces el diálogo se descarta sin enviar peticiones al servidor
    Y la solicitud permanece retenida en quiebre en la grilla
```

---

## 8. Casos Extremos, Contingencias y Manejo de Errores

### 8.1 Casos Extremos y Soluciones
1. **Doble Clic Accidental:** El botón de confirmación se deshabilita instantáneamente al primer clic y se muestra un spinner bloqueante para prevenir solicitudes HTTP redundantes.
2. **Liberación Concurrente:** Si dos analistas intentan liberar la misma solicitud en paralelo, la transacción del backend utiliza bloqueo pesimista en base de datos (`SELECT ... FOR UPDATE`), ejecutando la primera y rechazando la segunda con `MSG-MAS-OCG-009` de manera consistente.
3. **Pérdida de Conexión:** Si ocurre un fallo de red durante el envío, la transacción realiza un rollback completo y se despliega una notificación de error para permitir el reintento una vez restablecida la conexión.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historias Antecesoras:**
  * [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) (Consola de Consulta y Monitoreo Especializado de Quiebres).
  * [`HU-MAS-093`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-093/HU-MAS-093.md) (Inspección de Causa Raíz y Obras Hijas en Quiebre).
* **Historias Sucesoras Directas:**
  * [`HU-MAS-085`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-085/HU-MAS-085.md) (Consola de Atención Masiva de Solicitudes OC Grupal).
  * [`HU-MAS-086`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-086/HU-MAS-086.md) (Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP).
* **Políticas Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`.

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Analista Funcional** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Product Owner (+Despliegue)** | Roberto Sánchez | APROBADO | 11/11/2026 |
| **Líder Técnico de Arquitectura** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |

