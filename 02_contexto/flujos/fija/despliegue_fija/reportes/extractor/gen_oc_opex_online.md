---
title: "Flujo de Proceso - Extractor Reporte de Órdenes de Compra Opex Online"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-281"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/genOcOpexOnline"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Órdenes de Compra Opex Online (`/genOcOpexOnline`)

> **Identificador del Flujo:** `FL-FIJ-RT-GEN_OC_OPEX_ONLINE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Ruta:** `/genOcOpexOnline` | **Permiso DB:** `28` (Extractor)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-281`  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso
Establecer la especificación funcional y técnica oficial para la extracción en tiempo real del **Reporte de Órdenes de Compra Opex Online** (`/genOcOpexOnline`), gobernando la segregación estricta de datos por Empresa Colaboradora (EECC), la consulta unificada de solicitudes de presupuesto operativo Opex vinculadas a proyectos de infraestructura de Planta Externa y Planta Interna (PIN), la consolidación iterativa de partidas de mano de obra y preciario, y la transmisión binaria en flujo continuo (streaming directo) del archivo tabulado `reporte_certi_liquidado.csv` hacia la consola operativa o sistemas consumidores autorizados.

### 1.2 Alcance Funcional
Aplica a los analistas de gestión de obras de Red Fija, supervisores de presupuesto operativo (Opex), validadores técnicos de paquetes de obra, jefes de obra de empresas colaboradoras contratistas y auditores financieros de certificaciones de obra que requieran conciliar compromisos presupuestales Opex, contratos marco vigentes y estado de atención ante robots de automatización RPA.

### 1.3 Matriz RACI
| Actividad Operativa / Fase del Proceso | Gestor de Obra | Validador PQT | Jefe de Obra EECC | Gestor de Certificación | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Verificación de Autenticación y Privilegios RBAC** | I | I | I | I | **A / R** |
| **2. Evaluación de Segregación Territorial y EECC de Sesión** | I | I | **A / R** | I | **R** |
| **3. Extracción de Solicitudes Opex y Preciarios Asociados** | I | I | I | I | **A / R** |
| **4. Ensamble de Líneas de Presupuesto y Datos de Liquidación** | I | **A / R** | I | I | **R** |
| **5. Transmisión Streaming del Archivo Tabulado** | **A / R** | I | I | **A / R** | **R** |
| **6. Asentamiento de Evento de Auditoría y Trazabilidad** | I | I | I | I | **A / R** |

*Referencias RACI:* **R:** Responsable de Ejecución | **A:** Aprobador / Responsable Final | **C:** Consultado | **I:** Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Válida:** El usuario debe mantener una sesión activa y autenticada en el ecosistema HubLean con identificador de usuario y contexto de seguridad vigentes.
2. **Autorización RBAC:** Contar con el privilegio operativo de extracción masiva de datos asociado al Permiso de Extractor (Permiso DB `28`).
3. **Segregación Contractual por Perfil:** Si el usuario cuenta con roles asignados a empresas colaboradoras (EECC Ordinaria, EECC PIN, EECC Dúo, EECC Diseño, EECC Buscador o EECC Mantenimiento), el sistema restringe estrictamente los registros a su propia contratista vinculada en sesión. Los usuarios de gestión corporativa interna acceden a la extracción global consolidada.
4. **Disponibilidad de Solicitudes Opex:** Existencia de registros en la bandeja de solicitudes de órdenes de compra Opex asociados a obras de Red Fija en estado de creación, edición, certificación o anulación de posiciones.

### 2.2 Roles Autorizados y Perfiles de Acceso (Permiso Extractor)
| Denominación Formal del Rol | Tipo de Perfil | Alcance de Visualización en el Extractor |
|---|---|---|
| **GESTOR DE OBRA** | Gestor Central | Extracción global multi-empresa y trazabilidad directiva completa. |
| **JEFE DE OBRA EECC** | Contratista | Acceso restringido exclusivamente a las solicitudes de su propia EECC. |
| **VALIDADOR PQT** | Validación Técnica | Supervisión técnica y control presupuestal de obras paquetizadas. |
| **GESTOR CERTIFICACION** | Liquidación y Auditoría | Control de solicitudes en fase de certificación contable y liquidación. |
| **GESTOR OPEX** | Control Presupuestal | Conciliación de imputaciones de Centro de Costos, Cuenta y Línea Opex. |
| **ADMINISTRADOR** | Soporte de Plataforma | Auditoría integral del extractor y supervisión de colas de descarga. |

