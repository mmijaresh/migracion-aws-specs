# AGENTS.md -- Protocolo de Contexto y Orquestación para Agentes de IA

> **Propósito:** Este archivo actúa como la **Instrucción de Sistema Local (System Prompt)** para cualquier agente de IA (Google Antigravity, Cursor, GitHub Copilot, Claude Code) que opere sobre este repositorio.  
> **Estándar:** Cumple con las directivas del *Informe de Mejora y Estandarización de Insumos para IA (Docs-as-Code)* y lineamientos de arquitectura empresarial.

---

## 🛑 1. Reglas de Oro e Invariantes para la IA (Poka-Yoke)

Para evitar alucinaciones, contaminación del contexto y desalineación con el backend, toda IA **DEBE** respetar strictly:

1. 🚫 **Cero Código de Presentación en Markdown:** Los archivos `.md` deben generarse en Markdown limpio y puro. No incluir tags HTML (`<div>`, `<span>`, etc.) ni clases de Tailwind CSS en el Markdown.
   - ✅ Formatos separados: Los visores y artefactos de presentación (archivos `*.html`) son los encargados de la capa visual y deben construirse exclusivamente inyectando el contenido Markdown/mermaid dentro de las plantillas oficiales ubicadas en `03_plantillas/` (`plantilla-visor-funcional.html`, `plantilla-visor-tecnico.html`). Nunca incrustes HTML/CSS en los archivos `.md`.
2. 🚫 **Cero Detalles Estéticos de UI:** No mencionar colores de botones (*"botón púrpura"*), posiciones de iconos ni detalles de diseño visual. La Historia de Usuario define la **lógica funcional y de negocio**, no el CSS.
3. 🚫 **Cero Redundancia Narrativa:** No duplicar explicaciones entre la cabecera, la descripción y los escenarios BDD.
4. 🚫 **Prohibida la Invención de Contratos:** Los endpoints, esquemas de BD y eventos Kafka deben apegarse a los lineamientos oficiales de `02_contexto/` y `01_glosario/`.
5. 🛡️ **Frontera Funcional vs. Técnica:**
   - La **Historia Funcional** (y los insumos en `04_borradores/` y catálogos en `01_glosario/reglas_negocio/`) NUNCA debe incluir entidades de base de datos (`entities`, tablas, columnas, banderas tipo `flg_...`, `flgCodigoSitio`, JPA, DDL, SQL), ya que ese contexto no pertenece al analista funcional. Usar estrictamente vocabulario de negocio y componentes de interfaz (ej: *"opción marcada / activa"*, *"Código Sitio"*, *"Estado: ACTIVO / INACTIVO"*).
   - La **Especificación Técnica** es el único lugar donde se diseñan las entidades SQL, DDL, endpoints REST y eventos Kafka.
6. 🧱 **Aislamiento estricto de Bounded Contexts (DDD):**
   - Cada Historia de Usuario **debe** pertenecer a un único dominio/ bounded context explícito (campo `domain` en frontmatter). Está prohibido mezclar reglas de negocio, códigos RN/MSG o supuestos entre dominios distintos dentro de la misma historia.
   - Si una historia afecta a más de un dominio, se debe dividir en historias separadas por dominio y coordinar las dependencias en `shared_dependencies` del frontmatter.
7. 📄 **Repositorio exclusivo Docs-as-Code (Markdown-only):**
   - Este repositorio contiene exclusivamente especificaciones, plantillas y habilidades en formato Markdown y visores HTML generados. **NO** generar, compilar ni subir código fuente (Java, TypeScript, etc.) desde los agentes.
   - Todos los outputs deben ser archivos Markdown ubicados en `05_historias/<codigo>/` y las evidencias en `05_historias/<codigo>/assets/`.
8. 🧭 **Inmutabilidad operativa y cumplimiento del `SKILL.md`:**
   - Antes de cualquier generación automatizada, consulta la habilidad operativa correspondiente (por ejemplo `.gemini/skills/generar-historia-usuario/SKILL.md`) y respeta sus reglas (lectura de insumos, nombres exactos de salida, copiado de assets y notificación al usuario).
   - NO editar archivos dentro de `.gemini/skills/` desde el agente; considéralos la orquestación operativa autorizada.
