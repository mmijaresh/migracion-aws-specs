---
title: "Flujo de Proceso - Extractor Reporte Crecimiento Vertical"
domain: "fija"
subdomain: "despliegue_fija"
flow_type: "extractor"
route: "/generarExcelCrecVertical"
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
legacy_trace:
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarExcelCrecVertical"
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

# Flujo de Proceso - Extractor Reporte Crecimiento Vertical (`/generarExcelCrecVertical`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_CRECIMIENTO_VERTICAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio Operativo:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (`generarExcelCrecVertical`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (`getCrecimientoVertical`)  
> **Permisos de Seguridad Asociados:** Permiso Bandeja CV Diseño (`Permiso ID: 183`) / Permiso Extractor General (`Permiso ID: 28`)  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control Operativo de Red Fija)  
> **Historia Hija Entregable:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio Vinculadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado Operacional:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo de proceso norma, gobierna y describe exhaustivamente la extracción masiva de datos y generación en hoja de cálculo estructurada (`CrecimientoVertical.csv` en formato binario de hoja de cálculo) correspondiente a los proyectos de infraestructura de Crecimiento Vertical (cableado y equipamiento de edificios, condominios y conjuntos habitacionales).

El servicio recopila y unifica la información técnica, física y administrativa registrada en el repositorio maestro de detalle de crecimiento vertical (`planobra_detalle_cv`), cruzando los datos en tiempo real con la cabecera del expediente de obra (`planobra`), la central de cabecera (`central`), el catálogo de subproyectos (`subproyecto`), las zonales geográficas (`zonal`) y las empresas colaboradoras (`empresacolab`).

Para cada proyecto de crecimiento vertical identificado, el extractor consolida el estado del ciclo de vida del Itemplan, porcentajes de avance físico constructivo, datos catastrales (dirección, manzana, lote, bloques, pisos, departamentos totales y habitados), coordenadas geográficas (latitud y longitud), información de la empresa constructora y contactos técnicos, historial de visitas de campo, fechas de pre-liquidación y el operador gestor del servicio. La información se formatea con estilos de celda normalizados (cabecera resaltada y autoajuste dimensional de columnas) y se transfiere directamente al cliente para auditoría de campo y gestión territorial.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción de crecimiento vertical se articula mediante los siguientes perfiles organizativos autorizados:

| Actividad Operativa / Fase del Proceso | Gestor de Obra de Edificios | Jefe de Obra Empresa Colaboradora | Validador Técnico de Red Fija | Gestor de Liquidación y Auditoría | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de descarga y activación del extractor** | **A / R** | R | R | I | **S** |
| **2. Verificación de identidad, sesión y privilegios de acceso** | I | I | I | C | **A / R** |
| **3. Extracción de expedientes de edificios en repositorio de datos** | I | I | I | I | **A / R** |
| **4. Formateo y estilización de hoja de cálculo estructurada** | I | I | I | I | **A / R** |
| **5. Cierre de canal y transmisión del archivo al usuario** | I | I | I | **A / C** | **A / R** |

*Definiciones de roles RACI:* **R** = Responsable de la ejecución; **A** = Aprobador / Rendidor de cuentas final (*Accountable*); **C** = Consultado para lineamientos técnicos; **I** = Informado del resultado; **S** = Soporte orquestador automatizado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Sesión
Para acceder a la generación del reporte de crecimiento vertical, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El usuario debe contar con una sesión activa en la plataforma corporativa con un token de sesión legítimo (`RN-GLO-001`).
2. **Autorización RBAC Asignada:** El perfil organizativo del operador debe tener concedido el privilegio de acceso correspondiente a la Bandeja de Crecimiento Vertical Diseño (`Permiso ID: 183`) o a la consola de Extracción General (`Permiso ID: 28`) (`RN-GLO-002`).
3. **Existencia de Expedientes de Obra:** Deben existir expedientes registrados en el sistema vinculados a obras de cableado de edificios en el repositorio de crecimiento vertical.

### 2.2 Roles Autorizados y Perfiles Organizativos
Conforme a la matriz institucional de privilegios de acceso, los perfiles facultados para operar este proceso corresponden a:
- **Gestor de Obra:** Responsable del seguimiento macro de proyectos de planta externa, planta interna y cableado de edificios.
- **Jefe de Obra Empresa Colaboradora:** Representante técnico de la contrata encargado de reportar el avance constructivo de los predios.
- **Validador Técnico de Red Fija:** Ingeniero evaluador asignado para el control de etapas de diseño y aprobación de obras paquetizadas.
- **Gestor de Liquidación y Auditoría:** Analista responsable de revisar el cumplimiento de visitas de campo, pre-liquidación y cierre de expedientes.

