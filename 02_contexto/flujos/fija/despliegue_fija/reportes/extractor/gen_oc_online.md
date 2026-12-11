---
title: "Flujo de Proceso - Extractor Reporte de Órdenes de Compra Capex Online"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-280"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/genOCOnline"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Órdenes de Compra Capex Online (`/genOCOnline`)

> **Identificador del Flujo:** `FL-FIJ-RT-GEN_OC_ONLINE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Ruta:** `/genOCOnline` | **Permiso DB:** `28` (Extractor)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-280`  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso
Establecer la especificación funcional y técnica oficial para la extracción en tiempo real del **Reporte de Órdenes de Compra Capex Online** (`/genOCOnline`), gobernando la segregación de información por Empresa Colaboradora (EECC), la consulta unificada de solicitudes Capex ordinarias e Itemplan Madre, la auditoría de intervenciones del robot RPA, y la transmisión continua en flujo streaming del archivo tabulado hacia la consola operativa.

### 1.2 Alcance Funcional
Aplica a los operadores autorizados del dominio Red Fija con permisos de consulta y extracción de solicitudes de compras, administradores de contratos Capex, y cuentas de servicio del robot de automatización RPA para la captura masiva de solicitudes pendientes de gestión en los sistemas centrales.

### 1.3 Matriz RACI
| Actividad Operativa / Fase del Proceso | Gestor de Obra | Validador PQT | Jefe de Obra EECC | Gestor de Certificación | Sistema Orquestador HubLean | Robot RPA OC |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Verificación de Autenticación y Privilegios** | I | I | I | I | **A / R** | I |
| **2. Evaluación de Segregación Territorial / EECC** | I | I | **A / R** | I | **R** | I |
| **3. Extracción Unificada de Solicitudes Capex** | I | I | I | I | **A / R** | I |
| **4. Ensamble de Columnas de Auditoría y Trazabilidad Robot** | I | **A / R** | I | I | **R** | I |
| **5. Transmisión Streaming del Archivo Tabulado** | **A / R** | I | I | **A / R** | **R** | I |
| **6. Marcado de Entrega de Solicitudes al Robot RPA** | I | I | I | I | **R** | **A / R** |

*Referencias RACI:* **R:** Responsable de Ejecución | **A:** Aprobador / Responsable Final | **C:** Consultado | **I:** Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Válida:** El operador o cuenta de servicio debe mantener una sesión activa en la plataforma HubLean con identificador de usuario y perfil no nulos.
2. **Autorización RBAC:** Contar con el privilegio operativo de extracción de datos, asociado al Permiso de Extractor (ID `28`).
3. **Determinación de Ámbito Contractual:** Si el usuario pertenece a perfiles contratistas (Empresas Colaboradoras), el sistema restringe estrictamente los registros a su empresa asignada en sesión.
4. **Disponibilidad de Datos Capex:** Existencia de solicitudes de órdenes de compra vinculadas a obras de inversión de capital (Itemplan Capex e Itemplan Madre Obras Públicas).

### 2.2 Roles Autorizados y Perfiles de Acceso (Permiso Extractor)
| Denominación Formal del Rol | Tipo de Perfil | Alcance de Visualización en el Extractor |
|---|---|---|
| **GESTOR DE OBRA** | Gestor Central | Acceso irrestricto a todas las EECC y trazabilidad completa de gobierno. |
| **JEFE DE OBRA EECC** | Contratista | Acceso restringido exclusivamente a las solicitudes de su propia EECC. |
| **VALIDADOR PQT** | Validación Técnica | Acceso a solicitudes Capex para revisión técnica y control presupuestal. |
| **GESTOR CERTIFICACION** | Auditoría y Certificación | Acceso a solicitudes en fase de liquidación y certificación contable. |
| **GESTOR VR** | Logística / Materiales | Supervisión de vales de reserva y compras asociadas a materiales. |
| **CUENTA AUTOMATIZACION ROBOT RPA** | Cuenta de Servicio | Extracción de solicitudes pendientes para despacho automático a SAP SRM. |

