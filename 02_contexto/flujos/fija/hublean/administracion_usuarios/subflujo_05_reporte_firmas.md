---

flow_id: "SUBFLUJO-HUB-010-05"

domain: "fija"

subdomain: "hublean"

status: "IN_REVIEW"

module: "Mantenimiento"

title: "Sub-Flujo 05: Auditoría y Reporte de Firmas Digitales"

route: "getAdmUsuario#tabReporteFirma"

applicable_business_rules:

  - RN-GLO-001

  - RN-GLO-002

participants:

  - "Administrador de Sistema / Roles RBAC"

  - "Sistema PlanObra HubLean"

parent_flow: "administracion_usuarios.md"

child_flows: []



child_stories:

  - "HU-FIJ-073"



permission_db_id: 431

fg_modulo: 3

---



# Flujo Oficial de Negocio: Sub-Flujo 05: Auditoría y Reporte de Firmas Digitales



> **Identificador Único:** `SUBFLUJO-HUB-010-05`  

> **Dominio / Subdominio:** Fija / HubLean (Co-administración con Dominio +Despliegue)  

> **Ruta Principal (HTTP/REST):** `getAdmUsuario#tabReporteFirma`  

> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB 431: Administracion de usuarios - Roles Autorizados: ADMINISTRADOR, AUDITORIA, SEGURIDAD)



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Visualizar, auditar y descargar las imágenes de firmas manuscritas digitalizadas registradas para los usuarios de **Red Fija** (Pestaña 8 `#tabReporteFirma`) y **+Despliegue** (Pestaña 9 `#tabReporteFirmaDespliegue`).



### 1.2 Componentes e Interfaz de Usuario

- **Pestaña 8: Reporte Firmas Fija**: Grilla analítica de firmas digitalizadas en Fija.

- **Pestaña 9: Reporte Firmas +Despliegue**: Grilla analítica de firmas digitalizadas en +Despliegue.

- **Botón Descarga**: Descargar archivo gráfico de firma (`downloadUniqueSingReport`).



### 1.3 Actores y Permisos RACI



| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Auditor de Calidad** (Perfil RBAC Permiso 431) | Responsable (R) / Aprobador (A) | Audita la nitidez y vigencia de firmas registradas para la aprobación de actas. |
| **Sistema PlanObra HubLean** | Informado (I) | Sirve los archivos gráficos desde los repositorios de Fija (`obra2.0`) y +Despliegue (`obra2.1`). |



---



## 2. Diagrama de Flujo del Proceso



### 2.1 Diagrama de Flujo Operativo de Auditoría de Firmas (Flowchart Nativo Mermaid)



```mermaid

flowchart TD

    A["🟢 Inicio: Pestañas 8 y 9 (Reporte de Firmas Fija / +Despliegue)"] --> B["Invocación de Servicio Backend getDigitalSingFija() o getDigitalSingDespliegue()"]

    B --> C["Cargar Grilla con Nombres, DNI, EECC y Vista Previa de Firma"]

    C --> D{"¿Acción de Descarga Solicitada?"}

    D -- "Clic en Download" --> E1["Descargar Archivo Imagen de Firma Manuscrita"]

    D -- "Inspección Visual" --> E2["Validar Estado de Carga (Registrada / Pendiente)"]

    

    E1 --> F["🟢 Archivo de Firma Descargado Conforme"]

    E2 --> F

```



---



## 3. Matriz de Componentes UI, Datos y Reglas de Negocio



### 3.1 Componentes de Interfaz



| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#tabReporteFirma` | Reporte Firmas Fija | Tabla DataGrid | Carga automática |
| `#tabReporteFirmaDespliegue` | Reporte Firmas +Despliegue | Tabla DataGrid | Carga automática |



### 3.2 Campos y Atributos Operacionales



| Columna | Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `nombreCompleto` | Nombres y Apellidos | Texto | Nombre del titular de la firma digitalizada. |
| `empresaColabDesc` | Empresa Colaboradora | Texto | Contrata a la que pertenece el validador. |
| `firma` | Firma Manuscrita | Imagen | Enlace directo para visualización y descarga. |



### 3.3 Contenedores y Alertas Operativas



| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr_info` | Alerta Flotante | Firmas digitales cargadas | Confirma el despliegue del listado de firmas. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-FIR-001` | Usuario sin archivo de firma cargado | Mostrar indicador Sin Firma | `"Pendiente de Carga"` |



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
| `RN-GLO-002` | Integridad de Firmas en Actas | Exige que todo usuario autorizador de actas cuente con firma gráfica digitalizada activa. | Sin Firma | Con Firma Registrada |



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría y Descarga de Firmas Manuscritas para Red Fija y +Despliegue
* **Propósito Operativo:** Permitir a los coordinadores y auditores verificar que los perfiles encargados de liquidación y cierre de obras cuenten con firma gráfica habilitada para estampar en las actas oficiales.
* **Criterios de Entrada (Filtros / Datos):** Filtros y parámetros de entrada seleccionados por el usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validaciones de sesión, permisos y reglas de consistencia de negocio.
* **Resultado y Efecto de Negocio:** Actualización del estado de negocio y renderizado dinámico de la consola.
* 📌 *Traza Legacy de Verificación:* Métodos `C_adm_usuario::getDigitalSingFija()`, `getDigitalSingDespliegue()` | Modelo RAG: `m_administrativo->getDigitalSingFija`, `getDigitalSingDespliegue`.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
