---
id: HU-MAS-005
title: "Motor de Banderas Móvil: Integración HTTP con Site Inventory, Opex/Capex, Sisego y Agrupación OC Bolsa"
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - sites_inventory
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
  - HU-MAS-004
applicable_business_rules:
  - RN-GLO-001
  - RN-MAS-012
  - RN-MAS-013
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  integration: HTTP REST (ms-sitios-inventory)
---

# HU-MAS-005 -- Motor de Banderas Móvil: Integración HTTP con Site Inventory, Opex/Capex, Sisego y Agrupación OC Bolsa

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`) en Más Despliegue
* **Quiero:** Activar y configurar las 4 opciones de comportamiento operativo y contable del subproyecto móvil mediante interruptores (switches): Exigencia de Código Sitio vía Site Inventory, Tipo de Presupuesto OPEX/CAPEX, Modalidad SISEGO y Agrupación de OC Bolsa
* **Para:** Direccionar correctamente el comportamiento transaccional del registro de obras, garantizando validaciones externas de sitios celulares, asignación contable adecuada y manejo correcto de bolsas presupuestales

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría]: Todo cambio de opciones se registra en el log delta con usuario responsable y timestamp.
* `RN-MAS-012` [Integración Bloqueante]: Si la opción `Código Sitio` está activa, el backend del módulo de obras (`ms-obras-mas-despliegue`) consulta obligatoriamente a `ms-sitios-inventory` mediante cliente REST desacoplado al crear cualquier Itemplan bajo este subproyecto. Si el código no existe o el servicio no responde, se bloquea la creación.
* `RN-MAS-013` [Regla Financiera]: Si `OC Bolsa` está activa, el subproyecto opera como contenedor presupuestal que agrupa y financia múltiples ítems hijos desde un único Itemplan bolsa, diferenciándose del flujo Madre/Hijo estándar.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_ADMIN_DESPLIEGUE` con scope `mas-despliegue:subproyectos:write`.
* **Endpoints API (OpenAPI Contract):**
  * `PUT /api/v1/mas/subproyectos/movil/{id}/banderas` → Actualiza las 4 opciones booleanas del subproyecto. Body: `{ "codigoSitioHabilitado": true, "tipoPresupuestoOpex": false, "sisego": true, "ocBolsa": false }`. Retorna `200 OK`.
* **Integración Desacoplada (`RN-MAS-012`):** El cliente REST de validación de sitio debe implementarse como un adaptador de puerto de infraestructura (`SiteInventoryClient`) detrás de una interfaz de dominio (`SiteInventoryPort`), permitiendo cambiar el protocolo de transporte sin impactar la lógica de dominio.
* **Modelo Relacional (DDL SQL):**
  * Columnas en `subproyectos_movil`: `flg_codigo_sitio` BOOLEAN DEFAULT FALSE, `flg_opex` BOOLEAN DEFAULT FALSE, `flg_sisego` BOOLEAN DEFAULT FALSE, `flg_oc_bolsa` BOOLEAN DEFAULT FALSE.
* **Comportamiento en tiempo de creación de obra (`HU-MAS-001`):** Al crear un Itemplan, el servicio lee estas banderas del subproyecto y ejecuta condicionalmente: (1) validación HTTP contra Site Inventory, (2) determinación del bloque presupuestal activo (OPEX u ocho campos / CAPEX con PEP), (3) activación del flujo SISEGO, (4) vinculación al contenedor bolsa.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-005 @happy_path
Scenario: Habilitación de validación obligatoria contra Site Inventory
  Given el usuario marca la opción "Código Sitio" en el subproyecto móvil
  When un gestor registra una obra bajo este subproyecto con código de sitio válido
  Then el sistema consulta a Site Inventory vía HTTP y permite el alta

@HU-MAS-005 @integration @negative
Scenario: Bloqueo por código de sitio inexistente en Site Inventory
  Given el subproyecto tiene activa la opción "Código Sitio"
  When se intenta registrar una obra con un código de sitio que no existe en Site Inventory
  Then el sistema bloquea el registro emitiendo el mensaje MSG-MAS-012

@HU-MAS-005 @happy_path
Scenario: Configuración del subproyecto bajo modalidad OC Bolsa
  Given el usuario activa la opción "OC Bolsa" en la configuración
  When se crea un Itemplan bajo este subproyecto
  Then opera como contenedor financiero que consolida presupuesto para múltiples ítems hijos según RN-MAS-013
```

## 5. Trazabilidad y Dependencias
* **Módulo:** Modal Configuración → Tab 1 → Sección Banderas Operativas.
* **Integración Externa:** `ms-sitios-inventory` vía cliente REST desacoplado (`RN-MAS-012`).
* **Impacto Downstream:** Las banderas configuradas en este tab condicionan el comportamiento de `HU-MAS-001` (Registro de Obra) y `HU-MAS-008` (Cotización).