9. 🗂️ **Estrategia de Matrices por Dominio y Prevención de Conflictos Git (Trabajo en Equipo):**
   - El archivo `02_contexto/matriz_procesos_operaciones.csv` actúa como catálogo macro / maestro de procesos (SSOT Macro). Para evitar conflictos de merge en Git entre múltiples desarrolladores, **está prohibido insertar filas intermedias o re-indexar masivamente el archivo maestro**.
   - Cada dominio cuenta con su matriz dedicada en `02_contexto/matrices/matriz_<dominio>.csv` (ej. `matriz_fija.csv`, `matriz_usuarios.csv`, `matriz_mas_despliegue.csv`). Cuando un macro-proceso es refinado, la fila del maestro se marca como `Consolidado en matriz_<dominio>.csv` y las historias hijas detalladas se gestionan exclusivamente en la matriz de su dominio.
10. 🌳 **Modelo Jerárquico de Historias (Historia Madre / Épica $\rightarrow$ Historias Hijas / Entregables):**
    - Un macro-proceso no debe redactarse como un entregable monolítico único. Debe estructurarse como una **Historia Madre** (ej. `HL-133` Mantenimiento de Proyectos, `HL-134` Gestión de Usuarios) que se desglosa en $N$ **Historias Hijas** (`HU-[DOM]-XXX`).
    - Las historias hijas constituyen los entregables oficiales en `05_historias/<ID>/`. Las dependencias transversales (como autenticación, permisos RBAC o catálogos compartidos de `usuarios`) se declaran formalmente en `shared_dependencies` del Frontmatter YAML.
11. 🔄 **Existencia Obligatoria de Flujo de Proceso por Historia / Módulo:**
    - Toda Historia de Usuario o módulo funcional **DEBE** contar con su respectivo diagrama y especificación de flujo de proceso en `02_contexto/flujos/<dominio>/<flujo>.md`. Si no existe un flujo para el módulo o requerimiento ingresado, la IA **DEBE** crear o actualizar dicho flujo antes de formalizar la historia de usuario.
12. 🏷️ **Ciclo de Vida de Estados y Quality Gate Funcional (`Validado_Funcional`):**
    - **El Borrador es la Fuente Única de Verdad (SSOT) del Estado Funcional:** Todo el ciclo de vida funcional se gobierna y origina estrictamente en el archivo borrador (`04_borradores/<codigo>/<codigo>-input.md`).
    - Todo entregable generado por `generar-historia-usuario` **DEBE** nacer estrictamente con `status: Generated` en su Frontmatter YAML (tanto en `<codigo>.md`, `<codigo>-funcional.md` como en `<codigo>-tecnica.md`).
    - Únicamente tras la validación exhaustiva del analista funcional sobre el borrador (`status: Validado_Funcional` en el input) y la ejecución de la habilidad `sincronizar-historias-funcionales` (mediante `scripts/promover_historia.py`), se actualiza el estado oficial de la historia en `05_historias/<codigo>/` a `status: Validado_Funcional` y se aprovisiona (o chanca) la copia aislada en `05_historias/_validadas_funcional/<codigo>/` para la revisión y aprobación posterior del equipo de Integratel.
13. 🛡️ **Principio de Inmutabilidad Textual y Anclaje a Línea Base (Anti-Drift):**
    - Si la carpeta de una historia (`05_historias/<codigo>/`) ya existe en el disco al solicitar su generación o actualización, la IA **DEBE** tratar los archivos existentes como Línea Base Oficial. Queda terminantemente prohibido parafrasear, reescribir frases, reordenar tablas o alterar secciones no observadas. Se aplican exclusivamente ediciones quirúrgicas sobre los elementos modificados y se registra la bitácora de control de cambios.
