---
title: "Flujo de Proceso - Extractor Reporte de Vales de Reserva con Devolución"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-071"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/generar_vale_reserva_dev"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_vale_reserva_dev"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Vales de Reserva con Devolución (`/generar_vale_reserva_dev`)

> **Identificador de Flujo:** `FL-FIJ-EXT-VALE-RESERVA-DEV`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_vale_reserva_dev`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getValeReservaDevolucion`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-071`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza los requerimientos funcionales, técnicos y de control operacional para la generación y descarga estructurada en flujo continuo del **Reporte de Vales de Reserva con Devolución de Materiales** a través del endpoint `/generar_vale_reserva_dev`.

Este servicio proporciona a las áreas de gestión de materiales, control de almacenes, jefaturas de despliegue y auditoría logística una visión consolidada de todas las solicitudes de vales de reserva de devolución (`flg_tipo_solicitud = 4`) debidamente atendidas (`fecha_atencion IS NOT NULL`), vinculando la Orden de Trabajo de Material (`s.ptr`), el código de Itemplan de la obra, el almacén de destino, la jefatura SAP y la empresa colaboradora ejecutora.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central unificando las tablas transaccionales y maestras: solicitudes de vales de reserva (`solicitud_vale_reserva`), jefaturas SAP (`jefatura_sap`), empresas colaboradoras (`empresacolab`), planes de obra (`planobra`), subproyectos (`subproyecto`), proyectos (`proyecto`) y la matriz de asignación territorial (`jefatura_sap_x_empresacolab`).
2. El filtrado estricto por solicitudes de devolución atendidas (`flg_tipo_solicitud = 4 AND fecha_atencion IS NOT NULL`) agrupadas canónicamente por identificador de Orden de Trabajo (`GROUP BY s.ptr`).
3. El registro de auditoría en la bitácora transaccional (`logTrack('EXTRACTOR/VALE RESERVA DEV.')`).
4. La generación dinámica y descarga en flujo binario continuo (`php://output`) de un archivo CSV plano denominado `vale_reserva_dev.csv` con exactamente 10 columnas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Descarga de VR Devolución** | **A / R** | C | C | **R** | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta de Vales de Devolución Atendidos en Repositorio Central** | I | I | I | I | I | **A / R** |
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
Para ejecutar la extracción del reporte de vales de reserva con devolución, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Solicitudes de Devolución:** Deben existir solicitudes de vales de reserva categorizadas bajo el tipo de devolución (`flg_tipo_solicitud = 4`) con atención confirmada (`fecha_atencion IS NOT NULL`).

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control de liquidación de materiales de obra.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de coordinar reintegros físicos y devoluciones a almacenes centrales.
- **Validador PQT [Perfil ID: 51]:** Evaluador técnico de liquidaciones y conciliación de saldos de obra paquetizada.
- **Gestor VR [Perfil ID: 78]:** Responsable logístico de la emisión, seguimiento y conciliación de vales de reserva de materiales.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras y órdenes de trabajo (`s.ptr`) asociadas a solicitudes de materiales y devoluciones de vales de reserva se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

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
2. **Paso 2 (Disparo de Generación del Reporte):** En el panel de control de reportes operativos, el usuario selecciona el enlace o botón correspondiente a **VR. Devolución** vinculado al endpoint `/generar_vale_reserva_dev`.
3. **Paso 3 (Extracción de Vales en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos relacional y ejecuta la consulta de extracción en `solicitud_vale_reserva` cruzada con `jefatura_sap`, `empresacolab`, `planobra`, `subproyecto`, `proyecto` y `jefatura_sap_x_empresacolab`.
4. **Paso 4 (Registro en Bitácora de Auditoría):** El sistema registra el evento de extracción en la traza transaccional mediante el método `logTrack('EXTRACTOR/VALE RESERVA DEV.')`.
5. **Paso 5 (Ensamblado y Sanitización en Flujo de Salida):** Los registros obtenidos son formateados en tiempo real en el flujo de salida (`php://output`), generando la cabecera canónica de 10 columnas y emitiendo los valores formateados con codificación de texto limpia y delimitados por tabulaciones (`\t`).
6. **Paso 6 (Descarga Directa del Archivo en Navegador):** Se envían las cabeceras HTTP binarias (`application/octet-stream`, archivo `vale_reserva_dev.csv`), transfiriendo inmediatamente el archivo plano a la estación del usuario sin persistencia temporal en disco del servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse solicitudes de devolución atendidas en la base de datos, el servicio cierra el flujo generando un archivo plano conteniendo únicamente la cabecera canónica de 10 columnas o emitiendo una notificación informativa controlada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Vales de Devolución "]
        A["Operador Solicita Descarga de VR Devolución"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos en Repositorio Central "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Solicitudes de Devolución Atendidas con Detalles de Obra"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Solicitudes de Devolución Disponibles?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 10 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo vale_reserva_dev.csv al Terminal del Operador"]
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

    Operador->>Consola: Seleccionar opción Descarga VR Devolución
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/generar_vale_reserva_dev)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar solicitudes en solicitud_vale_reserva, planobra y catálogos asociados
    alt Consulta retorna solicitudes de devolución atendidas
        Repositorio-->>Orquestador: Retornar lista de vales de reserva con datos de obra y almacén
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 10 columnas canónicas
        loop Por cada vale de reserva con devolución atendido
            Orquestador->>FlujoSalida: Escribir fila formateada (VR, Robot, Fecha, EECC, Jefatura, Proyecto, Almacén, PO)
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (vale_reserva_dev.csv)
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
| `enlace_vr_devolucion` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_vr_dev` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/generar_vale_reserva_dev` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 10 Columnas del Archivo Generado
El archivo generado contiene exactamente las 10 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `VR` | Código del vale de reserva manual (`s.vr`) | Texto | Identificador del vale de reserva generado en sistema o gestión manual. |
| 2 | `VR ROBOT` | Código de vale de reserva automatizado (`s.vr_robot`) | Texto | Identificador del vale de reserva tramitado a través del proceso RPA robotizado. |
| 3 | `FECHA ATENCION` | Fecha de atención del vale (`s.fecha_atencion`) | Timestamp | Fecha y hora en la que se confirmó la atención de la solicitud de devolución. |
| 4 | `EECC` | Empresa colaboradora (`e.empresaColabDesc`) | Texto | Denominación de la contrata ejecutora responsable del material. |
| 5 | `JEFATURA SAP` | Jefatura de gestión SAP (`j.descripcion`) | Texto | Nombre de la jefatura organizativa responsable de la imputación logística. |
| 6 | `PROYECTO` | Nombre del proyecto (`pro.proyectoDesc`) | Texto | Descripción del proyecto macro al que pertenece la obra. |
| 7 | `SUBPROYECTO` | Nombre del subproyecto (`su.subProyectoDesc`) | Texto | Tipo específico de red o subproyecto técnico asociado al Itemplan. |
| 8 | `COD ALMANCEN` | Código de almacén de devolución (`s.codAlmacen`) | Texto | Identificador del centro o almacén logístico donde ingresa el material devuelto. |
| 9 | `ITEMPLAN` | Código identificador de obra (`po.itemplan`) | Texto (13 dígitos) | Identificador único estandarizado del plan de obra de Red Fija. |
| 10 | `PO.` | Orden de Trabajo de Material (`s.ptr`) | Texto | Código de la PO / PTR asociada a la reserva y devolución del material. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin solicitudes de devolución atendidas | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de solicitudes de vales de reserva de devolución atendidas." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda gestión de vales de reserva de devolución y vinculación de materiales se asocia obligatoriamente a obras que cuenten con codificación oficial de Itemplan de 13 dígitos y estados operativos consistentes.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** La información de vales de reserva tramitados manual o automáticamente vía robot RPA constituye insumo mandatorio para el control logístico, la conciliación de inventarios en almacenes centrales y la liquidación de materiales con empresas colaboradoras.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Vales de Reserva con Devolución [HU-FIJ-071]
* **Propósito Operativo:** Brindar a los gestores de materiales, supervisores de obra y auditores logísticos un mecanismo estructurado para descargar el consolidado de vales de reserva con devolución de materiales asociados a órdenes de trabajo de obra.
* **Criterios de Entrada:** Invocación del endpoint `/generar_vale_reserva_dev` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y las facultades del operador.
  2. Consultar el repositorio central consolidando solicitudes de vales de reserva con tipo devolución (`flg_tipo_solicitud = 4`) y atención registrada (`fecha_atencion IS NOT NULL`), cruzando con jefaturas SAP, empresas colaboradoras, plan de obra, proyectos y subproyectos, agrupadas por `s.ptr`.
  3. Recuperar las 10 variables canónicas de logística: VR, VR Robot, Fecha Atención, Empresa Colaboradora, Jefatura SAP, Proyecto, Subproyecto, Código de Almacén, Itemplan y Orden de Trabajo (PO/PTR).
  4. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="vale_reserva_dev.csv"`).
  5. Escribir en el flujo de salida la cabecera canónica de 10 columnas separadas por tabulador (`\t`).
  6. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  7. Registrar el evento en la traza transaccional mediante `logTrack('EXTRACTOR/VALE RESERVA DEV.')`.
  8. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `vale_reserva_dev.csv` en la estación de trabajo del operador, garantizando control y conciliación ágil de inventarios devueltos de obras de Red Fija.
* 📌 *Traza Legacy de Verificación:* Endpoint `/generar_vale_reserva_dev` asociado al método `generar_vale_reserva_dev` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getValeReservaDevolucion()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Control de Inventarios y Almacenes Centrales:** Verificación física y documental de los materiales devueltos por las contratas en los almacenes autorizados.
- **Liquidación Logística de Obras y Cierre de PTR:** Conciliación entre los materiales asignados inicialmente a la obra y los saldos reales devueltos tras la ejecución técnica.
- **Auditoría de Procesos Robotizados (RPA):** Monitoreo del porcentaje de atención de vales tramitados por robots frente a gestiones manuales para evaluación de eficiencia operacional.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Vales de Devolución (Happy Path)
* **Dado que** un Gestor de Materiales o Gestor de Obra cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** solicitudes de vales de reserva de devolución atendidas en el repositorio central,
* **Cuando** el usuario selecciona la opción de descarga correspondiente al endpoint `/generar_vale_reserva_dev`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 10 columnas canónicas (`VR`, `VR ROBOT`, `FECHA ATENCION`, `EECC`, `JEFATURA SAP`, `PROYECTO`, `SUBPROYECTO`, `COD ALMANCEN`, `ITEMPLAN`, `PO.`),
* **Y el archivo** se descarga en el navegador con el nombre `vale_reserva_dev.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Solicitudes Registradas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen solicitudes de devolución atendidas,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 10 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
