---
title: "Flujo de Proceso - Extractor Detalle de Plan de Obras (DetallePlan)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-279"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/exceldetalle"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Detalle de Plan de Obras (DetallePlan) (`/exceldetalle`)

> **Identificador del Flujo:** `FL-FIJ-RT-EXCELDETALLE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (`generar_excelD()`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (`getDetallePlan()`)  
> **Vista de Origen:** `vf_extractor/v_extractor.php`  
> **Permiso de Acceso:** Permiso de Catálogo `Extractor` [Permiso 28]  
> **Ruta Canónica:** `/exceldetalle`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-279`  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece la especificación técnica y funcional completa para el proceso de extracción, compilación y generación del reporte consolidado de **Detalle de Plan de Obras y Valorizaciones** (`DetallePlan.xls`). Este servicio permite a los gestores de infraestructura, auditores y empresas colaboradoras obtener una radiografía analítica integral de las obras registradas en el sistema, consolidando las órdenes de trabajo (`PO`), áreas operativas, proyectos, estados de ejecución, trazabilidad cronológica, empresas colaboradoras asignadas y las valorizaciones económicas tanto de Mano de Obra (`MO`) como de Materiales (`MAT`), incluyendo la identificación de Vales de Reserva (`VR`).

El mecanismo opera aplicando un filtrado estricto por la jurisdicción zonal del operador autenticado y, en el caso de las empresas colaboradoras, segregando la visibilidad para que únicamente tengan acceso a las obras y órdenes asignadas a su propia contrata, previniendo fuga de información comercial e industrial entre proveedores concurrentes.

### 1.2 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Integratel (TDP) | Gestor de Territorio y Obras | Jefatura de Operaciones y Mantenimiento | Contratista / EECC (Ingeniería y Obras) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud y Disparo de Extracción de Datos** | **A** | **R** | C | **R** | **S** |
| **2. Aplicación de Filtros Zonales y Segregación de Contrata** | **I** | **I** | I | **I** | **A / R** |
| **3. Extracción de Registros y Consolidación Económica** | **I** | **I** | I | **I** | **A / R** |
| **4. Compilación del Archivo Excel y Transmisión Segura** | **A** | **R** | I | **R** | **A / R** |

*Definición de Roles de Gobernanza:*
- **A (Accountable):** Responsable final de la exactitud de los datos y de la aprobación de las valorizaciones reportadas.
- **R (Responsible):** Operador que ejecuta el disparo de la extracción en la consola y descarga el consolidado.
- **C (Consulted):** Área técnica consultada en caso de discrepancias entre órdenes de trabajo y partidas.
- **I (Informed):** Destinatarios de los consolidados analíticos para conciliación presupuestal y control de avance.
- **S (Support):** Plataforma tecnológica encargada de la segregación de seguridad, procesamiento y serialización binaria.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma validada mediante credenciales corporativas o token de seguridad.
2. **Autorización RBAC:** El perfil del usuario debe contar con el permiso asignado en la matriz de seguridad para el módulo Extractor (`Extractor` [Permiso 28], dependiente del módulo padre `Reportes`).
3. **Zonales de Sesión Asignadas:** El usuario debe poseer al menos una zonal geográfica asignada en su perfil de sesión (`zonasSession`). Si el parámetro está indefinido o vacío, el extractor asume cobertura general únicamente si el rol posee alcance nacional sin restricción territorial.
4. **Segregación de Contratista (Perfil de Empresa Colaboradora):** Si el operador autenticado pertenece a una Empresa Colaboradora (perfil de contrata con rol asignado para EECC), el sistema captura automáticamente el código identificador de la contrata (`eeccSession`) para restringir la consulta SQL exclusivamente a sus asignaciones.
5. **Existencia de Registros Coincidentes:** Para la generación del archivo, la base de datos debe retornar al menos un registro en la tabla `detalleplan` que cumpla con los filtros de seguridad y no se encuentre descartado por los criterios de exclusión de órdenes de compra vinculadas.

### 2.2 Catálogo de Proyectos y Macro-Clasificación de Red Fija
El reporte abarca de manera transversal las obras ejecutadas bajo los proyectos y subproyectos formalizados en el catálogo maestro de Red Fija:

