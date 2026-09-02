# 🤖 Instrucciones Maestras del Repositorio (Docs-as-Code & IA)

> **Propósito:** Este archivo actúa como el punto de entrada universal y orquestador semántico para cualquier agente de Inteligencia Artificial (Antigravity, Cursor, Copilot, Claude Desktop) o desarrollador que interactúe con este repositorio de especificaciones.

---

## 🏛️ 1. Contexto del Proyecto de Migración

Estamos ejecutando una migración de **Punto A (Sistemas Legacy As-Is)** hacia un **Punto B (Nueva Arquitectura To-Be en AWS con Arquetipo Spring Boot)**.
- **Punto A (Origen):** Sistemas existentes en producción (*Sites Inventory*, *Plan de Obras*, etc.). Es la fuente de verdad del comportamiento funcional, pantallas actuales, reglas operativas y datos.
- **Punto B (Destino):** 
  - **Frontend:** **Angular 17+** (TypeScript, Reactive Forms, Componentes Modales).
  - **Backend:** **Java 21 / Spring Boot 3.x** (Arquetipo corporativo, REST, Spring Data JPA, Spring Kafka, AWS S3).
  - **Base de Datos:** **Amazon Aurora PostgreSQL**.
  - **Mensajería:** **Amazon MSK (Apache Kafka)**.
  - ⚠️ *Nota estricta: No utilizar Quarkus ni frameworks ajenos a este stack.*

---

## 📁 2. Mapa de Navegación del Repositorio

```text
migracion-aws-specs/
│
├── 📄 _LEEME_IA.md                           # Este archivo: Orquestador semántico para IAs
├── 📄 README.md                              # Documentación general para humanos
│
├── 📁 contexto/                              # Arquitectura Técnica y Stack Cloud AWS
│   ├── 📄 stack-tecnologico.md               # Matriz de tecnologías aprobadas (Java 21, Angular 17, Aurora, MSK)
│   └── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo Spring Boot en AWS
│
├── 📁 glosario/                              # Fuente única de verdad de negocio
│   ├── 📄 terminos-generales.md              # Siglas y Nomenclatura corporativa transversal
│   └── 📁 dominios/                          # Reglas y Mensajes agrupados por Dominio de Negocio
│       └── 📄 site.md                        # Dominio Site: Reglas RN-SIT-XXX y Mensajes MSG-XXX
│
├── 📁 plantillas/                            # Contratos de entrada y salida
│   ├── 📄 plantilla-unificada-docs-as-code.md # Estándar unificado de 5 Secciones con YAML (Para Raúl / Carlos)
│   ├── 📄 template-input-brief-avanzado.md   # Plantilla de levantamiento exhaustiva para funcionales
│   └── 📄 plantilla-entregable-10-secciones.md # Estándar de salida detallado (10 Secciones)
│
├── 📁 borradores/                            # Ingesta de requerimientos funcionales por caso (Inputs)
│   └── 📁 HU-PO-001/                         # Carpeta aislada por caso de uso
│       ├── 📄 HU-PO-001-input.md             # Borrador del requerimiento funcional
│       └── 📁 assets/                        # Capturas y evidencias específicas de este caso
│
├── 📁 historias/                             # Entregables oficiales separados por caso
│   └── 📁 HU-PO-001/                         # Carpeta final de la historia generada
│       ├── 📁 assets/                        # Imágenes y evidencias locales de la historia
│       ├── 📄 HU-PO-001.md                   # Entregable Unificado (5 Secciones + YAML para Raúl)
│       ├── 📄 HU-PO-001-funcional.md         # Historia Funcional Markdown detallada
│       ├── 🌐 HU-PO-001-funcional.html       # Visor HTML Funcional (Mermaid nativo)
│       ├── 📄 HU-PO-001-tecnica.md           # Historia Técnica Markdown detallada
│       └── 🌐 HU-PO-001-tecnica.html         # Visor HTML Técnico (Mermaid nativo)
│
└── 📁 docs/                                  # Documentos de arquitectura y diseño del sistema
    └── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md
```

---

## ⚙️ 3. Reglas de Ejecución para la IA al Generar una Historia de Usuario

Cuando se te solicite procesar o generar una Historia de Usuario a partir de un borrador en `borradores/`:

1. **Lectura de Entrada:** Lee el archivo borrador indicado dentro de su carpeta `borradores/<codigo_historia>/` e inspecciona cualquier captura de pantalla o imagen que venga embebida o en `borradores/<codigo_historia>/assets/`.
2. **Cruce Semántico por Dominio:** Consulta el archivo del dominio correspondiente en `glosario/dominios/<dominio>.md` (ej: `glosario/dominios/site.md` para el dominio **Site**) para validar y expandir formalmente cada regla de negocio (`RN-SIT-XXX`) y mensaje del sistema (`MSG-XXX`), y `glosario/terminos-generales.md` para siglas transversales.
3. **Mapeo al Arquetipo Spring Boot:** Aplica los lineamientos de `contexto/target-springboot-aws-to-be.md` para inferir los contratos REST (`GET`, `POST`), DTOs en `camelCase`, anotaciones de validación `jakarta.validation`, modelo relacional PostgreSQL y eventos Kafka.
4. **Generación de Entregables Separados:**
   - **Historia Funcional (`<codigo>-funcional.md` y `.html`):**
     - ⚠️ **REGLA ESTRICTA DE FRONTERA:** La HU Funcional NUNCA debe incluir ni tomar en consideración entidades de base de datos (entities, tablas, columnas, DDL, JPA, etc.), ya que ese contexto técnico aún no existe para el analista. Se construye ÚNICA y EXCLUSIVAMENTE a partir de la información que entrega el funcional en `borradores/<codigo>/`: campos de interfaz/formulario, comportamiento visual, reglas de negocio (`RN-XXX`), mensajes de cara al usuario (`MSG-XXX`), flujo operativo en Mermaid nativo y criterios de aceptación Gherkin BDD para QA.
   - **Historia Técnica (`<codigo>-tecnica.md` y `.html`):**
     - Aquí es donde SÍ se diseñan y toman como referencia las entidades de base de datos (`entities`), el modelo relacional (ERD y DDL en PostgreSQL), contratos REST, alcance general conciso, datos de legado/MSK, tabla `/actuator/health`, narrativa paso a paso con formato `{Servicio}: code--> {code}:message->{message}`, matrices de parámetros In/Out, payloads JSON y mapeos transaccionales a S3/Kafka.
   - **Diagramas en Mermaid Nativo:** Todos los diagramas (Flujo Operativo en la HU Funcional, Diagrama de Secuencia y Modelo ERD en la HU Técnica) se generan embebidos en Mermaid nativo directamente dentro de los documentos (`.md` y `.html`). No generar carpetas externas ni herramientas como Archify para mantener el entorno limpio.
5. **Persistencia Encapsulada por Historia:** Guarda todos los entregables dentro de su propia carpeta: `historias/<codigo_historia>/` (copiando las imágenes del borrador a `historias/<codigo_historia>/assets/`).
