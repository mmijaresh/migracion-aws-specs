---
name: generar-historia-usuario
description: Activar cuando el usuario solicite generar, procesar o estructurar una Historia de Usuario (HU / US) completa en formato Markdown corporativo de 10 secciones a partir de un archivo de borrador/input y el glosario del sistema.
---

# Habilidad: Generación Automatizada de Historias de Usuario (10 Secciones)

Esta habilidad automatiza la creación de Historias de Usuario de estándar profesional para migraciones a AWS y nuevas arquitecturas de software. Procesa un archivo borrador (`[INPUT BRIEF]` o notas del funcional), consulta el glosario de reglas (`glosario-global.md`), inspecciona capturas visuales referenciadas y genera el entregable final de 10 secciones con diagramas Mermaid y criterios de aceptación en Gherkin.

---

## Flujo de Trabajo y Reglas de Ejecución

Cuando el usuario te indique generar una Historia de Usuario (proporcionando la ruta de un archivo de input o borrador):

### 1. Lectura de Insumos
1. **Identificar la ruta del archivo de entrada**:
   - Por defecto ubicado en `04_borradores/<nombre_archivo>.md` (o la ruta especificada por el usuario).
   - Lee el archivo utilizando `view_file`.
    - **Lectura del Frontmatter YAML (optimización):** Si el archivo contiene frontmatter YAML (delimitado por `---`), parsea los campos `applicable_business_rules` y `prerequisites`. Usa `applicable_business_rules` como lista prioritaria de reglas a cargar (ver Directiva de Resolución Semántica en `AGENTS.md`).
2. **Consultar el Dominio en el Glosario (Prioridad de Resolución)**:
   - Siempre consulta las fuentes en este orden:
     1. `01_glosario/dominios/<dominio>.md` (ej: `01_glosario/dominios/site.md`) — vocabulario y reglas del Bounded Context.
     2. `01_glosario/terminos-compartidos.md` — conceptos multídomain (ej: `Itemplan`, `Partida`).
     3. `01_glosario/dominios/usuarios.md` — roles RBAC y scopes JWT para permisos.
     4. `01_glosario/terminos-generales.md` — siglas e infraestructura (AWS, SAP, RPA, etc.).
   - Lee el archivo del dominio correspondiente para validar e identificar las descripciones oficiales de las Reglas de Negocio (`RN-<DOM>-XXX`), Mensajes del Sistema (`MSG-<DOM>-XXX`) y sistema de origen.
   - Regla estricta: **No mezclar** la terminología exclusiva de un dominio con la de otro. Por ejemplo, no utilizar `Código Único` (Site) como campo operativo principal dentro de historias cuyo dominio es `fija`, `mas_despliegue` o `pangeaco` — en esos dominios el identificador primario es `Itemplan`. Si existe una relación, referencia `relatedSiteCode` desde el `Itemplan` y documenta la dependencia en `shared_dependencies`.
    - Carga selectiva de reglas (optimización de contexto):
     * Si el frontmatter contiene `applicable_business_rules`, carga únicamente esos identificadores desde `01_glosario/reglas_negocio/` junto con `globales.md` y el archivo RN del dominio.
     * Si no existe `applicable_business_rules`, carga `01_glosario/reglas_negocio/globales.md` y `01_glosario/reglas_negocio/<dominio>.md`.
      * Evita cargar la totalidad del directorio de glosarios cuando no sea necesario para reducir consumo de tokens.
3. **Alineación Técnica y Lineamientos CoE (opcional/sugerido):**
   - Después de validar el dominio funcional, y antes de generar la `HU-tecnica.md`, considere consultar `02_contexto/` para alineación técnica (p.ej. `stack-tecnologico.md`, `target-springboot-aws-to-be.md`).
   - Opcionalmente, según la naturaleza del requerimiento, revise los archivos en `02_contexto/lineamientos_coe/` para extraer recomendaciones específicas del CoE (por ejemplo: `Gobierno API.md` para contratos REST/OpenAPI, `CoE Seguridad.md`/`Lineamiento DevSecOps.md` para autenticación y políticas, `CoE Observabilidad.md` para métricas y logs). Si identifica recomendaciones o riesgos relevantes, inclúyalos en la sección de consideraciones técnicas del entregable y documente la fuente.
3. **Inspección de Referencias Visuales:**
   - Si el input contiene imágenes pegadas directamente en el Markdown, enlaces de SharePoint o archivos referenciados, analízalas e inspecciónalas para extraer campos de pantalla, estados, botones y tablas del sistema origen (Legacy).

---

### 2. Generación de Entregables Especializados (Por Carpeta de Historia)

Cada historia debe generarse dentro de su propia carpeta dedicada: `05_historias/<codigo_historia>/` conteniendo:

