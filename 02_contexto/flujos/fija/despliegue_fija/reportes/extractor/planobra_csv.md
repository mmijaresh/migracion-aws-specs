---
title: "Flujo de Proceso - Extractor Reporte Maestro Consolidado de Plan de Obra (Dump CSV)"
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
    - "HU-FIJ-083"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/excelplan"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelP"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Maestro Consolidado de Plan de Obra (Dump CSV) (`/excelplan`)

> **Identificador del Flujo:** `FL-FIJ-RT-EXCELPLAN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (`generar_excelP()`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getPlanObra($user, $var)`)  
> **Vista de Origen:** `vf_extractor/v_extractor.php`  
> **Permiso de Acceso:** Permiso de Catálogo `Extractor` [Permiso 28]  
> **Ruta Canónica:** `/excelplan`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-083`  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece la especificación técnica y funcional completa para el proceso masivo de extracción, consolidación relacional y generación del **Reporte Maestro Consolidado de Plan de Obra (Dump CSV)** (`planobraCSV.csv`). Este servicio permite a los gestores de infraestructura, auditores y especialistas de control de gestión descargar la totalidad de expedientes de obra de telecomunicaciones (`itemplan`) asignados a su ámbito geográfico y de gestión.

El proceso integra la trazabilidad geográfica (coordenadas georreferenciadas X e Y), cronología operativa (registro, inicio de despliegue, fecha prevista de ejecución, hitos de diseño técnico, culminación física y fecha de preliquidación), entidades vinculadas (empresa eléctrica, subproyecto paquetizado o estándar, central técnica, jefatura y zonal), empresas colaboradoras (empresa ejecutora y empresa adjudicada en diseño), estatus de anticipos financieros (`hasAdelanto`), historial y causales de paralización, e integración con órdenes de trabajo externas en SIROPE.

La extracción aplica un estricto filtrado de seguridad por la jurisdicción zonal (`zonasSession`) asignada al perfil del usuario autenticado, asegurando la gobernanza y segregación territorial de la información.

### 1.2 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Territorio Integratel | Gestor de Operaciones y Obras | Jefatura de Planta Externa | Supervisor de Contrata EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción del Maestro de Obras** | **A** | **R** | C | **R** | **S** |
| **2. Aplicación de Filtros Zonales y Validación RBAC** | **I** | **I** | I | **I** | **A / R** |
| **3. Extracción Relacional y Consolidación de Fechas / Hitos** | **I** | **I** | I | **I** | **A / R** |
| **4. Compilación Delimitada (\t) y Streaming Stream CSV** | **A** | **R** | I | **R** | **A / R** |

*Definición de Roles de Gobernanza:*
- **A (Accountable):** Responsable final de la integridad de los datos maestros y de la gobernanza de extracción territorial.
- **R (Responsible):** Operador que ejecuta el disparo de la extracción en la consola y descarga el archivo consolidado.
- **C (Consulted):** Área técnica consultada en caso de inconsistencias entre expedientes de obra y estados de paralización o hitos de diseño.
- **I (Informed):** Destinatarios de los consolidados masivos para reportería analítica, auditoría y control de indicadores SLA.
- **S (Support):** Plataforma tecnológica encargada de la segregación de seguridad, procesamiento relacional y emisión en stream CSV.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma validada mediante credenciales corporativas o token de seguridad.
2. **Autorización RBAC:** El perfil del usuario debe contar con el permiso asignado en la matriz de seguridad para el módulo Extractor (`Extractor` [Permiso 28], dependiente del módulo padre `Reportes`).
3. **Zonales de Sesión Asignadas:** El usuario debe poseer al menos una zonal geográfica asignada en su contexto de sesión (`zonasSession`). Si el parámetro está configurado, el motor de extracción aplica la restricción territorial `AND po.idZonal IN (...)`.
4. **Disponibilidad de Almacenamiento Temporal:** El servidor debe disponer de permisos de escritura y espacio en disco en la ruta `download/planobra/` para generar de forma transitoria el archivo `planobraCSV.csv`.
5. **Existencia de Registros Coincidentes:** Para la generación del archivo, la base de datos debe retornar al menos un registro en la tabla `planobra` que coincida con las zonales del usuario.

### 2.2 Catálogo de Proyectos y Macro-Clasificación de Red Fija
El reporte abarca de manera transversal las obras ejecutadas bajo los proyectos y subproyectos formalizados en el catálogo maestro de Red Fija:

| Identificador | Proyecto Maestro | Tipología y Alcance de Infraestructura |
|:---:|:---|:---|
| `1` | **HFC** | Despliegue y mantenimiento de red híbrida de fibra óptica y cable coaxial para banda ancha urbana. |
| `2` | **MOVILES** | Infraestructura soporte para nodos móviles, estaciones base celulares y small cells. |
| `3` | **SISEGOS** | Servicios empresariales corporativos dedicados B2B para clientes institucionales. |
| `4` | **OBRA PUBLICA** | Obras por interferencias de vías públicas, reubicaciones municipales y convenios de infraestructura estatal. |
| `5` | **FTTH** | Despliegue masivo de redes troncales y de distribución 100% fibra óptica hasta el hogar. |
| `21` | **CRECIMIENTO VERTICAL** | Proyectos de infraestructura interna y acometidas de fibra en edificios y condominios. |

### 2.3 Catálogo Maestro de las 28 Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras y sus actividades técnicas asociadas se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema:

| N° | Estación Técnica Oficial | Ámbito Operativo / Descripción Funcional |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de detalle, validación de trazados de fibra óptica, cómputos métricos y planos de tendido. |
| 02 | `COAXIAL` | Tendido, empalme, balanceo y calibración de tramos de cable coaxial y amplificadores RF. |
| 03 | `OC COAXIAL` | Obras civiles exclusivas asociadas a la infraestructura coaxial (zanjas, cámaras y canalizaciones). |
| 04 | `FUENTE` | Instalación, conexión y mantenimiento de fuentes de poder respaldadas para amplificación de red. |
| 05 | `FO` | Tendido, empalme por fusión y reflectometría de cables troncales y de distribución de fibra óptica. |
| 06 | `OC FO` | Infraestructura civil para canalizaciones subterráneas de fibra óptica, tritubos y pozos de paso. |
| 07 | `ENERGIA` | Acometidas eléctricas, tableros de transferencia, bancos de baterías y respaldo de energía. |
| 08 | `MULTIPAR` | Mantenimiento y reordenamiento de pares de cobre en cables telefónicos multipares tradicionales. |
| 09 | `INST. TROBA` | Instalación física de nodos ópticos y gabinetes receptores de distribución de señales. |
| 10 | `INTEGRACION TROBA` | Puesta en servicio, configuración lógica y comisionamiento del nodo óptico con la cabecera. |
| 11 | `PIN` | Trabajos técnicos en Planta Interna: salas de equipos de centrales, repartidores principales y bastidores. |
| 12 | `PART. OPTICA` | Particiones y derivaciones ópticas de red para redistribución de capacidad en mallas de fibra. |
| 13 | `UM` | Última Milla: acometidas finales de servicio para conexión a clientes particulares o empresas. |
| 14 | `AT. CLIENTE` | Adecuaciones de infraestructura técnica requeridas para habilitación inmediata de servicios al cliente. |
| 15 | `FO_ALIM` | Despliegue de cables de fibra óptica en redes primarias de alimentación desde la central emisora. |
| 16 | `FO_DIST` | Tendido de redes secundarias de distribución óptica hacia cajas de dispersión y terminales de acceso. |
| 17 | `ODF` | Instalación, conectorización y peinado de paneles distribuidores ópticos en cabeceras y armarios. |
| 18 | `RETIRO_CABLE` | Desmontaje, retiro y disposición segura de tendidos en desuso o cables obsoletos en vía pública. |
| 19 | `RUTA FO` | Canalización y tendido aéreo o subterráneo de rutas troncales de fibra óptica interurbanas o zonales. |
| 20 | `LICENCIA` | Gestión integral de autorizaciones municipales, permisos distritales y servidumbres de paso. |
| 21 | `ADICIONALES_EXTRA` | Partidas de obra imprevistas o trabajos complementarios autorizados durante la ejecución. |
| 22 | `MANTENIMIENTO` | Reparación preventiva y correctiva sobre elementos degradados de la infraestructura de planta externa. |
| 23 | `RUTA COAX` | Construcción de rutas de distribución coaxial para expansión de cobertura barrial o distrital. |
| 24 | `TRANSPORTE` | Enlaces dedicados de alta capacidad para la red de transporte y agregación de tráfico metropolitano. |
| 25 | `POSTE` | Habilitación, plantado, aplomado y arriostrado de postes de hormigón o madera para soporte aéreo. |
| 26 | `INFRAESTRUCTURA` | Montaje de soportes metálicos, cámaras de inspección, canaletas y ferretería estructural pesada. |
| 27 | `SIN TAPA` | Detección, señalización y reposición prioritaria de buzones o cámaras subterráneas sin tapa protectora. |
| 28 | `TAPA DAÑADA` | Sustitución urgente y reparación civil de marcos y tapas de cámaras que presenten riesgo operativo. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Proceso de Extracción Masiva y Descarga Directa
El proceso de exportación del reporte maestro opera en una modalidad atómica de consulta, serialización en archivo CSV y transmisión al navegador:

1. **Paso 1: Disparo de la Petición:**
   El operador, desde la consola del módulo de Extractor en la vista `vf_extractor/v_extractor.php`, activa la acción de descarga asociada al formulario oculto `formGenerarPO`, invocando la función operativa de generación que dispara la solicitud hacia la ruta canónica `/excelplan`.
2. **Paso 2: Captura del Contexto de Sesión y Segregación:**
   El servicio orquestador recupera de la sesión del usuario:
   - El identificador del usuario autenticado (`idPersonaSession`).
   - La colección de zonales asignadas (`zonasSession`).
   - Si la variable de zonales no es nula, se estructura la cláusula de delimitación geográfica para acotar la búsqueda a su territorio asignado.
3. **Paso 3: Consulta al Repositorio Maestro:**
   Se invoca el método del repositorio especializado para extraer los registros de planes de obra (`getPlanObra`). El motor relacional combina las entidades de planes de obra, estados de obra, centrales telefónicas, empresas eléctricas, proyectos y subproyectos, zonales geográficas, empresas colaboradoras, pre-diseño de ingeniería, eventos de paralización y órdenes de trabajo de la plataforma externa SIROPE.
4. **Paso 4: Evaluación de Resultados:**
   - Si la consulta retorna cero registros, el orquestador aborta la creación del archivo y finaliza el proceso de exportación sin emitir contenido binario.
   - Si el conjunto contiene uno o más registros, se procede inmediatamente a inicializar el archivo en el sistema de almacenamiento.
5. **Paso 5: Escritura del Archivo CSV en Disco:**
   - Se abre el descriptor de archivo en la ruta del servidor `download/planobra/planobraCSV.csv`.
   - Se escribe la fila de cabecera con los 32 títulos de columna normalizados, delimitados por tabulaciones (`\t`).
   - Se itera el conjunto de registros de obras recuperados, aplicando la decodificación de caracteres para tildes y caracteres especiales, serializando en cada línea los 32 campos operacionales y cronológicos correspondientes.
   - Se cierra el descriptor de archivo tras completar el volcado de todos los registros.
6. **Paso 6: Emisión de Cabeceras HTTP y Transmisión Stream:**
   - Se establecen las cabeceras de respuesta HTTP:
     - `Content-Type: text/csv`
     - `Content-Disposition: attachment;filename="planobraCSV.csv"`
   - Se lee el contenido del archivo generado en disco y se transmite directamente hacia el navegador del operador, completando la descarga en su terminal local.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph FASE_1 ["Fase 1: Disparo y Contexto de Sesión"]
        A(["Inicio: Solicitud de Reporte Maestro Plan de Obra"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C["Recuperar Contexto de Zonales Asignadas en Sesión"]
        C --> D{"¿Dispone de Zonales Asignadas?"}
        D -- "Sí: Asignar Filtro Territorial" --> E1["Delimitar Consulta a Zonales de Sesión"]
        D -- "No: Cobertura Sin Restricción" --> E2["Habilitar Consulta Territorial Abierta"]
    end

    subgraph FASE_2 ["Fase 2: Consulta y Consolidación de Obras"]
        E1 --> F["Consultar Repositorio Maestro de Planes de Obra"]
        E2 --> F
        F --> G{"¿Existen Registros de Obra para los Criterios?"}
        G -- "No: Conjunto Vacío" --> H["Interrumpir Exportación de Datos"]
        H --> I(["Fin: Operación Cancelada Sin Datos"])
    end

    subgraph FASE_3 ["Fase 3: Construcción de Archivo y Descarga"]
        G -- "Sí: Registros Disponibles" --> J["Crear Archivo Físico planobraCSV.csv en Almacenamiento"]
        J --> K["Escribir Cabecera Normalizada de 32 Columnas Delimitadas por Tabulaciones"]
        K --> L["Iterar y Formatear Hitos Cronológicos, Coordenadas y Paralizaciones"]
        L --> M["Cerrar Descriptor de Archivo en Servidor"]
        M --> N["Configurar Cabeceras MIME text/csv y Adjunto planobraCSV.csv"]
        N --> O["Transmitir Flujo de Datos al Terminal del Usuario"]
        O --> P(["Fin: Descarga Exitosa del Reporte Maestro"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Red Fija
    participant Consola as Consola Web HubLean
    participant Orquestador as Servicio Orquestador Extractor
    participant Repositorio as Repositorio Central de Obras
    participant Archivo as Sistema de Archivos del Servidor

    Operador->>Consola: Solicita descarga de Maestro de Plan de Obra (/excelplan)
    Consola->>Orquestador: Transmite petición de generación de reporte
    Note over Orquestador: Evalúa zonales asignadas en contexto de sesión
    Orquestador->>Repositorio: Solicita registros de planes de obra con delimitación zonal
    Repositorio-->>Orquestador: Retorna conjunto consolidado de obras, hitos y paralizaciones

    alt Conjunto de Registros Vacío
        Orquestador-->>Consola: Finaliza ejecución sin emitir archivo
        Consola-->>Operador: Mantiene interfaz operativa sin descarga
    else Registros Encontrados Conforme
        Orquestador->>Archivo: Inicializa archivo download/planobra/planobraCSV.csv
        Orquestador->>Archivo: Escribe fila de cabecera con 32 títulos normalizados
        loop Para cada obra registrada
            Orquestador->>Archivo: Escribe registro formateado con 32 campos delimitados
        end
        Orquestador->>Archivo: Cierra archivo consolidado
        Orquestador-->>Consola: Transmite flujo de datos CSV con cabeceras de descarga (planobraCSV.csv)
        Consola-->>Operador: Almacena archivo CSV en el equipo local
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de Sesión
El servicio se ejecuta a partir de los datos contextuales de la sesión activa del operador:

| Parámetro Funcional | Tipo de Dato | Origen / Ámbito | Regla de Validación y Comportamiento |
|---|---|---|---|
| `Identificador de Persona` | Numérico | Sesión de Usuario | Código unívoco del operador que efectúa la descarga para auditoría de accesos. |
| `Perfil del Operador` | Numérico | Sesión de Usuario | Verifica la autorización RBAC para módulos de reportería y extracción. |
| `Jurisdicción Zonal` | Texto / Lista | Sesión de Usuario | Colección de zonales geográficas asignadas (`zonasSession`) para delimitación de datos. |

### 5.2 Estructura Exacta de las 32 Columnas del Archivo Generado
El reporte generado en disco exporta rigurosamente las siguientes 32 columnas operativas, geográficas y cronológicas verificadas en la traza física del sistema:

| N° | Columna en Archivo CSV | Nombre de Negocio | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código Itemplan | Alfanumérico (13) | Identificador unívoco del proyecto de obra en la red fija (`itemPlan`). |
| 2 | `PROYECTO` | Denominación del Proyecto | Texto | Nombre descriptivo del macroproyecto de inversión (`proyectoDesc`). |
| 3 | `SUBPROYECTO` | Denominación de Subproyecto | Texto | Clasificación específica de la tipología constructiva (`subProyectoDesc`). |
| 4 | `INDICADOR` | Código Indicador | Alfanumérico | Indicador de gestión operativa o código de expediente de obra (`indicador`). |
| 5 | `NOMBRE PROYECTO` | Nombre Descriptivo de Obra | Texto | Nombre descriptivo del proyecto de despliegue (`nombreProyecto`). |
| 6 | `FASE` | Año / Fase Presupuestal | Texto | Fase de financiamiento o anualidad de ejecución (`faseDesc`). |
| 7 | `EMPRESA ELECTRICA` | Concesionaria Eléctrica | Texto | Nombre de la empresa distribuidora de energía eléctrica (`empresaElecDesc`). |
| 8 | `UIP` | Factor / Unidades Inmobiliarias | Numérico | Unidades inmobiliarias pasadas o factor planificado de cobertura (`uip`). |
| 9 | `COORDX` | Coordenada Geográfica X | Decimal | Longitud geográfica georreferenciada del punto de despliegue (`coordX`). |
| 10 | `COORDY` | Coordenada Geográfica Y | Decimal | Latitud geográfica georreferenciada del punto de despliegue (`coordY`). |
| 11 | `ESTADO PLAN` | Estado de la Obra | Texto | Estado transaccional en el ciclo de vida de la obra (`estadoPlanDesc`). |
| 12 | `FECHA CREACION IP` | Fecha de Registro de Obra | Fecha (`YYYY-MM-DD`) | Fecha formal en que se creó el expediente en la plataforma (`fecha_registro`). |
| 13 | `FECHA INICIO` | Fecha de Inicio Programada | Fecha (`YYYY-MM-DD`) | Fecha formal de inicio programado de actividades en campo (`fechaInicio`). |
| 14 | `FECHA PREVISTA EJECUCION` | Fecha Prevista de Término | Fecha (`YYYY-MM-DD`) | Plazo contractual comprometido para la culminación de la obra (`fechaPrevEjec`). |
| 15 | `FECHA ADJUDICACION DISENO` | Fecha Adjudicación de Diseño | Fecha (`YYYY-MM-DD`) | Hito de asignación del expediente al proyectista de diseño (`fecha_adjudicacion`). |
| 16 | `FECHA EJECUCION DISENO` | Fecha de Aprobación de Diseño | Fecha (`YYYY-MM-DD`) | Hito formal de culminación y entrega de ingeniería de detalle (`fecha_ejecucion_diseno`). |
| 17 | `FECHA TERMINO` | Fecha de Ejecución Real | Fecha (`YYYY-MM-DD`) | Fecha en que concluyeron físicamente los trabajos de despliegue (`fechaEjecucion`). |
| 18 | `FECHA DE PRE LIQUIDACION` | Fecha de Preliquidación | Fecha (`YYYY-MM-DD`) | Fecha de registro del expediente de preliquidación técnica (`fechaPreLiquidacion`). |
| 19 | `CENTRAL` | Tipo / Nombre de Central | Texto | Descripción del centro de conmutación o cabecera técnica (`tipoCentralDesc`). |
| 20 | `JEFATURA` | Jefatura Territorial | Texto | Unidad de supervisión técnica zonal responsable del seguimiento (`jefatura`). |
| 21 | `REGION` | Región Geográfica | Texto | Región territorial de adscripción de la central (`region`). |
| 22 | `ZONAL` | Zonal Geográfica | Texto | Jurisdicción administrativa donde se ubica la obra (`zonalDesc`). |
| 23 | `EMPRESA COLABORADORA` | Empresa Colaboradora de Obra | Texto | Contratista asignada para la construcción física (`empresaColabDesc`). |
| 24 | `EMPRESA ADJUDICACION` | Empresa de Diseño / Adjudicación | Texto | Contratista adjudicada para la elaboración del diseño (`empresaColabDiseno`). |
| 25 | `ADELANTO` | Marca de Anticipo Financiero | Texto (`SI`/`NO`) | Indicador de concesión de adelanto financiero a la contrata (`hasAdelanto`). |
| 26 | `MARCA PARALIZACION` | Bandera de Paralización | Texto (`X` / ` `) | Marca activa si el expediente se encuentra detenido (`flagParalizacion`). |
| 27 | `FECHA PARALIZACION` | Fecha de Inicio de Suspensión | Fecha (`YYYY-MM-DD`) | Fecha en que se registró la paralización de la obra (`fechaParaLizacion`). |
| 28 | `MOTIVO PARALIZACION` | Causal de Paralización | Texto | Descripción formal de la causa de detención (`TipoMotivo`). |
| 29 | `FECHA DESPARALIZACION` | Fecha de Reactivación | Fecha (`YYYY-MM-DD`) | Fecha formal en que se reanudaron las actividades (`fechaDesParaLizacion`). |
| 30 | `SIROPE` | Estado en Plataforma SIROPE | Texto | Estado transaccional en el sistema corporativo externo (`estado_actual`). |
| 31 | `CODIGO DE TRABAJO` | Código de Orden SIROPE | Alfanumérico | Identificador unívoco de la orden de trabajo en SIROPE (`codigo`). |
| 32 | `COMENTARIO EMERGENCIA CAUSA CONOCIDA` | Glosa de Emergencia / Causa | Texto | Comentario operativo para obras de Crecimiento Vertical o emergencias (`comentario_emergencia`). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Ausencia de Registros Coincidentes** | `MSG-FIJ-001` | `ERR_ZERO_ROWS` | Gestión de Operaciones e Infraestructura | Interrumpe la creación del archivo CSV, evita la transmisión de cabeceras y finaliza la ejecución. | "No se encontraron registros de obras que coincidan con los criterios territoriales de su perfil." |
| **Caducidad de Sesión de Usuario** | `MSG-FIJ-002` | `ERR_SESSION_TIMEOUT` | Seguridad Informática y Control de Accesos | Bloquea la invocación, cancela la consulta a base de datos y redirige a la pantalla de autenticación. | "Su sesión ha expirado. Por favor, ingrese sus credenciales nuevamente." |
| **Privilegios Insuficientes en Módulo** | `MSG-FIJ-003` | `ERR_UNAUTHORIZED_ROLE` | Auditoría y Gobernanza de Seguridad | Deniega la ejecución del reporte y retorna notificación de acceso restringido al recurso. | "No cuenta con los privilegios requeridos para descargar el reporte maestro de Plan de Obras." |
| **Falla en Sistema de Archivos Temporal** | `MSG-FIJ-004` | `ERR_FILE_SYSTEM_WRITE` | Soporte Técnico y Arquitectura de Sistemas | Captura la excepción de permisos o espacio en disco, cancela el volcado y notifica la incidencia. | "No se pudo generar el archivo de reporte en el servidor. Por favor, comuníquese con el equipo de soporte." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

A continuación se formalizan las reglas de negocio vinculadas a este proceso, con base en el catálogo oficial de reglas de negocio:

### 7.1 RN-FIJ-001: Integridad y Unicidad de Obras de Red Fija
- **Código:** `RN-FIJ-001`
- **Descripción:** Toda obra registrada en la plataforma de Red Fija debe poseer un identificador unívoco de 13 caracteres alfanuméricos (`itemplan`), con asociación mandatoria a una central telefónica, subproyecto y zonal geográfica.
- **Impacto en el Extractor:** El reporte garantiza la consistencia del expediente maestro proyectando el código `itemplan` como clave primaria de conciliación en la columna 1.

### 7.2 RN-FIJ-004: Segregación Zonal y Territorial de Consultas
- **Código:** `RN-FIJ-004`
- **Descripción:** Las consultas y exportaciones de datos de infraestructura deben restringirse obligatoriamente a las zonales asignadas al operador en su contexto de sesión, garantizando que los supervisores zonales únicamente tengan visibilidad sobre obras de su jurisdicción técnica.
- **Impacto en el Extractor:** El método del repositorio aplica la cláusula de restricción territorial sobre la tabla de planes de obra (`po.idZonal IN (...)`), asegurando que la descarga contenga únicamente registros autorizados.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Territorial y Descarga del Maestro de Plan de Obra (Dump CSV)
- **Propósito Operativo:** Proveer a los gestores de infraestructura y analistas de operaciones un mecanismo centralizado y automatizado para generar y descargar en formato CSV la totalidad de expedientes de obras de Red Fija de su jurisdicción zonal, consolidando coordenadas georreferenciadas, fechas e hitos de diseño, ejecución, preliquidación, causales de paralización e integración con SIROPE.
- **Criterios de Entrada:** Invocación de la descarga mediante la ruta `/excelplan` por parte de un usuario debidamente autenticado con el permiso de catálogo `Extractor` [Permiso 28], recuperando su parámetro de zonales de sesión autorizadas (`zonasSession`).
- **Lógica de Decisión y Reglas de Negocio:**
  - Recuperar el identificador de usuario y las zonales asignadas desde el contexto de sesión.
  - Ejecutar la consulta relacional unificando planes de obra paquetizados y estándar con sus entidades asociadas de fase, central, empresa eléctrica, subproyecto, proyecto, zonal, contratistas, pre-diseño, paralizaciones y SIROPE.
  - Si el conjunto resultante contiene cero filas, abortar la generación del archivo sin transmitir cabeceras de descarga.
  - Si existen registros, crear el archivo físico `download/planobra/planobraCSV.csv` en el servidor, escribir la cabecera estándar de 32 columnas separadas por tabulaciones (`\t`) y volcar secuencialmente los registros con codificación de caracteres normalizada.
  - Emitir las cabeceras HTTP `Content-Type: text/csv` y `Content-Disposition: attachment;filename="planobraCSV.csv"`, transmitiendo el archivo al navegador del usuario.
- **Resultado y Efecto de Negocio:** El operador obtiene en su terminal un archivo CSV completo y normalizado con el historial operativo y financiero de sus obras para auditoría, conciliación y cálculo de indicadores de nivel de servicio.
- 📌 *Traza Legacy de Verificación:* Endpoint canónico `/excelplan` mapeado al método `generar_excelP()` en el controlador `controllers/cf_extractor/C_extractor.php`, con invocación a `getPlanObra($user, $var)` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos generados a través de esta capacidad constituyen el insumo primario para:
1. **Auditoría de Plazos y Cronogramas:** Las jefaturas de obra analizan la dispersión entre la fecha de creación (`FECHA CREACION IP`), fecha de inicio (`FECHA INICIO`), fecha prevista (`FECHA PREVISTA EJECUCION`) y fecha real de término (`FECHA TERMINO`) para medir la eficiencia constructiva de las contratas.
2. **Control de Obras Paralizadas:** Los coordinadores zonales identifican las obras marcadas con paralización activa (`MARCA PARALIZACION = 'X'`), revisando el motivo formal (`MOTIVO PARALIZACION`) y los días de suspensión transcurridos.
3. **Conciliación de Diseños y Contratistas:** Permite validar la congruencia entre la contratista ejecutora (`EMPRESA COLABORADORA`) y la adjudicataria del diseño de ingeniería (`EMPRESA ADJUDICACION`), auditando los hitos de adjudicación y culminación del diseño.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Maestro de Plan de Obra para Gestor de Red Fija
- **Dado que** un Gestor de Territorio de Red Fija se encuentra autenticado con sesión activa y posee concedido el permiso `Extractor` [Permiso 28],
- **Y** su perfil cuenta con zonales de supervisión asignadas que disponen de obras registradas en el sistema,
- **Cuando** solicita la descarga del reporte maestro accediendo a la ruta canónica `/excelplan`,
- **Entonces** el sistema consulta el repositorio maestro aplicando sus zonales de sesión como criterio de filtro,
- **Y** compila en el servidor el archivo `planobraCSV.csv` conteniendo la fila de cabecera con los 32 títulos normalizados desde `ITEMPLAN` hasta `COMENTARIO EMERGENCIA CAUSA CONOCIDA`,
- **Y** vuelca cada registro de obra con sus coordenadas, hitos cronológicos, estados de paralización e integración con SIROPE,
- **Y** transmite el archivo al navegador iniciando la descarga automática en su terminal de trabajo.

#### Escenario 2: Notificación y Control ante Inexistencia de Obras en la Jurisdicción
- **Dado que** un operador autorizado solicita la descarga del reporte maestro para su ámbito asignado,
- **Pero** la base de datos no contiene expedientes de obra que coincidan con sus zonales de sesión,
- **Cuando** el servicio orquestador ejecuta la consulta en el repositorio de datos,
- **Entonces** el sistema detecta que el conjunto de resultados contiene cero filas,
- **Y** no crea ni transmite el archivo CSV,
- **Y** emite la notificación formal `MSG-FIJ-001` evitando la generación de documentos en blanco.