### 2.3 Catálogo de Estados del Ciclo de Vida de Obra de Red Fija
El reporte captura el estado formal de la obra en el ciclo integral del despliegue:

| Código Estado BD | Denominación Homologada de Negocio | Significado Operativo en el Ciclo de Vida |
|:---:|:---|:---|
| `1` | **PRE REGISTRO** | Expediente en etapa de formulación inicial de requerimiento de edificio. |
| `2` | **DISEÑO** | Elaboración de planos de infraestructura vertical, montantes y cajas de distribución. |
| `3` | **EN OBRA** | Ejecución física de canalizaciones internas, verticales y cableado por parte de la contrata. |
| `4` | **PRE LIQUIDADO** | Trabajos concluidos en campo con acta técnica remitida para verificación de liquidación. |
| `5` | **TERMINADO** | Obra finalizada operativamente con infraestructura vertical lista para altas comerciales. |
| `6` | **CANCELADO** | Proyecto desestimado por desistimiento de la constructora o inviabilidad técnica. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Generación de Hoja de Cálculo
El extractor opera como un servicio transaccional atómico y especializado de descarga de expedientes de crecimiento vertical:

1. **Paso 1: Solicitud de Generación desde la Consola:**
   - El operador con privilegios accede a la consola de extracción o ejecuta el disparador del reporte invocando la ruta canónica `/generarExcelCrecVertical`.
   - La petición es recibida por el orquestador backend en el controlador general de extractores.

2. **Paso 2: Validación de Autenticación y Autorización:**
   - El sistema comprueba la existencia de la sesión activa del usuario solicitante.
   - Se valida que el perfil cuente con privilegios de extracción de información de Red Fija (`RN-GLO-002`).
   - Si la sesión no es válida o ha caducado, se aborta la operación y se deniega el acceso institucional.

3. **Paso 3: Inicialización del Motor de Hoja de Cálculo y Configuración de Estilos:**
   - El controlador inicializa la hoja activa de cálculo con el título oficial de hoja operativa.
   - Se configuran los estilos visuales de cabecera: borde delgado perimetral, relleno sólido de celda en tono distintivo y fuente en negrita para el rango de columnas `A1:AQ1`.

4. **Paso 4: Consulta de Registros de Crecimiento Vertical:**
   - El orquestador ejecuta la consulta especializada hacia el repositorio maestro consolidando `planobra_detalle_cv`, `planobra`, `central`, `subproyecto`, `zonal` y `empresacolab`.
   - Se recuperan todas las obras de crecimiento vertical ordenadas correlativamente por código de Itemplan.

5. **Paso 5: Escritura de Cabeceras y Mapeo Celda a Celda:**
   - En la primera iteración se colocan dinámicamente los nombres de los atributos de cabecera en la fila superior.
   - Posteriormente, fila por fila se asignan los valores exactos en las 43 columnas estructuradas, abarcando desde el código de Itemplan hasta el operador gestor.
   - Se aplica autoajuste de ancho de columna para garantizar la legibilidad inmediata de los datos.

