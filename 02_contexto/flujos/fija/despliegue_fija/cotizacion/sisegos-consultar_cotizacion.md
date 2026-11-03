---
flow_id: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
name: "Flujo Oficial de Consultar Cotización Sisegos"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 185
permission_parent_id: 230
module_id: 2
route: "/getConsultaCotizacionInd"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_ejecucion/M_cotizaciones"
parent_epic: "HL-133"
child_flows:
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/consultar_cotizacion_sisegos/subflujo_01_consulta_filtrado_cotizaciones_sisego.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/consultar_cotizacion_sisegos/subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/consultar_cotizacion_sisegos/subflujo_03_auditoria_historial_movimientos_rechazos.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/consultar_cotizacion_sisegos/subflujo_04_descarga_expediente_tecnico_kml_zip.md"
child_stories:
  - "HU-FIJ-044-01"
  - "HU-FIJ-044-02"
  - "HU-FIJ-044-03"
  - "HU-FIJ-044-04"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "SUPERVISOR OBRA EECC Perfil Analista de Cotizaciones [91]"
  - "EJECUTIVO COMERCIAL SISEGO Perfil Validador Sisegos [95]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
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
    - "HU-FIJ-044-02"
    - "HU-FIJ-044-03"
    - "HU-FIJ-044-04"
legacy_trace:
  route: "/getConsultaCotizacionInd"
  controller: "C_consulta_cotizacion_individual"
  method: "index"
  permission_db_id: 185
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_consulta_cotizacion_individual"]
---

# Flujo Oficial de Consultar Cotización Sisegos (`/getConsultaCotizacionInd`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso DB:** Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95]. | **Ruta:** `/getConsultaCotizacionInd`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-044-01`, `HU-FIJ-044-02`, `HU-FIJ-044-03`, `HU-FIJ-044-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015..019`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El macro-módulo **Consultar Cotización Sisegos** (`/getConsultaCotizacionInd`) constituye la consola centralizada de fiscalización, auditoría técnica y seguimiento de solicitudes comerciales del segmento B2B procedentes del sistema **Sisegos**. Permite a los gestores de Integratel, supervisores de contrata (EECC) y ejecutivos comerciales examinar la cartera de cotizaciones, abrir la ficha técnica y comercial del cliente corporativo, auditar la línea de tiempo cronológica de transiciones y causales de rechazo en bitácora, y descargar expedientes técnicos georreferenciados en paquetes ZIP.

Conforme al estándar de desacoplamiento INVEST (`descomponer-flujo-subprocesos`), este proceso se descompone en cuatro (4) subprocesos atómicos alojados en [`consultar_cotizacion_sisegos/`](consultar_cotizacion_sisegos/):

| N° Subproceso / Modalidad | Endpoint AJAX / Ruta | Documento Atómico Detallado | Capacidad INVEST |
|:---:|---|---|:---:|
| **Subproceso 1: Búsqueda y Grilla** | `/filtrarTablaConsultaCotizacion` | [`subflujo_01_consulta_filtrado_cotizaciones_sisego.md`](consultar_cotizacion_sisegos/subflujo_01_consulta_filtrado_cotizaciones_sisego.md) | `HU-FIJ-044-01` |
| **Subproceso 2: Ficha de Cliente** | `/getDataDetalleCotizacionSisego` | [`subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md`](consultar_cotizacion_sisegos/subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md) | `HU-FIJ-044-02` |
| **Subproceso 3: Historial y Rechazos** | `/getLogCotizacionInd` | [`subflujo_03_auditoria_historial_movimientos_rechazos.md`](consultar_cotizacion_sisegos/subflujo_03_auditoria_historial_movimientos_rechazos.md) | `HU-FIJ-044-03` |
| **Subproceso 4: Descarga KML en ZIP** | `/zipArchivosForm` | [`subflujo_04_descarga_expediente_tecnico_kml_zip.md`](consultar_cotizacion_sisegos/subflujo_04_descarga_expediente_tecnico_kml_zip.md) | `HU-FIJ-044-04` |

