---
title: "Flujo de Proceso - Generación de Reporte Logístico de Vales de Reserva (Excel XLSX)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-088"
  applicable_business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/generarReporteVR"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarReporteVR"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Generación de Reporte Logístico de Vales de Reserva (Excel XLSX) (`/generarReporteVR`)

> **Identificador del Flujo:** `FL-FIJ-RT-EXTRACTOR_REPORTE_VR_ESTADOS_XLSX`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_extractor/C_extractor.php` (Método: `generarReporteVR`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getReporteVRLogistica`)  
> **Permiso DB:** `Permiso DB ID: 28: "Extractor de Datos"` (Opción de menú: `Extractor`). Perfiles autorizados: `ADMINISTRADOR [ID: 4]`, `GESTOR DE OBRA [ID: 92]`, `JEFE DE OBRA EECC [ID: 91]`, `VALIDADOR PQT [ID: 51]`, `GESTOR VR [ID: 78]`.  
> **Ruta Endpoint:** `/generarReporteVR`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-088`  
> **Reglas Asociadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna la generación bajo demanda y consolidación estructurada del reporte logístico de Vales de Reserva (VR) con estados operativos para obras de Red Fija (`/generarReporteVR`). A través de este servicio, el sistema extrae las órdenes de pedido (PO) de materiales asociadas a planes de obra activos, cruzando promotores de inversión, zonales geográficas, empresas colaboradoras contratistas, proyectos y subproyectos de infraestructura, gerencias de red, elementos financieros PEP1 / PEP2 / Grafo de SAP, vales de reserva emitidos y la fecha de emisión del vale registrada en la bitácora histórica. Como resultado, compila un documento Excel (OpenXML `.xlsx`) con 12 columnas normalizadas y lo transmite codificado en Base64 para su descarga inmediata en el navegador del operador.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra [ID: 92] | Jefe de Obra EECC [ID: 91] | Validador PQT [ID: 51] | Gestor VR [ID: 78] | Administrador TI [ID: 4] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Extractor** | **A / R** | R | C | C | I | **S** (Valida Permiso DB ID: 28) |
| **2. Disparo de Generación de Reporte VR** | **A / R** | R | C | **A** | I | **S** (Recupera credenciales de sesión activa) |
| **3. Extracción y Consolidación de Vales y PO** | C | I | C | **A** | I | **S** (Ejecuta consulta relacional sobre PO de materiales) |
| **4. Estructuración y Estilizado en Hoja de Cálculo** | I | I | C | C | **A** | **S** (Construye archivo Excel OpenXML con 12 columnas) |
| **5. Transmisión y Descarga del Documento** | **A / R** | R | I | **A** | I | **S** (Serializa flujo Base64 y entrega descarga) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 28** (`Extractor de Datos`). Perfiles autorizados: `ADMINISTRADOR [ID: 4]`, `GESTOR DE OBRA [ID: 92]`, `JEFE DE OBRA EECC [ID: 91]`, `VALIDADOR PQT [ID: 51]`, `GESTOR VR [ID: 78]`.
2. **Existencia de Órdenes de Pedido con Vale de Reserva:** Deben existir órdenes de trabajo de materiales asociadas a planes de obra que se encuentren en estados operativos aprobados (`estado_po IN (3, 4, 5, 6)`: Aprobada, Validada, Liquidada o Certificada).
3. **Filtros de Dominio y Gobernanza SSOT:** La consulta extrae exclusivamente registros consistentes vinculados a promotores, zonales, contratas y gerencias territoriales (`RN-FIJ-001`, `RN-FIJ-004`).

### 2.2 Catálogo Maestro de Estaciones y Áreas Técnicas
| Código Estación | Nombre de la Estación | Clasificación / Dominio Técnico | Área Operativa Vinculada |
|:---:|---|---|---|
| `01` | Coaxial | Planta Externa HFC | Tendido Coaxial |
| `02` | FO Alim | Planta Externa Fibra Óptica | Alimentación Óptica |
| `03` | FO Dist | Planta Externa Fibra Óptica | Distribución Óptica |
| `05` | FO | Red Troncal y Acceso | Tendido y Empalme |
| `11` | Despacho Materiales | Logística y Suministros | Almacén y Suministros |

### 2.3 Estructura Normalizada de Columnas Exportadas (Excel XLSX - 12 Columnas)
| N° | Columna Técnica | Denominación en Cabecera Excel | Tipo de Dato | Origen / Regla de Negocio |
|:---:|---|---|---|---|
| 1 | `promotor` | `PROMOTOR` | Alfanumérico | `UPPER(pro.nom_promotor)`. Nombre formal del promotor de inversión o entidad gestora. |
| 2 | `zonal` | `ZONAL` | Alfanumérico | `UPPER(z.zonalDesc)`. Denominación geográfica de la zonal territorial. |
| 3 | `contrata` | `CONTRATA` | Alfanumérico | `UPPER(ec.empresaColabDesc)`. Nombre de la empresa colaboradora contratista asignada. |
| 4 | `itemplan` | `ITEMPLAN` | Alfanumérico (13 Caracteres) | Código unívoco del plan de obra de Red Fija (`RN-FIJ-001`). |
| 5 | `codigo_po` | `CODIGO PO` | Alfanumérico | Identificador unívoco de la orden de pedido de materiales. |
| 6 | `vale_reserva` | `VR` | Alfanumérico | Número oficial de Vale de Reserva generado ante SAP. |
| 7 | `gerencia` | `GERENCIA` | Alfanumérico | `UPPER(g.gerenciaDesc)`. Gerencia técnica o corporativa responsable del proyecto. |
| 8 | `proyecto` | `PROYECTO` | Alfanumérico | `UPPER(p.proyectoDesc)`. Nombre del proyecto macro de inversión en planta externa. |
| 9 | `pep1` | `PEP1` | Alfanumérico | Elemento PEP Nivel 1 de la estructura de imputación financiera SAP. |
| 10 | `pep2` | `PEP2` | Alfanumérico | Elemento PEP Nivel 2 para costeo y liquidación contable. |
| 11 | `grafo` | `GRAFO` | Alfanumérico | Código de Grafo de red para programación de actividades SAP. |
| 12 | `fecha_emision_vr` | `FECHA EMISION VR` | Fecha / Hora (`YYYY-MM-DD HH:MM:SS`) | Fecha y hora de emisión del VR registrada al aprobar la orden (`idPoestado = 3`). |

---

## 3. Comportamiento de Interfaz y Reglas de Visualización

### 3.1 Flujo Operativo y Secuencia del Proceso
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Operador de Red Fija
    participant Front as Consola Web Extractor
    participant Ctrl as Servicio Orquestador Backend
    participant Repositorio as Repositorio Central de Vales de Reserva

    Gestor->>Front: Accede a módulo y pulsa opción de Reporte VR
    Front->>Ctrl: Solicita generación de reporte logístico (/generarReporteVR)
    Ctrl->>Ctrl: Valida sesión activa de usuario corporativo
    Ctrl->>Repositorio: Consulta órdenes de materiales y vales de reserva
    Repositorio-->>Ctrl: Retorna colección de órdenes con vales, PEPs y promotores
    Ctrl->>Ctrl: Estructura hoja OpenXML, aplica estilos, bordes y cabeceras
    Ctrl->>Ctrl: Codifica binario XLSX en cadena Base64 Data URI
    Ctrl-->>Front: Retorna objeto JSON con archivo codificado
    Front-->>Gestor: Dispara descarga transparente del documento Excel
```

