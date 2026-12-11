---
flow_id: "FL-FIJ-SUB-033-03-DICTAMEN-RECHAZO-SISEGO"
name: "Sub-Flujo de Dictamen de Rechazo y Sincronización con API SMART Sisego"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
permission_parent_id: 230
module_id: 2
route: "/rechazarCotizacionSisego"
legacy_controller: "cf_cotizacion/C_bandeja_cotizacion_individual"
legacy_view: "vf_cotizacion/v_bandeja_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
child_stories:
  - "HU-FIJ-033-03"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "API EXTERNA SMART SISEGO"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-026"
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
    - "HU-FIJ-033-03"
legacy_trace:
  route: "/rechazarCotizacionSisego"
  controller: "C_bandeja_cotizacion_individual"
  method: "index"
  permission_db_id: 182
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_bandeja_cotizacion_individual"]
---

# Sub-Flujo de Dictamen de Rechazo y Sincronización con API SMART Sisego (`/rechazarCotizacionSisego`)

> **Identificador del Flujo:** `FL-FIJ-SUB-033-03-DICTAMEN-RECHAZO-SISEGO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso DB:** `182` (`Bandeja Cotización Sisegos`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/rechazarCotizacionSisego`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`bandeja_cotizacion_pin_sisego.md`](../bandeja_cotizacion_pin_sisego.md)  
> **Historias Hijas:** `HU-FIJ-033-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-013`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-026`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el dictamen de desestimación formal y devolución vinculante de una cotización individual hacia el sistema comercial SMART / Sisego cuando la viabilidad técnica o económica resulta improcedente. El subproceso orquesta una transacción distribuida protegida que asegura que la cancelación local de la obra (estado Cancelado [ID: 3]) únicamente se confirme en base de datos si la API externa de Sisego (`rechazarEstudios`) responde de forma afirmativa (`EXIT_SUCCESS`), garantizando la paridad transaccional absoluta y la inmutabilidad del expediente cancelado.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | API SMART Sisego (Sistema Externo) | Sistema Orquestador / HubLean Core |
|---|:---:|:---:|:---:|
| **1. Disparo de Rechazo y Carga de Motivos** | **A / R** | I | **S** (Recupera catálogo `FLG_MOTIVO_RECHAZO_COTIZACION`) |
| **2. Justificación y Confirmación Poka-Yoke** | **A / R** | I | **S** (Valida causal y comentario no vacíos) |
| **3. Notificación a Servicio Web Sisego** | I | **A / R** (Valida recepción) | **S** (Invoca `rechazarEstudios` con trama estructurada) |
| **4. Confirmación Atómica o Rollback** | I | I | **S** (Persiste estado 3 si éxito, o revierte ante falla) |
| **5. Registro de Bitácoras de Auditoría** | I | I | **S** (Asienta en `log_cotizacion_ind` y `log_sigoplus`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Autenticación RBAC
1. **Autenticación y Autorización RBAC:** Sesión activa con el Permiso DB `182` (**`Bandeja Cotización Sisegos`**, Menú Padre `230` - `Cotización`, Módulo `2` - Red Fija), asignado normativamente al **`GESTOR DE OBRA` (Perfil Gestor de Cotizaciones / TDP [92] - TDP)** y **`ADMINISTRADOR` (Perfil Administrador TDP [4])**.
2. **Identificador Técnico Obligatorio:** Código de cotización / cluster no nulo capturado desde la grilla.
3. **Catálogo Homologado de Causales de Rechazo (`RN-FIJ-026`):** Motivos estandarizados bajo la tabla `FLG_MOTIVO_RECHAZO_COTIZACION`, los cuales contienen la correlación binaria entre el identificador de PlanObra y el código reconocido por la API Sisego (`idMotivoPlanObra|idMotivoSisego`).
4. **Comentario Técnico Mandatorio:** Justificación detallada del rechazo redactada por el gestor técnico.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Apertura del Modal y Carga de Causales
1. En la grilla `/getBandejaCotizacionIndividual`, el gestor pulsa el botón *"Rechazar"* en la fila del expediente.
2. La interfaz almacena en memoria el código de cotización (`codigo_cotizacionGlb`).
3. El frontend consulta al backend `/getMotivoRechazoCotizacion`, el cual devuelve las opciones del selector `#cmbMotivo` codificadas en formato concatenado `idMotivoPlanObra|idMotivoSisego`.
4. El sistema despliega la ventana modal `#modalRechazo`.

### 3.2 Captura de Justificación y Advertencia Poka-Yoke
1. El gestor selecciona la causal técnica en `#cmbMotivo` y digita el motivo circunstanciado en el campo `#comentario`.
2. El operador pulsa el botón *"Rechazar Cotización"*.
3. El sistema valida en la interfaz que el motivo y el comentario no se encuentren vacíos:
   - Si falta algún dato, interrumpe el flujo y exige completar la información.
4. Despliega una advertencia preventiva SweetAlert:
   - **Título:** *«¿Está seguro de rechazar?»*
   - **Texto:** *«La cotizacion va a cambiar a estado rechazado.»*
   - **Opciones:** Botón confirmatorio *«Si, guardar los datos!»* y botón de cancelación.

### 3.3 Orquestación de Transacción Distribuida (`/rechazarCotizacionSisego`)
1. Al confirmar el gestor, se transmiten los datos vía petición multipart POST hacia `/rechazarCotizacionSisego`:
   - `codigo_cluster`: Código único de cotización.
   - `comentario`: Justificación técnica del rechazo.
   - `idMotivoSisego`: Identificador de motivo para el sistema comercial.
   - `idMotivoPlanObra`: Identificador de motivo interno en PlanObra.
2. El backend apertura un bloque transaccional protegido en base de datos.
3. **Paso 1 Local (Preparación):**
   - Actualiza de forma preliminar el registro de la obra en `planobra`:
     * `estado = 3` (Cotización Cancelada / Rechazada).
     * `fecha_aprobacion = timestamp actual`.
     * `idMotivo = idMotivoPlanObra`.
     * `comentario_rechazo = comentario`.
4. **Paso 2 Remoto (Invocación a API Sisego):**
   - Estructura la trama de integración con `{codigo, motivo, detalle, persona}`.
   - Invoca síncronamente el endpoint `rechazarEstudios` de la API SMART Sisego.
5. **Evaluación de la Integración Externa:**
   - **Bifurcación Éxito (`response->error == EXIT_SUCCESS`):**
     1. Inserta el registro de bitácora en `log_cotizacion_ind`.
     2. Asienta en `log_tramas_sigoplus` la confirmación: estado `'TRAMA COMPLETADA'`, glosa `'OPERACION REALIZADA CON EXITO'`.
     3. Consolida y confirma definitivamente la transacción en base de datos local.
     4. Retorna estado exitoso (`error = 0`).
   - **Bifurcación Falla o Timeout de API Sisego (`response->error != EXIT_SUCCESS`):**
     1. El sistema ejecuta una reversión atómica inmediata de la actualización local (`RN-FIJ-018`).
     2. Registra el incidente en `log_tramas_sigoplus`: estado `'FALLA EN LA RESPUESTA DEL HOSTING'`, capturando el mensaje de error del servidor cliente.
     3. Retorna mensaje de error: `"error al enviar información a sisego"`.

### 3.4 Notificación y Refresco de Consola
1. **Ante Éxito:** El frontend cierra el modal `#modalRechazo`, refresca la grilla `/getBandejaCotizacionIndividual` y exhibe la notificación:  
   `"La cotización ha sido rechazada exitosamente y devuelta al sistema comercial Sisego."`.
