---
id: HU-MAS-038
title: "Especificación Funcional: Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-038 -- Especificación Funcional: Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Finanzas (TDP / GETEC / EECC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\rightarrow$ `/liberarSolicitudRobotRPA`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso resolutivo de dictamen y liberación presupuestal para solicitudes de **Orden de Compra CAPEX** retenidas en la Bandeja de Quiebres en Más Despliegue. Permite a los Analistas de GETEC y Supervisores Financieros evaluar la situación presupuestaria en SAP ERP y ejecutar formalmente una de dos estrategias: **(a) Liberación manteniendo la estructura PEP actual** (cuando Finanzas confirma que se inyectó saldo en el proyecto original), o **(b) Reasignación de una nueva PEP 1** amparada por fondos disponibles, la cual autoderiva de inmediato su sub-elemento PEP 2 base correlativo (`RN-MAS-010`). La confirmación levanta el estado de quiebre de la obra, rehabilita el expediente para su tramitación regular y promueve automáticamente cualquier solicitud de certificación que se encontrara en espera por adendas concurrentes (`RN-MAS-008`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista de GETEC o Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Hacer clic sobre la acción de liberar en una solicitud en quiebre, abrir una ventana modal interactiva, elegir entre mantener la PEP actual o ingresar una nueva PEP 1 con presupuesto en SAP, y confirmar el dictamen.
* **Para:** Restablecer la continuidad operativa de la orden de compra, asegurar la correcta imputación financiera del gasto de capital (`RN-MAS-010`, `RN-MAS-022`) y destrabar automáticamente las solicitudes de certificación acopladas para evitar demoras en los pagos a empresas colaboradoras (`RN-MAS-008`, `RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista GETEC** | `ROLE_ANALISTA_GETEC` | Evaluación técnica de saldos en SAP ERP, apertura del modal de liberación, captura de nueva PEP 1 y ejecución del dictamen. |
| **Supervisor Financiero** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Autorización de traspasos entre bolsas presupuestales y confirmación de liberaciones de alta cuantía. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y autenticada con permisos de liberación en la Bandeja de Quiebres CAPEX.
2. La solicitud seleccionada debe encontrarse en estado de quiebre presupuestal activo en proyectos financiados con fondos de inversión (CAPEX).
3. Si la solicitud registraba un quiebre por falta de evidencias técnicas (motivos 103 o 114), los archivos de sustento deben encontrarse previamente regularizados.

### 3.2 Disparadores
* El usuario hace clic sobre el icono de acción de liberar `icnAccionLiberar` en la fila de una solicitud en quiebre dentro de la bandeja principal.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inspección de Solicitud"]
        start_node(["🟢 Inicio: Clic en icnAccionLiberar"]) --> open_modal["🪟 Abrir Diálogo Modal mdlLiberarSolicitud"]
        open_modal --> show_summary["📋 Presentar Resumen: Obra, Solicitud y Costo Requerido"]
    end

    subgraph S2 ["2. Selección de Modalidad y Captura"]
        show_summary --> user_choice{"Selección de Modalidad"}
        user_choice -- "LIBERAR (Mantener PEP)" --> opt_keep["🔘 Opción: Mantener PEP Actual"]
        user_choice -- "CAMBIAR PEP" --> opt_change["🔘 Opción: Reasignar PEP 1"]
        opt_change --> input_pep["📝 Ingresar Nueva PEP 1 con formato P-0000-00-0000-00000"]
        opt_keep --> click_confirm["👆 Clic en btnAceptarLiberar"]
        input_pep --> click_confirm
    end

    subgraph S3 ["3. Validación y Persistencia del Dictamen"]
        click_confirm --> validate_form{"¿Formulario Válido?"}
        validate_form -- "No (PEP Vacía o Inválida)" --> show_err["⚠️ Alerta: 'Debe ingresar una pep1 para guardar'"]
        show_err --> user_choice
        validate_form -- "Sí" --> process_liberacion["💾 Levantar Marca de Quiebre y Aplicar Nueva PEP"]
        process_liberacion --> check_sync{"¿Existe Certificación Acoplada (RN-MAS-008)?"}
        check_sync -- "Sí" --> promote_cert["📝 Promover Solicitud de Certificación a PENDIENTE"]
        check_sync -- "No" --> audit_trail["🔒 Registrar Traza Inmutable de Auditoría"]
        promote_cert --> audit_trail
        audit_trail --> show_toast["🔔 Mostrar Notificación: Liberación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Grilla y Remover Solicitud de Quiebres"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud Reintegrada a Circuito Regular"])
    end
```

---

## 5. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Disparo y Apertura del Diálogo Modal
* **Acción:** El usuario localiza la obra en la bandeja de quiebres CAPEX y pulsa `icnAccionLiberar`.
* **Comportamiento UI:** Se abre el diálogo modal `mdlLiberarSolicitud` exhibiendo el encabezado descriptivo y los datos de la obra (`lblDetalleItemplanSolicitud`).
* **Estado Inicial:** Ninguna opción de modalidad se encuentra premarcada, obligando a una acción consciente del operador (`Poka-Yoke`).

### Paso 2: Elección de Estrategia de Liberación
* **Modalidad "CAMBIAR PEP" (`rdoOpcionCambiarPep`):**
  * Al seleccionarse, se despliega de forma animada el contenedor `pnlNuevaPep1`.
  * El usuario ingresa la nueva clave presupuestal en `txtNuevaPep1`. El campo aplica automáticamente una máscara de entrada estricta (`P-0000-00-0000-00000`).
  * **Regla:** Es mandatorio ingresar una PEP 1 válida; de omitirse, se bloquea la confirmación con el mensaje: *"Debe ingresar una pep1 para guardar."* (`MSG-MAS-QBR-004`).
* **Modalidad "LIBERAR" (`rdoOpcionSoloLiberar`):**
  * Al seleccionarse, el panel `pnlNuevaPep1` se contrae y se limpia cualquier valor previo, indicando que la liberación se ejecutará conservando la estructura PEP original.

### Paso 3: Confirmación, Sincronización y Cierre
* **Acción:** El usuario presiona `btnAceptarLiberar`. Se presenta el mensaje de confirmación previo: *"¿Está seguro de proceder con la liberación de la solicitud {codigoSolicitud} bajo la modalidad seleccionada?"* (`MSG-MAS-CNF-038`).
* **Procesamiento de Reglas:**
  1. Si se eligió cambio de PEP, el sistema actualiza la PEP 1 y autoderiva la PEP 2 base agregando el sufijo `-001` (`RN-MAS-010`).
  2. Se limpia la condición de quiebre en la obra (`RN-MAS-024`).
  3. **Regla de Sincronización (`RN-MAS-008`):** Si la obra registraba una solicitud de edición vinculada a una solicitud de certificación detenida, la certificación es promovida automáticamente al estado `PENDIENTE` para continuar su trámite.
  4. Se cierra el modal, se muestra la notificación: *"La solicitud {codigoSolicitud} de la obra {itemplan} ha sido liberada exitosamente."* (`MSG-MAS-SUC-038`) y la fila se remueve de la grilla de quiebres.

---

## 6. Catálogo de Componentes de Interfaz

| Identificador Componente | Tipo de Control | Ubicación / Contexto | Descripción Funcional y Comportamiento |
|---|---|---|---|
| `mdlLiberarSolicitud` | Diálogo Modal Emergente | Capa modal (overlay) | Contenedor principal del formulario de dictamen de liberación. |
| `lblTituloModalLiberar` | Etiqueta de título | Cabecera del diálogo | Despliega: *"Liberar Solicitud de Quiebre Presupuestal"*. |
| `lblDetalleItemplanSolicitud` | Etiqueta informativa | Cuerpo del diálogo | Despliega el código de Itemplan y código de solicitud en solo lectura. |
| `rdoModalidadLiberar` | Grupo de botones de opción | Cuerpo del diálogo | Permite elegir entre `"CAMBIAR PEP"` y `"LIBERAR"`. |
| `rdoOpcionCambiarPep` | Botón de opción individual | `rdoModalidadLiberar` | Opción para reasignar PEP 1. Despliega el campo `txtNuevaPep1`. |
| `rdoOpcionSoloLiberar` | Botón de opción individual | `rdoModalidadLiberar` | Opción para liberar manteniendo la PEP actual. Oculta el campo PEP. |
| `pnlNuevaPep1` | Panel condicional | Cuerpo del diálogo | Visible únicamente si `rdoOpcionCambiarPep` está marcado. |
| `txtNuevaPep1` | Entrada de texto con máscara | `pnlNuevaPep1` | Captura la nueva PEP 1 bajo máscara `P-0000-00-0000-00000`. |
| `btnAceptarLiberar` | Botón primario de acción | Pie del diálogo | Ejecuta el dictamen de liberación. Muestra spinner durante el envío. |
| `btnCancelarLiberar` | Botón secundario de descarte | Pie del diálogo | Cierra el diálogo modal sin persistir modificaciones. |
| `spnProcesandoLiberacion` | Indicador de progreso | Botón de confirmación | Visible mientras el servidor procesa la mutación transaccional. |

---

## 7. Matriz de Mensajes y Notificaciones al Usuario

| Código de Mensaje | Evento Disparador | Tipo de Mensaje | Texto Literal Desplegado en Interfaz |
|---|---|---|---|
| `MSG-MAS-SUC-038` | Dictamen de liberación confirmado exitosamente | Éxito (Verde) | *"La solicitud {codigoSolicitud} de la obra {itemplan} ha sido liberada exitosamente."* |
| `MSG-MAS-QBR-003` | Intento de guardar sin haber marcado ninguna modalidad | Validación (Ámbar) | *"Debe seleccionar una acción para guardar."* |
| `MSG-MAS-QBR-004` | Intento de confirmar cambio de PEP con el campo vacío o incompleto | Validación (Ámbar) | *"Debe ingresar una pep1 para guardar."* |
| `MSG-MAS-QBR-008` | Identificador de solicitud u obra no encontrado | Error (Rojo) | *"No se encontró el código de solicitud o Itemplan."* |
| `MSG-MAS-CNF-038` | Pre-confirmación antes de la persistencia | Confirmación (Azul) | *"¿Está seguro de proceder con la liberación de la solicitud {codigoSolicitud} bajo la modalidad seleccionada?"* |

---

## 8. Reglas de Negocio Funcionales Vinculadas

* **`RN-MAS-008` (Sincronización entre Edición de OC y Certificación):** Promueve de forma atómica a `PENDIENTE` cualquier certificación en espera tras la liberación de una edición en quiebre.
* **`RN-MAS-010` (Imputación Condicional y Excluyente OPEX vs CAPEX):** Exige estructura de inversión PEP 1 y deriva automáticamente la PEP 2 base correlativa (`-001`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1):** La nueva PEP 1 debe amparar el costo requerido mediante fondos disponibles en SAP ERP.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Ausencia de Quiebres):** Elimina la marca de quiebre de la obra para continuar el circuito operativo regular.
* **`RN-GLO-001` y `RN-GLO-002`:** Integridad en el ciclo de vida del Itemplan y control de seguridad RBAC/JWT.

