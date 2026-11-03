---
title: "Flujo de Proceso - Extractor Comparativa Nodo Sisego vs Obra"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-284"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/generarExcelComparativaSisegoNodo"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Comparativa Nodo Sisego vs Obra

> **Identificador del Flujo:** `FL-FIJ-RT-GENERAR_EXCEL_COMPARATIVA_SISEGO_NODO`  
> **Dominio de Negocio:** `fija` (Red Fija - Despliegue de Red)  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Ruta Canónica:** `/generarExcelComparativaSisegoNodo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-284`  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW` (En Revisión y Homologación Docs-as-Code)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo y Propósito Operacional
El presente flujo formaliza el proceso operacional de extracción analítica masiva y conciliación técnica del módulo extractor denominado **Comparativa de Nodo Sisego vs Obra**. Su propósito central radica en confrontar en una única matriz consolidada el nodo de conexión o distribuidor general (MDF) dimensionado originalmente durante el estudio de cotización en Sisego frente al nodo o central técnica asignada formalmente al expediente de ejecución de la obra de Planta Externa.

Esta conciliación geográfica y técnica permite a la supervisión operativa y a las jefaturas territoriales:
1. Detectar discrepancias de enrutamiento entre el diseño preliminar comercial y la ejecución real en campo.
2. Auditar la coherencia del tendido externo y la distancia proyectada respecto a la central de cabecera.
3. Asegurar la consistencia topológica de los expedientes tanto en proyectos tradicionales como en proyectos paquetizados.
4. Generar el insumo base para auditorías de liquidación y seguimiento de hitos de diseño técnico.

### 1.2 Alcance del Proceso
Este flujo abarca desde la solicitud de descarga emitida desde la consola institucional del extractor analítico por los usuarios autorizados, pasando por la verificación de credenciales y permisos corporativos, la extracción federada de datos en el repositorio transaccional y la transmisión directa vía flujo continuo de salida (*streaming* binario en formato de valores separados por tabulador) bajo el nombre de archivo `sisego_comparaiva.csv`, culminando con el registro irrevocable del evento de auditoría en la bitácora corporativa de seguimiento.

### 1.3 Matriz RACI Institucional

| Actividad Operativa / Fase | Analista de Control y Despliegue | Supervisor Territorial / Gestor de Obra | Coordinador de Cotizaciones Sisego | HubLean Core / Servicio Orquestador |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Descarga de Matriz** | **R** | C | I | **S** |
| **2. Validación de Credenciales y Control de Acceso** | I | I | I | **A / R** |
| **3. Conciliación y Extracción Federada de Expedientes** | I | I | I | **A / R** |
| **4. Transmisión Continua de Datos y Cierre de Auditoría** | I | **A** | I | **R** |

*Referencias de Gobernanza RACI:*  
- **R (Responsible):** Rol encargado de ejecutar materialmente la actividad operativa o el servicio.  
- **A (Accountable):** Rol directivo o institucional que aprueba y asume la responsabilidad global de la conformidad.  
- **C (Consulted):** Rol de consulta operativa o técnica para clarificar discrepancias.  
- **I (Informed):** Rol receptor de notificaciones y trazabilidad de los eventos ejecutados.  
- **S (Support):** Sistema o servicio de soporte computacional que asiste en la ejecución automatizada.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Sesión
Para acceder a la generación de la comparativa de nodos Sisego, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El usuario debe contar con una sesión activa y autenticada en la plataforma corporativa con un token de sesión legítimo.
2. **Autorización RBAC Asignada:** El perfil organizativo del operador debe tener concedido el privilegio de acceso correspondiente al módulo de extractor de datos operativos (asociado al permiso institucional de Extracción General y Bandeja de Cotizaciones Sisego).
3. **Existencia de Expedientes de Obra:** Deben existir expedientes de obra registrados en el sistema vinculados a estudios de cotización comercial Sisego con sus respectivos nodos de asignación registrados.

### 2.2 Roles Autorizados y Perfiles Organizativos
Conforme a la matriz institucional de privilegios de acceso, los perfiles facultados para operar este proceso corresponden a:
- **Analista de Control y Despliegue:** Responsable de la consolidación y auditoría de proyectos en despliegue.
- **Supervisor Territorial y Gestor de Obra:** Encargado de verificar en campo la compatibilidad de centrales de Planta Externa.
- **Coordinador de Cotizaciones Sisego:** Responsable de validar la fidelidad de los estudios de ingeniería cotizados frente a la asignación física de centrales.
- **Administrador de Planta Externa:** Perfil de gobierno con visibilidad transversal sobre todas las zonales.

### 2.3 Catálogo de Tipologías de Conexión, Nodos MDF y Arquitectura de Red
La infraestructura de acceso de Red Fija se organiza jerárquicamente a través de distribuidores generales de fibra y cobre (MDF / Centrales Técnicas). La comparativa concilia los siguientes conceptos:

| Código de Concepto | Denominación Operativa | Significado y Criterio de Conciliación de Red |
|:---:|:---|:---|
| `MDF_COTI` | Nodo Central de Cotización | Distribuidor de cabecera preasignado por el evaluador durante el estudio preliminar en Sisego (`central`). |
| `MDF_OBRA` | Nodo Central de Ejecución de Obra | Distribuidor de cabecera formalmente vinculado al expediente de ejecución física en la estructura de obra (`central` o `pqt_central`). |
| `CONC_OK` | Nodo Conciliado y Coincidente | El distribuidor de cotización coincide exactamente con la central de obra física (`MDF_COTI == MDF_OBRA`). |
| `CONC_DIFF` | Discrepancia Técnica de Nodo | Existe variación entre la central cotizada y la ejecutada, requiriendo revisión de rutas y presupuestos asociados. |

### 2.4 Catálogo de Proyectos y Régimen Operativo de Red Fija
El motor de extracción evalúa expedientes bajo dos regímenes de operación de planta externa:

| Régimen Operativo | Criterio de Selección de Expediente | Origen de Central / Nodo de Obra |
|---|---|---|
| **Régimen Tradicional (No Paquetizado)** | Expedientes donde el indicador de paquetización no se encuentra asignado (`paquetizado_fg` nulo). | Tabla maestra de centrales institucionales (`central`). |
| **Régimen Paquetizado (Modalidad Paquetizada)** | Expedientes gestionados bajo el modelo de paquetización de contratas (`paquetizado_fg` con valor 1 o 2). | Tabla especializada de centrales paquetizadas (`pqt_central`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa del Proceso de Extracción Masiva
El proceso de generación y descarga opera bajo una modalidad única de extracción directa por transmisión continua de datos (*streaming*), asegurando máxima eficiencia sin saturación de memoria en el servidor. La secuencia operativa se estructura en las siguientes fases:

1. **Fase 1 (Invocación y Verificación de Privilegios):**
   - El operador interactúa con la opción de reporte correspondiente en el panel del extractor analítico institucional.
   - El orquestador recibe la solicitud dirigida a la ruta `/generarExcelComparativaSisegoNodo`.
   - Se valida la existencia de la sesión activa del usuario y se extrae el identificador de empresa colaboradora asociada para delimitar o contextualizar la operación.

2. **Fase 2 (Configuración de Encabezados de Transmisión Continua):**
   - El servicio orquestador inicializa los encabezados HTTP binarios de transferencia (`Content-Type: application/octet-stream` y `Content-Transfer-Encoding: Binary`).
   - Se establece la disposición de adjunto (`Content-disposition: attachment; filename="sisego_comparaiva.csv"`).
   - Se habilita el canal de transmisión de flujo continuo directamente hacia la salida del cliente (`php://output`).

