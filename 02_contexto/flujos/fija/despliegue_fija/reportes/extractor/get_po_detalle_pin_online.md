---
title: "Flujo de Proceso - Extractor Reporte Detalle de Órdenes de Pedido de Planta Interna (PIN)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-078"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/getPoDetallePinOnline"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "getPoDetallePinOnline"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Detalle de Órdenes de Pedido de Planta Interna (PIN) (`/getPoDetallePinOnline`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_PO_PLANTA_INTERNA`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `getPoDetallePinOnline`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getPoDetallePinOnline`)  
> **Ruta Canónica:** `/getPoDetallePinOnline` | **Permiso DB Vinculado:** Extractor de Datos (Permiso 28: `extrac`)  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-078` (Extracción y Descarga de Reporte Detallado de Órdenes de Pedido de Planta Interna)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operativo de negocio correspondiente a la extracción masiva y generación en streaming del reporte detallado de órdenes de pedido (PO) y solicitudes de trabajo vinculadas a instalaciones de Planta Interna (`reporte_po_pin.csv`), consolidado a través de la ruta `/getPoDetallePinOnline`.

Este reporte especializado vincula las obras de Red Fija con su ciclo de ejecución en salas técnicas de MDF, racks y repartidores: extrae el código único de obra (Itemplan), el identificador de orden de pedido de planta interna (PTR), el código y descripción homologada de la partida presupuestal ejecutada, el baremo aplicado, el precio unitario pactado, la cantidad cubicada, el desglose de costos directos de materiales y mano de obra, y el importe total valorizado. Asimismo, aplica un estricto control de seguridad multi-tenant donde los operadores internos de Telefónica visualizan la totalidad de obras a nivel nacional, mientras que las empresas colaboradoras (contratistas externas) acceden estrictamente a los registros adjudicados a su propia razón social.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción de órdenes de pedido de Planta Interna involucra los siguientes roles y responsabilidades operativas:

| Actividad Operativa / Fase | Gestor de Obra  | Jefe de Obra EECC  | Validador PQT  | Gestor VR  | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Descarga Directa** | **A / R** | **R** | I | I | **S** |
| **2. Verificación de Permisos y Gobernanza Multi-Tenant** | I | I | I | I | **A / R** |
| **3. Extracción de Partidas y Valorizaciones PIN** | I | I | I | I | **A / R** |
| **4. Generación y Streaming de Archivo CSV Delimitado** | **A / R** | **R** | I | I | **A / R** |
| **5. Auditoría de Costos y Liquidación de Planta Interna** | **A / R** | **S** | C | **S** | I |

* **R (Responsible):** Gestor de Obra y Jefe de Obra EECC ejecutan la solicitud operativa de descarga; HubLean ejecuta la extracción y transmite el flujo de datos.
* **A (Accountable):** Gestor de Obra responde ante gerencia por la supervisión de costos y liquidación de partidas ejecutadas en salas técnicas de MDF.
* **S (Support):** HubLean provee la infraestructura transaccional; Jefe de Obra EECC y Gestor VR sustentan metrados y cubicaciones ante discrepancias de valorización.
* **C (Consulted):** Validador PQT consultado ante dudas sobre codificación de partidas paquetizadas o baremos vigentes.
* **I (Informed):** Roles informados de los resultados consolidados de costos de Planta Interna.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Válida:** El usuario debe disponer de una sesión activa en la plataforma HubLean / PlanObra 2.0 con credenciales corporativas vigentes (`RN-GLO-002`).
2. **Rol y Permisos Autorizados:** El operador debe tener asignado el permiso de Extractor de Datos (Permiso 28: `extrac`).
3. **Existencia de Órdenes de Trabajo en Planta Interna:** Deben existir registros activos en la tabla de órdenes de planta interna (`ptr_planta_interna`) correlacionados con el desglose de actividades zonales (`ptr_x_actividades_x_zonal`) y el catálogo de partidas (`partidas`) para planes de obra registrados (`RN-FIJ-001`).
4. **Determinación del Ámbito Multi-Tenant:** El sistema debe identificar en la sesión del usuario el código de empresa colaboradora (`iddEECC`). Si el operador pertenece a Telefónica del Perú o usuarios centrales (códigos `6` o `0`), se habilita la visualización global; para contratistas externas, se restringe la consulta estrictamente a las obras asignadas a su identificador de empresa (`po.idEmpresaColab = iddEECC`).

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción recopila y clasifica las obras en sus distintos estados de avance operativo:

| ID Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Registro preliminar de obra pendiente de adjudicación formal de ingeniería. |
| 02 | `Diseño` | Etapa activa de levantamiento de información y dimensionamiento de red en campo. |
| 03 | `En Obra` | Ejecución física de tendido e infraestructura civil aprobada. |
| 04 | `Terminado` | Conclusión de actividades operativas reportada por la contratista. |
| 05 | `Cerrado` | Liquidación administrativa, contable y financiera definitiva. |
| 06 | `Cancelado` | Obra anulada sin ejecución de actividades ni devengo de costos. |
| 07 | `Diseño Ejecutado` | Expediente técnico de ingeniería finalizado y validado formalmente. |
| 08 | `Pre Registro` | Registro preliminar de obra en fase de evaluación de viabilidad. |
| 09 | `Pre Liquidado` | Obra con verificación técnica aprobada pendiente de emisión de actas. |
| 10 | `Trunco` | Obra paralizada o suspendida por factores externos o licencias municipales. |
| 11 | `Diseño Parcial` | Formulación parcial de entregables técnicos de ingeniería. |
| 19 | `En Licencia` | Tramitación de permisos de interferencia de vías ante entidades públicas. |
| 20 | `En Aprobación` | Evaluación técnica y económica del presupuesto de obra ante Telefónica. |
| 21 | `En Verificación` | Auditoría de calidad e inspección de tendido en campo. |
| 22 | `En Certificación` | Emisión y circuito de firma digital de actas de liquidación. |
| 23 | `Certificado` | Certificación final emitida y remitida para generación de orden de compra. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las obras de Red Fija se estructuran operativamente en 28 estaciones técnicas homologadas, destacando la estación Planta Interna (PIN) como foco principal de este extractor:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas ópticas y memorias descriptivas. |
| 02 | `COAXIAL` | Tendido, conectorización y acondicionamiento de red coaxial HFC. |
| 03 | `OC COAXIAL` | Obra civil asociada a red coaxial (canalizaciones y cámaras). |
| 04 | `FUENTE` | Instalación y puesta en marcha de fuentes de poder para HFC. |
| 05 | `FO` | Tendido, fusionado y empalmes de cables de fibra óptica. |
| 06 | `OC FO` | Obra civil para tendido de fibra óptica (zanjas, ductos y cámaras). |
| 07 | `ENERGIA` | Tableros eléctricos, grupos electrógenos y respaldos de energía. |
| 08 | `MULTIPAR` | Red tradicional de cables de cobre de pares simétricos. |
| 09 | `INST. TROBA` | Montaje físico de nodos ópticos receptores (Trobas HFC). |
| 10 | `INTEGRACION TROBA` | Calibración de niveles de radiofrecuencia e integración a cabecera. |
| 11 | `PIN` | Instalaciones en Planta Interna (salas de MDF, racks y repartidores). |
| 12 | `PART. OPTICA` | Instalación de divisores ópticos pasivos (Splitters) en cajas terminales. |
| 13 | `UM` | Actividades en última milla para altas y acometidas a usuarios finales. |
| 14 | `AT. CLIENTE` | Adecuaciones de infraestructura de red en inmuebles corporativos. |
| 15 | `FO_ALIM` | Tendido de cables troncales ópticos de alimentación principal. |
| 16 | `FO_DIST` | Redes de distribución de fibra hacia terminales de acceso óptico. |
| 17 | `ODF` | Bastidores de interconexión y ordenamiento de jumpers ópticos. |
| 18 | `RETIRO_CABLE` | Desmonte y recuperación de cables obsoletos en desuso. |
| 19 | `RUTA FO` | Canalización y tendido de enlaces ópticos de larga distancia. |
| 20 | `LICENCIA` | Gestión de autorizaciones municipales para uso de vía pública. |
| 21 | `ADICIONALES_EXTRA` | Trabajos complementarios no previstos en el catálogo base. |
| 22 | `MANTENIMIENTO` | Reparaciones correctivas y preventivas sobre la red de acceso. |
| 23 | `RUTA COAX` | Tendido de troncales coaxiales de interconexión geográfica. |
| 24 | `TRANSPORTE` | Nodos de red dorsal y equipamiento de alta capacidad. |
| 25 | `POSTE` | Habilitación, plantado, aplomado y rotulación de postes de soporte. |
| 26 | `INFRAESTRUCTURA` | Obras civiles de envergadura, cruces especiales y galerías de paso. |
| 27 | `SIN TAPA` | Regularización y reposición de buzones y cámaras desprotegidas. |
| 28 | `TAPA DAÑADA` | Reparación o recambio de tapas deterioradas en cámaras subterráneas. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Generación de Reporte CSV (Única Modalidad Operativa)
La operativa de extracción de órdenes de pedido de Planta Interna se ejecuta mediante un flujo optimizado de transmisión directa en streaming hacia la consola del usuario:

1. **Paso 1 (Invocación del Servicio de Extracción):** El usuario gestor de obra o jefe de obra colaboradora solicita la descarga del reporte de detalle PIN desde la consola de extracción o enlace parametrizado, ejecutando la solicitud hacia la ruta `/getPoDetallePinOnline`.
2. **Paso 2 (Validación de Seguridad y Autenticación):** El orquestador backend verifica la sesión activa del usuario y valida que cuente con el permiso de Extractor de Datos (Permiso 28: `extrac`).
3. **Paso 3 (Determinación de Alcance Multi-Tenant):** Se evalúa el identificador de empresa colaboradora del usuario en sesión (`iddEECC`). Si el usuario pertenece a la operadora principal (códigos `6` o `0`), el motor configura la consulta para abarcar todas las empresas colaboradoras; si es una contratista externa, aplica el filtro restrictivo de asignación de obra.
4. **Paso 4 (Consulta de Órdenes de Trabajo y Partidas PIN):**
   - El modelo de datos consulta las órdenes de planta interna vinculadas con la relación de actividades zonales.
   - Realiza la correspondencia con la tabla maestra de partidas presupuestales para recuperar el código, descripción, baremo y precio unitario.
   - Vincula el plan de obra principal para validar el Itemplan y aplicar la condición de empresa colaboradora asignada.
5. **Paso 5 (Apertura de Flujo de Salida y Escritura de Cabecera):**
   - El controlador configura las cabeceras HTTP de respuesta: `Content-Type: application/octet-stream`, `Content-Transfer-Encoding: Binary` y `Content-Disposition: attachment; filename="reporte_po_pin.csv"`.
   - Se abre el flujo de escritura hacia la salida directa y se escribe la línea de cabecera con los 10 campos oficiales delimitados por tabulaciones.
6. **Paso 6 (Poblado de Filas y Transmisión en Streaming):**
   - Si se recuperan registros, se itera secuencialmente cada fila, aplicando normalización de codificación de caracteres y recorte de espacios en blanco en cada columna de datos.
   - Se emite cada registro hacia el flujo de salida, permitiendo la recepción progresiva en el navegador del operador sin saturar la memoria del servidor.
7. **Paso 7 (Cierre del Flujo y Finalización de la Operación):**
   - Se cierra el buffer de salida y concluye exitosamente la entrega del archivo `reporte_po_pin.csv`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Permisos "]
        A["🟢 Inicio: Solicitud de Reporte PO Planta Interna (/getPoDetallePinOnline)"] --> B["Verificar Credenciales de Sesión y Rol Operativo"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Acceso y Redirigir a Inicio de Sesión"]
    end

    subgraph Subgrafo_MultiTenant [" FASE 2: Gobernanza y Ámbito Multi-Tenant "]
        C -- "Sí" --> D["Evaluar Código de Empresa Colaboradora de Sesión"]
        D --> E{"¿Usuario Central Telefónica o TDP?"}
        E -- "Sí" --> F["Configurar Alcance Global para Todas las Contratistas"]
        E -- "No" --> G["Restringir Alcance Estrictamente a Contratista del Usuario"]
    end

    subgraph Subgrafo_Consulta [" FASE 3: Consolidación de Partidas de Planta Interna "]
        F --> H["Consultar Órdenes PIN y Desglose de Actividades Zonales"]
        G --> H
        H --> I["Vincular Catálogo de Partidas Baremos y Costos Unitarios"]
        I --> J{"¿Existen Órdenes de Trabajo PIN Registradas?"}
        J -- "No" --> WARN_EMPTY["Emitir Archivo Vacío o Notificación de Sin Registros"]
        WARN_EMPTY --> END_EMPTY["🔴 Conclusión sin Registros"]
    end

    subgraph Subgrafo_Streaming [" FASE 4: Generación y Transmisión en Streaming "]
        J -- "Sí" --> K["Configurar Cabeceras HTTP para Archivo reporte_po_pin.csv"]
        K --> L["Abrir Canal de Salida Directa y Escribir Fila de Cabecera"]
        L --> M["Iterar Registros PIN y Normalizar Codificación de Caracteres"]
        M --> N["Transmitir Filas Delimitadas por Tabulación hacia el Navegador"]
        N --> END_OK["🟢 Descarga Exitosa de Archivo reporte_po_pin.csv"]
    end
```

