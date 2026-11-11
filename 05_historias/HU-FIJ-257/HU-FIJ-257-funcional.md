---
id: HU-FIJ-257
title: "Especificación Funcional: Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-038
  - RN-FIJ-039
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-257 — Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado para el alta de proyectos de Planta Interna (perfiles técnicos oficiales con Permiso DB ID 92: `TERRITORIO_INGENIERIA_PIN_GESTOR` [ID 144], `TERRITORIO_INGENIERIA_GESTOR` [ID 145], `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], `TERRITORIO_INGENIERIA_SOPORTE` [ID 126], `TERRITORIO_INGENIERIA_JEFE` [ID 132], `TI_SOPORTE` [ID 149], `DESPLIEGUE_APAGADOS_GESTOR` [ID 104], `MAYORISTA_GESTOR` [ID 113], `OYM_NORORIENTE_GESTOR` [ID 115], `CALIDAD_BUCLE_GESTOR` [ID 154], `CALIDAD_SBEFLM_GESTOR` [ID 155], `CALIDAD_BUCLE_GESTOR_APROBADOR` [ID 156], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [ID 157], `CALIDAD_JEFE` [ID 158]; o con Permiso REF-604 para modalidad sin restricción zonal).
* **Quiero:** Presionar el botón "Save Changes" (`#btnSavePlanobra`) en el formulario modal "AGREGAR PLAN OBRA" para validar de forma bloqueante que el subproyecto disponga de cupo suficiente de creación anual (abortando la transacción con alerta modal si el límite fue alcanzado), emitir de forma transaccional el código unívoco correlativo de Itemplan PIN (`YY-XXXXXXXXXX`, 13 caracteres), persistir la obra en estado inicial "Pre-Diseño" (ID 1), registrar la trazabilidad inmutable en la bitácora de auditoría y desplegar el diálogo modal interactivo de confirmación de registro con botón "OK" (`mdlConfirmacionRegistro`) y la notificación superior de plataforma.
* **Para:** Garantizar el cumplimiento del presupuesto anual de obras de Planta Interna, impedir la sobreasignación de capacidad técnica, asegurar la integridad referencial del expediente y encolar la obra automáticamente hacia la Bandeja de Cotización PIN (`HU-FIJ-243`) para la intervención de la Empresa Colaboradora asignada.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el flujo de despliegue de Red Fija para Planta Interna (PIN), el Hito 9.1 (`FL-FIJ-RT-REGINDPI`) materializa el punto de partida operativo de cualquier obra física: la creación del expediente y la asignación del identificador maestro (Itemplan). 

Tras la parametrización territorial (`HU-FIJ-255`) y la carga de especificaciones técnicas y archivos (`HU-FIJ-256`), el Gestor de Integratel procede a formalizar el guardado pulsando el botón "Save Changes" (`#btnSavePlanobra`). En este instante crítico, el sistema debe garantizar dos compuertas inviolables de negocio:

1. **Gobernanza Presupuestal y Control de Capacidad (`RN-FIJ-038`):** Cada subproyecto técnico cuenta con un cupo anual autorizado de obras. Si un subproyecto ha alcanzado su techo anual, el sistema debe impedir estrictamente cualquier creación adicional, alertando al usuario mediante una ventana modal bloqueante con el mensaje `MSG-FIJ-038A` y conservando íntegros los datos en el formulario para evitar retrabajos de digitación.
2. **Generación Determinística de Identidad y Transición (`RN-FIJ-039`):** Al contar con cupo disponible, el sistema reserva la cuota, invoca el generador correlativo para emitir la clave unívoca del Itemplan PIN en formato canónico `YY-XXXXXXXXXX` (13 caracteres), fija el estado inicial de la obra como `Pre-Diseño` (ID 1) y tipología `Planta Interna` (ID 2), persiste el expediente en la base de datos de manera atómica y despliega el diálogo modal interactivo de confirmación con botón "OK" (`MSG-FIJ-9200`), reflejando el código autogenerado en la barra superior de notificaciones.

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * Componente disparador del botón "Save Changes" (`#btnSavePlanobra`) ubicado en el pie del modal "AGREGAR PLAN OBRA".
  * Evaluación algorítmica de cupos disponibles por subproyecto en la fase/año activa (`RN-FIJ-038`).
  * Modal de alerta bloqueante por cupo superado (`#modalAlertaCupo`), impidiendo la emisión del código y manteniendo intactos los datos ingresados en el formulario.
  * Generación del código unívoco de Itemplan PIN (`YY-XXXXXXXXXX`, 13 caracteres) según `RN-FIJ-039`.
  * Asignación del estado inicial `Pre-Diseño` [ID: 1] y tipo de planta `Planta Interna` [ID: 2].
  * Persistencia atómica de la cabecera de la obra, vinculación de archivos desde staging a repositorio definitivo y registro inmutable en la bitácora de auditoría.
  * Modal interactivo de confirmación de registro con botón "OK" (`mdlConfirmacionRegistro` / `#modalExitoRegistro`) con mensaje `MSG-FIJ-9200`.
  * Notificación reactiva superior (toast/banner) con el código de Itemplan emitido.
  * Habilitación y encolamiento automático de la obra hacia la Bandeja de Cotización PIN (`HU-FIJ-243`, Hito 9.2).
* **Fuera del Alcance:**
  * Despliegue de la consola base y selectores en cascada de Proyecto, Subproyecto, Central, Zonal y EECC (cubiertos en `HU-FIJ-255`).
  * Captura del campo Lugar, concatenación reactiva del Nombre del Plan, selectores de fecha y carga temporal de sustentos (cubiertos en `HU-FIJ-256`).
  * Proceso de cotización de partidas por la Empresa Colaboradora (cubierto en `HU-FIJ-243`).
  * Gestión de órdenes de compra en sistemas corporativos ERP (SAP / ROBOTOC).

---

### 2.2 Disposición Visual y Wireframes Conceptuales (Markdown ASCII)

#### A. Modal de Formulario con Disparador de Guardado

```text
+----------------------------------------------------------------------------------------------------------+
| [MODAL: AGREGAR PLAN OBRA] (#modalRegistrarPlanobra)                                                     |
| +------------------------------------------------------------------------------------------------------+ |
| | PROYECTO:       [ 52 - PLANTA INTERNA LIMA Y PROVINCIAS                                          v ] | |
| | SUBPROYECTO:    [ 310 - MANTENIMIENTO SALAS TECNICAS Y NUTRITION PIN                             v ] | |
| | CENTRAL:        [ AR1E - 15 DE ENERO                                                             v ] | |
| | ZONAL:          [ AREQUIPA (Solo Lectura)                                                          ] | |
| | EECC:           [ DOMINION PERU SOLUCIONES (Asignada)                                            v ] | |
| | LUGAR:          [ SALA DE TRANSMISION PISO 1                                                       ] | |
| | NOMBRE PLAN:    [ 15 DE ENERO - SALA DE TRANSMISION PISO 1 (Generado Automático)                   ] | |
| | FECHA INICIO:   [ 10/11/2026                                                                    [#] ] | |
| | FECHA PREVISTA: [ 15/12/2026                                                                    [#] ] | |
| | ITEMPLAN PEX:   [ 26-0000000452                                                                    ] | |
| | ARCHIVO ADJUNTO:[ memoria_descriptiva_p1.pdf (Cargado - 4.2 MB)                                    ] | |
| |                                                                                                      | |
| | [ Close ] (#btnCloseModal)                                       [ Save Changes ] (#btnSavePlanobra) | |
| +------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------+
```

#### B. Escenario A: Alerta Modal Bloqueante por Cupo Excedido (`RN-FIJ-038`)

```text
+----------------------------------------------------------------------------------------------------------+
| ESCENARIO A: ALERTA BLOQUEANTE POR CUPO AGOTADO (RN-FIJ-038)                                             |
| +------------------------------------------------------------------------------------------------------+ |
| | [MODAL DE ALERTA: CUPO EXCEDIDO] (#modalAlertaCupo)                                                  | |
| |                                                                                                      | |
| |   [ ! ] ALERTA DE CAPACIDAD DE SUBPROYECTO:                                                          | |
| |   El subproyecto superó el límite de creación de itemplan para el subproyecto.                       | |
| |                                                                                                      | |
| |                                                                                     [ Entendido ]    | |
| +------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------+
```

#### C. Escenario B: Confirmación Exitosa de Registro con Botón OK (`RN-FIJ-039`)

```text
+----------------------------------------------------------------------------------------------------------+
| ESCENARIO B: CONFIRMACIÓN EXITOSA DE ALTA DE OBRA PIN (RN-FIJ-039)                                       |
| +------------------------------------------------------------------------------------------------------+ |
| | [MODAL DE ÉXITO: REGISTRO COMPLETADO] (#modalExitoRegistro / #mdlConfirmacionRegistro)               | |
| |                                                                                                      | |
| |   [ V ] OPERACIÓN EXITOSA:                                                                           | |
| |   Se registró el nuevo plan de obra con el código 26-0000000189 correctamente.                       | |
| |                                                                                                      | |
| |                                                                                     [ OK / Aceptar ] | |
| +------------------------------------------------------------------------------------------------------+ |
|                                                                                                          |
| NOTIFICACIÓN SUPERIOR DE PLATAFORMA (TOAST / BANNER HEADER):                                            |
| [ * ] Plan de Obra PIN 26-0000000189 registrado exitosamente. Estado: Pre-Diseño. Habilitado Cotización. |
+----------------------------------------------------------------------------------------------------------+
```

---

### 2.3 Matriz de Componentes UI y Controles de Interacción

| ID Componente UI | Etiqueta / Nombre Técnico | Tipo de Elemento | Estado Inicial | Regla de Interacción y Comportamiento |
|---|---|---|:---:|---|
| `btnSavePlanobra` | Botón "Save Changes" | Botón Primario de Acción | Habilitado | Detona de forma síncrona la validación de completitud, evaluación bloqueante de cupo (`RN-FIJ-038`), persistencia atómica y emisión de código (`RN-FIJ-039`). Despliega indicador visual de procesamiento. |
| `btnCloseModal` | Botón "Close" | Botón Secundario | Habilitado | Cancela la operación en curso, cierra el modal sin alterar datos y retorna a la consola base de Planta Interna. |
| `modalAlertaCupo` | Diálogo Alerta Cupo Excedido | Diálogo Modal Bloqueante | Oculto | Desplegado cuando el subproyecto alcanzó su cupo máximo (`cantFactor`). Presenta ícono de advertencia, el mensaje `MSG-FIJ-038A` y botón "Entendido". No cierra el formulario de registro. |
| `btnCerrarAlertaCupo` | Botón "Entendido" | Botón de Diálogo | Habilitado | Cierra el diálogo de alerta `#modalAlertaCupo` y devuelve el foco al selector de Subproyecto para permitir elegir otra alternativa con cupo disponible. |
| `modalExitoRegistro` | Diálogo Confirmación Registro (`mdlConfirmacionRegistro`) | Diálogo Modal de Éxito | Oculto | Desplegado tras la persistencia satisfactoria. Muestra ícono verde de conformidad, el mensaje literal `MSG-FIJ-9200` con el código generado (`YY-XXXXXXXXXX`) y el botón "OK" (`btnOkExito`). |
| `btnOkExito` | Botón "OK" / "Aceptar" | Botón Primario de Confirmación | Habilitado | Confirma la lectura del resultado exitoso, cierra el diálogo modal `#modalExitoRegistro`, cierra el formulario de alta y actualiza reactivamente la grilla principal de la consola de obras. |
| `toastHeaderNotif` | Notificación Superior (Banner Header) | Componente Toast Global | Oculto | Despliega durante 8 segundos un mensaje flotante en la cabecera superior derecha de la interfaz con el número de Itemplan registrado y su enlace directo de consulta rápida. |
| `spnGuardandoObra` | Indicador de Carga (Spinner) | Componente de Progreso | Oculto | Se activa sobre `#btnSavePlanobra` inhabilitando clics repetidos durante la ejecución transaccional del registro. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables (SSOT)

| Código Regla | Nombre Canónico | Lógica Operativa y Restricciones | Tipo | Mensaje de Salida |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Acceso reservado estrictamente a perfiles técnicos de Integratel (TDP) con Permiso DB ID 92 (`fija:pin:gestor`) o REF-604 (`fija:pin:nacional`). Denegación absoluta a empresas contratistas (EECC). | Seguridad / Bloqueante | `MSG-GLO-001` |
| `RN-GLO-002` | Integridad y Auditoría Transaccional | Toda creación de obra genera un asiento inmutable en la bitácora transaccional con usuario, marca de tiempo ISO 8601, IP de origen, valores asignados y flag de modalidad geográfica. | Auditoría / Inmutable | — |
| `RN-FIJ-001` | Tipología Estricta Planta Interna | Todo registro generado en esta consola se clasifica obligatoriamente como Planta Interna (`idTipoPlanta = 2`), garantizando su aislamiento frente a Planta Externa u O&M. | Integridad de Dominio | — |
| `RN-FIJ-038` | Control Preventivo de Cupo por Subproyecto | Evalúa si la cantidad de obras creadas en la fase anual activa iguala o supera el cupo asignado al subproyecto ($\text{Obras Creadas} \ge \text{Cupo Máximo}$). Ante cupo agotado, bloquea inmediatamente la transacción y despliega alerta modal. | Control Presupuestal / Bloqueante | `MSG-FIJ-038A` |
| `RN-FIJ-039` | Generación de Código Itemplan PIN y Confirmación | Asignación atómica del código correlativo unívoco de 13 caracteres (`YY-XXXXXXXXXX`), fijación del estado inicial `Pre-Diseño` [ID: 1], despliegue de modal interactivo con botón "OK" y encolamiento a cotización. | Máquina de Estados / Transaccional | `MSG-FIJ-9200` |

### 3.2 Matriz Canónica de Mensajes Oficiales

| Código Formal | Tipo de Notificación UI | Canal de Presentación | Regla Vinculada | Mensaje Literal Oficial (Extraído de Pruebas Reales) |
|:---:|:---:|:---:|:---:|---|
| `MSG-FIJ-9200` | Modal de Éxito Interactivo | Diálogo Modal con botón "OK" | `RN-FIJ-039` | `"Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."` |
| `MSG-FIJ-038A` | Alerta Modal Bloqueante | Diálogo Modal de Advertencia | `RN-FIJ-038` | `"El subproyecto superó el límite de creación de itemplan para el subproyecto."` |
| `MSG-FIJ-038B` | Notificación Informativa | Mensaje Reactivo de Formulario | `RN-FIJ-038` | `"Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."` |
| `MSG-FIJ-9202` | Alerta de Validación | Mensaje Inline en Campo de Fecha | `RN-FIJ-038` | `"Debe ingresar la fecha prevista de ejecución."` |
| `MSG-FIJ-9203` | Alerta de Validación | Notificación Reactiva de Formulario | `RN-FIJ-036` | `"Seleccionar subproyecto"` |
| `MSG-FIJ-9204` | Error de Infraestructura | Alerta Modal de Sistema | `RN-GLO-002` | `"Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador."` |
| `MSG-GLO-001` | Bloqueo Institucional | Ventana Modal de Bloqueo | `RN-GLO-001` | `"El registro de Itemplan se encuentra temporalmente suspendido por mantenimiento programado."` |

---

## 4. Flujo Operativo Funcional

A continuación se detalla el flujo integral de validación de completitud, control de cupo preventivo, guardado atómico, confirmación modal y encolamiento hacia la etapa de cotización:

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor presiona 'Save Changes' (#btnSavePlanobra)"]) --> CheckForm{"¿Están completos los campos mandatorios?"}
    
    CheckForm -- "No (Campos omitidos)" --> AlertIncompleto["⚠️ Notificar campos obligatorios incompletos (MSG-FIJ-9202 / MSG-FIJ-9203)"]
    AlertIncompleto --> EnfoqueCampo["🔍 Enfocar cursor en primer campo omitido"]
    EnfoqueCampo --> FinIncompleto(["🔴 Fin: Corrección en Formulario"])
    
    CheckForm -- "Sí (Campos válidos)" --> LockUI["🔒 Activar indicador de progreso (#spnGuardandoObra) e inhabilitar botón"]
    LockUI --> CheckCupo{"RN-FIJ-038: ¿Subproyecto cuenta con cupo disponible?"}
    
    CheckCupo -- "No (Cupo Agotado)" --> ModalCupo["🔴 Alerta Modal Bloqueante (#modalAlertaCupo) - MSG-FIJ-038A: El subproyecto superó el límite de creación de itemplan"]
    ModalCupo --> UnlockUI["🔓 Reactivar controles del formulario"]
    UnlockUI --> MantenerForm["📋 Mantener modal abierto con datos intactos para rectificar subproyecto"]
    MantenerForm --> FinBloqueado(["🔴 Fin: Registro Bloqueado por Cupo"])
    
    CheckCupo -- "Sí (Cupo Disponible)" --> TxCore["⚙️ Transacción Atómica de Guardado: Descontar cupo, Generar código 13 car, Insertar Pre-Diseño ID 1, Migrar adjuntos, Asentar bitácora"]
    
    TxCore --> ModalExito["✅ Modal Interactivo de Éxito (#modalExitoRegistro / #mdlConfirmacionRegistro) - MSG-FIJ-9200 con botón OK"]
    ModalExito --> ToastNotif["📢 Desplegar código autogenerado en notificación superior (toast/banner)"]
    
    ToastNotif --> ClickOk{"Acción del Gestor en Modal de Éxito"}
    ClickOk -- "Clic en Botón 'OK' (#btnOkExito)" --> CloseForms["🚪 Cerrar diálogo modal y formulario de registro"]
    CloseForms --> RefreshGrid["🔄 Refrescar grilla principal de la consola de obras"]
    RefreshGrid --> QueueBandeja["➡️ Encolar obra en estado 'Pre-Diseño' hacia Bandeja de Cotización PIN (HU-FIJ-243)"]
    QueueBandeja --> FinExito(["🔴 Fin: Itemplan PIN Formalizado y Listo para Cotización"])
```

---

## 5. Prototipos y Estados de Interfaz To-Be

### 5.1 Estado Inicial del Formulario y Disparo de Guardado
* Al completar los datos territoriales y técnicos, el botón **"Save Changes"** (`#btnSavePlanobra`) permanece visualmente destacado en color corporativo azul marino.
* El gestor puede revisar los datos consolidados en pantalla antes de detonar la acción.

### 5.2 Estado Bloqueado por Cupo Excedido (`RN-FIJ-038`)
* Al confirmarse que el subproyecto superó su cupo máximo anual, la aplicación despliega inmediatamente la ventana modal emergente `#modalAlertaCupo`.
* La ventana contiene:
  * Encabezado de alerta con fondo blanco y franja de advertencia.
  * Ícono gráfico representativo de advertencia (`!`).
  * Título institucional: `"ALERTA DE CAPACIDAD DE SUBPROYECTO"`.
  * Mensaje literal oficial: `"El subproyecto superó el límite de creación de itemplan para el subproyecto."` (`MSG-FIJ-038A`).
  * Botón de cierre primario `"Entendido"` (`#btnCerrarAlertaCupo`).
* Al pulsar `"Entendido"`, el modal emergente de alerta se cierra, pero el formulario base `"AGREGAR PLAN OBRA"` **permanece totalmente visible y con los datos ingresados intactos**, permitiendo al Gestor cambiar únicamente el Subproyecto sin tener que reingresar central, lugar, fechas ni archivos.

### 5.3 Estado de Confirmación Exitosa (`RN-FIJ-039`)
* Tras la persistencia satisfactoria en el servidor, el sistema despliega el diálogo modal interactivo `#modalExitoRegistro` (`mdlConfirmacionRegistro`).
* La ventana contiene:
  * Ícono circular de verificación de color verde institucional (`V`).
  * Título: `"OPERACIÓN EXITOSA"`.
  * Mensaje literal con el código de 13 caracteres: `"Operación exitosa: Se registró el nuevo plan de obra con el código 26-0000000189 correctamente."` (`MSG-FIJ-9200`).
  * Botón primario interactivo: `"OK"` (`#btnOkExito`).
* En simultáneo, en la barra superior derecha de la aplicación se proyecta un banner informativo flotante con el texto:
  * `Plan de Obra PIN 26-0000000189 registrado exitosamente. Estado: Pre-Diseño. Habilitado para Cotización.`
* Al pulsar el botón `"OK"`, la ventana modal de confirmación y el formulario de registro se cierran, la consola base recarga su grilla de trabajo y el Itemplan pasa a estar disponible para que la contratista adjudicada inicie la cotización en la Bandeja de Cotización PIN (`HU-FIJ-243`).

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso 1: Alta Exitosa de Obra PIN con Cupo Disponible (Happy Path)
* **Actor:** Gestor de Integratel (TDP) con Permiso DB ID 92.
* **Precondición:** El formulario `"AGREGAR PLAN OBRA"` cuenta con todos sus datos mandatorios ingresados; el subproyecto seleccionado dispone de cupo vacante en la fase activa.
* **Secuencia de Eventos:**
  1. El gestor pulsa el botón `"Save Changes"` (`#btnSavePlanobra`).
  2. El sistema valida la integridad de los campos obligatorios.
  3. El sistema evalúa el cupo del subproyecto: se constata que las obras creadas son menores al límite planificado.
  4. El sistema descuenta una unidad del cupo disponible.
  5. El sistema emite el nuevo código de Itemplan PIN con prefijo del año en curso (`26-0000000189`).
  6. El sistema inscribe la obra con estado inicial `Pre-Diseño` (ID 1) y tipología `Planta Interna` (ID 2).
  7. El sistema migra los archivos adjuntos de sustento hacia almacenamiento permanente.
  8. El sistema inserta el asiento de trazabilidad en la bitácora transaccional con la identidad del usuario y fecha exacta.
  9. El sistema despliega el diálogo modal `#modalExitoRegistro` con el botón `"OK"` y el mensaje `MSG-FIJ-9200`.
  10. El sistema muestra la notificación superior en la cabecera.
  11. El gestor hace clic en `"OK"`, cerrando los modales y dejando la obra lista para la cotización de la contratista.

### 6.2 Caso de Uso 2: Bloqueo Preventivo por Agotamiento de Cupo (`RN-FIJ-038`)
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** El subproyecto seleccionado tiene asignado un cupo de 10 obras y ya cuenta con 10 obras registradas en el año.
* **Secuencia de Eventos:**
  1. El gestor pulsa `"Save Changes"`.
  2. El sistema detecta que $\text{Obras Creadas (10)} \ge \text{Cupo Máximo (10)}$.
  3. El sistema interrumpe de inmediato el flujo transaccional.
  4. El sistema no genera ningún código correlativo de Itemplan ni altera los registros de obras.
  5. El sistema despliega la alerta modal `#modalAlertaCupo` con el mensaje `MSG-FIJ-038A`: `"El subproyecto superó el límite de creación de itemplan para el subproyecto."`
  6. El gestor pulsa el botón `"Entendido"`.
  7. El modal de alerta se oculta; el formulario base permanece abierto con los valores previamente seleccionados.
  8. El gestor cambia el subproyecto a una alternativa con saldo disponible y procede a reintentar el guardado.

### 6.3 Caso de Uso 3: Registro bajo Modalidad Especial Sin Restricción de Zona (`?zona=true`)
* **Actor:** Jefatura o Soporte Central de TDP con Permiso REF-604.
* **Precondición:** El usuario accede mediante la ruta `/regindPI?zona=true` y seleccionó una Empresa Colaboradora distinta a la titular natural de la central técnica.
* **Secuencia de Eventos:**
  1. El gestor confirma el guardado mediante `"Save Changes"`.
  2. El sistema valida la presencia del Permiso REF-604 en la sesión activa.
  3. Se genera el código de Itemplan PIN y se persiste la obra con la EECC seleccionada.
  4. El sistema asienta de forma inmutable en la bitácora transaccional la marca de excepción geográfica junto con el identificador del usuario jefatura autorizador.
  5. Se despliega el modal interactivo de confirmación exitosa con botón `"OK"`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
Característica: Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal

  @HU-FIJ-257 @smoke @happy_path
  Escenario: Registro exitoso de Itemplan de Planta Interna con cupo disponible
    Dado que el Gestor de Integratel con rol autorizado ha completado todos los campos mandatorios en "AGREGAR PLAN OBRA"
    Y seleccionó el Subproyecto "310 - MANTENIMIENTO SALAS TECNICAS Y NUTRITION PIN" que dispone de saldo de cupos en la fase 2026
    Cuando pulsa el botón "Save Changes" (#btnSavePlanobra)
    Entonces el sistema reserva de inmediato una unidad del cupo disponible del subproyecto
    Y emite un código correlativo unívoco de Itemplan PIN con formato "26-0000000189" de exactamente 13 caracteres
    Y formaliza el expediente con estado inicial "Pre-Diseño" (ID 1) y tipología "Planta Interna" (ID 2)
    Y registra el Nombre del Plan derivado de la concatenación de la Central y el Lugar
    Y registra la traza de auditoría inmutable con la identidad del usuario y marca de tiempo
    Y despliega el diálogo modal interactivo de confirmación (#modalExitoRegistro) con botón "OK" conteniendo:
      """
      Operación exitosa: Se registró el nuevo plan de obra con el código 26-0000000189 correctamente.
      """
    Y proyecta el código generado en la notificación superior de la cabecera de la plataforma
    Y al presionar el botón "OK" la obra queda encolada y habilitada para la Bandeja de Cotización PIN (HU-FIJ-243).

  @HU-FIJ-257 @negative @cupo_superado
  Escenario: Bloqueo transaccional preventivo por cupo de subproyecto agotado (RN-FIJ-038)
    Dado que el Gestor de Integratel ha seleccionado un Subproyecto que cuenta con 10 obras creadas de un límite máximo de 10
    Cuando pulsa el botón "Save Changes" (#btnSavePlanobra)
    Entonces el sistema detecta que la cantidad de obras creadas iguala o supera el cupo máximo autorizado
    Y aborta de inmediato la transacción de guardado
    Y no genera ningún código de Itemplan ni realiza inserciones en los registros de obras
    Y despliega la alerta modal bloqueante (#modalAlertaCupo) mostrando el mensaje literal:
      """
      El subproyecto superó el límite de creación de itemplan para el subproyecto.
      """
    Y mantiene el formulario "AGREGAR PLAN OBRA" completamente visible con los datos intactos para permitir rectificar el subproyecto.

  @HU-FIJ-257 @validation @campos_incompletos
  Escenario: Detección y notificación de campos mandatorios no diligenciados
    Dado que el Gestor no ha seleccionado la Central técnica o la Fecha Prevista de Ejecución
    Cuando pulsa el botón "Save Changes" (#btnSavePlanobra)
    Entonces el sistema no realiza ninguna consulta de cupos ni intento de persistencia
    Y resalta en color de alerta los controles no completados
    Y despliega la notificación reactiva oficial "Debe ingresar la fecha prevista de ejecución." (MSG-FIJ-9202)
    Y posiciona el foco visual del usuario en el primer campo requerido omitido.

  @HU-FIJ-257 @alternative @sin_restriccion_zona
  Escenario: Creación de obra y auditoría de excepción territorial en modalidad sin restricción zonal
    Dado que un usuario con Permiso REF-604 opera en la ruta "/regindPI?zona=true"
    Y seleccionó voluntariamente una Empresa Colaboradora no asignada a la central geográfica
    Cuando confirma el guardado mediante el botón "Save Changes" (#btnSavePlanobra)
    Entonces el sistema emite el Itemplan PIN de 13 caracteres asignado a dicha contrata alternativa
    Y asienta en la bitácora transaccional la marca de excepción geográfica con el ID del usuario autorizador
    Y despliega el diálogo modal interactivo de confirmación exitosa con botón "OK".

  @HU-FIJ-257 @security @sod_contratistas
  Escenario: Denegación de acceso y bloqueo de creación a perfiles de empresas contratistas
    Dado que un usuario autenticado con perfil de Empresa Colaboradora (perfiles 127 o 107) intenta enviar la petición de guardado
    Cuando el sistema evalúa la sesión del usuario
    Entonces interrumpe la ejecución por segregación de funciones (SoD)
    Y deniega la operación impidiendo la alteración de cupos o emisión de obras.
```

---

## 8. Evidencias Visuales As-Is y Trazabilidad de Assets

A continuación se presentan las evidencias visuales extraídas de pruebas directas en el entorno del sistema, que respaldan el diseño de los diálogos y mensajes interactivos:

### 8.1 Evidencia de Alerta Bloqueante por Cupo Agotado (`RN-FIJ-038`)
La siguiente captura evidencia el diálogo emergente bloqueante que se despliega de forma inmediata cuando el subproyecto sobrepasa el límite máximo configurado, impidiendo el avance del guardado y emitiendo el mensaje oficial `MSG-FIJ-038A`:

![Alerta de Cupo Excedido de Subproyecto](assets/Limite%20de%20itemplan%20para%20el%20SUB.png)

* **Elemento Identificado:** Ventana modal de advertencia `#modalAlertaCupo`.
* **Texto Verificado:** *"El subproyecto superó el límite de creación de itemplan para el subproyecto."*
* **Comportamiento As-Is:** Bloqueo de la operación de guardado y mantención del formulario en edición.

---

### 8.2 Evidencia de Confirmación Exitosa de Registro con Botón "OK" (`RN-FIJ-039`)
La siguiente captura muestra la ventana modal interactiva de confirmación que emerge tras la persistencia exitosa de la obra, conteniendo el código único de Itemplan emitido (`26-XXXXXXXXXX`), el mensaje literal `MSG-FIJ-9200` y el botón interactivo "OK":

![Confirmación Exitosa de Registro de Itemplan](assets/Registro%20exitoso.png)

* **Elemento Identificado:** Diálogo modal interactivo `#modalExitoRegistro` (`mdlConfirmacionRegistro`) y notificación flotante superior.
* **Texto Verificado:** *"Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."*
* **Comportamiento As-Is:** Presentación del botón "OK", cierre ordenado del formulario al pulsarlo y habilitación inmediata en el flujo de cotización.

---

## 9. Dependencias e Integraciones Funcionales

### 9.1 Historias Precedentes (Insumos Obligatorios)
* **`HU-FIJ-255` (Despliegue de Modal y Resolución Territorial de Central y EECC):** Provee la interfaz base del modal `#modalRegistrarPlanobra`, la cascada determinística Proyecto $\rightarrow$ Subproyecto $\rightarrow$ Central $\rightarrow$ Zonal y la conmutación de EECC (modo estándar bloqueada vs modo sin restricción de zona libre).
* **`HU-FIJ-256` (Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos):** Provee la captura del campo Lugar, la concatenación automática hacia el Nombre del Plan, selectores de fecha de inicio y previsión, y la gestión de archivos adjuntos preliminares en staging temporal.

### 9.2 Historia Sucesora (Habilitación Operativa)
* **`HU-FIJ-243` (Bandeja de Cotización PIN - Hito 9.2):** Al formalizarse la creación del Itemplan en estado `Pre-Diseño` (ID 1), el expediente queda disponible y encolado en la Bandeja de Cotización PIN para que la Empresa Colaboradora asignada inicie la inspección técnica de sala y valorización de partidas.

### 9.3 Dependencias Transversales
* **Módulo de Usuarios (`usuarios`):** Validación de identidad, perfiles de seguridad autorizados bajo Permiso DB ID 92 y REF-604, y extracción de claims JWT para auditoría.

---

## 10. Quality Gates Funcionales y Criterios de Aceptación de Entrega

* **G1: Verificación de Bloqueo de Cupo:** Demostración en pruebas de que un subproyecto con cupo colmado despliega invariablemente `#modalAlertaCupo` con el mensaje `MSG-FIJ-038A` sin generar registros ni consumir correlativos.
* **G2: Formato de Identificador Unívoco:** Comprobación de que el 100% de los códigos emitidos cumplen la estructura canónica `YY-XXXXXXXXXX` de 13 caracteres con prefijo de año vigente.
* **G3: Estado Inicial y Tipología Conforme:** Constatación de que la obra nace estrictamente en estado `Pre-Diseño` (ID 1) y clasificada como `Planta Interna` (ID 2).
* **G4: Trazabilidad y Bitácora Inmutable:** Verificación de que cada alta exitosa genera su asiento correspondiente en la bitácora de auditoría con la identidad del usuario y fecha exacta.
* **G5: Usabilidad de Cierre con Botón OK:** Comprobación de que al pulsar el botón "OK" del modal de éxito, la aplicación concluye el flujo de alta y actualiza la consola de obras sin requerir refrescos manuales de página.
