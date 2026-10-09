---



flow_id: "FLUJO-HUB-011"



domain: "fija"



subdomain: "hublean"



status: "IN_REVIEW"



module: "Mantenimiento"



title: "Mantenimiento de Rangos UIP Paquetizado"



route: "RangoUip/main"



applicable_business_rules:



  - RN-FIJ-015



  - RN-FIJ-016



participants:



  - "Administrador de Preciarios y Tarifas"



  - "Sistema PlanObra HubLean"



parent_flow: null



child_flows: []







child_stories:



  - "HU-FIJ-084"







permission_db_id: 443



fg_modulo: 3



---







# Especificación de Flujo de Proceso: Mantenimiento de Rangos UIP Paquetizado







## 1. Objetivo y Alcance







### 1.1 Objetivo



Gestión, parametrización y control operacional del catálogo maestro de Rangos UIP (Unidades de Importe de Partida) para proyectos paquetizados. El proceso permite establecer los umbrales numéricos de inicio y fin de cada tramo tarifario, garantizando la correcta clasificación y valorización de partidas de obra fija.







### 1.2 Alcance



Aplica a la consulta, creación, actualización y desvinculación o inactivación de los Rangos UIP desde la consola de administración `RangoUip/main`, abarcando la validación de umbrales numéricos, prevención de solapamientos y auditoría transaccional.







### 1.3 Actores y Permisos RACI







| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Preciarios y Tarifas** | Responsable (R) / Aprobador (A) | Define los límites numéricos inicial/final de UIP y la denominación descriptiva de cada rango. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta la escala de rangos UIP parametrizada para la validación y liquidación de valorizaciones. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida las restricciones de umbrales y no solapamiento, actualizando el catálogo maestro de rangos. |







> 🔒 **Control de Acceso (SSOT):** Requiere **Permiso DB 443: Mantenimiento de Rangos UIP Paquetizado** (Roles Autorizados: `ADMINISTRADOR`, `PRESUPUESTO`, `GESTOR PRESUPUESTAL`).







---







## 2. Diagrama de Flujo del Proceso







### 2.1 Flujo Operativo de Creación y Edición de Rangos UIP



```mermaid



flowchart TD



    A["🟢 Inicio: Consola Mantenimiento de Rangos UIP (RangoUip/main)"] --> B["Consultar Matriz Consolidada de Rangos UIP Configurados"]



    B --> C{"¿Qué Operación Desea Realizar el Usuario?"}



    



    C -- "Crear Nuevo Rango UIP" --> D1["Desplegar Modal de Registro de Rango UIP (#mdlRangoUIP)"]



    C -- "Editar Rango UIP Existente" --> D2["Seleccionar Rango en Grilla y Cargar Umbrales Actuales en Modal"]



    C -- "Retirar Rango UIP" --> D3["Confirmar Eliminación de Rango UIP"]



    



    D1 --> E1["Ingresar Umbral Inicial (txtRangoInicio), Umbral Final (txtRangoFin) y Descripción (txtDescripcion)"]



    D2 --> E2["Actualizar Umbral Inicial (txtRangoInicio), Umbral Final (txtRangoFin) o Descripción (txtDescripcion)"]



    



    E1 --> F1["Ejecutar Guardado de Rango UIP (#btnSaveRangoUIP)"]



    E2 --> F1



    



    F1 --> G1{"¿Todos los Campos Obligatorios Están Completos?"}



    G1 -- "No" --> H1["🔴 Notificación: Ingrese valores numéricos válidos para rango inicio, rango fin y descripción"]



    G1 -- "Sí" --> G2{"¿Rango Fin es Mayor a Rango Inicio y Sin Solapamientos?"}



    



    G2 -- "No (Umbrales Inválidos/Solapados)" --> H2["🔴 Notificación: El rango final debe ser mayor al inicial y no solaparse con rangos existentes"]



    G2 -- "Sí (Conforme)" --> H3["Registrar Nuevo Rango UIP en Catálogo Maestro"]



    



    H3 --> I1["🟢 Notificación: Rango UIP registrado y guardado correctamente"]



    I1 --> J1["Actualizar Consola Principal de Rangos UIP"]



    D3 --> K1["🟢 Retiro de Rango UIP Confirmado"]



```







---







## 3. Matriz de Componentes UI, Datos y Reglas de Negocio







### 3.1 Componentes de Interfaz y Selectores de Pantalla







| Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `txtRangoInicio` | Entrada Numérica | Rango Inicio (UIP) | Valor numérico correspondiente al umbral inferior del rango tarifario. |
| `txtRangoFin` | Entrada Numérica | Rango Fin (UIP) | Valor numérico correspondiente al umbral superior del rango tarifario. |
| `txtDescripcion` | Entrada de Texto | Descripción Rango | Denominación o nombre descriptivo asignado al tramo de Rango UIP. |
| `btnSaveRangoUIP` | Botón de Acción | Guardar Rango UIP | Ejecuta la transacción de alta o actualización del Rango UIP previa comprobación. |
| `tblRangoUIP` | Tabla de Control | Matriz de Rangos UIP | Presenta la grilla consolidada de rangos configurados con sus límites y estado. |
| `mdlRangoUIP` | Ventana Modal | Gestión de Rango UIP | Formulario emergente para crear o editar los límites del rango tarifario. |







### 3.2 Campos y Datos de Negocio (Matriz de Control)







| Campo de Negocio | Etiqueta en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `rango_inicio` | RANGO INICIO | Decimal | Umbral inferior del Rango UIP (`txtRangoInicio`). |
| `rango_fin` | RANGO FIN | Decimal | Umbral superior del Rango UIP (`txtRangoFin`). |
| `descripcion` | DESCRIPCIÓN | Texto | Denominación descriptiva del rango (`txtDescripcion`). |
| `estado` | ESTADO | Texto | Estado operacional del parámetro (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | Controles | Botones operacionales para `Editar` o `Eliminar` el rango. |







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
| `RN-FIJ-015` | Inviolabilidad de Umbrales Numéricos | `txtRangoFin` debe ser mayor a `txtRangoInicio` y ambos valores deben ser mayores o iguales a cero. | REGISTRO NUEVO | REGISTRADO |
| `RN-FIJ-016` | Prohibición de Solapamiento | No se permite la creación o edición de rangos cuyo intervalo numérico se traslape con un rango activo existente. | VALIDANDO | REGISTRADO |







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
