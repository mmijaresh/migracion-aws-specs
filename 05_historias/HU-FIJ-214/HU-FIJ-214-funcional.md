---
id: "HU-FIJ-214"
title: "Especificación Funcional: Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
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
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-214 — Especificación Funcional: Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y Orquestación SIOM

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) acreditado o componente automatizado Robot RPA (`RPASAPUSER`),
* **Quiero:** Confirmar la asignación del Vale de Reserva validado desde el diálogo confirmatorio TO BE ("Si, Asignar VR"), ejecutando una transacción atómica que verifique la unicidad del VR, actualice la orden PO a estado "Aprobado", transicione el ItemPlan matriz a estado "En Obra", sincronice enlaces relacionales PEP-Grafo, orqueste el despacho de la Orden de Servicio a SIOM y notificación a SISEGO, registre la bitácora inmutable de auditoría y publique el evento de dominio; reflejando inmediatamente la aprobación en la consola de Detalle Itemplan (cambio de estado a "Aprobado" y mutación visual a verde esmeralda) y en la vista Detalle de la PO (exhibiendo en la pestaña PRESUPUESTO el número de VR de 7 dígitos en la columna VALE DE RESERVA),
* **Para:** Cerrar limpiamente el ciclo de certificación de materiales en proyectos CAPEX, garantizando que el expediente pase inmediatamente a ejecución física sin quiebres de interfaces ni duplicidades de reserva, cerrando automáticamente modales, removiendo reactivamente la fila en la grilla y permitiendo la auditoría inmediata en la consola de control de obra y detalle presupuestal de la orden.

---

## 2. Contexto Operativo y Alcance de Negocio

La confirmación de la asignación del Vale de Reserva (VR) es el hito decisivo que transforma un requerimiento de materiales presupuestado en una orden legalmente aprobada para consumo de existencias en almacenes centrales y ejecución física en terreno. Requiere orquestación transaccional síncrona en base de datos y despacho asíncrono hacia sistemas satélites de planta externa (SIOM y SISEGO).

### 2.1 Premisas Operativas de Estado y Ciclo de Vida
* **Estado de Entrada de la PO:** La orden PO debe encontrarse **estrictamente en estado "Pre-aprobado"** (`estado_po = 2`).
* **Estado de Salida de la PO:** La orden PO transiciona de forma irreversible a estado **"Aprobado"** (`estado_po = 3`), quedando estampado de forma inmutable el código de Vale de Reserva de 7 dígitos numéricos (`RN-FIJ-023`).
* **Estado del ItemPlan Matriz:** El ItemPlan puede encontrarse en **cualquier estado operativo que no sea posterior a `"En Obra"`** (el estado `"En Aprobación"` no es obligatorio; al pasar a `"Pre-Liquidado"` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes). Tras la aprobación de la orden de materiales, si se encontraba en un estado previo transiciona a **"En Obra"** (`idEstadoPlan = 4`) (o a "Diseño Parcial" `10` si el subproyecto mantiene fases de ingeniería abiertas); si ya estaba en `"En Obra"`, se mantiene en dicho estado sin rechazar la operación.
* **Ciclo de Vida Oficial de la PO (Mano de Obra y Materiales):** Toda PO transiciona por los 8 estados oficiales del dominio: `Registrado`, `Pre-aprobado`, `Aprobado`, `Liquidado`, `Validado`, `Certificado`, `Pre-cancelado` y `Cancelado`.

### 2.2 Alcance de la Microhistoria `HU-FIJ-214`:
* **Dentro del Alcance:**
  * Recepción del evento confirmatorio desde el diálogo `mdlConfirmacionVr` (`HU-FIJ-213`) o petición batch M2M de `RPASAPUSER`.
  * Activación de spinner bloqueante (`spnProcesandoAprobacion`) para evitar clics concurrentes o solicitudes duplicadas.
  * Ejecución de validación de unicidad de Vale de Reserva para impedir colisiones o reasignaciones de un mismo código (`RN-GLO-001`).
  * Actualización atómica de la orden PO a estado "Aprobado" con su Vale de Reserva asignado.
  * Transición del ItemPlan matriz a estado "En Obra".
  * Sincronización de enlaces relacionales entre elementos PEP 2 y Grafos SAP (`RN-FIJ-005`).
  * Generación y despacho automático de la Orden de Servicio hacia SIOM si no existía previamente (`RN-FIJ-024`), y notificación a SISEGO.
  * Registro de auditoría inmutable en bitácora histórica identificando el controlador `'BANDEJA APROB'`, usuario de sesión y marca temporal (`RN-FIJ-025`).
  * Publicación de evento de dominio en Kafka (`fija.vr.capex_aprobado`).
  * Cierre limpio y automático de todas las ventanas modales abiertas, suprimiendo la reapertura o bucle anacrónico del sistema anterior.
  * Remoción reactiva instantánea de la fila aprobada de la grilla `/liqui` sin recargar la página completa.
  * Despliegue de notificación Toast de éxito definitivo: `"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."` (`MSG-FIJ-618`).
  * Visualización post-aprobación en la consola de Detalle Itemplan: tarjeta `MAT_FO` en estado "Aprobado" y fondo verde esmeralda (`#009688`).
  * Exhibición formal del Vale de Reserva de 7 dígitos en la columna `VALE DE RESERVA` de la pestaña `PRESUPUESTO` dentro del detalle de la orden.
