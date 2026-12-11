---
id: "HU-FIJ-210"
title: "Especificación Funcional: Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-209"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-025"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-210 — Especificación Funcional: Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones de aprobación financiera en la Bandeja de Aprobación OPEX (`/liquiOpex`),
* **Quiero:** Confirmar en el diálogo modal la asignación del Vale de Reserva validado (mediante el botón "Si, Asignar VR") para ejecutar de forma atómica la aprobación de la orden PTR/PO, la transición simultánea del ItemPlan matriz al estado operativo "En Obra", el débito del importe total de la orden de la bolsa presupuestal OPEX y el registro inmutable en la bitácora de auditoría,
* **Para:** Garantizar la consistencia transaccional y financiera de la orden de materiales, liberar de inmediato la obra para que la Empresa Colaboradora (EECC) inicie el despliegue físico en campo y mantener la trazabilidad no repudiable del gestor autorizador.

---

## 2. Contexto Operativo y Alcance de Negocio

En los proyectos financiados bajo gasto operativo (OPEX), la aprobación de una orden de materiales (PTR/PO) representa el hito financiero y operativo que autoriza el compromiso presupuestal y habilita la fase constructiva en campo. Si una orden quedase aprobada sin asociar un Vale de Reserva válido o sin transicionar el ItemPlan, se producirían quiebres operativos severos (materiales despachados sin obra activa o presupuestos no debitados).

Por tanto, la presente historia (`HU-FIJ-210`) materializa la **unidad de trabajo transaccional (ACID)**: todas las mutaciones de estado, persistencia de código VR, débito en la cuenta OPEX y registro de auditoría ocurren simultáneamente o se abortan por completo ante cualquier inconsistencia.

### Alcance de la Microhistoria `HU-FIJ-210`:

* **Dentro del Alcance:**
  * Disparo de la mutación transaccional al pulsar el botón homologado **"Si, Asignar VR"** (`btnConfirmarVR`) en el modal de confirmación (`HU-FIJ-209`).
  * Deshabilitación inmediata del control y despliegue de spinner de bloqueo reactivo (`spnCargaTransaccion`) para mitigar peticiones duplicadas.
  * Verificación de premisas operativas concurrentes: la orden PTR/PO debe encontrarse estrictamente en estado `Pre-aprobado` (`estado_po = 2`) y el ItemPlan en cualquier estado operativo que no sea posterior a `En Obra` (el estado `En Aprobación` no es obligatorio; al transicionar a `Pre-Liquidado` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes).
  * Mutación de estado de la PTR/PO a **`Aprobado`** (`estado_po = 3`) y persistencia inmutable del Vale de Reserva de 7 dígitos (`RN-FIJ-023`).
  * Transición de estado del ItemPlan vinculado al estado operativo **`En Obra`** (`idEstadoPlan = 4`) cuando se encontraba en un estado previo; si ya estaba en **`En Obra`**, permanece en dicho estado sin rechazar la operación.
  * Débito automático del importe acumulado de la orden (`costo_total`) sobre el saldo disponible de la bolsa presupuestal (`RN-FIJ-005`).
  * Registro de auditoría histórica en la bitácora transaccional con usuario, marca temporal y origen `'BANDEJA APROB OPEX'` (`RN-FIJ-025`).
  * Despliegue de notificación Toast de éxito (`MSG-FIJ-600`) durante 5 segundos y cierre automático de todas las ventanas modales abiertas.
  * Actualización reactiva de la grilla en caliente (`tblAprobacionOpex`), removiendo suavemente la fila procesada sin recargar la página.
* **Fuera del Alcance:**
  * La captura del texto del Vale de Reserva y su validación sintáctica de 7 dígitos (gobernada en `HU-FIJ-209`).
  * La liquidación y certificación técnica final de la obra o su cierre administrativo.
  * La tramitación de órdenes de compra (OC) o adendas de materiales.
  * La gestión de proyectos con financiamiento de capital (CAPEX).

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

La aprobación de órdenes OPEX y la mutación transaccional a "En Obra" está reservada exclusivamente a perfiles auditores del mandante Telefónica del Perú (TDP).

