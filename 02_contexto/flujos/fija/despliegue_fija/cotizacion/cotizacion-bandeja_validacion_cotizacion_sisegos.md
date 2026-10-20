---
flow_id: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
name: "Bandeja de Validación de Cotizaciones Sisegos"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 187
permission_parent_id: 230
module_id: 2
route: "/getBandejaValidCotizacion"
legacy_controller: "cf_cotizacion/C_bandeja_validacion_cotizacion"
legacy_view: "vf_cotizacion/v_bandeja_validacion_cotizacion"
legacy_model: "mf_cotizacion/m_bandeja_validacion_cotizacion"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-037"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
  - "API SMART SISEGO WEB"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Bandeja de Validación de Cotizaciones Sisegos (`/getBandejaValidCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php`  
> **Permiso ID:** `187` (Padre: `226`, Módulo: `2`) | **Ruta:** `/getBandejaValidCotizacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-037`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-013`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Bandeja de Validación de Cotizaciones Sisegos** (`/getBandejaValidCotizacion`) norma la auditoría técnica y el dictamen formal (aprobación o rechazo) de las propuestas económicas formuladas por las empresas colaboradoras (EECC) para requerimientos comerciales Sisego en estado de confirmación (`estado = 4 PDT CONFIRMACION`).

Permite al Gestor de Obra TDP y Validador PQT auditar los costos declarados de materiales, mano de obra y diseño, verificar el sustento técnico y planos KML, y emitir el dictamen vinculante:
- **Aprobación de Cotización:** Actualiza el estado a `1 PDT APROBACION`, registra las bitácoras transaccionales y transmite de forma síncrona la trama presupuestal completa hacia el servicio web `cotizarEstudio` de la API SMART Sisego.
- **Rechazo de Cotización:** Devuelve la cotización al contratista en estado `0 PDT COTIZACION` con las observaciones técnicas registradas, reiniciando el ciclo de costeo.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación en plataforma con Permiso DB 187 y filtrado de expedientes en estado 4 (`PDT CONFIRMACION`).
- **Fin del Flujo:** Despacho síncrono del presupuesto aprobado hacia Sisego Web con registro en `log_sigoplus` (`COTIZACION INDIVIDUAL VALIDA`), o devolución documentada a la EECC en `log_cotizacion_ind`.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor de Obra TDP / Validador PQT [ID: 92, 51]** | **X** | **X** | | | Audita metrados, valida costos unitarios y emite el dictamen formal de aprobación o rechazo. |
| **Jefe de Obra EECC [ID: 91]** | **X** | | **X** | | Formula la cotización económica y subsana observaciones en caso de rechazo técnico. |
| **Sistema PlanObra / Core Fija** | | | | **X** | Valida permisos RBAC (Permiso DB 187), procesa la transacción atómica y asienta las bitácoras de trazabilidad. |
| **API SMART Sisego Web** | | | | **X** | Servicio externo receptor de los importes presupuestales aprobados para continuar el flujo comercial. |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 187` (`/getBandejaValidCotizacion`).
- **Permiso Agrupador Padre:** `ID: 226` (Gestión de Cotizaciones - Nuevo Modelo).
- **Módulo Funcional:** `ID: 2` (Plan de Obra / Red Fija).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado en la plataforma con Permiso DB 187 habilitado.
2. Existencia de expedientes de cotización en estado pendiente de confirmación (`pc.estado = 4`).
3. Disponibilidad del servicio web externo `cotizarEstudio` de la API SMART Sisego.

### 2.2 Catálogo de Tipología y Evidencias KML
- Catálogo de tipologías de diseño (Estudio de campo, red de dispersión, acometida).
- Expedientes técnicos con planimetría, archivos KML y memorias descriptivas cargadas por la contrata.

### 2.3 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | `flg_validacion` | Impacto Transaccional y Sistemas Externos |
| :--- | :--- | :--- | :---: | :--- |
| `PDT CONFIRMACION (4)` | Aprobar Cotización | `PDT APROBACION (1)` | `1` | Actualiza estado a 1, inserta logs 5 y 1, despacha trama presupuestal a API SMART (`cotizarEstudio`) y asienta log en `log_sigoplus`. |
| `PDT CONFIRMACION (4)` | Rechazar Cotización | `PDT COTIZACION (0)` | `2` | Resetea estado a 0 (Devuelto a EECC), limpia fecha de envío, inserta log 6 en `log_cotizacion_ind` y notifica a contratista. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Consulta y Filtrado de Cotizaciones Pendientes de Validación
El usuario accede a `/getBandejaValidCotizacion` para gestionar los expedientes en espera de dictamen:
- Filtros por **Subproyecto**, **Empresa Colaboradora (EECC)**, **Jefatura Zonal** y **Situación Operativa**.
- Despliegue de grilla interactiva `#data-table` con 12 columnas que exponen: código de cluster, código Sisego, costos de mano de obra y materiales, nodo/central, tipo de diseño y fecha de envío.
- Herramientas de ordenación, búsqueda instantánea y paginación reactiva.

### 3.2 Modalidad 2: Auditoría Integral y Descarga de Documentación Técnica
Previo a emitir un dictamen, el validador inspecciona los componentes del expediente:
- **Ficha Técnica Comercial (`#modalDatosSisegos`):** Visualización de datos de cliente, dirección, trazado y vendedor.
- **Descarga de Evidencias ZIP:** Descarga del paquete comprimido conteniendo el archivo KML de ruta y el informe de factibilidad técnica.

### 3.3 Modalidad 3: Dictamen de Validación y Transmisión a Sisego Web
El validador ejecuta la resolución formal del expediente:
- **Aprobación de Cotización (`#modalAlertaConfirmacion`):** Confirmación de importes, actualización atómica en base de datos (`flg_validacion = 1`, `estado = 1`), inserción de logs de auditoría y despacho síncrono del payload a la API SMART (`cotizarEstudio`).
- **Rechazo de Cotización (`#modalAlertaRechazar`):** Captura obligatoria de observaciones técnicas, reseteo del expediente a `estado = 0` y devolución inmediata a la contratista para recotización.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Bandeja de Validación de Cotizaciones"]) --> Autenticar["Verificar Autenticación y Perfil de Validación Sisego"]
    Autenticar --> Consultar["Consultar Expedientes en Estado Pendiente de Confirmación (estado = 4)"]
    Consultar --> Grilla["Desplegar Grilla con 12 Columnas y Controles Operativos"]
    
    Grilla --> Evaluacion{"¿Decisión Técnica del Validador TDP?"}
    
    Evaluacion -- "Aprobar Cotización" --> ModalAprobar["Abrir Modal de Confirmación (#modalAlertaConfirmacion)"]
    ModalAprobar --> ConfirmarAprobacion["Confirmar Aprobación de Costos MO, MAT y Diseño"]
    ConfirmarAprobacion --> TransaccionBD["Actualizar Estado a Pendiente Aprobación en Base de Datos"]
    TransaccionBD --> DespachoSisego["Enviar Trama Presupuestal a API SMART Sisego (cotizarEstudio)"]
    
    DespachoSisego --> EvalAPI{"¿Respuesta Favorable de API SMART Sisego?"}
    EvalAPI -- "Sí" --> LogExito["Registrar Log de Éxito en log_sigoplus y Refrescar Grilla"]
    LogExito --> FinAprobacion(["🔴 Fin: Cotización Aprobada y Transmitida"])
    
    EvalAPI -- "No" --> LogAlerta["Registrar Incidencia en log_sigoplus y Notificar Alerta al Operador"]
    LogAlerta --> FinAlerta(["🔴 Fin: Alerta de Comunicación Registrada"])
    
    Evaluacion -- "Rechazar Cotización" --> ModalRechazar["Abrir Modal de Rechazo (#modalAlertaRechazar)"]
    ModalRechazar --> IngresarMotivo["Ingresar Observación Técnica Detallada de Rechazo"]
    IngresarMotivo --> PersistirRechazo["Resetear Estado a Pendiente Cotización y Devolver a EECC"]
    PersistirRechazo --> FinRechazo(["🔴 Fin: Cotización Devuelta a Contratista"])
```

### 4.2 Diagrama de Secuencia de Validación y Transmisión
```mermaid
sequenceDiagram
    autonumber
    actor Validador as Validador PQT / Gestor TDP
    participant UI as Consola Web (/getBandejaValidCotizacion)
    participant Backend as Servidor Backend HubLean
    participant DB as Repositorio Base de Datos
    participant API as API SMART Sisego Web (cotizarEstudio)

    Validador->>UI: Accede a la consola de validación de cotizaciones
    UI->>Backend: Cargar expedientes pendientes (filtrarValidCotizacion)
    Backend->>DB: Consultar registros con pc.estado = 4
    DB-->>Backend: Retornar lista de cotizaciones por confirmar
    Backend-->>UI: Renderizar grilla interactiva #data-table
    
    alt Aprobación y Despacho a Sisego Web
        Validador->>UI: Selecciona cotización y pulsa "Aprobar Cotización"
        UI->>Backend: Enviar validación y aprobación presupuestal (costos MO, MAT, diseño)
        Backend->>DB: Actualizar cotizacion_validar (flg_validacion = 1) y planobra_cluster (estado = 1)
        Backend->>DB: Registrar auditoría en log_cotizacion_ind (estados 5 y 1)
        Backend->>API: Despachar expediente aprobado vía interfaz síncrona cotizarEstudio
        API-->>Backend: Confirmar recepción exitosa del presupuesto en Sisego Web
        Backend->>DB: Registrar trazabilidad de éxito en log_sigoplus (COTIZACION INDIVIDUAL VALIDA)
        Backend-->>UI: Retornar confirmación de aprobación exitosa
        UI-->>Validador: Notificar éxito operacional y refrescar bandeja de expedientes
    else Rechazo y Devolución a EECC
        Validador->>UI: Selecciona cotización y pulsa "Rechazar Cotización"
        UI->>Backend: Registrar dictamen de rechazo con observaciones normativas
        Backend->>DB: Actualizar cotizacion_validar (flg_validacion = 2) y revertir planobra_cluster (estado = 0)
        Backend->>DB: Registrar causal de devolución en log_cotizacion_ind (estado 6)
        Backend-->>UI: Retornar confirmación de rechazo y reapertura
        UI-->>Validador: Notificar devolución a EECC para ajuste de costos y refrescar grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Cotizaciones y Selectores de Filtrado
- `#selectSubProyecto`: Filtro por subproyecto de Red Fija.
- `#selectEECC`: Selector de empresa colaboradora.
- `#cmbJefatura`: Selector de jefatura territorial.
- `#data-table`: Grilla interactiva de 12 columnas (Cluster, Sisego, Costo MO, Costo MAT, Costo Diseño, Costo Total, Nodo, EECC, Acciones).

### 5.2 Diálogos Modales y Disparadores UI
- `#modalAlertaConfirmacion`: Modal de confirmación de aprobación y despacho presupuestal.
- `#modalAlertaRechazar`: Modal de captura de observaciones normativas para rechazo.
- `#modalDatosSisegos`: Ficha de detalle comercial y trazado de red Sisego.
- `Visor Geográfico:` No Aplica (Consola transaccional/presupuestal sin visor geográfico en esta vista).

### 5.3 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_bandeja_validacion_cotizacion.php`
- **Vista Legacy:** `vf_cotizacion/v_bandeja_validacion_cotizacion.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_bandeja_validacion_cotizacion.php`
- **Operaciones:**
  - `index()`: Valida permiso DB 187, recupera catálogos maestros y renderiza la vista principal.
  - `filtrarValidCotizacion()`: Recupera cotizaciones en estado 4 y arma la grilla `#data-table`.
  - `validarEnviarCotizacion()`: Ejecuta la aprobación local en base de datos y despacha la trama a la API SMART Sisego.
  - `rechazarCotizacion()`: Procesa la devolución del expediente al contratista con registro de observaciones.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del usuario | `MSG-FIJ-791` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "Su sesión ha expirado. Recargue la página y vuelva a iniciar sesión." |
| Perfil sin permiso de validación asignado | `MSG-FIJ-792` | `Perfil sin autorización para validación Sisego` | Seguridad y Accesos | Deniega la carga de la vista y emite alerta de seguridad | "Acceso denegado: Se requiere Permiso DB 187 para validar cotizaciones Sisego." |
| Búsqueda sin registros coincidentes en estado 4 | `MSG-FIJ-793` | `DATA_NOT_FOUND` | Gestión de Operaciones | Limpia la grilla desplegando mensaje informativo | "No se encontraron cotizaciones pendientes de validación con los filtros aplicados." |
| Invocación de validación con parámetros nulos | `MSG-FIJ-794` | `VAL_MISSING_PARAMS` | Validación Funcional | Bloquea la acción y exige seleccionar cotización válida | "Debe proporcionar el código de cotización y tipología de diseño para proceder." |
| API SMART no responde o reporta fallo de timeout | `MSG-FIJ-795` | `API_SMART_TIMEOUT` | Integraciones Externas | Asienta incidente en log Sigoplus emitiendo advertencia | "La cotización fue validada en base de datos pero no se pudo comunicar con Sisego Web." |
| Transacción local y despacho externo exitoso | `MSG-FIJ-796` | `Validación comercial confirmada` | Gestión de Operaciones | Actualiza a estado 1, asienta logs y refresca grilla | "La cotización ha sido validada y enviada exitosamente a Sisego Web." |
| Devolución a estado 0 y registro de observaciones | `MSG-FIJ-797` | `REJECT_SUCCESS` | Gestión de Operaciones | Resetea estado a 0 devolviendo expediente a la EECC | "La cotización fue rechazada correctamente y devuelta a la empresa colaboradora." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 187 bajo el permiso padre 226.
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda aprobación o rechazo debe registrar usuario, marca temporal y estados origen/destino en bitácoras.
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las cotizaciones se rigen por la máquina de estados oficial, admitiendo validación únicamente en estado `PDT CONFIRMACION (4)`.
- **RN-FIJ-002 (Control de Presupuesto y Partidas):** Los costos aprobados deben corresponder estrictamente a los precios unitarios normativos y baremos aprobados.
- **RN-FIJ-013 (Sincronización Bidireccional con SMART Sisego):** La aprobación gatilla mandatoriamente la invocación síncrona al servicio comercial `cotizarEstudio`.
- **RN-FIJ-015 (Validación de Evidencias Técnicas):** Ninguna cotización puede aprobarse sin la previa verificación de sus archivos KML y sustentos de diseño.
- **RN-FIJ-016 (Auditoría de Reasignaciones Territoriales):** Las validaciones respetan la demarcación geográfica de jefaturas y centrales asignadas.
- **RN-FIJ-017 (Inmutabilidad de Expedientes Validados):** Una vez aprobada y despachada a Sisego Web, la cotización no admite modificaciones en sus montos base.
- **RN-FIJ-018 (Consistencia de Cálculo Presupuestal):** El costo total debe ser equivalente exacto a la suma de materiales + mano de obra + costo de diseño.
- **RN-FIJ-019 (Auditoría de Doble Asiento en Bitácora):** La aprobación asienta concurrentemente los estados lógicos 5 y 1 en la tabla `log_cotizacion_ind`.
- **RN-FIJ-020 (Notificación Inmediata de Devolución):** El rechazo reinicia el estado a 0 y emite una alerta operativa a la contrata asignada para su subsanación.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Revisión, Aprobación y Rechazo de Cotizaciones Sisegos [HU-FIJ-037]
* **Propósito Operativo:** Proveer una consola interactiva para auditar cotizaciones en espera de confirmación (`estado = 4`), inspeccionar fichas técnicas y dictaminar su aprobación con despacho de trama presupuestal a Sisego Web o su rechazo con devolución documentada a la EECC.
* **Criterios de Entrada:** Usuario autenticado con rol de Validador PQT / Gestor de Obra y Permiso DB 187. Criterios de filtrado opcionales por subproyecto y EECC.
* **Lógica de Decisión:** Consulta `planobra_cluster` y `cotizacion_validar` filtrando por `estado = 4`. En aprobación, valida consistencia de importes, actualiza `flg_validacion = 1`, `estado = 1`, asienta logs de auditoría e invoca síncronamente `cotizarEstudio` de la API SMART. En rechazo, captura observaciones, actualiza `flg_validacion = 2`, resetea `estado = 0` y notifica a la contratista.
* **Resultado y Efecto:** Transición de estado a pendiente de aprobación con sincronización en Sisego Web o retorno a fase de cotización para subsanación.
* 📌 *Traza Legacy:* Reemplaza `cf_cotizacion/C_bandeja_validacion_cotizacion/index`, `filtrarValidCotizacion`, `validarEnviarCotizacion`, `rechazarCotizacion` y la vista `v_bandeja_validacion_cotizacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Sistema Comercial Sisego Web / API SMART:** Recibe los costos valorizados aprobados para viabilizar la venta ante el cliente comercial.
2. **Bandeja de Aprobación de Cotizaciones:** Recibe los expedientes en `estado = 1` para la aprobación financiera y emisión de solicitud de OC.
3. **Bandeja de Cotización de la EECC:** Recibe las solicitudes rechazadas en `estado = 0` para ajuste y reingreso de presupuesto.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Aprobación Conforme y Despacho a Sisego Web (Happy Path)**
  * **Dado que** el Validador PQT accede con Permiso DB 187 a `/getBandejaValidCotizacion`,
  * **Cuando** selecciona una cotización en estado 4 y pulsa "Aprobar Cotización" confirmando los montos,
  * **Entonces** el sistema actualiza el estado a 1 en base de datos, envía la trama síncrona a la API SMART, registra el log en `log_sigoplus`, emite `MSG-FIJ-796` y remueve el expediente de la bandeja de confirmación.

* **Escenario 2: Rechazo Técnico y Devolución a la Empresa Colaboradora**
  * **Dado que** el validador identifica inconsistencias en los metrados declarados por la EECC,
  * **Cuando** abre el modal de rechazo, ingresa las observaciones normativas y confirma la acción,
  * **Entonces** el sistema resetea el estado a 0, asienta el log de auditoría en `log_cotizacion_ind`, emite `MSG-FIJ-797` y devuelve el expediente a la contrata.

* **Escenario 3: Alerta por Falla de Comunicación con API Sisego Web**
  * **Dado que** el sistema intenta enviar la trama presupuestal a la API SMART pero el servicio externo reporta error de servidor o timeout,
  * **Cuando** se captura la respuesta fallida,
  * **Entonces** el sistema registra el incidente en `log_sigoplus`, notifica al usuario la alerta `MSG-FIJ-795` y preserva la consistencia de los datos en base de datos.

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Validador CoE | Reestructuración canónica integral a 8 secciones según SKILL.md: matriz RACI, precondiciones de dominio, modalidades 3.1 a 3.3, diagramas Mermaid con lenguaje 100% de negocio, matriz SSOT de excepciones (`MSG-FIJ-791` a `797`), reglas de negocio (`RN-GLO-001`, `002`, `RN-FIJ-001`, `002`, `013`, `015..020`), y alineación INVEST 1:1 con 5 ejes operativos para microhistoria (`HU-FIJ-037`). |
