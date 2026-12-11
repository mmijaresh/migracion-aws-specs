---
flow_id: "FL-FIJ-ADM-044"
name: "Flujo de Itemplan Madre Pep2"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "APROBADO"
permission_db_id: 1043
route: "/getBandejaItemMadrePep"
controller: "controllers/cf_itemplan_madre/c_bandeja_reg_pep.php"
view: "views/vf_itemaplan_madre/v_bandeja_reg_pep.php"
---

# Flujo de Itemplan Madre Pep2

> **Identificador del Flujo:** `FL-FIJ-ADM-044`  
> **Categoría / Sección:** `Administrativo Presupuesto`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_itemplan_madre/c_bandeja_reg_pep.php`  
> **Vista Principal HTML:** `views/vf_itemaplan_madre/v_bandeja_reg_pep.php`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión operativa y control administrativo del subflujo Itemplan Madre Pep2 en el sistema de Red Fija. Garantiza la trazabilidad transaccional, el cumplimiento de las reglas de negocio `RN-FIJ-001` a `RN-FIJ-020` y la consistencia con las bases de datos operacionales de Plan Obra 2.0.

### 1.2 Alcance
Aplica a los analistas de gestión administrativa de Red Fija, supervisores de operaciones, administradores de finanzas y contratos, Empresas Colaboradoras (EECC) y módulos de soporte de Plan Obra 2.0.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_front ["1. Consola de Asignación Itemplan Madre a PEP2"]
        A["🟢 Inicio: Vinculación Itemplan Madre - PEP2"] --> B["Seleccionar Itemplan Madre y Elemento PEP2 (Consola itemplan_madre_pep2)"]
        B --> C{"❓ ¿Vinculación Conforme a Reglas de Negocio?"}
        C -- "Sí" --> D["Confirmar Registro de Asociación (asociarMadrePep2)"]
        C -- "No" --> E["Notificar Incompatibilidad entre Proyecto y PEP2"]
        E --> B
    end

    subgraph sub_back ["2. Actualización Base de Datos"]
        D --> F["Guardar Relación Itemplan Madre - Elemento PEP2"]
        F --> G["Habilitar Imputación de Hijas a la Bolsa Madre"]
        G --> H["🟢 Fin: Itemplan Madre Vinculado a PEP2"]
    end
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_front ["1. Consola de Asignación Itemplan Madre a PEP2"]
        A["🟢 Inicio: Vinculación Itemplan Madre - PEP2"] --> B["Seleccionar Itemplan Madre y Elemento PEP2 (Consola itemplan_madre_pep2)"]
        B --> C{"❓ ¿Vinculación Conforme a Reglas de Negocio?"}
        C -- "Sí" --> D["Confirmar Registro de Asociación (asociarMadrePep2)"]
        C -- "No" --> E["Notificar Incompatibilidad entre Proyecto y PEP2"]
        E --> B
    end

    subgraph sub_back ["2. Actualización Base de Datos"]
        D --> F["Guardar Relación Itemplan Madre - Elemento PEP2"]
        F --> G["Habilitar Imputación de Hijas a la Bolsa Madre"]
        G --> H["🟢 Fin: Itemplan Madre Vinculado a PEP2"]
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
- `GET /getBandejaItemMadrePep`: Carga de consola y consulta de registros (`id_permiso: 1043`).
- `POST /getBandejaItemMadrePep`: Procesamiento y persistencia de transacciones administrativas.

---

## 5. Reglas de Negocio, Validaciones y Contratos de Datos

- **RN-FIJ-001 (Control de Acceso por Perfil):** Requiere autenticación activa y validación de `id_permiso: 1043` en la matriz RBAC.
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
