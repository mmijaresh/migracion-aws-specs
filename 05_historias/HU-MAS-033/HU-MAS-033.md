---
id: HU-MAS-033
title: "Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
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
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-033 -- Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 5: Certificación Operativa Individual)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/certificarSolicitudOcOpex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la capacidad transaccional para la formalización del cierre contable y certificación individual de solicitudes de **Orden de Compra OPEX** (`tipo_solicitud = 3`) en Más Despliegue. Permite a los Administradores de OC y analistas de gestión económica (GETEC) verificar la conformidad técnica de la liquidación, comprobar que el Acta cuente con el 100% de firmas digitales suscritas (`RN-MAS-008`), validar la existencia de al menos una PO de transporte asociada y corroborar la disponibilidad presupuestal en la Línea OPEX activa (`RN-MAS-024`). Al confirmarse la operación, se registra el Código Oficial de Certificación contable emitido por SAP ERP MM y se conmuta la solicitud al estado **`ATENDIDO`** (`id_estado = 2`) en una transacción atómica inmutable (`RN-GLO-001`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (`ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Seleccionar la acción de certificación (icono moneda/billete) sobre una solicitud de Certificación OPEX en estado `PENDIENTE`, abrir el modal de captura, registrar el código contable de certificación oficial y confirmar la transacción.
* **Para:** Formalizar el cierre financiero de los servicios de gasto corriente en Más Despliegue (`RN-MAS-008`), asegurando la correcta imputación contra el Centro de Costos (CECO) y Cuenta Contable de la gerencia operativa (`RN-MAS-024`), y habilitando a la empresa colaboradora a facturar sus servicios con plena conformidad legal y tributaria (`RN-GLO-001`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Aprobación y resolución de certificaciones contables de órdenes de compra.
  * `ROLE_GETEC`: Conciliación presupuestal y registro de códigos de liquidación contable.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:certify`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación de Premisas OPEX"]
        start_node(["🟢 Inicio: Clic en icnCertificarSolicitud"]) --> check_status{"¿Solicitud tipo CERTIFICACIÓN y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ MSG-MAS-OPE-003: Estado No Válido"]
        check_status -- "Sí" --> check_pos{"¿Cuenta con al menos 1 PO asociada?"}
        check_pos -- "No" --> err_pos["⚠️ MSG-MAS-OPE-004: Requiere al menos 1 PO"]
        check_pos -- "Sí" --> check_firmas{"¿Acta con 100% de firmas (idEstadoFirma = 5)?"}
        check_firmas -- "No" --> err_firmas["⚠️ MSG-MAS-ADM-012: Firmas Digitales Incompletas"]
        check_firmas -- "Sí" --> check_saldo{"¿Saldo disponible en Línea OPEX?"}
        check_saldo -- "No" --> err_saldo["⚠️ MSG-MAS-OPE-009: Sin saldo en línea OPEX"]
        check_saldo -- "Sí" --> open_modal["🪟 Abrir Componente mdlCertificarSolicitudOpex"]
    end

    subgraph S2 ["2. Captura y Validación de Código de Certificación"]
        open_modal --> show_contable["📋 Mostrar Combinatoria: Línea OPEX, CECO, Cuenta y AF"]
        show_contable --> input_codigo["📝 Ingresar Código Oficial en txtCodigoCertificacion"]
        input_codigo --> click_confirm["👆 Clic en btnConfirmarCertificacion"]
        click_confirm --> validate_input{"¿Código no vacío y formato válido?"}
        validate_input -- "No" --> err_input["⚠️ Ingrese un código de certificación válido"]
        err_input --> input_codigo
        validate_input -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cierre"]
        start_tx --> update_sol["📝 Actualizar Solicitud a ATENDIDO con código contable y usuario"]
        update_sol --> commit_tx["✅ Commit Transaccional"]
        commit_tx --> show_toast["🔔 Notificar: Certificación Exitosa MSG-MAS-SUC-015"]
        show_toast --> refresh_row["🔄 Actualizar Fila en Grilla a ATENDIDO"]
        refresh_row --> end_node(["🔴 Fin: Solicitud OPEX Certificada"])
    end
```

### 2.3 Componentes de Interfaz de Usuario
* **Disparador:** `icnCertificarSolicitud` (botón con icono de dinero / moneda en filas con `tipo_solicitud == 3`, `estado == 1` y firmas completas).
* **Modal de Captura (`mdlCertificarSolicitudOpex`):** Diálogo emergente con título *"Certificación de Orden de Compra OPEX"*.
* **Campos Informativos:** Muestra `lblCodigoSolicitudCert`, `lblItemplanCert`, `lblMontoCertificar` y la combinatoria contable (`lblCombinatoriaContableCert`: Línea OPEX, CECO, Cuenta Contable y Área Funcional).
* **Campo de Entrada:** `txtCodigoCertificacion` (caja de texto alfanumérica obligatoria, longitud máxima 20 caracteres, formato regex `^[A-Z0-9\-_]{5,20}$`).
* **Botones:**
  * `btnConfirmarCertificacion`: Dispara el envío transaccional.
  * `btnCancelarCertificacion`: Descarta el diálogo sin aplicar modificaciones.
* **Indicadores:** `spnProcesandoCertificacion` (spinner de progreso durante el commit).

### 2.4 Reglas de Negocio y Mensajería (SSOT)
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Toda solicitud de certificación OPEX exige que el 100% de los firmantes jerárquicos hayan suscrito el Acta (`idEstadoFirma = 5`).
* **`RN-MAS-024` (Consistencia Contable OPEX):** Verifica la disponibilidad de cupo en la Línea OPEX y la validez de la imputación a CECO, Cuenta y Área Funcional antes de comprometer el gasto corriente.
* **Existencia Obligatoria de POs:** La solicitud debe tener al menos una PO de mano de obra de transporte vinculada (`MSG-MAS-OPE-004`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Registra el usuario validador (`usuario_valida`), la fecha de resolución (`fecha_valida`) y el código oficial en `nro_certificacion`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El registro queda cerrado inmediatamente en estado `ATENDIDO` (`2`), impidiendo certificaciones duplicadas.
* **Mensajes Oficiales:**
  * `MSG-MAS-OPE-003`: *"Estado de Hoja No Válido para la operación solicitada."*
  * `MSG-MAS-OPE-004`: *"La Hoja de Gestión debe tener al menos 1 PO para Certificarla."*
  * `MSG-MAS-OPE-009`: *"La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada."*
  * `MSG-MAS-ADM-012`: *"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."*
  * `MSG-MAS-SUC-015`: *"Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código {nroCertificacion}."*

---

## 3. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
Característica: Certificación Operativa Individual de Solicitudes de OC OPEX

  Escenario: Certificación Conforme de Solicitud OPEX (Happy Path)
    Dado que el Administrador de OC visualiza una solicitud de certificación OPEX (tipo_solicitud = 3) en estado "PENDIENTE"
    Y la solicitud cuenta con al menos 1 PO de transporte asociada
    Y el Acta de Certificación registra sus 4 firmas digitales suscritas (idEstadoFirma = 5) segun "RN-MAS-008"
    Y existe saldo disponible en la línea OPEX configurada segun "RN-MAS-024"
    Cuando hace clic en "icnCertificarSolicitud", ingresa "CERT-OPEX-2026-0012" en "txtCodigoCertificacion" y pulsa "btnConfirmarCertificacion"
    Entonces el sistema actualiza la solicitud al estado "ATENDIDO" (estado = 2)
    Y graba "CERT-OPEX-2026-0012" en el campo "nro_certificacion"
    Y emite la notificación "Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código CERT-OPEX-2026-0012." segun "MSG-MAS-SUC-015"
    Y refresca la fila en la grilla reflejando el estado atendido y el código contable

  Escenario: Bloqueo de Certificación por Falta de POs Asociadas
    Dado que una solicitud de certificación no registra ninguna PO vinculada en base de datos
    Cuando el usuario intenta certificarla
    Entonces el sistema bloquea la acción y emite el mensaje "La Hoja de Gestión debe tener al menos 1 PO para Certificarla." segun "MSG-MAS-OPE-004"

  Escenario: Bloqueo de Certificación por Firmas Incompletas en el Acta
    Dado que una solicitud de certificación registra su Acta con firmas pendientes (idEstadoFirma != 5)
    Cuando el usuario intenta interactuar con el control de certificación
    Entonces el sistema mantiene inactivo el botón "icnCertificarSolicitud" o deniega la petición en backend con código HTTP 409 Conflict
    Y muestra el mensaje bloqueante "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas." segun "MSG-MAS-ADM-012"

  Escenario: Bloqueo por Insuficiencia Presupuestal en Línea OPEX
    Dado que el saldo disponible en la línea OPEX asignada es inferior al importe a certificar
    Cuando el usuario intenta confirmar la certificación
    Entonces el sistema aborta la transacción y muestra el mensaje "La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada." segun "MSG-MAS-OPE-009"
```

---

## 4. Especificación Técnica y Arquitectura Cloud

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Endpoint:** `PUT /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/certificar`
* **Seguridad:** Bearer Token JWT con scope `mas_despliegue:orden_compra_opex:certify`
* **Cuerpo de Solicitud (`CertificarOpexRequestDto`):**
  ```json
  {
    "nroCertificacion": "CERT-OPEX-2026-0012",
    "comentario": "Certificación conforme con acta de liquidación suscrita"
  }
  ```
* **Respuesta Exitosa HTTP 200 (`CertificacionOpexResponseDto`):**
  ```json
  {
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "26-4220000002",
    "nroCertificacion": "CERT-OPEX-2026-0012",
    "nuevoEstadoSolicitud": "ATENDIDO",
    "montoCertificado": 14500.00,
    "fechaCertificacion": "2026-11-11T19:45:00Z",
    "usuarioValidador": "ADMIN_OC_USER"
  }
  ```

### 4.2 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Administrador OC / GETEC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant Auth as Validador OAuth2 / ABAC
    participant DB as Aurora PostgreSQL (Master)

    Note over Usuario,DB: Fase 1: Envío de Petición y Validaciones Previas
    Usuario->>APIGW: PUT /api/v1/.../solicitud/{id}/certificar (JWT + JSON)
    APIGW->>MS: Forward request con claims validados
    MS->>Auth: Validar scope mas_despliegue:orden_compra_opex:certify
    Auth-->>MS: Autorización concedida
    MS->>DB: Verificar estado = 1, tipo_solicitud = 3, firmas = 5 y existencia de POs
    alt Firmas Incompletas
        DB-->>MS: id_estado_firma != 5
        MS-->>APIGW: 409 Conflict (MSG-MAS-ADM-012)
        APIGW-->>Usuario: 409 Alerta "Acta no cuenta con el 100% de firmas digitales suscritas."
    else Sin POs vinculadas
        DB-->>MS: Conteo de POs == 0
        MS-->>APIGW: 400 Bad Request (MSG-MAS-OPE-004)
        APIGW-->>Usuario: 400 Alerta "La Hoja de Gestión debe tener al menos 1 PO para Certificarla."
    else Saldo Insuficiente en Línea OPEX
        DB-->>MS: Saldo disponible < monto_solicitud
        MS-->>APIGW: 422 Unprocessable Entity (MSG-MAS-OPE-009)
        APIGW-->>Usuario: 422 Alerta "La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX."
    else Condiciones Conformes
        Note over MS,DB: Fase 2: Transacción Atómica ACID de Certificación
        MS->>DB: BEGIN TRANSACTION (Isolation: READ_COMMITTED)
        MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 2, codigo_certificacion = :nroCert, usuario_validador = :user, fecha_validacion = NOW() WHERE codigo_solicitud = :id
        MS->>DB: INSERT INTO log_auditoria_transaccional (tipo: CERTIFICACION_OC_OPEX) (RN-GLO-001)
        MS->>DB: COMMIT TRANSACTION
        MS-->>APIGW: 200 OK CertificacionOpexResponseDto
        APIGW-->>Usuario: 200 OK Notificación MSG-MAS-SUC-015 y fila actualizada en grilla
    end
```

---

## 5. Matriz de Trazabilidad y Calidad Docs-as-Code

| Elemento Funcional / Criterio | Artefacto Técnico / Implementación | Regla Vinculada | Estado |
|---|---|---|:---:|
| **Validación Obligatoria de Firmas** | Chequeo de `id_estado_firma = 5` en `detalle_obra_firmas` | `RN-MAS-008` | Conforme |
| **Control de Presupuesto Línea OPEX** | Validación de saldo en `config_linea_opex` | `RN-MAS-024` | Conforme |
| **Verificación de Existencia de POs** | Subconsulta `EXISTS (SELECT 1 FROM ptr_transporte_detalle ...)` | `MSG-MAS-OPE-004` | Conforme |
| **Transacción Atómica de Cierre** | `@Transactional` sobre `itemplan_solicitud_orden_compra` | `RN-GLO-002` | Conforme |
| **Auditoría Inmutable** | Inserción en `log_auditoria_transaccional` | `RN-GLO-001` | Conforme |