---

## 9. Escenarios de Aceptación BDD (Gherkin)

### Escenario 1: Liberación Exitosa con Reasignación de PEP 1 (Happy Path)
* **Dado que** la solicitud `"SOL-2026-00458"` de la obra `"2601004589"` está en quiebre presupuestal,
* **Y** el analista de GETEC abre el modal `mdlLiberarSolicitud`,
* **Cuando** selecciona la opción `"CAMBIAR PEP"`,
* **E** ingresa la nueva clave presupuestal `"P-2026-01-1002-00001"` en `txtNuevaPep1`,
* **Y** presiona el botón `btnAceptarLiberar`,
* **Entonces** el sistema actualiza la PEP 1 a `"P-2026-01-1002-00001"` y deriva la PEP 2 como `"P-2026-01-1002-00001-001"`,
* **Y** limpia la condición de quiebre en la obra,
* **Y** muestra la notificación oficial `MSG-MAS-SUC-038`: *"La solicitud SOL-2026-00458 de la obra 2601004589 ha sido liberada exitosamente."*,
* **Y** remueve la fila de la bandeja de quiebres.

### Escenario 2: Liberación de Edición que Promueve Certificación Concurrente
* **Dado que** la obra en quiebre registra una solicitud de edición y tiene acoplada una solicitud de certificación detenida,
* **Cuando** el analista dictamina la liberación de la solicitud de quiebre,
* **Entonces** el sistema ejecuta la regla `RN-MAS-008`,
* **Y** promueve automáticamente la solicitud de certificación al estado `"PENDIENTE"`,
* **Y** deja constancia de la sincronización en la bitácora histórica.

