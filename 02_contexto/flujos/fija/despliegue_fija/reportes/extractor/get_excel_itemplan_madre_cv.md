---
title: "Flujo de Proceso - Extractor Reporte de Itemplan Madre de Crecimiento Vertical"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-076"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/getExcelItemplanMadreCV"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelItemplanMadreCV"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Itemplan Madre de Crecimiento Vertical (`/getExcelItemplanMadreCV`)

> **Identificador de Flujo:** `FL-FIJ-EXT-CV-REPORTE-ITEMPLAN-MADRE-CV`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_excelItemplanMadreCV`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getReporteItemplanMadreCV`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-076`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza los requerimientos funcionales, técnicos y de control operacional para la generación y descarga estructurada en flujo continuo del **Reporte de Itemplan Madre de Crecimiento Vertical (CV)** a través del endpoint `/getExcelItemplanMadreCV`.

Este servicio proporciona a los supervisores de proyectos de expansión, analistas de gestión de órdenes de compra, evaluadores técnicos y gestores de empresas colaboradoras una auditoría integral de las agrupaciones de obras madre (`itemplan_m`) y sus expedientes de Crecimiento Vertical (edificios multifamiliares y obras públicas). Permite auditar en una sola vista la trazabilidad presupuestal completa: código único de inversión (CUI), proyectos, subproyectos, asignación de prioridades, códigos de solicitud de orden de compra, tipos de solicitud (creación, edición, certificación, anulación de posiciones), códigos PEP de imputación presupuestal, montos estimados, estados de solicitud, órdenes de compra formalizadas en SAP, códigos de certificación, empresas contratistas asignadas, clientes o encargados de expedientes, cartas de entrega y estados operacionales del plan de obra.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central unificando las entidades y tablas maestras: planes de obra agrupadores (`itemplan_madre`), relación de órdenes de compra madre (`itemplan_madre_x_solicitud_oc_madre`), solicitudes de orden de compra (`itemplan_madre_solicitud_orden_compra`), estados de firma digital (`estado_firma`), catálogo de subproyectos (`subproyecto`), proyectos de inversión (`proyecto`), empresas colaboradoras (`empresacolab`), estados oficiales de plan de obra (`estadoplan`) y detalle de expedientes y obras públicas (`itemplan_madre_detalle_obras_publicas`).
2. La determinación dinámica del tipo de solicitud de orden de compra: Creación OC, Edición OC, Certificación OC o Anulación de Posiciones OC.
3. La traducción operativa del estado de solicitud de orden de compra: Pendiente, Atendido, Cancelado, En Espera de Edición o En Espera de Acta.
4. La resolución del indicador de prioridad de obra (`SI`/`NO`) según la categorización del Itemplan Madre.
5. El registro de trazabilidad y auditoría en la bitácora transaccional mediante el método de tracking `logTrack('EXTRACTOR/ITEMPLAN MADRE')`.
6. La generación dinámica y descarga en flujo binario continuo (`php://output`) de un archivo CSV plano denominado `ItemplanMadre_cv.csv` con exactamente 21 columnas canónicas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción de Itemplan Madre y Solicitudes OC** | **A / R** | C | **R** | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta de Agrupadores Madre, Solicitudes OC y Estados en Repositorio Central** | I | I | I | I | I | **A / R** |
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
Para ejecutar la extracción del reporte de Itemplan Madre de Crecimiento Vertical, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante credenciales institucionales vigentes.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Planes de Obra Madre:** Deben existir registros de agrupadores madre (`itemplan_madre`) vinculados a solicitudes de órdenes de compra (`itemplan_madre_solicitud_orden_compra`) en la base de datos transaccional.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control presupuestal de obras madre en edificios.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de monitorear órdenes de compra y partidas de contratos marco.
- **Validador PQT [Perfil ID: 51]:** Evaluador técnico responsable de auditar y dar conformidad a las solicitudes de orden de compra y certificaciones.
- **Gestor VR [Perfil ID: 78]:** Responsable logístico y administrativo de seguimiento a materiales y reservas.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras (`planobra`), proyectos agrupadores y partidas de Crecimiento Vertical se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

