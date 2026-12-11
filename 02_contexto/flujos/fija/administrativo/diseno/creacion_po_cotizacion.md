---
flow_id: "FL-FIJ-ADM-017"
name: "Flujo de Creacion Po Cotizacion"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "APROBADO"
permission_db_id: 1016
route: "/getPoRegistroCotizacion"
controller: "controllers/cf_plan_obra/c_po_registro_cotizacion.php"
view: "views/vf_plan_obra/v_po_registro_cotizacion.php"
---

# Flujo de Creacion Po Cotizacion

> **Identificador del Flujo:** `FL-FIJ-ADM-017`  
> **Categoría / Sección:** `Administrativo Diseño`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_plan_obra/c_po_registro_cotizacion.php`  
> **Vista Principal HTML:** `views/vf_plan_obra/v_po_registro_cotizacion.php`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión operativa y control administrativo del subflujo Creacion Po Cotizacion en el sistema de Red Fija. Garantiza la trazabilidad transaccional, el cumplimiento de las reglas de negocio `RN-FIJ-001` a `RN-FIJ-020` y la consistencia con las bases de datos operacionales de Plan Obra 2.0.

### 1.2 Alcance
Aplica a los analistas de gestión administrativa de Red Fija, supervisores de operaciones, administradores de finanzas y contratos, Empresas Colaboradoras (EECC) y módulos de soporte de Plan Obra 2.0.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_front ["1. Consola de Generación de PO Cotización"]
        A["🟢 Inicio: Crear PO de Cotización"] --> B["Seleccionar Itemplan y Cargar Partidas Cotizadas (Consola creacion_po_cotizacion)"]
        B --> C{"❓ ¿Monto de Cotización Aprobado en Sisego?"}
        C -- "Sí" --> D["Generar PO de Cotización (generarPoCotizacion)"]
        C -- "No" --> E["Notificar Falta de Aprobación Presupuestal de Cotización"]
        E --> B
    end

    subgraph sub_back ["2. Backend y Generación de Pedido"]
        D --> F["Crear Registro de PO Tipo Cotización en Estado PENDIENTE APROBACION"]
        F --> G["Asignar Correlativo de PO y Notificar a EECC"]
        G --> H["🟢 Fin: PO Cotización Generada Exitosamente"]
    end
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_front ["1. Consola de Generación de PO Cotización"]
        A["🟢 Inicio: Crear PO de Cotización"] --> B["Seleccionar Itemplan y Cargar Partidas Cotizadas (Consola creacion_po_cotizacion)"]
        B --> C{"❓ ¿Monto de Cotización Aprobado en Sisego?"}
        C -- "Sí" --> D["Generar PO de Cotización (generarPoCotizacion)"]
        C -- "No" --> E["Notificar Falta de Aprobación Presupuestal de Cotización"]
        E --> B
    end

    subgraph sub_back ["2. Backend y Generación de Pedido"]
        D --> F["Crear Registro de PO Tipo Cotización en Estado PENDIENTE APROBACION"]
        F --> G["Asignar Correlativo de PO y Notificar a EECC"]
        G --> H["🟢 Fin: PO Cotización Generada Exitosamente"]
    end
```

---

## 3. Matriz de Roles y Responsabilidades (RACI)

| Rol / Actor | Función Principal | R | A | C | I |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Gestor Administrativo** | Registro, control y aprobación de transacciones operativas | **R** | **A** | C | I |
| **Analista de Red Fija** | Control de calidad, auditoría y seguimiento presupuestal | C | A | **R** | I |
| **Empresa Colaboradora (EECC)** | Consulta de estados, avances y partidas aplicables | I | I | C | **R** |
| **Plataforma Plan Obra 2.0** | Orquestación, validación de negocio y persistencia DB | **R** | **A** | I | I |

---

## 4. Catálogo de Componentes de Interfaz y Endpoints REST/Petición Asíncrona

### 4.1 Componentes de Interfaz UI
- **Consola de Control:** Formulario estructurado con controles de selección, filtros y tabla DataTables.
- **Acciones Operativas:** Botones de Registro, Aprobación, Edición, Cambio de Estado y Exportación Multiformato.

### 4.2 Endpoints Operativos Backend
- `GET /getPoRegistroCotizacion`: Carga de consola y consulta de registros (`id_permiso: 1016`).
- `POST /getPoRegistroCotizacion`: Procesamiento y persistencia de transacciones administrativas.

---

## 5. Reglas de Negocio, Validaciones y Contratos de Datos

- **RN-FIJ-001 (Control de Acceso por Perfil):** Requiere autenticación activa y validación de `id_permiso: 1016` en la matriz RBAC.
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

## 8.1 Matriz Estandarizada de Campos Exportados (CSV / Excel)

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
