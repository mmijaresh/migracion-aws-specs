---
title: "Flujo de Proceso - Extractor Reporte de Cotización por Días (SLA)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-283"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/generar_cotizacion_dias"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Cotización por Días (SLA) (`/generar_cotizacion_dias`)

> **Identificador del Flujo:** `FL-FIJ-RT-GENERAR_COTIZACION_DIAS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Ruta Canónica:** `/generar_cotizacion_dias` | **Permisos Requeridos:** Permiso Extractor (`Permiso ID: 28`) / Permiso Cotizaciones Sisego (`Permiso ID: 182`)  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control Operativo de Red Fija)  
> **Historia Hija Entregable:** `HU-FIJ-283` (Extracción de Tiempos y SLAs de Cotización de Redes)  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado Operacional:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo de proceso norma, gobierna y describe exhaustivamente la extracción masiva y descarga en flujo continuo (*streaming*) del reporte de tiempos y niveles de servicio de cotizaciones de red fija (`cotizacion_dias.csv`).

El servicio consolida las propuestas y estudios técnicos de cotización registrados en el repositorio maestro de cotizaciones agrupadas por racimo o sector (`planobra_cluster`). Filtra rigurosamente aquellas cotizaciones que se encuentran en estado de formulación preliminar o análisis técnico comercial (estados operativos de cotización pendiente o aprobada para presupuesto), discriminando aquellas que aún no han sido vinculadas a un expediente formal de obra (`itemplan IS NULL`).

Para cada cotización identificada, el servicio calcula dinámicamente el tiempo de ciclo transcurrido en días calendario computados desde la fecha formal de envío de la cotización hasta el momento de corte de la consulta. La información es transferida inmediatamente al cliente mediante descarga directa con delimitador de tabulación, culminando con el registro institucional de auditoría y trazabilidad en la bitácora transaccional (`log_tracking`) bajo la tipología `EXTRACTOR/COTIZACIÓN DÍAS.`.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción y monitoreo de días de cotización se articula a través de los siguientes perfiles organizativos autorizados:

| Actividad Operativa / Fase del Proceso | Gestor de Integratel Sisegos | Jefe de Territorio e Ingeniería | Gestor de Redes e Infraestructura | Administrador de Seguridad y Auditoría | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Invocación de la ruta de extracción y solicitud de descarga** | **A / R** | R | R | I | **S** |
| **2. Verificación de identidad, sesión y privilegios de acceso** | I | I | I | C | **A / R** |
| **3. Extracción de métricas de días de cotización en repositorio maestro** | I | I | I | I | **A / R** |
| **4. Formateo y transmisión en flujo continuo del archivo CSV** | I | I | I | I | **A / R** |
| **5. Registro formal de bitácora institucional y auditoría transaccional** | I | I | I | **A / C** | **A / R** |

*Definiciones de roles RACI:* **R** = Responsable de la ejecución; **A** = Aprobador / Rendidor de cuentas final (*Accountable*); **C** = Consultado para lineamientos técnicos; **I** = Informado del resultado; **S** = Soporte orquestador automatizado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Institucional Obligatoria:** El usuario operador debe mantener una sesión activa y autenticada en la plataforma HubLean / PlanObra 2.0, portando un token de seguridad institucional válido (`RN-GLO-001`).
2. **Privilegios de Acceso Autorizados:** El operador debe tener asignado el perfil correspondiente con acceso al Extractor General de Datos (`Permiso ID: 28` - `extrac`) o a la Bandeja de Cotizaciones Sisego (`Permiso ID: 182` - `getBandejaCotizacionIndividual`).
3. **Existencia de Expedientes de Cotización:** Deben existir cotizaciones registradas en la tabla `planobra_cluster` con código identificador válido (`codigo_cluster`) y fecha formal de registro (`fecha_registro`).
4. **Filtro de Desacoplamiento de Obras:** La extracción está focalizada en cotizaciones en curso que no han derivado aún en la creación o asignación definitiva de un Itemplan formal (`pc.itemplan IS NULL`), garantizando que el análisis de SLA se concentre en la fase de preventa e ingeniería preliminar.
5. **Disponibilidad del Repositorio de Base de Datos:** Disponibilidad operativa del motor de base de datos relacional para procesar la función de cálculo temporal de días transcurridos (`TIMESTAMPDIFF`).

### 2.2 Roles Autorizados y Mapeo de Perfiles
Conforme a la matriz oficial de perfiles y permisos de Red Fija (`fija_catalogo_permisos_y_perfiles.md`), los roles facultados para generar y explotar este extractor son:

| Perfil Organizativo Formal | Denominación en Catálogo SSOT | Alcance de Operación y Responsabilidad |
|---|---|---|
| **Gestor de Integratel (B2B / Sisegos)** | `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` | Control operativo y seguimiento de tiempos de atención de cotizaciones B2B Sisego. |
| **Gestor de Implantación Sisegos** | `IMPLANTACION_SISEGOS_GESTOR` | Supervisión de plazos y diseño de facilidades de red para enlaces de datos y clientes corporativos. |
| **Jefe de Territorio e Ingeniería** | `TERRITORIO_INGENIERIA_JEFE` | Aprobación ejecutiva, monitoreo de cumplimiento de SLAs zonales y gestión de desviaciones operativas. |
| **Gestor de Territorio e Ingeniería** | `TERRITORIO_INGENIERIA_GESTOR` | Análisis técnico preliminar de factibilidad de red y dimensionamiento de infraestructura fija. |
| **Soporte de Territorio e Ingeniería** | `TERRITORIO_INGENIERIA_SOPORTE` | Verificación técnica de requerimientos y asistencia operativa a la mesa de diseño. |
| **Analista de Seguridad y Auditoría** | `SEGOPE_SOD_ANALISTA` | Auditoría de descargas masivas de datos y trazabilidad en bitácoras de eventos corporativos. |

### 2.3 Catálogo de Estados Operativos de Cotización
El universo de cotizaciones evaluado en la extracción de días transcurridos responde a la máquina de estados oficial de cotizaciones de Red Fija:

| Código de Estado | Denominación Oficial de Negocio | Condición de Inclusión en Extractor | Significado Funcional y Regla Operativa |
|:---:|:---|:---:|:---|
| `0` | **Pendiente de Cotización** | Excluido | Solicitud recién recibida por la empresa colaboradora sin propuesta técnica emitida. |
| `1` | **Pendiente de Aprobación** | **Incluido** (`estado = 1`) | Propuesta técnica y económica formulada y enviada formalmente, en espera de visado por Telefónica. |
| `2` | **Aprobado** | **Incluido** (`estado = 2`) | Presupuesto y diseño técnico aprobados por la jefatura de ingeniería, pendiente de emisión de obra formal. |
| `3` | **Rechazado** | Excluido | Propuesta técnica o económica desestimada por observaciones de diseño o costo inviable. |
| `4` | **Pendiente de Confirmación** | Excluido | Cotización devuelta para subsanación o ajustes menores solicitados por el área comercial. |
| `8` | **Cancelado** | Excluido | Solicitud anulada definitivamente por el cliente solicitante o por inviabilidad definitiva de red. |

### 2.4 Catálogo de Umbrales de Nivel de Servicio (SLA) en Días
Para la toma de decisiones gerenciales y análisis del campo `DIAS` generado en el reporte, se establecen los siguientes rangos de desempeño operacional:

| Rango de Días Transcurridos | Clasificación Operativa de SLA | Estado de Gestión | Acción Requerida por el Área Responsable |
|:---:|:---|:---|:---|
| `0 a 3 Días` | **En Plazo Óptimo** | Desempeño Conforme | Flujo regular de revisión técnica y presupuestal sin alertas de demora. |
| `4 a 7 Días` | **Alerta Preventiva** | Desempeño Regular | Notificación de seguimiento al evaluador técnico para evitar vencimiento de cotización. |
| `8 a 15 Días` | **Riesgo de Incumplimiento** | Desempeño Crítico | Escalamiento operativo al Jefe de Territorio e Ingeniería para priorización de visado. |
| `Mayor a 15 Días` | **SLA Excedido** | Incumplimiento Grave | Intervención inmediata de la jefatura para definir aprobación o descarte formal del requerimiento. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Transmisión en Flujo Continuo (Streaming)
El extractor opera como un servicio transaccional atómico y especializado de descarga de métricas temporales de cotización:

1. **Paso 1: Solicitud de Generación desde la Consola:**
   - El operador con privilegios accede a la consola de extracción o ejecuta el disparador del reporte invocando la ruta canónica `/generar_cotizacion_dias`.
   - La petición es recibida por el orquestador backend en el controlador general de extractores.

2. **Paso 2: Validación de Autenticación y Autorización:**
   - El sistema comprueba la existencia de la sesión activa del usuario solicitante.
   - Se valida que el perfil cuente con privilegios de extracción de información de Red Fija (`RN-GLO-002`).
   - Si la sesión no es válida o ha caducado, se aborta la operación y se redirige al inicio de sesión institucional.

3. **Paso 3: Inicialización de Cabeceras HTTP y Descriptor de Memoria:**
   - El controlador configura las cabeceras HTTP de respuesta indicando contenido binario no cacheable:
     * `Content-Type: application/octet-stream`
     * `Content-Transfer-Encoding: Binary`
     * `Content-Disposition: attachment; filename="cotizacion_dias.csv"`
   - Se abre el descriptor de salida directo de memoria (`php://output`) en modo escritura exclusiva, optimizando el consumo de memoria RAM del servidor.

