---
id: HU-MAS-012
title: Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-011
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-027
  - RN-MAS-028
  - RN-MAS-029
status: DoR_Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición (HU-MAS-012)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto / Bounded Context:** `mas_despliegue` (Plan Obra 2.1 / HubLean / +Despliegue)  
> **Fecha de Traspaso:** 2026-09-28  
> **Macroproceso Origen:** `HL-117: Validación de la obra` (Matriz de Operaciones y Procesos)  
> **Controlador Legacy de Referencia:** `ejectutarValidacion` y módulo `Bandeja Validación`  
> **Fuente Oficial:** Manual Operativo del Proceso +Despliegue (Páginas 39 a 43)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información extraída directamente de la secuencia operativa oficial del PDF (páginas 39 a 43) y el análisis técnico del controlador legacy `ejectutarValidacion`.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros de umbral de quiebre porcentual que la arquitectura y negocio confirmarán por configuración.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-012`  
  *(✅ Identificado en secuencia posterior a HU-MAS-011 y mapeado al macroproceso `HL-117: Validación de la obra`).*
- **Título de la Historia:** Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición  
  *(✅ Entregado: "Validación de la obra (Integratel) en Más Despliegue").*
- **Sistema Origen (Legacy):** Plan de Obras 2.1 / HubLean (+Despliegue) - Controlador: `ejectutarValidacion`, Módulo: `Bandeja Validación`.  
  *(✅ Entregado en manual operativo y análisis técnico legacy).*
- **Módulo Funcional:** `Procesos + Despliegues / Bandeja Validación`  
  *(✅ Módulo oficial del flujo de Más Despliegue).*
- **Rol de Usuario (Como):** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL` / Gestor Validador).  
  *(✅ Entregado: "Acción efectuada por el gestor").*
- **Acción / Necesidad (Quiero):** Consultar las obras en estado `Pre Liquidado` en la Bandeja de Validación, auditar las partidas de Mano de Obra (`Editar PTR`) y las evidencias fotográficas y técnicas adjuntas (`Evidencias`), y dictaminar la aprobación o rechazo de la liquidación presentada por la contrata.  
  *(✅ Entregado detalladamente en manual PDF y especificaciones legacy).*
- **Valor / Beneficio (Para):** Certificar la veracidad de los trabajos ejecutados en campo, generar automáticamente la solicitud de Edición de OC si existieron variaciones económicas (`RN-MAS-006`) y la solicitud de Certificación de OC para habilitar el circuito de firmas digitales (`HL-119`), transicionando la obra al estado **`TERMINADO`** (en caso de adenda requerida) o **`EN CERTIFICACIÓN`** (si no hubo edición), o retornando la obra a **`EN OBRA`** ante no conformidades.  
  *(✅ Entregado: Justificación operativa y de control contractual).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Una vez que la Empresa Colaboradora culmina los trabajos en campo y realiza la liquidación de la obra en `HU-MAS-011` (conciliación de partidas de Mano de Obra y carga de expediente fotográfico comprimido), el Itemplan se encuentra en estado `PRE-LIQUIDADO`. El Gestor Integratel es el responsable de realizar el control de calidad técnico-documental y económico antes de autorizar el proceso de certificación y pago.
