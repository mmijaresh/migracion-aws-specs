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

> Actualización importante: Este documento ha sido actualizado para reflejar la incorporación de tres artefactos solicitados en el PR de cierre: (1) los 12 lineamientos CoE (ubicados en `02_contexto/lineamientos_coe/`), (2) la matriz CSV de procesos y operaciones `02_contexto/matriz_procesos_operaciones.csv` y (3) el script de validación `scripts/validate_hus.py`. Además, el dashboard/visor gerencial está disponible en `06_docs/presentacion-gerencial-framework-hu-lean.html` y se ha referenciado aquí para alinear la documentación arquitectónica con esos componentes.

---

## 2. Principios de Diseño y Arquitectura Lean

```mermaid
flowchart TD
    subgraph P1["1. Single Source of Truth"]
        Glosario["01_glosario/\n- terminos-generales.md (Siglas)\n- dominios/site.md (Reglas RN-SIT & MSG)"]
        Contexto["02_contexto/target-springboot-aws-to-be.md\n(Estándar Técnico Cloud AWS)"]
    end

    subgraph P2["2. Contrato de Entrada Ligero (Encapsulado)"]
        Input["04_borradores/<codigo_historia>/\n- <codigo>-input.md (Brief funcional)\n- assets/ (Capturas y mockups locales)"]
    end

    subgraph P3["3. Motor de Inferencia IA (Hub Lean)"]
        Skill["Skill Antigravity\ngenerar-historia-usuario\n- Cruce semántico sin alucinación\n- Deducción de contratos OpenAPI y PostgreSQL\n- Generación Mermaid Nativa"]
    end

    subgraph P4["4. Doble Entregable Especializado"]
        HUF["📋 <codigo>-funcional.md y .html\n(Negocio, PO, QA, Testing Gherkin)"]
        HUT["⚙️ <codigo>-tecnica.md y .html\n(Backend Spring Boot, Frontend Angular, DevOps)"]
    end

    P1 --> Skill
    P2 --> Skill
    Skill --> HUF
    Skill --> HUT
```

1. **Fuente Única de Verdad (Single Source of Truth):** Todas las Reglas de Negocio (`RN-XXX`) y Mensajes del Sistema (`MSG-XXX`) residen en un catálogo centralizado y versionado.
2. **Encapsulamiento y Cero Contaminación:** Cada requerimiento de entrada se ubica en su propia carpeta `04_borradores/<codigo_historia>/` con sus imágenes correspondientes, eliminando carpetas globales donde las evidencias se mezclan.
3. **Eficiencia Extrema de Tokens (Zero-Bloat):**
   - Las imágenes de referencia se tratan mediante rutas locales consumiendo solo **~5 tokens de ruta**, inspeccionándose únicamente en la corrida atómica de generación.
   - El contexto de la IA no arrastra historiales previos ni escanea historias ajenas.
4. **Doble Especificación Especializada (Separation of Concerns):**
   - **Historia Funcional:** Para el Product Owner, usuarios clave y equipo de QA/Testing (con criterios BDD Gherkin y flujo operativo visual).
   - **Historia Técnica:** Para desarrolladores Backend, Frontend, Arquitectura y DevOps (con contratos REST, narrativa paso a paso, matrices de parámetros, DDL relacional y diagramas de secuencia).
5. **Cero Dependencias Externas (100% Mermaid Nativo):** Todos los diagramas se ejecutan nativamente en el navegador sin dependencias ni herramientas externas pesadas.

---

## 3. Modelo Operativo y Fases de Adopción

El sistema está diseñado para transicionar de forma transparente entre dos fases operativas:

```mermaid
sequenceDiagram
    autonumber
    box "Buzón de Requerimientos"
    actor Funcional as Analista Funcional / PO
    actor Lead as Arquitecto / Orquestador
    participant IA as Antigravity AI Engine
    end
    box "Repositorio Git (Docs-as-Code)"
    participant Repo as Repositorio Central Git
    end

    Funcional->>Repo: Deposita carpeta en 04_borradores/<codigo>/ (Input + Assets)
    Lead->>IA: Ejecuta Skill generar-historia-usuario
    IA->>Repo: Consulta glosario-global.md y target-springboot-aws-to-be.md
    IA->>Repo: Genera entregable funcional y técnico en 05_historias/<codigo>/
    Lead->>Repo: Commit & Push
    Lead->>Funcional: Comparte visores HTML interactivos para aprobación / Jira
```

