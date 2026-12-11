---
title: "Flujo de Proceso - Consulta de Auditoría y Trazabilidad de Movimientos de Usuarios (API JSON)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-087"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/getReporteTrazabilidad"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "getReporteTrazabilidad"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Consulta de Auditoría y Trazabilidad de Movimientos de Usuarios (`/getReporteTrazabilidad`)

> **Identificador de Flujo:** `FL-FIJ-RT-REPORTE_LOG_USUARIOS`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`getReporteTrazabilidad`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getReporteTrazabilidad`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-087`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece las especificaciones funcionales, operativas y técnicas para la **Consulta de Auditoría y Trazabilidad de Movimientos de Usuarios** mediante el servicio JSON `/getReporteTrazabilidad`.

Este proceso proporciona a las jefaturas de despliegue, supervisores de operaciones, auditores de control interno y áreas de seguridad de la información una visión consolidada, auditable y centralizada de todos los eventos transaccionales ejecutados por usuarios en los ecosistemas de **Red Fija** y **Más Despliegue** (Móvil). Permite inspeccionar en tiempo real las acciones realizadas, cargas masivas, cambios de estado, bitácoras operativas, tipificaciones de log, respuestas de validación y eventuales excepciones funcionales o técnicas asociadas a los planes de obra (`itemplan`).

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La autenticación obligatoria y verificación de sesión activa del operador solicitante.
2. La consulta unificada (`UNION ALL`) sobre las bitácoras transaccionales de auditoría (`log_movimiento_trazabilidad`) cruzadas con los maestros de usuarios (`usuario`) y planes de obra (`planobra`), tanto en la base de datos de Red Fija como en la de Más Despliegue (`$dateBaseMovil`).
3. El filtrado de integridad que prioriza obras no registradas o proyectos a partir de la Fase 10 (Fase 10 sin estados cancelados o culminados especiales [6, 23], y Fases superiores a 10 con estado distinto a cancelado [6]).
4. La generación y entrega de un payload JSON estructurado con exactamente 12 campos canónicos de auditoría y trazabilidad.
5. El consumo asíncrono desde la interfaz del Extractor (`vf_extractor/v_extractor.php`), permitiendo al operador visualizar notificaciones de control y exportar el listado estructurado a hoja de cálculo Excel (`REPORTE_TRAZABILIDAD.xlsx`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Trazabilidad de Movimientos desde Consola Extractor** | **A / R** | C | C | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Extracción de Bitácoras Consolidadas (Red Fija y Más Despliegue)** | I | I | I | I | I | **A / R** |
| **4. Homologación y Formateo de 12 Atributos Canónicos JSON** | I | I | I | I | I | **A / R** |
| **5. Transmisión de Respuesta HTTP JSON al Puesto de Trabajo** | I | I | I | I | I | **A / R** |
| **6. Renderizado de Notificaciones y Descarga de Archivo Excel Consolidado** | **A** | I | I | I | **A** | **R / S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Responsable final de la exactitud del proceso y de la toma de decisiones.
- **R (Responsible):** Encargado de ejecutar la operación funcional o el servicio técnico.
- **C (Consulted):** Rol consultado para clarificaciones de diseño o requerimientos.
- **I (Informed):** Rol que recibe notificación o información del resultado.
- **S (Support):** Servicio de apoyo automatizado que orquesta la infraestructura.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Privilegios de Sesión
Para consultar el reporte de trazabilidad de usuarios, deben cumplirse las siguientes precondiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada con identificador de persona institucional en sesión (`idPersonaSession`).
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Disponibilidad de Enlace Cross-Database:** Debe existir conectividad operativa entre el nodo principal de base de datos de Red Fija y el esquema transaccional de Más Despliegue (`$dateBaseMovil`).

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación y consulta de este reporte de auditoría corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control presupuestal de obras.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de la ejecución y justificación de costos en terreno.
- **Validador PQT [Perfil ID: 51]:** Evaluador de partidas paquetizadas y verificación de cumplimiento técnico y económico.
- **Gestor VR [Perfil ID: 78]:** Gestor de vales de reserva de materiales asignados a proyectos.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras asociadas a los eventos de trazabilidad se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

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
1. **Paso 1 (Acceso a la Consola de Extracción):** El operador autenticado con Permiso de Seguridad `28` navega a la consola del Módulo Extractor General (`/extrac`), donde se presentan las opciones de reportería institucional.
2. **Paso 2 (Disparo de Generación del Reporte):** En la sección de reportes operativos de auditoría, el usuario pulsa sobre la opción o botón de descarga correspondiente al **Reporte Trazabilidad / Log Users**, activando la función cliente `descargarReporteTrazabilidad()`.
3. **Paso 3 (Bloqueo de Interfaz y Animación de Espera):** La interfaz bloquea las acciones del usuario desplegando un diálogo de espera con el mensaje *"Espere por favor..."*.
4. **Paso 4 (Petición Asíncrona al Endpoint Backend):** Se transmite una solicitud HTTP asíncrona hacia `/getReporteTrazabilidad`.
5. **Paso 5 (Validación de Sesión y Extracción Backend):** El controlador valida la existencia de la sesión (`idPersonaSession`). Si la sesión es válida, invoca al modelo de extracción que ejecuta la consulta consolidada `UNION ALL` entre Fija y Más Despliegue.
6. **Paso 6 (Retorno de Estructura JSON Canónica):** El backend retorna un objeto JSON con estructura `{ error: 0, msj: null, listado: [...] }`.
7. **Paso 7 (Procesamiento en Cliente y Exportación a Hoja de Cálculo):** La aplicación cliente mapea los 12 atributos retornados a las columnas amigables de negocio (`ACCION`, `BITACORA`, `ITEMPLAN`, `USUARIO REGISTRO`, `FECHA REGISTRO`, `CHECK`, `SISTEMA`) y genera el archivo Excel `REPORTE_TRAZABILIDAD.xlsx` (Hoja: `DET. SOLICITUD`), liberando el bloqueo de interfaz.

### 3.2 Manejo de Respuestas sin Registros o Sesión Expirada
- **Sin Registros Disponibles:** Si la lista devuelta está vacía o nula, el cliente despliega una notificación de advertencia con el mensaje *"No hay datos para exportar"* y remueve el diálogo de espera.
- **Sesión Expirada:** Si la sesión caducó, el controlador retorna `{ error: 1, message: "Su sesion ha expirado, ingrese nuevamente!!" }`, mostrando una notificación de error en pantalla y liberando el diálogo de espera.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Auditoría de Usuarios "]
        A["Operador Solicita Descarga de Trazabilidad de Usuarios"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Bitácoras Cross-Domain "]
        C -- "Sí: Sesión Válida" --> D["Consultar Bitácoras de Red Fija y Más Despliegue"]
        C -- "No: Sesión Caducada" --> Z1["Bloquear Operación y Notificar Sesión Expirada"]
        D --> E{"¿Existen Registros de Auditoría?"}
    end

    subgraph Fase_Entrega [" Fase 3: Ensamblado JSON y Exportación "]
        E -- "Sí: Bitácoras Encontradas" --> F["Estructurar Lista JSON de 12 Atributos Canónicos"]
        F --> G["Transmitir Objeto JSON al Navegador del Operador"]
        G --> H["Mapear Atributos a Columnas Amigables de Negocio"]
        H --> I["Generar y Descargar Archivo REPORTE_TRAZABILIDAD.xlsx"]
        I --> J["Operación de Descarga Finalizada con Éxito"]
        E -- "No: Sin Movimientos" --> K["Notificar Advertencia: No hay datos para exportar"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Auditor de Operaciones
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant GestorExcel as Motor Cliente de Hojas de Cálculo

    Operador->>Consola: Seleccionar opción Reporte Trazabilidad / Log Users
    Consola->>Consola: Desplegar indicador visual de espera
    Consola->>Orquestador: Transmitir solicitud asíncrona (/getReporteTrazabilidad)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional (idPersonaSession)
    alt Sesión expirada o inválida
        Orquestador-->>Consola: Retornar respuesta de error de sesión caducada
        Consola-->>Operador: Mostrar notificación de advertencia de inicio de sesión
    else Sesión vigente y confirmada
        Orquestador->>Repositorio: Consultar bitácoras de trazabilidad en Red Fija y Más Despliegue
        Repositorio-->>Orquestador: Retornar conjunto de movimientos y bitácoras de usuarios
        alt Consulta retorna lista vacía de registros
            Orquestador-->>Consola: Retornar listado vacío en formato JSON
            Consola-->>Operador: Notificar advertencia de ausencia de datos para exportar
        else Consulta retorna eventos registrados
            Orquestador-->>Consola: Retornar listado de 12 atributos canónicos JSON
            Consola->>GestorExcel: Procesar mapeo de datos y estructurar columnas amigables
            GestorExcel-->>Consola: Compilar libro Excel REPORTE_TRAZABILIDAD.xlsx
            Consola-->>Operador: Entregar descarga directa del archivo y retirar indicador de espera
        end
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Invocación y Parámetros
El flujo de extracción se activa mediante los siguientes controles operativos de la interfaz:

| Identificador Componente UI | Tipo de Control Funcional | Ubicación en Pantalla | Comportamiento y Validación |
|---|---|---|---|
| `btn_descargar_reporte_trazabilidad` | Botón Primario / Enlace de Acción | Consola de Reportes Extractor (`vf_extractor/v_extractor.php`) | Dispara la llamada asíncrona hacia `/getReporteTrazabilidad`, bloquea pantalla y gestiona la respuesta JSON. |
| `loading_overlay` | Componente de Bloqueo Visual | Capa Global de Interfaz | Muestra el mensaje *"Espere por favor..."* durante la consulta y compilación del archivo. |

### 5.2 Estructura Canónica de los 12 Atributos JSON del Listado
El objeto JSON retornado por el servicio backend contiene exactamente los 12 campos canónicos verificados en el código físico del controlador y el modelo:

| N° Atributo | Nombre Oficial JSON | Origen en Base de Datos | Tipo de Dato | Descripción Funcional y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `id` | `lt.id` | Entero Secuencial | Identificador único del evento en la bitácora transaccional. |
| 2 | `itemplan` | `lt.itemplan` | Alfanumérico (13) | Código estandarizado único de la obra de infraestructura asociada. |
| 3 | `fecha_registro` | `lt.fecha_registro` | Timestamp (ISO 8601) | Marca temporal del evento formateada en `%Y-%m-%dT%H:%i:%s`. |
| 4 | `id_usuario` | `lt.id_usuario` | Entero | Identificador numérico del usuario responsable de la acción. |
| 5 | `accion` | `lt.accion` | Texto | Descripción de la operación transaccional efectuada. |
| 6 | `bitacora` | `lt.bitacora` | Texto / Payload | Contenido detallado, parámetros o motivo registrado en la operación. |
| 7 | `tipo` | `lt.tipo` | Entero | Código de tipificación funcional del evento de auditoría. |
| 8 | `error` | `lt.error` | Texto | Registro de anomalía o detalle de excepción reportada en el evento. |
| 9 | `checkValida` | `lt.checkValida` | Entero / Bandera | Estado de verificación interna del movimiento. |
| 10 | `usuario_registro` | `UPPER(u.nombre)` | Texto | Nombre y apellidos del usuario actor transformado a mayúsculas. |
| 11 | `origen` | Literal de Consulta | Texto | Ámbito del sistema generador: `'FIJA'` o `'MAS DESPLIEGUE'`. |
| 12 | `rpta_valida` | Regla Condicional | Texto (`'SI'`, `'NO'`, `null`) | Indicador de validación operativa: tipo 8 (`checkValida = 1` -> SI, sino NO), tipo 9 (`checkValida = 3` -> SI, sino NO), y `null` para Más Despliegue. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Emite respuesta JSON con error y mensaje de caducidad de credenciales. | "Su sesion ha expirado, ingrese nuevamente!!" |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin eventos de trazabilidad disponibles | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Emite notificación de advertencia en la interfaz cliente y cancela la generación de Excel. | "No hay datos para exportar" |
| Falla al compilar o procesar la exportación de hoja de cálculo en el cliente | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Notifica el error funcional y destruye el diálogo de bloqueo de pantalla. | "Aviso: Error al procesar el archivo de reporte." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda traza de movimiento de usuario asociada a una obra de Red Fija o Más Despliegue se vincula a códigos de Itemplan formalmente constituidos de 13 dígitos, evaluando consistencia de fases y excluyendo estados cancelados o terminados especiales.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** Las bitácoras operativas registradas en `log_movimiento_trazabilidad` constituyen el registro primario inmutable para auditar la interacción entre usuarios humanos, robots RPA, validaciones de ingeniería y transacciones hacia sistemas externos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exportación de Trazabilidad de Movimientos de Usuarios [HU-FIJ-087]
* **Propósito Operativo:** Brindar a los auditores, supervisores y jefaturas de despliegue una consola de extracción para consultar y descargar la traza completa de acciones y bitácoras transaccionales ejecutadas por usuarios en Red Fija y Más Despliegue.
* **Criterios de Entrada:** Invocación asíncrona del endpoint `/getReporteTrazabilidad` desde un puesto de trabajo autenticado en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia del identificador de persona institucional en la sesión activa (`idPersonaSession`).
  2. Si la sesión es inválida o vacía, interrumpir la operación emitiendo la excepción controlada correspondiente.
  3. Consultar las bitácoras históricas consolidando mediante `UNION ALL` los registros de Red Fija y Más Despliegue (`log_movimiento_trazabilidad`).
  4. Cruzar con el catálogo de usuarios (`usuario`) para resolver la identidad del operador y con el maestro de planes de obra (`planobra`) para filtrar obras consistentes en Fase 10 y superiores.
  5. Formatear la fecha de registro en estándar ISO 8601 (`%Y-%m-%dT%H:%i:%s`) y computar la bandera de validación (`rpta_valida`) para tipificaciones 8 y 9.
  6. Ensamblar la respuesta JSON con exactamente los 12 atributos canónicos y estado de finalización exitoso (`error = 0`).
  7. En la interfaz cliente, mapear la estructura a las 7 columnas amigables de negocio y compilar el archivo `REPORTE_TRAZABILIDAD.xlsx` (Hoja: `DET. SOLICITUD`).
* **Resultado y Efecto de Negocio:** Disposición inmediata del archivo estructurado en la estación del usuario con registro cronológico descendente de las actividades transaccionales de la plataforma.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getReporteTrazabilidad` en `controllers/cf_extractor/C_extractor.php` (método `getReporteTrazabilidad`), consumiendo `M_extractor->getReporteTrazabilidad()` y renderizado en `vf_extractor/v_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Auditoría de Procesos e Integridad Transaccional:** Monitoreo y peritaje de actividades ejecutadas por contratistas y gestores de obra.
- **Detección de Errores y Anomalías Operativas:** Identificación oportuna de excepciones registradas en el campo `error` de las transacciones.
- **Seguimiento Cross-Domain:** Supervisión unificada de gestiones tanto en infraestructura fija como en sitios móviles (+Despliegue).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta y Descarga Exitosa del Reporte de Trazabilidad (Happy Path)
* **Dado que** un Gestor de Obra o Administrador cuenta con sesión institucional activa y Permiso de Seguridad `28` asignado,
* **Y existen** eventos de movimientos de usuarios registrados en Red Fija o Más Despliegue,
* **Cuando** el usuario solicita el reporte de trazabilidad activando la opción correspondiente en el Módulo Extractor,
* **Entonces** el sistema consulta la base de datos y retorna el listado JSON conteniendo exactamente los 12 atributos canónicos (`id`, `itemplan`, `fecha_registro`, `id_usuario`, `accion`, `bitacora`, `tipo`, `error`, `checkValida`, `usuario_registro`, `origen`, `rpta_valida`),
* **Y el cliente web** compila y descarga en el terminal del usuario el archivo Excel `REPORTE_TRAZABILIDAD.xlsx`,
* **Y se liberan** los bloqueos visuales de la interfaz de usuario.

#### Escenario 2: Notificación de Advertencia ante Inexistencia de Movimientos Registrados
* **Dado que** un usuario autorizado ejecuta la petición de consulta de trazabilidad,
* **Cuando** la búsqueda en base de datos determina que no existen eventos registrados para los criterios vigentes,
* **Entonces** el sistema retorna una lista vacía con estado exitoso,
* **Y el cliente web** presenta una notificación de advertencia en pantalla indicando *"No hay datos para exportar"*,
* **Y no se genera** descarga de archivo ni errores en la interfaz.

#### Escenario 3: Bloqueo de Acceso por Sesión Expirada
* **Dado que** un usuario intenta consultar el endpoint sin contar con identificador de persona institucional en sesión,
* **Cuando** el controlador backend procesa la solicitud,
* **Entonces** se interrumpe la consulta a base de datos y se responde con código de error y el mensaje *"Su sesion ha expirado, ingrese nuevamente!!"*,
* **Y la interfaz** despliega la notificación de advertencia y cancela el bloqueo de pantalla.
