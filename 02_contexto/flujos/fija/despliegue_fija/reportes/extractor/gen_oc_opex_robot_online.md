---
title: "Flujo de Proceso - Extractor Reporte de Órdenes de Compra Opex Robot Online"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-282"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/genOcOpexRobotOnline"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Órdenes de Compra Opex Robot Online (`/genOcOpexRobotOnline`)

> **Identificador del Flujo:** `FL-FIJ-RT-GEN_OC_OPEX_ROBOT_ONLINE`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`)  
> **Módulo Funcional:** Extractor Analítico y Reportes de Órdenes de Compra Opex  
> **Ruta de Invocación:** `/genOcOpexRobotOnline`  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`genOcOpexRobotOnline()`)  
> **Vista Asociada:** `views/vf_extractor/v_extractor.php`  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (`getBandejaSolOCRobotOpex`)  
> **Épica Madre (Jira):** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-282`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Homologación:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo y Propósito Operacional
El presente flujo formaliza la especificación funcional y el diseño de interacción para la extracción masiva y transmisión streaming del reporte de seguimiento de órdenes de compra Opex automatizadas mediante robot RPA (`/genOcOpexRobotOnline`).

El propósito de negocio es dotar a los analistas de control de gestión, supervisores territoriales de planta externa, coordinadores de planeamiento y robots automatizados de una herramienta ágil, confiable y segura para auditar en tiempo real el ciclo de vida de las solicitudes de orden de compra asociadas a gastos operativos (Opex). Este extractor consolida las 27 columnas operativas oficiales requeridas por el negocio, incluyendo la evaluación del quiebre presupuestal, el contrato marco vigente, el centro de costo (CECO), la cuenta contable y la trazabilidad de interacciones con el motor robótico RPA.

### 1.2 Alcance del Proceso
El alcance comprende:
- Validación previa de la identidad operativa del usuario autenticado en la plataforma corporativa.
- Aplicación de políticas de segregación de datos por Empresa Colaboradora (contratista EECC), restringiendo el universo de consulta si el perfil del operador pertenece a un colaborador externo.
- Extracción de registros elegibles para automatización robótica (subproyectos con bandera activa de robot RPA).
- Inclusión dinámica de las 7 columnas especializadas de auditoría y descargo de robot para usuarios de supervisión y gestión, omitiéndolas selectivamente para cuentas de servicio robotizadas de ingesta transaccional directa.
- Marcación de auditoría en base de datos para solicitudes procesadas por robots e inserción del registro inmutable en la bitácora de trazabilidad de extracciones.
- Emisión inmediata del archivo tabular `reporte_robot_opex.csv` delimitado por tabulaciones mediante flujo continuo de datos directamente hacia el navegador del cliente.

### 1.3 Matriz RACI de Gobernanza Operacional
La asignación de responsabilidades sobre las actividades del extractor se establece de acuerdo con los roles funcionales oficiales del catálogo de permisos y perfiles:

| Actividad Operativa / Fase | Analista de Control de Gestión / Gestor de Red Fija | Jefe / Supervisor Territorial de Planta Externa | Supervisor de Empresa Colaboradora (EECC) | Operador de Automatización / Robot RPA | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud y Autenticación del Extractor:** Acceso a la consola de extracción e invocación de la ruta del reporte. | **A / R** | R | R | R | **S** |
| **2. Evaluación de Segregación por Contratista:** Determinación del filtro de asignación según la Empresa Colaboradora en sesión. | I | I | I | I | **A / R** |
| **3. Extracción de Órdenes Opex y Evaluación de Quiebres:** Cruce de solicitudes Opex, subproyectos, centros de costo y reglas de presupuesto. | I | I | I | I | **A / R** |
| **4. Auditoría y Marcación de Procesamiento Robot:** Registro de fecha de entrega a robot y actualización de banderas transaccionales. | I | I | I | **C** | **A / R** |
| **5. Descarga y Conciliación del Archivo Tabular:** Análisis y cotejo operativo del archivo consolidado `reporte_robot_opex.csv`. | **A / R** | **A / R** | R | **A / R** | **S** |

