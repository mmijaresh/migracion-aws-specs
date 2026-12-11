---
id: "HU-MAS-024"
title: "Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-021"
successor_stories:
  - "HU-MAS-027" # Visualización de Acta PDF firmada
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-MAS-023"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "createOC"
  permission_db_id: 256
  endpoint: "/certificarSolicitudOc"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-024`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-CAPEX` (Capacidad 4)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-024` (✅ Entregado)
* **Título de la Historia:** Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Modal de Certificación de Solicitud de OC (`C_creacion_oc::certificarSolicitudOc` / `/certificarSolicitudOc`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Certificación Individual CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de certificación (icono billete/moneda) en la bandeja sobre una solicitud de Certificación de OC (`tipo_solicitud = 3`) que se encuentre en estado `PENDIENTE` y cuente con el 100% de firmas digitales suscritas en su Acta (`idEstadoFirma = 5`), abrir el modal de captura, registrar el Código Oficial de Certificación contable de SAP, validar la suficiencia presupuestal en la bolsa PEP 2 y confirmar la transacción atómica para transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`), estampando el número de certificación contable, el usuario validador y la fecha de liquidación en base de datos. (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir formalmente el ciclo contable y financiero de la orden de compra de capital en Más Despliegue (`RN-MAS-008`), habilitando a la empresa colaboradora (EECC) para la emisión de la factura comercial y el trámite de la Hoja de Entrada de Servicios (HES) en SAP ERP con respaldo legal pleno. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_capex:certify`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnCertificarSolicitud` se presenta activo únicamente en filas con `tipo_solicitud == 3`, `estado == 1` y acta con firmas completas (`idEstadoFirma == 5`).
  - Si las firmas no están completas (`idEstadoFirma != 5`), el botón se presenta deshabilitado con tooltip explicativo: *"Requiere Acta con 100% de firmas digitales suscritas"*.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/capex/certificacion/procesar` protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:certify')")`.
  - La transacción `@Transactional(isolation = Isolation.READ_COMMITTED)` actualiza `solicitud_orden_compra`, registra `nro_certificacion`, actualiza saldos en `planobra_bolsa` si aplica y persiste auditoría inmutable (`RN-GLO-001`, `RN-GLO-002`).

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación de Premisas"]
        start_node(["🟢 Inicio: Clic en icnCertificarSolicitud"]) --> check_status{"❓ ¿Solicitud tipo 3 y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Solicitud no apta para certificación"]
        check_status -- "Sí" --> check_firmas{"❓ ¿Acta con 100% de firmas (idEstadoFirma = 5)?"}
        check_firmas -- "No" --> err_firmas["⚠️ MSG-MAS-ADM-012: Acta pendiente de suscripción de firmas"]
        check_firmas -- "Sí" --> check_presupuesto{"❓ ¿Disponibilidad en Bolsa PEP 2?"}
        check_presupuesto -- "No" --> err_presupuesto["⚠️ MSG-MAS-ADM-010: Sin saldo presupuestal suficiente"]
        check_presupuesto -- "Sí" --> open_modal["🪟 Abrir Componente mdlCertificarSolicitud"]
    end

    subgraph S2 ["2. Captura y Validación de Código de Certificación"]
        open_modal --> input_codigo["📝 Ingresar Código Oficial en txtCodigoCertificacion"]
        input_codigo --> click_confirm["👆 Clic en btnConfirmarCertificacion"]
        click_confirm --> validate_input{"❓ ¿Código no vacío y formato válido?"}
        validate_input -- "No" --> err_input["⚠️ Ingrese un código de certificación válido"]
        err_input --> input_codigo
        validate_input -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cierre"]
        start_tx --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 2, nro_certificacion, usuario_valida, fecha_valida)"]
        update_sol --> update_bolsa["📝 Actualizar balance en planobra_bolsa (si aplica)"]
        update_bolsa --> commit_tx["✅ Commit Transaccional"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionCertificacion: Certificación Exitosa"]
        show_toast --> refresh_row["🔄 Actualizar Fila en Grilla a ATENDIDO con Nro. Certificación"]
        refresh_row --> end_node(["🔴 Fin: Solicitud Certificada"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Certificación
* **`icnCertificarSolicitud`:**
  - **Tipo / Control:** Botón con icono de dinero / certificación (`btn-primary` / `mat-icon: monetization_on`).
  - **Disparador:** Clic de usuario en filas con `tipo_solicitud == 3`, `estado == 1` y firmas completas.
  - **Función:** Abre el diálogo modal `mdlCertificarSolicitud`.
* **`mdlCertificarSolicitud`:**
  - **Tipo / Control:** Diálogo modal interactivo (`MatDialog`).
  - **Título:** *"Certificación de Orden de Compra CAPEX"*.
  - **Contenido Informativo:** Muestra `lblCodigoSolicitudCert`, `lblItemplanCert`, `lblMontoCertificar` y `lblWbsPep2Cert`.
* **`txtCodigoCertificacion`:**
  - **Tipo / Control:** Cuadro de texto alfanumérico (`MatInput`).
  - **Función:** Captura el número oficial de certificación contable emitido por SAP ERP (ej. `CERT-2026-000456` o 10 dígitos numéricos).
  - **Validación:** Campo obligatorio; longitud máxima de 20 caracteres; no admite espacios en blanco ni caracteres especiales.
* **`btnConfirmarCertificacion`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-success`).
  - **Disparador:** Clic de usuario; ejecuta el envío transaccional.
  - **Comportamiento Reactivo:** Se deshabilita mientras `txtCodigoCertificacion` esté vacío o durante la ejecución de la petición.
* **`btnCancelarCertificacion`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el modal sin persistir datos.
* **`spnProcesandoCertificacion`:**
  - **Tipo / Control:** Spinner de progreso overlay.
  - **Función:** Se activa durante la persistencia en base de datos.
* **`tstNotificacionCertificacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.
  - **Función:** Notifica la certificación exitosa y el número correlativo asignado.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-ADM-010` | Solicitud sin disponibilidad de saldo presupuestal en bolsa PEP 2 | `tstNotificacion` | Error Bloqueante | "La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción." |
| `MSG-MAS-ADM-012` | Intento de certificar con firmas digitales incompletas en el acta | `tstNotificacion` | Error Bloqueante | "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas." |
| `MSG-MAS-ADM-008` | Falla en la validación de código de desmontaje en subproyectos específicos | `tstNotificacion` | Error Técnico | "Error al enviar el código de desmontaje, verificar." |
| `MSG-MAS-SUC-009` | Certificación individual exitosa de la orden de compra | `tstNotificacionCertificacion` | Éxito | "Se certificó la solicitud de Orden de Compra exitosamente con el código {nroCertificacion}." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Una solicitud de Certificación OC (`tipo_solicitud = 3`) solo puede ser certificada si el 100% de los firmantes jerárquicos configurados han suscrito el Acta (`idEstadoFirma = 5`).
* **`RN-MAS-023` (Control de Techo Presupuestal PEP 2):** Se verifica que el monto liquidado a certificar no rebase el saldo disponible en la bolsa presupuestal PEP 2 de la obra. Si no hay saldo suficiente, la certificación se bloquea (`MSG-MAS-ADM-010`) y debe derivarse a quiebres (`HU-MAS-026`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda certificación guarda el identificador de usuario (`usuario_valida`), la fecha y hora exacta (`fecha_valida`) y el código contable en `nro_certificacion`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El registro queda cerrado inmediatamente en estado `ATENDIDO` (`2`), impidiendo dobles certificaciones concurrentes.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Certificación Conforme de Solicitud con Firmas y Presupuesto Válidos (Happy Path)
* **Dado que** el Administrador de OC visualiza una solicitud de certificación (`tipo_solicitud = 3`) en estado `PENDIENTE`,
* **Y** el Acta de Certificación cuenta con sus 4 firmas digitales suscritas (`idEstadoFirma = 5`),
* **Y** la bolsa PEP 2 registra saldo disponible suficiente,
* **Cuando** hace clic en `icnCertificarSolicitud`, ingresa `"CERT-2026-8899"` en `txtCodigoCertificacion` y pulsa `btnConfirmarCertificacion`,
* **Entonces** el sistema actualiza la solicitud al estado `ATENDIDO` (`estado = 2`),
* **Y** graba `"CERT-2026-8899"` en el campo `nro_certificacion`,
* **Y** emite la notificación `"Se certificó la solicitud de Orden de Compra exitosamente con el código CERT-2026-8899."`,
* **Y** refresca la fila en la grilla mostrando el número de certificación y el badge `ATENDIDO` en verde.

### Escenario 2: Bloqueo de Certificación por Firmas Incompletas en el Acta
* **Dado que** una solicitud de certificación registra su Acta en estado pendiente de firmas (`idEstadoFirma != 5`),
* **Cuando** el usuario intenta interactuar con el control de certificación,
* **Entonces** el sistema mantiene inactivo el botón `icnCertificarSolicitud` o deniega la petición en backend con código HTTP 409 Conflict,
* **Y** muestra el mensaje bloqueante `"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."` (`MSG-MAS-ADM-012`).

### Escenario 3: Bloqueo por Insuficiencia Presupuestal en PEP 2
* **Dado que** el saldo disponible en la bolsa PEP 2 es inferior al importe a certificar,
* **Cuando** el usuario intenta confirmar la certificación,
* **Entonces** el sistema aborta la transacción y muestra el mensaje `"La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción."` (`MSG-MAS-ADM-010`),
* **Y** orienta al operador a derivar la solicitud a la Bandeja de Quiebres Capex.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de certificación).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `txt...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_capex:certify`).
- [x] Validación obligatoria de firmas digitales (`RN-MAS-008`) y techo presupuestal PEP 2 (`RN-MAS-023`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-ADM-008`, `MSG-MAS-ADM-010`, `MSG-MAS-ADM-012`, `MSG-MAS-SUC-009`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-CAPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
