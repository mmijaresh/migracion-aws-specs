# Especificación Funcional: HU-MAS-086

## Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-086`
* **Título:** Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra Grupal (Bolsa Móvil)
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Alta
* **Estimación:** 8.00 Story Points (28.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En el modelo operativo de Más Despliegue, la emisión y atención de compromisos financieros para el despliegue móvil se canaliza a través de bolsas presupuestales consolidadas. Tras superar el proceso de pre-validación multicriterio (`HU-MAS-085`), donde se comprueba la consistencia de los códigos de solicitud, las tolerancias de costos y la unicidad de las órdenes de compra emitidas por SAP ERP, el sistema requiere un mecanismo formal de **Liquidación Transaccional Batch**.

Esta operación constituye el hito contractual donde los datos de liquidación provistos por SAP (Número de Orden de Compra, Cesta de Compras y Costo Liquidado) se asientan de manera atómica e irreversible sobre las solicitudes de bolsa pendientes. La operación garantiza consistencia financiera y trazabilidad completa mediante:
1. La conmutación del estado de las solicitudes a **ATENDIDO**, registrando fecha y usuario responsable de la atención.
2. La actualización del contenedor macro de la bolsa de acuerdo con la modalidad procesada:
   - **Modalidad Creación de OC:** Asignación formal de la Orden de Compra y Cesta, transicionando el contenedor macro a **EN OBRA**.
   - **Modalidad Edición de OC:** Actualización del Costo Liquidado SAP, transicionando el contenedor macro a **TERMINADO**.
   - **Modalidad Anulación de OC:** Desvinculación de la Orden de Compra y transicionando el contenedor macro a **ANULADO**.
3. El registro mandatorio de la auditoría delta para cada solicitud y contenedor afectado.
4. El principio de atomicidad absoluta: ante cualquier error o inconsistencia en una sola solicitud del lote, se cancela y revierte la totalidad de la transacción.

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas / Gestión Económica):** Operador responsable de revisar el resumen del lote pre-validado, disparar la atención masiva y confirmar la transacción en el diálogo modal.
* **Supervisor de Finanzas:** Supervisa la consistencia de las liquidaciones batch y audita el histórico de solicitudes atendidas.
* **Administrador del Sistema:** Administra privilegios de ejecución y audita los registros de trazabilidad ante discrepancias contractuales.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Habilitación condicional del botón de atención masiva basada en la existencia de al menos una solicitud válida en la grilla.
  * Despliegue del diálogo modal confirmatorio con el resumen cuantitativo del lote a procesar (total de registros conformes e indicación de la modalidad activa).
  * Ejecución atómica de la liquidación en bloque en el servidor para las tres modalidades operativas (Creación, Edición y Anulación).
  * Transición de estados de las solicitudes a Atendido y actualización sincrónica del contenedor macro de bolsa.
  * Registro de auditoría delta de movimientos para trazabilidad histórica.
  * Notificación visual inmediata del resultado del procesamiento (éxito total o reversión integral ante fallas).
