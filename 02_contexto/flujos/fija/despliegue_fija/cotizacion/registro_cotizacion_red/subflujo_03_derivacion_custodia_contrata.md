---
flow_id: "FL-FIJ-SUB-040-03-DERIVACION-CUSTODIA-CONTRATA"
name: "Sub-Flujo de Derivación Manual y Transferencia de Custodia a la Contrata"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/sendToEC"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
child_stories:
  - "HU-FIJ-040-03"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-COT-02"
  - "RN-COT-05"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-040-03"
legacy_trace:
  route: "/sendToEC"
  controller: "C_registrar_cotizacion"
  method: "index"
  permission_db_id: 114
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_registrar_cotizacion"]
---

# Sub-Flujo de Derivación Manual y Transferencia de Custodia a la Contrata (`/sendToEC`)

> **Identificador del Flujo:** `FL-FIJ-SUB-040-03-DERIVACION-CUSTODIA-CONTRATA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso ID:** `114` (`REGISTRO DE COTIZACION RED`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/sendToEC`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-registro_cotizacion_red.md`](../cotizacion-registro_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-040-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-COT-02`, `RN-COT-05`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el mecanismo operativo y la conmutación transaccional mediante la cual un Gestor de Obra de Telefónica (Integratel TDP) transfiere formalmente la custodia y potestad de formulación económica de una obra de Red Fija a la Empresa Colaboradora contratista (EECC). 

Este proceso detalla cómo el sistema evalúa la parametrización territorial de la obra (Central, Zonal y Contrata asignada), ejecuta la confirmación mediante diálogo de advertencia de bloqueo operativo, muta la bandera transaccional de responsabilidad hacia la contrata, bloquea la captura en la consola de Telefónica y disponibiliza la obra en la bandeja de la empresa colaboradora para el inicio de sus plazos contractuales (SLA).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Disparo de Derivación (`ENVIAR EECC`)** | **A / R** | I | **S** (Evalúa existencia de Central y abre modal correspondiente) |
| **2. Asignación Territorial Previa (Si Aplica)** | **A / R** | I | **S** (Registra Central, Zonal y EECC mediante `/updCentral`) |
| **3. Confirmación de Transferencia con Advertencia** | **A / R** | I | **S** (Despliega advertencia de bloqueo operativo temporal) |
| **4. Conmutación Transaccional de Custodia** | I | **A / R** | **S** (Asigna `responsable = 2` y asienta bitácora en `log_cotizacion`) |
| **5. Bloqueo en TDP y Habilitación en Bandeja EECC** | I | **A / R** | **S** (Reemplaza botones por 'EECC' en TDP y activa edición en EECC) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Gestor TDP con sesión activa y Permiso DB `114`.
2. **Subproyecto No Auto-Derivado:** Obras cuya tipología permita formulación directa por Telefónica o derivación voluntaria hacia la contrata.
3. **Estado de Plan:** Expediente en estado inicial `Pre Registro` (estado Pre-Registro [ID: 1]) y bajo custodia activa de Telefónica (`responsable = 1`).

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Verificación de Central Operativa y Contrata Asignada
1. El Gestor TDP localiza la cotización en la grilla `/reCoti` y acciona el botón de la columna `ENVIAR EECC` (`<i class="zmdi zmdi-mail-reply"></i>`).
2. El sistema analiza los atributos del registro (`data-idCen` y `data-itemplan`):
   - **Caso A (Obra Sin Central Asignada):** Si el identificador de Central se encuentra vacío (`idCentral == ''`), el sistema no transfiere directamente. En su lugar, despliega el diálogo modal `#modalSelectEECC` (*"Seleccione Central"*). El gestor debe seleccionar la Central (`#selectCentral`), que al conmutar carga en cascada la Zonal (`#selectZonal`) y la Empresa Colaboradora (`#selectEmpresaColab`). Al pulsar *"Guardar"*, el sistema invoca `/updCentral` actualizando la estructura de la obra en `planobra` y registrando el evento de auditoría `"Central actualizada. Central: X, Zonal: Y, EECC: Z"`.
   - **Caso B (Obra Con Central Asignada):** Si la obra ya cuenta con Central (`idCentral != ''`), el sistema avanza de inmediato a la confirmación de envío.

