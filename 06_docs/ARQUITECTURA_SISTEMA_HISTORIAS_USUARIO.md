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
    subgraph P1["1. Single Source of Truth (SSOT)"]
        Glosario["01_glosario/\n- terminos-compartidos.md\n- terminos-generales.md\n- dominios/ (fija, mas_despliegue, site, etc.)\n- reglas_negocio/ (globales, fija, site, etc.)"]
        Contexto["02_contexto/\n- flujos/ (17 flujos de procesos nativos)\n- stack-tecnologico.md & target-springboot-aws\n- lineamientos_coe/ (12 guías de arquitectura)\n- matriz_procesos_operaciones.csv"]
    end

    subgraph P2["2. Contrato de Entrada Ligero (Encapsulado)"]
        Input["04_borradores/<codigo_historia>/\n- <codigo>-input.md (Brief funcional + YAML)\n- assets/ (Capturas y mockups locales)"]
    end

    subgraph P3["3. Motor de Inferencia IA (Hub Lean)"]
        Skill["Skill Antigravity\ngenerar-historia-usuario\n- Cruce semántico sin alucinación\n- Deducción de contratos OpenAPI y PostgreSQL DDL\n- Generación Mermaid Nativa Poka-Yoke"]
    end

    subgraph P4["4. Suite de Entregables Especializados"]
        HUU["📄 <codigo>.md (Unificado 5 Secciones + YAML)"]
        HUF["📋 <codigo>-funcional.md y .html\n(Negocio, PO, QA, Testing Gherkin BDD)"]
        HUT["⚙️ <codigo>-tecnica.md y .html\n(Backend Spring Boot 3, Frontend Angular 17+, DevOps)"]
    end

    P1 --> Skill
    P2 --> Skill
    Skill --> HUU
    Skill --> HUF
    Skill --> HUT
```

1. **Fuente Única de Verdad (Single Source of Truth):** Todas las Reglas de Negocio (`RN-XXX`), Mensajes del Sistema (`MSG-XXX`) y Flujos de Procesos de Negocio residen en un catálogo centralizado y versionado en `01_glosario/` y `02_contexto/`.
2. **Encapsulamiento y Cero Contaminación:** Cada requerimiento de entrada se ubica en su propia carpeta `04_borradores/<codigo_historia>/` con sus imágenes correspondientes, eliminando carpetas globales donde las evidencias se mezclan.
3. **Eficiencia Extrema de Tokens (Zero-Bloat):**
   - Las imágenes de referencia se tratan mediante rutas locales consumiendo solo **~5 tokens de ruta**, inspeccionándose únicamente en la corrida atómica de generación.
   - El contexto de la IA no arrastra historiales previos ni escanea historias ajenas; aplica carga selectiva de reglas.
4. **Doble Especificación Especializada (Separation of Concerns):**
   - **Historia Funcional:** Para el Product Owner, usuarios clave y equipo de QA/Testing (con criterios BDD Gherkin y flujo operativo visual sin entidades de BD).
   - **Historia Técnica:** Para desarrolladores Backend, Frontend, Arquitectura y DevOps (con contratos REST, narrativa paso a paso, matrices de parámetros, DDL relacional y diagramas de secuencia).
   - **Entregable Unificado:** Documento ejecutivo de 5 secciones con frontmatter YAML para aprobación formal.
6. **Quality Gate de Validación Funcional y Staging Integratel:** Desacopla la generación técnica de la aprobación final. Toda historia nace con `status: Generated`; tras la validación funcional rigurosa del borrador e historia funcional, la habilidad `sincronizar-historias-funcionales` promueve el estado a `Validado_Funcional` y aprovisiona la historia aislada en `05_historias/_validadas_funcional/` para el revisor de Integratel.
7. **Inmutabilidad Textual y Anclaje a Línea Base (Anti-Drift):** Si una historia ya existe y es corregida tras observaciones puntuales de Integratel, la IA carga la versión previa como Línea Base Oficial Inmutable. Queda prohibida la paráfrasis o reestructuración de secciones no observadas; se aplican exclusivamente ediciones quirúrgicas para garantizar comparativas `diff` limpias en Git, Jira y Confluence.
8. **Cero Dependencias Externas (100% Mermaid Nativo Poka-Yoke):** Todos los diagramas se ejecutan nativamente en el navegador sin dependencias externas, con sintaxis blindada contra errores de parseo léxico.

---

## 3. Modelo Operativo y Fases de Adopción

El sistema opera bajo un flujo de doble validación (Analista Funcional $\rightarrow$ Revisor Integratel) con soporte de re-sincronización incremental:

```mermaid
sequenceDiagram
    autonumber
    box "Roles Funcionales y de Aprobación"
    actor Funcional as Analista Funcional / PO
    actor Integratel as Revisor Integratel
    actor Lead as Arquitecto / Orquestador
    participant IA as Antigravity AI Engine
    end
    box "Repositorio Git (Docs-as-Code)"
    participant Repo as Repositorio Central Git
    end

    Funcional->>Repo: Deposita borrador en 04_borradores/<codigo>/ (Input + Assets)
    Funcional->>IA: Ejecuta Skill generar-historia-usuario (Modo Limpio o Incremental)
    IA->>Repo: Consulta 02_contexto/flujos/ y 01_glosario/ (SSOT)
    IA->>Repo: Genera suite completa en 05_historias/<codigo>/ (status: Generated) (Unificado, Funcional, Técnico + HTMLs)
    Funcional->>Repo: Valida historia funcional vs. borrador
    Funcional->>Repo: Marca borrador como status: Validado_Funcional
    Funcional->>IA: Ejecuta sincronizar-historias-funcionales
    IA->>Repo: Actualiza status: Validado_Funcional y aprovisiona/chanca en 05_historias/_validadas_funcional/<codigo>/
    Funcional->>Repo: Commit, Push & Pull Request
    Lead->>Repo: Merge Pull Request
    Integratel->>Repo: Revisa historia en staging (_validadas_funcional/) o Jira
    alt Si Integratel observa cambios puntuales
        Integratel-->>Funcional: Observación puntual en sección específica
        Funcional->>Repo: Ajusta borrador con nota de observación
        Funcional->>IA: Regenera historia (Anclaje Anti-Drift: modifica solo delta observado)
        Funcional->>Repo: Commit, Push & Pull Request
        Lead->>Repo: Merge Pull Request
    else Si Integratel aprueba
        Funcional->>Repo: Certificación DoR Final / Aprobado para Sprint
        Funcional->>Repo: Commit, Push & Pull Request
        Lead->>Repo: Merge Pull Request
    end
