---
title: "Flujo de Proceso - Extractor Reporte de Validación y Edición de Partidas Crecimiento Vertical"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-073"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/getCvReportEdi"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarReporteVerticarEdicion"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Validación y Edición de Partidas Crecimiento Vertical (`/getCvReportEdi`)

> **Identificador de Flujo:** `FL-FIJ-EXT-CV-REPORTE-VALIDA-EDICION`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generarReporteVerticarEdicion`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getDetalleReporteVertical`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-073`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza los requerimientos funcionales, técnicos y de control operacional para la generación y descarga estructurada en flujo continuo del **Reporte de Validación y Edición de Partidas de Crecimiento Vertical (CV)** a través del endpoint `/getCvReportEdi`.

Este servicio proporciona a los supervisores de obra civil, analistas de liquidación, evaluadores técnicos y auditores de costos una auditoría integral de las variaciones registradas entre las cantidades y montos iniciales proyectados frente a las cantidades y montos finales liquidados en las partidas de obras de Crecimiento Vertical (Edificios), cruzando la información de planes de obra en fases operativas de ejecución o validación con sus correspondientes órdenes de compra, vinculación con el sistema SIROPE y clasificación técnica de partidas.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central unificando las tablas maestras y transaccionales: partidas asignadas a la obra (`partida_itemplan`), planes de obra (`planobra`), subproyectos de infraestructura (`subproyecto`), empresas colaboradoras (`empresacolab`), fases de ejecución (`fase`), estados de plan de obra (`estadoplan`) y catálogo maestro de partidas de crecimiento vertical (`partidas_cv`).
2. El filtrado riguroso de expedientes de obras correspondientes a proyectos verticales (`sp.idTipoSubProyecto = 2`), que se encuentren en estados operativos válidos de liquidación o ejecución (Pre-Liquidado [ID: 4] o Terminado [ID: 21]) y que no cuenten con solicitud de orden de compra de certificación emitida (`po.solicitud_oc_certi IS NULL`).
3. La auditoría comparativa de variaciones calculando la cantidad inicial (`old_cantidad`), el importe valorizado inicial (`old_total = old_cantidad * monto`), la cantidad modificada final (`cantidad`) y el importe final resultante (`total`), junto con la homologación del estado de orden de compra (`ATENDIDO` o `SIN OC`) y la confirmación de integración con SIROPE.
4. El registro de trazabilidad y auditoría en la bitácora transaccional mediante el método de tracking `logTrack('EXTRACTOR/DETALLE LIQUIDACION C. VERTICAL')`.
5. La generación dinámica y descarga en flujo binario continuo (`php://output`) de un archivo CSV plano denominado `reporte_cv_valida.csv` con exactamente 15 columnas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción de Variaciones de Partidas CV** | **A / R** | C | **R** | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta y Cálculo de Variaciones de Partidas en Repositorio Central** | I | I | I | I | I | **A / R** |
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
Para ejecutar la extracción del reporte de validación y edición de partidas de Crecimiento Vertical, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Partidas Registradas:** Deben existir planes de obra de tipo Crecimiento Vertical (`idTipoSubProyecto = 2`) en estados Pre-Liquidado [ID: 4] o Terminado [ID: 21] con detalle de partidas valorizadas en base de datos.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control de certificaciones y partidas de obra.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de coordinar cubicaciones y ejecuciones de partidas en obra.
- **Validador PQT [Perfil ID: 51]:** Evaluador técnico de partidas y conciliación de variaciones de cantidades y montos en obras paquetizadas y verticales.
- **Gestor VR [Perfil ID: 78]:** Responsable logístico y administrativo de seguimiento a órdenes de compra y reservas.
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
2. **Paso 2 (Disparo de Generación del Reporte):** En el panel de control de reportes operativos de Crecimiento Vertical, el usuario selecciona el enlace o botón correspondiente a la descarga del reporte de validación y edición de partidas vinculado a `/getCvReportEdi`.
3. **Paso 3 (Extracción de Partidas en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos relacional y ejecuta la consulta de extracción unificando partidas de obras de Crecimiento Vertical (`sp.idTipoSubProyecto = 2`), en estados Pre-Liquidado [ID: 4] o Terminado [ID: 21], sin solicitud de certificación activa (`po.solicitud_oc_certi IS NULL`), calculando las variaciones entre cantidades y montos anteriores y finales.
4. **Paso 4 (Registro en Bitácora de Auditoría):** El sistema registra el evento de extracción en la traza transaccional mediante el método de auditoría operativa `logTrack('EXTRACTOR/DETALLE LIQUIDACION C. VERTICAL')`.
5. **Paso 5 (Ensamblado y Sanitización en Flujo de Salida):** Los registros recuperados son formateados dinámicamente en tiempo real en el flujo de salida (`php://output`), generando la cabecera canónica de 15 columnas y emitiendo los valores limpios de cadenas delimitados por tabulaciones (`\t`).
6. **Paso 6 (Descarga Directa del Archivo en Navegador):** Se envían las cabeceras HTTP binarias (`application/octet-stream`, archivo `reporte_cv_valida.csv`), transfiriendo inmediatamente el archivo plano a la estación de trabajo del operador sin almacenamiento intermedio en disco del servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse partidas en obras de crecimiento vertical bajo los criterios de filtrado en la base de datos, el servicio concluye el flujo generando un archivo plano conteniendo únicamente la cabecera canónica de 15 columnas o emitiendo una notificación informativa controlada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Partidas CV "]
        A["Operador Solicita Descarga de Validación Partidas CV"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos en Repositorio Central "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Detalle de Partidas CV y Variaciones en Base de Datos"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Partidas CV Registradas?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 15 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo reporte_cv_valida.csv al Terminal del Operador"]
        I --> J["Operación de Descarga Finalizada con Éxito"]
        E -- "No: Sin Registros" --> K["Descargar Archivo con Cabeceras Estándar de Control"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Validador de Partidas
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant FlujoSalida as Flujo Binario de Descarga

    Operador->>Consola: Seleccionar opción Descarga Reporte Validación Edición CV
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/getCvReportEdi)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar detalle de partidas CV y variaciones de montos en base de datos
    alt Consulta retorna registros de partidas CV
        Repositorio-->>Orquestador: Retornar matriz de partidas con cantidades y montos anteriores y nuevos
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 15 columnas canónicas
        loop Por cada partida de obra vertical
            Orquestador->>FlujoSalida: Escribir fila formateada (Itemplan, Subproyecto, Estado, Fase, Proyecto, EECC, SIROPE, OC, Partida, Tipo, Monto, Cant. Ant., Total Ant., Cant. Nueva, Total Nuevo)
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (reporte_cv_valida.csv)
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
| `enlace_cv_report_edi` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_cv_edi` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/getCvReportEdi` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 15 Columnas del Archivo Generado
El archivo generado contiene exactamente las 15 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código identificador de obra (`po.itemplan`) | Texto (13 dígitos) | Identificador único estandarizado del plan de obra de Red Fija. |
| 2 | `SUB PROYECTO` | Descripción de subproyecto (`sp.subProyectoDesc`) | Texto | Subproyecto específico o red técnica asociada al Itemplan. |
| 3 | `ESTADO IP` | Estado del plan de obra (`ep.estadoPlanDesc`) | Texto | Estado operativo actual de la obra (Pre-Liquidado [ID: 4] o Terminado [ID: 21]). |
| 4 | `FASE` | Fase de ejecución (`f.faseDesc`) | Texto | Fase anual o programática asociada a la obra. |
| 5 | `NOMBRE PROYECTO` | Nombre de la obra (`po.nombreProyecto`) | Texto | Denominación descriptiva de la obra o edificio intervenido. |
| 6 | `EECC` | Empresa colaboradora (`ec.empresaColabDesc`) | Texto | Nombre de la contratista ejecutora responsable de la obra. |
| 7 | `SIROPE` | Indicador de integración SIROPE (`po.has_sirope`) | Texto | Valor evaluado: 'SI' si cuenta con SIROPE o 'NO' en caso contrario. |
| 8 | `ORDEN COMPRA` | Estado u orden de compra (`po.orden_compra`) | Texto | Número de OC si está 'ATENDIDO' o texto 'SIN OC' en caso contrario. |
| 9 | `PARTIDA` | Descripción de partida CV (`pc.descripcion`) | Texto | Denominación oficial de la partida de Crecimiento Vertical según catálogo. |
| 10 | `TIPO PARTIDA` | Tipo clasificado de partida (`pi.idTipoPartida`) | Texto | Clasificación homologada: 'SUBTERRANEO' (1), 'AEREO' (2) u 'OBRA CIVIL' (3). |
| 11 | `MONTO` | Costo unitario de la partida (`pi.monto`) | Decimal | Costo unitario pactado para la partida en moneda de gestión. |
| 12 | `CANTIDAD ANTERIOR` | Cantidad inicial proyectada (`pi.old_cantidad`) | Numérico / Decimal | Volumen inicial de unidades presupuestadas en la partida antes de la edición. |
| 13 | `TOTAL ANTERIOR` | Total inicial valorizado (`old_total`) | Decimal | Monto valorizado anterior formateado a 2 decimales (`old_cantidad * monto`). |
| 14 | `CANTIDAD NUEVA` | Cantidad final ejecutada (`pi.cantidad`) | Numérico / Decimal | Volumen final de unidades registradas tras la validación o edición. |
| 15 | `TOTAL NUEVO` | Total final valorizado (`pi.total`) | Decimal | Monto valorizado final resultante formateado a 2 decimales. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin partidas de crecimiento vertical | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de partidas de crecimiento vertical bajo los criterios solicitados." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda gestión de partidas y cubicaciones de obra se asocia obligatoriamente a planes de obra que cuenten con codificación oficial de Itemplan de 13 dígitos y estados operativos válidos de ejecución o liquidación.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** Las variaciones de partidas y montos en obras de crecimiento vertical sujetas a control SIROPE y órdenes de compra de certificación constituyen la base para la auditoría de costos y la conciliación contable de fin de obra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Validación y Edición de Partidas CV [HU-FIJ-073]
* **Propósito Operativo:** Brindar a los validadores técnicos, supervisores de obra civil y auditores de costos un mecanismo estructurado para descargar el consolidado de validación y edición de partidas de Crecimiento Vertical con trazabilidad de variaciones entre cantidades y montos anteriores y nuevos.
* **Criterios de Entrada:** Invocación del endpoint `/getCvReportEdi` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y los privilegios asignados al operador.
  2. Consultar el repositorio central unificando partidas (`partida_itemplan`), planes de obra (`planobra`), subproyectos verticales (`subproyecto`, `idTipoSubProyecto = 2`), empresas colaboradoras, fases, estados de plan (Pre-Liquidado [ID: 4] o Terminado [ID: 21]) y catálogo de partidas CV (`partidas_cv`), filtrando obras sin orden de compra de certificación emitida (`po.solicitud_oc_certi IS NULL`).
  3. Recuperar y calcular las 15 variables canónicas: Itemplan, Subproyecto, Estado IP, Fase, Nombre Proyecto, EECC, SIROPE ('SI'/'NO'), Orden Compra ('ATENDIDO' o 'SIN OC'), Descripción de Partida CV, Tipo de Partida ('SUBTERRANEO', 'AEREO' u 'OBRA CIVIL'), Monto, Cantidad Anterior, Total Anterior (`old_cantidad * monto`), Cantidad Nueva y Total Nuevo.
  4. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="reporte_cv_valida.csv"`).
  5. Escribir en el flujo de salida la cabecera canónica de 15 columnas separadas por tabulador (`\t`).
  6. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  7. Registrar el evento en la bitácora transaccional mediante `logTrack('EXTRACTOR/DETALLE LIQUIDACION C. VERTICAL')`.
  8. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `reporte_cv_valida.csv` en la estación de trabajo del operador, garantizando control riguroso de variaciones de cubicaciones y montos en proyectos verticales.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getCvReportEdi` asociado al método `generarReporteVerticarEdicion` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getDetalleReporteVertical()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Liquidación y Cierre de Obras Verticales:** Conciliación final de partidas ejecutadas contra cubicaciones presupuestadas para la certificación ante la contratista.
- **Control de Presupuestos y Auditoría de Costos:** Identificación de sobrecostos o ahorros generados por modificaciones de cantidades de partidas de obra civil y cableado.
- **Trazabilidad de Integración SIROPE:** Supervisión de la coherencia técnica de expedientes de edificios compartidos o integrados a la plataforma SIROPE.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Validación de Partidas CV (Happy Path)
* **Dado que** un Validador PQT, Gestor de Obra o Administrador cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** partidas de crecimiento vertical en estados Pre-Liquidado [ID: 4] o Terminado [ID: 21] sin certificación emitida en el repositorio central,
* **Cuando** el usuario selecciona la opción de descarga correspondiente al endpoint `/getCvReportEdi`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 15 columnas canónicas (`ITEMPLAN`, `SUB PROYECTO`, `ESTADO IP`, `FASE`, `NOMBRE PROYECTO`, `EECC`, `SIROPE`, `ORDEN COMPRA`, `PARTIDA`, `TIPO PARTIDA`, `MONTO`, `CANTIDAD ANTERIOR`, `TOTAL ANTERIOR`, `CANTIDAD NUEVA`, `TOTAL NUEVO`),
* **Y el archivo** se descarga en el navegador con el nombre `reporte_cv_valida.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Partidas Registradas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen partidas de obras verticales que cumplan los criterios de filtrado,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 15 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