### 4.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Red Fija 
    participant Front as Consola de Extracción (Web)
    participant Ctrl as Orquestador de Extracción (C_extractor)
    participant Model as Repositorio de Datos (M_extractor)
    participant DB as Base de Datos Transaccional

    Operador->>Front: 1. Solicita descarga de reporte detalle PIN
    Front->>Ctrl: 2. Solicita descarga del reporte de detalle PO PIN
    Ctrl->>Ctrl: 3. Valida credenciales activas y permiso de extracción 
    alt Sesión Inválida o Permisos Insuficientes
        Ctrl-->>Front: 4. Deniega operación y redirecciona a autenticación
        Front-->>Operador: 5. Notifica requerimiento de inicio de sesión
    else Operador Autorizado
        Ctrl->>Ctrl: 6. Obtiene identificador de empresa colaboradora en sesión
        Ctrl->>Model: 7. Solicita órdenes y partidas PIN con filtro de empresa
        Model->>DB: 8. Consulta órdenes de planta interna actividades zonales y partidas
        DB-->>Model: 9. Retorna registros consolidados de costos y metrados
        Model-->>Ctrl: 10. Entrega conjunto de datos de órdenes PIN
        alt Con Registros Disponibles
            Ctrl->>Ctrl: 11. Establece cabeceras HTTP de archivo binario adjunto
            Ctrl->>Front: 12. Escribe cabecera de 10 columnas delimitadas por tabulación
            loop Por cada orden y partida PIN recuperada
                Ctrl->>Front: 13. Transmite fila con texto normalizado y costos formateados
            end
            Front-->>Operador: 14. Descarga automática del archivo reporte_po_pin.csv
        else Sin Registros Disponibles
            Ctrl-->>Front: 15. Emite archivo sin contenido o finaliza transmisión
            Front-->>Operador: 16. Notifica ausencia de registros de planta interna
        end
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/getPoDetallePinOnline` opera como un servicio de extracción y descarga que procesa la solicitud sin requerir parámetros obligatorios en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /getPoDetallePinOnline` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la extracción y descarga del archivo delimitado `reporte_po_pin.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida la identidad privilegios y empresa colaboradora del operador (`RN-GLO-002`). |

### 5.2 Estructura y Especificación de Columnas del Reporte Generado
El reporte emitido en el archivo `reporte_po_pin.csv` contiene exactamente las 10 columnas oficiales generadas por el controlador:

| N° | Columna en Reporte CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `ppo.itemplan` | Alfanumérico (13) | Código identificador único de la obra en Red Fija (`RN-FIJ-001`). |
| 02 | `PO` | `ppd.ptr` | Alfanumérico (25) | Identificador de la orden de pedido / solicitud de trabajo de Planta Interna. |
| 03 | `CODIGO PARTIDA` | `pa.codigo` | Alfanumérico (20) | Código de la partida presupuestal ejecutada en la estación PIN. |
| 04 | `DESCRIPCION` | `pa.descripcion` | Texto (255) | Denominación homologada de la actividad técnica de planta interna. |
| 05 | `BAREMO` | `ppd.baremo` | Decimal (10,4) | Factor baremo aplicado para el cálculo del esfuerzo de mano de obra. |
| 06 | `PRECIO` | `ppd.precio` | Decimal (12,2) | Precio unitario pactado para la partida presupuestal en la zona. |
| 07 | `CANTIDAD` | `ppd.cantidad` | Decimal (10,2) | Metrado o volumen de unidades de obra ejecutadas y cubicadas. |
| 08 | `COSTO MAT` | `ppd.costo_mat` | Decimal (12,2) | Importe económico devengado por concepto de materiales suministrados. |
| 09 | `COSTO MO` | `ppd.costo_mo` | Decimal (12,2) | Importe económico devengado por concepto de mano de obra directa. |
| 10 | `TOTAL` | `ppd.total` | Decimal (12,2) | Valorización total de la partida presupuestal ejecutada (`COSTO MAT + COSTO MO`). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección a la pantalla de autenticación de usuarios | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de evento en bitácora | "No dispone de los permisos requeridos para generar reportes de órdenes de compra." |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | "Error interno al procesar el reporte de detalle de materiales. Reintente en unos minutos." |
| No se encontraron órdenes de pedido PIN | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de datos | "No existen registros de órdenes de materiales disponibles para los criterios solicitados." |
| Interrupción de conexión durante la transmisión | `MSG-FIJ-005` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre de socket y registro de advertencia en logs de auditoría | "La conexión se interrumpió durante la descarga del archivo. Vuelva a iniciar la operación." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Control de Acceso Basado en Roles:** La ejecución de la ruta `/getPoDetallePinOnline` está estrictamente restringida a usuarios que posean asignado el permiso de Extractor de Datos (Permiso 28: `extrac`).
- **Gobernanza Multi-Tenant:** El sistema evalúa el identificador de empresa colaboradora del usuario en sesión (`iddEECC`). Si el operador pertenece a Telefónica del Perú o usuarios centrales (códigos `6` o `0`), se habilita la consulta global de obras; en caso de pertenecer a una empresa colaboradora externa, la consulta filtra estrictamente las obras donde `po.idEmpresaColab = iddEECC`, impidiendo la fuga de información entre contratistas competidoras.
- **Validación de Identidad:** Toda solicitud requiere la verificación de las credenciales de sesión activa del operador (`RN-GLO-002`).

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Operación de Solo Lectura:** El flujo de generación de reporte no modifica estados de obras ni altera registros en la base de datos; opera con nivel de aislamiento de lectura no bloqueante.
- **Transmisión Eficiente por Flujo de Salida:** La emisión de datos se realiza escribiendo directamente al buffer de salida (`php://output`), evitando acumular cadenas gigantescas en memoria RAM y garantizando alta disponibilidad ante grandes volúmenes de partidas.
- **Normalización de Texto:** Se realiza la limpieza de caracteres especiales y recorte de espacios para asegurar la compatibilidad con herramientas de análisis de datos y hojas de cálculo.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro de Eventos:** Se audita la fecha, hora, identificador de usuario y dirección IP del operador que solicita la generación de reportes gerenciales de Planta Interna.
- **Monitoreo de Extracciones:** Toda descarga completada o interrumpida genera registros en los componentes de observabilidad y auditoría de la plataforma.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga de Detalle de Órdenes de Pedido de Planta Interna (HU-FIJ-078)
* **Propósito Operativo:** Proveer a los analistas, supervisores, gestores de obra y jefes de obra de contratas una herramienta automatizada y confiable para extraer la relación consolidada de partidas presupuestales ejecutadas en instalaciones de Planta Interna (PIN), facilitando la conciliación de metrados, la auditoría de costos directos de mano de obra y materiales, y el control de valorizaciones.
* **Criterios de Entrada:** Invocación del servicio `/getPoDetallePinOnline` por parte de un usuario con sesión activa y permiso de Extractor de Datos habilitado.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-002`).
  - Evaluar el código de empresa colaboradora de la sesión (`iddEECC`): aplicar filtro global si es TDP/Interno (códigos `6` o `0`), o filtro por empresa colaboradora (`po.idEmpresaColab = iddEECC`) si es externa.
  - Consultar en el repositorio maestro las órdenes de planta interna correlacionadas con actividades zonales y catálogo de partidas (`RN-FIJ-001`, `RN-FIJ-004`).
  - Configurar las cabeceras HTTP de respuesta para archivo adjunto delimitado `reporte_po_pin.csv`.
  - Escribir la línea de cabecera con los 10 campos oficiales delimitados por tabulaciones.
  - Recorrer el conjunto de resultados, normalizando el texto de cada celda y escribiendo cada tupla en el canal de salida directa.
* **Resultado y Efecto de Negocio:** Entrega inmediata y descarga en el equipo del usuario del archivo `reporte_po_pin.csv` conteniendo el detalle estandarizado de 10 columnas de órdenes y partidas de Planta Interna.
* 📌 *Traza Legacy de Verificación:* Método `getPoDetallePinOnline()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getPoDetallePinOnline()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Conciliación de Valorizaciones PIN:** Facilita a las empresas colaboradoras y supervisores la contrastación de partidas reportadas frente a los metrados aprobados en salas de MDF.
- **Control Presupuestal y Certificación:** Los importes totales extraídos sirven de insumo directo para el cálculo de compromisos presupuestales y preparación de solicitudes de certificación de mano de obra.
- **Prevención de Sobrecostos:** Permite detectar desviaciones entre el baremo pactado y el volumen reportado antes de la emisión de actas de aceptación técnica.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte Detalle PIN por Gestor Interno TDP (Happy Path Multi-Tenant Global)
* **Dado que** un Gestor de Obra de Telefónica (empresa colaboradora 6 o 0) con permisos de extracción válidos ha iniciado sesión en la plataforma,
* **Cuando** invoca la generación del reporte a través de la ruta `/getPoDetallePinOnline`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `reporte_po_pin.csv` con cabecera de 10 columnas delimitadas por tabulación y todas las partidas de Planta Interna registradas a nivel nacional sin restricción de contrata.

