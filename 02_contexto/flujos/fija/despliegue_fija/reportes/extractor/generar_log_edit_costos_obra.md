---
title: "Flujo de Proceso - Extractor Reporte de Log de Edición de Costos de Obra"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-070"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/generar_log_editCostosObra"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_log_editCostosObra"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Log de Edición de Costos de Obra (`/generar_log_editCostosObra`)

> **Identificador de Flujo:** `FL-FIJ-EXT-LOG-EDIT-COSTOS-OBRA`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_log_editCostosObra`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getLogEditCostosObra`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-070`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece las especificaciones funcionales, operativas y de gobernanza de datos para la generación y descarga estructurada del **Reporte de Log de Edición de Costos de Obra** mediante la ruta `/generar_log_editCostosObra`.

Este proceso proporciona a las jefaturas de despliegue, control presupuestario, auditoría financiera y gerencia de proyectos una traza auditable e inmutable de todas las modificaciones y revalorizaciones de costos realizadas sobre las obras de infraestructura fija, distinguiendo explícitamente los importes de Mano de Obra (MO) y Materiales (MAT) antes y después de cada edición manual o correctiva, junto con el usuario responsable y la marca de tiempo de la transacción.

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio histórico de auditoría de costos (`log_edit_monto_obra`) cruzado con el maestro de identidades de usuario (`usuario`).
2. La consolidación de la información de trazabilidad de costos: identificador único de obra (`itemplan`), denominación del usuario responsable de la edición, fecha y hora de registro, valorización previa de Mano de Obra (`costo_mo_actual`), valorización previa de Materiales (`costo_mat_actual`), nueva valorización de Mano de Obra (`costo_mo_nuevo`) y nueva valorización de Materiales (`costo_mat_nuevo`).
3. El registro de auditoría en la bitácora transaccional (`logTrack('EXTRACTOR/LOG EDIT COSTOS OBRA.')`).
4. La generación dinámica y descarga en streaming binario desatendido (`php://output`) de un archivo CSV plano (`log_edicion_montos.csv`) con exactamente 7 columnas canónicas delimitadas por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Descarga de Log de Edición de Costos** | **A / R** | C | C | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta de Trazabilidad Histórica en Repositorio Central** | I | I | I | I | I | **A / R** |
| **4. Registro de Auditoría en Bitácora Transaccional** | I | I | I | I | I | **A / R** |
| **5. Ensamblado de Cabeceras y Filas en Flujo de Salida Estructurado** | I | I | I | I | I | **A / R** |
| **6. Transmisión Inmediata de Archivo Plano al Puesto de Trabajo** | **A** | I | I | I | **A** | **R / S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Responsable final de la exactitud del proceso y de la toma de decisiones.
- **R (Responsible):** Encargado de ejecutar la operación funcional o el servicio técnico.
- **C (Consulted):** Rol consultado para clarificaciones de diseño o requerimientos.
- **I (Informed):** Rol que recibe notificación o información del resultado.
- **S (Support):** Servicio de apoyo automatizado que orquesta la infraestructura.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Privilegios de Sesión
Para ejecutar la extracción del reporte de log de edición de costos de obra, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Eventos Históricos:** Deben existir registros de reajuste o actualización de montos en la tabla histórica de auditoría de costos de obra.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte analítico corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y control presupuestal de obras.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de la ejecución y justificación de costos en terreno.
- **Validador PQT [Perfil ID: 51]:** Evaluador de partidas paquetizadas y verificación de cumplimiento técnico y económico.
- **Gestor VR [Perfil ID: 78]:** Gestor de vales de reserva de materiales asignados a proyectos.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras sujetas a valorización y control de costos de Mano de Obra y Materiales se estructuran bajo las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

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
2. **Paso 2 (Disparo de Generación del Reporte):** En la sección de reportes operativos de auditoría, el usuario pulsa sobre la opción o enlace de descarga directa del **Reporte Log Edición Costos Obra** configurado hacia el endpoint `/generar_log_editCostosObra`.
3. **Paso 3 (Extracción de Historial en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos transaccional y ejecuta la consulta de auditoría histórica en la tabla `log_edit_monto_obra` cruzada con la tabla `usuario`.
4. **Paso 4 (Registro en Bitácora de Auditoría):** El sistema registra el evento de extracción en la traza de auditoría del sistema mediante el método `logTrack('EXTRACTOR/LOG EDIT COSTOS OBRA.')`.
5. **Paso 5 (Ensamblado y Sanitización en Flujo de Salida):** Los registros recuperados son formateados dinámicamente en el flujo de salida (`php://output`), generando la cabecera estándar de 7 columnas y traduciendo los textos a formato limpio delimitado por tabulaciones (`\t`).
6. **Paso 6 (Descarga Inmediata del Archivo en Navegador):** Se remite la respuesta HTTP con cabecera binaria `application/octet-stream` y nombre de archivo `log_edicion_montos.csv`, iniciando la descarga directa en la estación del usuario sin almacenamiento en disco servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse eventos de edición de costos en el repositorio histórico, el servicio genera el archivo plano conteniendo únicamente la cabecera canónica de 7 columnas o notifica la ausencia de datos según corresponda.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Auditoría de Costos "]
        A["Operador Solicita Descarga de Log de Edición de Costos"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos Históricos "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Historial de Edición de Costos y Nombres de Usuario"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Registros de Edición Disponibles?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 7 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Registrar Evento de Extracción en Bitácora de Auditoría"]
        H --> I["Transmitir Archivo log_edicion_montos.csv al Terminal del Operador"]
        I --> J["Operación de Descarga Finalizada con Éxito"]
        E -- "No: Sin Modificaciones" --> K["Descargar Archivo con Cabeceras Estándar de Control"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Supervisor de Costos
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant FlujoSalida as Flujo Binario de Descarga

    Operador->>Consola: Seleccionar opción Descarga Log Edit. Costos Obra
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/generar_log_editCostosObra)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar historial de modificaciones en log_edit_monto_obra y usuario
    alt Consulta retorna eventos de edición de costos
        Repositorio-->>Orquestador: Retornar lista de registros históricos con costos anteriores y nuevos
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 7 columnas canónicas
        loop Por cada modificación histórica de costos
            Orquestador->>FlujoSalida: Escribir fila formateada (Itemplan, Usuario, Fecha, Costos MO/MAT) con tabulador
        end
        Orquestador->>Orquestador: Registrar evento en bitácora de auditoría transaccional
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (log_edicion_montos.csv)
        Consola-->>Operador: Proveer descarga directa del archivo en el navegador
    else Consulta sin modificaciones registradas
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
| `enlace_log_edit_costos` | Enlace / Botón de Acción | Fila de Reportes Operativos en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_log_costos` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/generar_log_editCostosObra` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 7 Columnas del Archivo Generado
El archivo generado contiene exactamente las 7 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código identificador de obra (`lg.itemplan`) | Texto (13 dígitos) | Identificador único estandarizado del plan de obra de Red Fija. |
| 2 | `USUARIO` | Nombre del usuario responsable (`u.nombre`) | Texto | Denominación completa del operador o supervisor que efectuó la edición del monto. |
| 3 | `FECHA REGISTRO` | Marca temporal de la modificación (`lg.fecha_registro`) | Timestamp | Fecha y hora exacta en la que se perpetró el ajuste de valorización económica. |
| 4 | `COSTO MO ANTES DE EDICION` | Costo previo de Mano de Obra (`lg.costo_mo_actual`) | Numérico Decimal | Importe económico de Mano de Obra vigente con anterioridad a la modificación. |
| 5 | `COSTO MAT ANTES DE EDICION` | Costo previo de Materiales (`lg.costo_mat_actual`) | Numérico Decimal | Importe económico de Materiales vigente con anterioridad a la modificación. |
| 6 | `COSTO MO NUEVO` | Costo actualizado de Mano de Obra (`lg.costo_mo_nuevo`) | Numérico Decimal | Nuevo importe económico autorizado asignado a la Mano de Obra de la obra. |
| 7 | `COSTO MAT NUEVO` | Costo actualizado de Materiales (`lg.costo_mat_nuevo`) | Numérico Decimal | Nuevo importe económico autorizado asignado a los Materiales de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin eventos de edición de costos | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de modificaciones de costos de obra." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda modificación de valorizaciones económicas y registro de auditoría de costos se vincula obligatoriamente a obras que cuenten con codificación oficial de Itemplan de 13 dígitos y estados operativos consistentes.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** La información histórica de variaciones en costos de Mano de Obra y Materiales constituye insumo mandatorio para el control presupuestal, la conciliación frente a solicitudes de órdenes de compra (OC) y la auditoría de sobrecostos en plataformas ERP corporativas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Log de Edición de Costos de Obra [HU-FIJ-070]
* **Propósito Operativo:** Brindar a los auditores, jefaturas de despliegue y controladores de gestión un mecanismo consolidado para descargar el historial completo de variaciones de costos de Mano de Obra y Materiales registradas en obras de Red Fija.
* **Criterios de Entrada:** Invocación del endpoint `/generar_log_editCostosObra` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y las facultades del operador.
  2. Consultar el repositorio central consolidando los eventos de la tabla de auditoría `log_edit_monto_obra` cruzados con el maestro de usuarios `usuario`.
  3. Recuperar las 7 variables analíticas de auditoría: Itemplan, Nombre del Usuario, Fecha de Registro, Costo MO Actual, Costo MAT Actual, Costo MO Nuevo y Costo MAT Nuevo.
  4. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="log_edicion_montos.csv"`).
  5. Escribir en el flujo de salida la cabecera canónica de 7 columnas separadas por tabulador (`\t`).
  6. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  7. Registrar el evento en la traza transaccional mediante `logTrack('EXTRACTOR/LOG EDIT COSTOS OBRA.')`.
  8. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `log_edicion_montos.csv` en la estación de trabajo del operador, garantizando auditoría inmediata de las variaciones presupuestales de las obras.
* 📌 *Traza Legacy de Verificación:* Endpoint `/generar_log_editCostosObra` asociado al método `generar_log_editCostosObra` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getLogEditCostosObra()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Auditoría Financiera y Control de Sobrecostos:** Verificación y trazabilidad de los motivos y responsables detrás de los incrementos o reajustes en valorizaciones de obra.
- **Conciliación con Órdenes de Compra (OC):** Cotejo frente a los montos comprometidos en certificaciones presupuestales y órdenes de compra emitidas hacia contratistas.
- **Gobernanza y Cumplimiento de Procedimientos:** Identificación de patrones atípicos de edición manual de montos para prevenir desviaciones normativas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Log de Costos (Happy Path)
* **Dado que** un Gestor de Obra o Administrador cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** eventos de modificación de costos registrados en el repositorio histórico,
* **Cuando** el usuario pulsa sobre la opción de descarga correspondiente al endpoint `/generar_log_editCostosObra`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 7 columnas canónicas (`ITEMPLAN`, `USUARIO`, `FECHA REGISTRO`, `COSTO MO ANTES DE EDICION`, `COSTO MAT ANTES DE EDICION`, `COSTO MO NUEVO`, `COSTO MAT NUEVO`),
* **Y el archivo** se descarga en el navegador con el nombre `log_edicion_montos.csv` conteniendo los registros delimitados por tabulaciones (`\t`),
* **Y se registra** el evento de extracción en la bitácora transaccional del sistema.

#### Escenario 2: Notificación Operativa ante Inexistencia de Modificaciones Registradas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen eventos de edición de costos de obra,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 7 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
