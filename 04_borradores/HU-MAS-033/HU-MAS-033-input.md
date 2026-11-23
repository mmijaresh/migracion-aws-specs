---
id: "HU-MAS-033"
title: "Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories:
  - "HU-MAS-031"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/certificarSolicitudOcOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-033`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-OPEX` (Capacidad 5)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-033` (✅ Entregado)
* **Título de la Historia:** Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Modal de Certificación de Solicitud de OC OPEX (`C_itemplan_creacion_oc::certificarSolicitudOc` / `/certificarSolicitudOcOpex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Certificación Individual OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de certificación (icono dinero/moneda) en la bandeja sobre una solicitud de Certificación de OC OPEX (`tipo_solicitud = 3`) que se encuentre en estado `PENDIENTE`, verificar que el acta cuente con el 100% de firmas digitales suscritas (`idEstadoFirma = 5`) y tenga al menos una PO asociada, abrir el modal de captura, registrar el Código Oficial de Certificación contable de SAP, validar la disponibilidad de saldo en la Línea OPEX configurada (`RN-MAS-024`), y confirmar la transacción atómica para transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`), registrando el número de certificación contable, el usuario validador y la fecha de liquidación en base de datos. (✅ Entregado)
* **Valor / Beneficio (Para):** Formalizar el cierre financiero y contable de los servicios de gasto corriente en Más Despliegue (`RN-MAS-008`), garantizando la correcta imputación contra el Centro de Costos (CECO) y Cuenta Contable de la gerencia operativa (`RN-MAS-024`), y habilitando a la empresa colaboradora para la facturación de sus actividades con total conformidad tributaria y contractual (`RN-GLO-001`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_opex:certify`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnCertificarSolicitud` se presenta activo únicamente en filas con `tipo_solicitud == 3`, `estado == 1` y acta con firmas completas (`idEstadoFirma == 5`).
  - Si las firmas no están completas, el botón se presenta deshabilitado con tooltip explicativo: *"Requiere Acta con 100% de firmas digitales suscritas"*.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/opex/certificacion/procesar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:certify')")`.
  - La transacción `@Transactional(isolation = Isolation.READ_COMMITTED)` actualiza `itemplan_solicitud_orden_compra`, registra `nro_certificacion` y audita la trazabilidad inmutable.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación de Premisas OPEX"]
        start_node(["🟢 Inicio: Clic en icnCertificarSolicitud"]) --> check_status{"❓ ¿Solicitud tipo 3 y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ MSG-MAS-OPE-003: Estado de Hoja No Válido"]
        check_status -- "Sí" --> check_pos{"❓ ¿Cuenta con al menos 1 PO asociada?"}
        check_pos -- "No" --> err_pos["⚠️ MSG-MAS-OPE-004: La Hoja debe tener al menos 1 PO"]
        check_pos -- "Sí" --> check_firmas{"❓ ¿Acta con 100% de firmas (idEstadoFirma = 5)?"}
        check_firmas -- "No" --> err_firmas["⚠️ MSG-MAS-ADM-012: Firmas Digitales Incompletas"]
        check_firmas -- "Sí" --> check_saldo{"❓ ¿Saldo disponible en Línea OPEX?"}
        check_saldo -- "No" --> err_saldo["⚠️ MSG-MAS-OPE-009: Sin saldo presupuestal en línea OPEX"]
        check_saldo -- "Sí" --> open_modal["🪟 Abrir Componente mdlCertificarSolicitudOpex"]
    end

    subgraph S2 ["2. Captura y Validación de Código de Certificación"]
        open_modal --> show_contable["📋 Mostrar Combinatoria: Línea OPEX, CECO, Cuenta y AF"]
        show_contable --> input_codigo["📝 Ingresar Código Oficial en txtCodigoCertificacion"]
        input_codigo --> click_confirm["👆 Clic en btnConfirmarCertificacion"]
        click_confirm --> validate_input{"❓ ¿Código no vacío y formato válido?"}
        validate_input -- "No" --> err_input["⚠️ Ingrese un código de certificación válido"]
        err_input --> input_codigo
        validate_input -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cierre"]
        start_tx --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, nro_certificacion, usuario_valida, fecha_valida)"]
        update_sol --> commit_tx["✅ Commit Transaccional"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionCertificacion: Certificación Exitosa"]
        show_toast --> refresh_row["🔄 Actualizar Fila en Grilla a ATENDIDO"]
        refresh_row --> end_node(["🔴 Fin: Solicitud OPEX Certificada"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Certificación OPEX
* **`icnCertificarSolicitud`:**
  - **Tipo / Control:** Botón con icono de dinero / certificación (`btn-primary` / `mat-icon: monetization_on`).
  - **Disparador:** Clic de usuario en filas con `tipo_solicitud == 3`, `estado == 1` y firmas completas.
  - **Función:** Abre el diálogo modal `mdlCertificarSolicitudOpex`.
* **`mdlCertificarSolicitudOpex`:**
  - **Tipo / Control:** Diálogo modal interactivo (`MatDialog`).
  - **Título:** *"Certificación de Orden de Compra OPEX"*.
  - **Contenido Informativo:** Muestra `lblCodigoSolicitudCert`, `lblItemplanCert`, `lblMontoCertificar` y `lblCombinatoriaContableCert` (Línea OPEX, CECO, Cuenta, Área Funcional).
* **`txtCodigoCertificacion`:**
  - **Tipo / Control:** Cuadro de texto alfanumérico (`MatInput`).
  - **Función:** Captura el número oficial de certificación contable emitido por SAP ERP MM (ej. `CERT-OPEX-2026-0012`).
  - **Validación:** Campo obligatorio; longitud máxima: 20 caracteres; no admite espacios en blanco ni caracteres especiales.
* **`btnConfirmarCertificacion`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-success`).
  - **Disparador:** Clic de usuario; ejecuta el envío transaccional.
  - **Comportamiento Reactivo:** Se deshabilita mientras `txtCodigoCertificacion` esté vacío o durante la ejecución de la petición.
* **`btnCancelarCertificacion`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el modal sin persistir datos.
* **`spnProcesandoCertificacion`:**
  - **Tipo / Control:** Spinner de progreso overlay.
* **`tstNotificacionCertificacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPE-003` | Estado de la solicitud no válido para certificar | `tstNotificacion` | Error Bloqueante | "Estado de Hoja No Válido para la operación solicitada." |
| `MSG-MAS-OPE-004` | Solicitud de certificación sin POs de transporte asociadas | `tstNotificacion` | Error Bloqueante | "La Hoja de Gestión debe tener al menos 1 PO para Certificarla." |
| `MSG-MAS-OPE-005` | Error al validar código de desmontaje en subproyectos específicos | `tstNotificacion` | Error Técnico | "Error al enviar el código de desmontaje, verificar." |
| `MSG-MAS-OPE-009` | Insuficiencia presupuestal en la línea OPEX configurada | `tstNotificacion` | Error Bloqueante | "La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada." |
| `MSG-MAS-ADM-012` | Intento de certificar con firmas digitales incompletas en el acta | `tstNotificacion` | Error Bloqueante | "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas." |
| `MSG-MAS-SUC-015` | Certificación individual exitosa de la orden de compra OPEX | `tstNotificacionCertificacion` | Éxito | "Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código {nroCertificacion}." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Toda solicitud de certificación OPEX exige que el 100% de los firmantes jerárquicos hayan suscrito el Acta (`idEstadoFirma = 5`).
* **`RN-MAS-024` (Consistencia Contable OPEX):** Verifica la disponibilidad de cupo en la Línea OPEX y la validez de la imputación a CECO, Cuenta y Área Funcional antes de comprometer el gasto corriente.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda certificación guarda el identificador de usuario (`usuario_valida`), la fecha de resolución (`fecha_valida`) y el código contable en `nro_certificacion`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El registro queda cerrado inmediatamente en estado `ATENDIDO` (`2`), impidiendo transacciones duplicadas.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Certificación Conforme de Solicitud OPEX (Happy Path)
* **Dado que** el Administrador de OC visualiza una solicitud de certificación OPEX (`tipo_solicitud = 3`) en estado `PENDIENTE`,
* **Y** la solicitud cuenta con al menos 1 PO asociada,
* **Y** el Acta de Certificación registra sus 4 firmas digitales suscritas (`idEstadoFirma = 5`),
* **Y** existe saldo disponible en la línea OPEX configurada,
* **Cuando** hace clic en `icnCertificarSolicitud`, ingresa `"CERT-OPEX-2026-0012"` en `txtCodigoCertificacion` y pulsa `btnConfirmarCertificacion`,
* **Entonces** el sistema actualiza la solicitud al estado `ATENDIDO` (`estado = 2`),
* **Y** graba `"CERT-OPEX-2026-0012"` en el campo `nro_certificacion`,
* **Y** emite la notificación `"Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código CERT-OPEX-2026-0012."`,
* **Y** refresca la fila en la grilla reflejando el estado atendido y el número de certificación.

### Escenario 2: Bloqueo de Certificación por Falta de POs Asociadas
* **Dado que** una solicitud de certificación no registra ninguna PO vinculada en base de datos,
* **Cuando** el usuario intenta certificarla,
* **Entonces** el sistema bloquea la acción y emite el mensaje `"La Hoja de Gestión debe tener al menos 1 PO para Certificarla."` (`MSG-MAS-OPE-004`).

### Escenario 3: Bloqueo de Certificación por Firmas Incompletas en el Acta
* **Dado que** una solicitud de certificación registra su Acta en estado pendiente de firmas (`idEstadoFirma != 5`),
* **Cuando** el usuario intenta interactuar con el control de certificación,
* **Entonces** el sistema mantiene inactivo el botón `icnCertificarSolicitud` o deniega la petición en backend con código HTTP 409 Conflict,
* **Y** muestra el mensaje bloqueante `"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."` (`MSG-MAS-ADM-012`).

### Escenario 4: Bloqueo por Insuficiencia Presupuestal en Línea OPEX
* **Dado que** el saldo disponible en la línea OPEX asignada es inferior al importe a certificar,
* **Cuando** el usuario intenta confirmar la certificación,
* **Entonces** el sistema aborta la transacción y muestra el mensaje `"La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada."` (`MSG-MAS-OPE-009`),
* **Y** orienta al operador a derivar la solicitud a la Bandeja de Quiebres Opex.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de certificación OPEX).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `txt...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_opex:certify`).
- [x] Validación obligatoria de firmas digitales (`RN-MAS-008`), existencia de POs (`MSG-MAS-OPE-004`) y presupuesto OPEX (`RN-MAS-024`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-OPE-003`, `MSG-MAS-OPE-004`, `MSG-MAS-OPE-005`, `MSG-MAS-OPE-009`, `MSG-MAS-ADM-012`, `MSG-MAS-SUC-015`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
