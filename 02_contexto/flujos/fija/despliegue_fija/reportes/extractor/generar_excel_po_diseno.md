---
title: "Flujo de Proceso - Generar Excel Plan de Obra Diseño"
flow_id: "FL-FIJ-RT-REPORTE_PO_DISENO"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-03"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-068"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/excelplanD"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelPDiseno"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Generar Excel Plan de Obra Diseño (`/excelplanD`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_PO_DISENO`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generar_excelPDiseno`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getPlanObraExtracReporte`)  
> **Ruta Canónica:** `/excelplanD` | **Permiso DB Vinculado:** Extractor de Datos (Permiso 28: `extrac`)  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-068` (Generación y Descarga de Reporte Plan de Obra con Adjudicación y Liquidación de Diseño)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operativo de negocio correspondiente a la extracción masiva y generación en streaming de la hoja de cálculo de auditoría de obras en fase de diseño (`PlanObraDiseno.xls`), consolidada a través de la ruta `/excelplanD`.

Este reporte especializado vincula las obras de Red Fija con su ciclo de ingeniería técnica: extrae el estado del plan de obra, la central telefónica y jefatura geográfica, la empresa colaboradora asignada, los hitos de adjudicación de diseño (`pre_diseno`), el usuario responsable de la adjudicación, la fecha de atención prevista, la liquidación efectiva del diseño con su usuario ejecutor, y la trazabilidad integral de la primera solicitud de trabajo (PTR) aprobada en el sistema web unificado, asegurando un control riguroso de tiempos de ciclo y cumplimiento de acuerdos de nivel de servicio (SLA).

### 1.2 Matriz RACI
La gobernanza del proceso de extracción de Plan de Obra Diseño involucra los siguientes roles y responsabilidades operativas:

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Filtro de Obras** | **A / R** | C | I | I | **S** |
| **2. Verificación de Permisos y Control de Sesión** | I | I | I | I | **A / R** |
| **3. Extracción de Hitos de Adjudicación y Liquidación** | I | I | I | I | **A / R** |
| **4. Generación de Hoja de Cálculo Excel (.xls)** | **A / R** | I | I | I | **A / R** |
| **5. Auditoría de Trazabilidad y Cumplimiento de Diseño** | **A / R** | **S** | C | **S** | I |

* **R (Responsible):** Gestor de Obra ejecuta la consulta y lidera la revisión operativa; HubLean procesa la extracción y genera el flujo de datos.
* **A (Accountable):** Gestor de Obra responde ante gerencia por la supervisión de los plazos de entrega de diseño y asignación de contratas.
* **S (Support):** HubLean provee la infraestructura y motor de consulta; Jefe de Obra EECC y Gestor VR brindan sustento ante desviaciones de liquidación o solicitudes de material.
* **C (Consulted):** Validador PQT consultado ante dudas sobre paquetizado de partidas de ingeniería.
* **I (Informed):** Roles informados de los resultados consolidados de obras en diseño.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Válida:** El usuario debe disponer de una sesión activa en la plataforma HubLean / PlanObra 2.0 con credenciales vigentes (`RN-GLO-002`).
2. **Rol y Permisos Autorizados:** El operador debe tener asignado el permiso de Extractor de Datos (Permiso 28: `extrac`).
3. **Existencia de Obras en Proceso de Diseño:** Deben existir planes de obra registrados en la tabla principal de obras con eventos asociados en el módulo de prediseño o log de auditoría inicial (`RN-FIJ-001`).
4. **Asignación de Empresa Colaboradora:** La obra debe contar con empresa colaboradora asignada para la estación técnica de diseño o corresponder a proyectos de Crecimiento Vertical Residencial [Subproyecto 97] o Megaproyecto FTTH [Subproyecto 146] con contrata designada.

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción recopila y clasifica las obras en sus distintos estados de avance operativo:

| ID Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Registro preliminar de obra pendiente de adjudicación formal de ingeniería. |
| 02 | `Diseño` | Etapa activa de levantamiento de información y dimensionamiento de red en campo. |
| 03 | `En Obra` | Ejecución física de tendido e infraestructura civil aprobada. |
| 04 | `Terminado` | Conclusión de actividades operativas reportada por la contratista. |
| 05 | `Cerrado` | Liquidación administrativa, contable y financiera definitiva. |
| 06 | `Cancelado` | Obra anulada sin ejecución de actividades ni devengo de costos. |
| 07 | `Diseño Ejecutado` | Expediente técnico de ingeniería finalizado y validado formalmente. |
| 08 | `Pre Registro` | Registro preliminar de obra en fase de evaluación de viabilidad. |
| 09 | `Pre Liquidado` | Obra con verificación técnica aprobada pendiente de emisión de actas. |
| 10 | `Trunco` | Obra paralizada o suspendida por factores externos o licencias municipales. |
| 11 | `Diseño Parcial` | Formulación parcial de entregables técnicos de ingeniería. |
| 19 | `En Licencia` | Tramitación de permisos de interferencia de vías ante entidades públicas. |
| 20 | `En Aprobación` | Evaluación técnica y económica del presupuesto de obra ante Telefónica. |
| 21 | `En Verificación` | Auditoría de calidad e inspección de tendido en campo. |
| 22 | `En Certificación` | Emisión y circuito de firma digital de actas de liquidación. |
| 23 | `Certificado` | Certificación final emitida y remitida para generación de orden de compra. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las obras de Red Fija se estructuran operativamente en 28 estaciones técnicas homologadas:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas ópticas y memorias descriptivas. |
| 02 | `COAXIAL` | Tendido, conectorización y acondicionamiento de red coaxial HFC. |
| 03 | `OC COAXIAL` | Obra civil asociada a red coaxial (canalizaciones y cámaras). |
| 04 | `FUENTE` | Instalación y puesta en marcha de fuentes de poder para HFC. |
| 05 | `FO` | Tendido, fusionado y empalmes de cables de fibra óptica. |
| 06 | `OC FO` | Obra civil para tendido de fibra óptica (zanjas, ductos y cámaras). |
| 07 | `ENERGIA` | Tableros eléctricos, grupos electrógenos y respaldos de energía. |
| 08 | `MULTIPAR` | Red tradicional de cables de cobre de pares simétricos. |
| 09 | `INST. TROBA` | Montaje físico de nodos ópticos receptores (Trobas HFC). |
| 10 | `INTEGRACION TROBA` | Calibración de niveles de radiofrecuencia e integración a cabecera. |
| 11 | `PIN` | Instalaciones en Planta Interna (salas de MDF, racks y repartidores). |
| 12 | `PART. OPTICA` | Instalación de divisores ópticos pasivos (Splitters) en cajas terminales. |
| 13 | `UM` | Actividades en última milla para altas y acometidas a usuarios finales. |
| 14 | `AT. CLIENTE` | Adecuaciones de infraestructura de red en inmuebles corporativos. |
| 15 | `FO_ALIM` | Tendido de cables troncales ópticos de alimentación principal. |
| 16 | `FO_DIST` | Redes de distribución de fibra hacia terminales de acceso óptico. |
| 17 | `ODF` | Bastidores de interconexión y ordenamiento de jumpers ópticos. |
| 18 | `RETIRO_CABLE` | Desmonte y recuperación de cables obsoletos en desuso. |
| 19 | `RUTA FO` | Canalización y tendido de enlaces ópticos de larga distancia. |
| 20 | `LICENCIA` | Gestión de autorizaciones municipales para uso de vía pública. |
| 21 | `ADICIONALES_EXTRA` | Trabajos complementarios no previstos en el catálogo base. |
| 22 | `MANTENIMIENTO` | Reparaciones correctivas y preventivas sobre la red de acceso. |
| 23 | `RUTA COAX` | Tendido de troncales coaxiales de interconexión geográfica. |
| 24 | `TRANSPORTE` | Nodos de red dorsal y equipamiento de alta capacidad. |
| 25 | `POSTE` | Habilitación, plantado, aplomado y rotulación de postes de soporte. |
| 26 | `INFRAESTRUCTURA` | Obras civiles de envergadura, cruces especiales y galerías de paso. |
| 27 | `SIN TAPA` | Regularización y reposición de buzones y cámaras desprotegidas. |
| 28 | `TAPA DAÑADA` | Reparación o recambio de tapas deterioradas en cámaras subterráneas. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Generación de Hoja Excel (Única Modalidad Operativa)
La operativa de extracción de Plan de Obra con Adjudicación y Liquidación de Diseño se realiza mediante un proceso centralizado de generación en streaming hacia el cliente:

1. **Paso 1 (Invocación del Servicio de Extracción):** El usuario gestor de obra selecciona la opción de exportación de Plan de Obra Diseño desde la consola de extracción o enlace parametrizado, ejecutando la solicitud hacia la ruta `/excelplanD`.
2. **Paso 2 (Validación de Seguridad y Autenticación):** El orquestador backend verifica la sesión activa del usuario y valida que cuente con el permiso de Extractor de Datos (Permiso 28: `extrac`).
3. **Paso 3 (Consulta de Obras y Trazabilidad de Ingeniería):**
   - El modelo de datos ejecuta la consolidación de obras registradas en estado de Pre Diseño [ID 1] cruzadas con el log de ingreso de obra.
   - En paralelo, une las obras que presentan registros formales en prediseño (`pre_diseno`), obteniendo las fechas de adjudicación, usuarios adjudicadores, fechas previstas de atención, fechas de ejecución y usuarios liquidadores.
   - Resuelve la empresa colaboradora según las reglas de negocio: para proyectos de Crecimiento Vertical Residencial [Subproyecto 97] o Megaproyecto FTTH [Subproyecto 146] toma la contratista asignada a la central, mientras que para el resto de proyectos asigna la contrata de diseño formal.
   - Realiza el enlace con las órdenes de trabajo de detalle de plan asociadas a las áreas de ingeniería y diseño, correlacionando la primera solicitud de trabajo (PTR) aprobada cronológicamente.
4. **Paso 4 (Inicialización del Libro de Cálculo):**
   - El controlador inicializa la librería de generación de hojas de cálculo (PHPExcel).
   - Se fija la hoja activa con el título oficial `'PlanObra'`.
   - Se escribe la fila de cabecera con formato en negrita (fuente Calibri) para las 22 columnas oficiales del reporte.
5. **Paso 5 (Poblado de Datos y Normalización de Estaciones):**
   - Se itera el conjunto de obras obtenidas, traduciendo el código de estación de diseño técnica: si corresponde a estación Coaxial [ID 2] se escribe `'COAXIAL'`, si corresponde a estación Fibra Óptica [ID 5] se escribe `'FO'`, y para otras estaciones se consigna vacío.
   - Se formatean los hitos temporales a formato de fecha (`DD/MM/YYYY`) o truncado a 10 posiciones en el caso de marcas de tiempo extendidas.
6. **Paso 6 (Transmisión y Descarga del Archivo):**
   - Se fijan las cabeceras HTTP de respuesta: `Content-Type: application/vnd.ms-excel` y `Content-Disposition: attachment;filename="PlanObraDiseno.xls"`.
   - Se transfiere el archivo binario hacia el navegador del operador para su guardado inmediato.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Permisos "]
        A["🟢 Inicio: Solicitud de Reporte Plan de Obra Diseño (/excelplanD)"] --> B["Verificar Credenciales de Sesión y Rol Operativo"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Acceso y Redirigir a Inicio de Sesión"]
    end

    subgraph Subgrafo_Consulta [" FASE 2: Consolidación de Datos de Obra e Ingeniería "]
        C -- "Sí" --> D["Consultar Obras en Estado Pre Diseño y Prediseño Activo"]
        D --> E["Resolver Asignación de Contratista de Diseño y Central Telefónica"]
        E --> F["Vincular Primera Solicitud de Trabajo PTR Aprobada en Sistema"]
        F --> G{"¿Existen Registros de Obras en Diseño?"}
        G -- "No" --> WARN_EMPTY["Emitir Notificación de Ausencia de Datos"]
        WARN_EMPTY --> END_EMPTY["🔴 Conclusión sin Registros"]
    end

    subgraph Subgrafo_Construccion [" FASE 3: Generación de Libro de Cálculo Excel "]
        G -- "Sí" --> H["Inicializar Hoja de Cálculo con Título 'PlanObra'"]
        H --> I["Escribir Cabecera Estilizada de 22 Columnas Oficiales"]
        I --> J["Iterar Registros y Traducir Estaciones Técnicas (COAXIAL / FO)"]
        J --> K["Formatear Marcas de Tiempo de Adjudicación y Liquidación"]
    end

    subgraph Subgrafo_Descarga [" FASE 4: Transmisión y Descarga al Usuario "]
        K --> L["Configurar Cabeceras HTTP de Archivo Adjunto PlanObraDiseno.xls"]
        L --> M["Transmitir Flujo Binario hacia la Consola del Operador"]
        M --> END_OK["🟢 Descarga Exitosa de Reporte PlanObraDiseno.xls"]
    end
```

### 4.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra
    participant Front as Consola Web HubLean
    participant Ctrl as Controlador de Extracción
    participant Repo as Repositorio de Datos de Obra
    participant ExcelLib as Motor de Generación Excel

    Gestor->>Front: 1. Solicita exportación de Plan de Obra Diseño
    Front->>Ctrl: 2. Petición de generación de reporte (/excelplanD)
    Ctrl->>Ctrl: 3. Valida credenciales de sesión activa y Permiso 28
    Ctrl->>Repo: 4. Solicita obras con hitos de diseño, contratistas y PTR
    Repo-->>Ctrl: 5. Retorna conjunto consolidado de registros de ingeniería
    alt Existen Registros de Obra
        Ctrl->>ExcelLib: 6. Inicializa libro de trabajo y pestaña 'PlanObra'
        Ctrl->>ExcelLib: 7. Configura estilos y cabecera de 22 columnas
        loop Por cada obra consolidada
            Ctrl->>ExcelLib: 8. Inserta fila con traducción semántica de estación y fechas
        end
        ExcelLib-->>Ctrl: 9. Entrega flujo binario de libro de cálculo
        Ctrl->>Front: 10. Emite cabeceras de descarga (PlanObraDiseno.xls)
        Front-->>Gestor: 11. Descarga automática del reporte en el navegador
    else Sin Obras Disponibles
        Ctrl-->>Front: 12. Retorna respuesta sin contenido de datos
        Front-->>Gestor: 13. Notifica que no hay registros para el reporte
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/excelplanD` funciona como un servicio de extracción consolidada que procesa la petición de descarga directa sin requerir parámetros obligatorios en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /excelplanD` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación y descarga de la hoja de cálculo `PlanObraDiseno.xls`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida la identidad y privilegios del usuario para la extracción de datos (`RN-GLO-002`). |

### 5.2 Estructura y Especificación de Columnas de la Hoja de Cálculo Generada
El reporte generado en la pestaña `'PlanObra'` contiene exactamente las 22 columnas oficiales definidas en la lógica del controlador:

| N° | Columna en Hoja Excel | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `tbMaestra.itemplan` | Alfanumérico (13) | Código identificador único de la obra en Red Fija (`RN-FIJ-001`). |
| 02 | `PROYECTO` | `tbMaestra.proyectoDesc` | Texto (100) | Denominación del proyecto macro al que pertenece la obra. |
| 03 | `SUBPROYECTO` | `tbMaestra.subProyectoDesc` | Texto (100) | Subproyecto específico de infraestructura asignado a la obra. |
| 04 | `INDICADOR` | `tbMaestra.indicador` | Alfanumérico (50) | Código de requerimiento comercial o identificador de red externa. |
| 05 | `ESTADO PLAN` | `tbMaestra.estadoPlandesc` | Texto (50) | Estado operativo actual en el ciclo de vida del plan de obra. |
| 06 | `MDF` | `tbMaestra.codigo` | Alfanumérico (10) | Código identificador del nodo distribuidor principal o central. |
| 07 | `CENTRAL` | `tbMaestra.tipoCentralDesc` | Texto (50) | Tipo o nombre descriptivo de la central de telecomunicaciones. |
| 08 | `JEFATURA` | `tbMaestra.jefatura` | Texto (50) | Jefatura zonal responsable de la supervisión de la obra. |
| 09 | `REGION` | `tbMaestra.region` | Texto (30) | Región geográfica de despliegue (Lima o Provincias). |
| 10 | `EMPRESA COLABORADORA` | `tbMaestra.empresaColabDesc` | Texto (100) | Contratista asignada para la ejecución o diseño de la obra. |
| 11 | `FECHA CREACION ITEMPLAN` | `tbMaestra.fecha_registro` | Fecha (`DD/MM/YYYY`) | Fecha en que fue dado de alta el Itemplan en el sistema. |
| 12 | `FECHA PREVISTA EJECUCION` | `tbMaestra.fechaPrevEjec` | Fecha (`DD/MM/YYYY`) | Fecha objetivo estimada para la culminación integral de la obra. |
| 13 | `ESTACION DISENO` | Evaluación `tbMaestra.idEstacion` | Texto (10) | Estación técnica de ingeniería (`'COAXIAL'`, `'FO'` o vacío). |
| 14 | `FECHA ADJUDICACION DISENO` | `tbMaestra.fecha_adjudicacion` | Fecha (`DD/MM/YYYY`) | Fecha en que se asignó formalmente el diseño a la empresa colaboradora. |
| 15 | `USUARIO QUE ADJUDICO DISENO` | `tbMaestra.usuario_adjudicacion` | Texto (50) | Identificador del usuario que efectuó la adjudicación del diseño. |
| 16 | `FECHA PREVIA DISENO` | `tbMaestra.fecha_prevista_atencion` | Fecha (`DD/MM/YYYY`) | Plazo límite comprometido para la entrega del expediente de diseño. |
| 17 | `FECHA LIQUIDACION DISENO` | `tbMaestra.fecha_ejecucion` | Fecha (`DD/MM/YYYY`) | Fecha en que la contratista completó y liquidó el diseño técnico. |
| 18 | `USUARIO QUE LIQUIDO DISENO` | `tbMaestra.usuario_ejecucion` | Texto (50) | Identificador del usuario que registró la liquidación del diseño. |
| 19 | `PTR` | `wu.ptr` | Alfanumérico (25) | Código de la primera solicitud de trabajo de diseño asociada. |
| 20 | `FECHA CREACION PTR` | `wu.f_creac_prop` | Fecha (`DD/MM/YYYY`) | Fecha de formulación y creación de la propuesta de PTR. |
| 21 | `FECHA ASIGNA PTR A ITEMPLAN` | `dp.fec_registro` | Fecha (`DD/MM/YYYY`) | Fecha en que la PTR fue vinculada al detalle de plan de la obra. |
| 22 | `FECHA PRIMERA PTR APROB` | `wu.f_aprob` | Fecha (`DD/MM/YYYY`) | Fecha de aprobación formal de la primera PTR de diseño. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección a la pantalla de autenticación de usuarios | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de evento en bitácora | "No dispone de los permisos requeridos para generar reportes de órdenes de compra." |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | "Error interno al procesar el reporte de detalle de materiales. Reintente en unos minutos." |
| No se encontraron obras con hitos de diseño | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de hoja sin filas de datos con cabecera configurada | "No existen registros de órdenes de materiales disponibles para los criterios solicitados." |
| Interrupción de conexión durante la transmisión | `MSG-FIJ-005` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre de socket y registro de advertencia en logs de auditoría | "La conexión se interrumpió durante la descarga del archivo. Vuelva a iniciar la operación." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Control de Acceso Basado en Roles:** La ejecución de la ruta `/excelplanD` está estrictamente restringida a usuarios que posean asignado el permiso de Extractor de Datos (Permiso 28: `extrac`).
- **Validación de Identidad:** Toda solicitud requiere la verificación del token de sesión JWT contra el servicio de autenticación corporativo, garantizando la trazabilidad del operador que emite la consulta (`RN-GLO-002`).

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Operación de Solo Lectura:** El flujo de generación de reporte no modifica estados de obras ni altera registros en la base de datos; opera con nivel de aislamiento de lectura no bloqueante.
- **Optimización de Memoria:** La generación de la hoja de cálculo se realiza consolidando las obras en memoria mediante buffers optimizados para streaming directo hacia la conexión del cliente.
- **Control de Tiempos de Ejecución:** La consulta de consolidación dispone de límites temporales para prevenir bloqueos de concurrencia durante períodos de alta carga transaccional.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro de Eventos:** Se audita la fecha, hora, identificador de usuario y dirección IP del operador que solicita la generación de reportes gerenciales de diseño.
- **Monitoreo de Extracciones:** Toda descarga completada o interrumpida genera registros en los componentes de observabilidad y auditoría de la plataforma.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Generación de Reporte Plan de Obra Diseño (HU-FIJ-068)
* **Propósito Operativo:** Proveer a los analistas, supervisores y gestores de obra una herramienta automatizada y confiable para extraer la relación consolidada de obras de Red Fija con sus hitos críticos de ingeniería técnica (adjudicación, plazos previstos, liquidación y aprobación de primera PTR), facilitando la auditoría de plazos de diseño y el control de contratas.
* **Criterios de Entrada:** Invocación del servicio `/excelplanD` por parte de un usuario con sesión activa y permiso de Extractor de Datos habilitado.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-002`).
  - Consultar en el repositorio maestro las obras registradas con estado de diseño activo o prediseño formal (`RN-FIJ-001`).
  - Determinar la empresa colaboradora según el subproyecto y la central telefónica asignada.
  - Correlacionar la primera PTR aprobada cronológicamente en el sistema web unificado.
  - Inicializar la hoja de cálculo con título `'PlanObra'` y escribir la cabecera estilizada de 22 columnas.
  - Poblar las tuplas de datos aplicando la traducción semántica de estaciones técnicas (Coaxial [ID 2] $\rightarrow$ `'COAXIAL'`, Fibra Óptica [ID 5] $\rightarrow$ `'FO'`).
  - Configurar las cabeceras HTTP de respuesta y transmitir el archivo `PlanObraDiseno.xls`.
* **Resultado y Efecto de Negocio:** Entrega inmediata y descarga en el equipo del usuario del archivo Excel `PlanObraDiseno.xls` conteniendo el detalle estandarizado de 22 columnas de auditoría de obras en diseño.
* 📌 *Traza Legacy de Verificación:* Método `generar_excelPDiseno()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getPlanObraExtracReporte()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Supervisión de Plazos de Ingeniería:** Los datos del reporte permiten auditar la brecha temporal entre la fecha de adjudicación y la fecha efectiva de liquidación del diseño técnico.
- **Control de Asignación de Contratistas:** Permite verificar la correcta distribución de obras entre empresas colaboradoras según los acuerdos de adjudicación zonal.
- **Seguimiento Presupuestal y Emisión de PO:** La aprobación de la primera PTR registrada en el reporte constituye el hito habilitante para el avance hacia la etapa de obra física y solicitud de pedidos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte Plan de Obra Diseño con Datos Existentes (Happy Path)
* **Dado que** un Gestor de Obra con permisos de extracción válidos ha iniciado sesión en la plataforma,
* **Cuando** invoca la generación del reporte a través de la ruta `/excelplanD`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `PlanObraDiseno.xls` con la pestaña `'PlanObra'`, cabecera de 22 columnas formateadas y todas las tuplas de obras en diseño registradas en el repositorio.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción)
* **Dado que** un usuario intenta acceder a la ruta de descarga sin una sesión válida en el sistema,
* **Cuando** se procesa la solicitud en el orquestador backend,
* **Entonces** el sistema deniega la operación, no emite ningún archivo binario y redirige al usuario a la interfaz de inicio de sesión con el mensaje `MSG-FIJ-001`.

#### Escenario 3: Ejecución de Extracción sin Registros de Obras Disponibles (Control de Vacío)
* **Dado que** no existen obras en proceso de diseño registradas en el repositorio que cumplan los criterios de consulta,
* **Cuando** el usuario autorizado solicita la extracción del reporte,
* **Entonces** el sistema emite el archivo `PlanObraDiseno.xls` con la fila de cabecera sin filas de detalle o notifica de forma segura sin generar excepciones no controladas en el servidor.
