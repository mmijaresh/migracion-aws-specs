---
flow_id: "FL-FIJ-SUB-033-02-REASIGNACION-CENTRAL-MDF"
name: "Sub-Flujo de Reasignación Territorial de Central Telefónica MDF y Contratista"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
permission_parent_id: 230
module_id: 2
route: "/updateEmpresaColab"
legacy_controller: "cf_cotizacion/C_bandeja_cotizacion_individual"
legacy_view: "vf_cotizacion/v_bandeja_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
child_stories:
  - "HU-FIJ-033-02"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-033-02"
legacy_trace:
  route: "/updateEmpresaColab"
  controller: "C_bandeja_cotizacion_individual"
  method: "index"
  permission_db_id: 182
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_bandeja_cotizacion_individual"]
---

# Sub-Flujo de Reasignación Territorial de Central Telefónica MDF y Contratista (`/updateEmpresaColab`)

> **Identificador del Flujo:** `FL-FIJ-SUB-033-02-REASIGNACION-CENTRAL-MDF`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso DB:** `182` (`Bandeja Cotización Sisegos`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/updateEmpresaColab`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`bandeja_cotizacion_pin_sisego.md`](../bandeja_cotizacion_pin_sisego.md)  
> **Historias Hijas:** `HU-FIJ-033-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la modificación interactiva de la central telefónica técnica (MDF) y la consecuente reasignación de la Empresa Colaboradora (EECC) responsable de una cotización individual Sisego. Este subproceso permite a los gestores de obra corregir discrepancias territoriales o redireccionar la factibilidad técnica hacia la central de planta externa óptima, garantizando la paridad entre la central asignada y el contratista zonificado en base de datos.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | Sistema Orquestador / HubLean Core |
|---|:---:|:---:|:---:|
| **1. Disparo de Reasignación en Grilla** | **A / R** | **C** | **S** (Recupera catálogo de centrales MDF) |
| **2. Selección de Nueva Central MDF** | **A / R** | I | **S** (Determina contrata zonificada según MDF) |
| **3. Persistencia Atómica Territorial** | I | I | **S** (Actualiza expediente y refresca grilla) |
| **4. Asentamiento de Auditoría** | I | I | **S** (Registra usuario y marca temporal de cambio) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Autenticación RBAC
1. **Autenticación y Autorización RBAC:** Sesión activa con el Permiso DB `182` (**`Bandeja Cotización Sisegos`**, Menú Padre `230` - `Cotización`, Módulo `2` - Red Fija), asignado normativamente a **`GESTOR DE OBRA` (Perfil Gestor de Cotizaciones / TDP [92] - TDP)**, **`ADMINISTRADOR` (Perfil Administrador TDP [4])** y **`TERRITORIO_INGENIERIA_GESTOR` (Perfil Auditor Financiero [145])**.
2. **Estado Operativo Modificable:** El expediente de cotización debe encontrarse en estado `PDT COTIZACION` o en revisión técnica.
3. **Catálogo de Centrales Técnicas MDF:** Listado maestro de centrales telefónicas de planta externa con su matriz de cobertura territorial y contrata adjudicada.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Apertura del Diálogo Modal de Reasignación
1. En la grilla principal `/getBandejaCotizacionIndividual`, el gestor localiza la cotización a reasignar y pulsa el control de edición de central en la columna de acciones.
2. La interfaz captura los atributos `data-codigo_cotizacion` y `data-id_central`.
3. El frontend consulta al backend `/getMdfCotizacionInd` para obtener el listado depurado de centrales MDF disponibles.
4. El sistema puebla el selector `#cmbMdf` y despliega la ventana modal `#modalEditarEmpresaColab`.

### 3.2 Selección Territorial y Confirmación
1. El gestor selecciona la nueva central MDF en `#cmbMdf`.
2. El sistema determina de forma desasistida la nueva Empresa Colaboradora (EECC) responsable vinculada a la cobertura territorial de dicha central (`RN-FIJ-016`).
3. El operador pulsa el botón *"Guardar"*.

### 3.3 Procesamiento Transaccional en Backend (`/updateEmpresaColab`)
1. El cliente transmite la petición con `{codCotizacion, idCentral, distrito}` hacia `/updateEmpresaColab`.
2. El controlador backend valida la presencia de los parámetros obligatorios.
3. El modelo de datos ejecuta la sentencia de actualización atómica:
   - Actualiza la central asignada (`idCentral`) en `planobra` y `cotizacion_analisis`.
   - Actualiza la contratista responsable (`idEmpresaColab`) según la matriz de zonificación técnica.
   - Asienta el registro inmutable de auditoría con la identidad del gestor modificador y fecha exacta.
4. El backend regenera la grilla de cotizaciones y retorna la respuesta estructurada:
   - Estado de salida exitoso (`error = 0`).
   - Mensaje de confirmación: `"Se actualizó correctamente"`.
   - Grilla HTML actualizada (`tablaBanCotizacion`).

### 3.4 Actualización Visual en Consola
1. El cliente recibe la respuesta favorable, cierra la ventana modal `#modalEditarEmpresaColab` e inyecta la grilla regenerada en `#contTabla`.
2. Reinicializa el componente DataTables (`#data-table`).
3. Despliega la notificación flotante de éxito: *«Operación Éxitosa. Se actualizó correctamente»*.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Reasignación de Central]) --> ClicEditar["Gestor Pulsa Control de Edición de Central en Grilla"]
    ClicEditar --> CargarCentrales["Consultar Catálogo de Centrales Técnicas MDF"]
    CargarCentrales --> DesplegarModal["Desplegar Modal de Reasignación con Central Actual"]
    
    DesplegarModal --> SeleccionarMDF["Gestor Selecciona Nueva Central Telefónica MDF"]
    SeleccionarMDF --> EvaluarSeleccion{"¿Central Seleccionada Válida y Distinta de Vacío?"}
    
    EvaluarSeleccion -- "No" --> AlertaInvalida["Exigir Selección de Central Válida"]
    AlertaInvalida --> DesplegarModal
    
    EvaluarSeleccion -- "Sí" --> ClicGuardar["Operador Pulsa Botón Guardar"]
    ClicGuardar --> DeterminarEECC["Determinar Contratista Zonificada según Matriz Territorial"]
    
    DeterminarEECC --> PersistirBaseDatos["Actualizar Central y Contrata en Base de Datos"]
    PersistirBaseDatos --> AsentarAuditoria["Registrar Asiento de Modificación Territorial en Bitácora"]
    
    AsentarAuditoria --> RefrescarGrilla["Regenerar Grilla y Notificar Actualización Exitosa"]
    RefrescarGrilla --> CerrarModal["Cerrar Modal y Restituir Foco en Consola Principal"]
    CerrarModal --> FinExito([🔴 Fin: Reasignación Territorial Concluida])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP
    participant UI as Consola Web (/getBandejaCotizacionIndividual)
    participant Modal as Modal Reasignación (#modalEditarEmpresaColab)
    participant Backend as Controlador de Cotizaciones
    participant Repositorio as Repositorio Base de Datos

    Gestor->>UI: Clic en editar central de una cotización
    UI->>Backend: Solicita catálogo de centrales MDF (/getMdfCotizacionInd)
    Backend->>Repositorio: Consulta centrales activas de planta externa
    Repositorio-->>Backend: Retorna catálogo de centrales
    Backend-->>UI: Retorna opciones de selector #cmbMdf
    UI->>Modal: Despliega ventana modal con central preseleccionada
    
    Gestor->>Modal: Selecciona nueva Central MDF y pulsa Guardar
    Modal->>Backend: Transmite {codCotizacion, idCentral, distrito}
    Backend->>Repositorio: Actualiza central y contrata en planobra y cotizacion_analisis
    Backend->>Repositorio: Registra evento de auditoría con usuario en sesión
    Backend->>Backend: Regenera grilla de cotizaciones actualizada
    Backend-->>UI: Retorna confirmación de éxito y nueva grilla HTML
    UI->>Modal: Cierra ventana modal
    UI->>UI: Refresca #contTabla y reinicializa DataTables
    UI-->>Gestor: Despliega notificación: "Se actualizó correctamente"
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/getMdfCotizacionInd` | Recuperación del combo estructurado de centrales MDF |
| **Consola Web** | Petición Asíncrona POST | `/updateEmpresaColab` | Persistencia de la nueva central y contratista asociada |
| **Controlador Orquestador** | PHP CodeIgniter | `C_bandeja_cotizacion_individual -> updateEmpresaColab` | Validación de parámetros y delegación a capa de datos |
| **Modelo de Cotización** | Actualización Relacional | `m_bandeja_cotizacion_individual -> updateEmpresaColab` | Sentencia DML de actualización territorial |
| **Componente UI** | Ventana Modal Bootstrap | `#modalEditarEmpresaColab` | Diálogo flotante con selector de central MDF |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión** | `MSG-FIJ-001` | Sesión inactiva al ejecutar reasignación | Mesa de Ayuda / Soporte de Acceso | Redirecciona al login del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 182 | Seguridad y Accesos TI | Inhabilita controles de edición territorial | `"Acceso denegado: Se requiere Permiso DB 182 para gestionar cotizaciones individuales de Sisegos."` |
| **Fallo en Actualización de Central** | `MSG-FIJ-097` | Error de escritura relacional al persistir | Soporte Técnico / Base de Datos | Revierte la operación y emite alerta de error | `"Error Interno"` |
| **Reasignación Exitosa** | `MSG-FIJ-767` | Central y contratista actualizadas con éxito | Gestión de Operaciones | Refresca grilla y notifica conformidad | `"La asignación de central MDF y empresa colaboradora fue actualizada correctamente."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** La reasignación exige rol autorizado con Permiso DB `182`.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo cambio territorial registra usuario, fecha y estado previo en bitácoras.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** La cotización preserva su estado operativo durante la reasignación territorial.
- **`RN-FIJ-016` (Auditoría de Reasignaciones Territoriales):** El cambio de central MDF actualiza de forma obligatoria y consistente la EECC responsable del expediente.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 2: Reasignación Territorial de Central MDF y Contratista [HU-FIJ-033-02]
* **Propósito Operativo:** Permitir la modificación de central telefónica técnica y la actualización desasistida de la contratista asignada para optimizar la cobertura de planta externa.
* **Criterios de Entrada:** Selección de una cotización individual en la grilla `/getBandejaCotizacionIndividual`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Carga de Centrales:** Recupera catálogo de centrales técnicas activas.
  - **Eje 2: Determinación Territorial:** Identifica la EECC zonificada correspondiente a la nueva central elegida.
  - **Eje 3: Persistencia Atómica:** Actualiza `planobra` y `cotizacion_analisis` con trazabilidad de usuario.
  - **Eje 4: Refresco Visual:** Actualiza la grilla reactiva sin pérdida de contexto operativo.
* **Resultado y Efecto de Negocio:** Expediente reasignado territorialmente y adjudicado a la contrata correcta para formulación de costos.
* 📌 **Traza Legacy de Verificación:** Controlador `C_bandeja_cotizacion_individual.php` (`getMdfCotizacionInd()`, `updateEmpresaColab()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Trabajo de la Contrata Adjudicataria:** El expediente pasa a ser visible en la bandeja de la nueva EECC para el cálculo de costos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Reasignación Exitosa de Central MDF
* **Dado que** el Gestor de Obra interactúa con una cotización en `/getBandejaCotizacionIndividual`,
* **Cuando** abre el modal `#modalEditarEmpresaColab`, selecciona una nueva Central MDF y presiona Guardar,
* **Entonces** el sistema actualiza la central y la contratista en base de datos, refresca la grilla reflejando la nueva asignación y despliega la notificación de éxito.

#### Escenario 2: Restricción ante Sesión Caducada
* **Dado que** la sesión del operador ha expirado mientras mantiene el modal abierto,
* **Cuando** pulsa Guardar,
* **Entonces** el sistema intercepta la operación, no altera la base de datos y redirige a la pantalla de login.
