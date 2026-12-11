---
version: "1.0.0"
status: "IN_REVIEW"
domain: "fija"
subdomain: "despliegue_fija"
flow_type: "extractor"
route: "/generar_excelItemMadreResumen"
legacy_trace:
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelItemMadreResumen"
  model: "models/mf_extractor/M_extractor.php"
jira_metadata:
  epic_key: "HL-133"
  parent_story: "HU-FIJ-067"
  child_stories:
    - "HU-FIJ-067"
related_terms:
  - "ITEMPLAN MADRE"
  - "ITEMPLAN HIJO"
  - "RESUMEN EJECUTIVO"
  - "ORDEN DE COMPRA"
  - "CONVENIO OBRAS PUBLICAS"
---

# Flujo de Proceso - Extractor CSV Itemplan Madre Resumen (`/generar_excelItemMadreResumen`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_ITEMPLAN_MADRE_RESUMEN`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generar_excelItemMadreResumen`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getItemplanMadreResumen`)  
> **Ruta Canónica:** `/generar_excelItemMadreResumen` | **Permiso DB Vinculado:** Extractor (`extrac` [Permiso DB: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-008`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operacional de extracción masiva y descarga continua en streaming del reporte ejecutivo consolidado de obras bajo esquema Itemplan Madre denominado `ItemplanMadre_resumen.csv`.

El servicio genera un tablero analítico integral de cada iniciativa matriz (`itemplan_madre`), cuantificando en tiempo real el total de obras hijas o derivadas agrupadas bajo su jerarquía (`countItemplans`), su denominación oficial, clasificación por proyecto y subproyecto, indicador de prioridad institucional, orden de compra asignada y situación contractual de la misma (con resolución dinámica de estados tales como Creación Solicitada, Orden de Compra Creada, Certificada o Anulada). De manera complementaria, integra la trazabilidad financiera y legal de convenios de obras públicas (`itemplan_madre_detalle_obras_publicas`), incluyendo cliente institucional, número de carta de solicitud, fecha formal de recepción, empresa colaboradora contratista responsable (`empresacolab`), costo final de mano de obra devengada, código oficial de certificación, factura comercial y estado de validación operativa, culminando con la auditoría de seguimiento institucional (`logTrack`).

### 1.2 Matriz RACI
La gobernanza del proceso de extracción del reporte de resumen ejecutivo de Itemplan Madre involucra los siguientes roles organizacionales y responsabilidades operativas:

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Invocación de Extracción de Itemplan Madre Resumen** | **A / R** | C | I | I | **S** |
| **2. Verificación de Permisos y Control de Sesión RBAC** | I | I | I | I | **A / R** |
| **3. Extracción Jerárquica y Consolidación de Convenios** | I | I | I | I | **A / R** |
| **4. Generación de Stream y Descarga de Archivo CSV** | **A / R** | I | I | I | **A / R** |
| **5. Auditoría de Trazabilidad en Bitácora y Registro de Log** | I | I | I | I | **A / R** |

* **R (Responsible):** Gestor de Obra ejecuta la extracción y analiza el consolidado de obras matrices; el Sistema Orquestador procesa la consulta agregada y genera la transferencia continua de datos.
* **A (Accountable):** Gestor de Obra responde por la consistencia de las métricas consolidadas, cantidades de obras derivadas y seguimiento de convenios de obra pública.
* **S (Support):** Sistema Orquestador HubLean provee el motor transaccional de agregación y entrega del archivo; Jefe de Obra EECC suministra aclaraciones técnicas sobre el avance de los planes hijos.
* **C (Consulted):** Validador PQT ante discrepancias en partidas, expedientes o certificaciones reportadas.
* **I (Informed):** Gestor VR y áreas de control financiero reciben información sobre obras agrupadas, órdenes de compra y facturación de convenios.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Criterios de Elegibilidad
Para que una obra matriz sea consolidada en el reporte ejecutivo de resumen, el registro debe satisfacer copulativamente las siguientes condiciones funcionales:

1. **Sesión Autenticada y Rol Autorizado:** El operador debe contar con una sesión institucional activa y el perfil con permisos de consulta y extracción de datos de Red Fija habilitados en el módulo Extractor (`extrac` [Permiso DB: 28]).
2. **Existencia de Registro en Maestro Itemplan Madre:** La obra debe existir en la entidad central `itemplan_madre` debidamente asociada a un estado del plan (`estadoplan`), un proyecto institucional (`proyecto`), un subproyecto (`subproyecto`) y una empresa colaboradora contratista (`empresacolab`).
3. **Agrupación Jerárquica de Obras Hijas:** La métrica de obras derivadas se computa mediante el conteo agrupado de registros en la tabla de obras (`planobra`) cuyo identificador de relación matriz satisfaga `po.itemPlanPE = i.itemplan_m`.
4. **Disponibilidad de Datos de Convenios:** En obras que tramiten convenios públicos o especiales, la información legal y contable es consumida desde el detalle específico de obras públicas (`itemplan_madre_detalle_obras_publicas`).
5. **Resolución de Posiciones Presupuestales PEP:** Si la iniciativa cuenta con orden de compra registrada, se correlacionan las posiciones presupuestales de inversión (`pep1`, `pep2`) registradas en la vista de solicitudes de creación atendidas.

### 2.2 Catálogo Maestro de Estados Operativos del Plan
El reporte refleja la situación operativa de la iniciativa matriz conforme al ciclo de vida formal homologado en el catálogo institucional:

| Código Estado Plan | Denominación Estado Operativo | Significado de Negocio y Regla Operativa |
|:---:|---|---|
| `1` | **Pre Registro** | Registro inicial de la obra madre previo a la asignación presupuestal. |
| `2` | **Diseño** | Fase técnica de ingeniería, elaboración de expedientes y dimensionamiento. |
| `3` | **En Obra** | Ejecución física de los tramos o verticales en campo por la contrata. |
| `4` | **Pre Liquidado** | Culminación física reportada por la empresa colaboradora pendiente de liquidación. |
| `5` | **Terminado** | Cierre de actividades operativas conforme en campo. |
| `6` | **Cancelado** | Desestimación formal de la iniciativa por razones técnicas o comerciales. |
| `19` | **En Licencia** | Tramitación de permisos municipales o servidumbres de paso. |
| `20` | **En Aprobación** | Validación de propuestas de obra y partidas por supervisión. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
Las obras derivadas agrupadas bajo la iniciativa matriz ejecutan actividades operativas especializadas que corresponden a las estaciones técnicas homologadas en la plataforma:

| ID Estación | Denominación de Estación | Descripción Funcional y Alcance Técnico |
|:---:|---|---|
| `1` | **Diseño** | Elaboración y aprobación del expediente técnico de ingeniería. |
| `2` | **Cursos** | Capacitaciones y habilitaciones técnicas operativas. |
| `3` | **Permisos** | Tramitología administrativa y autorizaciones municipales. |
| `5` | **Distribución** | Tendido e instalación de redes secundarias de dispersión. |
| `6` | **Alimentación** | Despliegue de cables troncales y enlaces primarios de fibra óptica. |

### 2.4 Estructura Canónica de Campos del Reporte Generado
El archivo `ItemplanMadre_resumen.csv` se emite bajo codificación binaria con delimitador de tabulación (`\t`) y contiene exactamente 21 columnas estructuradas de negocio:

| N° | Nombre de Columna Exportada | Origen Técnico / Atributo | Tipo de Dato | Significado de Negocio y Formato |
|:---:|---|---|:---:|---|
| 01 | `ITEMPLAN MADRE` | `i.itemplan_m` | Alfanumérico (13) | Código de identificación unívoco de la obra matriz. |
| 02 | `ESTADO ITEM. MADRE` | `ei.estadoPlanDesc` | Texto | Denominación formal del estado operativo de la obra matriz. |
| 03 | `CANT. HIJOS` | `COUNT(1) countItemplans` | Numérico Entero | Cantidad total de obras hijas asociadas a la obra madre. |
| 04 | `NOMBRE ITEM. MADRE` | `i.nombre` | Texto | Nombre descriptivo asignado a la iniciativa madre. |
| 05 | `PROYECTO` | `p.proyectoDesc` | Texto | Nombre del proyecto corporativo de Red Fija. |
| 06 | `SUBPROYECTO` | `s.subProyectoDesc` | Texto | Nombre del subproyecto o segmento de red correspondiente. |
| 07 | `PRIORIDAD` | `CASE WHEN i.idPrioridad = 1 THEN 'SI' ELSE 'NO' END` | Texto (SI/NO) | Indicador de alta prioridad operativa para atención preferencial. |
| 08 | `PEP1` | `v1.pep1` | Alfanumérico | Elemento del plan de estructura de proyecto nivel 1 (SAP). |
| 09 | `PEP2` | `v1.pep2` | Alfanumérico | Elemento del plan de estructura de proyecto nivel 2 (SAP). |
| 10 | `ORDEN DE COMPRA` | `i.orden_compra` | Alfanumérico | Número de orden de compra formal asignada a la obra madre. |
| 11 | `SITUACION.` | Subconsulta dinámica `estado_oc` | Texto | Estado consolidado de la orden de compra en su ciclo de vida. |
| 12 | `MONTO.` | `i.costo_mo_final` | Decimal (S/.) | Monto valorizado acumulado de mano de obra en Soles. |
| 13 | `# CERT.` | `i.codigo_certificacion` | Alfanumérico | Código institucional de certificación formal de la obra. |
| 14 | `EECC` | `e.empresaColabDesc` | Texto | Nombre de la Empresa Colaboradora (contratista ejecutora). |
| 15 | `ENCARGADO` | `de.nombre_cliente` | Texto | Nombre del cliente, promotor o entidad del convenio. |
| 16 | `# CARTA` | `de.numero_carta` | Alfanumérico | Número oficial de carta o expediente del convenio. |
| 17 | `FECHA RECEPCION` | `DATE_FORMAT(de.fecha_recepcion, '%d/%m/%Y/')` | Fecha (DD/MM/AAAA) | Fecha formal de recepción del documento o convenio. |
| 18 | `# FACTURA` | `de.num_factura_convenio` | Alfanumérico | Número de factura comercial emitida asociada al convenio. |
| 19 | `ESTADO FACTURA` | `de.estado_factura_convenio` | Texto | Estado administrativo de cobranza o registro de la factura. |
| 20 | `FECHA VALIDACION` | `MAX(ivm.fecha_registro)` | Fecha / Hora | Fecha de validación técnica registrada por supervisión. |
| 21 | `FECHA REGISTRO` | `de.fecha_registro` | Fecha | Marca temporal de registro transaccional en el módulo. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución del Servicio de Extracción
El procesamiento de la solicitud se ejecuta de forma síncrona en streaming continuo sin retención masiva en memoria del servidor:

1. **Paso 1 (Disparo de la Solicitud):** El operador hace clic en el enlace o botón identificado como `Item. Madre Resumen` en la consola central del módulo Extractor, enviando una petición HTTP GET hacia `/generar_excelItemMadreResumen`.
2. **Paso 2 (Validación de Sesión y Perfil):** El sistema verifica que la sesión del usuario permanezca vigente y que cuente con permisos asignados para extracción de datos operativos. Ante fallas de autenticación, se interrumpe el procesamiento.
3. **Paso 3 (Configuración de Cabeceras HTTP de Descarga):** El controlador emite las cabeceras binarias estándar hacia el navegador web del cliente:
   - `Content-Type: application/octet-stream`
   - `Content-Transfer-Encoding: Binary`
   - `Content-disposition: attachment; filename="ItemplanMadre_resumen.csv"`
4. **Paso 4 (Apertura del Buffer de Salida Directa):** Se abre el flujo de escritura directa a la salida estándar del protocolo mediante `fopen("php://output", 'w')`.
5. **Paso 5 (Consulta Agregada en Base de Datos):** El controlador ejecuta el método `getItemplanMadreResumen()` del modelo de extracción, el cual realiza una consulta agrupada por cada iniciativa matriz (`GROUP BY i.itemplan_m`), computando el recuento de obras hijas y cruzando los datos de orden de compra, convenio y validación técnica.
6. **Paso 6 (Escritura de Cabecera y Streaming de Filas):** Si el conjunto de resultados contiene registros:
   - Se escribe en el buffer la fila de encabezados con las 20 etiquetas canónicas separadas por tabuladores (`\t`).
   - Se recorre cada registro extrayendo las 20 variables de negocio, aplicando decodificación de caracteres para asegurar la compatibilidad de tildes y caracteres especiales en clientes de hoja de cálculo.
7. **Paso 7 (Cierre del Buffer y Registro de Auditoría):** Se cierra el descriptor del buffer (`fclose($outputBuffer)`) y se invoca el registro de trazabilidad institucional mediante `$this->logTrack('EXTRACTOR/ITEMPLAN MADRE - RESUMEN')`.
8. **Paso 8 (Finalización del Proceso):** Se retorna la confirmación de éxito con el archivo completamente descargado en la estación de trabajo del usuario.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Proceso de Extracción"]
        A["Acceso a Consola General Extractor"] --> B["Seleccionar Enlace de Descarga: Item. Madre Resumen"]
    end

    subgraph AUTORIZACION["Control de Sesión y Gobernanza"]
        B --> C{"¿Sesión de Usuario Activa?"}
        C -- "No" --> ERR_SES["Interrumpir Proceso y Exigir Autenticación"]
        C -- "Sí" --> D["Configurar Cabeceras Binarias y Archivo ItemplanMadre_resumen.csv"]
    end

    subgraph PROCESAMIENTO["Ejecución Transaccional de Datos"]
        D --> E["Abrir Descriptor de Stream a Salida Estándar"]
        E --> F["Consultar Consolidado Maestro de Obras Matrices y Planes Hijos"]
        F --> G{"¿Existen Iniciativas Madre Registradas?"}
        G -- "No" --> CLOSE_STREAM["Cerrar Descriptor de Salida"]
        G -- "Sí" --> WRITE_HDR["Escribir Cabecera Canónica con Tabuladores"]
        WRITE_HDR --> LOOP_ROWS["Iterar Tuplas de Obras Madre y Decodificar Caracteres"]
        LOOP_ROWS --> EMIT_STREAM["Transmitir Filas al Stream Continuo del Navegador"]
        EMIT_STREAM --> CLOSE_STREAM
    end

    subgraph AUDITORIA["Auditoría Institucional y Término"]
        CLOSE_STREAM --> LOG_AUDIT["Registrar Trazabilidad en Bitácora de Seguimiento"]
        LOG_AUDIT --> END_OK["Descarga Concluida en Equipo del Gestor"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Usuario
    participant Front as Consola Extractor BI
    participant Ctrl as Controlador de Extracción
    participant Model as Repositorio Maestro de Datos
    participant Log as Bitácora de Auditoría

    Gestor->>Front: 1. Hace clic en enlace "Item. Madre Resumen"
    Front->>Ctrl: 2. Transmite solicitud de descarga (/generar_excelItemMadreResumen)
    Ctrl->>Ctrl: 3. Valida sesión activa y credenciales de acceso
    Ctrl->>Ctrl: 4. Configura cabeceras binarias y nombre de archivo ItemplanMadre_resumen.csv
    Ctrl->>Ctrl: 5. Abre buffer de escritura en streaming
    Ctrl->>Model: 6. Invoca consulta de obras madre agrupadas con recuento de hijos
    Model-->>Ctrl: 7. Retorna conjunto de registros consolidados
    Ctrl->>Ctrl: 8. Escribe fila de cabeceras canónicas delimitada por tabulación
    loop Por cada registro consolidado
        Ctrl->>Ctrl: 9. Decodifica caracteres especiales y escribe tupla en buffer
    end
    Ctrl->>Ctrl: 10. Cierra buffer de transmisión
    Ctrl->>Log: 11. Registra evento de extracción en log de auditoría
    Ctrl-->>Front: 12. Entrega flujo de datos completado
    Front-->>Gestor: 13. Presenta archivo ItemplanMadre_resumen.csv en descargas
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Enlace de Disparo en la Consola Operativa
El disparador del reporte se encuentra ubicado en la grilla principal del módulo Extractor (`v_extractor.php`):

| Componente UI | Tipo Funcional | Ubicación en Pantalla | Comportamiento y Validación |
|---|---|---|---|
| `lnk_item_madre_resumen` | Enlace / Botón de Descarga | Fila de opciones de descarga, columna `ITEMPLAN MADRE - RESUMEN` | Inicia la descarga directa del archivo `ItemplanMadre_resumen.csv` mediante petición síncrona GET al endpoint `/generar_excelItemMadreResumen`. |
| `icon_download_resumen` | Imagen / Icono de Acción | Dentro de la celda de la tabla de reportes | Representación visual que identifica la disponibilidad del reporte operativo de obras madre. |

### 5.2 Estructura de Salida del Archivo CSV
El archivo resultante se estructura con cabecera fija y codificación compatible con herramientas de análisis de datos:

| Atributo de Salida | Especificación Técnica y Funcional |
|---|---|
| **Nombre de Archivo** | `ItemplanMadre_resumen.csv` |
| **Formato de Archivo** | Valores separados por tabulación (`TSV` emitido con extensión `.csv`) |
| **Codificación de Texto** | Decodificación de caracteres especiales ANSI/UTF-8 para visualización de tildes y caracteres en español |
| **Separador de Columnas** | Carácter de tabulación (`\t`) |
| **Salto de Línea** | Salto de línea estándar de sistema (`\n`) |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Petición sin sesión activa o con credenciales expiradas | `MSG-FIJ-001` | `EXIT_ERROR / HTTP 401` | Operaciones y Despliegue Fija | Interrumpe la ejecución del script y redirige a la pantalla de autenticación. | "Su sesión ha expirado, ingrese nuevamente." |
| Falla imprevista durante la apertura de stream o volcado de datos | `MSG-FIJ-003` | `EXIT_ERROR / Exception` | Tecnología e Infraestructura TI | Captura la excepción en bloque controlado y registra el fallo interno. | "Error interno, al crear archivo" |
| Extracción ejecutada sin iniciativas madre registradas en la base | `MSG-FIJ-005` | `EXIT_SUCCESS / Vacio` | Operaciones y Despliegue Fija | Emite el archivo CSV conteniendo únicamente la cabecera sin filas de datos. | "No se encontraron registros de Itemplan Madre disponibles para exportación." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de extracción de datos sensibles o financieros debe registrar de forma inmutable el usuario, la estampa de tiempo y la ruta invocada en la bitácora institucional mediante `logTrack`.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede invocar endpoints de extracción o generación de archivos si no cuenta con una sesión autenticada y tokens válidos en la plataforma.
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda obra reportada debe existir en la entidad central con un identificador de 13 dígitos y asociarse a un estado operativo válido en el catálogo maestro.
* **RN-FIJ-008 (Jerarquía de Itemplan Madre e Itemplans Hijas en Red Fija):** Las iniciativas complejas, de crecimiento vertical o convenios públicos se estructuran mediante una relación jerárquica obligatoria donde el Itemplan Madre centraliza el expediente y las obras derivadas ejecutan los tramos físicos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Resumen Ejecutivo de Itemplan Madre (HU-FIJ-067)
* **Propósito Operativo:** Proveer a los gestores de obra, coordinadores de proyectos y analistas de convenios una herramienta de extracción masiva y consolidación en tiempo real de todas las iniciativas Itemplan Madre de Red Fija, totalizando la cantidad de obras derivadas agrupadas, su situación contractual de orden de compra, montos valorizados y datos de convenios de obras públicas.
* **Criterios de Entrada:** Invocación del servicio `/generar_excelItemMadreResumen` por un operador con sesión activa y permisos asignados en la consola de extracción.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar la existencia de sesión activa del operador en la plataforma (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro las obras matrices registradas en `itemplan_madre`, cruzando con `estadoplan`, `proyecto`, `subproyecto` y `empresacolab` (`RN-FIJ-001`).
  - Realizar la vinculación izquierda con las obras derivadas (`planobra`) mediante `po.itemPlanPE = i.itemplan_m` y computar el número total de planes hijos agrupados (`COUNT(1)` agrupado por `i.itemplan_m`) conforme a la jerarquía de red fija (`RN-FIJ-008`).
  - Evaluar dinámicamente el estado consolidado de la orden de compra asociada mediante subconsulta sobre `itemplan_madre_solicitud_orden_compra`.
  - Cruzar con el detalle de convenios de obras públicas (`itemplan_madre_detalle_obras_publicas`) para extraer el cliente, número de carta, fecha de recepción y factura de convenio.
  - Formatear la fecha formal de recepción a formato legible `DD/MM/AAAA`.
  - Configurar las cabeceras HTTP binarias para la descarga de `ItemplanMadre_resumen.csv`.
  - Escribir la cabecera canónica de 20 columnas con delimitadores de tabulación y recorrer el arreglo de datos decodificando caracteres especiales.
  - Registrar el evento de trazabilidad institucional mediante `$this->logTrack('EXTRACTOR/ITEMPLAN MADRE - RESUMEN')`.
  - Concluir la transmisión liberando los recursos de memoria.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `ItemplanMadre_resumen.csv` en la estación de trabajo del gestor con las métricas cuantitativas, operativas y contractuales consolidadas de las iniciativas madre.
* 📌 *Traza Legacy de Verificación:* Método `generar_excelItemMadreResumen()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getItemplanMadreResumen()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Monitoreo y Control de Proyectos Especiales:** El indicador de cantidad de hijos permite a la jefatura de proyectos supervisar el avance de las redes derivadas asociadas a proyectos de infraestructura y convenios.
- **Gestión Legal y Administrativa de Convenios:** Los datos de número de carta, cliente institucional y facturas de convenio respaldan las auditorías de cumplimiento contractual ante municipalidades y entidades públicas.
- **Seguimiento Presupuestal y Financiero:** Facilita el cruce entre los montos de mano de obra reportados y las posiciones PEP registradas en los sistemas de gestión financiera.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Resumen Ejecutivo de Itemplan Madre (Happy Path)
- **Dado que** un Gestor de Obra se encuentra autenticado con perfil autorizado en la plataforma,
- **Cuando** hace clic en la opción de descarga de `Item. Madre Resumen` en la consola central invocando `/generar_excelItemMadreResumen`,
- **Entonces** el sistema configura las cabeceras HTTP binarias para la entrega del archivo `ItemplanMadre_resumen.csv`,
- **Y** ejecuta la consulta consolidada de iniciativas madre con el conteo de obras derivadas y convenios públicos asociados,
- **Y** escribe la cabecera canónica de 20 columnas delimitada por tabulaciones,
- **Y** transmite continuamente las tuplas formateadas y decodificadas al navegador del usuario,
- **Y** registra el evento en la bitácora de auditoría institucional (`logTrack`), completando la descarga con estado exitoso.

#### Escenario 2: Intento de Acceso sin Autenticación o Sesión Expirada (Excepción)
- **Dado que** un usuario no ha iniciado sesión o su tiempo de sesión ha concluido,
- **Cuando** intenta acceder a la ruta `/generar_excelItemMadreResumen`,
- **Entonces** el sistema deniega el acceso conforme a las políticas de seguridad (`RN-GLO-001`),
- **Y** redirige al usuario a la pantalla de ingreso mostrando el mensaje informativo correspondiente (`MSG-FIJ-001`).

#### Escenario 3: Ejecución de Extracción sin Iniciativas Registradas (Control de Vacío)
- **Dado que** un usuario autorizado ejecuta la extracción y no se encuentran obras madre que satisfagan la consulta,
- **Cuando** el modelo finaliza la consulta sin retornar filas,
- **Entonces** el sistema entrega el archivo conteniendo únicamente los títulos de cabecera canónicos,
- **Y** finaliza la descarga de forma ordenada registrando la operación en la bitácora institucional (`MSG-FIJ-005`).
