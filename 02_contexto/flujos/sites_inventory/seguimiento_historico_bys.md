# Flujo de Negocio: Seguimiento E2E, Ficha Consolidada y Reportería de B&S

> **Código de Flujo:** `FLUJO-SIT-SEG-HIS`  
> **Dominio:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Macro-Proceso:** `HL-140` / Épica `HL-SIT-003` (Búsqueda y Saneamiento E2E)  
> **Historia Asociada:** `HU-SIT-060`  
> **Versión:** 1.0.0 (Docs-as-Code)  

---

## 1. Descripción General del Proceso

El flujo de **Seguimiento Histórico E2E, Ficha Consolidada y Reportería de Búsqueda y Saneamiento** constituye el canal transversal de consulta, trazabilidad, auditoría y extracción de información para todo el ciclo de vida de los candidatos y requerimientos de alta (`HL-SIT-003`).

Este proceso no transiciona estados operativos en la máquina de estados, sino que consolida y expone la información histórica generada a lo largo de las 8 etapas operativas de B&S:
1. **Etapa 1:** Gestión de Requerimiento de Alta (`HU-SIT-043`, `HU-SIT-044`, `HU-SIT-045`).
2. **Etapa 2:** Recepción y Designación de Sitio (`HU-SIT-046`).
3. **Etapa 3:** Gestión de Búsqueda (`HU-SIT-047`, `HU-SIT-048`).
4. **Etapa 4:** Gestión de Proyecto (`HU-SIT-049`, `HU-SIT-050`).
5. **Etapa 5:** Gestión Administrativa (`HU-SIT-051`, `HU-SIT-052`, `HU-SIT-053`).
6. **Etapa 6:** Gestión de Entrega de Obra (`HU-SIT-054`).
7. **Etapa 7:** Gestión de Energía (`HU-SIT-055`, `HU-SIT-056`).
8. **Etapa 8:** Gestión de Implementación (`HU-SIT-057`, `HU-SIT-058`, `HU-SIT-059`).

### Capacidades Operativas Principales:
1. **Bandeja Histórica Multicriterio:** Consulta paginada con filtros por Código Req. Alta, Código Único, Nombre de Estación, Código de Seguimiento, Estado de Req. Alta, Etapa de Alta y Rango de Fecha de Creación.
2. **Segregación de Datos por Perfil (Multi-Tenant / RBAC):** Visibilidad filtrada automáticamente según la empresa asignada del usuario autenticado (Torrero / Contratista) o visión global irrestricta para gestores internos de Integratel y administradores (`RN-SIT-005`, `RN-GLO-002`).
3. **Ficha Consolidada E2E (Master Detail):** Vista detallada organizada en acordeones colapsables para cada una de las 8 etapas del flujo, con acceso directo para descarga de cada documento y expediente sustentatorio adjunto (`RN-GLO-006`).
4. **Exportación Consolidada a Excel (Multi-Hoja):** Generación de archivo Excel estructurado en 8 pestañas temáticas (Resumen y etapas 1 a 8), sujeto a un límite temporal de búsqueda de 3 meses.
5. **Reporte de Auditoría CSV (Pipe-Delimited):** Extracción del log cronológico de cambios de estado, fechas de validación y usuarios dictaminadores por etapa.
6. **Reporte Especializado Sitios Implementados - Real State:** Modal para descarga mensual/anual de sitios con puesta en servicio formalizada (`P.E.S.`) e identificación contractual para el devengo contable IFRS16.

---