### Fase 1: Operación Centralizada (Actual)
- Los analistas funcionales redactan en la plantilla concisa y depositan su carpeta en `04_borradores/<codigo>/`.
- El arquitecto o lead centraliza las corridas en **Antigravity**.
- Garantiza **calidad del 100%, apego estricto a las reglas de negocio y contratos técnicos impecables** antes de que el equipo domine el estándar.

### Fase 2: Autoservicio Distribuido (Futuro Próximo)
- Cada analista y desarrollador cuenta con su entorno de desarrollo con **Antigravity**.
- Como la Skill está embebida en `.gemini/skills/` dentro del repositorio Git, el entorno la reconoce **automáticamente**.
- El analista o desarrollador ejecuta la generación de forma autónoma desde su máquina con un solo comando.

---

## 4. Estructura del Repositorio y Componentes

```text
migracion-aws-specs/
│
├── 📁 .gemini/skills/                     # Skills portables de Antigravity
│   └── 📁 generar-historia-usuario/
│       └── 📄 SKILL.md                   # Definición e instrucciones del agente
│
├── 📁 01_glosario/                           # Gobernanza de Negocio y Reglas
│   ├── 📄 terminos-generales.md           # Siglas y Nomenclatura transversal
│   └── 📁 dominios/                       # Reglas de Negocio agrupadas por Dominio
│       └── 📄 site.md                     # Dominio Site (Reglas RN-SIT-XXX y Mensajes MSG-XXX)
│
└── 📁 02_contexto/              # Arquitectura Base, Sistemas Legados y Gobernanza
│   ├── 📄 target-springboot-aws-to-be.md # Estándar tecnológico AWS / Spring Boot 3
│   ├── 📄 legacy-sites-inventory-as-is.md # Contexto del sistema origen a migrar
│   ├── 📄 template-sistema-legacy-as-is.md # Plantilla para nuevos legados
│   ├── 📄 template-sistema-target-to-be.md # Plantilla para arquitecturas destino
│   ├── 📄 matriz_procesos_operaciones.csv # Matriz CSV de procesos y operaciones (referencia para componentes y alcances)
│   └── 📁 lineamientos_coe/     # 12 lineamientos CoE (documentación de gobernanza por área)
│       ├── CoE Analitica.md
│       ├── CoE Arquitectura.md
│       ├── CoE FinOps.md
│       ├── CoE Observabilidad.md
│       ├── CoE Seguridad.md
│       ├── DevOps.md
│       ├── FastData.md
│       ├── FrontEnd.md
│       ├── Gobierno API.md
│       ├── Integracion.md
│       ├── Lineamiento DevSecOps.md
│       └── mobile.md
│
├── 📁 03_plantillas/    # Contratos y formatos de entrada
│   ├── 📄 template-input-brief-avanzado.md # Plantilla de levantamiento exhaustiva
│   └── 📄 plantilla-entregable-10-secciones.md # Estándar de salida corporativo
│
├── 📁 04_borradores/                     # BUZÓN DE ENTRADA (Inputs por caso)
│   └── 📁 HU-PO-001/
│       ├── 📄 HU-PO-001-input.md         # Requerimiento entregado por el funcional
│       └── 📁 assets/                    # Evidencias y capturas exclusivas del caso
│
├── 📁 05_historias/            # ENTREGABLES OFICIALES GENERADOS
│   └── 📁 HU-PO-001/
│       ├── 📁 assets/                    # Capturas locales de la historia
│       ├── 📄 HU-PO-001-funcional.md     # HU Funcional Markdown
│       ├── 🌐 HU-PO-001-funcional.html   # Visor HTML Funcional
│       ├── 📄 HU-PO-001-tecnica.md       # HU Técnica Markdown
│       └── 🌐 HU-PO-001-tecnica.html     # Visor HTML Técnico
│
├── 📁 06_docs/                              # Documentación del Framework y Presentaciones
│   ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
│   └── 🌐 presentacion-gerencial-framework-hu-lean.html # Presentación Ejecutiva / Dashboard Gerencial
├── 📁 scripts/                             # Scripts de apoyo y validación
│   └── 📄 validate_hus.py                  # Script de validación de HUs (usa la matriz CSV y plantillas)
│
├── 📄 AGENTS.md                       # Protocolo universal de la IA
└── 📄 README.md                          # Guía principal del repositorio
```