### 2.3 Catálogo de Tipos de Solicitud de Orden de Compra Capex
| Identificador de Tipo | Denominación en Reporte | Significado Operativo y Funcional |
|:---:|---|---|
| `1` | `CREACION OC` | Solicitud inicial de generación de orden de compra Capex para el proyecto. |
| `2` | `EDICION OC` | Solicitud de modificación o ampliación presupuestal de la orden de compra. |
| `3` | `CERTIFICACION OC` | Solicitud de liquidación y certificación para pago por hitos completados. |
| `4` | `ANULA POS OC` | Solicitud de anulación de posiciones presupuestales no ejecutadas de la OC. |

### 2.4 Catálogo de Estados Operativos de Solicitud OC
| Código de Estado | Estado de Solicitud | Descripción de Negocio |
|:---:|---|---|
| `1` | `PENDIENTE` | Solicitud emitida en espera de aprobación de presupuesto o validación técnica. |
| `2` | `ATENDIDO` | Solicitud procesada y comprometida formalmente con número de orden de compra SAP. |
| `3` | `CANCELADO` | Solicitud dada de baja o anulada por el gestor técnico o rechazo de control. |
| `4` | `EN ESPERA DE EDICION` | Solicitud de certificación pausada por ajuste requerido en montos de obra. |
| `5` | `EN ESPERA DE ACTA` | Solicitud en proceso de suscripción de acta de conformidad final. |

### 2.5 Catálogo de Tipificación y Trazabilidad del Robot RPA
| Canal / Estado Robot | Indicador en Reporte | Comportamiento y Efecto Operativo |
|---|---|---|
| `VA ROBOT? = SI` | Elegible Automatización | La solicitud cumple reglas para procesamiento desasistido en SAP SRM. |
| `VA ROBOT? = NO` | Derivación Manual | Requiere atención por analista central debido a quiebre de presupuesto o tipo de obra. |
| `QUIEBRES = SI` | Quiebre Presupuestal | Detectada inconsistencia en disponibilidad presupuestal (`flg_presupuesto_oc IN (1, 2, 3)`). |
| `ATENCION ROBOT = RPA` | Canal Automatizado | Solicitud gestionada a través del robot de integración SAP SRM. |
| `ATENCION ROBOT = MANUAL` | Canal de Mesa de Ayuda | Solicitud asignada a mesa de operaciones de compras. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa en Tiempo Real (Canal Web Operativo)
1. **Paso 1 (Invocación del Extractor):** El operador autenticado solicita la generación del reporte desde el módulo central de reportes mediante la acción de descarga de órdenes de compra Capex.
2. **Paso 2 (Evaluación de Segregación por Contratista):**
   - El sistema orquestador inspecciona el perfil de sesión del usuario.
   - Si el operador posee perfiles de Empresa Colaboradora, se asigna el identificador de contratista para filtrar la extracción. Si es usuario de gestión interna corporativa, el parámetro de contratista se establece como nulo para abarcar todas las empresas colaboradoras.
3. **Paso 3 (Ejecución de la Extracción Unificada):**
   - Se ejecuta la consulta unificada de solicitudes Capex sobre las tablas maestras de obras ordinarias e Itemplan Madre de Obras Públicas.
   - Se cruzan los registros con los logs más recientes de trazabilidad del robot de integración RPA y la matriz de contratos marco vigentes.
4. **Paso 4 (Determinación de Cabecera y Trazabilidad de Auditoría):**
   - Para operadores regulares, el sistema ensambla la cabecera completa incorporando las 11 columnas de trazabilidad robot y gobernanza directiva (gerencia, promotor, capa y gestor).
5. **Paso 5 (Transmisión Streaming del Archivo Tabulado):**
   - Se configuran los encabezados HTTP para la descarga de archivo adjunto con nombre `reporte_orden_compra.csv`.
   - Se escribe dinámicamente cada registro sobre el flujo de salida con codificación normalizada y delimitador tabulación (`\t`), garantizando que la memoria del servidor se mantenga constante.
6. **Paso 6 (Registro en Bitácora de Auditoría):**
   - El sistema orquestador registra el evento de extracción en la bitácora transaccional para trazabilidad y seguridad de la información.

