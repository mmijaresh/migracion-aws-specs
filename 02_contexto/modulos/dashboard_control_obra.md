---
module_id: MOD-DASH-CONTROL-OBRA
domains:
  - fija
  - mas_despliegue
application: Plan de Obras 2.0 / HubLean
type: Analytics / Reporting Dashboard
---

# Módulo de Reportería y Analítica: Dashboard de Situaciones / Control de Obra

> **Identificador del Módulo:** `MOD-DASH-CONTROL-OBRA`  
> **Aplicación:** Plan de Obras 2.0 / HubLean  
> **Dominios Involucrados:** `fija` (Fija) y `mas_despliegue` (+Despliegue)  
> **Tipo de Módulo:** Tablero Analítico / Read-Model de Alta Disponibilidad  
> **Reglas Aplicables:** `RN-REP-001`, `RN-REP-002`, `RN-REP-003`, `RN-REP-004`  

---

## 1. Alcance y Propósito del Módulo

El **Dashboard de Situaciones / Control de Obra** es el centro de comando analítico y seguimiento macro de la cartera de obras de infraestructura de telecomunicaciones en HubLean. Permite a los líderes de gestión, jefaturas zonales, supervisores de Integratel y empresas colaboradoras (EECC) visualizar de forma agregada, en tiempo real y consolidada el estado físico y financiero de los proyectos en ejecución, facilitando la identificación inmediata de cuellos de botella en la emisión de Órdenes de Compra (OC), liquidación y certificación.

---

## 2. Estructura y Lógica de la Vista Principal

La interfaz se organiza en dos pestañas principales totalmente segregadas a nivel de modelo de datos:

1. 🌐 **Pestaña "SITUACIÓN FIJA":**
   - Agrega todas las obras de los subdominios de red fija: Planta Externa (PE), Planta Interna (PIN), Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios, Monetización, OC Grupal y Obra Pública.
2. ⚙️ **Pestaña "SITUACIÓN +DESPLIEGUE":**
   - Agrega todas las obras de infraestructura móvil y despliegue gestionadas bajo el flujo de Plan Obra 2.1 (+Despliegue).

---

## 3. Matriz de Filtros de Búsqueda y Segmentación

La vista dispone de un panel/modal de filtros parametrizables que permite cruzar múltiples dimensiones:

| Filtro | Tipo de Control | Valores / Origen | Obligatorio | Comportamiento |
| :--- | :---: | :--- | :---: | :--- |
| **Gerencia** | Desplegable Multi-select | Catálogo de Gerencias TDP (ej: GTR Lima, GTR Provincias) | No (Por defecto: Todas) | Filtra jefaturas y zonales subordinadas |
| **Tipo de Gestión** | Selector de Radio / Dropdown | `Proyectos`, `Mantenimiento`, `Todos` | No | Clasifica la naturaleza del gasto (Capex / Opex) |
| **Tipo de Presupuesto** | Dropdown | `Presupuesto Ordinario`, `Presupuesto Extraordinario`, `Mayorista` | No | Filtra por PEP/Grafo asignado |
| **Fase / EECC** | Desplegable con búsqueda | Catálogo de Fases operativas y lista de Empresas Colaboradoras | No | Restringido por RBAC según perfil del usuario (`RN-REP-003`) |
| **Tipo de Obra** | Desplegable Multi-select | Tipología de obra del dominio activo (ej: PE, PI, Rutas, etc.) | No | Se actualiza dinámicamente según la pestaña seleccionada |
| **Tipo de Solicitud** | Dropdown | `Creación OC`, `Edición OC`, `Certificación`, `Todas` | No | Filtra por estado de solicitud transaccional en SAP/GETEC |

---

## 4. Matriz de Agregación, KPIs y Estados del Flujo