14. ⚛️ **Arquitectura Nuclear de Flujos (Flujo Maestro $\rightarrow$ Sub-Flujos Derivados Atomizados):**
    - Cuando un proceso o módulo presente múltiples pestañas verticales (`nav-pills`), modales complejos con sub-pestañas o sub-procesos operativos diferenciados, **está prohibido aplanar o sobresimplificar la documentación en un solo archivo monolítico**.
    - El archivo principal `02_contexto/flujos/<dominio>/<flujo>.md` actúa como el **Flujo Maestro (Master Orchestrator)** que define el alcance macro, la matriz RACI, el diagrama de navegación de alto nivel y el catálogo maestro de componentes.
    - Cada pestaña, sub-pestaña o sub-proceso operativo DEBE desglosarse en un **Sub-Flujo Derivado** independiente ubicado en la subcarpeta del flujo `02_contexto/flujos/<dominio>/<flujo>/subflujo_XX_<nombre>.md`, enlazado directamente desde los nodos del diagrama Mermaid y las matrices del Maestro (`child_flows`). Esto garantiza una arquitectura 100% nuclear, granular y auditable.
    - 💡 **Cláusula de No-Bloqueo de Insumos Funcionales (Flexibilidad de Captura de Requerimientos):** La arquitectura nuclear rige la digitalización y modelación de procesos en `02_contexto/flujos/`. Sin embargo, **NO es un prerrequisito bloqueante para la creación de borradores en `04_borradores/` ni para la ejecución de la habilidad `generar-historia-usuario`**. En la operativa real del proyecto, los requerimientos funcionales pueden levantarse directamente de forma pragmática desde el sistema actual mediante la plantilla oficial `03_plantillas/template-input-brief-avanzado.md` (con su captura de requerimientos, pantallas de sistema legacy y reglas aplicables). Un borrador levantado bajo esta plantilla oficial es completamente válido y suficiente para ser procesado por el agente generador, manteniendo su trazabilidad hacia el flujo de dominio correspondiente cuando este exista o creándolo/ampliándolo de forma incremental sin detener la entrega de valor funcional.
15. 🔍 **Prohibición de Generación de Flujos sin Inspección Física Real y Prohibición de Etiquetas Genéricas (Poka-Yoke de Coherencia de Negocio):**
    - Está estrictamente prohibido inventar o asumir componentes de interfaz, así como usar etiquetas genéricas o técnicas sin significado de negocio al redactar o refactorizar un documento de flujo de proceso (`02_contexto/flujos/`).
    - 🚫 **Patrones Genéricos Estrictamente Prohibidos:**
      - ❌ `"POST a ..."` / `"Petición AJAX POST"` $\rightarrow$ ✅ DEBE SER: `"Registrar Aprobación de Cotización de Red en Sisego"`
      - ❌ `"Ejecutar Consulta SQL en ..."` $\rightarrow$ ✅ DEBE SER: `"Consultar Historial de Estados y Costos de Cotización en cotizacion y planobra"`
      - ❌ `"Renderizar Vista ..."` $\rightarrow$ ✅ DEBE SER: `"Cargar Consola de Validación de Cotizaciones (v_consulta_cotizacion.php)"`
      - ❌ `"¿Acción del Usuario?"` / `"Acción del Operador"` / `"¿Gestión Solicitada por el Usuario?"` $\rightarrow$ ✅ DEBE SER: `"¿Usuario aprueba presupuesto o solicita recotización?"`
      - ❌ `"Abrir Formulario"`, `"Persistir Transacción"`, `"Procesar Solicitud"`, `"Parametrizar / Editar Registros"`, `"Cargar Formulario de Edición"`
    - 🛡️ **Prohibición Absoluta de Scripts Reemplazadores de Mermaid:** Queda estrictamente prohibido ejecutar scripts Python o expresiones regulares (`re.sub`) que sobrescriban bloques completos ````mermaid ... ```` con plantillas prefabricadas. Todo diagrama existente es inmutable en su topología de nodos reales y solo puede ser modificado quirúrgicamente para corregir sintaxis.
16. 🛑 **Prohibición Absoluta de Inyección de Código / Secciones Falsas o Plantillas Prefabricadas:**
    - Queda **estrictamente prohibido** concatenar o inyectar secciones genéricas prefabricadas (tales como `### 8.1 Estructura de Campos Exportados (CSV / Excel)`, tablas dummy de `itemplan`, `zonal`, `monto_mo`, o diagramas prefabricados) en archivos de documentación o flujos de proceso sin haber verificado empíricamente en el código fuente físico (`controllers`, `views`, `js`) que dicha funcionalidad (ej. exportación CSV/XLSX, botones de descarga, campos específicos) **realmente existe en ese módulo**.
    - Si un módulo (como Autenticación, Login, Configuración de Subproyecto, Parametrización, etc.) NO posee descarga ni exportación CSV/Excel en el código fuente real, **ESTÁ PROHIBIDO INCLUIR DICHA SECCIÓN**. Inyectar secciones o campos no respaldados por la inspección física del código fuente se clasifica como **Violación Crítica por Código Falso / Alucinación de Insumos**.
