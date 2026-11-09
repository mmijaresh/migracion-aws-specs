---
flow_id: "FL-FIJ-RT-GETBANDEJASIOM"
name: "Flujo Oficial de Bandeja SIOM"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-237"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getBandejaSiom"
  permission_db_id: 145
  controller: "cf_liquidacion/C_bandeja_siom.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getBandejaSiom.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Bandeja SIOM ()

> **Identificador del Flujo:**   
> **Flujo Orquestador Padre:**  (Gestión Integral / Integración SIOM)  
> **Dominio de Negocio:**  (Red Fija) | **Subdominio:**   
> **Sistema Orquestador:**  /   
> **Controlador Backend Resuelto:**   
> **Vista Frontend:**   
> **Modelo SQL:**   
> **Permiso DB:** Permiso DB 145:  (Módulo: , Menú Padre: ). Perfiles autorizados: , , , , , , , ,   
> **Ruta Endpoint:**   
> **Épica Madre:**  | **Historias Hijas:**   
> **Reglas Asociadas:** [](../../../../01_glosario/reglas_negocio/globales.md), [](../../../../01_glosario/reglas_negocio/globales.md), [](../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado:**   

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna la auditoría, monitoreo del avance de estaciones técnicas y retransmisión de órdenes y tramas de integración con el sistema externo **SIOM** vinculadas a los proyectos de infraestructura de Red Fija. A través de la consola unificada , los gestores de operaciones e inspectores de integración consultan el estado consolidado de despliegue por Itemplan, auditan el avance porcentual físico de las 28 estaciones de obra, reenvían solicitudes técnicas ante desfases o caídas de comunicación con SIOM, gestionan la asignación manual de códigos SIOM en contingencia e inspeccionan la trazabilidad histórica de tramas en los registros de auditoría del sistema.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Operaciones SIOM (TELEFONICA / ADMINISTRADOR) | Supervisor de Obra EECC (EECC DUO) | Aprobador Técnico (APROBADORES / DISENO) | Soporte TI / Administrador (ROBOT SAP / CAP) | HubLean Core (Sistema Orquestador)## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | La sesión ha expirado, debe autenticarse nuevamente |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 145 para Bandeja SIOM |
| **Código SIOM vacío en asignación** | `MSG-FIJ-601` | `MISSING_SIOM_CODE` | Validación de Formulario | Cancelación de guardado | Ingresar codigo siom |
| **Identificadores nulos de obra o estación** | `MSG-FIJ-602` | `MISSING_ITEMPLAN_ESTACION` | Integridad Operativa | Rechazo de asignación | ND |
| **Identificador de orden SIOM no válido** | `MSG-FIJ-603` | `INVALID_ID_SIOM` | Integridad de Parámetros | Bloqueo de consulta | ERROR idSiom No Valido |
| **Orden no encontrada en sistema** | `MSG-FIJ-604` | `SIOM_RECORD_NOT_FOUND` | Base de Datos Operativa | Notificación en pantalla | ERROR No se encontra Informacion. |
| **Nodo central no hallado en Itemplan** | `MSG-FIJ-605` | `NODE_NOT_FOUND` | Validación Territorial | Alerta en modal | Nodo No encontrado en el Itemplan. |
| **Asignación exitosa de código SIOM** | `MSG-FIJ-INF-002` | `SUCCESS_ASSIGNMENT` | Operaciones Fija | Confirmación en modal | Código SIOM asignado correctamente |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 145** (), vinculado al menú padre  (), en el Módulo Paquetizado (). Perfiles SSOT autorizados: , , , , , , , , .
2. **Existencia de Órdenes y Obras:** El Itemplan debe encontrarse formalmente registrado en  y contar con registros de orden de servicio u obra en la tabla .
3. **Estado Operativo Válido:** La obra no debe encontrarse en estado Cancelado ().
4. **Vinculación a Estaciones Técnicas:** La orden SIOM debe relacionarse con una estación técnica válida del catálogo de obra de Red Fija con porcentaje de avance menor al 100% para retransmisiones operativas.

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
La auditoría de avance físico y monitoreo de órdenes SIOM opera sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | La sesión ha expirado, debe autenticarse nuevamente |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 145 para Bandeja SIOM |
| **Código SIOM vacío en asignación** | `MSG-FIJ-601` | `MISSING_SIOM_CODE` | Validación de Formulario | Cancelación de guardado | Ingresar codigo siom |
| **Identificadores nulos de obra o estación** | `MSG-FIJ-602` | `MISSING_ITEMPLAN_ESTACION` | Integridad Operativa | Rechazo de asignación | ND |
| **Identificador de orden SIOM no válido** | `MSG-FIJ-603` | `INVALID_ID_SIOM` | Integridad de Parámetros | Bloqueo de consulta | ERROR idSiom No Valido |
| **Orden no encontrada en sistema** | `MSG-FIJ-604` | `SIOM_RECORD_NOT_FOUND` | Base de Datos Operativa | Notificación en pantalla | ERROR No se encontra Informacion. |
| **Nodo central no hallado en Itemplan** | `MSG-FIJ-605` | `NODE_NOT_FOUND` | Validación Territorial | Alerta en modal | Nodo No encontrado en el Itemplan. |
| **Asignación exitosa de código SIOM** | `MSG-FIJ-INF-002` | `SUCCESS_ASSIGNMENT` | Operaciones Fija | Confirmación en modal | Código SIOM asignado correctamente |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Monitoreo y Gestión Integral de Bandeja SIOM
1. **Paso 1 (Acceso y Carga de Consola):** El gestor accede a la ruta . El sistema valida la sesión y los permisos de acceso. Si el usuario cuenta con el Permiso DB 145, carga la consola web inicializando los catálogos de filtros: Empresas Colaboradoras (), Subproyectos (), Jefaturas operativas (), Estados de Envío () y Centrales MDF ().
2. **Paso 2 (Aplicación de Filtros Multicriterio):** El operador parametriza los criterios de búsqueda (Subproyecto, Jefatura zonal, Contratista EECC, situación de envío a SIOM o código específico de Itemplan) y gatilla el filtrado.
3. **Paso 3 (Renderizado de Grilla Dinámica):** El sistema consulta las órdenes de trabajo registradas y construye la grilla  con 14 columnas: Acciones operativas, Itemplan, Subproyecto, PTR, Fecha de Registro, Estación Técnica, Porcentaje de Avance, Estado del Plan, Jefatura, Código de Central MDF, Empresa Colaboradora, Código SIOM, Último Estado de Trama y Fecha del Último Estado.
4. **Paso 4 (Inspección de Auditoría Histórica - Log de Tramas):** Al interactuar con el botón de consulta histórica (), se abre el diálogo modal  mostrando la cronología de eventos con Estado, Fecha de Registro y Usuario responsable recuperados desde .
5. **Paso 5 (Re-envío de Trama SIOM):** Si una orden carece de código SIOM o requiere retransmisión operativa, el usuario activa . Se despliega el modal  con las estaciones candidatas () y nodos de emplazamiento (). Al confirmar en , se gatilla el reenvío asíncrono hacia SIOM.
6. **Paso 6 (Asignación Manual de Código SIOM):** En situaciones de contingencia o desfase técnico, el operador accede al modal  mediante , ingresa el código numérico SIOM () y el ticket de incidencia Remedy (). El sistema valida la integridad de los datos, actualiza  y refresca la consola.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)



### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)



---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | La sesión ha expirado, debe autenticarse nuevamente |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 145 para Bandeja SIOM |
| **Código SIOM vacío en asignación** | `MSG-FIJ-601` | `MISSING_SIOM_CODE` | Validación de Formulario | Cancelación de guardado | Ingresar codigo siom |
| **Identificadores nulos de obra o estación** | `MSG-FIJ-602` | `MISSING_ITEMPLAN_ESTACION` | Integridad Operativa | Rechazo de asignación | ND |
| **Identificador de orden SIOM no válido** | `MSG-FIJ-603` | `INVALID_ID_SIOM` | Integridad de Parámetros | Bloqueo de consulta | ERROR idSiom No Valido |
| **Orden no encontrada en sistema** | `MSG-FIJ-604` | `SIOM_RECORD_NOT_FOUND` | Base de Datos Operativa | Notificación en pantalla | ERROR No se encontra Informacion. |
| **Nodo central no hallado en Itemplan** | `MSG-FIJ-605` | `NODE_NOT_FOUND` | Validación Territorial | Alerta en modal | Nodo No encontrado en el Itemplan. |
| **Asignación exitosa de código SIOM** | `MSG-FIJ-INF-002` | `SUCCESS_ASSIGNMENT` | Operaciones Fija | Confirmación en modal | Código SIOM asignado correctamente |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | La sesión ha expirado, debe autenticarse nuevamente |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 145 para Bandeja SIOM |
| **Código SIOM vacío en asignación** | `MSG-FIJ-601` | `MISSING_SIOM_CODE` | Validación de Formulario | Cancelación de guardado | Ingresar codigo siom |
| **Identificadores nulos de obra o estación** | `MSG-FIJ-602` | `MISSING_ITEMPLAN_ESTACION` | Integridad Operativa | Rechazo de asignación | ND |
| **Identificador de orden SIOM no válido** | `MSG-FIJ-603` | `INVALID_ID_SIOM` | Integridad de Parámetros | Bloqueo de consulta | ERROR idSiom No Valido |
| **Orden no encontrada en sistema** | `MSG-FIJ-604` | `SIOM_RECORD_NOT_FOUND` | Base de Datos Operativa | Notificación en pantalla | ERROR No se encontra Informacion. |
| **Nodo central no hallado en Itemplan** | `MSG-FIJ-605` | `NODE_NOT_FOUND` | Validación Territorial | Alerta en modal | Nodo No encontrado en el Itemplan. |
| **Asignación exitosa de código SIOM** | `MSG-FIJ-INF-002` | `SUCCESS_ASSIGNMENT` | Operaciones Fija | Confirmación en modal | Código SIOM asignado correctamente |
## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | La sesión ha expirado, debe autenticarse nuevamente |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 145 para Bandeja SIOM |
| **Código SIOM vacío en asignación** | `MSG-FIJ-601` | `MISSING_SIOM_CODE` | Validación de Formulario | Cancelación de guardado | Ingresar codigo siom |
| **Identificadores nulos de obra o estación** | `MSG-FIJ-602` | `MISSING_ITEMPLAN_ESTACION` | Integridad Operativa | Rechazo de asignación | ND |
| **Identificador de orden SIOM no válido** | `MSG-FIJ-603` | `INVALID_ID_SIOM` | Integridad de Parámetros | Bloqueo de consulta | ERROR idSiom No Valido |
| **Orden no encontrada en sistema** | `MSG-FIJ-604` | `SIOM_RECORD_NOT_FOUND` | Base de Datos Operativa | Notificación en pantalla | ERROR No se encontra Informacion. |
| **Nodo central no hallado en Itemplan** | `MSG-FIJ-605` | `NODE_NOT_FOUND` | Validación Territorial | Alerta en modal | Nodo No encontrado en el Itemplan. |
| **Asignación exitosa de código SIOM** | `MSG-FIJ-INF-002` | `SUCCESS_ASSIGNMENT` | Operaciones Fija | Confirmación en modal | Código SIOM asignado correctamente |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **[](../../../../01_glosario/reglas_negocio/globales.md) (Auditoría Transaccional Obligatoria):** Todo evento de cambio de estado, retransmisión de trama o asignación de código SIOM debe registrar trazabilidad inmutable en las bitácoras del sistema.
* **[](../../../../01_glosario/reglas_negocio/globales.md) (Control de Sesión y Autenticación Activa):** Requiere sesión activa y Permiso DB  () vinculado al menú padre  en Módulo .
* **[](../../../../01_glosario/reglas_negocio/fija.md) (Validación de Ítem Plan y Estado Operativo):** Toda consulta y gestión sobre la orden de trabajo exige la existencia de una obra válida en  en estado no cancelado.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo, Auditoría y Gestión de Órdenes de Integración SIOM ()
* **Propósito Operativo:** Proveer una consola centralizada de auditoría, seguimiento porcentual de avance físico de estaciones técnicas y gobierno de sincronización de órdenes de trabajo SIOM vinculadas a los Itemplans de Red Fija, facilitando la retransmisión de solicitudes técnicas, la asignación de códigos SIOM en contingencia y la consulta cronológica de bitácoras de tramas.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB  (, , , , , , , , ). Selección opcional de filtros por Empresa Colaboradora (), Subproyecto (), Jefatura (), situación de envío () o código de Itemplan ().
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado y Renderizado de Consola de Órdenes SIOM:** Evalúa los parámetros ingresados. Recupera las obras activas desde  cruzando con  y . Renderiza la grilla  con 14 columnas detallando los avances porcentuales por estación técnica y el estado de sincronización con SIOM.
  - **Eje 2: Auditoría y Visualización de Trazabilidad Histórica:** Al solicitar el historial de un registro con código SIOM, recupera la cronología de eventos en  desplegando la secuencia de transiciones de estado, fecha exacta de recepción y usuario responsable en el diálogo emergente .
  - **Eje 3: Re-envío Asíncrono de Órdenes Técnicas y Nodos de Central:** Identifica órdenes pendientes o desincronizadas. Determina las estaciones técnicas candidatas asociadas al Itemplan cuyo porcentaje de avance sea inferior al 100%, valida la existencia del nodo central nemónico en  y ejecuta el reenvío de la orden técnica hacia SIOM.
  - **Eje 4: Regularización Manual de Código SIOM y Registro Remedy:** En escenarios de contingencia o falta de enlace automático, permite asociar manualmente el código SIOM y el ticket Remedy en , registrando el usuario del operador y la fecha de contingencia para auditoría posterior.