* **Fuera del Alcance:**
  * Carga inicial, lectura y pre-validación de la hoja de cálculo Excel (cubierto en `HU-MAS-085`).
  * Propagación automática de estados a las obras hijas vinculadas a la bolsa (mecanismo Fast-Track cubierto en `HU-MAS-087`).
  * Interfaz de emisión o sincronización directa con los servicios web nativos de SAP ERP.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Grilla con Pre-validación Exitosa (HU-MAS-085)"]) --> EvaluarRegistros{"¿Existen registros válidos > 0?"}
    
    EvaluarRegistros -- No --> DeshabilitarBoton["Deshabilitar botón de acción 'btnAtenderMasivoPrincipal'"]
    DeshabilitarBoton --> FinInactivo(["🔴 Fin: Espera de corrección de archivo"])
    
    EvaluarRegistros -- Sí --> HabilitarBoton["Habilitar botón de acción 'btnAtenderMasivoPrincipal'"]
    HabilitarBoton --> ClickAtender["Analista pulsa 'btnAtenderMasivoPrincipal'"]
    
    ClickAtender --> AbrirModal["Desplegar diálogo modal de confirmación 'dlgConfirmarAtencionMasiva'"]
    AbrirModal --> MostrarResumen["Mostrar conteo de solicitudes válidas e importe total a procesar"]
    MostrarResumen --> DecisionConfirmacion{"¿Analista confirma operación?"}
    
    DecisionConfirmacion -- Cancela --> CancelarAccion["Analista pulsa 'btnCancelarAtencionBatch'"]
    CancelarAccion --> CerrarModal["Cerrar diálogo modal y mantener grilla intacta"]
    CerrarModal --> FinCancelado(["🔴 Fin: Operación descartada por usuario"])
    
    DecisionConfirmacion -- Confirma --> ClickConfirmar["Analista pulsa 'btnConfirmarAtencionBatch'"]
    ClickConfirmar --> BloquearUI["Activar indicador de espera 'spnGuardandoLiquidacionBatch' y deshabilitar controles"]
    BloquearUI --> EnviarBatch["Transmitir identificadores y datos de liquidación al servidor"]
    
    EnviarBatch --> ValidarServidor{"¿Transacción atómica exitosa?"}
    
    ValidarServidor -- Falla / Error --> RollbackTotal["Revertir transacción íntegramente en servidor"]
    RollbackTotal --> NotificarError["Desplegar alerta de error 'MSG-MAS-ERR-086'"]
    NotificarError --> DesbloquearUI["Restablecer controles de interfaz"]
    DesbloquearUI --> FinError(["🔴 Fin: Transacción revertida"])
    
    ValidarServidor -- Éxito --> ActualizarSolicitudes["Actualizar solicitudes a estado 'ATENDIDO'"]
    ActualizarSolicitudes --> EvaluarTipo{"Evaluar modalidad de lote"}
    
    EvaluarTipo -- Creación --> ActualizarCreacion["Asignar OC y Cesta al contenedor macro, transicionar a 'EN OBRA'"]
    EvaluarTipo -- Edición --> ActualizarEdicion["Actualizar Costo SAP del contenedor macro, transicionar a 'TERMINADO'"]
    EvaluarTipo -- Anulación --> ActualizarAnulacion["Desvincular OC del contenedor macro, transicionar a 'ANULADO'"]
    
    ActualizarCreacion --> RegistrarAuditoria["Generar registros de auditoría delta de solicitud y contenedor"]
    ActualizarEdicion --> RegistrarAuditoria
    ActualizarAnulacion --> RegistrarAuditoria
    
    RegistrarAuditoria --> NotificarExito["Mostrar notificación de confirmación 'MSG-MAS-OCG-027'"]
    NotificarExito --> LimpiarGrilla["Limpiar grilla de trabajo y restablecer controles"]
    LimpiarGrilla --> EvaluarFastTrack{"¿Modalidad Creación de OC?"}
    
    EvaluarFastTrack -- Sí --> InvocarFastTrack["Derivar orquestación al motor Fast-Track (HU-MAS-087)"]
    EvaluarFastTrack -- No --> RedirigirBandeja["Retornar a bandeja principal de consultas"]
    
    InvocarFastTrack --> FinExito(["🟢 Fin: Liquidación completada y Fast-Track iniciado"])
    RedirigirBandeja --> FinExito