La tabla principal presenta una matriz cruzada dimensional:
* **Ejes de Agrupación:** `Zonal` ➔ `Jefatura` ➔ `Empresa Colaboradora (EECC)` ➔ `Tipo de Obra`.
* **Métricas Calculadas:** Para cada celda de agrupación se calculan en tiempo real dos valores:
  1. **Conteo (#):** Cantidad de Itemplans únicos en ese estado.
  2. **Monto Acumulado (S/.):** Sumatoria de valor presupuestado/cotizado/liquidado según corresponda.

### Estados del Ciclo de Vida Representados en las Columnas:

```text
┌──────────────┬────────────────┬──────────┬──────────┬───────────────┬───────────┬──────────────────┬─────────────┐
│ 1.REGISTRADO │ 2.EN APROBAC.  │ 3.PDT.OC │ 4.EN OBRA│ 5.PRE-LIQUID. │6.TERMINADO│7.EN CERTIFICACION│8.CERTIFICADO│
│ (# / S/.)    │ (# / S/.)      │ (# / S/.)│ (# / S/.)│ (# / S/.)     │ (# / S/.) │ (# / S/.)        │ (# / S/.)   │
└──────────────┴────────────────┴──────────┴──────────┴───────────────┴───────────┴──────────────────┴─────────────┘
```

---

## 5. Funcionalidad de Exportación y Conciliación ("Detalle")

Al hacer clic en el botón de acción **"Descargar Detalle"** o en cualquiera de las celdas agregadas (drill-down):
1. Se genera un archivo Microsoft Excel (`.xlsx`) que contiene el listado granular fila a fila de los Itemplans que componen la cifra agregada.
2. **Columnas del Detalle Exportable:**
   - `Itemplan`, `Nombre de Obra`, `Dominio`, `Tipo de Obra`, `Zonal`, `Jefatura`, `EECC Asignada`, `Estado Actual`, `Monto Cotizado (S/.)`, `Monto Liquidado (S/.)`, `N° Orden de Compra`, `Cesta SAP`, `N° Certificación`, `Fecha Registro`, `Fecha Prevista Fin`, `Fecha Liquidación`, `Gestor Asignado`.
3. **Validación de Integridad (`RN-REP-002`):** La sumatoria total de los montos y conteo de filas del Excel exportado coincide exactamente con los valores reflejados en la matriz resumen en pantalla.

---

## 6. Diagrama de Flujo del Proceso de Consulta y Exportación

```mermaid
flowchart TD
    subgraph UI ["1. Interfaz de Usuario (Angular 17+)"]
        Start(["🟢 Inicio: Acceso al Dashboard"]) --> TabSelect{"¿Selección de Pestaña?"}
        TabSelect -->|Situación Fija| ViewFija["Cargar Contexto: Dominio Fija"]
        TabSelect -->|Situación +Despliegue| ViewMas["Cargar Contexto: Dominio +Despliegue"]
        
        ViewFija --> FilterInput["Aplicar Filtros (Gerencia, EECC, Presupuesto, etc.)"]
        ViewMas --> FilterInput
        
        FilterInput --> ClickConsultar["Acción: Consultar / Actualizar"]
    end

    subgraph Backend ["2. Capa de Servicios y Read-Models (Spring Boot 3)"]
        ClickConsultar --> CheckRBAC{"Validar Perfil (RBAC)"}
        CheckRBAC -->|EECC| RestrictEECC["Filtrar datos exclusivamente por ID Proveedor"]
        CheckRBAC -->|Integratel / TDP| AllowAll["Acceso a vista consolidada"]
        
        RestrictEECC --> QueryReadModel["Consultar Vista Materializada / Read-Model"]
        AllowAll --> QueryReadModel
        
        QueryReadModel --> AggregateData["Calcular Conteo (#) y Montos (S/.) por Estado"]
    end

    subgraph Output ["3. Presentación y Exportación"]
        AggregateData --> RenderMatrix["Renderizar Matriz Resumen con KPIs"]
        RenderMatrix --> UserAction{"¿Acción del Usuario?"}
        UserAction -->|Ver en Pantalla| EndView(["Visualización Activa"])
        UserAction -->|Clic en Detalle / Exportar| GenExcel["Generar Dataset Detallado .xlsx"]
        GenExcel --> DownloadFile(["🔴 Descargar Archivo Excel"])
    end
```

---

## 7. Consideraciones Técnicas y Arquitectura Cloud Target

* **Patrón de Arquitectura CQRS (Command Query Responsibility Segregation):**
  - La reportería no consulta directamente las tablas transaccionales de escritura (`tb_itemplan`, `tb_po`), sino un **Read-Model / Vista Materializada en Aurora PostgreSQL** actualizado asíncronamente mediante eventos Kafka (`RN-REP-004`).
* **SLA de Respuesta:** Tiempo de renderizado de la matriz agregada $< 500\text{ ms}$ en percentil 95 ($p95$).
* **Seguridad:** Tokens JWT con validación de claims de proveedor para usuarios con rol `ROLE_EECC` (`RN-REP-003`).
