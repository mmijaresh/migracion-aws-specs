---
id: HU-MAS-033
title: "Especificación Funcional: Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-033 -- Especificación Funcional: Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Negocio (TDP / GETEC / EECC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 5: Certificación Operativa Individual)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/certificarSolicitudOcOpex`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso transaccional de formalización y cierre contable de solicitudes de **Certificación de Orden de Compra OPEX** en Más Despliegue. Permite a los Administradores de OC y analistas de gestión económica (GETEC) verificar que las actividades de campo cuenten con su Acta de Certificación suscrita al 100% por los cuatro niveles jerárquicos (`RN-MAS-008`), validar la existencia de al menos una orden de trabajo (PO de transporte) vinculada, corroborar la disponibilidad presupuestal en la Línea OPEX configurada (`RN-MAS-024`) y registrar de forma inmutable el Código Oficial de Certificación contable emitido por SAP ERP MM, conmutando la solicitud al estado definitivo **`ATENDIDO`**.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (`ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic sobre el icono de certificación (moneda/billete) en una solicitud de certificación OPEX en estado `PENDIENTE`, abrir una ventana modal interactiva, ingresar el código oficial de certificación contable y confirmar la operación.
* **Para:** Formalizar el cierre contable de los servicios prestados bajo gasto corriente en Más Despliegue (`RN-MAS-008`), asegurando la correcta imputación contra el Centro de Costos (CECO) y Cuenta Contable de la gerencia operativa (`RN-MAS-024`), y habilitando a la empresa colaboradora a emitir su factura comercial con plena conformidad administrativa (`RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Administrador de OC** | `ROLE_ADMIN_OC` | Verificación de requisitos legales y de firmas en el acta, registro del código de certificación y formalización del cierre. |
| **Analista GETEC** | `ROLE_GETEC` | Control presupuestal en la Línea OPEX, conciliación contable de partidas y registro del número de certificación oficial. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y contar con el permiso funcional de certificación de órdenes de compra OPEX.
2. La solicitud seleccionada debe corresponder a un trámite de tipo `CERTIFICACIÓN OC` y encontrarse en estado `PENDIENTE`.
3. La obra vinculada debe contar con al menos una orden de trabajo (PO de transporte) asociada.
4. El Acta de Certificación debe registrar el 100% de firmas digitales suscritas por los cuatro niveles jerárquicos (`RN-MAS-008`).
5. La Línea OPEX asignada debe contar con saldo presupuestal disponible suficiente para cubrir el importe total a certificar (`RN-MAS-024`).

### 3.2 Disparadores
* El usuario hace clic sobre el icono de certificación `icnCertificarSolicitud` en la fila de una solicitud de certificación en estado `PENDIENTE` dentro de la grilla de la bandeja OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación de Premisas OPEX"]
        start_node(["🟢 Inicio: Clic en icnCertificarSolicitud"]) --> check_status{"¿Solicitud tipo CERTIFICACIÓN y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Notificar: 'Estado de Hoja No Válido'"]
        check_status -- "Sí" --> check_pos{"¿Cuenta con al menos 1 PO asociada?"}
        check_pos -- "No" --> err_pos["⚠️ Notificar: 'Requiere al menos 1 PO'"]
        check_pos -- "Sí" --> check_firmas{"¿Acta con 100% de firmas digitales suscritas?"}
        check_firmas -- "No" --> err_firmas["⚠️ Notificar: 'Firmas Digitales Incompletas'"]
        check_firmas -- "Sí" --> check_saldo{"¿Saldo disponible en Línea OPEX?"}
        check_saldo -- "No" --> err_saldo["⚠️ Notificar: 'Sin saldo en línea OPEX'"]
        check_saldo -- "Sí" --> open_modal["🪟 Abrir Componente mdlCertificarSolicitudOpex"]
    end

    subgraph S2 ["2. Captura y Validación de Código de Certificación"]
        open_modal --> show_contable["📋 Mostrar Combinatoria: Línea OPEX, CECO, Cuenta y AF"]
        show_contable --> input_codigo["📝 Ingresar Código Oficial en txtCodigoCertificacion"]
        input_codigo --> click_confirm["👆 Clic en btnConfirmarCertificacion"]
        click_confirm --> validate_input{"¿Código no vacío y formato válido?"}
        validate_input -- "No" --> err_input["⚠️ Notificar formato de código no válido"]
        err_input --> input_codigo
        validate_input -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cierre"]
        start_tx --> update_sol["📝 Actualizar Solicitud a ATENDIDO con código contable y usuario"]
        update_sol --> commit_tx["✅ Confirmar Transacción"]
        commit_tx --> show_toast["🔔 Notificar: Certificación Exitosa MSG-MAS-SUC-015"]
        show_toast --> refresh_row["🔄 Actualizar Fila en Grilla a ATENDIDO"]
        refresh_row --> end_node(["🔴 Fin: Solicitud OPEX Certificada"])
    end
```

---

## 5. Descripción Detallada del Flujo Funcional

### 5.1 Flujo Principal: Certificación Conforme de Solicitud OPEX (Happy Path)
1. **Identificación de la Solicitud:** En la bandeja principal de OC OPEX, el operador ubica una solicitud con badge `CERTIFICACIÓN OC` en estado `PENDIENTE`.
2. **Evaluación de Premisas:** Al hacer clic sobre el icono `icnCertificarSolicitud`, el sistema valida automáticamente:
   - Que la solicitud cuente con al menos una PO de transporte vinculada.
   - Que el Acta de Certificación cuente con las firmas de los cuatro niveles (Supervisor EECC, Jefe EECC, Gestor TDP y Jefatura TDP) suscritas (`RN-MAS-008`).
   - Que la Línea OPEX posea cupo presupuestal disponible suficiente (`RN-MAS-024`).
3. **Despliegue del Diálogo Modal:** Cumplidas las premisas, se abre el modal `mdlCertificarSolicitudOpex` presentando el resumen de la operación:
   - Identificación de la solicitud y del Itemplan.
   - Monto total a certificar en Nuevos Soles (`lblMontoCertificar`).
   - Imputación contable cuatridimensional: Línea OPEX, CECO, Cuenta Contable y Área Funcional (`RN-MAS-024`).
4. **Registro del Código de Certificación:** El operador ingresa en `txtCodigoCertificacion` el identificador oficial de liquidación contable generado en SAP ERP MM (ej. `CERT-OPEX-2026-0012`).
5. **Confirmación Transaccional:** El operador pulsa `Confirmar Certificación` (`btnConfirmarCertificacion`). Se activa el spinner de progreso `spnProcesandoCertificacion`.
6. **Resolución en Base de Datos:**
   - La solicitud conmuta su estado a **`ATENDIDO`**, persistiendo el número oficial de certificación contable, el usuario resolutor y la fecha/hora de la transacción (`RN-GLO-001`).
7. **Notificación y Actualización de Vista:** Se emite la alerta Toast `MSG-MAS-SUC-015` (*"Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código {nroCertificacion}."*), se cierra el diálogo modal y la fila en la grilla se actualiza reflejando el nuevo estado y el código contable.

### 5.2 Flujos Alternativos y Excepcionales
* **FA-1: Firmas Digitales Incompletas en el Acta:** Si el Acta no registra sus cuatro firmas suscritas, el botón de certificación se mantiene inactivo con tooltip explicativo o, en su defecto, el backend rechaza la acción desplegando la alerta `MSG-MAS-ADM-012` (*"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."*).
* **FA-2: Solicitud sin POs Asociadas:** Si la solicitud no tiene órdenes de trabajo de mano de obra vinculadas, se bloquea la apertura con el mensaje `MSG-MAS-OPE-004` (*"La Hoja de Gestión debe tener al menos 1 PO para Certificarla."*).
* **FA-3: Insuficiencia Presupuestal en la Línea OPEX:** Si el saldo de la Línea OPEX es menor al importe a certificar, el sistema suspende la operación emitiendo el mensaje `MSG-MAS-OPE-009` (*"La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada."*), recomendando derivar la obra a la Bandeja de Quiebres OPEX.

---

## 6. Catálogo de Componentes de Interfaz y Comportamiento UI

### 6.1 Disparador en la Grilla Principal
* **`icnCertificarSolicitud`:** Botón con icono de dinero / certificación (`btn-primary`). Solo se muestra habilitado en solicitudes de certificación pendientes con actas debidamente suscritas.

### 6.2 Componentes del Diálogo Modal (`mdlCertificarSolicitudOpex`)
* **`mdlCertificarSolicitudOpex`:** Diálogo modal interactivo con encabezado *"Certificación de Orden de Compra OPEX"*.
* **`lblCodigoSolicitudCert`:** Identificador correlativo `YYYY-MM-XXXXX`.
* **`lblItemplanCert`:** Código de obra `26-XXXXXXXXXX`.
* **`lblMontoCertificar`:** Importe acumulado de mano de obra a certificar en Nuevos Soles (`S/ 0,000.00`).
* **`lblCombinatoriaContableCert`:** Panel que detalla la Línea OPEX, el Centro de Costos (CECO), la Cuenta Contable y el Área Funcional.
* **`txtCodigoCertificacion`:** Cuadro de texto obligatorio para el número oficial de certificación contable (longitud: 5 a 20 caracteres alfanuméricos).
* **`btnConfirmarCertificacion`:** Botón de acción principal (`btn btn-success`) que ejecuta la transacción.
* **`btnCancelarCertificacion`:** Botón secundario (`btn btn-outline-secondary`) para desestimar el modal.
* **`spnProcesandoCertificacion`:** Spinner de progreso visual durante el guardado.
* **`tstNotificacionCertificacion`:** Notificación Toast para feedback de éxito o alertas.

---

## 7. Reglas de Negocio Aplicables (Glosario SSOT)

* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Toda solicitud de certificación OPEX exige que el 100% de los firmantes jerárquicos hayan suscrito el Acta de Certificación.
* **`RN-MAS-024` (Consistencia Contable OPEX):** Verifica la disponibilidad de cupo en la Línea OPEX y la validez de la imputación a CECO, Cuenta y Área Funcional antes de comprometer el gasto corriente.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Toda certificación guarda de manera inalterable el usuario validador, fecha, hora, dirección IP y el código contable de certificación.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El registro queda conmutado a `ATENDIDO` (`2`) impidiendo certificaciones concurrentes duplicadas.

---

## 8. Matriz de Mensajes y Notificaciones

| Código Oficial | Nivel / Tipo | Canal / Componente | Mensaje Literal de Negocio | Causa Disparadora |
|---|---|---|---|---|
| `MSG-MAS-OPE-003` | Error | Notificación Toast | *"Estado de Hoja No Válido para la operación solicitada."* | Intento de certificar una solicitud que no se encuentra en estado PENDIENTE. |
| `MSG-MAS-OPE-004` | Error Bloqueante | Notificación Toast | *"La Hoja de Gestión debe tener al menos 1 PO para Certificarla."* | Solicitud de certificación sin ninguna orden de trabajo vinculada. |
| `MSG-MAS-OPE-009` | Error Bloqueante | Notificación Toast | *"La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada."* | Saldo de la Línea OPEX inferior al importe a certificar. |
| `MSG-MAS-ADM-012` | Error Bloqueante | Notificación Toast | *"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."* | Acta con firmas incompletas o pendientes. |
| `MSG-MAS-SUC-015` | Éxito | Notificación Toast | *"Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código {nroCertificacion}."* | Certificación formalizada con éxito. |

---

## 9. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Certificación Conforme de Solicitud OPEX (Happy Path)
* **Dado que** el Administrador de OC visualiza una solicitud de certificación OPEX en estado `PENDIENTE`,
* **Y** la solicitud cuenta con al menos 1 PO de transporte asociada,
* **Y** el Acta de Certificación registra sus 4 firmas digitales suscritas (`RN-MAS-008`),
* **Y** existe saldo disponible en la línea OPEX configurada (`RN-MAS-024`),
* **Cuando** hace clic en `icnCertificarSolicitud`, ingresa `"CERT-OPEX-2026-0012"` en `txtCodigoCertificacion` y pulsa `btnConfirmarCertificacion`,
* **Entonces** el sistema actualiza la solicitud al estado `ATENDIDO`,
* **Y** graba `"CERT-OPEX-2026-0012"` en el registro contable de la solicitud,
* **Y** emite la notificación `"Se certificó la solicitud de Orden de Compra OPEX exitosamente con el código CERT-OPEX-2026-0012."` (`MSG-MAS-SUC-015`),
* **Y** refresca la fila en la grilla reflejando el estado atendido y el código contable.

### Escenario 2: Bloqueo de Certificación por Falta de POs Asociadas
* **Dado que** una solicitud de certificación no registra ninguna PO vinculada,
* **Cuando** el usuario intenta certificarla,
* **Entonces** el sistema bloquea la acción y emite el mensaje `"La Hoja de Gestión debe tener al menos 1 PO para Certificarla."` (`MSG-MAS-OPE-004`).

### Escenario 3: Bloqueo de Certificación por Firmas Incompletas en el Acta
* **Dado que** una solicitud de certificación registra su Acta con firmas pendientes,
* **Cuando** el usuario intenta interactuar con el control de certificación,
* **Entonces** el sistema mantiene inactivo el botón `icnCertificarSolicitud` o deniega la petición en backend,
* **Y** muestra el mensaje bloqueante `"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."` (`MSG-MAS-ADM-012`).

### Escenario 4: Bloqueo por Insuficiencia Presupuestal en Línea OPEX
* **Dado que** el saldo disponible en la línea OPEX asignada es inferior al importe a certificar,
* **Cuando** el usuario intenta confirmar la certificación,
* **Entonces** el sistema aborta la transacción y muestra el mensaje `"La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada."` (`MSG-MAS-OPE-009`).

---

## 10. Dependencias e Impacto Cross-Domain

* **Pre-requisitos Funcionales:**
  * `HU-MAS-029`: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX.
* **Historias Sucesoras Habilitadas:**
  * `HU-MAS-031`: Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales.

