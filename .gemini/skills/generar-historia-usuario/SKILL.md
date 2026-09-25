---
name: generar-historia-usuario
description: Activar cuando el usuario solicite generar, procesar o estructurar una Historia de Usuario (HU / US) completa en formato Markdown corporativo a partir de un archivo de borrador/input, los flujos de procesos y el glosario del sistema en 01_glosario/.
---

# Habilidad: Generación Automatizada de Historias de Usuario (Docs-as-Code)

Esta habilidad automatiza la creación de Historias de Usuario de estándar profesional para migraciones a AWS y arquitecturas cloud target (Spring Boot 3, Angular 17+, PostgreSQL Aurora, Kafka MSK). Procesa un archivo borrador (`04_borradores/<codigo>/<codigo>-input.md`), consulta el flujo de procesos en `02_contexto/flujos/` o `02_contexto/sites_inventory/flujos/` para el dominio especifico de sites_inventory, valida las reglas y mensajes en `01_glosario/`, alinea lineamientos técnicos y CoE en `02_contexto/` y genera la suite de entregables en `05_historias/<codigo>/`.

---

## Flujo de Trabajo y Reglas de Ejecución

Cuando el usuario solicite generar una Historia de Usuario:

### 1. Ingesta y Cruce Semántico (Paso 1 y 2)
1. **Identificar y leer el archivo de entrada**:
   - Ubicación estándar: `04_borradores/<codigo>/<codigo>-input.md` y evidencias en `04_borradores/<codigo>/assets/`.
   - Lee el archivo utilizando `view_file`.
   - **Lectura del Frontmatter YAML:** Parsea los campos `domain`, `applicable_business_rules` y `prerequisites`.
2. **Consulta Obligatoria de Flujos de Procesos**:
   - Antes de redactar la historia, consulta el flujo del proceso correspondiente en `02_contexto/flujos/<dominio>/<flujo>.md` o `02_contexto/sites_inventory/flujos/<flujo>.md` para el dominio especifico de sites_inventory.
   - Hereda directamente los swimlanes (actores), secuencia de estados (máquina de 8 estados), compuertas de decisión lógica y puntos de integración asíncrona.
3. **Validación en el Glosario SSOT (`01_glosario/`) - Prioridad de Resolución**:
   - 1. `02_contexto/flujos/<dominio>/<flujo>.md` o `02_contexto/sites_inventory/flujos/<flujo>.md` — Proceso, actores y transiciones.
   - 2. `01_glosario/dominios/<dominio>.md` — Términos del Bounded Context.
   - 3. `01_glosario/reglas_negocio/<dominio>.md` y `01_glosario/reglas_negocio/globales.md` — Reglas de negocio (`RN-XXX`) y mensajes oficiales (`MSG-XXX`). Si el borrador dictamina nuevas reglas de negocio no catalogadas, aplica la habilidad `alinear-reglas-negocio` para centralizarlas formalmente en el SSOT del dominio antes de emitir los entregables.
   - 4. `01_glosario/terminos-compartidos.md` — Conceptos transversales (`Itemplan`, `Partida`, `Jerarquía Madre/Hija`).
   - 5. `01_glosario/dominios/usuarios.md` — Roles RBAC y scopes JWT para permisos.
   - 6. `01_glosario/terminos-generales.md` — Siglas e infraestructura (AWS, SAP, RPA, BSS, etc.).
   - ⚠️ **Aislamiento de Dominio:** No mezclar terminología de dominios distintos. Si una historia afecta más de un dominio, dividirla o usar `shared_dependencies`.
4. **Alineación Técnica y Lineamientos CoE (`02_contexto/`)**:
   - Consulta `02_contexto/stack-tecnologico.md` y `02_contexto/target-springboot-aws-to-be.md` para el diseño de DTOs camelCase, OpenAPI y PostgreSQL DDL.
   - Consulta los lineamientos aplicables en `02_contexto/lineamientos_coe/` (`Gobierno API.md`, `CoE Seguridad.md`, `Lineamiento DevSecOps.md`, `CoE Observabilidad.md`, etc.) e incorpora sus directivas en las consideraciones técnicas.

---

### 2. Generación de la Suite de Entregables (`05_historias/<codigo>/`)

Cada historia debe generarse dentro de su carpeta dedicada: `05_historias/<codigo_historia>/`:

1. **Entregable Unificado para Aprobación (`<codigo>.md`):**
   - Basado en `03_plantillas/plantilla-unificada-docs-as-code.md`.
   - Frontmatter YAML estructurado (`id`, `title`, `domain`, `applicable_business_rules`, `shared_dependencies`, etc.).
   - Estructura de 5 Secciones:
     * 1. Historia de Usuario (Como / Quiero / Para)
     * 2. Reglas de Negocio (RN categorizadas: Bloqueante, Validación, Transición con códigos MSG)
     * 3. Especificación Técnica (Roles/Scopes, Endpoints OpenAPI, Tablas SQL impactadas, Eventos Kafka)
     * 4. Criterios de Aceptación BDD (Gherkin estricto: `@smoke`, `@happy_path`, `@negative`, `@validation`)
     * 5. Requisitos No Funcionales y Criterios DoR / DoD

2. **Entregable Funcional Detallado (`<codigo>-funcional.md` y `.html`):**
   - Para Product Owners, Analistas Funcionales, UX/UI y QA.
   - ⚠️ **REGLA DE FRONTERA:** NUNCA incluir entidades de BD (entities, tablas, DDL, JPA).
   - 10 Secciones completas: Declaración, Necesidad y Matriz de campos, Reglas de Negocio, Flujo Operativo Mermaid, Prototipos/Estados To-Be, Escenarios Operativos, Criterios BDD Gherkin, Evidencias visuales As-Is, Dependencias, Quality Gates.
   - Generar el visor interactivo `<codigo>-funcional.html` utilizando la plantilla oficial `03_plantillas/plantilla-visor-funcional.html`.

3. **Entregable Técnico Detallado (`<codigo>-tecnica.md` y `.html`):**
   - Para Backend (Spring Boot 3 / Java 21), Frontend (Angular 17+), DevOps y Arquitectura Cloud.
   - 11 Secciones: Alcance General, Datos de Infraestructura/Kafka, Tabla de Errores de Salud (`/actuator/health`), Narrativa Técnica con premisas `{Servicio}: code--> {code}:message->{message}`, Matriz de Endpoints y Parámetros, Payloads JSON (200, 400, 404, 409, 500), Matriz de Sincronización S3/Kafka/BD, Modelo de Datos PostgreSQL DDL, Diagrama de Secuencia E2E en Mermaid nativo, Quality Gates Técnicos.
   - Generar el visor interactivo `<codigo>-tecnica.html` utilizando la plantilla oficial `03_plantillas/plantilla-visor-tecnico.html`.

4. **Copiar Evidencias Visuales:**
   - Copiar las imágenes de `04_borradores/<codigo>/assets/` a `05_historias/<codigo>/assets/`.

---

### 3. Reglas Poka-Yoke de Diagramas Mermaid Nativo

- 🚫 **Cero herramientas externas:** Todo diagrama debe estar embebido directamente en sintaxis Mermaid nativa (`flowchart`, `sequenceDiagram`, `erDiagram`).
- 🛡️ **Sintaxis Blindada (Evitar errores de lexer / parse errors):**
  - **Nodos de inicio y fin:** Usar siempre `id(["🟢 Inicio"])` y `id(["🔴 Fin"])` (forma de estadio con corchete y paréntesis único). **NUNCA** escribir `id(([...]))`.
  - **Nodos con texto complejo:** Envolver siempre el texto entre comillas dobles: `id["Texto con : o caracteres especiales"]`, `condicion{"¿Aprobado?"}`.
  - **Subgrafos:** Usar comillas dobles en títulos con espacios o caracteres especiales: `subgraph G1 ["1. Integratel"]`.

---

### 4. Guardado, Matrices por Dominio y Notificación
1. **Escritura de Entregables:** Escribe todos los archivos de la suite en `05_historias/<codigo_historia>/` y copia las evidencias a `05_historias/<codigo_historia>/assets/`.
2. **Actualización de Matrices (Anti-Conflictos Git):**
   - Registra la historia hija con estado `Generated` en la matriz de su respectivo dominio: `02_contexto/matrices/matriz_<dominio>.csv` (ej. `matriz_fija.csv`, `matriz_usuarios.csv`), vinculándola a su épica o historia madre (`parent_epic`).
   - En el catálogo macro `02_contexto/matriz_procesos_operaciones.csv`, si la historia madre ya cuenta con todas sus hijas refinadas, verifica que su estado figure como `Consolidado en matriz_<dominio>.csv (HU-[DOM]-XXX)`. **Nunca insertar filas intermedias en la matriz maestra para no alterar índices de otros colaboradores**.
3. **Notificación al Usuario:** Notifica al usuario proporcionando los enlaces directos en formato Markdown a los archivos generados.