- **Flujo Operativo Paso a Paso (✅ Entregado):**
  1. **Acceso a la Bandeja de Validación:** El Gestor Validador (`ROLE_GESTOR_INTEGRATEL`) ingresa a través del menú: `Menú / Procesos + Despliegues / Bandeja Validación`.
  2. **Búsqueda y Filtrado:** El usuario ingresa el código del Itemplan o selecciona el Subproyecto y presiona el botón `Filtrar`. La grilla visualiza las obras en `ESTADO: Pre Liquidado`, mostrando detalles clave como `CENTRAL`, `F. PRELIQUIDACIÓN`, `F. FIN PREV`, `COMPROMISO`, `F. INICIO PREV`, `EECC` y `JEFATURA`.
  3. **Auditoría Documental y de Partidas (`RN-MAS-027`):**
     - **Inspección de Partidas (`Editar PTR`):** Al presionar el icono de dólar/partidas en la columna `ACCIÓN`, el gestor visualiza las partidas conciliadas, cantidades iniciales, cantidades finales y montos recalculados de la PO de Mano de Obra.
     - **Descarga de Evidencias (`Evidencias`):** Al presionar el icono de documento en la columna `ACCIÓN`, el gestor descarga y revisa el archivo consolidado (fotografías de campo, protocolos, guías de despacho y planillas). La interacción con este control es una precondición mandatoria para autorizar la aprobación manual unitaria.
  4. **Compuerta de Decisión: Aprobación vs. Rechazo:**
     - **Alternativa A: Rechazo de la Liquidación:**
       * Si las evidencias son incompletas, ilegibles o las partidas declaradas no corresponden a la realidad física de campo, el gestor hace clic en el icono de tacho (`Rechazar`).
       * Se despliega el diálogo de confirmación `MSG-MAS-CNF-008` solicitando el ingreso obligatorio de las observaciones o motivos de disconformidad.
       * Al confirmar, el sistema actualiza el Itemplan retornándolo al estado **`EN OBRA`** (con trazabilidad histórica `SE RECHAZO Y VUELVE A OBRA`), notificando a la EECC para su subsanación y re-liquidación.
     - **Alternativa B: Aprobación de la Liquidación (`ejectutarValidacion` - `RN-MAS-028`):**
       * Si la documentación y montos son conformes, el gestor hace clic en el icono de check (`Aprobar Validación`).
       * Se abre la ventana emergente de confirmación `MSG-MAS-CNF-007` con el texto: *"¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra"*.
       * Al pulsar `Aceptar`:
         1. Valida que el gestor haya interactuado con la descarga de evidencias y que no existan solicitudes de edición previas pendientes de resolución (`RN-MAS-027`).
         2. Marca la Orden de Compra de Mano de Obra como validada (`estado = 1`) y registra la trazabilidad de validación.
         3. **Evaluación de Variación Económica y Bifurcación:**
            - **Caso 1: CON EDICIÓN (Monto Liquidado != Monto Original de Creación OC):**
              * Se genera automáticamente la **Solicitud de Edición de OC (Tipo 2)** en estado `PENDIENTE`.
                - En obras OPEX: se crea la solicitud correspondiente.
                - En obras CAPEX: se valida el presupuesto en la PEP 1 SAP. Si no hay saldo disponible, el sistema envía la obra a la bandeja de quiebres (`FALTA PRESUPUESTO - PEP1`) bloqueando la aprobación.
                - Control de Quiebre Porcentual: Si el aumento de costo sobrepasa el umbral paramétrico de tolerancia, la obra se deriva a Quiebre por Porcentaje de Edición (`RN-MAS-029`).
              * Se genera en paralelo la **Solicitud de Certificación de OC (Tipo 3)** en estado inicial `EN ESPERA DE ACTA / PENDIENTE`.
              * **Transición de Estado:** El Itemplan transiciona del estado `PRE-LIQUIDADO` al estado **`TERMINADO`**. La obra permanece en este estado para permitir la gestión de la adenda en SAP por GETEC en paralelo con el circuito de firmas digitales (`HL-119`).
            - **Caso 2: SIN EDICIÓN (Monto Liquidado == Monto Original de Creación OC):**
              * Se genera de forma automática únicamente la **Solicitud de Certificación de OC (Tipo 3)** en estado inicial `EN ESPERA DE ACTA / PENDIENTE`.
              * **Transición de Estado:** El Itemplan transiciona directamente del estado `PRE-LIQUIDADO` al estado **`EN CERTIFICACIÓN`**, al no requerir regularización presupuestal de adenda en SAP ERP, quedando habilitada inmediatamente para la firma de actas.
         4. **Notificación Desacoplada a Site Inventory:** Si la obra cuenta con código de desmontaje o solicitud de baja de sitio, emite un evento asíncrono en Kafka hacia Site Inventory notificando el estado `TERMINADO` (desacoplado de la transacción de BD).
         5. Emite mensaje de confirmación exitosa `MSG-MAS-SUC-006`.
- **Paso posterior en la operación (✅ Entregado):**  
  Las solicitudes generadas habilitan la tramitación de firmas digitales en el módulo `HubLean / Validación Digital / Firma Digital` (`HL-119`: EECC -> Supervisor -> Jefe TDP -> Gerente TDP), y en caso de haber requerido edición, la atención paralela de la adenda de OC por GETEC en SAP (`HL-118`).
- **Premisa de Estado Operativo:**  
  Solo se puede validar u operar sobre la obra si esta se encuentra estrictamente en estado **`PRE-LIQUIDADO`**. Obras en otros estados no habilitan las acciones de aprobación o rechazo en la bandeja.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Filtros y Grilla en `Bandeja de Validación` (`01_bandeja_validacion_acceso.png` y `02_filtro_itemplan_bandeja_validacion.png`)

