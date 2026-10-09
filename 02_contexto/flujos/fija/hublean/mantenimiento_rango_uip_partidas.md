---



flow_id: "FLUJO-HUB-012"



domain: "fija"



subdomain: "hublean"



status: "IN_REVIEW"



module: "Mantenimiento"



title: "Mantenimiento Rango UIP de Partidas"



route: "PartidaXRangoUip/main"



applicable_business_rules:



  - RN-FIJ-017



  - RN-FIJ-018



participants:



  - "Especialista en Costos y Partidas"



  - "Sistema PlanObra HubLean"



parent_flow: null



child_flows: []







child_stories:



  - "HU-FIJ-085"







permission_db_id: 442



fg_modulo: 3



---







# Especificación de Flujo de Proceso: Mantenimiento Rango UIP de Partidas







## 1. Objetivo y Alcance







### 1.1 Objetivo



Gestión, parametrización y control operacional de la vinculación entre el catálogo maestro de partidas de mano de obra y los rangos de Unidades de Importe de Partida (UIP). El proceso garantiza que las partidas de obra cuenten con topes y rangos de valuación vigentes para la liquidación tarifaria y control presupuestal de obras fijas.







### 1.2 Alcance



Aplica a la consulta, creación, actualización y eliminación de la relación Partida x Rango UIP desde la consola de mantenimiento `PartidaXRangoUip/main`, abarcando la validación de no duplicidad, selección de catálogos y auditoría de cambios.







### 1.3 Actores y Permisos RACI







| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Especialista en Costos y Partidas** | Responsable (R) / Aprobador (A) | Selecciona la partida y el rango UIP objetivo, valida límites y ejecuta el registro, edición o desvinculación. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta los rangos UIP asociados a cada partida para la validación y liquidación de valorizaciones de obra. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida las restricciones de unicidad, procesa las transacciones y actualiza el catálogo maestro de rangos por partida. |







> 🔒 **Control de Acceso (SSOT):** Requiere **Permiso DB 442: Mantenimiento Rango UIP de partidas** (Roles Autorizados: `ADMINISTRADOR`, `PRESUPUESTO`, `GESTOR PRESUPUESTAL`).







---







## 2. Diagrama de Flujo del Proceso







### 2.1 Flujo Operativo de Vinculación y Edición Partida x Rango UIP



```mermaid



flowchart TD



    A["🟢 Inicio: Acceso a Consola Rango UIP de Partidas (PartidaXRangoUip/main)"] --> B["Consultar Matriz de Partidas y Rangos UIP Asignados"]



    B --> C{"¿Qué Operación Desea Realizar el Usuario?"}



    



    C -- "Registrar Nueva Vinculación" --> D1["Desplegar Modal de Vinculación Partida x Rango UIP (#mdlPartidaXRangoUIP)"]



    C -- "Modificar Rango Asignado" --> D2["Seleccionar Partida en Grilla y Cargar Rango UIP Actual en Modal"]



    C -- "Retirar Vinculación" --> D3["Confirmar Desvinculación de Partida x Rango UIP"]



    



    D1 --> E1["Seleccionar Código de Partida (cmbPartida) y Rango UIP Objetivo (cmbRango)"]



    D2 --> E2["Actualizar Selección del Rango UIP (cmbRango) para la Partida"]



    



    E1 --> F1["Ejecutar Guardado de Vinculación (#btnSavePartidaXRangoUIP)"]



    E2 --> F1



    



    F1 --> G1{"¿Se Seleccionaron Partida y Rango UIP Válidos?"}



    G1 -- "No" --> H1["🔴 Notificación: Seleccione una partida y un rango UIP obligatorios"]



    G1 -- "Sí" --> G2{"¿La Partida ya Cuenta con ese Rango UIP Asignado?"}



    



    G2 -- "Sí (Duplicado)" --> H2["🔴 Notificación: La partida seleccionada ya cuenta con una vinculación activa a este rango UIP"]



    G2 -- "No (Válido)" --> H3["Registrar Asociación de Partida y Rango UIP en Catálogo Maestro"]



    



    H3 --> I1["🟢 Notificación: Asociación de Partida y Rango UIP guardada con éxito"]



    I1 --> J1["Actualizar Consola Principal de Partidas x Rango UIP"]



    D3 --> K1["🟢 Retiro de Vinculación Partida x Rango UIP Confirmado"]



```







---







## 3. Matriz de Componentes UI, Datos y Reglas de Negocio







### 3.1 Componentes de Interfaz y Selectores de Pantalla







| Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `cmbPartida` | Selector Desplegable | Partida | Muestra la lista maestra de partidas de mano de obra habilitadas para asignación. |
| `cmbRango` | Selector Desplegable | Rango UIP | Selecciona el nivel o tramo de Rango UIP a asociar a la partida seleccionada. |
| `btnSavePartidaXRangoUIP` | Botón de Acción | Guardar Vinculación | Ejecuta el guardado o actualización de la relación Partida x Rango UIP previa validación. |
| `tblPartidaXRangoUIP` | Tabla de Control | Matriz Partida x Rango UIP | Presenta el listado consolidado de partidas vinculadas con sus respectivos rangos UIP. |
| `mdlPartidaXRangoUIP` | Ventana Modal | Gestión de Rango UIP | Formulario emergente para parametrizar la relación entre la partida y el rango tarifario. |







### 3.2 Campos y Datos de Negocio (Matriz de Control)







| Campo de Negocio | Etiqueta en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `codigo_partida` | CÓDIGO PARTIDA | Alfanumérico | Identificador único de la partida de mano de obra. |
| `descripcion_partida` | DESCRIPCIÓN PARTIDA | Texto | Detalle descriptivo y alcance de la partida presupuestada. |
| `nombre_rango` | RANGO UIP | Texto | Denominación del rango UIP tarifario asignado (ej. Rango 1, Rango 2). |
| `estado` | ESTADO | Texto | Estado operacional de la vinculación (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | Controles | Botones operacionales para `Editar` o `Eliminar` la asignación. |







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
| `RN-FIJ-017` | Unicidad de Vinculación Partida-Rango | Una partida de mano de obra no puede tener más de una vinculación activa con el mismo rango UIP. | REGISTRO NUEVO | ASIGNADO |
| `RN-FIJ-018` | Inactivación Auditada de Rangos | La desvinculación o baja de un rango UIP inhabilita la partida para valorización por dicho tramo y registra auditoría. | ACTIVO | INACTIVO |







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
