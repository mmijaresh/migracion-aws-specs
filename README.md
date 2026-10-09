# 🏛️ Framework Hub Lean de Especificaciones Docs-as-Code (Migración AWS)

> **Marco de Trabajo Estandarizado para la Definición, Gobernanza y Autogeneración de Historias de Usuario con Agentes de Inteligencia Artificial.**

---

## 🌟 ¿Por qué es un Framework de Trabajo y no una simple herramienta?

Este repositorio **no es un conjunto aislado de plantillas de texto ni un simple generador de documentos**. Es un **Framework de Trabajo Integral (Docs-as-Code & Agentic SDLC)** diseñado para industrializar y garantizar la calidad en la especificación de software durante la migración a AWS, sustentado en **4 pilares fundamentales**:

```mermaid
flowchart TD
    subgraph FW["🏛️ FRAMEWORK HUB LEAN (Arquitectura de 4 Pilares)"]
        direction TB
        P1["1. Pipeline Secuencial Determinista (01 al 06)\nImpone un orden estricto de precedencia para que ningún analista ni agente de IA se salte fases críticas."]
        P2["2. Gobernanza & Fuente Única de Verdad (SSOT)\nReglas de Negocio (RN), Mensajes (MSG) y Stack Cloud centralizados que prohíben la invención o alucinación de datos."]
        P3["3. Motor de Inferencia y Cruce Semántico IA\nOrquestado por AGENTS.md y la Skill de Antigravity para deducir contratos OpenAPI, SQL DDL y eventos Kafka."]
        P4["4. Entrega Multidimensional Docs-as-Code\nGeneración desacoplada en 3 niveles (Product Owner, Desarrolladores y QA BDD) bajo estándares internacionales (INVEST, IEEE 29148)."]
    end
```

### 🔍 Comparativa: Herramienta Aislada vs. Framework Hub Lean

| Criterio de Evaluación | Herramienta / Plantilla Convencional | 🏛️ Framework Hub Lean Docs-as-Code |
| :--- | :--- | :--- |
| **Orden de Ejecución** | Desordenado; cada analista llena campos a criterio libre y sin orden. | **Pipeline secuencial correlativo (`01` al `06`)** con dependencias estrictas. |
| **Gobernanza de Reglas** | Las reglas de negocio y mensajes se redactan e inventan en cada historia. | **Fuente Única de Verdad (SSOT)** en `01_glosario/` atada por dominios de negocio. |
| **Alineación Técnica** | Texto libre sin detalle técnico o con esquemas incompatibles con el backend. | **Alineación 100% al Stack Cloud (`02_contexto/`)**: Java 21, Spring Boot 3, Aurora PostgreSQL y Kafka. |
| **Comportamiento IA** | La IA alucina datos, mezcla HTML con Markdown o inventa contratos inexistentes. | **Orquestación determinista (`AGENTS.md`)** con Poka-Yoke y validación cruzada. |
| **Consumo de Equipos** | Documentos pesados en Word/PDF difíciles de versionar o automatizar. | **Docs-as-Code puro**: Versionable en Git, integrable a CI/CD y con visores interactivos. |

---

## 🔄 Pipeline Secuencial de Trabajo (Fases 01 a 06)

Para garantizar la coherencia y que ningún rol se salte pasos, el framework opera bajo una secuencia lineal obligatoria:

```mermaid
flowchart LR
    P1["01_glosario<br>(1. Validar RNs y Términos)"] --> P2["02_contexto<br>(2. Consultar Stack y Arquitectura)"]
    P2 --> P3["03_plantillas<br>(3. Seleccionar Plantilla Oficial)"]
    P3 --> P4["04_borradores<br>(4. Ingestar Input Funcional)"]
    P4 --> P5["05_historias<br>(5. Generar Entregables)"]
    P5 --> P51["_validadas_funcional<br>(5.1 Quality Gate: Validado_Funcional)"]
    P51 --> P52["Aprobación Integratel<br>(5.2 DoR Final / Jira)"]
    P52 --> P6["06_docs<br>(6. Documentar y Versionar)"]
```

---

## 📁 Estructura del Repositorio