### 2.3 Catálogo de Tipos de Solicitud de Orden de Compra Opex
| Identificador de Tipo | Denominación en Reporte | Significado Operativo y Funcional |
|:---:|---|---|
| `1` | `CREACION OC` | Solicitud inicial de emisión de orden de compra Opex para la obra. |
| `2` | `EDICION OC` | Solicitud de modificación técnica, ajuste de costos o partidas de la OC. |
| `3` | `CERTIFICACION OC` | Solicitud de certificación y liquidación para pago de partidas ejecutadas. |
| `4` | `ANULACION POS. OC` | Solicitud de anulación o desafectación de posiciones presupuestales no ejecutadas. |

### 2.4 Catálogo de Estados Operativos de Solicitud OC
| Código de Estado | Estado de Solicitud | Descripción de Negocio |
|:---:|---|---|
| `1` | `PENDIENTE` | Solicitud emitida en espera de aprobación de fondos o validación técnica. |
| `2` | `ATENDIDO` | Solicitud procesada y comprometida formalmente con número de orden de compra SAP. |
| `3` | `CANCELADO` | Solicitud anulada o dada de baja por el gestor técnico o auditoría. |
| `4` | `EN ESPERA DE EDICION` | Solicitud en pausa técnica a la espera de regularización de montos de obra. |
| `5` | `EN ESPERA DE ACTA` | Solicitud en proceso de formalización del acta de entrega o conformidad. |
| `6` | `EN VALIDACION` | Solicitud sometida a revisión por parte de la jefatura o validador técnico. |

### 2.5 Catálogo de Imputaciones Presupuestales y Tipos de Preciario
| Concepto Presupuestal | Denominación en Reporte | Regla de Aplicación Operativa |
|---|---|---|
| `CECO` | Centro de Costo | Código de centro gestor responsable de la asignación del gasto operativo. |
| `CUENTA` | Cuenta Contable | Cuenta de balance o gasto operativo Opex asignada a la partida de obra. |
| `AREA FUNCIONAL` | Área Funcional | Segmento de gestión operativa asociado al destino técnico del presupuesto. |
| `LINEA OPEX` | Línea Presupuestal | Identificador de la bolsa de financiamiento Opex asignada según promotor y proveedor. |
| `TIPO PRECIARIO: CELADOR` | Planta Externa Ordinaria | Obras de infraestructura externa paquetizadas o de catálogo estándar (`P = PRECIO`, `Q = RATIO`). |
| `TIPO PRECIARIO: PIN` | Planta Interna | Obras en nodos, centrales y estaciones de Planta Interna con baremos específicos. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa de Solicitudes Opex en Tiempo Real
1. **Paso 1 (Invocación del Extractor Opex):** El operador autenticado solicita la generación del reporte desde la consola central de reportes mediante la acción de descarga de órdenes de compra Opex en línea.
2. **Paso 2 (Evaluación de Segregación por Contratista en Sesión):**
   - El sistema orquestador inspecciona la matriz de roles del operador en sesión.
   - Si el usuario cuenta con roles asignados a empresas colaboradoras (perfiles contratistas), se extrae su código de contratista asignado para filtrar la consulta.
   - Si el usuario corresponde a perfiles de gestión central interna, el parámetro de contratista se establece como nulo para habilitar la extracción multi-empresa irrestricta.
3. **Paso 3 (Ejecución de la Extracción de Solicitudes y Enriquecimiento de Datos):**
   - El sistema orquestador consulta la bandeja de solicitudes de órdenes de compra Opex aplicando el filtro de contratista determinado.
   - Para cada solicitud recuperada, se evalúa el tipo de planta del subproyecto:
     - Para Planta Externa con obra paquetizada, se recupera el preciario correspondiente y la zonal técnica asociada.
     - Para Planta Externa con obra no paquetizada, se consulta la lista de partidas de catálogo Opex general.
     - Para Planta Interna (PIN), se consulta la relación especializada de actividades por zonal y partidas de Planta Interna.
   - Se obtienen las descripciones normalizadas de la línea presupuestal Opex y la descripción formal del Itemplan asociado.
