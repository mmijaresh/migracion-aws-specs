---
id: "HU-MAS-069"
code: "HU-MAS-069"
title: "Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 6.00
dev_hours: 8.00
qa_hours: 4.00
infra_hours: 2.00
total_hours: 20.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-069"
  - "MSG-MAS-LIN-001"
  - "MSG-MAS-LIN-002"
  - "MSG-MAS-ERR-069"
  - "MSG-MAS-EXP-069"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
last_updated: "2026-11-19"
---

# HU-MAS-069: Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-069` |
| **Título** | Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-LINEA-OPEX` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md`) |
| **Complejidad / Estimación** | Baja / 6.00 Story Points (8h Dev, 4h QA, 2h Infra = 20h Totales) |
| **Estado** | `Validado Funcional` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX / Gestores Móvil e Integratel |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** acceder a una consola centralizada para consultar, filtrar por descripción y fase anual, y visualizar en una grilla interactiva el catálogo maestro de Líneas OPEX base activas, disponiendo además de la descarga directa del catálogo completo en formato CSV,  
**Para** custodiar y auditar la parametrización de las líneas de gasto operativo corporativo que rigen la imputación presupuestaria en Más Despliegue, asegurando que contratas colaboradoras y áreas gestoras cuenten con la estructura homologada requerida para cotizaciones y órdenes de trabajo (`RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Tipo | Condición Lógica / Validación Algorítmica | Mensaje / Código de Control |
| :--- | :---: | :--- | :--- |
| **`RN-MAS-010`** | Clasificación | **Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** El catálogo de Líneas OPEX base gobierna exclusivamente partidas de gasto operativo corriente. No se vincula a códigos de inversión PEP ni estructuras WBS de capitalización directa. | `MSG-MAS-LIN-002` |
| **`RN-MAS-022`** | Jerárquico | **Validación Presupuestal OPEX y Raíz Jerárquica:** Cada Línea OPEX base constituye la entidad padre requerida para la apertura de techos presupuestarios por fase anual (`lineaopex_fase`), combinatorias contables CECO/Cuenta (`linea_opex_combinatoria`) y vinculación a subproyectos (`linea_opex_fase_subproyecto`). | `MSG-MAS-ERR-069` |
| **`RN-GLO-001`** | Auditoría | **Auditoría Inmutable:** Todo registro visualiza la fecha de creación y el identificador del usuario responsable del alta (`id_usuario_registro`), preservando el estado `1: ACTIVO`. | `MSG-MAS-SUC-069` |
| **`RN-GLO-002`** | Seguridad | **Prerrequisito de Autenticación y Rol Activo RBAC/JWT:** Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex:read` respaldado en roles autorizados. | `MSG-MAS-LIN-001`<br>`MSG-MAS-LIN-002` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (OAuth2 / RBAC / ABAC):**
  * Roles Autorizados: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`.
  * Scope Requerido: `mas_despliegue:presupuesto:linea_opex:read`.
  * ABAC Claims: `custom:segmento == "MAS_DESPLIEGUE"` y `custom:tipo_financiamiento == "OPEX"`.
* **Endpoints API RESTful (OpenAPI 3.0):**
  * `GET /api/v1/mas-despliegue/presupuesto/lineas-opex`: Consulta paginada y filtrada (`descripcion`, `faseAnual`, `estado`, `page`, `size`, `sort`). Retorna `Page<LineaOpexResponseDto>`.
  * `GET /api/v1/mas-despliegue/presupuesto/lineas-opex/export/csv`: Streaming de descarga de `LineaOpex.csv` con cabeceras `ID_LINEA_OPEX;DESCRIPCION;FASE;ESTADO`.
* **Modelo Relacional (PostgreSQL Aurora):**
  * Tabla consultada: `mas_despliegue.lineaopex` (`id`, `descripcion`, `fase_anual`, `estado`, `id_usuario_registro`, `fecha_registro`).
  * Catálogo de filtros: `mas_despliegue.fase` (`id`, `fase_anual`, `estado`).
* **Manejo de Errores y Respuestas HTTP:**
  * `200 OK`: Consulta o exportación exitosa.
  * `401 Unauthorized`: Token caducado o ausente (`MSG-MAS-LIN-001`).
  * `403 Forbidden`: Usuario sin scope `mas_despliegue:presupuesto:linea_opex:read` (`MSG-MAS-LIN-002`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-069 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo maestro de Líneas OPEX Base
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex"
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblLineasOpex" con el catálogo de líneas OPEX activas
  Y muestra las columnas NRO, LÍNEA OPEX, FASE, ESTADO y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-069" con el total de registros recuperados

@HU-MAS-069 @happy_path @filtering
Escenario: Filtrado de Líneas OPEX por descripción y fase anual
  Dado que el usuario se encuentra en la consola de Líneas OPEX
  Cuando ingresa "MANTENIMIENTO" en "txtFiltroDescripcion", selecciona "2026" en "cboFiltroFase" y presiona "btnFiltrarLineaOpex"
  Entonces el sistema transmite los criterios al backend Genesis
  Y actualiza la grilla mostrando únicamente los registros que contengan "MANTENIMIENTO" en su descripción correspondientes a la fase 2026

@HU-MAS-069 @happy_path @export
Escenario: Exportación exitosa del catálogo de Líneas OPEX en formato CSV
  Dado que el usuario visualiza el catálogo de Líneas OPEX en la grilla
  Cuando presiona el botón "btnExportarCsvLineaOpex"
  Entonces el sistema solicita la generación del archivo al endpoint correspondiente
  Y genera el archivo de descarga "LineaOpex.csv" con las columnas ID_LINEA_OPEX, DESCRIPCION, FASE y ESTADO
  Y despliega la notificación toast "MSG-MAS-EXP-069"

@HU-MAS-069 @negative @security
Escenario: Bloqueo de acceso a usuario no autenticado o con sesión expirada
  Dado que la sesión del usuario ha caducado
  Cuando intenta acceder o interactuar con la consola de Líneas OPEX
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login mostrando el mensaje oficial "MSG-MAS-LIN-001"

@HU-MAS-069 @negative @authorization
Escenario: Bloqueo de acceso por falta de permisos requeridos
  Dado que un usuario autenticado no cuenta con el rol o scope para administrar Líneas OPEX
  Cuando intenta ingresar a la ruta "/presupuesto/linea-opex"
  Entonces el sistema intercepta la navegación con código HTTP 403 Forbidden
  Y bloquea el despliegue de la interfaz mostrando el mensaje oficial "MSG-MAS-LIN-002"

@HU-MAS-069 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de Líneas OPEX
  Dado que el usuario ingresa un término de búsqueda inexistente en el filtro
  Cuando presiona "btnFiltrarLineaOpex"
  Entonces la grilla se visualiza sin filas y despliega el mensaje informativo "MSG-MAS-ERR-069"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y Latencia:** La consulta paginada debe responder en un tiempo $< 200\text{ ms}$ en percentil $p95$. La descarga CSV debe iniciar en $< 500\text{ ms}$ mediante streaming HTTP reactivo.
* **NFR Usabilidad:** Grilla con paginación optimizada, ordenamiento por columnas y filtros reactivos que evitan re-renderizados innecesarios del DOM.
* **Definition of Ready (DoR):**
  * Flujo administrativo `FLUJO-MAS-ADM-PRE-LINEA-OPEX` formalizado.
  * Reglas de negocio `RN-MAS-010`, `RN-MAS-022`, `RN-GLO-001` y catálogo de mensajes en SSOT.
  * Contrato OpenAPI 3.0 homologado con Frontend Angular.
* **Definition of Done (DoD):**
  * Cobertura de pruebas unitarias $\ge 85\%$ en capas Controller, Service y Repository.
  * Pruebas de integración MockMvc verificando filtros, ordenamiento y exportación CSV.
  * Visores interactivos funcionales y técnicos HTML operativos sin alertas de accesibilidad WCAG 2.1 AA.
  * Pipeline CI/CD superado sin vulnerabilidades en SonarQube.

