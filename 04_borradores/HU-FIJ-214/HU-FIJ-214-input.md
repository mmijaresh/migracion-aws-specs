---
id: "HU-FIJ-214"
title: "Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-213"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-024"
  - "RN-FIJ-025"
legacy_reference:
  route: "/liqui"
  permission_db_id: 11
  endpoint: "controllers/cf_liquidacion/C_liquidacion.php::asignarVR"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-214`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-214` (✅ Entregado)
* **Título de la Historia:** Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación CAPEX (`/liqui`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) y componente automatizado Robot RPA (`RPASAPUSER`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Confirmar la asignación del Vale de Reserva validado desde el diálogo de confirmación TO BE ("Sí, asignar vale de reserva"), ejecutando una transacción atómica ACID en backend que valide no duplicidad del VR, actualice la PO a estado "Aprobado", transicione el ItemPlan matriz a estado "En Obra", sincronice enlaces relacionales PEP-Grafo, orqueste el despacho de la Orden de Servicio a SIOM y notificación a SISEGO, registre la bitácora inmutable en `log_planobra_po` y publique el evento de dominio en Kafka; reflejando inmediatamente la aprobación en la consola de Detalle Itemplan (cambio de estado a "Aprobado" y mutación de color a verde) y en la vista Detalle de la PO (exhibiendo en la pestaña PRESUPUESTO el número de VR de 7 dígitos en la columna VALE DE RESERVA), (✅ Entregado)
* **Valor / Beneficio (Para):** Cerrar limpiamente el ciclo de certificación de materiales en proyectos CAPEX, garantizando que el expediente pase inmediatamente a ejecución física sin quiebres de interfaces ni duplicidades de reserva, cerrando automáticamente modales, removiendo reactivamente la fila en la grilla y permitiendo la auditoría inmediata en la consola de control de obra y detalle presupuestal de la orden. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 11 (`fija:capex:approve`, `fija:vr:assign`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145 - Operador Principal)
  * `TERRITORIO_PEX_GESTOR` (ID: 124 - Gestor Territorial)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150 - Certificador PEX)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151 - Operaciones HFC)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126 - Soporte Zonal)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
  * `ADMINISTRADOR` (ID: 4 - Gobierno Global)
  * *Actor Automatizado:* `RPASAPUSER` (procesamiento batch desatendido autenticado vía M2M).
