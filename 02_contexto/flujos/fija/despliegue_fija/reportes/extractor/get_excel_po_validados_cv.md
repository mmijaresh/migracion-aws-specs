---
title: "Flujo de Proceso - Extractor Reporte de Órdenes de Pedido (PO) Validadas de Mano de Obra CV"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-077"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/getExcelPOvalidadosCV"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelPOvalidadosCV"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Órdenes de Pedido (PO) Validadas de Mano de Obra CV (`/getExcelPOvalidadosCV`)

> **Identificador de Flujo:** `FL-FIJ-EXT-CV-REPORTE-PO-VALIDADOS-CV`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_excelPOvalidadosCV`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getReportePOvalidadosCV`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-077`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza los requerimientos funcionales, técnicos y de control operacional para la generación y descarga estructurada en flujo continuo del **Reporte de Órdenes de Pedido (PO) Validadas de Mano de Obra (MO) de Crecimiento Vertical (CV)** a través del endpoint `/getExcelPOvalidadosCV`.

Este servicio proporciona a los supervisores de obra civil, analistas de liquidación, evaluadores técnicos y gestores de contratistas una auditoría integral de las órdenes de trabajo validadas pendientes de certificación asociadas a proyectos de Crecimiento Vertical (Edificios multifamiliares y corporativos). Permite auditar en tiempo real los montos de Mano de Obra valorizados tanto en la plataforma unificada histórica como en las órdenes de pedido operativas (`planobra_po`), asegurando la trazabilidad de expedientes activos y finalizados frente a los estados de obra y estaciones técnicas.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central unificando las tablas maestras y transaccionales: órdenes de pedido (`planobra_po`), registros de plataforma unificada (`web_unificada`), planes de obra de Red Fija (`planobra`), estados del plan (`estadoplan`), subproyectos de infraestructura (`subproyecto`), proyectos (`proyecto`), zonales geográficas (`zonal`), detalle del plan (`detalleplan`), estaciones técnicas (`subproyectoestacion`, `estacionarea`, `area`), empresas colaboradoras (`empresacolab`), centrales telefónicas (`central`, `pqt_central`), auditoría de certificaciones de mano de obra (`certificacion_mo`) y expedientes de obra (`itemplan_expediente`).
2. El procesamiento unificado mediante consulta estructurada (`UNION ALL`) para contemplar:
   - **Rama 1 (Origen Histórico Web Unificada):** Registros provenientes de `web_unificada` con estado de innovación en prefijo `'06'` (Validado), valorización de mano de obra (`valoriz_m_o != 0.00`), sin valorización de material (`valoriz_material = 0.00`), excluyendo planes en estados terminales Trunco [10], Suspendido [18] y Cancelado [6] salvo en estaciones Diseño [1] o Licencia [20], filtrando únicamente órdenes no certificadas previamente (`certificacion_mo.estado_validado = 1`) y con expediente de obra activo y finalizado para registros posteriores al 28/11/2018.
   - **Rama 2 (Origen Órdenes de Pedido Plan Obra):** Órdenes de trabajo de mano de obra (`flg_tipo_area = 2`) en estado Validado (`estado_po = 5`), con fecha de validación formalmente registrada (`fecha_validacion IS NOT NULL`), evaluando estados de plan no terminales salvo estaciones Diseño [1] o Licencia [20], no certificadas previamente en `certificacion_mo` y con expediente finalizado activo cuando aplique a estaciones operativas distintas a Diseño [1] y Licencia [20].
3. El registro de trazabilidad y auditoría en la bitácora transaccional mediante el método de tracking `logTrack('EXTRACTOR/PO VALIDADOS')`.
4. La generación dinámica y descarga en flujo binario continuo (`php://output`) de un archivo CSV plano denominado `po_mo_pdt_hoja_gestion_cv.csv` con exactamente 11 columnas canónicas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción de Órdenes de Pedido Validadas CV** | **A / R** | C | **R** | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta de Órdenes Validadas y Expedientes en Repositorio Central** | I | I | I | I | I | **A / R** |
| **4. Registro de Auditoría en Bitácora Transaccional** | I | I | I | I | I | **A / R** |
| **5. Ensamblado de Cabeceras y Filas en Flujo de Salida Estructurado** | I | I | I | I | I | **A / R** |
| **6. Transmisión Inmediata de Archivo Plano al Puesto de Trabajo** | **A** | I | **A** | I | **A** | **R / S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Responsable final de la exactitud del proceso y de la toma de decisiones.
- **R (Responsible):** Encargado de ejecutar la operación funcional o el servicio técnico.
- **C (Consulted):** Rol consultado para clarificaciones de diseño o requerimientos.
- **I (Informed):** Rol que recibe notificación o información del resultado.
- **S (Support):** Servicio de apoyo automatizado que orquesta la infraestructura.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Privilegios de Sesión
Para ejecutar la extracción del reporte de órdenes de pedido validadas de Mano de Obra en Crecimiento Vertical, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Órdenes Validadas:** Deben existir órdenes de pedido validadas con valorizaciones de mano de obra en planes de obra de Crecimiento Vertical pendientes de certificación en la base de datos transaccional.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control de valorizaciones en obras de edificios.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de coordinar la ejecución y seguimiento de liquidaciones en campo.
- **Validador PQT [Perfil ID: 51]:** Evaluador técnico de partidas y control de órdenes de pedido en obras paquetizadas y verticales.
- **Gestor VR [Perfil ID: 78]:** Responsable logístico y administrativo de seguimiento a costos y partidas de mano de obra.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras (`planobra`), órdenes de trabajo y partidas asociadas se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