* **Fuera del Alcance:**
  * La captura del código y validación de máscara de 7 dígitos (gobernada en `HU-FIJ-213`).
  * La liquidación técnica y económica final de la obra (gestionada en etapas posteriores de certificación).
  * La valorización y aprobación de órdenes de Mano de Obra (gestionadas en la bandeja OPEX `/liquiOpex` o flujos de MO).

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

La aprobación transaccional y asignación definitiva de VR en órdenes CAPEX está reservada exclusivamente a perfiles fiscalizadores de Telefónica del Perú (TDP) y al componente robótico RPA autorizado.

### 3.1 Perfiles Oficiales Autorizados (Permiso DB 11 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Responsabilidad en el Flujo | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Operador Principal (Gestor TDP) | `fija:capex:approve`, `fija:vr:assign` |
| `124` | `TERRITORIO_PEX_GESTOR` | Territorio e Ingeniería PEX | Gestor Territorial PEX | `fija:capex:approve`, `fija:vr:assign` |
| `150` | `TERRITORIO_PEX_CERTIFICADOR` | Territorio e Ingeniería PEX | Certificador PEX | `fija:capex:approve`, `fija:vr:assign` |
| `151` | `TERRITORIO_PEX_HFC_OPERACIONES` | Territorio e Ingeniería PEX | Operaciones HFC/FTTH | `fija:capex:approve`, `fija:vr:assign` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Soporte Especializado Zonal | `fija:capex:approve`, `fija:vr:assign` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Soporte Transversal Despliegue | `fija:capex:approve`, `fija:support:manage` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Super-Usuario Operativo TI | `fija:admin:soporte`, `fija:capex:approve` |
| `4` | `ADMINISTRADOR` | Administración y Seguridad | Gobierno Global y Auditoría | `fija:admin:global`, `fija:system:audit` |
| `RPA` | `RPASAPUSER` | Sistema Automatizado Robot | Procesamiento Batch Desatendido (M2M) | `fija:capex:approve`, `fija:system:rpa` |

### 3.2 Matriz de Segregación de Funciones (SoD)
* **Empresas Colaboradoras (EECC):** Bloqueo total (`SOD-FIJ-001`). Los contratistas no tienen atribuciones para aprobar órdenes ni imputar reservas presupuestales en SAP.

---

## 4. Diagrama de Navegación e Interacción Operativa

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo Confirmatorio desde Diálogo TO BE (HU-FIJ-213)"]
        A(["🟢 Inicio: Gestor presiona 'Si, Asignar VR'"]) --> B["Activa spinner bloqueante spnProcesandoAprobacion"]
        B --> C["Invoca transacción POST /api/v1/fija/capex/ordenes/{codigoPo}/asignar-vr"]
    end

    subgraph S2 ["2. Orquestación Transaccional en Backend"]
        C --> D{"¿Token JWT válido y Scope fija:capex:approve?"}
        D -- "No" --> E["🔴 403 Forbidden: Bloqueo de seguridad SOD-FIJ-001"]
        D -- "Sí" --> F{"¿Código VR ya registrado previamente?"}
        F -- "Sí" --> G["🔴 409 Conflict: Toast MSG-FIJ-611 'VR ya registrado'"]
        F -- "No" --> H["Transacción Atómica: PO -> Aprobado (3) + VR 7 dígitos"]
        H --> I["ItemPlan matriz -> En Obra (4)"]
        I --> J["Sincronización de enlaces PEP 2 y Grafo SAP"]
        J --> K["Despacho Orden de Servicio SIOM y notificación SISEGO"]
        K --> L["Registro inmutable en bitácora log_planobra_po ('BANDEJA APROB')"]
        L --> M["Publicación evento Kafka: fija.vr.capex_aprobado"]
    end

    subgraph S3 ["3. Cierre Limpio y Actualización Reactiva de UI"]
        M --> N["Backend responde 200 OK"]
        N --> O["Cierra automáticamente y definitivamente todos los modales"]
        O --> P["Remueve reactivamente la fila aprobada de la grilla /liqui"]
        P --> Q["Despliega Toast verde de éxito definitivo MSG-FIJ-618"]
        Q --> R(["🟢 Orden lista para auditoría en Detalle Itemplan"])
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

