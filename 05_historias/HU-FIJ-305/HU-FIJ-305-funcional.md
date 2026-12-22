---
id: "HU-FIJ-305"
title: "Especificación Funcional: Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
  - "HU-FIJ-304"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-VAL-02"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-305 — Especificación Funcional: Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACION`  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-305.md](HU-FIJ-305.md) | [HU-FIJ-305-tecnica.md](HU-FIJ-305-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 16 perfiles operativos TDP del catálogo oficial, excluyendo Empresas Colaboradoras y perfiles de auditoría de solo lectura),
* **Quiero:** Accionar el botón de aprobación (`btnAceptarCotizacion`) en la columna `ACCIONES`, confirmar el diálogo de advertencia irreversible (`dlgConfirmarAprobacion` con los literales `"¿Está seguro de aprobar la Cotización?"` / `"Recuerde que una vez aceptada la cotización no se podrá revertir!"` y botones `Sí, aceptar!` / `Cancel`), ejecutar la validación presupuestal automática del subproyecto para la fase actual —en modalidad **CAPEX** (`proyecto`, `subproyecto`, `fase actual`, `PEP`, estaciones habilitadas, `MO`/`MAT` y saldo disponible) o en modalidad **OPEX** (`proyecto`, `subproyecto`, `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación`, `MO`/`MAT` y saldo disponible)—, bloquear la aprobación cuando falte PEP configurada (`MSG-FIJ-847`), la cuenta OPEX carezca de monto disponible o no exista saldo suficiente (`MSG-FIJ-846`), y en caso conforme generar automáticamente la **Solicitud de Creación de Orden de Compra (`CREACION OC`, estado `PENDIENTE`) tomando exclusivamente `MONTO MO`** (excluyendo `MAT`), mostrando la confirmación estandarizada TO-BE con el código `ITEM PLAN` y retirando inmediatamente el expediente de la grilla,
* **Para:** Asegurar un control presupuestal estricto CAPEX/OPEX antes de comprometer gasto en el circuito de compras SAP y garantizar que toda solicitud de creación de Orden de Compra se emita exclusivamente por Mano de Obra (`MONTO MO`) conforme a la normativa financiera transversal de Red Fija.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Una vez que el Gestor de Integratel (TDP) ubicó el expediente en `VALIDAR COTIZACION` (`HU-FIJ-042`) y revisó los sustentos documentales remitidos por la Empresa Colaboradora (`HU-FIJ-304`), la acción de aprobar representa el dictamen financiero vinculante e irreversible del ciclo de cotización. Antes de emitir la solicitud de compra hacia SAP ERP, el sistema verifica automáticamente que el monto de Mano de Obra sea positivo, que no exista un trámite previo de creación de OC y que el subproyecto disponga de respaldo presupuestal vigente para la fase actual en las bandejas administrativas de presupuesto CAPEX u OPEX.

* **Validación Presupuestal Diferenciada por Modalidad (Fase Actual):**
  * **Modalidad CAPEX:** Contrasta la configuración vigente para `proyecto`, `subproyecto`, `fase actual`, `PEP`, estaciones habilitadas y tipo (`MO`/`MAT`), verificando la existencia de una `PEP` configurada y la suficiencia de saldo disponible para cubrir `MONTO MO`. Si no existe una PEP configurada, bloquea la aprobación con `"No se encontró una pep configurada, verificar."` (`MSG-FIJ-847`); si la PEP carece de presupuesto suficiente, bloquea la aprobación con `"No tiene presupuesto, verificar."` (`MSG-FIJ-846`).
  * **Modalidad OPEX:** Contrasta la configuración vigente para `proyecto`, `subproyecto`, `CECO` (Centro de Costo), `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación` y tipo (`MO`/`MAT`), verificando monto disponible suficiente para cubrir `MONTO MO`. Si la cuenta OPEX carece de saldo disponible, bloquea la aprobación con `"Cuenta OPEX sin MONTO DISPONIBLE"` (`MSG-FIJ-846`).
* **Efecto Operativo Post-Aprobación:**
  * Genera automáticamente la **Solicitud de Creación de OC** (`TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`, con imputación `PEP 1` en CAPEX o combinación `CECO`/cuenta/`línea OPEX` en OPEX) tomando **exclusivamente `MONTO MO`**, verificable en `GESTION DE OBRA` → `LOG SOLICITUD OC`.
  * Retira inmediatamente el `ItemPlan` de la grilla de `VALIDAR COTIZACION`.
  * Refleja el estado **`APROBADO`** en `Consulta Cotización Red` (`HU-FIJ-039`) y asienta el evento **`APROBACIÓN DE COTIZACIÓN`** en `Historial de acciones`, preservando intactos **`USUARIO ENVIO`** y **`FECHA ENVIO`** de la Empresa Colaboradora.
