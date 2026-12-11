---
title: "Flujo de Proceso - Extractor Reporte Maestro de Licencias"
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
    - "HU-FIJ-067"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/makeCSVLic"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Maestro de Licencias (`/makeCSVLic`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_LICENCIAS_RESUMEN`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generarExcelLic`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (Método: `getReporteLicencia`)  
> **Ruta Canónica:** `/makeCSVLic` | **Permiso DB Vinculado:** Extractor (`extrac`)  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza las directrices funcionales, de gobernanza y de trazabilidad operacional para la extracción masiva y descarga del **Reporte Maestro de Licencias de Red Fija** a través del endpoint `/makeCSVLic`.

El servicio consolida la trazabilidad y métricas de avance de licencias municipales y autorizaciones de vía pública tramitadas ante entidades edilicias y gubernamentales para proyectos de Planta Externa (estaciones Coaxial y Fibra Óptica), cuantificando para cada obra el total de entidades requeridas, entidades en gestión activa y entidades concluidas con resolución municipal favorable.

### 1.2 Alcance del Proceso
El alcance operacional comprende:
1. La consulta consolidada de todas las obras activas de Red Fija con estaciones técnicas sujetas a tramitación de permisos de vía pública.
2. El cruce relacional entre las obras matrices (`planobra`), proyectos (`proyecto`), subproyectos (`subproyecto`), zonales (`zonal`), centrales operativas (`central` y `pqt_central`), empresas colaboradoras (`empresacolab`) y las fases de inversión (`fase`).
3. La agregación cuantitativa de entidades municipales gestionadas, concluidas y totales registradas en el detalle de licencias (`itemplan_estacion_licencia_det`).
4. La identificación de responsables de registro y validación técnica con sus respectivas marcas de tiempo.
5. La generación y descarga directa de un archivo estructurado delimitado por tabulaciones (`	`) con codificación limpia UTF-8 y registro de evento en la bitácora de auditoría institucional.

### 1.3 Matriz RACI Institucional

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Gestor de Licencias | Control Operacional | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Selección de Módulo y Solicitud de Extracción** | **A / R** | C | C | I | **S** |
| **2. Verificación de Permisos y Control de Sesión** | I | I | I | I | **A / R** |
| **3. Extracción y Agregación Cuantitativa de Entidades** | I | I | I | I | **A / R** |
| **4. Formateo y Ensamblado de Columnas Operativas** | I | I | I | I | **A / R** |
| **5. Descarga de Archivo Estructurado y Registro de Trazabilidad** | **A** | I | I | I | **R / S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Sesión
1. **Autenticación Válida:** El usuario debe contar con una sesión activa y autenticada en la plataforma HubLean / PlanObra 2.0 mediante un token corporativo vigente (`RN-GLO-001`, `RN-GLO-002`).
2. **Rol y Permisos Autorizados:** El operador debe tener asignado el perfil organizativo con permiso para el módulo de Extractor de Datos (`extrac`, Permiso de Seguridad 28).
3. **Existencia de Obras con Detalle de Licencias:** Deben existir registros en el sistema vinculados a obras de Red Fija con detalle en `itemplan_estacion_licencia_det` asociadas a un Itemplan activo (`RN-FIJ-001`).
4. **Filtros de Exclusión Operativa:** La consulta extrae expedientes de obras que no se encuentren en estados preliminares o cancelados (`idEstadoPlan NOT IN (1, 2, 8)`), acotando la extracción a estaciones que gestionan permisos de infraestructura.

### 2.2 Roles Autorizados y Perfiles Organizativos
Conforme a la matriz institucional de privilegios de acceso al módulo extractor, los perfiles autorizados corresponden a:
- **Gestor de Obra:** Responsable de la supervisión técnica y aprobación de expedientes de Planta Externa.
- **Jefe de Obra EECC:** Responsable de la contratista encargado de ingresar evidencias y tramitar resoluciones de licencias.
- **Validador de Paquetizados y Licencias:** Responsable de revisar el sustento legal y comprobantes de pago emitidos por municipalidades.
- **Gestor de Control Presupuestal y Reembolsos:** Responsable financiero de conciliar los gastos devengados con las órdenes de compra emitidas en SAP.