4. **Paso 4 (Apertura del Flujo Streaming de Salida):**
   - El servidor establece los encabezados HTTP para la descarga de un flujo binario continuo (`application/octet-stream`) con nombre de archivo adjunto `reporte_certi_liquidado.csv`.
   - Se escribe en el flujo de salida la cabecera oficial compuesta por exactamente 33 columnas de datos delimitadas por tabulación (`\t`).
5. **Paso 5 (Escritura Iterativa y Transmisión de Filas de Negocio):**
   - Se itera sobre el conjunto de solicitudes formateando cada campo con codificación normalizada, respetando la estructura de 33 columnas tabuladas.
   - Cada registro es transmitido inmediatamente al buffer de salida del navegador, minimizando el consumo de memoria en el servidor.
6. **Paso 6 (Cierre de Transmisión y Registro de Auditoría):**
   - Se concluye la transmisión del archivo y se asienta el evento de extracción en la bitácora transaccional del sistema bajo la categoría de auditoría de reportes.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa del Proceso

```mermaid
flowchart TD
    subgraph Subgraph_Acceso [" 1. Control de Acceso y Contexto de Sesión "]
        A(["Inicio: Solicitud de Extractor OC Opex"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Sesión Activa y Válida?"}
        C -- "No" --> D["Interrumpir Operación y Solicitar Reingreso al Sistema"]
        C -- "Sí" --> E{"¿Operador Pertenece a Empresa Colaboradora?"}
        E -- "Sí" --> F["Asignar Filtro Estricto de Empresa Colaboradora de Sesión"]
        E -- "No" --> G["Habilitar Extracción Global Multi-Empresa"]
    end

    subgraph Subgraph_Extraccion [" 2. Consulta y Enriquecimiento de Solicitudes Opex "]
        F --> H["Consultar Bandeja de Solicitudes de Orden de Compra Opex"]
        G --> H
        H --> I{"¿Existen Registros en la Bandeja?"}
        I -- "No" --> J["Cerrar Flujo sin Escribir Registros"]
        I -- "Sí" --> K["Escribir Encabezado con 33 Columnas Tabuladas"]
        K --> L["Iterar Solicitudes y Determinar Tipo de Planta"]
        L --> M{"¿Tipo de Planta es Planta Interna?"}
        M -- "Sí" --> N["Recuperar Preciario Especializado de Planta Interna PIN"]
        M -- "No" --> O["Recuperar Preciario Baremado de Planta Externa Celador"]
        N --> P["Consolidar Descripciones de Cuenta Opex e Itemplan"]
        O --> P
    end

    subgraph Subgraph_Transmision [" 3. Transmisión Streaming y Cierre de Auditoría "]
        P --> Q["Formatear y Transmitir Registro Tabulado al Flujo de Salida"]
        Q --> R{"¿Quedan Más Solicitudes en el Lote?"}
        R -- "Sí" --> L
        R -- "No" --> S["Finalizar Transmisión de reporte_certi_liquidado.csv"]
        J --> S
        S --> T["Registrar Evento de Extracción en Bitácora de Auditoría"]
        T --> U(["Fin: Descarga Exitosa de Archivo CSV"])
    end
```

