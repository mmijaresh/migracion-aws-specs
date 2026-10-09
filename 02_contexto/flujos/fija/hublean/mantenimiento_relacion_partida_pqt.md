---



flow_id: "FLUJO-HUB-013"



domain: "fija"



subdomain: "hublean"



status: "IN_REVIEW"



module: "Mantenimiento"



title: "Mantenimiento Relación por Partida Pqt"



route: "RelacionXPartidaPqt/main"



applicable_business_rules:



  - RN-FIJ-019



  - RN-GLO-003



participants:



  - "Gestor de Homologación de Partidas"



  - "Sistema PlanObra HubLean"



parent_flow: null



child_flows: []







child_stories:



  - "HU-FIJ-086"







permission_db_id: 441



fg_modulo: 3



---







# Especificación de Flujo de Proceso: Mantenimiento Relación por Partida Pqt







## 1. Objetivo y Alcance







### 1.1 Objetivo



Gestión, homologación y control operacional de la relación entre partidas de mano de obra y los paquetes de mantenimiento por proyecto y subproyecto. El proceso parametriza la asignación de partidas a paquetes de actividades, garantizando la correcta homologación tarifaria y la valorización automatizada de proyectos paquetizados.







### 1.2 Alcance



Aplica a la consulta, vinculación en cascada, actualización y desvinculación o inactivación de partidas por paquete de subproyecto desde la consola `RelacionXPartidaPqt/main`, abarcando la validación de combinatoria, selección de catálogos y trazabilidad operacional.







### 1.3 Actores y Permisos RACI







| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Gestor de Homologación de Partidas** | Responsable (R) / Aprobador (A) | Selecciona el proyecto, subproyecto y paquete de actividad, asigna la partida de mano de obra e inicia la vinculación. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta la matriz de relaciones de partidas paquetizadas para la validación y liquidación de obras O&M. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida las restricciones de combinatoria única por subproyecto y paquete, actualizando la matriz de homologación. |







> 🔒 **Control de Acceso (SSOT):** Requiere **Permiso DB 441: Mantenimiento Relacion por Partida Pqt** (Roles Autorizados: `ADMINISTRADOR`, `PRESUPUESTO`, `GESTOR PRESUPUESTAL`).







---







## 2. Diagrama de Flujo del Proceso







### 2.1 Flujo Operativo de Vinculación Partida Paquetizada (PQT)



```mermaid



flowchart TD



    A["🟢 Inicio: Consola de Relación Partida Paquetizada (RelacionXPartidaPqt/main)"] --> B["Consultar Matriz de Partidas Vinculadas a Paquetes por Subproyecto"]



    B --> C{"¿Qué Operación Desea Realizar el Usuario?"}



    



    C -- "Vincular Partida a Paquete PQT" --> D1["Desplegar Modal de Homologación Partida PQT (#mdlRelacionXPartidaPQT)"]



    C -- "Modificar o Inactivar Relación" --> D2["Seleccionar Partida en Grilla y Modificar Parámetros de Homologación"]



    C -- "Retirar Vinculación PQT" --> D3["Confirmar Desvinculación de Partida Paquetizada"]



    



    D1 --> E1["Seleccionar Proyecto (selectProyecto) y Cargar Subproyectos en Cascadas"]



    E1 --> E2["Seleccionar Subproyecto (selectSubproyecto) y Paquete de Actividad (txtIdActividad)"]



    



    E2 --> F1["Ejecutar Guardado de Relación Paquetizada (#btnSaveRelacionXPartidaPQT)"]



    



    F1 --> G1{"¿Se Seleccionaron Proyecto, Subproyecto y Partida Obligatorios?"}



    G1 -- "No" --> H1["🔴 Notificación: Seleccione proyecto, subproyecto, paquete de actividad y partida válidos"]



    G1 -- "Sí" --> G2{"¿La Partida ya Cuenta con esta Combinatoria en el Subproyecto?"}



    



    G2 -- "Sí (Combinatoria Existente)" --> H2["🔴 Notificación: La partida seleccionada ya se encuentra vinculada a este paquete de mantenimiento"]



    G2 -- "No (Válido)" --> H3["Registrar Asociación Partida-Paquete PQT en Catálogo Maestro"]



    



    H3 --> I1["🟢 Notificación: Relación de Partida Paquetizada guardada exitosamente"]



    I1 --> J1["Actualizar Consola Principal de Relaciones Partida PQT"]



    



    D2 --> K1["Actualizar Estado a INACTIVO o Modificar Parámetros en Catálogo Maestro"]



    K1 --> I2["🟢 Notificación: Estado de la Relación Partida Paquetizada actualizado"]



    



    D3 --> L1["🟢 Retiro de Vinculación Partida Paquetizada Confirmado"]



```







---







## 3. Matriz de Componentes UI, Datos y Reglas de Negocio







### 3.1 Componentes de Interfaz y Selectores de Pantalla







| Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectProyecto` | Selector Desplegable | Proyecto | Filtra y delimita los proyectos macro pertenecientes a Fija o +Despliegue. |
| `selectSubproyecto` | Selector Desplegable | Subproyecto | Delimita el subproyecto de mantenimiento al que pertenece el paquete tarifario. |
| `txtIdActividad` | Selector Desplegable | Actividad Paquete | Selecciona el paquete o grupo de actividad de mantenimiento específico. |
| `btnSaveRelacionXPartidaPQT` | Botón de Acción | Guardar Relación PQT | Ejecuta el guardado de la vinculación previa validación de combinatoria única. |
| `tblRelacionXPartidaPQT` | Tabla de Control | Matriz Partida PQT | Muestra el inventario consolidado de partidas vinculadas a paquetes por subproyecto. |
| `mdlRelacionXPartidaPQT` | Ventana Modal | Homologación Partida PQT | Formulario emergente para seleccionar los catálogos y asociar la partida al paquete. |







### 3.2 Campos y Datos de Negocio (Matriz de Control)







| Campo de Negocio | Etiqueta en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `proyecto` | PROYECTO | Texto | Nombre del proyecto macro al que pertenece la regla. |
| `subproyecto` | SUBPROYECTO | Texto | Nombre del subproyecto de mantenimiento asignado. |
| `codigo_partida` | CÓDIGO PARTIDA | Alfanumérico | Identificador único de la partida de mano de obra homologada. |
| `descripcion_partida` | PARTIDA | Texto | Detalle descriptivo y alcance técnico de la partida. |
| `estado` | ESTADO | Texto | Estado operacional de la relación (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | Controles | Botones operacionales para `Editar` o `Inactivar` la vinculación. |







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
| `RN-FIJ-019` | Unicidad de Partida por Paquete | Una partida de mano de obra no puede tener múltiples vinculaciones activas en el mismo paquete de mantenimiento de un subproyecto. | REGISTRO NUEVO | ASIGNADO |
| `RN-GLO-003` | Auditoría de Cambios Tarifarios | Todo cambio en la vinculación de partidas paquetizadas genera un evento de trazabilidad auditado. | ACTIVO | INACTIVO / MODIFICADO |







---







## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Parametrización del Módulo
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de consulta y parametrización del módulo dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `Consulta y Parametrización del Módulo` en el controlador backend.

#### Capacidad 2: Procesamiento Transaccional y Persistencia
* **Propósito Operativo:** Permitir la ejecución funcional de la capacidad de procesamiento transaccional y persistencia dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de permisos RBAC asignados y reglas de consistencia de negocio backend.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico en la consola.
* 📌 *Traza Legacy de Verificación:* Método `Procesamiento Transaccional y Persistencia` en el controlador backend.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