1. **Entregable Funcional (`<codigo_historia>-funcional.md` y `.html`):**
   - Para Product Owners, Analistas Funcionales, Diseñadores UX/UI y QA.
   - ⚠️ **REGLA DE FRONTERA:** NUNCA debe incluir ni tomar en consideración entidades de BD (entities, tablas, DDL, JPA, etc.), ya que ese contexto técnico no existe a nivel funcional. Se alimenta **única y exclusivamente** de la información entregada por el funcional en `04_borradores/<codigo>/`: campos de interfaz, comportamiento visual, reglas de negocio (`RN-XXX`), mensajes de cara al usuario (`MSG-XXX`) y criterios de aceptación BDD.
   - 1. Declaración (Como / Quiero / Para)
   - 2. Descripción del Requerimiento (2.1 Necesidad de negocio, 2.2 Solución y Matriz de campos)
   - 3. Matriz de Reglas de Negocio (`RN-XXX`) y Catálogo de Mensajes (`MSG-XXX`)
   - 4. Flujo Operativo y Proceso End-to-End (con Mermaid)
    - 5. Prototipos y Estados Visuales To-Be
    - Al generar el archivo HTML funcional (`<codigo_historia>-funcional.html`), el agente **DEBE** usar la plantilla oficial `03_plantillas/plantilla-visor-funcional.html`. Esta plantilla tiene marcadores de posición para las secciones: Declaración, Matriz de campos, Reglas, Flujo Mermaid, Prototipos y Criterios Gherkin. Sustituya únicamente el contenido de esos marcadores manteniendo intacto el CSS y los scripts (Tailwind, Mermaid y Pan & Zoom).
   - 6. Posibles Escenarios Operativos (Happy Path, Alternativos, Bordes)
   - 7. Criterios de Aceptación (Gherkin BDD estricto para QA)
   - 8. Evidencias Visuales y Referencias As-Is
   - 9. Dependencias Funcionales
   - 10. Quality Gates (DoR / DoD Funcional)

2. **Entregable Técnico (`<codigo_historia>-tecnica.md` y `.html`):**
   - Para Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), DevOps y Arquitectura.
   - 1. **Alcance General:** Definición concisa y directa del servicio a desarrollar para la historia (sin añadir servicios ni componentes ajenos a la funcionalidad).
   - 2. **Datos de Legado / Conexión / Infraestructura:** Tablas con BackEnd, URLs de bootstrap/hosts, tópicos Kafka y esquemas de BD.
   - 3. **Tabla de Errores de Conectividad y Salud:** Tabla corporativa (con endpoint de salud `/actuator/health`, `code` y `message` ante fallo de brokers o conectores).
   - 4. **Narrativa Técnica del Proceso:**
     - Formato estándar de premisa de error: `{Nombre_Servicio_Error}: code--> {code}:message->{message}`
     - Flujo Principal paso a paso con condicionales explícitos: **Si [condición] ... Sino: [acción / error]**
     - Manejo de fallos en llamadas a microservicios, bases de datos o tópicos (inyección a DLT, tabla outbox o rollback transaccional)
     - Mapeo de variables y salidas de pasos anteriores consumidas en pasos posteriores
   - 5. Matriz de Endpoints y Parámetros de Entrada (Tabla con Campo, Tipo, Ubicación, Obligatorio, Validaciones)
   - 6. Matriz de Parámetros de Salida (Tabla con Campo, Tipo, Obligatorio, Descripción)
   - 7. Payloads JSON: Request y Respuestas Exitosas (200, 201) y Respuestas de Error (400, 404, 409, 500) con códigos `MSG-ERR-XXX`
   - 8. Matriz de Mapeo y Sincronización entre Servicios, BD, S3 y Kafka
   - 9. Modelo de Datos y Persistencia (PostgreSQL ERD y DDL)
    - 10. **Diagrama de Secuencia E2E (en Mermaid nativo):** Interacciones entre Angular, API Gateway, Spring Boot, Aurora PostgreSQL, S3 y Kafka MSK.
    - Al generar el archivo HTML técnico (`<codigo_historia>-tecnica.html`), el agente **DEBE** usar la plantilla oficial `03_plantillas/plantilla-visor-tecnico.html`. Sustituya los marcadores de posición por: OpenAPI/Endpoints, Tablas DDL/Modelo ERD (Mermaid), Diagrama de Secuencia (Mermaid) y Payloads JSON. Preservar todo el CSS, scripts de Mermaid y los controles de Pan & Zoom.
   - 11. Quality Gates Técnicos (DoR / DoD Técnico)

3. **Entregable Unificado para Aprobación (`<codigo_historia>.md`):**
   - Formato oficial Docs-as-Code de 5 secciones con Frontmatter YAML para el aprobador líder (Raúl), cumpliendo los estándares de Carlos Alvarado (`03_plantillas/plantilla-unificada-docs-as-code.md`).
   - 100% Markdown puro (sin HTML/CSS de presentación, sin detalles estéticos de UI, sin redundancias).
   - 1. Historia de Usuario (Perspectiva PO: Como / Quiero / Para)
   - 2. Reglas de Negocio (RN categorizadas: Bloqueante, Validación, Transición con códigos MSG)
   - 3. Especificación Técnica (Perspectiva Desarrollador SDD: Roles/Scopes, Endpoints OpenAPI, Tablas SQL impactadas, Eventos Kafka)
   - 4. Criterios de Aceptación BDD (Perspectiva QA: Gherkin con etiquetas `@smoke`, `@happy_path`, `@negative`, `@validation`)
   - 5. Requisitos No Funcionales y Criterios DoR / DoD (NFR SLA $< 300\text{ ms}$ en $p95$, TDD $\ge 85\%$, DoR/DoD)

4. **Diagramas 100% Nativos en Mermaid:**
   - Todos los diagramas (Flujo Operativo en la HU Funcional, Diagrama de Secuencia y Modelo ERD en la HU Técnica) se generan exclusivamente con **Mermaid nativo** embebido en los archivos `.md` y `.html`.
   - NO usar Archify ni generar carpetas auxiliares `diagramas/` para mantener el entorno limpio, portable y autosuficiente.

---

### 3. Guardado del Entregable
- Escribe todos los archivos dentro de: `05_historias/<codigo_historia>/`.
- Notifica al usuario proporcionando los enlaces directos a los archivos generados.

