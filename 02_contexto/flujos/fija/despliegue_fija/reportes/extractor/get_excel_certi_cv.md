---
title: "Flujo de Proceso - Extractor Reporte de Certificación de Crecimiento Vertical"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-075"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/getExcelCertiCV"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelCertificacionCV"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Certificación de Crecimiento Vertical (`/getExcelCertiCV`)

> **Identificador de Flujo:** `FL-FIJ-EXT-CV-REPORTE-CERTIFICACION-CV`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_excelCertificacionCV`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getReporteCertificacionCV`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-075`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza los requerimientos funcionales, técnicos y de control operacional para la generación y descarga estructurada en flujo continuo del **Reporte de Certificación de Crecimiento Vertical (CV)** a través del endpoint `/getExcelCertiCV`.

Este servicio proporciona a los supervisores de obra civil, analistas de liquidación, evaluadores técnicos y gestores de contratistas una auditoría integral de las partidas valorizadas y certificadas en obras de Crecimiento Vertical (Edificios multifamiliares y corporativos). Permite auditar el desglose de montos, metrados, partidas de obra civil, subterráneas o aéreas, instalación de cajas terminales ópticas (CTO), cantidad de departamentos involucrados y el estado de validación técnica de la ficha técnica asociada al proyecto.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central unificando las tablas maestras y transaccionales: partidas ejecutadas por plan de obra (`partida_itemplan`), planes de obra de Red Fija (`planobra`), empresas colaboradoras (`empresacolab`), catálogo maestro de partidas de crecimiento vertical (`partidas_cv`), detalle operativo del edificio (`planobra_detalle_cv`), fases anuales de inversión (`fase`), ficha técnica de validación (`ficha_tecnica`) y materiales asociados al expediente (`itemplan_material`).
2. La determinación dinámica del tipo de partida física según la clasificación técnica registrada (`idTipoPartida`): Subterráneo, Aéreo u Obra Civil.
3. El cálculo de validación operativa (`VALIDADO`: SI/NO) en función de la existencia efectiva de la fecha de validación en la ficha técnica de la obra.
4. El registro de trazabilidad y auditoría en la bitácora transaccional mediante el método de tracking `logTrack('EXTRACTOR/CERTIFICACION CV')`.
5. La generación dinámica y descarga en flujo binario continuo (`php://output`) de un archivo CSV plano denominado `certificacion_cv.csv` con exactamente 13 columnas canónicas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción de Certificación de Partidas CV** | **A / R** | C | **R** | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta de Partidas, Fichas Técnicas y Validación en Repositorio Central** | I | I | I | I | I | **A / R** |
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
Para ejecutar la extracción del reporte de certificación de Crecimiento Vertical, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Partidas Registradas:** Deben existir registros de partidas valorizadas de Crecimiento Vertical asociadas a planes de obra con ficha técnica vinculada en la base de datos transaccional.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control presupuestal de obras en edificios.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de reportar y sustentar las partidas ejecutadas.
- **Validador PQT [Perfil ID: 51]:** Evaluador técnico responsable de auditar y aprobar la ficha técnica y partidas de obras paquetizadas y verticales.
- **Gestor VR [Perfil ID: 78]:** Responsable logístico y administrativo de seguimiento a materiales y reservas.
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
2. **Paso 2 (Disparo de Generación del Reporte):** En el panel de control de reportes operativos de Crecimiento Vertical, el usuario selecciona el enlace o botón correspondiente a la descarga del reporte de certificación de obras vinculado a `/getExcelCertiCV`.
3. **Paso 3 (Extracción de Registros en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos relacional y ejecuta la consulta de extracción unificando partidas ejecutadas (`partida_itemplan`), planes de obra (`planobra`), empresas colaboradoras (`empresacolab`), catálogo de partidas (`partidas_cv`), detalle de edificio (`planobra_detalle_cv`), fases de inversión (`fase`), fichas técnicas (`ficha_tecnica`) e instalación de CTO (`itemplan_material`).
4. **Paso 4 (Registro en Bitácora de Auditoría):** El sistema registra el evento de extracción en la traza transaccional mediante el método de auditoría operativa `logTrack('EXTRACTOR/CERTIFICACION CV')`.
5. **Paso 5 (Ensamblado y Sanitización en Flujo de Salida):** Los registros recuperados son formateados dinámicamente en tiempo real en el flujo de salida (`php://output`), generando la cabecera canónica de 13 columnas y emitiendo los valores limpios de cadenas delimitados por tabulaciones (`\t`).
6. **Paso 6 (Descarga Directa del Archivo en Navegador):** Se envían las cabeceras HTTP binarias (`application/octet-stream`, archivo `certificacion_cv.csv`), transfiriendo inmediatamente el archivo plano a la estación de trabajo del operador sin almacenamiento intermedio en disco del servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse partidas certificadas de crecimiento vertical en la base de datos, el servicio concluye el flujo generando un archivo plano conteniendo únicamente la cabecera canónica de 13 columnas o emitiendo una notificación informativa controlada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Certificación CV "]
        A["Operador Solicita Descarga de Reporte Certificación CV"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos en Repositorio Central "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Partidas Certificadas y Fichas Técnicas CV en Base de Datos"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Registros de Certificación CV?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 13 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo certificacion_cv.csv al Terminal del Operador"]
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

    Operador->>Consola: Seleccionar opción Descarga Reporte Certificación CV
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/getExcelCertiCV)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar partidas valorizadas y fichas técnicas CV en base de datos
    alt Consulta retorna registros de certificación CV
        Repositorio-->>Orquestador: Retornar matriz de partidas con montos, metrados y validaciones
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 13 columnas canónicas
        loop Por cada registro de partida valorizada
            Orquestador->>FlujoSalida: Escribir fila formateada (Itemplan, EECC, Fase, Tipo, CTO, Dptos, Descripcion, Monto, Cantidad, Total, Validado, Fechas)
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (certificacion_cv.csv)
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
| `enlace_certi_cv` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_certi_cv` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/getExcelCertiCV` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 13 Columnas del Archivo Generado
El archivo generado contiene exactamente las 13 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código identificador de obra (`pi.itemplan`) | Texto (13 dígitos) | Identificador único estandarizado del plan de obra de Red Fija. |
| 2 | `EECC` | Empresa colaboradora (`ec.empresaColabDesc`) | Texto | Razón social o denominación comercial de la empresa contratista ejecutora. |
| 3 | `FASE` | Fase anual de inversión (`f.faseDesc`) | Texto / Numérico | Año presupuestal o fase de despliegue asignada al proyecto. |
| 4 | `TIPO` | Tipo de partida técnica (`tipo_partida`) | Texto (`SUBTERRANEO`, `AEREO`, `OBRA CIVIL`) | Clasificación técnica deducida del identificador `pi.idTipoPartida` (1: Subterráneo, 2: Aéreo, 3: Obra Civil). |
| 5 | `CTO` | Instalación de CTO (`im.instalacion_cto`) | Texto / Numérico | Cantidad o código de caja terminal óptica instalada en el edificio. |
| 6 | `DPTOS` | Departamentos intervenidos (`pdcv.depa`) | Numérico | Número total de departamentos o unidades habitacionales del edificio. |
| 7 | `DESCRIPCION` | Descripción de la partida (`cv.descripcion`) | Texto | Denominación estandarizada del baremo o partida de Crecimiento Vertical. |
| 8 | `MONTO` | Monto unitario (`pi.monto`) | Moneda (PEN) | Costo unitario de la partida valorizada según baremo vigente. |
| 9 | `CANTIDAD` | Metrado ejecutado (`pi.cantidad`) | Numérico | Cantidad física o volumen de obra valorizado en la partida. |
| 10 | `TOTAL` | Importe total liquidado (`pi.total`) | Moneda (PEN) | Producto del monto unitario por la cantidad metrada de la partida. |
| 11 | `VALIDADO` | Indicador de aprobación técnica (`validado`) | Texto (`SI` / `NO`) | Condición de validación técnica basada en la presencia de fecha de validación en la ficha técnica. |
| 12 | `FECHA REGISTRO` | Fecha de captura (`ft.fecha_registro`) | Fecha (`%d-%m-%Y`) | Fecha oficial de registro de la ficha técnica de la obra. |
| 13 | `FECHA VALIDADO` | Fecha de aprobación (`ft.fecha_validacion`) | Fecha (`%d-%m-%Y`) | Fecha de validación técnica emitida por el evaluador o supervisor. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin registros de certificación | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de certificación de crecimiento vertical bajo los criterios solicitados." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda gestión de partidas, cubicaciones y liquidaciones de obra se asocia obligatoriamente a planes de obra que cuenten con codificación oficial de Itemplan de 13 dígitos y estados operativos válidos de ejecución o liquidación.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** Las partidas de crecimiento vertical con ficha técnica validada constituyen la base para la certificación y liquidación económica de contratistas en proyectos de infraestructura vertical.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Certificación de Crecimiento Vertical [HU-FIJ-075]
* **Propósito Operativo:** Brindar a los gestores de obra, jefes de obra de contratistas, evaluadores técnicos y auditores un mecanismo estructurado para descargar el consolidado de partidas valorizadas y certificadas de obras de Crecimiento Vertical con desglose de montos, metrados, validaciones técnicas y fases anuales.
* **Criterios de Entrada:** Invocación del endpoint `/getExcelCertiCV` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y los privilegios asignados al operador.
  2. Consultar el repositorio central unificando partidas ejecutadas (`partida_itemplan`), planes de obra (`planobra`), empresas colaboradoras (`empresacolab`), catálogo de partidas (`partidas_cv`), detalle de edificio (`planobra_detalle_cv`), fases de inversión (`fase`), fichas técnicas (`ficha_tecnica`) e instalación de CTO (`itemplan_material`).
  3. Resolver la discriminación del tipo de partida física según `idTipoPartida` (1: Subterráneo, 2: Aéreo, 3: Obra Civil).
  4. Determinar la condición de validación técnica (`VALIDADO`: SI/NO) evaluando si `fecha_validacion` no es nulo en la ficha técnica.
  5. Recuperar las 13 variables canónicas: Itemplan, EECC, Fase, Tipo, CTO, Dptos, Descripcion, Monto, Cantidad, Total, Validado, Fecha Registro y Fecha Validado.
  6. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="certificacion_cv.csv"`).
  7. Escribir en el flujo de salida la cabecera canónica de 13 columnas separadas por tabulador (`\t`).
  8. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  9. Registrar el evento en la bitácora transaccional mediante `logTrack('EXTRACTOR/CERTIFICACION CV')`.
  10. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `certificacion_cv.csv` en la estación de trabajo del operador, garantizando control riguroso de la certificación y liquidación de partidas en edificios residenciales y corporativos.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getExcelCertiCV` asociado al método `generar_excelCertificacionCV` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getReporteCertificacionCV()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Liquidación Económica de Obras en Edificios:** Verificación de importes totales de mano de obra y partidas civiles previas a la generación de actas de aceptación.
- **Auditoría de Cumplimiento Técnico:** Revisión del estatus de validación de fichas técnicas para autorizar pagos y certificaciones a empresas colaboradoras.
- **Control de Metrados por Tipo de Partida:** Conciliación entre metrados planificados y ejecutados en infraestructura subterránea, aérea y civil.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Certificación CV (Happy Path)
* **Dado que** un Gestor de Obra, Jefe de Obra EECC, Validador PQT o Administrador cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** partidas valorizadas de crecimiento vertical con ficha técnica vinculada en el repositorio central,
* **Cuando** el usuario selecciona la opción de descarga correspondiente al endpoint `/getExcelCertiCV`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 13 columnas canónicas (`ITEMPLAN`, `EECC`, `FASE`, `TIPO`, `CTO`, `DPTOS`, `DESCRIPCION`, `MONTO`, `CANTIDAD`, `TOTAL`, `VALIDADO`, `FECHA REGISTRO`, `FECHA VALIDADO`),
* **Y el archivo** se descarga en el navegador con el nombre `certificacion_cv.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Partidas Certificadas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen registros de partidas de crecimiento vertical que cumplan los criterios de consulta,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 13 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
