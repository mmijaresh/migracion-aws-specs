---
id: HU-MAS-024
title: "Especificación Funcional: Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-024 -- Especificación Funcional: Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable

> **Audiencia:** Product Owners, Analistas de Negocio, Especialistas de Gestión Económica, Diseñadores UX/UI y QA Funcionales.  
> **Sistema Origen:** HubLean (+Despliegue) / Módulo Administrativo / Bandeja Orden de Compra CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)  
> **Historia Precursora:** [HU-MAS-021 (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)  
> **Historia Sucesora:** [HU-MAS-027 (Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-027/HU-MAS-027-input.md)

---

## 1. Resumen Ejecutivo de la Historia de Usuario

* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (GETEC)
* **Quiero:** Seleccionar la acción de certificación (icono billete/moneda) en la bandeja sobre una solicitud de Certificación de OC en estado PENDIENTE que cuente con el 100% de firmas digitales suscritas en su Acta de Certificación (`RN-MAS-008`), abrir el modal interactivo de certificación, registrar el Código Oficial de Certificación contable de SAP, validar la disponibilidad en la bolsa presupuestal PEP 2 (`RN-MAS-023`) y confirmar la transacción
* **Para:** Concluir formalmente el ciclo contable y financiero de la orden de compra de capital en Más Despliegue, transitar la solicitud al estado ATENDIDO y habilitar a la empresa colaboradora (EECC) para la emisión de la factura comercial y la creación de la Hoja de Entrada de Servicios (HES) en SAP ERP con total respaldo contractual.

---

## 2. Objetivos y Alcance Funcional

### 2.1 Objetivos de Negocio
* **Cierre Contable Certificado:** Garantizar que ninguna orden de compra sea certificada sin contar con la totalidad de firmas digitales suscritas por los responsables jerárquicos de la obra (`RN-MAS-008`).
* **Control Presupuestal Blindado:** Verificar que el monto a certificar cuente con saldo disponible suficiente en la bolsa PEP 2 de la obra, evitando sobregiros o desviaciones financieras (`RN-MAS-023`).
* **Habilitación Comercial de Terceros:** Proporcionar a los contratistas y proveedores el código oficial de certificación contable indispensable para la radicación de facturas y pago de servicios.
* **Trazabilidad Inalterable:** Registrar la identidad del analista, la fecha, hora exacta y código contable asignado en la bitácora transaccional.

### 2.2 Alcance
* **Dentro del Alcance:**
  * Activación condicional del icono de certificación (`icnCertificarSolicitud`) únicamente en filas con tipo de solicitud Certificación en estado PENDIENTE y con firmas de acta completas (`idEstadoFirma = 5`).
  * Despliegue de modal centrado (`mdlCertificarSolicitud`) con metadatos de obra (código de solicitud, Itemplan, monto a certificar y elemento PEP 2).
  * Captura y validación sintáctica del Código Oficial de Certificación SAP (`txtCodigoCertificacion`).
  * Verificación en servidor de la suficiencia de saldo en la bolsa presupuestal PEP 2.
  * Transición de la solicitud al estado ATENDIDO con registro de número de certificación contable, fecha y usuario validador.
  * Notificación flotante de confirmación exitosa (`tstNotificacionCertificacion`) y actualización visual reactiva de la fila en la grilla.
* **Fuera del Alcance:**
  * Generación y descarga del documento PDF del Acta firmada (gestionada en [HU-MAS-027](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-027/HU-MAS-027-input.md)).
  * Certificación masiva por archivo Excel (atendida en [HU-MAS-014](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-014/HU-MAS-014.md)).
  * Tratamiento de solicitudes que caen en quiebre presupuestal (atendido en [HU-MAS-026](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-026/HU-MAS-026-input.md)).

---

## 3. Perfil de Usuario y Permisos Funcionales

| Rol Funcional | Responsabilidad en el Módulo | Nivel de Acceso y Visibilidad |
|---|---|---|
| **Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)** | Valida el cumplimiento formal de las obras y registra el código de certificación contable en la bandeja CAPEX. | Certificación individual completa, ingreso de código contable y confirmación transaccional. |
| **Analista de Gestión Económica (`ROLE_GETEC`)** | Controla la ejecución del presupuesto CAPEX, audita las actas firmadas y autoriza la liquidación económica. | Certificación individual completa, auditoría de saldo PEP 2 y liquidación formal. |
| **Gestor de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`)** | Supervisa el avance operativo y la firma de actas por parte de las contratistas. | Solo lectura en la bandeja; el botón de certificación permanece inactivo. |

---

## 4. Flujo de Trabajo Operativo (Workflow Funcional)

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación de Premisas Funcionales"]
        start_node(["🟢 Inicio: Clic en icnCertificarSolicitud"]) --> check_status{"¿Solicitud es Certificación y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Solicitud no apta para certificación"]
        check_status -- "Sí" --> check_firmas{"¿Acta con 100% de firmas digitales (idEstadoFirma = 5)?"}
        check_firmas -- "No" --> err_firmas["⚠️ MSG-MAS-ADM-012: Acta pendiente de firmas"]
        check_firmas -- "Sí" --> open_modal["🪟 Desplegar Modal mdlCertificarSolicitud"]
    end

    subgraph S2 ["2. Captura y Validación de Código Contable"]
        open_modal --> show_info["📋 Mostrar código solicitud, Itemplan, monto y PEP 2"]
        show_info --> input_code["📝 Operador digita Código de Certificación en txtCodigoCertificacion"]
        input_code --> click_confirm["👆 Clic en btnConfirmarCertificacion"]
        click_confirm --> validate_input{"¿Código válido y no vacío?"}
        validate_input -- "No" --> err_input["⚠️ Ingrese un código de certificación válido"]
        err_input --> input_code
        validate_input -- "Sí" --> check_pep2{"¿Disponibilidad de saldo en Bolsa PEP 2?"}
        check_pep2 -- "No" --> err_pep2["⚠️ MSG-MAS-ADM-010: Sin saldo presupuestal suficiente"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cierre"]
        check_pep2 -- "Sí" --> start_tx["💾 Iniciar Transacción de Certificación"]
        start_tx --> update_sol["📝 Actualizar solicitud a ATENDIDO con nro_certificacion"]
        update_sol --> update_bolsa["📝 Descontar saldo comprometido en Bolsa PEP 2"]
        update_bolsa --> commit_tx["✅ Confirmar Operación y Enviar Evento Kafka"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionCertificacion: MSG-MAS-SUC-009"]
        show_toast --> refresh_row["🔄 Actualizar fila en grilla a ATENDIDO"]
        refresh_row --> end_node(["🔴 Fin: Solicitud Certificada"])
    end
```

---

## 5. Matriz de Componentes y Controles UI (Java/.NET Estándar)

| Identificador de Control | Tipo de Control | Obligatorio | Función Operativa | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| **`icnCertificarSolicitud`** | Botón Icono (Billete / Moneda) | Sí | Abre el diálogo modal de certificación para la solicitud seleccionada. | Solo visible y habilitado si la solicitud es de tipo Certificación (`tipo_solicitud == 3`), está en estado `PENDIENTE` y el acta tiene firmas completas (`idEstadoFirma == 5`). |
| **`mdlCertificarSolicitud`** | Diálogo Modal (MatDialog) | Sí | Contenedor centrado para la asignación formal del código contable. | Modal centrado con fondo atenuado, atrapa el foco de teclado y admite tecla Escape. |
| **`lblCodigoSolicitudCert`** | Etiqueta Informativa | No | Presenta el código único de la solicitud de certificación en proceso. | Formato texto destacado en negrita (`2026-03-00089`). |
| **`lblItemplanCert`** | Etiqueta Informativa | No | Muestra el identificador de la obra vinculada (Itemplan). | Enlace tipográfico a la ficha técnica de la obra. |
| **`lblMontoCertificar`** | Etiqueta Informativa | No | Despliega el monto total que será formalmente certificado. | Formato moneda estricto (`S/ #,##0.00`) resaltado en color azul/morado. |
| **`lblWbsPep2Cert`** | Etiqueta Informativa | No | Presenta el código de imputación presupuestal PEP 2 de la obra. | Formato estándar de elemento PEP (ej. `P-2026-LIMA-001.2`). |
| **`txtCodigoCertificacion`** | Campo de Entrada Alfanumérico | Sí | Captura el número oficial de certificación emitido por SAP ERP. | Campo de texto con validación reactiva; no permite espacios ni caracteres especiales. |
| **`btnConfirmarCertificacion`** | Botón Primario de Acción | Sí | Despacha la orden de certificación transaccional al backend. | Inhabilitado reactivamente si `txtCodigoCertificacion` está vacío o en estado de carga. |
| **`btnCancelarCertificacion`** | Botón de Cancelación | No | Cierra el diálogo modal sin guardar información. | Restablece el formulario y cierra el diálogo limpiamente. |
| **`spnProcesandoCertificacion`** | Indicador de Progreso / Spinner | No | Informa al usuario que la transacción se está procesando. | Bloquea los controles del modal mientras el backend responde. |
| **`tstNotificacionCertificacion`** | Notificación Flotante (Toast) | Sí | Despliega el resultado de éxito tras confirmar la certificación. | Muestra el mensaje de éxito durante 4 segundos con el código asignado. |

---

## 6. Reglas de Negocio Oficiales Aplicadas (SSOT)

### `RN-MAS-008` [Sincronización de Edición y Firmas para Habilitar Certificación]
* Toda solicitud de certificación de orden de compra exige que el Acta de Certificación cuente con el 100% de firmas digitales formalmente suscritas por los roles jerárquicos configurados (`idEstadoFirma = 5`).
* Si el acta se encuentra en estado pendiente de firmas, con rechazo o en proceso de suscripción, el sistema impide la certificación y emite el mensaje bloqueante `MSG-MAS-ADM-012`.

### `RN-MAS-023` [Control de Techo Presupuestal PEP 2]
* Antes de consumar la certificación, el sistema valida que el monto liquidado a certificar no rebase el saldo disponible en la bolsa presupuestal PEP 2 asociada a la obra.
* Si el saldo es insuficiente para cubrir la transacción, el sistema aborta la operación, emite la alerta `MSG-MAS-ADM-010` y orienta al operador a derivar la solicitud a la Bandeja de Quiebres CAPEX ([HU-MAS-026](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-026/HU-MAS-026-input.md)).

### `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]
* Cada transacción de certificación genera un registro inmutable en la bitácora que contiene el código de solicitud, Itemplan, número oficial de certificación contable, usuario validador y marca de tiempo exacta.

### `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]
* El sistema garantiza mediante control de aislamiento que ninguna solicitud sea certificada dos veces en paralelo ni modificada mientras se encuentra en proceso de commit.

---

## 7. Matriz de Mensajes al Usuario y Notificaciones

| Código Oficial | Nivel de Severidad | Evento Disparador | Componente Visual | Texto Literal del Mensaje |
|---|:---:|---|---|---|
| **`MSG-MAS-ADM-010`** | Error Bloqueante | Saldo disponible en bolsa PEP 2 insuficiente para cubrir el monto a certificar. | `tstNotificacionCertificacion` (Toast Rojo) | "La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción." |
| **`MSG-MAS-ADM-012`** | Error Bloqueante | Intento de certificar con el Acta sin el 100% de firmas digitales completadas. | `tstNotificacionCertificacion` (Toast Ámbar) | "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas." |
| **`MSG-MAS-ADM-008`** | Error Técnico | Fallo en la verificación o envío de código de desmontaje en subproyectos específicos. | `tstNotificacionCertificacion` (Toast Rojo) | "Error al enviar el código de desmontaje, verificar." |
| **`MSG-MAS-SUC-009`** | Éxito Operativo | Certificación individual exitosa de la orden de compra. | `tstNotificacionCertificacion` (Toast Verde) | "Se certificó la solicitud de Orden de Compra exitosamente con el código {nroCertificacion}." |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-MAS-024 @smoke @happy_path
Scenario: Certificación conforme de solicitud de OC CAPEX con firmas y presupuesto válidos
  Given que el Administrador de OC con permisos de certificación visualiza la bandeja de OC CAPEX
  And la solicitud de certificación "2026-03-00089" se encuentra en estado "PENDIENTE"
  And el Acta de Certificación registra el 100% de firmas digitales completadas (idEstadoFirma = 5)
  And la bolsa PEP 2 registra saldo disponible suficiente para cubrir el importe de "S/ 14,250.80"
  When el analista pulsa el icono "icnCertificarSolicitud"
  And en el modal "mdlCertificarSolicitud" ingresa "CERT-2026-8899" en "txtCodigoCertificacion"
  And hace clic en "btnConfirmarCertificacion"
  Then el sistema procesa la transacción exitosamente
  And actualiza el estado de la solicitud a "ATENDIDO"
  And estampa el número de certificación contable "CERT-2026-8899"
  And emite la notificación "Se certificó la solicitud de Orden de Compra exitosamente con el código CERT-2026-8899." (MSG-MAS-SUC-009)
  And actualiza la fila en la bandeja reflejando el nuevo estado y el código contable asignado

@HU-MAS-024 @negative @incomplete_signatures
Scenario: Bloqueo de certificación cuando el acta tiene firmas digitales incompletas
  Given una solicitud de certificación en estado "PENDIENTE" cuyo Acta no cuenta con todas las firmas suscritas
  When el operador pasa el cursor o intenta pulsar "icnCertificarSolicitud"
  Then el botón se presenta deshabilitado con mensaje de advertencia
  And si se envía la solicitud al servidor, responde con código de conflicto y mensaje "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas." (MSG-MAS-ADM-012)
  And la solicitud permanece en estado "PENDIENTE"

@HU-MAS-024 @negative @insufficient_budget
Scenario: Bloqueo preventivo por saldo presupuestal insuficiente en bolsa PEP 2
  Given una solicitud de certificación con firmas digitales completas
  And la bolsa presupuestal PEP 2 no cuenta con saldo disponible suficiente para cubrir el monto a certificar
  When el usuario pulsa "btnConfirmarCertificacion"
  Then el sistema detiene la transacción
  And emite el mensaje de error "La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción." (MSG-MAS-ADM-010)
  And no se descuentan fondos ni se muta el estado de la solicitud

@HU-MAS-024 @negative @empty_code
Scenario: Validación de código contable de certificación en blanco
  Given el modal "mdlCertificarSolicitud" desplegado
  When el usuario intenta confirmar con el campo "txtCodigoCertificacion" vacío
  Then el sistema mantiene inhabilitado el botón "btnConfirmarCertificacion"
  And muestra advertencia visual indicando la obligatoriedad del código contable

@HU-MAS-024 @alternative @cancel_modal
Scenario: Cancelación del modal de certificación sin mutación de datos
  Given el modal "mdlCertificarSolicitud" abierto
  When el analista pulsa "btnCancelarCertificacion" o la tecla Escape
  Then el modal se cierra fluidamente
  And la bandeja conserva su estado original sin aplicar cambios
```

---

## 9. Requisitos Funcionales Transversales y Trazabilidad

* **Condicionalidad Estricta de Acciones:** El botón de certificación no debe mostrarse activo bajo ninguna circunstancia si el acta no posee el 100% de firmas digitales (`RN-MAS-008`).
* **Consistencia Presupuestal:** Toda liquidación debe estar respaldada por el elemento PEP 2 de la obra (`RN-MAS-023`).
* **Trazabilidad Funcional:** La certificación exitosa habilita la consulta y descarga del acta firmada en [HU-MAS-027](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-027/HU-MAS-027-input.md).

---

## 10. Glosario de Términos Funcionales

* **Solicitud de Certificación de OC:** Requerimiento administrativo mediante el cual se liquida contablemente una orden de compra tras culminarse los trabajos de obra y suscribirse las actas de conformidad.
* **Acta de Certificación:** Documento legal y técnico que acredita la correcta ejecución de los trabajos por parte de la contratista, suscrito digitalmente por los responsables técnicos y supervisores de obra.
* **Código de Certificación Contable:** Identificador oficial generado en SAP ERP que respalda el devengado financiero y habilita a la contratista para emitir su factura comercial.
* **Bolsa PEP 2:** Asignación presupuestal de capital por subproyecto y zona geográfica contra la cual se imputan los costos de mano de obra en Más Despliegue.
* **Hoja de Entrada de Servicios (HES):** Registro contable en SAP ERP MM que certifica la recepción conforme del servicio contratado.

