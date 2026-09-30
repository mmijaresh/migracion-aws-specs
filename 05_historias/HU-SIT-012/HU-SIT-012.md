---
id: HU-SIT-012
title: Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-REP-003
  - RN-REP-004
  - RN-SIT-005
  - RN-SIT-078
  - RN-SIT-079
  - RN-SIT-080
  - RN-SIT-081
  - RN-SIT-082
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  storage: Amazon S3 (Bucket de Reportes Efímeros)
---

# HU-SIT-012 -- Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con rol de visualizador / gestor de Códigos Únicos (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR` o rol operativo con permiso `Visualizar Codigo Unico` o `Exportar Codigo Unico` -- `RN-SIT-078`)
* **Quiero:** Poder descargar en un solo clic el inventario completo o filtrado de códigos únicos en formato libro Excel (`.xlsx`) estructurado en dos hojas relacionales ("Resumen" y "Propietarios"), o en formato plano CSV liviano empaquetado en un archivo comprimido (`.zip`) con dos archivos homólogos
* **Para:** Realizar análisis posterior offline, conciliar inventario físico y contractual, elaborar reportes ejecutivos o regulatorios, y compartir información masiva sin saturar la red corporativa ni experimentar caídas de memoria o congelamiento en el navegador

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Prerrequisito de Autenticación y Rol Activo]: Toda invocación al servicio de exportación exige un token JWT válido y rol autorizado en Sites Inventory.
* `RN-REP-003` [Seguridad y Restricción de Visibilidad por Perfil]: Contratistas y empresas colaboradoras externas solo pueden exportar sitios vinculados a su propia empresa o asignación.
* `RN-REP-004` [Optimización de Consultas Analíticas (Read-Models)]: La extracción masiva debe consumir modelos de lectura o réplicas de lectura de Aurora, prohibiendo queries con bloqueos a tablas transaccionales.
* `RN-SIT-005` [Permisos de Acceso y Segregación por Empresa]: El inventario visible y exportable está segregado por la empresa del usuario autenticado.
* `RN-SIT-078` [Permisos de Acceso y Autorización para Exportación de Códigos Únicos]: Requiere el permiso específico `Visualizar Codigo Unico` o `Exportar Codigo Unico`. Si el usuario carece de permiso, los controles de exportación no se renderizan o rechazan la petición con HTTP 403 (`MSG-SIT-ERR-009`).
* `RN-SIT-079` [Consistencia e Integridad Relacional 1 a 1 entre Resumen y Propietarios]: Cada fila en "Resumen" (45 atributos) debe tener su correspondencia exacta fila por fila en "Propietarios" (48 atributos) con el mismo `Codigo Unico`, manteniendo ordenación determinística idéntica en ambos bloques (total 93 columnas).
* `RN-SIT-080` [Respeto Estricto de Criterios y Filtros Dinámicos en la Exportación]: Si no hay filtros aplicados, exporta la totalidad del inventario (~17,920 registros). Si hay filtros aplicados en la grilla, exporta única y exclusivamente el subconjunto coincidente. Si el set es vacío, notifica con `MSG-SIT-INF-001`.
* `RN-SIT-081` [Empaquetamiento Comprimido (ZIP) y Dualidad de Archivos CSV]: La opción "Descargar CSV" empaqueta obligatoriamente en un contenedor `.zip` exactamente dos archivos CSV: `reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`. Tooltip interactivo muestra `MSG-SIT-INF-008`.
* `RN-SIT-082` [Generación Streaming Asíncrona y Rendimiento ante Volúmenes Masivos]: Para evitar caídas por `OutOfMemoryError` en el servidor y congelamiento del cliente, la extracción opera mediante streaming con cursores JDBC/JPA y buffer temporal en S3 con URL prefirmada o chunked streaming HTTP. El frontend emite feedback inmediato (`MSG-SIT-INF-002`).

## 3. Criterios de Aceptación (Gherkin BDD)