| Campo / Control | Tipo de Control | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :--- | :--- |
| **`ITEMPLAN`** | Input de texto | Permite filtrar por el identificador único de la obra (ej: `24-4916100001`). | ✅ Dato entregado |
| **`SUB PROYECTO`** | Menú desplegable | Selector con el catálogo de subproyectos activos autorizados para el usuario. | ✅ Dato entregado |
| **Botón `Filtrar`** | Botón Primario | Consulta y actualiza la grilla de resultados con las obras pre-liquidadas coincidentes. | ✅ Dato entregado |
| **Columna `ACCIÓN`** | Grupo de iconos interactivos | Contiene los botones operativos por fila: `Aprobar Validación`, `Rechazar`, `Editar PTR`, `Evidencias`. | ✅ Dato entregado |
| **Columna `ESTADO`** | Badge / Texto de estado | Muestra `Pre Liquidado`. Tras la aprobación, se refresca según corresponda (`Terminado` o `En Certificación`). | ✅ Dato entregado |
| **Columnas de Trazabilidad**| Textos informativos | Exhibe: `ITEMPLAN`, `SUBPROYECTO`, `INDICADOR`, `CENTRAL`, `F. PRELIQUIDACIÓN`, `F. VALIDACIÓN`, `F. FIN PREV`, `COMPROMISO`, `F. INICIO PREV`, `EECC`, `JEFATURA`. | ✅ Dato entregado |

### 3.2 Acciones de Fila en Grilla (`03_acciones_disponibles_validacion_obra.png`)

| Acción / Icono | Tipo de Control | Comportamiento y Validación |
| :--- | :--- | :--- |
| **`Editar PTR`** | Icono interactivo (Billetes/Dólar) | Abre la visualización detallada de las partidas de Mano de Obra conciliadas en la liquidación para auditoría de cantidades y montos. |
| **`Evidencias`** | Icono interactivo (Documento) | Descarga el archivo de evidencias comprimido (`.zip` o documentos individuales). Registra la marca de auditoría de revisión obligatoria (`RN-MAS-027`). |
| **`Aprobar Validación`** | Icono interactivo (Check) | Verifica auditoría de evidencias y ausencia de solicitudes pendientes; abre el modal de confirmación `MSG-MAS-CNF-007`. |
| **`Rechazar`** | Icono interactivo (Tacho de basura) | Abre el modal de rechazo `MSG-MAS-CNF-008` exigiendo motivo de disconformidad y retorna la obra a `EN OBRA`. |

### 3.3 Modal de Confirmación y Transición (`04_confirmacion_aprobacion_transicion_estado.png`)

| Elemento / Control | Tipo de Control | Comportamiento y Validación |
| :--- | :--- | :--- |
| **Título del Modal** | Encabezado | *"¿Está seguro de realizar esta acción?"* |
| **Mensaje Informativo** | Texto descriptivo | *"Al aceptar, se validará y se dará por terminada la obra"* (`MSG-MAS-CNF-007`). |
| **Botón `Aceptar`** | Botón Primario (Submit) | Ejecuta `ejectutarValidacion`: valida PO MO, genera solicitudes (Edición/Certificación), actualiza estado a `Terminado` o `En Certificación` y emite `MSG-MAS-SUC-006`. |
| **Botón `Cerrar`** | Botón Secundario | Cancela el modal sin aplicar cambios en el estado de la obra. |