### 1.2 Actores Responsables del Módulo
- **Gestor Integratel / Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92]:** Supervisa el cumplimiento de plazos SLA y consistencia técnica de las propuestas.
- **Supervisor Obra EECC Perfil Analista de Cotizaciones [91]:** Audita expedientes cotizados por su contrata y revisa causales de rechazo para su subsanación.
- **Ejecutivo Comercial Sisego Perfil Validador Sisegos [95]:** Consulta el avance del presupuesto y viabilidad para informar al cliente corporativo.
- **HubLean Core / Orquestador:** Valida permisos RBAC (Permiso DB 185), coordina las consultas relacionales y empaqueta expedientes digitales.

### 1.3 Matriz de Gobernanza RACI
| Hito Operativo / Acción | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Supervisor EECC Perfil Analista de Cotizaciones [91] | Ejecutivo Comercial Perfil Validador Sisegos [95] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Filtrado Paramétrico** | **A / R** | **R** | **R** | **S** (Valida Permiso DB 185) |
| **2. Inspección de Ficha Comercial de Cliente** | **A / R** | **I** | **R** | **S** (Recupera `sisego_planobra`) |
| **3. Auditoría de Historial de Rechazos** | **A / R** | **R** | **I** | **S** (Consulta `log_cotizacion_ind`) |
| **4. Descarga de Archivos de Sustento KML en ZIP** | **A / R** | **R** | - | **S** (Comprime y entrega ZIP) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
3. **Existencia del Requerimiento (`RN-FIJ-001`):** La solicitud debe constar en la base de datos de Sisegos (`sisego_planobra`).
4. **Carácter Informativo No Mutacional (`RN-FIJ-017`):** La bandeja opera exclusivamente como visor de auditoría sin alterar estados de obra directamente.

### 2.2 Catálogos de Dominio
- **Subproyectos Sisego (`subproyecto`):** Tipologías de proyectos de despliegue comercial B2B.
- **Empresas Colaboradoras (`empresacolab`):** Contratistas asignadas a la formulación de propuestas.
- **Jefaturas Zonales (`jefatura`):** Jurisdicciones técnicas territoriales.

---

## 3. Operativa Secuencial de la Consola Orquestadora

### 3.1 Apertura y Distribución de Acciones
1. El usuario accede a la ruta `/getConsultaCotizacionInd`.
2. El sistema valida los privilegios del perfil (Permiso DB 185) y renderiza la consola con los filtros paramétricos y la grilla DataTables.
3. El operador interactúa con los módulos especializados según la fase de supervisión:
   - Para **Búsqueda y Filtrado Paramétrico**, se activa el subflujo normativo [`subflujo_01_consulta_filtrado_cotizaciones_sisego.md`](consultar_cotizacion_sisegos/subflujo_01_consulta_filtrado_cotizaciones_sisego.md).
   - Para **Inspección de Ficha Comercial y Técnica**, se activa el subflujo normativo [`subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md`](consultar_cotizacion_sisegos/subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md).
   - Para **Auditoría de Historial y Rechazos**, se activa el subflujo normativo [`subflujo_03_auditoria_historial_movimientos_rechazos.md`](consultar_cotizacion_sisegos/subflujo_03_auditoria_historial_movimientos_rechazos.md).
   - Para **Descarga de Planos KML en ZIP**, se activa el subflujo normativo [`subflujo_04_descarga_expediente_tecnico_kml_zip.md`](consultar_cotizacion_sisegos/subflujo_04_descarga_expediente_tecnico_kml_zip.md).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Consola de Consulta Sisego"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarBandeja["Cargar Grilla de Cotizaciones Sisegos (Subflujo 01)"]
    
    CargarBandeja --> SeleccionAccion{"¿Qué Acción Ejecuta el Operador?"}
    
    SeleccionAccion -- "Ver Ficha Comercial" --> Sub02["Derivar a Subflujo 02: Ficha Comercial de Cliente (#modalDatosSisegos)"]
    SeleccionAccion -- "Auditar Historial / Rechazos" --> Sub03["Derivar a Subflujo 03: Bitácora de Transiciones (#modalLogCotizacion)"]
    SeleccionAccion -- "Descargar Sustentos ZIP" --> Sub04["Derivar a Subflujo 04: Empaquetamiento KML en ZIP (#modalDocumentosFom)"]
    
    Sub02 --> CargarBandeja
    Sub03 --> CargarBandeja
    Sub04 --> FinDescarga(["🔴 Fin: Expediente Técnico Descargado"])