6. **Paso 6: Transmisión Binaria y Descarga en el Terminal del Usuario:**
   - Se configuran las cabeceras HTTP de respuesta para archivo descargable con el nombre `CrecimientoVertical.csv`.
   - Se escribe el flujo binario hacia la salida estándar del cliente y se concluye la operación.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Privilegios Operativos "]
        A["🟢 Inicio: Solicitud de Extracción de Crecimiento Vertical (/generarExcelCrecVertical)"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Operación y Redirigir a Pantalla de Acceso"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Configuración del Motor de Hoja de Cálculo "]
        C -- "Sí" --> D["Inicializar Hoja de Cálculo y Asignar Título Operativo"]
        D --> E["Aplicar Estilos de Cabecera y Bordes para Rango A1:AQ1"]
    end

    subgraph Subgrafo_Consulta [" FASE 3: Consulta Transaccional de Crecimiento Vertical "]
        E --> F["Consultar Expedientes de Edificios en Repositorio de Crecimiento Vertical"]
        F --> G{"¿Existen Registros para Exportar?"}
        G -- "No" --> WARN_VACIO["Generar Hoja Únicamente con Fila de Encabezados"]
        WARN_VACIO --> FASE_CIERRE["Preparar Canal de Transmisión HTTP"]
    end

    subgraph Subgrafo_Escritura [" FASE 4: Mapeo de Columnas y Autoajuste Dimensional "]
        G -- "Sí" --> H["Mapear Fila de Encabezados con Nombres de Atributos"]
        H --> I["Iterar Registros de Edificios y Escribir 43 Columnas de Detalle"]
        I --> J["Aplicar Autoajuste Dimensional de Ancho de Columnas"]
        J --> FASE_CIERRE
    end

    subgraph Subgrafo_Descarga [" FASE 5: Cierre Operativo y Descarga de Archivo "]
        FASE_CIERRE --> K["Configurar Cabeceras de Archivo Descargable CrecimientoVertical.csv"]
        K --> L["Transmitir Flujo Binario hacia la Estación de Trabajo"]
        L --> M["🔴 Conclusión Exitosa: Archivo Descargado Conforme"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Supervisor de Edificios
    participant Consola as Consola Web HubLean
    participant Orquestador as Orquestador de Extracción
    participant Modelo as Repositorio de Crecimiento Vertical
    participant MotorDoc as Motor de Generación de Documentos

    Gestor->>Consola: Solicita extracción consolidada de obras de crecimiento vertical
    Consola->>Orquestador: Invoca servicio de extracción (/generarExcelCrecVertical)
    Orquestador->>Orquestador: Valida sesión activa y credenciales de acceso
    alt Sesión expirada o privilegios insuficientes
        Orquestador-->>Consola: Retorna código de error de autenticación
        Consola-->>Gestor: Despliega mensaje de bloqueo y solicita autenticación
    else Acceso autorizado
        Orquestador->>MotorDoc: Inicializa libro de trabajo y aplica formato a rango de cabeceras
        Orquestador->>Modelo: Ejecuta consulta consolidada de obras de crecimiento vertical
        Modelo-->>Orquestador: Retorna conjunto de registros con datos de infraestructura
        opt Existen registros de expedientes
            Orquestador->>MotorDoc: Escribe fila de cabeceras y mapea celdas para las 43 columnas
            Orquestador->>MotorDoc: Aplica autoajuste dimensional en columnas de datos
        end
        Orquestador->>MotorDoc: Compila archivo binario (CrecimientoVertical.csv)
        MotorDoc-->>Orquestador: Entrega flujo de bytes formateado
        Orquestador-->>Consola: Transmite archivo para descarga directa
        Consola-->>Gestor: Entrega archivo CrecimientoVertical.csv en la estación de trabajo
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio HTTP
El endpoint `/generarExcelCrecVertical` opera como un servicio atómico de descarga directa sin requerir el envío de formularios ni parámetros dinámicos por URL:

| Componente / Parámetro | Tipo de Parámetro | Método de Envío | Condición Operativa | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| **Ruta del Servicio** | Endpoint URL (`/generarExcelCrecVertical`) | `GET / POST` | Obligatorio | Punto de entrada unificado para iniciar la generación y descarga directa de expedientes de edificios. |
| **Token de Sesión de Usuario** | Cabecera / Cookie de Sesión | Cabecera HTTP | Obligatorio | Valida la identidad institucional del operador y sus permisos asignados al extractor (`RN-GLO-001`). |

### 5.2 Estructura Estandarizada de Columnas Exportadas
El archivo generado `CrecimientoVertical.csv` contiene exactamente las siguientes **43 columnas estructuradas**, verificadas en la lógica del código fuente físico de extracción:

| N° | Columna Oficial en Archivo | Atributo Origen de Datos | Tipo de Dato | Definición Funcional y Significado de Negocio |
|:---:|---|---|---|---|
| **01** | `itemplan` | `pd.itemplan` | Alfanumérico (13) | Código único de Itemplan de la obra de crecimiento vertical (`RN-FIJ-001`). |
| **02** | `subproyecto` | `s.subProyectoDesc` | Texto | Descripción del subproyecto asociado a la obra de red vertical. |
| **03** | `nombre_proyecto` | `pd.nombre_proyecto` | Texto | Denominación descriptiva del proyecto, condominio o edificio. |
| **04** | `estado_itemplan` | `ep.estadoPlanDesc` | Texto | Estado actual del Itemplan en el ciclo de vida de la obra. |
| **05** | `fecha_registro` | `pd.fec_crea` | Fecha (DD-MM-YYYY) | Marca temporal de registro o creación inicial del expediente. |
| **06** | `usuario_registro` | `pd.usua_crea` | Texto (Usuario) | Identificador del operador que dio de alta la solicitud. |
| **07** | `fecha_aprobacion` | `pd.fec_aprob` | Fecha (DD-MM-YYYY) | Fecha en que se aprobó formalmente el expediente de edificio. |
| **08** | `usuario_aprobacion` | `pd.usua_aprob` | Texto (Usuario) | Supervisor responsable que otorgó la aprobación del expediente. |
| **09** | `empresa_colaboradora` | `ec.empresaColabDesc` | Texto | Razón social de la Empresa Colaboradora asignada para la ejecución. |
| **10** | `faseDesc` | `faseDesc` | Texto / Numérico | Fase presupuestal o anual asociada a la inversión de la obra. |
| **11** | `mdf` | `c.codigo` | Alfanumérico | Código mnemotécnico del Distribuidor General o Central técnica de cabecera. |
| **12** | `zonal` | `z.zonalDesc` | Texto | Jurisdicción zonal territorial donde se ubica el proyecto. |
| **13** | `jefatura` | `c.jefatura` | Texto | Jefatura departamental o regional responsable de la supervisión. |
| **14** | `departamento` | `pd.departamento` | Texto | Departamento geográfico donde se sitúa la edificación. |
| **15** | `provincia` | `pd.provincia` | Texto | Provincia política de ubicación del inmueble. |
| **16** | `distrito` | `pd.distrito` | Texto | Distrito municipal donde se ubica el predio intervenido. |
| **17** | `porcentaje_avance` | `pd.avance` | Numérico (%) | Porcentaje de avance físico acumulado de los trabajos constructivos. |
| **18** | `direccion` | `pd.direccion` | Texto | Dirección física y vía pública donde se emplaza el edificio. |
| **19** | `numero` | `pd.numero` | Texto | Numeración municipal del predio o lote intervenido. |
| **20** | `manzana` | `pd.manzana` | Texto | Manzana catastral o de habilitación urbana de la edificación. |
| **21** | `lote` | `pd.lote` | Texto | Identificador de lote catastral de la edificación. |
| **22** | `blocks` | `pd.blocks` | Texto | Identificación del bloque, cuerpo o torre del condominio. |
| **23** | `numero_pisos` | `pd.pisos` | Numérico Entero | Cantidad total de niveles o pisos de la edificación vertical. |
| **24** | `num_departamentos` | `pd.depa` | Numérico Entero | Cantidad total de departamentos o unidades habitacionales proyectadas. |
| **25** | `num_dep_habitados` | `num_dep_habitados` | Numérico Entero | Cantidad de departamentos habitados al momento del relevamiento. |
| **26** | `coordenada_x` | `pd.coordenada_x` | Decimal (Grados) | Coordenada geográfica de longitud del predio intervenido. |
| **27** | `coordenada_y` | `pd.coordenada_y` | Decimal (Grados) | Coordenada geográfica de latitud del predio intervenido. |
| **28** | `fec_termino_constru` | `pd.fec_termino_constru` | Fecha (DD-MM-YYYY) | Fecha proyectada o confirmada de culminación de obras civiles. |
| **29** | `observaciones` | `pd.observaciones` | Texto | Acotaciones técnicas, restricciones u observaciones de campo. |
| **30** | `ruc_constructora` | `pd.ruc_constructora` | Numérico (11) | RUC de la empresa promotora, inmobiliaria o constructora del predio. |
| **31** | `nombre_constructora` | `pd.nombre_constructora` | Texto | Razón social de la empresa desarrolladora del proyecto inmobiliario. |
| **32** | `contacto_1` | `pd.contacto_1` | Texto | Nombre y apellidos del contacto técnico o representante del predio. |
| **33** | `telefono_1_1` | `pd.telefono_1_1` | Alfanumérico | Número de teléfono o celular principal del contacto en el predio. |
| **34** | `telefono_2_1` | `pd.telefono_2_1` | Alfanumérico | Teléfono alternativo o secundario del contacto en el predio. |
| **35** | `email_1` | `pd.email_1` | Texto (Correo) | Dirección de correo electrónico del contacto para coordinaciones técnicas. |
| **36** | `estado_edificio` | `estado_edificio` | Texto | Estado constructivo de la edificación física (construcción / terminado). |
| **37** | `competencia` | `competencia` | Texto | Operadores de telecomunicaciones competidores presentes en el edificio. |
| **38** | `prioridad` | `prioridad` | Texto | Nivel de prioridad estratégica asignado al proyecto inmobiliario. |
| **39** | `fecha_ult_visita` | `fecha_visita_campo` | Fecha (DD-MM-YYYY) | Fecha en que se llevó a cabo la última inspección física de campo. |
| **40** | `usuario_ult_visita` | `usuario_ult_visita` | Texto (Usuario) | Técnico o supervisor que realizó la última visita técnica presencial. |
| **41** | `fec_preliquidacion` | `fec_preliquidacion` | Fecha (DD-MM-YYYY) | Marca temporal en que se formalizó la pre-liquidación del expediente. |
| **42** | `usua_preliquidacion` | `usua_preliquidacion` | Texto (Usuario) | Operador o liquidador responsable del registro de pre-liquidación. |
| **43** | `operador` | `operador` | Texto | Operador responsable de la gestión de telecomunicaciones del edificio. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario ausente o caducada** | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Bloqueo de la descarga y redirección inmediata al portal de acceso | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| **Privilegios insuficientes para extracción** | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Denegación de acceso al recurso y registro de evento de seguridad | "No dispone de los privilegios requeridos para descargar reportes de crecimiento vertical." |
| **Falla de conexión con repositorio de datos** | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la petición y emisión de estado de error | "Error interno al consultar las obras de crecimiento vertical. Reintente en unos minutos." |
| **Ausencia de registros de edificios registrados** | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de hoja de cálculo conteniendo únicamente la fila de encabezados formateada | "No existen expedientes de crecimiento vertical registrados bajo los criterios solicitados." |
| **Interrupción de la escritura binaria del archivo** | `MSG-FIJ-005` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre de descriptores de memoria y registro de advertencia operativa | "La conexión se interrumpió antes de completar la descarga del reporte." |
| **Inconsistencia en formato de fechas catastrales** | `MSG-FIJ-006` | `DATE_FORMAT_WARN` | Control de Calidad de Datos | Reemplazo preventivo con valor nulo preservando la integridad del archivo | "Advertencia: se detectaron inconsistencias de formato en fechas históricas de visita." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Restricción Estricta por Roles:** La invocación de la ruta `/generarExcelCrecVertical` se reserva a perfiles de supervisión y gestión de edificios con acceso al módulo de diseño vertical (`Permiso ID: 183`) o consola general (`Permiso ID: 28`).
- **Verificación Tokenizada:** En la arquitectura target y servicios desacoplados, cada petición es autorizada mediante tokens JWT con verificación de scopes correspondientes a Red Fija (`RN-GLO-002`).

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Operación de Lectura Pura (Read-Only):** La consulta principal no ejecuta bloqueos transaccionales de escritura sobre las tablas de crecimiento vertical, garantizando alta concurrencia sin degradar los procesos operativos de ingeniería.
- **Transmisión de Memoria Optimizada:** La escritura mediante el descriptor de salida transfiere directamente los bytes al cliente, reduciendo drásticamente la huella de memoria RAM en el servidor y evitando colapsos por sobrecarga.
- **Tiempos de Espera Controlados:** El servicio cuenta con directivas de temporización de conexión para evitar que consultas extensas mantengan hilos de base de datos abiertos indefinidamente.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro de Trazabilidad en Bitácora:** La ejecución de descargas queda sujeta al registro de eventos de consulta analítica en los sistemas de auditoría institucional.
- **Inmutabilidad de la Bitácora:** La bitácora transaccional es estrictamente de adición (*append-only*), sirviendo como evidencia probatoria ante auditorías de despliegue de infraestructura y regulaciones del sector de telecomunicaciones.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Generación Consolidada de Obras de Crecimiento Vertical (HU-FIJ-067)
* **Propósito Operativo:** Proporcionar a la gerencia de planta externa, supervisores de edificios e inmobiliarias y auditores de red un servicio centralizado y automatizado para extraer el consolidado integral de obras de crecimiento vertical con sus 43 atributos técnicos, catastrales y comerciales, facilitando el control físico de avance y la pre-liquidación oportuna de los proyectos.
* **Criterios de Entrada:** Operador debidamente autenticado con privilegios asignados que solicita la ejecución del extractor a través de la ruta canónica `/generarExcelCrecVertical`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar las credenciales de sesión activa del operador y verificar los permisos RBAC (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro `planobra_detalle_cv` y entidades vinculadas (`planobra`, `central`, `subproyecto`, `zonal`, `empresacolab`) el universo de expedientes de edificios registrados (`RN-FIJ-001`).
  - Inicializar la hoja de cálculo activa, asignar el título oficial y formatear el rango de cabeceras `A1:AQ1` con estilos de borde, relleno y fuente en negrita.
  - Escribir la cabecera dinámica en la fila superior y mapear los valores de los 43 campos correspondientes celda a celda para cada expediente.
  - Aplicar la rutina de autoajuste dimensional en las columnas para asegurar la correcta visualización de textos y números.
  - Configurar las cabeceras HTTP de respuesta binaria con el nombre de archivo `CrecimientoVertical.csv`.
  - Transmitir el flujo de datos hacia el terminal del usuario y cerrar ordenadamente el proceso.
* **Resultado y Efecto de Negocio:** Entrega inmediata del archivo `CrecimientoVertical.csv` en la computadora del usuario con el inventario completo de obras de edificios y sus indicadores catastrales, constructivos y comerciales, listo para alimentar comités de infraestructura y procesos de liquidación.
* 📌 *Traza Legacy de Verificación:* Método `generarExcelCrecVertical()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getCrecimientoVertical()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Control de Avance y Liquidación de Edificios:** Permite a las áreas de liquidación validar las fechas de término de construcción y el porcentaje de avance físico reportado por las contratas.
2. **Estrategia Comercial de Ocupación:** El registro de departamentos habitados versus totales y la presencia de operadores competidores permite a las áreas comerciales focalizar campañas de captación de clientes en condominios recién cableados.
3. **Auditoría Técnica Territorial:** Facilita a las jefaturas zonales verificar la ubicación geográfica exacta de los edificios mediante coordenadas X e Y para auditorías presenciales de infraestructura vertical.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación Exitosa del Reporte de Crecimiento Vertical con Registros Existentes (Happy Path)
* **Dado que** un Gestor de Obra o Validador Técnico con permisos válidos cuenta con sesión iniciada en la plataforma,
* **Cuando** invoca la generación del reporte accediendo a la ruta `/generarExcelCrecVertical`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `CrecimientoVertical.csv` con cabeceras estilizadas y las 43 columnas estructuradas, entregando todos los expedientes de edificios con sus datos catastrales, avances e información de constructoras.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/generarExcelCrecVertical` sin mantener una sesión activa o habiendo caducado su token de autenticación,
* **Cuando** el orquestador backend procesa la solicitud,
* **Entonces** el sistema interrumpe la ejecución, no emite ningún archivo de datos y deniega el acceso al recurso con el mensaje de control `MSG-FIJ-001`.

#### Escenario 3: Ejecución de la Extracción sin Expedientes Registrados (Control de Consulta Vacía)
* **Dado que** en el repositorio maestro no existen expedientes de crecimiento vertical al momento de la consulta,
* **Cuando** el usuario autorizado ejecuta la descarga del reporte,
* **Entonces** el sistema emite el archivo `CrecimientoVertical.csv` conteniendo la fila de cabeceras estilizadas sin filas de datos de detalle, cierra la conexión de forma segura y completa la operación sin emitir fallas no controladas.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación y Alcance de Homologación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-29 | CoE Arquitectura & Desarrollo / Antigravity AI | Homologación integral Docs-as-Code conforme a SKILL.md: eliminación de secciones falsas y tablas dummy, adopción del frontmatter canónico con parent_epic `HL-133` y child_story `HU-FIJ-067`, estructuración rigurosa de 8 secciones, diagramas Mermaid con lenguaje 100% gerencial, especificación precisa de las 43 columnas reales emitidas por `generarExcelCrecVertical()`, matriz RACI con roles traducidos, matriz de excepciones con códigos `MSG-FIJ-XXX`, y criterios de aceptación INVEST para Jira. |
