---
flow_id: "FL-FIJ-SUB-044-04-DESCARGA-EXPEDIENTE-KML-ZIP"
name: "Sub-Flujo de Empaquetamiento y Descarga de Expediente Técnico KML en ZIP"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 185
permission_parent_id: 230
module_id: 2
route: "/zipArchivosForm"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_cotizacion/M_Sisego_Kml"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
child_stories:
  - "HU-FIJ-044-04"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "SUPERVISOR OBRA EECC Perfil Analista de Cotizaciones [91]"
  - "EJECUTIVO COMERCIAL SISEGO Perfil Validador Sisegos [95]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-019"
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
  route: "/zipArchivosForm"
  controller: "C_carga_archivo_robot"
  method: "zipArchivosForm"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Empaquetamiento y Descarga de Expediente Técnico KML en ZIP (`/zipArchivosForm`)

> **Identificador del Flujo:** `FL-FIJ-SUB-044-04-DESCARGA-EXPEDIENTE-KML-ZIP`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso DB:** Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95]. | **Ruta:** `/zipArchivosForm`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`sisegos-consultar_cotizacion.md`](../sisegos-consultar_cotizacion.md)  
> **Historias Hijas:** `HU-FIJ-044-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-019`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la localización, verificación de integridad física, compresión dinámica y descarga del expediente técnico documental adjunto a una cotización Sisego. Este subproceso permite a los gestores de Telefónica y supervisores de contrata recuperar en un único archivo comprimido ZIP los planos de recorrido de red georreferenciados en formato KML, memorias descriptivas de factibilidad y sustentos técnicos de diseño cargados en el repositorio de archivos del sistema.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Supervisor EECC Perfil Analista de Cotizaciones [91] | Ejecutivo Comercial Perfil Validador Sisegos [95] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Descarga de Archivos Técnicos** | **A / R** | **R** | - | **S** (Recibe `codigo_cot`) |
| **2. Verificación de Integridad y Empaquetado ZIP** | I | I | - | **A / R** (Valida KMLs y comprime) |
| **3. Entrega de Stream de Descarga** | I | I | - | **S** (Sirve archivo binario ZIP) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
3. **Identificador Válido:** Código de requerimiento (`codigo_cot`) seleccionado en grilla.
4. **Disponibilidad Documental (`RN-FIJ-019`):** Existencia física comprobada de los archivos técnicos en el sistema de almacenamiento.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Disparo desde la Grilla Principal
1. En la fila del expediente en `/getConsultaCotizacionInd`, el operador localiza la columna de documentos y pulsa el botón *"Descargar Documentos ZIP"*.
2. El frontend captura el identificador del requerimiento (`codigo_cot`) y remite la petición asíncrona hacia `/zipArchivosForm`.

### 3.2 Estructura Canónica del Paquete Comprimido ZIP
El backend ejecuta la verificación documental mediante el modelo `M_Sisego_Kml` e integra los siguientes componentes en el contenedor ZIP:

| Nro. | Componente en el Archivo ZIP | Formato Físico | Significado Funcional y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `Plano Georreferenciado de Red` | Archivo `.kml` | Trazo cartográfico del recorrido de fibra óptica y postes desde la central MDF al predio. |
| **2** | `Memoria Descriptiva de Factibilidad` | Archivo `.pdf` | Justificación técnica del diseño civil, ocupación de canalizaciones y ferretería. |
| **3** | `Planilla de Metrados Valorizados` | Archivo `.xlsx` / `.pdf` | Resumen de partidas de Mano de Obra y Materiales cotizadas. |
| **4** | `Evidencias Fotográficas de Acceso` | Archivo `.jpg` / `.pdf` | Registro visual del predio, fachada y puntos de ingreso físico al inmueble. |