```

### 4.2 Diagrama de Secuencia E2E del Orquestador
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / EECC / Comercial
    participant UI as Consola Web (/getConsultaCotizacionInd)
    participant Core as HubLean Core Orquestador
    participant Subflows as Subflujos Especializados (01 al 04)
    participant DB as Repositorio sisego_planobra
    participant FS as Servidor de Archivos / Storage

    Operador->>UI: Accede a /getConsultaCotizacionInd y define filtros
    UI->>Subflows: Inicia Subflujo 01 (/filtrarTablaConsultaCotizacion)
    Subflows->>DB: Consulta requerimientos en sisego_planobra
    DB-->>Subflows: Retorna expedientes coincidentes
    Subflows-->>UI: Renderiza grilla DataTables
    
    opt Consulta de Ficha Comercial
        Operador->>UI: Clic en enlace de código Sisego
        UI->>Subflows: Inicia Subflujo 02 (/getDataDetalleCotizacionSisego)
        Subflows->>DB: Consulta datos de cliente y predio
        Subflows-->>UI: Despliega modal #modalDatosSisegos
    end
    
    opt Auditoría de Movimientos y Rechazos
        Operador->>UI: Clic en botón Historial de Movimientos
        UI->>Subflows: Inicia Subflujo 03 (/getLogCotizacionInd)
        Subflows->>DB: Consulta trazabilidad en log_cotizacion_ind
        Subflows-->>UI: Despliega modal #modalLogCotizacion con motivos literales
    end
    
    opt Descarga de Expediente KML en ZIP
        Operador->>UI: Clic en Descargar Documentos ZIP
        UI->>Subflows: Inicia Subflujo 04 (/zipArchivosForm)
        Subflows->>FS: Recupera planos KML y memorias
        Subflows->>Subflows: Comprime binarios en ZIP
        Subflows-->>Operador: Sirve archivo Sustento_Sisego_<codigo>.zip
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Formulario y Modales
- `#sisego`: Campo de texto para búsqueda directa por código Sisego.
- `#codigo_form`: Campo de texto para búsqueda por código de cotización / cluster.
- `#selectSubProyecto`: Selector desplegable de subproyectos.
- `#cmbEmpresaColab`: Selector de Empresa Colaboradora.
- `#cmbJefatura`: Selector de jefatura zonal.
- `#data-table`: Contenedor principal de la grilla DataTables.
- `#modalDatosSisegos`: Ventana modal informativa con razón social, dirección, zonal y ejecutivo de cuenta.
- `#modalLogCotizacion`: Ventana modal de auditoría con la cronología de movimientos y motivos de rechazo.
- `#modalDocumentosFom`: Disparador de descarga de archivos técnicos comprimidos en ZIP.

