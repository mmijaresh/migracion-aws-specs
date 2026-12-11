---
flow_id: "FL-FIJ-SUB-044-02-FICHA-CLIENTE-SISEGO"
name: "Sub-Flujo de Inspección de Ficha Comercial y Técnica del Cliente Sisego"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 185
permission_parent_id: 230
module_id: 2
route: "/getDataDetalleCotizacionSisego"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
child_stories:
  - "HU-FIJ-044-02"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "SUPERVISOR OBRA EECC Perfil Analista de Cotizaciones [91]"
  - "EJECUTIVO COMERCIAL SISEGO Perfil Validador Sisegos [95]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
  - "RN-FIJ-018"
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
    - "HU-FIJ-044-02"
legacy_trace:
  route: "/getDataDetalleCotizacionSisego"
  controller: "C_consulta_cotizacion_individual"
  method: "index"
  permission_db_id: 185
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_consulta_cotizacion_individual"]
---

# Sub-Flujo de Inspección de Ficha Comercial y Técnica del Cliente Sisego (`/getDataDetalleCotizacionSisego`)

> **Identificador del Flujo:** `FL-FIJ-SUB-044-02-FICHA-CLIENTE-SISEGO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso DB:** Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95]. | **Ruta:** `/getDataDetalleCotizacionSisego`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`sisegos-consultar_cotizacion.md`](../sisegos-consultar_cotizacion.md)  
> **Historias Hijas:** `HU-FIJ-044-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la apertura, consulta e inspección forense de la ficha técnica y comercial del cliente corporativo vinculado a una solicitud comercial de Sisegos. Este subproceso permite al operador abrir una ventana modal interactiva (`#modalDatosSisegos`) al hacer clic en el identificador de la solicitud, recuperando en tiempo real desde el repositorio relacional (`sisego_planobra`) los datos descriptivos del inmueble, demarcación zonal, central MDF asignada, coordenadas geográficas y contactos comerciales para asegurar la viabilidad del servicio antes de comprometer recursos en campo.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Supervisor EECC Perfil Analista de Cotizaciones [91] | Ejecutivo Comercial Perfil Validador Sisegos [95] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Consulta de Ficha Comercial** | **A / R** | **R** | **R** | **S** (Recibe identificador `codigo_cot`) |
| **2. Recuperación de Atributos de Cliente y Red** | I | I | I | **A / R** (Consulta `sisego_planobra` y `central`) |
| **3. Renderizado de Ficha Modal en Consola** | I | I | I | **S** (Pobla campos de `#modalDatosSisegos`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
3. **Identificador Válido:** Código de requerimiento comercial (`codigo_cot`) seleccionado desde la grilla de consulta.
4. **Integridad de Datos (`RN-FIJ-015`):** El registro en `sisego_planobra` debe contener razón social, dirección y datos geográficos.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Disparo desde la Grilla Principal
1. En la grilla de cotizaciones `/getConsultaCotizacionInd`, el operador localiza el expediente y pulsa el enlace del código Sisego en la columna 1.
2. El frontend captura el identificador del requerimiento (`codigo_cot`) e invoca la petición asíncrona hacia `/getDataDetalleCotizacionSisego`.

### 3.2 Estructura Canónica de la Ficha Comercial (`#modalDatosSisegos`)
El backend consulta el modelo relacional `m_bandeja_cotizacion_individual` y retorna la ficha técnica estructurada en los siguientes atributos de negocio:

| Nro. | Atributo en Ficha | Tipo de Dato | Significado Funcional y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `Razón Social / Cliente` | Texto | Nombre o denominación legal de la empresa cliente solicitante. |
| **2** | `Dirección de Instalación` | Texto | Ubicación física exacta del predio donde se desplegará el servicio. |
| **3** | `Distrito / Provincia / Región`| Texto | Demarcación político-geográfica formal del suministro. |
| **4** | `Central MDF Asignada` | Texto | Nodo de distribución o repartidor principal responsable (`RN-FIJ-018`). |
| **5** | `Tipo de Cliente` | Texto | Clasificación del segmento comercial (ej. Corporativo, Pyme, Mayorista). |
| **6** | `Acceso al Cliente` | Texto | Facilidades técnicas y de acceso civil al predio (aéreo, subterráneo). |
| **7** | `Tendido Externo` | Texto | Descripción del recorrido de red troncal o de distribución requerido. |
| **8** | `Piso / Interior` | Texto | Identificador específico del piso, interior o sala técnica dentro del inmueble. |
| **9** | `Coordenadas (Lat / Long)` | Numérico | Coordenadas decimales georreferenciadas para localización cartográfica. |
| **10** | `Ejecutivo Comercial` | Texto | Nombre del ejecutivo de ventas responsable del requerimiento Sisego. |

3. El frontend despliega la ventana modal `#modalDatosSisegos` con los datos cargados en modo de solo lectura.
4. El operador examina la consistencia de los datos y pulsa el botón Cerrar para retomar la bandeja.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Clic en Código Sisego en Grilla"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> TransmitirId["Solicitar Ficha Comercial por Identificador de Cotización"]
    TransmitirId --> ConsultarBD["Recuperar Ficha Comercial desde sisego_planobra y central"]
    
    ConsultarBD --> EvaluarExistencia{"¿Se Hallaron Atributos de Cliente?"}
    EvaluarExistencia -- "No" --> AlertaFicha["Emitir Alerta: Datos No Disponibles (MSG-FIJ-854)"]
    AlertaFicha --> Fin(["🔴 Fin: Operación Cancelada"])
    
    EvaluarExistencia -- "Sí" --> PoblarModal["Inyectar Atributos en Componentes de #modalDatosSisegos"]
    PoblarModal --> DesplegarModal["Desplegar Ventana Modal Informativa en Consola"]
    DesplegarModal --> FinExito(["🔴 Fin: Ficha Comercial Auditada"])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / EECC / Comercial
    participant UI as Consola Web (/getConsultaCotizacionInd)
    participant Modal as Ventana Modal #modalDatosSisegos
    participant Backend as Controlador C_consulta_cotizacion_individual
    participant DB as Repositorio sisego_planobra

    Operador->>UI: Clic en enlace de código Sisego
    UI->>Backend: Solicita ficha técnica y comercial por código de cotización
    Backend->>Backend: Valida privilegios con Permiso DB 185
    Backend->>DB: Consulta razón social, dirección, MDF y ejecutivo
    DB-->>Backend: Retorna payload con datos comerciales
    Backend-->>UI: Responde estructura de cliente
    UI->>Modal: Carga campos y despliega ventana emergente
    Operador->>Modal: Inspecciona viabilidad comercial y cierra modal
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/getDataDetalleCotizacionSisego` | Invocación de detalle de cliente con `codigo_cot` |
| **Controlador** | PHP CodeIgniter | `C_consulta_cotizacion_individual -> getDataDetalleCotizacionSisego` | Procesamiento y armado de ficha técnica |
| **Modelo de Cotización**| Capa de Datos | `m_bandeja_cotizacion_individual` | Extracción de atributos de predio y cliente |
| **Repositorio Maestro** | Base de Datos | `sisego_planobra` / `pqt_central` | Fuente relacional de solicitudes Sisegos |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Identificador Vacío** | `MSG-FIJ-854` | Código de cluster o cotización proporcionado nulo | Validación Funcional | Bloquea la apertura del modal y emite alerta | `"El código de cluster o cotización proporcionado no es válido."` |
| **Caducidad de Sesión** | `MSG-FIJ-851` | Sesión inactiva al disparar la consulta modal | Seguridad y Accesos TI | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Sin Información** | `MSG-FIJ-853` | Solicitud no registra datos comerciales en base de datos | Operaciones Sisegos | Notifica ausencia de ficha técnica | `"No se encontró información técnica ni comercial para el código Sisego ingresado."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión corporativa activa y asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** La apertura y visualización de datos de clientes corporativos queda asentada en la bitácora pasiva del sistema.
- **`RN-FIJ-015` (Validación de Integridad de Ficha Comercial):** La ficha debe contener mandatoriamente razón social, dirección física de instalación, demarcación geográfica y ejecutivo de cuenta asignado.
- **`RN-FIJ-018` (Consistencia de Demarcación Zonal):** La central telefónica MDF asignada debe pertenecer rigurosamente a la demarcación técnica territorial de la solicitud.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Inspección de Ficha Comercial y Técnica del Cliente Sisego [HU-FIJ-044-02]
* **Propósito Operativo:** Proveer al operador la capacidad de consultar en detalle la información comercial, técnica y geográfica del cliente corporativo asociado a la solicitud Sisego.
* **Criterios de Entrada:** Requerimiento seleccionado en la grilla `/getConsultaCotizacionInd`. Clic en enlace de código Sisego.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Preventiva:** Verifica que `codigo_cot` no sea nulo ni contenga formato inválido.
  - **Eje 2: Extracción Relacional Atómica:** Recupera desde `sisego_planobra` y `pqt_central` los datos de ubicación, tipo de predio y ejecutivo.
  - **Eje 3: Renderizado Seguro:** Pobla los controles de `#modalDatosSisegos` en modo de solo lectura.
* **Resultado y Efecto de Negocio:** Validación previa y confiable de la viabilidad de acceso y cobertura técnica de la red.
* 📌 **Traza Legacy de Verificación:** Controlador `C_consulta_cotizacion_individual.php` (`getDataDetalleCotizacionSisego`), modelo `m_bandeja_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Auditoría Técnica:** Permite al supervisor contrastar las partidas cotizadas contra la complejidad del acceso al predio.
2. **Gestión Comercial:** Facilita la comunicación con el ejecutivo asignado para destrabar requerimientos observados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Apertura y Despliegue Conforme de Ficha de Cliente
* **Dado que** el operador visualiza un requerimiento Sisego en la grilla de consulta,
* **Cuando** hace clic sobre el enlace del código Sisego,
* **Entonces** el sistema consulta `sisego_planobra` y abre la ventana modal `#modalDatosSisegos` exhibiendo la razón social, dirección, central MDF y ejecutivo comercial.

#### Escenario 2: Intento con Identificador Inválido
* **Dado que** se invoca el servicio sin un identificador de cotización válido,
* **Cuando** el servidor procesa el requerimiento,
* **Entonces** interrumpe la apertura y emite la alerta `"El código de cluster o cotización proporcionado no es válido."` (`MSG-FIJ-854`).