17. 🏷️ **Obligatoriedad de Traducción Semántica de Catálogos (Cero Códigos Crudos en Documentación):**
    - Queda estrictamente prohibido consignar identificadores numéricos de base de datos (`idEstadoPlan`, `idProyecto`, `idSubProyecto`, `idPerfil`, `idPermiso`, etc.) de forma cruda o aislada (ej. `idEstadoPlan IN (2, 3, 19, 20)`, `idProyecto = 21`, `subproyectos 693, 703, 707`).
    - Toda documentación funcional, flujo de proceso (`02_contexto/flujos/`), historia de usuario (`05_historias/`) y borrador (`04_borradores/`) **DEBE TRADUCIR INMEDIATAMENTE** cada ID a su nombre formal y significado operativo de negocio, utilizando los catálogos SSOT disponibles en el repositorio (`01_glosario/insumos/<dominio>/` y `01_glosario/dominios/`).
    - En el texto y tablas se debe reflejar la denominación legible de negocio acompañada opcionalmente del ID de referencia entre corchetes o paréntesis (ej. *"Diseño [2], En Obra [3], En Licencia [19], En Aprobación [20]"*, *"Cableado de Edificios / Crecimiento Vertical (Proyecto ID: 21)"*).
14. 🌐 **Cero Rutas Absolutas en Archivos Versionados (Portabilidad Total Docs-as-Code):**
    - Queda terminantemente prohibido generar, inyectar o preservar cualquier tipo de ruta absoluta (ej. esquemas `file:///`, letras de unidad `C:/`, `D:/`, rutas de usuario `/Users/...`, `/home/...`, rutas de proyectos específicos `c:/GESOSIS/...`, `c:/projects/...` o cualquier path absoluto del sistema operativo) dentro de los archivos Markdown (`.md`), HTML (`.html`), YAML o CSV del repositorio.
    - Todos los enlaces, imágenes, evidencias y referencias inter-documentales DENTRO de los archivos deben ser 100% portables y estrictamente relativos a la ubicación del propio archivo:
      * **Evidencias visuales e imágenes:** `assets/<nombre_imagen>.<ext>` (o `![Alt](assets/<nombre_imagen>.<ext>)`), nunca con prefijos absolutos.
      * **Documentos hermanos en la misma carpeta:** `<codigo>-funcional.md`, `<codigo>-tecnica.md` (o `./<codigo>-funcional.md`).
      * **Documentos en otras carpetas del repositorio:** Rutas relativas navegadas, ej. `../../01_glosario/dominios/<dominio>.md` o `../../02_contexto/flujos/<dominio>/<flujo>.md`.
    - ⚠️ **Distinción Crítica (Poka-Yoke de Fuga de Instrucción):** Las directivas de enlaces `file:///` o rutas absolutas de herramientas o entornos de IA aplican ÚNICAMENTE a los mensajes interactivos en el chat con el usuario. NUNCA deben filtrarse ni escribirse dentro del contenido de los archivos que se persisten en el repositorio.


---

## 🔄 2. Pipeline Secuencial de Precedencia (Paso 1 al 6)

