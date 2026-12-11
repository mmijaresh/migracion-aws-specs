---
flow_id: "FL-FIJ-RT-REPTRUNCOPROMOTOR"
name: "Reporte de Obras Truncas por Promotor"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: null
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-261"
    - "HU-FIJ-262"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/repTruncoPromotor"
  permission_db_id: 387
  controller: "cf_reportes_v/C_reporte_trunco.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repTruncoPromotor.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Reporte de Obras Truncas por Promotor (`/repTruncoPromotor`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPTRUNCOPROMOTOR`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reportes_v/C_reporte_trunco.php`  
> **Permiso ID:** `387` (Hijo) | **Permiso Padre:** `239` (Reportes) | **Módulo:** `2` (Paquetizado)  
> **Ruta Principal:** `/repTruncoPromotor` | **Endpoints Hermanos:** `/getReporteTruncoPromotor`, `/getDetalleRepTruncoPromotor`, `/getExcelTruncoPromotor`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-261`, `HU-FIJ-262`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Revisión por Analista Funcional)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo Operativo
Proveer a la Gerencia de Operaciones y a los Gestores de Red Fija de una consola analítica para cuantificar, auditar y fiscalizar el inventario de obras en estado trunco o cancelado, desglosando la cantidad física de obras y su valorización contable en Soles (S/.) por cada promotor comercial y técnico (B2B, Concesión, Planificación, Tecnología y Transporte), permitiendo la inspección drill-down de expedientes y la exportación de la data transaccional.

### 1.2 Matriz RACI Operacional
| Actividad / Hito Operativo | Gestor de Red Fija | Empresa Colaboradora (EECC) | Administrador de Sistema | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso y Filtrado por EECC (`#selectEECC`)** | **R / A** | C | I | **S** (`Validar Permiso DB 387`) |
| **2. Carga y Cálculo de Matriz Consolidada (`#tableReporte`)** | **A** | I | I | **S** (`Totalizar Cantidades y Montos S/.`) |
| **3. Inspección Drill-down de Obras (`#modalDetCertPromotor`)** | **R / A** | C | I | **S** (`Consultar Detalle de Obras Truncas`) |
| **4. Exportación Transaccional a Excel (`#btnExcel`)** | **A** | I | I | **S** (`Generar Archivo XLS con 27 Columnas`) |

*Definiciones RACI: **R**esponsable de la ejecución, **A**probador final, **C**onsultado, **I**nformado, **S**oporte del sistema.*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe poseer una sesión activa en la plataforma.
2. Contar con el Permiso DB `387` asociado a su perfil operativo.
3. Disponibilidad de obras registradas en estado de trunco o cancelación transaccional en la base de datos de Plan Obra.

### 2.2 Promotores Comerciales y Técnicos Evaluados
| Promotor | Código Interno | Métricas Mostradas en Matriz |
|---|:---:|---|
| **B2B** | `B2B` | Cantidad de Obras (`CANT`) y Monto Valorizado en Soles (`S/.`) |
| **Concesión** | `CONCESION` | Cantidad de Obras (`CANT`) y Monto Valorizado en Soles (`S/.`) |
| **Planificación** | `PLANIFICACION` | Cantidad de Obras (`CANT`) y Monto Valorizado en Soles (`S/.`) |
| **Tecnología** | `TECNOLOGÍA` | Cantidad de Obras (`CANT`) y Monto Valorizado en Soles (`S/.`) |
| **Transporte** | `TRANSPORTE` | Cantidad de Obras (`CANT`) y Monto Valorizado en Soles (`S/.`) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Principal: Matriz de Obras Truncas por Promotor
1. El operador ingresa a la consola y puede seleccionar una Empresa Colaboradora específica (`#selectEECC`) o consultar la totalidad de contratistas.
2. Al accionar el botón de búsqueda (`#btnBuscar`), el sistema totaliza horizontalmente por fila (Total Cantidad y Total General en Soles) y verticalmente por columna para cada promotor.
3. Cada celda con cantidad o valorización numérica opera como un hipervínculo interactivo (`onclick="getDetalle(this);"`) con metadata de situación, subestado y promotor.

