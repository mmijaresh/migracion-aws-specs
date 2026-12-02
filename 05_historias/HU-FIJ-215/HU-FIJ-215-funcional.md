---
id: "HU-FIJ-215"
title: "Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-028"
  - "RN-FIJ-035"
  - "RN-FIJ-073"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-215 — Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja Atención Solicitud VR (`/getBandejaAtencionSolicitud`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) acreditado,
* **Quiero:** Acceder a la bandeja de atención de solicitudes VR, seleccionar obligatoriamente al menos un criterio de búsqueda (Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención o ItemPlan), accionar el botón "CONSULTAR" (teniendo en cuenta que si no se aplica ningún filtro no se traen datos debido a la alta volumetría histórica y la complejidad de las consultas) y visualizar la grilla interactiva de 12 columnas con información de Vale de Reserva de 7 dígitos, Vale de Reserva del robot RPA (`VR ROBOT`), tipos concatenados y trazabilidad del usuario validador,
* **Para:** Auditar de manera simétrica y transparente el avance de atención de las solicitudes de cambio de materiales generadas para las obras, permitiendo a la contrata conocer la resolución de sus pedidos y a Integratel supervisar la gestión operativa y la sincronización con el robot RPA, protegiendo a su vez el rendimiento del motor de base de datos al evitar consultas masivas no indexadas.

---

## 2. Contexto Operativo y Alcance de Negocio

Cuando una Empresa Colaboradora (EECC) registra solicitudes de adición, devolución o modificación de materiales sobre una obra en ejecución física (`HU-FIJ-219`, `HU-FIJ-220`), requiere supervisar el estado de evaluación técnica de su requerimiento. Paralelamente, los gestores de Integratel (TDP) necesitan un tablero consolidado de auditoría logística para verificar qué analista atendió cada expediente y contrastar la asignación del Vale de Reserva sincronizado con el robot RPA en SAP.

