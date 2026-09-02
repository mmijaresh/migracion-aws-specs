# 📚 HU-Factory: Hub Lean de Especificación y Generación de Historias de Usuario (Docs-as-Code)

Bienvenido al repositorio central de requerimientos y generación de Historias de Usuario para el proyecto de migración a la nube de **Amazon Web Services (AWS)**.

Este ecosistema implementa la filosofía **Docs-as-Code** y principios **Lean Software Engineering**, combinando contratos de entrada ligeros, una fuente central de verdad (glosario corporativo y arquitectura objetivo) y un motor de inferencia semántica potenciado por **Google Antigravity (IA)** para generar especificaciones funcionales y técnicas separadas, rigurosas y listas para desarrollo.

---

## 🏛️ Arquitectura del Hub Lean

```mermaid
flowchart TD
    subgraph S1["1. Gobernanza & Fuente de Verdad"]
        Glosario["📁 glosario/\n- terminos-generales.md (Siglas)\n- dominios/site.md (RN-SIT y MSG)"]
        Contexto["📁 contexto/\n- target-springboot-aws-to-be.md\n"]
    end

    subgraph S2["2. Buzón de Ingesta Ligera (Analistas / PO)"]
        Brief["📁 borradores/<codigo_historia>/\n- <codigo>-input.md (Brief conciso)\n- assets/ (Capturas y mockups del caso)"]
    end

    subgraph S3["3. Motor de Inferencia y Transformación IA"]
        Skill["🤖 Antigravity AI Engine\nSkill: generar-historia-usuario\n- Cruce Semántico Poka-Yoke (Cero Alucinación)\n- Inferencia de Contratos REST, DTOs y DDL\n- Generación de Diagramas Mermaid Nativos"]
    end

    subgraph S4["4. Entregables Oficiales (Docs-as-Code)"]
        subgraph Entregables["📁 historias/<codigo_historia>/"]
            HUF["📋 <codigo>-funcional.md y .html\n- Declaración y Matriz de Formulario\n- Flujo Operativo en Mermaid\n- Criterios Gherkin BDD para QA"]
            HUT["⚙️ <codigo>-tecnica.md y .html\n- Alcance General y Conexión Legado\n- Tabla Errores Actuator y Narrativa Paso a Paso\n- Parámetros In/Out, Payloads y Mapeos AWS\n- Modelo PostgreSQL y Secuencia Mermaid"]
            AssetsOut["🖼️ assets/ (Evidencias locales)"]
        end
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
├── 📁 glosario/                           # Gobernanza de Negocio y Reglas
│   ├── 📄 terminos-generales.md           # Siglas y Nomenclatura transversal
│   └── 📁 dominios/                       # Reglas por Dominio de Negocio
│       └── 📄 site.md                     # Dominio Site (Reglas RN-SIT y Mensajes)
│
├── 📁 contexto/                           # Arquitectura Técnica y Stack Cloud AWS
│   ├── 📄 stack-tecnologico.md            # Matriz oficial del stack (Java 21, Angular 17, Aurora, MSK)
│   └── 📄 target-springboot-aws-to-be.md  # Arquetipo y convenciones de microservicios Spring Boot 3
│
├── 📁 plantillas/    # Contratos y formatos de entrada
│   ├── 📄 template-input-brief-avanzado.md # Plantilla de levantamiento exhaustivo
│   └── 📄 plantilla-entregable-10-secciones.md # Estándar de salida corporativo
│
├── 📁 borradores/                     # BUZÓN DE ENTRADA (Inputs por caso)
│   └── 📁 HU-PO-001/
│       ├── 📄 HU-PO-001-input.md         # Requerimiento entregado por el funcional
│       └── 📁 assets/                    # Evidencias y capturas exclusivas del caso
│
├── 📁 historias/            # ENTREGABLES GENERADOS (100% Mermaid)
│   └── 📁 HU-PO-001/
│       ├── 📁 assets/                    # Capturas locales de la historia
│       ├── 📄 HU-PO-001-funcional.md     # HU Funcional Markdown
│       ├── 🌐 HU-PO-001-funcional.html   # Visor HTML Funcional
│       ├── 📄 HU-PO-001-tecnica.md       # HU Técnica Markdown
│       └── 🌐 HU-PO-001-tecnica.html     # Visor HTML Técnico
│
├── 📁 docs/                              # Documentación del Framework y Presentaciones
│   ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
│   └── 🌐 presentacion-gerencial-framework-hu-lean.html # Presentación Ejecutiva para Gerencia
│
├── 📄 _LEEME_IA.md                       # Protocolo universal de la IA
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
    Lead->>Repo: Guarda en borradores/ y 02_assets_capturas/
    Lead->>IA: Ejecuta Skill generar-historia-usuario
    IA->>Repo: Cruza con glosario-global.md y genera US oficial
    Lead->>Repo: Commit & Push a Bitbucket
    Lead->>Funcional: Comparte entregable final listo para Jira/Confluence
```

### 🔹 Fase 1: Operación Centralizada (Actual)
1. Los analistas completan la ficha `plantillas/template-input-brief.md`.
2. Las evidencias y capturas de pantallas actuales se depositan en `02_assets_capturas/`.
3. El arquitecto / orquestador ejecuta la Skill en **Antigravity**.
4. La historia final se valida y se versiona en `historias/`.

### 🔹 Fase 2: Autoservicio Distribuido (Futuro Próximo)
1. Cada analista clona este repositorio en su estación de trabajo con **Antigravity IDE**.
2. La Skill `.gemini/skills/generar-historia-usuario/` es detectada de forma automática por el agente local.
3. El analista escribe en su chat:
   > `Genera la historia de usuario para borradores/US-XXX.md`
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
- **Single Source of Truth:** Ningún analista inventa reglas ni mensajes; se indexan desde `glosario/glosario-global.md`.
- **Gobernanza Git (CODEOWNERS):** El glosario y las skills están protegidos bajo revisión obligatoria del equipo de arquitectura.

---

## 🚀 Conexión con Bitbucket

Para sincronizar este repositorio local con Bitbucket:

```bash
git remote add origin <URL_DE_TU_REPOSITORIO_BITBUCKET>
git branch -M main
git push -u origin main
```
