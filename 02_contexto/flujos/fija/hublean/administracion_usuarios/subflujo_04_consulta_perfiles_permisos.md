---

flow_id: "SUBFLUJO-HUB-010-04"

domain: "fija"

subdomain: "hublean"

status: "IN_REVIEW"

module: "Mantenimiento"

title: "Sub-Flujo 04: Consulta Dinámica de Perfiles y Permisos"

route: "getAdmUsuario#tabPerfiles"

applicable_business_rules:

  - RN-GLO-001

  - RN-GLO-002

participants:

  - "Administrador de Sistema / Roles RBAC"

  - "Sistema PlanObra HubLean"

parent_flow: "administracion_usuarios.md"

child_flows: []



child_stories:

  - "HU-FIJ-072"



permission_db_id: 431

fg_modulo: 3

---



# Flujo Oficial de Negocio: Sub-Flujo 04: Consulta Dinámica de Perfiles y Permisos



> **Identificador Único:** `SUBFLUJO-HUB-010-04`  

> **Dominio / Subdominio:** Fija / HubLean (Co-administración con Dominio +Despliegue)  

> **Ruta Principal (HTTP/REST):** `getAdmUsuario#tabPerfiles`  

> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB 431: Administracion de usuarios - Roles Autorizados: ADMINISTRADOR, AUDITORIA, SEGURIDAD)



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Desplegar las matrices interactivas y reportes comparativos de perfiles y permisos asignados tanto para el dominio **Red Fija** como para **+Despliegue** (Pestañas 4 a 7).



### 1.2 Componentes e Interfaz de Usuario

- **Pestaña 4: Usuarios por Perfil**: Matriz de usuarios agrupados por rol.

- **Pestaña 5: Permisos por Perfiles (Fija)**: Árbol relacional de permisos activados en Red Fija.

- **Pestaña 6: Permisos por Perfiles (+Despliegue)**: Árbol relacional de permisos activados en +Despliegue.

- **Pestaña 7: Permisos Limpios (+Despliegue)**: Matriz limpia de accesos sin duplicados.



### 1.3 Actores y Permisos RACI



| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Roles RBAC** (Perfil RBAC Permiso 431) | Responsable (R) / Aprobador (A) | Consulta matrices de permisos y exporta reportes de accesos en Excel (`downloadUniqueReport`). |
| **Sistema PlanObra HubLean** | Informado (I) | Cruza datos de `perfil`, `permisos_x_perfil` y genera tablas dinámicas. |



---



## 2. Diagrama de Flujo del Proceso



### 2.1 Diagrama de Flujo Operativo de Consulta de Permisos (Flowchart Nativo Mermaid)



```mermaid

flowchart TD

    A["🟢 Inicio: Pestañas 4 a 7 (Perfiles / Permisos)"] --> B["Carga Dinámica de Matriz de Accesos Fija y +Despliegue"]

    B --> C{"¿Acción de Auditoría Seleccionada?"}

    C -- "Filtrar por Perfil" --> D1["Desplegar Usuarios y Permisos Asignados al Perfil"]

    C -- "Exportar Matriz Excel" --> D2["Generar Archivo Consolidado de Permisos vía downloadUniqueReport"]

    

    D1 --> E1["🟢 Consulta Visualizada Conforme"]

    D2 --> E2["🟢 Descarga de Reporte Excel Finalizada"]

```



---



## 3. Matriz de Componentes UI, Datos y Reglas de Negocio



### 3.1 Componentes de Interfaz



| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#tabPerfiles` | Usuarios por Perfil | Tabla DataGrid | Carga automática |
| `#tabPermisoPorPerfiles` | Permisos por Perfiles | Tabla DataGrid | Carga automática |



### 3.2 Campos y Datos de Negocio



| Columna | Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `PERFIL` | Nombre de Perfil | Texto | Denominación del rol RBAC. |
| `MODULOS_AUTORIZADOS` | Árbol de Permisos | Alfanumérico | Lista de permisos de pantalla activados para el perfil. |



### 3.3 Contenedores y Alertas Operativas



| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr_success` | Alerta Flotante | Matriz de permisos generada | Confirma el despliegue del árbol de permisos. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-CON-001` | Perfil sin permisos asignados | Mostrar indicador de perfil vacío | `"Sin permisos asignados"` |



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
| `RN-GLO-002` | Consistencia de Accesos Cross-Domain | Garantiza que las consultas reflejen fielmente las tablas de Fija y +Despliegue. | Consultado | Auditado |



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría de Permisos Activados por Perfil (Red Fija y +Despliegue)
* **Propósito Operativo:** Permitir a los administradores de seguridad evaluar visualmente qué rutas y pantallas tiene habilitadas cada perfil en ambos dominios.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Método `C_adm_usuario::openModalEditarPerfil()` | Modelo RAG: `m_adm_usuario->getPermisoxPerfil`, `getPermisoxPerfilMasDesp`.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
