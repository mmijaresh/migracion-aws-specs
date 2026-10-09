---



flow_id: "FLUJO-HUB-007"



domain: "fija"



subdomain: "hublean"



status: "IN_REVIEW"



module: "Dashboard"



title: "Importacion De Templates"



route: "registrar_presupuestal"



applicable_business_rules:



  - RN-FIJ-010



  - RN-GLO-006



participants:



  - "Administrador Presupuestal"



  - "Sistema PlanObra HubLean"



parent_flow: null



child_flows: []







child_stories:



  - "HU-FIJ-082"







permission_db_id: 394



fg_modulo: 3



---







# Especificación de Flujo de Proceso: Importacion De Templates







## 1. Objetivo y Alcance







### 1.1 Objetivo



Gestión y control operacional del módulo Importacion De Templates (`registrar_presupuestal`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.







### 1.2 Alcance



Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_hublean_presupuestal_registrar.php` hasta la ejecución de transacciones en el controlador `C_hublean_presupuestal_registrar.php`.







### 1.3 Actores y Permisos RACI







| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador Presupuestal** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |







---







## 2. Diagrama de Flujo del Proceso







### 2.1 Flujo Operativo de Importacion De Templates



```mermaid



flowchart TD



    A["🟢 Inicio: Consola de Importacion De Templates"] --> B["Carga Inicial de Grilla Consola"]



    B --> C{"¿Selección de Plantilla Excel a Ingestar?"}



    C -- "Filtrar por Criterios" --> D1["Aplicar Seleccionar Filtros Operativos en Consola"]



    C -- "Gestionar Parámetros" --> D2["Desplegar Formulario Modal de Edición en Formulario y Validar"]



    C -- "Exportar Reporte Excel" --> D3["Ejecutar Exportar Matriz Consolidada Excel Excel"]



    



    D1 --> E1["Actualizar Registros en Tabla UI en Consola"]



    D2 --> E2{"¿Parámetro Valido?"}



    E2 -- "No" --> F1["🔴 Notificar Campo Obligatorio Faltante en Consola"]



    E2 -- "Sí" --> F2["Persistir Registro en Base de Datos en Repositorio de BD"]



    D3 --> G["🟢 Descarga de Archivo Completada"]



    F2 --> H["🟢 Fin: Operación de Importacion De Templates Completada"]



```







## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)







### 3.1 Componentes de Interfaz y Selectores de Pantalla







| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `nav_filter_input` | Campo de Entrada | Ingreso de nav_filter_input | Permite ingresar o capturar información física requerida para el proceso. |
| `fileTable` | Campo de Entrada | Ingreso de fileTable | Permite ingresar o capturar información física requerida para el proceso. |
| `fileArchivo` | Campo de Entrada | Ingreso de fileArchivo | Permite ingresar o capturar información física requerida para el proceso. |
| `file1` | Campo de Entrada | Ingreso de file1 | Permite ingresar o capturar información física requerida para el proceso. |
| `file2` | Campo de Entrada | Ingreso de file2 | Permite ingresar o capturar información física requerida para el proceso. |
| `btnProcesarPresupuestal` | Botón de Acción | Acción btnProcesarPresupuestal | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnExportFormato` | Botón de Acción | Acción btnExportFormato | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `modal-shortcut` | Formulario Modal | Ventana Emergent `modal-shortcut` | Formulario emergente para registro, modificación o parametrización de datos. |







### 3.2 Campos y Datos de Negocio (Grilla de N Columnas Reales)







| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `id_registro` | ID / Código Correlativo | Alfanumérico | Identificador único del registro procesado. |







### 3.3 Contenedores y Alertas Operativas







| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `alert_confirm` | Notificación Notificación de Alerta | ¿Está seguro de procesar la solicitud? | Confirma la ejecución de transacciones operacionales. |
| `alert_success` | Alerta Toastr / Modal | Operación realizada con éxito | Notifica la culminación correcta del proceso. |
| `alert_error` | Notificación de Error | Inconsistencia en los datos ingresados | Informa sobre errores de validación o fallos de conexión. |







### 3.4 Escenarios de Excepción y Flujos Alternativos







| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-013` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-014` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |







---















### 8.1 Estructura de Campos Exportados (CSV / Excel)







| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |











## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sin Permiso DB | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a pantalla de autenticación | Redirección automática a Login (`redirect('login')`) |
| Parámetros o filtros de formulario requeridos ausentes | `MSG-FIJ-002` | `Validation JS / Bad Request` | Operaciones / Certificación | Bloqueo preventivo en interfaz y alerta al usuario | "Debe seleccionar los criterios de búsqueda requeridos" |
| Error o interrupción por expiración de sesión | `MSG-FIJ-003` | `Session Expired` | Autenticación / Seguridad | Interrupción transaccional y recarga de página | "Se cerró la sesión, vuelva a cargar la página" |

## 5. Reglas de Negocio y Transiciones Vinculadas







| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-010` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-006` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-006` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |







---







## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: index
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de index dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `index()` en el controlador backend.

#### Capacidad 2: reporteItemplanLMCM
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de reporteitemplanlmcm dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `reporteItemplanLMCM()` en el controlador backend.

#### Capacidad 3: exportarFormatoPresupuestal
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de exportarformatopresupuestal dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `exportarFormatoPresupuestal()` en el controlador backend.

#### Capacidad 4: procesarPresupuestal
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de procesarpresupuestal dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `procesarPresupuestal()` en el controlador backend.

#### Capacidad 5: makeHTMLTableSolicitudes
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de makehtmltablesolicitudes dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `makeHTMLTableSolicitudes($row_dimension, $objPHPExcel, $file)` en el controlador backend.

#### Capacidad 6: makeHTMLBodyTable
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de makehtmlbodytable dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `makeHTMLBodyTable($row_dimension, $objPHPExcel, $file)` en el controlador backend.

#### Capacidad 7: registrarSheeet2
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de registrarsheeet2 dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `registrarSheeet2()` en el controlador backend.

#### Capacidad 8: registrarPresupuestal
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de registrarpresupuestal dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `registrarPresupuestal()` en el controlador backend.

#### Capacidad 9: cargarExcelDashboardOc
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de cargarexceldashboardoc dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `cargarExcelDashboardOc()` en el controlador backend.

#### Capacidad 10: tablaResultado
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de tablaresultado dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `tablaResultado($arrayItemplans)` en el controlador backend.

#### Capacidad 11: cargarReporteJose
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de cargarreportejose dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `cargarReporteJose()` en el controlador backend.

#### Capacidad 12: tablaResultadoCargaJose
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de tablaresultadocargajose dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `tablaResultadoCargaJose()` en el controlador backend.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