### 3.2 Modalidad Secundaria: Inspección Drill-Down en Modal
1. Al hacer clic sobre cualquier celda cuantitativa, se abre el modal interactivo `#modalDetCertPromotor`.
2. Se carga la tabla de detalle `#tableDetalle` con las obras específicas vinculadas: número correlativo, situación, promotor, código de Itemplan, proyecto, subproyecto, contratista, subestado operativo y costo de mano de obra valorizado (`costo_po_mo`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)
```mermaid
flowchart TD
    subgraph INICIO["Autenticación y Carga"]
        A["🟢 Operador solicita acceso al módulo"] --> B{"¿Sesión iniciada y Permiso DB 387?"}
        B -- NO --> C["Redirigir a Pantalla de Autenticación"]
        B -- SÍ --> D["Renderizar Consola de Reporte Trunco Promotor"]
    end

    subgraph FILTRADO["Consulta de Datos"]
        D --> E["Seleccionar Empresa Colaboradora (EECC) opcional"]
        E --> F["Accionar Botón de Búsqueda"]
        F --> G["Consultar Obras Truncas Agrupadas por Promotor"]
        G --> H["Renderizar Matriz Consolidada con Cantidades y Montos S/."]
    end

    subgraph OPERACIONES["Acciones Disponibles"]
        H --> I{"¿Acción del Operador?"}
        I -- "Clic en Celda Cuantitativa" --> J["Solicitar Detalle Específico de Obras"]
        J --> K["Desplegar Modal con Expedientes de Itemplan y Costos"]
        K --> H
        I -- "Clic en Descargar Excel" --> L["Generar Archivo XLS Detallado con 27 Columnas"]
        L --> M["Descarga Automática de Archivo en Navegador"]
        M --> H
        I -- "Finalizar Gestión" --> Z["🔴 Fin del Proceso"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Red Fija
    participant UI as Consola Web (v_reporte_trunco)
    participant Ctrl as Controlador (C_reporte_trunco)
    participant Model as Modelo de Datos (M_consulta)
    participant DB as Base de Datos Transaccional

    Operador->>UI: Accede a /repTruncoPromotor
    UI->>Ctrl: Solicitar Carga de Pantalla Principal
    Ctrl->>Ctrl: Validar Permiso DB 387
    Ctrl-->>UI: Cargar Vista con Selector de EECC y Matriz Vacía
    
    Operador->>UI: Selecciona EECC y pulsa "Buscar"
    UI->>Ctrl: Solicitar Filtrado de Obras Truncas por Promotor
    Ctrl->>Model: getReporteTruncoPromotor(eecc)
    Model->>DB: Ejecutar Agrupación de Cantidades y Montos S/. por Promotor
    DB-->>Model: Retornar Registros Agrupados
    Model-->>Ctrl: Data Procesada
    Ctrl->>Ctrl: Construir Matriz HTML con Totales Horizontales y Verticales
    Ctrl-->>UI: Retornar Matriz Consolidada
    UI-->>Operador: Visualizar Cantidades y Montos S/. por Promotor

    opt Inspección Drill-down
        Operador->>UI: Clic en Celda de Promotor/Situación
        UI->>Ctrl: Solicitar Detalle de Obras Específicas
        Ctrl->>Model: getDetalleTruncoPromotor(situacion, promotor, subestado, eecc)
        Model->>DB: Consultar Itemplans y Costos Asociados
        DB-->>Model: Retornar Lista de Obras
        Model-->>Ctrl: Data de Expedientes
        Ctrl-->>UI: Desplegar Modal con Grilla Detallada
        UI-->>Operador: Auditar Itemplan, Subproyecto y Costo Validado
    end

    opt Exportación a Excel
        Operador->>UI: Pulsa "Exportar a Excel"
        UI->>Ctrl: Solicitar Generación de Archivo XLS
        Ctrl->>Model: Consultar Obras Truncas Transaccionales
        Model-->>Ctrl: Data Completa
        Ctrl->>Ctrl: Armar Libro XLS con las 27 Columnas Oficiales
        Ctrl-->>UI: Enlace de Descarga de Archivo Generado
        UI-->>Operador: Descarga de reporte_trunco.xls
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles de Formulario y Filtro
| Elemento UI | Identificador DOM | Tipo de Control | Descripción Operativa |
|---|---|---|---|
| **Selector de EECC** | `#selectEECC` | Select2 Dropdown | Permite filtrar los proyectos truncos por Empresa Colaboradora o consultar todas. |
| **Botón de Búsqueda** | `#btnBuscar` | Botón Primario | Dispara la consulta consolidada y refresca la tabla HTML. |
| **Botón Exportar Excel** | `#btnExcel` | Botón Éxito | Genera y descarga el archivo Excel consolidado de obras truncas. |
| **Contenedor de Tabla** | `#contTabla` | Contenedor Dinámico | Aloja la matriz principal `#tableReporte`. |
| **Modal de Detalle** | `#modalDetCertPromotor` | Modal Bootstrap | Ventana flotante de drill-down para inspeccionar obras individuales. |
| **Tabla de Detalle** | `#tableDetalle` | DataTable | Grilla con paginación y búsqueda dentro del modal. |

