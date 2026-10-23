---
id: HU-MAS-009
title: Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: validacion_cotizacion
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-008
successor_stories:
  - HU-MAS-010 # Atención Masiva Creación OC CAPEX
  - HU-MAS-016 # Atención Masiva Creación OC OPEX
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-002
  - RN-MAS-013
  - RN-MAS-021
  - RN-MAS-022
status: DoR_Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track (HU-MAS-009)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto / Bounded Context:** `mas_despliegue` (Plan Obra 2.1 / HubLean / +Despliegue)  
> **Fecha de Traspaso:** 2026-09-17  
> **Macroproceso Origen:** `HL-113: Validación de cotización` (Matriz de Operaciones y Procesos)  
> **Función Legacy de Referencia:** `asignarGrafoInterna` (Módulos `m_validar_cotizacion` y `M_aprobacion_interna`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada explícitamente en el análisis técnico de la función legacy y la captura de pantalla de la bandeja de validación.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información de parametrización o configuraciones de excepciones que el analista funcional debe ratificar formalmente.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-009`  
  *(✅ Identificado en secuencia posterior a HU-MAS-008 y mapeado al macroproceso `HL-113: Validación de cotización`).*
- **Título de la Historia:** Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track  
  *(✅ Entregado: "Aprobación o rechazo de solicitudes de presupuesto / POs en proyectos de Planta Interna y +Despliegue").*
- **Sistema Origen (Legacy):** Plan de Obras 2.1 / GESOSIS / HubLean (+Despliegue) - Controlador: `asignarGrafoInterna`, Módulo: `Consulta +Despliegues`.  
  *(✅ Entregado en análisis técnico legacy y captura As-Is).*
- **Módulo Funcional:** `Gestión de Obras / Validación de Cotización (+Despliegue)`  
  *(✅ Módulo oficial del flujo de Más Despliegue).*
- **Rol de Usuario (Como):** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`) con permisos de supervisión y aprobación económica de obras.  
  *(✅ Entregado: "Actor: Gestor Integratel con sesión activa").*
- **Acción / Necesidad (Quiero):** Consultar en la bandeja de obras aquellas que se encuentren en estado `En Aprobación`, revisar la consistencia económica del presupuesto cotizado y seleccionar la acción de evaluación (`validar` o `Rechazar`) a través de un modal de decisión rápida.  
  *(✅ Entregado detalladamente en captura y especificación legacy).*
