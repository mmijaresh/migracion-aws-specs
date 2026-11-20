---
id: "HU-MAS-071"
code: "HU-MAS-071"
title: "Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)"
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
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-071"
  - "MSG-MAS-CNF-071"
  - "MSG-MAS-PRD-001"
  - "MSG-MAS-PRD-002"
  - "MSG-MAS-PRD-003"
  - "MSG-MAS-PRD-004"
  - "MSG-MAS-ERR-071"
flow_reference: "FLUJO-MAS-ADM-PRE-ID-PRODUCTO"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-071: Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-071` |
| **Título** | Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión) |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas CAPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-ID-PRODUCTO` (`02_contexto/flujos/mas_despliegue/administrativo/mant_id_producto.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 4h QA, 2h Infra = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero CAPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** consultar en una grilla interactiva el catálogo de IDs de Producto de inversión, registrar nuevos identificadores numéricos mediante un diálogo modal y editar la descripción o conmutar el estado operativo (Activo/Inactivo) de productos existentes,  
**Para** mantener homologado y controlado el catálogo corporativo de productos de capitalización en Más Despliegue, garantizando que solo los códigos vigentes y autorizados sean utilizados para la tipificación y cotización de órdenes de compra CAPEX ante SAP ERP (`RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Tipo | Condición Lógica / Validación Algorítmica | Mensaje / Código de Control |
| :--- | :---: | :--- | :--- |
| **`RN-MAS-010`** | Clasificación | **Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Los IDs de Producto administrados en esta entidad aplican con exclusividad a proyectos de inversión de capital (**CAPEX**). Quedan estrictamente segregados de las cuentas de gasto corriente operativo OPEX. | `MSG-MAS-PRD-002` |
| **`RN-MAS-022`** | Bloqueante | **Validación de Unicidad y Existencia de ID Producto CAPEX:** No se permite registrar dos productos con el mismo código numérico `id_producto`. Si el código ya existe en base de datos, se rechaza la transacción con código HTTP 409 Conflict y mensaje oficial `MSG-MAS-PRD-004`. En modo edición, el código numérico permanece bloqueado en modo solo lectura (`readonly`). | `MSG-MAS-PRD-004` |
| **`RN-GLO-001`** | Auditoría | **Auditoría Inmutable:** Todo alta o modificación de producto persiste `id_usuario_registro` / `id_usuario_modifica` y `fecha_registro` / `fecha_modifica` con marca de tiempo UTC del servidor. | `MSG-MAS-SUC-071` |
| **`RN-GLO-002`** | Seguridad | **Prerrequisito de Autenticación y Rol Activo RBAC/JWT:** Exige sesión válida y posesión de los scopes `mas_despliegue:presupuesto:id_producto_capex:read` para consulta y `mas_despliegue:presupuesto:id_producto_capex:write` para mutaciones. | `MSG-MAS-PRD-001`<br>`MSG-MAS-PRD-002` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (OAuth2 / RBAC / ABAC):**
  * Roles Autorizados: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL` (solo lectura).
  * Scopes Requeridos:
    * Lectura: `mas_despliegue:presupuesto:id_producto_capex:read`.
    * Escritura: `mas_despliegue:presupuesto:id_producto_capex:write`.
  * ABAC Claims: `custom:segmento == "MAS_DESPLIEGUE"` y `custom:tipo_financiamiento == "CAPEX"`.
* **Endpoints API RESTful (OpenAPI 3.0):**
  * `GET /api/v1/mas-despliegue/presupuesto/productos-capex`: Consulta paginada (`idProducto`, `estado`, `page`, `size`, `sort`). Retorna `Page<ProductoCapexResponseDto>`.
  * `POST /api/v1/mas-despliegue/presupuesto/productos-capex`: Alta unitaria de producto CAPEX (`idProducto`, `descripcion`, `estado`).
  * `PUT /api/v1/mas-despliegue/presupuesto/productos-capex/{idProducto}`: Edición de descripción y estado operativo.
* **Modelo Relacional (PostgreSQL Aurora):**
  * Tabla impactada: `mas_despliegue.config_id_producto_capex` (`id`, `id_producto`, `descripcion`, `estado`, `id_usuario_registro`, `fecha_registro`, `id_usuario_modifica`, `fecha_modifica`).
  * Restricción de Integridad: `CONSTRAINT uk_config_id_producto_capex UNIQUE (id_producto)`.
* **Manejo de Errores y Códigos HTTP:**
  * `200 OK` / `201 Created`: Consulta, actualización o creación completada exitosamente.
  * `400 Bad Request`: Parámetros o cuerpo de petición inválido (`MSG-MAS-ERR-071`).
  * `401 Unauthorized`: Token caducado o ausente (`MSG-MAS-PRD-001`).
  * `403 Forbidden`: Acceso no autorizado (`MSG-MAS-PRD-002`).
  * `404 Not Found`: ID Producto no encontrado en actualización.
  * `409 Conflict`: Código de ID Producto duplicado (`MSG-MAS-PRD-004`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-071 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo de IDs de Producto CAPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:id_producto_capex:read" está autenticado
  Cuando accede a la pestaña CAPEX en la consola de mantenimiento de productos
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblProductosCapex" con los registros de productos de inversión
  Y muestra las columnas NRO, ID PRODUCTO, DESCRIPCIÓN, ESTADO y ACCIÓN

@HU-MAS-071 @happy_path @create
Escenario: Alta interactiva exitosa de nuevo ID de Producto CAPEX
  Dado que el analista abrió el modal "mdlProductoCapex" en modo creación
  Cuando ingresa el código "5000045099" en "txtModalIdProductoCapex"
  Y escribe la descripción "EQUIPAMIENTO ACCESO BANDA ANCHA" en "txtModalDescProductoCapex"
  Y selecciona el estado "1: ACTIVO" en "cboModalEstadoCapex"
  Y presiona el botón "btnGuardarProductoCapex"
  Entonces el sistema valida la no duplicidad del código de producto
  Y persiste el registro en "config_id_producto_capex" con estado ACTIVO
  Y cierra el diálogo modal
  Y muestra la notificación de éxito "MSG-MAS-SUC-071"
  Y actualiza la grilla reflejando el nuevo producto registrado

@HU-MAS-071 @happy_path @update
Escenario: Edición de descripción y actualización de estado de producto CAPEX
  Dado que existe un producto CAPEX con código "5000045046" en estado ACTIVO
  Cuando el analista pulsa el icono de edición de la fila correspondiente
  Entonces se abre el modal "mdlProductoCapex" mostrando el código en modo solo lectura
  Cuando modifica la descripción a "ADECUACION PLANTA EXTERNA SBE V2" y selecciona estado "0: INACTIVO"
  Y presiona "btnGuardarProductoCapex"
  Entonces el sistema actualiza el registro en "config_id_producto_capex"
  Y cierra el modal y despliega la confirmación "MSG-MAS-SUC-071"
  Y la grilla muestra el badge en estado INACTIVO

@HU-MAS-071 @negative @business_rule
Escenario: Bloqueo de registro por código de ID Producto duplicado
  Dado que ya existe en el sistema un producto CAPEX con código "5000045046"
  Cuando el usuario intenta registrar un nuevo producto con el mismo código "5000045046"
  Y confirma el formulario en el modal
  Entonces el sistema detecta la colisión de clave según la regla "RN-MAS-022"
  Y rechaza la operación respondiendo HTTP 409 Conflict
  Y muestra en pantalla la alerta oficial "MSG-MAS-PRD-004"
  Y mantiene el modal abierto para que el operador corrija el valor

@HU-MAS-071 @negative @validation
Escenario: Validación de entrada numérica obligatoria para código de producto
  Dado que el usuario tiene abierto el formulario en el modal "mdlProductoCapex"
  Cuando intenta ingresar caracteres alfabéticos en "txtModalIdProductoCapex" o deja el campo vacío
  Entonces el control bloquea el ingreso de texto no numérico y marca el campo como inválido
  Y muestra el mensaje reactivo "MSG-MAS-ERR-071"
  Y el botón "btnGuardarProductoCapex" permanece deshabilitado

@HU-MAS-071 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin guardar cambios
  Dado que el analista ingresó datos en el modal de alta CAPEX
  Cuando presiona el botón "btnCancelarProductoCapex" o la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y ningún cambio es aplicado en la base de datos
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento:** Tiempo de respuesta en consultas paginadas $< 200\text{ ms}$ en $p95$. Inserciones y actualizaciones atómicas en $< 150\text{ ms}$.
* **NFR Seguridad y Control Concurrente:** Restricción de clave única a nivel de base de datos (`uk_config_id_producto_capex`) e interceptor transaccional contra colisiones.
* **Definition of Ready (DoR):**
  * Flujo administrativo `FLUJO-MAS-ADM-PRE-ID-PRODUCTO` formalizado.
  * Reglas de negocio `RN-MAS-010`, `RN-MAS-022`, `RN-GLO-001` y catálogo de mensajes en SSOT.
  * Contrato OpenAPI 3.0 homologado con Frontend Angular.
* **Definition of Done (DoD):**
  * Cobertura de pruebas unitarias $\ge 85\%$ en capas Controller y Service con JUnit 5 y Mockito.
  * Pruebas de integración con PostgreSQL Testcontainers validando creación, actualización y detección de duplicados.
  * Visores interactivos funcionales y técnicos HTML operativos sin alertas de accesibilidad WCAG 2.1 AA.
  * Pipeline CI/CD superado sin vulnerabilidades en SonarQube.

