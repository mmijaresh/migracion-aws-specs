---
id: HU-FIJ-251
title: "Tablero Read-Only y Exportación de Auditoría Económica PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-249
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-017
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3"
last_updated: 2026-11-11
---

# HU-FIJ-251 — Tablero Read-Only y Exportación de Auditoría Económica PIN

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) u Operador de Empresa Colaboradora (EECC) autorizado con perfil técnico oficial (perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149], scope `fija:ptr_pendiente_pin:read`).
* **Quiero:** Disponer de un tablero estrictamente inmutable de solo lectura (sin hipervínculos de navegación en el Itemplan ni botones de mutación en las filas de la tabla), maximizar la grilla en modo pantalla completa, imprimir reportes tabulares limpios y exportar el universo completo de órdenes filtradas a formatos Excel (.xlsx) y CSV texto plano.
* **Para:** Garantizar la inalterabilidad de los expedientes durante auditorías de control interno y facilitar la conciliación contable y económica fuera de línea entre Integratel y las contratistas colaboradoras, preservando el aislamiento territorial de datos de las EECC.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES` ([bandeja_ptr_interna_pendiente_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md)), Consola de Consulta Pasiva de PTRs Pendientes de Planta Interna (`/bandPendientes`).
* **Dentro del Alcance:**
  * Modo Pantalla Completa (`btnPantallaCompleta` / `btnFullscreen`): Maximización reactiva del contenedor de la grilla mediante la API Fullscreen del navegador, ocultando menús laterales y barras globales para inspección holgada de las 11 columnas operativas.
  * Impresión Limpia (`btnImprimir` / `btnImpr`): Generación de hoja de estilo `@media print` que formatea la vista tabular para impresión física o guardado en PDF vectorial.
  * Exportación Masiva a Excel (`btnExportarExcel`): Descarga asíncrona mediante streaming HTTP de archivo binario `.xlsx` (Apache POI SXSSFWorkbook) conteniendo el universo total filtrado (11 columnas estructuradas, formatos numéricos monetarios `#0.00` y metadatos de auditoría).
  * Exportación a CSV Texto Plano (`btnExportarCsv`): Descarga de archivo `.csv` con codificación UTF-8 con BOM, delimitador por comas y sin truncamiento alfanumérico.
  * Blindaje Read-Only Inmutable: Despliegue de la columna `ITEMPLAN` en texto plano estricto (cero enlaces clickeables, cero redirecciones) y ausencia total de botones de acción en las filas (`RN-FIJ-017`).
  * Aislamiento Territorial por EECC: Para perfiles de contrata (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]), tanto la vista tabular como los reportes descargados se filtran estrictamente por la contrata asociada al claim del token JWT (`custom:eecc_id`), garantizando confidencialidad inter-contrata (`RN-FIJ-017`).
  * Auditoría Pasiva de Seguridad: Registro automático de estampa de auditoría en logs de seguridad ante cada evento de exportación (`RN-GLO-002`).
* **Fuera del Alcance:**
  * Modificación, edición o aprobación de órdenes: La bandeja es 100% de consulta pasiva; los procesos de cotización (`HU-FIJ-243..245`), aprobación (`HU-FIJ-240..242`) o validación (`HU-FIJ-252..254`) se ejecutan en sus bandejas respectivas.
  * Mutación de estados en base de datos: Las acciones de exportación, impresión o visualización no generan transiciones de estado ni alteran tablas de obra.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Scope de Autorización | Acceso a la bandeja y a los servicios de exportación restringido exclusivamente a perfiles autorizados con Permiso DB ID 65 y scope `fija:ptr_pendiente_pin:read`. | Seguridad / Bloqueante | `MSG-FIJ-742` |