### 5.2 Controladores y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_consulta_cotizacion_individual.php`
- **Vista Legacy:** `vf_cotizacion/v_consulta_cotizacion_individual.php`
- **Modelo Principal:** `mf_ejecucion/M_cotizaciones.php`
- **Modelos Complementarios:** `mf_cotizacion/m_bandeja_cotizacion_individual.php`, `mf_cotizacion/M_Sisego_Kml.php`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión** | `MSG-FIJ-851` | Sesión inactiva al operar en la consola | Seguridad y Accesos TI | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Permisos Insuficientes** | `MSG-FIJ-852` | Operador sin Permiso DB 185 asignado | Seguridad y Accesos TI | Deniega acceso a la consola | `"Acceso denegado: Se requiere Permiso DB 185 para consultar cotizaciones Sisegos."` |
| **Sin Coincidencias** | `MSG-FIJ-853` | Búsqueda sin registros coincidentes | Operaciones Sisegos | Renderiza grilla vacía con mensaje informativo | `"No se encontró información técnica ni comercial para el código Sisego ingresado."` |
| **Identificador Nulo** | `MSG-FIJ-854` | Código de cotización o cluster inválido | Validación Funcional | Bloquea apertura modal y emite alerta | `"El código de cluster o cotización proporcionado no es válido."` |
| **Sin Archivos KML** | `MSG-FIJ-855` | Requerimiento sin archivos en servidor | Soporte Técnico / Archivos | Interrumpe la compresión y emite alerta | `"No se encontraron archivos de sustento (KML o memorias) para comprimir."` |
| **Operación Exitosa** | `MSG-FIJ-856` | Recuperación conforme de ficha, bitácora o ZIP | Gestión de Operaciones | Despliega datos o entrega archivo | `"Consulta de detalle y bitácora de cotización Sisego completada con éxito."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión corporativa activa y asignación obligatoria del Permiso DB 185: "Consultar Cotización Sisegos" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92], Supervisor Obra EECC Perfil Analista de Cotizaciones [91], Ejecutivo Comercial Perfil Validador Sisegos [95].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo acceso a la consola y descarga documental queda registrado en las bitácoras pasivas de trazabilidad.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** La consulta refleja fidedignamente los estados operativos del requerimiento en su ciclo de vida.
- **`RN-FIJ-015` (Validación de Integridad de Ficha Comercial):** La ficha debe contener obligatoriamente razón social, dirección física de instalación y ejecutivo de cuenta.
- **`RN-FIJ-016` (Auditoría de Historial de Rechazos):** Todo rechazo u observación técnica debe registrar de manera inmutable el autor, timestamp y la justificación literal.
- **`RN-FIJ-017` (Carácter Informativo No Mutacional):** La bandeja actúa exclusivamente como visor de supervisión sin alterar estados de obra directamente.
- **`RN-FIJ-018` (Consistencia de Demarcación Zonal):** La central MDF asignada debe pertenecer rigurosamente a la demarcación territorial de la obra.
- **`RN-FIJ-019` (Integridad de Descargas Comprimidas):** La generación del paquete ZIP debe verificar la existencia física de los archivos antes de la compresión.

---

## 8. Criterios de Aceptación y Modelo INVEST

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente macro-flujo se descompone en cuatro (4) capacidades operativas atómicas:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones Sisegos [`HU-FIJ-044-01`]
* **Propósito Operativo:** Proveer al usuario una consola consolidada y filtrable para supervisar las solicitudes comerciales Sisegos y el avance de sus cotizaciones.
* **Criterios de Entrada:** Operador autenticado con Permiso DB 185: "Consultar Cotización Sisegos". Parámetros de búsqueda opcionales.
* **Lógica de Decisión y Reglas de Negocio:** Verifica privilegios RBAC, extrae registros desde `sisego_planobra` y renderiza grilla DataTables interactiva.
* **Resultado y Efecto de Negocio:** Supervisión unificada y ágil de solicitudes corporativas Sisegos.
* 📌 **Traza Legacy de Verificación:** [`subflujo_01_consulta_filtrado_cotizaciones_sisego.md`](consultar_cotizacion_sisegos/subflujo_01_consulta_filtrado_cotizaciones_sisego.md) (Ruta `/filtrarTablaConsultaCotizacion`).

#### Capacidad 2: Inspección de Ficha Comercial y Técnica del Cliente Sisego [`HU-FIJ-044-02`]
* **Propósito Operativo:** Proveer al operador la capacidad de consultar en detalle la información comercial, técnica y geográfica del cliente corporativo asociado a la solicitud Sisego.
* **Criterios de Entrada:** Requerimiento seleccionado en la grilla. Clic en enlace de código Sisego.
* **Lógica de Decisión y Reglas de Negocio:** Recupera desde `sisego_planobra` y `pqt_central` los datos de ubicación, tipo de predio y ejecutivo, desplegando `#modalDatosSisegos`.
* **Resultado y Efecto de Negocio:** Validación previa y confiable de la viabilidad de acceso y cobertura técnica de la red.
* 📌 **Traza Legacy de Verificación:** [`subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md`](consultar_cotizacion_sisegos/subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md) (Ruta `/getDataDetalleCotizacionSisego`).

