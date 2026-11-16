---
flow_id: "FLUJO-MAS-GES-EXT-PARTIDAS"
name: "Flujo de Gestión de Obras: Extractor de Partidas y Valorizaciones de Mano de Obra"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-017"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "reportePartidas"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generalExcelPartidas"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReportePartidas"
target_architecture:
  frontend: "Angular 18+ (LTS / Reactive File Downloader)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-012"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Partidas y Valorizaciones MO (`/reportePartidas`)

> **Identificador:** `FLUJO-MAS-GES-EXT-PARTIDAS`  
> **Propósito Operativo:** Extraer y consolidar el inventario exhaustivo de partidas de obra ejecutadas bajo la modalidad de Mano de Obra (MO) asociadas a Purchase Orders (PO) y códigos de partida baremados. Permite a los analistas de costos, auditores de liquidación y empresas contratistas (EECC) verificar las cantidades iniciales presupuestadas frente a las finales realmente valorizadas, asegurando la concordancia con los precios unitarios del contrato padre.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *PARTIDAS* (Botón *PARTIDAS.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer la extracción tabular detallada de todas las actividades operacionales (partidas) computadas en las PO de obra:
1. **Detalle Baremado por PO e Itemplan:**  
   Relacionar cada actividad contractual con su código estandarizado de baremo (ej. tendido de fibra, izamiento de torre, instalación de gabinete, empalme y conexionado eléctrico).
2. **Control de Desviaciones (Inicial vs Final):**  
   Comparar las cantidades presupuestadas inicialmente (`cantidad_inicial` e `importe_inicial`) con los metrados aprobados tras la liquidación en terreno (`cantidad_final` e `importe_final`).
3. **Segregación Multitenant por Contratista:**  
   Las empresas contratistas solo acceden a las partidas correspondientes a sus proyectos adjudicados (`po.idEmpresaColab = idEECC`), mientras que los usuarios corporativos de Telefónica e Integratel visualizan el acumulado consolidado.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Liquidación (TDP) | Empresa Colaboradora (EECC) | Supervisor Técnico | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Partidas y POs** | I | I | I | **R** (Ejecuta m_extractor::getReportePartidas) |
| **3. Cálculo de Metrados y Baremo** | I | I | I | **R** (Multiplica Metrado x Baremo) |
| **4. Entrega de Archivo Excel** | **A / R** | **A / R** | R | **S** (Genera y Descarga Stream) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Extracción de Partidas"]
        start_node(["🟢 Inicio: Clic en Tarjeta PARTIDAS"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta de Metrados en Base de Datos"]
        show_spinner --> invoke_api["⚙️ POST /reportePartidas"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata (EECC)?"}
        check_eecc -- "Sí" --> filter_eecc["🔒 Filtrar por idEmpresaColab"]
        check_eecc -- "No" --> filter_all["🌐 Consultar Universo Completo"]
        filter_eecc --> exec_query["⚙️ Ejecutar m_extractor::getReportePartidas"]
        filter_all --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga de Planilla"]
        exec_query --> build_sheet["📊 Construir Libro Excel con Metrados"]
        build_sheet --> send_payload["📦 Retorno de Archivo Base64 / Stream"]
        send_payload --> trigger_download["💾 Descarga Automática PARTIDAS.xls"]
        trigger_download --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Reporte de Partidas Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "PARTIDAS." (descargarReportePartidas)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /reportePartidas {}
    Core->>Core: 4. Validar sesión e inferir idEECC
    Core->>Model: 5. getReportePartidas(idEECC)
    Model->>DB: 6. SELECT ptr_x_actividades_x_partida + partidas + contratos
    DB-->>Model: 7. Registros de metrados y baremos
    Model-->>Core: 8. Dataset de partidas valorizadas
    Core->>Core: 9. Construir libro Excel y codificar en Base64
    Core-->>UI: 10. JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
    UI->>UI: 11. Crear elemento enlace <a download="PARTIDAS.xls"> y simular clic
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Nombre de Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN** | `po.itemplan` | Alfanumérico | Código unívoco del proyecto o bolsa de despliegue. |
| 2 | **CODIGO PO** | `ptr.codigo_po` | Alfanumérico | Número de Purchase Order / PTR de Mano de Obra. |
| 3 | **CODIGO** | `par.codigo` | Alfanumérico | Código oficial de catálogo de la partida técnica. |
| 4 | **PARTIDA** | `par.descPartida` | Texto | Glosa o descripción técnica del baremo ejecutado. |
| 5 | **CONTRATO PADRE** | `con.contrato_padre` | Alfanumérico | Contrato de obras marco asociado a la cotización. |
| 6 | **MONEDA** | `con.tipo_moneda` | Texto | Moneda del contrato: `PEN` (Soles) o `USD` (Dólares). |
| 7 | **PRECIO UNITARIO** | `par.precio_unitario` | Numérico (12,3) | Tarifa unitaria pactada por unidad de baremo. |
| 8 | **BAREMO** | `par.baremo` | Numérico (8,2) | Factor ponderador del baremo técnico. |
| 9 | **CANTIDAD INICIAL** | `det.cantidad_inicial`| Numérico (10,2) | Metrado programado en la asignación original. |
| 10 | **CANTIDAD FINAL** | `det.cantidad_final` | Numérico (10,2) | Metrado ejecutado y aprobado en la liquidación de obra. |
| 11 | **IMPORTE INICIAL** | `det.importe_inicial` | Numérico (14,3) | Subtotal inicial (Cantidad Inicial x Precio Unitario). |
| 12 | **IMPORTE FINAL** | `det.importe_final` | Numérico (14,3) | Subtotal final liquidado (Cantidad Final x Precio Unitario). |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Partidas de Obra Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/partidas:
    post:
      summary: Extrae metrados y partidas baremadas de Mano de Obra
      operationId: extraerReportePartidas
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel transmitido por streaming directo
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token JWT inválido
        '403':
          description: Permiso denegado para el perfil del usuario
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Rechaza peticiones sin contexto de autenticación corporativa.
- **RN-MAS-005 (Restricción por Contratista):** Los usuarios de contratas solo pueden consultar partidas asignadas a sus órdenes de trabajo.
- **RN-MAS-012 (Consistencia de Metrados de Liquidación):** El importe final no puede ser negativo; si una partida fue anulada en campo, su cantidad final es `0.00`.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generalExcelPartidas` y `m_extractor::getReportePartidas`. |