### 3.2 Confirmación de Bloqueo Operativo (Poka-Yoke)
1. El sistema despliega el cuadro de diálogo de advertencia operativa SweetAlert:
   - **Título:** *"¿Está seguro de enviar la Cotización a la contrata?"*
   - **Mensaje de Negocio:** *"Recuerde que luego tendrá que esperar que la contrata cargue la información!"*
   - **Opciones:** *"Si, enviar!"* (Confirmar) o *"Cancelar"*.
2. Si el gestor cancela, la obra permanece inalterada bajo custodia de Telefónica.

### 3.3 Mecanismo Transaccional de Envío a la Contrata
Al confirmar el envío (`"Si, enviar!"`), el sistema ejecuta la transferencia siguiendo una estricta secuencia atómica:
1. El cliente envía la solicitud al endpoint `/sendToEC` (`C_registrar_cotizacion -> sendToEECC`) con el código de obra (`itemplan`).
2. El modelo de datos (`M_registrar_cotizacion -> sendCotiToEECC`) ejecuta una transacción atómica sobre la tabla `planobra_cotizacion`:
   - **Mutación de Custodia:** Actualiza el campo determinante de gobernanza operativa:
     $$	ext{responsable} = 2 \quad (	ext{donde } 1 = 	ext{TDP/Telefónica}, \; 2 = 	ext{EECC/Contrata})$$
3. El sistema de trazabilidad (`m_log_cotizacion -> insertLog`) asienta de forma inmutable dos eventos en la bitácora:
   - Registro técnico de actualización de partida presupuestal (Acción ID 4).
   - Asiento formal de cambio de custodia (Acción ID 2): `"Se cambio la cotizacion a EECC."`, vinculando el usuario autenticado de Telefónica, la fecha y la marca temporal.
4. Se confirma la transacción en base de datos.

### 3.4 Conmutación Inmediata de Consola y Visibilidad por Perfil
El backend recompila la grilla (`getHtmlCotizacionRed`) y aplica la segregación de gobernanza:
1. **Impacto en la Sesión del Gestor TDP (`responsable = 1`):**
   - El sistema detecta que el responsable actual de la obra es la contrata (`$row->responsable == 2`).
   - En la columna `ACCIÓN`, sustituye el icono interactivo de lápiz por la etiqueta textual estática **`EECC`**, impidiendo cualquier carga o modificación de importes desde Telefónica.
   - En la columna `ENVIAR`, sustituye el control de despacho por la etiqueta textual estática **`EECC`**.
   - El botón de la columna `ENVIAR EECC` desaparece de la vista.
   - El expediente queda en modo de solo lectura para el personal interno.
2. **Impacto en la Sesión de la Empresa Colaboradora (`eeccSession` de la contrata):**
   - Al ingresar a `/reCoti`, el filtro de sesión de la contrata incluye la obra adjudicada.
   - El sistema detecta coincidencia de perfil (`responsable == 2`), por lo que habilita el botón interactivo de lápiz en la columna `ACCIÓN`.
   - La obra se muestra con situación operativa `SIN EVIDENCIA`, lista para que los ingenieros de la contrata capturen partidas MO/MAT y carguen sus sustentos técnicos.
   - Se activa el contador formal de tiempos de atención y SLA para la entrega de la cotización.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Derivación de Obra a Contrata]) --> ClicDerivar["Gestor TDP Pulsa Botón en Columna ENVIAR EECC"]
    ClicDerivar --> EvaluarCentral{"¿La Obra Tiene Central Operativa Asignada?"}
    
    EvaluarCentral -- "No (Sin Central)" --> ModalCentral["Abrir Diálogo Modal Seleccione Central (#modalSelectEECC)"]
    ModalCentral --> SeleccionarDatos["Seleccionar Central, Zonal y Empresa Colaboradora"]
    SeleccionarDatos --> GuardarCentral["Guardar Asignación Territorial y Asentar Auditoría (/updCentral)"]
    GuardarCentral --> ConfirmarEnvio
    
    EvaluarCentral -- "Sí (Con Central)" --> ConfirmarEnvio["Desplegar Diálogo de Advertencia: Espera Requerida"]
    
    ConfirmarEnvio --> DecisionGestor{"¿Confirma Envío Formal a la Contrata?"}
    DecisionGestor -- "Cancelar" --> CancelarOperacion["Cerrar Diálogo y Preservar Custodia en Telefónica"]
    CancelarOperacion --> FinCancelado([🔴 Fin: Obra Retenida en TDP])
    
    DecisionGestor -- "Sí, enviar!" --> EjecutarTransferencia["Procesar Transferencia de Custodia (/sendToEC)"]
    EjecutarTransferencia --> MutarResponsable["Actualizar planobra_cotizacion: responsable = 2 (EECC)"]
    MutarResponsable --> AsentarBitacora["Registrar en Bitácora: Se cambio la cotizacion a EECC"]
    
    AsentarBitacora --> ActualizarVistas["Recompilar Grilla Operativa por Perfil"]
    ActualizarVistas --> BloqueoTDP["En Consola TDP: Reemplazar Botones por Etiqueta 'EECC'"]
    ActualizarVistas --> HabilitarContrata["En Consola EECC: Habilitar Captura de Costos y Evidencias"]
    
    BloqueoTDP --> FinExito([🔴 Fin: Custodia Transferida a la Contrata EECC])
    HabilitarContrata --> FinExito