2. **Ante Error:** El sistema mantiene el expediente en su estado original en base de datos y despliega la alerta preventiva:  
   `"Error de comunicación con el servicio externo de Sisego. No se pudo registrar el rechazo."`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Dictamen de Rechazo Sisego]) --> ClicRechazar["Gestor Pulsa Botón Rechazar en Grilla"]
    ClicRechazar --> CargarMotivos["Consultar Catálogo Homologado de Motivos de Rechazo"]
    CargarMotivos --> DesplegarModal["Desplegar Modal con Selector de Causal y Comentarios"]
    
    DesplegarModal --> CapturaDatos["Seleccionar Causal Normativa y Digitar Justificación Técnica"]
    CapturaDatos --> ValidarCampos{"¿Causal y Comentario Diligenciados?"}
    
    ValidarCampos -- "No" --> AlertaRequeridos["Exigir Diligenciamiento de Causal y Comentario"]
    AlertaRequeridos --> DesplegarModal
    
    ValidarCampos -- "Sí" --> ConfirmacionPokaYoke{"Confirmación Preventiva Poka-Yoke: ¿Proceder con el Rechazo?"}
    
    ConfirmacionPokaYoke -- "Cancelar" --> AbortarOperacion["Cancelar Operación y Conservar Expediente"]
    AbortarOperacion --> FinCancelado([🔴 Fin: Operación Abortada])
    
    ConfirmacionPokaYoke -- "Si, guardar los datos!" --> IniciarTransaccion["Apertura Bloque Transaccional de Cancelación Local"]
    IniciarTransaccion --> ActualizarPreliminar["Actualizar Estado Temporal a Cancelado en Base de Datos"]
    
    ActualizarPreliminar --> InvocarAPISisego["Transmitir Trama de Rechazo a Servicio Web rechazarEstudios"]
    InvocarAPISisego --> EvaluarRespuestaAPI{"¿Respuesta Favorable de API SMART Sisego?"}
    
    EvaluarRespuestaAPI -- "Sí (EXIT_SUCCESS)" --> ConfirmarPersistencia["Consolidar Persistencia Definitiva de Estado Cancelado"]
    ConfirmarPersistencia --> AsentarBitacoras["Registrar Asientos en log_cotizacion_ind y log_sigoplus"]
    AsentarBitacoras --> NotificarExito["Notificar Devolución Exitosa y Refrescar Cartera"]
    NotificarExito --> FinExito([🔴 Fin: Cotización Cancelada y Sincronizada])
    
    EvaluarRespuestaAPI -- "No (Falla / Timeout)" --> RevertirTransaccion["Ejecutar Reversión Atómica de la Cancelación Local"]
    RevertirTransaccion --> RegistrarFallaLog["Asentar Incidente de Hosting en log_sigoplus"]
    RegistrarFallaLog --> NotificarError["Notificar Error de Integración Externa al Operador"]
    NotificarError --> FinFallo([🔴 Fin: Transacción Revertida por Consistencia])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP
    participant UI as Consola Web (/getBandejaCotizacionIndividual)
    participant Modal as Modal Rechazo (#modalRechazo)
    participant Backend as Controlador de Cotizaciones
    participant Repositorio as Repositorio Base de Datos
    participant API as API SMART Sisego (rechazarEstudios)

    Gestor->>UI: Clic en Rechazar cotización en grilla
    UI->>Backend: Solicita catálogo de motivos de rechazo
    Backend->>Repositorio: Consulta tabla FLG_MOTIVO_RECHAZO_COTIZACION
    Repositorio-->>Backend: Retorna causales con pares de IDs (PlanObra|Sisego)
    Backend-->>UI: Retorna opciones estructuradas de #cmbMotivo
    UI->>Modal: Despliega ventana modal de rechazo
    
    Gestor->>Modal: Selecciona motivo, ingresa justificación y confirma
    Modal->>UI: Despliega alerta preventiva Poka-Yoke
    Gestor->>UI: Confirma en SweetAlert: "Si, guardar los datos!"
    UI->>Backend: Transmite {codigo_cluster, comentario, idMotivoSisego, idMotivoPlanObra}
    
    Backend->>Repositorio: Apertura transacción y actualiza preliminarmente a estado cancelado
    Backend->>API: Transmite solicitud síncrona a rechazarEstudios con trama JSON
    
    alt Respuesta Favorable de API Sisego (EXIT_SUCCESS)
        API-->>Backend: Confirma recepción conforme de rechazo
        Backend->>Repositorio: Asienta auditoría en log_cotizacion_ind y log_sigoplus
        Backend->>Repositorio: Confirma definitivamente la transacción relacional
        Backend-->>UI: Retorna confirmación de rechazo exitoso
        UI->>Modal: Cierra ventana modal
        UI->>UI: Refresca grilla retirando el expediente activo
        UI-->>Gestor: Despliega notificación de devolución exitosa a Sisego
    else Error de Conexión o Falla de Hosting en API Sisego
        API-->>Backend: Retorna error HTTP o timeout de red
        Backend->>Repositorio: Revierte la actualización local para preservar consistencia
        Backend->>Repositorio: Registra falla en log_sigoplus (FALLA EN HOSTING)
        Backend-->>UI: Retorna excepción de comunicación externa
        UI-->>Gestor: Notifica error de servicio externo sin alterar expediente
    end
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/getMotivoRechazoCotizacion` | Carga de causales normativas de rechazo |
| **Consola Web** | Petición Multipart POST | `/rechazarCotizacionSisego` | Orquestación transaccional del rechazo y sincronización externa |
| **Controlador Orquestador** | PHP CodeIgniter | `C_bandeja_cotizacion_individual -> rechazarCotizacionSisego` | Control de la transacción distribuida y manejo de fallos |
| **Servicio Web Externo** | REST HTTP POST (JSON) | `API SMART Sisego -> /rechazarEstudios` | Transmisión del motivo y justificación al sistema comercial |
| **Modelo de Obra** | Transacción Relacional DML | `m_planobra -> updateEstadoCluster` | Actualización de estado cancelado (estado Cancelado [ID: 3]) |
| **Auditoría de Integración** | Inserción Relacional | `m_utils -> saveLogSigoplus` | Asiento inmutable de la trama y estado de la sincronización |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión** | `MSG-FIJ-001` | Sesión inactiva al ejecutar rechazo | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de login del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 182 | Seguridad y Accesos TI | Inhabilita controles de rechazo | `"Acceso denegado: Se requiere Permiso DB 182 para gestionar cotizaciones individuales de Sisegos."` |
| **Omisión de Causal o Comentario** | `MSG-FIJ-764` | Intento de envío sin seleccionar motivo o sin texto | Validación Funcional | Interrumpe envío y exige completar datos requeridos | `"Debe seleccionar un motivo normativo y redactar un comentario para rechazar la cotización."` |
| **Fallo en API SMART Sisego** | `MSG-FIJ-765` | Error 500, timeout o rechazo en servidor Sisego | Integraciones Externas | Ejecuta reversión local y registra incidente en bitácora | `"Error de comunicación con el servicio externo de Sisego. No se pudo registrar el rechazo."` |
| **Rechazo y Devolución Exitosa** | `MSG-FIJ-766` | Sincronización exitosa con Sisego y BD actualizada | Gestión de Operaciones | Confirma estado cancelado, refresca grilla y notifica | `"La cotización ha sido rechazada exitosamente y devuelta al sistema comercial Sisego."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El rechazo requiere rol autorizado con Permiso DB `182`.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo dictamen de rechazo asienta bitácora en `log_cotizacion_ind` y `log_sigoplus`.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** El expediente cancelado conmuta a estado terminal `3`.
- **`RN-FIJ-013` (Sincronización Bidireccional con SMART Sisego):** Ninguna cotización Sisego puede darse por rechazada o cancelada localmente sin la confirmación síncrona positiva del servicio web comercial.
- **`RN-FIJ-017` (Inmutabilidad de Expedientes Cancelados):** Un expediente rechazado y notificado a Sisego no admite modificaciones posteriores en sus montos o partidas.
- **`RN-FIJ-018` (Transaccionalidad Distribuida Two-Phase Commit):** Ante cualquier fallo en la comunicación con la API externa, la transacción de base de datos local ejecuta reversión mandatoria.
- **`RN-FIJ-026` (Causal Normativa de Devolución Sisego):** El rechazo requiere asociar un código de motivo homologado entre el catálogo de PlanObra y el catálogo comercial de Sisego.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 3: Dictamen de Rechazo Formal y Sincronización con Sisego [HU-FIJ-033-03]
* **Propósito Operativo:** Devolver formalmente cotizaciones inviables hacia el sistema comercial Sisego mediante transacción distribuida síncrona asegurando consistencia entre plataformas.
* **Criterios de Entrada:** Selección de una cotización en grilla `/getBandejaCotizacionIndividual`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Captura Mandatoria:** Exige motivo y justificación técnica.
  - **Eje 2: Invocación Síncrona:** Transmite datos al WS `rechazarEstudios`.
  - **Eje 3: Transaccionalidad Condicionada:** Si la API aprueba, persiste cancelación en base de datos local; si falla, ejecuta reversión atómica.
  - **Eje 4: Auditoría Dual:** Asienta registros en bitácoras de cotización y de integración.
* **Resultado y Efecto de Negocio:** Devolución oportuna al área comercial liberando la cartera operativa y preservando consistencia sistémica.
* 📌 **Traza Legacy de Verificación:** Controlador `C_bandeja_cotizacion_individual.php` (`getMotivoRechazoCotizacion()`, `rechazarCotizacionSisego()`) y vista `v_bandeja_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Sistema Comercial Sisego:** Actualiza la orden comercial a estado rechazado informando al cliente.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Rechazo Exitoso con Respuesta Favorable de Sisego
* **Dado que** el gestor evalúa una cotización técnicamente inviable,
* **Cuando** selecciona la causal normativa, digita la justificación y confirma la operación,
* **Entonces** el sistema invoca la API SMART Sisego, recibe confirmación exitosa, consolida el estado cancelado en base de datos, registra las bitácoras y despliega `MSG-FIJ-766`.

#### Escenario 2: Reversión ante Fallo en Enlace con Sisego
* **Dado que** la API externa de Sisego reporta error de servidor o tiempo de espera agotado,
* **Cuando** se procesa la respuesta fallida,
* **Entonces** el sistema ejecuta la reversión atómica de la cancelación local, mantiene el expediente en su estado original y despliega la advertencia `MSG-FIJ-765`.

#### Escenario 3: Bloqueo Preventivo ante Omisión de Causal
* **Dado que** el operador intenta pulsar el botón de confirmación sin haber seleccionado una causal,
* **Cuando** el sistema evalúa la completitud del formulario,
* **Entonces** interrumpe el procesamiento y exige completar los campos obligatorios.
