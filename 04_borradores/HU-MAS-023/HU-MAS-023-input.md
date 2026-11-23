---
id: "HU-MAS-023"
title: "Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-021"
successor_stories:
  - "HU-MAS-024" # Certificación individual (desbloqueo de solicitudes en espera)
applicable_business_rules:
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "createOC"
  permission_db_id: 256
  endpoint: "/valSolEdiOC"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-023`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-CAPEX` (Capacidad 3)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-023` (✅ Entregado)
* **Título de la Historia:** Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Validación Individual de Solicitud de Edición de OC (`C_creacion_oc::validarSolicitudEdicionOC` / `/valSolEdiOC`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Validación de Edición CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de validación (icono check verde) sobre una solicitud de Edición de OC (`tipo_solicitud = 2`) en estado `PENDIENTE`, capturar el valor del Costo SAP conciliado en el diálogo modal emergente, validar automáticamente que la diferencia económica frente al costo liquidado en Web PO no supere la tolerancia permitida de $\text{S/ } 1.00$ ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$), y confirmar la persistencia atómica para transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`), actualizando el maestro de obra y liberando de forma automática cualquier solicitud de certificación que se encuentre retenida en espera de edición (`estado = 4` a `1`). (✅ Entregado)
* **Valor / Beneficio (Para):** Conciliar fielmente los montos ejecutados en campo con los compromisos financieros registrados en SAP ERP MM/FI (`RN-MAS-006`), habilitando la continuidad operativa del circuito de certificación sin intervención manual ni desfases contables (`RN-MAS-008`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_capex:validate_edition`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnValidarEdicion` solo se renderiza activo en las filas donde `tipo_solicitud == 2` y `estado == 1` mediante directiva `*hasPermission="['mas_despliegue:orden_compra_capex:validate_edition']"`.
  - El modal de diálogo `mdlValidarEdicion` ejecuta validación reactiva en caliente sobre `txtCostoSap` calculando dinámicamente la diferencia con `lblCostoWebPo`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/capex/edicion/validar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:validate_edition')")`.
  - Ejecución atómica encapsulada bajo `@Transactional(isolation = Isolation.READ_COMMITTED)` garantizando la actualización simultánea de `solicitud_orden_compra`, `planobra` y la reactivación de solicitudes de certificación en espera (`RN-MAS-008`, `RN-GLO-002`).

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo e Ingreso de Datos"]
        start_node(["🟢 Inicio: Clic en icnValidarEdicion"]) --> check_status{"❓ ¿Solicitud tipo 2 y estado PENDIENTE?"}
        check_status -- "No" --> err_invalid_state["⚠️ Solicitud No Apta para Edición"]
        check_status -- "Sí" --> open_dialog["🪟 Desplegar Diálogo Modal mdlValidarEdicion"]
        open_dialog --> show_web_cost["📋 Mostrar Costo Liquidado en Web PO: lblCostoWebPo"]
        show_web_cost --> input_sap_cost["📝 Operador digita Costo SAP en txtCostoSap"]
    end

    subgraph S2 ["2. Validación Algorítmica de Tolerancia (RN-MAS-006)"]
        input_sap_cost --> click_submit["👆 Clic en btnConfirmarEdicion"]
        click_submit --> check_numeric{"❓ ¿Costo SAP numérico mayor a cero?"}
        check_numeric -- "No" --> err_numeric["⚠️ MSG-MAS-ADM-001: Debe ingresar el costo correctamente."]
        err_numeric --> input_sap_cost
        check_numeric -- "Sí" --> calc_delta["🔢 Calcular delta = |Costo SAP - Costo Web PO|"]
        calc_delta --> check_tolerance{"❓ ¿delta <= S/ 1.00?"}
        check_tolerance -- "No" --> err_tolerance["⚠️ MSG-MAS-ADM-002: LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."]
        err_tolerance --> input_sap_cost
    end

    subgraph S3 ["3. Persistencia Atómica y Cascada (RN-MAS-008)"]
        check_tolerance -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 2, usuario_valida, fecha_valida)"]
        update_sol --> update_obra["📝 Actualizar planobra (costo_sap = Costo SAP)"]
        update_obra --> check_pending_cert{"❓ ¿Existe Solicitud de Certificación en estado 4 (EDICION)?"}
        check_pending_cert -- "Sí" --> release_cert["🚀 Actualizar Solicitud de Certificación a estado 1 (PENDIENTE)"]
        check_pending_cert -- "No" --> commit_tx["✅ Commit Transaccional"]
        release_cert --> commit_tx
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionEdicion: Validación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Fila en Grilla a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Edición Conciliada"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Edición
* **`icnValidarEdicion`:**
  - **Tipo / Control:** Botón de acción con icono de check (`btn-success` / `mat-icon: check_circle`).
  - **Disparador:** Clic de usuario en filas de la grilla con `tipo_solicitud == 2` y `estado == 1`.
  - **Función:** Abre el diálogo de captura `mdlValidarEdicion`.
* **`mdlValidarEdicion`:**
  - **Tipo / Control:** Diálogo modal interactivo (`MatDialog`).
  - **Título:** *"Conciliación de Costo SAP - Solicitud de Edición de OC"*.
* **`lblCostoWebPo`:**
  - **Tipo / Control:** Etiqueta tipográfica de solo lectura (`H3` / `Badge`).
  - **Función:** Muestra el costo total liquidado en Web PO en formato moneda (`S/ #,##0.00`).