```

### 4.2 Diagrama de Secuencia E2E de Transferencia de Custodia
```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP)
    participant UI as Consola Web (/reCoti)
    participant ModalCen as Modal Asignación Central
    participant Backend as Controlador C_registrar_cotizacion
    participant DB as Modelo M_registrar_cotizacion
    actor EECC as Contrata Asignada

    TDP->>UI: Clic en botón ENVIAR EECC
    alt Obra sin Central asignada
        UI->>ModalCen: Despliega modal #modalSelectEECC
        TDP->>ModalCen: Selecciona Central, Zonal y Contrata EECC
        ModalCen->>Backend: Envía asignación territorial a /updCentral
        Backend->>DB: Actualiza Central, Zonal y EECC en planobra
        Backend->>DB: Asienta auditoría de actualización de Central
        Backend-->>UI: Confirma asignación territorial
    end

    UI->>TDP: Despliega advertencia SweetAlert de espera requerida
    TDP->>UI: Confirma "Si, enviar!"
    
    UI->>Backend: Transmite transferencia a /sendToEC con código de obra
    Backend->>DB: Ejecuta sendCotiToEECC(itemplan)
    DB->>DB: Inicia transacción atómica
    DB->>DB: Actualiza planobra_cotizacion con responsable = 2 (EECC)
    DB->>DB: Inserta asiento en log_cotizacion: "Se cambio la cotizacion a EECC."
    DB->>DB: Confirma transacción atómica
    DB-->>Backend: Confirma mutación de custodia
    
    Backend->>Backend: Recompila grilla aplicando reglas de perfil (getHtmlCotizacionRed)
    Backend-->>UI: Retorna grilla actualizada
    
    UI->>UI: En vista TDP: Muestra etiqueta inmutable 'EECC' y suprime botones
    UI->>TDP: Notifica: "Operación Exitosa. Se actualizo correctamente!"
    
    EECC->>UI: Ingresa a /reCoti bajo su propia sesión de contrata
    UI->>EECC: Despliega la obra con botón de edición habilitado para costeo
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición AJAX POST | `/sendToEC` | Envío de código de obra para delegación formal a contrata |
| **Modal Territorial** | Formulario AJAX | `/updCentral` | Asignación previa de Central, Zonal y EECC en obras sin demarcación |
| **Controlador** | PHP CodeIgniter | `C_registrar_cotizacion -> sendToEECC` | Coordinación de gobernanza, log y recompilación de grilla |
| **Modelo Transaccional** | Motor Relacional | `M_registrar_cotizacion -> sendCotiToEECC` | Mutación de campo `responsable = 2` en `planobra_cotizacion` |
| **Modelo de Auditoría** | Motor Relacional | `m_log_cotizacion -> insertLog` | Registro inmutable del evento de transferencia con acción ID 2 |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva al confirmar envío | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 114 | Seguridad y Accesos TI | Inhabilita botones de derivación y emite alerta | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Fallo en Asignación a Contrata** | `MSG-FIJ-093` | Error en motor relacional al actualizar custodia | Soporte Técnico / Base de Datos | Revierte la operación y notifica anomalía | `"Error Interno"` |
| **Fallo al Asignar Central** | `MSG-FIJ-095` | Error al guardar Central y EECC en modal | Soporte Técnico / Base de Datos | Revierte la asignación territorial | `"Hubo un error al actualizar el estadoplan."` |
| **Transferencia Exitosa a Contrata** | `MSG-FIJ-094` | Custodia transferida y bitácora asentada | Operaciones y Supervisión | Actualiza la fila mostrando etiqueta EECC | `"Operación Exitosa. Se actualizo correctamente!"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** La derivación manual está reservada exclusivamente para Gestores TDP con permiso `114`.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** La transferencia genera asiento inmutable con código de persona y marca temporal en `log_cotizacion` (Acción ID 2).
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** La obra debe conservar su estado `Pre Registro` (estado Pre-Registro [ID: 1]) tras la derivación.
- **`RN-COT-02` (Casuísticas de Derivación por Subproyecto):** Norma la transferencia de custodia, fijando `responsable = 2` y bloqueando la edición para Telefónica (`EECC`).
- **`RN-COT-05` (Despacho Mandatorio a Validación):** La contrata asume la responsabilidad legal y operativa de formular y remitir el expediente una vez transferido.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 3: Derivación Manual y Transferencia de Custodia a la Contrata [HU-FIJ-040-03]
* **Propósito Operativo:** Transferir la responsabilidad y custodia formal de formulación presupuestal de una obra hacia la empresa colaboradora contratista, conmutando los permisos de edición y activando el SLA contractual.
* **Criterios de Entrada:** Gestor TDP autenticado en `/reCoti`. Obra en pre-registro bajo custodia de Telefónica (`responsable = 1`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Verificación Territorial:** Comprueba si la obra tiene Central asociada; si no, exige asignación de Central y EECC en `#modalSelectEECC`.
  - **Eje 2: Confirmación con Advertencia:** Despliega diálogo de advertencia informando el tiempo de espera hasta la carga por la contrata.
  - **Eje 3: Mutación Atómica de Responsabilidad:** Modifica `responsable = 2` en `planobra_cotizacion` y asienta el log formal de cambio a EECC.
  - **Eje 4: Conmutación de Controles en Consola:** Reemplaza botones interactivos por la etiqueta textual `EECC` para TDP y habilita la edición para la contrata.
