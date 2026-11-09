---
flow_id: "FL-FIJ-SUB-044-01-CONSULTA-GRILLA-SISEGO"
name: "Sub-Flujo de Consulta y Filtrado Multicriterio de Cotizaciones Sisegos"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 185
permission_parent_id: 230
module_id: 2
route: "/filtrarTablaConsultaCotizacion"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
child_stories:
  - "HU-FIJ-044-01"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "SUPERVISOR OBRA EECC Perfil Analista de Cotizaciones [91]"
  - "EJECUTIVO COMERCIAL SISEGO Perfil Validador Sisegos [95]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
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
    - "HU-FIJ-044-01"
legacy_trace:
  route: "/filtrarTablaConsultaCotizacion"
  controller: "C_consulta_cotizacion_individual"
  method: "index"
  permission_db_id: 185
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_consulta_cotizacion_individual"]
---

# Sub-Flujo de Consulta y Filtrado Multicriterio de Cotizaciones Sisegos (`/filtrarTablaConsultaCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-SUB-044-01-CONSULTA-GRILLA-SISEGO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso DB:** Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95]. | **Ruta:** `/filtrarTablaConsultaCotizacion`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`sisegos-consultar_cotizacion.md`](../sisegos-consultar_cotizacion.md)  
> **Historias Hijas:** `HU-FIJ-044-01`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-017`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la consulta y filtrado multicriterio de expedientes de cotizaciones formuladas para requerimientos comerciales corporativos procedentes del sistema Sisegos. Este subproceso permite a los gestores de Telefónica, supervisores de contrata y ejecutivos comerciales parametrizar búsquedas combinadas (por código Sisego, código de cotización, subproyecto, empresa colaboradora y rango de fechas), ejecutando consultas relacionales sobre las solicitudes registradas y desplegando una grilla interactiva DataTables para supervisar el avance presupuestal y de atención técnica.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Supervisor EECC Perfil Analista de Cotizaciones [91] | Ejecutivo Comercial Perfil Validador Sisegos [95] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Parametrización de Criterios de Búsqueda** | **A / R** | **R** | **R** | **S** (Popula combos de filtro) |
| **2. Consulta de Expedientes Sisegos** | **A / R** | **R** | **R** | **S** (Filtra en base de datos) |
| **3. Renderizado de Grilla de Resultados** | I | I | I | **S** (Estructura grilla interactiva) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
3. **Existencia de Requerimientos:** Expedientes registrados en el maestro relacional de Sisegos (`sisego_planobra`).
4. **Naturaleza Informativa (`RN-FIJ-017`):** La operación de consulta es estrictamente de lectura y no genera alteraciones transaccionales sobre los expedientes.

### 2.2 Catálogos de Filtrado de Dominio
- **Subproyectos de Sisegos (`subproyecto`):** Tipologías de obras comerciales de clientes corporativos.
- **Empresas Colaboradoras (`empresacolab`):** Contratistas habilitadas para el despliegue de infraestructura.
- **Jefaturas Zonales (`jefatura`):** Demarcaciones geográficas territoriales a nivel nacional.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Captura de Filtros en Consola
1. El usuario accede a la consola de consulta `/getConsultaCotizacionInd`.
2. El sistema valida los privilegios del operador (Permiso DB 185) y renderiza los selectores de cabecera:
   - `#sisego`: Campo de texto para búsqueda directa por código Sisego.
   - `#codigo_form`: Campo de texto para búsqueda por código de cotización / cluster.
   - `#selectSubProyecto`: Selector desplegable de subproyectos.
   - `#cmbEmpresaColab`: Selector de Empresa Colaboradora.
   - `#cmbJefatura`: Selector de jefatura zonal.
   - `#fechaInicioFiltro` y `#fechaFinFiltro`: Selectores de rango temporal de registro.
3. El operador define los parámetros y pulsa el botón de búsqueda.

### 3.2 Estructura Canónica de la Grilla de Resultados
El backend procesa los filtros y retorna una estructura tabular interactiva:

| Nro. | Encabezado en Grilla | Tipo de Control UI | Significado Funcional y Lógica de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `SISEGO` | Enlace / Texto | Código del requerimiento comercial Sisego. Al hacer clic abre la ficha del cliente. |
| **2** | `COTIZACIÓN` | Texto | Código identificador de la cotización individual o cluster de obra. |
| **3** | `SUBPROYECTO` | Texto | Nombre descriptivo del subproyecto de Red Fija asociado. |
| **4** | `CLIENTE` | Texto | Razón social o denominación comercial del cliente corporativo. |
| **5** | `EECC` | Texto | Empresa Colaboradora (contrata) asignada para formular la propuesta. |
| **6** | `JEFATURA` | Texto | Jurisdicción territorial técnica responsable. |
| **7** | `ESTADO` | Badge / Texto | Estado operativo de la cotización: `PDT COTIZACION`, `PDT APROBACION`, `APROBADO`, `RECHAZADO`. |
| **8** | `FECHA REGISTRO` | Timestamp | Fecha y hora en la que se generó la solicitud en el sistema. |
| **9** | `HISTORIAL` | Botón Ícono | Control para abrir el modal de auditoría de movimientos y motivos de rechazo. |
| **10** | `ARCHIVOS` | Botón Ícono | Control para abrir el modal de descarga de paquetes KML y evidencias en ZIP. |