### 4.2 Diagrama de Secuencia E2E de Extracción Streaming

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor Opex
    participant Consola as Consola Central de Extracción
    participant Orquestador as Servicio Orquestador HubLean
    participant Repositorio as Repositorio de Datos Aurora
    participant RegistroAuditoria as Bitácora de Auditoría

    Operador->>Consola: Solicita descarga de reporte de órdenes de compra Opex
    Consola->>Orquestador: Invoca extractor con parámetros de sesión (/genOcOpexOnline)
    Orquestador->>Orquestador: Valida sesión y perfil del operador
    alt Sesión caducada o no autenticada
        Orquestador-->>Consola: Notifica sesión caducada
        Consola-->>Operador: Solicita nuevo inicio de sesión en plataforma
    else Sesión autenticada y autorizada
        Orquestador->>Orquestador: Determina ámbito de empresa colaboradora
        Orquestador->>Repositorio: Consulta bandeja de solicitudes Opex con filtro EECC
        Repositorio-->>Orquestador: Retorna conjunto de solicitudes Opex
        alt Con registros disponibles
            Orquestador->>Consola: Configura cabeceras de descarga (reporte_certi_liquidado.csv)
            Orquestador->>Consola: Transmite cabecera con 33 columnas tabuladas
            loop Por cada solicitud recuperada
                Orquestador->>Repositorio: Consulta preciarios y detalles de cuenta Opex
                Repositorio-->>Orquestador: Retorna datos complementarios de partida
                Orquestador->>Consola: Escribe y transmite fila de datos tabulada
            end
        end
        Orquestador->>RegistroAuditoria: Registra evento de extracción en bitácora
        Consola-->>Operador: Descarga completa del archivo en el navegador
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Sesión y Control de Extracción
| Parámetro Funcional | Tipo | Origen | Regla de Aplicación en Negocio |
|---|---|---|---|
| `Identificador de Usuario` | Numérico | Contexto de Sesión | Obligatorio. Valida la identidad y autenticación activa del operador. |
| `Perfil de Operador` | Cadena | Contexto de Sesión | Identifica si el usuario posee roles de empresa colaboradora contratista. |
| `Empresa Colaboradora` | Numérico | Contexto de Sesión | Si el perfil corresponde a contratista, acota los datos a su propia empresa colaboradora. |

### 5.2 Estructura Detallada de Campos Exportados (33 Columnas Reales)
A continuación se detallan las 33 columnas que componen el archivo de salida `reporte_certi_liquidado.csv` delimitado por tabulaciones (`\t`):