> 🚫 **Fuera de Alcance y Deuda Técnica Eliminada:**
> - Circuito de suscripción secuencial de firmas digitales del Acta de Certificación (`HL-119` - siguiente historia).
> - Atención contable de la adenda de Edición de OC en SAP por GETEC (`HL-118`).
> - **Eliminación de llamadas HTTP síncronas cURL dentro de la transacción SQL hacia Site Inventory:** Se refactoriza a eventos de dominio en Apache Kafka emitidos tras el commit transaccional.
> - **Eliminación del bypass hardcodeado de usuario 265:** Todo gestor validador debe auditar evidencias de manera obligatoria y auditable.
> - **Eliminación de Magic Numbers:** Parametrización en constantes claras de los tipos de solicitud (Edición: Tipo 2, Certificación: Tipo 3) y estados (`TERMINADO`, `EN_CERTIFICACION`, `QUIEBRE_FALTA_PRESUPUESTO`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Trazabilidad |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Transaccional** | Registro mandatorio de usuario (`ROLE_GESTOR_INTEGRATEL`), timestamp, IP y bitácora de validación en `planobra`. | ✅ Homologada en catálogo global |
| **`RN-GLO-002`** | **Control de Acceso RBAC** | Solo usuarios con rol Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`) tienen acceso a la Bandeja de Validación. | ✅ Homologada en catálogo global |
| **`RN-MAS-004`** | **Requisitos de Liquidación de Obra** | Exige cumplimiento previo de PO MO liquidada y carga de evidencias en estado `PRE-LIQUIDADO`. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-006`** | **Disparo de Edición de OC por Discrepancia** | Si el monto final difiere del inicial, desencadena la creación de Solicitud de Edición de OC (Tipo 2). | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-027`** | **Auditoría Previa de Evidencias en Validación** | Exige interacción previa con descarga de evidencias e inhabilita validación si existen solicitudes pendientes. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-028`** | **Bifurcación de Solicitudes y Estados Post-Validación** | Transiciona a `TERMINADO` (con edición y certificación) o a `EN CERTIFICACIÓN` (sin edición, solo certificación). Retorna a `EN OBRA` ante rechazo. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-029`** | **Control de Quiebre por Exceso Porcentual** | Deriva a Bandeja de Quiebres si el incremento supera el umbral paramétrico en subproyectos padre. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-006`: *"La obra {itemplan} ha sido validada exitosamente. El Itemplan transiciona al estado {nuevo_estado} y se han generado las solicitudes correspondientes."*
- **Mensajes de Confirmación:**
  - `MSG-MAS-CNF-007`: *"¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra."*
  - `MSG-MAS-CNF-008`: *"¿Está seguro de rechazar la liquidación de la obra? El Itemplan retornará al estado EN OBRA para subsanación por la contrata."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-035`: *"Debe descargar y revisar las evidencias documentales y fotográficas antes de proceder con la validación de la obra."*
  - `MSG-MAS-036`: *"La obra no puede ser validada debido a que presenta solicitudes de edición de OC pendientes de aprobación."*
  - `MSG-MAS-037`: *"Saldo presupuestal insuficiente en PEP1 SAP para autorizar la adenda de edición CAPEX. La obra ha sido enviada a la bandeja de quiebres."*
  - `MSG-MAS-038`: *"El incremento de costo de la PO supera el umbral permitido. La solicitud ha sido derivada a quiebre de edición."*

---

## 6. Evidencias Visuales (Capturas As-Is del Manual Oficial)

### Referencia Visual 01: Acceso a la Bandeja de Validación
* **Archivo local:** [`assets/01_bandeja_validacion_acceso.png`](assets/01_bandeja_validacion_acceso.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 40 del manual mostrando la navegación del Gestor Validador a través de `Menú / Proceso + Despliegues / Bandeja Validación` con la grilla y filtros iniciales.

### Referencia Visual 02: Filtro por Itemplan en Bandeja de Validación
* **Archivo local:** [`assets/02_filtro_itemplan_bandeja_validacion.png`](assets/02_filtro_itemplan_bandeja_validacion.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 41 del manual mostrando el formulario con el Itemplan `24-4916100001` ingresado, la pulsación del botón `Filtrar` y la presentación del registro en `ESTADO: Pre Liquidado`.

### Referencia Visual 03: Acciones Operativas Disponibles por Fila
* **Archivo local:** [`assets/03_acciones_disponibles_validacion_obra.png`](assets/03_acciones_disponibles_validacion_obra.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 42 del manual exhibiendo el detalle de las acciones en la columna `ACCIÓN`: `Aprobar Validación` (check), `Rechazar` (tacho), `Editar PTR` (dólar) y `Evidencias` (carpeta/documento).

### Referencia Visual 04: Modal de Confirmación y Transición de Estado
* **Archivo local:** [`assets/04_confirmacion_aprobacion_transicion_estado.png`](assets/04_confirmacion_aprobacion_transicion_estado.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 43 del manual mostrando la ventana emergente *"¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra"*, el botón `Aceptar` y la grilla resultante con la obra en estado `En Certificación` (o `Terminado` si hubo edición).

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @validacion_obras
Característica: Validación de Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición

  @happy_path @validacion_con_edicion_terminado
  Escenario: Validación exitosa de obra con edición de partidas y transición al estado TERMINADO
    Dado que el Gestor Integratel consulta una obra en estado "PRE-LIQUIDADO" que registra variación de montos en su PO de Mano de Obra
    Y ha descargado previamente el paquete de evidencias fotográficas para auditoría
    Y no registra solicitudes previas pendientes de edición
    Cuando presiona el botón "Aprobar Validación"
    Y confirma la operación en el diálogo modal "MSG-MAS-CNF-007"
    Entonces el sistema marca la PO de Mano de Obra como validada
    Y genera automáticamente la Solicitud de Edición de OC (Tipo 2) en estado "PENDIENTE"
    Y genera en paralelo la Solicitud de Certificación de OC (Tipo 3) en estado "EN ESPERA DE ACTA"
    Y transiciona el Itemplan al estado "TERMINADO" emitiendo el mensaje "MSG-MAS-SUC-006"

  @happy_path @validacion_sin_edicion_en_certificacion
  Escenario: Validación exitosa de obra sin variación de partidas y transición directa a EN CERTIFICACIÓN
    Dado que el Gestor Integratel consulta una obra en estado "PRE-LIQUIDADO" cuyo monto final liquidado es exactamente igual al inicial
    Y ha descargado previamente el archivo de evidencias
    Cuando presiona el botón "Aprobar Validación" y confirma mediante "MSG-MAS-CNF-007"
    Entonces el sistema marca la PO de Mano de Obra como validada
    Y no genera solicitud de edición de orden de compra
    Y genera automáticamente la Solicitud de Certificación de OC (Tipo 3) en estado "EN ESPERA DE ACTA"
    Y transiciona directamente el Itemplan al estado "EN CERTIFICACIÓN" emitiendo el mensaje "MSG-MAS-SUC-006"

  @rechazo_liquidacion @retorno_en_obra
  Escenario: Rechazo de liquidación por disconformidad técnica y retorno al estado EN OBRA
    Dado que el gestor audita la liquidación y detecta que las evidencias fotográficas están incompletas
    Cuando presiona el botón "Rechazar"
    Y registra el motivo de observación confirmando en el diálogo "MSG-MAS-CNF-008"
    Entonces el sistema actualiza el Itemplan retornándolo al estado "EN OBRA"
    Y registra la trazabilidad del rechazo con las observaciones ingresadas para subsanación de la EECC

  @regla_bloqueante @auditoria_evidencias_obligatoria
  Escenario: Bloqueo de validación si el gestor no ha descargado previamente las evidencias
    Dado que el usuario intenta aprobar una obra en estado "PRE-LIQUIDADO"
    Pero no ha realizado la descarga ni apertura del paquete de evidencias documentales
    Cuando presiona el botón "Aprobar Validación"
    Entonces el sistema bloquea la confirmación y emite la alerta "MSG-MAS-035"

  @regla_bloqueante @solicitudes_pendientes
  Escenario: Bloqueo de validación por existencia de solicitudes de edición previas no resueltas
    Dado que el Itemplan cuenta con una solicitud de edición de OC anterior en estado "PENDIENTE"
    Cuando el gestor intenta proceder con la validación de la obra
    Entonces el sistema detiene el flujo y emite el mensaje de bloqueo "MSG-MAS-036"

  @regla_bloqueante @quiebre_presupuesto_capex
  Escenario: Quiebre presupuestal en obra CAPEX por falta de saldo disponible en PEP1 SAP
    Dado que la obra es de tipo "CAPEX" con incremento de costos en liquidación
    Y la consulta financiera contra SAP determina saldo insuficiente en la posición PEP 1
    Cuando el gestor confirma la validación de la obra
    Entonces el sistema bloquea la transición a Terminado
    Y desvía automáticamente el Itemplan a la bandeja de quiebres con motivo "FALTA PRESUPUESTO - PEP1" emitiendo "MSG-MAS-037"
```

---

## 8. Referencias Documentales y Trazabilidad

- **Macroproceso en Matriz Operacional:** `HL-117: Validación de la obra` en [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv)
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_mas_despliegue.csv`](../../02_contexto/matrices/matriz_mas_despliegue.csv) (Fila asignada: `HU-MAS-012`)
- **Flujo Oficial de Referencia:** [`02_contexto/flujos/mas_despliegue/obras_despliegue.md`](../../02_contexto/flujos/mas_despliegue/obras_despliegue.md) (`FLUJO-MAS-DESPLIEGUE` - Sección 9.7)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/mas_despliegue.md`](../../01_glosario/reglas_negocio/mas_despliegue.md) (`RN-MAS-027`, `RN-MAS-028`, `RN-MAS-029`)
- **Glosario y Mensajes del Dominio:** [`01_glosario/dominios/mas_despliegue.md`](../../01_glosario/dominios/mas_despliegue.md)
- **Controlador Legacy Analizado:** `ejectutarValidacion` (aprobación, bifurcación condicional de solicitudes de edición/certificación y gestión de quiebres)