4. **Paso 4: Consulta de Registros y Métricas Temporales:**
   - El orquestador ejecuta la consulta especializada hacia el repositorio maestro de cotizaciones (`planobra_cluster`).
   - Se recuperan las cotizaciones en estado pendiente de aprobación o aprobadas que carecen de Itemplan asignado.
   - Se calcula el lapso de días calendario transcurridos mediante la diferencia temporal entre la fecha formal de envío de la cotización y la marca de tiempo actual del sistema.

5. **Paso 5: Escritura de Cabecera y Transferencia Línea a Línea:**
   - Si el conjunto de datos contiene registros, se escribe inicialmente la línea de cabecera oficial con delimitador de tabulación:
     `CODIGO \t FECHA REGISTRO \t FECHA ENVIO COTIZACION \t DIAS`
   - Se recorre cada tupla recuperada del cursor de datos, sanitizando los textos a codificación normalizada y aplicando la función de delimitación tabular.
   - Cada línea formateada es enviada inmediatamente hacia el descriptor de salida sin almacenamiento intermedio en disco ni búferes sobredimensionados.

6. **Paso 6: Cierre del Canal y Registro de Auditoría Transaccional:**
   - Se cierra ordenadamente el descriptor de flujo de salida.
   - Se invoca la subrutina de auditoría del sistema para registrar el evento en la tabla `log_tracking`, documentando la fecha, hora, usuario operador y la acción `EXTRACTOR/COTIZACIÓN DÍAS.`.
   - Se finaliza la respuesta con estado de éxito operativo.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Privilegios Operativos "]
        A["🟢 Inicio: Solicitud de Extracción de Días de Cotización (/generar_cotizacion_dias)"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Operación y Redirigir a Pantalla de Acceso"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Configuración del Canal de Transmisión "]
        C -- "Sí" --> D["Configurar Cabeceras HTTP para Descarga de Archivo Binario"]
        D --> E["Abrir Descriptor de Salida Directo para Flujo Continuo"]
    end

    subgraph Subgrafo_Consulta [" FASE 3: Consulta Transaccional y Cálculo de Tiempos "]
        E --> F["Consultar Cotizaciones Pendientes o Aprobadas sin Itemplan Asignado"]
        F --> G{"¿Existen Registros de Cotizaciones para Procesar?"}
        G -- "No" --> WARN_VACIO["Cerrar Descriptor sin Filas de Detalle"]
        WARN_VACIO --> FASE_AUDIT["Registrar Evento de Extracción en Bitácora Institucional"]
    end

    subgraph Subgrafo_Escritura [" FASE 4: Escritura Tabular y Transmisión de Datos "]
        G -- "Sí" --> H["Escribir Cabecera Oficial Tabulada (CODIGO, FECHAS, DIAS)"]
        H --> I["Iterar Registros de Cotizaciones y Formatear Columnas"]
        I --> J["Transmitir Filas Delimitadas por Tabulaciones al Cliente"]
        J --> K["Cerrar Descriptor de Salida de Forma Ordenada"]
        K --> FASE_AUDIT
    end

    subgraph Subgrafo_Auditoria [" FASE 5: Cierre Operativo y Trazabilidad Transaccional "]
        FASE_AUDIT --> L["Persistir Registro de Trazabilidad EXTRACTOR/COTIZACIÓN DÍAS."]
        L --> M["🔴 Conclusión Exitosa: Descarga Completada de cotizacion_dias.csv"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Negocio / Ingeniero de Red
    participant Consola as Consola Web HubLean
    participant Orquestador as Orquestador de Extracción
    participant Modelo as Repositorio de Cotizaciones
    participant Auditoria as Servicio de Auditoría y Trazabilidad

    Gestor->>Consola: Solicita descarga de métricas de días de cotización
    Consola->>Orquestador: Invoca servicio de extracción (/generar_cotizacion_dias)
    Orquestador->>Orquestador: Valida sesión activa y credenciales de acceso
    alt Sesión expirada o permisos insuficientes
        Orquestador-->>Consola: Retorna código de error de autenticación
        Consola-->>Gestor: Despliega mensaje de bloqueo y solicita inicio de sesión
    else Acceso autorizado
        Orquestador->>Orquestador: Fija cabeceras binarias (cotizacion_dias.csv)
        Orquestador->>Orquestador: Inicializa descriptor de memoria para flujo continuo
        Orquestador->>Modelo: Consulta cotizaciones activas sin Itemplan y calcula días transcurridos
        Modelo-->>Orquestador: Retorna conjunto de datos (codigo_cluster, fechas, dias)
        opt Existen registros de cotizaciones
            Orquestador->>Orquestador: Escribe línea de cabeceras delimitada por tabulación
            loop Por cada cotización identificada
                Orquestador->>Orquestador: Aplica normalización de caracteres y concatena tabulaciones
                Orquestador-->>Consola: Transmite fragmento de datos en flujo continuo
            end
        end
        Orquestador->>Orquestador: Concluye transmisión y cierra descriptor de salida
        Orquestador->>Auditoria: Registra transacción institucional (EXTRACTOR/COTIZACIÓN DÍAS.)
        Auditoria-->>Orquestador: Confirma persistencia del registro de control
        Consola-->>Gestor: Entrega archivo cotizacion_dias.csv en la estación de trabajo
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio HTTP
El endpoint `/generar_cotizacion_dias` se implementa como un servicio atómico de descarga directa sin requerir el envío de formularios ni parámetros dinámicos por URL:

| Componente / Parámetro | Tipo de Parámetro | Método de Envío | Condición Operativa | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| **Ruta del Servicio** | Endpoint URL (`/generar_cotizacion_dias`) | `GET / POST` | Obligatorio | Punto de entrada unificado para iniciar la generación y descarga directa de métricas de cotización. |
| **Token de Sesión de Usuario** | Cabecera / Cookie de Sesión | Cabecera HTTP | Obligatorio | Valida la identidad institucional del operador y sus permisos asignados al extractor (`RN-GLO-001`). |

### 5.2 Estructura y Especificación de Columnas del Archivo CSV Generado
El archivo emitido `cotizacion_dias.csv` cuenta con delimitador de tabulación (`\t`) y contiene estrictamente las siguientes **4 columnas reales** verificadas en la lógica del código fuente de extracción:

| N° | Columna Oficial en Archivo CSV | Campo Origen en el Repositorio | Tipo de Dato | Definición Funcional y Significado de Negocio |
|:---:|---|---|---|---|
| **01** | `CODIGO` | `pc.codigo_cluster` | Alfanumérico (30) | Código identificador unívoco de la cotización agrupada por sector o racimo (*cluster*) en Red Fija. |
| **02** | `FECHA REGISTRO` | `pc.fecha_registro` | Fecha y Hora (`YYYY-MM-DD HH:MM:SS`) | Marca de tiempo que registra el momento exacto del alta inicial de la solicitud de cotización en el sistema. |
| **03** | `FECHA ENVIO COTIZACION` | `pc.fecha_envio_cotizacion` | Fecha y Hora (`YYYY-MM-DD HH:MM:SS`) | Fecha y hora en que la propuesta técnica y económica fue enviada formalmente para revisión técnica de la jefatura. |
| **04** | `DIAS` | `TIMESTAMPDIFF(DAY, pc.fecha_envio_cotizacion, NOW())` | Numérico Entero | Tiempo transcurrido en días calendario desde el envío formal de la cotización hasta el momento de consulta (métrica de SLA). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario ausente o caducada** | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Bloqueo de la descarga y redirección inmediata al portal de acceso | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| **Privilegios insuficientes para extracción** | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Denegación de acceso al recurso y registro de evento de seguridad | "No dispone de los privilegios requeridos para descargar reportes de cotización." |
| **Falla de conexión con repositorio de datos** | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la petición y emisión de estado de error | "Error interno al consultar las cotizaciones de red fija. Reintente en unos minutos." |
| **Ausencia de registros de cotizaciones en curso** | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo únicamente con la fila de cabeceras tabuladas | "No existen cotizaciones pendientes o aprobadas sin Itemplan para los criterios solicitados." |
| **Interrupción abrupta del flujo de descarga** | `MSG-FIJ-005` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre de descriptores de memoria y registro de advertencia operativa | "La conexión se interrumpió antes de completar la descarga del reporte." |
| **Falla en el registro de auditoría institucional** | `MSG-FIJ-006` | `AUDIT_LOG_FAILED` | Auditoría y Gobernanza | Registro del incidente en el log del servidor sin abortar la descarga | "Advertencia de auditoría: no se pudo registrar la traza del reporte de cotización." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Restricción Estricta por Roles:** La invocación de la ruta `/generar_cotizacion_dias` se reserva a los perfiles de ingeniería de territorio, gestores Sisego y auditores corporativos con acceso al módulo extractor (`Permiso ID: 28`) o bandeja de cotización (`Permiso ID: 182`).
- **Verificación Tokenizada:** En la arquitectura target y servicios desacoplados, cada petición es autorizada mediante tokens JWT con verificación de scopes correspondientes a Red Fija (`RN-GLO-002`).

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Operación de Lectura Pura (Read-Only):** La consulta principal no ejecuta bloqueos transaccionales de escritura sobre las tablas de cotizaciones, garantizando alta concurrencia sin degradar los procesos operativos de ingeniería.
- **Transmisión de Memoria Optimizada:** La escritura mediante el descriptor `php://output` transfiere directamente los bytes al cliente, reduciendo drásticamente la huella de memoria RAM en el servidor y evitando colapsos por sobrecarga.
- **Tiempos de Espera Controlados:** El servicio cuenta con directivas de temporización de conexión para evitar que consultas extensas mantengan hilos de base de datos abiertos indefinidamente.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro Obligatorio en Bitácora:** Cada descarga exitosa invoca imperativamente la inserción de una entrada en la tabla `log_tracking`, documentando:
  * Identificador de usuario autenticado.
  * Fecha y hora exacta de la solicitud.
  * Etiqueta formal de acción: `EXTRACTOR/COTIZACIÓN DÍAS.`.
  * Dirección IP y entorno de procedencia del operador.
- **Inmutabilidad de la Bitácora:** La bitácora transaccional es estrictamente de adición (*append-only*), sirviendo como evidencia probatoria ante auditorías de cumplimiento de niveles de servicio (SLA) y regulaciones del sector de telecomunicaciones.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Masiva de Tiempos y SLAs de Cotización por Días (HU-FIJ-283)
* **Propósito Operativo:** Proporcionar a la gerencia de ingeniería, gestores Sisego y líderes de territorio un servicio centralizado y automatizado para extraer las métricas de ciclo de vida de cotizaciones en días calendario, facilitando la detección proactiva de cuellos de botella y desviaciones de SLA en la etapa de preventa.
* **Criterios de Entrada:** Operador debidamente autenticado con privilegios asignados que solicita la ejecución del extractor a través de la ruta `/generar_cotizacion_dias`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar las credenciales de sesión activa del operador y verificar los permisos RBAC (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro `planobra_cluster` las cotizaciones que cumplan las condiciones operativas: estado pendiente de aprobación (`estado = 1`) o aprobado (`estado = 2`), y sin vinculación a un Itemplan formal (`itemplan IS NULL`) (`RN-FIJ-001`).
  - Calcular la antigüedad transcurrida en días calendario mediante la función de diferencia temporal respecto a la fecha actual (`RN-FIJ-004`).
  - Configurar las cabeceras HTTP de respuesta binaria con nombre de archivo `cotizacion_dias.csv`.
  - Escribir la cabecera canónica de 4 columnas delimitadas por tabulaciones (`CODIGO`, `FECHA REGISTRO`, `FECHA ENVIO COTIZACION`, `DIAS`).
  - Iterar el conjunto de resultados, normalizando los textos y emitiendo los datos en flujo continuo hacia el cliente.
  - Registrar el evento transaccional en la bitácora de trazabilidad `log_tracking` con la descripción `EXTRACTOR/COTIZACIÓN DÍAS.`.
* **Resultado y Efecto de Negocio:** Entrega inmediata del archivo `cotizacion_dias.csv` en la computadora del usuario con el inventario completo de cotizaciones activas y su cómputo de días transcurridos, listo para alimentar tableros de control y comités de operaciones.
* 📌 *Traza Legacy de Verificación:* Método `generar_cotizacion_dias()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getDiasCotizacion()` en `models/mf_extractor/m_extractor.php` y registrando bitácora con `logTrack('EXTRACTOR/COTIZACIÓN DÍAS.')`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Control de Gestión y Gobernanza Operativa:** El dataset extraído alimenta directamente los comités semanales de revisión de demanda y los paneles de control de eficiencia de diseño de Red Fija.
2. **Priorización de Asignación de Obras:** Las cotizaciones que registran días transcurridos superiores a 7 días son priorizadas por la jefatura para definir si proceden a emisión de Itemplan o son devueltas para recotización técnica.
3. **Evaluación de Desempeño de Contratas (EECC):** Permite medir los tiempos reales de respuesta de las empresas colaboradoras de diseño en la entrega y ajuste de propuestas técnicas de ingeniería.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación Exitosa del Reporte de Días de Cotización con Datos Existentes (Happy Path)
* **Dado que** un Gestor de Territorio o Sisegos con permisos válidos cuenta con sesión iniciada en la plataforma,
* **Cuando** invoca la generación del reporte accediendo a la ruta `/generar_cotizacion_dias`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `cotizacion_dias.csv` con cabecera oficial de 4 columnas tabuladas, entregando todas las cotizaciones pendientes o aprobadas sin Itemplan con sus respectivos días transcurridos calculados, y registra la acción en la bitácora de trazabilidad con la etiqueta `EXTRACTOR/COTIZACIÓN DÍAS.`.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/generar_cotizacion_dias` sin mantener una sesión activa o habiendo caducado su token de autenticación,
* **Cuando** el orquestador backend procesa la solicitud,
* **Entonces** el sistema interrumpe la ejecución, no emite ningún archivo de datos y redirige al usuario a la interfaz de inicio de sesión con el mensaje de control `MSG-FIJ-001`.

#### Escenario 3: Ejecución de la Extracción sin Registros Disponibles (Control de Consulta Vacía)
* **Dado que** en el repositorio maestro no existen cotizaciones en estado 1 o 2 sin Itemplan al momento de la consulta,
* **Cuando** el usuario autorizado ejecuta la descarga del reporte,
* **Entonces** el sistema emite el archivo `cotizacion_dias.csv` conteniendo exclusivamente la línea de cabeceras oficiales sin registros de datos, cierra la conexión de forma segura y completa el registro de auditoría institucional sin emitir fallas no controladas.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación y Alcance de Homologación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-29 | CoE Arquitectura & Desarrollo / Antigravity AI | Homologación integral Docs-as-Code conforme a SKILL.md: eliminación de secciones falsas de Itemplan dummy y visor GIS, adopción del frontmatter canónico con parent_epic `HL-133` y child_story `HU-FIJ-283`, estructuración rigurosa de 8 secciones, diagramas Mermaid con lenguaje 100% gerencial, especificación precisa de las 4 columnas reales emitidas por `generar_cotizacion_dias()`, matriz RACI con roles traducidos, matriz de excepciones con códigos `MSG-FIJ-XXX`, y criterios BDD INVEST completos. |