```

---

## 4. Matriz de Componentes de Interfaz y Controles de Pantalla

| Identificador de Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `btnAtenderMasivoPrincipal` | Botón de Acción Principal | **Sí** | Abre el diálogo de confirmación para procesar las solicitudes válidas. Dispara evento al pulsar. | Habilitado estrictamente si el conteo de solicitudes válidas es mayor a cero. Permanece deshabilitado durante la pre-validación o si existen cero registros conformes. |
| `dlgConfirmarAtencionMasiva` | Diálogo Modal de Confirmación | **Sí** | Contenedor modal con fondo bloqueante que previene interacciones accidentales fuera del cuadro de diálogo. | Despliega el resumen de registros a liquidar y exige confirmación explícita para evitar ejecuciones involuntarias. |
| `lblResumenConfirmacionLote` | Etiqueta Informativa de Resumen | **Sí** | Informa el volumen total de solicitudes conformes y la modalidad activa sujeta a liquidación. | Muestra el texto dinámico: "¿Está seguro de liquidar y atender {X} solicitudes de bolsa en modalidad {Tipo}?". |
| `btnConfirmarAtencionBatch` | Botón de Confirmación en Modal | **Sí** | Ordena el inicio del procesamiento atómico en el servidor. Dispara evento al pulsar. | Cierra el diálogo modal, activa el indicador de bloqueo global y envía la solicitud al backend. |
| `btnCancelarAtencionBatch` | Botón de Cancelación en Modal | **No** | Cancela la acción de guardado sin alterar ningún dato en el sistema. Dispara evento al pulsar. | Cierra el cuadro modal de confirmación y retorna el foco a la grilla de diagnóstico. |
| `spnGuardandoLiquidacionBatch` | Indicador Visual de Progreso | **No** | Informa al usuario que la transacción en bloque se encuentra en curso en el servidor. | Superposición modal que bloquea la pantalla e impide acciones concurrentes mientras dura el commit. |
| `tstNotificacionLiquidacion` | Componente de Notificación | **No** | Comunica el resultado final de la transacción al usuario. | Presenta mensaje de confirmación de éxito o mensaje de alerta ante reversión del lote. |

---

## 5. Reglas de Negocio Funcionales (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La liquidación respeta la naturaleza de financiamiento de la bolsa, canalizando las imputaciones hacia la estructura presupuestal correspondiente según el tipo de proyecto.
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal):** La actualización transaccional se efectúa de manera sincrónica sobre la solicitud de bolsa individual y sobre el contenedor macro de la bolsa que agrupa las obras.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** La Orden de Compra y Cesta registradas amparan formalmente el techo presupuestal consolidado del grupo de obras hijas.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal y Contrato Marco):** La persistencia valida en el servidor que los contratos marco se encuentren vigentes y activos al momento de confirmar la transacción.
* **`RN-MAS-023` (Tolerancia de Variación de Costo SAP vs Cotización Web):** Confirma que los montos a liquidar cumplan los umbrales de tolerancia financiera verificados en la fase de pre-validación.
* **`RN-MAS-024` (Unicidad de Orden de Compra en Carga Masiva):** La transacción verifica que ninguna de las órdenes de compra a registrar haya sido asignada concurrentemente a otra bolsa en el sistema.
* **`RN-GLO-001` (Auditoría Inmutable del Sistema):** Cada actualización de solicitud y contenedor macro genera un registro inmutable de trazabilidad detallando usuario, fecha, hora, estado previo y nuevo estado.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** El usuario debe contar con una sesión activa y poseer los privilegios correspondientes de analista de gestión económica o supervisor de finanzas.

---

## 6. Mensajería Oficial del Sistema

| Código de Mensaje | Tipo de Mensaje | Texto Oficial del Sistema | Criterio de Activación |
|---|:---:|---|---|
| `MSG-MAS-OCG-027` | Confirmación Exitosa | `"Todos los registros fueron procesados correctamente"` | Presentado tras concluir satisfactoriamente la transacción atómica de liquidación del lote. |
| `MSG-MAS-CNF-086` | Confirmación de Usuario | `"¿Está seguro de liquidar masivamente las {totalValidos} solicitudes de orden de compra grupal validadas?"` | Desplegado en el cuadro modal antes de enviar la orden de persistencia al servidor. |
| `MSG-MAS-OCG-001` | Bloqueo por Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Disparado cuando el token de seguridad del usuario ha caducado al intentar confirmar la acción. |
| `MSG-MAS-ERR-086` | Error de Transacción | `"Error transaccional al procesar la liquidación masiva de bolsas. Se ejecutó reversión total."` | Presentado cuando ocurre una excepción en el servidor, garantizando que no queden datos parcialmente grabados. |

---

## 7. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-086 @smoke @happy_path @commit
Escenario: Liquidación transaccional exitosa de lote en modalidad Creación de OC Grupal
  Dado que el analista visualiza la grilla con 15 solicitudes de bolsa válidas en modalidad "Creación de OC"
  Y el botón "btnAtenderMasivoPrincipal" se encuentra habilitado
  Cuando el analista pulsa el botón "btnAtenderMasivoPrincipal"
  Entonces el sistema despliega el diálogo modal "dlgConfirmarAtencionMasiva"
  Y la etiqueta "lblResumenConfirmacionLote" muestra la confirmación para 15 solicitudes en modalidad "Creación de OC"
  Cuando el analista pulsa el botón "btnConfirmarAtencionBatch"
  Entonces el sistema activa el indicador de progreso "spnGuardandoLiquidacionBatch" y bloquea la interfaz
  Y el servidor ejecuta una transacción atómica que actualiza las 15 solicitudes al estado "ATENDIDO"
  Y asigna el número de Orden de Compra, Cesta y Costo SAP a cada solicitud
  Y actualiza cada contenedor macro de bolsa asignando la Orden de Compra y transicionando su estado a "EN OBRA"
  Y genera los registros de auditoría delta para cada registro afectado
  Y despliega la notificación de éxito "MSG-MAS-OCG-027"
  Y limpia la grilla de pre-validación

@HU-MAS-086 @happy_path @edition_mode
Escenario: Liquidación transaccional de lote en modalidad Edición de OC
  Dado que el analista dispone de 8 solicitudes válidas en modalidad "Edición de OC"
  Cuando el analista pulsa el botón de atención masiva y confirma en el diálogo modal
  Entonces el sistema procesa la transacción atómica en el servidor
  Y actualiza el Costo Liquidado SAP en las solicitudes de bolsa fijando su estado en "ATENDIDO"
  Y actualiza los contenedores macro de bolsa correspondientes transicionando su estado a "TERMINADO"
  Y registra la traza de auditoría con la variación del costo
  Y presenta el mensaje "MSG-MAS-OCG-027"

@HU-MAS-086 @happy_path @anulacion_mode
Escenario: Liquidación transaccional de lote en modalidad Anulación de OC
  Dado que el analista dispone de 5 solicitudes válidas en modalidad "Anulación de OC"
  Cuando el analista pulsa el botón de atención masiva y confirma en el diálogo modal
  Entonces el sistema ejecuta la transacción atómica
  Y transiciona las solicitudes de bolsa al estado "ATENDIDO"
  Y desvincula la Orden de Compra de los contenedores macro de bolsa transicionando su estado a "ANULADO"
  Y genera el registro de auditoría indicando la anulación del compromiso
  Y muestra el mensaje de confirmación "MSG-MAS-OCG-027"

@HU-MAS-086 @negative @cancel_action
Escenario: Descarte de la operación desde el diálogo de confirmación
  Dado que el analista ha abierto el diálogo modal "dlgConfirmarAtencionMasiva"
  Cuando el analista pulsa el botón "btnCancelarAtencionBatch"
  Entonces el diálogo modal se cierra
  Y la grilla de pre-validación mantiene todos sus datos y estados inalterados
  Y ninguna solicitud ni contenedor macro sufre modificaciones

@HU-MAS-086 @negative @rollback_concurrency
Escenario: Reversión total transaccional ante fallo de concurrencia o bloqueo en el servidor
  Dado que el analista confirma un lote de 20 solicitudes válidas
  Y durante el procesamiento en el servidor una de las solicitudes colisiona por bloqueo concurrente
  Cuando el sistema detecta la falla transaccional
  Entonces ejecuta la reversión integral inmediata de todas las solicitudes del lote
  Y ningún registro permanece con estado "ATENDIDO" ni se muta ningún contenedor macro
  Y despliega la alerta de error "MSG-MAS-ERR-086"
  Y la interfaz restablece el control para permitir reintentar la operación
```