| Identificador | Proyecto Maestro | Tipología y Alcance de Infraestructura |
|:---:|:---|:---|
| `1` | **HFC** | Despliegue y mantenimiento de red híbrida de fibra óptica y cable coaxial para banda ancha urbana. |
| `2` | **MOVILES** | Infraestructura soporte para nodos móviles, estaciones base celulares y small cells. |
| `3` | **SISEGOS** | Servicios empresariales corporativos dedicados B2B para clientes institucionales. |
| `4` | **OBRA PUBLICA** | Obras por interferencias de vías públicas, reubicaciones municipales y convenios de infraestructura estatal. |
| `5` | **FTTH** | Despliegue masivo de redes troncales y de distribución 100% fibra óptica hasta el hogar. |

### 2.3 Catálogo Maestro de las 28 Estaciones Técnicas y Áreas de Red Fija
El campo `AREA` del archivo generado categoriza las órdenes de trabajo según la estación técnica de intervención física en la infraestructura de telecomunicaciones:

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

### 3.1 Proceso de Generación y Descarga Directa
El proceso de exportación se ejecuta en una única modalidad transaccional atómica de descarga en memoria:

1. **Paso 1: Disparo de la Petición:**
   El operador, desde la consola del módulo de Extractor o a través del enlace directo en la vista, activa el botón de descarga asociado a la ruta canónica `/exceldetalle`.
2. **Paso 2: Captura del Contexto de Sesión y Segregación:**
   El servicio orquestador recupera de la sesión del usuario los siguientes parámetros de control:
   - Identificador de la persona en sesión (`idPersonaSession`).
   - Identificador del perfil funcional (`idPerfilSession`).
   - Colección de zonas asignadas (`zonasSession`).
   - Si el perfil corresponde al rol de Empresa Colaboradora, se asigna el identificador de la contrata (`eeccSession`) como filtro mandatorio; en caso contrario, dicho parámetro permanece en blanco para permitir la visibilidad multiecontrata propia del personal de Integratel.
3. **Paso 3: Consulta al Repositorio Maestro:**
   Se invoca el método del repositorio especializado pasándole como parámetros la cadena de zonales y el identificador de la empresa colaboradora. El motor de datos ejecuta la combinación relacional entre las entidades de obras, órdenes de trabajo, proyectos, fases, estados, centrales y el repositorio de valorizaciones unificadas, excluyendo aquellas órdenes que ya cuentan con código de orden consolidado en el módulo transaccional de compras.
4. **Paso 4: Evaluación de Resultados:**
   - Si el conjunto de datos está vacío (0 registros retornados), el orquestador aborta la creación del archivo binario y notifica al usuario en pantalla mediante el mensaje de control formal: *"No se han encontrado registros"*.
   - Si el conjunto contiene uno o más registros, se procede inmediatamente a la inicialización del motor de hojas de cálculo.
5. **Paso 5: Construcción de la Hoja de Cálculo en Memoria:**
   - Se instancia el componente de generación de hojas de cálculo y se selecciona la hoja activa inicial.
   - Se asigna el título institucional a la pestaña de trabajo: `DetalelPlan`.
   - Se escribe la cabecera en la fila 1 (celdas `A1` a `W1`) con la codificación limpia de los 23 títulos de columna normalizados.
   - Se aplica el estilo corporativo de cabecera: tipografía `Calibri`, formato en negrita (`bold: true`) y color de texto negro sobre las celdas `A1:W1`.
   - Se itera el conjunto de registros incrementando el contador de filas a partir de la fila 2 y poblando celda por celda las 23 propiedades operativas y financieras correspondientes.
