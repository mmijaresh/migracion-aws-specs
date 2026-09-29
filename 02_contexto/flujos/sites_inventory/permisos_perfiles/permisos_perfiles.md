# Catálogo Funcional de Perfiles, Capacidades y Rutas - Dominio Sites Inventory

> **Propósito:** Documentar la matriz de capacidades de negocio (rutas, endpoints y módulos operativos) y su correspondencia con los microservicios Target en AWS (Spring Boot 3 / Angular 17+) a partir del levantamiento de roles y permisos del dominio **Sites Inventory**.

---

## 1. Resumen Ejecutivo del Modelo de Seguridad

El modelo de control de acceso basado en roles (RBAC) para el dominio **Sites Inventory** gobierna la administración de infraestructura física y lógica de estaciones de telecomunicaciones mediante tres niveles jerárquicos:

1. **Perfiles de Usuario (`Roles`):** Agrupadores de responsabilidades de negocio asignados según la función operativa y contractual del usuario (53 roles identificados entre personal interno de Telefónica/Integratel, Empresas Colaboradoras/EECC, Empresas Torreras, Gestión Legal y Mantenimiento).
2. **Capacidades Funcionales (`Permisos`):** Acciones atómicas de negocio (103 capacidades levantadas que abarcan alta de sitios, búsqueda y saneamiento, licenciamiento municipal, contratos marco, inventario de celdas/antenas, desmantelamiento/bajas y gobierno documental).
3. **Mapeo a Microservicios Target:** Las rutas y pantallas del sistema legacy (`siteinventory.plandeobras.com`) se desacoplan hacia contratos de API REST en Spring Boot 3 (`ms-sites-inventory`, `ms-sanitation-bys`, `ms-cell-inventory`, `ms-removal-sites`, `ms-document-manager`, `ms-usuarios-iam`, `ms-fastdata`) y microfrontends en Angular 17+.

---

## 2. Matriz de Módulos Funcionales y Capacidades

| Módulo Operativo Legacy | URL Legacy (`siteinventory.plandeobras.com`) | Módulo Target (Angular 17+) | Microservicio AWS Target | Principales Capacidades / Permisos Levantados |
| :--- | :--- | :--- | :--- | :--- |
| **Gestión de Códigos Únicos (Core Sites)** | `/uniquecodes/` | `sites-uniquecodes` | `ms-sites-inventory` | `Visualizar Codigo Unico`, `Crear Codigo Unico`, `Editar Codigo Unico`, `Eliminar Codigo Unico`, `Edit estado sitio`, `Edit fecha trafico`, `Edit fecha puesta en servicio`, `Edit fecha fin contrato`, `Edit disolucion contractual`, `Edit fecha trunco`, `Edit Codigo anterior`, `Api Access`. |
| **Parámetros Técnicos y Carga Masiva** | `/uniquecodes/import-masive` | `sites-import-masivo` | `ms-sites-inventory` / `ms-fastdata` | `Edit Nombre estacion`, `Edit Tipo estacion`, `Edit infra`, `Edit piso`, `Edit servi`, `Edit tipo de instalacion`, `Edit operatividad sitio`, `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Enlazar Ran sharing`. |
| **Bitácora y Comentarios de Sitio** | `/uniquecodes/comments` | `sites-bitacora` | `ms-sites-inventory` | `Crea comentario Codigo Unico`, `Edit comentario Codigo Unico`. |
| **Expediente Documental de Estaciones** | `/uniquecodes/documents` | `sites-documentos` | `ms-document-manager` (AWS S3) | `Crear Documento`, `Ver Documentos`, `Borrar Documento`. |
| **Búsqueda y Saneamiento (BYS - Altas)** | `/search-sanitation/` | `bys-requerimientos-alta` | `ms-sanitation-bys` | **Ciclo de Requerimiento:** `Crear Req. Alta`, `Asignar Req. Alta`, `Asociar Codigo Unico a Req. Alta`, `Truncar req. alta`, `Edit estado req. alta`, `Listar flujos bs`, `Visualizar Codigo Unico Bs`.<br>**Hitos (Registrar / Editar / Validar):** `Carta Inicio`, `Anteproyecto`, `Licencia`, `LPE` (Energía), `RF`, `Contratos`, `Contrato Inicial`, `Codigo Real State`, `Renta`, `DC` (Diseño/Construcción), `AC`, `Acta Aceptacion`. |
| **Contratos Marco y Rentas** | `/search-sanitation/contracts-marco`<br>`/values-contracts-marco` | `bys-contratos-marco` | `ms-sanitation-bys` / `ms-sites-inventory` | `Crear contrato marco`, `Editar contrato marco`, `Inactivar contrato marco`, `Listar contrato marco`, `Listar empresas`, `Crear valor renta`, `Listar valores renta`, `Editar valor renta`. |
| **Rectificación y Regularización BYS** | `/search-sanitation/document-rectification`<br>`/search-sanitation/history` | `bys-regularizacion-docs` | `ms-document-manager` / `ms-sanitation-bys` | `Regularizar documentos BYS`, `Editar Documento`, `Ver Documentos`, `Ver Todos los Documentos`. |
| **Inventario de Celdas (Cell Inventory)** | `/cell-inventory/`<br>`/cell-inventory/import-masive` | `cell-inventory` | `ms-cell-inventory` | `Visualizar celdas`, `Crear celdas`, `Editar celdas`, `Eliminar celdas`, `Crear frecuencias`. |
| **Catálogos RF (Antenas y Controladores)** | `/cell-inventory/antenna-models`<br>`/cell-inventory/controllers` | `cell-catalogos-rf` | `ms-cell-inventory` | `Visualizar Modelo Antenas`, `Crear Modelo Antenas`, `Editar Modelo Antenas`, `Editar frecuencias`, `Crear controladores`, `Editar controladores`. |
| **Reportes y FastData Celdas** | `/cell-inventory/repository-reports` | `cell-reportes` | `ms-fastdata` / `ms-cell-inventory` | `Visualizar Repositorio Cell`, `Visualizar Repositorio Reportes`. |
| **Bajas y Desmontaje de Sitios** | `/removal-site/` | `sites-bajas-desmontaje` | `ms-removal-sites` | `Crear sol baja sitio`, `Crear req. baja sitio`, `Observar sol baja sitio`, `Edit fecha baja sitio`, `Visualizar Baja sitio`. |
| **Gobierno, Auditoría y Seguridad** | `/main-maintance/audits`<br>`/main-maintance/roles-permissions` | `admin-seguridad-iam` | `ms-usuarios-iam` | `Crear Rol`, `Visualizar Log Auditoria Cell`, `Visualizar Tabla Auditoria`. |

---

## 3. Catálogo de Perfiles Clave y Capacidades Asignadas

```mermaid
graph TD
    subgraph AdminSeguridad ["Administración, Gobierno e Integración"]
        R_ADM["Administrador"]
        R_ROL["Gestor de Roles"]
        R_AUD["Auditor"]
        R_API["Acceso API"]
    end

    subgraph FlujoBYS ["Búsqueda, Saneamiento (BYS) & Despliegue"]
        R_CONTRATISTA["Contratista (EECC)"]
        R_TORRERO["Torrero"]
        R_DESIGNADOR["Designador"]
        R_IMP["Implementador / Despliegue"]
        R_ENERGIA["Gestor de Energía"]
        R_RF["Rf"]
    end

    subgraph LegalRentas ["Legal, Contratos & Predios"]
        R_LEGAL["Legal"]
        R_CONTRATOS["Contratos"]
        R_MARCO["Gestor Contratos Marco"]
        R_FACILITIES["Facilities"]
    end

    subgraph OperacionesRed ["Operación, Red & Celdas"]
        R_OPE["Operaciones"]
        R_REGULATORIO["Regulatorio"]
        R_CELL_CREA["Creador Celdas"]
        R_CELL_EDIT["Editor Celdas"]
        R_REP["Visualizador Repositorio Reportes"]
    end

    subgraph BajasDesmontaje ["Bajas, Desmontajes & Reubicación"]
        R_PLANNING["Planning"]
        R_SOL_TDP["Solicitante TDP"]
        R_DESMONTADOR["Desmontador / Gestor Desmontaje"]
        R_REUBICADOR["Reubicador / Gestor Reubicador"]
    end

    subgraph ModulosTarget ["Microservicios AWS Target"]
        M_CORE["ms-sites-inventory (Códigos Únicos)"]
        M_BYS["ms-sanitation-bys (Flujos BYS & Hitos)"]
        M_CELL["ms-cell-inventory (Celdas, Antenas, Frecuencias)"]
        M_REMOVAL["ms-removal-sites (Bajas y Desmontaje)"]
        M_DOCS["ms-document-manager (Expediente S3)"]
        M_IAM["ms-usuarios-iam (Roles y Auditoría)"]
    end

    %% Relaciones Admins
    R_ADM -->|"Control Total"| M_CORE
    R_ADM -->|"Gestión Completa"| M_BYS
    R_ADM -->|"Configuración Catálogos"| M_CELL
    R_ROL -->|"Administración RBAC"| M_IAM
    R_AUD -->|"Logs de Trazabilidad"| M_IAM
    R_API -->|"Consumo M2M"| M_CORE

    %% Relaciones BYS
    R_CONTRATISTA -->|"Registro / Edición Hitos (Carta, Anteproyecto, Licencia)"| M_BYS
    R_TORRERO -->|"Registro Técnico de Infraestructura"| M_BYS
    R_DESIGNADOR -->|"Asignación & Trunco de Req. Alta"| M_BYS
    R_IMP -->|"Validación de Carta Inicio & Acta Aceptación"| M_BYS
    R_ENERGIA -->|"Validación Factibilidad LPE / AC / DC"| M_BYS
    R_RF -->|"Validación Técnica Radiofrecuencia"| M_BYS

    %% Relaciones Legal y Rentas
    R_LEGAL -->|"Validación Contratos y Renta"| M_BYS
    R_MARCO -->|"Mantenimiento Contratos Marco & Tarifarios"| M_BYS
    R_CONTRATOS -->|"Disolución Contractual y Fin Contrato"| M_CORE

    %% Relaciones Operaciones y Celdas
    R_OPE -->|"Operatividad, Estado y RAN Sharing"| M_CORE
    R_REGULATORIO -->|"Control Fecha de Tráfico / MTC"| M_CORE
    R_CELL_CREA -->|"Carga Masiva de Celdas y Frecuencias"| M_CELL
    R_CELL_EDIT -->|"Actualización de Parámetros Celulares"| M_CELL
    R_REP -->|"Extracción FastData / Reportes"| M_CELL

    %% Relaciones Bajas y Desmontajes
    R_SOL_TDP -->|"Generación Solicitud de Baja"| M_REMOVAL
    R_PLANNING -->|"Dictamen y Observación de Baja"| M_REMOVAL
    R_DESMONTADOR -->|"Ejecución y Fecha de Desmontaje"| M_REMOVAL
    R_REUBICADOR -->|"Enlace Código Anterior y Reubicación"| M_CORE
```

---

## 4. Agrupación Funcional de Familias de Roles

### A. Dominio Búsqueda y Saneamiento (BYS / Altas)
* **`Contratista` y `Torrero` (29 capacidades cada uno):** Roles operativos ejecutores. Tienen permisos para registrar y editar los hitos documentales y técnicos de campo: Carta de Inicio, Anteproyecto, Licencia Municipal, LPE, RF, Contratos, Renta, DC (Diseño y Construcción) y Acta de Aceptación.
* **`Designador`:** Responsable del gobierno inicial de la solicitud de alta. Asigna el requerimiento a la contrata, valida el anteproyecto y posee la potestad de truncar el requerimiento si es inviable.
* **`Implementador` / `Despliegue Implementador`:** Valida formalmente la Carta de Inicio y el Acta de Aceptación de la obra, actualiza el estado del requerimiento de alta y controla la fecha de puesta en servicio (P.E.S.).
* **`Rf` & `Gestor de Energía`:** Roles especialistas técnicos. `Rf` registra y valida parámetros de radiofrecuencia; `Gestor de Energía` valida hitos de suministro eléctrico (AC/DC y factibilidad LPE).

### B. Dominio Legal, Predial y Contratos Marco
* **`Legal`:** Valida la legalidad de los contratos de arrendamiento y las condiciones económicas de renta previo al alta del sitio.
* **`Gestor Contratos Marco`:** Administra el catálogo de acuerdos marco con empresas propietarias/torreras, fijando bandas de precios y valores estándar de renta.
* **`Contratos`:** Gestiona el ciclo contractual en operación: causales de disolución contractual, vencimiento de contratos de arrendamiento y causales de baja por expiración legal.

### C. Dominio Red Celular y Parámetros Técnicos (Cell Inventory)
* **`Creador Celdas` / `Editor Celdas`:** Gestionan altas, modificaciones y bajas lógicas de celdas celulares en tecnologías 2G/3G/4G/5G, asignación de frecuencias y relaciones de sectorización.
* **`Administrador` (Exclusivo en Catálogos):** Mantiene los catálogos base de modelos de antenas y controladores (BSC/RNC).
* **`Visualizador Repositorio Reportes CU`:** Consulta y exporta repositorios consolidados de configuración de red mediante consultas analíticas (`ms-fastdata`).

### D. Dominio Ciclo de Vida: Bajas, Desmontajes y Reubicaciones
* **`Solicitante TDP` & `Transporte`:** Inician formalmente las solicitudes de baja técnica por obsolescencia, optimización de red o desmonte forzoso.
* **`Planning`:** Evalúa el impacto de cobertura y decide observar o dar curso a la baja del sitio.
* **`Desmontador` & `Gestor de Desmontaje`:** Coordinan el desmantelamiento físico de la infraestructura y fijan la fecha oficial de baja.
* **`Reubicador` & `Despliegue Reubicador`:** Mantienen la trazabilidad histórica de la estación, vinculando el nuevo código único con el código anterior para garantizar la continuidad del inventario.