---
flow_id: "FL-FIJ-RT-BANDEJA_COTIZACION_PIN"
name: "Flujo Oficial de Bandeja de Cotización PIN General (Planta Interna)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejacotizacionpin"
controller: "controllers/cf_plantaInterna/C_bandeja_cotizacion.php"
view: "vf_plantaInterna/V_bandeja_cotizacion.php"
model: "mf_cotizacion/M_bandeja_cotizacion_individual.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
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
# Flujo Oficial de Bandeja de Cotización PIN General (Planta Interna)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_COTIZACION_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_bandeja_cotizacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejacotizacionpin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Cotización PIN General (Planta Interna)** (`/bandejacotizacionpin`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_bandeja_cotizacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejacotizacionpin` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejacotizacionpin)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plantaInterna/C_bandeja_cotizacion.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plantaInterna/V_bandeja_cotizacion.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Filtrado de Cartera de Cotizaciones"]
        start_node["🟢 Inicio: Cartera de Obras PIN en Fase de Cotización"]
        nav_bandeja["🖥️ Acceso a Bandeja Cotización PIN (/bandejaCotizacion)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 96 (Bandeja Cotización PIN)?"}
        filtros_bandeja["🔍 Filtrar por Subproyecto, Zonal, EECC, Itemplan o Mes (/filtrartablacotizacion)"]
    end

    subgraph sub_inspeccion ["2. Inspección de Sustentos y Evidencias"]
        dec_accion{"¿Qué acción de consulta realiza el usuario?"}
        btn_log["📜 Consultar Log de Auditoría Itemplan (/mostrarLogIPConsulta)"]
        modal_log["📋 Despliegue de Modal con Histórico de Transacciones y Cambios"]
        
        btn_down["📥 Descargar Evidencia / Archivo (/getDescargarArchivo)"]
        down_file["⚙️ Transmisión Segura del Adjunto de Cotización"]
        
        btn_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Monitoreo"]
        end_ok["🔴 Fin: Consulta de Cotización Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> dec_accion

    dec_accion -->|Ver Log| btn_log
    btn_log --> modal_log
    modal_log --> end_ok

    dec_accion -->|Descargar Adjunto| btn_down
    btn_down --> down_file
    down_file --> end_ok

    dec_accion -->|Ver Detalle Obra| btn_detalle
    btn_detalle --> subflow_detalle
    subflow_detalle --> end_ok


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /bandejacotizacionpin e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plantaInterna/C_bandeja_cotizacion.php` y modelo `mf_cotizacion/M_bandeja_cotizacion_individual.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejacotizacionpin)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-FIJ-COT-PIN-GEN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `96` (`Planta Interna | Bandeja Cotización PIN`)  
> **Ruta de Acceso Web Principal:** `/bandejaCotizacion`  
> **Transacción de Filtros:** `/filtrartablacotizacion`  
> **Consulta de Auditoría Log Itemplan:** `/mostrarLogIPConsulta`  
> **Descarga de Evidencias y Sustentos:** `/getDescargarArchivo`  
> **Vista Física Integrada:** `vf_plantaInterna/V_bandeja_cotizacion.php`  
> **Controladores de Negocio:** `c_bandeja_cotizacion.php`, `c_consulta.php` y `getdescargararchivo.php`  
> **Sub-Flujos Reutilizables Vinculados:**  
>   - 🔗 [Consola de Detalle Itemplan PIN](detalle_itemplan_planta_interna.md) (`FLUJO-FIJ-DETALLE-PIN`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controladores físicos c_bandeja_cotizacion.php, c_consulta.php, vista V_bandeja_cotizacion.php y Permiso DB 96)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Cotización PIN General (Planta Interna)**.

Este proceso administra la visualización, seguimiento y gestión de las obras de Planta Interna en fase de cotización. A diferencia de la bandeja dedicada de SISEGO (`/getCotizacionPinSisego`), este módulo gestiona la cartera general de proyectos de Planta Interna, permitiendo a los gestores de Integratel y contratas:
1. Filtrar y examinar el estado de las obras sujetas a cotización de mano de obra y materiales mediante `/bandejaCotizacion` y `/filtrartablacotizacion`.
2. Inspeccionar la trazabilidad y el historial de cambios de la obra activando el modal de log de auditoría `/mostrarLogIPConsulta`.
3. Descargar los archivos adjuntos, propuestas técnicas y evidencias de cotización mediante `/getDescargarArchivo?ruta_evidencia=[RUTA]`.
4. Consultar el expediente 360° del Itemplan derivando hacia el sub-flujo reutilizable [`detalle_itemplan_planta_interna.md`](detalle_itemplan_planta_interna.md) (`/detallePI`).