- **Valor / Beneficio (Para):** 
  - Asegurar la legitimidad contractual verificando que el proveedor cuente con Contrato Marco activo y vigente.
  - Controlar la disponibilidad presupuestal en SAP ERP (CAPEX) o CECO (OPEX) antes de comprometer fondos.
  - Enrutar de forma ágil mediante **Fast-Track** directamente al estado `EN OBRA` a las obras bajo modalidad OC Bolsa o Itemplans Hijos, reutilizando la Orden de Compra de la bolsa sin generar trámites externos innecesarios.
  - En obras estándar, disparar la solicitud de creación de Orden de Compra transicionando a `PDT. OC`.
  - En caso de discrepancias económicas, devolver la obra al estado `REGISTRADO` para subsanación inmediata por la contrata.  
  *(✅ Entregado: Reglas de asignación de grafo, control presupuestal, bypass de OC y retroceso de estado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Una vez que la Empresa Colaboradora (EECC) carga y formaliza su cotización de partidas de Mano de Obra en la estación móvil (`HU-MAS-008`), la obra queda en estado `EN APROBACIÓN`. El Gestor Integratel es el responsable de fiscalizar los costos propuestos frente al presupuesto disponible y determinar si la obra avanza a compra/ejecución o retorna a corrección.
- **Flujo Operativo Paso a Paso (✅ Entregado):**
  1. **Búsqueda y Localización:** El Gestor Integratel inicia sesión y accede al módulo `Consulta +Despliegues`. Filtra por `GESTOR`, `PROYECTO`, `SUB PROYECTO` o digita el `ITEMPLAN` (ej: `26-1920000015`), verificando que se encuentre en `ESTADO PLAN: En Aprobación`.
  2. **Disparo de la Acción de Evaluación:** En la columna `ACCIÓN` de la grilla de resultados, el gestor hace clic en el icono de **Validación** (círculo con check).
  3. **Apertura del Modal de Decisión:** El sistema despliega el modal interactivo `SELECCIONAR UNA OPCIÓN`, presentando tres botones de acción:
     - `validar`: Aprueba la cotización e inicia el trámite de compra o enrutamiento Fast-Track.
     - `Rechazar`: Desaprueba la cotización y devuelve la obra a la contrata.
     - `Cancelar`: Cierra el modal sin ejecutar ninguna mutación de datos ni cambios de estado.
  4. **Comportamiento ante Aprobación (`validar`):**
     - **Feedback Inmediato de Procesamiento:** El sistema muestra una alerta/spinner contextual indicando que la cotización se encuentra en procesamiento.
     - **Validación de Contrato Marco:** Verifica que el Contrato Marco de la EECC esté activo (`RN-MAS-022`). Si no está activo, bloquea con `MSG-MAS-025`.
     - **Validación de Costo Mínimo:** Evalúa que el monto cotizado supere el costo mínimo de S/ 30.00 (`RN-MAS-022`). Si es inferior y no está exento, bloquea con `MSG-MAS-026`.
     - **Control Presupuestal SAP:**
       - *Modalidad CAPEX:* Valida existencia de saldo disponible en la bolsa o elemento PEP asignado. Si no hay saldo suficiente en SAP, se bloquea y se deriva a la bandeja de quiebres por falta de presupuesto (`MSG-MAS-027`).
       - *Modalidad OPEX:* Valida disponibilidad en la línea/bolsa presupuestal proyectada asociada a Subproyecto, Fase y EECC.
     - **Actualización de la Orden de Compra / PO de Mano de Obra:** La PO de cotización de Mano de Obra pasa formalmente del estado pendiente al estado **`APROBADO`**.
     - **Bifurcación de Enrutamiento y Transición de Estado:**
       - *Ruta Fast-Track (OC Bolsa / Itemplan Hijo - `RN-MAS-021`):* Si la obra opera bajo modalidad OC Bolsa o es un Itemplan Hijo vinculado a una bolsa contenedora, el sistema hereda la Orden de Compra y Cesta de la bolsa, marca la OC como atendida y transiciona directamente la obra al estado **`EN OBRA`** (`MSG-MAS-028`).
       - *Ruta Estándar (CAPEX / OPEX):* Si es una obra regular individual, el sistema descuenta el presupuesto disponible, genera la solicitud de `CREACIÓN OC` en estado `PENDIENTE` para atención por GETEC y transiciona el Itemplan al estado **`PDT. OC`** (`MSG-MAS-SUC-003`). La solicitud hereda el `tipo_presupuesto` del subproyecto/obra:
         - **Si es CAPEX:** La solicitud de creación de OC queda enrutada hacia la sub-consola de **Atención Masiva de Creación OC CAPEX** (`HU-MAS-010` / `/upMasiOc`).
         - **Si es OPEX:** La solicitud de creación de OC queda enrutada hacia la sub-consola de **Atención Masiva de Creación OC OPEX** (`HU-MAS-016` / `/getAtencionMasivoOpex`).
     - **Refresco Visual de la Bandeja:** Al finalizar el procesamiento, el sistema emite el mensaje de confirmación de aprobación, refresca automáticamente la grilla DataTable de `Consulta +Despliegues` y muestra el nuevo estado `Pendiente de Orden de Compra` (o `En Obra`).
  5. **Comportamiento ante Rechazo (`Rechazar`):**
     - El sistema anula la solicitud de cotización actual y cambia el estado de la PO de Mano de Obra a **`CANCELADO`** (lo que según `RN-MAS-018` habilita formalmente a la contrata para registrar una nueva PO).
     - Transiciona automáticamente el Itemplan del estado `EN APROBACIÓN` al estado **`REGISTRADO`** (`RN-MAS-002`).
     - Registra la bitácora de auditoría y emite el mensaje `MSG-MAS-029`, refrescando la vista y notificando a la contratista para que efectúe el reajuste de partidas y recotice.
- **Paso posterior en la operación (✅ Entregado):**  
  - Si la obra avanzó a `PDT. OC`: GETEC atiende la solicitud de creación de OC según la modalidad presupuestaria:
    * **Modalidad CAPEX:** Atención masiva en lote mediante [HU-MAS-010](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-010/HU-MAS-010-input.md) (`FLUJO-MAS-ADM-OC-MAS-CRE` / `C_registro_oc_solicitud_masivo`).
    * **Modalidad OPEX:** Atención masiva en lote mediante [HU-MAS-016](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-016/HU-MAS-016-input.md) (`FLUJO-MAS-ADM-OC-MAS-CRE-OPEX` / `C_atencion_solicitud_oc_masivo_opex`).
  - Si la obra avanzó a `EN OBRA` (Fast-Track): La contrata queda inmediatamente habilitada para iniciar labores en campo y posterior liquidación (`HL-116`).
  - Si retornó a `REGISTRADO`: La contrata vuelve a ingresar a cotizar partidas (`HU-MAS-008`).
- **Premisa de Estado Operativo:**  
  Solo se pueden validar o rechazar cotizaciones cuando el Itemplan se encuentra estrictamente en estado **`EN APROBACIÓN`**. En cualquier otro estado (`REGISTRADO`, `PDT. OC`, `EN OBRA`, `TERMINADO`), los controles de validación permanecen deshabilitados o inhibidos.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pantalla de Origen: Bandeja `Consulta +Despliegues` (`01_modal_validacion_cotizacion.png`)

| Campo / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :---: | :--- | :--- |
| **Filtro GESTOR** | Selector / Dropdown | No | Permite filtrar obras asignadas al Gestor Integratel. | ✅ Dato entregado |
| **Botón CONSULTAR** | Botón de Acción | **Sí** | Ejecuta la consulta de obras y puebla la tabla de resultados. | ✅ Dato entregado |
| **Columna ACCIÓN** | Conjunto de iconos | **Sí** | Acciones por fila: Cancelar (cruz roja), Detalle (carpeta/lupa), **Validar Cotización** (círculo negro con check) e Historial. | ✅ Dato entregado |
| **ITEMPLAN** | Texto destacado (Enlace) | No (Display) | Muestra el código correlativo de la obra (ej: `26-1920000015`). | ✅ Dato entregado |
| **ESTADO PLAN** | Badge informativo | No (Display) | Debe encontrarse en `En Aprobación` para que el icono de validación esté activo. | ✅ Dato entregado |
| **TIPO PRESUP** | Texto de solo lectura | No (Display) | Muestra `CAPEX` u `OPEX`, determinando el motor de control presupuestal a aplicar. | ✅ Dato entregado |
| **IMPORTE INICIAL** | Numérico monetario | No (Display) | Importe económico registrado inicialmente en la cotización (ej: `2742.140`). | ✅ Dato entregado |
| **IMPORTE FINAL** | Numérico monetario | No (Display) | Importe total validado de la cotización presentado por la EECC. | ✅ Dato entregado |
| **CM** | Texto alfanumérico | No (Display) | Código del Contrato Marco asociado al proveedor (ej: `3300302934`). | ✅ Dato entregado |
| **PROVEEDOR** | Texto de solo lectura | No (Display) | Razón social de la Empresa Colaboradora asignada (ej: `SETELSA...`). | ✅ Dato entregado |

### 3.2 Modal Interactivo: `SELECCIONAR UNA OPCIÓN`

| Botón en Modal | Tipo de Control | Estilo Visual | Acción Transaccional y Comportamiento |
| :--- | :--- | :--- | :--- |
| **`validar`** | Botón Primario | Énfasis principal | Ejecuta validaciones de contrato, costo mínimo y presupuesto. Si aprueba, enruta a `PDT. OC` o `EN OBRA` (Fast-Track). |
| **`Rechazar`** | Botón de Advertencia | Peligro / Alerta | Anula la cotización y devuelve el Itemplan al estado `REGISTRADO` para ajuste de la contrata. |
| **`Cancelar`** | Botón Secundario | Neutro / Borde | Cierra el modal emergente sin realizar ninguna modificación en el registro. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Creación y atención masiva de Órdenes de Compra por GETEC en SAP (`HL-114` y `HL-115`).
> - Carga o edición de partidas de la cotización por la EECC (gestionado en `HU-MAS-008`).
> - Gestión de excepciones manuales de PEPs en duro (antiguo `array_deuda_angela`, superado por la parametrización de subproyecto).
> - Liquidación y certificación de la obra (`HL-116` a `HL-121`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Trazabilidad |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Transaccional** | Registro mandatorio de usuario (`ROLE_GESTOR_INTEGRATEL`), timestamp, IP y bitácora de acción (`ptr Aprobada` o `ptr Rechazada`). | ✅ Homologada en catálogo global |
| **`RN-GLO-002`** | **Control de Acceso RBAC** | Solo usuarios autenticados con rol Gestor Integratel pueden validar o rechazar cotizaciones. | ✅ Homologada en catálogo global |
| **`RN-MAS-002`** | **Retorno por Rechazo de Cotización a la EECC** | Si el gestor rechaza la cotización, el Itemplan retrocede automáticamente del estado `EN APROBACIÓN` a `REGISTRADO`. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-013`** | **Reglas de Presupuesto en OC Bolsa Móvil** | Los ítems hijos operan bajo el marco del contenedor presupuestal bolsa sin emisión de OC individual externa. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-021`** | **Fast-Track y Bypass de Solicitud de OC para Obras Bolsa e Itemplans Hijos** | En obras OC Bolsa o Itemplans Hijos, la aprobación hereda la OC de la bolsa, omite `PDT. OC` y pasa directamente a `EN OBRA`. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-022`** | **Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco** | Contrato Marco de EECC debe estar activo; cotización debe superar S/ 30.00; y debe existir saldo suficiente en PEP (CAPEX) o CECO (OPEX). | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-003`: *"La cotización del Itemplan {itemplan} ha sido validada exitosamente. La obra transiciona al estado {nuevo_estado}."*
- **Mensajes de Confirmación:**
  - `MSG-MAS-CNF-003`: *"¿Está seguro de que desea {accion} la cotización de la obra {itemplan} por un importe total de S/ {importe}?"*
- **Mensajes Informativos:**
  - `MSG-MAS-028`: *"La cotización ha sido aprobada bajo modalidad OC Bolsa / Itemplan Hijo. Se asignó la OC de la bolsa y la obra transicionó directamente a EN OBRA."*
  - `MSG-MAS-029`: *"La cotización ha sido rechazada exitosamente. El Itemplan retornó al estado REGISTRADO para subsanación de la EECC."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-025`: *"No se puede validar la cotización: El proveedor asignado no cuenta con un Contrato Marco activo o vigente."* (Bloqueo por `RN-MAS-022`)
  - `MSG-MAS-026`: *"El monto total de la cotización es inferior al umbral mínimo requerido para la emisión de Orden de Compra (S/ 30.00)."* (Bloqueo por `RN-MAS-022`)
  - `MSG-MAS-027`: *"Disponibilidad presupuestal insuficiente en la bolsa o elemento PEP asignado para autorizar la cotización. Caso derivado a quiebre presupuestal."* (Bloqueo por `RN-MAS-022`)

---

## 6. Evidencias Visuales (Capturas As-Is)

### Referencia Visual 01: Modal de Validación / Rechazo en Consulta +Despliegues
* **Archivo local:** [`assets/01_modal_validacion_cotizacion.png`](assets/01_modal_validacion_cotizacion.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la fila del Itemplan `26-1920000015` en estado `En Aprobación`, con tipo de presupuesto `CAPEX`, importe de `S/ 2,742.14`, contrato marco `3300302934` y proveedor `SETELSA`. Sobre la grilla se aprecia el modal emergente `SELECCIONAR UNA OPCIÓN` con las alternativas `validar`, `Rechazar` y `Cancelar`.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @validacion_cotizacion
Característica: Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track

  @happy_path @ruta_estandar @capex
  Escenario: Validación exitosa de cotización para obra estándar CAPEX con pase a PDT. OC
    Dado que el Gestor Integratel consulta un Itemplan estándar en estado "EN APROBACIÓN" con tipo de presupuesto "CAPEX"
    Y el proveedor cuenta con Contrato Marco activo y vigente
    Y el monto de la cotización supera el umbral mínimo de S/ 30.00
    Y existe disponibilidad presupuestal suficiente en el elemento PEP asignado
    Cuando el gestor abre el modal de acción y presiona "validar"
    Entonces el sistema descuenta el saldo del elemento PEP
    Y genera la solicitud de "CREACIÓN OC" en estado "PENDIENTE" vinculada a la atención masiva CAPEX (HU-MAS-010)
    Y transiciona el estado del Itemplan a "PDT. OC" emitiendo el mensaje "MSG-MAS-SUC-003"

  @happy_path @ruta_estandar @opex
  Escenario: Validación exitosa de cotización para obra estándar OPEX con pase a PDT. OC
    Dado que el Gestor Integratel consulta un Itemplan estándar en estado "EN APROBACIÓN" con tipo de presupuesto "OPEX"
    Y el proveedor cuenta con Contrato Marco activo y vigente
    Y el monto de la cotización supera el umbral mínimo de S/ 30.00
    Y existe disponibilidad presupuestal suficiente en la línea presupuestal OPEX (CECO/Cuenta) asignada
    Cuando el gestor abre el modal de acción y presiona "validar"
    Entonces el sistema descuenta el saldo presupuestal proyectado de la bolsa OPEX
    Y genera la solicitud de "CREACIÓN OC" en estado "PENDIENTE" vinculada a la atención masiva OPEX (HU-MAS-016)
    Y transiciona el estado del Itemplan a "PDT. OC" emitiendo el mensaje "MSG-MAS-SUC-003"

  @happy_path @fast_track @oc_bolsa
  Escenario: Aprobación Fast-Track para obra bajo modalidad OC Bolsa o Itemplan Hijo
    Dado que el Itemplan en estado "EN APROBACIÓN" opera bajo modalidad "OC Bolsa" o es un "Itemplan Hijo"
    Y cuenta con Contrato Marco activo y presupuesto validado en la bolsa
    Cuando el Gestor Integratel presiona el botón "validar"
    Entonces el sistema hereda automáticamente la Orden de Compra y Cesta de la bolsa contenedora
    Y marca la Orden de Compra como atendida sin generar solicitud externa a SAP
    Y transiciona directamente el estado del Itemplan a "EN OBRA" emitiendo la notificación "MSG-MAS-028"

  @happy_path @rechazo_cotizacion
  Escenario: Rechazo de cotización con retroceso automático al estado REGISTRADO
    Dado que el Gestor Integratel detecta inconsistencias en los montos cotizados del Itemplan
    Cuando abre el modal de decisión y presiona el botón "Rechazar"
    Entonces el sistema anula la cotización actual
    Y transiciona automáticamente el estado del Itemplan a "REGISTRADO"
    Y emite la notificación "MSG-MAS-029" dejando la obra disponible para recotización de la EECC

  @regla_bloqueante @contrato_inactivo
  Escenario: Bloqueo de validación por Contrato Marco inactivo o no vigente
    Dado que la Empresa Colaboradora asociada al Itemplan tiene su Contrato Marco vencido o inactivo
    Cuando el Gestor Integratel intenta validar la cotización presionando "validar"
    Entonces el sistema bloquea la transacción, no altera el estado de la obra
    Y emite el mensaje de error "MSG-MAS-025"

  @regla_bloqueante @presupuesto_insuficiente
  Escenario: Bloqueo de validación por saldo presupuestal insuficiente en PEP
    Dado que el elemento PEP asignado al Itemplan CAPEX no cuenta con saldo disponible suficiente
    Cuando el Gestor Integratel presiona "validar"
    Entonces el sistema bloquea la aprobación, deriva la obra a la bandeja de quiebres presupuestales
    Y emite el mensaje de error "MSG-MAS-027"
```

---

## 8. Referencias Documentales y Trazabilidad

- **Macroproceso en Matriz Operacional:** `HL-113: Validación de cotización` en [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv)
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_mas_despliegue.csv`](../../02_contexto/matrices/matriz_mas_despliegue.csv) (Fila asignada: `HU-MAS-009`)
- **Flujo Oficial de Referencia:** [`02_contexto/flujos/mas_despliegue/obras_despliegue.md`](../../02_contexto/flujos/mas_despliegue/obras_despliegue.md) (`FLUJO-MAS-DESPLIEGUE` - Sección 9.3)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/mas_despliegue.md`](../../01_glosario/reglas_negocio/mas_despliegue.md)
- **Glosario y Mensajes del Dominio:** [`01_glosario/dominios/mas_despliegue.md`](../../01_glosario/dominios/mas_despliegue.md)
- **Función Legacy Analizada:** `asignarGrafoInterna` (Módulos de validación y aprobación interna en PHP CodeIgniter)