* **`txtCostoSap`:**
  - **Tipo / Control:** Cuadro de texto numérico con máscara de moneda (`MatInput`).
  - **Función:** Captura el monto reportado en SAP ERP MM.
  - **Validación en Caliente:** Solo admite dígitos y hasta 2 decimales; calcula en tiempo real la diferencia con `lblCostoWebPo`.
* **`lblDiferenciaCalculada`:**
  - **Tipo / Control:** Etiqueta dinámica de estado reactivo.
  - **Función:** Muestra la diferencia calculada en tiempo real:
    * Si la diferencia es $\le \text{S/ } 1.00$: Texto en verde con mensaje *"Diferencia dentro de tolerancia comercial (S/ X.XX)"*.
    * Si excede $\text{S/ } 1.00$: Texto en rojo de alerta *"Diferencia excede el límite permitido de S/ 1.00"*.
* **`btnConfirmarEdicion`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-primary`).
  - **Comportamiento Reactivo:** Se deshabilita si `txtCostoSap` está vacío, no es numérico o la diferencia supera $\text{S/ } 1.00$.
* **`btnCancelarEdicion`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el diálogo sin aplicar cambios.
* **`spnValidandoEdicion`:**
  - **Tipo / Control:** Indicador de progreso / Spinner overlay.
  - **Función:** Se muestra durante el envío y confirmación del backend.
* **`tstNotificacionEdicion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.
  - **Función:** Informa el resultado exitoso de la operación.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-ADM-001` | Costo SAP vacío, negativo o no numérico | `mdlValidarEdicion` | Error Validación | "Debe ingresar el costo correctamente." |
| `MSG-MAS-ADM-002` | Diferencia entre Costo SAP y Web PO excede tolerancia de S/ 1.00 | `mdlValidarEdicion` | Error Bloqueante | "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO." |
| `MSG-MAS-SUC-008` | Validación y actualización exitosa de la edición | `tstNotificacionEdicion` | Éxito | "Se validó la solicitud de edición exitosamente y se actualizó el costo SAP de la obra." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición y Conciliación de Costo SAP):** Toda validación de edición exige que el Costo SAP conciliado no difiera en más de $\text{S/ } 1.00$ respecto del costo liquidado en Web PO:
  $$|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$$
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Al validarse la solicitud de edición, el sistema debe inspeccionar si la obra registra una solicitud de certificación retenida en estado `EN ESPERA DE EDICION` (`estado = 4`). Si es así, la promueve automáticamente al estado `PENDIENTE` (`estado = 1`), permitiendo que el circuito continúe hacia la certificación contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Registra el identificador del usuario validador (`usuario_valida`), la fecha de resolución (`fecha_valida`) y el nuevo monto en `planobra.costo_sap`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción atómica impide que dos operadores validen simultáneamente la misma solicitud de edición.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Conciliación y Validación Exitosa de Edición de OC (Happy Path)
* **Dado que** el Administrador de OC con scope `mas_despliegue:orden_compra_capex:validate_edition` visualiza una solicitud de edición en estado `PENDIENTE` con costo Web PO de `S/ 14,250.00`,
* **Cuando** pulsa `icnValidarEdicion`, ingresa `S/ 14,250.80` en `txtCostoSap` (diferencia de `S/ 0.80` $\le 1.00$) y hace clic en `btnConfirmarEdicion`,
* **Entonces** el sistema persiste la transacción atómicamente,
* **Y** actualiza la solicitud al estado `ATENDIDO` (`estado = 2`),
* **Y** actualiza `planobra.costo_sap` con el monto ingresado,
* **Y** emite la notificación `tstNotificacionEdicion` con el mensaje oficial `"Se validó la solicitud de edición exitosamente y se actualizó el costo SAP de la obra."`.

### Escenario 2: Liberación en Cascada de Solicitud de Certificación en Espera de Edición
* **Dado que** la obra vinculada a la solicitud de edición posee una solicitud de certificación en estado `EN ESPERA DE EDICION` (`estado = 4`),
* **Cuando** el usuario confirma satisfactoriamente la validación de edición con Costo SAP dentro de tolerancia,
* **Entonces** el sistema actualiza automáticamente la solicitud de certificación al estado `PENDIENTE` (`estado = 1`) (`RN-MAS-008`),
* **Y** dicha solicitud de certificación queda habilitada de inmediato para ser procesada en la bandeja o en lote.

### Escenario 3: Bloqueo por Discrepancia Superior a la Tolerancia de S/ 1.00
* **Dado que** la solicitud de edición registra un costo Web PO de `S/ 14,250.00`,
* **Cuando** el usuario ingresa en `txtCostoSap` el valor `S/ 14,255.00` (diferencia de `S/ 5.00` $> 1.00$),
* **Entonces** el sistema bloquea el botón `btnConfirmarEdicion` o rechaza la petición en backend,
* **Y** muestra el mensaje de error oficial `"LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."` (`MSG-MAS-ADM-002`),
* **Y** mantiene la solicitud intacta en su estado `PENDIENTE`.

### Escenario 4: Bloqueo por Formato de Costo SAP Inválido
* **Dado que** el operador ingresa un valor alfanumérico no válido o deja en blanco `txtCostoSap`,
* **Cuando** intenta confirmar la acción,
* **Entonces** el sistema detiene el avance y muestra el mensaje `"Debe ingresar el costo correctamente."` (`MSG-MAS-ADM-001`).

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de mutación financiera).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `txt...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_capex:validate_edition`).
- [x] Regla matemática de tolerancia explícita ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$).
- [x] Sincronización en cascada de solicitudes de certificación en espera (`RN-MAS-008`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-ADM-001`, `MSG-MAS-ADM-002`, `MSG-MAS-SUC-008`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-CAPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
