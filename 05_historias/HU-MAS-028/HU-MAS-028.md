---
id: HU-MAS-028
title: "Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories: []
applicable_business_rules:
  - RN-MAS-003
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  cloud_storage: Amazon S3 (AWS SDK v2 Presigner)
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-028 -- Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Proyectos de Despliegue (`ROLE_GESTOR_DESPLIEGUE`), Auditor Técnico o Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)
* **Quiero:** Seleccionar el icono de evidencias (carpeta/nube) sobre una fila de la bandeja de OC CAPEX, abrir una ventana modal interactiva que liste todas las fotografías, protocolos y archivos técnicos de sustento de ejecución de la obra alojados en Amazon S3, visualizando metadatos (nombre de archivo, fecha de subida, tamaño en bytes y miniatura de previsualización), y contar con opciones de descarga directa individual mediante URLs presignadas o descarga masiva del repositorio en un paquete comprimido ZIP
* **Para:** Verificar técnica y visualmente la ejecución física real de las partidas liquidadas en la estación móvil antes de autorizar la conciliación de costos o la certificación contable, garantizando la inmutabilidad y disponibilidad de las evidencias en el almacenamiento cloud de AWS (`RN-MAS-003`, `RN-GLO-001`, `RN-GLO-002`).

## 2. Reglas de Negocio (RN)
* `RN-MAS-003` [Trazabilidad de Evidencias por Itemplan]: Todas las evidencias fotográficas y documentales de ejecución de obra están unívocamente indexadas bajo el prefijo del Itemplan en el bucket S3 corporativo de Más Despliegue, asegurando la correspondencia estricta entre el expediente contractual y los entregables físicos.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional y Consulta Documental]: Toda consulta, visualización y descarga de archivos de sustento genera un registro en la bitácora de auditoría con la identidad del operador (`preferred_username`), código de solicitud, Itemplan y marca de tiempo ISO 8601.
* `RN-GLO-002` [Seguridad en Almacenamiento Cloud y Presigned URLs]: El acceso a los objetos en Amazon S3 se realiza exclusivamente mediante tokens y URLs presignadas temporales con tiempo de vida restringido a 15 minutos (TTL = 900 s), sin exposición pública de buckets ni credenciales de infraestructura.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC` o `ROLE_GETEC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:read_evidences`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3` → Retorna la lista de metadatos de evidencias registradas junto con sus URLs presignadas temporales de Amazon S3 (200 OK / 403 Forbidden / 404 Not Found).
  * `GET /api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3/zip` → Transmite el flujo binario del archivo comprimido `Evidencias_{itemplan}.zip` conteniendo la totalidad de los archivos de sustento (200 OK / 403 Forbidden / 404 Not Found / 500 Internal Server Error).
* **Modelo Relacional (DDL SQL):**
  * Consulta optimizada de solo lectura (`@Transactional(readOnly = true)`) sobre la réplica de Amazon Aurora PostgreSQL consultando la tabla `siom_obra_evidencias` y `planobra`.
  * Registro de auditoría de descargas en `log_auditoria_descargas`.
* **Integración Cloud AWS S3:**
  * Uso de AWS SDK v2 Java (`S3Presigner` y `S3Client`) para generación de URLs presignadas (`GetObjectPresignRequest`) con duración estricta de 15 minutos.
* **Frontend Angular 18+:**
  * Componente modal `EvidenciasAwsModalComponent` (`MatDialog` size `lg`) con grilla paginada `tblEvidenciasAws`, previsualización de imágenes e integración con botones de descarga directa y masiva.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-028 @smoke @happy_path
Scenario: Consulta y descarga individual exitosa de evidencias fotográficas en AWS S3
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:read_evidences" visualiza la bandeja de OC CAPEX
  And la obra "24-001234-CAPEX" registra archivos fotográficos en Amazon S3
  When hace clic en el icono "icnVerEvidenciasAws"
  Then el sistema abre el diálogo modal "mdlEvidenciasAws" y activa "spnCargandoEvidencias"
  And el backend consulta los metadatos y genera las URLs presignadas con vigencia de 15 minutos
  And despliega en "tblEvidenciasAws" la lista de archivos con su nombre, fecha de subida, tamaño y tipo
  And al presionar "btnDescargarEvidenciaIndividual", el navegador descarga el archivo seleccionado directamente desde S3

@HU-MAS-028 @export @zip_download
Scenario: Descarga consolidada de evidencias en paquete comprimido ZIP
  Given el modal "mdlEvidenciasAws" abierto con 8 archivos de evidencias listados
  When el analista pulsa el botón "btnDescargarTodasZip"
  Then el sistema emite la notificación "Se inició la descarga del paquete consolidado de evidencias en formato ZIP." (MSG-MAS-SUC-013)
  And el backend empaqueta los objetos en memoria y transmite el archivo "Evidencias_24-001234-CAPEX.zip" al navegador

@HU-MAS-028 @negative @no_evidences
Scenario: Manejo de obra sin evidencias cargadas en el repositorio S3
  Given una obra recién aperturada sin fotografías subidas en campo
  When el usuario intenta consultar sus evidencias
  Then el modal despliega el mensaje informativo "La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio." (MSG-MAS-ADM-014)
  And los botones de descarga permanecen inhabilitados

@HU-MAS-028 @negative @forbidden_access
Scenario: Denegación de acceso por carencia del scope read_evidences
  Given un usuario autenticado sin el scope "mas_despliegue:orden_compra_capex:read_evidences"
  When intenta invocar el endpoint de evidencias de la obra
  Then el backend deniega la petición con código HTTP 403 Forbidden
  And no se expone ningún enlace presignado de Amazon S3
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 300\text{ ms}$ en $p95$ para recuperar metadatos y generar hasta 50 URLs presignadas de S3.
* **Seguridad Cloud:** Cero credenciales AWS en código fuente o base de datos (uso de IAM Roles for Service Accounts - IRSA en EKS). URLs con expiración estricta de 900 segundos.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-003`, `RN-GLO-001`, `RN-GLO-002`), contrato OpenAPI definido y bucket S3 corporativo configurado.
* **DoD Checklist:** Pruebas unitarias con mocks de S3 y cobertura $\ge 85\%$, escenarios BDD en verde, escaneo SonarQube sin observaciones y visores interactivos HTML validados.

