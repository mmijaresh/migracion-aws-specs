---
flow_id: "FL-FIJ-RT-REPARALIZACIONPPTO"
name: "Re-envío Masivo de Paralización Personalizada por Presupuesto"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-231"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-FIJ-254"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/reParalizacionPpto"
  permission_db_id: 279
  controller: "cf_tranferencias/C_tranferencia_sap_fija_v2/reenviarParalizacionPersonalizado"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_sapfiv2.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Re-envío Masivo de Paralización Personalizada por Presupuesto (`/reParalizacionPpto`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPARALIZACIONPPTO`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Notificación e Integración Externa de Paralizaciones de Campo)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_sap_fija_v2.php` -> `reenviarParalizacionPersonalizado()`  
> **Ruta Endpoint AJAX:** `/reParalizacionPpto` | **Permiso DB:** `279` (`Transferencias SAP V2`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `log_sigoplus`, `paralizacion`, `planobra`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/reParalizacionPpto` gestiona el **Re-envío Masivo de Paralizaciones y Desparalizaciones Personalizadas por Presupuesto** dentro de la consola de Transferencias SAP Fija V2 (`/sapfiv2`).  
Su objetivo operacional y de negocio consiste en:
1. Evaluar e identificar de forma automatizada las obras (Itemplans) cuya ejecución en planta externa o interna se encuentra detenida por indisponibilidad presupuestal, segregadas por tipología de motivo:
   - Motivo ID `11`: `SIN PRESUPUESTO_(PEP)`
   - Motivo ID `75`: `SIN PRESUPUESTO_(PEP) VR` (Vales de Reserva)
   - Tipología especial: `SIN CONFIGURACION PEP`
2. Formatear y despachar payloads HTTPS asíncronos y atómicos hacia el servicio centralizador de campo SIGOPLUS / SMART (`https://172.30.5.10:8080/obras2/recibir_par_masivo.php`).
3. Procesar las solicitudes de desparalización para obras regularizadas (`DESPARALIZAR` con `flg_activo = 0`).
4. Auditar en bloque en la bitácora `log_sigoplus` cada uno de los Itemplans procesados mediante `insertBatchLogSigoplus()`, tipificando de manera inequívoca el estado de respuesta de la plataforma externa:
   - Estado `1`: Notificación exitosa (`TRAMA COMPLETADA` / `OPERACION REALIZADA CON EXITO`).
   - Estado `2`: Rechazo funcional por el hosting externo (`FALLA EN LA RESPUESTA DEL HOSTING` con detalle devuelto por el API).
   - Estado `3`: Indisponibilidad o timeout de red (`FALLA EN LA RESPUESTA DEL HOSTING` / `OPERACION NO COMPLETADA ERROR EN EL SERVIDOR DEL CLIENTE NO SE LOGRO LA CONEXION`).

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `279`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | Despliegue Soporte (ID: 106) | TI Soporte (ID: 149) | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Disparo de Re-envío (#btnReenviarParalizacion)** | **A / R** | C | C | C | C | **S** |
| **2. Evaluación de Motivos Presupuestales (11, 75, Sin PEP)** | I | I | I | I | I | **A / R** |
| **3. Despacho HTTPS hacia recibir_par_masivo.php** | I | I | I | I | I | **A / R** |
| **4. Registro Batch en log_sigoplus (insertBatchLogSigoplus)** | I | I | I | I | I | **A / R** |
| **5. Retorno de Confirmación JSON y Notificación UI (#respuesta)** | I | I | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `correo`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `279` (autorizado para `ADMINISTRADOR` [ID: 4], `CAP` [ID: 45], `SOPORTE` [ID: 101], `DESPLIEGUE_SOPORTE` [ID: 106] y `TI_SOPORTE` [ID: 149]).
3. **Consistencia Presupuestal Previa:** Haber ejecutado la sincronización de las fases SJ1 (`/upsf1v2`), SJ2 (`/upsf2v2`) y consolidación presupuestal (`/upPFV2`).
4. **Disponibilidad de Enlace:** Conectividad bidireccional HTTPS hacia el endpoint de campo `recibir_par_masivo.php` en la red operativa.

### 2.2 Catálogo Maestro de Motivos de Paralización Presupuestal
El proceso de renotificación opera estrictamente sobre los siguientes motivos del catálogo maestro de fija:

| ID Motivo | Denominación del Motivo de Paralización | Clasificación Operativa | Flag Activo | Origen de Interfaz |
|:---:|---|---|:---:|---|
| `11` | `SIN PRESUPUESTO_(PEP)` | Insuficiencia de saldo en elemento PEP principal | `1` (Paralizar) | `TRANFERENCIA SAP FIJA V2` |
| `75` | `SIN PRESUPUESTO_(PEP) VR` | Insuficiencia de saldo presupuestal para Vales de Reserva | `1` (Paralizar) | `TRANFERENCIA SAP FIJA V2` |
| `N/A` | `SIN CONFIGURACION PEP` | Ausencia de elemento PEP asignado a la obra | `1` (Paralizar) | `TRANFERENCIA SAP FIJA V2` |
| `N/A` | `DESPARALIZAR` | Regularización y liberación de presupuesto para ejecución | `0` (Desparalizar) | `TRANFERENCIA SAP FIJA V2` |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Notificación Masiva de Paralizaciones
1. **Paso 1 (Disparo desde la Consola):** El operador autorizado accede a `/sapfiv2` y pulsa el botón `#btnReenviarParalizacion` (`Reenviar Paralización Personalizado`).
2. **Paso 2 (Invocación AJAX POST a /reParalizacionPpto):** La consola remite la petición asíncrona hacia el controlador `C_tranferencia_sap_fija_v2->reenviarParalizacionPersonalizado()`.
3. **Paso 3 (Extracción de Obras por Motivos Presupuestales):**
   - El modelo `m_tranferencia_sap_fija_v2` evalúa las obras paralizadas para cada tipología presupuestal (`11`, `75` y `SIN CONFIGURACION PEP`).
   - Se conforma el array de Itemplans y se captura el indicador SISEGO correspondiente a cada uno.
4. **Paso 4 (Estructuración y Envío de Trama HTTPS Externa):**
   - Para cada bloque de obras con registros pendientes, se empaqueta el payload JSON (`itemplan`, `motivo`, `flg_activo`, `comentario`, `nombreUsuario`, `correo`, `fecha`).
   - Se invoca `sendDataToURL()` enviando la trama mediante HTTPS a `https://172.30.5.10:8080/obras2/recibir_par_masivo.php`.
5. **Paso 5 (Mapeo de Respuesta y Auditoría Batch en log_sigoplus):**
   - Si no hay respuesta o falla el socket de red: se asigna motivo `FALLA EN LA RESPUESTA DEL HOSTING`, descripción `OPERACION NO COMPLETADA ERROR EN EL SERVIDOR DEL CLIENTE NO SE LOGRO LA CONEXION` y estado `3`.
   - Si el endpoint responde exitosamente (`error == 0`): se asigna motivo `TRAMA COMPLETADA`, descripción `OPERACION REALIZADA CON EXITO` y estado `1`.
   - Si el endpoint retorna error de validación: se asigna motivo `FALLA EN LA RESPUESTA DEL HOSTING`, descripción detallada retornada por el servicio y estado `2`.
   - Se invoca `insertBatchLogSigoplus()` insertando en lote los registros de auditoría para cada Itemplan.
6. **Paso 6 (Evaluación de Desparalizaciones):**
   - Se evalúan las obras con presupuesto regularizado para el envío de trama `DESPARALIZAR` (`flg_activo = 0`).
   - Se remite la trama HTTPS y se audita el resultado bajo el concepto `DESPARALIZACION PRESUPUESTO` en `log_sigoplus`.
7. **Paso 7 (Respuesta y Notificación al Operador):**
   - El backend retorna `{error: 0, msj: null}` en formato JSON.
   - La interfaz despliega la confirmación del proceso en `#respuesta`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_DISPARO["Interacción en Consola SAP Fija V2"]
        A["Acceder a Consola /sapfiv2"] --> B{"¿Sesión Activa y Permiso DB 279?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Pulsar Botón Reenviar Paralización (#btnReenviarParalizacion)"]
    end

    subgraph BACKEND_EVAL["Controlador y Preparación de Tramas"]
        D --> E["Transmitir POST /reParalizacionPpto"]
        E --> F["Invocar m_tranferencia_sap_fija_v2->reenviarParalizacionPersonalizado()"]
        F --> G["Consultar Obras Paralizadas: Motivo 11 (PEP) y Motivo 75 (PEP VR)"]
        G --> H{"¿Existen Obras para Notificar?"}
    end

    subgraph INTEGRACION_EXTERNA["Transmisión HTTPS y Gestión de Respuestas"]
        H -- "Sí" --> I["Armar Payload JSON con Itemplans y Motivo"]
        I --> J["Despachar HTTPS a recibir_par_masivo.php"]
        J --> K{"¿Respuesta de Plataforma Externa?"}
        K -- "Sin Conexión / Timeout" --> L["Asignar Estado 3: FALLA EN RESPUESTA HOSTING"]
        K -- "Exitoso (error == 0)" --> M["Asignar Estado 1: TRAMA COMPLETADA / EXITO"]
        K -- "Error Remoto (error != 0)" --> N["Asignar Estado 2: FALLA HOSTING con Detalle Remoto"]
    end

    subgraph AUDITORIA_CIERRE["Persistencia en Bitácora y Respuesta"]
        L --> O["Insertar Batch en log_sigoplus (insertBatchLogSigoplus)"]
        M --> O
        N --> O
        H -- "No" --> P["Omitir Despacho de Paralización"]
        O --> Q["Evaluar y Despachar Desparalizaciones (DESPARALIZAR)"]
        P --> Q
        Q --> R["Retornar JSON error = 0, msj = null"]
        R --> S["Desplegar Confirmación de Operación en #respuesta"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Soporte (ID: 101)
    participant UI as Consola Web (#btnReenviarParalizacion)
    participant Ctrl as C_tranferencia_sap_fija_v2 (reenviarParalizacionPersonalizado)
    participant Model as M_tranferencia_sap_fija_v2
    participant Ext as SIGOPLUS / SMART (recibir_par_masivo.php)
    participant BD as Base de Datos MySQL (log_sigoplus)

    Operador->>UI: Pulsa #btnReenviarParalizacion
    UI->>Ctrl: POST /reParalizacionPpto
    activate Ctrl

    Ctrl->>Model: reenviarParalizacionPersonalizado()
    activate Model
    Model->>Model: Evalúa Itemplans con Motivo 11 (PEP) y Motivo 75 (PEP VR)

    alt Existen Obras Paralizadas por Presupuesto
        Model->>Ext: POST HTTPS recibir_par_masivo.php (Payload JSON)
        alt Conexión Exitosa y Respuesta Aprobada (error == 0)
            Ext-->>Model: Retorna {error: 0, mensaje: 'Trama procesada'}
            Model->>BD: insertBatchLogSigoplus() con Estado 1 (TRAMA COMPLETADA)
        else Error Funcional en Plataforma Externa
            Ext-->>Model: Retorna {error: 1, mensaje: 'Detalle de inconsistencia'}
            Model->>BD: insertBatchLogSigoplus() con Estado 2 (FALLA EN HOSTING)
        else Falla de Socket / Timeout de Red
            Ext--xModel: Sin respuesta de hosting
            Model->>BD: insertBatchLogSigoplus() con Estado 3 (SIN CONEXION)
        end
    end

    Model->>Model: Evalúa Itemplans para Desparalización (DESPARALIZAR)
    opt Existen Obras Desparalizadas
        Model->>Ext: POST HTTPS recibir_par_masivo.php (flg_activo = 0)
        Ext-->>Model: Respuesta de recepción
        Model->>BD: insertBatchLogSigoplus() con Desparalización
    end

    Model-->>Ctrl: Retorna {error: 0, msj: null}
    deactivate Model
    Ctrl-->>UI: Retorna JSON Éxito
    deactivate Ctrl
    UI-->>Operador: Muestra confirmación de re-envío en #respuesta
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#btnReenviarParalizacion` | Botón Reenviar Paralización Personalizado | Botón de Acción (`onclick`) | Dispara la petición asíncrona hacia `/reParalizacionPpto` para la retransmisión masiva de paralizaciones. |
| `#respuesta` | Panel de Notificación | Contenedor Alerta HTML | Despliega los mensajes de confirmación de trama completada o alerta ante fallas de hosting. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo de petición y redirección a login | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 279) | Seguridad / RBAC | Rechazo de acceso y redirección a login | "No cuenta con privilegios para acceder a este módulo." |
| **Trama Procesada con Éxito** | `MSG-FIJ-PAR-001` | `EXIT_SUCCESS (error == 0)` | Operaciones / Integraciones | Notificación exitosa y log con Estado 1 | "OPERACION REALIZADA CON EXITO" |
| **Confirmación de Envío Exitoso** | `MSG-FIJ-PAR-002` | `TRAMA COMPLETADA` | Operaciones / Integraciones | Registro conforme en bitácora de campo | "TRAMA COMPLETADA" |
| **Error en Respuesta del Hosting** | `MSG-FIJ-PAR-003` | `FALLA EN LA RESPUESTA DEL HOSTING` | Plataforma Externa / Campo | Registro con Estado 2 e inclusión de detalle | "FALLA EN LA RESPUESTA DEL HOSTING" |
| **Falla de Conexión con Servidor Cliente** | `MSG-FIJ-PAR-004` | Error de Socket / Timeout | Infraestructura / Redes | Registro con Estado 3 y tolerancia a fallos | "OPERACION NO COMPLETADA ERROR EN EL SERVIDOR DEL CLIENTE NO SE LOGRO LA CONEXION" |
| **Excepción Inesperada en Backend** | `MSG-FIJ-PAR-005` | `Exception $e` en controlador | Soporte Aplicativo / TI | Captura de excepción y retorno JSON controlado | "Ocurrio un problema!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda operación de notificación externa de paralización debe registrar obligatoriamente los asientos correspondientes en la tabla `log_sigoplus` detallando el origen (`TRANFERENCIA SAP FIJA V2`), Itemplan, código SISGO, fecha, motivo de error, descripción, estado devuelto y payload JSON.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede disparar el re-envío de paralizaciones presupuestales sin contar con credenciales activas y perfil autorizado bajo el Permiso DB `279`.
* **RN-FIJ-001 (Consistencia de Presupuesto SAP, Grafos y Solicitudes SISEGO):** La evaluación de paralizaciones presupuestales debe asociarse estrictamente a las obras afectadas por insuficiencia de fondos en elementos PEP (Motivo ID `11`) o Vales de Reserva (Motivo ID `75`), asegurando que las plataformas de gestión de campo mantengan paridad 1:1 con el estado financiero en SAP.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Re-envío Masivo de Paralizaciones Presupuestales a SIGOPLUS (`HU-FIJ-255`)
* **Propósito Operativo:** Permitir al analista de soporte y operaciones renotificar de forma asíncrona hacia SIGOPLUS / SMART las obras detenidas por insuficiencia de presupuesto en elementos PEP o Vales de Reserva, auditando exhaustivamente cada respuesta en la bitácora del sistema.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `279`.
  - Disparo manual desde la consola `/sapfiv2`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Extraer Itemplans con motivo `11` y `75`.
  - Si existen obras, construir payload JSON y transmitir mediante HTTPS a `recibir_par_masivo.php`.
  - Evaluar la respuesta remota: tipificar Estado 1 si es exitosa, Estado 2 si retorna error funcional o Estado 3 si hay timeout de red.
  - Insertar en bloque los registros en `log_sigoplus`.
  - Procesar de forma complementaria las obras sujetas a desparalización (`flg_activo = 0`).
  - Retornar `{error: 0}` y notificar al operador.
* **Resultado y Efecto de Negocio:**
  - Obras de campo sincronizadas en tiempo real con su restricción presupuestal y auditoría consolidada en `log_sigoplus`.
* 📌 *Traza Legacy de Verificación:* Método `reenviarParalizacionPersonalizado()` en `C_tranferencia_sap_fija_v2.php` y `m_tranferencia_sap_fija_v2.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La actualización en `log_sigoplus` y la comunicación con `recibir_par_masivo.php` informa inmediatamente a las cuadrillas de contrata y supervisores en campo que la obra se encuentra paralizada por fondos, impidiendo la imputación de materiales o avance no respaldado contractualmente.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador cuenta con sesión activa y existen obras paralizadas por motivo `11` o `75`,  
  *cuando* presiona `#btnReenviarParalizacion`,  
  *entonces* el sistema remite la trama HTTPS hacia la plataforma de campo, recibe confirmación exitosa (`error == 0`), persiste los registros en `log_sigoplus` con Estado `1` (`TRAMA COMPLETADA`) y despliega la confirmación en `#respuesta`.

* **Escenario de Excepción (Indisponibilidad de Plataforma Externa):**  
  *Dado que* el servidor de destino `recibir_par_masivo.php` no responde por incidencia de red,  
  *cuando* se ejecuta `/reParalizacionPpto`,  
  *entonces* el sistema captura el timeout, inserta los registros de auditoría en `log_sigoplus` con Estado `3` (`FALLA EN LA RESPUESTA DEL HOSTING`), no interrumpe abruptamente la interfaz y retorna la respuesta controlada al usuario.