### Escenario 1: Exportación directa en formato Excel (.xlsx) con filtros dinámicos activos
* **Dado que** un usuario con rol `ROLE_DESPLIEGUE_MOVIL_GESTOR` se encuentra en el módulo `/uniquecodes/`
* **Y** ha filtrado la grilla por Tipo de Estación = "EBC", Estado = "Activo" y Operatividad = "Operativo", obteniendo 3,492 sitios
* **Cuando** hace clic en el botón primario `EXCEL` de la barra de herramientas
* **Entonces** el sistema muestra la notificación Toast informativa `MSG-SIT-INF-002`: *"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."*
* **Y** genera y descarga un archivo `reporte_codigos_unicos_[TIMESTAMP].xlsx` que contiene exactamente dos hojas:
  * Hoja 1 ("Resumen") con 45 columnas y 3,492 filas de datos
  * Hoja 2 ("Propietarios") con 48 columnas y 3,492 filas de datos
* **Y** la correlación fila por fila entre ambas hojas es idéntica con el mismo `Codigo Unico` (`RN-SIT-079`, `RN-SIT-080`).

### Escenario 2: Descarga masiva en formato CSV Comprimido en ZIP (.zip) para el catálogo completo
* **Dado que** un usuario con rol `ROLE_PLANESTRATEGICA_CONTROLADOR` se encuentra en la grilla general sin filtros aplicados (~17,920 sitios)
* **Cuando** despliega el menú contextual de opciones adicionales (`•••`) y posiciona el cursor sobre "Descargar CSV"
* **Entonces** visualiza el tooltip oficial `MSG-SIT-INF-008`: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"*
* **Y** al hacer clic en "Descargar CSV", el backend procesa la exportación en streaming sin saturar la memoria RAM (`RN-SIT-082`)
* **Y** descarga automáticamente un archivo comprimido `reporte_codigos_unicos_[TIMESTAMP].zip` que contiene exactamente:
  * `reporte-codigos-unicos-resumen.csv` (45 columnas, ~17,920 registros)
  * `reporte-codigos-unicos-propietarios.csv` (48 columnas, ~17,920 registros) (`RN-SIT-081`).

### Escenario 3: Intento de exportación con set de resultados vacío
* **Dado que** el usuario aplica una combinación de filtros dinámicos que no arroja registros (0 sitios coincidentes)
* **Cuando** hace clic en el botón `EXCEL` o en la opción "Descargar CSV"
* **Entonces** el sistema interrumpe la exportación y muestra la alerta informativa `MSG-SIT-INF-001`: *"No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados."*
* **Y** no se descarga ningún archivo ni se consume procesamiento de streaming innecesario.

### Escenario 4: Rechazo por falta de permisos de exportación (RBAC)
* **Dado que** un usuario autenticado que no cuenta con el permiso `Exportar Codigo Unico` intenta consumir el endpoint de exportación por API
* **Cuando** envía la solicitud `POST /api/v1/sites-inventory/reportes/exportar-excel`
* **Entonces** el gateway rechaza la petición con código HTTP `403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para ejecutar esta acción."* (`RN-SIT-078`).

## 4. Especificación Técnica

### 4.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR`, `ROLE_ADMIN`
* **OAuth2 Scope:** `sites-inventory:reportes:exportar`

### 4.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Generación y Descarga de Reporte Excel (.xlsx)
* **Ruta:** `POST /api/v1/sites-inventory/reportes/codigos-unicos/excel`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Request Body:**
```json
{
  "filtros": {
    "codigoUnico": "",
    "nombreEstacion": "",
    "tipoEstacion": "EBC",
    "estadoGlobal": "Activo",
    "operatividadGlobal": "Operativo",
    "flagRenta": "Con renta",
    "fechaTraficoDesde": "2026-01-01",
    "fechaTraficoHasta": "2026-09-30"
  },
  "ordenamiento": {
    "campo": "codigoUnico",
    "direccion": "ASC"
  }
}
```
* **Response 200 OK:** Stream binario con cabecera `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` y `Content-Disposition: attachment; filename="reporte_codigos_unicos_20260930_113000.xlsx"`.
* **Response 403 Forbidden:**
```json
{
  "codigo": "MSG-SIT-ERR-009",
  "mensaje": "No cuenta con los permisos requeridos para ejecutar esta acción.",
  "timestamp": "2026-09-30T15:30:00Z"
}
```

