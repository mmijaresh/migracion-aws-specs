---
title: "Flujo de Proceso - Extractor Reporte Licencias Finalización"
flow_id: "FL-FIJ-RT-REPORTE_LICENCIAS_FINALIZACION"
domain: fija
subdomain: despliegue_fija
category: reportes
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-067"
  business_rules:
    - "RN-GLO-001"
    - "RN-GLO-002"
    - "RN-FIJ-001"
legacy_trace:
  route: "/generar_excelLicFinalizacion"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Licencias Finalización (`/generar_excelLicFinalizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_LICENCIAS_FINALIZACION`  
> **Dominio de Negocio:** Red Fija (`fija`) | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generar_excelLicFinalizacion`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getLicFinalizacion`)  
> **Ruta Canónica:** `/generar_excelLicFinalizacion` | **Permiso DB Vinculado:** Extractor (Permiso de Seguridad 28)  
> **Épica Madre:** `HL-133` | **Historia Hija Asignada:** `HU-FIJ-067`  
> **Reglas de Negocio:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Formalizar la descarga del **Reporte de Licencias en Finalización**. El archivo resume, por cada obra de Red Fija y estación técnica, cuántas entidades de licencia están liquidadas, preliquidadas y en total, junto con los datos de clasificación de la obra y el usuario y fecha de liquidación.

### 1.2 Alcance del Proceso
1. Consulta de obras con licencias en estado preliquidado o liquidado en las estaciones técnicas COAXIAL [2] y FO [5], excluyendo obras en estados Pre Diseño [1], Diseño [2] y Pre Registro [8].
2. Cálculo de cantidades de entidades liquidadas, preliquidadas y total por obra y estación.
3. Generación y descarga directa del archivo `lic_finalizacion.csv` con 14 columnas y registro del evento de auditoría `EXTRACTOR/LIC. FINALIZACIÓN`.
4. El servicio no recibe filtros del usuario: el reporte es siempre integral.

### 1.3 Matriz RACI Institucional

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Descarga del Reporte** | **A / R** | R | C | C | **S** |
| **2. Verificación de Sesión y Permisos** | I | I | I | I | **A / R** |
| **3. Consulta de Licencias por Obra y Estación** | I | I | I | I | **A / R** |
| **4. Armado y Descarga del Archivo** | **A** | I | I | I | **R / S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. **Autenticación Válida:** sesión activa en la plataforma (`RN-GLO-001`).
2. **Perfil Autorizado:** permiso del módulo Extractor (Permiso de Seguridad 28) (`RN-GLO-002`).
3. **Existencia de Licencias:** obras con Itemplan válido y licencias preliquidadas o liquidadas (`RN-FIJ-001`).

### 2.2 Perfiles Autorizados
- **GESTOR DE OBRA** [92]: supervisión técnica de expedientes.
- **JEFE DE OBRA EECC** [91]: contratista que tramita las licencias.
- **VALIDADOR PQT** [51]: revisión del sustento.
- **GESTOR VR** [78]: gestión de vales y reembolsos.

### 2.3 Catálogo de Estaciones Técnicas Involucradas

| ID Estación | Estación Técnica | Alcance |
|:---:|:---|:---|
| 02 | `COAXIAL` | Red coaxial de acceso. |
| 05 | `FO` | Fibra óptica de acceso y transporte. |

### 2.4 Estados de Plan de Obra Excluidos

| ID Estado | Estado Operativo | Tratamiento |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Excluido del reporte. |
| 02 | `Diseño` | Excluido del reporte. |
| 08 | `Pre Registro` | Excluido del reporte. |

---

## 3. Operativa Secuencial

### 3.1 Descarga del Reporte de Licencias en Finalización
1. **Solicitud:** el operador acciona la opción «Lic. Fin.» de la consola de extractor.
2. **Consulta:** el servicio reúne las obras COAXIAL y FO con licencias preliquidadas o liquidadas, con su proyecto, subproyecto, zonal, empresa colaboradora, fase y usuario de liquidación.
3. **Totales:** por obra y estación suma las entidades liquidadas, preliquidadas y el total.
4. **Armado del archivo:** si hay registros, escribe la cabecera de 14 columnas y una fila por obra y estación; con cero registros el archivo se entrega sin contenido.
5. **Descarga:** `lic_finalizacion.csv` se envía al navegador como adjunto.
6. **Auditoría:** se registra el evento `EXTRACTOR/LIC. FINALIZACIÓN` en la bitácora institucional.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo de Proceso de Negocio

```mermaid
flowchart TD
    A["🟢 Inicio: Solicitud de Reporte de Licencias en Finalización"] --> B["Verificar Sesión y Permiso del Extractor"]
    B --> C{"¿Operador autorizado?"}
    C -- "No" --> D["Rechazar Acceso y Redirigir a Inicio de Sesión"]
    C -- "Sí" --> E["Consultar Licencias Preliquidadas y Liquidadas de Obras COAXIAL y FO"]
    E --> F{"¿Existen registros?"}
    F -- "No" --> G["Entregar Archivo sin Contenido"]
    F -- "Sí" --> H["Escribir Cabecera de 14 Columnas y Filas por Obra y Estación"]
    H --> I["Descargar lic_finalizacion.csv al Navegador"]
    I --> J["Registrar Evento de Auditoría EXTRACTOR/LIC. FINALIZACIÓN"]
    J --> K["🔴 Descarga Concluida"]
```