## 2. Diagrama de Flujo E2E: Seguimiento Histórico y Reportería

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales
    start_node(["🟢 Inicio: Acceso a Módulo Histórico B&S"])
    end_consulta(["🔴 Fin: Consulta de Ficha o Reporte Finalizada"])

    %% Subgrafos por Rol / Swimlane
    subgraph UI ["Interfaz de Usuario (Bandeja Histórico B&S)"]
        act_ingreso["Acceder a Menú: Búsqueda & Saneamiento > Histórico B&S"]
        act_filtros["Configurar Filtros de Búsqueda<br>(Req Alta, Cód. Único, Estación, Seguimiento, Estado, Etapa, Fechas)"]
        act_click_filtrar["Pulsar Botón FILTRAR"]
        dec_accion{"¿Qué acción desea ejecutar?"}
        
        %% Acción 1: Ver Detalle
        act_click_ojo["Pulsar Icono Visualizar Histórico (Ojo)"]
        
        %% Acción 2: Exportar Excel
        act_click_excel["Pulsar Botón EXPORTAR A EXCEL"]
        
        %% Acción 3: Reporte de Auditoría
        act_click_auditoria["Pulsar Botón REPORTE DE AUDITORÍA"]
        
        %% Acción 4: Sitios Implementados Real State
        act_click_realstate["Pulsar Botón SITIOS IMPLEMENTADOS - REAL STATE"]
        act_abrir_modal_rs["Desplegar Diálogo Modal Real State"]
        act_seleccionar_mes_anio["Seleccionar Mes y Año (Opcional)"]
        act_click_descargar_rs["Pulsar Descargar en Modal"]
    end

    subgraph FichaDetail ["Consola de Ficha Consolidada E2E"]
        act_render_header["Visualizar Cabecera Contextual:<br>Cód. Seguimiento, Nombre Estación, Estado Req. Alta, Etapa Actual"]
        act_desplegar_acordeon["Desplegar Acordeón de Etapa Deseada<br>(Etapas 1 a 8)"]
        act_consultar_datos["Inspeccionar Atributos Técnicos, Fechas y Evaluadores"]
        dec_descarga_adjunto{"¿Desea descargar expediente adjunto?"}
        act_descargar_adjunto["Pulsar Botón Descargar Documento<br>(FVT/TSS, Planos, Licencias, Contratos, LPE, AC, DC, Acta, Carta)"]
        act_volver_bandeja["Navegar hacia atrás a la Bandeja Histórica"]
    end

    subgraph Backend ["Servicios Backend (ms-sites-inventory)"]
        srv_auth{"Validar Token JWT y Permisos<br>(isViewerBys / Admin)"}
        srv_segregacion["Aplicar Filtro de Segregación por Empresa<br>(visibleForUser: EECC vs Integratel)"]
        srv_query_grid["Ejecutar Consulta Paginada de Seguimiento<br>(DetalleSeguimientoBS con Relaciones)"]
        srv_query_detail["Recuperar Detalle Completo Multi-Etapa E2E<br>(historydetail por trackingcode)"]
        srv_gen_excel["Generar Libro Excel Multi-Pestaña (8 Hojas)<br>(Resumen y Etapas 1 a 8)"]
        srv_stream_csv["Transmitir Stream CSV Delimitado por Pipe '|'<br>(Auditoría con Cód. Único, Estado y Usuario)"]
        srv_gen_realstate["Generar Libro Excel Gestión de Pagos Real State<br>(Filtrado por P.E.S. en Mes/Año)"]
    end

    %% Conexiones del Flujo
    start_node --> act_ingreso
    act_ingreso --> srv_auth
    srv_auth -- "No Autorizado" --> act_bloqueo["Mostrar Mensaje: Permiso Denegado"] --> end_consulta
    srv_auth -- "Autorizado" --> srv_segregacion
    srv_segregacion --> srv_query_grid
    srv_query_grid --> act_filtros
    act_filtros --> act_click_filtrar
    act_click_filtrar --> srv_segregacion
    act_click_filtrar --> dec_accion

    %% Rama 1: Ver Detalle (Ficha Consolidada)
    dec_accion -- "Ver Detalle E2E" --> act_click_ojo
    act_click_ojo --> srv_query_detail
    srv_query_detail --> act_render_header
    act_render_header --> act_desplegar_acordeon
    act_desplegar_acordeon --> act_consultar_datos
    act_consultar_datos --> dec_descarga_adjunto
    dec_descarga_adjunto -- "Sí" --> act_descargar_adjunto --> act_consultar_datos
    dec_descarga_adjunto -- "No" --> act_volver_bandeja
    act_volver_bandeja --> act_filtros

    %% Rama 2: Exportar Excel
    dec_accion -- "Exportar Excel B&S" --> act_click_excel
    act_click_excel --> srv_gen_excel
    srv_gen_excel --> act_recibir_excel["Descargar Archivo: Busqueda-saneamiento-historico.xlsx"]
    act_recibir_excel --> end_consulta

    %% Rama 3: Reporte Auditoría
    dec_accion -- "Reporte Auditoría" --> act_click_auditoria
    act_click_auditoria --> srv_stream_csv
    srv_stream_csv --> act_recibir_csv["Descargar Archivo: reporte-auditoria-bys-DD-MM-YYYY.csv"]
    act_recibir_csv --> end_consulta

    %% Rama 4: Sitios Implementados Real State
    dec_accion -- "Real State SAP" --> act_click_realstate
    act_click_realstate --> act_abrir_modal_rs
    act_abrir_modal_rs --> act_seleccionar_mes_anio
    act_seleccionar_mes_anio --> act_click_descargar_rs
    act_click_descargar_rs --> srv_gen_realstate
    srv_gen_realstate --> act_recibir_rs["Descargar Archivo: sitios-implementados-real-state-DD-MM-YYYY.xlsx"]
    act_recibir_rs --> end_consulta