*Definición de roles RACI:* **R** = Responsable de ejecución, **A** = Aprobador final / Rendidor de cuentas, **C** = Consultado, **S** = Soporte del sistema / Motor orquestador, **I** = Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
Para invocar satisfactoriamente la generación del extractor de órdenes de compra Opex robotizadas, deben cumplirse las siguientes condiciones:
1. **Sesión de Usuario Válida y Activa:** El operador debe contar con una sesión authenticated vigente en la plataforma. Si el identificador de usuario en sesión es nulo o vacío, el sistema interrumpe el procesamiento de forma inmediata.
2. **Asignación del Permiso Operativo Formal:** El usuario debe tener asignado en su matriz de privilegios el permiso de acceso al módulo de Extractor (Permiso formal con identificador 28 en el catálogo de seguridad).
3. **Segregación Presupuestal por Contratista:** Si el usuario pertenece a perfiles de Empresa Colaboradora (contratistas externas), el motor restringe la consulta únicamente a las solicitudes vinculadas a su razón social registrada (`eeccSession`). Para usuarios internos de Telefónica, la consulta consolida a todas las contratas a nivel nacional.
4. **Subproyectos Habilitados para Robotización:** El sistema filtra exclusivamente solicitudes de orden de compra asociadas a subproyectos configurados formalmente con la bandera operativa de automatización robótica activa (`flg_va_robot_oc = 1`).

### 2.2 Roles Autorizados y Segregación de Contratistas
El acceso a la consola de extractores y la ejecución del servicio `/genOcOpexRobotOnline` se encuentra habilitado para roles de gestión, auditoría y empresas contratistas:

| Rol Funcional Oficial | Ámbito Organizativo | Regla de Segregación Aplicable |
|:---|:---|:---|
| **Gestor de Despliegue de Red Fija** | Red Fija / Central | Visibilidad consolidada nacional de todas las contratas. |
| **Gestor de Redes de Acceso** | Despliegue Fija | Visibilidad nacional para control de compras de red. |
| **Jefatura de Despliegue de Redes** | Jefaturas Operativas | Supervisión integral de imputaciones presupuestales Opex. |
| **Gestor de Territorio e Ingeniería** | Territorial / Operativo | Control territorial de órdenes y contratos marco. |
| **Jefatura de Territorio e Ingeniería** | Supervisión Territorial | Aprobación y seguimiento de órdenes de compra en proceso. |
| **Administrador de Procesos RPA** | Automatización y TI | Monitoreo y control de colas de atención automatizada por robot. |
| **Empresa Colaboradora General** | Contratista Externa | Acceso restringido exclusivamente a las obras de su contrata. |
| **Empresa Colaboradora Planta Interna** | Contratista Externa | Acceso restringido a proyectos de planta interna de su contrata. |
| **Empresa Colaboradora Dual** | Contratista Externa | Acceso restringido a solicitudes operativas de su contrata. |
| **Empresa Colaboradora de Diseño** | Contratista Externa | Acceso restringido a estudios de diseño de su contrata. |
| **Empresa Colaboradora de Consulta** | Contratista Externa | Consulta restringida a solicitudes vinculadas a su contrata. |
| **Empresa Colaboradora de Mantenimiento** | Contratista Externa | Acceso restringido a mantenimientos asignados a su contrata. |

### 2.3 Catálogo de Tipos de Transacción de Orden de Compra Opex
Las solicitudes Opex procesadas por el motor robotizado se clasifican bajo los siguientes tipos formales de transacción:

| Tipo de Transacción | Denominación Operativa | Significado y Efecto de Negocio |
|:---:|:---|:---|
| `Tipo 1` | Creación de Orden de Compra (`CREACION OC`) | Generación inicial de la orden de compra en SAP ante el inicio de actividades de obra. |
| `Tipo 2` | Edición de Orden de Compra (`EDICION OC`) | Modificación de importes, partidas o plazos de una orden de compra previamente creada. |
| `Tipo 3` | Certificación de Orden de Compra (`CERTIFICACION OC`) | Reconocimiento formal de la culminación del servicio para habilitar el pago contable. |
| `Tipo 4` | Anulación de Posición de Orden de Compra (`ANULA POS OC`) | Cancelación o desestimación de una posición específica de la orden de compra. |

