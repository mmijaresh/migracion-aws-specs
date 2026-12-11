---
title: "Flujo de Proceso - Extractor Reporte Consolidado de Licencias Municipales y Entidades (CSV)"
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
    - "HU-FIJ-086"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/makeCSVLic"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarExcelLic"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Consolidado de Licencias Municipales y Entidades (CSV) (`/makeCSVLic`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_LICENCIAS_RESUMEN`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generarExcelLic`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getReporteLicencia`)  
> **Ruta Canónica:** `/makeCSVLic` | **Permiso DB Vinculado:** Extractor (`extrac` [ID: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-086` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza las directrices funcionales, de gobernanza y de trazabilidad operacional para la extracción masiva y descarga del **Reporte Consolidado de Licencias Municipales y Entidades (CSV)** a través del endpoint `/makeCSVLic`.

El servicio consolida la trazabilidad y métricas de avance de licencias municipales y autorizaciones de vía pública tramitadas ante entidades edilicias y gubernamentales para proyectos de Planta Externa (estaciones Coaxial y Fibra Óptica), cuantificando para cada obra el total de entidades requeridas, entidades en gestión activa y entidades concluidas con resolución municipal favorable.

### 1.2 Alcance del Proceso
El alcance operacional comprende:
1. La consulta consolidada de todas las obras activas de Red Fija con estaciones técnicas sujetas a tramitación de permisos de vía pública.
2. El cruce relacional entre las obras matrices (`planobra`), proyectos (`proyecto`), subproyectos (`subproyecto`), zonales (`zonal`), centrales operativas (`central` y `pqt_central`), empresas colaboradoras (`empresacolab`) y las fases de inversión (`fase`).
3. La agregación cuantitativa de entidades municipales gestionadas, concluidas y totales registradas en el detalle de licencias (`itemplan_estacion_licencia_det`).
4. La identificación de responsables de registro y validación técnica con sus respectivas marcas de tiempo.
5. La generación y descarga directa de un archivo estructurado delimitado por tabulaciones (`\t`) con codificación limpia UTF-8 y registro de evento en la bitácora de auditoría institucional.

### 1.3 Matriz RACI Institucional

| Actividad Operativa / Fase | Gestor de Obra [ID: 92] | Jefe de Obra EECC [ID: 91] | Gestor de Licencias [ID: 78] | Control Operacional [ID: 51] | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Selección de Módulo y Solicitud de Extracción** | **A / R** | C | C | I | **S** |
| **2. Verificación de Permisos y Control de Sesión** | I | I | I | I | **A / R** |
| **3. Extracción y Agregación Cuantitativa de Entidades** | I | I | I | I | **A / R** |
| **4. Formateo y Ensamblado de Columnas Operativas** | I | I | I | I | **A / R** |
| **5. Descarga de Archivo Estructurado y Registro de Trazabilidad** | **A** | I | I | I | **R / S** |

*Definiciones RACI:* **R** = Responsable de ejecución (*Responsible*), **A** = Aprobador de la entrega (*Accountable*), **C** = Consultado para coordinación (*Consulted*), **I** = Informado del resultado (*Informed*), **S** = Soporte del servicio (*Support*).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Sesión
1. **Autenticación Válida:** El usuario debe contar con una sesión activa y autenticada en la plataforma HubLean / PlanObra 2.0 mediante un token corporativo vigente (`RN-GLO-001`, `RN-GLO-002`).
2. **Rol y Permisos Autorizados:** El operador debe tener asignado el perfil organizativo con permiso para el módulo de Extractor de Datos (`extrac` [ID: 28]).
3. **Existencia de Obras con Detalle de Licencias:** Deben existir registros en el sistema vinculados a obras de Red Fija con detalle en `itemplan_estacion_licencia_det` asociadas a un Itemplan activo (`RN-FIJ-001`).
4. **Filtros de Exclusión Operativa:** La consulta extrae expedientes de obras que no se encuentren en estados preliminares o cancelados (`idEstadoPlan NOT IN (1, 2, 8)`), acotando la extracción a estaciones que gestionan permisos de infraestructura pública: `COAXIAL` [Estación 02] y `FO` [Estación 05] (`RN-FIJ-004`).

### 2.2 Catálogo Maestro de Estaciones de Red Fija
El sistema valida y clasifica las estaciones técnicas de acuerdo con el catálogo de infraestructura de telecomunicaciones de Red Fija:

| ID Estación | Código Técnico | Nombre de la Estación | Aplica Licencia | Descripción de la Infraestructura |
|:---:|---|---|:---:|---|
| **1** | `UM` | Última Milla | No | Conexión terminal hacia el cliente final |
| **2** | `COAXIAL` | Red Coaxial | **Sí** | Red de distribución de cable coaxial (Planta Externa) |
| **3** | `ALIMENTADOR` | Cable Alimentador | No | Cable principal de distribución troncal |
| **4** | `DISTRIBUIDOR` | Distribuidor Principal | No | Bastidor de derivación en central o nodo |
| **5** | `FO` | Fibra Óptica | **Sí** | Despliegue de red de transporte y acceso de fibra óptica |
| **6** | `FO_DIST` | Fibra Óptica Distribución | No | Segmento secundario de derivación óptica |
| **7** | `FO_ALIM` | Fibra Óptica Alimentación | No | Troncal principal de enlace óptico |
| **8** | `POSTES` | Postes y Apoyos | No | Soportería aérea para tendido de cables |
| **9** | `CANALIZACION` | Canalización y Ductería | No | Infraestructura subterránea de canalización |
| **10** | `CAMARAS` | Cámaras Subterráneas | No | Registros de inspección y empalme bajo calzada |
| **11** | `ENERGIA` | Fuerza y Climatización | No | Equipamiento de soporte eléctrico y respaldo |
| **12** | `EQUIPOS` | Equipamiento Activo | No | Routers, switches, OLTs y cabeceras de red |
| **13** | `TRANSMISION` | Enlaces de Transmisión | No | Medios de transporte de alta capacidad |
| **14** | `RADIO` | Radioenlaces | No | Enlaces inalámbricos punto a punto o multipunto |
| **15** | `TORRES` | Estructuras Elevadas | No | Mástiles y torres de soporte de antenas |
| **16** | `CLIENTE` | Instalación en Cliente | No | Acometidas y terminales en predio del abonado |
| **17** | `EMPALMES` | Cajas de Empalme | No | Cierres de protección de empalmes ópticos/cobre |
| **18** | `TERMINALES` | Cajas Terminales (CTO) | No | Puntos de dispersión óptica hacia abonados |
| **19** | `NODO` | Nodo de Red | No | Gabinete concentrador intermedio |
| **20** | `CENTRAL` | Central Telefónica | No | Infraestructura de cabecera principal |
| **21** | `MDF` | Repartidor Principal | No | Distribuidor general de cables en central |
| **22** | `ODF` | Distribuidor Óptico | No | Bastidor de terminación de fibra óptica |
| **23** | `SPLITTER` | Divisores Ópticos | No | Elementos pasivos de división de potencia óptica |
| **24** | `MUFA` | Cierre Hermético | No | Domos de sellado para empalmes subterráneos/aéreos |
| **25** | `CABINA` | Cabina de Exterior | No | Armarios intemperie de distribución |
| **26** | `REPETIDOR` | Estación Repetidora | No | Regeneradores de señal intermedia |
| **27** | `GESTORA` | Infraestructura Gestora | No | Plataformas de supervisión y telemetría |
| **28** | `SATELITAL` | Enlace Satelital | No | Estaciones terrenas de contingencia remota |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Pestaña / Modalidad: Extracción Masiva de Licencias Municipales
El módulo opera mediante un disparador de exportación directa que no requiere formularios intermedios una vez concedidos los privilegios de acceso:

1. **Paso 1: Solicitud de Extracción Masiva:**
   El operador (Gestor de Obra o Gestor de Licencias) hace clic en el botón o enlace de exportación correspondiente al Reporte de Licencias (`/makeCSVLic`).

2. **Paso 2: Validación de Seguridad y Filtros de Consulta:**
   El controlador backend verifica los privilegios de sesión (`RN-GLO-001`). Si la sesión es inválida, rechaza la operación con código formal `MSG-FIJ-001`. A continuación, invoca el método `getReporteLicencia()` del modelo de extracción.

3. **Paso 3: Ejecución de Consulta Agregada en Repositorio de Datos:**
   El motor de datos ejecuta la consulta relacional con agregación `UNION ALL` para abarcar tanto proyectos regulares como paquetizados:
   - Filtra exclusivamente estaciones técnicas que requieren licencias: `COAXIAL` [Estación 02] y `FO` [Estación 05] (`RN-FIJ-004`).
   - Excluye estados preliminares o dados de baja: `idEstadoPlan NOT IN (1, 2, 8)`.
   - Realiza subconsultas correlacionadas `LEFT JOIN` para obtener:
     * `cant_ent_concluidas`: Total de entidades con resolución municipal formal (`flg_validado IN (2, 3)` y comprobante PDF digitalizado).
     * `total_entidades`: Total de entidades edilicias asignadas al expediente (`idEntidad != 0`).
     * `total_ent_gestionadas`: Total de entidades con trámite iniciado o en gestión activa (`flg_validado IN (1, 2, 3)` y comprobante registrado).

4. **Paso 4: Evaluación de Disponibilidad de Datos:**
   - Si la consulta no retorna registros, el sistema interrumpe el flujo y muestra el mensaje operativo `MSG-FIJ-004` (*"No se han encontrado registros"*).
   - Si existen registros disponibles, procede a inicializar la escritura en el archivo temporal persistido en servidor.

5. **Paso 5: Construcción de la Trama y Descarga Directa:**
   - Escribe la fila de cabecera con los 17 nombres canónicos de columnas separados por tabulador (`\t`).
   - Itera los registros decodificando caracteres especiales (UTF-8) y escribiendo cada línea con el delimitador oficial.
   - Configura las cabeceras de transporte para archivo descargable (`Content-Type: text/csv`, `Content-Disposition: attachment; filename=...`).
   - Emite el archivo para descarga inmediata en el navegador del operador.

6. **Paso 6: Registro de Auditoría y Trazabilidad:**
   - Inserta la marca de auditoría institucional `EXTRACTOR/LICENCIAS` en la bitácora del sistema.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    Inicio([Inicio: Operador solicita Reporte de Licencias]) --> ValidaSesion{¿Cuenta con sesión activa y rol autorizado?}
    
    ValidaSesion -- No --> BloqueoAcceso[Bloquear acceso y redireccionar a autenticación institucional]
    BloqueoAcceso --> FinError([Fin: Operación denegada])
    
    ValidaSesion -- Sí --> ConsultaBD[Consultar expedientes de obras activas con detalle de licencias]
    
    ConsultaBD --> EvaluaRegistros{¿Existen registros que cumplan las condiciones?}
    
    EvaluaRegistros -- No --> NotificaVacio[Emitir notificación: No se han encontrado registros]
    NotificaVacio --> FinVacio([Fin: Extracción sin contenido])
    
    EvaluaRegistros -- Sí --> IniciaArchivo[Crear archivo temporal de exportación en servidor]
    IniciaArchivo --> EscribeCabecera[Escribir cabecera oficial con 17 columnas de negocio]
    EscribeCabecera --> IteraFilas[Formatear e insertar tuplas de obras y métricas de licencias]
    IteraFilas --> TransmiteDescarga[Transmitir flujo delimitado al navegador del operador]
    TransmiteDescarga --> RegistraAuditoria[Registrar evento de extracción en bitácora de auditoría institucional]
    RegistraAuditoria --> FinExito([Fin: Reporte consolidado descargado exitosamente])
```

### 4.2 Diagrama de Secuencia Operativa (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Licencias / Obra
    participant Front as Consola de Reportes HubLean
    participant Core as Servicio Orquestador de Extracción
    participant Repo as Repositorio Central de Obras
    participant Auditoria as Bitácora Institucional de Auditoría

    Operador->>Front: Selecciona opción de Reporte Maestro de Licencias
    Front->>Core: Solicita descarga de reporte consolidado (/makeCSVLic)
    
    Core->>Core: Valida credenciales vigentes y perfil operativo
    alt Credenciales inválidas o expiradas
        Core-->>Front: Notifica rechazo de autenticación
        Front-->>Operador: Muestra alerta de acceso no autorizado
    else Autorización confirmada
        Core->>Repo: Consulta consolidada de obras y licencias de Planta Externa
        Repo-->>Core: Retorna registros consolidados de licencias y entidades
        
        alt Sin registros disponibles
            Core-->>Front: Notifica ausencia de registros operativos
            Front-->>Operador: Muestra aviso: No se han encontrado registros
        else Registros encontrados
            Core->>Core: Estructura archivo delimitado con las 17 columnas canónicas
            Core->>Front: Transmite archivo delimitado para descarga directa
            Core->>Auditoria: Registra evento formal EXTRACTOR/LICENCIAS
            Front-->>Operador: Entrega archivo consolidado de licencias
        end
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz de Usuario
El acceso al reporte se realiza desde la interfaz centralizada de reportes mediante los siguientes componentes funcionales:

| Identificador de Control | Tipo de Control | Etiqueta en Pantalla | Acción Funcional |
|---|---|---|---|
| `btnDescargarLicCsv` | Botón de Acción | Descargar Reporte Licencias (CSV) | Invoca la ruta `/makeCSVLic` para descarga directa |
| `lblTituloModulo` | Etiqueta Informativa | Extractor de Reportes Oficiales | Título de la consola de reportes |
| `pnlReportesLic` | Panel Contenedor | Reportes de Gestión de Permisos | Contenedor de opciones de licencias y autorizaciones |

### 5.2 Estructura del Archivo Generado (17 Columnas Oficiales)
El archivo descargado presenta delimitación por tabulaciones (`\t`) con codificación de texto limpia y contiene exactamente los 17 campos canónicos de negocio:

| N° | Cabecera Oficial | Campo Origen en Base de Datos | Tipo de Dato | Descripción de Negocio y Regla de Transformación |
|:---:|---|---|---|---|
| **1** | `ITEMPLAN` | `row->itemPlan` | Alfanumérico (13) | Identificador unívoco de la obra de Red Fija (`RN-FIJ-001`) |
| **2** | `ESTACION` | `row->estacionDesc` | Texto (50) | Nombre de la estación técnica (`COAXIAL` o `FO`) |
| **3** | `ENT. GEST` | `row->total_ent_gestionadas` | Numérico Entero | Total de entidades edilicias con trámite en curso (`flg_validado IN (1, 2, 3)`) |
| **4** | `ENT. CONCLUIDAS.` | `row->cant_ent_concluidas` | Numérico Entero | Total de entidades con resolución favorable concluida (`flg_validado IN (2, 3)`) |
| **5** | `TOTAL. ENT.` | `row->total_entidades` | Numérico Entero | Total de entidades municipales asignadas a la obra |
| **6** | `FASE` | `row->faseDesc` | Texto (50) | Fase anual de despliegue e inversión |
| **7** | `INDICADOR` | `row->indicador` | Alfanumérico (50) | Código de seguimiento operativo / proyecto de red |
| **8** | `SUBPROYECTO` | `row->subProyectoDesc` | Texto (100) | Denominación del subproyecto específico de telecomunicaciones |
| **9** | `ZONAL` | `row->zonalDesc` | Texto (50) | Zona geográfica o territorial asignada a la obra |
| **10** | `EECC` | `row->empresaColabDesc` | Texto (100) | Nombre de la Empresa Colaboradora adjudicada |
| **11** | `JEFATURA` | `row->jefatura` | Texto (50) | Jefatura zonal de operaciones (`LIMA` o jefatura provincial) |
| **12** | `FEC. PREVISTA` | `row->fechaPrevEjec2` | Fecha (`YYYY-MM-DD`) | Fecha estimada de ejecución y término de obra |
| **13** | `ESTADO PLAN` | `row->estadoPlanDesc` | Texto (50) | Estado administrativo actual de la obra |
| **14** | `FECHA REGISTRO` | `row->fecha_registro` | Fecha/Hora | Marca de tiempo del registro inicial de la solicitud de licencia |
| **15** | `USUARIO REGISTRO` | `row->usuario_reg` | Texto (100) | Nombre completo del analista que ingresó el expediente |
| **16** | `FECHA VALIDADO` | `row->fecha_valida` | Fecha/Hora | Marca de tiempo de la validación técnica municipal |
| **17** | `USUARIO VALIDADO` | `row->usuario_valida` | Texto (100) | Nombre completo del analista que validó el expediente |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Escenario Operativo | Código Formal SSOT | Tipo de Evento | Mensaje en Interfaz / Respuesta del Sistema | Acción Correctiva de Negocio |
|---|---|---|---|---|
| **Intento de acceso sin sesión activa** | `MSG-FIJ-001` | Seguridad / Acceso | *"Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente."* | Redireccionar al módulo de inicio de sesión corporativo |
| **Acceso a módulo sin rol autorizado** | `MSG-FIJ-002` | Permisos / RBAC | *"No cuenta con los privilegios requeridos para descargar reportes del extractor institucional."* | Notificar al usuario y registrar intento no autorizado |
| **Error en consulta de base de datos** | `MSG-FIJ-003` | Infraestructura | *"Ocurrió un error al procesar la consulta consolidada de licencias. Intente más tarde."* | Notificar al administrador y registrar traza de fallo |
| **Consulta sin registros coincidentes** | `MSG-FIJ-004` | Control de Negocio | *"No se han encontrado registros"* | Informar en pantalla que no existen obras en el periodo consultado |

---

## 7. Reglas de Negocio Vinculadas

| Código Formal SSOT | Nombre de la Regla | Dominio | Descripción Operativa y Gobernanza |
|---|---|---|---|
| `RN-GLO-001` | Control de Sesión y Autenticación Corporativa | Global | Toda petición debe provenir de un usuario con sesión autenticada y activa en el ecosistema HubLean. |
| `RN-GLO-002` | Control de Acceso por Roles (RBAC) | Global | El acceso a módulos administrativos requiere la asignación previa del perfil institucional autorizado. |
| `RN-FIJ-001` | Trazabilidad Obligatoria por Itemplan | Fija | Todo expediente de obra y tramitación de licencias debe estar asociado a un identificador único de obra de 13 dígitos. |
| `RN-FIJ-004` | Gestión de Licencias Municipales por Estación | Fija | La gestión y control de permisos edilicios aplica a obras con despliegue físico en estaciones de Planta Externa (`COAXIAL` y `FO`). |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte Consolidado de Licencias [HU-FIJ-086]
* **Propósito Operativo:** Proveer a los analistas de gestión de licencias, supervisores de obra y coordinadores zonales una herramienta de extracción masiva que consolide el avance de tramitación municipal por obra, cuantificando el total de entidades requeridas, gestionadas y concluidas para asegurar la viabilidad regulatoria de los despliegues de Planta Externa.
* **Criterios de Entrada:** Invocación del servicio `/makeCSVLic` mediante el envío del formulario seguro por parte de un usuario con sesión activa y privilegios operativos autorizados en el Módulo Extractor de Red Fija.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar la vigencia de la sesión y las facultades del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro los expedientes de licencias de obra de Red Fija vinculados a un Itemplan activo (`RN-FIJ-001`), excluyendo obras en fases preliminares o canceladas (`idEstadoPlan NOT IN (1, 2, 8)`).
  - Cruzar las obras con las estaciones técnicas autorizadas (`COAXIAL` y `FO`) y agregar cuantitativamente las entidades concluidas (`cant_ent_concluidas`), entidades gestionadas (`total_ent_gestionadas`) y total de entidades (`total_entidades`).
  - Evaluar la existencia de registros: si el conjunto es vacío, emitir la notificación formal `MSG-FIJ-004` (*"No se han encontrado registros"*); si existen datos, inicializar la escritura del archivo plano en disco.
  - Escribir la cabecera oficial conteniendo exactamente las 17 columnas de negocio con delimitador tabulación (`\t`) e iterar las tuplas normalizando caracteres especiales.
  - Transmitir el archivo mediante cabeceras binarias `Content-Type: text/csv` y registrar la marca de auditoría `EXTRACTOR/LICENCIAS` en la bitácora institucional.
* **Resultado y Efecto de Negocio:** Generación y descarga directa en el equipo del usuario del archivo estructurado con las 17 columnas canónicas de avance de licencias, acompañado del registro de auditoría persistido en el sistema.
* 📌 *Traza Legacy de Verificación:* Método `generarExcelLic()` en `controllers/cf_extractor/C_extractor.php`, consumiendo el método `getReporteLicencia()` en `models/mf_extractor/M_extractor.php`.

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
