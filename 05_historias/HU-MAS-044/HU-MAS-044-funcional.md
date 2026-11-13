---
id: HU-MAS-044
title: "Especificación Funcional: Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-044 -- Especificación Funcional: Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas Contables y Auditores de Gasto Operativo (TDP / GETEC / Finanzas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/liberarSolicitudOpexRobotRPADespliegue`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres OPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso resolutivo para dictaminar la liberación formal de solicitudes de **Orden de Compra bajo gasto corriente (OPEX)** retenidas en la **Bandeja de Quiebres Presupuestales**. Permite a los Analistas de GETEC y Supervisores Financieros evaluar la solicitud y seleccionar entre dos modalidades de resolución: mantener la imputación contable existente ("SOLO LIBERAR") cuando se confirmen fondos corrientes adicionales, o asociar una nueva combinatoria contable autorizada ("CAMBIAR CUENTA") compuesta por Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX con saldo disponible proyectado. Asimismo, en proyectos amparados bajo contratos marco **SBE**, el sistema resuelve automáticamente el producto contable equivalente para su correcta imputación en SAP. Al confirmarse el dictamen, la solicitud queda desbloqueada y lista para la atención de compras, erradicando contingencias operativas sin alterar indebidamente las fases de la obra.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC o Supervisor Financiero OPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una solicitud en quiebre presupuestal OPEX y dictaminar su liberación (manteniendo la cuenta o reasignando una nueva combinatoria contable con saldo disponible), resolviendo automáticamente el producto contable en contratos SBE.
* **Para:** Restablecer la continuidad operativa de la compra corriente en SAP ERP, asegurar la correcta imputación en el centro de costos operativo y evitar inconsistencias en la facturación y pago a empresas colaboradoras.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista Financiero GETEC** | `ROLE_ANALISTA_GETEC` | Apertura del diálogo de liberación, selección de modalidad resolutiva, vinculación de combinatorias contables y confirmación del dictamen. |
| **Supervisor Financiero OPEX** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Supervisión y visado de reasignaciones contables en subproyectos de gasto corriente. |
| **Auditor Contable** | `ROLE_AUDITOR_FINANCIERO` | Fiscalización de trazas de auditoría de cuentas contables y contratos SBE reasignados. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa autenticada con permisos de liberación sobre solicitudes de gasto operativo OPEX.
2. La solicitud de compra debe registrarse en la Bandeja de Quiebres OPEX en condición de quiebre activo.
3. Si se selecciona la modalidad de cambio de cuenta, la nueva combinatoria contable debe pertenecer al catálogo autorizado del subproyecto y disponer de saldo proyectado suficiente.