### 2.1 Premisas Operativas de Estado y Gobernanza
* **Naturaleza Estrictamente Read-Only:** La bandeja `/getBandejaAtencionSolicitud` es una interfaz 100% de consulta y auditoría. No permite mutaciones de datos, aprobaciones ni rechazos directos sobre esta pantalla.
* **Segregación de Tenencia (Multi-tenant):**
  * Si el usuario autenticado pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS`), el sistema fija de forma inmutable y bloqueada el selector de Empresa Colaboradora a su propia razón social (`idEmpresaColabSession`), impidiendo visualizar solicitudes de terceros.
  * Si el usuario pertenece a Integratel (TDP), cuenta con acceso irrestricto nacional para seleccionar cualquier contrata o consultar todas las zonas.
* **Regla Mandatoria de Filtrado Previo (`RN-FIJ-073`):**
  * Dada la alta volumetría de la tabla histórica de solicitudes y la complejidad de sus consultas relacionales con partidas de materiales, **si el usuario hace clic en "CONSULTAR" sin seleccionar ni ingresar ningún filtro, el sistema NO trae datos (la grilla permanece vacía mostrando `No data available in table`, corroborado en `assets/Filtros.png`)**.
  * Para que la consulta sea despachada y se popule la grilla (`assets/Grilla principal.png`), es indispensable seleccionar o ingresar al menos un (1) criterio de búsqueda (`cboJefatura`, `cboEecc`, `cboFase`, `cboTipoSolicitud`, `cboEstadoAtencion` o `txtItemPlan`).

### 2.2 Alcance de la Microhistoria `HU-FIJ-215`:
* **Dentro del Alcance:**
  * Control de acceso dual regulado por Permiso DB ID `129` y scope `fija:vr:status:read`.
  * Panel superior con 6 filtros combinables (`Jefatura`, `EECC`, `Fase` con año en curso `2026` por defecto, `Tipo de Solicitud`, `Estado Atención` e `ItemPlan`).
  * Validación bloqueante de filtrado previo: bloqueo de consultas masivas sin filtros para proteger el motor de base de datos (`RN-FIJ-073`).
  * Despliegue de grilla interactiva de 12 columnas oficiales con scroll horizontal y ordenamiento por cabecera.
  * Formateo de Vale de Reserva de exactamente 7 dígitos numéricos (`RN-FIJ-023`).
  * Visualización de columna `VR ROBOT` para auditar la traza de compras automatizadas del RPA (`RN-FIJ-028`).
  * Concatenación por comas en columna `TIPO` ante solicitudes que agrupen múltiples operaciones (`RN-FIJ-035`).
  * Badges diferenciados para los estados consolidados de atención: `ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA` y `ATENCIÓN TOTAL` (`RN-FIJ-026`).
  * Herramientas de productividad: buscador rápido (`txtBuscarRegistros`), paginador (15 por defecto, 30, 45, Todo) y botones de exportación a Excel, CSV e impresión.
  * Botón interactivo en columna ACCIÓN (`btnConsultarDetalle`, ícono de herramienta / llave inglesa) para abrir el modal de auditoría granular gobernado en `HU-FIJ-216`.
* **Fuera del Alcance:**
  * La apertura y visualización interna del modal de detalle de partidas de materiales (gobernada en `HU-FIJ-216`).
  * La aprobación o rechazo de solicitudes de materiales (gobernada en la Bandeja Solicitud VR por analistas TDP).
  * El registro o edición de solicitudes de Vale de Reserva (gobernada en `HU-FIJ-219` y `HU-FIJ-220`).

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

El acceso a la bandeja está habilitado tanto para contratistas externos como para fiscalizadores internos de TDP bajo el Permiso DB ID 129.

### 3.1 Perfiles Oficiales Autorizados (Permiso DB 129 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Nivel de Visibilidad | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `127` | `TERRITORIO_INGENIERIA_CONTRATAS` | Contratistas EECC | Restringido a su propia contrata (`custom:empresa_colab`) | `fija:vr:status:read` |
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Nacional / Multi-contrata | `fija:vr:status:read`, `fija:materiales:read` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Zonal / Territorial TDP | `fija:vr:status:read`, `fija:materiales:read` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Nacional TDP | `fija:vr:status:read`, `fija:materiales:read` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Global / Auditoría TI | `fija:vr:status:read`, `fija:system:audit` |
| `4` | `ADMINISTRADOR` | Administración y Seguridad | Global Irrestricto | `fija:vr:status:read`, `fija:admin:global` |
| `45` | `CAP` | Control Presupuestal / Auditoría | Nacional de Consulta | `fija:vr:status:read`, `fija:materiales:read` |

### 3.2 Matriz de Segregación de Funciones y Tenencia (SoD / Multi-tenant)
* **Aislamiento Contrata (EECC):** La API intercepta el token y fuerza la cláusula `id_empresa_colab = :claimEmpresaColab`. El selector `cboEecc` se bloquea en modo solo lectura para impedir la fuga de información entre empresas colaboradoras competidoras.
* **Integratel TDP:** Selector `cboEecc` habilitado para filtrar por cualquier contrata o consolidar la totalidad.

---

## 4. Diagrama de Navegación e Interacción Operativa

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Evaluación de Permisos"]
        A(["🟢 Usuario accede a /getBandejaAtencionSolicitud"]) --> B{"¿Posee Permiso DB 129 y Scope fija:vr:status:read?"}
        B -- "No" --> C["🔴 HTTP 403 Forbidden: Redirige con MSG-FIJ-622"]
        B -- "Sí" --> D{"¿Es usuario Contratista EECC?"}
        D -- "Sí" --> E["Fija cboEecc en solo lectura con su contrata"]
        D -- "No" --> F["Habilita selector cboEecc para todas las contratas"]
    end

    subgraph S2 ["2. Regla de Filtrado Previo Obligatorio (RN-FIJ-073)"]
        E --> G["Usuario visualiza panel de 6 filtros superiores"]
        F --> G
        G --> H["Usuario hace clic en 'CONSULTAR' (btnConsultar)"]
        H --> I{"¿Se aplicó al menos un criterio de búsqueda?"}
        I -- "No" --> J["Bloqueo de consulta masiva: Grilla permanece vacía (Filtros.png)"]
        I -- "Sí" --> K["Despacha consulta al backend con criterios seleccionados"]
    end

    subgraph S3 ["3. Renderizado de Grilla y Acciones de Fila"]
        K --> L["Puebla tblAtencionSolicitudVr con 12 columnas (Grilla principal.png)"]
        L --> M["Muestra VR 7 dígitos, VR ROBOT, tipos concatenados y badges de estado"]
        M --> N["Usuario hace clic en botón de ACCIÓN (btnConsultarDetalle - Llave Inglesa)"]
        N --> O(["🟢 Emite evento hacia HU-FIJ-216: Modal de Auditoría Granular"])
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

### 5.1 Catálogo de Elementos e Identificadores de Pantalla

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `cboJefatura` | Selector Desplegable (`Select2`) | No | Filtra por Jefatura zonal, dispara `onChange`. | Despliega catálogo maestro de zonales territoriales SAP. |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara `onChange`. | Despliega catálogo de EECC. Para usuario contratista, fijado en solo lectura. |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por año operativo, dispara `onChange`. | Valor por defecto: año en curso (`2026`). Permite seleccionar años históricos. |
| `cboTipoSolicitud` | Selector Desplegable (`Select2`) | No | Filtra por tipo de movimiento, dispara `onChange`. | Opciones fijas: `Adicionar`, `Devolucion`, `Modificar`. |
| `cboEstadoAtencion` | Selector Desplegable (`Select2`) | No | Filtra por estado consolidado, dispara `onChange`. | Opciones: `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total`. |
| `txtItemPlan` | Cuadro de Texto / Input | No | Filtra por código de obra, dispara `onInput` / `onEnter`. | Longitud máxima 13 caracteres alfanuméricos. |
| `btnConsultar` | Botón de Acción Principal | Sí | Dispara consulta HTTP, dispara `onClick`. | Valida que exista al menos un (1) filtro activo. **Si no hay filtros, no trae datos (`assets/Filtros.png`)**. Con al menos un filtro, consulta y puebla la grilla (`assets/Grilla principal.png`). |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Buscador reactivo rápido interno, dispara `onInput`. | Filtra en tiempo real sobre las 12 columnas en cliente con debounce 300 ms. |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia tamaño de página, dispara `onChange`. | Opciones: 15 (defecto), 30, 45, Todo. |
| `tblAtencionSolicitudVr` | Grilla DataTable | Sí | Despliega listado de solicitudes, ordenamiento reactivo. | Grilla interactiva de 12 columnas con scroll horizontal. |
| `btnConsultarDetalle` | Botón de Fila (Ícono Llave Inglesa) | Sí | Abre modal de detalle "CONSULTA", dispara `onClick`. | Columna 1 (ACCIÓN): Botón con ícono de herramienta (llave inglesa) corroborado en `assets/Grilla principal.png`. Captura `codigo_solicitud` y abre `HU-FIJ-216`. |

### 5.2 Estructura Integral de Columnas de la Tabla Principal (12 Columnas)

| N° | Columna de la Grilla | Tipo de Dato | Valor / Ejemplo | Justificación y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`ACCIÓN`** | Botón Interactivo | Ícono de herramienta / llave inglesa (`btnConsultarDetalle`) | Disparador de consulta granular hacia `HU-FIJ-216`. |
| **2** | **`ITEMPLAN`** | Alfanumérico | `26-9425212545` | Código unívoco del proyecto en PlanObra (13 caracteres). |
| **3** | **`CODIGO`** | Alfanumérico | `201935988` | Código correlativo de la solicitud de Vale de Reserva. |
| **4** | **`VR`** | Numérico (7 dígitos) | `6023036` | Código original de Vale de Reserva de 7 dígitos (`RN-FIJ-023`). |
| **5** | **`VR ROBOT`** | Alfanumérico / Numérico | `6023036-R` | Código asignado para sincronización del robot RPA (`RN-FIJ-028`). |
| **6** | **`JEFATURA`** | Alfanumérico | `LIMA`, `AREQUIPA`, `TRUJILLO` | Demarcación territorial zonal de la orden. |
| **7** | **`EECC`** | Alfanumérico | `DOMINION`, `COBRA`, `LARI` | Razón social de la Empresa Colaboradora asignada. |
| **8** | **`FASE`** | Alfanumérico | `2026` | Año operativo presupuestal de la obra. |
| **9** | **`TIPO`** | Texto | `ADICIONAR`, `DEVOLUCION`, `MODIFICAR` | Tipos de movimientos contenidos. Si agrupa más de uno, se listan concatenados por coma (ej. `ADICIONAR,MODIFICAR`) (`RN-FIJ-035`). |
| **10** | **`FECHA ATENCIÓN`** | Fecha y Hora | `15/11/2026 14:32:10` | Marca temporal oficial de atención por el gestor TDP. |
| **11** | **`USUARIO VALIDACIÓN`** | Alfanumérico | `JPEREZ`, `MLOPEZ` | Usuario fiscalizador de Integratel que evaluó la solicitud. |
| **12** | **`ESTADO`** | Badge de Texto | `ATENCIÓN TOTAL` | Estado consolidado de atención de la solicitud (`RN-FIJ-026`). |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** Los códigos de ItemPlan, Solicitud y Vale de Reserva son inmutables durante la consulta. | N/A |
| `RN-GLO-002` | Seguridad / SoD | **Autorización y Segregación SoD:** Módulo 100% read-only. Contratistas EECC restringidos a sus propias solicitudes. | `MSG-FIJ-622` |
| `RN-FIJ-023` | Formato | **Formato Vale de Reserva:** El código VR mostrado respeta la máscara estricta de 7 dígitos numéricos (`^[0-9]{7}$`). | N/A |
| `RN-FIJ-026` | Lógica de Negocio | **Determinación Dinámica de Estado:** Estado consolidado evaluado por sumatoria de partidas validadas, pendientes y rechazadas (`ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA`, `ATENCIÓN TOTAL`). | N/A |
| `RN-FIJ-028` | Trazabilidad | **Trazabilidad Robot RPA:** Exhibición de `VR ROBOT` para auditar la asignación automatizada en SAP. | `MSG-FIJ-624` / `MSG-FIJ-625` |
| `RN-FIJ-035` | Presentación | **Concatenación de Tipos Múltiples:** Solicitudes multimovimiento presentan sus tipos concatenados por coma (ej. `ADICIONAR,MODIFICAR`). | N/A |
| `RN-FIJ-073` | Rendimiento / Bloqueante | **Obligatoriedad de Criterio de Filtrado en Consulta:** Para ejecutar la consulta sobre la bandeja es mandatorio aplicar al menos un (1) filtro de búsqueda. Si se presiona CONSULTAR sin filtros, el sistema no trae datos (`No data available in table`). Esta medida previene sobrecargas de base de datos dada la alta volumetría de la tabla `solicitud_vale_reserva`. | N/A |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Despliegue |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-621` | Sesión | *"Su sesión ha caducado, actualizar la página"* | Expiración del token JWT durante la navegación en la bandeja. |
| `MSG-FIJ-622` | Seguridad | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Atención de Solicitudes VR."* | Intento de acceso sin Permiso DB 129 o scope `fija:vr:status:read`. |
| `MSG-FIJ-623` | Información | *"No se encontraron registros para los criterios de búsqueda seleccionados."* | Búsqueda filtrada válida que no arroja resultados coincidentes. |
| `MSG-FIJ-624` | Traza RPA | *"CHECK RPA PENDIENTE"* | Indicador en columna VR ROBOT cuando el robot aún no ha procesado la compra. |
| `MSG-FIJ-625` | Traza RPA | *"RPA 100%"* | Indicador en columna VR ROBOT cuando el robot culminó la sincronización en SAP. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-FIJ-215 @validation @sin_filtros
Escenario: Intento de consulta sin filtros aplicados no retorna datos por regla de volumetría
  Dado que un usuario autorizado accede a la bandeja "/getBandejaAtencionSolicitud"
  Y mantiene todos los selectores de filtro en su estado inicial sin seleccionar
  Y el campo "txtItemPlan" se encuentra vacío
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema valida que no existen criterios de búsqueda aplicados
  Y no ejecuta la consulta masiva sobre la tabla "solicitud_vale_reserva"
  Y la grilla "tblAtencionSolicitudVr" no trae datos y muestra "No data available in table"
  Y preserva el rendimiento y la estabilidad del motor de base de datos.