```

---

## 3. Matriz de Estados y Acordeones en Ficha Consolidada

| N° | Acordeón / Etapa | Entregables y Datos Principales | Documentos Descargables Asociados |
| :---: | :--- | :--- | :--- |
| **0** | **Cabecera Contextual** | Código Seguimiento, Nombre Estación, Estado Req. Alta, Etapa Actual | N/A |
| **1** | **Gestión de Requerimiento de Alta** | Origen Alta, Año Proyecto, Nombre Proyecto, C.U. Creado, C.U. Anterior, Motivo/Argumento Reubicación, Tipo Estación, Lat/Long Probable, Altura Ideal, Radio, Vendor RF, Fecha/Usuario Creación | Presentación del Sitio, Datos del Sitio |
| **2** | **Recepción y Designación de Sitio** | Tipo Construcción, Construcción, Razón Social Empresa, Fecha/Usuario Asignación | N/A |
| **3** | **Gestión de Búsqueda** | Dirección, Lat/Long Exacta, Ubigeo, Zona, MSNM, Enlace Maps, Ubicación Torre, Clasificación, Tipo Torre, Alturas, Mimetizado | Expediente FVT/TSS (`valida_rftssfvt`) |
| **4** | **Gestión de Proyecto** | Anteproyecto, Checklist AP, Póliza de Seguro, Observaciones/Truncos | Planos Anteproyecto, Checklist, Póliza (`valida_anteproyecto`) |
| **5** | **Gestión Administrativa** | Datos de Licencia (FUIT, D.J., Lic. Municipal), Renta (Piso, Infraestructura, Servidumbre, Suministro), Propietarios, Contratos | Licencias, D.J., Contratos Individuales/Terceros, Renta (`valida_licencia`, `valida_renta`, `valida_saneamiento`) |
| **6** | **Gestión de Entrega de Obra** | Acta y verificación física de culminación de obra civil | Archivo LPE (`valida_lpe`) |
| **7** | **Gestión de Energía** | Suministro AC (Tarifa, Concesionaria, Potencia), Suministro DC (Rectificadores, Baterías) | Reporte AC (.zip), Reporte DC (.zip) (`valida_ac`, `valida_dc`) |
| **8** | **Gestión de Implementación** | Acta de Aceptación, Carta de Inicio, Gestor Asignado, Item Plan / Fecha Instalación, Fecha P.E.S., Código Real State SAP | Acta de Aceptación, Carta de Inicio (`valida_acta_aceptacion`, `valida_implementacion`) |