6. **Paso 6: Serialización y Transmisión Stream Binaria:**
   - Se define el nombre del archivo de salida: `DetallePlan.xls`.
   - Se establecen las cabeceras HTTP de respuesta:
     - `Content-Type: application/vnd.ms-excel`
     - `Content-Disposition: attachment;filename="DetallePlan.xls"`
     - `Cache-Control: max-age=0`
   - Se inicializa el escritor binario en formato de hoja de cálculo estándar y se transmite el contenido directamente hacia el flujo de salida de la conexión del navegador, completando la descarga en el equipo local del operador.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph FASE_1 ["Fase 1: Disparo y Contexto de Sesión"]
        A(["Inicio: Solicitud de Reporte DetallePlan"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Operador Posee Perfil de Contratista?"}
        C -- "Sí: Asignar Filtro de Contrata" --> D1["Restringir Consulta a Empresa Colaboradora de Sesión"]
        C -- "No: Acceso Integral Integratel" --> D2["Habilitar Consulta Multiempresa"]
        D1 --> E["Capturar Jurisdicción Zonal del Operador"]
        D2 --> E
    end

    subgraph FASE_2 ["Fase 2: Consulta y Consolidación de Obras"]
        E --> F["Consultar Repositorio Maestro de Obras y Valorizaciones"]
        F --> G{"¿Existen Registros para los Criterios?"}
        G -- "No: Resultado Vacío" --> H["Presentar Alerta Operativa: No se han encontrado registros"]
        H --> I(["Fin: Operación Cancelada"])
    end

    subgraph FASE_3 ["Fase 3: Generación de Archivo y Descarga"]
        G -- "Sí: Conjunto con Datos" --> J["Inicializar Motor de Hoja de Cálculo en Memoria"]
        J --> K["Configurar Pestaña y Estilos de Cabecera A1 a W1"]
        K --> L["Iterar y Poblar las 23 Columnas de Detalle de Obras"]
        L --> M["Establecer Cabeceras de Transmisión Binaria"]
        M --> N["Transmitir Archivo DetallePlan.xls al Navegador"]
        N --> O(["Fin: Descarga Exitosa de Matriz de Obras"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Red Fija
    participant Navegador as Consola Web HubLean
    participant Orquestador as Servicio Orquestador Extractor
    participant Repositorio as Repositorio Central de Obras
    participant Generador as Motor de Hoja de Cálculo

    Operador->>Navegador: Solicita descarga de Detalle de Obras (/exceldetalle)
    Navegador->>Orquestador: Transmite petición de generación de reporte
    Note over Orquestador: Evalúa zonales y pertenencia a empresa colaboradora
    Orquestador->>Repositorio: Solicita registros de detalle de plan con filtros aplicados
    Repositorio-->>Orquestador: Retorna conjunto de obras y valorizaciones vinculadas
    
    alt Conjunto de Registros Vacío
        Orquestador-->>Navegador: Emite mensaje de control: No se han encontrado registros
        Navegador-->>Operador: Muestra advertencia en pantalla
    else Registros Encontrados Conforme
        Orquestador->>Generador: Instancia documento y escribe 23 cabeceras estándar
        Orquestador->>Generador: Aplica formato Calibri Negrita en rango A1:W1
        loop Para cada obra registrada
            Orquestador->>Generador: Vuelca datos de trazabilidad y valorizaciones en fila N
        end
        Generador-->>Orquestador: Entrega payload binario serializado
        Orquestador-->>Navegador: Transmite flujo binario con cabeceras de descarga (DetallePlan.xls)
        Navegador-->>Operador: Almacena archivo Excel en el equipo local
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de Sesión
El servicio no requiere captura manual de formularios en pantalla para su ejecución básica, operando a partir de los datos inherentes al contexto de la sesión:

| Parámetro Funcional | Tipo de Dato | Origen / Ámbito | Regla de Validación y Comportamiento |
|---|---|---|---|
| `Identificador de Persona` | Numérico | Sesión de Usuario | Código único del operador que efectúa la descarga para auditoría. |
| `Perfil del Operador` | Numérico | Sesión de Usuario | Determina el nivel de acceso y si aplica segregación obligatoria por contrata. |
| `Jurisdicción Zonal` | Texto / Lista | Sesión de Usuario | Define la lista de zonales geográficas accesibles para el operador. |
| `Empresa Colaboradora` | Numérico / Texto | Sesión de Usuario | Identificador de la contrata asociada al perfil si pertenece a empresa externa. |

### 5.2 Estructura Exacta de las 23 Columnas del Archivo Generado
El reporte generado en memoria exporta rigurosamente las siguientes 23 columnas operativas y económicas verificadas en la traza física del sistema:

| N° | Columna en Archivo Excel | Nombre de Negocio | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código Itemplan | Alfanumérico (13) | Identificador unívoco del proyecto de obra en la red fija (`itemPlan`). |
| 2 | `PO` | Código de Orden de Trabajo | Alfanumérico | Identificador de la orden de trabajo (`poCod` / PTR vinculada). |
| 3 | `AREA` | Estación / Área Técnica | Texto | Descripción del área funcional o estación de red (`areaDesc`). |
| 4 | `PROYECTO` | Denominación del Proyecto | Texto | Nombre descriptivo del proyecto macro de inversión (`proyectoDesc`). |
| 5 | `SUBPROYECTO` | Denominación de Subproyecto | Texto | Clasificación específica de la tipología constructiva (`subProyectoDesc`). |
| 6 | `SISEGO TROBA` | Indicador Sisego / Troba | Alfanumérico | Código de referencia del servicio corporativo Sisego o troba de red (`indicador`). |
| 7 | `FECHA INICIO` | Fecha de Inicio de Obra | Fecha (`YYYY-MM-DD`) | Fecha formal programada o ejecutada para el inicio de actividades en campo (`fechaInicio`). |
| 8 | `FECHA PREVISTA` | Fecha Prevista de Ejecución | Fecha (`YYYY-MM-DD`) | Plazo límite comprometido para la entrega física de la obra (`fechaPrevEjec`). |
| 9 | `FECHA LIQUIDACION` | Fecha de Ejecución / Liquidación | Fecha (`YYYY-MM-DD`) | Fecha real en la que concluyeron las labores operativas de campo (`fechaEjecucion`). |
| 10 | `FECHA CANCELACION` | Fecha de Cancelación | Fecha (`YYYY-MM-DD`) | Fecha de anulación formal del expediente en caso de suspensión definitiva (`fechaCancelacion`). |
| 11 | `ESTADO` | Estado Operativo de la Orden | Texto | Estado transaccional en plataforma unificada (`est_innova`). |
| 12 | `TITULO` | Título del Trabajo | Texto | Glosa descriptiva del alcance específico asignado a la cuadrilla (`titulo_trabajo`). |
| 13 | `JEFATURA` | Jefatura Territorial | Texto | Unidad de supervisión técnica zonal responsable del seguimiento (`jefatura`). |
| 14 | `ZONAL` | Zonal Geográfica | Texto | Jurisdicción administrativa donde se localiza el tendido de red (`zonal`). |
| 15 | `MDF` | Código de Central / MDF | Alfanumérico | Distribuidor general o central de cabecera a la que pertenece el circuito (`mdf`). |
| 16 | `GRAFO` | Código de Grafo de Red | Alfanumérico | Identificador del tramo topológico de la red paquetizada (`grafo`). |
| 17 | `EMP. COLABORADORA` | Empresa Colaboradora | Texto | Razón social o denominación de la contrata encargada de la ejecución (`eecc`). |
| 18 | `VALORIZ MANO DE OBRA` | Valorización de Mano de Obra | Decimal | Importe económico acumulado por concepto de partidas de mano de obra (`valoriz_m_o`). |
| 19 | `VALORIZ MATERIAL` | Valorización de Materiales | Decimal | Costo económico correspondiente a materiales y equipos consumidos (`valoriz_material`). |
| 20 | `VR` | Vale de Reserva Asignado | Alfanumérico | Número de documento SAP del vale de reserva de materiales imputado (`vr`). |
| 21 | `FECHA ULT. ESTADO` | Fecha del Último Estado | Marca Temporal | Marca cronológica de la última transición de estado registrada (`f_ult_est`). |
| 22 | `FECHA CREACION` | Fecha de Registro de Propuesta | Marca Temporal | Fecha y hora en la que se generó la propuesta operativa inicial (`f_creac_prop`). |
| 23 | `USUARIO` | Usuario de Registro | Alfanumérico | Identificador del operador o sistema que matriculó el registro en la plataforma (`usu_registro`). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Ausencia de Registros Coincidentes** | `MSG-FIJ-001` | La consulta a base de datos retorna cero filas tras filtrar por zona y contrata. | Gestión de Operaciones e Infraestructura | Interrumpe la creación del libro Excel, aborta el envío de cabeceras de descarga y despliega texto directo. | "No se han encontrado registros" |
| **Caducidad de Sesión de Usuario** | `MSG-FIJ-002` | El token o identificador de persona de sesión es nulo o expiró por inactividad. | Seguridad Informática y Control de Accesos | Bloquea la invocación, cancela la consulta a base de datos y redirige a la pantalla de ingreso corporativo. | "Su sesión ha expirado. Por favor, ingrese sus credenciales nuevamente." |
| **Privilegios Insuficientes en Módulo** | `MSG-FIJ-003` | El usuario autenticado carece del permiso de Extractor en su perfil RBAC. | Auditoría y Gobernanza de Seguridad | Deniega la ejecución del reporte y retorna notificación de acceso restringido al recurso. | "No cuenta con los privilegios requeridos para descargar el reporte de Detalle de Plan de Obras." |
| **Sobrecarga de Memoria en Serialización** | `MSG-FIJ-004` | El volumen de registros extraídos satura la capacidad asignada en memoria del entorno. | Soporte Técnico y Arquitectura de Sistemas | Captura la excepción de asignación de memoria, cancela el volcado y notifica necesidad de acotar filtros. | "El volumen de información solicitado supera la capacidad del reporte en línea. Por favor, acote la consulta mediante los filtros del sistema." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
El acceso al servicio de exportación está regulado por la directiva de seguridad del catálogo de permisos:
- **Permiso Requerido:** Identificador de Catálogo `Extractor` [Permiso 28], categorizado funcionalmente dentro del árbol de `Reportes`.
- **Familias de Perfiles Autorizados:** Roles de ingeniería de planta externa, supervisores de obras, coordinadores de contratas, validadores paquetizados y administradores de despliegue.

### 7.2 Segregación de Datos por Contrata y Territorio
- **Aislamiento de Empresa Colaboradora:** Con el propósito de resguardar la confidencialidad de tarifas, recursos humanos y volúmenes entre proveedores, los usuarios asociados a empresas contratistas externas solo pueden consultar y descargar órdenes de trabajo donde el identificador de la contrata ejecutora coincida exactamente con la asignada en su credencial de sesión.
- **Segregación Zonal:** Los analistas zonales únicamente reciben información de las obras emplazadas dentro de los distritos y centrales pertenecientes a sus zonales habilitadas.

### 7.3 Optimización y Streaming Binario
- **Transmisión Eficiente:** La generación del archivo binario `DetallePlan.xls` se realiza mediante flujo directo hacia el cliente (`php://output`), minimizando la persistencia de archivos temporales huérfanos en los discos del servidor.
- **Políticas de Encabezado Anti-Caché:** Se fuerzan encabezados HTTP que prohíben el almacenamiento en servidores proxy intermedios (`Cache-Control: max-age=0`), asegurando que los datos financieros descargados reflejen la línea base más reciente.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Segregada y Descarga del Detalle de Plan de Obras (DetallePlan)
- **Propósito Operativo:** Brindar a los operadores de Integratel y a las empresas colaboradoras un mecanismo automatizado para descargar en formato de hoja de cálculo la matriz completa de órdenes de trabajo, seguimiento de estados de obra y valorizaciones de mano de obra y materiales, asegurando la privacidad entre contratas y el filtrado por ámbito territorial.
- **Criterios de Entrada:** Disparo de la acción de descarga por un usuario autenticado con Permiso de Extractor, recuperando de forma transparente sus variables de sesión de zonales autorizadas y empresa colaboradora.
- **Lógica de Decisión y Reglas de Negocio:**
  - Si el usuario pertenece a una Empresa Colaboradora, aplicar de forma obligatoria el identificador de contrata a la consulta SQL.
  - Ejecutar la consulta al repositorio maestro unificando `detalleplan`, `planobra`, `web_unificada` y entidades asociadas de proyectos y fases.
  - Si la consulta resulta vacía, responder con la notificación formal `MSG-FIJ-001` (*"No se han encontrado registros"*).
  - Si existen datos, inicializar el documento con el título `DetalelPlan`, formatear la cabecera en `Calibri` negrita y serializar las 23 columnas exactas con el detalle de cada obra.
  - Transmitir la descarga como archivo adjunto bajo el nombre `DetallePlan.xls`.
- **Resultado y Efecto de Negocio:** El operador obtiene en su terminal de trabajo un archivo Excel que consolida el estatus técnico, cronológico y financiero de sus obras asignadas para labores de control operativo y liquidación económica.
- 📌 *Traza Legacy de Verificación:* Endpoint canónico `/exceldetalle` mapeado al método `generar_excelD()` en el controlador `controllers/cf_extractor/C_extractor.php` y consulta `getDetallePlan()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos generados a través de esta capacidad constituyen el insumo primario para:
1. **Auditoría y Conciliación de Valorizaciones:** Los equipos de control de gestión contrastan los montos de mano de obra y materiales (`VALORIZ MANO DE OBRA`, `VALORIZ MATERIAL`) frente a las facturas y expedientes de liquidación presentados por las contratas.
2. **Seguimiento Logístico de Materiales:** El área de compras y logística utiliza la referencia del Vale de Reserva (`VR`) para verificar las reservas imputadas en los almacenes centrales contra el consumo real en obra.
3. **Control de Plazos Operativos:** La oficina de proyectos supervisa las desviaciones entre la fecha de inicio (`FECHA INICIO`), la fecha prevista (`FECHA PREVISTA`) y la fecha real de liquidación (`FECHA LIQUIDACION`) para calcular los indicadores de nivel de servicio (SLA).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Detalle de Plan de Obras para Gestor de Integratel
- **Dado que** un Gestor de Territorio de Integratel cuenta con sesión activa y tiene concedido el Permiso de Catálogo `Extractor` [Permiso 28],
- **Y** su perfil posee zonales de supervisión asignadas que cuentan con obras registradas en la base de datos,
- **Cuando** solicita la descarga del reporte accediendo a la ruta `/exceldetalle`,
- **Entonces** el sistema consulta el repositorio maestro aplicando sus zonales de sesión sin restricción de empresa colaboradora,
- **Y** compila un archivo Excel titulado `DetallePlan.xls` con la pestaña `DetalelPlan`,
- **Y** formatea la fila de cabecera en negrita con los 23 títulos normalizados desde `ITEMPLAN` hasta `USUARIO`,
- **Y** completa las filas con la información de trazabilidad y valorizaciones de cada orden de trabajo, iniciando la descarga en su terminal.

#### Escenario 2: Extracción con Segregación Obligatoria para Operador de Empresa Colaboradora
- **Dado que** un usuario perteneciente a una Empresa Colaboradora se encuentra debidamente autenticado en la plataforma,
- **Y** su perfil de usuario contiene asignada la empresa colaboradora correspondiente en su contexto de sesión,
- **Cuando** ejecuta la solicitud de generación del reporte a través de la ruta `/exceldetalle`,
- **Entonces** el sistema restringe automáticamente la extracción de datos filtrando únicamente aquellas órdenes asignadas a su empresa colaboradora,
- **Y** genera el archivo `DetallePlan.xls` omitiendo cualquier registro u obra de contratistas concurrentes,
- **Y** entrega la hoja de cálculo con los importes de mano de obra y materiales correspondientes exclusivamente a su alcance contractual.

#### Escenario 3: Notificación de Control ante Ausencia de Registros
- **Dado que** un operador autorizado solicita la descarga del reporte para su jurisdicción zonal,
- **Pero** la base de datos no contiene órdenes ni planes de obra que coincidan con sus criterios de asignación,
- **Cuando** el servicio orquestador ejecuta la consulta en el repositorio de datos,
- **Entonces** el sistema detecta que el conteo de resultados es igual a cero,
- **Y** cancela la construcción del libro de trabajo en memoria,
- **Y** muestra en pantalla el mensaje de control formal: *"No se han encontrado registros"*.