| `RN-GLO-002` | Trazabilidad y Auditoría Pasiva | Toda invocación del servicio de exportación (Excel o CSV) debe registrar en la bitácora de seguridad el ID de usuario, IP de origen, timestamp UTC, formato solicitado y parámetros de filtrado aplicados. | Auditoría Pasiva | — |
| `RN-FIJ-017` | Carácter Estrictamente Informativo y Aislamiento EECC | La grilla opera como un visor pasivo inmutable sin hipervínculos en Itemplan ni botones de fila. Para usuarios EECC, los datos se aíslan estrictamente por su ID de contrata en visualización y exportación. | Poka-Yoke de Interfaz / Gobernanza | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-741`: *"Su sesión ha caducado, recargue la página nuevamente."* (Token JWT expirado o inválido).
* `MSG-FIJ-742`: *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* (Intento de acceso o exportación sin perfil o scope requerido).
* `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* (Búsqueda o exportación sin registros coincidentes).
* `MSG-FIJ-744`: *"Ocurrió un error al compilar los registros de la bandeja de pendientes."* (Falla interna de base de datos o compilación del archivo binario).
* `MSG-FIJ-746`: *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* (Recuperación conforme de los datos tabulares).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:ptr_pendiente_pin:read` (Permiso DB ID 65). Perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `TERRITORIO_INGENIERIA_CONTRATAS` (127), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149). Header obligatorio: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (para aislamiento territorial de contrata).
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/pendientes/exportar`: Endpoint de exportación masiva con streaming HTTP y procesamiento eficiente en memoria (Apache POI SXSSFWorkbook / CSV Writer).
    * *Query Params:*
      * `formato`: Enum obligatorio (`xlsx`, `csv`). Por defecto `xlsx`.
      * `idProyecto`: Integer opcional para filtro por proyecto macro.
      * `idSubProyecto`: Integer opcional para filtro por subproyecto PIN.
      * `itemplan`: String opcional (10 caracteres) para filtro directo.
    * *Respuestas:*
      * `200 OK`: Stream binario `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (para `.xlsx`) o `text/csv; charset=UTF-8` (para `.csv`) con cabecera `Content-Disposition: attachment; filename="reporte_ptr_pendientes_pin_YYYYMMDD_HHmmss.[xlsx|csv]"`.
      * `400 Bad Request`: Formato no soportado o parámetros inconsistentes.
      * `401 Unauthorized`: Token JWT ausente o vencido (`MSG-FIJ-741`).
      * `403 Forbidden`: Usuario sin scope `fija:ptr_pendiente_pin:read` (`MSG-FIJ-742`).
      * `404 Not Found`: No se encontraron registros para exportar con los filtros suministrados (`MSG-FIJ-743`).
      * `500 Internal Server Error`: Falla interna durante la generación del stream (`MSG-FIJ-744`).
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora Serverless v2 - Solo Lectura):**
  * `fija.planobra`: Fuente del código de Itemplan, zonal, central MDF y empresa colaboradora.
  * `fija.ptr_planta_interna`: Fuente de la PTR, valores `valor_material`, `valor_mo`, `total_ptr`, subestado de PTR activa (`estado_ptr = 1` sobre Itemplan en `EN OBRA` [`id_estado_plan = 3`]) y fecha prevista de ejecución.
  * `fija.subproyecto`: Denominación del subproyecto técnico PIN.
  * `fija.central`: Nombre y código de la central técnica / MDF.
  * `fija.empresa_colab`: Razón social de la contratista asignada.
* **Eventos Asíncronos y Auditoría Pasiva:**
  * Registro de log transaccional pasivo en `fija.log_exportacion` o emisión asíncrona hacia tópico de auditoría `telecom.fija.auditoria.exportacion.v1` (`ReporteExportadoEvent`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-251 @smoke @happy_path
Escenario: Exportación exitosa de órdenes de auditoría a formato Excel
  Dado que el auditor visualiza 45 registros filtrados en la Bandeja PTR Interna Pendiente
  Cuando presiona el botón "btnExportarExcel"
  Entonces el sistema compila los 45 registros correspondientes al universo filtrado
  Y genera y descarga un archivo ".xlsx" conteniendo las 11 columnas operativas de la grilla
  Y preserva la exactitud de los importes decimales de COSTO MAT, COSTO MO y TOTAL con formato de moneda
  Y registra la estampa de auditoría pasiva en los logs de seguridad.

@HU-FIJ-251 @happy_path @csv_export
Escenario: Exportación a archivo delimitado por comas (CSV)
  Dado que el usuario requiere procesar los datos en una herramienta analítica externa
  Cuando pulsa "btnExportarCsv"
  Entonces el sistema descarga el archivo ".csv" con codificación UTF-8 con BOM sin pérdida de caracteres especiales ni tildes
  Y las 11 columnas coinciden exactamente con la disposición de la grilla en pantalla.

@HU-FIJ-251 @alternative @fullscreen
Escenario: Alternancia a modo pantalla completa
  Dado que el usuario se encuentra en la vista estándar de la bandeja
  Cuando hace clic en "btnPantallaCompleta"
  Entonces el contenedor de la grilla se expande a la resolución completa del monitor ocultando barras de navegación
  Y el ícono del botón conmuta a modo contraer
  Y al hacer clic nuevamente retorna a la vista estándar.

@HU-FIJ-251 @alternative @print
Escenario: Generación de vista de impresión tabular limpia
  Dado que el usuario requiere imprimir el reporte de órdenes en ejecución
  Cuando hace clic en "btnImprimir"
  Entonces el sistema abre el diálogo de impresión del navegador aplicando la hoja de estilo de impresión
  Y oculta los controles utilitarios de cabecera, filtros superiores y barras de navegación.

@HU-FIJ-251 @security @eecc_isolation
Escenario: Aislamiento territorial de datos para usuario de Empresa Colaboradora
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" perteneciente a la contrata "LARI" solicita exportar el reporte
  Cuando el microservicio ejecuta la consulta de exportación
  Entonces inyecta automáticamente el filtro de empresa colaboradora asociada al claim del token JWT
  Y el archivo descargado contiene únicamente las órdenes asignadas a "LARI" sin exponer información de otras contratas.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y SLA:** Streaming HTTP de exportación iniciado en $< 1.5\text{ s}$ para un volumen de hasta 10,000 registros. Consumo de memoria en backend acotado mediante streaming con Apache POI `SXSSFWorkbook` (ventana deslizante de 100 filas en memoria).
* **NFR Seguridad:** Cero vulnerabilidades de inyección SQL mediante consultas parametrizadas JPA/Hibernate. Cero fuga de información sensible entre contratas mediante ABAC estricto a nivel de repositorio.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración en backend $\ge 85\%$ (`@WebMvcTest`, `@DataJpaTest`) validando generación de streams XLSX/CSV y filtros de aislamiento territorial.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-017`), mensajes oficiales mapeados, contratos OpenAPI 3.0 definidos y matriz de 11 columnas homologada con evidencia de producción.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y suite documental completa generada en `05_historias/HU-FIJ-251/` con estado `Generated`.