### 5.2 Estructura de Campos Exportados (27 Columnas Oficiales en Excel)
| Nº | Columna | Descripción de Negocio | Tipo de Dato |
|:---:|:---|:---|:---:|
| 1 | `ITEMPLAN` | Código identificador único del Itemplan u obra | Alfanumérico |
| 2 | `PROYECTO` | Nombre descriptivo del macroproyecto | Texto |
| 3 | `SUBPROYECTO` | Subproyecto técnico específico de la obra | Texto |
| 4 | `EE.CC.` | Empresa Colaboradora contratista responsable | Texto |
| 5 | `ESTADO PLAN` | Estado operativo transaccional en Plan Obra | Texto |
| 6 | `SUB ESTADO` | Subestado operativo de trunco o paralización | Texto |
| 7 | `SOLIC_TRANSACCION_OC` | Código de solicitud de transacción de orden de compra | Alfanumérico |
| 8 | `ORDEN DE COMPRA` | Número de orden de compra SAP asociada | Alfanumérico |
| 9 | `NRO CERTIFICACION` | Número de certificación financiera | Alfanumérico |
| 10 | `TRANSACCION DE OC` | Tipo o código de transacción de OC | Texto |
| 11 | `ESTADO DE SOLIC_OC` | Estado actual de la solicitud de OC | Texto |
| 12 | `COSTO TRANSACCION OC` | Costo comprometido en la transacción de OC | Decimal |
| 13 | `COSTO MO ACTIVAS` | Valorización de Mano de Obra activa | Decimal |
| 14 | `ESTADO EXPEDIENTE` | Situación del expediente físico/digital | Texto |
| 15 | `SITUACION` | Clasificación macro del trunco | Texto |
| 16 | `FECHA PRELIQUIDACION` | Fecha registrada de preliquidación técnica | Fecha |
| 17 | `FECHA EXPEDIENTE` | Fecha de ingreso o recepción del expediente | Fecha |
| 18 | `FECHA EXPEDIENTE VALIDADO` | Fecha formal de validación del expediente | Fecha |
| 19 | `FECHA CERTIFICACION` | Fecha de certificación en sistemas contables | Fecha |
| 20 | `FASE` | Fase operativa del proyecto | Texto |
| 21 | `PROMOTOR` | Promotor técnico/comercial asignado (B2B, Concesión, etc.) | Texto |
| 22 | `JEFATURA` | Jefatura zonal responsable de la supervisión | Texto |
| 23 | `PEP 1` | Elemento PEP principal de imputación financiera SAP | Alfanumérico |
| 24 | `PEP 2` | Elemento PEP secundario de imputación financiera SAP | Alfanumérico |
| 25 | `TIPO SOLICITUD` | Tipología de la solicitud operativa | Texto |
| 26 | `MOTIVO TRUNCO` | Causa formal declarada de paralización o trunco | Texto |
| 27 | `FECHA TRUNCO` | Fecha formal del registro de estado trunco | Fecha |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Escenario de Excepción | Código Formal SSOT | Condición Técnica Evaluada | Tipo de Impacto | Comportamiento del Sistema | Notificación al Usuario |
|---|:---:|---|:---:|---|---|
| **Sesión Expirada** | `MSG-GLO-001` | `usernameSession == null` | Bloqueante | Redirección inmediata a login | Redirección sin mensaje emergente |
| **Acceso Denegado por Permisos** | `MSG-GLO-002` | `hasPermiso == false (Permiso 387)` | Bloqueante | Denegación de acceso | Redirección al inicio de sesión |
| **Sin Información para el Filtro** | `MSG-FIJ-001` | `count(listaReporte) == 0` | Informativo | Renderizado de cabecera con cuerpo vacío | Grilla sin registros |
| **Error en Conexión a Base de Datos** | `MSG-FIJ-002` | `catch(Exception)` en consulta | Crítico | Retorno de bandera de error con mensaje técnico | Notificación emergente de error |
| **Falla al Generar Archivo Excel** | `MSG-FIJ-003` | Error en librería PhpSpreadSheet | Operativo | Bloqueo de descarga | Mensaje de advertencia |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
- **Permiso Requerido:** Identificador de Permiso DB `387`, configurado bajo el nodo padre `239` (Reportes) dentro del módulo paquetizado (`2`).
- **Validación de Integridad:** Se comprueba en cada invocación backend la sesión activa y la presencia del permiso en el árbol de privilegios del usuario.