### 3.2 Modalidad de Despacho Automatizado para el Robot RPA (Cuentas de Servicio)
1. **Paso 1 (Autenticación de la Cuenta de Servicio):** El robot de compras RPA se autentica en la plataforma mediante sus credenciales autorizadas.
2. **Paso 2 (Extracción Focalizada de Solicitudes Pendientes):**
   - La consulta identifica solicitudes de creación y edición en estado pendiente, con precio de catálogo OPEX vigente, sin quiebre de presupuesto y con bandera de automatización habilitada.
3. **Paso 3 (Marcado de Entrega de Solicitudes):**
   - Para las solicitudes entregadas en el lote, el sistema orquestador marca de forma inmediata la bandera de atención del robot (`flg_robot_oc = 1`), la fecha de entrega y la fecha de última actualización.
   - Se actualizan las tablas de seguimiento tanto para solicitudes de Itemplan individual como para Itemplan Madre.
4. **Paso 4 (Consumo y Ejecución en Sistemas Centrales):** El robot procesa el archivo descargado para registrar las órdenes de compra en el ERP SAP SRM.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo Operativo y Decisiones

```mermaid
flowchart TD
    subgraph Subgraph_Acceso [" 1. Control de Acceso y Contexto de Sesión "]
        A(["Inicio: Solicitud de Extractor OC Capex"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Sesión Activa y Válida?"}
        C -- "No" --> D["Interrumpir Operación y Solicitar Reingreso al Sistema"]
        C -- "Sí" --> E{"¿Operador Pertenece a Empresa Colaboradora?"}
        E -- "Sí" --> F["Asignar Filtro Estricto de Empresa Colaboradora de Sesión"]
        E -- "No" --> G["Habilitar Extracción Global Multi-Empresa"]
    end

    subgraph Subgraph_Extraccion [" 2. Consulta Unificada y Evaluación de Negocio "]
        F --> H["Ejecutar Consulta Unificada de Solicitudes Capex"]
        G --> H
        H --> I["Consolidar Registros de Obras Individuales e Itemplan Madre"]
        I --> J{"¿Identificador de Usuario es Cuenta Robot RPA?"}
        J -- "No" --> K["Incorporar Columnas de Auditoría Robot y Gobernanza Organizacional"]
        J -- "Sí" --> L["Generar Estructura Base de Automatización para el Robot"]
    end

    subgraph Subgraph_Transmision [" 3. Transmisión Streaming y Marcado Transaccional "]
        K --> M["Abrir Flujo de Salida Streaming con Delimitador Tabulación"]
        L --> M
        M --> N["Escribir Encabezados y Formatear Filas de Datos"]
        N --> O{"¿Proceso Ejecutado por Cuenta Robot RPA?"}
        O -- "Sí" --> P["Actualizar Marcas de Entrega y Fecha de Envio al Robot RPA"]
        O -- "No" --> Q["Omitir Marcado de Entrega Transaccional"]
        P --> R["Registrar Evento de Extracción en Bitácora de Auditoría"]
        Q --> R
        R --> S(["Fin: Descarga Exitosa de reporte_orden_compra.csv"])
    end
```