* **Dentro del Alcance:**
  * Control de aprobación `btnAceptarCotizacion` en la columna `ACCIONES`, diálogo irreversible `dlgConfirmarAprobacion` (`btnConfirmarAceptar`, `btnCancelarAprobacion`), indicador de espera `spnProcesandoAprobacion`, diálogo de bloqueo presupuestal `dlgErrorPresupuesto`, diálogo de confirmación exitosa TO-BE `dlgOperacionExitosa` y notificaciones `tstNotificacionAlerta`.
  * Validación preventiva de `MONTO MO > 0.00` (`MSG-FIJ-843`) y unicidad de solicitud de creación de OC (`MSG-FIJ-844`).
  * Validación presupuestal automática CAPEX y OPEX para la fase actual (`RN-FIJ-002`).
  * Emisión automática de Solicitud de Creación de OC exclusivamente por `MONTO MO` (`RN-VAL-02`) y retiro reactivo del registro de la grilla (`RN-FIJ-001`).
  * Registro de trazabilidad en `Historial de acciones` conservando `USUARIO ENVIO` y `FECHA ENVIO` de la EECC (`RN-GLO-002`).
* **Fuera del Alcance:**
  * Los dictámenes de Devolución como rollback (`HU-FIJ-306`) y Rechazo con motivo obligatorio (`HU-FIJ-307`).
  * La consulta general de la grilla (`HU-FIJ-042`) y la descarga de evidencias `.zip` (`HU-FIJ-304`).
  * La validación manual directa de `PEP 2`/`GRAFO` o combinatorias OPEX del proyecto `MAYORISTA` (corresponde a `VALIDAR COTIZACIÓN MAYORISTA`, `HU-FIJ-308`).
  * La atención posterior de la solicitud `CREACION OC` en SAP ERP por GETEC o automatización RPA.

### 2.2 Matriz de Controles UI y Comportamiento de Pantalla

