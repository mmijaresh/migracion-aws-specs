---
flow_id: FL-FIJ-RT-REPSISEGOSV
name: "Flujo Oficial de Consola Estadistica y Reporte de Sisegos Ejecutados por Region"
domain: fija
bounded_context: reportes_sisego
controller: controllers/cf_reportes_v/C_reporte_sisego_ejecutados.php
view: vf_reportes_v/v_reporte_sisego_ejecutados.php
model: mf_reportes_v/m_reporte_sisego_ejecutados.php
js_script: public/js/js_reporte_sisego/reporte_sisego.js
route_url: "http://po.localhost/obra2.0/repSisegosV?from=1"
parent_flow: "FLUJO-USR-PANEL-INTERMEDIO"
related_stories:
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-001
  - RN-FIJ-001
status: APROBADO
---

# Flujo Oficial de Consola Estadística y Reporte de Sisegos Ejecutados por Región

> **Identificador del Flujo:** `FL-FIJ-RT-REPSISEGOSV`  
> **Dominio de Negocio:** `fija` (Red Fija / Despliegue Fija)  
> **Controlador Físico:** `controllers/cf_reportes_v/C_reporte_sisego_ejecutados.php`  
> **Vista Físicamente Asociada:** `vf_reportes_v/v_reporte_sisego_ejecutados.php`  
> **Ruta URL:** `http://po.localhost/obra2.0/repSisegosV?from=1` (Invocado desde Pestaña "Sisegos" `#tab-5` en `getPanel`)  
> **Estado:** APROBADO  

---

## 1. Descripción General del Flujo

La **Consola de Reporte de Sisegos Ejecutados** (`repSisegosV`) provee una matriz ejecutiva de control y monitoreo estadístico de obras Sisego distribuidas por Regiones territoriales.

El gestor accede a este reporte desde la pestaña *"Sisegos"* (`#tab-5`) de la consola principal de módulos (`/getPanel`), permitiendo:
1. **Visualización Multidimensional por Región y Fases:** Agrupamiento de obras por región geográfica (TDP) registrando conteos de Itemplans en fases: *Sin Presupuesto*, *Pendiente OC (GETEC)*, *Despliegue Red* (Diseño, Licencia, Aprobación, En Obra), *Despliegue Acelera*, *Paralizados*, *Terminados*, *Truncos* y *Cancelados*.
2. **Drill-down y Exportación a Excel por Región/Estado:** Selección interactiva de celdas numéricas para desencadenar la generación del reporte Excel filtrado por región y tipo de estado.
3. **Análisis Gráfico de Obras Terminadas y Pendientes de Certificación:** Visualización de diagramas estadísticos circulares (Highcharts Pie) y desglose detallado de obras finalizadas en modal de inspección (`#modalDetTerminados2`).

---

## 2. Diagrama de Flujo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación desde Panel Operativo (getPanel / #tab-5)"]
        A["🟢 Inicio: Clic en Pestaña Sisegos del Panel Principal"] --> B["Carga Asíncrona de Datos de Sisegos"]
        B --> C["Desplegar Matriz Consolidada de Obras por Región"]
    end

    subgraph S2 ["2. Interacción y Filtrado Operativo de Negocio"]
        C --> D{"¿Qué Acción Ejecuta el Gestor?"}
        D -- "Seleccionar Conteo Numérico de Celdas" --> E1["Filtro por Región y Estado Operativo"]
        D -- "Seleccionar Enlace de Obras Terminadas" --> E2["Consultar Detalle de Obras Finalizadas"]
    end

    subgraph S3 ["3. Procesamiento y Descarga de Resultados"]
        E1 --> F1["Procesar Exportación a Planilla Excel"]
        E2 --> F2["Desplegar Modal con Gráfico Estadístico y Grilla de Certificación"]
        
        F1 & F2 --> G["🔴 Fin: Inspección de Reporte Finalizada"]
    end
```

---

## 3. Especificación de Componentes, Campos y Alertas Operativas

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| **`#tab-5`** | Pestaña de Navegación | Sisegos | Acceso directo desde la barra del panel principal `getPanel`. |
| **`#data-table2`** | Grilla de Datos | Matriz de Reporte Sisego Ejecutados | Tabla estructurada con desglose de obras por Región y Fase. |
| **`#modalDetTerminados2`** | Modal Emergente | Obras Terminadas | Ventana de inspección detallada para obras finalizadas con gráfico pie. |
| **`#container2`** | Contenedor Gráfico | Gráfico Estadístico de Certificación | Gráfico circular Highcharts para análisis de porcentaje de obras. |

