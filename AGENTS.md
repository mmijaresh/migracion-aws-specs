# AGENTS.md -- Protocolo de Contexto y Orquestación para Agentes de IA

> **Propósito:** Este archivo actúa como la **Instrucción de Sistema Local (System Prompt)** para cualquier agente de IA (Google Antigravity, Cursor, GitHub Copilot, Claude Code) que opere sobre este repositorio.  
> **Estándar:** Cumple con las directivas del *Informe de Mejora y Estandarización de Insumos para IA (Docs-as-Code)* y lineamientos de arquitectura empresarial.

---

## 🛑 1. Reglas de Oro e Invariantes para la IA (Poka-Yoke)

Para evitar alucinaciones, contaminación del contexto y desalineación con el backend, toda IA **DEBE** respetar estrictamente:

1. 🚫 **Cero Código de Presentación en Markdown:** Los archivos `.md` deben generarse en Markdown limpio y puro. No incluir tags HTML (`<div>`, `<span>`, etc.) ni clases de Tailwind CSS en el Markdown.
   - ✅ Formatos separados: Los visores y artefactos de presentación (archivos `*.html`) son los encargados de la capa visual y deben construirse exclusivamente inyectando el contenido Markdown/mermaid dentro de las plantillas oficiales ubicadas en `03_plantillas/` (`plantilla-visor-funcional.html`, `plantilla-visor-tecnico.html`). Nunca incrustes HTML/CSS en los archivos `.md`.
2. 🚫 **Cero Detalles Estéticos de UI:** No mencionar colores de botones (*"botón púrpura"*), posiciones de iconos ni detalles de diseño visual. La Historia de Usuario define la **lógica funcional y de negocio**, no el CSS.
3. 🚫 **Cero Redundancia Narrativa:** No duplicar explicaciones entre la cabecera, la descripción y los escenarios BDD.
4. 🚫 **Prohibida la Invención de Contratos:** Los endpoints, esquemas de BD y eventos Kafka deben apegarse a los lineamientos oficiales de `02_contexto/` y `01_glosario/`.
5. 🛡️ **Frontera Funcional vs. Técnica:**
   - La **Historia Funcional** NUNCA debe incluir entidades de base de datos (`entities`, tablas, columnas, JPA, DDL), ya que ese contexto no pertenece al analista funcional.
   - La **Especificación Técnica** es el único lugar donde se diseñan las entidades SQL, DDL, endpoints REST y eventos Kafka.
6. 🧱 **Aislamiento estricto de Bounded Contexts (DDD):**
   - Cada Historia de Usuario **debe** pertenecer a un único dominio/ bounded context explícito (campo `domain` en frontmatter). Está prohibido mezclar reglas de negocio, códigos RN/MSG o supuestos entre dominios distintos dentro de la misma historia.
   - Si una historia afecta a más de un dominio, se debe dividir en historias separadas por dominio y coordinar las dependencias en `shared_dependencies` del frontmatter.
7. 📄 **Repositorio exclusivo Docs-as-Code (Markdown-only):**
   - Este repositorio contiene exclusivamente especificaciones, plantillas y habilidades en formato Markdown y visores HTML generados. **NO** generar, compilar ni subir código fuente (Java, TypeScript, etc.) desde los agentes.
   - Todos los outputs deben ser archivos Markdown ubicados en `05_historias/<codigo>/` y las evidencias en `05_historias/<codigo>/assets/`.
8. 🧭 **Inmutabilidad de `.gemini/skills/` y cumplimiento del `SKILL.md`:**
   - Antes de cualquier generación automatizada, consulta la habilidad operativa correspondiente (por ejemplo `.gemini/skills/generar-historia-usuario/SKILL.md`) y respeta sus reglas (lectura de insumos, nombres exactos de salida, copiado de assets y notificación al usuario).
   - NO editar archivos dentro de `.gemini/skills/` desde el agente; considéralos la orquestación operativa autorizada.

---

## 🔄 2. Pipeline Secuencial de Precedencia (Paso 1 al 6)

La IA **DEBE** seguir estrictamente la secuencia numérica de las carpetas al procesar requerimientos:

```mermaid
flowchart LR
    P1["01_glosario<br>(1. Validar RNs y Términos)"] --> P2["02_contexto<br>(2. Consultar Stack y Arquitectura)"]
    P2 --> P3["03_plantillas<br>(3. Seleccionar Plantilla Oficial)"]
    P3 --> P4["04_borradores<br>(4. Ingestar Input Funcional)"]
    P4 --> P5["05_historias<br>(5. Generar Entregables)"]
    P5 --> P6["06_docs<br>(6. Documentar y Versionar)"]
```

```text
migracion-aws-specs/
│
├── 📁 01_glosario/                           # FASE 1: Fuente Única de Verdad (SSOT)
│   ├── 📄 terminos-generales.md              # Siglas y Nomenclatura transversal (AWS, BSS, JWT, MSK)
│   ├── 📄 terminos-compartidos.md            # Conceptos compartidos multi-dominio (Itemplan, Partida)
│   ├── 📁 dominios/                          # Catálogos oficiales por Dominio (site, fija, mas_despliegue, etc.)
│   │   ├── 📄 site.md                        # Dominio Site (Alcance, RNs y Mensajes MSG-SIT-XXX)
│   │   └── 📄 usuarios.md                    # Roles RBAC y Scopes transversales
│   └── 📁 reglas_negocio/                   # Reglas de Negocio (RN) granulares por Dominio
│       ├── 📄 globales.md                    # Reglas globales transversales (RN-GLO-XXX)
│       └── 📄 site.md                        # Reglas del dominio Site (RN-SIT-XXX)
│
├── 📁 02_contexto/                           # FASE 2: Lineamientos y Arquitectura Cloud AWS Target
│   ├── 📄 stack-tecnologico.md               # Matriz de tecnologías aprobadas (Java 21, Spring Boot 3, Aurora, MSK)
│   ├── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo Spring Boot en AWS
│   └── 📁 lineamientos_coe/                  # Directivas CoE (Gobierno API, Seguridad, DevSecOps, Observabilidad)
│
├── 📁 03_plantillas/                         # FASE 3: Contratos y Estándares de Salida
│   ├── 📄 plantilla-unificada-docs-as-code.md # Estándar unificado de 5 Secciones con YAML (Para Raúl / Carlos)
│   ├── 📄 template-input-brief-avanzado.md   # Formato de levantamiento para analistas funcionales
│   ├── 📄 plantilla-entregable-10-secciones.md # Estándar de salida detallado
│   ├── 🌐 plantilla-visor-funcional.html     # Plantilla HTML para visor funcional interactivo
│   └── 🌐 plantilla-visor-tecnico.html       # Plantilla HTML para visor técnico interactivo
│
├── 📁 04_borradores/                         # FASE 4: Ingesta de Requerimientos Funcionales (Inputs)
│   └── 📁 HU-PO-001/                         # Carpeta aislada por caso de uso
│       ├── 📄 HU-PO-001-input.md             # Borrador del requerimiento funcional
│       └── 📁 assets/                        # Capturas y evidencias específicas de este caso
│
├── 📁 05_historias/                          # FASE 5: Entregables Oficiales Generados (Outputs)
│   └── 📁 HU-PO-001/                         # Carpeta final de la historia generada
│       ├── 📁 assets/                        # Imágenes y evidencias locales de la historia
│       ├── 📄 HU-PO-001.md                   # Entregable Unificado (5 Secciones + YAML para Raúl)
│       ├── 📄 HU-PO-001-funcional.md         # Historia Funcional Markdown detallada
│       ├── 🌐 HU-PO-001-funcional.html       # Visor HTML Funcional (Mermaid nativo)
│       ├── 📄 HU-PO-001-tecnica.md           # Historia Técnica Markdown detallada
│       └── 🌐 HU-PO-001-tecnica.html         # Visor HTML Técnico (Mermaid nativo)
│
├── 📁 06_docs/                               # FASE 6: Documentación del Framework y Reportes
│   ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
│   └── 🌐 presentacion-gerencial-framework-hu-lean.html # Dashboard Ejecutivo interactivo
│
├── 📁 scripts/                               # Automatizaciones y Validación CI/CD
│   └── 🐍 validate_hus.py                    # Validador de frontmatter, dominios y reglas de negocio
│
└── 📁 .gemini/skills/                        # Habilidades Portables para Agentes de IA
    └── 📁 generar-historia-usuario/
        └── 📄 SKILL.md                       # Protocolo operativo de generación automatizada
```

## 🧭 Directiva de Resolución Semántica (Prioridad de Consulta)

Cuando la IA necesite resolver ambigüedades o cruces terminológicos, **debe** consultar las fuentes en el siguiente orden de prioridad:

1. `01_glosario/dominios/<dominio_historia>.md` — Reglas y vocabulario del Bounded Context de la historia.
2. `01_glosario/terminos-compartidos.md` — Conceptos compartidos multi-dominio (ej: `Itemplan`, `Partida`).
3. `01_glosario/dominios/usuarios.md` — Roles RBAC y scopes que afectan permisos y autorizaciones.
4. `01_glosario/terminos-generales.md` — Siglas y términos de infraestructura, SAP/RPA y operativos.

Nota: La IA **no** debe mezclar terminología de dominios distintos dentro de la misma historia. Si existe una dependencia cross-domain, crea historias enlazadas y usa `shared_dependencies` en el frontmatter.

Optimización de contexto y consumo de tokens:
* Para ahorrar tokens y reducir ruido, la IA **DEBE** preferir la carga selectiva de reglas:
  - Si el input frontmatter incluye `applicable_business_rules`, cargar únicamente esos identificadores desde `01_glosario/reglas_negocio/` más `globales.md` y el RN del dominio (`<dominio>.md`).
  - Si no hay `applicable_business_rules`, cargar `01_glosario/reglas_negocio/globales.md` y `01_glosario/reglas_negocio/<dominio>.md` (ej: `site.md`, `fija.md`, `mas_despliegue.md`, `pangeaco.md`, `ticketera.md`).
  - Evitar cargar la totalidad de `01_glosario/` salvo que sea estrictamente necesario.

---

## ⚙️ 3. Reglas de Ejecución para la IA al Generar una Historia

Cuando se solicite procesar un nuevo requerimiento:

1. **Paso 1 (Ingesta):** Lee el archivo borrador en `04_borradores/<codigo_historia>/<codigo_historia>-input.md` e inspecciona los archivos en `04_borradores/<codigo_historia>/assets/`.
2. **Paso 2 (Cruce Semántico en `01_glosario/`):** Consulta `01_glosario/dominios/<dominio>.md` (ej: `site.md`) para validar las reglas de negocio (`RN-SIT-XXX`) y mensajes oficiales (`MSG-XXX`).
3. **Paso 3 (Alineación Técnica en `02_contexto/`):** Consulta `02_contexto/stack-tecnologico.md` y `02_contexto/target-springboot-aws-to-be.md` para inferir endpoints OpenAPI, DTOs camelCase, PostgreSQL DDL y eventos Kafka.

   - **Revisión de Sugerencias y Normas CoE:** Además de los documentos de arquetipo, la IA **DEBE** consultar, cuando corresponda según la naturaleza técnica del requerimiento, los archivos en `02_contexto/lineamientos_coe/` (por ejemplo: `Gobierno API.md` para contratos REST/OpenAPI; `CoE Seguridad.md` y `Lineamiento DevSecOps.md` para autenticación, autorización, manejo de secretos y políticas de CI/CD; `CoE Observabilidad.md` para métricas, logging y trazabilidad). Si durante la revisión se identifican puntos de atención, riesgos o recomendaciones relevantes, la IA **DEBE** incorporarlos explícitamente en la sección de consideraciones técnicas del entregable (SDD) o notificar al usuario señalando la recomendación y la fuente.
4. **Paso 4 (Selección de Plantilla en `03_plantillas/`):** Utiliza `03_plantillas/plantilla-unificada-docs-as-code.md` para el entregable ejecutivo y las plantillas detalladas para el desglose funcional/técnico.
5. **Paso 5 (Generación en `05_historias/`):** Genera la suite de entregables dentro de `05_historias/<codigo_historia>/`:
   - `05_historias/<codigo>/<codigo>.md`: Entregable unificado de 5 secciones con YAML.
   - `05_historias/<codigo>/<codigo>-funcional.md` y `.html`: Especificación funcional y visor interactivo.
   - `05_historias/<codigo>/<codigo>-tecnica.md` y `.html`: Especificación técnica con diagrama de secuencia E2E y visor interactivo.
   - Copia las evidencias visuales a `05_historias/<codigo>/assets/`.
6. **Paso 6 (Diagramas Nativos en Mermaid):** Todo diagrama debe estar embebido directamente en sintaxis Mermaid nativa (`flowchart`, `sequenceDiagram`, `erDiagram`). No usar herramientas externas ni crear subcarpetas `diagramas/`.
