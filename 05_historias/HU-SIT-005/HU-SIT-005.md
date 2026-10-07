---
id: HU-SIT-005
title: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-005
  - RN-SIT-025
  - RN-SIT-026
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  object_storage: AWS S3
---

# HU-SIT-005 -- Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (`Administrador`, `Operaciones`, `Implementador`) autorizados para importación masiva según matriz RBAC. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Administrador`, `Operaciones` o `Implementador` autorizado para la importación y actualización masiva de atributos de inventario en lote
* **Quiero:** Cargar un archivo estructurado en Excel (`.xlsx`) o CSV (`.csv`) con múltiples Códigos Únicos y sus atributos técnicos, validar su consistencia mediante un asistente guiado de 3 pasos (Wizard) y ejecutar la actualización en lote de los registros conformes
* **Para:** Actualizar masivamente el inventario de sitios en minutos, evitar la edición manual registro a registro en los formularios individuales, mitigar el error humano y garantizar la consistencia estricta contra los catálogos oficiales descargables

## 2. Reglas de Negocio (RN)
* `RN-SIT-032` [Validación / Existencia]: Todo Código Único en el archivo debe preexistir en el inventario activo de Sites Inventory. Sitios inexistentes o pertenecientes al flujo no formalizado de B&S son rechazados individualmente con `MSG-SIT-ERR-014`.
* `RN-SIT-033` [Validación Estricta / Catálogos]: Los valores de texto de cada columna deben coincidir exactamente con los catálogos oficiales descargables. Ante discrepancias o errores tipográficos (ej. `INDOR`), la fila se marca con estado `ERROR` emitiendo `MSG-SIT-ERR-015`.
* `RN-SIT-034` [Obligatoriedad]: `Codigo Unico` es mandatorio en todas las plantillas. En entidades con inspección (`Leyenda de torre`), `Tipo inspección` y `Fecha inspección` son obligatorios (`MSG-SIT-ERR-016`). En plantillas de dos columnas, ambos campos son mandatorios.
* `RN-SIT-035` [Tolerancia a Fallos / Procesamiento Parcial]: Las filas con estado `ERROR` no detienen ni cancelan las filas válidas (`OK`). En el Paso 3 se persisten exclusivamente los registros validados como conformes, emitiendo `MSG-SIT-SUC-003`.
* `RN-SIT-036` [Auditoría Integral Obligatoria]: Toda modificación masiva debe registrar automáticamente en la bitácora transaccional inmutable (`sitios_auditoria_log`) el usuario responsable, timestamp, detalle de cambios y el origen explícito etiquetado como `"IMPORTACIÓN MASIVA"`. Falla en bitácora cancela la operación con `MSG-SIT-ERR-013`.
* `RN-SIT-005` [Seguridad / Segregación]: Control de acceso por perfil y segregación territorial/empresa para operaciones de carga masiva (`sites_inventory:batch:import`).
* `RN-SIT-025` y `RN-SIT-026` [Consistencia Estructural]: Aplicación de reglas de torre (limpieza si es Indoor y formato decimal para alturas en metros).
* `RN-GLO-002` [Seguridad]: Autenticación obligatoria mediante token JWT Bearer.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere scope `sites_inventory:batch:import` y roles autorizados (`ADMINISTRADOR`, `DESPLIEGUE_MOVIL_GESTOR`, `OPERACIONES`).
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/sitios/importacion-masiva/validar` -> Multipart (`file`, `entidad`, `mapeoColumnas`). Procesa hasta 15,000 filas en memoria o streaming reactivo, validando contra catálogos cacheados en Redis (`200 OK` con `ValidacionMasivaResponseDTO`).
  * `POST /api/v1/sitios/importacion-masiva/ejecutar` -> Ejecuta persistencia en lote de filas `OK` en bloques transaccionales (`batch_size=100`) e inserta bitácora (`200 OK` con `EjecucionMasivaResponseDTO`).
  * `GET /api/v1/sitios/importacion-masiva/plantillas/{entidad}` -> Descarga plantilla `.xlsx` con validación de celdas.
  * `GET /api/v1/sitios/importacion-masiva/catalogos/{entidad}` -> Descarga libro `.xlsx` con catálogos maestros válidos.
* **Modelo Relacional (DDL SQL):**
  * Tabla impactada: `sites_inventory.sitios_auditoria_log` (origen `"IMPORTACIÓN MASIVA"`), y tablas satélites de sitios según la entidad actualizada.
* **Eventos Asíncronos / Observabilidad:**
  * Publicación de evento de finalización en Amazon MSK: tópico `telecom.sites.eventos.v1` con evento `ImportacionMasivaCompletadaEvent`.
  * Métricas Micrometer: `sites.bulk.import.records.total`, `sites.bulk.import.errors.total` y timer de procesamiento de archivo.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-SIT-005 @smoke @happy_path
Scenario: Validación y ejecución exitosa de importación masiva de Leyenda de Torre
  Given un usuario autenticado con permiso de importación masiva accede al submenú "IMPORTADOR MASIVO"
  When en el Paso 1 selecciona "¿Qué vas a actualizar?" con "Leyenda de torre"
  And selecciona un archivo válido "actualizacion_torres.xlsx" de 50 registros
  And pulsa el botón "CONTINUAR"
  Then el sistema avanza al Paso 2 desplegando el toast "Archivo procesado." (MSG-SIT-INF-005)
  And muestra los selectores de mapeo de columnas detectadas
  When pulsa el botón "VERIFICAR Y VALIDAR"
  Then el sistema evalúa fila a fila contra el inventario y catálogos maestros
  And muestra la tabla de resultados con 48 registros en estado "OK" y 2 en estado "ERROR"
  And despliega el badge destacado "Tabla de resultados: Cantidad de errores: 2" (MSG-SIT-INF-006)
  When el usuario avanza al Paso 3 y pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN"
  Then el sistema despliega el modal de confirmación MSG-SIT-CNF-002
  When el usuario confirma la acción en el modal
  Then el backend procesa y persiste los 48 registros válidos
  And omite las 2 filas con error sin interrumpir el proceso
  And registra en la bitácora de auditoría de cada sitio el cambio con origen "IMPORTACIÓN MASIVA"
  And emite el mensaje de éxito MSG-SIT-SUC-003 "Importación masiva completada exitosamente. Se actualizaron 48 registros."

@HU-SIT-005 @validation @negative
Scenario: Rechazo por discrepancia de catálogo maestro en celda
  Given el usuario ejecuta la validación de un archivo en el Paso 2
  When una fila contiene en la columna "Ubicación de torre" el valor "INDOR" con error tipográfico
  Then el sistema marca la fila con estado "ERROR" (badge rojo)
  And muestra en la columna Observación el mensaje MSG-SIT-ERR-015 "Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR"
  And incrementa el contador de errores del badge superior

@HU-SIT-005 @validation @negative
Scenario: Rechazo por código único inexistente o perteneciente a B&S
  Given el usuario valida un archivo que contiene el código "NO_EXISTE_99"
  When se ejecuta la verificación contra la base de inventario
  Then la fila es marcada con estado "ERROR"
  And despliega la observación MSG-SIT-ERR-014 "No se pudo procesar ya que no existe o pertenece a BYS."

@HU-SIT-005 @export @audit
Scenario: Descarga de informe de validación con errores detectados
  Given el usuario se encuentra en el Paso 2 con errores detectados en la grilla
  When hace clic en el botón secundario "EXPORTAR"
  Then el sistema genera y descarga un archivo Excel con el detalle de todos los registros, sus estados OK/ERROR y sus observaciones técnicas

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de procesamiento y validación $< 3.0\text{ segundos}$ para lotes de 1,000 filas en memoria. Soporte de archivos de hasta 15,000 filas (máx. 1 MB).
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración de parsers Excel/CSV y validadores $\ge 85\%$.
* **DoR Checklist:** Reglas `RN-SIT-032` a `RN-SIT-036` formalizadas en glosario; catálogo de mensajes `MSG-SIT` validado; capturas As-Is de los 3 pasos inspeccionadas; contratos OpenAPI definidos.
* **DoD Checklist:** Wizard de 3 pasos implementado en Angular 17; procesamiento en bloques con `batch_size=100` y tolerancia a fallos verificado; inserción en bitácora con etiqueta `"IMPORTACIÓN MASIVA"` comprobada; pruebas BDD en verde; PR aprobado para Staging.