### 4.2 Diagrama de Secuencia de Interacción

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Usuario
    participant Front as Consola Extractor BI
    participant Orquestador as Servicio Orquestador Backend
    participant Repositorio as Repositorio Central de Datos

    Gestor->>Front: Solicita el reporte de licencias en finalización
    Front->>Orquestador: Solicita generación del reporte (/generar_excelLicFinalizacion)
    Orquestador->>Repositorio: Solicita licencias preliquidadas y liquidadas por obra y estación
    Repositorio-->>Orquestador: Retorna obras con totales de licencias
    Orquestador-->>Front: Entrega archivo lic_finalizacion.csv
    Front-->>Gestor: Descarga directa del archivo
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación

| Componente / Parámetro | Tipo de Control | Descripción Funcional |
|---|---|---|
| Invocador de Reporte «Lic. Fin.» | Enlace de descarga | Dispara la descarga del reporte de licencias en finalización. |
| Estado de Licencia | Valor fijo del servicio | Considera licencias Preliquidadas [2] y Liquidadas [3]; no es editable. |

### 5.2 Estructura Canónica de las 14 Columnas del Archivo Generado

| N° | Columna | Descripción de Negocio |
|:---:|:---|:---|
| 1 | `ITEMPLAN` | Código de la obra. |
| 2 | `ESTACION` | Estación técnica (COAXIAL o FO). |
| 3 | `CANT. LIQUIDADOS` | Entidades de licencia liquidadas. |
| 4 | `CANT. PRELIQUIDADOS` | Entidades de licencia preliquidadas. |
| 5 | `CANT. TOTAL` | Total de entidades de licencia. |
| 6 | `FASE` | Fase de la obra. |
| 7 | `PROYECTO` | Proyecto de la obra. |
| 8 | `SUBPROYECTO` | Subproyecto de la obra. |
| 9 | `ZONAL` | Zonal de la obra. |
| 10 | `EMPRESA COLABORADORA` | Contratista responsable. |
| 11 | `FECHA PREVISTA` | Mes previsto de ejecución en abreviatura (ENE a DIC). |
| 12 | `ESTADO OBRA` | Estado actual del plan de obra. |
| 13 | `FECHA LIQUIDA` | Fecha de liquidación de la licencia. |
| 14 | `USUARIO LIQUIDA` | Usuario que liquidó. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED_ERR` | Seguridad Informática / Mesa de Ayuda | Cancela la descarga y redirige al inicio de sesión. | "Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente." |
| Operador sin permiso del módulo extractor | `MSG-FIJ-002` | `FORBIDDEN_ACCESS_ERR` | Gestión de Accesos e Identidades | Deniega la ejecución del servicio. | "No cuenta con los privilegios requeridos para descargar el reporte de licencias." |
| Falla al crear el archivo | `MSG-FIJ-003` | `SYS_EXTRACTOR_FAIL` | Infraestructura / Arquitectura de Datos | Captura la anomalía y responde de forma controlada. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **`RN-GLO-001`:** Autenticación obligatoria y control de sesión activa.
- **`RN-GLO-002`:** Control de acceso basado en roles con verificación del permiso del extractor.
- **`RN-FIJ-001`:** Validación de nomenclatura estándar de Itemplan de 13 dígitos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Descarga del Reporte de Licencias en Finalización
* **Propósito Operativo:** entregar al operador el archivo `lic_finalizacion.csv` con los totales de licencias liquidadas y preliquidadas por obra y estación.
* **Criterios de Entrada:** solicitud de descarga de un usuario con sesión activa y permiso del extractor.
* **Lógica de Decisión y Reglas de Negocio:** validar sesión y permiso (`RN-GLO-001`, `RN-GLO-002`); consultar obras COAXIAL [2] y FO [5] con licencias Preliquidadas [2] o Liquidadas [3], excluyendo Pre Diseño [1], Diseño [2] y Pre Registro [8] (`RN-FIJ-001`); escribir cabecera de 14 columnas y una fila por obra y estación.
* **Resultado y Efecto de Negocio:** descarga directa del archivo y registro de auditoría `EXTRACTOR/LIC. FINALIZACIÓN`.
* 📌 *Traza Legacy de Verificación:* `generar_excelLicFinalizacion()` en `controllers/cf_extractor/C_extractor.php`, que invoca `getLicFinalizacion()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Seguimiento de licencias por obra:** control del avance de liquidación de licencias por estación.
2. **Gestión de cierre de obra:** identificación de obras con licencias pendientes de liquidar.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga exitosa del reporte (Happy Path)
- **Dado que** un Gestor de Obra con sesión activa y permiso del extractor accede a la consola,
- **cuando** solicita el reporte «Lic. Fin.»,
- **entonces** el sistema entrega `lic_finalizacion.csv` con las 14 columnas oficiales,
- **y** registra el evento `EXTRACTOR/LIC. FINALIZACIÓN` en la bitácora.

#### Escenario 2: Sesión inválida (Excepción)
- **Dado que** un usuario sin sesión válida invoca `/generar_excelLicFinalizacion`,
- **cuando** el servicio recibe la solicitud,
- **entonces** cancela la operación y emite `MSG-FIJ-001`: *"Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente."*

#### Escenario 3: Falla al crear el archivo (Excepción)
- **Dado que** ocurre una anomalía durante la generación,
- **cuando** el servicio captura el error,
- **entonces** responde con `MSG-FIJ-003`: *"Error interno, al crear archivo"*.