### 3.2 Disparadores
* El analista financiero hace clic sobre el icono de acción **Liberar Solicitud** (`icnAccionLiberarOpex`) en la grilla principal de quiebres OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura y Selección de Modalidad"]
        start_node(["🟢 Inicio: Clic en icnAccionLiberarOpex"]) --> open_modal["🪟 Desplegar Modal mdlLiberarSolicitudOpex"]
        open_modal --> check_tipo{"¿Tipo de Solicitud = Certificación?"}
        check_tipo -- "Sí" --> lock_cert["🔒 Ocultar Opción CAMBIAR CUENTA y Fijar SOLO LIBERAR"]
        check_tipo -- "No" --> show_options["📋 Mostrar Opciones: CAMBIAR CUENTA y SOLO LIBERAR"]
        lock_cert --> select_mode["👆 Seleccionar Modalidad en rdoModalidadLiberarOpex"]
        show_options --> select_mode
    end

    subgraph S2 ["2. Parametrización y Validación"]
        select_mode --> eval_choice{"¿Modalidad Seleccionada?"}
        eval_choice -- "SOLO LIBERAR" --> ready_submit["✅ Habilitar Botón Aceptar"]
        eval_choice -- "CAMBIAR CUENTA" --> show_sub["📂 Desplegar Selector de Combinatoria Contable"]
        show_sub --> pick_combo["📑 Seleccionar CECO, Cuenta, Área Funcional y Línea OPEX"]
        pick_combo --> check_funds{"¿Saldo Proyectado >= Costo Solicitud?"}
        check_funds -- "No" --> warn_funds["⚠️ Alerta: Saldo insuficiente en Línea OPEX"]
        warn_funds --> pick_combo
        check_funds -- "Sí" --> ready_submit
    end

    subgraph S3 ["3. Procesamiento y Cierre"]
        ready_submit --> click_accept["👆 Clic en btnAceptarLiberarOpex"]
        click_accept --> show_spn["⏳ Activar Indicador spnProcesandoLiberacionOpex"]
        show_spn --> check_sbe{"¿Contrato Padre SBE?"}
        check_sbe -- "Sí" --> resolve_sbe["🔍 Resolver Producto Homólogo en Catálogo SBE"]
        resolve_sbe --> sbe_ok{"¿Producto Encontrado?"}
        sbe_ok -- "No" --> err_sbe["🚫 Error MSG-MAS-QBO-010: Cuenta sin producto homólogo"]
        err_sbe --> end_fail(["🔴 Fin: Transacción Abortada"])
        sbe_ok -- "Sí" --> apply_changes["📝 Asignar Producto Homólogo y Actualizar Imputación"]
        check_sbe -- "No" --> apply_changes
        apply_changes --> clean_flag["🧹 Remover Marca de Quiebre de la Obra"]
        clean_flag --> audit_log["📝 Asentar Registro Inmutable en Bitácora de Auditoría"]
        audit_log --> emit_success["🎉 Emitir Notificación de Éxito MSG-MAS-SUC-044"]
        emit_success --> refresh_view["🔄 Actualizar Grilla y Remover Solicitud Atendida"]
        refresh_view --> end_success(["🔴 Fin: Solicitud Derivada para Generación de OC"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Selección de Solicitud y Apertura Modal
1. El analista identifica la solicitud retenida en la Bandeja de Quiebres OPEX y presiona el icono de liberación.
2. El sistema valida los privilegios del usuario y despliega el diálogo modal `mdlLiberarSolicitudOpex`.
3. El modal exhibe en su cabecera el código de la obra (Itemplan), código de la solicitud y tipo de transacción (Creación, Edición o Certificación).

### Paso 2: Elección de Modalidad Resolutiva
1. Si la solicitud corresponde a una certificación de obra, el sistema oculta por regla funcional la alternativa de cambio de cuenta, marcando de forma predeterminada la opción "SOLO LIBERAR".
2. Si corresponde a creación o edición de Orden de Compra, el analista puede optar por:
   * **"SOLO LIBERAR":** Procede a levantar la retención manteniendo intacta la imputación contable actual.
   * **"CAMBIAR CUENTA":** Despliega el contenedor de selección contable para asociar una nueva combinación autorizada.

### Paso 3: Selección de Combinatoria Contable y Validación de Fondos
1. Al marcar el cambio de cuenta, el analista interactúa con el catálogo de combinatorias autorizadas para el subproyecto (`HU-MAS-045`), seleccionando el Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX.
2. El sistema valida que la Línea OPEX seleccionada cuente con saldo disponible proyectado suficiente para respaldar el importe de la compra.

### Paso 4: Confirmación y Resolución Automática SBE
1. El usuario pulsa el botón `btnAceptarLiberarOpex`.
2. El sistema despliega el diálogo de confirmación `MSG-MAS-CNF-044` y activa el indicador `spnProcesandoLiberacionOpex`.
3. Si la obra pertenece a un contrato marco **SBE**, el sistema consulta de forma automática la correspondencia de la cuenta contable para resolver el identificador de producto homólogo en SAP. Si la cuenta seleccionada carece de producto correlativo, la operación se interrumpe emitiendo `MSG-MAS-QBO-010`.
4. El sistema ejecuta las actualizaciones de forma atómica:
   * Asigna la nueva imputación contable a la solicitud.
   * Remueve la condición de quiebre en la obra y establece la marca formal de liberación.
   * Registra el dictamen en la bitácora histórica de auditoría.
5. El diálogo se cierra, se notifica el éxito mediante `MSG-MAS-SUC-044` y la solicitud se transfiere al circuito de atención masiva de compras.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-003` -- Datos Mandatorios para Atención de Creación de OC:** Garantiza que la solicitud liberada cuente con todos los campos requeridos para su correcta interfaz hacia SAP ERP.
* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Establece que la reasignación opera estrictamente sobre estructuras de gasto corriente (CECO, Cuenta Contable, Área Funcional y Línea OPEX), prohibiendo elementos PEP de inversión.
* **`RN-MAS-022` -- Disponibilidad Presupuestal OPEX:** Exige que la combinatoria contable asignada cuente con saldo disponible proyectado igual o superior al costo requerido.
* **`RN-MAS-024` -- Consistencia Contable OPEX y Unicidad de OC:** Dictamina que la liberación formal remueve de forma atómica la condición de quiebre de la obra y habilita su transición operativa.
* **Regla Funcional de Vinculación SBE:** En obras bajo contrato padre SBE, la cuenta contable debe tener un código de producto homólogo registrado en el catálogo maestro; en caso contrario, se bloquea la liberación.
* **`RN-MAS-028` -- Bifurcación y Resolución de Solicitudes en Quiebre:** Regula la salida formal de la bandeja, registrando en auditoría la traza de liberación y la estructura contable adjudicada.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados e Integridad de Ciclo de Vida:** Garantiza la coherencia histórica de la obra sin regresiones arbitrarias.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige credenciales activas y perfiles facultados para alterar compromisos contables.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-044` | Éxito | `"La solicitud {codigoSolicitud} de la obra {itemplan} ha sido liberada exitosamente."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBO-003` | Advertencia | `"Debe seleccionar una acción para guardar."` | Alerta visual en banner ámbar sobre el formulario del modal. |
| `MSG-MAS-QBO-004` | Advertencia | `"Debe ingresar una cuenta, CECO y área funcional para guardar."` | Resaltado en rojo de los campos contables incompletos. |
| `MSG-MAS-QBO-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Diálogo modal de error impidiendo la ejecución de la acción. |
| `MSG-MAS-QBO-010` | Error / Bloqueo | `"No se encontró el id producto asociado a la cuenta."` | Cuadro de alerta roja bloqueante impidiendo el cierre del modal. |
| `MSG-MAS-CNF-044` | Confirmación | `"¿Está seguro de proceder con la liberación de la solicitud OPEX {codigoSolicitud} bajo la modalidad seleccionada?"` | Diálogo modal de confirmación con botones 'Aceptar' y 'Cancelar'. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`mdlLiberarSolicitudOpex` (Diálogo Modal de Liberación):**
  * *Ubicación y Estilo:* Modal centrado (ancho 650px) con fondo oscurecido (backdrop) y cabecera descriptiva.
* **`rdoModalidadLiberarOpex` (Grupo de Opciones de Modalidad):**
  * *Comportamiento:* Radio buttons excluyentes:
    * `rdoOpcionCambiarCuentaOpex`: "CAMBIAR CUENTA" (despliega el panel de combinatoria). Oculto en certificaciones.
    * `rdoOpcionSoloLiberarOpex`: "LIBERAR" (mantiene la combinatoria existente).
* **`pnlCuentaContableOpex` (Panel de Combinatoria Contable):**
  * *Comportamiento:* Contenedor desplegable que aloja los campos de visualización de CECO, Cuenta Contable, Área Funcional y Línea OPEX vinculados.
* **`btnAceptarLiberarOpex` (Botón Principal de Confirmación):**
  * *Comportamiento:* Valida la integridad del formulario, activa el spinner `spnProcesandoLiberacionOpex` y dispara la llamada transaccional.
* **`btnCancelarLiberarOpex` (Botón Secundario):**
  * *Comportamiento:* Cierra el diálogo modal sin persistir ninguna modificación.
* **`spnProcesandoLiberacionOpex` (Indicador de Progreso):**
  * *Comportamiento:* Animación de carga superpuesta en el botón de confirmación.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-044 @smoke @happy_path
Escenario: Liberación exitosa de solicitud OPEX con reasignación de combinatoria contable
  Dado que la solicitud "2026-07-00321" de la obra "26-0003322114" está en quiebre OPEX por falta de saldo en Línea OPEX
  Y el analista financiero abre el modal de liberación
  Cuando selecciona la opción "CAMBIAR CUENTA"
  Y asocia la combinatoria válida con CECO "PE102030", Cuenta "6220101000", AF "1001" y Línea OPEX "MANTENIMIENTO_FO"
  Y presiona el botón "Aceptar"
  Entonces el sistema actualiza la solicitud de compra con la nueva estructura contable
  Y remueve la marca de quiebre en la obra
  Y registra la traza de auditoría con tipo "LIBERADO"
  Y cierra el modal emitiendo la notificación de éxito "MSG-MAS-SUC-044"

@HU-MAS-044 @happy_path @sbe_mapping
Escenario: Resolución automática de id_producto para obra con contrato padre SBE
  Dado que la obra pertenece a un contrato padre SBE
  Cuando el analista confirma el cambio de cuenta contable
  Entonces el sistema consulta el catálogo maestro y resuelve el código de producto homólogo
  Y asigna el código de producto a la solicitud completando la transacción exitosamente

@HU-MAS-044 @negative @sbe_mapping_error
Escenario: Bloqueo de liberación en contrato SBE por cuenta sin producto homólogo
  Dado que la obra pertenece a un contrato padre SBE
  Cuando el analista intenta asociar una cuenta contable que carece de producto homólogo
  Entonces el sistema bloquea la transacción
  Y muestra la alerta obligatoria "MSG-MAS-QBO-010" impidiendo la liberación

@HU-MAS-044 @alternative @cancel
Escenario: Descarte del diálogo de liberación
  Dado que el analista abrió el modal de liberación OPEX
  Cuando pulsa el botón "Cancelar"
  Entonces el modal se cierra inmediatamente sin aplicar ningún cambio
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) — Grilla analítica desde donde se dispara la acción.
* **Componente de Apoyo:** [`Inspección Modal y Selección Unívoca de Combinatorias OPEX (HU-MAS-045)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045.md) — Proveedor de la combinatoria contable seleccionada.
* **Módulo Receptor:** [`Atención Masiva de Órdenes de Compra OPEX (HU-MAS-031)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-031/HU-MAS-031.md) — Bandeja que recibe la solicitud liberada para la asignación de Cesta y OC en SAP.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