* **Resultado y Efecto de Negocio:** Sincronización continua y sin fricciones entre la gestión de obra interna y la plataforma externa SIOM, garantizando visibilidad operativa en tiempo real del progreso físico de las obras.
* 📌 *Traza Legacy de Verificación:* Métodos , , , , , ,  y  en , vista , script  y modelo .

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola Detalle de Obra ():** Refleja los códigos SIOM asignados y los porcentajes de avance de cada estación de trabajo.
2. **Bandeja de Validados SIOM ():** Las órdenes procesadas y sincronizadas avanzan a la fase de validación técnica y liquidación.
3. **Mantenimiento y Certificación de Obras:** La trazabilidad de estados SIOM permite certificar hitos de planta externa para su facturación en SAP ERP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta y Filtrado Exitoso de Órdenes SIOM (Happy Path)
* **Dado que** un Gestor de Operaciones SIOM con Permiso DB  accede a la consola ,
* **Cuando** selecciona un Subproyecto y una Jefatura específica y activa la opción de filtrado,
* **Entonces** el sistema consulta los registros en , recupera los porcentajes de avance físico de las estaciones de trabajo desde  y despliega la grilla consolidada de 14 columnas con los estados de sincronización actualizados.

#### Escenario 2: Asignación Manual de Código SIOM en Contingencia
* **Dado que** una orden de obra carece de código SIOM por falla de sincronización en plataforma externa,
* **Cuando** el usuario abre el modal , digita el código numérico SIOM y el ticket Remedy de soporte y confirma la operación,
* **Entonces** el sistema valida que los campos no estén vacíos (), actualiza la tabla  registrando el identificador del usuario y fecha actual, cierra el modal y refresca la grilla reflejando el código asignado ().

#### Escenario 3: Bloqueo de Asignación por Código Inválido o Faltante
* **Dado que** el operador intenta guardar una asignación manual dejando el campo  en blanco,
* **Cuando** pulsa el botón de confirmación,
* **Entonces** el sistema interrumpe el procesamiento transaccional, captura la excepción y notifica la advertencia de negocio literal  ().

#### Escenario 4: Control de Acceso por Permiso RBAC
* **Dado que** un usuario sin Permiso DB  intenta acceder a la ruta ,
* **Cuando** la petición llega al orquestador backend,
* **Entonces** el sistema deniega el acceso y redirige a la consola de autenticación conforme a la regla .