| ID Estación | Denominación Oficial de Estación | Tipo de Red / Infraestructura | Tipo Jerárquico |
|:---:|:---|:---|:---|
| `1` | **DISEÑO** | Troncal / Distribución | Estación Inicial de Ingeniería |
| `2` | **COAXIAL** | Red HFC Coaxial | Estación Principal |
| `3` | **OC COAXIAL** | Obra Civil Coaxial | Estación Principal |
| `4` | **FUENTE** | Energía y Fuerza HFC | Soporte Operativo |
| `5` | **FO** | Fibra Óptica Troncal | Estación Principal |
| `6` | **OC FO** | Obra Civil Fibra Óptica | Estación Principal |
| `7` | **ENLACE** | Conectividad y Transporte | Estación Intermedia |
| `8` | **EMPALME** | Red Óptica / Cobre | Estación Operativa |
| `9` | **ALIMENTADOR** | Infraestructura Primaria | Estación Operativa |
| `10` | **DISTRIBUIDOR** | Infraestructura Secundaria | Estación Operativa |
| `11` | **TERMINAL** | Red de Distribución Final | Estación Operativa |
| `12` | **POSTE** | Soporte y Ferretería de Red | Infraestructura de Apoyo |
| `13` | **CANALIZACION** | Obra Civil Subterránea | Infraestructura de Vía Pública |
| `14` | **CAMARA** | Obra Civil y Cámaras Subterráneas | Infraestructura de Paso |
| `15` | **CABLEADO** | Despliegue de Red Fija | Estación Operativa |
| `16` | **MIGRACION** | Conversión Tecnológica HFC / FTTH | Estación Especial |
| `17` | **ADECL** | Adecuación de Cliente | Estación de Última Milla |
| `18` | **MDF** | Distribuidor General de Central | Nodo Cabecera |
| `19` | **ODF** | Distribuidor Óptico de Central | Nodo Cabecera |
| `20` | **RADIOENLACE** | Conectividad Inalámbrica | Transporte Alternativo |
| `21` | **ANTENA** | Estructura de Transmisión | Infraestructura Vertical |
| `22` | **TORRE** | Soporte de Telecomunicaciones | Infraestructura Vertical |
| `23` | **ENERGIA** | Sistemas de Respaldo Eléctrico | Soporte Operativo |
| `24` | **CLIMATIZACION** | Aire Acondicionado y Clima | Infraestructura de Sitio |
| `25` | **EQUIPAMIENTO** | Instalación de Equipos Activos | Equipamiento de Red |
| `26` | **INTEGRACION** | Puesta en Servicio y Pruebas | Estación Final |
| `27` | **DESMONTAJE** | Retiro de Red Obsoleta | Fase de Cierre |
| `28` | **MANTENIMIENTO** | Conservación Preventiva / Correctiva | Soporte de Ciclo de Vida |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Descarga Directa desde Consola Central
La extracción del reporte se realiza en flujo continuo mediante invocación directa del servicio sin requerir parámetros obligatorios de formulario:
1. **Paso 1 (Acceso a Consola de Extracción):** El operador ingresa a la vista central de extracción (`/extrac`), donde se presentan las opciones de reportería analítica y operativa de Red Fija.
2. **Paso 2 (Invocación de Descarga):** En la sección de reportes de Itemplan Madre y Crecimiento Vertical, el usuario activa el hipervínculo o botón de descarga correspondiente a `/getExcelItemplanMadreCV`.
3. **Paso 3 (Validación de Autorización y Sesión):** El orquestador backend verifica la sesión activa institucional y los permisos de seguridad (Permiso de Seguridad `28`).
4. **Paso 4 (Consulta Unificada y Procesamiento de Registros):** El motor recupera los registros vinculando planes de obra madre, solicitudes de orden de compra, estados y contratistas, formateando los 21 campos canónicos.
5. **Paso 5 (Transmisión y Descarga del Archivo):** El servidor configura las cabeceras HTTP de flujo binario (`application/octet-stream`) y transmite el archivo `ItemplanMadre_cv.csv` delimitado por tabulaciones hacia el navegador del operador.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Identificación y Validación de Acceso "]
        A["🟢 Operador Accede a Consola Central de Reportes"] --> B["Seleccionar Descarga de Reporte Itemplan Madre CV"]
        B --> C{"¿Cuenta con Sesión Activa y Permiso de Extracción?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos en Repositorio Central "]
        C -- "Sí: Acceso Autorizado" --> D["Consultar Itemplan Madre, Solicitudes OC y Detalle en Base de Datos"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción de Seguridad"]
        D --> E{"¿Existen Registros de Itemplan Madre CV?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión de Archivo "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 21 Columnas Canónicas Delimitadas por Tabulador"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo ItemplanMadre_cv.csv al Terminal del Operador"]
        I --> J["🟢 Descarga Completada Conforme en Puesto de Trabajo"]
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

    Operador->>Consola: Seleccionar opción Descarga Reporte Itemplan Madre CV
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/getExcelItemplanMadreCV)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar planes de obra madre, solicitudes OC y contratos en base de datos
    alt Consulta retorna registros de Itemplan Madre CV
        Repositorio-->>Orquestador: Retornar matriz con órdenes de compra, montos, estados y expedientes
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 21 columnas canónicas
        loop Por cada registro de obra madre y solicitud OC
            Orquestador->>FlujoSalida: Escribir fila formateada con datos de proyecto, PEP, montos y contratista
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (ItemplanMadre_cv.csv)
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
| `enlace_itemplan_madre_cv` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_item_madre_cv` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/getExcelItemplanMadreCV` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 21 Columnas del Archivo Generado
El archivo generado contiene exactamente las 21 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN MADRE` | Código identificador de obra madre (`i.itemplan_m`) | Texto (13 dígitos) | Identificador único de la obra madre o proyecto agrupador. |
| 2 | `CUI` | Código Único de Inversión (`i.cui`) | Texto / Numérico | Identificador del proyecto de inversión pública o privada. |
| 3 | `NOMBRE` | Denominación de la obra madre (`i.nombre`) | Texto | Nombre descriptivo del plan de obra agrupador. |
| 4 | `PROYECTO` | Nombre del proyecto (`p.proyectoDesc`) | Texto | Denominación formal del proyecto corporativo de Red Fija. |
| 5 | `SUB PROYECTO` | Nombre del subproyecto (`s.subproyectoDesc`) | Texto | Clasificación técnica del subproyecto de despliegue. |
| 6 | `PRIORIDAD` | Indicador de prioridad (`prioridad`) | Texto (`SI` / `NO`) | Valor `'SI'` si `idPrioridad = 1`, de lo contrario `'NO'`. |
| 7 | `SOLICITUD` | Código de solicitud OC (`ixs.codigo_solicitud_oc`) | Texto | Código identificador unívoco de la solicitud de orden de compra. |
| 8 | `TIPO SOLICITUD` | Tipo de gestión OC (`tipoSolicitud`) | Texto | Categoría de la solicitud: `'CREACION OC'`, `'EDICION OC'`, `'CERTIFICACION OC'` o `'ANULACION POS. OC'`. |
| 9 | `PEP` | Código del elemento PEP (`compra.pep1`) | Texto | Código de imputación presupuestal PEP 1 registrado en SAP. |
| 10 | `MONTO` | Importe estimado de mano de obra (`costoEstimado`) | Moneda (PEN) | Costo unitario de mano de obra formateado a 2 decimales (`ixs.costo_unitario_mo`). |
| 11 | `ESTADO SOLICITUD` | Estado operativo de la solicitud (`estado_solicitud`) | Texto | Estado de la gestión: `'PENDIENTE'`, `'ATENDIDO'`, `'CANCELADO'`, `'EN ESPERA DE EDICION'` o `'EN ESPERA DE ACTA'`. |
| 12 | `FECHA CREACION` | Fecha de creación de la solicitud (`compra.fecha_creacion`) | Fecha / Hora | Fecha y hora en la que se generó la solicitud de orden de compra. |
| 13 | `FECHA VALIDACION` | Fecha de validación de la solicitud (`compra.fecha_valida`) | Fecha / Hora | Fecha y hora en la que se aprobó técnicamente la solicitud. |
| 14 | `ESTADO FIRMA` | Estado de firma digital (`ef.estadoFirmaDesc`) | Texto | Descripción del avance de firmas digitales de la orden de compra. |
| 15 | `ORDEN DE COMPRA` | Número de orden de compra (`compra.orden_compra`) | Texto | Número oficial de la orden de compra confirmada en SAP. |
| 16 | `#CERTI.` | Código de certificación (`compra.codigo_certificacion`) | Texto | Identificador de la certificación financiera emitida para la orden de compra. |
| 17 | `EECC` | Empresa colaboradora (`eecc.empresaColabDesc`) | Texto | Razón social de la contratista asignada al plan de obra madre. |
| 18 | `ENCARGADO` | Nombre del cliente o responsable (`de.nombre_cliente`) | Texto | Representante o contacto operativo registrado en el expediente de obra. |
| 19 | `NUMERO DE CARTA` | Número de carta de recepción (`de.numero_carta`) | Texto | Número del documento de entrega formal o expediente de obra pública. |
| 20 | `FECHA DE RECEPCION` | Fecha de recepción de carta (`fecha_registro`) | Fecha (`%Y/%m/%d`) | Fecha oficial de recepción del expediente (`de.fecha_recepcion`). |
| 21 | `ESTADO ITEM MADRE` | Estado del plan de obra madre (`es.estadoPlanDesc`) | Texto | Estado oficial del ciclo de vida de la obra madre. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin registros de obra madre | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de Itemplan Madre de crecimiento vertical bajo los criterios solicitados." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda gestión de planes madre, solicitudes de orden de compra y contratos marco se rige bajo la estructura unívoca de Itemplan de 13 dígitos y estados operativos válidos en el catálogo maestro de Red Fija.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** Las solicitudes de órdenes de compra madre con asignación PEP y certificaciones en SAP constituyen la base para el seguimiento contractual y la liberación de fondos presupuestales en proyectos de Crecimiento Vertical.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Itemplan Madre de Crecimiento Vertical [HU-FIJ-076]
* **Propósito Operativo:** Brindar a los gestores de obra, administradores contractuales, evaluadores técnicos y auditores un mecanismo estructurado para descargar el consolidado de obras madre de Crecimiento Vertical con desglose de solicitudes de orden de compra, códigos PEP, montos de mano de obra, firmas digitales, certificaciones, empresas contratistas y expedientes.
* **Criterios de Entrada:** Invocación del endpoint `/getExcelItemplanMadreCV` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y los privilegios asignados al operador.
  2. Consultar el repositorio central unificando planes madre (`itemplan_madre`), solicitudes de orden de compra (`itemplan_madre_solicitud_orden_compra`), relaciones de órdenes de compra madre (`itemplan_madre_x_solicitud_oc_madre`), subproyectos (`subproyecto`), proyectos (`proyecto`), contratistas (`empresacolab`), estados de plan (`estadoplan`), firmas digitales (`estado_firma`) y expedientes de obras públicas (`itemplan_madre_detalle_obras_publicas`).
  3. Resolver el tipo de solicitud de orden de compra (1: Creación OC, 2: Edición OC, 3: Certificación OC, 4: Anulación Pos. OC).
  4. Resolver el estado de la solicitud de compra (1: Pendiente, 2: Atendido, 3: Cancelado, 4: En Espera de Edición, 5: En Espera de Acta).
  5. Asignar el indicador de prioridad (`SI` si `idPrioridad = 1`, caso contrario `NO`).
  6. Recuperar y formatear las 21 variables canónicas: Itemplan Madre, CUI, Nombre, Proyecto, Sub Proyecto, Prioridad, Solicitud, Tipo Solicitud, PEP, Monto, Estado Solicitud, Fecha Creacion, Fecha Validacion, Estado Firma, Orden de Compra, #Certi., EECC, Encargado, Numero de Carta, Fecha de Recepcion y Estado Item Madre.
  7. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="ItemplanMadre_cv.csv"`).
  8. Escribir en el flujo de salida la cabecera canónica de 21 columnas separadas por tabulador (`\t`).
  9. Procesar secuencialmente cada registro convirtiendo caracteres especiales (`utf8_decode`) y emitiendo los datos delimitados por tabulaciones.
  10. Registrar el evento en la bitácora transaccional mediante `logTrack('EXTRACTOR/ITEMPLAN MADRE')`.
  11. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `ItemplanMadre_cv.csv` en la estación de trabajo del operador, garantizando control presupuestal y contractual de las obras madre y sus órdenes de compra asociadas.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getExcelItemplanMadreCV` asociado al método `generar_excelItemplanMadreCV` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getReporteItemplanMadreCV()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Gestión Presupuestal y Órdenes de Compra SAP:** Conciliación entre códigos de solicitud de orden de compra, elementos PEP y órdenes formalizadas en SAP.
