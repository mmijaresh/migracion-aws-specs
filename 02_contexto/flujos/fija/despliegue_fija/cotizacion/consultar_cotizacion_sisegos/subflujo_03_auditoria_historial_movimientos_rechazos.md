---
flow_id: "FL-FIJ-SUB-044-03-HISTORIAL-RECHAZOS-SISEGO"
name: "Sub-Flujo de Auditoría Cronológica de Movimientos y Motivos de Rechazo"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 185
permission_parent_id: 230
module_id: 2
route: "/getLogCotizacionInd"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
child_stories:
  - "HU-FIJ-044-03"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "SUPERVISOR OBRA EECC Perfil Analista de Cotizaciones [91]"
  - "EJECUTIVO COMERCIAL SISEGO Perfil Validador Sisegos [95]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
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
    - "HU-FIJ-044-03"
legacy_trace:
  route: "/getLogCotizacionInd"
  controller: "C_consulta_cotizacion_individual"
  method: "index"
  permission_db_id: 185
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_consulta_cotizacion_individual"]
---

# Sub-Flujo de Auditoría Cronológica de Movimientos y Motivos de Rechazo (`/getLogCotizacionInd`)

> **Identificador del Flujo:** `FL-FIJ-SUB-044-03-HISTORIAL-RECHAZOS-SISEGO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso DB:** Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95]. | **Ruta:** `/getLogCotizacionInd`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`sisegos-consultar_cotizacion.md`](../sisegos-consultar_cotizacion.md)  
> **Historias Hijas:** `HU-FIJ-044-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la inspección forense, auditoría cronológica y revisión de causales de rechazo u observación formuladas sobre las cotizaciones de requerimientos Sisegos. Este subproceso permite a los gestores de Telefónica y supervisores de contrata examinar la línea de tiempo inmutable asentada en la bitácora transaccional (`log_cotizacion_ind`), fiscalizando las fechas exactas de cada cambio de estado, los usuarios intervinientes y el texto literal explicativo de las observaciones técnicas para coordinar las subsanaciones requeridas.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Supervisor EECC Perfil Analista de Cotizaciones [91] | Ejecutivo Comercial Perfil Validador Sisegos [95] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Historial de Movimientos** | **A / R** | **R** | **I** | **S** (Recibe `codigo_cluster`) |
| **2. Extracción de Bitácora Cronológica** | I | I | I | **A / R** (Consulta `log_cotizacion_ind`) |
| **3. Renderizado de Grilla de Auditoría en Modal** | I | I | I | **S** (Pobla grilla en `#modalLogCotizacion`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
3. **Identificador Válido:** Código de cluster o cotización (`codigo_cluster`) seleccionado desde la grilla.
4. **Trazabilidad Inmutable (`RN-FIJ-016`):** Existencia de eventos registrados en la bitácora transaccional.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Disparo desde la Grilla Principal
1. En la fila del expediente en `/getConsultaCotizacionInd`, el operador localiza la columna de historial y pulsa el botón *"Ver Historial de Movimientos"*.
2. El frontend captura el código de la cotización (`codigo_cluster`) e invoca la petición asíncrona hacia `/getLogCotizacionInd`.

### 3.2 Estructura Canónica de la Bitácora de Auditoría (`#modalLogCotizacion`)
El backend consulta `log_cotizacion_ind` ordenando cronológicamente de forma descendente y compila la tabla de trazabilidad:

| Nro. | Encabezado en Modal | Tipo de Control UI | Significado Funcional y Lógica de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `FECHA REGISTRO` | Timestamp | Fecha y hora exacta en la que se asentó la transición o dictamen (`YYYY-MM-DD HH:MM:SS`). |
| **2** | `USUARIO RESPONSABLE` | Texto | Nombre y apellidos del operador que ejecutó la acción (Gestor TDP o Contrata). |
| **3** | `PERFIL OPERATIVO` | Badge / Texto | Rol asignado al usuario al momento de la intervención (ej. Gestor de Obra, Validador). |
| **4** | `ESTADO RESULTANTE` | Badge / Texto | Estado operativo al que transicionó la cotización (`PDT COTIZACION`, `APROBADO`, `RECHAZADO`). |
| **5** | `MOTIVO / OBSERVACIÓN` | Texto Largo | Justificación técnica literal ingresada durante el rechazo o devolución (`RN-FIJ-016`). |

3. El frontend despliega la ventana modal `#modalLogCotizacion` conteniendo la grilla de eventos.
4. El operador fiscaliza los motivos de observación y pulsa el botón Cerrar.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Clic en Historial de Movimientos"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> TransmitirCluster["Consultar Eventos Históricos por Identificador de Cotización"]
    TransmitirCluster --> ConsultarLog["Recuperar Eventos Cronológicos desde log_cotizacion_ind"]
    
    ConsultarLog --> EvaluarEventos{"¿Registra Movimientos en Bitácora?"}
    EvaluarEventos -- "No" --> AlertaVacio["Emitir Notificación Informativa Sin Eventos"]
    AlertaVacio --> Fin(["🔴 Fin: Consulta Concluida"])
    
    EvaluarEventos -- "Sí" --> CompilarTabla["Estructurar Tabla Cronológica de 5 Columnas Canónicas"]
    CompilarTabla --> DesplegarModal["Desplegar Ventana Modal #modalLogCotizacion"]
    DesplegarModal --> FinExito(["🔴 Fin: Historial de Rechazos Auditado"])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / EECC / Comercial
    participant UI as Consola Web (/getConsultaCotizacionInd)
    participant Modal as Ventana Modal #modalLogCotizacion
    participant Backend as Controlador C_consulta_cotizacion_individual
    participant DB as Bitácora log_cotizacion_ind

    Operador->>UI: Clic en botón Historial de Movimientos
    UI->>Backend: Solicita historial cronológico de movimientos de la cotización
    Backend->>Backend: Valida privilegios con Permiso DB 185
    Backend->>DB: Consulta transiciones y motivos de rechazo por codigo_cluster
    DB-->>Backend: Retorna lista cronológica de eventos
    Backend-->>UI: Responde tabla de auditoría formateada
    UI->>Modal: Inyecta tabla y despliega ventana modal
    Operador->>Modal: Examina causales literales de rechazo y cierra
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/getLogCotizacionInd` | Invocación de bitácora con `codigo_cluster` |
| **Controlador** | PHP CodeIgniter | `C_consulta_cotizacion_individual -> getLogCotizacionInd` | Procesamiento y armado de tabla de historial |
| **Bitácora Transaccional**| Capa de Datos | `log_cotizacion_ind` | Registro cronológico inmutable de movimientos |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Cluster Inválido** | `MSG-FIJ-854` | Parámetro `codigo_cluster` nulo o ausente | Validación Funcional | Interrumpe la apertura y emite alerta | `"El código de cluster o cotización proporcionado no es válido."` |
| **Caducidad de Sesión** | `MSG-FIJ-851` | Sesión inactiva al solicitar el historial | Seguridad y Accesos TI | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Sin Movimientos** | `MSG-FIJ-856` | Solicitud recién formulada sin transiciones previas | Gestión de Operaciones | Despliega modal con indicación de registro inicial | `"Consulta de detalle y bitácora de cotización Sisego completada con éxito."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión corporativa activa y asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo acceso a la bitácora transaccional queda registrado en los logs de seguridad.
- **`RN-FIJ-016` (Auditoría de Historial de Rechazos):** Todo rechazo u observación técnica debe conservar de manera inmutable el usuario autor, fecha/hora y la justificación literal ingresada.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría Cronológica de Movimientos y Motivos de Rechazo [HU-FIJ-044-03]
* **Propósito Operativo:** Proveer la capacidad de auditar la línea de tiempo inmutable de revisiones, estados y motivos de rechazo formulados sobre una cotización Sisego.
* **Criterios de Entrada:** Cotización seleccionada en grilla `/getConsultaCotizacionInd`. Clic en botón de historial.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Identificador:** Verifica formato de `codigo_cluster`.
  - **Eje 2: Recuperación Ordenada:** Consulta `log_cotizacion_ind` con ordenamiento cronológico descendente.
  - **Eje 3: Estructuración Tabular:** Ensambla la tabla con fecha, usuario, perfil, estado y motivo literal.
* **Resultado y Efecto de Negocio:** Transparencia absoluta sobre las decisiones técnicas de la mesa de cotizaciones.
* 📌 **Traza Legacy de Verificación:** Controlador `C_consulta_cotizacion_individual.php` (`getLogCotizacionInd`), modelo `m_bandeja_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Subsanación por Contrata:** Permite al supervisor de la EECC comprender con exactitud las observaciones para reformular la cotización.
2. **Control de Calidad:** Facilita la medición de tiempos de ciclo y reincidencias de rechazo.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Despliegue Exitoso de Historial con Causal de Rechazo
* **Dado que** una cotización Sisego fue observada previamente en la mesa de validación,
* **Cuando** el usuario pulsa *"Ver Historial de Movimientos"*,
* **Entonces** el sistema abre `#modalLogCotizacion` y despliega la cronología detallando fecha, operador responsable y el texto exacto del motivo de observación.

#### Escenario 2: Apertura con Identificador Vacío
* **Dado que** el frontend intenta invocar el servicio sin código de cluster,
* **Cuando** el servidor procesa la petición,
* **Entonces** interrumpe la ejecución y emite la alerta `MSG-FIJ-854`.
