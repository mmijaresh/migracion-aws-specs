# 🏛️ Documento de Arquitectura y Diseño del Sistema: HU-Factory
## Fábrica Automatizada de Historias de Usuario con IA (Docs-as-Code)

---

## 1. Resumen Ejecutivo y Planteamiento del Problema

En el contexto de la migración de 3 plataformas legacy hacia una nueva arquitectura en la nube de **Amazon Web Services (AWS)**, el equipo de ingeniería y arquitectura identificó la necesidad de acelerar, estandarizar y blindar la calidad de los requerimientos funcionales.

### Desafíos Identificados
1. **Dispersión y Heterogeneidad Funcional:** Documentos de entrada con diferentes formatos, omisión frecuente de validaciones, flujos de error y dependencias.
2. **Brecha de Criterios de Aceptación:** Historias redactadas sin rigor para QA/Testing automatizado (ausencia del estándar BDD / Gherkin).
3. **Ambigüedad en Mensajería y Reglas de Negocio:** Variaciones en los textos de mensajes de error/éxito y contradicciones en reglas entre diferentes analistas.
4. **Restricción Inicial de Acceso a IA:** Los analistas funcionales operan inicialmente sin licencias directas de IA, utilizando herramientas cotidianas (Teams/SharePoint/Markdown básico).

### Solución Diseñada
Se implementó **HU-Factory**, un ecosistema desacoplado basado en la filosofía **Docs-as-Code (Documentación como Código)**, apoyado en un motor de transformación semántica potenciado por **Google Antigravity (IA)**, que convierte fichas de levantamiento concisas en especificaciones completas de 10 secciones con diagramas Mermaid nativos y cobertura de pruebas Gherkin.

---

## 2. Principios de Diseño y Arquitectura

```mermaid
flowchart TD
    subgraph P1["1. Single Source of Truth"]
        Glosario["00_glosario/glosario-global.md\n(RNs, MSGs, Siglas, Endpoints)"]
    end

    subgraph P2["2. Contrato de Entrada Ligero"]
        Input["01_borradores/US-XXX.md\n(Input Brief estructurado)"]
        Assets["02_assets_capturas/\n(Pantallas Legacy / Mockups)"]
    end

    subgraph P3["3. Motor de Inferencia IA"]
        Skill["Skill Antigravity\ngenerar-historia-usuario"]
    end

    subgraph P4["4. Entregable Estandarizado"]
        Output["03_historias_generadas/US-XXX.md\n(10 Secciones + Mermaid + Gherkin)"]
    end

    P1 --> Skill
    P2 --> Skill
    Skill --> Output
```

1. **Fuente Única de Verdad (Single Source of Truth):** Todas las Reglas de Negocio (`RN-XXX`) y Mensajes del Sistema (`MSG-XXX`) residen en un catálogo centralizado y versionado.
2. **Eficiencia Extrema de Tokens (Zero-Bloat):**
   - Las imágenes de referencia se tratan mediante rutas locales (`./02_assets_capturas/`) consumiendo solo **~5 tokens de ruta**, inspeccionándose únicamente en la corrida atómica de generación.
   - El contexto de la IA no arrastra historiales previos ni escanea historias ajenas.
3. **Determinismo y Rigor Funcional:** La IA no inventa reglas; las consulta del catálogo global y las enlaza estrictamente.
4. **Portabilidad Total:** El sistema es independiente de herramientas propietarias pesadas: funciona sobre Git, Markdown estándar y herramientas de visualización comunes (GitHub, Bitbucket, Confluence, VS Code).

---

## 3. Modelo Operativo y Fases de Adopción

El sistema está diseñado para transicionar de forma transparente entre dos fases operativas:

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
    IA->>Repo: Consulta glosario-global.md
    IA->>Repo: Escribe entregable final en 03_historias_generadas/
    Lead->>Repo: Commit & Push a Bitbucket
    Lead->>Funcional: Comparte historia oficial para aprobación / Jira
