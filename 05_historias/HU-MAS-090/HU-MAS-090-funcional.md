# Especificación Funcional: HU-MAS-090

## Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-090`
* **Título:** Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Baja
* **Estimación:** 6.00 Story Points (18.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
Durante el ciclo de vida de una solicitud de orden de compra grupal (bolsa presupuestal), el expediente transita por múltiples fases operativas: desde su registro inicial por el gestor de red, pasando por revisiones presupuestales, eventuales derivaciones a **Quiebre Presupuestal** por falta de saldo en PEPs o bolsas de inversión, liberaciones posteriores con inyección de presupuesto, hasta la liquidación definitiva y atención de compras ante SAP ERP o eventuales cancelaciones.

Para asegurar la transparencia operativa, el cumplimiento normativo interno y la rendición de cuentas ante auditorías internas y externas de Telefónica, los analistas de gestión económica y supervisores requieren acceder en tiempo real a una bitácora cronológica inmutable. 

La **Inspección Histórica de Movimientos** provee un componente modal interactivo que permite visualizar de punta a punta:
1. La secuencia temporal estricta de todos los cambios de estado experimentados por la solicitud grupal.
2. La identificación inequívoca del tipo de movimiento efectuado (Creación, Liquidación, Cancelación, Envío a Quiebre, Liberación de Quiebre).
3. El estado de origen y el estado resultante de cada transición.
4. El usuario responsable de la acción y la marca de tiempo exacta (con precisión de segundos).
5. Las observaciones, justificaciones y motivos documentados durante la operación.
6. El destaque visual mediante un distintivo especial (**"Situación Quiebres"**) para advertir instantáneamente sobre bloqueos presupuestales y reactivaciones financieras.

### 2.2 Actores y Roles Involucrados
* **Gestor Móvil Telefónica / Gestor Integratel:** Consulta el historial para verificar en qué fecha exacta se remitió la solicitud o por qué motivo quedó retenida en quiebre.
* **Analista GETEC (Finanzas / Gestión Económica):** Revisa la bitácora para validar los antecedentes antes de autorizar suplementos presupuestales o tramitar la atención de compra.
* **Supervisor de Finanzas:** Audita las contingencias de quiebres presupuestales y los tiempos de permanencia en cada estado de tramitación.
* **Administrador del Sistema:** Accede a la bitácora con fines de auditoría forense y control de conformidad del proceso.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Apertura del diálogo modal interactivo `mdlLogMovimientoSolicitud` al pulsar la acción "Ver Log" en la consola de monitoreo (`HU-MAS-088`).
  * Recuperación asíncrona no bloqueante de la cronología de movimientos asociada al código correlativo de solicitud.
  * Despliegue de una grilla tabular ordenada cronológicamente de forma ascendente con 7 columnas informativas.
  * Aplicación del distintivo visual destacado "Situación Quiebres" en los eventos de desvío presupuestal.
  * Garantía estricta de inmutabilidad funcional: visualización de solo lectura sin opciones de edición, inserción manual ni eliminación.
* **Fuera del Alcance:**
  * Modificación de comentarios o estados históricos preexistentes.
  * Trazabilidad de solicitudes individuales ajenas al régimen de bolsa grupal.

---

## 3. Diagramas de Flujo y Casos de Uso

### 3.1 Flujo Funcional de Inspección de Bitácora

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Bandeja Grupal (HU-MAS-088)"]) --> ClicVerLog["Usuario pulsa botón 'Ver Log' en fila de solicitud"]
    ClicVerLog --> ValidarCodigo{"¿Código de solicitud válido?"}
    
    ValidarCodigo -- "No" --> ErrorParametro["Mostrar notificación: MSG-MAS-OCG-005<br>(Código inválido)"]
    ErrorParametro --> FinError(["🔴 Fin con Error"])
    
    ValidarCodigo -- "Sí" --> AbrirModal["Abre diálogo modal 'mdlLogMovimientoSolicitud'"]
    AbrirModal --> SpinnerCarga["Muestra indicador de carga asíncrona"]
    SpinnerCarga --> ConsultarHistorico["Recupera bitácora histórica de eventos"]
    
    ConsultarHistorico --> EvaluarRegistros{"¿Existen registros de log?"}
    
    EvaluarRegistros -- "No" --> MensajeVacio["Despliega mensaje informativo: MSG-MAS-OCG-011<br>(Sin movimientos registrados)"]
    MensajeVacio --> EsperarCierre["Esperar acción del usuario"]
    
    EvaluarRegistros -- "Sí" --> RenderizarTabla["Renderizar grilla cronológica (7 columnas)"]
    RenderizarTabla --> DetectarQuiebre{"¿Movimiento de Quiebre?<br>(Envío o Liberación)"}
    
    DetectarQuiebre -- "Sí" --> AplicarBadge["Resaltar con distintivo: 'Situación Quiebres'"]
    DetectarQuiebre -- "No" --> FormatoEstandar["Formato tipográfico regular"]
    
    AplicarBadge --> EsperarCierre
    FormatoEstandar --> EsperarCierre
    
    EsperarCierre --> ClicCerrar["Usuario presiona botón 'Cerrar' o tecla Esc"]
    ClicCerrar --> CerrarModal["Cierra modal y retorna el foco a la bandeja"]
    CerrarModal --> FinExito(["🟢 Fin: Retorno a Bandeja"])
```

### 3.2 Diagrama de Caso de Uso del Negocio

```mermaid
flowchart LR
    subgraph Actores ["Actores Autorizados"]
        Gestor["Gestor Móvil / Integratel"]
        Analista["Analista GETEC (Finanzas)"]
        Supervisor["Supervisor de Finanzas"]
    end

    subgraph Modulo ["Módulo de Trazabilidad Histórica (HU-MAS-090)"]
        UC1["Abrir Modal de Log desde Bandeja"]
        UC2["Inspeccionar Cronología de Estados"]
        UC3["Identificar Contingencias de Quiebre"]
        UC4["Cerrar Diálogo Modal"]
    end

    Gestor --> UC1
    Analista --> UC1
    Supervisor --> UC1

    UC1 --> UC2
    UC2 --> UC3
    UC2 --> UC4
```

---

## 4. Reglas de Negocio Funcionales

| Código Regla | Nombre de Regla | Descripción Funcional y Comportamiento Esperado |
|---|---|---|
| `RN-GLO-001` | Auditoría Inmutable del Sistema | La información histórica es estrictamente de solo lectura. El usuario no puede modificar, ocultar ni suprimir ningún registro histórico generado en la bitácora de eventos. |
| `RN-GLO-002` | Control de Acceso y Perfilamiento | Solo los usuarios autenticados con los roles de gestión operativa o financiera autorizados pueden invocar y visualizar la ventana de bitácora. |
| `RN-MAS-OCG-LOG` | Distintivo de Contingencia de Quiebres | Aquellos movimientos cuyo tipo corresponda a "Envío a Quiebre" o "Liberación de Quiebre" deben acompañarse de una etiqueta destacada `"Situación Quiebres"`, alertando al revisor sobre pausas forzadas por falta de fondos. |

---

## 5. Definición de Interfaz y Comportamiento de Usuario (UI/UX)

### 5.1 Estructura del Diálogo Modal (`mdlLogMovimientoSolicitud`)
* **Título de la Ventana:** *"Historial de Movimientos de la Solicitud: [Código Solicitud]"* (ej. *Historial de Movimientos de la Solicitud: SOL-BOL-2026-0001*).
* **Cabecera Informativa:** Muestra el código correlativo de la solicitud y la fecha de consulta actual.
* **Componente Grilla (`tblLogMovimientos`):** Tabla interactiva con ordenamiento cronológico natural (ascendente por fecha y hora de evento).

### 5.2 Especificación de Columnas de la Grilla

| Nro | Cabecera de Columna | Descripción Funcional | Ejemplo de Dato |
|:---:|---|---|---|
| 1 | **#** | Numeración ordinal secuencial del movimiento. | 1, 2, 3... |
| 2 | **Estado Anterior** | Denominación del estado operativo del que procedía la solicitud antes del evento. Si es la creación inicial, muestra *"SIN ESTADO"* o guión. | REGISTRADO |
| 3 | **Estado Nuevo** | Denominación del nuevo estado operativo asumido tras la ejecución del movimiento. | EN APROBACIÓN |
| 4 | **Tipo de Movimiento** | Clasificación funcional de la acción realizada. Si es quiebre, incluye el badge *"Situación Quiebres"*. | Envío a Quiebre [Situación Quiebres] |
| 5 | **Comentario / Observación** | Justificación, observación o mensaje documentado por el usuario o subsistema ejecutor. | Saldo insuficiente en elemento PEP asignado |
| 6 | **Usuario Ejecutor** | Nombre, usuario de red o identificador del actor que provocó la transición. | CARLOS.ALVARADO |
| 7 | **Fecha y Hora** | Estampa cronológica precisa del momento del evento (Formato `DD/MM/YYYY HH:mm:ss`). | 11/11/2026 14:35:12 |

### 5.3 Controles de Navegación y Cierre
* **Botón Cerrar (`btnCerrarModalLog`):** Ubicado en el pie del diálogo y en la esquina superior derecha (`X`). Restablece el foco en la fila de la grilla de origen en la consola principal.
* **Soporte Teclado:** Presionar la tecla `Escape` (`Esc`) cierra inmediatamente el modal sin afectar el estado de la bandeja de trabajo.

---

## 6. Catálogo de Mensajes al Usuario

| Código Mensaje | Nivel / Tipo | Texto del Mensaje al Usuario | Causa / Contexto de Disparo |
|---|:---:|---|---|
| `MSG-MAS-OCG-005` | Error | "Código correlativo de solicitud inválido o no especificado." | La solicitud seleccionada no cuenta con un identificador válido para la consulta. |
| `MSG-MAS-OCG-011` | Informativo | "No se registran movimientos históricos para la solicitud consultada." | La solicitud no posee eventos en bitácora (escenario inicial o anómalo). |
| `MSG-MAS-OCG-001` | Error | "Ocurrió un error inesperado al recuperar los datos del servidor. Por favor, intente nuevamente." | Falla de conectividad o error interno en el servicio de auditoría. |

---

## 7. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
Característica: Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa
  Como Gestor Móvil Telefónica o Analista GETEC
  Quiero inspeccionar la bitácora cronológica completa de movimientos de una solicitud de bolsa
  Para auditar con transparencia los cambios de estado, justificaciones y situaciones de quiebre

  @HU-MAS-090 @smoke @happy_path
  Escenario: Apertura y visualización cronológica exitosa de eventos de solicitud
    Dado que el usuario autenticado visualiza la solicitud "SOL-BOL-2026-0001" en la bandeja grupal
    Cuando presiona el botón "Ver Log" en la fila correspondiente
    Entonces el sistema abre el diálogo modal "mdlLogMovimientoSolicitud"
    Y despliega el título "Historial de Movimientos de la Solicitud: SOL-BOL-2026-0001"
    Y muestra la grilla con 7 columnas: "#", "Estado Anterior", "Estado Nuevo", "Tipo de Movimiento", "Comentario / Observación", "Usuario Ejecutor" y "Fecha y Hora"
    Y los registros se presentan ordenados cronológicamente desde el más antiguo al más reciente

  @HU-MAS-090 @quiebres @destaque_visual
  Escenario: Destaque visual de movimientos de contingencia por Quiebre Presupuestal
    Dado que se consulta la bitácora de una solicitud que transitó por quiebre de fondos
    Cuando la grilla recupera un movimiento con tipo "Envío a Quiebre" o "Liberación de Quiebre"
    Entonces el sistema muestra en dicha celda el distintivo destacado "Situación Quiebres"
    Y expone claramente la observación documentada del motivo de retención o liberación

  @HU-MAS-090 @inmutabilidad @seguridad
  Escenario: Verificación de inmutabilidad y solo lectura de la bitácora
    Dado que el diálogo modal de bitácora está abierto en pantalla
    Cuando el usuario inspecciona los registros y controles del modal
    Entonces ninguna celda, texto o registro permite edición en línea
    Y el único control de acción disponible en el pie es el botón "Cerrar"

  @HU-MAS-090 @sin_registros
  Escenario: Consulta de solicitud sin historial registrado
    Dado que se consulta una solicitud recién inicializada sin movimientos en bitácora
    Cuando se abre el diálogo modal
    Entonces el sistema muestra el mensaje informativo "No se registran movimientos históricos para la solicitud consultada"
```

---

## 8. Casos Extremos, Contingencias y Manejo de Errores

### 8.1 Casos Extremos y Soluciones
1. **Solicitud con Múltiples Quiebres Consecutivos:** Si una solicitud transitó por varias etapas de quiebre y liberación, la grilla despliega cada una como una fila independiente con su respectivo distintivo y comentario, permitiendo auditar la secuencia cronológica de cada incidencia.
2. **Observaciones Extensas:** Los comentarios que superen la longitud visual de la celda disponen de ajuste de línea automático (*text wrapping*) y soporte para texto completo al posicionar el cursor (*tooltip*).
3. **Cierre Involuntario:** Al cerrar el diálogo modal, no se recarga la grilla principal ni se pierde el estado de filtros aplicados por el usuario en `HU-MAS-088`.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Prerrequisito:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal).
* **Historias Relacionadas:**
  * [`HU-MAS-086`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-086/HU-MAS-086.md) (Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP).
  * [`HU-MAS-089`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-089/HU-MAS-089.md) (Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa).
* **Políticas Globales Aplicadas:** `RN-GLO-001` (Auditoría Inmutable) y `RN-GLO-002` (Autenticación y Perfilamiento).

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Analista Funcional** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Product Owner (+Despliegue)** | Roberto Sánchez | APROBADO | 11/11/2026 |
| **Líder Técnico de Arquitectura** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |

