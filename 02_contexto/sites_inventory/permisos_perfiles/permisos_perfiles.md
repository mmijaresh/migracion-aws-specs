# Catálogo Funcional de Roles/Perfiles y Permisos/Accesos - Dominio Sites Inventory

> **Propósito:** Documentar la matriz oficial de roles/perfiles de usuario y permisos/accesos (acciones y vistas operativas), así como su correspondencia con los microservicios Target en AWS (Spring Boot 3 / Angular 17+) a partir del levantamiento de seguridad del dominio **Sites Inventory**.

---

## 1. Resumen Ejecutivo y Distinción Conceptual del Modelo de Seguridad (RBAC)

El modelo de control de acceso basado en roles (RBAC) para el dominio **Sites Inventory** se fundamenta en la distinción estricta entre dos conceptos clave:

1. **Roles o Perfiles (Asociados a nivel de Usuario):**
   * Son las identidades y perfiles de responsabilidad que se asocian directamente a las **cuentas de usuarios** en la plataforma.
   * Definen qué rol operativo, técnico o contractual desempeña una persona o cuenta de servicio.
   * **Ejemplos oficiales:** `Designador`, `Legal`, `Administrador`, `Visualizador C.U`, `Operaciones`, `Contratista`, `Torrero`, `Implementador`, etc. (Total: **53 roles/perfiles oficiales**).
   * Un usuario puede tener asignados uno o múltiples roles de forma acumulativa conforme a la regla [`RN-SIT-005`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-005-permisos-de-acceso-segregación-y-confidencialidad-del-inventario-por-empresa).

2. **Permisos o Accesos (Acciones y Vistas en la Aplicación):**
   * Representan la **acción concreta que se puede realizar** (crear, editar, eliminar, validar, listar, registrar, etc.) o la **vista/pantalla a la que se tiene acceso** dentro del sistema.
   * Son los privilegios atómicos que están contenidos dentro de los roles o perfiles y que gobiernan la visibilidad de opciones en interfaz (Angular) y la autorización de endpoints en el backend (Spring Boot 3).
   * **Ejemplos oficiales:** `Visualizar celdas`, `Visualizar Codigo Unico`, `Crear Codigo Unico`, `Crear Rol`, `Editar celdas`, `Eliminar Codigo Unico`, `Validar LPE`, etc. (Total: **103 permisos/accesos únicos oficiales**).

3. **Mapeo a Microservicios Target en AWS:**
   * Las vistas y acciones del sistema legacy (`siteinventory.plandeobras.com`) se desacoplan hacia contratos de API REST en Spring Boot 3 (`ms-sites-inventory`, `ms-sanitation-bys`, `ms-cell-inventory`, `ms-removal-sites`, `ms-document-manager`, `ms-usuarios-iam`, `ms-fastdata`) y microfrontends en Angular 17+, protegidos por tokens JWT con claims y authorities derivados de los permisos y accesos del usuario.

---

## 2. Matriz de Módulos Funcionales y Capacidades

| Módulo Operativo Legacy | URL Legacy (`siteinventory.plandeobras.com`) | Módulo Target (Angular 17+) | Microservicio AWS Target | Permisos o Accesos Asociados (Acciones y Vistas) |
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

## 3. Catálogo de Roles/Perfiles Clave y Permisos/Accesos Asignados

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
* **`Contratista` y `Torrero` (29 capacidades cada uno):** Roles operativos ejecutores de campo. Comparten 27 permisos sobre los hitos de B&S (Carta de Inicio, Anteproyecto, Licencia Municipal, LPE, RF, Contratos, Renta, DC y Acta de Aceptación). Difieren estrictamente en una capacidad por segregación funcional (SoD):
  * **`Contratista`:** Posee `Editar valor renta` (negociación económica) y NO tiene `Editar Codigo Real State`.
  * **`Torrero`:** Posee `Editar Codigo Real State` (gestión catastral/inmobiliaria de infraestructura pasiva) y NO tiene `Editar valor renta`.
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

---

## 5. Matriz Oficial Exhaustiva de Roles/Perfiles y Permisos/Accesos (53 Roles, 103 Permisos, 300 Asignaciones)

> **Línea Base Oficial:** Especificación extraída directamente del módulo `SiteInventory` (Legacy HubLean / Core Sites).  
> **Totales Auditados:** 53 Roles | 103 Permisos Únicos | 300 Asignaciones Efectivas.

### 5.1 Matriz Consolidada de los 53 Roles o Perfiles (Asociados al Usuario)

| # | Rol o Perfil (Asignado al Usuario) | N° Permisos | Permisos o Accesos Asignados (Acciones y Vistas) | Microservicio AWS Target Principal |
| :-: | :--- | :-: | :--- | :--- |
| 1 | **`Acceso API`** | 2 | `Api Access`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 2 | **`Administracion`** | 1 | `Crear req. baja sitio` | `ms-removal-sites` |
| 3 | **`Administrador`** | 73 | `Asignar Req. Alta`, `Borrar Documento`, `Crea comentario Codigo Unico`, `Crear Codigo Unico`, `Crear Documento`, `Crear Modelo Antenas`, `Crear Req. Alta`, `Crear contrato marco`, `Crear controladores`, `Crear frecuencias`, `Crear valor renta`, `Edit Leyenda torre`, `Edit comentario Codigo Unico`, `Edit estado sitio`, `Edit operatividad sitio`, `Editar AC`, `Editar Acta Aceptacion`, `Editar Anteproyecto`, `Editar Carta Inicio`, `Editar Codigo Real State`, `Editar Codigo Unico`, `Editar Contrato Inicial`, `Editar Contratos`, `Editar DC`, `Editar Documento`, `Editar LPE`, `Editar Licencia`, `Editar Modelo Antena`, `Editar Modelo Antenas`, `Editar RF`, `Editar Renta`, `Editar contrato marco`, `Editar controladores`, `Editar frecuencias`, `Editar valor renta`, `Eliminar Codigo Unico`, `Eliminar celdas`, `Inactivar contrato marco`, `Listar contrato marco`, `Listar empresas`, `Listar valores renta`, `Registrar AC`, `Registrar Acta Aceptacion`, `Registrar Anteproyecto`, `Registrar Carta Inicio`, `Registrar Codigo Real State`, `Registrar Contrato Inicial`, `Registrar Contratos`, `Registrar DC`, `Registrar LPE`, `Registrar Licencia`, `Registrar RF`, `Registrar Renta`, `Regularizar documentos BYS`, `Validar AC`, `Validar Acta Aceptacion`, `Validar Anteproyecto`, `Validar Carta Inicio`, `Validar Contrato Inicial`, `Validar Contratos`, `Validar DC`, `Validar LPE`, `Validar Licencia`, `Validar RF`, `Validar Renta`, `Ver Documentos`, `Ver Todos los Documentos`, `Visualizar Codigo Unico`, `Visualizar Codigo Unico Bs`, `Visualizar Log Auditoria Cell`, `Visualizar Modelo Antenas`, `Visualizar Repositorio Cell`, `Visualizar Repositorio Reportes` | `ms-sanitation-bys` |
| 4 | **`Administrador de documentos`** | 4 | `Borrar Documento`, `Crear Documento`, `Editar Documento`, `Ver Documentos` | `ms-document-manager` |
| 5 | **`Analista Procesos`** | 6 | `Edit Codigos Unicos Similares`, `Edit Nombre estacion`, `Edit Tipo estacion`, `Editar Codigo Unico`, `Visualizar Codigo Unico`, `Visualizar Codigo Unico Bs` | `ms-sites-inventory` |
| 6 | **`Asociar Cod. Unico a req. alta`** | 1 | `Asociar Codigo Unico a Req. Alta` | `ms-sanitation-bys` |
| 7 | **`Auditor`** | 1 | `Visualizar Tabla Auditoria` | `ms-usuarios-iam` |
| 8 | **`Calidad y Desempeño`** | 1 | `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 9 | **`Consultor`** | 2 | `Visualizar Codigo Unico`, `Visualizar celdas` | `ms-cell-inventory` |
| 10 | **`Contratista`** | 29 | `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit tipo de instalacion`, `Editar AC`, `Editar Acta Aceptacion`, `Editar Anteproyecto`, `Editar Carta Inicio`, `Editar Contrato Inicial`, `Editar Contratos`, `Editar DC`, `Editar LPE`, `Editar Licencia`, `Editar RF`, `Editar Renta`, `Editar valor renta`, `Listar valores renta`, `Registrar AC`, `Registrar Acta Aceptacion`, `Registrar Anteproyecto`, `Registrar Carta Inicio`, `Registrar Codigo Real State`, `Registrar Contrato Inicial`, `Registrar Contratos`, `Registrar DC`, `Registrar LPE`, `Registrar Licencia`, `Registrar RF`, `Registrar Renta`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 11 | **`Contratos`** | 9 | `Crear req. baja sitio`, `Edit disolucion contractual`, `Edit fecha fin contrato`, `Edit infra`, `Edit piso`, `Edit servi`, `Edit tipo de instalacion`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 12 | **`Creador C.U`** | 2 | `Crear Codigo Unico`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 13 | **`Creador Celdas`** | 4 | `Crear celdas`, `Eliminar celdas`, `Visualizar Codigo Unico`, `Visualizar celdas` | `ms-cell-inventory` |
| 14 | **`Crear comentario cu`** | 1 | `Crea comentario Codigo Unico` | `ms-sites-inventory` |
| 15 | **`Desempeño`** | 3 | `Edit fecha trafico`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 16 | **`Designador`** | 5 | `Asignar Req. Alta`, `Listar flujos bs`, `Truncar req. alta`, `Validar Anteproyecto`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 17 | **`Desmontador`** | 5 | `Crea comentario Codigo Unico`, `Edit comentario Codigo Unico`, `Edit fecha baja sitio`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 18 | **`Despliegue`** | 10 | `Crea comentario Codigo Unico`, `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit comentario Codigo Unico`, `Edit estado req. alta`, `Edit fecha puesta en servicio`, `Edit fecha trunco`, `Editar Codigo Unico`, `Enlazar Ran sharing`, `Visualizar Codigo Unico` | `ms-sanitation-bys` |
| 19 | **`Despliegue Desmontador`** | 8 | `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit fecha baja sitio`, `Edit infra`, `Edit piso`, `Edit servi`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 20 | **`Despliegue Implementador`** | 7 | `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit estado req. alta`, `Edit fecha puesta en servicio`, `Edit fecha trunco`, `Edit operatividad sitio`, `Editar Codigo Unico` | `ms-sanitation-bys` |
| 21 | **`Despliegue Reubicador`** | 8 | `Edit Codigo anterior`, `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit estado req. alta`, `Edit fecha puesta en servicio`, `Edit fecha trunco`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-sanitation-bys` |
| 22 | **`Editar comentario cu`** | 1 | `Edit comentario Codigo Unico` | `ms-sites-inventory` |
| 23 | **`Editor C.U`** | 3 | `Editar Codigo Unico`, `Eliminar Codigo Unico`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 24 | **`Editor Celdas`** | 3 | `Editar celdas`, `Visualizar Codigo Unico`, `Visualizar celdas` | `ms-cell-inventory` |
| 25 | **`Facilities`** | 1 | `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 26 | **`Gestor Contratos Marco`** | 8 | `Crear contrato marco`, `Crear valor renta`, `Editar contrato marco`, `Editar valor renta`, `Inactivar contrato marco`, `Listar contrato marco`, `Listar empresas`, `Listar valores renta` | `ms-sanitation-bys` |
| 27 | **`Gestor Implementacion`** | 2 | `Visualizar Codigo Unico`, `Visualizar celdas` | `ms-cell-inventory` |
| 28 | **`Gestor Reubicador`** | 3 | `Observar sol baja sitio`, `Visualizar Baja sitio`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 29 | **`Gestor de Desmontaje`** | 2 | `Visualizar Baja sitio`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 30 | **`Gestor de Energía`** | 2 | `Validar AC`, `Validar DC` | `ms-sites-inventory` |
| 31 | **`Gestor de Proyecto`** | 1 | `Validar LPE` | `ms-sanitation-bys` |
| 32 | **`Gestor de Roles`** | 1 | `Crear Rol` | `ms-usuarios-iam` |
| 33 | **`Implementador`** | 8 | `Edit estado req. alta`, `Editar Carta Inicio`, `Editar Codigo Real State`, `Registrar Carta Inicio`, `Registrar Codigo Real State`, `Validar Acta Aceptacion`, `Validar Carta Inicio`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 34 | **`Legal`** | 4 | `Listar valores renta`, `Validar Contratos`, `Validar Renta`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 35 | **`Nombre estacion`** | 1 | `Edit Nombre estacion` | `ms-sites-inventory` |
| 36 | **`Operaciones`** | 12 | `Crea comentario Codigo Unico`, `Crear req. baja sitio`, `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit Nombre estacion`, `Edit comentario Codigo Unico`, `Edit estado req. alta`, `Edit estado sitio`, `Edit operatividad sitio`, `Editar Codigo Unico`, `Enlazar Ran sharing`, `Visualizar Codigo Unico` | `ms-sanitation-bys` |
| 37 | **`Optimización`** | 5 | `Edit Codigo anterior`, `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 38 | **`Planificador`** | 2 | `Crear Req. Alta`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 39 | **`Planning`** | 3 | `Observar sol baja sitio`, `Visualizar Baja sitio`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 40 | **`Propietario Servicio`** | 2 | `Crear req. baja sitio`, `Edit servi` | `ms-removal-sites` |
| 41 | **`Regularizador de documentos BYS`** | 1 | `Regularizar documentos BYS` | `ms-document-manager` |
| 42 | **`Regulatorio`** | 3 | `Edit fecha trafico`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 43 | **`Reubicador`** | 5 | `Crea comentario Codigo Unico`, `Edit Codigo anterior`, `Edit comentario Codigo Unico`, `Editar Codigo Unico`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 44 | **`Rf`** | 3 | `Registrar RF`, `Validar RF`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 45 | **`Solicitante TDP`** | 3 | `Crear sol baja sitio`, `Visualizar Baja sitio`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 46 | **`Tipo estacion`** | 1 | `Edit Tipo estacion` | `ms-sites-inventory` |
| 47 | **`Torrero`** | 29 | `Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit tipo de instalacion`, `Editar AC`, `Editar Acta Aceptacion`, `Editar Anteproyecto`, `Editar Carta Inicio`, `Editar Codigo Real State`, `Editar Contrato Inicial`, `Editar Contratos`, `Editar DC`, `Editar LPE`, `Editar Licencia`, `Editar RF`, `Editar Renta`, `Listar valores renta`, `Registrar AC`, `Registrar Acta Aceptacion`, `Registrar Anteproyecto`, `Registrar Carta Inicio`, `Registrar Codigo Real State`, `Registrar Contrato Inicial`, `Registrar Contratos`, `Registrar DC`, `Registrar LPE`, `Registrar Licencia`, `Registrar RF`, `Registrar Renta`, `Visualizar Codigo Unico Bs` | `ms-sanitation-bys` |
| 48 | **`Transporte`** | 2 | `Crear req. baja sitio`, `Visualizar Codigo Unico` | `ms-removal-sites` |
| 49 | **`Visualizador BYS`** | 1 | `Visualizar Codigo Unico Bs` | `ms-sites-inventory` |
| 50 | **`Visualizador Baja sitio`** | 1 | `Visualizar Baja sitio` | `ms-removal-sites` |
| 51 | **`Visualizador C.U`** | 2 | `Api Access`, `Visualizar Codigo Unico` | `ms-sites-inventory` |
| 52 | **`Visualizador Celdas`** | 2 | `Visualizar Codigo Unico`, `Visualizar celdas` | `ms-cell-inventory` |
| 53 | **`Visualizador Repositorio Reportes CU`** | 1 | `Visualizar Repositorio Reportes` | `ms-cell-inventory` |

---

### 5.2 Catálogo Alfabético de los 103 Permisos o Accesos Únicos (Acciones y Vistas)

| # | Permiso o Acceso Oficial (Acción / Vista) | Módulo Funcional / Entidad | Roles o Perfiles que lo poseen (Asignados al Usuario) |
| :-: | :--- | :--- | :--- |
| 1 | `Api Access` | Búsqueda y Saneamiento (BYS) | 2 roles (`Acceso API`, `Visualizador C.U`) |
| 2 | `Asignar Req. Alta` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Designador`) |
| 3 | `Asociar Codigo Unico a Req. Alta` | Búsqueda y Saneamiento (BYS) | 1 roles (`Asociar Cod. Unico a req. alta`) |
| 4 | `Borrar Documento` | Expediente Documental | 2 roles (`Administrador`, `Administrador de documentos`) |
| 5 | `Crea comentario Codigo Unico` | Core Sites (Códigos Únicos) | 6 roles (`Administrador`, `Crear comentario cu`, `Desmontador`, `Despliegue`, `Operaciones`, `Reubicador`) |
| 6 | `Crear Codigo Unico` | Core Sites (Códigos Únicos) | 2 roles (`Administrador`, `Creador C.U`) |
| 7 | `Crear Documento` | Expediente Documental | 2 roles (`Administrador`, `Administrador de documentos`) |
| 8 | `Crear Modelo Antenas` | Cell Inventory | 1 roles (`Administrador`) |
| 9 | `Crear Req. Alta` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Planificador`) |
| 10 | `Crear Rol` | Seguridad y Auditoría | 1 roles (`Gestor de Roles`) |
| 11 | `Crear celdas` | Cell Inventory | 1 roles (`Creador Celdas`) |
| 12 | `Crear contrato marco` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor Contratos Marco`) |
| 13 | `Crear controladores` | Cell Inventory | 1 roles (`Administrador`) |
| 14 | `Crear frecuencias` | Cell Inventory | 1 roles (`Administrador`) |
| 15 | `Crear req. baja sitio` | Bajas y Desmontaje | 5 roles (`Administracion`, `Contratos`, `Operaciones`, `Propietario Servicio`, `Transporte`) |
| 16 | `Crear sol baja sitio` | Bajas y Desmontaje | 1 roles (`Solicitante TDP`) |
| 17 | `Crear valor renta` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor Contratos Marco`) |
| 18 | `Edit Codigo anterior` | Core Sites (Códigos Únicos) | 3 roles (`Despliegue Reubicador`, `Optimización`, `Reubicador`) |
| 19 | `Edit Codigos Unicos Similares` | Core Sites (Códigos Únicos) | 1 roles (`Analista Procesos`) |
| 20 | `Edit Leyenda torre` | Core Sites (Códigos Únicos) | 9 roles (`Administrador`, `Contratista`, `Despliegue`, `Despliegue Desmontador`, `Despliegue Implementador`, `Despliegue Reubicador`, `Operaciones`, `Optimización`, `Torrero`) |
| 21 | `Edit Leyenda ubicacion` | Búsqueda y Saneamiento (BYS) | 8 roles (`Contratista`, `Despliegue`, `Despliegue Desmontador`, `Despliegue Implementador`, `Despliegue Reubicador`, `Operaciones`, `Optimización`, `Torrero`) |
| 22 | `Edit Nombre estacion` | Búsqueda y Saneamiento (BYS) | 3 roles (`Analista Procesos`, `Nombre estacion`, `Operaciones`) |
| 23 | `Edit Tipo estacion` | Búsqueda y Saneamiento (BYS) | 2 roles (`Analista Procesos`, `Tipo estacion`) |
| 24 | `Edit comentario Codigo Unico` | Core Sites (Códigos Únicos) | 6 roles (`Administrador`, `Desmontador`, `Despliegue`, `Editar comentario cu`, `Operaciones`, `Reubicador`) |
| 25 | `Edit disolucion contractual` | Búsqueda y Saneamiento (BYS) | 1 roles (`Contratos`) |
| 26 | `Edit estado req. alta` | Búsqueda y Saneamiento (BYS) | 5 roles (`Despliegue`, `Despliegue Implementador`, `Despliegue Reubicador`, `Implementador`, `Operaciones`) |
| 27 | `Edit estado sitio` | Core Sites (Códigos Únicos) | 2 roles (`Administrador`, `Operaciones`) |
| 28 | `Edit fecha baja sitio` | Bajas y Desmontaje | 2 roles (`Desmontador`, `Despliegue Desmontador`) |
| 29 | `Edit fecha fin contrato` | Core Sites (Códigos Únicos) | 1 roles (`Contratos`) |
| 30 | `Edit fecha puesta en servicio` | Core Sites (Códigos Únicos) | 3 roles (`Despliegue`, `Despliegue Implementador`, `Despliegue Reubicador`) |
| 31 | `Edit fecha trafico` | Core Sites (Códigos Únicos) | 2 roles (`Desempeño`, `Regulatorio`) |
| 32 | `Edit fecha trunco` | Core Sites (Códigos Únicos) | 3 roles (`Despliegue`, `Despliegue Implementador`, `Despliegue Reubicador`) |
| 33 | `Edit infra` | Core Sites (Códigos Únicos) | 2 roles (`Contratos`, `Despliegue Desmontador`) |
| 34 | `Edit operatividad sitio` | Core Sites (Códigos Únicos) | 3 roles (`Administrador`, `Despliegue Implementador`, `Operaciones`) |
| 35 | `Edit piso` | Core Sites (Códigos Únicos) | 2 roles (`Contratos`, `Despliegue Desmontador`) |
| 36 | `Edit servi` | Core Sites (Códigos Únicos) | 3 roles (`Contratos`, `Despliegue Desmontador`, `Propietario Servicio`) |
| 37 | `Edit tipo de instalacion` | Búsqueda y Saneamiento (BYS) | 3 roles (`Contratista`, `Contratos`, `Torrero`) |
| 38 | `Editar AC` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 39 | `Editar Acta Aceptacion` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 40 | `Editar Anteproyecto` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 41 | `Editar Carta Inicio` | Búsqueda y Saneamiento (BYS) | 4 roles (`Administrador`, `Contratista`, `Implementador`, `Torrero`) |
| 42 | `Editar Codigo Real State` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Implementador`, `Torrero`) |
| 43 | `Editar Codigo Unico` | Core Sites (Códigos Únicos) | 14 roles (`Administrador`, `Analista Procesos`, `Contratos`, `Desempeño`, `Desmontador`, `Despliegue`, `Despliegue Desmontador`, `Despliegue Implementador`, `Despliegue Reubicador`, `Editor C.U`, `Operaciones`, `Optimización`, `Regulatorio`, `Reubicador`) |
| 44 | `Editar Contrato Inicial` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 45 | `Editar Contratos` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 46 | `Editar DC` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 47 | `Editar Documento` | Expediente Documental | 2 roles (`Administrador`, `Administrador de documentos`) |
| 48 | `Editar LPE` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 49 | `Editar Licencia` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 50 | `Editar Modelo Antena` | Cell Inventory | 1 roles (`Administrador`) |
| 51 | `Editar Modelo Antenas` | Cell Inventory | 1 roles (`Administrador`) |
| 52 | `Editar RF` | Core Sites (Códigos Únicos) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 53 | `Editar Renta` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 54 | `Editar celdas` | Cell Inventory | 1 roles (`Editor Celdas`) |
| 55 | `Editar contrato marco` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor Contratos Marco`) |
| 56 | `Editar controladores` | Cell Inventory | 1 roles (`Administrador`) |
| 57 | `Editar frecuencias` | Cell Inventory | 1 roles (`Administrador`) |
| 58 | `Editar valor renta` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Gestor Contratos Marco`) |
| 59 | `Eliminar Codigo Unico` | Core Sites (Códigos Únicos) | 2 roles (`Administrador`, `Editor C.U`) |
| 60 | `Eliminar celdas` | Cell Inventory | 2 roles (`Administrador`, `Creador Celdas`) |
| 61 | `Enlazar Ran sharing` | Core Sites (Códigos Únicos) | 2 roles (`Despliegue`, `Operaciones`) |
| 62 | `Inactivar contrato marco` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor Contratos Marco`) |
| 63 | `Listar contrato marco` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor Contratos Marco`) |
| 64 | `Listar empresas` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor Contratos Marco`) |
| 65 | `Listar flujos bs` | Búsqueda y Saneamiento (BYS) | 1 roles (`Designador`) |
| 66 | `Listar valores renta` | Búsqueda y Saneamiento (BYS) | 5 roles (`Administrador`, `Contratista`, `Gestor Contratos Marco`, `Legal`, `Torrero`) |
| 67 | `Observar sol baja sitio` | Bajas y Desmontaje | 2 roles (`Gestor Reubicador`, `Planning`) |
| 68 | `Registrar AC` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 69 | `Registrar Acta Aceptacion` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 70 | `Registrar Anteproyecto` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 71 | `Registrar Carta Inicio` | Búsqueda y Saneamiento (BYS) | 4 roles (`Administrador`, `Contratista`, `Implementador`, `Torrero`) |
| 72 | `Registrar Codigo Real State` | Búsqueda y Saneamiento (BYS) | 4 roles (`Administrador`, `Contratista`, `Implementador`, `Torrero`) |
| 73 | `Registrar Contrato Inicial` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 74 | `Registrar Contratos` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 75 | `Registrar DC` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 76 | `Registrar LPE` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 77 | `Registrar Licencia` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 78 | `Registrar RF` | Core Sites (Códigos Únicos) | 4 roles (`Administrador`, `Contratista`, `Rf`, `Torrero`) |
| 79 | `Registrar Renta` | Búsqueda y Saneamiento (BYS) | 3 roles (`Administrador`, `Contratista`, `Torrero`) |
| 80 | `Regularizar documentos BYS` | Expediente Documental | 2 roles (`Administrador`, `Regularizador de documentos BYS`) |
| 81 | `Truncar req. alta` | Búsqueda y Saneamiento (BYS) | 1 roles (`Designador`) |
| 82 | `Validar AC` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor de Energía`) |
| 83 | `Validar Acta Aceptacion` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Implementador`) |
| 84 | `Validar Anteproyecto` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Designador`) |
| 85 | `Validar Carta Inicio` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Implementador`) |
| 86 | `Validar Contrato Inicial` | Búsqueda y Saneamiento (BYS) | 1 roles (`Administrador`) |
| 87 | `Validar Contratos` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Legal`) |
| 88 | `Validar DC` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor de Energía`) |
| 89 | `Validar LPE` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Gestor de Proyecto`) |
| 90 | `Validar Licencia` | Búsqueda y Saneamiento (BYS) | 1 roles (`Administrador`) |
| 91 | `Validar RF` | Core Sites (Códigos Únicos) | 2 roles (`Administrador`, `Rf`) |
| 92 | `Validar Renta` | Búsqueda y Saneamiento (BYS) | 2 roles (`Administrador`, `Legal`) |
| 93 | `Ver Documentos` | Expediente Documental | 2 roles (`Administrador`, `Administrador de documentos`) |
| 94 | `Ver Todos los Documentos` | Expediente Documental | 1 roles (`Administrador`) |
| 95 | `Visualizar Baja sitio` | Bajas y Desmontaje | 5 roles (`Gestor Reubicador`, `Gestor de Desmontaje`, `Planning`, `Solicitante TDP`, `Visualizador Baja sitio`) |
| 96 | `Visualizar Codigo Unico` | Core Sites (Códigos Únicos) | 28 roles (`Acceso API`, `Administrador`, `Analista Procesos`, `Calidad y Desempeño`, `Consultor`, `Contratos`, `Creador C.U`, `Creador Celdas`, `Desempeño`, `Desmontador`, `Despliegue`, `Despliegue Desmontador`, `Despliegue Reubicador`, `Editor C.U`, `Editor Celdas`, `Facilities`, `Gestor Implementacion`, `Gestor Reubicador`, `Gestor de Desmontaje`, `Operaciones`, `Optimización`, `Planning`, `Regulatorio`, `Reubicador`, `Solicitante TDP`, `Transporte`, `Visualizador C.U`, `Visualizador Celdas`) |
| 97 | `Visualizar Codigo Unico Bs` | Core Sites (Códigos Únicos) | 10 roles (`Administrador`, `Analista Procesos`, `Contratista`, `Designador`, `Implementador`, `Legal`, `Planificador`, `Rf`, `Torrero`, `Visualizador BYS`) |
| 98 | `Visualizar Log Auditoria Cell` | Seguridad y Auditoría | 1 roles (`Administrador`) |
| 99 | `Visualizar Modelo Antenas` | Cell Inventory | 1 roles (`Administrador`) |
| 100 | `Visualizar Repositorio Cell` | Cell Inventory | 1 roles (`Administrador`) |
| 101 | `Visualizar Repositorio Reportes` | Cell Inventory | 2 roles (`Administrador`, `Visualizador Repositorio Reportes CU`) |
| 102 | `Visualizar Tabla Auditoria` | Seguridad y Auditoría | 1 roles (`Auditor`) |
| 103 | `Visualizar celdas` | Cell Inventory | 5 roles (`Consultor`, `Creador Celdas`, `Editor Celdas`, `Gestor Implementacion`, `Visualizador Celdas`) |

---

### 5.3 Mapeo Arquitectónico de Roles Atómicos / Mono-Permiso (15 Roles)

En el sistema legacy, existen 15 casos donde el **Rol o Perfil asociado al usuario** contiene un único **Permiso o Acceso** atómico (por ejemplo, el perfil `Nombre estacion` otorga únicamente la acción `Edit Nombre estacion`, o el perfil `Facilities` otorga únicamente la vista `Visualizar Codigo Unico`). Para la arquitectura Target en **Spring Boot 3 / AWS IAM (Cognito / Keycloak)**, estos permisos y accesos se modelan directamente como **OAuth2 Scopes / Authorities granulares** dentro del token JWT:

| # | Rol Legacy Mono-Permiso | Permiso Único Asignado | Scope OAuth2 Recomendado (AWS Target) | Recomendación Arquitectónica To-Be |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **`Administracion`** | `Crear req. baja sitio` | `sites:crear:req:baja:sitio` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 2 | **`Asociar Cod. Unico a req. alta`** | `Asociar Codigo Unico a Req. Alta` | `sites:asociar:codigo:unico:a:req:alta` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 3 | **`Auditor`** | `Visualizar Tabla Auditoria` | `sites:visualizar:tabla:auditoria` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 4 | **`Calidad y Desempeño`** | `Visualizar Codigo Unico` | `sites:visualizar:codigo:unico` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 5 | **`Crear comentario cu`** | `Crea comentario Codigo Unico` | `sites:crea:comentario:codigo:unico` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 6 | **`Editar comentario cu`** | `Edit comentario Codigo Unico` | `sites:edit:comentario:codigo:unico` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 7 | **`Facilities`** | `Visualizar Codigo Unico` | `sites:visualizar:codigo:unico` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 8 | **`Gestor de Proyecto`** | `Validar LPE` | `sites:validar:lpe` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 9 | **`Gestor de Roles`** | `Crear Rol` | `sites:crear:rol` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 10 | **`Nombre estacion`** | `Edit Nombre estacion` | `sites:edit:nombre:estacion` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 11 | **`Regularizador de documentos BYS`** | `Regularizar documentos BYS` | `sites:regularizar:documentos:bys` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 12 | **`Tipo estacion`** | `Edit Tipo estacion` | `sites:edit:tipo:estacion` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 13 | **`Visualizador BYS`** | `Visualizar Codigo Unico Bs` | `sites:visualizar:codigo:unico:bs` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 14 | **`Visualizador Baja sitio`** | `Visualizar Baja sitio` | `sites:visualizar:baja:sitio` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |
| 15 | **`Visualizador Repositorio Reportes CU`** | `Visualizar Repositorio Reportes` | `sites:visualizar:repositorio:reportes` | Migrar a Scope granular; agrupar en roles de negocio compuestos. |

---

### 5.4 Registro de Decisiones de Negocio y Homologación Técnica

1. **Segregación Funcional `Contratista` vs. `Torrero`:**
   * Comparten 27 permisos de hitos técnicos de B&S.
   * `Contratista` tiene `Editar valor renta` y carece de `Editar Codigo Real State`.
   * `Torrero` tiene `Editar Codigo Real State` y carece de `Editar valor renta`.
   * *Decisión:* Mantenerlos como roles independientes en el modelo de autorización para salvaguardar la segregación de responsabilidades contractuales e inmobiliarias.

2. **Duplicidad Singular/Plural en `Editar Modelo Antena`:**
   * El rol `Administrador` posee simultáneamente `Editar Modelo Antena` (singular) y `Editar Modelo Antenas` (plural).
   * Además posee `Crear Modelo Antenas` y `Visualizar Modelo Antenas` (plural).
   * *Decisión:* En la base de datos se preservan ambos nombres para compatibilidad legacy. En la API REST de `ms-cell-inventory` se unifica bajo el endpoint `PUT /api/v1/modelos-antena/{id}` con el authority canónico `cell:antennas:update`.

3. **Homogeneidad de Nomenclatura en Comentarios:**
   * Creación: `Crea comentario Codigo Unico` (verbo en indicativo).
   * Edición: `Edit comentario Codigo Unico` (verbo en inglés abreviado).
   * Rol unitario: `Crear comentario cu` / `Editar comentario cu` (uso de acrónimo `cu`).
   * *Decisión:* En el backend legacy se mantienen los nombres literales. En OpenAPI Target se homogeniza a `POST/PUT /api/v1/sitios/{codigoUnico}/comentarios`.

4. **Roles con Asignaciones 100% Idénticas (Redundancia Funcional Legacy):**
   * `Acceso API` (2) y `Visualizar C.U` (2): Ambos poseen `Api Access` y `Visualizar Codigo Unico`. Uno tipifica clientes máquina (M2M) y el otro usuarios de consulta básica.
   * `Consultor` (2), `Visualizador Celdas` (2) y `Gestor Implementacion` (2): Los tres poseen `Visualizar Codigo Unico` y `Visualizar celdas`.
   * `Desempeño` (3) y `Regulatorio` (3): Ambos poseen `Edit fecha trafico`, `Editar Codigo Unico` y `Visualizar Codigo Unico`.
   * *Decisión:* En la migración a IAM corporativo, se pueden consolidar como perfiles base heredados con atribuciones territoriales o de área diferenciadas en claims JWT.