| ID Estación | Denominación Oficial de Estación | Tipo de Red / Infraestructura | Tipo Jerárquico |
|:---:|:---|:---|:---|
| `1` | **DISEÑO** | Troncal / Distribución | Estación Inicial de Ingeniería |
| `2` | **COAXIAL** | Red HFC Coaxial | Estación Principal |
| `3` | **OC COAXIAL** | Obra Civil Coaxial | Estación Principal |
| `4` | **FUENTE** | Energía y Fuerza HFC | Soporte Operativo |
| `5` | **FO** | Fibra Óptica Troncal | Estación Principal |
| `6` | **OC FO** | Obra Civil Fibra Óptica | Estación Principal |
| `7` | **ENERGIA** | Climatización y Fuerza Central | Soporte Operativo |
| `8` | **MULTIPAR** | Red de Cobre Clásica | Red Conmutada Tradicional |
| `9` | **INST. TROBA** | Equipamiento Óptico / Nodos | Instalación de Distribución |
| `10` | **INTEGRACION TROBA** | Conmutación Óptica | Integración de Red |
| `11` | **PIN** | Planta Interna | Infraestructura de Central |
| `12` | **PART. OPTICA** | Elementos Pasivos Ópticos | Conectividad Óptica |
| `13` | **UM** | Última Milla de Acceso | Red Terminal de Abonado |
| `14` | **AT. CLIENTE** | Acometidas de Usuario | Atención de Clientes |
| `15` | **FO_ALIM** | FO Alimentación / Primaria | Red Óptica Primaria |
| `16` | **FO_DIST** | FO Distribución / Secundaria | Red Óptica Secundaria |
| `17` | **ODF** | Repartidor Óptico Central | Conectividad de Central |
| `18` | **RETIRO_CABLE** | Desmonte de Red Excedente | Mantenimiento y Recuperación |
| `19` | **RUTA FO** | Canalización y Tendido Óptico | Despliegue de Ruta |
| `20` | **LICENCIA** | Permisos Municipales / MTC | Gestión de Permisos |
| `21` | **ADICIONALES_EXTRA** | Partidas Adicionales de Obra | Obras Complementarias |
| `22` | **MANTENIMIENTO** | Mantenimiento Preventivo y Correctivo | Conservación de Planta |
| `23` | **RUTA COAX** | Canalización y Tendido Coaxial | Despliegue de Ruta |
| `24` | **TRANSPORTE** | Enlaces DWDM y Transporte Óptico | Red de Agregación |
| `25` | **POSTE** | Apoyos de Postería y Postes Nuevos | Soporte Aéreo de Red |
| `26` | **INFRAESTRUCTURA** | Cámaras, Canalizaciones y Ductos | Canalización Subterránea |
| `27` | **SIN TAPA** | Seguridad de Cámaras / Mantenimiento | Reparación Operativa |
| `28` | **TAPA DAÑADA** | Reparación de Infraestructura Civil | Reparación Operativa |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Invocación desde Consola Extractor
1. **Paso 1 (Acceso a la Consola de Extracción):** El operador debidamente autenticado con Permiso de Seguridad `28` accede a la consola central de reportería del Módulo Extractor General (`/extrac`).
2. **Paso 2 (Disparo de Generación del Reporte):** En el panel de control de reportes operativos de Crecimiento Vertical, el usuario selecciona el enlace o botón correspondiente a la descarga del reporte de PO validadas vinculado a `/getExcelPOvalidadosCV`.
3. **Paso 3 (Extracción de Registros en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos relacional y ejecuta la consulta de extracción estructurada (`UNION ALL`) unificando órdenes validadas de `web_unificada` y `planobra_po` con detalle de subproyectos, proyectos, zonales, estados del plan y expedientes de obra activos, discriminando aquellas órdenes que no hayan sido certificadas previamente en `certificacion_mo`.
4. **Paso 4 (Registro en Bitácora de Auditoría):** El sistema registra el evento de extracción en la traza transaccional mediante el método de auditoría operativa `logTrack('EXTRACTOR/PO VALIDADOS')`.
5. **Paso 5 (Ensamblado y Sanitización en Flujo de Salida):** Los registros recuperados son formateados dinámicamente en tiempo real en el flujo de salida (`php://output`), generando la cabecera canónica de 11 columnas y emitiendo los valores limpios de cadenas delimitados por tabulaciones (`\t`).
6. **Paso 6 (Descarga Directa del Archivo en Navegador):** Se envían las cabeceras HTTP binarias (`application/octet-stream`, archivo `po_mo_pdt_hoja_gestion_cv.csv`), transfiriendo inmediatamente el archivo plano a la estación de trabajo del operador sin almacenamiento intermedio en disco del servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse órdenes de pedido validadas pendientes de certificación bajo los criterios establecidos en la base de datos, el servicio concluye el flujo generando un archivo plano conteniendo únicamente la cabecera canónica de 11 columnas o emitiendo una notificación informativa controlada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de PO Validadas CV "]
        A["Operador Solicita Descarga de Reporte PO Validados CV"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos en Repositorio Central "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Órdenes de Pedido Validadas y Expedientes en Base de Datos"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Registros de PO Validadas?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 11 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo po_mo_pdt_hoja_gestion_cv.csv al Terminal del Operador"]
        I --> J["Operación de Descarga Finalizada con Éxito"]
        E -- "No: Sin Registros" --> K["Descargar Archivo con Cabeceras Estándar de Control"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor de Obra
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant FlujoSalida as Flujo Binario de Descarga

    Operador->>Consola: Seleccionar opción Descarga Reporte PO Validados CV
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/getExcelPOvalidadosCV)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar órdenes de pedido de mano de obra validadas y expedientes en base de datos
    alt Consulta retorna registros de PO validadas
        Repositorio-->>Orquestador: Retornar matriz de órdenes validadas con costos, jefaturas y zonales
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 11 columnas canónicas
        loop Por cada orden de pedido validada
            Orquestador->>FlujoSalida: Escribir fila formateada (PTR, Itemplan, EECC, Subproyecto, Proyecto, Zonal, Jefatura, Fecha, Costo, Area, Estado Itemplan)
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (po_mo_pdt_hoja_gestion_cv.csv)
        Consola-->>Operador: Proveer descarga directa del archivo en el navegador
    else Consulta sin registros identificados
        Repositorio-->>Orquestador: Retornar lista vacía de registros
        Orquestador->>FlujoSalida: Emitir estructura base con cabeceras canónicas
        Orquestador-->>Consola: Transmitir archivo plano estructurado básico
        Consola-->>Operador: Entregar archivo sin registros de detalle
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Invocación y Parámetros
El flujo de extracción se activa mediante los siguientes controles operativos de la interfaz:

| Identificador Componente UI | Tipo de Control Funcional | Ubicación en Pantalla | Comportamiento y Validación |
|---|---|---|---|
| `enlace_po_validados_cv` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_po_validados_cv` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/getExcelPOvalidadosCV` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 11 Columnas del Archivo Generado
El archivo generado contiene exactamente las 11 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `PTR` | Código PO / PTR (`row->ptr` / `codigo_po`) | Texto | Identificador unívoco de la orden de pedido de mano de obra. |
| 2 | `ITEM PLAN` | Código de Itemplan (`row->itemplan`) | Texto (13 dígitos) | Identificador estándar del proyecto de obra de Red Fija. |
| 3 | `EMPRESA COLABORADORA` | Empresa colaboradora (`row->empresaColabDesc`) | Texto | Razón social o denominación de la contrata asignada. |
| 4 | `SUBPROYECTO` | Descripción de subproyecto (`row->subProyectoDesc`) | Texto | Subproyecto específico de infraestructura vertical. |
| 5 | `PROYECTO` | Descripción de proyecto (`row->proyectoDesc`) | Texto | Macroproyecto de telecomunicaciones asociado. |
| 6 | `ZONAL` | Zonal geográfica (`row->zonalDesc`) | Texto | Región operativa territorial de la obra. |
| 7 | `JEFATURA` | Jefatura técnica (`row->jefatura`) | Texto | Jefatura zonal responsable de la supervisión técnica. |
| 8 | `FECHA` | Fecha de validación (`row->f_ult_est`) | Fecha / Texto | Marca temporal en la que la orden fue validada operativamente. |
| 9 | `COSTO` | Monto de mano de obra (`row->monto_mo`) | Decimal | Costo total valorizado de mano de obra (S/). |
| 10 | `AREA` | Área técnica responsable (`row->areaDesc`) | Texto | Especialidad técnica de la estación operativa asignada. |
| 11 | `ESTADO DE ITEMPLAN` | Estado del plan de obra (`row->estadoPlanDesc`) | Texto | Estado actual del plan de obra en su ciclo de vida. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin registros de órdenes validadas | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de órdenes de pedido validadas bajo los criterios solicitados." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda gestión de órdenes de pedido y liquidaciones de obra se asocia obligatoriamente a planes de obra que cuenten con codificación oficial de Itemplan de 13 dígitos y estados operativos válidos de ejecución o liquidación.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** Las órdenes de pedido de mano de obra en estado validado (`estado_po = 5`) no certificadas previamente constituyen la base para el seguimiento financiero, auditoría de expedientes y conciliación de hojas de gestión en edificios.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de PO Validadas de Crecimiento Vertical [HU-FIJ-077]
* **Propósito Operativo:** Brindar a los gestores de obra, jefes de obra de contratistas, evaluadores técnicos y auditores un mecanismo estructurado para descargar el consolidado de órdenes de pedido (PO/PTR) de mano de obra validadas y pendientes de certificación en proyectos de Crecimiento Vertical.
* **Criterios de Entrada:** Invocación del endpoint `/getExcelPOvalidadosCV` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y los privilegios asignados al operador.
  2. Consultar el repositorio central unificando `web_unificada` y `planobra_po` con detalle de planes de obra (`planobra`), estados del plan (`estadoplan`), subproyectos (`subproyecto`), proyectos (`proyecto`), zonales (`zonal`), estaciones (`subproyectoestacion`, `estacionarea`, `area`), empresas colaboradoras (`empresacolab`), centrales (`central`, `pqt_central`), auditoría de certificación (`certificacion_mo`) y expedientes de obra (`itemplan_expediente`).
  3. Ejecutar la doble consulta (`UNION ALL`) discriminando órdenes con estado de innovación '06' o `estado_po = 5`, valorización de mano de obra mayor a cero, excluyendo estados terminales Trunco [10], Suspendido [18] y Cancelado [6] salvo en estaciones Diseño [1] o Licencia [20], filtrando registros que no cuenten con certificación previa (`certificacion_mo.estado_validado = 1`) y verificando expediente finalizado activo cuando aplique.
  4. Recuperar las 11 variables canónicas: PTR, Itemplan, Empresa Colaboradora, Subproyecto, Proyecto, Zonal, Jefatura, Fecha, Costo, Área y Estado de Itemplan.
  5. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="po_mo_pdt_hoja_gestion_cv.csv"`).
  6. Escribir en el flujo de salida la cabecera canónica de 11 columnas separadas por tabulador (`\t`).
  7. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  8. Registrar el evento en la bitácora transaccional mediante `logTrack('EXTRACTOR/PO VALIDADOS')`.
  9. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `po_mo_pdt_hoja_gestion_cv.csv` en la estación de trabajo del operador, garantizando control riguroso de las valorizaciones de mano de obra pendientes de hoja de gestión en edificios.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getExcelPOvalidadosCV` asociado al método `generar_excelPOvalidadosCV` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getReportePOvalidadosCV()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Conciliación Financiera y Gestión de Pago:** Monitoreo de órdenes de trabajo validadas pendientes de emisión de hoja de gestión y facturación por las contratas.
- **Auditoría de Expedientes Técnicos:** Comprobación de que las órdenes de mano de obra validadas cuenten con expedientes documentales activos y finalizados antes de proceder a la certificación.
- **Seguimiento Presupuestal por Jefatura y Zonal:** Consolidación de costos incurridos por zona geográfica para el control del gasto operativo en despliegue de infraestructura interna.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de PO Validadas CV (Happy Path)
* **Dado que** un Gestor de Obra, Jefe de Obra EECC, Validador PQT o Administrador cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** órdenes de pedido validadas con valorizaciones de mano de obra no certificadas en el repositorio central,
* **Cuando** el usuario selecciona la opción de descarga correspondiente al endpoint `/getExcelPOvalidadosCV`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 11 columnas canónicas (`PTR`, `ITEM PLAN`, `EMPRESA COLABORADORA`, `SUBPROYECTO`, `PROYECTO`, `ZONAL`, `JEFATURA`, `FECHA`, `COSTO`, `AREA`, `ESTADO DE ITEMPLAN`),
* **Y el archivo** se descarga en el navegador con el nombre `po_mo_pdt_hoja_gestion_cv.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Órdenes Validadas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen órdenes de pedido validadas que cumplan los criterios de filtrado,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 11 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
