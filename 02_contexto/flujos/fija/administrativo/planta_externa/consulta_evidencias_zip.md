---
flow_id: "FL-FIJ-ADM-032"
name: "Flujo de Consulta Evidencias Zip"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "APROBADO"
permission_db_id: 1031
route: "/mConsultaZip"
controller: "controllers/cf_consultazip/c_consultazip.php"
view: "views/vf_consultaZip/v_consultaZip.php"
---

# Flujo de Consulta Evidencias Zip

> **Identificador del Flujo:** `FL-FIJ-ADM-032`  
> **Categoría / Sección:** `Administrativo Planta Externa`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_consultazip/c_consultazip.php`  
> **Vista Principal HTML:** `views/vf_consultaZip/v_consultaZip.php`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión operativa y control administrativo del subflujo Consulta Evidencias Zip en el sistema de Red Fija. Garantiza la trazabilidad transaccional, el cumplimiento de las reglas de negocio `RN-FIJ-001` a `RN-FIJ-020` y la consistencia con las bases de datos operacionales de Plan Obra 2.0.

### 1.2 Alcance
Aplica a los analistas de gestión administrativa de Red Fija, supervisores de operaciones, administradores de finanzas y contratos, Empresas Colaboradoras (EECC) y módulos de soporte de Plan Obra 2.0.

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Operación en Consola (/mConsultaZip)"]
        st_start(["🟢 Inicio: Acceso a Módulo de Consulta Evidencias Zip"]) --> act_filters["📋 Definir Filtros Zonal, Estado y Subproyecto"]
        act_filters --> act_action["🖱️ Solicitar Procesamiento de Datos de Obra (#btnProcesar)"]
    end

    subgraph sub_engine ["2. Procesamiento y Reglas de Negocio"]
        act_action --> gw_rbac{"❓ ¿Permiso DB 1031 Autorizado?"}
        gw_rbac -->|Sí| act_eval["⚡ Validación Operativa en Backend<br>Verificación de Reglas RN-FIJ-001 y Estado de Obra"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Permiso Insuficiente (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Validación Operativa Conforme?"}
        gw_result -->|Aprobado| act_db["💾 Guardar Cambios en Base de Datos"]
        gw_result -->|Rechazado| act_quiebre["⚠️ Registrar Incidencia en Trazabilidad Operativa"]
    end

    subgraph sub_output ["3. Salida Operativa y Notificación"]
        act_db --> act_render["📊 Actualizar Grilla de Datos en Pantalla (#contTabla)"]
        act_quiebre --> act_alert["🔔 Mostrar Alerta Informativa de Inconsistencia"]
        act_render --> st_end(["🔴 Fin: Gestión de de Consulta Evidencias Zip Finalizada"])
        act_alert --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Gestor Autorizado
    participant UI as Vista Web de Consola
    participant Backend as Componente Orquestador Backend
    participant Modelo as Modelo Transaccional
    participant DB as Base de Datos Operacional

    Usuario->>UI: 1. Accede al Módulo de de Consulta Evidencias Zip (/mConsultaZip)
    UI->>Backend: 2. Transmite solicitud de consulta inicial
    Backend-->>UI: 3. Carga interfaz de consola con tabla y filtros

    Usuario->>UI: 4. Selecciona registro y ejecuta confirmación (#btnEjecutar)
    UI->>Backend: 5. Transmite parámetros de operación en segundo plano
    Backend->>Backend: 6. Evalúa Permiso DB 1031 y validez de negocio

    alt Transacción Conforme
        Backend->>Modelo: 7a. Consultar o actualizar estado operativo
        Modelo->>DB: 8a. Registrar cambios en almacenamiento
        DB-->>Modelo: 9a. Confirmación de almacenamiento exitosa
        Modelo-->>Backend: 10a. Retorna conjunto de datos actualizado
        Backend-->>UI: 11a. Retorna confirmación de procesamiento exitoso
        UI-->>Usuario: 12a. Actualiza tabla y despliega notificación de confirmación
    else Inconsistencia / Sin Permiso
        Backend-->>UI: 11b. Retorna informe de rechazo operativo
        UI-->>Usuario: 12b. Muestra mensaje informativo de observación
    end
```

## 3. Matriz de Roles y Responsabilidades (RACI)

| Rol / Actor | Función Principal | R | A | C | I |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Gestor Administrativo** | Registro, control y aprobación de transacciones operativas | **R** | **A** | C | I |
| **Analista de Red Fija** | Control de calidad, auditoría y seguimiento presupuestal | C | A | **R** | I |
| **Empresa Colaboradora (EECC)** | Consulta de estados, avances y partidas aplicables | I | I | C | **R** |
| **Plataforma Plan Obra 2.0** | Orquestación, validación de negocio y persistencia DB | **R** | **A** | I | I |

---





### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4. Catálogo de Componentes de Interfaz y Endpoints REST/Petición Asíncrona

#



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4.1 Componentes de Interfaz UI
- **Consola de Control:** Formulario estructurado con controles de selección, filtros y tabla DataTables.
- **Acciones Operativas:** Botones de Registro, Aprobación, Edición, Cambio de Estado y Exportación Multiformato.

#



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4.2 Endpoints Operativos Backend
- `GET /mConsultaZip`: Carga de consola y consulta de registros (`id_permiso: 1031`).
- `POST /mConsultaZip`: Procesamiento y persistencia de transacciones administrativas.

---

## 5. Reglas de Negocio, Validaciones y Contratos de Datos

- **RN-FIJ-001 (Control de Acceso por Perfil):** Requiere autenticación activa y validación de `id_permiso: 1031` en la matriz RBAC.
- **RN-FIJ-002 (Integridad Referencial de Obras):** Prohibida la modificación física de registros asociados a Obras / Itemplans en curso.
- **RN-FIJ-003 (Auditoría Transaccional):** Se almacena registro de id_usuario, timestamp e IP en cada cambio de estado administrativo.


#



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4.3 Estructura de Campos Exportados
| Columna | Descripción de Campo de Negocio | Tipo de Dato | Origen DB |
|:---|:---|:---|:---|
| `Itemplan` | Código único identificador de la obra | `VARCHAR(13)` | `planobra.itemplan` |
| `Subproyecto` | Nombre del subproyecto asociado | `VARCHAR(100)` | `subproyecto.subProyectoDesc` |
| `Monto_PO` | Valor económico valorizado en Soles | `DECIMAL(12,2)` | `planobra_po.costo_total` |
| `Estado` | Estado operacional en el flujo administrativo | `VARCHAR(30)` | `planobra.estado` |



### 8.1 Matriz Estandarizada de Campos Exportados (CSV / Excel)

| N° | Campo Exportado | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |
