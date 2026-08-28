# 📚 HU-Factory: Fábrica Automatizada de Historias de Usuario (Docs-as-Code)

Bienvenido al repositorio central de requerimientos y generación de Historias de Usuario para el proyecto de migración a la nube de **Amazon Web Services (AWS)**.

Este ecosistema implementa la filosofía **Docs-as-Code**, combinando plantillas estandarizadas, un catálogo único de reglas/mensajes y un motor de inferencia semántica potenciado por **Google Antigravity (IA)** para generar especificaciones funcionales y técnicas completas en formato Markdown.

---

## 🏛️ Arquitectura del Sistema

```mermaid
flowchart TD
    subgraph S1["1. Fuente de Verdad Centralizada"]
        Glosario["📁 00_glosario/glosario-global.md\n- Reglas de Negocio (RN-XXX)\n- Catálogo de Mensajes (MSG-XXX)\n- Siglas y Nomenclatura"]
    end

    subgraph S2["2. Ingesta Ligera (Funcionales)"]
        Brief["📁 01_borradores/US-XXX.md\n(Formulario Input Breve)"]
        Assets["📁 02_assets_capturas/\n(Capturas Legacy / Mockups)"]
    end

    subgraph S3["3. Motor de Inferencia IA"]
        Skill["🤖 Antigravity AI Engine\nSkill: generar-historia-usuario\n- Enriquecimiento Semántico\n- Inspección Visual Eficiente\n- Generador de Flujos Mermaid"]
    end

    subgraph S4["4. Entregables Oficiales (Docs-as-Code)"]
        HU["📁 03_historias_generadas/US-XXX.md\n- 10 Secciones Oficiales\n- Criterios Gherkin (BDD)\n- Diagramas de Flujo Nativos"]
    end

    S1 --> Skill
    S2 --> Skill
    Skill --> S4
```

---

## 📁 Estructura del Repositorio

```text
migracion-aws-specs/
│
├── 📁 .gemini/skills/                     # Skills portables de Antigravity
│   └── 📁 generar-historia-usuario/
│       └── 📄 SKILL.md                   # Definición e instrucciones de la Skill
│
├── 📁 00_glosario/                       # Gobernanza de Negocio y Arquitectura
│   └── 📄 glosario-global.md             # Catálogo de RN, MSG, Siglas y Endpoints
│
├── 📁 01_plantillas_para_funcionales/    # Contratos y formatos
│   ├── 📄 template-input-brief.md        # Plantilla ligera de levantamiento
│   └── 📄 plantilla-entregable-10-secciones.md # Estándar de salida
│
├── 📁 01_borradores/                     # Inputs recibidos pendientes de procesar
│   └── 📄 US-001-baja-sitio.md
│
├── 📁 02_assets_capturas/                # Evidencias visuales (Legacy y To-Be)
│   └── 🖼️ legacy_baja_pantalla.png
│
├── 📁 03_historias_generadas/            # Historias oficiales generadas (10 secciones)
│   └── 📄 US-001-baja-sitio.md
│
├── 📁 docs/                              # Documentación técnica y de arquitectura
│   └── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md
│
├── 📄 .gitignore                         # Filtros de SO, temporales e IDEs
└── 📄 README.md                          # Guía principal del repositorio
```

---

## 🔄 Modelo Operativo en 2 Fases

```mermaid
sequenceDiagram
    autonumber
    box "Fase 1: Operación Centralizada (Hoy)"
    actor Funcional as Analista Funcional (Teams)
    actor Lead as Arquitecto / Orquestador
    participant IA as Antigravity AI Engine
    end
    box "Repositorio de Especificaciones"
    participant Repo as Bitbucket / Git Repo
    end

    Funcional->>Lead: Envía borrador estructurado + capturas (Teams/SharePoint)
    Lead->>Repo: Guarda en 01_borradores/ y 02_assets_capturas/
    Lead->>IA: Ejecuta Skill generar-historia-usuario
    IA->>Repo: Cruza con glosario-global.md y genera US oficial
    Lead->>Repo: Commit & Push a Bitbucket
    Lead->>Funcional: Comparte entregable final listo para Jira/Confluence
```

### 🔹 Fase 1: Operación Centralizada (Actual)
1. Los analistas completan la ficha `01_plantillas_para_funcionales/template-input-brief.md`.
2. Las evidencias y capturas de pantallas actuales se depositan en `02_assets_capturas/`.
3. El arquitecto / orquestador ejecuta la Skill en **Antigravity**.
4. La historia final se valida y se versiona en `03_historias_generadas/`.

### 🔹 Fase 2: Autoservicio Distribuido (Futuro Próximo)
1. Cada analista clona este repositorio en su estación de trabajo con **Antigravity IDE**.
2. La Skill `.gemini/skills/generar-historia-usuario/` es detectada de forma automática por el agente local.
3. El analista escribe en su chat:
   > `Genera la historia de usuario para 01_borradores/US-XXX.md`
4. La historia se genera localmente en segundos respetando el glosario global actualizado.

---

## 📋 Estándar Oficial del Entregable (10 Secciones)

Cada historia generada por la Skill cuenta con la siguiente estructura corporativa:

1. **Declaración de la Historia:** Formato estándar *Como / Quiero / Para*.
2. **Descripción del Requerimiento:**
   - 2.1 Detalle de la necesidad (contexto, problema y objetivo).
   - 2.2 Solución funcional (comportamiento, acciones, datos a visualizar, estados).
3. **Consideraciones:** Expansión determinista de las Reglas de Negocio (`RN-XXX`) catalogadas.
4. **Consideraciones Técnicas:** Microservicios, endpoints REST/gRPC, tablas y tópicos Kafka/EventBridge.
5. **Dependencias:** Clasificación en Historias, APIs, configuraciones y bloqueantes.
6. **Diagramas, Flujos y/o Mockups:**
   - 6.1 Diagrama de flujo funcional nativo en **Mermaid**.
   - 6.2 Referencia visual del sistema legado (`As-Is`).
7. **Prototipos:** Detalle de estados de interfaz (`To-Be`).
8. **Posibles Escenarios:** Escenario 01 (Happy Path), Escenario 02 (Alternativo/Cancelación) y Escenario 03 (Validación/Error).
9. **Criterios de Aceptación:** Especificación formal en **Gherkin BDD (`Dado / Cuando / Entonces`)** con validación de mensajes `MSG-XXX`.
10. **Referencias:** Trazabilidad con Figma, Jira y requerimientos origen.

---

## ⚡ Estrategias de Optimización y Gobernanza

- **Consumo Mínimo de Tokens:** Las imágenes se referencian como cadenas de ruta (`~5 tokens`), realizándose inspección visual únicamente en corridas aisladas.
- **Single Source of Truth:** Ningún analista inventa reglas ni mensajes; se indexan desde `00_glosario/glosario-global.md`.
- **Gobernanza Git (CODEOWNERS):** El glosario y las skills están protegidos bajo revisión obligatoria del equipo de arquitectura.

---

## 🚀 Conexión con Bitbucket

Para sincronizar este repositorio local con Bitbucket:

```bash
git remote add origin <URL_DE_TU_REPOSITORIO_BITBUCKET>
git branch -M main
git push -u origin main
```