#### Escenario 2: Descarga de Reporte Detalle PIN por Contratista Externa (Seguridad Multi-Tenant Restringida)
* **Dado que** un Jefe de Obra de empresa colaboradora externa ha iniciado sesión con su identificador de contrata asignado,
* **Cuando** solicita la extracción del reporte a través de la ruta `/getPoDetallePinOnline`,
* **Entonces** el sistema genera y descarga el archivo `reporte_po_pin.csv` conteniendo únicamente las órdenes de Planta Interna cuyas obras corresponden a su empresa colaboradora, omitiendo cualquier registro de terceros.

#### Escenario 3: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta de descarga sin una sesión válida en el sistema,
* **Cuando** se procesa la solicitud en el orquestador backend,
* **Entonces** el sistema deniega la operación, no emite ningún archivo binario y redirige al usuario a la interfaz de inicio de sesión con el mensaje `MSG-FIJ-001`.

#### Escenario 4: Ejecución de Extracción sin Registros de Órdenes PIN Disponibles (Control de Vacío)
* **Dado que** no existen órdenes de trabajo de Planta Interna que cumplan los criterios de consulta para la empresa solicitante,
* **Cuando** el usuario autorizado solicita la extracción del reporte,
* **Entonces** el sistema emite el archivo `reporte_po_pin.csv` con la fila de cabecera sin filas de datos o notifica de forma segura sin generar excepciones no controladas en el servidor.
