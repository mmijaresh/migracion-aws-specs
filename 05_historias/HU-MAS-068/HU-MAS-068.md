---
id: "HU-MAS-068"
code: "HU-MAS-068"
title: "Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 12.00
qa_hours: 6.00
infra_hours: 4.00
total_hours: 30.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-065"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-068"
  - "MSG-MAS-LNF-004"
  - "MSG-MAS-ERR-068"
  - "MSG-MAS-CNF-068"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
last_updated: "2026-11-19"
---

# HU-MAS-068: Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-068` |
| **Título** | Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (12h Dev, 6h QA, 4h Infra = 30h Totales) |
| **Estado** | `Validado Funcional` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero OPEX de Más Despliegue,  
**Quiero** descargar una plantilla estructurada en formato Excel (`.xlsx`), cargar un archivo con múltiples asignaciones de presupuesto anualizado por Línea OPEX y Fase, previsualizar en una grilla reactiva el diagnóstico automático fila por fila y confirmar la inserción o actualización batch en la base de datos,  
**Para** aperturar y parametrizar masivamente los techos presupuestarios anuales de gasto corriente al cierre de ejercicio contable, reduciendo radicalmente el tiempo operativo de captura manual y asegurando la consistencia e integridad referencial de los fondos (`RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Tipo | Condición Lógica / Validación Algorítmica | Mensaje / Código de Control |
| :--- | :---: | :--- | :--- |
| **`RN-MAS-010`** | Clasificación | **Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Toda línea y presupuesto procesado por lote debe corresponder estrictamente a gasto operativo corriente (**OPEX**), rechazando partidas de inversión o de capitalización directa. | `MSG-MAS-ERR-068` |
| **`RN-MAS-022`** | Bloqueante | **Validación Presupuestal OPEX y Consistencia de Montos en Lote:** <br>1. *Resolución de Catálogos:* Las líneas y fases deben existir activas en las tablas maestras `linea_opex` y `fase`.<br>2. *Monto Positivo:* El presupuesto asignado debe ser numérico y estrictamente mayor a cero ($> 0$).<br>3. *No Reducción bajo Consumo:* Si ya existe un registro previo en `lineaopex_fase`, el nuevo monto no puede ser inferior al monto ya comprometido (`monto_real + monto_proyectado`). Las filas no aptas se marcan como `RECHAZADO`. | `MSG-MAS-LNF-004`<br>`MSG-MAS-ERR-068` |
| **`RN-GLO-001`** | Transición | **Auditoría Inmutable:** Todo registro insertado o actualizado mediante el procesamiento batch almacena `id_usuario_registro` / `id_usuario_modifica`, timestamp del servidor UTC y estado `1: ACTIVO`. | `MSG-MAS-SUC-068` |
| **`RN-GLO-002`** | Seguridad | **Prerrequisito de Autenticación y Rol Activo RBAC/JWT:** Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_fase:import`. | HTTP 401 / 403 Forbidden |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (OAuth2 / RBAC / ABAC):**
  * Roles Autorizados: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
  * Scope: `mas_despliegue:presupuesto:linea_fase:import`.
  * ABAC Claims: `custom:segmento == "MAS_DESPLIEGUE"` y `custom:tipo_financiamiento == "OPEX"`.
* **Endpoints API RESTful (OpenAPI 3.0):**
  * `GET /api/v1/mas-despliegue/presupuesto/lineas-fases/plantilla`: Descarga de la plantilla estructurada `.xlsx` con columnas protegidas (`LINEA_OPEX`, `FASE`, `PRESUPUESTO`).
  * `POST /api/v1/mas-despliegue/presupuesto/lineas-fases/analizar-archivo`: Carga multipart (`file: MultipartFile`, máx. 10 MB). Utiliza Apache POI Streaming (SXSSF/SAX) para parsing reactivo en memoria, resolución de IDs en caché/BD y retorno del diagnóstico fila por fila.
  * `POST /api/v1/mas-despliegue/presupuesto/lineas-fases/confirmar-importacion`: Inserción o actualización batch (`upsert`) en `lineaopex_fase` ejecutada bajo transacción atómica `@Transactional`.
* **Modelo de Datos Relacional (PostgreSQL Aurora):**
  * Tabla impactada: `lineaopex_fase` (`id`, `id_linea_opex`, `fase_anual`, `monto_asignado`, `monto_real`, `monto_proyectado`, `estado`, `id_usuario_registro`, `fecha_registro`).
  * Catálogos validados: `linea_opex` (filtro `tipo_financiamiento = 'OPEX'`), `fase` (`estado = 1`).
* **Manejo de Errores y Códigos HTTP:**
  * `200 OK`: Análisis de archivo completado o importación confirmada con éxito.
  * `400 Bad Request`: Formato de archivo corrupto, extensión no soportada (diferente a `.xlsx`) o cabeceras faltantes.
  * `422 Unprocessable Entity`: Archivo sin ninguna fila apta o lote vacío (`MSG-MAS-ERR-068`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-068 @smoke @happy_path
Escenario: Carga e importación masiva exitosa de presupuestos OPEX por Fase
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:import" está autenticado
  Y dispone de un archivo Excel con 10 asignaciones presupuestales válidas
  Cuando carga el archivo en "fupPlantillaPresupuestoFase" y presiona "btnProcesarArchivoExcelFase"
  Entonces el sistema procesa el lote y muestra las 10 filas en "tblPrevisualizacionLoteFase" con badge "APTO"
  Y al presionar "btnConfirmarImportacionFase"
  Entonces el backend persiste 10 registros en "lineaopex_fase" con estado ACTIVO
  Y cierra el modal de importación
  Y despliega la confirmación oficial "MSG-MAS-SUC-068"
  Y actualiza la grilla principal con los nuevos techos presupuestales

@HU-MAS-068 @negative @validation
Escenario: Detección y rechazo de filas con líneas inexistentes o montos negativos
  Dado que el archivo Excel contiene 7 filas válidas, 2 con nombres de línea inexistentes y 1 con presupuesto negativo
  Cuando el usuario procesa el archivo
  Entonces la grilla clasifica 7 filas como "APTO" y 3 filas como "RECHAZADO" con diagnósticos descriptivos
  Y emite la advertencia oficial "MSG-MAS-LNF-004": "Error en las filas de la plantilla de carga masiva."
  Y permite confirmar la importación exclusivamente para las 7 filas aptas

@HU-MAS-068 @negative @file_format
Escenario: Rechazo de archivo que no cumple con el formato estructurado requerido
  Dado que el usuario carga un archivo no soportado o con columnas desordenadas
  Cuando presiona "btnProcesarArchivoExcelFase"
  Entonces el sistema detiene el análisis
  Y despliega el mensaje de error "MSG-MAS-ERR-068"
  Y mantiene la grilla vacía sin persistir cambios

@HU-MAS-068 @alternative @cancel
Escenario: Cancelación de la importación y descarte del lote analizado
  Dado que el usuario procesó un archivo y visualiza la grilla de previsualización
  Cuando hace clic en "btnCancelarImportacionFase"
  Entonces el modal se cierra y descarta todos los datos analizados
  Y no se realiza ninguna modificación en la base de datos
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y Eficiencia:** El parsing y diagnóstico de un archivo con hasta 500 filas debe ejecutarse en un tiempo $< 2.5\text{ s}$ en percentil $p95$. El consumo de memoria en backend debe ser constante mediante streams SAX de Apache POI.
* **NFR Seguridad y Control de Carga:** Tamaño máximo de archivo restringido a 10 MB (`spring.servlet.multipart.max-file-size=10MB`). Sanitización estricta de nombres de archivo y escaneo antimalware en buffer.
* **Definition of Ready (DoR):**
  * Flujo administrativo `FLUJO-MAS-ADM-PRE-LINEA-FASE` validado y aprobado.
  * Reglas `RN-MAS-010`, `RN-MAS-022`, `RN-GLO-001` y mensajes oficiales catalogados en el SSOT.
  * Contrato OpenAPI y estructura de plantilla `.xlsx` homologados con el equipo de Finanzas.
* **Definition of Done (DoD):**
  * Cobertura de pruebas unitarias en backend (JUnit 5 + Mockito) $\ge 85\%$ sobre los servicios de parsing y validación.
  * Pruebas de integración E2E en Testcontainers verificando rollback transaccional ante fallos.
  * Visores funcionales y técnicos HTML operativos sin alertas de accesibilidad WCAG 2.1 AA.
  * Pipeline CI/CD superado sin vulnerabilidades críticas en SonarQube.

