---
flow_id: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
name: "Flujo Oficial de Bandeja Validación Cotización Sisegos"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 187
route: "/getBandejaValidCotizacion"
controller: "controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php"
view: "vf_cotizacion/v_bandeja_validacion_cotizacion.php"
model: "mf_cotizacion/m_bandeja_validacion_cotizacion.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-037"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
---

# Flujo Oficial de Bandeja Validación Cotización Sisegos

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php`  
> **Permiso ID:** `187` | **Ruta:** `/getBandejaValidCotizacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-037`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Bandeja Validación Cotización Sisegos** (`/getBandejaValidCotizacion`), gobernando el dictamen de aprobación o rechazo de los presupuestos de cotización individual en estado `PDT CONFIRMACION` (`pc.estado = 4`), la ejecución transaccional atómica en `cotizacion_validar` y `planobra_cluster`, la generación de logs de auditoría en `log_cotizacion_ind` y `log_sigoplus`, y la transmisión síncrona de la trama presupuestal hacia la API SMART / Sisego Web (`cotizarEstudio`).

### 1.2 Alcance
Aplica a los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) con permiso DB `187` activo. La consola permite filtrar expedientes pendientes de confirmación, evaluar costos (Materiales, Mano de Obra, Diseño), descargar evidencias ZIP, aprobar la cotización derivándola a Sisego Web o rechazarla devolviéndola a la EECC en estado `PDT COTIZACION`.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core / API SMART |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a Consola (/getBandejaValidCotizacion)** | **A / R** | C | I | **C** (Valida Permiso 187) |
| **2. Filtrado y Consulta de Expedientes (estado=4)** | **A / R** | C | I | **A** (Ejecuta `C_bandeja_validacion_cotizacion.php`) |
| **3. Aprobación y Transmisión Sisego (validarEnviarCotizacion)** | **A / R** | I | **A** | **A / R** (Commit BD + WS API SMART `cotizarEstudio`) |
| **4. Rechazo y Devolución a EECC (rechazarCotizacion)** | **A / R** | C | **A** | **A / R** (Reset `estado=0` + Commit BD) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:cotizacion:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:cotizacion:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:cotizacion:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Consola /getBandejaValidCotizacion (Permiso DB 187)"] --> act_init["Acceder a la Consola de Validación de Cotizaciones Sisego"]
    
    act_init --> act_filter["Seleccionar Filtros de Búsqueda (Subproyecto, EECC, Jefatura, Situación)"]
    act_filter --> act_sql["Consultar Registros con pc.estado = 4 (PDT CONFIRMACION)"]
    act_sql --> act_render["Desplegar Grilla #data-table con 12 Columnas y Botones de Acción"]
    
    act_render --> gw_eval{"❓ ¿Decisión del Validador TDP sobre la Cotización?"}
    
    gw_eval -- "Aprobar Cotización" --> act_open_conf["Abrir Modal de Confirmación (#modalAlertaConfirmacion)"]
    act_open_conf --> act_post_approve["Registrar Transacción de validarEnviarCotizacion con 8 Parámetros"]
    
    act_post_approve --> gw_val_input{"❓ ¿Sesión Activa y Parámetros Obligatorios Válidos?"}
    
    gw_val_input -- "No (Sesión caducada o Campo nulo)" --> act_err_input["Lanzar Excepción de Validación y Cancelar Ejecución"]
    act_err_input --> end_err_input["🔴 Operación Rechazada por Error de Entrada"]
    
    gw_val_input -- "Sí" --> act_start_trans["Iniciar Persistencia de Datos (trans_begin)"]
    act_start_trans --> act_db_valid["Actualizar cotizacion_validar (flg_validacion = 1, fecha_validacion = NOW)"]
    act_db_valid --> act_db_cluster["Actualizar planobra_cluster (estado = 1 PDT APROBACION, flg_rech_conf_ban_conf = 1)"]
    act_db_cluster --> act_db_log["Insertar Audit Logs en log_cotizacion_ind (estados 5 y 1)"]
    
    act_db_log --> gw_trans_ok{"❓ ¿Persistencia de Datos Exitosa en BD?"}
    
    gw_trans_ok -- "No (Falla en Update/Insert)" --> act_rollback["Ejecutar trans_rollback y Notificar Error Interno"]
    act_rollback --> end_err_db["🔴 Transacción Anulada por Error de Base de Datos"]
    
    gw_trans_ok -- "Sí" --> act_commit["Ejecutar Confirmar Transacción BD para Consolidar Cambios"]
    act_commit --> act_build_json["Armar Payload Respuesta Estructurada (codigo, materiales, mano_obra, nodo, duracion, tipo_diseno, diseno, ebc)"]
    act_build_json --> act_ws_smart["Enviar HTTP Registrar Transacción de Negocioíncrono a API SMART Sisego Web (cotizarEstudio)"]
    
    act_ws_smart --> gw_ws{"❓ ¿Respuesta de API SMART Sisego Web?"}
    
    gw_ws -- "Exitosa (error=0 / Respuesta vacía)" --> act_log_sig_ok["Registrar Log en log_sigoplus (COTIZACION INDIVIDUAL VALIDA)"]
    act_log_sig_ok --> act_refresh_ok["Re-consultar Expedientes pc.estado = 4 y Refrescar Grilla UI"]
    act_refresh_ok --> end_appr_ok["🔴 Cotización Aprobada y Transmitida Exitosamente a Sisego Web"]
    
    gw_ws -- "Fallida (error != 0)" --> act_log_sig_err["Registrar Log de Falla en log_sigoplus (FALLA RESPUESTA HOSTING)"]
    act_log_sig_err --> act_refresh_err["Notificar Alerta 'No llega la cotización a sisego web'"]
    act_refresh_err --> end_appr_err["🔴 Alerta de Integración Sisego Web Emitida"]
    
    gw_eval -- "Rechazar Cotización" --> act_open_rech["Abrir Modal de Rechazo (#modalAlertaRechazar) e Ingresar Observación"]
    act_open_rech --> act_post_rech["Registrar Transacción de rechazarCotizacion con observacion"]
    act_post_rech --> act_db_rech["Actualizar cotizacion_validar (flg_validacion=2) y Resetear planobra_cluster (estado=0 PDT COTIZACION)"]
    act_db_rech --> act_log_rech["Insertar Log en log_cotizacion_ind (estado=6) y Ejecutar Confirmar Transacción BD"]
    act_log_rech --> end_rech_ok["🔴 Cotización Rechazada y Devuelta a EECC para Re-cotización"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as VALIDADOR PQT (ID: 51) / Usuario Autorizado
    participant FE as Consola UI (Vista de Pantalla)
    participant BE as Controller Orquestador Backend
    participant DB as Repositorio Base de Datos (cotizacion_validar / planobra_cluster)
    participant WS as API SMART Sisego Web (cotizarEstudio)

    U->>FE: 1. Accede a /getBandejaValidCotizacion
    FE->>BE: 2. Solicita datos de bandeja (filtrarValidCotizacion)
    BE->>DB: 3. Consulta registros pc.estado = 4 (getBandejaDataValidacion)
    DB-->>BE: 4. Retorna dataset de expedientes pendientes de confirmación
    BE-->>FE: 5. Renderiza grilla #data-table (12 columnas)

    alt Escenario A: Aprobación y Transmisión a Sisego Web (validarEnviarCotizacion)
        U->>FE: 6. Hace clic en Aprobar (openModalAlertaConfirmacion) y confirma
        FE->>BE: 7. Envía Registrar Transacción de /validarEnviarCotizacion (costo MO, Mat, Nodo, Diseño, EBC)
        BE->>BE: 8. Valida idPersonaSession, codigo_cotizacion e idTipoDiseno
        BE->>DB: 9. Inicia transacción SQL (trans_begin)
        BE->>DB: 10. Actualizar Registros cotizacion_validar SET flg_validacion=1, fecha_validacion=Fecha y Hora Actual
        BE->>DB: 11. Actualizar Registros planobra_cluster SET estado=1 (PDT APROBACION), flg_rech_conf_ban_conf=1
        BE->>DB: 12. Inscribir Registro INTO log_cotizacion_ind (estados 5 y 1)
        BE->>DB: 13. Confirma transacción SQL (trans_commit)
        BE->>BE: 14. Recupera ficha (getRowCotizacion) y arma Payload Respuesta Estructurada (10 atributos)
        BE->>WS: 15. Envía HTTP Registrar Transacción de Negocioíncrono a API SMART (cotizarEstudio)
        WS-->>BE: 16. Retorna respuesta del webservice
        BE->>DB: 17. Inscribir Registro INTO log_sigoplus (COTIZACION INDIVIDUAL VALIDA)
        BE->>BE: 18. Re-ejecuta Consultar Matriz de Validaciones Sisego
        BE-->>FE: 19. Retorna Respuesta Estructurada {error: 0, tablaBandeja: '...'}
        FE-->>U: 20. Muestra notificación 'Se ingreso correctamente' y refresca pantalla
    else Escenario B: Rechazo y Devolución a EECC (rechazarCotizacion)
        U->>FE: 21. Hace clic en Rechazar (openModalAlertaRechazar), ingresa motivo y confirma
        FE->>BE: 22. Envía Registrar Transacción de /rechazarCotizacion (observacion)
        BE->>DB: 23. Inicia transacción SQL (trans_begin)
        BE->>DB: 24. Actualizar Registros cotizacion_validar SET flg_validacion=2
        BE->>DB: 25. Actualizar Registros planobra_cluster SET estado=0 (PDT COTIZACION), flg_rech_conf_ban_conf=2
        BE->>DB: 26. Inscribir Registro INTO log_cotizacion_ind (estado=6) y Confirmar Transacción BD
        BE-->>FE: 27. Retorna Respuesta Estructurada {error: 0, tablaBandeja: '...'}
        FE-->>U: 28. Muestra notificación 'Se rechazó correctamente' y devuelve expediente a EECC
    end
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 Canónica de Transiciones de Estado y Decisiones

| Estado Origen (`planobra_cluster.estado`) | Acción / Evento Disparador | Estado Destino (`estado`) | `flg_validacion` | Impacto Transaccional y Sistemas Externos |
| :--- | :--- | :--- | :---: | :--- |
| `PDT CONFIRMACION` (`4`) | Aprobar Cotización (`validarEnviarCotizacion`) | `PDT APROBACION` (`1`) | `1` | Actualiza `flg_validacion = 1`, establece `flg_rech_conf_ban_conf = 1`, inserta logs `5` y `1` en `log_cotizacion_ind`, transmite trama Respuesta Backend a API SMART (`cotizarEstudio`) y registra log en `log_sigoplus`. |
| `PDT CONFIRMACION` (`4`) | Rechazar Cotización (`rechazarCotizacion`) | `PDT COTIZACION` (`0`) | `2` | Actualiza `flg_validacion = 2`, resetea `estado = 0` (Devuelto a EECC), resetea `fecha_envio_cotizacion = NULL`, establece `flg_rech_conf_ban_conf = 2` e inserta log `6` en `log_cotizacion_ind`. |

---

## 4. Integración Asíncrona y Sistemas Externos (API SMART Sisego Web)

### 4.1 Endpoint Exponencial de Cotización (`cotizarEstudio`)
Al aprobar una cotización en `validarEnviarCotizacion()`, el orquestador backend envía de forma síncrona una petición HTTP Registrar Transacción de la API SMART de Sisego:
- **URL Target:** `{$api_smart_url}/cotizarEstudio`
- **Estructura del Payload Respuesta Backend:**
```json
{
  "codigo": "COT_2026_00192",
  "materiales": "12500.00",
  "mano_obra": "8450.50",
  "nodo": "LIM-04",
  "duracion": "30",
  "tipo_diseno": "2",
  "diseno": "1200.00",
  "comentario": "Cotización validada y aprobada por el Supervisor TDP.",
  "ebc": "EBC_LIMA_CENTRO",
  "nodo_otro_op": "NODO_CLARO_01"
}
```
- **Auditoría de Integración:** La respuesta de la API SMART se registra en la tabla `log_sigoplus` con el concepto `COTIZACION INDIVIDUAL VALIDA`.

---

## 5. Especificación de Componentes UI, Campos y Escenarios

### 5.1 Componentes de Interfaz y Modales Emergentes

| Componente UI / Elemento | Tipo | Función de Negocio |
| :--- | :--- | :--- |
| `#selectSubProyecto` / `#cmbEmpresaColab` | Dropdown Select2 | Filtra la grilla por subproyecto y contrata EECC. |
| `#modalAlertaConfirmacion` | Modal Diálogo | Confirmación de aprobación de cotización y envío a Sisego Web. |
| `#modalAlertaRechazar` | Modal Diálogo | Formulario de rechazo con área de texto para ingresar motivo/observación. |
| `#modalDatosSisegos` | Modal Diálogo | Muestra el detalle técnico y datos del expediente Sisego (`getDataDetalleCotizacionSisego`). |