```text
migracion-aws-specs/
│
├── 📁 01_glosario/                           # FASE 1: Gobernanza y SSOT (Términos y Reglas por Dominio)
│   ├── 📄 terminos-compartidos.md            # Conceptos cross-domain (Itemplan, Baremo, Jerarquía)
│   ├── 📄 terminos-generales.md              # Siglas y Nomenclatura transversal (AWS, SAP, JWT)
│   ├── 📁 dominios/                          # Glosarios por Bounded Context (fija, mas_despliegue, site, etc.)
│   └── 📁 reglas_negocio/                    # Catálogo Oficial de Reglas de Negocio (RN)
│
├── 📁 02_contexto/                           # FASE 2: Arquitectura Cloud Target, Flujos y Lineamientos
│   ├── 📄 stack-tecnologico.md               # Matriz oficial de tecnologías (Java 21, Spring Boot 3, Aurora, MSK)
│   ├── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo de microservicios
│   ├── 📄 matriz_procesos_operaciones.csv    # Matriz operacional de 144 procesos y subtareas
│   ├── 📁 flujos/                            # Flujos de Procesos Digitalizados (17 diagramas nativos)
│   │   ├── 📁 fija/                          # 10 flujos (PE, PI, Rutas, Sisegos, Emergencias, etc.)
│   │   ├── 📁 mas_despliegue/                # Flujos de Obras y Procesos +Despliegue
│   │   └── 📁 sites_inventory/               # Flujos Desmontaje NR, Reubicación R y B&S
│   └── 📁 lineamientos_coe/                  # 12 lineamientos CoE (seguridad, APIs, finops, observabilidad)
│
├── 📁 03_plantillas/                         # FASE 3: Contratos y Estándares de Salida
│   ├── 📄 plantilla-unificada-docs-as-code.md # Estándar unificado de 5 Secciones con YAML (status: Generated)
│   ├── 📄 template-input-brief-avanzado.md   # Formato de levantamiento para analistas funcionales
│   ├── 📄 plantilla-visor-funcional.html     # Plantilla visor interactivo HTML funcional
│   └── 📄 plantilla-visor-tecnico.html       # Plantilla visor interactivo HTML técnico
│
├── 📁 04_borradores/                         # FASE 4: Ingesta de Requerimientos Funcionales (Inputs)
│   └── 📁 HU-PO-001/                         # Buzón aislado por historia (Input + Assets)
│       ├── 📄 HU-PO-001-input.md             # Borrador del requerimiento funcional (status: Draft / Validado_Funcional)
│       └── 📁 assets/                        # Evidencias visuales del caso
│
├── 📁 05_historias/                          # FASE 5: Entregables Oficiales Generados (Outputs)
│   ├── 📁 _validadas_funcional/              # CARPETA STAGING: Entregables validados listos para Integratel
│   │   └── 📁 HU-PO-001/                     # Subcarpeta aislada por historia validada
│   │       ├── 📄 HU-PO-001-funcional.md     # Especificación funcional validada
│   │       ├── 🌐 HU-PO-001-funcional.html   # Visor interactivo funcional con badge Validado Funcional
│   │       └── 📁 assets/                    # Evidencias visuales locales
│   │
│   └── 📁 HU-PO-001/                         # Suite completa de entregables (status: Generated / Validado_Funcional)
│       ├── 📄 HU-PO-001.md                   # Entregable Unificado (5 Secciones + YAML)
│       ├── 📄 HU-PO-001-funcional.md         # Especificación Funcional detallada (PO y QA)
│       ├── 🌐 HU-PO-001-funcional.html       # Visor HTML Funcional interactivo
│       ├── 📄 HU-PO-001-tecnica.md           # Especificación Técnica detallada (Spring Boot 3)
│       ├── 🌐 HU-PO-001-tecnica.html         # Visor HTML Técnico con Diagrama de Secuencia E2E
│       └── 📁 assets/                        # Evidencias locales del entregable
│
├── 📁 06_docs/                               # FASE 6: Documentación del Framework y Reportes Gerenciales
│   ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
│   ├── 📄 ELEMENTOS_PENDIENTES_POR_DEFINICION.md    # Inventario oficial de advertencias y gaps
│   └── 🌐 presentacion-gerencial-framework-hu-lean.html # Dashboard Ejecutivo interactivo
│
├── 📁 .gemini/skills/                        # Motor de Inferencia Portable para Antigravity
│   ├── 📁 generar-historia-usuario/          # Generación inicial e incremental con anclaje Anti-Drift
│   │   └── 📄 SKILL.md                       # Instrucciones operativas del agente
│   ├── 📁 sincronizar-historias-funcionales/ # Quality Gate funcional, staging y chancado para Integratel
│   ├── 📁 alinear-reglas-negocio/            # Centralización bidireccional SSOT de reglas en 01_glosario/
│   └── 📁 revisar-advertencias/              # Auditoría automatizada de definiciones pendientes en borradores
│
├── 📄 AGENTS.md                              # System Prompt y reglas maestras del orquestador IA
└── 📄 README.md                              # Guía principal del framework
```

