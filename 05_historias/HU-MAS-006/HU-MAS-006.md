---
id: HU-MAS-006
title: "Gobernanza de Firmas Digitales Móvil: Habilitación o Exención de Firma EECC, Asignación TDP y Matriz de Jefes de Contrata"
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
  - RN-GLO-002
  - RN-MAS-007
  - RN-MAS-015
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
---

# HU-MAS-006 -- Gobernanza de Firmas Digitales Móvil: Habilitación o Exención de Firma EECC, Asignación TDP y Matriz de Jefes de Contrata

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`) en Más Despliegue
* **Quiero:** Configurar en el Tab 2 "Firmas del Sub-Proyecto" el esquema de firmas digitales: seleccionar la jefatura/supervisión interna de TDP (Gerente, Jefe TDP, Supervisor), administrar el padrón de jefes de contrata por EECC y habilitar o eximir la firma de la empresa colaboradora
* **Para:** Establecer con precisión la cadena de custodia y responsabilidad legal en el visado de actas de certificación técnica de obras móviles, diferenciando subproyectos con exigencia de firma de contratista de aquellos tramitados internamente

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría]: Toda asignación o remoción de firmantes se registra en la bitácora de auditoría delta con usuario responsable y timestamp.
* `RN-GLO-002` [Control de Acceso]: Solo perfiles administrativos pueden alterar la matriz de firmantes de un subproyecto.
* `RN-MAS-007` [Jerarquía de Firmas]: La firma digital de actas sigue el orden secuencial estricto configurado: Jefe EECC (si habilitado) → Supervisor TDP → Jefe TDP → Gerente TDP. Ningún nivel puede firmar sin que el nivel previo haya completado su firma.
* `RN-MAS-015` [Gobernanza de Circuito]: Si la opción `Permite Firma de Jefe EECC` está desmarcada, el circuito de certificación omite el nivel EECC e inicia directamente en Supervisor TDP. Esta configuración es independiente de la opción `Sin Contrato`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_ADMIN_DESPLIEGUE` con scope `mas-despliegue:subproyectos:firmas:write`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/usuarios?rol=ROLE_GERENTE_TDP&activo=true` → Catálogo de gerentes disponibles para asignación.
  * `GET /api/v1/usuarios?rol=ROLE_JEFE_TDP&activo=true` → Catálogo de jefes TDP.
  * `GET /api/v1/usuarios?rol=ROLE_SUPERVISOR_TDP&activo=true` → Catálogo de supervisores.
  * `GET /api/v1/usuarios?rol=ROLE_JEFE_EECC&activo=true` → Catálogo de jefes de empresa colaboradora.
  * `PUT /api/v1/mas/subproyectos/movil/{id}/firmas` → Persiste la configuración de firmas del Tab 2. Body con: `{ "permiteEECC": boolean, "gerenteTdpId": Long, "jefeTdpId": Long, "supervisorTdpId": Long, "firmantesEecc": [ { "empresaId": Long, "jefeEeccId": Long } ] }`.
* **Modelo Relacional (DDL SQL):**
  * Columnas en `subproyectos_movil`: `permite_firma_eecc` BOOLEAN DEFAULT TRUE, `gerente_tdp_id` BIGINT, `jefe_tdp_id` BIGINT, `supervisor_tdp_id` BIGINT.
  * Tabla: `subproyectos_movil_firmantes_eecc` (`id`, `subproyecto_id`, `empresa_id`, `jefe_eecc_id`, `estado` VARCHAR(20) DEFAULT 'ACTIVO'`).
* **Consumo en Certificación:** El microservicio de certificación (`ms-certificacion-mas`) consulta esta configuración al generar el Acta de Certificación para armar la cadena de firmantes.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-006 @happy_path
Scenario: Exención de firma de contratista por necesidad imperiosa
  Given el usuario desmarca la opción "Permite firma de jefe EECC"
  And asigna usuarios de Gerente, Jefe TDP y Supervisor TDP
  When se genera un acta de certificación para una obra de este subproyecto
  Then el circuito omite el nivel EECC e inicia directamente en Supervisión TDP

@HU-MAS-006 @validation @negative
Scenario: Bloqueo por omisión de firmantes internos obligatorios
  Given el usuario intenta guardar la configuración de firmas del Tab 2
  When omite asignar el Gerente TDP, Jefe TDP o Supervisor TDP
  Then el sistema bloquea el guardado emitiendo el mensaje MSG-MAS-ERR-009

@HU-MAS-006 @sequential
Scenario: Secuencia estricta de firma en acta de certificación
  Given el circuito incluye firma EECC habilitada
  When el Supervisor TDP intenta firmar el acta sin que el Jefe EECC haya firmado primero
  Then el sistema rechaza la firma emitiendo el mensaje MSG-MAS-007
```

## 5. Trazabilidad y Dependencias
* **Módulo:** Modal Configuración → Tab 2 "Firmas del Sub-Proyecto".
* **Dependencia de Usuarios:** El catálogo de firmantes se obtiene del dominio `usuarios` (`HU-USR-001`).
* **Impacto Downstream:** La configuración de este tab es consumida por el módulo de Bandeja de Firmas Digitales del flujo de certificación.