### 5.2 Escenarios de Excepción y Manejo de Error

| ID Escenario | Condición | Comportamiento del Sistema | Mensaje Retornado al Usuario |
| :--- | :--- | :--- | :--- |
| `EXC-VAL-001` | Sesión de usuario expirada. | Bloquea la transacción y exige re-login. | `La sesión expiró, recargue la página.` |
| `EXC-VAL-002` | Invocación sin código de cotización o tipo de diseño. | Cancela la ejecución sin modificar BD. | `error, no tiene codigo de cotización.` |
| `EXC-VAL-003` | API SMART Sisego no responde o retorna error. | Mantiene los cambios en BD y registra falla en `log_sigoplus`. | `No llega la cotización a sisego web` |

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Significado Transaccional |
| :--- | :---: | :--- | :--- |
| `cotizacion_validar` | Actualizar Registros | `flg_validacion`, `fecha_validacion`, `id_usuario_valida` | Registra el dictamen de validación (`1`=Validado, `2`=Rechazado). |
| `planobra_cluster` | Actualizar Registros | `estado`, `flg_rech_conf_ban_conf`, `fecha_envio_cotizacion`, `usuario_envio_cotizacion` | Actualiza estado a `1` (Aprobación) o resetea a `0` (Devuelto a EECC). |
| `log_cotizacion_ind` | Inscribir Registro | `codigo_cluster`, `fecha`, `id_usuario`, `estado` | Auditoría de estados (Log `5` y `1` al aprobar; Log `6` al rechazar). |
| `log_sigoplus` | Inscribir Registro | `opcion`, `codigo_cluster`, `trama`, `respuesta`, `estado` | Registro de trazabilidad del envío de la trama presupuestal a la API SMART. |