La IA **DEBE** seguir strictly la secuencia numérica de las carpetas al procesar requerimientos:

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
│   ├── 📄 terminos-compartidos.md            # Conceptos cross-domain (Itemplan, Baremo, Jerarquía Madre/Hija)
│   ├── 📄 terminos-generales.md              # Siglas y Nomenclatura transversal (AWS, SAP, BSS, JWT, MSK)
│   ├── 📁 dominios/                          # Glosarios por Bounded Context y Roles
│   │   ├── 📄 fija.md                        # Términos del Dominio Fija (PE, PI, Rutas, Sisegos, etc.)
│   │   ├── 📄 mas_despliegue.md              # Términos del Dominio +Despliegue (Plan Obra 2.1)
│   │   ├── 📄 pangeaco.md                    # Términos de Compartición y Despliegue PangeaCo
│   │   ├── 📄 sites_inventory.md             # Términos del Dominio Sites Inventory (B&S, Desmontaje)
│   │   ├── 📄 ticketera.md                   # Términos de Gestión de Tickets y Averías
│   │   └── 📄 usuarios.md                    # Catálogo de Actores, Swimlanes, Roles RBAC y Scopes JWT
│   ├── 📁 reglas_negocio/                    # Catálogo Oficial de Reglas de Negocio (RN)
│   │   ├── 📄 globales.md                    # Reglas transversales (RN-GLO-001..006)
│   │   ├── 📄 fija.md                        # Reglas del Dominio Fija (RN-FIJ-001..020)
│   │   ├── 📄 mas_despliegue.md              # Reglas de +Despliegue (RN-MAS-001..008)
│   │   ├── 📄 pangeaco.md                    # Reglas PangeaCo (RN-PAN-001..005)
│   │   └── 📄 sites_inventory.md             # Reglas Sites Inventory (RN-SIT-001..023)
│   └── 📁 insumos/                           # Catálogos estructurales base por dominio (no adivinación)
│       ├── 📁 fija/                          # Ej.: proyectos, subproyectos, gerencias, permisos, estados
│       ├── 📁 mas_despliegue/                # Catálogos operativos del dominio +Despliegue
│       ├── 📁 sites_inventory/               # Catálogos para desmontaje/reubicación/B&S
│       └── 📁 usuarios/                      # Catálogos de perfiles, permisos y trazabilidad RBAC
│
├── 📁 02_contexto/                           # FASE 2: Arquitectura Cloud Target, Flujos y Lineamientos
│   ├── 📄 stack-tecnologico.md               # Matriz de tecnologías aprobadas (Java 21, Spring Boot 3, Aurora, MSK)
│   ├── 📄 target-springboot-aws-to-be.md     # Convenciones del arquetipo Spring Boot en AWS
│   ├── 📄 matriz_procesos_operaciones.csv    # Matriz operacional de 144 procesos y subtareas
│   ├── 📁 matrices/                          # Trazabilidad secuencial de borradores HU-[DOM]-XXX por dominio
│   │   ├── 📄 matriz_fija.csv                # Secuencia oficial de borradores Fija
│   │   ├── 📄 matriz_mas_despliegue.csv      # Secuencia oficial de borradores +Despliegue
│   │   └── 📄 matriz_sites_inventory.csv     # Secuencia oficial de borradores Sites Inventory
│   ├── 📁 flujos/                            # Flujos de Procesos Digitalizados (17 diagramas nativos)
│   │   ├── 📁 fija/                          # 10 flujos (PE, PI, Rutas, Sisegos, Emergencias, Mayorista, etc.)
│   │   ├── 📁 mas_despliegue/                # Flujos de Obras y Procesos +Despliegue
│   │   └── 📁 sites_inventory/               # Flujos Desmontaje NR, Reubicación R y B&S (8 fases)
│   └── 📁 lineamientos_coe/                  # 12 lineamientos de gobernanza y arquitectura CoE
│       ├── CoE Analitica.md, CoE Arquitectura.md, CoE FinOps.md, CoE Observabilidad.md
│       ├── CoE Seguridad.md, Lineamiento DevSecOps.md, DevOps.md, FastData.md
│       └── FrontEnd.md, Gobierno API.md, Integracion.md, mobile.md
│
├── 📁 03_plantillas/                         # FASE 3: Contratos y Estándares de Salida
│   ├── 📄 plantilla-unificada-docs-as-code.md # Estándar unificado de 5 Secciones con YAML (Para Aprobadores)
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
│       ├── 📁 assets/                        # Imágenes y evidencias locales de la historia
│       ├── 📄 HU-PO-001.md                   # Entregable Unificado (5 Secciones + YAML)
│       ├── 📄 HU-PO-001-funcional.md         # Historia Funcional Markdown detallada
│       ├── 🌐 HU-PO-001-funcional.html       # Visor HTML Funcional (Mermaid nativo)
│       ├── 📄 HU-PO-001-tecnica.md           # Historia Técnica Markdown detallada
│       └── 🌐 HU-PO-001-tecnica.html         # Visor HTML Técnico (Mermaid nativo)
│
└── 📁 06_docs/                               # FASE 6: Documentación del Framework y Reportes
    ├── 📄 ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md # Arquitectura del Framework
    └── 🌐 presentacion-gerencial-framework-hu-lean.html # Dashboard Ejecutivo interactivo
