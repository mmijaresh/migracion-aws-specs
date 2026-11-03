---
title: "Flujo de Proceso - Extractor Reporte Licencia EIA"
flow_id: "FL-FIJ-RT-REPORTE_LICENCIA_EIA"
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
  route: "/generar_excel_lic_eia"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Licencia EIA (`/generar_excel_lic_eia`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_LICENCIA_EIA`  
> **Dominio de Negocio:** Red Fija (`fija`) | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generarLicenciaEIA`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (Método: `getReporteDetalladoLic`)  
> **Ruta Canónica:** `/generar_excel_lic_eia` | **Permiso DB Vinculado:** Extractor (Permiso de Seguridad 28)  
> **Épica Madre:** `HL-133` | **Historia Hija Asignada:** `HU-FIJ-067`  
> **Reglas de Negocio:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Formalizar la descarga del **Reporte de Licencias de Tipo EIA** (Estudio de Impacto Ambiental) de las obras de Red Fija. El archivo consolida, por cada expediente EIA, la obra, la entidad ante la que se tramita, las fechas de vigencia, el estado de la licencia, el comprobante de pago asociado y los datos de liquidación final.

### 1.2 Alcance del Proceso
1. Consulta de los expedientes de licencia de tipo EIA de obras de Red Fija en las estaciones técnicas COAXIAL [2] y FO [5], excluyendo obras en estados Pre Diseño [1], Diseño [2] y Pre Registro [8].
2. Cruce con empresa colaboradora, estado del plan, fase, distrito, usuarios de registro y liquidación, y comprobante de pago (reembolso).
3. Generación y descarga directa del archivo `Licencia_EIA.csv` con 24 columnas oficiales y registro del evento de auditoría `EXTRACTOR/LICENCIA EIA.`.

### 1.3 Matriz RACI Institucional

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Descarga del Reporte EIA** | **A / R** | R | C | C | **S** |
| **2. Verificación de Sesión y Permisos** | I | I | I | I | **A / R** |
| **3. Consulta de Expedientes EIA** | I | I | I | I | **A / R** |
| **4. Armado y Descarga del Archivo** | **A** | I | I | I | **R / S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. **Autenticación Válida:** sesión activa en la plataforma (`RN-GLO-001`).
2. **Perfil Autorizado:** permiso del módulo Extractor (Permiso de Seguridad 28) (`RN-GLO-002`).
3. **Existencia de Expedientes EIA:** licencias de tipo EIA registradas para obras con Itemplan válido (`RN-FIJ-001`).

### 2.2 Perfiles Autorizados
- **GESTOR DE OBRA** [92]: supervisión técnica de expedientes.
- **JEFE DE OBRA EECC** [91]: contratista que tramita las licencias.
- **VALIDADOR PQT** [51]: revisión del sustento y comprobantes.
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

### 3.1 Descarga del Reporte de Licencias EIA
1. **Solicitud:** el operador acciona la descarga del reporte de licencias EIA en la consola de extractor.
2. **Consulta:** el servicio consulta los expedientes de licencia de tipo EIA (clasificación 3) de obras en COAXIAL y FO, uniendo datos de obra, entidad, distrito, usuarios y comprobante de pago.
3. **Armado del archivo:** si hay registros, escribe la cabecera con 24 columnas y una fila por expediente, normalizando caracteres.
4. **Descarga:** el archivo `Licencia_EIA.csv` se envía al navegador como adjunto.
5. **Auditoría:** se registra el evento `EXTRACTOR/LICENCIA EIA.` en la bitácora institucional.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo de Proceso de Negocio

```mermaid
flowchart TD
    A["🟢 Inicio: Solicitud de Reporte de Licencias EIA"] --> B["Verificar Sesión y Permiso del Extractor"]
    B --> C{"¿Operador autorizado?"}
    C -- "No" --> D["Rechazar Acceso y Redirigir a Inicio de Sesión"]
    C -- "Sí" --> E["Consultar Expedientes de Licencia EIA de Obras COAXIAL y FO"]
    E --> F{"¿Existen expedientes EIA?"}
    F -- "No" --> G["Entregar Archivo sin Contenido"]
    F -- "Sí" --> H["Escribir Cabecera de 24 Columnas y Filas de Expedientes"]
    H --> I["Descargar Licencia_EIA.csv al Navegador"]
    I --> J["Registrar Evento de Auditoría EXTRACTOR/LICENCIA EIA"]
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

    Gestor->>Front: Solicita el reporte de licencias EIA
    Front->>Orquestador: Solicita generación del reporte (/generar_excel_lic_eia)
    Orquestador->>Repositorio: Solicita expedientes de licencia EIA y comprobantes de pago asociados
    Repositorio-->>Orquestador: Retorna expedientes y datos de liquidación
    Orquestador-->>Front: Entrega archivo Licencia_EIA.csv
    Front-->>Gestor: Descarga directa del archivo
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación

| Componente / Parámetro | Tipo de Control | Descripción Funcional |
|---|---|---|
| Invocador de Reporte | Opción de Menú / Botón | Dispara la descarga del reporte de licencias EIA. |
| Tipo de Licencia | Valor fijo del servicio | Clasificación 3 = EIA; no es editable por el usuario. |

### 5.2 Estructura Canónica de las 24 Columnas del Archivo Generado

| N° | Columna | Descripción de Negocio |
|:---:|:---|:---|
| 1 | `ITEMPLAN` | Código de la obra. |
| 2 | `ESTADO PLAN` | Estado operativo de la obra. |
| 3 | `EE.CC.` | Empresa colaboradora. |
| 4 | `ESTACION` | Estación técnica (COAXIAL o FO). |
| 5 | `ENTIDAD` | Entidad que otorga la licencia. |
| 6 | `COD. EXPEDIENTE` | Código del expediente. |
| 7 | `TIPO` | Tipo de licencia (EIA). |
| 8 | `DISTRITO` | Distrito del trámite. |
| 9 | `FECHA INICIO` | Inicio de vigencia. |
| 10 | `FECHA FIN` | Fin de vigencia. |
| 11 | `USUARIO REG. LIC.` | Usuario que registró la licencia. |
| 12 | `FECHA REG. LIC.` | Fecha de registro de la licencia. |
| 13 | `ESTADO LIC.` | PENDIENTE, GESTIONADA, CONCLUIDA o LIQUIDADA. |
| 14 | `COMPROBANTE` | Descripción del comprobante de pago. |
| 15 | `FECHA EMISION` | Fecha de emisión del comprobante. |
| 16 | `MONTO` | Monto del comprobante. |
| 17 | `FECHA REG. COMPRO.` | Fecha de registro del comprobante. |
| 18 | `ESTADO COMPRO.` | GESTIONADA, CONCLUIDA o PENDIENTE. |
| 19 | `CHECK. VALIDACION` | Marca X si se validó la evidencia. |
| 20 | `CHECK. ADMIN` | Marca X si la pre-liquidación administrativa fue aprobada. |
| 21 | `COD. EXPE. FINALIZACION` | Expediente de finalización. |
| 22 | `FECHA FINAL.` | Fecha final del trámite. |
| 23 | `USUARIO LIQ. FINA` | Usuario que liquidó. |
| 24 | `FEC. LIQUI.` | Fecha de liquidación. |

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

#### Capacidad 1: Descarga del Reporte de Licencias EIA
* **Propósito Operativo:** entregar al operador el archivo `Licencia_EIA.csv` con los expedientes EIA de obras COAXIAL y FO.
* **Criterios de Entrada:** solicitud de descarga de un usuario con sesión activa y permiso del extractor.
* **Lógica de Decisión y Reglas de Negocio:** validar sesión y permiso (`RN-GLO-001`, `RN-GLO-002`); consultar expedientes de clasificación EIA excluyendo obras en Pre Diseño [1], Diseño [2] y Pre Registro [8] (`RN-FIJ-001`); escribir cabecera de 24 columnas y una fila por expediente.
* **Resultado y Efecto de Negocio:** descarga directa del archivo y registro de auditoría `EXTRACTOR/LICENCIA EIA.`.
* 📌 *Traza Legacy de Verificación:* `generarLicenciaEIA()` en `controllers/cf_extractor/C_extractor.php`, que invoca `getReporteDetalladoLic()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Seguimiento de licencias ambientales:** control de vigencia y estado de los expedientes EIA por entidad.
2. **Conciliación de reembolsos:** contraste de comprobantes de pago con la liquidación de licencias.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga exitosa del reporte EIA (Happy Path)
- **Dado que** un Gestor de Obra con sesión activa y permiso del extractor accede a la consola,
- **cuando** solicita el reporte de licencias EIA,
- **entonces** el sistema entrega `Licencia_EIA.csv` con las 24 columnas oficiales,
- **y** registra el evento `EXTRACTOR/LICENCIA EIA.` en la bitácora.

#### Escenario 2: Sesión inválida (Excepción)
- **Dado que** un usuario sin sesión válida invoca `/generar_excel_lic_eia`,
- **cuando** el servicio recibe la solicitud,
- **entonces** cancela la operación y emite `MSG-FIJ-001`: *"Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente."*

#### Escenario 3: Falla al crear el archivo (Excepción)
- **Dado que** ocurre una anomalía durante la generación,
- **cuando** el servicio captura el error,
- **entonces** responde con `MSG-FIJ-003`: *"Error interno, al crear archivo"*.
