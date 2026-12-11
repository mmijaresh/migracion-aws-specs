---
flow_id: "FL-FIJ-ADM-013"
name: "Flujo de Bandeja Firma Digital"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "APROBADO"
permission_db_id: 1012
route: "/getBandejaFirmaDigitalMO"
controller: "controllers/cf_liquidacion/c_bandeja_firma_digital_mo.php"
view: "views/vf_liquidacion/v_bandeja_firma_digital_mo.php"
---

# Flujo de Bandeja Firma Digital

> **Identificador del Flujo:** `FL-FIJ-ADM-013`  
> **Categoría / Sección:** `Administrativo Certificación`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_liquidacion/c_bandeja_firma_digital_mo.php`  
> **Vista Principal HTML:** `views/vf_liquidacion/v_bandeja_firma_digital_mo.php`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión operativa y control administrativo del subflujo Bandeja Firma Digital en el sistema de Red Fija. Garantiza la trazabilidad transaccional, el cumplimiento de las reglas de negocio `RN-FIJ-001` a `RN-FIJ-020` y la consistencia con las bases de datos operacionales de Plan Obra 2.0.

### 1.2 Alcance
Aplica a los analistas de gestión administrativa de Red Fija, supervisores de operaciones, administradores de finanzas y contratos, Empresas Colaboradoras (EECC) y módulos de soporte de Plan Obra 2.0.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Flujo De Bandeja Firma Digital"] --> B["Cargar Bandeja de Control y Listado de Casos Pendientes (Componente #contTablaFirmaDigital)"]
    B --> C{"¿Dictamen del Analista de Obra?"}
    C -- "Aplicar Criterios de Selección (Selector #cmbEmpresaColab)" --> D1["Filtrar Lista de Expedientes por Atender"]
    C -- "Revisar Documentación y Evidencias" --> D2["Desplegar Modal de Evaluación (Modal #modalAlertaValidacion)"]
    C -- "Confirmar Aprobación / Rechazo" --> D3["Enviar Dictamen de Validación al Orquestador"]
    
    D1 --> E1["Actualizar Expedientes Visualizados en Consola (Componente #contTablaFirmaDigital)"]
    D2 --> E2{"¿Expediente Cumple los Requisitos?"}
    E2 -- "No (Con Observaciones)" --> F1["🔴 Registrar Marca de Observación y Devolver"]
    E2 -- "Sí (Aprobado)" --> F2["Aprobar Expediente y Transicionar Estado de Obra"]
    D3 --> F2
    F2 --> G["🟢 Fin: Estado de Obra Actualizado Conforme"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Operador / Analista de Obra
    participant V as Consola Operativa
    participant C as Controlador Orquestador
    participant M as Repositorio Maestro de Datos

    U->>V: 1. Ingresa a la consola de Flujo De Bandeja Firma Digital y aplica filtros
    V->>C: 2. Transmite solicitud de consulta y parámetros
    C->>M: 3. Consulta registros y validaciones de negocio
    M-->>C: 4. Retorna estructura de datos y saldos correspondientes
    C-->>V: 5. Retorna respuesta procesada con datos actualizados
    V-->>U: 6. Despliega grilla operativa y confirma conformidad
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
- `GET /getBandejaFirmaDigitalMO`: Carga de consola y consulta de registros (`id_permiso: 1012`).
- `POST /getBandejaFirmaDigitalMO`: Procesamiento y persistencia de transacciones administrativas.

---

## 5. Reglas de Negocio, Validaciones y Contratos de Datos

- **RN-FIJ-001 (Control de Acceso por Perfil):** Requiere autenticación activa y validación de `id_permiso: 1012` en la matriz RBAC.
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