### 3.2 Campos y Datos de Negocio (Matriz Consolidada Sisego)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **`region`** | REGION | Texto | Nombre de la Región o demarcación territorial de la obra Sisego. |
| **`sin_ppto`** | SIN PRESUPUESTO | Numérico | Cantidad de obras Sisego sin cobertura presupuestal asignada. |
| **`pdt_gtec`** | PEND. OC (GETEC) | Numérico | Obras pendientes de aprobación de Orden de Compra por GETEC. |
| **`despliege_diseno`** | DISENO | Numérico | Obras en fase de diseño de ingeniería de red fija. |
| **`despliege_licencia`**| EN LICENCIA | Numérico | Obras en gestión de licencias municipales o autorizaciones. |
| **`despliege_aprob`** | EN APROBACION | Numérico | Obras en revisión y aprobación técnica de expediente. |
| **`despliege_obra`** | EN OBRA | Numérico | Obras en ejecución física en campo por la EECC. |
| **`acelera`** | DESPLIEGUE ACELERA | Numérico | Obras priorizadas bajo programa Acelera. |
| **`despliege_paralizado`**| PARALIZADOS | Numérico | Obras detenidas por quiebre u observación técnica. |
| **`terminado`** | IP TERMINADO | Numérico | Obras con ejecución física 100% concluida pendientes de certificación. |
| **`trunco`** | IP TRUNCO | Numérico | Obras canceladas o no viables técnicamente en campo. |
| **`cancelado`** | CANCELADO | Numérico | Obras canceladas comercialmente por cliente Sisego. |

### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| **`mostrarNotificacion`**| Alerta Flotante | Aviso / Error | Muestra mensajes de estado en la descarga de archivos Excel. |
| **`#contTablaTerminados2`**| Contenedor HTML | Detalle de Obras Terminadas | Renderiza la tabla de Itemplans finalizados en el modal. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| **ESC-SIS-001** | Sin registros de obras Sisego en la región seleccionada. | Presenta la grilla con contadores en cero (0). | `MSG-SIS-001` |
| **ESC-SIS-002** | Fallo en la generación del archivo Excel de detalle. | Muestra alerta notificando la inconsistencia en la descarga. | `MSG-SIS-002` |

---

## 4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / TDP
    participant Panel as Panel Operativo (getPanel)
    participant Ctrl as Controlador de Reportes Sisego
    participant Model as Modelo de Base de Datos Sisego
    participant JS as Script Interactivo de Consola

    Gestor->>Panel: Selecciona Pestaña "Sisegos" (#tab-5)
    Panel->>Ctrl: Petición de Carga de Reporte (repSisegosV)
    Ctrl->>Model: Consultar Matriz Consolidada de Obras Sisego
    Model-->>Ctrl: Retorna totales agrupados por Región y Estado
    Ctrl-->>Panel: Renderiza Vista de Grilla (#data-table2)
    Gestor->>JS: Hace clic en conteo de región
    JS->>Ctrl: Invocación de descarga de planilla Excel
    Ctrl-->>Gestor: Genera y entrega archivo Excel de detalle de Itemplans
```

---

## 5. Estructura de Campos Exportados (CSV / Excel)

| Columna | Tipo de Dato | Fuente BD / Modelo | Descripción y Valor de Negocio |
| :--- | :--- | :--- | :--- |
| **`itemplan`** | Texto | `planobra.itemplan` | Código único identificador de la obra Sisego. |
| **`nombre_obra`** | Texto | `planobra.nombreProyecto` | Denominación funcional de la obra o cliente Sisego. |
| **`region_nombre`** | Texto | `region.region` | Nombre de la región o zona geográfica. |
| **`estado_plan`** | Texto | `estadoic.estadoPlanDesc` | Estado operativo actual del Itemplan. |
| **`eecc_nombre`** | Texto | `empresacolaboradora.empresaColaboradora` | Nombre de la Empresa Colaboradora asignada. |
| **`fecha_registro`**| Fecha | `planobra.fechaRegistro` | Fecha de creación del Itemplan en el sistema. |

---

## 6. Vinculación con Historias de Usuario

* 📄 **`HU-FIJ-001`**: Bandeja de Gestión de Subproyectos, Filtros Relacionales y Exportación Multiformato.
* 📄 **`HU-USR-001`**: Autenticación y Selección de Módulos Operativos en el Panel Principal.