3. El servidor compila los archivos binarios en una carpeta temporal segura y genera el paquete comprimido `Sustento_Sisego_<codigo>.zip`.
4. Se transfiere el flujo de bytes hacia el navegador con los encabezados HTTP correspondientes para forzar la descarga en el cliente.
5. El navegador guarda el archivo localmente y el sistema purga los temporales en servidor.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Clic en Descargar Documentos ZIP"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> TransmitirId["Solicitar Archivos de Sustento por Identificador de Obra"]
    TransmitirId --> ConsultarStorage["Localizar Archivos KML y Memorias en Repositorio"]
    
    ConsultarStorage --> ValidarExistencia{"¿Existen Archivos Físicos Disponibles?"}
    ValidarExistencia -- "No" --> AlertaFalta["Emitir Alerta: Archivos Inexistentes (MSG-FIJ-855)"]
    AlertaFalta --> Fin(["🔴 Fin: Operación Cancelada"])
    
    ValidarExistencia -- "Sí" --> ComprimirZip["Empaquetar Binarios en Contenedor ZIP"]
    ComprimirZip --> TransmitirDescarga["Transmitir Stream de Descarga al Navegador"]
    TransmitirDescarga --> FinExito(["🔴 Fin: Paquete ZIP Descargado Conforme"])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / EECC
    participant UI as Consola Web (/getConsultaCotizacionInd)
    participant Backend as Controlador C_consulta_cotizacion_individual
    participant Model as Modelo M_Sisego_Kml
    participant Storage as Servidor de Archivos / Storage

    Operador->>UI: Clic en botón Descargar Documentos ZIP
    UI->>Backend: Solicita compresión y descarga de planos KML y memorias
    Backend->>Backend: Valida privilegios con Permiso DB 185
    Backend->>Model: Consulta rutas de archivos KML y sustentos
    Model-->>Backend: Retorna rutas físicas en almacenamiento
    Backend->>Storage: Verifica existencia de archivos binarios
    Storage-->>Backend: Confirma disponibilidad física
    Backend->>Backend: Comprime documentos en archivo ZIP temporal
    Backend-->>UI: Retorna stream de descarga con headers binarios
    UI-->>Operador: Inicia descarga de Sustento_Sisego_<codigo>.zip
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/zipArchivosForm` | Solicitud de compresión y descarga con `codigo_cot` |
| **Controlador** | PHP CodeIgniter | `C_consulta_cotizacion_individual -> zipArchivosForm` | Verificación de archivos y empaquetamiento ZIP |
| **Modelo KML** | Capa de Acceso a Datos | `mf_cotizacion/M_Sisego_Kml` | Consulta de nombres y rutas de planos KML |
| **Repositorio Archivos** | Sistema de Archivos | `/uploads/sisego/` | Almacén seguro de planos y memorias técnicas |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sin Archivos** | `MSG-FIJ-855` | Expediente sin planos KML ni evidencias en disco | Soporte Técnico / Archivos | Interrumpe la compresión y emite alerta | `"No se encontraron archivos de sustento (KML o memorias) para comprimir."` |
| **Caducidad de Sesión** | `MSG-FIJ-851` | Sesión inactiva al disparar la descarga | Seguridad y Accesos TI | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Identificador Nulo** | `MSG-FIJ-854` | Código de requerimiento nulo o vacío | Validación Funcional | Bloquea la petición y emite advertencia | `"El código de cluster o cotización proporcionado no es válido."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión corporativa activa y asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Toda descarga de paquetes documentales queda registrada en la bitácora pasiva del sistema.
- **`RN-FIJ-019` (Integridad de Descargas Comprimidas):** La generación del archivo ZIP debe verificar previamente la existencia física y legibilidad de los archivos binarios antes de iniciar la compresión.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Empaquetamiento y Descarga de Expediente Técnico KML en ZIP [HU-FIJ-044-04]
* **Propósito Operativo:** Proveer la capacidad de descargar en un archivo ZIP integrado todos los documentos técnicos de respaldo y planos KML asociados a una solicitud Sisego.
* **Criterios de Entrada:** Requerimiento seleccionado en grilla `/getConsultaCotizacionInd`. Clic en botón de descarga documental.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Preventiva:** Verifica parámetro `codigo_cot`.
  - **Eje 2: Verificación de Existencia Física:** Comprueba que al menos un archivo KML o memoria descriptiva exista físicamente en `/uploads/sisego/`.
  - **Eje 3: Streaming Binario:** Genera el ZIP temporal y transmite los bytes hacia el navegador con descarte posterior de temporales.
* **Resultado y Efecto de Negocio:** Disposición offline inmediata de los planos y especificaciones de red para auditoría técnica.
* 📌 **Traza Legacy de Verificación:** Controlador `C_consulta_cotizacion_individual.php` (`zipArchivosForm`), modelo `M_Sisego_Kml.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Auditoría Técnica de Campo:** Permite a los supervisores examinar los planos KML en herramientas GIS (Google Earth, QGIS).
2. **Archivo Histórico:** Respaldo documental del expediente comercial ante revisiones de auditoría corporativa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa de Archivos KML en ZIP
* **Dado que** una solicitud Sisego cuenta con planos KML registrados en disco,
* **Cuando** el operador acciona *"Descargar Documentos ZIP"*,
* **Entonces** el sistema comprime los archivos en un contenedor ZIP y entrega el flujo de descarga directa al navegador.

#### Escenario 2: Interrupción por Inexistencia de Archivos
* **Dado que** una solicitud no cuenta con planos KML cargados en el almacenamiento,
* **Cuando** el operador solicita la compresión,
* **Entonces** el sistema interrumpe la operación y emite la alerta preventiva `"No se encontraron archivos de sustento (KML o memorias) para comprimir."` (`MSG-FIJ-855`).
