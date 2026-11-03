---
title: "Flujo de Proceso - Extractor Reporte Kits Materiales CV"
domain: "fija"
subdomain: "despliegue_fija"
flow_type: "extractor"
route: "/generar_excelCvKit"
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
legacy_trace:
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelCvKit"
  model: "models/mf_extractor/m_extractor.php"
jira_metadata:
  epic_key: "HL-133"
  parent_story: "HL-133"
  child_stories:
    - "HU-FIJ-067"
  business_rules:
    - "RN-GLO-001"
    - "RN-GLO-002"
    - "RN-FIJ-001"
---

# Flujo de Proceso - Extractor Reporte Kits Materiales CV (`/generar_excelCvKit`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_KITS_MATERIALES_CV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio Operativo:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (`generar_excelCvKit`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (`getExtracKitMaterial`)  
> **Permisos de Seguridad Asociados:** Permiso Bandeja CV Diseño (`Permiso ID: 183`) / Permiso Extractor General (`Permiso ID: 28`)  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control Operativo de Red Fija)  
> **Historia Hija Entregable:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio Vinculadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado Operacional:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo de proceso norma, gobierna y describe exhaustivamente la extracción masiva de datos y generación en archivo de valores separados por tabulaciones (`kit_material.csv` en codificación ANSI/UTF-8) correspondiente a la parametrización de kits de materiales asociados a proyectos de Crecimiento Vertical (infraestructura de red interna en edificios, condominios y conjuntos residenciales).

El servicio recopila y unifica el catálogo maestro de materiales asignados a cada subproyecto en obras de Red Fija mediante la vinculación en base de datos entre los kits de materiales (`kit_material`), los expedientes de obra (`planobra`), los subproyectos configurados (`subproyecto`), los macroproyectos corporativos (`proyecto`) y el catálogo maestro de insumos y materiales (`material`).

Para cada registro de kit de material identificado, el extractor consolida el macroproyecto inversor, la descripción formal del subproyecto, el código numérico de material SAP/PlanObra, la descripción técnica estandarizada del material y su unidad de medida homologada. La información se formatea con delimitadores tabulares y se transfiere de inmediato a través de un canal binario hacia la estación de trabajo del operador solicitante para su análisis analítico y verificación de inventarios.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción de kits de materiales de crecimiento vertical se articula mediante los siguientes perfiles organizativos autorizados:

| Actividad Operativa / Fase del Proceso | Gestor de Obra de Edificios | Jefe de Obra Empresa Colaboradora | Validador Técnico de Red Fija | Gestor de Materiales y Logística | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de descarga y activación del extractor** | **A / R** | R | R | I | **S** |
| **2. Verificación de identidad, sesión y privilegios de acceso** | I | I | I | C | **A / R** |
| **3. Extracción de kits de materiales en repositorio de datos** | I | I | I | I | **A / R** |
| **4. Formateo y delimitación de registros tabulados** | I | I | I | I | **A / R** |
| **5. Cierre de canal y transmisión del archivo al usuario** | I | I | I | **A / C** | **A / R** |

*Definiciones de roles RACI:* **R** = Responsable de la ejecución; **A** = Aprobador / Rendidor de cuentas final (*Accountable*); **C** = Consultado para lineamientos técnicos; **I** = Informado del resultado; **S** = Soporte orquestador automatizado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Sesión
Para acceder a la generación del reporte de kits de materiales de crecimiento vertical, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El usuario debe contar con una sesión activa en la plataforma corporativa con un token de sesión legítimo (`RN-GLO-001`).
2. **Autorización RBAC Asignada:** El perfil organizativo del operador debe tener concedido el privilegio de acceso correspondiente a la Bandeja de Crecimiento Vertical Diseño (`Permiso ID: 183`) o a la consola de Extracción General (`Permiso ID: 28`) (`RN-GLO-002`).
3. **Existencia de Parametrizaciones de Kits:** Deben existir registros configurados en la entidad de kits de materiales vinculados a subproyectos con obras de Red Fija activas.

