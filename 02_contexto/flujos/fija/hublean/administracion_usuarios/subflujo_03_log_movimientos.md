---

flow_id: "SUBFLUJO-HUB-010-03"

domain: "fija"

subdomain: "hublean"

status: "IN_REVIEW"

module: "Mantenimiento"

title: "Sub-Flujo 03: Historial y Log de Movimientos"

route: "getAdmUsuario#tabLog"

applicable_business_rules:

  - RN-GLO-001

  - RN-GLO-002

participants:

  - "Administrador de Sistema / Roles RBAC"

  - "Sistema PlanObra HubLean"

parent_flow: "administracion_usuarios.md"

child_flows: []



child_stories:

  - "HU-FIJ-071"



permission_db_id: 431

fg_modulo: 3

---



# Flujo Oficial de Negocio: Sub-Flujo 03: Historial y Log de Movimientos



> **Identificador Único:** `SUBFLUJO-HUB-010-03`  

> **Dominio / Subdominio:** Fija / HubLean (Co-administración con Dominio +Despliegue)  

> **Ruta Principal (HTTP/REST):** `getAdmUsuario#tabLog`  

> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB 431: Administracion de usuarios - Roles Autorizados: ADMINISTRADOR, AUDITORIA, SEGURIDAD)



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Proporcionar visibilidad de auditoría y trazabilidad transaccional sobre todas las modificaciones, altas, bajas, reseteos de credenciales y cambios de permisos realizados en la consola de usuarios (`LOG MOVIMIENTOS`).



### 1.2 Componentes e Interfaz de Usuario

- **Tabla Principal**: `#contTablaLogAdm` (`tbAdmLog`).

- **Pestaña de Acceso**: Pestaña 3 `Log Movimientos` (`#tabLog`).



### 1.3 Actores y Permisos RACI



| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Auditor** (Perfil RBAC Permiso 431) | Responsable (R) / Aprobador (A) | Audita el historial de cambios, timestamps y payload JSON de auditoría. |
| **Sistema PlanObra HubLean** | Informado (I) | Escribe marcas de auditoría en `log_adm_configuracion`. |



---



## 2. Diagrama de Flujo del Proceso



### 2.1 Diagrama de Flujo Operativo de Auditoría (Flowchart Nativo Mermaid)



```mermaid

flowchart TD

    A["🟢 Inicio: Clic en Pestaña 3 LOG MOVIMIENTOS"] --> B["Invocación de Servicio Backend tablaLogAdm()"]

    B --> C["Extraer Registros Transaccionales de log_adm_configuracion Join usuario"]

    C --> D["Renderizar Tabla tbAdmLog con Historial de Operaciones"]

    D --> E["🟢 Inspección de Auditoría Completada"]

```



---



## 3. Matriz de Componentes UI, Datos y Reglas de Negocio



### 3.1 Componentes de Interfaz



| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#tbAdmLog` | Historial Log Movimientos | Tabla DataGrid | Carga automática al hacer clic en pestaña |



### 3.2 Campos y Atributos Operacionales (Grilla `tbAdmLog`)



| Columna | Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `nombreUsuario` | Operador / Usuario | Texto | Nombre completo del usuario administrador que ejecutó el cambio. |
| `fecha_registro` | Marca de Tiempo | Timestamp | Fecha y hora exacta de la transacción. |
| `descripcion` | Acción Ejecutada | Texto | Descripción del evento (ej. Registro de usuario, Cambio de perfil). |
| `json_data` | Tramado Payload JSON | JSON / Text | Estructura detallada con los campos anteriores y nuevos. |



### 3.3 Contenedores y Alertas Operativas



| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr_info` | Alerta Flotante | Historial de auditoría cargado | Notifica la actualización de los registros. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-LOG-001` | Falla de conexión a base de datos de logs | Alerta de error de servidor | `"Error al cargar el historial"` |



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
| `RN-GLO-002` | Trazabilidad Inmutable de Seguridad | Exige que ninguna entrada en la bitácora `log_adm_configuracion` sea modificable o eliminable. | Auditado | Inmutable |



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría de Eventos de Configuración de Cuentas y Accesos
* **Propósito Operativo:** Proveer un registro infalsificable de cambios sobre usuarios y perfiles para control de seguridad interna.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::tablaLogAdm()` | Modelo RAG: `m_adm_usuario->getLogAdm`.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
