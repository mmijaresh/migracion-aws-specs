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
│   ├── 📁 reglas_negocio/                    # Catálogo Oficial de Reglas de Negocio (RN)
│   └── 📁 insumos/                           # Catálogos estructurales base por dominio (no adivinación)
│       ├── 📁 fija/                          # Ej.: proyectos, subproyectos, gerencias, permisos, estados
│       ├── 📁 mas_despliegue/                # Catálogos operativos del dominio +Despliegue
│       ├── 📁 sites_inventory/               # Catálogos para desmontaje/reubicación/B&S
│       └── 📁 usuarios/                      # Catálogos de perfiles, permisos y trazabilidad RBAC
│
├── 📁 02_contexto/                           # FASE 2: Arquitectura Cloud Target, Flujos y Lineamientos
│   ├── 📄 stack-tecnologico.md               # Matriz oficial de tecnologías (Java 21, Spring Boot 3, Aurora, MSK)
│   ├── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo de microservicios
│   ├── 📄 matriz_procesos_operaciones.csv    # Matriz operacional de 144 procesos y subtareas
│   ├── 📁 matrices/                          # Trazabilidad de borradores HU-[DOM]-XXX por dominio
│   │   ├── 📄 matriz_fija.csv                # Secuencia oficial de borradores Fija
│   │   ├── 📄 matriz_mas_despliegue.csv      # Secuencia oficial de borradores +Despliegue
│   │   ├── 📄 matriz_sites_inventory.csv     # Secuencia oficial de borradores Sites Inventory
│   │   └── 📄 matriz_usuarios.csv            # Secuencia oficial de borradores Usuarios/RBAC
│   ├── 📁 flujos/                            # Flujos de Procesos Digitalizados (nativos por dominio)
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
│   ├── 📁 crear-borradores-desde-flujos/     # Descompone flujos operativos en borradores atómicos en 04_borradores/
│   │   └── 📄 SKILL.md                       # Instrucciones operativas para fragmentar flujo a microhistorias
│   ├── 📁 generar-historia-usuario/          # Generación inicial e incremental de historias en 05_historias/
│   │   └── 📄 SKILL.md                       # Instrucciones operativas del agente
│   ├── 📁 sincronizar-historias-funcionales/ # Quality Gate funcional, staging y chancado para Integratel
│   │   └── 📄 SKILL.md                       # Regla de validación y promoción funcional
│   ├── 📁 alinear-reglas-negocio/            # Centralización bidireccional SSOT de reglas en 01_glosario/
│   │   └── 📄 SKILL.md                       # Alineación de RN/MSG con la fuente de verdad
│   ├── 📁 revisar-advertencias/              # Auditoría automatizada de definiciones pendientes en borradores
│   │   └── 📄 SKILL.md                       # Detección de huecos y definiciones por completar
│   │
│   ├── 📄 AGENTS.md                          # System Prompt y reglas maestras del orquestador IA
│   └── 📄 README.md                          # Guía principal del framework
```

**Relación operativa para evitar adivinación y gasto de tokens:** `01_glosario/insumos/<dominio>/` y `01_glosario/permisos/<dominio>/` definen los catálogos estructurales y RBAC base; `02_contexto/matrices/matriz_<dominio>.csv` lleva el inventario secuencial de borradores esperados; y `04_borradores/` materializa cada HU en carpeta física. La regla es mantener consistencia 1:1 entre matriz y carpeta de borrador.

**Regla de exclusión por dominio (obligatoria):** al procesar una HU, cargar solo el contexto del dominio objetivo en `02_contexto/` (`flujos/<dominio>/`, `matrices/matriz_<dominio>.csv` y, si aplica, `02_contexto/<dominio>/`). Está prohibido mezclar fuentes de otro dominio salvo dependencias compartidas explícitas (`shared_dependencies`).

### Skills principales y su papel dentro del framework

El repositorio no define una sola habilidad aislada, sino un conjunto de capacidades operativas que se encadenan en el pipeline de trabajo:

- `crear-borradores-desde-flujos`: toma un flujo de proceso desde `02_contexto/flujos/`, identifica capacidades operativas atómicas y genera borradores funcionales en `04_borradores/HU-[DOM]-XXX/`. Su propósito es descomponer un flujo maestro en microhistorias nucleares, sin tocar `05_historias/`. *(Nota: este mecanismo top-down complementa el levantamiento directo mediante `template-input-brief-avanzado.md`, el cual no está bloqueado por la ausencia de flujos previos).*
- `generar-historia-usuario`: toma un borrador en `04_borradores/`, cruza flujos (`02_contexto/flujos/`) + glosario/reglas (`01_glosario/`) y genera/actualiza la suite oficial en `05_historias/<codigo>/` en modo limpio o incremental (anti-drift).
- `sincronizar-historias-funcionales`: ejecuta el quality gate funcional en modo **O(1)** acelerado por `05_historias/relacion_historias_estado.csv` como índice local; enruta por criterios de elegibilidad del borrador (`tiene_funcional == true` y `estado_borrador == 'Validado_Funcional'`) y promueve atómicamente actualizando tanto la historia en `05_historias/<ID>/` como la copia aislada de staging en `05_historias/_validadas_funcional/<ID>/` mediante `python scripts/promover_historia.py <ID>`.
- `alinear-reglas-negocio`: audita reglas dictaminadas en borradores, centraliza reglas huérfanas en `01_glosario/reglas_negocio/<dominio>.md` y normaliza referencias al código oficial RN/MSG del SSOT.
- `revisar-advertencias`: audita pendientes (`⚠️`), contradicciones y campos por definir en `04_borradores/`, y actualiza el inventario oficial en `06_docs/ELEMENTOS_PENDIENTES_POR_DEFINICION.md`.

Dependencia Python por skill:
- `revisar-advertencias` **sí** usa script Python oficial versionado: `python scripts/auditar_advertencias.py`.
- `sincronizar-historias-funcionales` usa scripts versionados para operación local sin escaneos masivos:
  - `python scripts/promover_historia.py <ID>` (promoción atómica bidireccional hacia staging y origen)
  - `python scripts/sincronizar_relacion_historias.py` (actualización del índice local derivado)
- Los demás skills de este bloque no requieren Python obligatorio para su operación base.
- Los scripts Python **locales auxiliares** (pruebas/adaptadores) deben nombrarse como `*.local.py` o ubicarse en `scripts/local/` o `scripts/_local/` para quedar excluidos por `.gitignore`.

Índice local de correlación (acelerador de enrutamiento O(1) para sincronización funcional):
- Archivo: `05_historias/relacion_historias_estado.csv` (Excluido de Git vía `.gitignore`).
- Principio SSOT y Control Local: **El estado de la historia funcional nace exclusivamente en el borrador (`04_borradores/<ID>/<ID>-input.md`)**. El archivo CSV no crea ni administra estados independientes; está configurado intencionalmente como un artefacto local no versionado (`.gitignore`) cuya única función es actuar como una **cache/índice local de lectura rápida $\mathcal{O}(1)$ derivada de los archivos físicos**. Esto permite a los agentes de IA resolver IDs en milisegundos a costo **$0.00 de tokens**, sin generar escaneos masivos de disco ni provocar conflictos de merge en Git entre colaboradores.
- Columnas críticas:
  - `tiene_funcional`: confirma existencia de `<ID>-funcional.md`.
  - `estado_borrador`: estado del requerimiento tomado de `04_borradores/<ID>/<ID>-input.md` (debe ser `Validado_Funcional`).
  - `validada_funcional`: confirma presencia previa en `_validadas_funcional`.
  - `no_modificar_funcional`: bandera de idempotencia (si `true`, no reescribir funcional).
  - `fecha_last_updated_historia`: fecha tomada del YAML (`last_updated`) de `05_historias/<ID>/<ID>-funcional.md` (fallback: `<ID>.md`; luego `mtime` en formato `YYYY-MM-DD`).
  - `fecha_primera_deteccion_validada` y `fecha_ultima_revision`: timestamps operativos del índice, no del contenido funcional.

Estándar de control BOM (cross-platform para todo el equipo):
- Convención base de texto: **UTF-8 + LF + sin BOM**.
- Hook versionado en `.githooks/pre-commit` que ejecuta `scripts/check_no_bom.py --staged --fix`.
- Instalación en cada clon:
  - Linux/macOS: `sh scripts/setup-hooks.sh`
  - Windows: `scripts\\setup-hooks.bat`
- Refuerzo obligatorio en CI: `.github/workflows/no-bom.yml` (GitHub) y `bitbucket-pipelines.yml` (Bitbucket), ambos validan/corrigen BOM en el repo.

La habilidad `crear-borradores-desde-flujos` es, por tanto, la etapa previa a la generación formal de historias: fragmenta el flujo de negocio, normaliza reglas y crea la base de trabajo que luego será convertida en entregables oficiales.

---

## 🚀 Guía de Operación Rápida

### 1. Ingesta y Preparación del Requerimiento (`04_borradores/`)
1. Consultar `01_glosario/insumos/<dominio>/` para cargar catálogos base del dominio (proyectos, subproyectos, gerencias, permisos, estados, etc.).
2. Consultar `01_glosario/permisos/<dominio>/` para validar perfiles/permisos RBAC aplicables.
3. Verificar en `02_contexto/matrices/matriz_<dominio>.csv` el correlativo HU y evitar duplicidades o saltos.
4. Aplicar exclusión de dominio en `02_contexto/`: usar solo `flujos/<dominio>/`, `matriz_<dominio>.csv` y contexto técnico de ese dominio.
5. Crear la subcarpeta en `04_borradores/` con el código de la historia (ej: `04_borradores/HU-PO-002/`).
6. Copiar `03_plantillas/template-input-brief-avanzado.md` a `04_borradores/HU-PO-002/HU-PO-002-input.md`.
7. Guardar las capturas de pantalla o mockups dentro de `04_borradores/HU-PO-002/assets/`.
8. El analista funcional valida el borrador y alinea reglas huérfanas si aplica (`alinear-reglas-negocio`).

### 2. Generación con Agente de IA
Ejecutar la instrucción al agente de IA (Antigravity):
```text
Procesa el borrador 04_borradores/HU-PO-002/HU-PO-002-input.md y genera la suite completa de entregables en 05_historias/HU-PO-002/.
```
* **Modo A (Generación Limpia desde Cero):** Si la carpeta `05_historias/HU-PO-002/` no existe, se genera toda la suite completa desde cero con `status: Generated`.
* **Modo B (Regeneración Incremental / Anti-Drift):** Si la carpeta ya existe (post-observación de Integratel), la IA carga la versión previa como Línea Base Inmutable, preserva el 100% de secciones no observadas y solo aplica ediciones quirúrgicas en las tablas o reglas corregidas.

### 3. Validación Funcional y Promoción a Staging (`sincronizar-historias-funcionales`)
Esta skill implementa el **quality gate funcional** que promueve las historias generadas actualizando su estado oficial en `05_historias/<ID>/` y aprovisionando la copia en `05_historias/_validadas_funcional/<ID>/` en modo O(1), una vez que su borrador en `04_borradores/` cuenta con validación funcional.

El borrador (`04_borradores/<ID>/<ID>-input.md`) actúa como la **Fuente Única de Verdad (SSOT)**:
1. El analista funcional audita `05_historias/<codigo>/<codigo>-funcional.md` para verificar que coincide al 100% con el borrador.
2. Marca el borrador en `04_borradores/<codigo>/<codigo>-input.md` con `status: Validado_Funcional`.
3. Actualiza el índice local de correlación (o deja que el skill lo auto-sincronice):
   ```bash
   python scripts/sincronizar_relacion_historias.py
   ```
4. Ejecuta la sincronización:
   ```text
   El borrador HU-PO-002 revisado funcional
   ```
   *(También soporta rangos como `"borradores HU-SIT-001 a HU-SIT-005 revisado funcional"` o barrido general `"revisado funcional"`).*
5. La skill enruta solo IDs elegibles del CSV (`tiene_funcional == true` y `estado_borrador == 'Validado_Funcional'`), ejecuta la promoción con `python scripts/promover_historia.py <ID>` (actualizando el estado a `Validado_Funcional` tanto en la historia oficial como en staging) y dispara la auto-sincronización del índice CSV.

Notas operativas:
- La promoción física y la sincronización del índice se ejecutan mediante scripts Python locales (`scripts/promover_historia.py` y `scripts/sincronizar_relacion_historias.py`) para garantizar atomicidad y costo $0.00 en tokens.
- Los archivos personales de contexto local del agente deben mantenerse fuera del versionado según lo establecido en `.gitignore`.

### 4. Descomposición del flujo a borradores (`crear-borradores-desde-flujos`)
Antes de crear historias oficiales, el flujo de negocio debe fragmentarse en capacidades operativas atómicas. Esta habilidad procesa y descompone documentos de flujo de procesos (`02_contexto/flujos/`) en microhistorias de usuario nucleares en `04_borradores/HU-[DOM]-XXX/`, alineadas a los estándares **INVEST** e **IEEE 29148**:

1. **Seleccionar el documento origen:** Se indica la ruta del flujo en `02_contexto/flujos/<dominio>/` (ej. `02_contexto/flujos/fija/administrativo/porcentaje_oc.md`) o su ruta de acceso web (`route:`).
2. **Identificar capacidades operativas atómicas:** Mapea de forma determinística 1:1 cada capacidad operativa formalizada en la **Sección 6.1 del Flujo de Proceso origen** (Bandejas de consulta, Formularios/mutaciones, Acciones masivas o Dictámenes/transiciones de estado), evitando fragmentaciones artificiales.
3. **Cero código legacy en la narrativa funcional:** Desacopla la lógica de negocio de llamadas SQL, controladores PHP o métodos físicos; la referencia legacy se confina exclusivamente al frontmatter YAML (`legacy_reference:`).
4. **Seguridad y nomenclatura UI estandarizada:**
   - Define permisos y scopes OAuth2 jerárquicos (`dominio:recurso:accion`) y claims ABAC sin acoplarse a IDs numéricos de base de datos.
   - Describe exhaustivamente cada control UI bajo nomenclatura canónica Java/.NET/Web (`txt...`, `lbl...`, `btn...`, `cbo...`, `tbl...`, `mdl...`, etc.) sin depender de capturas de pantalla As-Is del sistema legacy.
5. **Normalización SSOT con glosarios y matrices:** Consulta índices y catálogos de mensajes (`MSG-[DOM]-XXX`), reglas de negocio (`RN-[DOM]-XXX`) y catálogos estructurales (`01_glosario/insumos/<dominio>/`). Asigna el siguiente correlativo secuencial desde `02_contexto/matrices/matriz_<dominio>.csv`.
6. **Generar carpetas físicas en `04_borradores/`:** Crea `04_borradores/HU-[DOM]-XXX/<ID>-input.md` con estado inicial `Draft` o `IN_REVIEW`.
7. **Frontera estricta de trabajo:** Registra la trazabilidad hacia el flujo origen y la matriz del dominio; **queda estrictamente prohibido crear, modificar o tocar entregables en `05_historias/` desde esta etapa**.

> 💡 **Nota sobre las Vías de Levantamiento de Requerimientos:**  
> Esta habilidad representa la **Vía Top-Down** (descomposición formal desde procesos modelados). Sin embargo, el framework también soporta de forma nativa la **Vía Bottom-Up / Pragmática Directa** (levantamiento ágil desde el sistema legacy con la plantilla oficial `03_plantillas/template-input-brief-avanzado.md`). **La ausencia previa de un flujo digitalizado en `02_contexto/flujos/` NO es un prerrequisito bloqueante** para levantar borradores ni para que la habilidad `generar-historia-usuario` procese un borrador válido, garantizando que el flujo de trabajo ágil no se detenga.

---

## 🚀  Suite de Entregables Resultante en `05_historias/`
1. 📄 **`<codigo>.md`:** Entregable unificado de 5 secciones con frontmatter YAML para el aprobador líder.
2. 📋 **`<codigo>-funcional.md` y `.html`:** Especificación funcional con flujo Mermaid y escenarios BDD Gherkin para Product Owners y QA.
3. ⚙️ **`<codigo>-tecnica.md` y `.html`:** Especificación técnica con endpoints REST, contratos OpenAPI, modelo PostgreSQL y Diagrama de Secuencia E2E en Mermaid.
---
## ✅ Revisión Final y Aprobación de Integratel
El equipo de Integratel revisa la historia funcional aislada desde `05_historias/_validadas_funcional/` (o exportada a Jira/Confluence) para confirmar que el entregable cumple los criterios de negocio, trazabilidad y formato definidos por el framework.

Criterios mínimos de aprobación:
1. **Alineación funcional:** el contenido refleja fielmente el borrador validado y no introduce reglas fuera de dominio.
2. **Trazabilidad completa:** se conserva el vínculo entre flujo de proceso, reglas de negocio (RN/MSG) y entregable funcional.
3. **Calidad documental:** estructura, estado y artefactos (`.md`, `.html`, `assets/`) consistentes con el estándar Docs-as-Code.

Resultado del gate:
- Si **aprueba**, la historia adquiere certificación **DoR** y queda lista para entrar a Sprint de desarrollo.
- Si **observa**, retorna al ciclo de ajuste incremental con correcciones puntuales antes de una nueva revisión.

---