> **Estándar de Nomenclatura UI:** Los controles utilizan la convención corporativa de prefijos funcionales (`btn`, `dlg`, `spn`, `tst`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `btnAceptarCotizacion` | Botón de Fila (Columna `ACCIONES`) | Sí | Inicia el flujo de aprobación sobre el `ItemPlan` seleccionado (`onClick`). | Visible y habilitado únicamente para los perfiles TDP con permiso de escritura en validación. Abre `dlgConfirmarAprobacion`. |
| `dlgConfirmarAprobacion` | Diálogo Modal de Advertencia | Sí | Informa que la aprobación es irreversible antes de validar presupuesto y emitir la solicitud OC. | Literal AS-IS corroborado: título `"Está seguro de Aprobar la Cotizacion?"`, subtítulo `"Recuerde que una vez aceptada la cotizacion no podra revertir!"`. Normalización TO-BE con tildes y signos de apertura: `"¿Está seguro de aprobar la Cotización?"` / `"Recuerde que una vez aceptada la cotización no se podrá revertir!"`. |
| `btnConfirmarAceptar` | Botón de Confirmación del Modal | Sí | Rotulado AS-IS `"Si, aceptar!"` *(TO-BE: `"Sí, aceptar!"`)* (`onClick`). | Activa `spnProcesandoAprobacion`, bloquea reenvíos concurrentes, ejecuta validaciones de negocio y presupuesto CAPEX/OPEX y, de ser conforme, emite la solicitud `CREACION OC` por `MONTO MO` abriendo `dlgOperacionExitosa`; si existe bloqueo presupuestal abre `dlgErrorPresupuesto`. |
| `btnCancelarAprobacion` | Botón de Cancelación del Modal | Sí | Rotulado `"Cancel"` (`onClick`). | Cierra `dlgConfirmarAprobacion` sin ejecutar validación presupuestal, sin aprobar la cotización y conservando intacta la fila en la grilla. |
| `dlgErrorPresupuesto` | Diálogo Modal de Bloqueo Presupuestal | Condicional | Comunica imposibilidad de aprobar por ausencia de PEP o insuficiencia de saldo CAPEX/OPEX. | Título AS-IS: `"No se pudo aprobar la cotizacion!"` *(TO-BE: `"No se pudo aprobar la cotización!"`)*. Mensajes corroborados: CAPEX sin PEP -> `"No se encontró una pep configurada, verificar."` (`MSG-FIJ-847`); OPEX sin saldo -> `"Cuenta OPEX sin MONTO DISPONIBLE"` (`MSG-FIJ-846`); CAPEX sin saldo -> `"No tiene presupuesto, verificar."` (`MSG-FIJ-846`). Incluye `btnOkErrorPresupuesto` (`"OK"`). Mantiene la fila en la grilla. |
| `dlgOperacionExitosa` | Diálogo Modal de Éxito | Sí | Confirma aprobación y emisión automática de la solicitud `CREACION OC` (`MSG-FIJ-848`). | Literal AS-IS corroborado: título `"Operación éxitosa."`, subtítulo `"Se actualizo correctamente!"`. **Estandarización TO-BE:** título `"Operación Exitosa"`, cuerpo indicando explícitamente el código **`ITEM PLAN`** aprobado, el código de solicitud **`CREACION OC`** generada y el importe exclusivo de **`MONTO MO`**, con botón `btnOkExito` (`"OK"`). Al confirmar remueve inmediatamente la fila de la grilla. |
| `spnProcesandoAprobacion` | Indicador de Carga Modal | No | Señaliza procesamiento de validación presupuestal y emisión de solicitud OC. | Impide dobles clics o envíos duplicados durante la transacción. |
| `tstNotificacionAlerta` | Notificación Emergente (Toast) | No | Informa bloqueos de seguridad o precondiciones de negocio. | Despliega `MSG-FIJ-841` (sesión expirada), `MSG-FIJ-842` (acceso denegado), `MSG-FIJ-843` (`MONTO MO` en cero) o `MSG-FIJ-844` (solicitud OC duplicada). |

### 2.3 Regla Financiera Transversal: Exclusividad de `MONTO MO` en Solicitudes de OC

Al aprobarse una cotización, el importe de la **Solicitud de Creación de OC** corresponde **exclusivamente a `MONTO MO`**. El componente de Materiales (`MONTO MAT`) **nunca** se incluye en solicitudes de creación, anulación, certificación ni edición de Órdenes de Compra (OC):

| Escenario | `ITEM PLAN` / Caso | `MONTO MO` Cotizado | `MONTO MAT` Cotizado | `MONTO TOTAL` Cotizado | Importe Emitido en `CREACION OC` (`COSTO`) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Caso Real Corroborado (`LOG SOLICITUD OC`)** | `26-9995679546` (`COD SOLICITUD 2026-12-02141`, `CAPEX`, `PEP 1: P-0055-26-2011-00006`) | `55.20` | `13,895.59` | `13,950.79` | **`55.20`** *(Exclusivamente `MONTO MO`; `MAT` excluido)* |
| **Caso Ilustrativo 1** | Expediente estándar 1 | `100.00` | `2,000.00` | `2,100.00` | **`100.00`** *(Solo `MONTO MO`)* |
| **Caso Ilustrativo 2** | Expediente estándar 2 | `200.00` | `3,000.00` | `3,200.00` | **`200.00`** *(Solo `MONTO MO`)* |
| **Caso Ilustrativo 3** | Expediente estándar 3 | `300.00` | `4,000.00` | `4,300.00` | **`300.00`** *(Solo `MONTO MO`)* |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 16 Perfiles Operativos TDP SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `VALIDAR COTIZACION`, la facultad de ejecutar el dictamen irreversible de aprobación con compromiso presupuestal CAPEX/OPEX y emisión de solicitud `CREACION OC` está reservada **exclusivamente a los perfiles operativos internos de Integratel (TDP)** autorizados con el scope `fija:validar_cotizacion_red:write` (**0 perfiles EECC** y **excluyendo perfiles de auditoría de solo lectura**):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones en Aprobación |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones tras auditoría documental, gatillando validación CAPEX/OPEX y solicitud `CREACION OC`. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta aprobación irreversible de cotizaciones de despliegue de redes y valida disponibilidad presupuestal. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Dictamina aprobación sobre cotizaciones de red y dispara emisión de solicitud OC por `MONTO MO`. |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones de infraestructura vertical previa validación de saldo CAPEX/OPEX. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Autoriza cotizaciones territoriales confirmando imputación presupuestal de la fase actual. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Soporte operativo de validación presupuestal y aprobación de cotizaciones de ingeniería. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisión y dictamen resolutivo de aprobación económica dentro de su jefatura. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones de Planta Externa con control presupuestal automático. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Valida coherencia económica de `MONTO MO` y ejecuta aprobación para emisión de solicitud OC. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones operativas de Planta Externa / HFC en su ámbito. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones O&M en jurisdicción Centro Lima validando líneas OPEX o bolsas PEP. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones O&M en jurisdicción Nororiente validando disponibilidad presupuestal. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisión y dictamen de aprobación presupuestal en cartera O&M. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:validar_cotizacion_red:write` | Aprueba cotizaciones de proyectos de planificación, accesos y transporte. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_red:write` | Soporte transversal de validación y destrabe operativo de aprobaciones presupuestales. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:validar_cotizacion_red:write` *(bajo habilitación operativa controlada)* / `fija:admin:soporte` | Soporte técnico integral del módulo; ejecuta dictamen únicamente cuando se habilita scope de escritura bajo autorización de soporte. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusión Total de Empresas Colaboradoras (`RN-GLO-001`):** Quien formula y remite la cotización (Empresa Colaboradora — EECC en `REGISTRAR COTIZACION`) **nunca puede aprobarla**. Ningún perfil EECC tiene acceso al módulo ni al control `btnAceptarCotizacion`; cualquier intento directo recibe `MSG-FIJ-842`.
* **Separación entre Aprobación Operativa y Auditoría SoD:** El perfil **`SEGOPE_SOD_ANALISTA`** (`ID 161`, scope `fija:sod_validar_cotizacion:audit`) posee visibilidad de consulta y descarga documental para fiscalizar cumplimiento SoD, pero **permanece estrictamente impedido de aprobar cotizaciones o generar solicitudes de OC** (`btnAceptarCotizacion` no habilitado y bloqueado con `MSG-FIJ-842`).
* **Preservación Forense de Autoría Dual (`RN-GLO-002`):** El sistema mantiene diferenciados de forma inmutable al remitente de la propuesta (`USUARIO ENVIO` y `FECHA ENVIO` de la EECC) y al aprobador financiero (Gestor TDP autenticado en `APROBACIÓN DE COTIZACIÓN`), garantizando trazabilidad completa ante auditorías internas y externas.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica y Comportamiento Funcional | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo usuarios con sesión vigente, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_red:write` pueden aprobar cotizaciones. Cualquier cuenta EECC o de solo lectura es bloqueada con `MSG-FIJ-842`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Auditoría e Integridad de Trazabilidad | Registra de forma inmutable `APROBACIÓN DE COTIZACIÓN` en `Historial de acciones` consignando Gestor TDP, fecha/hora y código de solicitud OC, conservando exactos `USUARIO ENVIO` y `FECHA ENVIO` de la EECC. | Auditoría |
| `RN-FIJ-001` | Salida Inmediata de Grilla al Aprobar | Solo expedientes pendientes en `VALIDAR COTIZACION` (origen `Pre Registro`, excluyendo `MAYORISTA`) pueden aprobarse. Confirmada la aprobación, el `ItemPlan` desaparece inmediatamente de la grilla y figura como `APROBADO` en `Consulta Cotización Red`. | Transición |
| `RN-FIJ-002` | Validación Presupuestal CAPEX / OPEX en Fase Actual | **CAPEX:** valida `proyecto`, `subproyecto`, `fase actual`, `PEP`, estaciones habilitadas, tipo (`MO`/`MAT`) y saldo disponible (`MSG-FIJ-847` ante ausencia de PEP configurada; `MSG-FIJ-846` ante saldo insuficiente). **OPEX:** valida `proyecto`, `subproyecto`, `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación`, tipo (`MO`/`MAT`) y monto disponible (`MSG-FIJ-846`: `"Cuenta OPEX sin MONTO DISPONIBLE"`). | Bloqueante / Financiero |
| `RN-VAL-02` | Solicitud de Creación de OC Exclusivamente por `MONTO MO` | Superado el control presupuestal, emite automáticamente la Solicitud de Creación de OC (`CREACION OC`, estado `PENDIENTE`) tomando **exclusivamente `MONTO MO`**. El componente **`MAT` nunca se contabiliza** en creación, anulación, certificación ni edición de OC. Exige `MONTO MO > 0.00` (`MSG-FIJ-843`) y ausencia de solicitud previa (`MSG-FIJ-844`). | Transaccional / Financiero |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial AS-IS Corroborado | Estandarización TO-BE / Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha expirado, ingrese nuevamente!!"` | Expiración de sesión al confirmar aprobación; detiene procesamiento y redirige a autenticación. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."` | Intento de aprobación por usuario EECC o perfil sin permiso de escritura (`fija:validar_cotizacion_red:write`). |
| `MSG-FIJ-843` | Validación | `"El monto de la Mano de Obra no puede Ser 0."` | Bloqueo inmediato cuando el expediente registra `MONTO MO` igual o menor a `0.00`. |
| `MSG-FIJ-844` | Bloqueante | `"El ItemPlan ya cuenta con una solicitud de creación de OC."` | Impide emisión duplicada cuando ya existe una solicitud `CREACION OC` para el `ItemPlan`. |
| `MSG-FIJ-846` | Presupuestal | Título: `"No se pudo aprobar la cotizacion!"` — OPEX: `"Cuenta OPEX sin MONTO DISPONIBLE"` / CAPEX: `"No tiene presupuesto, verificar."` | Bloqueo por saldo insuficiente en cuenta OPEX o bolsa PEP CAPEX para cubrir `MONTO MO` en la fase actual. Conserva la fila en la grilla. |
| `MSG-FIJ-847` | Presupuestal | Título: `"No se pudo aprobar la cotizacion!"` — Cuerpo: `"No se encontró una pep configurada, verificar."` | Bloqueo CAPEX cuando el subproyecto carece de una `PEP` configurada para la fase actual. Conserva la fila en la grilla. |
| `MSG-FIJ-848` | Éxito | Título: `"Operación éxitosa."` — Cuerpo: `"Se actualizo correctamente!"` | **TO-BE Obligatorio:** Corregir ortografía a `"Operación Exitosa"` e incluir explícitamente el código **`ITEM PLAN`** aprobado, el código de la solicitud **`CREACION OC`** generada y el importe exclusivo por **`MONTO MO`**. Retira la fila de la grilla. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Aprobación y Confirmación Irreversible"]
        A(["🟢 Inicio: Gestor TDP audita expediente en VALIDAR COTIZACION"]) --> B["Accionar btnAceptarCotizacion en columna ACCIONES"]
        B --> C["Desplegar dlgConfirmarAprobacion: advertencia de irreversibilidad"]
        C --> D{"¿Gestor TDP pulsa btnConfirmarAceptar (Sí, aceptar!)?"}
        D -- "No (Cancel)" --> C1(["🔴 Fin: Diálogo cerrado y fila intacta en grilla"])
    end

    subgraph S2 ["2. Validaciones de Seguridad, Precondiciones y Presupuesto CAPEX / OPEX"]
        D -- "Sí" --> E["Activar spnProcesandoAprobacion y validar sesión y scope TDP"]
        E --> F{"¿Sesión activa y perfil TDP con permiso de escritura?"}
        F -- "No" --> F1(["🔴 Fin: Bloqueo MSG-FIJ-841 o MSG-FIJ-842"])
        F -- "Sí" --> G{"¿MONTO MO > 0.00 y sin solicitud CREACION OC previa?"}
        G -- "No" --> G1(["🔴 Fin: Bloqueo MSG-FIJ-843 o MSG-FIJ-844"])
        G -- "Sí" --> H{"¿Modalidad presupuestal del subproyecto (Fase Actual)?"}

        H -- "CAPEX" --> I{"¿Existe PEP configurada (proyecto, subproyecto, fase, estaciones, MO/MAT)?"}
        I -- "No" --> I1["Mostrar dlgErrorPresupuesto: MSG-FIJ-847 (Sin PEP configurada)"]
        I -- "Sí" --> J{"¿PEP cuenta con saldo disponible >= MONTO MO?"}
        J -- "No" --> J1["Mostrar dlgErrorPresupuesto: MSG-FIJ-846 (Sin presupuesto)"]

        H -- "OPEX" --> K{"¿Cuenta OPEX activa y con saldo >= MONTO MO (CECO, cuenta, área funcional, línea OPEX, fase, estación)?"}
        K -- "No" --> K1["Mostrar dlgErrorPresupuesto: MSG-FIJ-846 (Cuenta OPEX sin MONTO DISPONIBLE)"]
    end

    subgraph S3 ["3. Emisión de Solicitud OC por MONTO MO y Cierre"]
        J -- "Sí" --> L["Generar Solicitud CREACION OC (estado PENDIENTE) EXCLUSIVAMENTE por MONTO MO (MAT excluido)"]
        K -- "Sí" --> L
        L --> M["Asentar APROBACIÓN DE COTIZACIÓN en Historial preservando USUARIO ENVIO y FECHA ENVIO EECC"]
        M --> N["Mostrar dlgOperacionExitosa TO-BE con ITEM PLAN y código CREACION OC (MSG-FIJ-848)"]
        N --> O["Retirar inmediatamente el ItemPlan de la grilla VALIDAR COTIZACION"]
        O --> P(["🔴 Fin: Cotización Aprobada y Solicitud OC en flujo de compras"])
    end

    I1 --> Q(["🔴 Fin: Aprobación bloqueada y fila preservada en grilla"])
    J1 --> Q
    K1 --> Q
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial en Grilla:** Cada fila pendiente en `VALIDAR COTIZACION` presenta en la columna `ACCIONES` el control `btnAceptarCotizacion` (junto con los controles de devolución y rechazo), habilitado únicamente para los perfiles TDP con permiso de escritura.
* **Estado Confirmación Irreversible (`dlgConfirmarAprobacion`):** Al accionar `btnAceptarCotizacion` se despliega un diálogo modal centrado que muestra un ícono de advertencia, el título normalizado `"¿Está seguro de aprobar la Cotización?"`, el mensaje `"Recuerde que una vez aceptada la cotización no se podrá revertir!"` y las opciones `btnConfirmarAceptar` (`"Sí, aceptar!"`) y `btnCancelarAprobacion` (`"Cancel"`).
* **Estado Procesando (`spnProcesandoAprobacion`):** Al confirmar `"Sí, aceptar!"`, los botones del modal se deshabilitan y se muestra el indicador de progreso para prevenir envíos duplicados mientras el sistema verifica precondiciones, presupuesto CAPEX/OPEX y genera la solicitud de creación de OC.
* **Estado Bloqueo Presupuestal (`dlgErrorPresupuesto`):** Si el subproyecto carece de PEP configurada (`MSG-FIJ-847`), la cuenta OPEX no cuenta con monto disponible o el saldo CAPEX resulta insuficiente (`MSG-FIJ-846`), se muestra un diálogo de advertencia con el título `"No se pudo aprobar la cotización!"`, el motivo exacto del bloqueo y el botón `"OK"`. Al cerrarlo, el expediente permanece intacto en la grilla en estado pendiente.
* **Estado Confirmación Exitosa (`dlgOperacionExitosa`):** Superado el control presupuestal, se despliega el diálogo de confirmación con título `"Operación Exitosa"`, indicando explícitamente el código **`ITEM PLAN`** aprobado, el código correlativo de la solicitud **`CREACION OC`** generada y el monto comprometido correspondiente exclusivamente a **`MONTO MO`**, junto con el botón `"OK"`. Al confirmar, la fila se elimina reactivamente de la grilla sin perder los filtros vigentes.
* **Estado Bloqueo de Precondición o Seguridad (`tstNotificacionAlerta`):** Si el expediente tiene `MONTO MO` en cero (`MSG-FIJ-843`), cuenta con solicitud previa (`MSG-FIJ-844`), la sesión expiró (`MSG-FIJ-841`) o el usuario carece de permisos TDP (`MSG-FIJ-842`), se despliega una notificación emergente controlada sin modificar la cotización.

---

## 7. Escenarios Operativos de Referencia

1. **Aprobación Exitosa CAPEX y Emisión de `CREACION OC` Exclusivamente por `MONTO MO` (Caso Real Corroborado):** El Gestor TDP revisa el `ItemPlan` `26-9995679546` (`MONTO MO = 55.20`, `MONTO MAT = 13,895.59`, `MONTO TOTAL = 13,950.79`, enviado por `CGUTIERREZ4` el `19/12/2026`), pulsa `btnAceptarCotizacion` y confirma `"Sí, aceptar!"`. Validada la disponibilidad presupuestal en `PEP 1 = P-0055-26-2011-00006` (`CAPEX`), el sistema genera automáticamente la solicitud `COD SOLICITUD = 2026-12-02141` (`TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`, `COSTO = 55.20`, excluyendo completamente los `13,895.59` de `MAT`), presenta `dlgOperacionExitosa` con el código `26-9995679546` y la solicitud `2026-12-02141`, retira la fila de la grilla y asienta `APROBACIÓN DE COTIZACIÓN` en `Historial de acciones` preservando `CGUTIERREZ4` y `19/12/2026`.
2. **Bloqueo Presupuestal CAPEX por Ausencia de PEP Configurada:** El Gestor TDP intenta aprobar el `ItemPlan` `25-1112420249` (`PLAN MONETIZACION 2025`, `MONTO MO = 1,006.87`, `MONTO MAT = 56.40`) cuyo subproyecto no tiene una PEP configurada para la fase actual. Al pulsar `"Sí, aceptar!"`, el sistema interrumpe la aprobación y despliega `dlgErrorPresupuesto` con `"No se pudo aprobar la cotizacion!"` y `"No se encontró una pep configurada, verificar."` (`MSG-FIJ-847`), manteniendo el expediente en la grilla.
3. **Bloqueo Presupuestal OPEX por Cuenta Sin Monto Disponible:** Sobre un expediente OPEX (`26-9995679546` bajo configuración OPEX sin saldo en la fase actual), el Gestor TDP confirma `"Sí, aceptar!"`; el sistema bloquea la operación mostrando `"No se pudo aprobar la cotizacion!"` y `"Cuenta OPEX sin MONTO DISPONIBLE"` (`MSG-FIJ-846`), preservando la fila en bandeja.
4. **Bloqueo por `MONTO MO` en Cero o Solicitud Duplicada:** Si una cotización registra `MONTO MO = 0.00` o ya cuenta con una solicitud `CREACION OC` generada previamente, el sistema bloquea la aprobación con `MSG-FIJ-843` o `MSG-FIJ-844` sin emitir ninguna solicitud adicional.
5. **Cancelación de la Advertencia Irreversible:** El Gestor TDP abre `dlgConfirmarAprobacion` y pulsa `"Cancel"`; el modal se cierra sin ejecutar validación presupuestal ni alterar el estado de la cotización.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-305 @cotizacion @validar_cotizacion_red
Característica: Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO
  Como Gestor de Integratel (TDP) autorizado en VALIDAR COTIZACION
  Quiero aprobar la cotización previa validación presupuestal CAPEX/OPEX para la fase actual
  Para comprometer únicamente el gasto autorizado y emitir la solicitud de creación de OC exclusivamente por MONTO MO

  @smoke @happy_path
  Escenario: Aprobación exitosa con presupuesto CAPEX u OPEX disponible y generación de CREACION OC solo por MONTO MO
    Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION" con "MONTO MO" igual a 200.00, "MONTO MAT" igual a 3,000.00 y presupuesto CAPEX u OPEX disponible para la fase actual
    Cuando acciona "btnAceptarCotizacion", revisa "¿Está seguro de aprobar la Cotización?" en "dlgConfirmarAprobacion" y pulsa "btnConfirmarAceptar" ("Sí, aceptar!")
    Entonces el sistema valida la disponibilidad presupuestal y genera automáticamente la Solicitud de Creación de OC ("CREACION OC", estado "PENDIENTE") exclusivamente por 200.00 excluyendo totalmente los 3,000.00 de MAT
    Y despliega "dlgOperacionExitosa" ("MSG-FIJ-848") indicando el código de ItemPlan, la confirmación de aprobación y el código de la solicitud de creación de OC generada (TO-BE)
    Y retira inmediatamente el ItemPlan de la grilla dejándolo en estado "APROBADO" en "Consulta Cotización Red" con "USUARIO ENVIO" y "FECHA ENVIO" originales de la EECC intactos.

  @negative @validation
  Escenario: Bloqueo de aprobación cuando MONTO MO es cero o ya existe una solicitud de creación de OC previa
    Dado que un ItemPlan presenta "MONTO MO" igual a 0.00
    Cuando el Gestor TDP confirma "Sí, aceptar!" en "dlgConfirmarAprobacion"
    Entonces el sistema rechaza la aprobación desplegando "MSG-FIJ-843" sin generar ninguna solicitud de OC
    Y si el ItemPlan ya cuenta con una solicitud de creación de OC previa, rechaza la aprobación desplegando "MSG-FIJ-844".

  @negative @business_rule
  Escenario: Bloqueo presupuestal CAPEX sin PEP configurada u OPEX sin monto disponible en fase actual
    Dado que un ItemPlan CAPEX pertenece a un subproyecto sin PEP configurada para la fase actual
    Cuando el Gestor TDP confirma "Sí, aceptar!" en "dlgConfirmarAprobacion"
    Entonces el sistema bloquea la aprobación y muestra "dlgErrorPresupuesto" con título "No se pudo aprobar la cotizacion!" y mensaje "No se encontró una pep configurada, verificar." ("MSG-FIJ-847")
    Y si corresponde a un subproyecto OPEX cuya cuenta carece de saldo disponible muestra "Cuenta OPEX sin MONTO DISPONIBLE" ("MSG-FIJ-846") preservando el registro en la grilla.

  @negative @security
  Escenario: Bloqueo de aprobación a perfiles EECC o perfiles TDP sin permiso de escritura
    Dado que un usuario de Empresa Colaboradora (EECC) o un perfil TDP de auditoría de solo lectura intenta aprobar una cotización
    Cuando solicita ejecutar la acción de aprobación
    Entonces el sistema deniega la operación desplegando "MSG-FIJ-842" sin validar presupuesto ni emitir solicitud de OC.

  @alternative @cancel
  Escenario: Cancelación del diálogo irreversible sin validar presupuesto ni aprobar
    Dado que el Gestor TDP abrió "dlgConfirmarAprobacion" para un ItemPlan pendiente
    Cuando pulsa "btnCancelarAprobacion" ("Cancel")
    Entonces el diálogo se cierra sin invocar validación presupuestal, sin aprobar la cotización, sin emitir solicitud de OC y manteniendo el ItemPlan en la grilla.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Diálogo de Validación Irreversible (`dlgConfirmarAprobacion`)
![Diálogo de Validación Irreversible en VALIDAR COTIZACION](assets/Mensaje%20de%20validaci%C3%B3n.png)

### 9.2 Bloqueo Presupuestal CAPEX — Ausencia de PEP Configurada (`MSG-FIJ-847`)
![Bloqueo Presupuestal CAPEX Sin PEP Configurada](assets/Mensaje%20de%20error%20capex.png)

### 9.3 Bloqueo Presupuestal OPEX — Cuenta OPEX Sin Monto Disponible (`MSG-FIJ-846`)
![Bloqueo Presupuestal OPEX Sin Monto Disponible](assets/Mensaje%20de%20error%20opex.png)

### 9.4 Confirmación de Aprobación Exitosa (`dlgOperacionExitosa` — `MSG-FIJ-848`)
![Confirmación de Aprobación Exitosa en VALIDAR COTIZACION](assets/Mensaje%20de%20confirmaci%C3%B3n.png)

### 9.5 Verificación Real de Solicitud `CREACION OC` Exclusivamente por `MONTO MO` en `GESTION DE OBRA`
![Verificación Real de Solicitud OC en GESTION DE OBRA](assets/Generaci%C3%B3n%20de%20solicitud%20-%20Gesti%C3%B3n%20de%20obra.png)

* **Hallazgos Corroborados en las 5 Capturas Reales:**
  * **Confirmación irreversible:** Título literal AS-IS `"Está seguro de Aprobar la Cotizacion?"`, advertencia `"Recuerde que una vez aceptada la cotizacion no podra revertir!"` y controles `"Si, aceptar!"` y `"Cancel"`.
  * **Bloqueos presupuestales diferenciados:** Título `"No se pudo aprobar la cotizacion!"` con mensaje CAPEX `"No se encontró una pep configurada, verificar."` y mensaje OPEX `"Cuenta OPEX sin MONTO DISPONIBLE"`, ambos con botón `"OK"` y preservando el registro en grilla.
  * **Confirmación de éxito AS-IS vs. TO-BE:** El AS-IS exhibe `"Operación éxitosa."` / `"Se actualizo correctamente!"`; el TO-BE exige corregir la ortografía a `"Operación Exitosa"` y detallar el código `ITEM PLAN`, la confirmación de aprobación y la solicitud `CREACION OC` emitida por `MONTO MO`.
  * **Prueba fehaciente de exclusividad `MONTO MO`:** En `GESTION DE OBRA` → `LOG SOLICITUD OC`, el `ItemPlan` `26-9995679546` (cotizado con `MONTO MO = 55.20` y `MONTO MAT = 13,895.59`) generó `COD SOLICITUD = 2026-12-02141`, `TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`, `COSTO = 55.2`, `TIPO = CAPEX` y `PEP 1 = P-0055-26-2011-00006`, confirmando la exclusión total del componente de materiales (`MAT`).

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:**
  * `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC / ABAC).
  * `HU-FIJ-042` (Consulta exclusiva TDP, 4 filtros en cascada y grilla de 14 columnas en `VALIDAR COTIZACION`).
  * `HU-FIJ-304` (Revisión y descarga en `.zip` de evidencias adjuntas desde la columna `EVIDENCIA`).