- **Auditoría de Firmas Digitales y Contratos:** Seguimiento del flujo de firmas de actas y autorizaciones de pago a empresas colaboradoras.
- **Control de Proyectos de Inversión y Expedientes:** Seguimiento a códigos CUI, cartas de entrega y fechas de recepción de expedientes de obras públicas y edificios.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Itemplan Madre CV (Happy Path)
* **Dado que** un Gestor de Obra, Jefe de Obra EECC, Validador PQT o Administrador cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** planes de obra madre con solicitudes de orden de compra registradas en el repositorio central,
* **Cuando** el usuario selecciona la opción de descarga correspondiente al endpoint `/getExcelItemplanMadreCV`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 21 columnas canónicas (`ITEMPLAN MADRE`, `CUI`, `NOMBRE`, `PROYECTO`, `SUB PROYECTO`, `PRIORIDAD`, `SOLICITUD`, `TIPO SOLICITUD`, `PEP`, `MONTO`, `ESTADO SOLICITUD`, `FECHA CREACION`, `FECHA VALIDACION`, `ESTADO FIRMA`, `ORDEN DE COMPRA`, `#CERTI.`, `EECC`, `ENCARGADO`, `NUMERO DE CARTA`, `FECHA DE RECEPCION`, `ESTADO ITEM MADRE`),
* **Y el archivo** se descarga en el navegador con el nombre `ItemplanMadre_cv.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Planes Madre Registrados
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen registros de obras madre que cumplan los criterios de consulta,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 21 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