### 5.1 Catálogo de Elementos e Identificadores de Pantalla

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnConfirmarAsignacionVr` | Botón de Acción Confirmatoria | Sí | Ejecuta transacción de aprobación, dispara `onClick`. | Deshabilita control para evitar doble submit, despliega `spnProcesandoAprobacion` e invoca al backend. |
| `spnProcesandoAprobacion` | Spinner de Carga | No | Indicador visual de espera durante la transacción. | Overlay bloqueante que impide clics concurrentes en la pantalla. |
| `tstNotificacionExito` | Toast / Notificación Flotante | Sí | Despliega éxito consolidado TO BE. | Muestra `MSG-FIJ-618` con estilo de éxito durante 4 segundos. |
| `tstNotificacionError` | Toast / Notificación Flotante | No | Despliega alerta de colisión o error transaccional. | Muestra `MSG-FIJ-611` si el VR ya existe o `MSG-FIJ-ERR-010` si falla la transacción. |
| `tblAprobacionCapex` | Grilla DataTable Principal | Sí | Tabla de la bandeja `/liqui`. | Remueve reactivamente la fila de la orden aprobada sin recargar la página. |

### 5.2 Controles Post-Aprobación en Consola de Obra (Corroboración con Assets)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evidencia Visual | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `cardPoMatAprobada` | Tarjeta / Badge de Orden | Sí | Visualización de PO de Materiales en Detalle Itemplan (`assets/PO_MAT aprobada.png`). | Muta su estado a **`Aprobado`** y adopta fondo **verde esmeralda (`#009688`)**, contrastando con órdenes pendientes en color salmón (`#ff7875`). |
| `cardPoMoPendiente` | Tarjeta / Badge de Orden | Sí | Visualización de PO de Mano de Obra en Detalle Itemplan (`assets/PO_MAT aprobada.png`). | Presenta la orden de MO (`MO_FO`) en fondo salmón claro (`#ff7875`) si aún no ha completado su aprobación. |
| `tabPresupuestoPo` | Pestaña Interactiva | Sí | Tab presupuestal dentro del Detalle de la PO (`assets/VR adjunto a la PO.png`). | Activa la sección SAP donde se auditan los vínculos financieros de la orden. |
| `tblPresupuestoSap` | Grilla DataTable | Sí | Grilla de imputación presupuestal SAP. | Presenta las columnas `PEP1`, `PEP2`, `GRAFO`, `VALE DE RESERVA` y `MONTO`. |
| `colValeReserva` | Columna de Tabla | Sí | **Número de Vale de Reserva asignado** (`assets/VR adjunto a la PO.png`). | **Exhibe formalmente el número de VR de exactamente 7 dígitos numéricos (ej. `1232131`) asignado a la PO.** |
| `colMonto` | Columna de Tabla | Sí | Importe valorizado acumulado de la orden. | Exhibe el monto presupuestal en formato decimal (ej. `231.990`). |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** El código de Vale de Reserva, número de PO e Itemplan vinculados son inmutables durante y después de la aprobación. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** Exclusivo para operadores humanos autorizados de Integratel y robot RPA. Scope `fija:capex:approve`. Bloqueo a contratas (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-001` | Bloqueante | **Validación de Itemplan y Estado Operativo:** La aprobación solo procede sobre órdenes de materiales válidas en estado "Pre-aprobado" (`estado_po = 2`) pertenecientes a un ItemPlan en cualquier estado operativo no posterior a `"En Obra"` (el estado `"En Aprobación"` no es obligatorio; no confundir estado de PTR/PO con estado de ItemPlan). | N/A |
| `RN-FIJ-005` | Financiero | **Respaldo Presupuestal y Enlaces PEP 2 / Grafo:** La orden debe contar con elementos PEP 2 y Grafo SAP válidos para orquestar la imputación presupuestal. | N/A |
| `RN-FIJ-023` | Formato | **Formato y Longitud de Vale de Reserva:** El código de VR asignado debe cumplir con la máscara de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). | `MSG-FIJ-602` |
| `RN-FIJ-024` | Integración Satélite | **Integración Automática a SIOM:** Genera y despacha la Orden de Servicio hacia la API SIOM si no existe previamente, persistiendo la traza en bitácoras satélites. | `MSG-FIJ-615` |
| `RN-FIJ-025` | Auditoría | **Trazabilidad y Auditoría PO:** Inserción inmutable en bitácora histórica identificando el controlador `'BANDEJA APROB'`, usuario de sesión y marca temporal. | `MSG-FIJ-ERR-010` |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Despliegue |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-601` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente."* | Expiración o invalidez del token JWT al intentar ejecutar la transacción. |
| `MSG-FIJ-611` | Error / Conflicto | *"El vale de Reserva ya se encuentra registrado."* | Se despliega si el código de VR de 7 dígitos ya existe en otra orden del sistema. |
| `MSG-FIJ-615` | Advertencia Satélite | *"No se puede generar OS SIOM, la EECC no pertenece al mdf asignado."* | Desalineación territorial en la resolución del nodo central hacia la API de SIOM. |
| `MSG-FIJ-618` | Éxito Definitivo | *"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."* | Notificación Toast de éxito consolidado TO BE tras la aprobación atómica. |
| `MSG-FIJ-ERR-010` | Error Transaccional | *"Error al asociar Vale de Reserva. La transacción no se completó."* | Falla de persistencia en base de datos o interrupción transaccional. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-FIJ-214 @smoke @happy_path
Escenario: Aprobación transaccional exitosa de orden CAPEX con cierre limpio y remoción de fila
  Dado que el Gestor de Integratel ha confirmado la asignación del VR "0101013" para la orden "2026-881600267"
  Cuando el sistema ejecuta la transacción de aprobación en el backend
  Entonces verifica la unicidad y disponibilidad del código de Vale de Reserva
  Y actualiza la orden "2026-881600267" al estado "Aprobado" (código 3) asociando el VR "0101013"
  Y actualiza el ItemPlan matriz al estado "En Obra" (código 4)
  Y sincroniza las tablas relacionales de PEP 2 y Grafo
  Y orquesta el despacho de la Orden de Servicio a la API SIOM registrando la traza
  Y asienta el registro inmutable de auditoría en la bitácora con controlador "BANDEJA APROB"
  Y emite el evento de dominio a Kafka "fija.vr.capex_aprobado"
  Y en el frontend cierra automáticamente y de forma definitiva todos los modales abiertos
  Y presenta la notificación Toast de éxito "MSG-FIJ-618"
  Y remueve reactivamente la fila aprobada de la grilla "/liqui" sin recargar la página.

@HU-FIJ-214 @e2e @visualizacion_post_aprobacion
Escenario: Verificación de cambio de estado, color y visualización de Vale de Reserva en Detalle Itemplan y Detalle de PO
  Dado que la PO de materiales "2026-881600267" de la estación "FO" fue aprobada transaccionalmente con el Vale de Reserva "1232131"
  Cuando el usuario consulta el ItemPlan en la vista "Detalle Itemplan"
  Entonces la tarjeta de la orden de materiales "MAT_FO" se visualiza en estado "Aprobado"
  Y el fondo de la tarjeta muta al color verde esmeralda distintivo de aprobación (#009688)
  Y al hacer clic sobre la orden y acceder a la pestaña "PRESUPUESTO" en el modal de detalle
  Entonces la grilla presupuestal SAP presenta la fila correspondiente con PEP1 "P-0055-26-0048-00112", PEP2 "P-0055-26-0048-00112-001" y Grafo "400000764464"
  Y en la columna "VALE DE RESERVA" se visualiza formalmente el código de 7 dígitos "1232131"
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
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

### 9.1 Consola Detalle Itemplan: Orden MAT_FO Aprobada en Verde Esmeralda
En la consola de control de obra, tras la aprobación transaccional la tarjeta `MAT_FO` transmuta a estado **`Aprobado`** con color de fondo **verde esmeralda (`#009688`)**, contrastando con órdenes de mano de obra pendientes en tono salmón.

![PO MAT Aprobada](assets/PO_MAT%20aprobada.png)

### 9.2 Modal Detalle de la PO: Columna VALE DE RESERVA en Pestaña PRESUPUESTO
Al inspeccionar la orden aprobada en su modal de detalle, la pestaña **`PRESUPUESTO`** visualiza formalmente en la columna **`VALE DE RESERVA`** el número de 7 dígitos asignado (`1232131`), junto con su imputación a `PEP1`, `PEP2`, `GRAFO` y `MONTO`.

![VR Adjunto a la PO](assets/VR%20adjunto%20a%20la%20PO.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Generación inicial de la especificación funcional para la aprobación transaccional de órdenes CAPEX (`HU-FIJ-214`). Inclusión de orquestación transaccional ACID, transición de ItemPlan a "En Obra", despacho a SIOM/SISEGO, bitácora de auditoría, cierre limpio TO BE (`MSG-FIJ-618`), y corroboración visual con los assets `PO_MAT aprobada.png` y `VR adjunto a la PO.png`. |