@HU-FIJ-215 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes aplicando al menos un filtro de búsqueda
  Dado que un usuario autorizado (EECC o Integratel TDP) accede a "/getBandejaAtencionSolicitud"
  Cuando selecciona el filtro "cboEstadoAtencion" con el valor "Atencion Parcial"
  Y presiona el botón "btnConsultar"
  Entonces el sistema valida que existe al menos un criterio activo y ejecuta la consulta
  Y despliega la grilla "tblAtencionSolicitudVr" con 12 columnas pobladas de datos
  Y presenta en la columna ACCIÓN el botón con ícono de llave inglesa para consultar el detalle
  Y presenta en "bdgEstado" el estado consolidado de atención "ATENCIÓN PARCIAL"
  Y muestra el código de 7 dígitos en "lblVr" y el código asignado en "lblVrRobot"
  Y si la solicitud incluye movimientos múltiples, la columna "lblTipo" los muestra concatenados por coma.

@HU-FIJ-215 @filtering @busqueda_itemplan
Escenario: Búsqueda puntual inmediata por código de ItemPlan
  Dado que el operador ingresa el código "26-9425212545" en "txtItemPlan"
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema filtra el dataset y despliega exclusivamente las solicitudes asociadas a dicha obra
  Y detalla en "lblFechaAtencion" la marca temporal y en "lblUsuarioValidacion" el gestor que ejecutó la validación.