---

## 5. Anatomía de los Entregables Finales

### 5.1 Entregable Funcional (10 Secciones)
1. **Encabezado y Metadatos:** Código, Épica, Módulo, Prioridad, Story Points estimados.
2. **Declaración de la Historia:** Formato estándar `Como / Quiero / Para`.
3. **Solución Propuesta y Alcance Funcional:** Descripción de comportamiento esperado y exclusiones.
4. **Matriz de Campos de Interfaz / Formulario:** Nombre, Tipo de control, Estado, Obligatorio, Validaciones.
5. **Reglas de Negocio Aplicables:** Expansión exhaustiva de códigos `RN-XXX`.
6. **Catálogo de Mensajes del Sistema:** Textos oficiales de éxito y error `MSG-XXX`.
7. **Evidencias Visuales y Capturas:** Pantallas del sistema actual o mockups To-Be.
8. **Diagrama de Flujo Operativo:** Diagrama interactivo en Mermaid nativo con controles de zoom.
9. **Criterios de Aceptación (Gherkin / BDD):** Escenarios `Dado / Cuando / Entonces` listos para QA.
10. **Criterios de Listo (DoR / DoD Funcional):** Checklists de validación previa y cierre.

### 5.2 Entregable Técnico (11 Secciones)
1. **Alcance General:** Conciso y delimitado al servicio a construir (sin componentes ajenos).
2. **Datos de Legado e Infraestructura:** URLs de brokers Kafka MSK, tópicos, bases de datos y buckets S3.
3. **Tabla de Errores de Conectividad y Salud:** `/actuator/health`, `code` y `message` ante fallos de conexión.
4. **Narrativa Técnica del Proceso:** Flujo paso a paso con premisas `{Servicio}: code--> {code}:message->{message}` y condicionales explícitos Si/Sino/Error.
5. **Matriz de Endpoints y Parámetros de Entrada (Request):** Cabeceras, query/path params y multipart.
6. **Matriz de Parámetros de Salida (Response):** 200, 201 y errores con tipado estricto.
7. **Payloads JSON y Respuestas de Error:** Estructuras JSON formales con códigos `MSG-ERR-XXX`.
8. **Matriz de Mapeo y Sincronización:** Mapeo hacia PostgreSQL, S3 y eventos Kafka (`CloudEvents`).
9. **Modelo de Datos y Persistencia:** Diagrama ERD relacional y DDL PostgreSQL.
10. **Diagrama de Secuencia:** Flujo E2E reactivo en Mermaid nativo.
11. **Quality Gates Técnicos:** Definition of Ready (DoR) y Definition of Done (DoD).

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
01_glosario/**                      @arquitectos-lideres
.gemini/skills/**                   @arquitectos-lideres
03_plantillas/**   @arquitectos-lideres

# Los equipos funcionales operan en carpetas de trabajo:
04_borradores/**                    @equipo-funcional
02_assets_capturas/**               @equipo-funcional
05_historias/**           @equipo-funcional
```

---

---

## 7. Conclusión y Beneficios para el Proyecto de Migración

1. **Aceleración:** Reduce el tiempo de redacción y refinamiento de una Historia de Usuario de **~2-3 horas a menos de 5 minutos**.
2. **Calidad de Pruebas (QA):** Al entregar criterios de aceptación en Gherkin nativo, los equipos de QA pueden automatizar pruebas funcionales y de regresión de inmediato.
3. **Alineación con Arquitectura AWS:** Cada historia cuenta con un casillero técnico explícito para microservicios y tópicos de mensajería asíncrona.
4. **Cero Dependencia de Proveedores Cerrados:** Todo el conocimiento reside en Markdown plano bajo control de versiones Git.
