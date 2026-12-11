---
id: HU-MAS-001
title: Registro de Obra y Creación de Itemplan en Más Despliegue
epic: Más Despliegue / Gestión de Obras Pin
domain: mas_despliegue
bounded_context: registro_obras
shared_dependencies:
  - sites_inventory
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-MAS-001
  - RN-MAS-009
  - RN-MAS-010
  - RN-MAS-011
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  erp_integration: SAP ERP (vía eventos Kafka)
---

# HU-MAS-001 -- Registro de Obra y Creación de Itemplan en Más Despliegue

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor Integratel / Operador de Plan de Obras autenticado
* **Quiero:** Registrar una nueva obra mediante un formulario dinámico de 4 secciones con dependencias condicionales (Proyecto → Subproyecto → Tipo Presupuesto; Proveedor → Contrato Marco; Código Sitio → Ubicación Geográfica con Mapa; bloque OPEX/CAPEX)
* **Para:** Crear formalmente el Itemplan en estado `REGISTRADO` con un código correlativo único alfanumérico de 12 caracteres y habilitar el inicio del ciclo de vida de la obra hacia la fase de cotización por la EECC asignada

## 2. Reglas de Negocio (RN)
* `RN-MAS-001` [Bloqueante / Validación]: Campos Mandatorios para Registro de Obra. Exige obligatoriamente: `Proyecto`, `Subproyecto`, `Fase`, `Contrato Padre`, `Proveedor`, `Contrato Marco`, `Código Sitio`, `Descripción de Obra` y `Fecha Prev. Ejecución`. La ausencia de cualquiera bloquea la persistencia.
* `RN-MAS-009` [Validación de Entrada]: Normalización y Sanitización de Descripción de Obra. Aplica trim automático, longitud entre 10 y 500 caracteres y rechazo de caracteres especiales no permitidos.
* `RN-MAS-010` [Validación Contable]: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX. OPEX exige los 8 atributos operativos; CAPEX exige PEP 1 y PEP 2. Son mutuamente excluyentes.
* `RN-MAS-011` [Jerarquía / Consistencia]: Asociación Condicional a Itemplan Grupal. Si `¿OC Grupal?` está marcado, el campo `Ítem Plan Grupal` es obligatorio y debe referenciar un Itemplan Madre activo.
* `RN-GLO-001` [Auditoría]: El registro exitoso inicializa el Itemplan en estado `REGISTRADO` y genera el código correlativo de 12 caracteres con trazabilidad de usuario y timestamp.
* `RN-GLO-002` [Seguridad / RBAC]: La acción exige usuario autenticado con rol `ROLE_GESTOR_INTEGRATEL` y scope `mas-despliegue:obras:write`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GESTOR_INTEGRATEL` con scope OAuth2 `mas-despliegue:obras:write`. Extracción del `userId` y `tenantId` del token JWT para auditoría.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas/proyectos` → Lista de proyectos activos de Más Despliegue.
  * `GET /api/v1/mas/proyectos/{proyectoId}/subproyectos` → Subproyectos filtrados por proyecto, incluye `tipoPrespuesto` (OPEX/CAPEX).
  * `GET /api/v1/mas/contratos-marco?proveedorId={id}` → Contratos marco filtrados por proveedor.
  * `GET /api/v1/site-inventory/sitios/{codigoSitio}` (cliente HTTP desacoplado) → Validación de existencia y obtención de coordenadas/datos geográficos.
  * `POST /api/v1/mas/obras` → Crea el Itemplan, genera código correlativo de 12 chars y responde `201 Created` con el `codigoObra`. Errores: `400 Bad Request` (validaciones), `409 Conflict` (sitio inactivo `MSG-MAS-012`), `422 Unprocessable Entity` (cupo agotado `MSG-MAS-014`).
* **Modelo Relacional (DDL SQL):**
  * Tabla: `itemplans` (`id`, `codigo_obra` CHAR(12) UNIQUE, `proyecto_id`, `subproyecto_id`, `fase` INT, `tipo_presupuesto` VARCHAR(10), `proveedor_id`, `contrato_padre_id`, `contrato_marco_id`, `codigo_sitio` VARCHAR(30), `descripcion_obra` TEXT, `fecha_prev_ejecucion` DATE, `es_oc_grupal` BOOLEAN, `itemplan_madre_id` BIGINT NULL, `estado` VARCHAR(30) DEFAULT 'REGISTRADO'`, `created_by` VARCHAR(80), `created_at` TIMESTAMP).
  * Tabla: `itemplans_presupuesto_opex` (`itemplan_id`, `sisego`, `ceco_pep`, `cuenta`, `area_funcional`, `tipo_estudio`, `segmento`, `servicio`, `velocidad`).
  * Tabla: `itemplans_presupuesto_capex` (`itemplan_id`, `pep1`, `pep2`).
* **Eventos Asíncronos (Kafka / CloudEvents):**
  * Publica `pe.com.telefonica.mas.obra.registered` al tópico `telefonica.mas.obras.v1` con el payload de la nueva obra. Desencadena notificación a la EECC asignada.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-001 @smoke @happy_path
Scenario: Registro exitoso de obra con presupuesto OPEX
  Given el usuario "ROLE_GESTOR_INTEGRATEL" accede al formulario "Registro de Obra"
  When completa: Proyecto, Subproyecto (tipo OPEX), Fase, Contrato Padre, Proveedor, Contrato Marco, Código Sitio válido, Descripción, Fecha Prev. Ejecución y los 8 campos OPEX
  And presiona "Guardar"
  Then el sistema genera el código correlativo de 12 caracteres
  And crea el Itemplan en estado "REGISTRADO"
  And publica el evento "pe.com.telefonica.mas.obra.registered"

@HU-MAS-001 @validation
Scenario: Bloqueo por campo obligatorio faltante
  Given el formulario de registro está abierto
  When el usuario intenta guardar sin completar el Código Sitio
  Then el sistema emite el mensaje MSG-MAS-001 y no genera el correlativo

@HU-MAS-001 @conditional
Scenario: Visibilidad dinámica del bloque de presupuesto CAPEX/OPEX
  Given el usuario selecciona un Subproyecto con Tipo Presupuesto "CAPEX"
  Then el sistema muestra únicamente los campos "PEP 1" y "PEP 2"
  And oculta los 8 campos del bloque OPEX
```

## 5. Trazabilidad y Dependencias
* **Flujo Oficial:** `FLUJO-MAS-DESPLIEGUE` (`02_contexto/flujos/mas_despliegue/obras_despliegue.md`).
* **Macroproceso Origen:** `HL-111` / `PO-001`.
* **Microservicio:** `ms-obras-mas-despliegue`.
* **Habilitador para:** `HU-MAS-008` (Cotización de Obra y Registro de PO).
