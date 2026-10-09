---
flow_id: "SUBFLUJO-HUB-010-03"
domain: "fija"
subdomain: "hublean"
status: "APROBADO"
module: "Mantenimiento"
title: "Sub-Flujo 03: Pestaña Log Movimientos (Auditoría Técnica)"
route: "getAdmUsuario#tabLog"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-LOG-001
  - RN-LOG-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Auditor de Seguridad y Cumplimiento"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []
child_stories:
  - "HU-FIJ-071"
permission_db_id: 431
fg_modulo: 3
---

# Flujo Oficial de Negocio: Sub-Flujo 03: Pestaña Log Movimientos (Auditoría Técnica)

> **Identificador Único:** `SUBFLUJO-HUB-010-03`  
> **Dominio / Subdominio:** Fija / HubLean (Co-administración transversal con Dominio +Despliegue)  
> **Ruta Principal (HTTP/REST):** `getAdmUsuario#tabLog`  
> **Controlador Backend:** `controllers/cf_hublean_mantenimiento/C_adm_usuario.php`  
> **Modelo de Datos:** `models/mf_hublean_mantenimiento/m_adm_usuario.php`  
> **Vista de Interfaz:** `views/vf_hublean_mantenimiento/v_adm_usuario.php`  
> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC / Auditor de Seguridad (Permiso DB: `431`)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Proporcionar una consola centralizada de auditoría técnica y trazabilidad forense de **solo lectura**, encargada de registrar cronológicamente cada acción y transacción ejecutada en el módulo de administración de usuarios (altas, modificaciones, reseteos de contraseñas, cambios de estado y reconfiguraciones de perfiles/permisos).

### 1.2 Tabla de Trazabilidad (`#tbAdmLog`)
La pestaña **Log Movimientos** despliega una grilla inmutable que transparenta el impacto de cada operación técnica sobre la base de datos:

| Columna | Etiqueta UI | Tipo de Dato | Significado y Regla Operativa |
| :--- | :--- | :--- | :--- |
| **NRO** | `NRO` | Numérico | Correlativo secuencial de auditoría. |
| **USUARIO** | `USUARIO` | Texto / Login | Cuenta y nombre del operador o servicio que ejecutó la acción (ej. `Soporte`, `Admin_Fija`). |
| **FECHA** | `FECHA` | Timestamp | Marca temporal precisa con formato homologado: `YYYY-MM-DD HH:MM:SS`. |
| **DESCRIPCIÓN** | `DESCRIPCIÓN` | Texto Descriptivo | Glosa clara y legible del evento ejecutado (ej. *"Se actualizó el estado del usuario"*, *"Se registró un nuevo usuario"*). |
| **JSON** | `JSON` | Bloque Texto / Code | Payload íntegro en formato JSON serializado con los valores anteriores y modificados en las tablas de la base de datos. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operacional de Auditoría (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_disparo ["1. Disparador Transaccional"]
        act_op["⚡ Operación Ejecutada en Módulo:<br>• Alta de usuario o perfil<br>• Edición de ficha o permisos<br>• Restablecimiento de contraseña<br>• Conmutación de estado (Activar/Inactivar)"]
        act_backend["⚙️ Backend Controller procesa la transacción"]
    end

    subgraph sub_ingesta ["2. Ingesta Asíncrona de Log"]
        act_build_payload["📦 Serializar Payload de Auditoría:<br>• Usuario operador (sesión)<br>• Timestamp actual (YYYY-MM-DD HH:MM:SS)<br>• Descripción del evento<br>• Snapshot JSON de campos modificados"]
        act_insert_log["💾 INSERT INTO log_adm_configuracion<br>(inmutable, append-only)"]
    end

    subgraph sub_consulta ["3. Consulta de Auditoría (Pestaña Log Movimientos)"]
        start_log(["🟢 Usuario con Permiso accede a Pestaña Log Movimientos"])
        act_fetch_logs["📥 Cargar Registros de log_adm_configuracion"]
        act_render_table["📊 Renderizar Tabla tbAdmLog con Columnas:<br>NRO, USUARIO, FECHA, DESCRIPCIÓN, JSON"]
        end_log(["🔴 Fin: Bitácora de Trazabilidad Disponible"])
    end

    act_op --> act_backend
    act_backend --> act_build_payload
    act_build_payload --> act_insert_log

    start_log --> act_fetch_logs
    act_fetch_logs --> act_render_table
    act_render_table --> end_log
```

---

## 3. Matriz de Componentes UI y Datos de Negocio

### 3.1 Componentes de Interfaz

| ID Elemento HTML | Etiqueta en Pantalla | Tipo Componente | Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#tabLog` | Pestaña Log Movimientos | Tab Navigation | Activa la vista de auditoría. |
| `#tbAdmLog` | Tabla de Trazabilidad | DataGrid (Read-Only) | Despliega los logs con orden descendente por fecha. |
| `#jsonContainer` | Visualizador de Payload | Preformatted Text / Code | Permite inspeccionar el objeto JSON completo por cada fila. |

### 3.2 Estructura del Payload JSON de Auditoría
El campo `JSON` captura la foto de los datos afectados. Ejemplo representativo:

```json
{
  "evento": "ACTUALIZAR_ESTADO_USUARIO",
  "id_usuario_afectado": 1420,
  "usuario_afectado": "jgarcia",
  "operador": "soporte_central",
  "cambios": {
    "flg_estado_anterior": 1,
    "flg_estado_nuevo": 0
  },
  "ip_origen": "10.240.12.85",
  "timestamp": "2026-10-09 18:20:15"
}
```

---

## 4. Reglas de Negocio Vinculadas

| Código | Regla de Negocio | Tipo | Criterio de Aceptación |
| :--- | :--- | :---: | :--- |
| **`RN-LOG-001`** | **Inmutabilidad y Persistencia Append-Only** | Integridad / Seguridad | Los registros de auditoría no pueden ser editados ni eliminados bajo ninguna circunstancia desde la interfaz ni por operaciones de usuario. |
| **`RN-LOG-002`** | **Estructura Estricta de Campos y Timestamp** | Trazabilidad | Todo evento debe registrarse obligatoriamente con Timestamp en formato `YYYY-MM-DD HH:MM:SS`, usuario responsable, descripción clara y el bloque JSON con el payload de cambios. |
| **`RN-LOG-003`** | **Cobertura Integral de Eventos de Seguridad** | Seguridad | Ninguna acción administrativa (alta, baja, cambio de contraseña o permisos) puede completarse sin la confirmación de escritura en la bitácora de auditoría. |

---

## 5. Escenarios de Excepción y Notificaciones

| Código | Condición de Disparo | Comportamiento del Sistema | Mensaje Desplegado en Pantalla |
| :--- | :--- | :--- | :--- |
| `EX-LOG-001` | Intento de manipulación manual o edición de fila en la grilla de logs. | La interfaz bloquea la interacción al ser componentes de solo lectura. | *(No editable por interfaz)* |
| `EX-LOG-002` | Error de parseo o bloque JSON extenso. | El visor trunca visualmente con botón "Ver más" para expandir el bloque sin deformar la tabla. | *(Visualización colapsable de bloque JSON)* |
