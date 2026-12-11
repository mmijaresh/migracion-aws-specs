---
flow_id: "FL-FIJ-SUB-042-02-AUDITORIA-EVIDENCIAS-METRADOS"
name: "Sub-Flujo de Auditoría Documental y Descarga de Expediente de Evidencias"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 115
permission_parent_id: 230
module_id: 2
route: "/valCoti/evidencias"
legacy_controller: "cf_cotizacion/C_validar_cotizacion"
legacy_view: "vf_cotizacion/v_validar_cotizacion"
legacy_model: "mf_cotizacion/m_validar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
child_stories:
  - "HU-FIJ-042-02"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC - PROVEEDOR)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-VAL-04"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "carga_masiva", "robot"]
legacy_trace:
  route: "/valCoti/evidencias"
  controller: "C_carga_archivo_robot"
  method: "evidencias"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Auditoría Documental y Descarga de Expediente de Evidencias (`/valCoti/evidencias`)

> **Identificador del Flujo:** `FL-FIJ-SUB-042-02-AUDITORIA-EVIDENCIAS-METRADOS`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso DB:** Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). | **Ruta:** `/valCoti/evidencias`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-validar_cotizacion_red.md`](../cotizacion-validar_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-042-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-VAL-04`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la inspección forense, auditoría técnica y descarga de los archivos de sustento, memorias de cálculo y evidencias documentales cargadas por la empresa colaboradora en el módulo de registro. Este subproceso asegura que el Gestor de Obra de Telefónica fiscalice la consistencia física entre los metrados cotizados y los documentos técnicos adjuntos (formatos PDF, ZIP o libros de cálculo) antes de emitir cualquier dictamen resolutivo en la plataforma.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | HubLean Core / Backend |
|---|:---:|:---:|:---:|
| **1. Solicitud de Descarga de Archivo de Sustento** | **A / R** | - | **S** (Localiza archivo en repositorio seguro) |
| **2. Auditoría Documental de Metrados y Partidas** | **A / R** | I (Sustentante) | - |
| **3. Consulta Especializada de Costos por UIP (Emergencias)** | **A / R** | - | **S** (Recupera matriz de partidas paquetizadas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión activa con rol de Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
3. **Disponibilidad Documental (`RN-VAL-04`):** El expediente debe contar con archivo de sustento cargado en el repositorio de evidencias bajo ruta formal de almacenamiento (`/uploads/evidencias/<itemplan>/`).

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Disparo de Descarga desde la Primera Columna
1. En la grilla de validación (`/valCoti`), el Gestor TDP localiza la fila del Itemplan a inspeccionar.
2. En la columna 1, el operador visualiza el control de evidencia:
   - Para obras convencionales de Red Fija: Ícono de descarga de archivo (PDF/ZIP).
   - Para obras del proyecto Emergencias (`idProyecto == 21`): Ícono de ojo interactivo que complementa la descarga con la visualización del Costo por UIP.
3. El operador acciona el control de descarga o inspección.

### 3.2 Estructura Canónica del Modal de Evidencias (`#data-table2` / `makeHTMLTablaEvidencias`)
El sistema procesa la petición y estructura los archivos de sustento asociados en una grilla tabular canónica:

| Nro. | Encabezado en Modal | Tipo de Control UI | Significado Funcional y Lógica de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `TIPO ARCHIVO` | Ícono de Archivo | Identificador visual del formato documental (ícono de PDF, ZIP o Libro Excel). |
| **2** | `NOMBRE ARCHIVO` | Texto | Nombre físico del archivo cargado por la contrata en el repositorio (`nombre_archivo`). |
| **3** | `FECHA REGISTRO` | Timestamp | Fecha y hora en la que la EECC cargó el archivo de sustento (`YYYY-MM-DD HH:MM:SS`). |
| **4** | `USUARIO REGISTRO` | Texto | Identificador del operador de la contrata responsable de la subida documental. |
| **5** | `ACCIÓN` | Botón Descarga / Ojo | Control para disparar la descarga directa del archivo o consultar el desglose de Costo por UIP. |

### 3.3 Procesamiento y Entrega de Archivos en Backend
1. El backend procesa la petición recibiendo el identificador de la obra (`itemplan`).
2. El sistema consulta en base de datos la ruta física y el nombre del archivo registrado en la cotización (`m_validar_cotizacion -> getFileCotizacion`).
3. El servidor transmite el archivo de evidencia hacia el navegador mediante transferencia segura de datos o empaquetamiento ZIP si consta de múltiples anexos (`zipTempFiles()`).
4. El navegador inicia la descarga local del archivo para revisión offline del gestor.

### 3.4 Fiscalización y Validación de Concordancia
1. El Gestor TDP abre el archivo de sustento e inspecciona las partidas técnicas, memorias de diseño y cotizaciones de materiales.
2. Si los metrados respaldan los montos ingresados en la grilla (`MONTO MO` y `MONTO MAT`), el gestor procede hacia el subflujo de aprobación.
3. Si detecta sobrecostos, omisiones o incongruencias técnicas, el gestor deriva hacia el subflujo de devolución o rechazo definitivo.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Selección de Evidencia en Grilla"]) --> Auth["Verificar Autenticación y Privilegios del Gestor"]
    Auth --> IdentificarObra["Localizar Itemplan en Grilla de Validación"]
    IdentificarObra --> ClicIcono["Accionar Control de Descarga en Columna 1"]
    
    ClicIcono --> EvaluarTipo{"¿Pertenece al Proyecto Emergencias?"}
    EvaluarTipo -- "Sí" --> DesplegarUIP["Exponer Visor de Costos por UIP"]
    EvaluarTipo -- "No" --> ResolverRuta["Recuperar Ruta del Archivo en Repositorio"]
    DesplegarUIP --> ResolverRuta
    
    ResolverRuta --> TransmitirArchivo["Transmitir Archivo Técnico (PDF/ZIP) al Navegador"]
    TransmitirArchivo --> AuditoriaGestor["Gestor Fiscaliza Concordancia de Metrados vs Montos Cotizados"]
    
    AuditoriaGestor --> Evaluacion{"¿Sustento Técnico Conforme?"}
    Evaluacion -- "Conforme" --> ProcederAprobacion["Habilitar Camino de Aprobación Formal"]
    Evaluacion -- "Incongruente" --> ProcederObservacion["Habilitar Camino de Devolución o Rechazo"]
    
    ProcederAprobacion --> Fin(["🔴 Fin: Expediente Auditado y Listo para Dictamen"])
    ProcederObservacion --> Fin
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92]
    participant UI as Consola Web (/valCoti)
    participant Backend as Controlador C_validar_cotizacion
    participant Storage as Repositorio de Archivos / Evidencias
    participant DB as Modelo m_validar_cotizacion

    Gestor->>UI: Clic en ícono de archivo en columna 1
    UI->>Backend: Solicita descarga de evidencia por Itemplan
    Backend->>DB: Consulta metadatos y nombre del archivo de cotización
    DB-->>Backend: Retorna ruta y nombre del archivo adjunto
    Backend->>Storage: Recupera binario de archivo desde el almacenamiento
    Storage-->>Backend: Entrega flujo de bytes del documento
    Backend-->>UI: Transmite archivo al navegador con headers de descarga
    UI-->>Gestor: Descarga local de archivo (PDF/ZIP/XLSX)
    Gestor->>Gestor: Audita partidas y metrados para fundamentar su dictamen
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Enlace / Petición HTTP | `/valCoti/evidencias` | Disparo de descarga de archivo técnico |
| **Controlador** | PHP CodeIgniter | `C_validar_cotizacion -> makeHTMLTablaEvidencias` | Localización de evidencias y empaquetamiento ZIP |
| **Repositorio Archivos** | Sistema de Archivos / Storage | Directorio de Evidencias (`/uploads/evidencias/`) | Almacenamiento seguro de memorias de cálculo |
| **Modelo Relacional** | Motor Transaccional | `m_validar_cotizacion -> getFileCotizacion` | Consulta de nombre y ruta de evidencia registrada |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Archivo No Localizado** | `MSG-FIJ-086` | Evidencia física inexistente en el almacenamiento | Soporte Técnico / Infraestructura | Emite alerta y notifica inconsistencia de archivo | `"El archivo de sustento técnico no se encuentra disponible en el repositorio."` |
| **Caducidad de Sesión** | `MSG-FIJ-841` | Sesión inactiva al intentar descargar el documento | Seguridad y Accesos TI | Redirecciona al login bloqueando la descarga | `"Su sesión ha expirado, ingrese nuevamente!!"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** La descarga de sustentos técnicos queda registrada en la bitácora pasiva del sistema.
- **`RN-VAL-04` (Auditoría Previa Mandatoria de Evidencias):** Ninguna cotización debe ser dictaminada sin la revisión previa del sustento documental adjunto por la contrata.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría Documental y Descarga de Expediente de Evidencias [HU-FIJ-042-02]
* **Propósito Operativo:** Proveer al Gestor de Telefónica el mecanismo para descargar, visualizar y auditar los archivos técnicos que justifican la propuesta presupuestal de la contrata.
* **Criterios de Entrada:** Obra cotizada en grilla `/valCoti`. Clic en ícono de la primera columna.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Resolución de Ubicación:** Recupera la ruta física y formato del archivo asociado al Itemplan.
  - **Eje 2: Soporte para Casos Especiales:** Expone visor de Costo por UIP si la obra corresponde a Emergencias (`idProyecto == 21`).
  - **Eje 3: Streaming Seguro:** Descarga directa o empaquetamiento ZIP si consta de múltiples documentos.
* **Resultado y Efecto de Negocio:** Transparencia técnica y respaldo documental mandatorio antes de la resolución financiera.
* 📌 **Traza Legacy de Verificación:** Controlador `C_validar_cotizacion.php` (`makeHTMLTablaEvidencias()`, `zipTempFiles()`), modelo `m_validar_cotizacion.php` y vista `v_validar_cotizacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Subflujo de Aprobación:** Requiere auditoría documental positiva de los metrados para dar curso a la emisión de Orden de Compra.
2. **Subflujo de Devolución:** Utiliza las inconsistencias documentales detectadas como sustento obligatorio para devolver la cotización a la contrata.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa de Archivo de Sustento Técnico
* **Dado que** el Gestor de Obra visualiza una cotización en `/valCoti`,
* **Cuando** hace clic sobre el ícono de archivo en la primera columna,
* **Entonces** el sistema localiza el documento en el repositorio seguro e inicia la descarga directa del archivo técnico en el navegador.

#### Escenario 2: Inspección Especializada en Obras de Emergencias
* **Dado que** una obra pertenece al proyecto Emergencias (`idProyecto == 21`),
* **Cuando** el operador consulta la primera columna,
* **Entonces** la grilla presenta adicionalmente el ícono de ojo para visualizar la matriz de Costo por UIP de la cotización.