```

### Fase 1: Operación Centralizada (Actual)
- Los analistas funcionales redactan en la plantilla `template-input-brief.md` o envían notas en Teams.
- El arquitecto/orquestador centraliza las corridas en **Antigravity**.
- Garantiza **calidad del 100% y gobernanza estricta** antes de que el equipo domine el estándar.

### Fase 2: Autoservicio Distribuido (Futuro Próximo)
- Cada analista recibe su cliente de **Antigravity IDE**.
- Como la Skill está embebida en `.gemini/skills/` dentro del repositorio Git, el IDE del analista la reconoce **automáticamente**.
- El analista ejecuta la generación de forma autónoma desde su máquina con un solo comando.

---

## 4. Estructura del Repositorio y Componentes

```text
migracion-aws-specs/
│
├── 📁 .gemini/skills/                     # Skills portables de Antigravity
│   └── 📁 generar-historia-usuario/
│       └── 📄 SKILL.md                   # Definición e instrucciones del agente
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
├── 📁 docs/                              # Documentación de arquitectura del sistema
│   └── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md
│
├── 📄 .gitignore
└── 📄 README.md
```

---

## 5. Anatomía del Entregable Final (10 Secciones Oficiales)

Cada historia generada por la Skill cumple estrictamente con el siguiente estándar:

```mermaid
classDiagram
    class HistoriaDeUsuario {
        +1. Declaracion (Como / Quiero / Para)
        +2. Descripcion (Necesidad + Solucion Funcional)
        +3. Consideraciones (Reglas RN Oficiales + Limites)
        +4. Consideraciones Tecnicas (APIs / BD / Eventos)
        +5. Dependencias (US / Servicios / Bloqueantes)
        +6. Diagramas (Flujo Mermaid + Captura Legacy As-Is)
        +7. Prototipos (Estados visuales To-Be)
        +8. Posibles Escenarios (Happy Path / Alternativo / Error)
        +9. Criterios de Aceptacion (Gherkin BDD: Dado/Cuando/Entonces)
        +10. Referencias (Figma / Jira / Requerimientos)
    }
```

| Sección | Descripción del Contenido Generado |
| :--- | :--- |
| **1. Declaración** | Fórmula estándar: *Como [Rol] Quiero [Acción] Para [Beneficio]*. |
| **2. Descripción del Requerimiento** | Detalle de la necesidad y desglose de acciones, visualización y validaciones. |
| **3. Consideraciones** | Reglas de negocio catalogadas (`RN-XXX`) expandidas con su texto oficial. |
| **4. Consideraciones Técnicas** | Mapeo de microservicios, métodos REST/gRPC, tablas y eventos Kafka. |
| **5. Dependencias** | Clasificación de prerrequisitos, sistemas externos y bloqueantes. |
| **6. Diagramas y Flujos** | **Diagrama de flujo funcional nativo en Mermaid** y referencia visual del sistema actual. |
| **7. Prototipos** | Detalle de estados visuales (inicial, loading, error, éxito, modales). |
| **8. Posibles Escenarios** | Modelado formal de Escenario 01 (Principal), Escenario 02 (Alternativo/Cancelación) y Escenario 03 (Error). |
| **9. Criterios de Aceptación** | **Especificación formal en sintaxis Gherkin (`Dado / Cuando / Entonces`)** con validación de mensajes `MSG-XXX`. |
| **10. Referencias** | Trazabilidad con Figma, tickets Jira y servicios backend. |

---

## 6. Mecanismos de Seguridad y Gobernanza Git

Para la integración con Bitbucket / Git corporativo:

```ini
# Política recomendada de CODEOWNERS en el repositorio:
# Solo Arquitectura / Tech Leads pueden modificar la gobernanza:
00_glosario/**                      @arquitectos-lideres
.gemini/skills/**                   @arquitectos-lideres
01_plantillas_para_funcionales/**   @arquitectos-lideres

# Los equipos funcionales operan en carpetas de trabajo:
01_borradores/**                    @equipo-funcional
02_assets_capturas/**               @equipo-funcional
03_historias_generadas/**           @equipo-funcional
```

---

## 7. Conclusión y Beneficios para el Proyecto de Migración

1. **Aceleración:** Reduce el tiempo de redacción y refinamiento de una Historia de Usuario de **~2-3 horas a menos de 5 minutos**.
2. **Calidad de Pruebas (QA):** Al entregar criterios de aceptación en Gherkin nativo, los equipos de QA pueden automatizar pruebas funcionales y de regresión de inmediato.
3. **Alineación con Arquitectura AWS:** Cada historia cuenta con un casillero técnico explícito para microservicios y tópicos de mensajería asíncrona.
4. **Cero Dependencia de Proveedores Cerrados:** Todo el conocimiento reside en Markdown plano bajo control de versiones Git.
