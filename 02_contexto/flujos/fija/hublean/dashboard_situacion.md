---



flow_id: "FLUJO-HUB-002"



name: "Flujo Oficial de Dashboard Control de Obras"



domain: "fija"



application: "Plan Obra 2.0 / HubLean"



version: "1.2.0"



status: "IN_REVIEW"



jira_metadata:



  parent_epic: "HL-133"



  child_stories:



    - "HU-FIJ-078"



  antecessor_stories: []



  successor_stories: []



legacy_trace:



  route: "getDashBoardSituacion"



  permission_db_id: 410



  controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"



target_architecture:



  frontend: "Angular 18+ (LTS)"



  backend: "Genesis / Spring Boot 3 (Java 21+)"



applicable_business_rules:



  - "RN-GLO-002"



  - "RN-FIJ-003"



  - "RN-FIJ-004"



---







# Flujo Oficial de Dashboard Control de Obras (`getDashBoardSituacion`)







> **Identificador del Flujo:** `FLUJO-HUB-002`  



> **Dominio de Negocio:** `fija` (Red Fija / HubLean Presupuestal)  



> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  



> **Cobertura de Historias de Usuario:** `HU-FIJ-078`  



> **Reglas de Negocio Asociadas:** `RN-GLO-002`, `RN-FIJ-003`, `RN-FIJ-004`







---







## 1. Objetivo y Alcance







### 1.1 Objetivo



Gestión, supervisión y control operacional del módulo Dashboard Control de Obras (`getDashBoardSituacion`). Proporcionar visibilidad ejecutiva en tiempo real sobre el estado financiero y físico de los proyectos de inversión y mantenimiento (Capex/Opex) para Red Fija y Red Móvil (+Despliegue), permitiendo segmentación multicriterio por Contrata (EECC), Promotor, Tipo de Presupuesto, Estado de Expedientes y Obras en Quiebre Operativo.







### 1.2 Alcance



Aplica a los procesos analíticos y de gestión presupuestal del módulo HubLean Presupuestal. Comprende desde la consulta consolidada de indicadores en la interfaz gráfica (`v_dashboard_situacion.php`) hasta el filtrado multicriterio, la sincronización de reportes de aglomerados de obra y la exportación de matrices detalladas en formato de hoja de cálculo CSV/XLSX procesadas por el controlador `C_dashboard_situacion.php`.







### 1.3 Actores y Permisos RACI







| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Jefe de Despliegue / Gerente de Obras** | Responsable (R) / Aprobador (A) | Opera la consola analítica, aplica filtros de segmentación de obras, analiza quiebres y exporta reportes de situación. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita los quiebres operativos registrados, evalúa el avance por contratista y valida la consistencia de datos de gestión. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las consultas en base de datos, compila indicadores aglomerados y genera archivos de descarga en segundo plano. |







---







## 2. Diagrama de Flujo del Proceso







### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)







```mermaid



flowchart TD



    A["🟢 Inicio: Acceso a Dashboard Control De Obras"] --> B["Cargar Consola Analítica y Pestañas Principales"]



    B --> C{"¿Selección de Pestaña Operativa?"}



    



    C -- "Pestaña SITUACION DE OBRAS" --> D1["Desplegar Opciones de Red Fija y Red +Despliegue"]



    C -- "Pestaña OBRAS CON QUIEBRE" --> D2["Desplegar Análisis de Obras Detenidas por Quiebre"]



    



    D1 --> E{"¿Panel de Acordeón Seleccionado?"}



    D2 --> E



    



    E -- "SITUACION FIJA" --> F1["Cargar Matriz de Situación por EECC / Promotor Red Fija"]



    E -- "SITUACION +DESPLIEGUE" --> F2["Cargar Matriz de Situación Red Móvil"]



    E -- "QUIEBRES FIJA" --> F3["Cargar Matriz de Quiebres Red Fija"]



    E -- "QUIEBRES +DESPLIEGUE" --> F4["Cargar Matriz de Quiebres Red Móvil"]



    



    F1 --> G{"¿Acción Requerida por el Usuario?"}



    F2 --> G



    F3 --> G



    F4 --> G



    



    G -- "Activar Filtro Avanzado" --> H1["Abrir Modal de Filtrado Multicriterio"]



    G -- "Exportar Detalle CSV / XLSX" --> H2["Exportar Matriz Consolidada de Obras (Detalle CSV / XLSX)"]



    G -- "Sincronizar Reporte" --> H3["Ejecutar Sincronización Masiva de Aglomerado de Obras"]



    



    H1 --> I1["Aplicar Filtros por Gerencia, EECC, Presupuesto, OC u Obra"]



    I1 --> J1["Refrescar Matriz Analítica en Consola"]



    H2 --> J2["Descarga Completada Conforme"]



    H3 --> J3["Actualización Masiva Concluida Exitosamente"]



    



    J1 --> K["🟢 Fin de Consulta y Análisis Operativo"]



    J2 --> K



    J3 --> K



```