* **Segregación de Funciones (SoD):** Bloqueo perimetral a empresas colaboradoras (`SOD-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:capex:approve`, `fija:vr:assign`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Disparo de mutación atómica vía servicio Angular `AprobacionCapexService.asignarVr()`. Despliegue de spinner de bloqueo y toast final.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PostMapping("/api/v1/fija/capex/ordenes/{codigo_po}/asignar-vr")` anotado con `@Transactional(rollbackFor = Exception.class)` y `@PreAuthorize("hasAuthority('SCOPE_fija:capex:approve')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La confirmación de la asignación del VR es el hito decisivo que transforma un requerimiento presupuestado en una orden legalmente aprobada para consumo de materiales en almacenes centrales y ejecución en campo. Requiere orquestación síncrona de base de datos y despacho asíncrono hacia sistemas satélites de planta externa (SIOM y SISEGO).
* **Paso previo en la operación:** El gestor validó la máscara de 7 dígitos y confirmó el diálogo en `HU-FIJ-213`.
* **Paso posterior en la operación:**
  * **En Consola de Control de Obra (Detalle Itemplan - `assets/PO_MAT aprobada.png`):** En el bloque de la estación técnica intervenida (ej. `FO`), la orden de materiales (`MAT_FO`, ej. `2026-881600267`) muta de estado a **`Aprobado`** y su color de fondo cambia inmediatamente a **verde esmeralda / turquesa (`#009688`)**, contrastando visualmente con órdenes pendientes (como `MO_FO` en color salmón/rojo claro `#ff7875`).
  * **En Ventana Modal (Detalle de la PO - `assets/VR adjunto a la PO.png`):** Al acceder a la pestaña **`PRESUPUESTO`** (sección SAP), en la tabla de imputación presupuestal la columna **`VALE DE RESERVA`** visualiza formalmente el número de VR asignado de exactamente 7 dígitos numéricos (ej. `1232131`), junto con su correlación a `PEP1`, `PEP2`, `GRAFO` y `MONTO`.
  * **En Campo / Logística:** La contrata visualiza el ItemPlan en estado "En Obra" con su Vale de Reserva asignado y procede al retiro de materiales en almacenes centrales y ejecución física.
* **Premisas de Estado y Consistencia:**
  * El código de Vale de Reserva de 7 dígitos no debe existir previamente en `planobra_po` ni en `web_unificada_det`.
  * La PO debe encontrarse en estado `Pre-aprobado` (`2`).
* 🚫 **Fuera de Alcance:** La liquidación técnica de obra, la valorización de mano de obra y la devolución o adición posterior de materiales (que se gestionan en la Bandeja Solicitud VR).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnConfirmarAsignacionVr` | Botón de Acción Confirmatoria | Sí | Ejecuta transacción de aprobación, dispara onClick | Deshabilita control, muestra `spnProcesandoAprobacion`, invoca backend | ✅ Entregado |
| `spnProcesandoAprobacion` | Spinner de Carga | No | Indicador de espera durante transacción | Overlay bloqueante que impide clics concurrentes | ✅ Entregado |
| `tstNotificacionExito` | Toast / Notificación Flotante | Sí | Despliega éxito consolidado TO BE | Muestra `MSG-FIJ-618` con estilo de éxito durante 4 segundos | ✅ Entregado |
| `tstNotificacionError` | Toast / Notificación Flotante | No | Despliega alerta de colisión o error | Muestra `MSG-FIJ-611` si el VR ya existe o `MSG-FIJ-ERR-010` si falla la BD | ✅ Entregado |

### 3.1 Controles y Visualización Post-Aprobación en Consola de Obra (Corroboración con Assets)

> **Evidencias Visuales Corroboradas:**  
> * **`assets/PO_MAT aprobada.png`:** En la consola unificada "Detalle Itemplan", la tarjeta de la orden de materiales `MAT_FO` conmuta a estado `Aprobado` y cambia su color de fondo a verde esmeralda (`#009688`).
> * **`assets/VR adjunto a la PO.png`:** En el modal "Información / Detalle de la PO", pestaña `PRESUPUESTO` (sección SAP), la columna `VALE DE RESERVA` exhibe formalmente el número de 7 dígitos (`1232131`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cardPoMatAprobada` | Tarjeta / Badge de Orden | Sí | Visualización de PO de Materiales en Detalle Itemplan (`assets/PO_MAT aprobada.png`) | Presenta el código de la PO (ej. `2026-881600267`), muta a estado `Aprobado` y adopta fondo verde esmeralda (`#009688`) | ✅ Entregado |
| `cardPoMoPendiente` | Tarjeta / Badge de Orden | Sí | Visualización de PO de Mano de Obra en Detalle Itemplan (`assets/PO_MAT aprobada.png`) | Presenta código de PO MO (ej. `2026-881600268`) en color salmón/rojo claro (`#ff7875`) si aún no ha sido aprobada | ✅ Entregado |
| `tabPresupuestoPo` | Pestaña Interactiva | Sí | Tab de información presupuestal dentro del Detalle de la PO (`assets/VR adjunto a la PO.png`) | Activa la sección SAP donde se auditan los vínculos financieros de la orden | ✅ Entregado |
| `tblPresupuestoSap` | Grilla DataTable | Sí | Grilla de imputación presupuestal SAP | Tabla interactiva con buscador reactivo, selector de filas (15 por defecto) y controles de exportación | ✅ Entregado |
| `colPep1` | Columna de Tabla | Sí | Código de Elemento PEP Nivel 1 | Alfanumérico estructurado (ej. `P-0055-26-0048-00112`) | ✅ Entregado |
| `colPep2` | Columna de Tabla | Sí | Código de Elemento PEP Nivel 2 | Alfanumérico estructurado (ej. `P-0055-26-0048-00112-001`) | ✅ Entregado |
| `colGrafo` | Columna de Tabla | Sí | Identificador de Grafo SAP | Valor numérico SAP de 12 dígitos (ej. `400000764464`) | ✅ Entregado |
| `colNroCert` | Columna de Tabla | No | Número de certificado contable | Celda vacía en etapa de aprobación de reserva | ✅ Entregado |
| `colOrdenCompra` | Columna de Tabla | No | Número de Orden de Compra asociada | Celda vacía previo a emisión de OC | ✅ Entregado |
| `colValeReserva` | Columna de Tabla | Sí | **Número de Vale de Reserva asignado** | **Exhibe formalmente el número de VR de exactamente 7 dígitos numéricos (ej. `1232131`) asignado a la PO** | ✅ Entregado |
| `colMonto` | Columna de Tabla | Sí | Importe valorizado acumulado de la orden | Numérico decimal en Soles con tres decimales (ej. `231.990`) | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | No alteración de claves maestras durante la aprobación. | Integridad |
| `RN-GLO-002` | Segregación SoD | Control estricto de no repudio y perfilamiento. | Seguridad |
| `RN-FIJ-005` | Respaldo Presupuestal | Garantiza asignación sobre PEP 2 y Grafo válidos. | Financiero |
| `RN-FIJ-023` | Formato Vale de Reserva | Validación de longitud y formato de 7 dígitos en BD. | Consistencia |
| `RN-FIJ-024` | Integración Automática a SIOM | Genera y despacha Orden de Servicio hacia SIOM si no existe previamente. | Integración Satélite |
| `RN-FIJ-025` | Trazabilidad y Auditoría PO | Inserción inmutable en `log_planobra_po` con controlador `'BANDEJA APROB'`. | Auditoría / No Repudio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Definitivo (TO BE):**  
  * `MSG-FIJ-618`: `"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."`
* **Mensaje de Error por VR Duplicado:**  
  * `MSG-FIJ-611`: `"El vale de Reserva ya se encuentra registrado."`
* **Mensaje de Error en Despacho SIOM:**  
  * `MSG-FIJ-615`: `"No se puede generar OS SIOM, la EECC no pertenece al mdf asignado."`
* **Mensaje de Error Transaccional Genérico:**  
  * `MSG-FIJ-ERR-010`: `"Error al asociar Vale de Reserva. La transacción no se completó."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnConfirmarAsignacionVr` (Botón "Sí, asignar vale de reserva"):**
  * *Función Operativa:* Dispara la petición POST al backend con el código de VR y el ID de la PO.
  * *Bloqueo de Concurrencia:* Al hacer clic, deshabilita inmediatamente el botón para evitar doble submit y despliega `spnProcesandoAprobacion`.
  * *Tratamiento de Respuesta Exitosa (Cierre Limpio TO BE):*
    1. Cierra automáticamente de forma definitiva los diálogos modales (`mdlConfirmacionVr` y `mdlIngresoVr`).
    2. Suprime el defecto del sistema heredado AS IS que reabría o retornaba al modal anterior.
    3. Remueve reactivamente la fila de la orden de la grilla `tblAprobacionCapex` en el cliente sin recargar la página.
    4. Despliega la notificación Toast verde con `MSG-FIJ-618`: *"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."*.
  * *Tratamiento de Error de Colisión (VR Duplicado):*
    1. Si el backend retorna HTTP 409 o colisión (`existVROnAprobacion`), revierte la transacción.
    2. Cierra el diálogo de confirmación pero mantiene abierto `mdlIngresoVr`.
    3. Emite la alerta Toast con `MSG-FIJ-611`: *"El vale de Reserva ya se encuentra registrado."* permitiendo al gestor rectificar el número.

### 6.2 Lógica de Transacción Backend (Genesis / Spring Boot 3)

1. **Unicidad:** `SELECT COUNT(1) FROM planobra_po WHERE vale_reserva = :vr`. Si > 0, aborta con `MSG-FIJ-611`.
2. **Actualización PO:** `UPDATE planobra_po SET estado_po = 3, vale_reserva = :vr WHERE codigo_po = :po`.
3. **Actualización ItemPlan:** `UPDATE planobra SET idEstadoPlan = 4 WHERE itemplan = :itemplan` (o `10` si mantiene diseño parcial).
4. **Sincronización PEP-Grafo:** Actualización de tablas `itemplan_pep2_grafo`, `pep2_grafo` y `sisego_pep2_grafo`.
5. **Orquestación SIOM / SISEGO:** Despacho REST a SIOM e inserción en `siom_obra` y `log_tramas_siom`. Notificación a SISEGO.
6. **Auditoría:** `INSERT INTO log_planobra_po (codigo_po, itemplan, idUsuario, fecha_registro, idEstadoPo, controlador) VALUES (:po, :itemplan, :user, NOW(), 3, 'BANDEJA APROB')`.
7. **Publicación Evento MSK:** Envía evento Kafka `fija.vr.capex_aprobado` con payload JSON del movimiento.

### 6.3 Verificación y Trazabilidad Visual en Consola de Obra (Detalle Itemplan y Detalle de PO)

* **Reflejo en Consola "Detalle Itemplan" (`assets/PO_MAT aprobada.png`):**
  * La consola unificada de control de obra agrupa las intervenciones por estación técnica (ej. `FO`).
  * Tras confirmarse la asignación del Vale de Reserva en la bandeja de aprobación, la tarjeta de la orden de materiales (`MAT_FO`, código `2026-881600267`) actualiza su estado a **`Aprobado`**.
  * **Cambio de Color Distintivo:** El contenedor de `MAT_FO` adopta reactivamente un color de fondo **verde esmeralda / turquesa (`#009688`)**, proporcionando una confirmación visual inequívoca frente a órdenes que continúan en evaluación o pendientes (como `MO_FO` en fondo salmón/rojo claro `#ff7875`).
* **Inspección en Ventana "Información / Detalle de la PO" (`assets/VR adjunto a la PO.png`):**
  * Al hacer clic sobre la orden de materiales en la consola de obra, se abre la ventana modal "Información / Detalle de la PO", la cual presenta 5 pestañas: `DETALLE PO`, `LOG PO`, `VALE RESERVA`, `PARTIDAS` y **`PRESUPUESTO`**.
  * Al ingresar a la pestaña **`PRESUPUESTO`** (sección SAP), se despliega una tabla interactiva dotada de buscador dinámico, control de visualización de filas (`15 Filas`) y utilitarios de impresión y exportación.
  * En la grilla presupuestal, la columna **`VALE DE RESERVA`** visualiza con total nitidez el número de VR de **7 dígitos numéricos** (ej. `1232131`) asociado de forma inmutable a la combinación de `PEP1`, `PEP2`, `GRAFO` y `MONTO` (`231.990`), consolidando la trazabilidad de la reserva aprobada.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-214 @smoke @happy_path
Escenario: Aprobación transaccional exitosa de orden CAPEX con cierre limpio y remoción de fila
  Dado que el Gestor de Integratel ha confirmado la asignación del VR "0101013" para la orden "2020-012000402"
  Cuando el sistema ejecuta la transacción de aprobación en el backend
  Entonces verifica la unicidad y disponibilidad del código de Vale de Reserva
  Y actualiza la orden "2020-012000402" al estado "Aprobado" (código 3) asociando el VR "0101013"
  Y actualiza el ItemPlan matriz al estado "En Obra" (código 4)
  Y sincroniza las tablas relacionales de PEP 2 y Grafo
  Y orquesta el despacho de la Orden de Servicio a la API SIOM registrando la traza
  Y asienta el registro inmutable de auditoría en "log_planobra_po" con controlador "BANDEJA APROB"
  Y emite el evento de dominio a Kafka "fija.vr.capex_aprobado"
  Y en el frontend cierra automáticamente y de forma definitiva todos los modales abiertos
  Y presenta la notificación Toast de éxito "MSG-FIJ-618"
  Y remueve reactivamente la fila aprobada de la grilla "tblAprobacionCapex" sin recargar la página.

@HU-FIJ-214 @e2e @visualizacion_post_aprobacion
Escenario: Verificación de cambio de estado, color y visualización de Vale de Reserva en Detalle Itemplan y Detalle de PO
  Dado que la PO de materiales "2026-881600267" de la estación "FO" fue aprobada transaccionalmente con el Vale de Reserva "1232131"
  Cuando el usuario consulta el ItemPlan en la vista "Detalle Itemplan"
  Entonces la tarjeta de la orden de materiales "MAT_FO" se visualiza en estado "Aprobado"
  Y el fondo de la tarjeta muta al color verde esmeralda distintivo de aprobación
  Y al hacer clic sobre la orden y acceder a la pestaña "PRESUPUESTO" en el modal de detalle
  Entonces la grilla presupuestal SAP presenta la fila correspondiente con PEP1 "P-0055-26-0048-00112", PEP2 "P-0055-26-0048-00112-001" y Grafo "400000764464"
  Y en la columna "VALE DE RESERVA" se visualiza el código de 7 dígitos "1232131"
  Y en la columna "MONTO" se exhibe el importe total asignado "231.990".

@HU-FIJ-214 @negative @vr_duplicado
Escenario: Bloqueo de aprobación por código de Vale de Reserva ya existente
  Dado que el gestor confirma la asignación de un código de VR "7654321"
  Y dicho código ya se encuentra registrado previamente en otra orden de base de datos
  Cuando el backend ejecuta la validación de no colisión
  Entonces detecta la duplicidad y revierte la transacción de manera atómica
  Y no modifica los estados de la orden ni del ItemPlan
  Y retorna el mensaje de error "MSG-FIJ-611": "El vale de Reserva ya se encuentra registrado."
  Y el frontend cierra el diálogo de confirmación manteniendo abierto el modal de captura para rectificación.

@HU-FIJ-214 @negative @error_transaccional
Escenario: Manejo de falla de infraestructura o quiebre de persistencia
  Dado que ocurre una interrupción de conectividad con la base de datos durante la confirmación
  Cuando el backend procesa la petición
  Entonces se ejecuta el rollback atómico completo de la transacción
  Y preserva el estado original "Pre-aprobado" de la orden y el estado vigente del ItemPlan
  Y notifica al operador con el mensaje "MSG-FIJ-ERR-010": "Error al asociar Vale de Reserva. La transacción no se completó."
```\n