#### Endpoint 2: Generación y Descarga de Reporte CSV Comprimido (.zip)
* **Ruta:** `POST /api/v1/sites-inventory/reportes/codigos-unicos/csv-zip`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Request Body:** Homólogo al Endpoint 1 (objeto de filtros reactivos).
* **Response 200 OK:** Stream binario con cabecera `Content-Type: application/zip` y `Content-Disposition: attachment; filename="reporte_codigos_unicos_20260930_113000.zip"`.

### 4.3 Esquema Relacional de Base de Datos (DDL PostgreSQL Aurora)
La generación de reportes masivos consume la vista materializada optimizada `vw_sitios_reporte_unificado` y registra la auditoría de exportación en `sitio_exportacion_auditoria`:

```sql
-- Vista optimizada para lectura sin bloqueos transaccionales (RN-REP-004)
CREATE MATERIALIZED VIEW IF NOT EXISTS site.vw_sitios_reporte_unificado AS
SELECT 
    s.codigo_unico AS "Codigo Unico",
    s.codigos_similares AS "Codigos Unicos Similares",
    s.codigo_principal AS "Codigo Unico Principal",
    s.codigo_anterior AS "Codigo Unico Anterior",
    s.codigo_reubicado AS "Codigo Unico Reubicado",
    s.tipo_estacion AS "Tipo estacion",
    s.nombre_estacion AS "Nombre Estacion",
    s.estado_requerimiento_alta AS "Estado de Requerimiento de Alta (Estacion Movil)",
    s.estado_global AS "Estado Global Sitio",
    s.operatividad_global AS "Operatividad Global Sitio",
    s.direccion AS "Direccion",
    s.latitud AS "Latitud",
    s.longitud AS "Longitud",
    s.departamento AS "Departamento",
    s.provincia AS "Provincia",
    s.distrito AS "Distrito",
    s.centro_poblado AS "Centro Poblado",
    s.codigo_ubigeo AS "Codigo Ubigeo",
    s.tipo_zona AS "Tipo de zona",
    s.msnm AS "M.S.N.M",
    s.ubicacion_torre AS "Ubicacion de torre",
    s.clasificacion_torre AS "Clasificacion de torre",
    s.tipo_torre AS "Tipo de torre",
    s.altura_torre AS "Altura de torre (m)",
    s.altura_edificio AS "Altura de edificio (m)",
    s.tipo_mimetizado AS "Tipo de Mimetizado",
    s.mimetizado AS "Mimetizado",
    s.indicativo_trafico AS "Indicativo Trafico",
    TO_CHAR(s.ultima_fecha_trafico, 'DD/MM/YYYY') AS "Ultima Fecha de Tráfico registrado",
    TO_CHAR(s.primera_fecha_pes, 'DD/MM/YYYY') AS "Primera Fecha Puesta en Servicio",
    TO_CHAR(s.fecha_baja, 'DD/MM/YYYY') AS "Fecha de Baja de Site (Global)",
    TO_CHAR(s.fecha_trunco, 'DD/MM/YYYY') AS "Fecha Trunco",
    s.ran_sharing AS "Ran sharing",
    s.propietario_resumen AS "Propietario Resumen",
    s.propietario_infra AS "Propietario [infra]",
    s.propietario_piso AS "Propietario [piso]",
    s.flag_renta AS "Flag renta",
    s.propietario_servicio AS "Propietario [Servicio]",
    s.subtipo_ebc AS "Subtipo (EBC)",
    s.medio_tx AS "Medio Tx",
    s.vendor_equipo AS "Vendor Equipo",
    s.tipo_gerencia AS "Tipo Gerencia",
    s.redirec_trafico AS "Redirec. Trafico",
    s.codigo_mtc AS "Codigo MTC",
    s.alrededor_penitenciario AS "Alrededor de Penitenciario?",
    -- Atributos de Propietarios y Contratos
    p.indicativo_renta_infra AS "Indicativo Renta [infra]",
    p.tipo_adquisicion_infra AS "Tipo de Adquisicion [infra]",
    p.propietario_infra_prop AS "Propietario [infra] Propietarios",
    p.tipo_plazo_infra AS "Tipo plazo [infra]",
    p.plazo_contrato_infra AS "Plazo Contrato [infra]",
    p.tipo_moneda_infra AS "Tipo Moneda [infra]",
    p.monto_infra AS "Monto [infra]",
    TO_CHAR(p.fecha_inicio_infra, 'DD/MM/YYYY') AS "Fecha inicio [infra]",
    TO_CHAR(p.fecha_fin_infra, 'DD/MM/YYYY') AS "Fecha fin [infra]",
    p.limite_dias_infra AS "Limite dias [infra]",
    p.tipo_instalacion AS "Tipo instalacion",
    p.indicativo_renta_piso AS "Indicativo Renta [piso]",
    p.tipo_adquisicion_piso AS "Tipo de Adquisicion [piso]",
    p.propietario_piso_prop AS "Propietario [piso] Propietarios",
    p.tipo_plazo_piso AS "Tipo plazo [piso]",
    p.plazo_contrato_piso AS "Plazo Contrato [piso]",
    p.tipo_moneda_piso AS "Tipo Moneda [piso]",
    p.monto_piso AS "Monto [piso]",
    TO_CHAR(p.fecha_inicio_piso, 'DD/MM/YYYY') AS "Fecha inicio [piso]",
    TO_CHAR(p.fecha_fin_piso, 'DD/MM/YYYY') AS "Fecha fin [piso]",
    p.limite_dias_piso AS "Limite dias [piso]",
    p.indicativo_renta_sapiso AS "Indicativo Renta [S.A-piso]",
    p.tipo_adquisicion_sapiso AS "Tipo de Adquisicion [S.A-piso]",
    p.propietario_sapiso AS "Propietario [S.A-piso]",
    p.tipo_plazo_sapiso AS "Tipo plazo [S.A-piso]",
    p.plazo_contrato_sapiso AS "Plazo Contrato [S.A-piso]",
    p.tipo_moneda_sapiso AS "Tipo Moneda [S.A-piso]",
    p.monto_sapiso AS "Monto [S.A-piso]",
    TO_CHAR(p.fecha_inicio_sapiso, 'DD/MM/YYYY') AS "Fecha inicio [S.A-piso]",
    TO_CHAR(p.fecha_fin_sapiso, 'DD/MM/YYYY') AS "Fecha fin [S.A-piso]",
    p.limite_dias_sapiso AS "Limite dias [S.A-piso]",
    p.tipo_adquisicion_servpaso AS "Tipo de Adquisicion [Serv.Paso]",
    p.propietario_servpaso AS "Propietario [Serv.Paso]",
    p.tipo_adquisicion_sumelec AS "Tipo de Adquisicion [Sum.Elec]",
    p.propietario_sumelec AS "Propietario [Sum.Elec]",
    p.empresa_sumelec AS "Empresa [Sum.Elec]",
    p.tarifa_sumelec AS "Tarifa [Sum.Elec]",
    p.num_suministro_sumelec AS "N° de Suministro [Sum.Elec]",
    p.tarifa_sumelec_2 AS "Tarifa [Sum.Elec] (2)",
    p.local_se_sumelec AS "Local S.E. [Sum.Elec]",
    p.potencia_contratada_sumelec AS "Potencia Contratada [Sum.Elec]",
    p.indicativo_renta_ea AS "Indicativo Renta [E.A.]",
    p.tipo_moneda_ea AS "Tipo Moneda [E.A.]",
    p.monto_ea AS "Monto [E.A.]",
    TO_CHAR(p.fecha_inicio_ea, 'DD/MM/YYYY') AS "Fecha Inicio Contrato [E.A.]",
    TO_CHAR(p.fecha_fin_ea, 'DD/MM/YYYY') AS "Fecha Fin Contrato [E.A.]",
    p.tipo_plazo_ea AS "Tipo Plazo [E.A.]",
    s.id_empresa
FROM site.sitio s
LEFT JOIN site.sitio_propietario_contrato p ON s.codigo_unico = p.codigo_unico;

CREATE UNIQUE INDEX IF NOT EXISTS idx_vw_sitios_rep_cod ON site.vw_sitios_reporte_unificado ("Codigo Unico");

-- Tabla de Trazabilidad y Auditoría de Exportaciones
CREATE TABLE IF NOT EXISTS site.sitio_exportacion_auditoria (
    id_auditoria BIGSERIAL PRIMARY KEY,
    usuario_id VARCHAR(100) NOT NULL,
    formato_exportacion VARCHAR(20) NOT NULL, -- 'EXCEL' o 'CSV_ZIP'
    total_registros_exportados INT NOT NULL,
    criterios_filtros_json JSONB,
    duracion_ms BIGINT NOT NULL,
    ip_origen VARCHAR(45),
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

### 4.4 Evento Kafka de Auditoría (AWS MSK)
* **Topic:** `hublean.sites-inventory.reporte-exportado.v1`
* **Key:** `usuarioId`
* **Payload:**
```json
{
  "eventId": "evt-exp-9941a87b",
  "eventType": "REPORTE_CODIGOS_UNICOS_EXPORTADO",
  "timestamp": "2026-09-30T15:30:15Z",
  "usuarioId": "usr_controlador_01",
  "empresaId": 1,
  "formato": "EXCEL",
  "totalRegistros": 3492,
  "duracionGeneracionMs": 1420,
  "filtrosAplicados": {
    "tipoEstacion": "EBC",
    "estadoGlobal": "Activo"
  }
}
```

## 5. Evidencias Visuales y Trazabilidad

### 5.1 Capturas de Interfaz del Sistema As-Is
* **Barra de Herramientas y Botón EXCEL:** [`assets/descarga_reportes_codigos_unicos_1.png`](assets/descarga_reportes_codigos_unicos_1.png)  
  *Vista de la cabecera superior con los ~17,920 sitios iniciales y los botones de acción.*
* **Menú Desplegable y Tooltip CSV:** [`assets/descarga_reportes_codigos_unicos_2.png`](assets/descarga_reportes_codigos_unicos_2.png)  
  *Activación del tooltip `MSG-SIT-INF-008` al hacer hover sobre la opción 'Descargar CSV'.*
* **Grilla Filtrada para Delimitación del Reporte:** [`assets/descarga_reportes_codigos_unicos_3.png`](assets/descarga_reportes_codigos_unicos_3.png)  
  *Visualización del universo delimitado a 3,492 registros tras aplicar criterios dinámicos.*
* **Plantilla de Referencia Excel:** [`assets/reporte-codigos-unicos-ejemplo.xlsx`](assets/reporte-codigos-unicos-ejemplo.xlsx)  
* **Archivos Homólogos CSV:** [`assets/reporte-codigos-unicos-csv/`](assets/reporte-codigos-unicos-csv/)

### 5.2 Trazabilidad de Proceso
* **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/exportacion_reportes_codigos_unicos.md`](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/02_contexto/flujos/sites_inventory/exportacion_reportes_codigos_unicos.md)
* **Historias Relacionadas:** [HU-SIT-001](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-001/HU-SIT-001.md), [HU-SIT-004](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-004/HU-SIT-004.md), [HU-SIT-005](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-005/HU-SIT-005.md)