---

## 4. Diagramas de Navegación y Casos de Uso

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Verificación"]
        A(["Operador en Consola Extractor"]) --> B["Petición de Descarga a /generarReporteVR"]
        B --> C{"¿Sesión Válida de Usuario?"}
        C -- "No" --> D["Retorna Notificación de Sesión Caducada"]
        D --> E(["Fin: Sesión No Autenticada"])
    end

    subgraph S2 ["2. Consulta y Extracción de Datos"]
        C -- "Sí" --> F["Ejecutar Consulta en Repositorio de Vales"]
        F --> G{"¿Existen Registros Operativos?"}
        G -- "No" --> H["Construye Archivo con Cabeceras Vacías"]
        G -- "Sí" --> I["Poblar Filas con Datos de Vales y PEPs"]
    end

    subgraph S3 ["3. Formateo y Serialización"]
        H --> J["Aplicar Estilos de Celda, Fuentes y Bordes Finos"]
        I --> J
        J --> K["Generar Binario XLSX vía Hoja de Cálculo"]
        K --> L["Convertir Binario a Base64 Data URI"]
        L --> M["Retornar Respuesta JSON Exitosa"]
        M --> N(["Fin: Descarga Exitosa de Documento"])
    end
```

---

## 5. Reglas de Negocio Vinculadas (SSOT)

A continuación se formalizan las reglas de negocio vinculadas a este proceso, con base en el catálogo oficial de reglas de negocio:

### 5.1 RN-FIJ-001: Integridad y Unicidad de Obras de Red Fija
- **Código:** `RN-FIJ-001`
- **Descripción:** Toda obra registrada en la plataforma de Red Fija debe poseer un identificador unívoco de 13 caracteres alfanuméricos (`itemplan`), con asociación mandatoria a una central telefónica, subproyecto y zonal geográfica.
- **Impacto en el Extractor:** La consolidación de vales de reserva proyecta el código `itemplan` como campo mandatorio, garantizando la trazabilidad hacia la obra madre y su posterior auditoría.

### 5.2 RN-FIJ-004: Segregación Zonal y Territorial de Consultas
- **Código:** `RN-FIJ-004`
- **Descripción:** Las consultas y exportaciones de datos de infraestructura deben restringirse obligatoriamente a las zonales asignadas al operador en su contexto de sesión, garantizando que los supervisores zonales únicamente tengan visibilidad sobre obras de su jurisdicción técnica.
- **Impacto en el Extractor:** En entornos productivos y de desarrollo objetivo, el reporte respeta la segregación territorial de datos vinculada a las órdenes de trabajo autorizadas para el operador.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión de Usuario** | `MSG-FIJ-001` | `ERR_SESSION_TIMEOUT` | Seguridad Informática y Control de Accesos | Bloquea la invocación, cancela el procesamiento y redirige a la pantalla de acceso. | "Su sesion ha expirado, ingrese nuevamente!!" |
| **Error en Formateo de Hoja de Cálculo** | `MSG-FIJ-002` | `ERR_EXCEL_FORMAT` | Soporte Técnico y Arquitectura de Sistemas | Captura la excepción de memoria o serialización, aborta la operación y notifica la incidencia. | "Error interno al estructurar el archivo Excel de Vales de Reserva." |
| **Falla en Consulta a Repositorio** | `MSG-FIJ-003` | `ERR_DB_QUERY` | Gestión de Operaciones e Infraestructura | Interrumpe el flujo, revierte recursos y emite notificación técnica al operador. | "Error al procesar la solicitud de extracción de datos." |

---

## 7. Mapeo a Arquitectura Cloud Target (AWS / Spring Boot 3)

| Componente Legacy (CodeIgniter) | Componente Cloud Target (AWS / Spring Boot 3) | Descripción de la Modernización |
|---|---|---|
| Controlador `C_extractor.php` | Microservicio REST `ReporteValesReservaController` | Endpoint Spring Boot `@GetMapping("/api/v1/reportes/vales-reserva/export")` con autenticación JWT Bearer. |
| Modelo `M_extractor.php` | Repositorio Spring Data JPA / QueryDSL | Consultas relacionales optimizadas con proyecciones DTO sobre base de datos Aurora PostgreSQL. |
| Librería `PHPExcel` (Generación Síncrona en Memoria) | Servicio Streaming / Apache POI Streaming (SXSSF) | Generación eficiente con bajo consumo de memoria RAM o volcado directo a bucket S3 para reportes masivos. |
| Formato de Salida Data URI Base64 | Stream Binario Directo (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`) | Transmisión por chunks (`ResponseEntity<StreamingResponseBody>`) con cabeceras `Content-Disposition`. |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Generación y Consolidación de Reporte Logístico de Vales de Reserva (`HU-FIJ-088`)
- **Propósito Operativo:** Proveer a los analistas de gestión de infraestructura, liquidación y auditoría logística un mecanismo centralizado para extraer y compilar en formato Excel OpenXML (.xlsx) los vales de reserva asociados a órdenes de pedido de materiales de Red Fija, consolidando imputaciones PEP1, PEP2, grafos y promotores de inversión.
- **Criterios de Entrada:** Invocación del servicio mediante la ruta `/generarReporteVR` por parte de un operador autenticado con credenciales vigentes en sesión y privilegios de acceso concedidos para el módulo extractor (`Permiso DB ID: 28`).
- **Lógica de Decisión y Reglas de Negocio:**
  - Recuperar la identidad del usuario desde el contexto de sesión. Si la sesión ha caducado, emitir la notificación de control correspondiente y cancelar la operación.
  - Ejecutar la consulta relacional unificando las órdenes de pedido de materiales con estados de aprobación vigentes, cruzando promotores, zonales, empresas colaboradoras, proyectos y fechas de emisión de vales.
  - Inicializar la hoja de cálculo OpenXML, asignar propiedades del documento y zoom de visualización predeterminado.
  - Escribir la línea de cabecera con los 12 títulos oficiales en mayúsculas y aplicar formato de fuente y alineación centrada.
  - Iterar sobre la colección de filas recuperadas, escribiendo cada registro con sus 12 campos correspondientes.
  - Aplicar estilos de bordes finos a la cuadrícula de datos completa y compilar el binario XLSX.
  - Codificar el resultado binario en Base64 Data URI y estructurar el objeto JSON de respuesta con el nombre oficial del archivo.
  - Retornar la respuesta JSON confirmando el éxito de la operación.
