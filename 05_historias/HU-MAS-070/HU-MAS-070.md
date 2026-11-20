---
id: "HU-MAS-070"
code: "HU-MAS-070"
title: "Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 10.00
qa_hours: 4.00
infra_hours: 2.00
total_hours: 24.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-069"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-070"
  - "MSG-MAS-CNF-070"
  - "MSG-MAS-LIN-001"
  - "MSG-MAS-LIN-002"
  - "MSG-MAS-LIN-003"
  - "MSG-MAS-LIN-004"
  - "MSG-MAS-ERR-070"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
last_updated: "2026-11-19"
---

# HU-MAS-070: Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-070` |
| **Título** | Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-LINEA-OPEX` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 4h QA, 2h Infra = 24h Totales) |
| **Estado** | `Validado Funcional` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** disponer de un diálogo modal interactivo para ingresar y registrar una nueva denominación de Línea OPEX vinculada a una fase anual operativa, validando previamente que no exista duplicidad para dicha fase,  
**Para** ampliar el catálogo maestro de líneas de gasto operativo corriente corporativo en Más Despliegue, habilitando nuevos conceptos para la posterior parametrización de presupuestos anuales, subproyectos móviles y partidas contractuales de empresas colaboradoras (`RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Tipo | Condición Lógica / Validación Algorítmica | Mensaje / Código de Control |
| :--- | :---: | :--- | :--- |
| **`RN-MAS-010`** | Clasificación | **Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** La línea OPEX base se clasifica estrictamente como gasto operativo corriente. No se vincula a códigos PEP de inversión ni a proyectos de capitalización fija. | `MSG-MAS-LIN-002` |
| **`RN-MAS-022`** | Bloqueante | **Validación de Unicidad por Fase en Líneas OPEX:** No se permite el registro de dos líneas con la misma denominación (evaluada sin distinción de mayúsculas/minúsculas y sin espacios residuales: $\text{UPPER}(\text{TRIM}(\text{descripcion}))$) para una misma fase anual operativa. Ante colisión, rechazar con código HTTP 409 Conflict. | `MSG-MAS-LIN-004` |
| **`RN-GLO-001`** | Auditoría | **Auditoría Inmutable:** El registro se inserta automáticamente con `estado = 1` (Activo), `fecha_registro = CURRENT_TIMESTAMP` y `id_usuario_registro` obtenido del token JWT autenticado. | `MSG-MAS-SUC-070` |
| **`RN-GLO-002`** | Seguridad | **Prerrequisito de Autenticación y Rol Activo RBAC/JWT:** Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:linea_opex:create`. | `MSG-MAS-LIN-001`<br>`MSG-MAS-LIN-002` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (OAuth2 / RBAC / ABAC):**
  * Roles Autorizados: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
  * Scope Requerido: `mas_despliegue:presupuesto:linea_opex:create`.
  * ABAC Claims: `custom:segmento == "MAS_DESPLIEGUE"` y `custom:tipo_financiamiento == "OPEX"`.
* **Endpoints API RESTful (OpenAPI 3.0):**
  * `POST /api/v1/mas-despliegue/presupuesto/lineas-opex`: Crea una nueva Línea OPEX en `mas_despliegue.lineaopex`.
* **Modelo Relacional (PostgreSQL Aurora):**
  * Tabla impactada: `mas_despliegue.lineaopex` (`id`, `descripcion`, `fase_anual`, `estado`, `id_usuario_registro`, `fecha_registro`).
  * Restricción de Integridad: `CONSTRAINT uk_lineaopex_desc_fase UNIQUE (descripcion, fase_anual)`.
* **Manejo de Errores y Códigos HTTP:**
  * `201 Created`: Línea registrada exitosamente con cabecera `Location` y payload de respuesta.
  * `400 Bad Request`: Formato de descripción inválido (menos de 3 o más de 100 caracteres) o fase faltante (`MSG-MAS-ERR-070`).
  * `401 Unauthorized`: Token ausente o caducado (`MSG-MAS-LIN-001`).
  * `403 Forbidden`: Falta de privilegios (`MSG-MAS-LIN-002`).
  * `409 Conflict`: Línea duplicada para la fase anual (`MSG-MAS-LIN-004`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-070 @smoke @happy_path
Escenario: Registro exitoso de nueva Línea OPEX Base con confirmación
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex:create" está autenticado
  Y abrió el modal "mdlAddLineaOpex" desde la consola de consulta
  Cuando ingresa "MANTENIMIENTO PREVENTIVO ENLACES" en "txtDescripcionLineaOpex"
  Y selecciona la fase "2026" en "cboFaseLineaOpex"
  Y presiona el botón "btnGuardarLineaOpex"
  Entonces el sistema despliega el diálogo de confirmación "dlgConfirmarRegistroLineaOpex" con el mensaje "MSG-MAS-CNF-070"
  Cuando el usuario confirma la acción
  Entonces el sistema valida la no duplicidad de la línea para la fase 2026
  Y persiste el registro en la entidad "lineaopex" con estado ACTIVO
  Y cierra el modal "mdlAddLineaOpex"
  Y despliega la notificación toast de éxito "MSG-MAS-SUC-070"
  Y actualiza la grilla "tblLineasOpex" reflejando la nueva línea registrada

@HU-MAS-070 @negative @business_rule
Escenario: Bloqueo de registro por duplicidad de Línea OPEX en la misma fase
  Dado que ya existe una línea OPEX con denominación "ENERGIA Y CLIMATIZACION" registrada para la fase "2026"
  Cuando el usuario intenta registrar una nueva línea con la descripción "Energía y Climatización" para la fase "2026"
  Y confirma el registro en el diálogo
  Entonces el sistema detecta la colisión de unicidad según la regla "RN-MAS-022"
  Y rechaza la transacción respondiendo con código HTTP 409 Conflict
  Y despliega en el modal la alerta "lblErrorDuplicidad" con el mensaje oficial "MSG-MAS-LIN-004"
  Y mantiene el modal abierto con los datos ingresados para que el usuario pueda corregirlos

@HU-MAS-070 @negative @validation
Escenario: Validación de campos obligatorios y longitud mínima de descripción
  Dado que el usuario tiene abierto el modal "mdlAddLineaOpex"
  Cuando ingresa únicamente 2 caracteres en "txtDescripcionLineaOpex" o deja el campo vacío
  Entonces el formulario "frmAddLineaOpex" permanece en estado inválido
  Y muestra la alerta reactiva "lblErrorDescripcionInvalida" con el mensaje oficial "MSG-MAS-ERR-070"
  Y el botón "btnGuardarLineaOpex" se mantiene deshabilitado

@HU-MAS-070 @alternative @cancel
Escenario: Cancelación voluntaria del registro de Línea OPEX
  Dado que el usuario ingresó datos en el modal "mdlAddLineaOpex"
  Cuando hace clic en el botón "btnCancelarLineaOpex" o presiona la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y ningún cambio es persistido en la base de datos
  Y se restaura la vista de la consola principal sin alteraciones
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y Latencia:** La validación de unicidad e inserción transaccional debe responder en $< 150\text{ ms}$ en percentil $p95$.
* **NFR Integridad Transaccional:** Nivel de aislamiento `@Transactional` para evitar inserciones simultáneas de la misma clave candidata.
* **Definition of Ready (DoR):**
  * Consola contenedora `HU-MAS-069` implementada y validada.
  * Reglas de negocio `RN-MAS-010`, `RN-MAS-022`, `RN-GLO-001` y mensajes oficiales catalogados en el SSOT.
  * Contrato OpenAPI 3.0 homologado con Frontend Angular.
* **Definition of Done (DoD):**
  * Cobertura de pruebas unitarias $\ge 85\%$ en capas Controller, Service y Repository.
  * Pruebas de integración con PostgreSQL Testcontainers validando rollback y constraint de unicidad.
  * Visores interactivos funcionales y técnicos HTML operativos sin alertas de accesibilidad WCAG 2.1 AA.
  * Pipeline CI/CD superado sin vulnerabilidades en SonarQube.

