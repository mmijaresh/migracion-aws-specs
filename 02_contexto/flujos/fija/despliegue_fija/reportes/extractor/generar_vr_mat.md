---
title: "Flujo de Proceso - Extractor Reporte de Solicitud Vale de Reserva Material Pendiente Robot"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-072"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/generar_vr_mat"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_vr_mat"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Solicitud Vale de Reserva Material Pendiente Robot (`/generar_vr_mat`)

> **Identificador de Flujo:** `FL-FIJ-EXT-SOLICITUD-VR-MATERIAL-ROBOT`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_vr_mat`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getSolicitudVrMaterial`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-072`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza los requerimientos funcionales, técnicos y de control operacional para la generación y descarga estructurada en flujo continuo del **Reporte de Solicitud de Vales de Reserva de Material Pendientes de Atención por Robot SAP (RPA)** a través del endpoint `/generar_vr_mat`.

Este servicio proporciona a los equipos de gestión de materiales, supervisores de obra, programadores logísticos y auditores de procesos una visión detallada de los ítems y cantidades de materiales solicitados en vales de reserva que se encuentran pendientes de atención por el robot (`fecha_atencion IS NULL AND send_rpa = 1`), vinculando el código de Itemplan, la orden de trabajo (`codigo_po`), el número de vale de reserva asignado, el código y costo unitario del material, la contratista ejecutora (`empresaColabDesc`), el tipo de solicitud, proyecto, subproyecto, imputaciones presupuestales PEP (`pep1`, `pep2`) y el grafo operativo de red.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central unificando las tablas maestras y transaccionales: solicitudes de vales de reserva (`solicitud_vale_reserva`), órdenes de compra y materiales de obra (`planobra_po`), empresas colaboradoras (`empresacolab`), planes de obra (`planobra`), subproyectos (`subproyecto`), proyectos (`proyecto`), catálogo maestro de materiales (`material`) y catálogo de tipos de solicitud (`tipo_solicitud`).
2. El filtrado riguroso de solicitudes de material pendientes de atención física (`fecha_atencion IS NULL`) marcadas para despacho automatizado robotizado (`send_rpa = 1`), ordenadas de manera secuencial por código de orden de trabajo (`ORDER BY ppo.codigo_po`).
3. El registro de trazabilidad y auditoría operativa en la bitácora transaccional mediante el método de tracking `logTrack('EXTRACTOR/SOLICITUD VR PENDIENTE ROBOT.')`.
4. La generación dinámica y descarga en flujo binario continuo (`php://output`) de un archivo CSV plano denominado `vr_mat_pend_robot.csv` con exactamente 14 columnas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Descarga de VR Pendiente Robot** | **A / R** | C | C | **R** | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta de Solicitudes VR Pendientes RPA en Repositorio Central** | I | I | I | I | I | **A / R** |
| **4. Registro de Auditoría en Bitácora Transaccional** | I | I | I | I | I | **A / R** |
| **5. Ensamblado de Cabeceras y Filas en Flujo de Salida Estructurado** | I | I | I | I | I | **A / R** |
| **6. Transmisión Inmediata de Archivo Plano al Puesto de Trabajo** | **A** | I | I | **A** | **A** | **R / S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Responsable final de la exactitud del proceso y de la toma de decisiones.
- **R (Responsible):** Encargado de ejecutar la operación funcional o el servicio técnico.
- **C (Consulted):** Rol consultado para clarificaciones de diseño o requerimientos.
- **I (Informed):** Rol que recibe notificación o información del resultado.
- **S (Support):** Servicio de apoyo automatizado que orquesta la infraestructura.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Privilegios de Sesión
Para ejecutar la extracción del reporte de solicitudes de vale de reserva pendientes de robot, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Solicitudes Pendientes:** Deben existir solicitudes de vales de reserva en estado pendiente de atención (`fecha_atencion IS NULL`) marcadas para el proceso de robotización (`send_rpa = 1`).

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control de aprovisionamiento de materiales de obra.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de coordinar solicitudes y recepción física de materiales en obra.
- **Validador PQT [Perfil ID: 51]:** Evaluador técnico de partidas y conciliación de requerimientos de materiales en obras paquetizadas.
- **Gestor VR [Perfil ID: 78]:** Responsable logístico de la emisión, seguimiento y conciliación de vales de reserva y abastecimiento con SAP.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras (`planobra`), órdenes de trabajo (`codigo_po`) y solicitudes de materiales asociadas se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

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
2. **Paso 2 (Disparo de Generación del Reporte):** En el panel de control de reportes operativos, el usuario selecciona el enlace o botón correspondiente a la descarga del reporte de vales de reserva de material pendientes vinculado a `/generar_vr_mat`.
3. **Paso 3 (Extracción de Solicitudes en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos relacional y ejecuta la consulta de extracción unificando solicitudes de vales de reserva pendientes de atención (`fecha_atencion IS NULL`) marcadas para el robot RPA (`send_rpa = 1`), asociadas a sus órdenes de trabajo, materiales y planes de obra.
4. **Paso 4 (Registro en Bitácora de Auditoría):** El sistema registra el evento de extracción en la traza transaccional mediante el método de auditoría operativa `logTrack('EXTRACTOR/SOLICITUD VR PENDIENTE ROBOT.')`.
5. **Paso 5 (Ensamblado y Sanitización en Flujo de Salida):** Los registros recuperados son formateados dinámicamente en tiempo real en el flujo de salida (`php://output`), generando la cabecera canónica de 14 columnas y emitiendo los valores limpios de cadenas delimitados por tabulaciones (`\t`).
6. **Paso 6 (Descarga Directa del Archivo en Navegador):** Se envían las cabeceras HTTP binarias (`application/octet-stream`, archivo `vr_mat_pend_robot.csv`), transfiriendo inmediatamente el archivo plano a la estación de trabajo del operador sin almacenamiento temporal en el servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse solicitudes de material pendientes de robotización en la base de datos, el servicio concluye el flujo generando un archivo plano conteniendo únicamente la cabecera canónica de 14 columnas o emitiendo una notificación informativa controlada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Vales Pendientes Robot "]
        A["Operador Solicita Descarga de VR Pendiente Robot"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos en Repositorio Central "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Solicitudes de Vale de Reserva Pendientes de Robot"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Solicitudes Pendientes Disponibles?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 14 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo vr_mat_pend_robot.csv al Terminal del Operador"]
        I --> J["Operación de Descarga Finalizada con Éxito"]
        E -- "No: Sin Solicitudes" --> K["Descargar Archivo con Cabeceras Estándar de Control"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor de Materiales
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant FlujoSalida as Flujo Binario de Descarga

    Operador->>Consola: Seleccionar opción Descarga VR Pendiente Robot
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/generar_vr_mat)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar solicitudes de material pendientes de robot en base de datos
    alt Consulta retorna solicitudes pendientes de robot
        Repositorio-->>Orquestador: Retornar lista de materiales y órdenes de trabajo pendientes
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 14 columnas canónicas
        loop Por cada solicitud de material pendiente de atención
            Orquestador->>FlujoSalida: Escribir fila formateada (Itemplan, PO, VR, Material, Costo, Cantidad, EECC, PEPs)
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (vr_mat_pend_robot.csv)
        Consola-->>Operador: Proveer descarga directa del archivo en el navegador
    else Consulta sin solicitudes registradas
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
| `enlace_vr_mat_robot` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_vr_mat` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/generar_vr_mat` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 14 Columnas del Archivo Generado
El archivo generado contiene exactamente las 14 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código identificador de obra (`ppo.itemplan`) | Texto (13 dígitos) | Identificador único estandarizado del plan de obra de Red Fija. |
| 2 | `PO` | Orden de Trabajo de Material (`ppo.codigo_po`) | Texto | Código identificador de la PO asociada a la solicitud de reserva. |
| 3 | `VR` | Código del vale de reserva (`ppo.vale_reserva`) | Texto | Identificador del vale de reserva asignado en el sistema. |
| 4 | `CODIGO MATERIAL` | Identificador de material (`s.material`) | Alfanumérico | Código oficial del ítem de material registrado en catálogo logístico. |
| 5 | `MATERIAL` | Descripción de material (`ma.descrip_material`) | Texto | Denominación técnica y características comerciales del material. |
| 6 | `COSTO MAT.` | Costo unitario de material (`ma.costo_material`) | Decimal | Valor unitario valorizado del material en moneda de gestión. |
| 7 | `CANTIDAD` | Cantidad inicial solicitada (`s.cantidadInicio`) | Numérico / Entero | Volumen total de unidades del material requeridas en el vale. |
| 8 | `EECC` | Empresa colaboradora (`e.empresaColabDesc`) | Texto | Nombre de la contratista ejecutora responsable de la obra. |
| 9 | `TIPO SOLICITUD` | Tipo de solicitud (`ts.descripcion`) | Texto | Descripción en mayúsculas del tipo funcional de la solicitud. |
| 10 | `PROYECTO` | Nombre de proyecto (`p.proyectoDesc`) | Texto | Descripción del proyecto macro al que pertenece la obra. |
| 11 | `SUBPROYECTO` | Nombre de subproyecto (`su.subproyectoDesc`) | Texto | Subproyecto específico o red técnica asociada al Itemplan. |
| 12 | `PEP1` | Elemento PEP primario (`ppo.pep1`) | Alfanumérico | Estructura de imputación presupuestal y de costos de nivel superior. |
| 13 | `PEP2` | Elemento PEP secundario (`ppo.pep2`) | Alfanumérico | Estructura de imputación presupuestal y de costos de segundo nivel. |
| 14 | `GRAFO` | Grafo de red operativa (`ppo.grafo`) | Alfanumérico | Código de grafo asociado para la imputación y liquidación en SAP. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin solicitudes pendientes de robot | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de solicitudes de vales de reserva de material pendientes de atención por robot." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda gestión de vales de reserva de materiales y despachos de obra se asocia obligatoriamente a planes de obra que cuenten con codificación oficial de Itemplan de 13 dígitos y estados operativos válidos.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** La información de solicitudes de vales de reserva marcadas para procesamiento automático por robots RPA (`send_rpa = 1`) y pendientes de atención (`fecha_atencion IS NULL`) constituye la fuente única de verdad para la cola de procesamiento desatendido y el monitoreo de interfases logísticas con SAP.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Vales de Reserva de Material Pendientes Robot [HU-FIJ-072]
* **Propósito Operativo:** Brindar a los gestores de materiales, supervisores de obra y operadores de procesos automatizados un mecanismo estructurado para descargar el consolidado de solicitudes de vales de reserva de materiales pendientes de atención por robot SAP (RPA).
* **Criterios de Entrada:** Invocación del endpoint `/generar_vr_mat` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y los privilegios asignados al operador.
  2. Consultar el repositorio central unificando solicitudes de vales de reserva con atención pendiente (`fecha_atencion IS NULL`) y marca de envío a robot (`send_rpa = 1`), cruzando con órdenes de trabajo (`planobra_po`), empresas colaboradoras, plan de obra, subproyectos, proyectos, catálogo de materiales y tipos de solicitud, ordenadas por código de orden de trabajo.
  3. Recuperar las 14 variables canónicas de logística: Itemplan, PO, VR, Código Material, Material, Costo Material, Cantidad, Empresa Colaboradora, Tipo Solicitud, Proyecto, Subproyecto, PEP1, PEP2 y Grafo.
  4. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="vr_mat_pend_robot.csv"`).
  5. Escribir en el flujo de salida la cabecera canónica de 14 columnas separadas por tabulador (`\t`).
  6. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  7. Registrar el evento en la bitácora transaccional mediante `logTrack('EXTRACTOR/SOLICITUD VR PENDIENTE ROBOT.')`.
  8. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `vr_mat_pend_robot.csv` en la estación de trabajo del operador, garantizando control ágil y auditoría permanente de la cola de aprovisionamiento de materiales vía RPA.
* 📌 *Traza Legacy de Verificación:* Endpoint `/generar_vr_mat` asociado al método `generar_vr_mat` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getSolicitudVrMaterial()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Automatización RPA y Robotización SAP:** Control y supervisión de la cola de transacciones pendientes de ejecución por el robot de reservas en SAP.
- **Gestión de Abastecimiento y Almacenes Centrales:** Verificación anticipada de la demanda de materiales requeridos para el despliegue técnico de obras en ejecución.
- **Auditoría y Liquidación Presupuestal:** Conciliación cruzada de imputaciones PEP1, PEP2 y grafos contables frente a las órdenes de compra y partidas de obra aprobadas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Vales de Material Pendientes Robot (Happy Path)
* **Dado que** un Gestor de Materiales o Gestor de Obra cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** solicitudes de vales de reserva pendientes de robot (`fecha_atencion IS NULL AND send_rpa = 1`) en el repositorio central,
* **Cuando** el usuario selecciona la opción de descarga correspondiente al endpoint `/generar_vr_mat`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 14 columnas canónicas (`ITEMPLAN`, `PO`, `VR`, `CODIGO MATERIAL`, `MATERIAL`, `COSTO MAT.`, `CANTIDAD`, `EECC`, `TIPO SOLICITUD`, `PROYECTO`, `SUBPROYECTO`, `PEP1`, `PEP2`, `GRAFO`),
* **Y el archivo** se descarga en el navegador con el nombre `vr_mat_pend_robot.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Solicitudes Registradas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen solicitudes de material pendientes de robot,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 14 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
