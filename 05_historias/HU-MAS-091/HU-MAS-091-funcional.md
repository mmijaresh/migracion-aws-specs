# Especificación Funcional: HU-MAS-091

## Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-091`
* **Título:** Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 8.00 Story Points (24.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En el flujo de compras de Más Despliegue, una solicitud de orden de compra en modalidad de **Bolsa (Itemplan Grupal)** consolida múltiples proyectos de telecomunicaciones (obras hijas) bajo un único marco presupuestal. Cuando las solicitudes ingresan a la consola de monitoreo (`HU-MAS-088`), permanecen en estado `PENDIENTE` a la espera de su validación y posterior atención y despacho hacia SAP ERP.

Sin embargo, durante la revisión previa o auditoría técnica, los gestores de red o analistas financieros de GETEC pueden identificar incidencias críticas que impiden la continuidad de la compra:
1. **Déficit Presupuestal:** El saldo disponible en el elemento PEP asignado (CAPEX) o en la Línea OPEX/CECO resulta insuficiente para cubrir el importe acumulado cotizado.
2. **Observaciones Contractuales:** Vencimiento o discrepancias en los términos del contrato marco de la Empresa Colaboradora (EECC).
3. **Reparos Técnicos o Administrativos:** Errores en la delimitación de las estaciones base o retrasos en la ingeniería de detalle.

Para evitar que una solicitud grupal con incidencias sea tramitada erróneamente en SAP ERP, el **Desvío Preventivo a Quiebre** provee una funcionalidad transaccional controlada que retiene de inmediato la solicitud, congelando tanto el contenedor macro como las obras secundarias subordinadas, y trasladándola a la **Bandeja de Quiebres Grupales** para su análisis y regularización especializada.

### 2.2 Actores y Roles Involucrados
* **Gestor Móvil Telefónica / Gestor Integratel:** Detecta inconsistencias en las obras agrupadas o en la cotización y activa el desvío justificando la causa técnica.
* **Analista GETEC (Finanzas / Gestión Económica):** Identifica falta de disponibilidad presupuestal en las bolsas de inversión y desvía la solicitud para evitar sobregiros contables.
* **Supervisor de Finanzas:** Audita las causales de desvío y evalúa posibles ampliaciones de crédito antes de la liberación en la bandeja de quiebres.
* **Administrador del Sistema:** Monitorea la consistencia de las transiciones operativas y los registros de auditoría.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Visibilidad del botón "Enviar a Quiebre" (`btnAccionEnviarQuiebre`) condicionada a que la solicitud se encuentre en estado `PENDIENTE` (1) y no esté ya en quiebre (`flg_quiebre = 0`).
  * Despliegue del diálogo modal reactivo `mdlEnviarQuiebreBolsa` que expone los metadatos de la solicitud (Código correlativo e Itemplan contenedor).
  * Carga asíncrona y selección obligatoria de la causal de quiebre desde el catálogo oficial de motivos de bolsa (`motivo` con `flg_tipo = 7`).
  * Captura obligatoria de un comentario o justificación técnica detallada con sanitización de caracteres y longitud mínima.
  * Diálogo de confirmación previa (`dlgConfirmarEnvioQuiebre`) con texto de advertencia explícito.
  * Actualización atómica de la condición de quiebre de la bolsa, registro inmutable de auditoría y remoción de la fila de la grilla de consulta regular.
* **Fuera del Alcance:**
  * Resolución, inyección presupuestal o liberación del quiebre (gestionado en la Bandeja de Quiebres `HU-MAS-094`).
  * Cancelación definitiva de la solicitud.
  * Desvío de solicitudes de compra unitarias de obras independientes.

---

## 3. Diagramas de Flujo y Casos de Uso

### 3.1 Flujo Funcional de Desvío a Quiebre

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador en Bandeja Grupal (HU-MAS-088)"]) --> VerificarFila["Ubica solicitud en estado PENDIENTE"]
    VerificarFila --> ClicBotonQuiebre["Pulsa botón 'Enviar a Quiebre' en la fila"]
    
    ClicBotonQuiebre --> ValidarEstado{"¿Estado == PENDIENTE y sin quiebre previo?"}
    ValidarEstado -- "No" --> AlertaEstado["Notificar error: MSG-MAS-OCG-009<br>(Estado de Itemplan inválido)"]
    AlertaEstado --> FinError(["🔴 Fin con Error"])
    
    ValidarEstado -- "Sí" --> AbrirModal["Abre diálogo modal 'mdlEnviarQuiebreBolsa'"]
    AbrirModal --> CargarCatalogo["Carga asíncrona de motivos de bolsa (flg_tipo = 7)"]
    CargarCatalogo --> CompletarFormulario["Operador selecciona motivo e ingresa comentario"]
    
    CompletarFormulario --> ValidarCampos{"¿Motivo y justificación válidos?"}
    ValidarCampos -- "No" --> ResaltarCampos["Bloquea botón 'Confirmar' y resalta campos obligatorios"]
    ResaltarCampos --> CompletarFormulario
    
    ValidarCampos -- "Sí" --> ClicConfirmar["Pulsa botón 'Confirmar Enviar a Quiebre'"]
    ClicConfirmar --> DialogoConfirmacion["Despliega confirmación SweetAlert (MSG-MAS-CNF-091)"]
    
    DialogoConfirmacion --> DecisionUsuario{"¿Confirma el desvío?"}
    DecisionUsuario -- "No (Cancelar)" --> CerrarDialogo["Cierra confirmación y permanece en el modal"]
    DecisionUsuario -- "Sí (Aceptar)" --> EjecutarDesvio["Ejecuta desvío transaccional en el sistema"]
    
    EjecutarDesvio --> ActualizarEntidades["Marca bolsa en quiebre y registra bitácora histórica"]
    ActualizarEntidades --> NotificarExito["Muestra notificación: MSG-MAS-SUC-091<br>('Se envió a quiebres con éxito.')"]
    NotificarExito --> RefrescarGrilla["Cierra modal y remueve la solicitud de la grilla activa"]
    RefrescarGrilla --> FinExito(["🟢 Fin: Solicitud Derivada a Quiebres"])
```

### 3.2 Diagrama de Casos de Uso del Negocio

```mermaid
flowchart LR
    subgraph Actores ["Actores de Negocio"]
        Gestor["Gestor Móvil / Integratel"]
        Analista["Analista GETEC (Finanzas)"]
        Supervisor["Supervisor de Finanzas"]
    end

    subgraph Modulo ["Módulo de Desvío a Quiebre (HU-MAS-091)"]
        UC1["Invocar Diálogo de Quiebre desde Fila"]
        UC2["Seleccionar Causal Oficial de Quiebre"]
        UC3["Ingresar Justificación Técnica Obligatoria"]
        UC4["Confirmar Desvío Transaccional"]
        UC5["Cancelar Operación sin Afectar la Solicitud"]
    end

    Gestor --> UC1
    Analista --> UC1
    Supervisor --> UC1

    UC1 --> UC2
    UC1 --> UC3
    UC2 --> UC4
    UC3 --> UC4
    UC1 --> UC5
```

---

## 4. Reglas de Negocio Funcionales

| Código Regla | Nombre de Regla | Descripción Funcional y Comportamiento Esperado |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El desvío a quiebre es transversal a ambas tipologías contables. En CAPEX retiene el consumo de PEPs, y en OPEX retiene la afectación del CECO y la Línea OPEX. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Al desviarse la bolsa contenedora a quiebre, todas las obras hijas vinculadas quedan congeladas de forma solidaria, no pudiendo tramitar órdenes de compra parciales. |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La retención de la bolsa impide la generación de la Orden de Compra SAP y el consumo de la Cesta asociada. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | Las causales de quiebre abarcan insuficiencia presupuestal proyectada, discrepancias de costos de mano de obra o vencimiento de la vigencia del contrato marco de la contrata. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Auditoría Inmutable | El desvío registra atómicamente la marca temporal, motivo y comentario en la bitácora histórica inmutable (`log_solicitud_oc_bolsa`, tipo de movimiento 4), sin posibilidad de borrado. |
| `RN-GLO-002` | Control de Acceso y Perfilamiento | Solo los usuarios con credenciales activas y perfiles autorizados de gestión móvil o finanzas tienen visibilidad y permiso de ejecución del desvío. |

---

## 5. Definición de Interfaz y Comportamiento de Usuario (UI/UX)

### 5.1 Estructura del Diálogo Modal (`mdlEnviarQuiebreBolsa`)
* **Título del Diálogo:** *"Enviar Solicitud a Quiebre Presupuestal"* con distintivo visual en tono ámbar/naranja de advertencia.
* **Sección Informativa de Encabezado:**
  * **Código de Solicitud:** Muestra el correlativo (ej. `SOL-BOL-2026-0001`) en tipografía destacada de solo lectura.
  * **Itemplan Grupal Contenedor:** Muestra el código de bolsa (ej. `26-0110900010`) de solo lectura.
* **Formulario Reactivo de Entrada (`frmEnviarQuiebreBolsa`):**
  * **Selector de Motivo (`cboMotivoQuiebreBolsa`):** Dropdown con búsqueda reactiva que carga exclusivamente los motivos tipificados para bolsas (`flg_tipo = 7`). Campo obligatorio con texto de marcador de posición: *"Seleccione un motivo de quiebre..."*.
  * **Justificación / Comentario (`txtComentarioQuiebreBolsa`):** Cuadro de texto multilínea (mínimo 4 líneas) para ingresar la fundamentación técnica. Dispone de contador de caracteres en tiempo real (mínimo 10 caracteres, máximo 500 caracteres).
* **Controles de Acción en el Pie:**
  * **Botón Confirmar (`btnConfirmarEnvioQuiebre`):** Botón principal en color naranja/ámbar con texto *"Enviar a Quiebre"*. Permanece deshabilitado si el formulario no cumple las validaciones de motivo y longitud de comentario. Al pulsar, abre `dlgConfirmarEnvioQuiebre`.
  * **Botón Cancelar (`btnCancelarModalQuiebre`):** Botón secundario en color gris neutro que descarta los cambios y cierra el modal.

### 5.2 Diálogo Confirmatorio (`dlgConfirmarEnvioQuiebre`)
* **Tipo:** Diálogo de confirmación modal centrado (estilo SweetAlert).
* **Ícono:** Advertencia / Warning (signo de exclamación en círculo ámbar).
* **Pregunta:** *"¿Está seguro de enviar la solicitud a quiebre presupuestal?"* (`MSG-MAS-CNF-091`).
* **Texto Secundario:** *"La solicitud será retirada de la bandeja regular y derivada a la Bandeja de Quiebres para su gestión financiera."*
* **Acciones:**
  * Botón *"Sí, Enviar a Quiebre"* (Acepta y dispara la invocación al backend con spinner de progreso).
  * Botón *"No, Volver"* (Descarta la confirmación y mantiene el modal de quiebre abierto).

---

## 6. Catálogo de Mensajes al Usuario

| Código Mensaje | Nivel / Tipo | Texto del Mensaje al Usuario | Causa / Contexto de Disparo |
|---|:---:|---|---|
| `MSG-MAS-SUC-091` | Éxito | "Se envió a quiebres con éxito." | El desvío transaccional a quiebre concluyó satisfactoriamente en el servidor. |
| `MSG-MAS-CNF-091` | Confirmación | "¿Está seguro de enviar la solicitud a quiebre presupuestal?" | Solicitud de validación explícita previa a la persistencia del quiebre. |
| `MSG-MAS-OCG-007` | Validación | "Motivo inválido." | Intento de envío sin haber seleccionado una causal del catálogo. |
| `MSG-MAS-OCG-008` | Validación | "Comentario inválido." | El comentario de justificación se encuentra vacío o no cumple con la longitud mínima requerida. |
| `MSG-MAS-OCG-009` | Error | "Estado de Itemplan Grupal inválido." | La solicitud no se encuentra en estado PENDIENTE o ya fue derivada a quiebre previamente. |
| `MSG-MAS-ERR-091` | Error | "Hubo un error al enviar la solicitud a quiebres." | Fallo en la comunicación con el microservicio o error de integridad transaccional. |

---

## 7. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
Característica: Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa
  Como Gestor Móvil Telefónica o Analista GETEC
  Quiero desviar justificadamente una solicitud de bolsa en estado PENDIENTE hacia la bandeja de quiebres
  Para retener la tramitación de compras ante inconsistencias o insuficiencia presupuestal

  @HU-MAS-091 @smoke @happy_path
  Escenario: Desvío exitoso de solicitud a quiebre presupuestal
    Dado que el usuario visualiza la solicitud "SOL-BOL-2026-0001" en estado "PENDIENTE" en la bandeja
    Cuando pulsa el botón "Enviar a Quiebre" en la fila correspondiente
    Entonces el sistema abre el diálogo modal "mdlEnviarQuiebreBolsa"
    Y carga en el selector el catálogo de motivos especializados en bolsas
    Cuando el usuario selecciona el motivo "DÉFICIT PRESUPUESTAL SAP PS"
    Y redacta en la justificación "Falta disponibilidad de fondos en el elemento PEP 1 asignado"
    Y pulsa el botón "Enviar a Quiebre"
    Y confirma la operación en el diálogo de confirmación
    Entonces el sistema actualiza la solicitud como en quiebre
    Y registra el evento en la bitácora inmutable de auditoría
    Y muestra la notificación de éxito "Se envió a quiebres con éxito."
    Y cierra el modal, retirando la fila de la grilla de solicitudes activas

  @HU-MAS-091 @validacion @campos_requeridos
  Escenario: Restricción de envío ante formulario incompleto
    Dado que el diálogo modal de quiebre se encuentra visible
    Cuando el usuario no selecciona ningún motivo o escribe menos de 10 caracteres en la justificación
    Entonces el botón de confirmación permanece deshabilitado
    Y los campos obligatorios muestran advertencia de validación reactiva

  @HU-MAS-091 @rechazo @estado_no_valido
  Escenario: Rechazo de desvío para solicitud que ya no se encuentra pendiente
    Dado que una solicitud cambió de estado concurrentemente a "ATENDIDO" o "CANCELADO"
    Cuando se envía la petición de quiebre al servidor
    Entonces el sistema rechaza la operación informando "Estado de Itemplan Grupal inválido."
    Y no altera los registros de base de datos

  @HU-MAS-091 @cancelacion
  Escenario: Cancelación voluntaria del desvío sin guardar cambios
    Dado que el usuario abrió el modal de quiebre e ingresó información
    Cuando pulsa el botón "Cancelar" o presiona la tecla Escape
    Entonces el diálogo se cierra inmediatamente
    Y la solicitud continúa sin alteraciones en la bandeja de trabajo
```

---

## 8. Casos Extremos, Contingencias y Manejo de Errores

### 8.1 Casos Extremos y Soluciones
1. **Concurrencia entre Operadores:** Si un analista atiende la solicitud en SAP (`HU-MAS-086`) al mismo tiempo que otro operador intenta enviarla a quiebre, el backend detecta el cambio de estado en la transacción y rechaza el desvío con `MSG-MAS-OCG-009`, evitando corrupciones de estado.
2. **Textos con Caracteres Especiales:** La justificación técnica admite texto con caracteres especiales habituales (tildes, comillas, guiones, dos puntos) y normaliza saltos de línea repetidos de forma reactiva.
3. **Pérdida de Conexión:** Si la petición HTTP falla por timeout o desconexión, el spinner se desactiva, el formulario conserva los datos ingresados y se muestra el toast de error `MSG-MAS-ERR-091` permitiendo reintentar la operación sin reescribir la justificación.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Prerrequisito:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal).
* **Historias Sucesoras:**
  * [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-092/HU-MAS-092-input.md) (Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal).
  * [`HU-MAS-094`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-094/HU-MAS-094-input.md) (Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal).
* **Historias de Trazabilidad:** [`HU-MAS-090`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-090/HU-MAS-090.md) (Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa).

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Analista Funcional** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Product Owner (+Despliegue)** | Roberto Sánchez | APROBADO | 11/11/2026 |
| **Líder Técnico de Arquitectura** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |

