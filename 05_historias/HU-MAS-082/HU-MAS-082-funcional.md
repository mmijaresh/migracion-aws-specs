# Especificación Funcional: HU-MAS-082

## Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-082`
* **Título:** Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Presupuesto y Finanzas OPEX
* **Bounded Context:** Presupuesto
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-PRE-PROV` (`02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 6.00 Story Points (20.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En la gestión presupuestaria de proyectos de despliegue móvil y fijo, las asignaciones cuádruplas vinculan a un Promotor institucional con una Línea de Gasto Operativo (OPEX), una Empresa Colaboradora (contratista) y una Sub-línea autorizada. Durante el ciclo de vida del contrato marco, surgen circunstancias operativas en las que:
1. Una contrata suspende temporalmente sus operaciones en campo o entra en proceso de auditoría.
2. El contrato marco con la empresa colaboradora vence y no debe admitir más órdenes de compra bajo esa línea presupuestal.
3. Se requiere corregir la asignación de sub-línea sin alterar la historia financiera de las órdenes de compra emitidas previamente.

Para salvaguardar la trazabilidad presupuestal e histórica de auditoría, queda terminantemente prohibida la eliminación física del registro. En su lugar, el sistema provee un mecanismo interactivo de **suspensión operativa (Soft Delete)** que conmuta el estado de la asignación a `INACTIVO`, bloqueando inmediatamente la cotización y generación de órdenes de compra en el downstream operativo (`RN-MAS-022`), manteniendo la capacidad de reactivar la relación cuando la situación administrativa se regularice.

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas):** Responsable de evaluar la vigencia del contrato de la contrata, actualizar los parámetros de la sub-línea y suspender o reactivar la asignación presupuestal.
* **Supervisor de Finanzas:** Responsable de auditar las suspensiones operativas y supervisar el impacto presupuestario en las órdenes de compra.
* **Administrador del Sistema:** Cuenta con privilegios plenos de mantenimiento correctivo y auditoría global.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Consulta asíncrona de la asignación seleccionada desde la consola principal (`HU-MAS-080`).
  * Despliegue del diálogo modal reactivo de edición con valores vigentes precargados.
  * Modificación de la sub-línea asignada manteniendo la consistencia con el proveedor seleccionado.
  * Conmutación de estado operativo entre `ACTIVO` e `INACTIVO` con advertencia explícita de impacto.
  * Diálogo de confirmación previo a la persistencia para evitar modificaciones accidentales.
  * Notificación visual y actualización inmediata de la fila correspondiente en la grilla principal.
* **Fuera del Alcance:**
  * Eliminación física definitiva de registros de asignación en la base de datos.
  * Modificación de partidas de inversión de capital (CAPEX) correspondientes a PEPs y Grafos.
  * Procesamiento masivo por archivo de hoja de cálculo (atendido en `HU-MAS-083`).

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador en Consola HU-MAS-080"]) --> ClickEditar["Operador presiona icono o botón 'Editar' en fila de asignación"]
    ClickEditar --> ObtenerDetalle["Sistema consulta asíncronamente detalle de asignación existente"]
    ObtenerDetalle --> ValidaExiste{"¿Asignación existe en sistema?"}
    
    ValidaExiste -- "No (Error 404)" --> ErrorNotFound["Notificación de error MSG-MAS-PRV-004 y aborto de apertura"]
    ValidaExiste -- "Sí" --> AbrirModal["Abre diálogo modal mdlEditLineaOpexProv con datos precargados"]
    
    AbrirModal --> Interaccion{"¿Qué acción realiza el usuario?"}
    
    Interaccion -- "Cancelar / Cerrar" --> Descartar["Cierra modal sin persistir cambios en el sistema"]
    Interaccion -- "Modificar Parámetros / Estado" --> ModificarValores["Usuario altera sub-línea o conmuta cboEditEstado a INACTIVO / ACTIVO"]
    
    ModificarValores --> ClickGuardar["Usuario presiona botón 'btnGuardarEdicion'"]
    ClickGuardar --> ValidaCambios{"¿Formulario fue modificado y es válido?"}
    
    ValidaCambios -- "No (Pristine o Inválido)" --> BloquearBoton["Botón se mantiene deshabilitado"]
    ValidaCambios -- "Sí" --> AbrirConfirmacion["Muestra diálogo de confirmación dlgConfirmarEdicion con advertencia"]
    
    AbrirConfirmacion --> DecisionConfirmacion{"¿Usuario confirma cambio?"}
    DecisionConfirmacion -- "Rechazar / Cancelar" --> AbrirModal
    DecisionConfirmacion -- "Aceptar" --> TransmitirBackend["Envía petición de actualización con auditoría inmutable"]
    
    TransmitirBackend --> ProcesoPersistencia{"¿Actualización exitosa?"}
    ProcesoPersistencia -- "Conflicto / Error" --> ErrorPersistencia["Toast de alerta MSG-MAS-PRV-008 o MSG-MAS-PRV-009"]
    ProcesoPersistencia -- "Éxito" --> Exito["Persiste nuevo estado y parámetros con usuario y marca de tiempo"]
    
    Exito --> NotificarExito["Muestra toast de éxito MSG-MAS-SUC-082"]
    NotificarExito --> RefrescarGrilla["Cierra modal y actualiza badge de estado en grilla HU-MAS-080"]
    RefrescarGrilla --> Fin(["🔴 Fin del Proceso"])
```

### 3.1 Descripción de Etapas del Proceso
1. **Invocación desde Consola:** El usuario localiza la asignación en la bandeja de consulta (`HU-MAS-080`) y presiona la acción de edición en la fila deseada.
2. **Carga y Precarga del Modal:** El sistema obtiene los atributos vigentes de la asignación y despliega la ventana modal, bloqueando la interacción con la pantalla de fondo. Los controles se inicializan en estado no modificado (*pristine*).
3. **Edición de Parámetros o Estado:**
   * Si el usuario conmuta el estado a `INACTIVO`, el sistema prepara la advertencia de suspensión de órdenes de compra.
   * Si el usuario selecciona otra sub-línea disponible para la contrata, se valida que la combinación no colisione con otra asignación preexistente.
4. **Confirmación Obligatoria:** Al pulsar "Guardar Modificaciones", se activa un diálogo modal de confirmación (`dlgConfirmarEdicion`) que explicita el cambio de estado (`ACTIVO` $\rightarrow$ `INACTIVO` o viceversa) y el impacto operativo downstream.
5. **Persistencia y Actualización Reactiva:** Confirmada la acción, el sistema actualiza la asignación, registra la auditoría con el usuario en sesión y timestamp, cierra el modal, exhibe el mensaje de confirmación y actualiza el badge de estado en la grilla sin requerir una recarga completa de la página.

---

## 4. Matriz de Componentes UI y Controles Funcionales

Todos los identificadores de controles se apegan a la convención canónica de interfaces corporativas (`mdl`, `frm`, `lbl`, `cbo`, `btn`, `dlg`, `spn`, `tst`).

| Identificador Control | Tipo de Elemento | Obligatorio | Estado Inicial | Comportamiento y Validación Funcional |
|---|---|:---:|:---:|---|
| `mdlEditLineaOpexProv` | Diálogo Modal | Sí | Oculto | Ventana emergente con backdrop bloqueante. Presenta cabecera con el ID de asignación y cuerpo estructurado en campos clave. |
| `frmEditLineaOpexProv` | Formulario Reactivo | Sí | Habilitado | Mantiene el control del ciclo de vida de los campos. Permanece sin cambios (*pristine*) hasta que el usuario modifique algún valor. |
| `lblEditIdAsignacion` | Etiqueta de Texto | Sí | Solo lectura | Muestra el código numérico identificador de la asignación en tipografía diferenciada. No editable. |
| `cboEditPromotor` | Selector Dropdown | Sí | Precargado | Despliega el catálogo de Promotores institucionales disponibles. Permite seleccionar una entidad distinta si la gestión presupuestal lo requiere. |
| `cboEditLineaOrigen` | Selector Dropdown | Sí | Precargado | Despliega las Líneas OPEX de origen configuradas. Permite reasignar la línea presupuestal. |
| `cboEditProveedor` | Selector Dropdown | Sí | Precargado | Despliega las Empresas Colaboradoras activas. Si se altera, desencadena la actualización en cascada del catálogo de sub-líneas. |
| `cboEditLineaProv` | Selector Dropdown | Sí | Precargado | Despliega las sub-líneas operativas autorizadas para la contrata seleccionada. Campo obligatorio. |
| `cboEditEstado` | Selector / Conmutador | Sí | Precargado | Permite alternar entre los estados `ACTIVO` e `INACTIVO`. Destacado con distintivo visual contextual (verde para activo, gris/rojo para inactivo). |
| `dlgConfirmarEdicion` | Diálogo de Confirmación | Sí | Oculto | Ventana modal subordinada que solicita ratificación explícita de la operación, destacando el impacto en la emisión de órdenes de compra. |
| `btnGuardarEdicion` | Botón de Acción Principal | Sí | Deshabilitado | Se activa únicamente si el formulario presenta cambios válidos respecto al estado inicial. Desencadena la apertura de confirmación. |
| `btnCancelarEdicion` | Botón Secundario | No | Habilitado | Descarta los cambios locales, cierra el diálogo modal y restituye el control a la bandeja principal sin alterar el sistema. |
| `spnActualizando` | Indicador de Progreso | No | Oculto | Se visualiza sobre el botón principal durante el tiempo de procesamiento de la actualización. |
| `tstNotificacionEdicion` | Notificación Flotante | No | Oculto | Mensaje temporal de éxito o advertencia en la esquina superior de la interfaz tras concluir la operación. |

---

## 5. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica y Validación Funcional | Impacto Operativo |
|---|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La asignación presupuestal gestionada pertenece con exclusividad al gasto operativo (OPEX). No admite vinculaciones con elementos PEP ni grafos de capital. | Evita cruces indebidos entre cuentas de gasto corriente y cuentas de capital de inversión. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | Si la asignación pasa a estado `INACTIVO` (`Soft Delete`), la contrata queda inhabilitada de forma inmediata para recibir nuevas órdenes de compra bajo dicha sub-línea. | Bloqueo preventivo en downstream de contrataciones y liquidaciones operativas. |
| `RN-GLO-001` | Auditoría Inmutable y Prohibición de Eliminación Física | Queda estrictamente prohibida la eliminación física del registro en la base de datos. Cualquier cese de funciones debe efectuarse vía suspensión lógica, registrando el usuario y fecha de modificación. | Trazabilidad histórica completa ante auditorías financieras y de proyectos. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | La modificación de asignaciones requiere contar con sesión activa y los privilegios funcionales de Analista GETEC, Supervisor de Finanzas o Administrador. | Seguridad y control de acceso basado en roles corporativos. |

---

## 6. Catálogo de Mensajes del Sistema (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Desencadenante / Acción Requerida |
|---|:---:|---|---|
| `MSG-MAS-SUC-082` | Éxito | `"Asignación de Línea OPEX Proveedor actualizada exitosamente."` | Se despliega en notificación toast tras confirmar y persistir la edición o cambio de estado. |
| `MSG-MAS-CNF-082` | Confirmación | `"¿Está seguro de cambiar el estado de la asignación a {nuevoEstado}?"` | Diálogo emergente previo a la persistencia. Si el nuevo estado es `INACTIVO`, se añade: *"Esta acción suspenderá la emisión de nuevas órdenes de compra para esta contrata y línea."* |
| `MSG-MAS-PRV-001` | Error / Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Ocurre cuando el token de seguridad del usuario ha caducado antes de completar la operación. |
| `MSG-MAS-PRV-004` | Error / Datos | `"Hubo un error al recibir el id."` | Ocurre si el identificador de asignación no es reconocido o no existe en los registros activos del sistema. |
| `MSG-MAS-PRV-008` | Error / Operación | `"Hubo un error al actualizar la linea opex proveedor."` | Falla genérica en la persistencia o pérdida de conectividad durante la actualización. |
| `MSG-MAS-PRV-009` | Error / Unicidad | `"La asignación ingresada ya existe para este proveedor y línea."` | Se dispara si el usuario altera los parámetros generando una combinación idéntica a otra asignación ya registrada. |

---

## 7. Casos de Uso y Escenarios de Prueba Gherkin (BDD Exhaustivos)

```gherkin
@HU-MAS-082 @smoke @happy_path @update
Escenario: Actualización exitosa de parámetros de una asignación de Línea OPEX Proveedor
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" seleccionó la asignación ID "145" en la grilla principal
  Y abrió el modal "mdlEditLineaOpexProv" con los datos precargados
  Cuando modifica la sub-línea asignada seleccionando "MANTENIMIENTO PREVENTIVO MÓVIL" en "cboEditLineaProv"
  Y presiona el botón "btnGuardarEdicion"
  Y confirma la operación en el diálogo "dlgConfirmarEdicion"
  Entonces el sistema valida la coherencia de la nueva asignación
  Y persiste la actualización registrando el usuario en sesión y la marca de tiempo según "RN-GLO-001"
  Y cierra el modal y despliega la notificación toast "MSG-MAS-SUC-082"
  Y la grilla principal actualiza la fila reflejando los nuevos valores

@HU-MAS-082 @happy_path @soft_delete
Escenario: Suspensión lógica de asignación presupuestal (Soft Delete)
  Dado que la asignación ID "145" se encuentra en estado "ACTIVO"
  Cuando el operador abre el modal de edición y cambia el selector "cboEditEstado" a "INACTIVO"
  Y pulsa "btnGuardarEdicion"
  Entonces se despliega el diálogo confirmatorio advirtiendo sobre el bloqueo de órdenes de compra
  Cuando el usuario confirma la acción
  Entonces el sistema actualiza el estado a inactivo sin eliminar el registro físico
  Y cierra el diálogo modal
  Y la grilla principal muestra el badge "INACTIVO" en distintivo visual gris/rojo para dicha fila

@HU-MAS-082 @happy_path @reactivation
Escenario: Reactivación operativa de una asignación suspendida previamente
  Dado que la asignación ID "145" se encuentra en estado "INACTIVO"
  Cuando el operador abre el modal de edición y cambia el selector "cboEditEstado" a "ACTIVO"
  Y confirma la actualización
  Entonces el sistema actualiza el estado a activo
  Y la contrata queda rehabilitada para emitir órdenes de compra bajo dicha línea
  Y la grilla principal muestra el badge "ACTIVO" en distintivo visual verde