### 7.2 Transaccionalidad y Gobernanza
- **Naturaleza de Solo Lectura:** El módulo no ejecuta operaciones `INSERT`, `UPDATE` o `DELETE` sobre las tablas maestras de obras, limitándose a consultas analíticas agregadas.
- **Trazabilidad de Exportación:** Las descargas de Excel generan archivos temporales con nomenclatura controlada para auditoría de volumen.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola Analítica y Matriz de Truncos por Promotor [HU-FIJ-261]
* **Propósito Operativo:** Proveer la interfaz de consulta y cálculo de totales de obras truncas agrupadas por situación, subestado y promotor (B2B, Concesión, Planificación, Tecnología y Transporte), totalizando cantidad y valorización en Soles.
* **Criterios de Entrada:** Usuario con Permiso DB `387` autenticado en `/repTruncoPromotor`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa y privilegios.
  - Ejecutar agregaciones con cálculo de montos redondeados en Soles.
  - Totalizar sumatorias horizontales por situación y verticales generales.
* **Resultado y Efecto de Negocio:** Visibilidad ejecutiva de proyectos detenidos para análisis de riesgos y liquidación de contratos.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `filtrarTabla()` y `makeHTLMTablaConsulta()` en `C_reporte_trunco.php`.

#### Capacidad 2: Drill-down de Expedientes y Exportación Detallada [HU-FIJ-262]
* **Propósito Operativo:** Permitir la inspección individual de los Itemplans que conforman cada celda de la matriz y posibilitar la descarga masiva a hoja de cálculo con los 27 campos de auditoría.
* **Criterios de Entrada:** Clic sobre celda numérica o sobre botón de descarga Excel.
* **Lógica de Decisión y Reglas de Negocio:**
  - En drill-down: filtrar por situación, promotor, subestado y EECC para poblar el modal `#modalDetCertPromotor`.
  - En exportación: estructurar el libro Excel con las 27 columnas transaccionales requeridas para comités de finanzas.
* **Resultado y Efecto de Negocio:** Entrega de evidencia detallada para conciliación contable de Mano de Obra.
* 📌 *Traza Legacy de Verificación:* Métodos `getDetalleRepTruncoPromotor()` y `getExcelTruncoPromotor()` en `C_reporte_trunco.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comité de Liquidación y Cierre de Obras:** Análisis de causas de trunco para determinar si procede rescisión de contrato o pago parcial de mano de obra validada.
2. **Auditoría Financiera Interna:** Fiscalización de solicitudes de transacción de órdenes de compra pendientes sobre obras truncas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Visualización Exitosa de la Matriz Consolidada (Happy Path)
* **Dado que** un Gestor de Red Fija con Permiso DB `387` ingresa a `/repTruncoPromotor`,
* **Cuando** selecciona una EECC y presiona el botón de búsqueda,
* **Entonces** el sistema despliega la matriz con las columnas de situación, subestado, las duplas (Cantidad y S/.) por cada uno de los 5 promotores, y los totales generales horizontales y verticales.

#### Escenario 2: Inspección Drill-down de Expedientes
* **Dado que** la matriz muestra registros con cantidades mayores a cero,
* **Cuando** el usuario hace clic sobre el enlace numérico de una celda de promotor,
* **Entonces** el sistema abre el modal `#modalDetCertPromotor` mostrando la grilla `#tableDetalle` con los Itemplans, subproyectos y costos validados correspondientes a esa intersección.

#### Escenario 3: Exportación Completa a Excel con 27 Columnas
* **Dado que** existen datos filtrados en la consola,
* **Cuando** el operador pulsa el botón "Exportar a Excel",
* **Entonces** el backend procesa la data y genera el archivo `reporte_trunco.xls` conteniendo exactamente las 27 columnas transaccionales oficiales.