3. **Fase 3 (Extracción y Conciliación Federada):**
   - El servicio orquestador ejecuta la consulta consolidada de conciliación de nodos.
   - La consulta unifica mediante unión de conjuntos los expedientes gestionados bajo régimen tradicional y los gestionados bajo régimen paquetizado.
   - Se cruzan los datos del agrupador de cotización (`planobra_cluster`), el maestro de obras (`planobra`), las centrales y nodos técnicos (`central`, `pqt_central`), la zonificación geográfica (`zonal`), el subproyecto (`subproyecto`) y la empresa colaboradora asignada (`empresacolab`).

4. **Fase 4 (Construcción de la Matriz y Formateo con Tabuladores):**
   - Se escribe en el canal de salida la fila cabecera conteniendo los títulos de las 13 columnas operativas delimitadas por el caracter de tabulación.
   - Se itera sobre cada registro obtenido aplicando limpieza de caracteres, decodificación adecuada de texto y concatenación estructurada de campos.
   - Se transmiten los bloques de datos de forma incremental al navegador del usuario, culminando con el cierre seguro del canal.

5. **Fase 5 (Registro de Bitácora de Auditoría Corporativa):**
   - Tras completar la transmisión del archivo, el servicio orquestador registra obligatoriamente una entrada en la tabla institucional de seguimiento y auditoría (`log_tracking`).
   - Se consigna el código formal de operación institucional `'EXTRACTOR/COMPARATIVA SISEGO NODO'`, asociando la marca temporal, el identificador del operador y los metadatos de auditoría requeridos para control interno.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgraph_Acceso [" 1. Solicitud y Validación de Acceso "]
        A(["Inicio: Solicitud de Reporte Comparativa de Nodos"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Operador Autorizado?"}
        C -- "No" --> D["Rechazar Acceso y Notificar Bloqueo de Seguridad"]
        D --> Z(["Fin del Proceso con Bloqueo"])
    end

    subgraph Subgraph_Extraccion [" 2. Conciliación y Extracción de Datos "]
        C -- "Sí" --> E["Configurar Encabezados de Transmisión Continua (.csv)"]
        E --> F["Consultar Expedientes Tradicionales y Paquetizados"]
        F --> G["Ejecutar Conciliación de Nodo Cotizado vs Nodo de Obra"]
    end

    subgraph Subgraph_Generacion [" 3. Transmisión Continua y Formateo "]
        G --> H{"¿Existen Registros para la Comparativa?"}
        H -- "Sí" --> I["Transmitir Cabecera de 13 Columnas con Tabulaciones"]
        I --> J["Procesar Filas con Limpieza de Texto y Transmitir Stream"]
        H -- "No" --> K["Cerrar Canal de Salida con Archivo Vencido o Vacío"]
        J --> L["Cerrar Canal de Comunicación de Salida"]
        K --> L
    end

    subgraph Subgraph_Auditoria [" 4. Auditoría y Trazabilidad Institucional "]
        L --> M["Registrar Evento de Auditoría en Bitácora Institucional"]
        M --> N(["Fin del Proceso: Descarga Completada por el Usuario"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Analista Territorial
    participant Consola as Consola Web de Extractor
    participant Orquestador as Servicio Orquestador de Extracción
    participant Repositorio as Repositorio Central de Datos
    participant Auditoria as Servicio Central de Auditoría

    Operador->>Consola: Solicita descarga de comparativa Sisego vs Nodo Obra
    Consola->>Orquestador: Invoca servicio de generación (/generarExcelComparativaSisegoNodo)
    Note over Orquestador: Valida sesión corporativa y permisos del operador
    
    Orquestador->>Repositorio: Ejecuta consulta de conciliación de nodos (tradicional y paquetizado)
    Repositorio-->>Orquestador: Retorna conjunto consolidado de expedientes de obra
    
    Orquestador->>Consola: Inicia flujo continuo binario (sisego_comparaiva.csv)
    loop Procesamiento incremental por registro
        Orquestador->>Consola: Transmite fila con 13 columnas delimitadas por tabulador
    end
    
    Orquestador->>Auditoria: Registra evento formal (EXTRACTOR/COMPARATIVA SISEGO NODO)
    Auditoria-->>Orquestador: Confirma inserción en bitácora de seguimiento
    
    Consola-->>Operador: Concluye la descarga directa del archivo en el equipo local
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio
La invocación a este proceso se realiza de manera directa desde la interfaz del panel analítico corporativo:

| Parámetro / Componente | Tipo de Dato | Origen / Ámbito | Descripción Operativa y Validación |
|---|---|---|---|
| `eeccSession` | Alfanumérico | Contexto de Sesión | Identificador de la Empresa Colaboradora asociada al usuario autenticado, empleado para delimitar el contexto operativo institucional. |
| `btn_descarga_nodo` | Botón de Acción UI | Consola Web Extractor | Elemento interactivo en la consola analítica que desencadena la llamada directa de descarga del archivo. |

### 5.2 Estructura Estandarizada de Columnas Exportadas
El archivo plano resultante (`sisego_comparaiva.csv`) se estructura exactamente con las siguientes **13 columnas oficiales**, verificadas en la lógica del motor de extracción:

| N° | Denominación en Cabecera | Identificador Físico de Datos | Tipo de Dato | Descripción Funcional y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `CODIGO COTIZACION` | `codigo_cluster` | Alfanumérico | Código unívoco del agrupador o estudio de cotización Sisego. |
| 2 | `SUBPROYECTO` | `subproyectoDesc` | Texto | Nombre descriptivo del subproyecto de infraestructura de Red Fija. |
| 3 | `SISEGO` | `sisego` | Alfanumérico | Identificador institucional de la solicitud o proyecto Sisego. |
| 4 | `ITEMPLAN` | `itemplan` | Alfanumérico | Código unívoco de la obra de Planta Externa (13 caracteres alfanuméricos). |
| 5 | `FECHA CREACION` | `fecha_creacion` | Fecha (AAAA-MM-DD) | Fecha en la cual se efectuó la creación formal del expediente de obra. |
| 6 | `ZONAL` | `zonalDesc` | Texto | Nombre de la circunscripción zonal o geográfica donde se ubica la obra. |
| 7 | `JEFATURA` | `jefatura` | Texto | Jefatura técnica o regional responsable de la supervisión de la obra. |
| 8 | `EECC` | `empresaColabDesc` | Texto | Razón social o denominación de la Empresa Colaboradora contratista. |
| 9 | `NOMBRE ESTUDIO` | `nombre_estudio` | Texto | Denominación formal del estudio de ingeniería o cliente final atendido. |
| 10 | `TENDIDO EXTERNO` | `tendido_externo` | Texto | Tipo de canalización o tendido de acceso exterior (Aéreo, Subterráneo o Mixto). |
| 11 | `MDF COTIZACION` | `mdf_coti` | Alfanumérico | Código identificador de la central o nodo técnico proyectado en la cotización. |
| 12 | `MDF OBRA` | `mdf_obra` | Alfanumérico | Código identificador de la central o nodo técnico asignado formalmente a la obra. |
| 13 | `FECHA EJEC DISEÑO` | `fec_ult_ejec_diseno` | Fecha / Hora | Marca temporal de la última ejecución o liquidación del diseño técnico de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida, expirada o inexistente en el entorno corporativo | `MSG-FIJ-001` | `AUTH_REQUIRED_ERR` | Seguridad Informática / Mesa de Ayuda | Interrumpe la invocación, cancela la descarga y redirige a la pantalla de autenticación institucional. | "Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente." |
| Operador autenticado sin permisos asignados para el módulo de extractor | `MSG-FIJ-002` | `FORBIDDEN_ACCESS_ERR` | Gestión de Accesos e Identidades | Deniega la ejecución del servicio y muestra notificación de restricción de privilegios de usuario. | "No cuenta con los privilegios requeridos para descargar la comparativa de nodos Sisego." |
| Falla imprevista en el repositorio de datos o interrupción durante la generación | `MSG-FIJ-003` | `SYS_EXTRACTOR_FAIL` | Infraestructura / Arquitectura de Datos | Captura la anomalía, registra la traza de diagnóstico y entrega respuesta de contingencia al usuario. | "Error interno, al crear archivo" |
| Consulta de conciliación sin registros existentes para el criterio solicitado | `MSG-FIJ-004` | `NO_DATA_RECORDS_WARN` | Operaciones de Planta Externa | Genera el archivo con cabecera de columnas sin filas de datos adicionales, cerrando el flujo con normalidad. | "No se encontraron registros de comparativa de nodos para el periodo y condiciones solicitadas." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
El acceso a la ruta `/generarExcelComparativaSisegoNodo` está gobernado por el modelo corporativo de autorización:
- La validación de credenciales se efectúa contra el catálogo institucional de perfiles de usuario.
- Los privilegios operativos están alineados con los permisos de gestión de obras e informes analíticos (Permiso institucional de Extracción General y Bandeja de Cotizaciones Sisego).
- Si un usuario no acreditado intenta invocar el endpoint, la infraestructura de control intercepta y bloquea la solicitud antes de interactuar con la capa de datos.

### 7.2 Auditoría y Trazabilidad Institucional
De conformidad con las normas corporativas de auditoría de información sensible:
- Cada ejecución completada registra un evento en la tabla `log_tracking`.
- El registro almacena el identificador del usuario, la fecha y hora exacta, la dirección IP de origen y la glosa formal de auditoría:  
  `'EXTRACTOR/COMPARATIVA SISEGO NODO'`
- Esta bitácora asegura la no repudiación y permite auditorías periódicas sobre la extracción masiva de inventario de infraestructura de telecomunicaciones.

### 7.3 Transaccionalidad y Resiliencia de Infraestructura
- **Patrón de Salida por Streaming:** La información no se almacena en archivos temporales en el disco del servidor web, reduciendo el riesgo de desbordamiento de almacenamiento y fugas de información.
- **Consultas de Solo Lectura:** El proceso opera exclusivamente sobre operaciones de lectura (`SELECT`), garantizando que la extracción no altere el estado ni los saldos de los expedientes de obra.
- **Aislamiento de Cargas:** El ordenamiento y agrupación de registros respeta los índices de base de datos para no degradar el rendimiento del entorno transaccional simultáneo.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Generación y Descarga de Comparativa Sisego vs Nodo Obra [HU-FIJ-284]
* **Propósito Operativo:** Proveer a los analistas y supervisores territoriales de Red Fija una herramienta analítica automatizada que extraiga y concilie el nodo de cotización frente al nodo asignado en obra para auditar la coherencia topológica y geográfica del tendido de red.
* **Criterios de Entrada:**
  - Solicitud de descarga efectuada por un usuario autenticado con privilegios operativos correspondientes.
  - Contexto de sesión corporativa válido.
* **Lógica de Decisión y Reglas de Negocio:**
  - **`RN-FIJ-001` (Nomenclatura y Validación de Itemplan):** El identificador de obra debe responder a la estructura oficial de 13 caracteres de Red Fija.
  - **`RN-FIJ-004` (Consistencia de Nodos de Red y Centrales):** El sistema debe extraer de forma transparente la central correspondiente según el régimen del expediente, aplicando la correspondencia con `central` para expedientes tradicionales y con `pqt_central` para expedientes paquetizados.
  - El delimitador de columnas debe ser estrictamente el caracter tabulador para facilitar su importación y visualización inmediata en herramientas ofimáticas.
  - Inserción obligatoria de trazabilidad institucional con la etiqueta `'EXTRACTOR/COMPARATIVA SISEGO NODO'` al finalizar la transferencia.
* **Resultado y Efecto de Negocio:**
  - Descarga inmediata en el cliente del archivo `sisego_comparaiva.csv` estructurado con 13 columnas completas.
  - Registro de auditoría persistido en la bitácora corporativa.
* 📌 *Traza Legacy de Verificación:* Método `generarExcelComparativaSisegoNodo()` en controlador `controllers/cf_extractor/C_extractor.php`, consumiendo el método de datos `m_extractor->getComparativaNodoSisego()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos exportados a través de esta comparativa alimentan diversos procesos aguas abajo en la organización:
1. **Auditoría de Asignación de Recursos:** La jefatura territorial utiliza este reporte para validar que las contratistas no estén construyendo redes sobre centrales distintas a las facturadas y presupuestadas en Sisego.
2. **Conciliación de Liquidación de Obra:** Las áreas de control financiero verifican si los metrajes de tendido externo guardan relación con la distancia a la central real de obra versus la distancia cotizada preliminarmente.
3. **Mantenimiento y Actualización de Topología:** Permite rectificar en Sisego o en el maestro de obra las anomalías detectadas en la asignación de nodos antes del cierre operativo de los proyectos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación exitosa del archivo de comparativa de nodos (Happy Path)
- **Dado que** un Analista de Control y Despliegue con sesión activa y privilegios autorizados accede a la consola del extractor,
- **cuando** presiona el comando de descarga de la comparativa de nodos Sisego vs obra,
- **entonces** el sistema configura los encabezados binarios y transmite el archivo `sisego_comparaiva.csv` con las 13 columnas operativas delimitadas por tabuladores,
- **y** registra exitosamente el evento de trazabilidad `'EXTRACTOR/COMPARATIVA SISEGO NODO'` en la bitácora corporativa.

#### Escenario 2: Intento de extracción sin sesión válida o autenticación caducada
- **Dado que** un usuario intenta invocar la ruta `/generarExcelComparativaSisegoNodo` con su sesión expirada o sin token válido,
- **cuando** se recibe la petición en el servicio orquestador,
- **entonces** el sistema cancela inmediatamente la operación,
- **y** emite el mensaje de control formal `MSG-FIJ-001`: *"Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente."*, redireccionando al ingreso institucional.

#### Escenario 3: Ocurrencia de fallo interno de base de datos durante la compilación
- **Dado que** se produce una indisponibilidad temporal o error no controlado en el repositorio central de datos al consultar la información de nodos,
- **cuando** el servicio orquestador captura la excepción,
- **entonces** el sistema interrumpe el flujo de datos de manera controlada,
- **y** retorna el mensaje de control formal `MSG-FIJ-003`: *"Error interno, al crear archivo"*.
