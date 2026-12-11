---
flow_id: "FLUJO-MAS-GES-CONSULTA-IP-GRUPAL"
name: "Flujo de Gestión de Obras: Consulta y Monitoreo de Itemplan Grupal (Bolsa)"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-002"
  antecessor_stories:
    - "HU-MAS-GES-003"
  successor_stories:
    - "HU-MAS-ADM-003"
legacy_trace:
  route: "ItemplanBolsa/consulta"
  permission_db_id: 450
  module_parent_id: 448
  controller: "controllers/cf_planobra_bolsa/C_consulta_planobra_bolsa.php"
  view: "views/vf_planobra_bolsa/v_consulta_planobra_bolsa.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Consulta y Monitoreo de Itemplan Grupal (Bolsa)

> **Identificador:** `FLUJO-MAS-GES-CONSULTA-IP-GRUPAL`  
> **Propósito Operativo:** Consola ejecutiva de búsqueda, seguimiento y auditoría integral para los expedientes agrupadores conocidos como *Itemplan Bolsa* en Más Despliegue. Este flujo permite monitorear el estado operativo y financiero de la bolsa madre, auditar la nómina de obras hijas asociadas, verificar el estado de las órdenes de compra (OC) agrupadas, revisar la bitácora inmutable de firmas digitales de los actores intervinientes y descargar el Acta de Certificación formal en formato PDF.  
> **Ruta Legacy de Acceso:** Menú Principal -> Itemplan Grupal + Despliegues -> *Consulta IP Grupal* (`/ItemplanBolsa/consulta`) | Permiso DB: `450` (Padre `448`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer una visión consolidada y detallada de los expedientes grupales de Más Despliegue:

1. **BÚSQUEDA Y MONITOREO DE BOLSAS (`/ItemplanBolsa/consulta`):**  
   Filtros combinados por Código de Itemplan Bolsa, Subproyecto, Empresa Colaboradora (EECC), Estado del Plan, Estado de Firma Digital y Rango de Fechas de Registro.
2. **DETALLE Y TRAZABILIDAD DE OBRAS HIJAS:**  
   Visualización en modal o acordeón de todos los Itemplans individuales contenidos en la bolsa madre, exhibiendo su costo, estación, fecha de inicio y estado (`EN OBRA`, `TERMINADO`, etc.).
3. **AUDITORÍA DE FIRMAS DIGITALES Y LOGS (`/ItemplanBolsa/getLogFirmaBolsa`):**  
   Control estricto de la cadena de aprobaciones requeridas (Contrata, Gestor Técnico y Administrador Financiero), registrando fecha, usuario, rol y comentarios.
4. **GENERACIÓN Y DESCARGA DE ACTA DE CERTIFICACIÓN PDF (`/ItemplanBolsa/descargarActaPdf`):**  
   Emisión del documento oficial de certificación agrupada con firmas electrónicas e identificación de las partidas y montos liquidados para su presentación contable.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor de Despliegue (TDP) | Supervisor Técnico (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core | Servicio PDF / Firmas |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Consulta y Filtro de Bolsas** | **A / R** | C | I | **S** (Grilla Paginada) | - |
| **2. Inspección de Obras Hijas** | **A / R** | C | I | **S** (Modal Hijas) | - |
| **3. Revisión de Bitácora de Firmas** | **A / R** | **A / R** | C | **S** (Log Inmutable) | - |
| **4. Descarga de Acta PDF** | **A / R** | C | **R** (Descarga Acta) | **R** (Genera Documento) | **S** (Motor PDF) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Búsqueda de Bolsas"]
        start_node(["🟢 Inicio: Acceso a Consulta IP Grupal"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola de Búsqueda de Bolsas"]
        load_console --> apply_filters["🔍 Aplicar Filtros: Código Bolsa, Subproyecto, EECC, Estado Firma"]
        apply_filters --> submit_search["👆 Clic en Buscar: Invocar getDataTableConsulta"]
        submit_search --> render_grid["📊 Desplegar Grilla de Itemplans Bolsa"]
    end

    subgraph S2 ["2. Auditoría y Exploración de Detalle"]
        render_grid --> user_choice{"❓ ¿Acción Solicitada sobre la Fila?"}
        
        user_choice -- "Ver Obras Hijas" --> click_hijos["👆 Clic en Icono Obras Hijas"]
        click_hijos --> fetch_hijos["⚙️ Invocar getDetalleItemplanHijos(itemplan_bolsa)"]
        fetch_hijos --> show_hijos_modal["📋 Modal: Grilla de Itemplans Hijos, Costos y Estados"]

        user_choice -- "Ver Log de Firmas" --> click_firmas["👆 Clic en Historial de Firmas"]
        click_firmas --> fetch_firmas["⚙️ Invocar getLogFirmaBolsa(itemplan_bolsa)"]
        fetch_firmas --> show_firmas_modal["📋 Modal: Línea de Tiempo de Firmas Registradas"]

        user_choice -- "Descargar Acta" --> click_acta["👆 Clic en Descargar Acta PDF"]
        click_acta --> check_cert{"❓ ¿Bolsa Cuenta con Firmas Completas?"}
        check_cert -- "No" --> alert_acta["⚠️ Alerta: Acta disponible solo para bolsas certificadas"]
        check_cert -- "Sí" --> stream_pdf["📥 Generar y Descargar ActaCertificacion.pdf"]
    end

    show_hijos_modal --> close_modal["Cerrar Modal"]
    show_firmas_modal --> close_modal
    stream_pdf --> end_node(["🔴 Fin: Operación Concluida"])
    close_modal --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Despliegue
    participant UI as Consola Web (/ItemplanBolsa/consulta)
    participant Core as Backend HubLean (C_consulta_planobra_bolsa)
    participant ModelBolsa as planobrabolsa_model
    participant PDFLib as ActaCertificacionBolsaLib
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /ItemplanBolsa/consulta
    UI->>Core: 2. GET /ItemplanBolsa/consulta
    Core->>Core: 3. Validar sesión y permisos
    Core-->>UI: 4. Carga vista con filtros avanzados

    Operador->>UI: 5. Selecciona filtros y pulsa Buscar
    UI->>Core: 6. POST /getDataTableConsulta (filtros)
    Core->>ModelBolsa: 7. getBolsasByFilter(filtros)
    ModelBolsa->>DB: 8. SELECT pb.*, sp.subProyectoDesc, ec.empresaColabDesc FROM planobra_bolsa pb ...
    DB-->>ModelBolsa: 9. Lista de bolsas coincidentes
    Core-->>UI: 10. Dataset JSON estructurado con grilla paginada

    Operador->>UI: 11. Clic en "Ver Obras Hijas" de una bolsa
    UI->>Core: 12. POST /getDetalleItemplanHijos (itemplan_bolsa)
    Core->>ModelBolsa: 13. getHijosByBolsa(itemplan_bolsa)
    ModelBolsa->>DB: 14. SELECT po.itemplan, po.costo_unitario_mo, ep.estadoPlanDesc FROM planobra po WHERE po.itemplan_bolsa = ?
    DB-->>ModelBolsa: 15. Lista de obras hijas
    Core-->>UI: 16. Modal con desglose de obras hijas

    Operador->>UI: 17. Clic en "Descargar Acta PDF"
    UI->>Core: 18. GET /descargarActaPdf?itemplan_bolsa=...
    Core->>ModelBolsa: 19. getDataActaCertificacion(itemplan_bolsa)
    ModelBolsa->>DB: 20. Consultar partidas, totales y firmas aprobadas
    DB-->>ModelBolsa: 21. Datos para certificación
    Core->>PDFLib: 22. buildActaCertificacionPdf(data)
    PDFLib-->>Core: 23. Stream binario PDF
    Core-->>UI: 24. Descarga automática de ActaCertificacion_[bolsa].pdf
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/ItemplanBolsa/consulta`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Código Itemplan Bolsa** | `#txtItemplanBolsa` | Input Texto | Alfanumérico (ej: `IPB-2024-001`) | Opcional. Búsqueda exacta de bolsa. |
| **Subproyecto** | `#selectSubProy` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de proyecto. |
| **Empresa Colaboradora** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contrata asignada. |
| **Estado Firma** | `#selectEstadoFirma` | Select Dropdown | `PENDIENTE`, `FIRMADO`, `OBSERVADO` | Filtra por avance en el flujo de validación. |
| **Botón Buscar** | `#btnBuscarBolsa` | Botón Primario | Texto: "Buscar" | Carga asíncrona mediante Axios a la grilla. |
| **Grilla de Bolsas** | `#tblBolsas` | Grilla Tabular | Registros de `planobra_bolsa` | Columnas: `CÓDIGO BOLSA`, `SUBPROYECTO`, `EECC`, `TOTAL HIJOS`, `COSTO TOTAL`, `ESTADO FIRMA`, `ACCIONES`. |

### 3.2 Modal de Obras Hijas
| Control UI | Selector DOM / ID | Tipo Funcional | Regla / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Tabla de Hijas** | `#tblHijos` | Grilla Tabular | Registros de `planobra` | Columnas: `ITEMPLAN`, `NOMBRE OBRA`, `ESTACIÓN`, `COSTO MO`, `ESTADO`. |
| **Totalizador de Costo** | `#lblTotalCostoHijos` | Texto Solo Lectura | Moneda Nacional (S/.) | Sumatoria exacta de los costos de las obras asociadas. |
| **Botón Exportar Excel** | `#btnExportExcelHijos`| Botón Secundario | Exporta XLSX | Descarga la lista de hijas a hoja de cálculo. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-BOL-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Bolsa no encontrada | `MSG-MAS-BOL-002` | `empty($bolsaData)` | GESTIÓN DE OBRAS | Notificación en pantalla | "No se encontraron datos para el código de bolsa ingresado." |
| Intento de descargar acta sin firmas completas | `MSG-MAS-BOL-003` | `estado_firma != FIRMADO` | CERTIFICACIÓN | Bloqueo de descarga | "El acta de certificación solo está disponible para bolsas con firmas completadas." |
| Error en generación de PDF | `MSG-MAS-BOL-004` | Error en `ActaCertificacionBolsaLib` | ARQUITECTURA / SERVICIOS | Notificación técnica | "Hubo un problema al generar el archivo PDF, inténtelo de nuevo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-011` (Gobierno de Itemplan Grupal):** La bolsa madre centraliza el presupuesto y agrupa de 1 a $N$ Itemplans hijos con la misma EECC y subproyecto.
* **`RN-MAS-013` (Orden de Compra Bolsa):** Las órdenes de compra emitidas a nivel de bolsa aplican como techo presupuestal consolidado para todas sus obras hijas.
* **`RN-MAS-020` (Transición de Estado en Obras Hijas):** Las obras hijas avanzan de estado de forma sincronizada con las aprobaciones de certificación de la bolsa.
* **`RN-GLO-001` (Auditoría Inmutable):** Las firmas digitales de aceptación del acta son inmutables en `log_firma_planobra_bolsa`.
* **`RN-GLO-002` (RBAC):** Acceso restringido por perfil y zona operativa.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Exploración Centralizada de Expedientes Grupal:** Consulta rápida con filtros multicriterio.
* **Capacidad 2: Auditoría Granular de Obras Hijas:** Inspección de los componentes y costos individuales agrupados.
* **Capacidad 3: Descarga de Actas Certificadas:** Generación documental para cierre contable en SAP.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Consulta y Visualización de Hijas Exitosa:**
  * **Dado que** un gestor de despliegue accede a `/ItemplanBolsa/consulta` y busca una bolsa específica,
  * **Cuando** hace clic en "Ver Obras Hijas",
  * **Entonces** el sistema abre el modal desplegando todos los Itemplans hijos asociados y su costo total acumulado.

* **Escenario 2: Restricción de Descarga de Acta Incompleta:**
  * **Dado que** una bolsa se encuentra en estado de firma `PENDIENTE`,
  * **Cuando** el usuario intenta pulsar "Descargar Acta PDF",
  * **Entonces** el sistema deshabilita la acción o emite el mensaje: `"El acta de certificación solo está disponible para bolsas con firmas completadas."` (`MSG-MAS-BOL-003`).
