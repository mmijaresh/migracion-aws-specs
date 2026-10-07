---
id: HU-MAS-007
title: "Opciones Adicionales Móvil: Correlativo Base PEP 2 (001), Forzado de Posición 1 y Exención Sin Contrato"
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
  - HU-MAS-004
applicable_business_rules:
  - RN-GLO-001
  - RN-MAS-016
  - RN-MAS-017
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  erp_integration: SAP ERP (WBS/PEP)
---

# HU-MAS-007 -- Opciones Adicionales Móvil: Correlativo Base PEP 2 (001), Forzado de Posición 1 y Exención Sin Contrato

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`) en Más Despliegue
* **Quiero:** Parametrizar en el Tab 3 "Opciones Adicionales" del modal de edición las configuraciones avanzadas del subproyecto: definir el correlativo base de la estructura presupuestal PEP 2 inicializado en `001`, forzar la posición fija de ítems en valor `1` (PO = 1) y marcar la opción Sin Contrato cuando aplique
* **Para:** Asegurar la compatibilidad contable con el esquema SAP WBS/PEP, permitir la creación de órdenes de compra con estructura fija y habilitar obras que operen sin vinculación contractual obligatoria con una contrata marco

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría]: Todo cambio en opciones adicionales queda registrado en el historial delta con usuario y timestamp.
* `RN-MAS-016` [Integración SAP]: Si `Posición del Item (PO = 1)` está activa, todas las solicitudes de compra emitidas para este subproyecto fijan la posición de la orden en el valor ordinal fijo `1`, garantizando compatibilidad con esquemas de liquidación consolidada en SAP.
* `RN-MAS-017` [Integridad Presupuestal]: El correlativo base de la estructura PEP 2 se inicializa en `001` y debe mantener el formato numérico de 3 dígitos con cero relleno a la izquierda.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_ADMIN_DESPLIEGUE` con scope `mas-despliegue:subproyectos:write`.
* **Endpoints API (OpenAPI Contract):**
  * `PUT /api/v1/mas/subproyectos/movil/{id}/opciones-adicionales` → Persiste las 3 opciones avanzadas del Tab 3. Body: `{ "correlativoPep2": "001", "posicionFijaPo1": false, "sinContrato": false }`. Retorna `200 OK` o `400 Bad Request` (formato de PEP 2 inválido `MSG-MAS-ERR-011`).
* **Modelo Relacional (DDL SQL):**
  * Columnas en `subproyectos_movil`: `correlativo_pep2` CHAR(3) DEFAULT '001', `flg_posicion_fija_po1` BOOLEAN DEFAULT FALSE, `flg_sin_contrato` BOOLEAN DEFAULT FALSE.
  * Constraint: `correlativo_pep2 ~ '^[0-9]{3}$'` (regex PostgreSQL CHECK).
* **Integración SAP (`RN-MAS-016`):** Al emitir solicitudes de compra, el servicio `ms-obras-mas-despliegue` lee `flg_posicion_fija_po1`; si es `TRUE`, sobreescribe la posición del ítem de la PO a `1` antes de enviar a GETEC/SAP.
* **Guardado Global del Modal:** El botón "Guardar" del modal ejecuta en una única transacción los datos de Tab 1, Tab 2 y Tab 3. Si cualquier validación falla en alguna pestaña, se rechaza la transacción completa y se señala la pestaña con el error.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-007 @happy_path
Scenario: Guardado global exitoso del modal de configuración con tres tabs completos
  Given el usuario completa los datos de Tab 1 (parámetros técnicos), Tab 2 (firmas) y Tab 3 (opciones adicionales)
  When presiona el botón "Guardar" global del modal
  Then el sistema valida y persiste las tres secciones en una única transacción
  And emite el mensaje de éxito MSG-MAS-SUC-005

@HU-MAS-007 @happy_path
Scenario: Forzado de posición de ítem PO en solicitud de compra SAP
  Given la opción "Posición del Ítem (PO = 1)" está activa en el subproyecto
  When se emite una solicitud de compra para una obra de este subproyecto
  Then el sistema fija automáticamente la posición en el valor ordinal 1 (RN-MAS-016)

@HU-MAS-007 @validation
Scenario: Bloqueo por formato inválido del correlativo PEP 2
  Given el usuario ingresa el valor "AB1" en el campo "Correlativo para PEP 2"
  Then el sistema rechaza el guardado emitiendo el mensaje MSG-MAS-ERR-011 indicando formato de 3 dígitos numéricos
```

## 5. Trazabilidad y Dependencias
* **Módulo:** Modal Configuración → Tab 3 "Opciones Adicionales". Botón Guardar Global (valida Tabs 1+2+3 atómicamente).
* **Integración SAP:** La bandera `flg_posicion_fija_po1` es consumida por el flujo de emisión de OC hacia GETEC/SAP.
* **Nota de Alcance Diferido:** El mantenimiento de proyectos macro de Más Despliegue (Tabs Proyecto y Firmas EECC a nivel de proyecto) está formalmente marcado como **Alcance Diferido / Pendiente de Activación** en este ciclo.