---

## 8. Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `187`, Padre `224`).
- `RN-GLO-002`: Protocolo de Autenticación y Validez de Sesión.
- `RN-FIJ-001`: Invariante de Estados de Itemplan y Cluster de Cotización.
- `RN-FIJ-002`: Protocolo de Validación, Confirmación y Devolución de Presupuestos Sisego.

---

## 9. Desensamblado Empírico Físico-Lógico AS-IS 1:1

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/application//getBandejaValidCotizacion`  
> **ID Permiso DB:** `187` (`BANDEJA VALIDACION COTIZACION`, Padre ID `224`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_bandeja_validacion_cotizacion.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_bandeja_validacion_cotizacion.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `m_bandeja_validacion_cotizacion.php` (`application/models/mf_cotizacion/`)  
> **JavaScript UI:** `js_bandeja_validacion_cotizacion.js` (`public/js/js_cotizaciones/`)  
> **Tablas DB Involucradas:** `cotizacion_validar`, `planobra_cluster`, `log_cotizacion_ind`, `log_sigoplus`, `pqt_central`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 5 componentes: Controlador, Vista, JS, Modelo SQL e Integración API SMART)

### 9.1 Objetivo Técnico del Módulo
Consola de validación y dictamen de cotizaciones Sisego en estado `PDT CONFIRMACION` (`pc.estado = 4`). Permite la aprobación transaccional con notificación a la API SMART (`cotizarEstudio`) o la devolución del expediente a la contrata EECC en estado `0` (`PDT COTIZACION`).