4. El frontend renderiza los datos en `#data-table` con paginación y ordenamiento dinámico.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consulta Sisego"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarFiltros["Cargar Selectores de Búsqueda (Subproyecto, EECC, Jefatura)"]
    CargarFiltros --> FormFiltros["Ingresar Criterios Paramétricos de Búsqueda"]
    FormFiltros --> ClicBuscar["Accionar Disparador de Búsqueda"]
    
    ClicBuscar --> EjecutarQuery["Consultar Expedientes Sisegos en Repositorio Relacional"]
    EjecutarQuery --> RenderGrilla["Compilar y Desplegar Grilla DataTables de 10 Columnas"]
    RenderGrilla --> Fin(["🔴 Fin: Cartera Sisego Desplegada para Inspección"])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / EECC / Comercial
    participant UI as Consola Web (/getConsultaCotizacionInd)
    participant Backend as Controlador C_consulta_cotizacion_individual
    participant DB as Modelo m_bandeja_cotizacion_individual

    Operador->>UI: Accede y define filtros de búsqueda
    UI->>Backend: Dispara consulta asíncrona de cotizaciones con filtros aplicados
    Backend->>Backend: Verifica sesión y Permiso DB 185: "Consultar Cotización Sisegos"
    Backend->>DB: Consulta requerimientos en sisego_planobra con filtros dados
    DB-->>Backend: Retorna expedientes con estados comerciales y fechas
    Backend->>Backend: Ensambla estructura canónica de resultados
    Backend-->>UI: Entrega tabla formateada
    UI->>UI: Inicializa DataTables con controles interactivos
    UI-->>Operador: Muestra grilla para auditoría y navegación
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Enlace GET / AJAX POST | `/filtrarTablaConsultaCotizacion` | Carga de bandeja y filtrado paramétrico |
| **Controlador** | PHP CodeIgniter | `C_consulta_cotizacion_individual -> filtrarTablaConsultaCotizacion` | Orquestación de consulta y armado de grilla |
| **Modelo Relacional** | Capa de Datos | `m_bandeja_cotizacion_individual` | Extracción relacional de solicitudes Sisegos |
| **Repositorio Maestro** | Base de Datos | `sisego_planobra` / `subproyecto` | Almacén de expedientes comerciales y técnicos |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión** | `MSG-FIJ-851` | Sesión inactiva al ejecutar la búsqueda | Seguridad y Accesos TI | Redirecciona a pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Permisos Insuficientes** | `MSG-FIJ-852` | Operador sin Permiso DB 185 asignado | Seguridad y Accesos TI | Inhabilita la consola y bloquea consultas | `"Acceso denegado: Se requiere Permiso DB 185 para consultar cotizaciones Sisegos."` |
| **Sin Coincidencias** | `MSG-FIJ-853` | Búsqueda sin registros coincidentes en base de datos | Operaciones Sisegos | Renderiza grilla vacía con mensaje informativo | `"No se encontró información técnica ni comercial para el código Sisego ingresado."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión corporativa activa y asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo acceso a la consola de consulta queda registrado en las bitácoras pasivas de trazabilidad.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** La consulta refleja fidedignamente los estados operativos del requerimiento en su ciclo de vida.
- **`RN-FIJ-017` (Carácter Informativo No Mutacional):** La bandeja actúa exclusivamente como visor de supervisión sin alterar estados de obra directamente.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones Sisegos [HU-FIJ-044-01]
* **Propósito Operativo:** Proveer al usuario una consola consolidada y filtrable para supervisar las solicitudes comerciales Sisegos y el avance de sus cotizaciones.
* **Criterios de Entrada:** Operador autenticado con Permiso DB 185: "Consultar Cotización Sisegos". Parámetros de búsqueda opcionales.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Verificación de Privilegios:** Valida asignación del Permiso DB 185 y perfiles autorizados (Gestor de Obra 92, Supervisor EECC 91, Ejecutivo Comercial 95).
  - **Eje 2: Extracción Paramétrica:** Filtra registros en `sisego_planobra` por código Sisego, cluster, subproyecto, contratista y rango de fechas.
  - **Eje 3: Presentación Canónica:** Renderiza grilla DataTables con enlaces a ficha de cliente, historial y descarga de sustentos.
* **Resultado y Efecto de Negocio:** Supervisión unificada y ágil de solicitudes corporativas Sisegos.
* 📌 **Traza Legacy de Verificación:** Controlador `C_consulta_cotizacion_individual.php` (`filtrarTablaConsultaCotizacion`), modelo `m_bandeja_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Ficha Comercial:** Punto de entrada para la inspección detallada de datos del cliente corporativo.
2. **Historial de Movimientos:** Acceso a la trazabilidad cronológica de transiciones y rechazos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa con Resultados Coincidentes
* **Dado que** el operador accede con Permiso DB 185 a la consola de consulta,
* **Cuando** ingresa un código Sisego válido y pulsa Buscar,
* **Entonces** el sistema recupera los datos de `sisego_planobra` y renderiza la grilla con los datos de cliente, estado comercial y opciones de auditoría.

#### Escenario 2: Restricción por Permisos Insuficientes
* **Dado que** un usuario sin Permiso DB 185 intenta ingresar a `/getConsultaCotizacionInd`,
* **Cuando** el sistema procesa la solicitud,
* **Entonces** deniega el acceso con la alerta `MSG-FIJ-852` y redirige a la pantalla de login.