* **Resultado y Efecto de Negocio:** Transferencia vinculante de custodia a la contrata con bloqueo de captura local para Telefónica.
* 📌 **Traza Legacy de Verificación:** Controlador `C_registrar_cotizacion.php` (`sendToEECC()`), modelo `M_registrar_cotizacion.php` (`sendCotiToEECC()`) y vista `v_registrar_cotizacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Cotización de Contratistas:** La obra aparece habilitada para captura de importes y sustentos en la sesión de la empresa colaboradora.
2. **Tableros de SLA y Cumplimiento:** Inicia el cronómetro de medición de tiempos de respuesta de la contrata.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Transferencia Exitosa de Custodia con Central Existente
* **Dado que** un Gestor TDP visualiza una obra con Central asignada en `/reCoti` y acciona `ENVIAR EECC`,
* **Cuando** confirma la operación en el diálogo de advertencia ("Si, enviar!"),
* **Entonces** el sistema actualiza `responsable = 2` en `planobra_cotizacion`, asienta el evento `"Se cambio la cotizacion a EECC."` en la bitácora, muestra la etiqueta `EECC` en las columnas de acción para TDP y habilita la obra para edición en la consola de la contrata.

#### Escenario 2: Asignación Territorial Previa en Obra Sin Central
* **Dado que** la obra seleccionada no registra Central operativa (`data-idCen` vacío),
* **Cuando** el gestor pulsa `ENVIAR EECC`,
* **Entonces** el sistema abre el diálogo modal `#modalSelectEECC`, exige seleccionar Central, Zonal y Empresa Colaboradora, persiste la demarcación en `planobra` y continúa con la transferencia de custodia.