* **Historias Relacionadas (Hermanas y Downstream):**
  * Hermanas de dictamen en `VALIDAR COTIZACION`: `HU-FIJ-306` (Devolución a EECC) y `HU-FIJ-307` (Rechazo de cotización).
  * Seguimiento e Historial: `HU-FIJ-039` / `HU-FIJ-299` (`Consulta Cotización Red` e `Historial de acciones`).
  * Alcance separado Mayorista: `HU-FIJ-308` (`VALIDAR COTIZACIÓN MAYORISTA`).
* **Flujos de Proceso:** [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md) y [subflujo_03_aprobacion_cotizacion_emision_oc_sap.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Exclusividad TDP documentada con los 16 perfiles operativos TDP SSOT, excluyendo EECC y auditoría SoD de solo lectura (`RN-GLO-001`).
- [x] Validación presupuestal dual CAPEX (`PEP` + saldo + fase + estaciones + `MO/MAT`) y OPEX (`CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación`, `MO/MAT`) especificada (`RN-FIJ-002`).
- [x] Regla transversal de generación de solicitud `CREACION OC` exclusivamente por `MONTO MO` (excluyendo `MAT`) corroborada con captura real de `LOG SOLICITUD OC` (`RN-VAL-02`).
- [x] Cero referencias a entidades físicas de persistencia, implementación de base de datos, código legacy ni detalles estéticos de interfaz.
- [x] Cero rutas absolutas; las 5 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-305` basada en `HU-FIJ-305-input.md`, flujo `FL-FIJ-RT-VALCOTI` y las 5 evidencias visuales corroboradas. |