### 2.4 Catálogo de Estados de Atención por Robot RPA
La trazabilidad del procesamiento automatizado por robot se rige bajo la siguiente nomenclatura operativa:

| Estado / Indicador | Denominación en Reporte | Significado Funcional |
|:---:|:---|:---|
| `¿Va a Robot? = SI` | Elegible para Robot | La solicitud cumple con las validaciones de negocio, cuenta con precio Opex y subproyecto habilitado. |
| `¿Va a Robot? = NO` | No Elegible para Robot | La solicitud presenta bloqueos presupuestales, carece de precio Opex o no aplica a robot. |
| `Quiebres = SI` | Quiebre Presupuestal Activo | La solicitud presenta insuficiencia presupuestal (códigos de quiebre 1, 2 o 3) y requiere ampliación. |
| `Quiebres = NO` | Presupuesto Disponible Conforme | La solicitud cuenta con saldo disponible suficiente en la bolsa presupuestal asignada. |
| `Descargo Robot = SI` | Descargado por Robot | El registro ha sido formalmente capturado y transmitido hacia el sistema SAP por el robot RPA. |
| `Descargo Robot = NO` | Pendiente de Descarga | El registro permanece en la cola de trabajo en espera de atención por el robot RPA. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Extracción y Descarga Directa del Reporte Opex Robot
Al tratarse de una funcionalidad atómica de extracción a demanda sin pestañas de navegación secundaria, el flujo se ejecuta de forma lineal y automatizada mediante los siguientes pasos operativos:

1. **Paso 1 (Invocación y Verificación de Credenciales de Sesión):**
   - El operador o servicio automatizado realiza una solicitud de navegación hacia la ruta `/genOcOpexRobotOnline` desde la consola de reportes o mediante enlace de extracción programada.
   - El motor de control valida inmediatamente la existencia del identificador de usuario activo en sesión (`idPersonaSession`).
   - Si la sesión no existe o ha expirado, se cancela la operación y se genera la excepción de control correspondiente.

2. **Paso 2 (Evaluación de Segregación y Privilegios por Empresa Colaboradora):**
   - El sistema analiza la lista de perfiles asignados al usuario en sesión (`idPerfilSession`).
   - Si el operador cuenta con perfiles asignados a contratistas externas (perfiles de Empresa Colaboradora), se captura automáticamente el código de su Empresa Colaboradora en sesión (`eeccSession`).
   - Para operadores internos corporativos o cuentas de servicio centralizadas, el parámetro de Empresa Colaboradora se establece como nulo, permitiendo la consolidación total de solicitudes a nivel nacional.

3. **Paso 3 (Configuración de Flujo Streaming y Cabeceras HTTP):**
   - El servicio orquestador configura los encabezados HTTP para la descarga de un flujo binario (`Content-Type: application/octet-stream`, `Content-Transfer-Encoding: Binary`).
   - Se fija el nombre de archivo descargable oficial: `reporte_robot_opex.csv`.
   - Se inicializa el cursor de salida directa hacia el navegador (`php://output`), evitando acumulación excesiva de registros en la memoria RAM del servidor.

4. **Paso 4 (Evaluación de Cuentas de Robot y Armado Dinámico de Cabeceras):**
   - El sistema identifica si el usuario en sesión corresponde a las cuentas de robotización transaccional directa (usuarios específicos de automatización 2141 o 2142).
   - Para usuarios convencionales de gestión, supervisión y contratas, el sistema activa dinámicamente las 7 columnas de auditoría de robot RPA (`VA ROBOT?`, `QUIEBRES`, `FyH Ult. Robot`, `FyH Rsp. Robot`, `Rsp. Robot`, `DESCARGO ROBOT`, `FECHA DESCARGA ROBOT`), completando la fila de cabecera con exactamente 27 columnas de negocio.
   - Para las cuentas de servicio robotizadas de ingesta transaccional, se omite esta extensión para entregar la trama plana de 20 columnas requerida para la creación de órdenes de compra.