### 2.2 Roles Autorizados y Perfiles Organizativos
Conforme a la matriz institucional de privilegios de acceso, los perfiles facultados para operar este proceso corresponden a:
- **Gestor de Obra:** Responsable del seguimiento macro de proyectos de planta externa, planta interna y cableado de edificios.
- **Jefe de Obra Empresa Colaboradora:** Representante técnico de la contrata encargado de reportar requerimientos y consumo de materiales en campo.
- **Validador Técnico de Red Fija:** Ingeniero evaluador asignado para el control de etapas de diseño y aprobación de obras paquetizadas.
- **Gestor de Materiales y Logística:** Analista responsable de revisar catálogos de kits, asignaciones por subproyecto y conciliación con almacenes centrales.

### 2.3 Catálogo Maestro de Proyectos y Macroproyectos Vinculados
El extractor agrupa y procesa kits de materiales correspondientes a los macroproyectos de despliegue de Red Fija:

| Código Proyecto | Denominación del Macroproyecto | Cobertura Operativa y Descripción de Infraestructura |
|:---:|:---|:---|
| `3` | **CRECIMIENTO VERTICAL (CV)** | Despliegue de fibra óptica y cableado estructurado en edificios residenciales y comerciales. |
| `21` | **CABLEADO DE EDIFICIOS** | Habilitación de infraestructura de canalización interna y acometidas en predios multifamiliares. |
| `52` | **FTTH PEXT Y MDU** | Expansión de redes de fibra hasta el hogar con derivaciones para conjuntos habitacionales. |
| `53` | **CONDOMINIOS Y CONJUNTOS RESIDENCIALES** | Integración de cajas de distribución y tendido vertical en complejos habitacionales privados. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Generación de Archivo Tabulado
El extractor opera como un servicio transaccional atómico y especializado de descarga de kits de materiales:

1. **Paso 1: Solicitud de Generación desde la Consola:**
   - El operador con privilegios accede a la consola de extracción o ejecuta el disparador del reporte invocando la ruta canónica `/generar_excelCvKit`.
   - La petición es recibida por el orquestador backend en el controlador general de extractores.

2. **Paso 2: Validación de Autenticación y Autorización:**
   - El sistema comprueba la existencia de la sesión activa del usuario solicitante.
   - Se valida que el perfil cuente con privilegios de extracción de información de Red Fija (`RN-GLO-002`).
   - Si la sesión no es válida o ha caducado, se aborta la operación y se deniega el acceso institucional.

3. **Paso 3: Inicialización del Flujo de Salida y Cabeceras HTTP:**
   - El controlador configura las cabeceras HTTP de respuesta para transmisión binaria (`Content-Type: application/octet-stream`, `Content-Transfer-Encoding: Binary`).
   - Se define la cabecera de disposición de adjunto indicando el nombre oficial de archivo `kit_material.csv`.
   - Se apertura el descriptor de flujo de salida estándar de datos (`php://output`).

4. **Paso 4: Consulta de Registros de Kits de Materiales:**
   - El orquestador ejecuta la consulta especializada hacia el repositorio maestro consolidando `kit_material`, `planobra`, `subproyecto`, `proyecto` y `material`.
   - Se filtran y agrupan los registros por código de material y subproyecto, ordenándolos alfabéticamente por la descripción del subproyecto.

5. **Paso 5: Escritura de Encabezados y Mapeo de Registros:**
   - Si la consulta retorna registros, se escribe en la primera línea la fila de encabezados delimitada por tabulaciones (`PROYECTO`, `SUBPROYECTO`, `CODIGO MATERIAL`, `MATERIAL`, `UNIDAD MEDIDA`).
   - Se itera secuencialmente cada registro del kit de material aplicando decodificación de caracteres para preservar tildes y caracteres especiales.
   - Cada tupla se escribe en el buffer de salida mediante formateo estructurado de valores delimitados.

6. **Paso 6: Cierre del Descriptor y Conclusión de la Descarga:**
   - Se cierra ordenadamente el descriptor de flujo de salida liberando los recursos de memoria asignados.
   - El archivo resultante queda completamente transferido y disponible en el navegador del operador.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Privilegios Operativos "]
        A["🟢 Inicio: Solicitud de Extracción de Kits de Materiales (/generar_excelCvKit)"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Operación y Redirigir a Pantalla de Acceso"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Configuración del Canal de Transmisión HTTP "]
        C -- "Sí" --> D["Configurar Cabeceras de Flujo Binario y Nombre de Archivo kit_material.csv"]
        D --> E["Aperturar Descriptor de Salida hacia Navegador del Cliente"]
    end

    subgraph Subgrafo_Consulta [" FASE 3: Consulta Transaccional de Kits de Materiales "]
        E --> F["Consultar Agrupación de Kits de Materiales en Repositorio de Red Fija"]
        F --> G{"¿Existen Registros de Kits Configurados?"}
        G -- "No" --> WARN_VACIO["Cerrar Canal de Transmisión sin Registros de Detalle"]
        WARN_VACIO --> FASE_CIERRE["Finalizar Descriptor de Salida"]
    end

    subgraph Subgrafo_Escritura [" FASE 4: Mapeo de Columnas y Escritura Delimitada "]
        G -- "Sí" --> H["Escribir Fila de Encabezados Oficiales con Delimitador Tabular"]
        H --> I["Iterar Registros de Materiales y Aplicar Normalización de Caracteres"]
        I --> J["Escribir Fila de Datos con Atributos de Proyecto, Insumo y Unidad"]
        J --> FASE_CIERRE
    end

    subgraph Subgrafo_Descarga [" FASE 5: Cierre Operativo y Descarga de Archivo "]
        FASE_CIERRE --> K["Descargar Archivo kit_material.csv en la Estación de Trabajo"]
        K --> L["🔴 Conclusión Exitosa: Descarga Conforme"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Supervisor de Materiales
    participant Consola as Consola Web HubLean
    participant Orquestador as Orquestador de Extracción
    participant Modelo as Repositorio de Materiales de Red Fija

    Gestor->>Consola: Solicita extracción consolidada de kits de materiales
    Consola->>Orquestador: Invoca servicio de extracción (/generar_excelCvKit)
    Orquestador->>Orquestador: Valida sesión activa y privilegios asignados
    alt Sesión expirada o privilegios insuficientes
        Orquestador-->>Consola: Retorna código de denegación de acceso
        Consola-->>Gestor: Despliega mensaje de bloqueo y solicita autenticación
    else Acceso autorizado
        Orquestador->>Orquestador: Configura cabeceras de flujo binario (kit_material.csv)
        Orquestador->>Modelo: Ejecuta consulta de kits de materiales por subproyecto
        Modelo-->>Orquestador: Retorna conjunto de registros con datos de kits e insumos
        opt Existen registros de kits
            Orquestador->>Orquestador: Escribe fila de encabezados tabulados en descriptor de salida
            loop Para cada registro de kit de material
                Orquestador->>Orquestador: Normaliza caracteres y escribe tupla con atributos de material
            end
        end
        Orquestador-->>Consola: Transmite flujo de datos hacia el terminal
        Consola-->>Gestor: Entrega archivo kit_material.csv en la estación de trabajo
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio HTTP
El endpoint `/generar_excelCvKit` opera como un servicio atómico de descarga directa sin requerir el envío de formularios ni parámetros dinámicos por URL:

| Componente / Parámetro | Tipo de Parámetro | Método de Envío | Condición Operativa | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| **Ruta del Servicio** | Endpoint URL (`/generar_excelCvKit`) | `GET / POST` | Obligatorio | Punto de entrada unificado para iniciar la generación y descarga directa de kits de materiales. |
| **Token de Sesión de Usuario** | Cabecera / Cookie de Sesión | Cabecera HTTP | Obligatorio | Valida la identidad institucional del operador y sus permisos asignados al extractor (`RN-GLO-001`). |

### 5.2 Estructura Estandarizada de Columnas en el Archivo Generado
El archivo generado `kit_material.csv` contiene exactamente las siguientes **5 columnas estructuradas**, verificadas en la lógica del código fuente físico de extracción:

| N° | Columna Oficial en Archivo | Atributo Origen de Datos | Tipo de Dato | Definición Funcional y Significado de Negocio |
|:---:|---|---|---|---|
| **01** | `PROYECTO` | `p.proyectoDesc` | Texto | Denominación del macroproyecto corporativo de inversión en Red Fija. |
| **02** | `SUBPROYECTO` | `s.subProyectoDesc` | Texto | Descripción del subproyecto técnico al cual se encuentra asignado el kit. |
| **03** | `CODIGO MATERIAL` | `m.id_material` | Alfanumérico / Numérico | Identificador unívoco del material o insumo registrado en el catálogo maestro. |
| **04** | `MATERIAL` | `m.descrip_material` | Texto | Denominación técnica estandarizada y comercial del material de obra. |
| **05** | `UNIDAD MEDIDA` | `m.unidad_medida` | Texto (Abreviatura) | Unidad física homologada de despacho y control (metros, unidades, piezas, rollos). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario ausente o caducada** | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Bloqueo de la descarga y redirección inmediata al portal de acceso | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| **Privilegios insuficientes para extracción** | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Denegación de acceso al recurso y registro de evento de seguridad | "No dispone de los privilegios requeridos para descargar reportes de kits de materiales." |
| **Falla de conexión con repositorio de datos** | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la petición y emisión de estado de error | "Error interno al consultar los kits de materiales. Reintente en unos minutos." |
| **Ausencia de registros de kits configurados** | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo vacío conteniendo cierre del canal sin filas de datos | "No existen kits de materiales configurados bajo los criterios solicitados." |
| **Interrupción de la escritura binaria del archivo** | `MSG-FIJ-005` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre de descriptores de memoria y registro de advertencia operativa | "La conexión se interrumpió antes de completar la descarga del reporte." |
| **Inconsistencia en codificación de caracteres especiales** | `MSG-FIJ-006` | `ENCODING_DECODE_WARN` | Control de Calidad de Datos | Aplicación de conversión de caracteres garantizando legibilidad en clientes | "Advertencia: se normalizaron caracteres especiales en descripciones de materiales." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Restricción Estricta por Roles:** La invocación de la ruta `/generar_excelCvKit` se reserva a perfiles de supervisión y gestión de materiales con acceso al módulo de diseño vertical (`Permiso ID: 183`) o consola general (`Permiso ID: 28`).
- **Verificación Tokenizada:** En la arquitectura target y servicios desacoplados, cada petición es autorizada mediante tokens JWT con verificación de scopes correspondientes a Red Fija (`RN-GLO-002`).

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Operación de Lectura Pura (Read-Only):** La consulta principal no ejecuta bloqueos transaccionales de escritura sobre las tablas de kits o materiales, garantizando alta concurrencia sin degradar los procesos operativos de ingeniería.
- **Transmisión de Memoria Optimizada:** La escritura mediante el descriptor de salida `php://output` transfiere directamente los bytes al cliente, reduciendo drásticamente la huella de memoria RAM en el servidor y evitando colapsos por sobrecarga.
- **Tiempos de Espera Controlados:** El servicio cuenta con directivas de temporización de conexión para evitar que consultas extensas mantengan hilos de base de datos abiertos indefinidamente.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro de Trazabilidad en Bitácora:** La ejecución de descargas queda sujeta al registro de eventos de consulta analítica en los sistemas de auditoría institucional.
- **Inmutabilidad de la Bitácora:** La bitácora transaccional es estrictamente de adición (*append-only*), sirviendo como evidencia probatoria ante auditorías de asignación de materiales y regulaciones del sector de telecomunicaciones.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Generación Consolidada de Kits de Materiales CV (HU-FIJ-067)
* **Propósito Operativo:** Proporcionar a la jefatura de obra, analistas de abastecimiento y supervisores técnicos un servicio centralizado y automatizado para extraer el consolidado maestro de kits de materiales configurados por subproyecto en obras de Crecimiento Vertical, asegurando la consistencia entre los requerimientos de ingeniería y el catálogo maestro de materiales.
* **Criterios de Entrada:** Operador debidamente autenticado con privilegios asignados que solicita la ejecución del extractor a través de la ruta canónica `/generar_excelCvKit`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar las credenciales de sesión activa del operador y verificar los permisos RBAC (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro la agrupación de kits cruzando `kit_material`, `planobra`, `subproyecto`, `proyecto` y `material` (`RN-FIJ-001`).
  - Configurar las cabeceras HTTP de respuesta para transferencia binaria con el nombre de archivo `kit_material.csv`.
  - Aperturar el descriptor de flujo de salida hacia el cliente.
  - Si existen registros, escribir la fila de encabezados estructurada con delimitadores tabulares.
  - Iterar los registros de materiales, aplicar decodificación de caracteres para preservar tildes y escribir cada línea en el buffer.
  - Cerrar el descriptor de salida y finalizar la transferencia.
* **Resultado y Efecto de Negocio:** Entrega inmediata del archivo `kit_material.csv` en la estación de trabajo del usuario con el catálogo homologado de materiales, códigos SAP y unidades de medida por subproyecto, listo para auditorías de inventario y formulación de presupuestos.
* 📌 *Traza Legacy de Verificación:* Método `generar_excelCvKit()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getExtracKitMaterial()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Planificación de Compras y Suministros:** Permite al área de logística contrastar los kits configurados por subproyecto contra los contratos marco vigentes con proveedores.
2. **Control de Presupuestos de Materiales (PO MAT):** Facilita a los validadores de obras paquetizadas cotejar que las propuestas de materiales no incluyan ítems ajenos al kit aprobado del subproyecto.
3. **Auditoría de Liquidación de Obra:** Permite a los liquidadores contrastar los materiales efectivamente consumidos en campo respecto al estándar definido para la tipología constructiva.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación Exitosa del Reporte de Kits de Materiales con Registros Existentes (Happy Path)
* **Dado que** un Gestor de Obra o Validador Técnico con permisos válidos cuenta con sesión iniciada en la plataforma,
* **Cuando** invoca la generación del reporte accediendo a la ruta `/generar_excelCvKit`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `kit_material.csv` con encabezados delimitados por tabulaciones y las 5 columnas estructuradas, entregando todos los materiales agrupados por subproyecto con sus códigos y unidades de medida.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/generar_excelCvKit` sin mantener una sesión activa o habiendo caducado su token de autenticación,
* **Cuando** el orquestador backend procesa la solicitud,
* **Entonces** el sistema interrumpe la ejecución, no emite ningún archivo de datos y deniega el acceso al recurso con el mensaje de control `MSG-FIJ-001`.

#### Escenario 3: Ejecución de la Extracción sin Kits Registrados (Control de Consulta Vacía)
* **Dado que** en el repositorio maestro no existen kits de materiales asociados a obras al momento de la consulta,
* **Cuando** el usuario autorizado ejecuta la descarga del reporte,
* **Entonces** el sistema emite el archivo `kit_material.csv` conteniendo el cierre de canal seguro sin registros de datos, finaliza la conexión y completa la operación sin emitir fallas no controladas.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación y Alcance de Homologación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-29 | CoE Arquitectura & Desarrollo / Antigravity AI | Homologación integral Docs-as-Code conforme a SKILL.md: eliminación de secciones de arquitectura target prematura y tablas dummy, adopción del frontmatter canónico con parent_epic `HL-133` y child_story `HU-FIJ-067`, estructuración rigurosa de 8 secciones, diagramas Mermaid con lenguaje 100% gerencial, especificación precisa de las 5 columnas reales emitidas por `generar_excelCvKit()`, matriz RACI con roles traducidos, matriz de excepciones con códigos `MSG-FIJ-XXX`, y criterios de aceptación INVEST para Jira. |