```

### Fase 1: Operación Centralizada (Actual)
- Los analistas funcionales redactan en la plantilla concisa y depositan su carpeta en `04_borradores/<codigo>/`.
- El arquitecto o lead centraliza las corridas en **Antigravity**.
- Garantiza **calidad del 100%, apego estricto a las reglas de negocio y contratos técnicos impecables** antes de que el equipo domine el estándar.

### Fase 2: Autoservicio Distribuido (Futuro Próximo)
- Cada analista y desarrollador cuenta con su entorno de desarrollo con **Antigravity**.
- Como las Skills están embebidas en `.gemini/skills/` dentro del repositorio Git, el entorno las reconoce **automáticamente**.
- El analista o desarrollador ejecuta la generación y sincronización de forma autónoma desde su máquina con comandos en lenguaje natural.

---

## 4. Estructura del Repositorio y Componentes

```text
migracion-aws-specs/
│
├── 📁 .gemini/skills/                        # Habilidades Portables de Antigravity
│   ├── 📁 generar-historia-usuario/          # Generación limpia e incremental con anclaje Anti-Drift
│   ├── 📁 sincronizar-historias-funcionales/ # Quality Gate funcional y aprovisionamiento en Staging
│   ├── 📁 alinear-reglas-negocio/            # Centralización bidireccional SSOT de reglas
│   └── 📁 revisar-advertencias/              # Auditoría automatizada de advertencias
│
├── 📁 01_glosario/                           # FASE 1: Fuente Única de Verdad (SSOT)
│   ├── 📄 terminos-compartidos.md            # Conceptos cross-domain (Itemplan, Baremo, Jerarquía)
│   ├── 📄 terminos-generales.md              # Siglas y Nomenclatura transversal (AWS, SAP, JWT)
│   ├── 📁 dominios/                          # Glosarios por Bounded Context y Roles
│   │   ├── 📄 fija.md                        # Términos del Dominio Fija (PE, PI, Rutas, Sisegos)
│   │   ├── 📄 mas_despliegue.md              # Términos del Dominio +Despliegue (Plan Obra 2.1)
│   │   ├── 📄 pangeaco.md                    # Términos PangeaCo
│   │   ├── 📄 sites_inventory.md             # Términos Sites Inventory (B&S, Desmontaje)
│   │   ├── 📄 ticketera.md                   # Términos de Gestión de Tickets
│   │   └── 📄 usuarios.md                    # Catálogo de Actores, Swimlanes, Roles RBAC y Scopes
│   └── 📁 reglas_negocio/                    # Catálogo Oficial de Reglas de Negocio (RN)
│       ├── 📄 globales.md                    # Reglas transversales (RN-GLO-001..006)
│       ├── 📄 fija.md                        # Reglas Dominio Fija (RN-FIJ-001..020)
│       ├── 📄 mas_despliegue.md              # Reglas +Despliegue (RN-MAS-001..008)
│       ├── 📄 pangeaco.md                    # Reglas PangeaCo (RN-PAN-001..005)
│       └── 📄 sites_inventory.md             # Reglas Sites Inventory (RN-SIT-001..023)
│
├── 📁 02_contexto/                           # FASE 2: Arquitectura Cloud Target y Flujos
│   ├── 📄 stack-tecnologico.md               # Matriz de tecnologías aprobadas (Java 21, Spring Boot 3)
│   ├── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo Spring Boot en AWS
│   ├── 📄 matriz_procesos_operaciones.csv    # Matriz operacional de 144 procesos y subtareas
│   ├── 📁 flujos/                            # Flujos de Procesos Digitalizados (17 diagramas nativos)
│   │   ├── 📁 fija/                          # 10 flujos (PE, PI, Rutas, Sisegos, Emergencias, etc.)
│   │   ├── 📁 mas_despliegue/                # Flujos de Obras y Procesos +Despliegue
│   │   └── 📁 sites_inventory/               # Flujos Desmontaje NR, Reubicación R y B&S
│   └── 📁 lineamientos_coe/                  # 12 lineamientos de gobernanza y arquitectura CoE
│       ├── CoE Analitica.md, CoE Arquitectura.md, CoE FinOps.md, CoE Observabilidad.md
│       ├── CoE Seguridad.md, Lineamiento DevSecOps.md, DevOps.md, FastData.md
│       └── FrontEnd.md, Gobierno API.md, Integracion.md, mobile.md
│
├── 📁 03_plantillas/                         # FASE 3: Contratos y Estándares de Salida
│   ├── 📄 plantilla-unificada-docs-as-code.md # Estándar unificado de 5 Secciones con YAML
│   ├── 📄 template-input-brief-avanzado.md   # Formato de levantamiento para analistas funcionales
│   ├── 📄 plantilla-visor-funcional.html     # Plantilla visor interactivo HTML funcional
│   └── 📄 plantilla-visor-tecnico.html       # Plantilla visor interactivo HTML técnico
│
├── 📁 04_borradores/                         # FASE 4: Ingesta de Requerimientos Funcionales (Inputs)
│   └── 📁 HU-PO-001/                         # Carpeta aislada por caso de uso
│       ├── 📄 HU-PO-001-input.md             # Borrador del requerimiento funcional
│       └── 📁 assets/                        # Capturas y evidencias específicas de este caso
│
├── 📁 05_historias/                          # FASE 5: Entregables Oficiales Generados (Outputs)
│   ├── 📁 _validadas_funcional/              # CARPETA STAGING: Entregables validados listos para Integratel
│   │   └── 📁 HU-PO-001/                     # Subcarpeta aislada por historia validada
│   │       ├── 📄 HU-PO-001-funcional.md     # Especificación funcional validada
│   │       ├── 🌐 HU-PO-001-funcional.html   # Visor interactivo funcional (badge Validado Funcional)
│   │       └── 📁 assets/                    # Evidencias visuales locales
│   │
│   └── 📁 HU-PO-001/                         # Carpeta final de la historia generada (status: Generated / Validado_Funcional)
│       ├── 📁 assets/                        # Capturas locales de la historia
│       ├── 📄 HU-PO-001.md                   # Entregable Unificado (5 Secciones + YAML)
│       ├── 📄 HU-PO-001-funcional.md         # Historia Funcional Markdown detallada
│       ├── 🌐 HU-PO-001-funcional.html       # Visor HTML Funcional (Mermaid nativo)
│       ├── 📄 HU-PO-001-tecnica.md           # Historia Técnica Markdown detallada
│       └── 🌐 HU-PO-001-tecnica.html         # Visor HTML Técnico (Mermaid nativo)
│
├── 📁 06_docs/                               # FASE 6: Documentación del Framework y Reportes
│   ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
│   └── 🌐 presentacion-gerencial-framework-hu-lean.html # Dashboard Ejecutivo interactivo

│
├── 📄 AGENTS.md                              # Protocolo universal de la IA (System Prompt)
└── 📄 README.md                              # Guía principal del repositorio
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