@HU-MAS-082 @negative @not_found
Escenario: Error al intentar editar un identificador de asignación inexistente
  Dado que se invoca la edición con un identificador ID "999999" que no existe en el sistema
  Cuando se envía la petición de consulta o actualización
  Entonces el sistema responde con error de recurso no encontrado y el mensaje "MSG-MAS-PRV-004"
  Y la interfaz notifica el error y no abre el formulario modal

@HU-MAS-082 @negative @duplicate
Escenario: Rechazo por conflicto de duplicidad de asignación cuádrupla al editar
  Dado que existe previamente una asignación activa con Promotor "TDP", Línea Origen "PLANTA EXTERNA", Proveedor "COBRA" y Sub-línea "REDES ACCESO"
  Y el operador edita otra asignación asignándole exactamente esa misma combinación
  Cuando presiona "btnGuardarEdicion" y confirma la operación
  Entonces el sistema bloquea la persistencia y muestra el mensaje de error "MSG-MAS-PRV-009"
  Y el modal de edición permanece abierto para que el operador corrija los valores

@HU-MAS-082 @alternative @cancel
Escenario: Descarte voluntario de modificaciones en formulario de edición
  Dado que el operador modificó el estado o la línea en el modal de edición
  Cuando presiona el botón "btnCancelarEdicion" o la tecla Escape
  Entonces el modal se cierra de inmediato
  Y los cambios temporales se descartan sin afectar los registros del sistema
```

---

## 8. Interacciones con Otros Módulos y Dependencias

* **Módulo Precedente:** `HU-MAS-080` (Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor). Es el punto de entrada que suministra el identificador de asignación y recibe la notificación de actualización para refrescar la grilla.
* **Módulo Colaborador:** `HU-MAS-081` (Registro Unitario Interactivo de Asignación Cuádrupla). Comparte el mismo dominio de negocio y catálogos de soporte.
* **Módulos Downstream Impactados:**
  * Bandeja de Generación y Validación de Órdenes de Compra OPEX: Si una asignación pasa a `INACTIVO`, este módulo bloquea automáticamente la adjudicación de ítems presupuestales a la empresa colaboradora (`RN-MAS-022`).
  * Módulo de Certificación OPEX: No permite certificar órdenes vinculadas a asignaciones suspendidas sin autorización de excepción financiera.

---

## 9. Validaciones de Datos y Tratamiento de Errores

| Escenario de Error | Condición Disparadora | Comportamiento del Sistema | Mensaje Mostrado |
|---|---|---|---|
| Identificador inexistente | Apertura de modal con ID nulo, alterado o no encontrado en el sistema. | Se aborta la visualización del modal y se emite notificación de error. | `MSG-MAS-PRV-004` |
| Formulario sin modificaciones | El usuario pulsa guardar sin haber modificado ningún campo respecto a la carga original. | El botón principal permanece deshabilitado; no se emite ninguna petición. | N/A (Control de interfaz) |
| Duplicidad de combinación | Al modificar parámetros, la combinación resultante colisiona con otra asignación existente. | Se interrumpe la persistencia; se mantiene el modal abierto con foco en el selector en conflicto. | `MSG-MAS-PRV-009` |
| Expiración de credenciales | Caducidad de la sesión durante la interacción con el modal. | Redirección a la pantalla de autenticación con preservación del contexto operativo. | `MSG-MAS-PRV-001` |
| Falla de conectividad | Pérdida de enlace con los servicios de persistencia durante la confirmación. | Cierre del indicador de progreso y despliegue de alerta de error transaccional. | `MSG-MAS-PRV-008` |

---

## 10. Glosario de Términos de Negocio

* **Asignación Cuádrupla OPEX:** Vínculo contractual y financiero único compuesto por: Promotor + Línea OPEX Origen + Empresa Colaboradora + Sub-línea de Gasto Operativo.
* **Empresa Colaboradora (Contrata / Proveedor):** Persona jurídica homologada para la ejecución material y técnica de actividades de obra, mantenimiento y despliegue.
* **Línea OPEX:** Partida o bolsón presupuestario destinado al financiamiento de operaciones corrientes, mantenimiento y reparaciones.
* **Soft Delete (Suspensión Lógica):** Técnica operativa y de datos consistente en marcar un registro como inactivo o suspendido sin eliminarlo físicamente, garantizando la auditoría e integridad referencial histórica.
* **Pristine:** Estado de un formulario reactivo en el cual ningún campo ha sido alterado por el usuario desde su carga inicial.