### 2.3 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción evalúa y traduce semánticamente los estados operativos de las obras de Red Fija:

| ID Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Registro preliminar de viabilidad técnica (excluido de la extracción de licencias). |
| 02 | `Diseño` | Dimensionamiento e ingeniería técnica (excluido de la extracción de licencias). |
| 03 | `En Obra` | Obra civil y tendido de cableado activo en vía pública con licencia vigente. |
| 04 | `Terminado` | Conclusión física de trabajos y desmontaje de campamento de obra. |
| 05 | `Cerrado` | Liquidación contable, financiera y técnica concluida integralmente. |
| 06 | `Cancelado` | Obra anulada sin ejecución de actividades ni devengo presupuestal. |
| 07 | `Diseño Ejecutado` | Expediente técnico de ingeniería aprobado por supervisión. |
| 08 | `Pre Registro` | Obra en etapa preliminar de formulación (excluida de la extracción de licencias). |
| 09 | `Pre Liquidado` | Obra con verificación en campo aprobada, en proceso de liquidación de permisos. |
| 10 | `Trunco` | Obra suspendida o paralizada por factores municipales o interferencias externas. |
| 11 | `Diseño Parcial` | Formulación parcial de entregables técnicos de diseño. |
| 19 | `En Licencia` | Tramitación activa de permisos de interferencia de vía ante municipios distritales. |
| 20 | `En Aprobación` | Evaluación técnica y económica del presupuesto ante la empresa operadora. |
| 21 | `En Verificación` | Auditoría de campo e inspección de calidad y seguridad de obra. |
| 22 | `En Certificación` | Emisión y circuito de firma de actas de liquidación de obra. |
| 23 | `Certificado` | Certificación final aprobada y remitida para pago de contratista. |

### 2.4 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
El universo de licencias y permisos de vía se vincula a las estaciones técnicas de la infraestructura de Red Fija:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas de fibra y planimetría. |
| 02 | `COAXIAL` | Tendido, conectorización y acondicionamiento de red coaxial de acceso. |
| 03 | `OC COAXIAL` | Obra civil para tendido de infraestructura coaxial y canalizaciones. |
| 04 | `FUENTE` | Instalación y configuración de fuentes de alimentación de red HFC. |
| 05 | `FO` | Tendido, fusionado y empalmes de fibra óptica de acceso y transporte. |
| 06 | `OC FO` | Obra civil asociada a canalización, zanjado y cámaras para fibra óptica. |
| 07 | `ENERGIA` | Sistemas de energía, bancos de baterías y tableros eléctricos. |
| 08 | `MULTIPAR` | Red de cableado multipar de cobre tradicional. |
| 09 | `INST. TROBA` | Instalación de equipos activos receptores ópticos (Trobas HFC). |
| 10 | `INTEGRACION TROBA` | Ajuste de niveles RF, calibración de señal e integración con cabecera. |
| 11 | `PIN` | Instalaciones y tendidos en Planta Interna (centrales y nodos). |
| 12 | `PART. OPTICA` | Partición y división óptica en derivadores y cajas de distribución. |
| 13 | `UM` | Trabajos en última milla para altas y acometidas de clientes. |
| 14 | `AT. CLIENTE` | Adecuaciones específicas de infraestructura en sedes corporativas. |
| 15 | `FO_ALIM` | Tendido de cables de fibra óptica para rutas de alimentación principal. |
| 16 | `FO_DIST` | Redes de distribución óptica hacia cajas terminales CTO y FAT. |
| 17 | `ODF` | Bastidores de distribución de fibra óptica y ordenamiento de jumpers. |
| 18 | `RETIRO_CABLE` | Desmontaje y recuperación de cables obsoletos en desuso. |
| 19 | `RUTA FO` | Canalizaciones y tendidos de enlaces troncales de larga distancia. |
| 20 | `LICENCIA` | Gestión administrativa de permisos de vía pública ante municipios. |
| 21 | `ADICIONALES_EXTRA` | Trabajos excepcionales no contemplados en el alcance inicial. |
| 22 | `MANTENIMIENTO` | Reparaciones correctivas y preventivas de planta de acceso. |
| 23 | `RUTA COAX` | Infraestructura de transporte y enlaces coaxiales de distribución. |
| 24 | `TRANSPORTE` | Nodos de red dorsal y equipamiento de alta capacidad. |
| 25 | `POSTE` | Plantado, aplomado, retensado y rotulado de postes de soporte aéreo. |
| 26 | `INFRAESTRUCTURA` | Obras civiles mayores, canalizaciones de ductos y cámaras de paso. |
| 27 | `SIN TAPA` | Regularización y reposición de cámaras de registro sin protección. |
| 28 | `TAPA DAÑADA` | Sustitución de tapas deterioradas o con riesgo de hundimiento. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa del Proceso de Extracción Masiva
El proceso de generación y descarga opera bajo una modalidad única de extracción directa por procesamiento de archivo estructurado en disco y transmisión al cliente, estructurándose en las siguientes fases operativas:

1. **Fase 1 (Invocación y Control de Acceso):**
   - El operador interactúa con la opción `Licencias` en la consola unificada de extracción (`v_extractor.php`), la cual activa el envío del formulario seguro hacia la ruta `/makeCSVLic`.
   - El servicio orquestador backend recibe la solicitud y verifica la sesión activa del usuario y los privilegios de acceso para la descarga de reportes analíticos de obra (`RN-GLO-001`, `RN-GLO-002`).

2. **Fase 2 (Consulta Consolidada al Repositorio de Datos):**
   - El servicio orquestador invoca el método `getReporteLicencia()` del modelo de extracción.
   - La consulta realiza una agregación multicapa que integra:
     - Los datos de la obra (`planobra`), subproyecto (`subproyecto`), proyecto (`proyecto`), zonal (`zonal`), central (`central` o `pqt_central`), empresa colaboradora (`empresacolab`), fase (`fase`) y estado del plan (`estadoplan`).
     - El cruce con las estaciones de Planta Externa autorizadas (`COAXIAL` y `FO`), excluyendo estados preliminares o anulados (`idEstadoPlan NOT IN (1, 2, 8)`).
     - Subconsultas relacionales para cuantificar:
       - `cant_ent_concluidas`: Entidades con expediente concluido y validado con resolución aprobada en PDF.
       - `total_entidades`: Total de entidades asignadas a la obra.
       - `total_ent_gestionadas`: Total de entidades con trámite iniciado y documentación sustentatoria cargada.
     - Fechas y nombres de los usuarios de registro y validación técnica.

3. **Fase 3 (Construcción del Archivo Plano y Formateo Tabulado):**
   - Si la consulta retorna registros (`count > 0`), el servicio abre el archivo destino en la ruta configurada en el servidor en modo de escritura (`fopen(PATH_FILE_UPLOAD_LICENCIAS, w)`).
   - Se escribe la cabecera oficial conteniendo exactamente las **17 columnas de negocio** delimitadas por el caracter de tabulación (`	`):
     `ITEMPLAN 	 ESTACION 	 ENT. GEST 	 ENT. CONCLUIDAS. 	 TOTAL. ENT. 	 FASE 	 INDICADOR 	 SUBPROYECTO 	 ZONAL 	 EECC 	 JEFATURA 	 FEC. PREVISTA 	 ESTADO PLAN 	 FECHA REGISTRO 	 USUARIO REGISTRO 	 FECHA VALIDADO 	 USUARIO VALIDADO`
   - Se itera sobre cada registro del conjunto de datos aplicando decodificación de texto para normalizar caracteres especiales y eñes, escribiendo las filas formateadas en el archivo físico.
   - Se cierra el archivo mediante `fclose()`.

4. **Fase 4 (Transmisión al Navegador y Descarga Local):**
   - El controlador envía las cabeceras HTTP de respuesta: `Content-Type: text/csv` y `Content-Disposition: attachment; filename="reporte_licencias.csv"`.
   - Se transmite el contenido completo del archivo estructurado hacia el navegador del operador mediante lectura de archivo (`readfile()`).

5. **Fase 5 (Registro de Bitácora de Auditoría Corporativa):**
   - Tras completar la transmisión, el servicio orquestador ejecuta el registro en la bitácora de seguimiento institucional (`logTrack`), consignando la clave de evento `EXTRACTOR/LICENCIAS`, asociando el usuario autenticado, la fecha y hora de la descarga.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgrafo_Acceso [" 1. Solicitud y Validación de Acceso "]
        A(["Inicio: Solicitud de Reporte Maestro de Licencias"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Operador Autorizado?"}
        C -- "No" --> D["Rechazar Acceso y Redirigir a Pantalla de Autenticación"]
        D --> Z(["Fin del Proceso con Bloqueo"])
    end

    subgraph Subgrafo_Extraccion [" 2. Consulta y Cruce Multicapa de Licencias "]
        C -- "Sí" --> E["Consultar Expedientes de Licencias, Obras y Entidades"]
        E --> F{"¿Se Encontraron Registros?"}
        F -- "No" --> G["Notificar Ausencia de Datos en Repositorio"]
        G --> Z2(["Fin del Proceso sin Registros"])
    end

    subgraph Subgrafo_Generacion [" 3. Compilación de Archivo Estructurado y Descarga "]
        F -- "Sí" --> H["Inicializar Archivo Estructurado de Licencias en Disco"]
        H --> I["Escribir Encabezado con 17 Columnas Oficiales"]
        I --> J["Iterar y Formatear Registros con Métricas de Entidades"]
        J --> K["Cerrar Archivo y Transmitir Stream Binario al Navegador"]
        K --> L["Registrar Evento de Auditoría Institucional"]
        L --> M(["Fin del Proceso: Descarga Concluida"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Licencias / Obra
    participant Consola as Consola Unificada de Extracción
    participant Orquestador as Servicio Orquestador de Extracción
    participant Repositorio as Repositorio Central de Datos
    participant Almacenamiento as Servidor de Archivos / Disco

    Operador->>Consola: Solicita descarga de Reporte Maestro de Licencias
    Consola->>Orquestador: Invoca servicio de generación (/makeCSVLic)
    Orquestador->>Orquestador: Valida sesión activa y credenciales del operador
    Orquestador->>Repositorio: Solicita registros consolidados de licencias y obras
    Repositorio-->>Orquestador: Retorna conjunto de expedientes y métricas
    
    alt Conjunto de datos con registros disponibles
        Orquestador->>Almacenamiento: Abre y escribe archivo temporal con 17 columnas oficiales
        Orquestador->>Almacenamiento: Vuelca registros formateados con normalización de caracteres
        Orquestador->>Almacenamiento: Cierra archivo temporal
        Orquestador-->>Consola: Transmite archivo estructurado con cabeceras de descarga
        Consola-->>Operador: Inicia descarga inmediata del archivo en el navegador
        Orquestador->>Repositorio: Registra evento en bitácora de auditoría (EXTRACTOR/LICENCIAS)
    else Conjunto de datos vacío
        Orquestador-->>Consola: Retorna respuesta de control sin registros
        Consola-->>Operador: Notifica que no se encontraron registros disponibles
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio
| Componente / Parámetro | Tipo de Control | Nombre Técnico | Descripción Funcional |
|---|---|---|---|
| Invocador de Reporte | Opción de Menú / Botón | `btn_descarga_lic` | Dispara el envío de formulario hacia `/makeCSVLic` para la extracción de licencias. |
| Sesión de Usuario | Contexto de Seguridad | `id_usuario` | Identificador del operador para validación de privilegios y trazabilidad de auditoría. |

### 5.2 Estructura Canónica de las 17 Columnas del Archivo Generado

| N° | Columna en Archivo | Campo en Modelo de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 01 | `ITEMPLAN` | `row->itemPlan` | Alfanumérico (13) | Código único del proyecto o plan de obra en Red Fija (`RN-FIJ-001`). |
| 02 | `ESTACION` | `row->estacionDesc` | Texto | Nombre de la estación técnica de Planta Externa (`COAXIAL` o `FO`). |
| 03 | `ENT. GEST` | `row->total_ent_gestionadas` | Numérico Entero | Cantidad de entidades municipales con trámite iniciado y documentación cargada. |
| 04 | `ENT. CONCLUIDAS.` | `row->cant_ent_concluidas` | Numérico Entero | Cantidad de entidades con resolución municipal favorable y PDF validado. |
| 05 | `TOTAL. ENT.` | `row->total_entidades` | Numérico Entero | Número total de entidades públicas requeridas para la ejecución de la obra. |
| 06 | `FASE` | `row->faseDesc` | Texto | Año o denominación de la fase de inversión del plan de obra. |
| 07 | `INDICADOR` | `row->indicador` | Alfanumérico | Indicador de gestión o identificador operacional complementario. |
| 08 | `SUBPROYECTO` | `row->subProyectoDesc` | Texto | Descripción del subproyecto técnico al que pertenece la obra. |
| 09 | `ZONAL` | `row->zonalDesc` | Texto | Jurisdicción zonal de emplazamiento de la infraestructura. |
| 10 | `EECC` | `row->empresaColabDesc` | Texto | Razón social de la Empresa Colaboradora asignada para la obra. |
| 11 | `JEFATURA` | `row->jefatura` | Texto | Jefatura departamental o regional responsable (ej. LIMA o Jefaturas Zonales). |
| 12 | `FEC. PREVISTA` | `row->fechaPrevEjec2` | Fecha (AAAA-MM-DD) | Fecha prevista para la ejecución de obra según programación oficial. |
| 13 | `ESTADO PLAN` | `row->estadoPlanDesc` | Texto | Descripción del estado operativo actual de la obra en el ciclo de vida. |
| 14 | `FECHA REGISTRO` | `row->fecha_registro` | Timestamp | Marca temporal de ingreso inicial del trámite de licencia en el sistema. |
| 15 | `USUARIO REGISTRO` | `row->usuario_reg` | Texto | Nombre y apellidos del usuario responsable del registro del trámite. |
| 16 | `FECHA VALIDADO` | `row->fecha_valida` | Timestamp | Marca temporal en la que se efectuó la validación técnica del expediente. |
| 17 | `USUARIO VALIDADO` | `row->usuario_valida` | Texto | Nombre y apellidos del validador que concedió la conformidad técnica. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida, expirada o inexistente en el entorno corporativo | `MSG-FIJ-001` | `AUTH_REQUIRED_ERR` | Seguridad Informática / Mesa de Ayuda | Interrumpe la invocación, cancela la descarga y redirige a la pantalla de inicio de sesión institucional. | "Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente." |
| Operador autenticado sin permisos asignados para el módulo de extractor | `MSG-FIJ-002` | `FORBIDDEN_ACCESS_ERR` | Gestión de Accesos e Identidades | Deniega la ejecución del servicio y muestra notificación de restricción de privilegios de usuario. | "No cuenta con los privilegios requeridos para descargar el reporte de licencias." |
| Falla imprevista en el repositorio de datos o interrupción durante la consulta | `MSG-FIJ-003` | `SYS_EXTRACTOR_FAIL` | Infraestructura / Arquitectura de Datos | Captura la anomalía, registra la traza de diagnóstico y entrega respuesta controlada al usuario. | "Error interno al procesar el reporte de licencias. Reintente en unos minutos." |
| Consulta consolidada sin registros existentes para el criterio solicitado | `MSG-FIJ-004` | `NO_DATA_RECORDS_WARN` | Operaciones de Planta Externa | Cancela la generación del archivo y emite el mensaje literal informativo en la respuesta del servicio. | "No se han encontrado registros" |
| Falla de escritura o permisos en el almacenamiento local del servidor | `MSG-FIJ-005` | `FILE_IO_WRITE_ERR` | Infraestructura y Sistemas | Interrumpe la creación del archivo en disco y registra alerta crítica en bitácora de sistemas. | "No fue posible generar el archivo de reporte en el almacenamiento temporal." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **`RN-GLO-001`:** Autenticación obligatoria y control de sesión activa mediante token corporativo en todas las transacciones del sistema.
- **`RN-GLO-002`:** Control de acceso basado en roles (RBAC) con verificación estricta de permisos de extracción asignados al operador.
- **`RN-FIJ-001`:** Validación de nomenclatura estándar de Itemplan de 13 dígitos para todas las obras de Red Fija.
- **`RN-FIJ-004`:** Conciliación obligatoria de imputación presupuestal y control de costos de expedientes de licencias de obra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte Maestro de Licencias [HU-FIJ-067]
* **Propósito Operativo:** Proveer a los analistas de gestión de licencias, supervisores de obra y coordinadores zonales una herramienta de extracción masiva que consolide el avance de tramitación municipal por obra, cuantificando el total de entidades requeridas, gestionadas y concluidas para asegurar la viabilidad regulatoria de los despliegues de Planta Externa.
* **Criterios de Entrada:** Invocación del servicio `/makeCSVLic` mediante el envío del formulario seguro por parte de un usuario con sesión activa y privilegios operativos autorizados en el Módulo Extractor de Red Fija.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar la vigencia de la sesión y las facultades del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro los expedientes de licencias de obra de Red Fija vinculados a un Itemplan activo (`RN-FIJ-001`), excluyendo obras en fases preliminares o canceladas (`idEstadoPlan NOT IN (1, 2, 8)`).
  - Cruzar las obras con las estaciones técnicas autorizadas (`COAXIAL` y `FO`) y agregar cuantitativamente las entidades concluidas (`cant_ent_concluidas`), entidades gestionadas (`total_ent_gestionadas`) y total de entidades (`total_entidades`).
  - Evaluar la existencia de registros: si el conjunto es vacío, emitir la notificación formal `MSG-FIJ-004` (*"No se han encontrado registros"*); si existen datos, inicializar la escritura del archivo plano en disco.
  - Escribir la cabecera oficial conteniendo exactamente las 17 columnas de negocio con delimitador tabulación (`	`) e iterar las tuplas normalizando caracteres especiales.
  - Transmitir el archivo mediante cabeceras binarias `Content-Type: text/csv` y registrar la marca de auditoría `EXTRACTOR/LICENCIAS` en la bitácora institucional.
* **Resultado y Efecto de Negocio:** Generación y descarga directa en el equipo del usuario del archivo estructurado con las 17 columnas canónicas de avance de licencias, acompañado del registro de auditoría persistido en el sistema.
* 📌 *Traza Legacy de Verificación:* Método `generarExcelLic()` en `controllers/cf_extractor/C_extractor.php`, consumiendo el método `getReporteLicencia()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos estructurados descargados a través de este extractor alimentan directamente diversos circuitos organizacionales:
1. **Auditoría de Cumplimiento Municipal y Evidencias de Vía:** Los inspectores de licencias utilizan el detalle para comprobar qué expedientes municipales cuentan con resolución favorable y cuáles requieren gestión de celeridad ante municipalidades.
2. **Coordinación de Inicio de Obras Civiles:** Permite a los supervisores de operaciones verificar que una obra cuente con la totalidad de autorizaciones municipales concluidas antes de autorizar rotura de pavimento o zanjado en vía pública.
3. **Control de Gestión y Cuadros de Mando Gerenciales:** Alimenta los reportes ejecutivos de avance de permisos para la Gerencia de Despliegue de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga exitosa del archivo de licencias y avance municipal (Happy Path)
- **Dado que** un Gestor de Licencias o Gestor de Obra con sesión activa y privilegios de extractor accede a la consola analítica institucional,
- **cuando** acciona el comando de descarga de licencias hacia la ruta `/makeCSVLic`,
- **entonces** el sistema consulta los expedientes de licencias de obra, escribe el archivo estructurado con las 17 columnas delimitadas por tabuladores,
- **y** transmite el archivo al cliente registrando el evento de auditoría `EXTRACTOR/LICENCIAS` en la bitácora corporativa.

#### Escenario 2: Intento de extracción sin sesión válida o autenticación expirada (Excepción)
- **Dado que** un usuario intenta acceder a la ruta `/makeCSVLic` sin una sesión válida en el sistema corporativo,
- **cuando** el servicio orquestador recibe la petición de generación,
- **entonces** el sistema cancela inmediatamente la operación,
- **y** emite el mensaje de control formal `MSG-FIJ-001`: *"Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente."*, redireccionando al inicio de sesión.

#### Escenario 3: Consulta de licencias sin registros disponibles en el repositorio (Control de Vacío)
- **Dado que** no existen expedientes de licencias que cumplan los criterios de selección de obras y fechas en el repositorio,
- **cuando** el operador solicita la extracción del reporte,
- **entonces** el sistema no genera ningún archivo en disco y emite la respuesta formal `MSG-FIJ-004`: *"No se han encontrado registros"*.