@HU-FIJ-215 @security @sod_eecc
Escenario: Control de tenencia y restricción estricta de visibilidad para Contratas EECC
  Dado que un usuario con rol "TERRITORIO_INGENIERIA_CONTRATAS" perteneciente a "DOMINION" inicia sesión
  Cuando accede a la bandeja "/getBandejaAtencionSolicitud"
  Entonces el selector "cboEecc" se fija automáticamente en "DOMINION" y se deshabilita para edición
  Y la grilla únicamente lista solicitudes asociadas a su empresa colaboradora
  Impidiendo el acceso o visualización de solicitudes pertenecientes a otras contratas.

@HU-FIJ-215 @negative @no_records
Escenario: Notificación ante consulta con filtro que no arroja registros coincidentes
  Dado que el operador aplica un filtro válido que no arroja resultados coincidentes en base de datos
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema limpia la grilla y presenta el mensaje informativo "MSG-FIJ-623": "No se encontraron registros para los criterios de búsqueda seleccionados."
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

### 9.1 Panel de Filtros y Comportamiento Sin Filtros (Tabla Vacía)
Al hacer clic en "CONSULTAR" sin seleccionar ningún filtro, la grilla no trae datos y muestra `No data available in table` para prevenir consultas masivas no indexadas (`RN-FIJ-073`).

![Filtros y Tabla Vacía](assets/Filtros.png)

### 9.2 Grilla Principal de Atención de Solicitudes VR
Al seleccionar al menos un criterio (ej. `Estado Atención: Atencion Parcial`), la grilla de 12 columnas se puebla con el botón de llave inglesa en ACCIÓN, códigos de VR, VR ROBOT y badges de estado consolidado.

![Grilla Principal](assets/Grilla%20principal.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Generación inicial de la especificación funcional para la consulta y filtrado en la Bandeja de Atención de Solicitudes VR (`HU-FIJ-215`). Inclusión de la regla mandatoria de filtrado previo (`RN-FIJ-073`), aislamiento multi-tenant para contratas, trazabilidad RPA (`RN-FIJ-028`), tipos concatenados (`RN-FIJ-035`) y corroboración visual con los assets `Filtros.png` y `Grilla principal.png`. |
