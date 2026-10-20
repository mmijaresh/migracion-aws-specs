---
flow_id: "FL-FIJ-RT-REPORTE_COMPARATIVA_SISEGO_NODO"
name: "Flujo Oficial de Reporte Comparativa Sisego Nodo"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
route: "/generarExcelComparativaSisegoNodo"
controller: "controllers/cf_extractor/C_extractor.php"
view: "vf_extractor/v_extractor.php"
model: "mf_extractor/m_extractor.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-067"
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
---

# Flujo Oficial de Reporte Comparativa Sisego Nodo

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_COMPARATIVA_SISEGO_NODO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` (obra2.0 / CodeIgniter) / `HubLean`  
> **Controlador Backend:** `cf_extractor/C_extractor.php`  
> **Permiso ID:** `182` | **Ruta:** `/generarExcelComparativaSisegoNodo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-067`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa oficial para **Reporte Comparativa Sisego Nodo** (`/generarExcelComparativaSisegoNodo`), garantizando la extracción de datos, la validación de perfiles autorizados, la ejecución backend en el Servicio Orquestador de Extracción y la generación de reportes consolidados para gerencia y auditoría.

### 1.2 Alcance
Aplica a los roles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados a interactuar con la ruta `/generarExcelComparativaSisegoNodo` en el ecosistema PlanObra 2.0 / Red Fija.

---

## 2. Arquitectura e Interacción de Componentes

```mermaid
flowchart TD
    subgraph Swimlane_Usuario [" Consola de Usuario "]
        U1["Acceso a Consola Extractor BI"] --> U2["Selección de Parámetros de Reporte"]
        U2 --> U3["Petición de Descarga / Generación"]
    end

    subgraph Swimlane_Backend [" Servicio Orquestador Backend "]
        U3 --> B1["Validación RBAC Permiso ID 182"]
        B1 --> B2["Ejecución del Servicio de Extracción BI"]
        B2 --> B3["Consulta SQL de Extracción"]
    end

    subgraph Swimlane_Datos [" Base de Datos Aurora / Repositorio "]
        B3 --> D1["Tablas: planobra, detalleplan, subproyecto, zonal"]
        D1 --> D2["Retorno de Registros y Métricas"]
    end

    subgraph Swimlane_Salida [" Generación de Reporte "]
        D2 --> S1["Formateo CSV / Excel de Salida"]
        S1 --> S2["Descarga Directa al Usuario"]
    end
```

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Usuario
    participant Front as Consola Extractor BI
    participant Ctrl as Servicio Orquestador Backend
    participant DB as Base de Datos Aurora

    Gestor->>Front: Selecciona parámetros de filtrado
    Front->>Ctrl: Solicita generación del reporte (/generarExcelComparativaSisegoNodo)
    Ctrl->>Ctrl: Valida sesión JWT y permiso DB 182
    Ctrl->>DB: Ejecuta consulta SQL de extracción
    DB-->>Ctrl: Retorna conjunto de datos de obra
    Ctrl-->>Front: Genera y transmite stream Excel / CSV
    Front-->>Gestor: Descarga inmediata de reporte consolidado
```

---

## 3. Comportamiento de Interfaz y Reglas de Visualización

### 3.1 Componentes de Interfaz y Selectores de Pantalla
| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `select_zonal` | Dropdown Select | Zonal / Territorio | Filtra los registros según la jurisdicción zonal seleccionada. |
| `select_eecc` | Dropdown Select | Empresa Colaboradora | Restringe la información a la contratista asignada. |
| `txt_itemplan` | Input Text | Código de Itemplan | Búsqueda directa por el identificador único de obra de 13 dígitos. |
| `btn_descargar` | Botón Primario | Invocación de Generación de Reporte Operativo Excel Operativo Excel Operativo Excel Operativo Excel Operativo Excel Excel / CSV | Inicia el procesamiento y la descarga del reporte consolidado. |

### 3.2 Campos y Datos de Negocio (Grilla de N Columnas Reales)
| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | Código Itemplan | Texto | Identificador único de la obra de Red Fija. |
| 2 | Proyecto / Subproyecto | Texto | Clasificación del tipo de obra e infraestructura. |
| 3 | Estado Operativo | Texto | Estado actual en el flujo del plan de obra. |
| 4 | Empresa Colaboradora | Texto | Nombre de la contratista responsable de la ejecución. |
| 5 | Fecha Registro / Ejecución | Fecha | Marca temporal de hitos clave del proyecto. |