### 2.2 Diagrama de Secuencia E2E (SequenceDiagram Nativo Mermaid)







```mermaid



sequenceDiagram



    autonumber



    actor Usuario as Jefe de Despliegue



    participant Vista as Interfaz Consola Dashboard



    participant Modal as Modal de Filtrado



    participant Controlador as Controlador Dashboard Situación



    participant Modelo as Servicio de Datos Presupuestal



    participant BD as Base de Datos SIS-EGO







    Usuario->>Vista: Ingresa a opción Dashboard Control de Obras



    Vista->>Controlador: Solicita inicialización de consola (Permiso 410)



    Controlador->>Modelo: Carga catálogos de Gerencias, EECC y Promotores



    Modelo->>BD: Consulta registros activos de maestros



    BD-->>Modelo: Retorna listas parametrizadas



    Modelo-->>Controlador: Retorna datos de configuración



    Controlador-->>Vista: Renderiza vista base con pestañas y acordeones







    Usuario->>Vista: Hace clic en botón flotante / opción de Filtrar



    Vista->>Modal: Despliega modal de filtrado según pestaña activa



    Usuario->>Modal: Selecciona Gerencias, EECC, Tipo Presupuesto y Acepta



    Modal->>Controlador: Envía parámetros de segmentación seleccionados



    Controlador->>Modelo: Consulta matriz aglomerada de situación / quiebres



    Modelo->>BD: Ejecuta vistas analíticas de obras y solicitudes OC



    BD-->>Modelo: Retorna matriz resumida y montos valorizados



    Modelo-->>Controlador: Retorna estructura compilada de reporte



    Controlador-->>Vista: Inyecta HTML de tabla resumida y notifica éxito







    opt Exportación de Detalle



        Usuario->>Vista: Solicita descarga de Detalle CSV / XLSX



        Vista->>Controlador: Envía consulta de detalle con filtros vigentes



        Controlador->>Modelo: Extrae registro detallado por obra (Items)



        Modelo->>BD: Recupera historial completo de obras y expedientes



        BD-->>Modelo: Retorna filas de detalle operacional



        Modelo-->>Controlador: Compila libro de trabajo de exportación



        Controlador-->>Vista: Entrega enlace de descarga de archivo generado



    end



```







---







## 3. Matriz de Componentes UI, Datos y Reglas de Negocio







### 3.1 Componentes de Interfaz y Selectores de Pantalla







| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#situacionobra-tab` | Pestaña Nav-Tab | SITUACION DE OBRAS | Activa el grupo de visualización de obras agrupadas por estado de avance y ejecución física. |
| `#obraquiebre-tab` | Pestaña Nav-Tab | OBRAS CON QUIEBRE | Activa el grupo de análisis especializado de obras paralizadas o con impedimento operativo. |
| `#collapseOne` | Panel Acordeón | SITUACION FIJA | Muestra la matriz condensada de obras de Red Fija clasificadas por EECC o Promotor (`data-origen=1`). |
| `#collapseTwo` | Panel Acordeón | SITUACION +DESPLIEGUE | Muestra la matriz condensada de obras Móvil / +Despliegue (`data-origen=2`). |
| `#collapseThree` | Panel Acordeón | QUIEBRES FIJA | Despliega la matriz de quiebres categorizados para Red Fija (`data-origen=3`). |
| `#collapseFour` | Panel Acordeón | QUIEBRES +DESPLIEGUE | Despliega la matriz de quiebres categorizados para Red +Despliegue (`data-origen=4`). |
| `#mdlFiltrar` | Formulario Modal | FILTRAR REPORTE | Ventana modal dinámica para seleccionar parámetros de filtrado específicos por hoja activa. |
| `#cmbGerencia` | Desplegable Múltiple | Gerencia | Permite segmentar obras por las Gerencias operativas seleccionadas. |
| `grupoRadioTipoFiltro` | Botones Radio | Proveedor / Promotor / Rango | Define el eje de agrupación de columnas (por Contrata EECC, Promotor o Rango de Días). |
| `#cmbEECC` | Desplegable Múltiple | Proveedor | Selecciona las Empresas Colaboradoras (contratas externas) a incluir en la consulta. |
| `#cmbPromotor` | Desplegable Múltiple | Promotor | Filtra los proyectos según el promotor o unidad gestora asignada. |
| `#cmbTipoPresupuesto` | Desplegable Múltiple | Tipo de Presupuesto | Permite aislar obras financiadas por `CAPEX` o por `OPEX`. |
| `#cmbTipoOC` | Desplegable Múltiple | Tiene OC? | Permite filtrar obras que cuentan con Orden de Compra registrada (`SI` / `NO`). |
| `#cmbTipoObra` | Desplegable Múltiple | Seleccione Tipo de Obra | Segmenta entre obras atómicas de Red Fija (`FIJA`) y Macroproyectos (`IP MADRE`). |
| `#cmbTipoSolicitud` | Desplegable Múltiple | Tipo de Solicitud | Filtra quiebres por estado de tramitación OC (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION OC`). |
| `#btnDetalleSituacionFija` | Botón Acción | Detalle CSV / Detalle XLSX | Desencadena la generación y descarga de la matriz extendida de obras Red Fija. |
| `sincronizarReporteSituacion` | Botón Acción | Sincronizar Reporte | Ejecuta la actualización en lote de la tabla aglomerada de situación (exclusivo usuarios autorizados). |







### 3.2 Campos y Datos de Negocio (Matrices de Control en Pantalla)







| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `situacion` | SITUACION | Texto | Agrupación analítica de la etapa (ej. 1. DISEÑO, 2. LICENCIA, 9. CERTIFICADO). |
| `estado_expediente` | ESTADO EXPEDIENTE | Texto | Estado del expediente documental o trámite de aprobación asociado a la obra. |
| `quiebres` | QUIEBRES | Texto | Código o descripción del motivo de quiebre que paraliza la obra (si aplica). |
| `estado_firma` | ESTADO FIRMA | Texto | Indicador de aprobación digital de la solicitud o acta de la obra. |
| `CANT_[EECC]` | CANT | Entero | Número total de obras contabilizadas para la Contrata especificada. |
| `[EECC]` | COSTO | Moneda (S/) | Valorización acumulada en Soles de las obras ejecutadas por la Contrata. |
| `TOTAL_CANT_GENERAL` | CANT (TOTAL) | Entero | Sumatoria global de obras activas en la fila de situación. |
| `TOTAL_GENERAL` | COSTO (TOTAL) | Moneda (S/) | Sumatoria global del importe financiero de las obras en la fila. |







### 3.3 Estructura Estandarizada de Campos Exportados (Matriz Detalle CSV / XLSX)







| N° | Campo Exportado | Descripción de Negocio | Tipo de Dato | Ejemplo de Registro |
|:---:|:---|:---|:---:|:---|
| 1 | `faseDesc` | Fase del proyecto o ejercicio presupuestal | Texto | `FASE 2025` |
| 2 | `tipoPlantaDesc` | Clasificación de la planta (Interna/Externa) | Texto | `PLANTA EXTERNA` |
| 3 | `promotor` | Unidad promotora o gestora asignada | Texto | `PLANIFICACION` |
| 4 | `gerenciaDesc` | Gerencia operacional responsable | Texto | `GERENCIA DESPLIEGUE` |
| 5 | `capa` | Capa técnica del proyecto de red | Texto | `ACCESO FTTH` |
| 6 | `usuario_gestor` | Nombre del usuario creador/gestor | Texto | `CARLOS GOMEZ` |
| 7 | `paquetizado` | Indica si pertenece a paquete de obras | Texto | `SI` / `NO` |
| 8 | `uip` | Factor o cantidad planificada UIP | Decimal | `1.00` |
| 9 | `territorio` | Zonal o división territorial asignada | Texto | `LIMA METROPOLITANA` |
| 10 | `tipo_presupuesto` | Naturaleza financiera del presupuesto | Texto | `CAPEX` / `OPEX` |
| 11 | `fecha_creacion_fmt` | Fecha y hora de registro de la obra | Timestamp | `15/01/2026 10:30:00` |
| 12 | `itemplan` | Código identificador único del Itemplan | Alfanumérico | `FI-10-25001234` |
| 13 | `itemplan_m` | Identificador del Itemplan Madre (si aplica) | Alfanumérico | `FI-00-25000001` |
| 14 | `situacion` | Clasificación de situación actual | Texto | `3. EN EJECUCION` |
| 15 | `estadoPlanDesc` | Estado en la máquina de estados del plan | Texto | `EN OBRA` |
| 16 | `sub_estado_trunco` | Sub-estado si la obra fue cancelada/trunca | Texto | `OBRA CANCELADA` |
| 17 | `estado_expediente` | Condición del expediente documental | Texto | `EN REVISION` |
| 18 | `codigo_solicitud` | Código de Solicitud de Orden de Compra | Alfanumérico | `SOL-OC-2026-991` |
| 19 | `tipo_solicitud` | Tipo de trámite ante sistema comercial | Texto | `CREACION OC` |
| 20 | `estado_solicitud` | Estado del trámite de Orden de Compra | Texto | `ATENDIDO` |
| 21 | `proyectoDesc` | Nombre del Proyecto matriz | Texto | `AMPLIACION COBER FTTH` |
| 22 | `subProyectoDesc` | Subproyecto o modalidad específica | Texto | `FTTH BUCLING` |
| 23 | `contratoMarco` | Número de Contrato Marco asociado | Texto | `CM-2024-8891` |
| 24 | `empresaColabDesc` | Nombre de la Empresa Colaboradora | Texto | `COMFICA PERU S.A.` |
| 25 | `orden_compra_solicitud` | Número de Orden de Compra expedida | Alfanumérico | `4500123456` |
| 26 | `nombreProyecto` | Título del proyecto u obra | Texto | `DESPLIEGUE FO SUR LIMA` |
| 27 | `indicador` | Código de enlace SISEGO / Solicitud | Alfanumérico | `SIS-2025-7712` |
| 28 | `costo_inicial` | Importe original aprobado para la obra | Moneda (S/) | `25400.00` |
| 29 | `costo_solicitud` | Importe solicitado en Orden de Compra | Moneda (S/) | `25400.00` |
| 30 | `motivoQuiebre` | Causa detallada de quiebre o bloqueo | Texto | `PERMISO MUNICIPAL PENDIENTE` |
| 31 | `dias_quiebre` | Días acumulados en estado de quiebre | Entero | `14` |
| 32 | `rango_quiebre` | Rango de antigüedad del quiebre | Texto | `06 a 15 DIAS` |
| 33 | `costo_po_validado` | Importe acumulado de PO MO validado | Moneda (S/) | `18250.50` |
| 34 | `clase_ip` | Clasificación de la red | Texto | `FIJA` |







### 3.4 Contenedores y Alertas Operativas







| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `Notificación de Advertencia` | Cuadro de Mensaje Modal | Debe abrir la hoja que desea visualizar | Se activa si el usuario intenta filtrar sin desplegar previamente un acordeón de consulta. |
| `Notificación de Tipo Filtro` | Cuadro de Mensaje Modal | Debe seleccionar un tipo de filtro | Se activa cuando no se define el eje de agrupación (Proveedor, Promotor o Rango). |
| `Notificación de Sesión Expirada` | Alerta de Autenticación | Su sesion ha expirado, ingrese nuevamente!! | Notifica la pérdida de credenciales y redirige a la pantalla de autenticación. |
| `Notificación de Confirmación` | Mensaje Flotante de Éxito | Exitoso! Sincronización realizada correctamente | Informa el término de la recarga masiva de aglomerados de obras. |







### 3.5 Escenarios de Excepción y Flujos Alternativos







| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-SIT-001` | Intento de filtrado en pestaña de Situación usando el filtro de Rangos. | Bloquear la consulta indicando que el filtro de Rango es exclusivo para Quiebres. | `"Debe seleccionar un tipo de filtro"` |
| `ESC-SIT-002` | Contrata externa intenta consultar obras de otra contrata no asignada. | Restringir el combo de EECC únicamente al proveedor del usuario logueado. | `"Filtro restringido por perfil"` |
| `ESC-SIT-003` | Invocación del servicio de sincronización masiva por usuario no autorizado. | Impedir la ejecución y registrar el intento en auditoría de seguridad. | `"Acceso no autorizado"` |







---







## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sin Permiso DB | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a pantalla de autenticación | Redirección automática a Login (`redirect('login')`) |
| Parámetros o filtros de formulario requeridos ausentes | `MSG-FIJ-002` | `Validation JS / Bad Request` | Operaciones / Certificación | Bloqueo preventivo en interfaz y alerta al usuario | "Debe seleccionar los criterios de búsqueda requeridos" |
| Error o interrupción por expiración de sesión | `MSG-FIJ-003` | `Session Expired` | Autenticación / Seguridad | Interrupción transaccional y recarga de página | "Se cerró la sesión, vuelva a cargar la página" |

## 5. Reglas de Negocio y Transiciones Vinculadas







| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-003` | Control de Acceso por Perfil y EECC | Restringe la consulta de obras al ámbito territorial y de contrata asignado en el perfil del usuario. | En Solicitud | Validado |
| `RN-FIJ-004` | Integridad de Asignación CAPEX / OPEX | Clasifica el tipo de presupuesto de la obra según el flag de subproyecto (`flg_opex`) y número de material. | Registrado | Clasificado |
| `RN-GLO-002` | Trazabilidad y Registro de Auditoría | Registra la marca de tiempo, usuario gestor e identificadores de obra en todas las consultas y descargas. | Procesando | Auditado |







---







## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Inicialización y Control de Acceso a la Consola Analítica
* **Propósito Operativo:** Habilitar la consola ejecutiva de control presupuestal para la supervisión global de obras, validando las credenciales activas del usuario y configurando los parámetros de visibilidad territorial y corporativa según su perfil operativo (`Permiso DB 410`).
* **Criterios de Entrada (Filtros / Datos):** Identificador de usuario en sesión, perfil de seguridad RBAC y código de contrata asignada.
* **Lógica de Decisión y Reglas de Negocio:** - **Validación Bloqueante de Sesión:** Verifica si la sesión del usuario está activa (`idPersonaSession`). Si la sesión expiró o no existe, invalida la navegación y notifica al operador.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Consolidación Analítica y Segmentación Multicriterio de Obras
* **Propósito Operativo:** Ejecutar la consulta condensada de indicadores físicos y financieros de obras para Red Fija y Red Móvil (+Despliegue), permitiendo aislar el volumen de inversión y quiebres operativos mediante parámetros multicriterio seleccionados en el modal de control.
* **Criterios de Entrada (Filtros / Datos):** Parámetros de segmentación seleccionados en el modal: Gerencia, Proveedor (EECC), Promotor, Tipo de Presupuesto (CAPEX/OPEX), Condición de Orden de Compra (`SI`/`NO`), Tipo de Obra (`FIJA`/`IP MADRE`) y Tipo de Solicitud OC.
* **Lógica de Decisión y Reglas de Negocio:** - **Segregación Operativa de Acordeones:** `SITUACION FIJA` (`origen=1`), `SITUACION +DESPLIEGUE` (`origen=2`), `QUIEBRES FIJA` (`origen=3`), `QUIEBRES +DESPLIEGUE` (`origen=4`).
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Generación y Extracción de Matriz Detallada de Auditoría Operacional (Libro Excel XLSX)
* **Propósito Operativo:** Extraer la totalidad de registros individuales de obras que componen el aglomerado analítico en un libro de trabajo en formato Excel (`.xlsx`), proporcionando el nivel de detalle atómico necesario para auditorías financieras, conciliaciones con contratistas y revisiones de expediente.
* **Criterios de Entrada (Filtros / Datos):** Filtros vigentes codificados de Gerencia, EECC, Presupuesto, Promotor, Tipo Obra y Motivo de Quiebre.
* **Lógica de Decisión y Reglas de Negocio:** - **Aplicación Rigurosa de Filtros Vigentes:** La extracción respeta exactamente los parámetros de segmentación activos en la consola al momento del clic.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 4: Extracción Masiva de Matriz Plana Operacional (Formato Ligero CSV)
* **Propósito Operativo:** Exportar la matriz atómica de obras en un archivo plano de texto con valores separados por comas (`.csv`), diseñado específicamente para la ingesta de alto rendimiento en sistemas analíticos corporativos (Power BI, Tableau, Python/Pandas) o automatizaciones RPA. Esta modalidad elimina la sobrecarga de formateo binario de Excel, permitiendo procesar volúmenes masivos de datos sin latencia.
* **Criterios de Entrada (Filtros / Datos):** Parámetros de consulta vigentes en consola (Gerencia, EECC, Presupuesto CAPEX/OPEX, Promotor, Tipo de Obra, Motivo de Quiebre).
* **Lógica de Decisión y Reglas de Negocio:** - **Formateo Estándar para Ingesta Automática:** Los montos financieros se estructuran como numéricos puros (sin símbolos de moneda `S/` ni separadores de miles `,`) para prevenir fallos en la importación de motores BI.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 5: Recálculo y Sincronización Masiva de Snapshots Analíticos de Obra
* **Propósito Operativo:** Ejecutar el proceso por lotes de consolidación masiva y refresco del snapshot analítico del negocio. Las tablas `tb_reporte_itemplan_capex` y `tb_reporte_situacion_obra` funcionan como estructuras temporales aglomeradas de alta velocidad. El recálculo extrae en tiempo real la foto consolidada de todas las obras activas, canceladas y truncas en el sistema, sincroniza el estado de las solicitudes de Órdenes de Compra (creación, edición, anulación), evalúa la vigencia de Contratos Marcos según reglas temporales, computa la antigüedad acumulada de quiebres y consolida las valorizaciones de PO Mano de Obra (MO).
* **Criterios de Entrada (Filtros / Datos):** Invocación de actualización desde la interfaz o comando asíncrono JS, credenciales de supervisor autorizado y catálogos de rangos de quiebre.
* **Lógica de Decisión y Reglas de Negocio:** - **Ejecución Restringida por Lista Blanca:** Proceso autorizado exclusivamente para el grupo de supervisores configurados (`usuariosSyncDashboard`). Intenta ejecutar sin credenciales autorizadas genera la excepción *"Acceso no autorizado"*.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