### 9.1.2 Alcance
Aplica a los **Gestores Integratel**, **Jefes de Empresa Colaboradora (EECC PIN)**, **Gestores B2B** y **Supervisores de Despliegue** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Bandeja Cotización PIN General (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Filtrado de Cartera de Cotizaciones"]
        start_node["🟢 Inicio: Cartera de Obras PIN en Fase de Cotización"]
        nav_bandeja["🖥️ Acceso a Bandeja Cotización PIN (/bandejaCotizacion)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 96 (Bandeja Cotización PIN)?"}
        filtros_bandeja["🔍 Filtrar por Subproyecto, Zonal, EECC, Itemplan o Mes (/filtrartablacotizacion)"]
    end

    subgraph sub_inspeccion ["2. Inspección de Sustentos y Evidencias"]
        dec_accion{"¿Qué acción de consulta realiza el usuario?"}
        btn_log["📜 Consultar Log de Auditoría Itemplan (/mostrarLogIPConsulta)"]
        modal_log["📋 Despliegue de Modal con Histórico de Transacciones y Cambios"]
        
        btn_down["📥 Descargar Evidencia / Archivo (/getDescargarArchivo)"]
        down_file["⚙️ Transmisión Segura del Adjunto de Cotización"]
        
        btn_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Monitoreo"]
        end_ok["🔴 Fin: Consulta de Cotización Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> dec_accion

    dec_accion -->|Ver Log| btn_log
    btn_log --> modal_log
    modal_log --> end_ok

    dec_accion -->|Descargar Adjunto| btn_down
    btn_down --> down_file
    down_file --> end_ok

    dec_accion -->|Ver Detalle Obra| btn_detalle
    btn_detalle --> subflow_detalle
    subflow_detalle --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Gestión en Cotización (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / EECC
    participant UI_Bandeja as Vista Cotización PIN (/bandejaCotizacion)
    participant Controller as Controlador C_bandeja_cotizacion
    participant Model_Log as Modelo M_log_ingfix / C_consulta
    participant Downloader as Controlador getdescargararchivo
    participant Sub_Detalle as 🔗 Sub-Flujo Detalle PIN (/detallePI)

    Gestor->>UI_Bandeja: Filtrar la cartera de cotizaciones
    UI_Bandeja->>Controller: Transmitir Solicitud a Backend (/filtrartablacotizacion)
    Controller-->>UI_Bandeja: Devolver grilla de cotizaciones registradas
    
    alt Consulta de Log de Auditoría
        Gestor->>UI_Bandeja: Clic en Ver Log de Transacciones
        UI_Bandeja->>Model_Log: Solicitar historial de cambios (/mostrarLogIPConsulta)
        Model_Log-->>UI_Bandeja: Devolver modal interactiva con trazabilidad del Itemplan
    else Descarga de Archivo o Evidencia
        Gestor->>UI_Bandeja: Clic en Descargar Sustento
        UI_Bandeja->>Downloader: Invocación GET /getDescargarArchivo?ruta_evidencia=...
        Downloader-->>Gestor: Transmitir binario/imagen de sustento de cotización
    else Consulta Expediente Técnico
        Gestor->>UI_Bandeja: Clic en Código Itemplan
        UI_Bandeja->>Sub_Detalle: Redireccionar a /detallePI (Ver detalle_itemplan_planta_interna.md)
    end
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/bandejaCotizacion`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `selectSubProy` | Desplegable / Combo | SubProyecto | Filtrar las obras por tipología o línea de subproyecto PIN. |
| `selectZonal` | Desplegable / Combo | Zonal / Región | Filtrar las cotizaciones por su demarcación regional. |
| `selectHasItemPlan` | Campo de Texto | Código Itemplan | Búsqueda directa por el código único de 10 dígitos. |
| `selectEstado` | Desplegable / Combo | Estado PO | Filtrar registros por la condición actual en el flujo. |
| `selectMesEjec` | Desplegable / Combo | Mes de Programación | Filtrar por el mes proyectado de ejecución. |
| `selectArea` | Desplegable / Combo | Área / Estación | Filtrar por especialidad técnica o área de trabajo. |
| `contTablaCotizacion` | Panel / Grilla | Tabla de Cotizaciones | Grilla principal que despliega la cartera de obras en cotización. |
| `btnLog` | Botón de Acción | Ver Log Itemplan | Activa el modal `/mostrarLogIPConsulta` para inspeccionar auditoría. |
| `btnDownload` | Botón / Enlace | Descargar Sustento | Activa la descarga del adjunto mediante `/getDescargarArchivo`. |
| `btnDetalle` | Botón de Acción | Detalle Itemplan | Enlaza al sub-flujo [`detalle_itemplan_planta_interna.md`](detalle_itemplan_planta_interna.md). |

### 9.3.2 Campos y Datos de Negocio (Grilla `/bandejaCotizacion`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código Itemplan | Texto Alfanumérico | Identificador maestro de la obra en Planta Interna. |
| `2` | Nombre de la Obra | Texto Descriptivo | Denominación o título descriptivo asignado a la obra. |
| `3` | Subproyecto | Texto Descriptivo | Línea de infraestructura de Planta Interna asociada. |
| `4` | Zonal | Texto Descriptivo | Región u oficina zonal responsable de la obra. |
| `5` | Empresa Colaboradora | Texto Descriptivo | Nombre de la contrata o EECC a cargo de la cotización. |
| `6` | Estado Plan | Texto Descriptivo | Fase actual del ciclo de vida de la obra. |
| `7` | Mes Programado | Texto Descriptivo | Mes estimado para inicio y ejecución de trabajos. |
| `8` | Archivo Evidencia | Archivo Adjunto | Documento o imagen cargada como sustento de cotización. |
| `9` | Acciones | Controles de Pantalla | Iconos para consultar Log, descargar evidencia o abrir detalle. |

### 9.3.3 Escenarios de Excepción y Mensajes de Control

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 96 accede a la ruta `/bandejaCotizacion`. | El sistema rechaza el acceso a la bandeja de cotización general. | `ERR_ACCESO_DENAGADO` |
| `EXC-002` | Archivo de evidencia inexistente o ruta no disponible en el servidor. | El sistema notifica la imposibilidad de descargar el archivo seleccionado. | `ERR_ARCHIVO_NO_ENCONTRADO` |

---
#### 9.9.4 Alineación a Lineamientos CoE y Consideraciones Técnicas

1. **Gobernanza y Permisos RBAC:**
   - Acceso a la bandeja `/bandejaCotizacion` bajo el **Permiso DB 96** (`Bandeja Cotización PIN`).
   - La derivación a `/detallePI` exige la evaluación independiente del **Permiso DB 56** (`Librería Detalle PIN`).

---
#### 9.9.5 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja de Cotización PIN General. |