### 3.3 Contenedores y Alertas Operativas
| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `modal_progreso` | Modal Diálogo | Generando reporte, por favor espere... | Muestra progreso de compilación para reportes masivos. |
| `alerta_sin_datos` | Toast / Banner | No se encontraron registros para los filtros seleccionados | Notifica cuando el resultado de la consulta SQL es vacío. |

### 3.4 Escenarios de Excepción y Flujos Alternativos
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-01` | Sesión caducada o permiso DB invalido | Redirección inmediata a pantalla de login | `MSG-ERR-001` |
| `ESC-02` | Exceso de límite de registros para exportación | Solicita acotar el rango de fechas | `MSG-ALT-002` |

---

## 4. Lógica de Negocio y Transiciones de Estado

```mermaid
stateDiagram-v2
    [*] --> IniciarConsulta: Selección de Filtros
    IniciarConsulta --> ValidarPermisos: Verificación Permiso ID 182
    ValidarPermisos --> EjecutarExtraccion: Permiso Concedido
    ValidarPermisos --> RechazarAcceso: Permiso Denegado
    EjecutarExtraccion --> GenerarArchivo: Datos Extraídos Correctamente
    GenerarArchivo --> DescargaFinalizada: Transferencia Stream Completa
    RechazarAcceso --> [*]
    DescargaFinalizada --> [*]
```

---

## 5. Integraciones y Servicios Externos

- **Servicio Backend:** Api Rest Java / Spring Boot Target.
- **Orquestación Asíncrona:** Event Stream Kafka `fija.reportes.eventos`.
- **Formato Salida:** Stream Binario Excel XLSX / CSV UTF-8.

---

## 6. Matriz RACI y Permisos por Actor

| Rol / Actor | ID Perfil DB | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) | Scope RBAC / Permiso DB |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **GESTOR DE OBRA** | 92 | **R** | **A** | C | I | Permiso DB `182` |
| **JEFE DE OBRA EECC** | 91 | **R** | - | C | I | Permiso DB `182` |
| **VALIDADOR PQT** | 51 | - | **A** | C | I | Permiso DB `182` |

---

## 7. Entidades de Base de Datos y Modelo Target

- **Tabla Principal:** `planobra` (`itemPlan`, `idSubProyecto`, `idEstadoPlan`, `fecha_creacion`).
- **Tabla Detalle:** `detalleplan` (`poCod`, `itemPlan`, `idEstacionArea`).
- **Modelo JPA Target:** `PlanObraEntity`, `DetallePlanEntity`.

---

## 8. Trazabilidad a Reglas de Negocio

- **`RN-GLO-001`:** Autenticación obligatoria y control de sesión JWT.
- **`RN-GLO-002`:** Control de accesos RBAC mediante validación de permiso DB `182`.
- **`RN-FIJ-001`:** Validación de nomenclatura estándar de Itemplan de 13 dígitos.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Reporte Comparativa Sisego Nodo (/generarExcelComparativaSisegoNodo)"] --> act_init["Invocación C_extractor.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_extractor.php"]
    
    act_render --> gw_eval{"❓ ¿Acción de Usuario?"}
    
    gw_eval -- "Exportar a CSV / Excel" --> act_export["Invocación de Método de Descarga de Archivo"]
    act_export --> end_export["🔴 Exportación Finalizada Exitosamente"]
    
    gw_eval -- "Consultar en Pantalla" --> act_det["Desplegar Datos en Grilla"]
    act_det --> end_det["🔴 Visualización Completada"]
```

## 9. Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 en `obra2.0/application/`.

```yaml
flow_id: "FL-FIJ-RT-REPORTE_COMPARATIVA_SISEGO_NODO"
name: "Flujo Oficial de Reporte Comparativa Sisego Nodo"
domain: "fija"
application: "Plan Obra 2.0 / CodeIgniter"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
route: "/generarExcelComparativaSisegoNodo"
controller: "controllers/cf_extractor/C_extractor.php"
view: "vf_extractor/v_extractor.php"
model: "mf_extractor/m_extractor.php"
db_tables:
  - "planobra"
  - "detalleplan"
  - "subproyecto"
  - "zonal"
```