5. **Paso 5 (Recuperación y Transformación de Solicitudes Opex):**
   - El motor ejecuta la consulta de extracción cruzando las solicitudes de orden de compra Opex con el plan de obra, subproyectos, contratos marco vigentes, centros de costo (CECO), cuentas contables y la bitácora de tramas RPA.
   - Se calcula dinámicamente la cantidad de unidades multiplicando el factor unitario y se resuelve el código del Itemplan o solicitud comercial.
   - Se evalúa si el registro se encuentra en condición de quiebre presupuestal y se normaliza la codificación a caracteres UTF-8.

6. **Paso 6 (Transmisión Streaming, Auditoría y Cierre de Archivo):**
   - Se escriben secuencialmente los registros en el flujo de salida hacia el equipo del usuario con delimitador tabulación (`\t`).
   - Si la consulta es ejecutada por cuentas de automatización de robot, el sistema actualiza de forma atómica las solicitudes marcándolas con bandera de entrega y marca temporal actual.
   - Se registra el evento de auditoría en la bitácora institucional bajo la etiqueta `EXTRACTOR/ORDEN DE COMPRA OPEX ROBOT` y se cierra el canal de salida.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgrafico_Autenticacion [" 1. Verificación de Identidad y Permisos "]
        Inicio(["🟢 Inicio: Petición de Extracción Opex Robot (/genOcOpexRobotOnline)"]) --> ValidarSesion["Verificar Autenticación y Privilegios del Operador"]
        ValidarSesion --> EvaluarSesion{"¿Sesión de Usuario Válida y Activa?"}
        EvaluarSesion -- "No" --> ErrorSesion["Generar Notificación de Sesión Caducada"]
        ErrorSesion --> FinError(["🔴 Finalización por Error de Acceso"])
    end

    subgraph Subgrafico_Segregacion [" 2. Evaluación de Segregación de Contratista "]
        EvaluarSesion -- "Sí" --> EvaluarPerfil{"¿Operador Pertenece a Contratista EECC?"}
        EvaluarPerfil -- "Sí" --> AplicarFiltroContrata["Restringir Consulta a Empresa Colaboradora en Sesión"]
        EvaluarPerfil -- "No" --> AplicarFiltroNacional["Habilitar Cobertura Consolidada Nacional"]
    end

    subgraph Subgrafico_Extraccion [" 3. Extracción de Órdenes Opex y Robot RPA "]
        AplicarFiltroContrata --> ConsultarDatos["Ejecutar Extracción de Solicitudes Opex y Trazabilidad Robot"]
        AplicarFiltroNacional --> ConsultarDatos
        ConsultarDatos --> VerificarRegistros{"¿Existen Solicitudes Registradas?"}
        VerificarRegistros -- "No" --> CerrarArchivoVacio["Generar Archivo Tabular Sin Registros"]
        CerrarArchivoVacio --> FinVacio(["🔵 Finalización sin Registros"])
    end

    subgraph Subgrafico_Transmision [" 4. Generación Streaming y Auditoría "]
        VerificarRegistros -- "Sí" --> EscribirCabeceras["Escribir Fila de Cabecera con 27 Columnas Oficiales"]
        EscribirCabeceras --> ProcesarLineas["Formatear Campos de Negocio y Evaluar Quiebres Presupuestales"]
        ProcesarLineas --> EmitirFlujo["Transmitir Registros Vía Streaming hacia el Navegador"]
        EmitirFlujo --> EvaluarRobot{"¿Usuario Corresponde a Cuenta Robot?"}
        EvaluarRobot -- "Sí" --> ActualizarMarcacion["Actualizar Bandera de Entrega a Robot en Solicitud"]
        EvaluarRobot -- "No" --> RegistrarAuditoria["Registrar Evento en Bitácora Institucional"]
        ActualizarMarcacion --> RegistrarAuditoria
        RegistrarAuditoria --> FinExito(["🟢 Descarga Exitosa de reporte_robot_opex.csv"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista / Supervisor / Robot RPA
    participant Consola as Consola Web / Extractor
    participant Orquestador as Servicio Orquestador Extractor
    participant Repositorio as Base de Datos y Repositorio de Obras
    participant Auditoria as Bitácora de Trazabilidad Institucional

    Operador->>Consola: Solicita descarga de reporte de órdenes Opex (/genOcOpexRobotOnline)
    Consola->>Orquestador: Transmite solicitud con credenciales de sesión activa
    alt Sesión Vencida o Inexistente
        Orquestador-->>Consola: Retorna excepción de sesión caducada
        Consola-->>Operador: Notifica requerimiento de autenticación
    else Sesión Autenticada Conforme
        Orquestador->>Orquestador: Evalúa perfil y asigna filtro de contratista si aplica
        Orquestador->>Orquestador: Inicializa cabeceras de transmisión continua (reporte_robot_opex.csv)
        Orquestador->>Repositorio: Solicita órdenes de compra Opex con estado y trazabilidad de robot
        Repositorio-->>Orquestador: Retorna conjunto de solicitudes Opex y parámetros financieros
        loop Por cada solicitud Opex
            Orquestador->>Orquestador: Evalúa estado de quiebre presupuestal y contrato marco
            Orquestador-->>Consola: Transmite línea de datos con 27 columnas delimitadas por tabulación
        end
        opt Solicitud ejecutada por cuenta de robot RPA
            Orquestador->>Repositorio: Actualiza marca de tiempo y bandera de entrega a robot
        end
        Orquestador->>Auditoria: Registra evento 'EXTRACTOR/ORDEN DE COMPRA OPEX ROBOT'
        Consola-->>Operador: Finaliza descarga completa de reporte_robot_opex.csv
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación y Controles de Interfaz
Al ser un extractor analítico directo vía streaming, el servicio no requiere la captura previa de datos en formularios complejos, respondiendo a la invocación directa desde la interfaz:

| Componente UI | Tipo Funcional | Ubicación / Origen de Datos | Comportamiento y Validación |
|---|---|---|---|
| `btnGenOcOpexRobot` | Botón / Enlace de Extracción | Consola `vf_extractor/v_extractor.php` | Disparador de negocio que ejecuta la petición de descarga a la ruta `/genOcOpexRobotOnline`. |
| `idPersonaSession` | Variable de Sesión | Contexto de Autenticación de Usuario | Identificador mandatorio del usuario conectado. Si es nulo, cancela la extracción. |
| `idPerfilSession` | Variable de Sesión | Contexto de Seguridad RBAC | Lista de perfiles del usuario para evaluar si aplica segregación por contrata EECC. |
| `eeccSession` | Variable de Sesión | Perfil de Contratista | Código de Empresa Colaboradora utilizado para restringir la consulta a su asignación. |
| `nombreDescarga` | Metadato de Cabecera | Cabecera HTTP de Salida | Establece la descarga directa del archivo con el nombre `reporte_robot_opex.csv`. |

### 5.2 Estructura y Significado de las 27 Columnas del Archivo de Salida
El archivo tabular generado contiene exactamente las 27 columnas verificadas físicamente en el controlador del extractor y el modelo de datos, descritas con estricto significado de negocio:

| N° | Encabezado Oficial | Nombre Descriptivo de Negocio | Tipo de Dato | Significado y Utilidad Operativa en Auditoría Opex Robot |
|:---:|:---|:---|:---:|:---|
| 01 | `SOLICITUD` | Código de Solicitud de Orden de Compra | Alfanumérico (20) | Identificador unívoco de la solicitud de compra gestionada para la obra. |
| 02 | `TRANSACCION` | Tipo de Transacción Opex | Texto | Modalidad de gestión de la orden (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULA POS OC`). |
| 03 | `FECHA CREACION` | Fecha de Registro de Solicitud | Fecha (`AAAA-MM-DD`) | Fecha formal en que se originó la solicitud de orden de compra. |
| 04 | `FECHA VALIDACION` | Fecha de Validación de Solicitud | Fecha (`AAAA-MM-DD`) | Fecha en que el supervisor validó la pertinencia técnica y presupuestal. |
| 05 | `AREA FUNCIONAL` | Área Funcional Presupuestal | Alfanumérico (15) | Clasificador financiero para la imputación contable del gasto Opex. |
| 06 | `CECO` | Centro de Costo (CECO) | Alfanumérico (15) | Código del centro de costo al que se imputa el importe de la obra en SAP. |
| 07 | `ORDEN DE COMPRA` | Número de Orden de Compra SAP | Alfanumérico (15) | Identificador de la orden de compra emitida oficialmente en el sistema SAP. |
| 08 | `ESTADO SOLICITUD` | Estado de la Solicitud de Compra | Texto | Situación de la solicitud en la plataforma (`PENDIENTE`, `ATENDIDO`, `RECHAZADO`). |
| 09 | `ITEMPLAN` | Código del Itemplan u Obra | Alfanumérico (13) | Código único de 13 dígitos de la obra de Red Fija asociada al requerimiento. |
| 10 | `TOTAL MO` | Importe Total de Mano de Obra | Decimal Moneda (S/) | Valor económico total computado para los trabajos de mano de obra. |
| 11 | `PROYECTO` | Nombre del Proyecto de Red | Texto | Clasificación macro de inversión y arquitectura de infraestructura. |
| 12 | `SUBPROYECTO` | Nombre del Subproyecto | Texto | Tipología específica de obra técnica dentro del proyecto de telecomunicaciones. |
| 13 | `EECC` | Empresa Colaboradora Responsable | Texto | Razón social de la contrata ejecutora asignada a la obra de red fija. |
| 14 | `CONTRATO MARCO` | Código del Contrato Marco Vigente | Alfanumérico (20) | Identificador contractual aplicable según la fecha de registro y tipo de material. |
| 15 | `CODIGO MATERIAL` | Código del Material Opex SAP | Alfanumérico (20) | Número de material homologado en el catálogo SAP para partidas de gasto operativo. |
| 16 | `P` | Precio Unitario Opex | Decimal Moneda (S/) | Valor monetario unitario asignado al código de material Opex. |
| 17 | `Q` | Cantidad de Unidades Opex | Decimal Numérico (3 dec.) | Relación calculada entre el costo de mano de obra y el precio unitario del material. |
| 18 | `LINEA OPEX` | Código de la Línea Opex Presupuestal | Alfanumérico (20) | Identificador presupuestal asociado al subproyecto, área funcional y contratista. |
| 19 | `PERIODO SERVICIO` | Fecha de Inicio / Periodo de Servicio | Fecha (`AAAA-MM-DD`) | Fecha comprometida de inicio de labores que delimita el periodo operativo. |
| 20 | `CUENTA CONTABLE` | Cuenta Contable de Imputación | Alfanumérico (15) | Cuenta de gasto financiero en el plan contable corporativo de Telefónica. |
| 21 | `VA ROBOT?` | Indicador de Aptitud para Robot RPA | Texto (`SI` / `NO`) | Determina si la solicitud cumple las condiciones técnicas para atención por robot. |
| 22 | `QUIEBRES` | Estado de Quiebre Presupuestal | Texto (`SI` / `NO`) | Señala si la solicitud se encuentra retenida por insuficiencia de presupuesto. |
| 23 | `FyH Ult. Robot` | Fecha y Hora Última Gestión Robot | Marca Temporal | Registro cronológico del último intento de procesamiento por parte del robot RPA. |
| 24 | `FyH Rsp. Robot` | Fecha y Hora Respuesta de Robot | Marca Temporal | Marca temporal en la que el robot devolvió el resultado del procesamiento. |
| 25 | `Rsp. Robot` | Mensaje de Respuesta del Robot RPA | Texto | Detalle descriptivo retornado por el robot tras interactuar con el sistema SAP. |
| 26 | `DESCARGO ROBOT` | Indicador de Descargo por Robot | Texto (`SI` / `NO`) | Indica si el requerimiento fue descargado de la cola de trabajo del robot RPA. |
| 27 | `FECHA DESCARGA ROBOT` | Fecha y Hora de Descarga Robot | Marca Temporal | Momento exacto en que la orden fue consumida por el proceso automatizado. |

---

## 6. Matriz de Excepciones y Respuestas de Control

Las anomalías que pueden presentarse durante la ejecución del extractor de órdenes Opex robotizadas se gestionan bajo la siguiente matriz de control:

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario inactiva, nula o expirada al solicitar el reporte | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad, Usuarios y Auditoría | Interrupción inmediata del proceso, cancelación del streaming y retorno de excepción de acceso | "Usuario expirado, ingrese nuevamente." |
| Usuario sin permisos para el módulo extractor de red fija | `MSG-FIJ-002` | `FORBIDDEN_ACCESS` | Seguridad, Usuarios y Auditoría | Bloqueo preventivo de la petición y registro de intento no autorizado en bitácora | "No cuenta con los privilegios requeridos para acceder a la generación de extractores." |
| Error interno durante la compilación o transmisión del archivo | `MSG-FIJ-003` | `EXIT_ERROR` | Soporte de Aplicaciones y TI | Captura controlada de la excepción, cierre del canal de streaming y notificación de fallo | "Error interno, al crear archivo" |
| Solicitud en condición de quiebre presupuestal retenida para robot | `MSG-FIJ-004` | `BUDGET_QUENCHED` | Control Presupuestal y Finanzas | Asignación automática de Quiebres = SI, excluyendo el pase automático a la cola del robot | "La solicitud presenta quiebre presupuestal activo y requiere asignación de fondos." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Acceso (RBAC)
- **Principio de Mínimo Privilegio:** Únicamente los operadores que cuenten con perfiles que incorporen explícitamente el permiso del extractor (Permiso formal con identificador 28 en el catálogo de seguridad) pueden invocar la ruta `/genOcOpexRobotOnline`.
- **Aislamiento Multitenant por Empresa Colaboradora:** Si el operador autenticado pertenece a perfiles de contratista, el sistema aplica un filtro forzoso por su identificador de Empresa Colaboradora en sesión (`eeccSession`), impidiendo el acceso a órdenes de compra gestionadas por otras empresas contratistas.
- **Protección de Credenciales y Cuentas de Servicio:** Las cuentas asignadas a robots RPA cuentan con identificadores técnicos exclusivos para consumo de datos, impidiendo su utilización en terminales interactivos de usuario final.

### 7.2 Auditoría Operacional y Trazabilidad Inmutable
- **Registro de Eventos de Extracción:** Toda ejecución del extractor, ya sea invocada por un usuario de supervisión o por una rutina de automatización, genera un registro inmutable en la bitácora institucional mediante el comando de auditoría con la etiqueta `EXTRACTOR/ORDEN DE COMPRA OPEX ROBOT`.
- **Registro de Trazas RPA:** Los intercambios transaccionales con el sistema SAP gestionados por el robot RPA quedan registrados en la tabla de bitácora de tramas robot (`log_tramas_rpa_oc`), almacenando la fecha de ejecución, el resultado devuelto y el código de solicitud intervenido.

### 7.3 Arquitectura de Streaming y Transaccionalidad
- **Transmisión Binaria Streaming Directa:** Para garantizar alto rendimiento y evitar el desbordamiento de memoria del servidor, el archivo no se compila en un objeto pesado en la memoria RAM, sino que se escribe directamente en el canal de salida estándar (`php://output`) con codificación binaria y delimitador tabulación (`\t`).
- **Actualización Atómica de Solicitudes Robotizadas:** Cuando la consulta es efectuada por cuentas de robotización (identificadores de usuario 2141 y 2142), el sistema agrupa los registros procesados y ejecuta una actualización por lotes en una única transacción atómica para marcar las solicitudes con la bandera de atención y la fecha de entrega a robot.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga Masiva del Reporte de Órdenes Opex Robot (HU-FIJ-282)
* **Propósito Operativo:** Proveer a los analistas de gestión, supervisores territoriales de planta externa y robots de automatización un extractor consolidado con las 27 columnas oficiales de órdenes de compra Opex, permitiendo fiscalizar el estado presupuestal, los quiebres de fondos y la atención automatizada en SAP.
* **Criterios de Entrada:**
  - Petición HTTP a la ruta `/genOcOpexRobotOnline`.
  - Sesión activa del usuario en la plataforma.
  - Permiso formal de acceso al módulo Extractor (Permiso formal con identificador 28 en el catálogo de seguridad).
  - Identificación del perfil del usuario para aplicar la segregación de Empresa Colaboradora si corresponde.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar que el usuario en sesión sea válido y no se encuentre expirado (`RN-GLO-001`).
  - Evaluar la pertenencia a perfiles de contrata para aplicar filtro por `eeccSession` (`RN-GLO-002`).
  - Filtrar solicitudes de orden de compra asociadas a subproyectos con bandera activa de robot RPA (`flg_va_robot_oc = 1`).
  - Resolver el contrato marco aplicable según la fecha de creación y código de material Opex.
  - Determinar si la solicitud presenta quiebre presupuestal (`flg_presupuesto_oc` con valores 1, 2 o 3) para marcar `QUIEBRES = SI`.
  - Construir la trama con las 27 columnas oficiales de negocio con delimitador tabulación (`\t`).
  - Actualizar la fecha y bandera de entrega a robot en caso de ejecución por cuentas de automatización.
  - Registrar el evento en la bitácora institucional bajo la etiqueta `EXTRACTOR/ORDEN DE COMPRA OPEX ROBOT`.
* **Resultado y Efecto de Negocio:** Generación y descarga directa del archivo `reporte_robot_opex.csv` en el terminal del cliente, manteniendo la trazabilidad histórica de atención robótica.
* 📌 *Traza Legacy de Verificación:* Endpoint `/genOcOpexRobotOnline` asociado al método `cf_extractor/C_extractor/genOcOpexRobotOnline` y consulta `m_extractor/getBandejaSolOCRobotOpex`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos generados a través de este extractor alimentan directamente los siguientes flujos de negocio:
- **Automatización RPA de Creación de OC en SAP:** El archivo sirve como insumo de entrada para que los robots lean las solicitudes Opex validadas e ingresen las órdenes de compra en el ERP financiero.
- **Comités de Control y Aprobación de Presupuesto:** Las jefaturas analizan las solicitudes marcadas con quiebre para evaluar ampliaciones presupuestales o transferencias entre centros de costo.
- **Auditoría de Pagos a Contratistas:** Permite contrastar los montos de mano de obra autorizados frente a los contratos marco vigentes previo a la certificación contable.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y descarga exitosa del reporte Opex Robot con 27 columnas (Happy Path)
* **Dado que** un Analista de Red Fija ha iniciado sesión en el sistema y cuenta con el permiso del extractor en su perfil,
* **Y** existen solicitudes de orden de compra Opex registradas con subproyectos habilitados para robot,
* **Cuando** el usuario solicita la extracción invocando la ruta `/genOcOpexRobotOnline`,
* **Entonces** el sistema inicia la transmisión continua del archivo `reporte_robot_opex.csv` hacia el navegador,
* **Y** la primera fila contiene exactamente las 27 columnas oficiales de negocio incluyendo los encabezados de trazabilidad de robot,
* **Y** se inserta un registro en la bitácora institucional de auditoría con la etiqueta `EXTRACTOR/ORDEN DE COMPRA OPEX ROBOT`.

#### Escenario 2: Extracción ejecutada por Empresa Colaboradora con segregación de datos
* **Dado que** un Supervisor de Contratista con perfil de contrata cuenta con sesión activa y permiso de extracción,
* **Cuando** el usuario invoca la descarga del reporte `/genOcOpexRobotOnline`,
* **Entonces** el motor de base de datos aplica el filtro por su Empresa Colaboradora asignada en sesión,
* **Y** el archivo descargado únicamente contiene solicitudes de orden de compra correspondientes a su razón social,
* **Y** no se exponen solicitudes de otras empresas contratistas en el reporte.

#### Escenario 3: Bloqueo de extracción por sesión expirada
* **Dado que** la sesión del operador ha expirado o el identificador de usuario es nulo,
* **Cuando** se realiza una petición a la ruta `/genOcOpexRobotOnline`,
* **Entonces** el sistema cancela inmediatamente la extracción,
* **Y** no se transmite ningún archivo al cliente,
* **Y** se genera la respuesta de control con el mensaje formal "Usuario expirado, ingrese nuevamente." (`MSG-FIJ-001`).