| N° | Denominación de Columna | Formato / Tipo | Definición Funcional y Regla de Negocio |
|:---:|---|---|---|
| 1 | `SOLICITUD` | Texto Alfanumérico | Código unívoco de la solicitud de orden de compra Opex (`codigo_solicitud`). |
| 2 | `TRANSACCION` | Texto | Tipo de transacción solicitada (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`). |
| 3 | `OPEX` | Texto | Descripción de la cuenta y concepto de presupuesto operativo Opex asociado. |
| 4 | `ITEMPLAN` | Texto Alfanumérico (13) | Código único de la obra u orden de trabajo de Red Fija vinculada. |
| 5 | `EECC` | Texto | Nombre descriptivo de la Empresa Colaboradora contratista responsable. |
| 6 | `CONTRATO MARCO` | Texto Alfanumérico | Código del Contrato Marco vigente aplicable según contratista y temporalidad de la obra. |
| 7 | `Codigo Material` | Texto Alfanumérico | Código de catálogo asignado al material o partida de Mano de Obra Opex. |
| 8 | `ZONAL` | Texto | Jefatura o zonal geográfica donde se ejecuta físicamente la obra. |
| 9 | `Tipo` | Texto | Tipo de preciario aplicable a la obra (`CELADOR` para Planta Externa o `PIN` para Planta Interna). |
| 10 | `P` | Moneda Decimal (2) | Precio unitario pactado para la partida o recurso en el contrato marco. |
| 11 | `Q` | Decimal (2) | Cantidad de obra calculada mediante la relación entre costo total y precio unitario. |
| 12 | `TOTAL MO` | Moneda Decimal (2) | Monto total valorizado de Mano de Obra asignado a la solicitud. |
| 13 | `NUMERO DE MATERIAL` | Texto Alfanumérico | Código de material o número de partida de Mano de Obra Opex en el ERP SAP. |
| 14 | `LINEA OPEX` | Texto Alfanumérico | Código formal de la línea de financiamiento Opex asignada a la obra. |
| 15 | `CECO` | Texto Numérico | Código del Centro de Costo contable al que se imputa el gasto. |
| 16 | `CUENTA` | Texto Numérico | Cuenta contable operativa utilizada para el registro financiero del gasto. |
| 17 | `AREA FUNCIONAL` | Texto Alfanumérico | Área funcional contable que categoriza la finalidad operativa de la inversión. |
| 18 | `ORDEN DE COMPRA` | Texto Numérico (10) | Número oficial de orden de compra emitido por SAP SRM una vez atendida. |
| 19 | `N CERTFICACION` | Texto Alfanumérico | Código formal del hito de certificación o liquidación de la obra. |
| 20 | `PROYECTO` | Texto | Nombre descriptivo del macroproyecto de infraestructura Fija al que pertenece la obra. |
| 21 | `SUBPROYECTO` | Texto | Denominación técnica del subproyecto específico de ejecución. |
| 22 | `FECHA CREACION` | Fecha (`AAAA-MM-DD`) | Fecha formal de radicación y registro de la solicitud en la plataforma. |
| 23 | `FECHA VALIDACION` | Fecha (`AAAA-MM-DD`) | Marca temporal de aprobación por parte del validador técnico de obra. |
| 24 | `ESTADO SOLICITUD` | Texto | Estado de ciclo de vida de la solicitud (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, etc.). |
| 25 | `DESCARGO ROBOT` | Texto (`SI` / `NO`) | Banderola que indica si la solicitud ya fue descargada y despachada por el robot RPA. |
| 26 | `FECHA DESCARGA ROBOT` | Timestamp | Fecha y hora en que se efectuó la descarga de la solicitud por parte del robot RPA. |
| 27 | `MES FECHA PREV. EJEC.` | Texto | Mes estimado de liquidación o ejecución física de la obra expresado en texto formal. |
| 28 | `PERIODO SERVICIO` | Fecha (`AAAA-MM-DD`) | Fecha estimada de finalización del servicio o entrega operativa de la obra. |
| 29 | `COSTO SAP` | Moneda Decimal (2) | Monto formal registrado y contabilizado en el sistema central ERP SAP. |
| 30 | `GERENCIA` | Texto | Denominación de la gerencia corporativa responsable del proyecto. |
| 31 | `PROMOTOR` | Texto | Nombre del promotor técnico o entidad comercial asociada a la iniciativa. |
| 32 | `CAPA` | Texto | Denominación de la capa presupuestal y de financiamiento asignada. |
| 33 | `GESTOR` | Texto | Nombre completo del gestor responsable de la asignación y registro de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión no iniciada o contexto de usuario nulo** | `MSG-FIJ-001` | La solicitud carece de identificador de usuario válido en el contexto de sesión. | Seguridad / Control de Acceso | Interrupción inmediata del proceso y requerimiento de reingreso al sistema. | "Usuario expirado, ingrese nuevamente." |
| **Falla en ensamblado del archivo o transmisión streaming** | `MSG-FIJ-002` | Interrupción en la apertura del flujo de salida o error durante la escritura del archivo. | Soporte Operaciones TI | Captura de excepción y emisión de alerta controlada sin exponer datos internos. | "Error interno, al crear archivo" |
| **Inconsistencia de filtros de empresa colaboradora** | `MSG-FIJ-003` | Perfil contratista con empresa colaboradora no parametrizada en base de datos. | Gestión de Usuarios / Seguridad | Se deniega la extracción global y se devuelven cero registros coincidentes. | "No se encontraron solicitudes autorizadas para la empresa colaboradora asignada." |
| **Inconsistencia en el cálculo de cantidades por precio nulo** | `MSG-FIJ-004` | Partida de obra sin precio unitario definido en el catálogo maestro para el cálculo de ratio. | Gestión Presupuestal Opex | Se asigna cantidad en cero para salvaguardar la integridad del reporte. | "Partida sin precio pactado registrado en catálogo de precios." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda solicitud de orden de compra extraída debe estar formalmente asociada a un Itemplan válido y vigente, respetando el estado operativo del plan y la coherencia del ciclo de vida de la obra.
* **RN-FIJ-004 (Motor de Banderas de Automatización):** Las solicitudes de creación y edición que cuenten con precio unitario OPEX, carezcan de quiebre de presupuesto (`flg_presupuesto_oc IS NULL`), no se encuentren en estado de cancelación y pertenezcan a subproyectos habilitados con bandera `flg_va_robot_oc = 1`, son clasificadas como elegibles para despacho desasistido al robot RPA.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Streaming y Auditoría de Órdenes de Compra Opex Online (`HU-FIJ-281`)
* **Propósito Operativo:** Proveer a los gestores presupuestales Opex, analistas de obra central, jefes de obra de empresas colaboradoras y sistemas de auditoría un mecanismo centralizado, seguro y eficiente para la descarga del padrón consolidado de solicitudes de órdenes de compra Opex en tiempo real, garantizando la segregación de información por contratista y la trazabilidad de imputaciones contables.
* **Criterios de Entrada:**
  - Sesión activa de usuario con permiso asignado de Extractor (Permiso DB `28`).
  - Identificador de Empresa Colaboradora contextualizado a partir del perfil del usuario (o extracción irrestricta multi-empresa para analistas centrales).
* **Lógica de Decisión y Reglas de Negocio:**
  - Si el usuario cuenta con perfiles de contratista, acotar la consulta exclusivamente a su Empresa Colaboradora de sesión.
  - Para cada solicitud recuperada, discriminar el tipo de planta del subproyecto (Planta Externa Celador vs. Planta Interna PIN) para asociar el preciario y baremos correspondientes.
  - Formatear la cantidad como el cociente exacto entre el costo unitario de mano de obra y el precio unitario pactado (`Q = COSTO / PRECIO`).
  - Formatear el mes estimado de ejecución con base en la fecha previa de ejecución o fecha de preliquidación según corresponda.
  - Emitir la cabecera exacta de 33 columnas de datos y transmitir las filas de datos con delimitador tabulación (`\t`) en flujo streaming continuo.
* **Resultado y Efecto de Negocio:**
  - Generación y descarga directa del archivo `reporte_certi_liquidado.csv` con las 33 columnas estructuradas y delimitador tabulación.
  - Registro del evento de extracción en la bitácora transaccional para auditoría y control de seguridad.
* 📌 *Traza Legacy de Verificación:* Invocación al endpoint `/genOcOpexOnline` procesado por el método `genOcOpexOnline()` en `C_extractor.php` y consultas `getBandejaSolOC()`, `getTablaListarPxq()`, `getTablaListarOpex()` y `getTablaListarPxqPin()` en `m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Conciliación Presupuestal Opex:** Los analistas financieros de planta consumen el reporte para conciliar los montos comprometidos de Mano de Obra contra las bolsas de CECO, Cuenta y Línea Opex.
2. **Liquidación y Facturación de Contratistas:** Las empresas colaboradoras verifican el número formal de orden de compra Opex emitido para formular la valorización y facturación de servicios de mantenimiento y despliegue.
3. **Control y Auditoría de Certificaciones:** Las áreas de control interno cruzan el estado de las solicitudes con las actas de entrega y conformidad suscritas en campo.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Descarga Exitosa por Gestor de Obra Central):**
  - *Dado que* un Gestor de Obra central con sesión activa y permiso de Extractor solicita la descarga del reporte Opex en línea,
  - *Cuando* el sistema orquestador procesa la petición en `/genOcOpexOnline`,
  - *Entonces* se genera y descarga el archivo `reporte_certi_liquidado.csv` conteniendo todas las solicitudes Opex vigentes con sus 33 columnas completas y delimitador tabulación, sin restringir empresas colaboradoras.

* **Escenario 2 (Filtro por Empresa Colaboradora de Sesión):**
  - *Dado que* un Jefe de Obra de Empresa Colaboradora accede al extractor con su cuenta asignada,
  - *Cuando* solicita la descarga del reporte de órdenes de compra Opex,
  - *Entonces* el sistema valida su perfil y restringe la información exclusivamente a las solicitudes pertenecientes a su propia empresa contratista, omitiendo registros de terceros.

* **Escenario 3 (Interrupción por Sesión Caducada o No Autenticada):**
  - *Dado que* un operador intenta realizar la descarga con una sesión caducada o nula,
  - *Cuando* el sistema valida los parámetros de sesión en `/genOcOpexOnline`,
  - *Entonces* se interrumpe la operación emitiendo el mensaje `MSG-FIJ-001` ("Usuario expirado, ingrese nuevamente.") y se solicita al usuario reingresar a la plataforma.