```

## 🧭 Directiva de Resolución Semántica (Prioridad de Consulta)

Cuando la IA necesite resolver ambigüedades o cruces terminológicos, **debe** consultar las fuentes en el siguiente orden de prioridad:

1. `02_contexto/flujos/<dominio>/<flujo>.md` — **Consulta obligatoria de procesos:** Antes de generar o validar una Historia de Usuario, la IA **DEBE** consultar el flujo correspondiente en `02_contexto/flujos/<dominio>/<flujo>.md` para heredar automáticamente la secuencia de estados, compuertas lógicas y actores involucrados.
2. `01_glosario/dominios/<dominio_historia>.md` — Reglas y vocabulario del Bounded Context de la historia.
3. `01_glosario/reglas_negocio/<dominio_historia>.md` y `01_glosario/reglas_negocio/globales.md` — Reglas de negocio catalogadas (`RN-XXX`).
4. `01_glosario/terminos-compartidos.md` — Conceptos compartidos multi-dominio (ej: `Itemplan`, `Partida`, `Jerarquía Madre/Hija`).
5. `01_glosario/insumos/<dominio>/` — Catálogos estructurales base del dominio (proyectos, subproyectos, estados, etc.).
6. `01_glosario/dominios/usuarios.md` — Roles RBAC y scopes que afectan permisos y autorizaciones.
7. `01_glosario/terminos-generales.md` — Siglas y términos de infraestructura, SAP/RPA y operativos.

Nota: La IA **no** debe mezclar terminología de dominios distintos dentro de la misma historia. Si existe una dependencia cross-domain, crea historias enlazadas y usa `shared_dependencies` en el frontmatter.

Directiva operativa anti-adivinación (obligatoria):
* Antes de crear/actualizar borradores, consultar `01_glosario/insumos/<dominio>/` como base estructural (catálogos de proyecto, subproyecto, gerencias, permisos, estados, etc.).
* Validar correlativos y cobertura en `02_contexto/matrices/matriz_<dominio>.csv` antes de crear carpetas en `04_borradores/`.
* Mantener consistencia **1:1** entre fila de matriz de dominio y carpeta física de borrador (`04_borradores/HU-[DOM]-XXX/`) para reducir inferencia y gasto de tokens.
* Aplicar exclusión estricta de dominio en `02_contexto/`: usar solo `flujos/<dominio>/` y `matriz_<dominio>.csv`. Está prohibido mezclar rutas de otro dominio salvo dependencia compartida explícita en `shared_dependencies`.

- 📌 **Directiva específica Más Despliegue:** Para historias del dominio Más Despliegue (`HU-MAS-XXX`), consultar obligatoriamente `02_contexto/flujos/mas_despliegue/obras_despliegue.md` (para ejecución/certificación de obras) o `02_contexto/flujos/mas_despliegue/mantenimiento_subproyectos_movil.md` (para administración y configuración de subproyectos) y `01_glosario/reglas_negocio/mas_despliegue.md` para heredar la máquina de estados, compuertas y reglas de negocio.
- 📌 **Directiva específica Sites Inventory:** Para historias del dominio Sites Inventory (`HU-SIT-XXX`), consultar obligatoriamente `02_contexto/flujos/sites_inventory/` para asociar si la historia corresponde a Desmontaje NR, Reubicación R o alguna de las 8 fases de B&S, heredando sus reglas `RN-SIT-010` a `RN-SIT-023` y el glosario de `01_glosario/dominios/sites_inventory.md`.
- 📌 **Directiva específica Fija:** Para historias del dominio Fija (`HU-FIJ-XXX`), consultar obligatoriamente el flujo correspondiente en `02_contexto/flujos/fija/<subflujo>.md` (incluyendo `detalle_obra.md` para la consola unificada de control de Itemplan, recordando que **Obra $\equiv$ Itemplan**) y las reglas `RN-FIJ-010` a `RN-FIJ-020` en `01_glosario/reglas_negocio/fija.md` para mapear de forma exacta las transiciones de estado, integraciones con SMART/SIROPE y requisitos de OC.
- 📌 **Directiva específica Dashboards y Control de Obra:** Para historias de usuario relacionadas con tableros de control, reportes o dashboards de obras (`HU-FIJ-XXX` o `HU-MAS-XXX`), consultar `02_contexto/modulos/dashboard_control_obra.md` y las reglas `RN-REP-001` a `RN-REP-004`.

Optimización de contexto y consumo de tokens:
* Para ahorrar tokens y reducir ruido, la IA **DEBE** preferir la carga selectiva de reglas:
  - Si el input frontmatter incluye `applicable_business_rules`, cargar únicamente esos identificadores desde `01_glosario/reglas_negocio/` más `globales.md` y el RN del dominio.
  - Si no hay `applicable_business_rules`, cargar `01_glosario/reglas_negocio/globales.md` y `01_glosario/reglas_negocio/<dominio>.md`.
  - Evitar cargar la totalidad de `01_glosario/` salvo que sea estrictamente necesario.
* Mantener estándar de texto del repositorio: `.gitattributes` + `.editorconfig` + `.githooks/pre-commit` + CI (`.github/workflows/no-bom.yml` y `bitbucket-pipelines.yml`) para asegurar `LF`, `UTF-8` y evitar `BOM`.
* Antes de cerrar cambios documentales, verificar que no se introduzcan `BOM` ni saltos de línea distintos a `LF`.

---

## ⚙️ 3. Reglas de Ejecución para la IA al Generar una Historia

Cuando se solicite procesar un nuevo requerimiento:

1. **Paso 1 (Ingesta):** Lee el archivo borrador en `04_borradores/<codigo_historia>/<codigo_historia>-input.md` e inspecciona los archivos en `04_borradores/<codigo_historia>/assets/`.
   - Antes de continuar, valida el dominio de la HU y restringe el contexto a ese dominio en `02_contexto/` (exclusión de dominio obligatoria).
2. **Paso 2 (Cruce de Procesos y Semántica):** 
   - Consulta el flujo del proceso de negocio en `02_contexto/flujos/<dominio>/<flujo>.md` para heredar actores (swimlanes), transiciones y decisiones lógicas.
   - Consulta `02_contexto/matrices/matriz_<dominio>.csv` para validar correlativo y cobertura del borrador.
   - Consulta `01_glosario/dominios/<dominio>.md` y `01_glosario/reglas_negocio/<dominio>.md` para validar las reglas de negocio (`RN-XXX`) y mensajes oficiales (`MSG-XXX`).
   - Consulta `01_glosario/insumos/<dominio>/` para catálogos operativos del dominio y `01_glosario/dominios/usuarios.md` para RBAC.
3. **Paso 3 (Alineación Técnica en `02_contexto/`):** Consulta `02_contexto/stack-tecnologico.md` y `02_contexto/target-springboot-aws-to-be.md` para inferir endpoints OpenAPI, DTOs camelCase, PostgreSQL DDL y eventos Kafka.
   - **Revisión de Sugerencias y Normas CoE:** Además de los documentos de arquetipo, la IA **DEBE** consultar, cuando corresponda según la naturaleza técnica del requerimiento, los archivos en `02_contexto/lineamientos_coe/` (por ejemplo: `Gobierno API.md` para contratos REST/OpenAPI; `CoE Seguridad.md` y `Lineamiento DevSecOps.md` para autenticación, autorización, manejo de secretos y políticas de CI/CD; `CoE Observabilidad.md` para métricas, logging y trazabilidad). Si durante la revisión se identifican puntos de atención, riesgos o recomendaciones relevantes, la IA **DEBE** incorporarlos explícitamente en la sección de consideraciones técnicas del entregable (SDD) o notificar al usuario señalando la recomendación y la fuente.
4. **Paso 4 (Selección de Plantilla en `03_plantillas/`):** Utiliza `03_plantillas/plantilla-unificada-docs-as-code.md` para el entregable ejecutivo y las plantillas de visor HTML para la presentación interactiva.
5. **Paso 5 (Generación en `05_historias/`):** Aplica la detección inteligente de modo:
   - **Modo Limpio (Cold):** Si `05_historias/<codigo>/` no existe (o fue eliminada), genera la suite desde cero. Todo entregable nace estrictamente con `status: Generated` en YAML y badge HTML.
   - **Modo Incremental (Warm / Anti-Drift):** Si `05_historias/<codigo>/` ya existe (corrección post-observación de Integratel), carga la versión previa como Línea Base Oficial, preserva el 100% del contenido no observado y aplica únicamente ediciones quirúrgicas, agregando la bitácora de control de cambios.
   - Entregables generados:
     * `05_historias/<codigo>/<codigo>.md`: Entregable unificado de 5 secciones con YAML.
     * `05_historias/<codigo>/<codigo>-funcional.md` y `.html`: Especificación funcional y visor interactivo.
     * `05_historias/<codigo>/<codigo>-tecnica.md` y `.html`: Especificación técnica con diagrama de secuencia E2E y visor interactivo.
     * Copia las evidencias visuales a `05_historias/<codigo>/assets/`.
     * 🌐 **Portabilidad Estricta de Enlaces:** Todo enlace interno o referencia a evidencias dentro de los archivos generados debe ser 100% relativo (`assets/<imagen>`, `<codigo>-funcional.md`, `../../02_contexto/...`). Queda estrictamente prohibido incluir rutas absolutas o esquemas `file:///` dentro de los archivos.