### 9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a /getBandejaValidCotizacion (Permiso DB 187)"] --> act_init["Cargar Controller Orquestador Backend -> Cargar Consola Principal"]
    
    act_init --> act_combos["Recuperar Catálogos: getAllZonal, getNewAllJefatura, getAllEECC"]
    act_combos --> act_view["Cargar Vista Vista de Pantalla"]
    
    act_view --> act_filter["Registrar Transacción de filtrarValidCotizacion() con parámetros de filtro"]
    act_filter --> act_sql["Ejecutar getBandejaDataValidacion en Modelo de Datos"]
    act_sql --> act_table["Desplegar Grilla #data-table con 12 columnas"]
    
    act_table --> gw_eval{"❓ ¿Acción Seleccionada por Validador?"}
    
    gw_eval -- "Aprobar Cotización" --> act_open_conf["JS openModalAlertaConfirmacion() -> Cargar data de botón"]
    act_open_conf --> act_post_appr["Registrar Transacción de Negocio() con 8 parámetros"]
    act_post_appr --> act_trans_appr["Iniciar Transacción BD -> updateValid(flg_validacion=1) -> updateClusterPadre(estado=1)"]
    act_trans_appr --> act_log_appr["insertLogCotizacionInd(estado=5 y estado=1) -> Confirmar Transacción BD"]
    act_log_appr --> act_ws["Registrar Transacción de Negocio(api_smart/cotizarEstudio, dataSend)"]
    act_ws --> act_sig["saveLogSigoplus(COTIZACION INDIVIDUAL VALIDA)"]
    act_sig --> end_appr["🔴 Cotización Aprobada y Transmitida a Sisego"]
    
    gw_eval -- "Rechazar Cotización" --> act_open_rech["JS openModalAlertaRechazar() -> Ingresar Observación"]
    act_open_rech --> act_post_rech["Registrar Transacción de Negocio() con observacion"]
    act_post_rech --> act_trans_rech["Iniciar Transacción BD -> updateValid(flg_validacion=2) -> updateClusterPadre(reset estado=0)"]
    act_trans_rech --> act_log_rech["insertLogCotizacionInd(estado=6) -> Confirmar Transacción BD"]
    act_log_rech --> end_rech["🔴 Cotización Devuelta a EECC (estado=0)"]