---

## 8. Casos Extremos y Condiciones de Borde

1. **Reintento Inmediato de Doble Clic:**
   - *Comportamiento Esperado:* Al pulsar `btnConfirmarAtencionBatch`, el botón se inhabilita de inmediato en el ciclo reactivo, impidiendo solicitudes HTTP redundantes o procesamiento duplicado.
2. **Pérdida de Conexión de Red durante el Commit:**
   - *Comportamiento Esperado:* Si el cliente pierde conectividad mientras el servidor procesa la transacción, la transacción de base de datos se completa o revierte de acuerdo a las políticas de timeout del servidor, impidiendo inconsistencias parciales.
3. **Colisión de Unicidad Concurrente de Orden de Compra:**
   - *Comportamiento Esperado:* Si entre la pre-validación y la confirmación otro usuario registró la misma Orden de Compra, el servidor detecta la colisión mediante restricción de unicidad, dispara reversión total y notifica con `MSG-MAS-ERR-086`.
4. **Lote Vació por Descarte o Corrección Previa:**
   - *Comportamiento Esperado:* Si tras filtrar o corregir la grilla quedan cero solicitudes válidas, el botón `btnAtenderMasivoPrincipal` se desactiva de forma automática.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Previa Requerida:** `HU-MAS-085` (Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel).
* **Historia Posterior Conectada:** `HU-MAS-087` (Orquestación Fast-Track y Despacho Masivo de Obras Hijas en Creación de OC).
* **Dependencias de Dominio y Seguridad:** Integrado con el catálogo de roles y perfiles institucionales para validación de privilegios de analista de gestión económica y supervisor de finanzas.

---

## 10. Matriz de Control de Calidad y Criterios de Aceptación (DoD)

| Criterio de Calidad | Verificación Funcional | Estado |
|---|---|:---:|
| **Control de Acceso y Roles** | Exige rol `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR` para autorizar la acción. | ✅ Cumple |
| **Prevención de Acciones Accidentales** | Diálogo modal bloqueante con confirmación explícita previa a cualquier mutación de datos. | ✅ Cumple |
| **Atomicidad de Negocio** | La liquidación se aplica a la totalidad de los registros válidos o se revierte íntegramente ante cualquier fallo. | ✅ Cumple |
| **Sincronización de Contenedores** | Actualización exacta del contenedor macro según la modalidad seleccionada (Creación: En Obra, Edición: Terminado, Anulación: Anulado). | ✅ Cumple |
| **Trazabilidad Inmutable** | Generación mandatoria de trazas de auditoría con identificación de usuario, fecha, hora y estados transicionados. | ✅ Cumple |
| **Integridad de Documentación** | Documento redactado en formato Markdown puro, libre de HTML o sintaxis técnica de base de datos. | ✅ Cumple |