---

## 🚀 Guía de Operación Rápida

### 1. Ingesta y Preparación del Requerimiento (`04_borradores/`)
1. Crear una subcarpeta dentro de `04_borradores/` con el código de la historia (ej: `04_borradores/HU-PO-002/`).
2. Copiar `03_plantillas/template-input-brief-avanzado.md` a `04_borradores/HU-PO-002/HU-PO-002-input.md`.
3. Guardar las capturas de pantalla o mockups dentro de `04_borradores/HU-PO-002/assets/`.
4. El analista funcional valida el borrador y alinea reglas huérfanas si aplica (`alinear-reglas-negocio`).

### 2. Generación con Agente de IA
Ejecutar la instrucción al agente de IA (Antigravity):
```text
Procesa el borrador 04_borradores/HU-PO-002/HU-PO-002-input.md y genera la suite completa de entregables en 05_historias/HU-PO-002/.
```
* **Modo A (Generación Limpia desde Cero):** Si la carpeta `05_historias/HU-PO-002/` no existe, se genera toda la suite completa desde cero con `status: Generated`.
* **Modo B (Regeneración Incremental / Anti-Drift):** Si la carpeta ya existe (post-observación de Integratel), la IA carga la versión previa como Línea Base Inmutable, preserva el 100% de secciones no observadas y solo aplica ediciones quirúrgicas en las tablas o reglas corregidas.

### 3. Validación Funcional y Promoción a Staging (`sincronizar-historias-funcionales`)
1. El analista funcional audita `05_historias/<codigo>/<codigo>-funcional.md` para verificar que coincide al 100% con el borrador.
2. Marca el borrador en `04_borradores/<codigo>/<codigo>-input.md` con `status: Validado_Funcional`.
3. Ejecuta la sincronización:
   ```text
   El borrador HU-PO-002 revisado funcional
   ```
   *(También soporta rangos como `"borradores HU-SIT-001 a HU-SIT-005 revisado funcional"` o barrido general `"revisado funcional"`).*
4. La skill actualiza el estado en `05_historias/<codigo>/<codigo>-funcional.md` a `Validado_Funcional` y aprovisiona (o chanca) la copia en `05_historias/_validadas_funcional/<codigo>/`.

### 4. Revisión Final y Aprobación de Integratel
El equipo de Integratel revisa la historia funcional aislada desde `05_historias/_validadas_funcional/` (o exportada a Jira/Confluence). Al aprobarse formalmente, adquiere la certificación DoR para paso a Sprint de desarrollo.

---

### 5. Suite de Entregables Resultante en `05_historias/`
1. 📄 **`<codigo>.md`:** Entregable unificado de 5 secciones con frontmatter YAML para el aprobador líder.
2. 📋 **`<codigo>-funcional.md` y `.html`:** Especificación funcional con flujo Mermaid y escenarios BDD Gherkin para Product Owners y QA.
3. ⚙️ **`<codigo>-tecnica.md` y `.html`:** Especificación técnica con endpoints REST, contratos OpenAPI, modelo PostgreSQL y Diagrama de Secuencia E2E en Mermaid.