### 3.1 Perfiles Autorizados (Permiso DB 296 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Responsabilidad en el Flujo | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Operador Principal (Gestor TDP) | `fija:opex:approve`, `fija:vr:assign` |
| `124` | `TERRITORIO_PEX_GESTOR` | Territorio e Ingeniería PEX | Gestor Territorial PEX | `fija:opex:approve`, `fija:vr:assign` |
| `150` | `TERRITORIO_PEX_CERTIFICADOR` | Territorio e Ingeniería PEX | Certificador PEX | `fija:opex:approve`, `fija:vr:assign` |
| `151` | `TERRITORIO_PEX_HFC_OPERACIONES` | Territorio e Ingeniería PEX | Operaciones HFC/FTTH | `fija:opex:approve`, `fija:vr:assign` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Soporte Especializado Zonal | `fija:opex:approve`, `fija:vr:assign` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Soporte Transversal Despliegue | `fija:opex:approve`, `fija:vr:assign` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Super-Usuario Operativo TI | `fija:admin:soporte`, `fija:opex:approve`, `fija:vr:assign` |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Empresas Colaboradoras (EECC):** Bloqueo total (`SOD-FIJ-001`). Las contratas no pueden auto-aprobarse órdenes de materiales, no pueden modificar el estado de un ItemPlan a "En Obra" ni debitar saldos de las cuentas OPEX.
* **Control Presupuestal / FinOps (`PLANESTRATEGICA_CONTROLADOR`):** Solo consulta de saldos y reportería (`fija:presupuesto:read`), sin facultades de aprobación individual en esta bandeja.

---

## 4. Diagrama de Navegación e Interacción Operativa

El siguiente diagrama detalla la ejecución de la transacción atómica y el comportamiento reactivo de la interfaz:

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo Transaccional desde Modal Confirmatorio (HU-FIJ-209)"]
        A(["🟢 Modal Confirmatorio Abierto"]) --> B["Gestor visualiza: '¿Está seguro de asignar el vale de reserva?'"]
        B --> C["Clic en botón 'Si, Asignar VR' (btnConfirmarVR)"]
        C --> D["Deshabilitar btnConfirmarVR y activar spnCargaTransaccion"]
    end

    subgraph S2 ["2. Orquestación Transaccional Atómica (Backend ACID)"]
        D --> E{"¿Token JWT válido y Scope fija:opex:approve?"}
        E -- "No" --> F["🔴 401/403: Desplegar MSG-FIJ-601 (Sesión expirada o no autorizada)"]
        E -- "Sí" --> G{"¿PO en 'Pre-aprobado' e ItemPlan no posterior a 'En Obra'?"}
        G -- "No" --> H["🔴 409 Conflict: Error de concurrencia de estado"]
        G -- "Sí" --> I["Iniciar Transacción ACID en Base de Datos"]
        I --> J["1. Actualizar PO: estado = 'Aprobado' y persistir VR de 7 dígitos"]
        J --> K["2. Si ItemPlan es previo a 'En Obra', actualizar a 'En Obra'"]
        K --> L["3. Debitar costo total de orden en cuenta presupuestal OPEX"]
        L --> M["4. Registrar bitácora inmutable en log_planobra_po"]
        M --> N{"¿Operaciones exitosas?"}
        N -- "No" --> O["Desencadenar Rollback Total (Sin cambios en base de datos)"]
        N -- "Sí" --> P["Ejecutar Commit Transaccional + Emitir Evento Kafka"]
    end

    subgraph S3 ["3. Cierre y Actualización Reactiva de Pantalla"]
        O --> Q["Mostrar Toast error MSG-FIJ-604 + Reactivar botón"]
        P --> R["Cerrar modales mdlConfirmacionVR y mdlIngresoVR"]
        R --> S["Desplegar Toast de éxito MSG-FIJ-600"]
        S --> T["Remover fila aprobada de tblAprobacionOpex con animación fadeOut"]
        T --> U(["🏁 Fin Operativo: Obra en campo En Obra"])
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