- **Resultado y Efecto de Negocio:** El operador obtiene la descarga directa e inmediata de un documento Excel íntegro y estructurado con 12 columnas para conciliación de materiales con contratistas y sistemas de gestión corporativos.
- 📌 *Traza Legacy de Verificación:* Endpoint canónico `/generarReporteVR` mapeado al método `generarReporteVR()` en el controlador `controllers/cf_extractor/C_extractor.php`, con invocación a `getReporteVRLogistica()` en el modelo `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo generado a través de esta capacidad constituye el insumo fundamental para:
1. **Conciliación de Materiales con Contratistas:** Las áreas de control logístico concilian los vales de reserva emitidos frente a las entregas de materiales en campo.
2. **Liquidación Financiera PEP:** Los analistas presupuestales verifican que las imputaciones PEP1 y PEP2 coincidan con los pedidos de inversión en SAP.
3. **Auditoría de Despachos de Planta Externa:** Facilita el seguimiento de los plazos de atención y entrega de suministros a contratas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Vales de Reserva
- **Dado que** un Gestor de Obra o analista autorizado cuenta con sesión activa en el sistema y posee los permisos correspondientes,
- **Y** existen órdenes de trabajo de materiales con vales de reserva en estados aprobados,
- **Cuando** se dispara la ejecución de la extracción accediendo a la ruta canónica `/generarReporteVR`,
- **Entonces** el sistema consulta el repositorio y consolida las órdenes con sus promotores y asignaciones PEP,
- **Y** estructura el libro Excel aplicando los estilos y encabezados oficiales de 12 columnas,
- **Y** genera la cadena Base64 y la retorna en la respuesta JSON estructurada,
- **Y** el navegador del operador inicia la descarga automática del archivo `REPORTE VR.xlsx`.

#### Escenario 2: Notificación y Control ante Sesión Expirada
- **Dado que** un operador intenta generar el reporte de vales de reserva pero su sesión ha caducado en la plataforma,
- **Cuando** el servicio orquestador intercepta la invocación en `/generarReporteVR`,
- **Entonces** detecta la ausencia de credencial válida de usuario,
- **Y** no ejecuta la consulta ni genera el archivo en memoria,
- **Y** emite la notificación de control con el mensaje formal `Su sesion ha expirado, ingrese nuevamente!!` (`MSG-FIJ-001`).