### 4.2 Diagrama de Secuencia de Extracción y Transmisión Continua

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Analista Capex
    participant Consola as Consola Central de Extracción
    participant Orquestador as Servicio Orquestador HubLean
    participant Repositorio as Repositorio de Datos Aurora
    participant RegistroAuditoria as Bitácora de Auditoría

    Operador->>Consola: Solicita descarga de reporte de órdenes de compra Capex
    Consola->>Orquestador: Invoca extractor con parámetros de sesión (/genOCOnline)
    Orquestador->>Orquestador: Valida sesión y perfil del operador
    alt Sesión expirada o no autenticada
        Orquestador-->>Consola: Notifica sesión caducada
        Consola-->>Operador: Solicita nuevo inicio de sesión en plataforma
    else Sesión autenticada y autorizada
        Orquestador->>Orquestador: Determina ámbito de empresa colaboradora
        Orquestador->>Repositorio: Consulta solicitudes Capex ordinarias e Itemplan Madre
        Repositorio-->>Orquestador: Retorna conjunto consolidado de solicitudes Capex
        Orquestador->>Consola: Inicia transmisión continua del archivo tabulado (reporte_orden_compra.csv)
        loop Por cada solicitud recuperada
            Orquestador->>Consola: Transmite fila formateada con delimitador tabulación
        end
        opt Usuario corresponde a cuenta robot RPA
            Orquestador->>Repositorio: Actualiza banderas de entrega a robot y fecha de envío
            Repositorio-->>Orquestador: Confirma actualización de solicitudes
        end
        Orquestador->>RegistroAuditoria: Registra evento de extracción en bitácora
        Consola-->>Operador: Archivo disponible en el navegador del usuario
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Sesión y Control de Extracción
| Parámetro Funcional | Tipo | Origen | Regla de Aplicación en Negocio |
|---|---|---|---|
| `Identificador de Usuario` | Numérico | Sesión de Usuario | Obligatorio. Valida que el usuario se encuentre debidamente autenticado. |
| `Perfil de Operador` | Cadena | Sesión de Usuario | Determina si el operador pertenece al padrón de perfiles contratistas (EECC). |
| `Empresa Colaboradora` | Numérico | Sesión de Usuario | Si el perfil es de contratista, restringe los datos a su propia empresa colaboradora. |

### 5.2 Estructura Detallada de Campos Exportados (34 Columnas Reales)
A continuación se detalla la totalidad de las 34 columnas del archivo tabulado generado por el extractor:

| N° | Denominación de Columna | Formato / Tipo | Definición Funcional y Regla de Negocio |
|:---:|---|---|---|
| 1 | `CODIGO SOLICITUD` | Texto Alfanumérico | Código unívoco de la solicitud de orden de compra Capex (`codigo_solicitud`). |
| 2 | `TIPO OC` | Texto | Modalidad de la solicitud (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULA POS OC`). |
| 3 | `FECHA CREACION` | Fecha (`AAAA-MM-DD`) | Fecha formal de registro y radicación de la solicitud en la plataforma. |
| 4 | `FECHA VALIDACION` | Fecha (`AAAA-MM-DD`) | Fecha en que el validador técnico dio conformidad a la solicitud. |
| 5 | `PEP 2` | Texto Alfanumérico | Elemento PEP de segundo nivel asignado para imputación contable de obra. |
| 6 | `CESTA` | Texto | Código de cesta presupuestal asociada para la reserva de fondos en SAP. |
| 7 | `ORDEN COMPRA` | Texto Numérico (10) | Número oficial de orden de compra emitido por SAP SRM tras ser atendida. |
| 8 | `CODIGO CERTIFICACION` | Texto Alfanumérico | Identificador único de liquidación o certificación de obra. |
| 9 | `ESTADO SOLICITUD` | Texto | Estado funcional de la solicitud (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, etc.). |
| 10 | `POSICION` | Numérico | Número correlativo de posición de la solicitud dentro de la orden de compra. |
| 11 | `ITEMPLAN` | Texto Alfanumérico (13) | Código de obra del Itemplan individual o Itemplan Madre Obras Públicas. |
| 12 | `COSTO` | Moneda Decimal (2) | Monto presupuestado de Mano de Obra valorizado en la solicitud. |
| 13 | `COSTO SAP` | Moneda Decimal (2) | Costo final registrado y liquidado en el sistema ERP SAP. |
| 14 | `PROYECTO` | Texto | Nombre descriptivo del proyecto de inversión de infraestructura Fija. |
| 15 | `SUBPROYECTO` | Texto | Clasificación técnica del subproyecto al que pertenece la obra. |
| 16 | `EECC` | Texto | Nombre de la Empresa Colaboradora (contratista) responsable de la obra. |
| 17 | `CM` | Texto Alfanumérico | Código del Contrato Marco vigente aplicable al contratista y tipo de obra. |
| 18 | `CODIGO MATERIAL` | Texto Alfanumérico | Código de catálogo OPEX/Mano de Obra asignado a la partida de compra. |
| 19 | `PRECIO` | Moneda Decimal (2) | Precio unitario baremado del material o partida de Mano de Obra según contrato. |
| 20 | `Q=COSTO/PRECIO` | Decimal (3) | Cantidad de obra calculada mediante la razón matemática entre costo y precio unitario. |
| 21 | `SITUACION` | Texto | Modalidad de aprobación de la solicitud (`AUTOMATICA` o `MANUAL`). |
| 22 | `REQUIERE` | Texto | Estado de requerimiento reportado desde el módulo de reportes SAP. |
| 23 | `ESTADO FIRMA` | Texto | Situación de suscripción de la solicitud (`NO PASO POR FIRMA`, firmada o pendiente). |
| 24 | `VA ROBOT?` | Texto (`SI` / `NO`) | Indicador de aptitud para procesamiento automatizado desasistido por robot RPA. |
| 25 | `QUIEBRES` | Texto (`SI` / `NO`) | Indica si la obra presenta quiebre presupuestal por saldo insuficiente. |
| 26 | `FyH Ult. Robot` | Timestamp | Fecha y hora en que la solicitud fue entregada al robot RPA para gestión. |
| 27 | `FyH Rsp. Robot` | Timestamp | Marca temporal de la última respuesta o actualización proveniente del robot. |
| 28 | `Rsp. Robot` | Texto | Comentario o resultado descriptivo retornado por el robot tras la ejecución. |
| 29 | `ATENCION ROBOT` | Texto (`RPA` / `MANUAL`) | Canal de canalización de la solicitud según reglas de asignación automática. |
| 30 | `DESCARGO ROBOT` | Texto (`SI` / `NO`) | Baremado si la solicitud fue descargada y confirmada en la cola del robot. |
| 31 | `GERENCIA` | Texto | Área gerencial responsable de la ejecución presupuestal del proyecto. |
| 32 | `PROMOTOR` | Texto | Nombre del promotor técnico o comercial vinculado a la orden de trabajo. |
| 33 | `CAPA` | Texto | Denominación de la capa presupuestal y de financiamiento asignada. |
| 34 | `GESTOR` | Texto | Nombre completo del gestor o analista corporativo responsable de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión no iniciada o identificador de usuario nulo** | `MSG-FIJ-001` | La solicitud carece de identificador de usuario válido en el contexto de sesión. | Seguridad / Control de Acceso | Interrupción inmediata del proceso y redirección a la pantalla de acceso. | "Usuario expirado, ingrese nuevamente." |
| **Falla en ensamblado del archivo o transmisión streaming** | `MSG-FIJ-002` | Interrupción en la apertura del flujo de salida o error durante la escritura del archivo. | Soporte Operaciones TI | Captura de excepción y emisión de alerta controlada sin exponer datos internos. | "Error interno, al crear archivo" |
| **Inconsistencia de filtros de empresa colaboradora** | `MSG-FIJ-003` | Perfil contratista con empresa colaboradora no parametrizada en base de datos. | Gestión de Usuarios / Seguridad | Se deniega la extracción global y se devuelven cero registros coincidentes. | "No se encontraron solicitudes autorizadas para la empresa colaboradora asignada." |
| **Error en actualización de banderas para el robot RPA** | `MSG-FIJ-004` | Falla al asentar la marca de entrega de solicitudes al robot en base de datos. | Integraciones / Automatización RPA | Se registra la anomalía en bitácora de auditoría y se previene el doble envío. | "Error al actualizar estado de entrega a robot de automatización." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda solicitud de orden de compra extraída debe estar formalmente asociada a un Itemplan válido y vigente, respetando el estado operativo del plan y la coherencia del flujo de vida de la obra.
* **RN-FIJ-004 (Motor de Banderas de Automatización):** Las solicitudes de creación y edición que cuenten con precio unitario OPEX, carezcan de quiebre de presupuesto (`flg_presupuesto_oc IS NULL`), no se encuentren en estado de cancelación y pertenezcan a subproyectos habilitados con bandera `flg_va_robot_oc = 1`, son clasificadas con `VA ROBOT? = SI` y despachadas automáticamente al robot RPA.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Streaming y Auditoría de Órdenes de Compra Capex Online (`HU-FIJ-280`)
* **Propósito Operativo:** Brindar a los gestores de compras, jefes de obra de empresas colaboradoras y robots de automatización RPA un mecanismo centralizado, seguro y eficiente para la descarga del padrón consolidado de solicitudes de órdenes de compra Capex en tiempo real, garantizando la segregación de información por contratista y la trazabilidad de interacción con los sistemas centrales.
* **Criterios de Entrada:**
  - Sesión activa de usuario con permiso asignado de Extractor (ID `28`).
  - Identificador de Empresa Colaboradora contextualizado a partir del perfil del usuario (o comodín global para analistas internos).
* **Lógica de Decisión y Reglas de Negocio:**
  - Si el usuario cuenta con perfiles de contratista, filtrar obligatoriamente por su Empresa Colaboradora asignada.
  - Consolidar en una sola estructura las solicitudes originadas en obras individuales Capex y las solicitudes de Itemplan Madre Obras Públicas.
  - Formatear la cantidad como el cociente exacto entre el costo unitario de mano de obra y el precio unitario pactado (`Q = COSTO / PRECIO`).
  - Evaluar la aptitud para el robot RPA aplicando las reglas de validación de banderas (`RN-FIJ-004`).
  - Si la extracción es ejecutada por la cuenta robot RPA, asentar automáticamente la marca de entrega y actualización temporal para evitar reprocesamiento.
* **Resultado y Efecto de Negocio:**
  - Generación y descarga fluida del archivo `reporte_orden_compra.csv` estructurado con 34 columnas de datos en formato tabulado.
  - Asentamiento transaccional de auditoría en la bitácora del sistema y sincronización de estado de atención en las colas del robot de automatización.
* 📌 *Traza Legacy de Verificación:* Invocación al endpoint `/genOCOnline` procesado por el método `generarReporteOCOnline()` en `C_extractor.php` y consulta `getReporteExtractorOCOnline()` en `m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Integración con SAP SRM:** El archivo extraído por la cuenta de servicio robot alimenta la cola de registro de compras en el ERP, asegurando que las órdenes de compra sean emitidas sin intervención manual.
2. **Tableros de Gestión Financiera y Control Capex:** Los analistas y auditores consumen el archivo tabulado para cruzar compromisos presupuestales contra el avance de obra en campo.
3. **Control de Liquidaciones de Contratistas:** Las empresas colaboradoras verifican el número formal de orden de compra asignado para proceder con la valorización y facturación de servicios.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Descarga Exitosa por Gestor de Obra Central):**
  - *Dado que* un Gestor de Obra central con sesión activa y permiso de Extractor solicita la descarga del reporte Capex,
  - *Cuando* el sistema orquestador procesa la petición en `/genOCOnline`,
  - *Entonces* se genera y descarga el archivo `reporte_orden_compra.csv` conteniendo todas las solicitudes Capex vigentes con sus 34 columnas completas y delimitador tabulación, sin restringir empresas colaboradoras.

* **Escenario 2 (Filtro por Empresa Colaboradora de Sesión):**
  - *Dado que* un Jefe de Obra de Empresa Colaboradora accede al extractor con su cuenta asignada,
  - *Cuando* solicita la descarga del reporte de compras,
  - *Entonces* el sistema valida su perfil y restringe la información exclusivamente a las obras y solicitudes de su propia empresa contratista, ocultando solicitudes de terceros.

* **Escenario 3 (Marcado Transaccional de Entrega a Robot RPA):**
  - *Dado que* el robot de automatización RPA ejecuta la extracción de solicitudes pendientes mediante su cuenta de servicio autorizada,
  - *Cuando* el sistema orquestador finaliza la transmisión de los registros,
  - *Entonces* se actualizan atómicamente las banderas de entrega a robot (`flg_robot_oc = 1`), la fecha de entrega y fecha de último envío para todas las solicitudes despachadas en el lote.

* **Escenario 4 (Interrupción por Sesión Caducada):**
  - *Dado que* un operador realiza la invocación de la ruta con una sesión caducada o nula,
  - *Cuando* el orquestador valida las credenciales de entrada,
  - *Entonces* se interrumpe el flujo emitiendo el mensaje `MSG-FIJ-001` ("Usuario expirado, ingrese nuevamente.") y se solicita al usuario reingresar al sistema.