6. **Paso 6 (Diagramas Nativos en Mermaid - Reglas Poka-Yoke de Sintaxis):**
   - Todo diagrama debe estar embebido directamente en sintaxis Mermaid nativa (`flowchart`, `sequenceDiagram`, `erDiagram`). No usar herramientas externas ni crear subcarpetas `diagramas/`.
   - 🛡️ **Sintaxis Mermaid Poka-Yoke:**
     * Nodos de inicio/fin en cápsula/estadio: usar siempre `id(["🟢 Texto"])` o `id(["🔴 Texto"])`. **NUNCA** combinar paréntesis y corchetes como `id(([...]))` ya que causa error de parseo léxico (`STADIUMSTART`).
     * Textos de nodos con caracteres especiales, dos puntos o emojis deben ir **siempre entre comillas dobles**: `id["Texto: Detalle"]`, `decision{"¿Aprobado?"}`.
     * En subgrafos con etiquetas complejas: usar comillas dobles `subgraph G1 ["1. Integratel"]`.
7. **Paso 7 (Quality Gate Funcional y Staging para Integratel):**
   - El estado nace y se certifica en el borrador como **SSOT**: el analista marca `status: Validado_Funcional` en `04_borradores/<codigo>/<codigo>-input.md` y ejecuta `sincronizar-historias-funcionales`.
   - La IA promueve la historia ejecutando `python scripts/promover_historia.py <ID>`, el cual actualiza a `status: Validado_Funcional` tanto en los archivos oficiales de `05_historias/<codigo>/` como en la copia aislada de staging `05_historias/_validadas_funcional/<codigo>/` para revisión del equipo de Integratel.
   - **Ejecución O(1) basada en el índice local derivado (excluido de Git):** usar `05_historias/relacion_historias_estado.csv` como acelerador de lectura y enrutamiento (sin escaneo de carpetas ni costo de tokens). Este CSV está explícitamente excluido del repositorio en `.gitignore`, opera 100% como un cache/índice local y refleja de forma derivada el estado que reside en los archivos físicos, sin constituir una capa de estados independiente, compartida ni paralela.
   - **Criterio unificado de elegibilidad:** Procesar exclusivamente los IDs que cumplan la condición: `tiene_funcional == true` y `estado_borrador == 'Validado_Funcional'` (descartando como Bloqueado cualquier caso disconforme).
   - **Scripts oficiales de sincronización:**
     - `python scripts/promover_historia.py <ID>` (promoción atómica bidireccional y staging hacia `_validadas_funcional/`)
     - `python scripts/sincronizar_relacion_historias.py` (actualiza el índice local derivado)
   - **Idempotencia obligatoria:** si `no_modificar_funcional=true` en el CSV, la IA reporta **Omitido por Idempotencia** y no reescribe archivos funcionales.
   - **Semántica de fechas del índice:** `fecha_last_updated_historia` proviene de `last_updated` del YAML de la historia generada (`-funcional.md` con fallback al unificado); `fecha_primera_deteccion_validada` y `fecha_ultima_revision` son timestamps operativos del índice.
