---
id: "HU-FIJ-210"
title: "Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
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
legacy_reference:
  route: "/liquiOpex"
  permission_db_id: 296
  endpoint: "controllers/cf_gestion_vr/C_gestion_vr.php::asignarGrafo"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-210`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-210` (✅ Entregado)
* **Título de la Historia:** Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación OPEX (`/liquiOpex`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados con Permiso DB ID 296) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Confirmar en el modal la asignación del Vale de Reserva validado para ejecutar de forma atómica la aprobación de la orden PTR/PO, la transición simultánea del ItemPlan matriz al estado operativo "En Obra", el débito del costo de la orden de la cuenta presupuestal OPEX y el registro inmutable en la bitácora de auditoría, (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la consistencia transaccional y financiera de la orden de materiales, liberar de inmediato la obra para que la contrata inicie el despliegue físico en campo y mantener la trazabilidad no repudiable del gestor autorizador. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 296 (`fija:opex:approve`, `fija:vr:assign`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_PEX_GESTOR` (ID: 124)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
* **Segregación de Funciones (SoD):** Bloqueo total a contratas. La aprobación financiera y pase a obra es privativa de los gestores TDP.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:opex:approve`, `fija:vr:assign`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `POST /api/v1/opex/po/{codigoPo}/asignar-vr` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:opex:approve')")` y anotado con `@Transactional(rollbackFor = Exception.class)`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La aprobación de una orden de materiales en proyectos OPEX es el hito que autoriza el gasto operativo y habilita la fase constructiva. Esta operación debe ocurrir bajo una única transacción de base de datos (ACID) para impedir que la orden quede aprobada sin descontar presupuesto o que la obra pase a "En Obra" sin un VR válido persistido.
* **Paso previo en la operación:** El gestor capturó y validó el formato de 7 dígitos del Vale de Reserva en el modal (`HU-FIJ-209`).
* **Paso posterior en la operación:** La obra transiciona a "En Obra", habilitando a la contrata para registrar cuadrillas, solicitar materiales y avanzar en la ejecución física.
* **Premisas de Estado (NO confundir estado de PTR/PO con estado de ItemPlan):**
  * La PTR/PO debe encontrarse obligatoriamente en estado `Pre-aprobado` (`estado_po = 2`).
  * El ItemPlan puede encontrarse en **cualquier estado operativo que no sea posterior a `"En Obra"`** (no es obligatorio que esté en `"En Aprobación"`, ya que `"Pre-Liquidado"` valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación).
* 🚫 **Fuera de Alcance:** La liquidación o certificación de obra, la generación de órdenes de compra (OC) y la gestión de vales de reserva en proyectos CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnConfirmarVR` | Botón de Acción en Modal | Sí | Botón de confirmación transaccional. En AS-IS dice "Si, Asignar Grafo"; en TO-BE debe decir "Si, Asignar VR". Dispara onClick | Deshabilita el botón, muestra spinner de procesamiento y llama al backend | ✅ Entregado |
| `tstNotificacionExito` | Notificación Toast | Sí | Feedback de éxito al completar la transacción | Muestra texto de `MSG-FIJ-600` durante 5 segundos y se auto-descarta | ✅ Entregado |
| `tstNotificacionError` | Notificación Toast | No | Alerta ante fallas transaccionales | Muestra mensaje de `MSG-FIJ-604` si el backend aborta la operación | ✅ Entregado |
| `tblAprobacionOpex` | Grilla DataTable | Sí | Grilla principal de la bandeja | Se refresca reactivamente removiendo la fila aprobada | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores y Secuencia de Estados | La transacción conmuta de forma atómica: (1) `estado_po` de `"Pre-aprobado"` (`2`) a `"Aprobado"` (`3`), y (2) si el ItemPlan se encuentra en un estado previo a `"En Obra"`, lo promueve a `"En Obra"` (`4`); si ya estaba en `"En Obra"`, lo mantiene. | Transición Atómica |
| `RN-GLO-002` | Autenticación y Autorización RBAC / JWT | La confirmación exige sesión activa con el scope `fija:opex:approve`. | Bloqueante |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Valida que la PTR/PO se encuentre estrictamente en estado "Pre-aprobado" (`estado_po = 2`) y que el ItemPlan se encuentre en cualquier estado operativo no posterior a "En Obra" (bloqueando solo estados "Pre-Liquidado" o posteriores; "En Aprobación" no es obligatorio). | Bloqueante |
| `RN-FIJ-005` | Verificación y Reserva Presupuestal OPEX | Debita automáticamente el monto acumulado de la PTR (`costo_total`) sobre el saldo de la bolsa presupuestal `cuenta_opex_pex`. | Financiero |
| `RN-FIJ-023` | Formato Estricto de Vale de Reserva de 7 Dígitos | Persiste el código numérico de 7 dígitos en el campo `vale_reserva` de la orden de trabajo. | Integridad |
| `RN-FIJ-025` | Trazabilidad y Auditoría Transaccional | Inserta un registro inmutable en `log_planobra_po` con identificador de orden, usuario gestor, estampa de tiempo y origen `'BANDEJA APROB OPEX'`. | Auditoría |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:**  
  * `MSG-FIJ-600`: `"Operación exitosa: Vale de Reserva asignado y obra transicionada a En Obra."`
* **Mensajes de Validación y Error Transaccional:**  
  * `MSG-FIJ-601`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-FIJ-604`: `"Error al asociar Vale de Reserva. La transacción no se completó."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnConfirmarVR` (Botón "Si, Asignar VR" - en AS-IS "Si, Asignar Grafo"):**
  * *Función Operativa:* Gatilla la ejecución de la mutación atómica en backend.
  * *Corrección Poka-Yoke:* Erradica la etiqueta As-Is *"Si, Asignar Grafo"* y formaliza el texto TO-BE *"Si, Asignar VR"* dentro del modal confirmatorio "¿Está seguro de asignar el vale de reserva?".
  * *Comportamiento Reactivo:* Al hacer clic, el botón entra inmediatamente en estado disabled con un spinner activo (`spnCargaTransaccion`) para evitar dobles clics o envíos concurrentes.
  * *Respuesta Favorable:* Cierra todos los modales abiertos (`mdlConfirmacionVR` y `mdlIngresoVR`), despliega el toast `tstNotificacionExito` con `MSG-FIJ-600` y emite una señal reactiva para que la tabla `tblAprobacionOpex` excluya la fila intervenida.
  * *Respuesta Desfavorable:* Cierra el diálogo de confirmación, mantiene abierto el modal de captura y despliega el toast de error `tstNotificacionError` con `MSG-FIJ-604`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Actualización en Caliente sin Reload:** La fila correspondiente desaparece suavemente de la grilla mediante animación Angular (`*ngIf` / transition fadeOut), recalculando el contador de registros totales sin refrescar la página completa.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-210 @smoke @happy_path
Escenario: Aprobación atómica de orden OPEX, débito y pase a En Obra
  Dado que el Gestor TDP confirmó el diálogo modal con un Vale de Reserva válido "7654321" para la orden "PTR-2026-00891"
  Y la orden pertenece al ItemPlan "26-00012345678" en un estado operativo no posterior a "En Obra" (ej. "En Aprobación" o "En Obra")
  Cuando presiona el botón "Si, Asignar VR" ("btnConfirmarVR")
  Entonces el backend ejecuta la transacción ACID actualizando la PTR a estado "Aprobado" y asignando el VR "7654321"
  Y actualiza simultáneamente el ItemPlan "26-00012345678" al estado "En Obra"
  Y debita el costo total de la orden de la bolsa presupuestal "cuenta_opex_pex"
  Y registra el asiento en la bitácora "log_planobra_po"
  Y el frontend cierra los modales, presenta la notificación "MSG-FIJ-600" y retira la fila de la grilla.

@HU-FIJ-210 @negative @error_transaccional
Escenario: Manejo de error transaccional y rollback atómico
  Dado que ocurre una falla de concurrencia o caída de conexión en base de datos al momento de persistir
  Cuando el gestor confirma la asignación
  Entonces el backend ejecuta un rollback completo garantizando que no se muten los estados de la PTR ni del ItemPlan
  Y no se debita saldo de la cuenta presupuestal
  Y el frontend despliega el mensaje de error "MSG-FIJ-604": "Error al asociar Vale de Reserva. La transacción no se completó."

@HU-FIJ-210 @negative @sesion_expirada
Escenario: Intercepción por expiración de sesión durante la confirmación
  Dado que la sesión del gestor expiró mientras mantenía el modal abierto
  Cuando hace clic en "Si, Asignar VR"
  Entonces el interceptor HTTP de seguridad captura el código 401 Unauthorized
  Y redirige a la pantalla de login mostrando el mensaje oficial "MSG-FIJ-601".
```
