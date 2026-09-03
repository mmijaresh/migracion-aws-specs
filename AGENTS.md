# AGENTS.md -- Protocolo de Contexto y Orquestación para Agentes de IA

> **Propósito:** Este archivo actúa como la **Instrucción de Sistema Local (System Prompt)** para cualquier agente de IA (Google Antigravity, Cursor, GitHub Copilot, Claude Code) que opere sobre este repositorio.  
> **Estándar:** Cumple con las directivas del *Informe de Mejora y Estandarización de Insumos para IA (Docs-as-Code)* y lineamientos de arquitectura empresarial.

---

## 🛑 1. Reglas de Oro e Invariantes para la IA (Poka-Yoke)

Para evitar alucinaciones, contaminación del contexto y desalineación con el backend, toda IA **DEBE** respetar estrictamente:

1. 🚫 **Cero Código de Presentación en Markdown:** Los archivos `.md` deben generarse en Markdown limpio y puro. No incluir tags HTML (`<div>`, `<span>`, etc.) ni clases de Tailwind CSS en el Markdown.
2. 🚫 **Cero Detalles Estéticos de UI:** No mencionar colores de botones (*"botón púrpura"*), posiciones de iconos ni detalles de diseño visual. La Historia de Usuario define la **lógica funcional y de negocio**, no el CSS.
3. 🚫 **Cero Redundancia Narrativa:** No duplicar explicaciones entre la cabecera, la descripción y los escenarios BDD.
4. 🚫 **Prohibida la Invención de Contratos:** Los endpoints, esquemas de BD y eventos Kafka deben apegarse a los lineamientos oficiales de `02_contexto/` y `01_glosario/`.
5. 🛡️ **Frontera Funcional vs. Técnica:**
   - La **Historia Funcional** NUNCA debe incluir entidades de base de datos (`entities`, tablas, columnas, JPA, DDL), ya que ese contexto no pertenece al analista funcional.
   - La **Especificación Técnica** es el único lugar donde se diseñan las entidades SQL, DDL, endpoints REST y eventos Kafka.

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
│   └── 📁 dominios/                          # Catálogos oficiales por Dominio de Negocio
│       └── 📄 site.md                        # Dominio Site (Reglas RN-SIT-XXX y Mensajes MSG-XXX)
│
├── 📁 02_contexto/                           # FASE 2: Lineamientos y Arquitectura Cloud AWS Target
│   ├── 📄 stack-tecnologico.md               # Matriz de tecnologías aprobadas (Java 21, Spring Boot 3, Aurora, MSK)
│   └── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo Spring Boot en AWS
│
├── 📁 03_plantillas/                         # FASE 3: Contratos y Estándares de Salida
│   ├── 📄 plantilla-unificada-docs-as-code.md # Estándar unificado de 5 Secciones con YAML (Para Raúl / Carlos)
│   ├── 📄 template-input-brief-avanzado.md   # Formato de levantamiento para analistas funcionales
│   └── 📄 plantilla-entregable-10-secciones.md # Estándar de salida detallado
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
└── 📁 06_docs/                               # FASE 6: Documentación del Framework y Reportes
    ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
    └── 🌐 presentacion-gerencial-framework-hu-lean.html # Dashboard Ejecutivo interactivo
```

---

## ⚙️ 3. Reglas de Ejecución para la IA al Generar una Historia

Cuando se solicite procesar un nuevo requerimiento:

1. **Paso 1 (Ingesta):** Lee el archivo borrador en `04_borradores/<codigo_historia>/<codigo_historia>-input.md` e inspecciona los archivos en `04_borradores/<codigo_historia>/assets/`.
2. **Paso 2 (Cruce Semántico en `01_glosario/`):** Consulta `01_glosario/dominios/<dominio>.md` (ej: `site.md`) para validar las reglas de negocio (`RN-SIT-XXX`) y mensajes oficiales (`MSG-XXX`).
3. **Paso 3 (Alineación Técnica en `02_contexto/`):** Consulta `02_contexto/stack-tecnologico.md` y `02_contexto/target-springboot-aws-to-be.md` para inferir endpoints OpenAPI, DTOs camelCase, PostgreSQL DDL y eventos Kafka.
4. **Paso 4 (Selección de Plantilla en `03_plantillas/`):** Utiliza `03_plantillas/plantilla-unificada-docs-as-code.md` para el entregable ejecutivo y las plantillas detalladas para el desglose funcional/técnico.
5. **Paso 5 (Generación en `05_historias/`):** Genera la suite de entregables dentro de `05_historias/<codigo_historia>/`:
   - `05_historias/<codigo>/<codigo>.md`: Entregable unificado de 5 secciones con YAML.
   - `05_historias/<codigo>/<codigo>-funcional.md` y `.html`: Especificación funcional y visor interactivo.
   - `05_historias/<codigo>/<codigo>-tecnica.md` y `.html`: Especificación técnica con diagrama de secuencia E2E y visor interactivo.
   - Copia las evidencias visuales a `05_historias/<codigo>/assets/`.
6. **Paso 6 (Diagramas Nativos en Mermaid):** Todo diagrama debe estar embebido directamente en sintaxis Mermaid nativa (`flowchart`, `sequenceDiagram`, `erDiagram`). No usar herramientas externas ni crear subcarpetas `diagramas/`.