```

### 9.3 Desensamblado Exhaustivo Paso a Paso de `validarEnviarCotizacion()`

El método `validarEnviarCotizacion()` en `C_bandeja_validacion_cotizacion.php` constituye la rutina transaccional crítica para la aprobación de la cotización y su notificación hacia Sisego Web. A continuación se desglosa al máximo nivel de detalle físico:

#### 9.3.1 Ingesta de Parámetros Registrar Transacción de Negocio Validaciones de Entrada
1. **Recuperación de Parámetros de Entrada:**
   - `$codigoCotizacion = $this->input->post('codigo_cotizacion');` (Código del cluster Sisego).
   - `$costo_mo_total = $this->input->post('costo_mo_total');` (Monto total de Mano de Obra).
   - `$nodo = $this->input->post('nodo');` (Código de nodo MDF / Central).
   - `$costo_mat = $this->input->post('costo_mat');` (Monto total de materiales).
   - `$idTipoDiseno = $this->input->post('idTipoDiseno');` (Tipo de diseño técnico).
   - `$duracion = $this->input->post('duracion');` (Plazo de ejecución en días).
   - `$costo_diseno = $this->input->post('costo_diseno');` (Monto del costo de diseño).
   - `$cod_ebc = $this->input->post('cod_ebc');` (Código EBC si aplica).
2. **Validaciones de Seguridad y Obligatoriedad:**
   - Obten el usuario de sesión: `$idUsuario = $this->session->userdata('idPersonaSession');`.
   - Si `$idUsuario` es nulo o vacío $\rightarrow$ arroja `Exception('La sesión expiró, recargue la página.')`.
   - Si `$codigoCotizacion` es nulo $\rightarrow$ arroja `Exception('error, no tiene codigo de cotización.')`.
   - Si `$idTipoDiseno` es nulo $\rightarrow$ arroja `Exception('error, no tiene tipo diseño.')`.

#### 9.3.2 Operaciones Transaccionales SQL Backend (`$this->db->trans_begin()`)
1. **Paso A - Actualización de Validación en `cotizacion_validar`:**
   - Invoca `$this->m_bandeja_validacion_cotizacion->updateValid($codigoCotizacion, $arrayData)` con:
     ```php
     $arrayData = array(
         'fecha_validacion'  => $this->fechaActual(),
         'id_usuario_valida' => $idUsuario,
         'flg_validacion'    => 1
     );
     ```
   - Ejecuta SQL: `Actualizar Registros cotizacion_validar SET flg_validacion = 1, fecha_validacion = Fecha y Hora Actual, id_usuario_valida = $idUsuario WHERE codigo_cluster = $codigoCotizacion AND flg_validacion = 0;`
   - Si `$data['error'] == EXIT_ERROR` $\rightarrow$ arroja `Exception('Error interno al registrar.')`.
2. **Paso B - Cambio de Estado del Cluster en `planobra_cluster`:**
   - Invoca `$this->m_bandeja_cluster->updateClusterPadre($codigoCotizacion, $dataUpdate)` con:
     ```php
     $dataUpdate = array(
         'estado'                   => 1, // PDT APROBACION
         'flg_rech_conf_ban_conf'   => 1,
         'fecha_envio_cotizacion'   => $this->fechaActual(),
         'usuario_envio_cotizacion' => $idUsuario
     );
     ```
   - Transiciona el expediente de `estado = 4` (`PDT CONFIRMACION`) a **`estado = 1` (`PDT APROBACIÓN`)**.
   - Si la actualización falla $\rightarrow$ arroja `Exception('Error interno al registrar.')`.
3. **Paso C - Generación de Logs de Auditoría en `log_cotizacion_ind`:**
   - Inserta el primer registro de auditoría con `estado = 5` (Transición intermedia):
     `insertLogCotizacionInd(['codigo_cluster' => $codigoCotizacion, 'fecha' => Fecha y Hora Actual, 'id_usuario' => $idUsuario, 'estado' => 5])`
   - Inserta el segundo registro de auditoría con `estado = 1` (Aprobado):
     `insertLogCotizacionInd(['codigo_cluster' => $codigoCotizacion, 'fecha' => Fecha y Hora Actual, 'id_usuario' => $idUsuario, 'estado' => 1])`
   - Si alguna inserción falla $\rightarrow$ ejecuta `$this->db->trans_rollback()` y lanza `Exception('error, al insertar el log.')`.
4. **Paso D - Consolación de la Persistencia de Datos:**
   - Ejecuta `$this->db->trans_commit();` asegurando la persistencia permanente en base de datos.

#### 9.3.3 Preparación de Trama e Integración con API SMART Sisego Web (`cotizarEstudio`)
1. **Recuperación de Ficha de Cotización:**
   - Recupera la información complementaria de la cotización: `$infoCoti = $this->m_utils->getRowCotizacion($codigoCotizacion);`
2. **Construcción del Payload Respuesta Backend `$dataSend`:**
   - `codigo` $\leftarrow$ `$codigoCotizacion`
   - `materiales` $\leftarrow$ `$costo_mat`
   - `mano_obra` $\leftarrow$ `$costo_mo_total`
   - `nodo` $\leftarrow$ `$nodo`
   - `duracion` $\leftarrow$ `$duracion`
   - `tipo_diseno` $\leftarrow$ `$idTipoDiseno`
   - `diseno` $\leftarrow$ `$costo_diseno`
   - `comentario` $\leftarrow$ `$infoCoti['comentario']`
   - `ebc` $\leftarrow$ `$cod_ebc`
   - `nodo_otro_op` $\leftarrow$ `$infoCoti['nodo_otro_operador']`
3. **Invocación HTTP Registrar Transacción de Webservice:**
   - Endpoint target: `$url = $this->config->item('api_smart', 'api') . 'cotizarEstudio';`
   - Ejecuta la petición síncrona: `$response = $this->m_utils->sendDataToURL($url, $dataSend);`

#### 9.3.4 Evaluación del Resultado del WS e Inserción en `log_sigoplus`
1. **Si `$response` es nulo o vacío:**
   - Registra en `log_sigoplus` con el estado `1` (Trama completada con respuesta vacía):
     `saveLogSigoplus('COTIZACION INDIVIDUAL VALIDA - RESPUESTA VACIA', $codigoCotizacion, NULL, NULL, NULL, NULL, NULL, 'TRAMA COMPLETADA', 'OPERACION REALIZADA CON EXITO: '.strtoupper($response->mensaje), 1, 3, $response);`
2. **Si `$response->error == EXIT_SUCCESS` (Respuesta Exitosa):**
   - Registra traza exitosa en `log_sigoplus`:
     `saveLogSigoplus('COTIZACION INDIVIDUAL VALIDA', $codigoCotizacion, NULL, NULL, NULL, NULL, NULL, 'TRAMA COMPLETADA', 'OPERACION REALIZADA CON EXITO: '.strtoupper($response->mensaje), 1, 3, $response);`
3. **Si `$response->error != EXIT_SUCCESS` (Error en Sisego Web):**
   - Establece `$data['error'] = EXIT_ERROR; $data['msj'] = 'No llega la cotización a sisego web';`
   - Registra traza de falla en `log_sigoplus`:
     `saveLogSigoplus('COTIZACION INDIVIDUAL VALIDA', $codigoCotizacion, NULL, NULL, NULL, NULL, NULL, 'FALLA EN LA RESPUESTA DEL HOSTING', strtoupper($response->mensaje), 2, 3, $response);`

#### 9.3.5 Refresco de Grilla UI y Entrega de Respuesta Respuesta Backend
1. Re-ejecuta la consulta de bandeja para devolver la grilla actualizada excluyendo la cotización procesada:
   `$data['tablaBandeja'] = $this->Consultar Matriz de Validaciones Sisego;`
2. Responde con el objeto Respuesta Backend codificado en UTF-8: `echo json_encode(array_map('utf8_encode', $data));`

### 9.4 Permisos DB y Seguridad RBAC
- **ID Permiso Hijo:** `187` (`BANDEJA VALIDACION COTIZACION`).
- **ID Permiso Padre:** `224` (`ID_PERMISO_PADRE_NUEVO_MODELO_COTIZACION`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 224, 187, 2);`