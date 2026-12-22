# Guía Operativa del Paquete Técnico G1 (Frontera Repo 1 → Repo 2)

> **Propósito:** Unificar la línea base arquitectónica Genesis 4.0.0 ([GUIA_BASE_DESARROLLO_GESOSIS.md](../02_contexto/GUIA_BASE_DESARROLLO_GESOSIS.md)) con un paquete de entregables técnicos de alta precisión que alimente directamente al repositorio de construcción **`gesosis-agy-dev-plugin`** sin romper la separación Docs-as-Code.

---

## 1. Arquitectura de 2 Repositorios y Compuerta G1

| Repositorio | Alcance | Estados que gobierna |
| :--- | :--- | :--- |
| **Repo 1 (`migracion-aws-specs`)** | Glosario, flujos, arquitectura target (`02_contexto/`), historias funcionales validadas y **Paquete Técnico G1** (`05_historias/<HU>/`). | `Validado_Funcional` → `Disenado_Tecnico` → **`Aprobado_Tecnico` (Gate G1)** |
| **Repo 2 (`gesosis-agy-dev-plugin`)** | Plugin nativo de Antigravity con guardrails `hooks.json`, reglas Genesis 4.0.0 y 7 skills que operan **dentro de cada repositorio de código** (`ms-genesis-*`, `ng-gesosis-mf-*`, `db-gesosis-*`). | Construcción BE/FE → Integración `dev` → QA/BDD → Auditoría `research` → **Gate G2 (Fagan + SQUASH)** → Cierre / Delta de Inventario |

---

## 2. Los Entregables Exactos del Paquete G1 (Insumo para Repo 2)

Para cada Historia Hija validada en `05_historias/_validadas_funcional/<HU>/`, Repo 1 produce un paquete compacto y verificable en `05_historias/<HU>/` que se exporta limpio a `<repo-codigo>/docs/specs/<HU>/`:

| # | Archivo en Repo 1 (`05_historias/<HU>/`) | Archivo exportado en Repo de Código (`docs/specs/<HU>/`) | Obligatoriedad | Rol en Repo 2 (`gesosis-agy-dev-plugin`) |
| :-: | :--- | :--- | :---: | :--- |
| **1** | `<HU>-tecnica.md` | `<HU>-tecnica.md` | **Obligatorio** | Diseño técnico de alto nivel (arquitectura, secuencia E2E, seguridad, modelos) alineado a Genesis 4.0.0. |
| **2** | `<HU>-implementacion.md` | `<HU>-implementacion.md` | **Obligatorio** | Guía ejecutable de 7 secciones ([plantilla](../03_plantillas/plantilla-especificacion-implementacion.md)): capas hexagonales, tabla de alineación campo/dominio/SQL, EARS, mapa `MSG-*` ↔ HTTP, frontend MFE, plan TDD y `DEC-NN`. |
| **3** | `contratos/openapi.yaml` | `<HU>-openapi.yaml` | **Obligatorio (si hay API)** | Contrato REST OpenAPI 3.0.1 congelado en G1 (API First). Protegido contra edición por `hooks.json`. |
| **4** | `pruebas/<HU>-api.feature` y `pruebas/<HU>-ui.feature` | `pruebas/<HU>-api.feature` y `pruebas/<HU>-ui.feature` | **Obligatorio (según BE/FE)** | Escenarios Gherkin `# language: es` con tags CoE DevOps A23/A27 (`@HU-*`, `@CP-*`, `@REQ-*`, `@smoke`/`@regresion`). Base de TDD rojo-primero y matriz QA. |
| **5** | `contratos/<HU>-liquibase.sql` | `<HU>-liquibase.sql` | **Condicional (si hay DDL/DML)** | Borrador SQL con cabecera `--liquibase formatted sql` compatible con Query Safety Validator (CoE DevOps A12). |
| *Ref.* | `05_historias/_validadas_funcional/<HU>/<HU>-funcional.md` | `<HU>-funcional.md` | *Referencia solo lectura* | Consulta exacta de reglas `RN-*` y textos de mensajes `MSG-*`. |

> **Total hacia Repo 2:** **4 entregables base** (5 si la historia incluye migración SQL Liquibase), más el funcional validado como referencia de solo lectura. Sin duplicaciones ni troceos redundantes.

---

## 3. Flujo Directo en 3 Pasos (Repo 1)

1. **Identificar historias validadas pendientes de paquete G1:**
   ```bash
   python scripts/paquete_desarrollo.py listar --pendientes
   python scripts/paquete_desarrollo.py listar --dominio sites_inventory --detalle
   ```
2. **Redactar/actualizar el paquete en `05_historias/<HU>/`** usando [plantilla-especificacion-implementacion.md](../03_plantillas/plantilla-especificacion-implementacion.md), [dominios-gesosis.json](../02_contexto/dominios-gesosis.json) y [GUIA_BASE_DESARROLLO_GESOSIS.md](../02_contexto/GUIA_BASE_DESARROLLO_GESOSIS.md), y ejecutar la verificación determinística:
   ```bash
   python scripts/paquete_desarrollo.py verificar HU-SIT-001
   ```
   El validador comprueba automáticamente:
   - Presencia de los entregables G1 y formato Gherkin en español con tags CoE.
   - **Cero marcadores legacy** (Java 21, Spring Boot 3, Kafka/MSK, Flyway, ECS Fargate, `spring-cloud-aws 3.x`, `com.fasterxml.jackson`).
   - **Cero decisiones bloqueantes `DEC-NN` abiertas** (propias o en `depends_on`).
   - **Cero rutas absolutas** (esquemas de archivo locales o rutas absolutas del sistema operativo).
3. **Aprobar Gate G1 y exportar al repositorio de código destino:**
   - Una vez revisado por el Líder Técnico / Arquitecto, actualizar `status: Aprobado_Tecnico` en `<HU>-implementacion.md`.
   - Exportar el snapshot congelado directamente a la rama `feature/TIOLIM-XYZ-<desc>` del repositorio de código:
     ```bash
     python scripts/paquete_desarrollo.py exportar HU-SIT-001 --destino <ruta-repo-ms-o-mfe>
     ```
   - A partir de ese punto, todo el desarrollo, pruebas, auditoría read-only (`research`) y cierre/retroalimentación se ejecutan en el repositorio de código con **`gesosis-agy-dev-plugin`**.