Nomenclatura formal estandarizada Java/.NET (`btn`, `spn`, `tst`, `tbl`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `btnConfirmarVR` | Botón de Acción en Modal | Sí | Confirma la asignación y gatilla la mutación atómica. Dispara `onClick`. | Botón rotulado como **"Si, Asignar VR"** (en AS-IS decía "Si, Asignar Grafo"). Se deshabilita inmediatamente y activa el spinner de bloqueo. |
| `spnCargaTransaccion` | Spinner / Indicador de Carga | Sí | Bloquea la interacción concurrente durante el vuelo de la petición. | Icono giratorio SVG visible dentro de `btnConfirmarVR` mientras la promesa HTTP está pendiente. |
| `tstNotificacionExito` | Notificación Toast | Sí | Notificación flotante de confirmación tras commit exitoso. | Despliega el texto de `MSG-FIJ-600` en color verde durante 5 segundos y se auto-descarta. |
| `tstNotificacionError` | Notificación Toast | No | Notificación flotante de alerta ante falla transaccional o rollback. | Despliega el texto de `MSG-FIJ-604` en color rojo advirtiendo que la orden no sufrió mutaciones. |
| `tblAprobacionOpex` | Grilla DataTable | Sí | Grilla principal de órdenes OPEX en la bandeja. | Se actualiza reactivamente mediante RxJS, excluyendo la fila aprobada sin recargar la página. |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores y Secuencia de Estados | La transacción conmuta de forma atómica: (1) `estado_po` de `"Pre-aprobado"` (`2`) a `"Aprobado"` (`3`), y (2) `idEstadoPlan` a `"En Obra"` (`4`) si se encontraba en un estado previo (si ya estaba en `"En Obra"`, lo mantiene). No confundir el estado de la PTR/PO con el estado del ItemPlan. | Transición Atómica |
| `RN-GLO-002` | Autenticación y Autorización RBAC / JWT | La confirmación exige sesión activa con el scope `fija:opex:approve` y perfilamiento autorizado (Permiso DB 296). | Bloqueante |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Valida bajo bloqueo optimista o pesimista que la orden PTR/PO permanezca en `"Pre-aprobado"` y que el ItemPlan se encuentre en cualquier estado operativo no posterior a `"En Obra"` (el estado `"En Aprobación"` no es obligatorio; `"Pre-Liquidado"` valida automáticamente ausencia de VR o materiales pendientes). | Bloqueante |
| `RN-FIJ-005` | Verificación y Reserva Presupuestal OPEX | Debita automáticamente el importe total de la orden (`costo_total`) sobre el saldo disponible de la bolsa presupuestal `cuenta_opex_pex`. | Financiero |
| `RN-FIJ-023` | Formato Estricto de Vale de Reserva de 7 Dígitos | Persiste de forma inmutable el código de 7 caracteres numéricos en la columna `vale_reserva` de la orden de trabajo. | Integridad |
| `RN-FIJ-025` | Trazabilidad y Auditoría Transaccional | Inserta un registro inmutable en `log_planobra_po` con identificador de orden, usuario gestor, estampa de tiempo y origen `'BANDEJA APROB OPEX'`. | Auditoría |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Contexto de Activación |
|---|---|:---:|---|
| `MSG-FIJ-600` | `"Operación exitosa: Vale de Reserva asignado y obra transicionada a En Obra."` | Éxito | Transacción ACID confirmada (Commit). Modales cerrados y fila removida de grilla. |
| `MSG-FIJ-601` | `"Su sesión ha expirado, ingrese nuevamente."` | Error | Token JWT expirado al intentar confirmar la transacción. |
| `MSG-FIJ-604` | `"Error al asociar Vale de Reserva. La transacción no se completó."` | Error | Falla en persistencia, error de concurrencia o rollback disparado en el servidor. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-210 @gestion_vr @transaccional @despliegue_fija
Característica: Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra
  Como Gestor de Integratel (TDP) con Permiso DB 296 en la Bandeja de Aprobación OPEX (/liquiOpex)
  Quiero confirmar la asignación del Vale de Reserva validado en el modal
  Para ejecutar la transición atómica de la orden a Aprobado, el ItemPlan a En Obra, el débito presupuestal y la auditoría histórica

  Antecedentes:
    Dado que el Gestor TDP completó la captura válida del Vale de Reserva "7654321" en el modal de dos pasos
    Y visualiza el diálogo confirmatorio con la orden "2026-030300015"
    Y la orden se encuentra en estado "Pre-aprobado" y pertenece al ItemPlan "26-1351322590" en un estado operativo no posterior a "En Obra" (ej. "Diseño", "En Licencia", "En Aprobación" o "En Obra")

  @smoke @happy_path
  Escenario: Aprobación atómica exitosa de orden OPEX y pase a En Obra
    Cuando el gestor hace clic en el botón "Si, Asignar VR" ("btnConfirmarVR")
    Entonces el sistema deshabilita el botón y activa el spinner de carga
    Y el backend ejecuta una transacción atómica actualizando la orden a "Aprobado" y persistiendo el VR "7654321"
    Y actualiza el ItemPlan "26-1351322590" al estado "En Obra"
    Y debita el costo acumulado de la orden de la cuenta presupuestal "cuenta_opex_pex"
    Y registra el asiento inmutable en la bitácora "log_planobra_po" con origen "BANDEJA APROB OPEX"
    Y el frontend cierra las ventanas modales abiertas
    Y presenta la notificación Toast "MSG-FIJ-600": "Operación exitosa: Vale de Reserva asignado y obra transicionada a En Obra."
    Y remueve la fila correspondiente de la grilla principal sin recargar la página.

  @negative @error_transaccional
  Escenario: Falla en base de datos y ejecución de rollback atómico
    Dado que se produce una pérdida de conectividad con la base de datos o fallo de bloqueo concurrente
    Cuando el gestor pulsa "Si, Asignar VR"
    Entonces el backend aborta la transacción y ejecuta rollback integral
    Y no muta el estado de la orden (permanece en "Pre-aprobado")
    Y no muta el estado del ItemPlan (permanece en su estado original previo a la operación)
    Y no se debita saldo presupuestal
    Y el frontend muestra la notificación Toast de error "MSG-FIJ-604": "Error al asociar Vale de Reserva. La transacción no se completó."
    Y reactiva el botón de confirmación permitiendo un nuevo intento.

  @negative @sesion_expirada
  Escenario: Intercepción de expiración de sesión durante la confirmación
    Dado que la sesión del gestor caducó mientras mantenía el diálogo confirmatorio en pantalla
    Cuando hace clic en "Si, Asignar VR"
    Entonces el interceptor HTTP de seguridad captura la respuesta 401 Unauthorized
    Y redirige a la pantalla de autenticación institucional desplegando el mensaje "MSG-FIJ-601": "Su sesión ha expirado, ingrese nuevamente."

  @negative @concurrencia_estado
  Escenario: Detección de colisión concurrente sobre orden previamente modificada
    Dado que otro usuario gestor aprobó concurrentemente la misma orden en paralelo
    Cuando el gestor intenta confirmar la asignación
    Entonces el servicio backend detecta que la orden ya no se encuentra en estado "Pre-aprobado"
    Y rechaza la petición con código HTTP 409 Conflict
    Y el frontend muestra la notificación de conflicto y refresca la grilla excluyendo el registro ya procesado.
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

Las capturas y pantallas asociadas a la confirmación y feedback transaccional se encuentran referenciadas localmente:

### 9.1 Modal Confirmatorio Homologado TO BE
Diálogo de confirmación donde el gestor pulsa `"Si, Asignar VR"` (`btnConfirmarVR`) para gatillar la transacción atómica:

![Modal Confirmación](assets/Modal%20Aprobación.png)

### 9.2 Feedback de Validación y Notificaciones
Despliegue de toasts y alertas ante respuestas favorables o fallas de validación:

![Mensaje de Validación](assets/Mensaje%20de%20Validación.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional basada en `HU-FIJ-210-input.md` y flujo `FL-FIJ-RT-LIQUIOPEX`. Especificación de las 4 mutaciones atómicas (PO, ItemPlan, Débito, Log). |
| `1.0.1` | 2026-12-02 | Antigravity AI (Analista Docs-as-Code) | Corrección quirúrgica de `RN-GLO-001`/`RN-FIJ-001`: el ItemPlan puede encontrarse en cualquier estado operativo no posterior a `"En Obra"` (`"En Aprobación"` no es obligatorio; `"Pre-Liquidado"` valida automáticamente ausencia de VR/materiales pendientes). |