#### Capacidad 3: Auditoría Cronológica de Movimientos y Motivos de Rechazo [`HU-FIJ-044-03`]
* **Propósito Operativo:** Proveer la capacidad de auditar la línea de tiempo inmutable de revisiones, estados y motivos de rechazo formulados sobre una cotización Sisego.
* **Criterios de Entrada:** Cotización seleccionada en grilla. Clic en botón de historial.
* **Lógica de Decisión y Reglas de Negocio:** Consulta `log_cotizacion_ind` con ordenamiento cronológico descendente y renderiza grilla en `#modalLogCotizacion`.
* **Resultado y Efecto de Negocio:** Transparencia absoluta sobre las decisiones técnicas y causales de observación.
* 📌 **Traza Legacy de Verificación:** [`subflujo_03_auditoria_historial_movimientos_rechazos.md`](consultar_cotizacion_sisegos/subflujo_03_auditoria_historial_movimientos_rechazos.md) (Ruta `/getLogCotizacionInd`).

#### Capacidad 4: Empaquetamiento y Descarga de Expediente Técnico KML en ZIP [`HU-FIJ-044-04`]
* **Propósito Operativo:** Proveer la capacidad de descargar en un archivo ZIP integrado todos los documentos técnicos de respaldo y planos KML asociados a una solicitud Sisego.
* **Criterios de Entrada:** Requerimiento seleccionado en grilla. Clic en botón de descarga documental.
* **Lógica de Decisión y Reglas de Negocio:** Verifica existencia física de archivos KML en repositorio, compila archivo ZIP temporal y sirve la descarga directa.
* **Resultado y Efecto de Negocio:** Disposición offline inmediata de planos y especificaciones de red para auditoría técnica.
* 📌 **Traza Legacy de Verificación:** [`subflujo_04_descarga_expediente_tecnico_kml_zip.md`](consultar_cotizacion_sisegos/subflujo_04_descarga_expediente_tecnico_kml_zip.md) (Ruta `/zipArchivosForm`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Sistema Comercial Sisego:** Provee trazabilidad de tiempos y costos para comunicación con clientes corporativos.
2. **Bandeja de Validación de Cotizaciones Sisegos:** Punto de referencia para auditores al evaluar reingresos de propuestas observadas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta y Auditoría de Ficha Comercial Sisego
* **Dado que** el Gestor Integratel accede con Permiso DB 185 a `/getConsultaCotizacionInd`,
* **Cuando** ingresa un código Sisego válido y pulsa el enlace en la grilla,
* **Entonces** el sistema abre la ventana modal con la razón social, dirección, central MDF y ejecutivo comercial.

#### Escenario 2: Inspección de Línea de Tiempo y Causal de Rechazo
* **Dado que** una cotización Sisego fue previamente rechazada en mesa de validación,
* **Cuando** el usuario pulsa *"Ver Historial de Movimientos"*,
* **Entonces** el sistema despliega el modal de bitácora detallando la fecha, usuario responsable y el texto exacto del motivo de rechazo.

#### Escenario 3: Descarga Conforme de Paquete KML en ZIP
* **Dado que** el expediente cuenta con planos KML cargados en disco,
* **Cuando** el operador pulsa *"Descargar Documentos ZIP"*,
* **Entonces** el sistema compila los archivos en un contenedor ZIP y entrega el flujo de descarga directa al navegador.