### Escenario 3: Bloqueo por Omisión de Nueva PEP 1
* **Dado que** el analista seleccionó la opción `"CAMBIAR PEP"`,
* **Cuando** intenta confirmar la acción dejando el campo `txtNuevaPep1` en blanco,
* **Entonces** el sistema detiene el avance,
* **Y** despliega la advertencia `MSG-MAS-QBR-004`: *"Debe ingresar una pep1 para guardar."*.

---

## 10. Consideraciones de Usabilidad y Accesibilidad

1. **Máscara de Entrada Estricta:** El campo `txtNuevaPep1` guía visualmente la digitación de la clave presupuestal (`P-0000-00-0000-00000`) impidiendo caracteres alfabéticos en los segmentos numéricos.
2. **Poka-Yoke en la Selección:** La ausencia de una opción preseleccionada exige al operador discernir conscientemente si se trata de una inyección de fondos o de un cambio formal de PEP.
3. **Manejo Accesible de Teclado:** El diálogo modal responde a `Escape` para cancelación instantánea y permite alternar entre opciones con las flechas de dirección del teclado.
4. **Protección Contra Doble Clic:** Al confirmarse la operación, el botón `btnAceptarLiberar` se desactiva y muestra un spinner de progreso para impedir peticiones concurrentes duplicadas.

