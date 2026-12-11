---
name: generar-historia-usuario
description: Activar cuando el usuario solicite generar, procesar o estructurar una Historia de Usuario (HU / US) completa en formato Markdown corporativo a partir de un archivo de borrador/input, los flujos de procesos en 02_contexto/flujos/ y el glosario del sistema en 01_glosario/.
---

# Habilidad: Generación Automatizada de Historias de Usuario (Docs-as-Code)

Esta habilidad automatiza la creación de Historias de Usuario de estándar profesional para migraciones a AWS y arquitecturas cloud target (Spring Boot 3, Angular 17+, PostgreSQL Aurora, Kafka MSK). Procesa un archivo borrador (`04_borradores/<codigo>/<codigo>-input.md`), consulta el flujo de procesos en `02_contexto/flujos/`, valida las reglas y mensajes en `01_glosario/`, alinea lineamientos técnicos y CoE en `02_contexto/` y genera la suite de entregables en `05_historias/<codigo>/`.

---

## Flujo de Trabajo y Reglas de Ejecución

Cuando el usuario solicite generar o actualizar una Historia de Usuario (ej: *"Generar historia HU-XXX"*, *"Actualizar historia HU-XXX"*, *"Regenerar HU-XXX con correcciones"*):

### 0. Detección Inteligente de Modo (Limpia vs. Incremental)

El agente debe verificar previamente si la carpeta de destino `05_historias/<codigo>/` ya existe en el disco:

* **Modo A: Generación Limpia desde Cero (Cold Generation)**
  - **Condición:** La carpeta `05_historias/<codigo>/` **NO existe** (es una historia nueva o el analista funcional eliminó intencionalmente la suite completa previa para reconstruirla en limpio) O el usuario solicita explícitamente *"generar desde cero"* / *"generar limpia"*.
  - **Comportamiento:** Genera toda la suite completa desde cero conforme a los pasos 1 al 4.
* **Modo B: Regeneración Incremental con Anclaje a Línea Base (Warm / Delta Generation)**
	- **Condición:** La carpeta `05_historias/<codigo>/` **YA existe**.
	- **Comportamiento:**
		1. La IA DEBE leer primero `05_historias/relacion_historias_estado.csv`.
		2. Si `no_modificar_funcional == true` para ese ID, la IA tiene **prohibido** modificar los archivos `-funcional` (salvo orden expresa). Solo puede actualizar `<codigo>-tecnica.md`.
		3. Para los archivos permitidos, carga la versión previa, compara diferencias y aplica una **edición quirúrgica** (delta estricto), preservando el resto del documento intacto.	
---

### 1. Ingesta y Cruce Semántico (Paso 1 y 2)
1. **Identificar y leer el archivo de entrada**:
   - Ubicación estándar: `04_borradores/<codigo>/<codigo>-input.md` y evidencias en `04_borradores/<codigo>/assets/`.
   - Lee el archivo utilizando `view_file`.
   - **Lectura del Frontmatter YAML:** Parsea los campos `domain`, `applicable_business_rules` y `prerequisites`.
   - **Regla de dominios compartidos:** `domain` puede ser un string o una lista (`[fija, mas_despliegue]`). Si es lista, preservar y propagar ambos dominios al borrador y a la historia final.
2. **Consulta Obligatoria de Flujos de Procesos (`02_contexto/flujos/`)**:
   - Antes de redactar la historia, consulta el flujo del proceso correspondiente en `02_contexto/flujos/<dominio>/<flujo>.md`.
   - Si el flujo declara `domain` con múltiples dominios, tratarlo como flujo compartido y reflejar esa misma condición en la HU (`domain` y/o `shared_dependencies`).
   - Hereda directamente los swimlanes (actores), secuencia de estados (máquina de 8 estados), compuertas de decisión lógica y puntos de integración asíncrona.
3. **Validación en el Glosario SSOT (`01_glosario/`) - Prioridad de Resolución**:
   - 1. `02_contexto/flujos/<dominio>/<flujo>.md` — Proceso, actores y transiciones.
   - 2. `01_glosario/dominios/<dominio>.md` — Términos del Bounded Context.
   - 3. `01_glosario/insumos/<dominio>/` — Repositorio de datos maestros estables del dominio (catálogos y parámetros base de referencia). El contenido es abierto por dominio y puede incluir cualquier dato estructural necesario para construir flujos/historias con consistencia, indexación local y cero alucinación.
   - 4. `01_glosario/reglas_negocio/<dominio>.md` y `01_glosario/reglas_negocio/globales.md` — Reglas de negocio (`RN-XXX`) y mensajes oficiales (`MSG-XXX`). Si el borrador dictamina nuevas reglas de negocio no catalogadas, aplica la habilidad `alinear-reglas-negocio` para centralizarlas formalmente en el SSOT del dominio antes de emitir los entregables.
   - 5. `01_glosario/terminos-compartidos.md` — Conceptos transversales (`Itemplan`, `Partida`, `Jerarquía Madre/Hija`).
   - 6. `01_glosario/terminos-generales.md` — Siglas e infraestructura (AWS, SAP, RPA, BSS, etc.).
   - 7. `01_glosario/dominios/usuarios.md` — Roles RBAC y scopes JWT para permisos.
   - ⚠️ **Aislamiento de Dominio:** No mezclar terminología de dominios distintos. Si una historia afecta más de un dominio, dividirla o usar `shared_dependencies`.
4. **Alineación Técnica y Lineamientos CoE (`02_contexto/`)**:
   - Consulta `02_contexto/stack-tecnologico.md` y `02_contexto/target-springboot-aws-to-be.md` para el diseño de DTOs camelCase, OpenAPI y PostgreSQL DDL.
   - Consulta los lineamientos aplicables en `02_contexto/lineamientos_coe/` (`Gobierno API.md`, `CoE Seguridad.md`, `Lineamiento DevSecOps.md`, `CoE Observabilidad.md`, etc.) e incorpora sus directivas en las consideraciones técnicas.

---

### 2. Generación de la Suite de Entregables (`05_historias/<codigo>/`)

Cada historia debe generarse dentro de su carpeta dedicada: `05_historias/<codigo_historia>/`:

1. **Estado Inicial Obligatorio:**
   - Todo entregable generado por esta habilidad debe nacer estrictamente con `status: Generated` en su Frontmatter YAML (tanto en `<codigo>.md`, `<codigo>-funcional.md` como en `<codigo>-tecnica.md`).
   - En los visores interactivos HTML, el badge superior de estado debe renderizarse como:
     `<span class="inline-flex items-center px-2.5 py-1 rounded-md text-xs font-semibold bg-blue-100 text-blue-800">Generado</span>`

2. **Entregable Unificado para Aprobación (`<codigo>.md`):**
   - Basado en `03_plantillas/plantilla-unificada-docs-as-code.md`.
   - Frontmatter YAML estructurado (`id`, `title`, `domain`, `status: Generated`, `applicable_business_rules`, `shared_dependencies`, etc.).
   - Estructura de 5 Secciones:
     * 1. Historia de Usuario (Como / Quiero / Para)
     * 2. Reglas de Negocio (RN categorizadas: Bloqueante, Validación, Transición con códigos MSG)
     * 3. Especificación Técnica (Roles/Scopes, Endpoints OpenAPI, Tablas SQL impactadas, Eventos Kafka)
     * 4. Criterios de Aceptación BDD (Gherkin estricto: `@smoke`, `@happy_path`, `@negative`, `@validation`)
     * 5. Requisitos No Funcionales y Criterios DoR / DoD
     * 🌐 **Documentos Relacionados / Trazabilidad:** Todo enlace a entregables hermanos debe escribirse estrictamente relativo (`[HU-XXX-funcional.md](HU-XXX-funcional.md)` o `./HU-XXX-funcional.md`), NUNCA con prefijos de protocolo (`file:///`) ni rutas absolutas de disco.

3. **Entregable Funcional Detallado (`<codigo>-funcional.md` y `.html`):**
   - Para Product Owners, Analistas Funcionales, UX/UI y QA.
   - Frontmatter YAML con `status: Generated` y `last_updated: <YYYY-MM-DD>`.
   - ⚠️ **REGLA DE FRONTERA:** NUNCA incluir entidades de BD (entities, tablas, DDL, JPA).
   - 10 Secciones completas: Declaración, Necesidad y Matriz de campos, Reglas de Negocio, Flujo Operativo Mermaid, Prototipos/Estados To-Be, Escenarios Operativos, Criterios BDD Gherkin, Evidencias visuales As-Is, Dependencias, Quality Gates.
   - 🌐 **Portabilidad de Evidencias y Flujos (Sección 9 y Trazabilidad):** Toda referencia a capturas o evidencias debe apuntar estrictamente a `assets/<imagen>` (ej: `[imagen.png](assets/imagen.png)` o `![Alt](assets/imagen.png)`). Enlaces a flujos deben ser relativos (`../../02_contexto/flujos/...`). Queda prohibido cualquier enlace absoluto o con `file:///`.
   - Generar el visor interactivo `<codigo>-funcional.html` utilizando la plantilla oficial `03_plantillas/plantilla-visor-funcional.html`.

4. **Entregable Técnico Detallado (`<codigo>-tecnica.md` y `.html`):**
   - Para Backend (Spring Boot 3 / Java 21), Frontend (Angular 17+), DevOps y Arquitectura Cloud.
   - Frontmatter YAML con `status: Generated` y `last_updated: <YYYY-MM-DD>`.
   - 11 Secciones: Alcance General, Datos de Infraestructura/Kafka, Tabla de Errores de Salud (`/actuator/health`), Narrativa Técnica con premisas `{Servicio}: code--> {code}:message->{message}`, Matriz de Endpoints y Parámetros, Payloads JSON (200, 400, 404, 409, 500), Matriz de Sincronización S3/Kafka/BD, Modelo de Datos PostgreSQL DDL, Diagrama de Secuencia E2E en Mermaid nativo, Quality Gates Técnicos.
   - Generar el visor interactivo `<codigo>-tecnica.html` utilizando la plantilla oficial `03_plantillas/plantilla-visor-tecnico.html`.

5. **Copiar Evidencias Visuales:**
   - Copiar las imágenes de `04_borradores/<codigo>/assets/` a `05_historias/<codigo>/assets/`.

---

### 3. Principio de Regeneración con Anclaje a Línea Base (Inmutabilidad Textual y Anti-Drift)

Cuando se solicite volver a generar o corregir una historia cuya carpeta `05_historias/<codigo>/` ya existe previamente (por ejemplo, tras observaciones del analista funcional o del equipo revisor de Integratel):

1. 🏛️ **Carga Obligatoria de la Línea Base:**
   - El agente **DEBE** leer previamente los archivos existentes en `05_historias/<codigo>/<codigo>-funcional.md` y `<codigo>-tecnica.md`.
   - La versión existente en disco constituye la **Línea Base Oficial**.
2. 🚫 **Prohibición Absoluta de Paráfrasis o Reescritura Global (Anti-Drift):**
   - Está terminantemente prohibido parafrasear, reescribir frases, reordenar columnas o filas de tablas, o reestructurar diagramas en secciones que **NO** hayan sido observadas.
   - El revisor de Integratel necesita contrastar un `diff` limpio en herramientas como Git, Jira o Confluence donde únicamente resalten las líneas puntualmente corregidas.
3. 🎯 **Edición Quirúrgica / Delta Estricto:**
   - Si la observación fue: *"Ajustar la longitud máxima del campo X en la matriz de controles"* o *"Modificar la condición de RN-XXX"*, la IA debe aplicar la modificación **exclusivamente en esa tabla o regla**.
   - El restante 95%+ del documento debe preservarse carácter por carácter tal como estaba en la Línea Base.
4. 📝 **Bitácora de Control de Cambios en la Cabecera:**
   - Al regenerar una historia existente, se debe incluir en la cabecera (bajo los metadatos de la historia) una nota explícita de trazabilidad:
     `> **Control de Cambios (Ajuste Post-Observación):** [Resumen conciso del ajuste aplicado, ej: Se corrigió validación de RN-SIT-005 según observación de Integratel. Resto de secciones preservadas sin alteraciones.]`
   - El campo `last_updated` del YAML DEBE actualizarse obligatoriamente con la fecha actual del sistema en formato `YYYY-MM-DD` al momento de ejecutar la habilidad.

---

### 4. Reglas Poka-Yoke de Calidad (Diagramas Mermaid y Portabilidad de Rutas)

#### 4.1 Diagramas Mermaid Nativo
- 🚫 **Cero herramientas externas:** Todo diagrama debe estar embebido directamente en sintaxis Mermaid nativa (`flowchart`, `sequenceDiagram`, `erDiagram`).
- 🛡️ **Sintaxis Blindada (Evitar errores de lexer / parse errors):**
  - **Nodos de inicio y fin:** Usar siempre `id(["🟢 Inicio"])` y `id(["🔴 Fin"])` (forma de estadio con corchete y paréntesis único). **NUNCA** escribir `id(([...]))`.
  - **Nodos con texto complejo:** Envolver siempre el texto entre comillas dobles: `id["Texto con : o caracteres especiales"]`, `condicion{"¿Aprobado?"}`.
  - **Subgrafos:** Usar comillas dobles en títulos con espacios o caracteres especiales: `subgraph G1 ["1. Integratel"]`.

#### 4.2 Portabilidad Estricta de Enlaces (Cero Rutas Absolutas)
- 🚫 **Prohibición Total de Rutas Absolutas:** NUNCA generes ni persistas rutas absolutas de ningún tipo dentro de los archivos Markdown (`.md`), HTML (`.html`) o CSV. Esto incluye: esquemas `file:///`, letras de unidad (`C:/`, `D:/`), rutas de carpetas de usuario (`/Users/...`, `/home/...`) o rutas fijas locales (`c:/GESOSIS/...`, `c:/projects/...`).
- ✅ **Portabilidad 100% Relativa:** Todo enlace dentro de un documento debe resolverse de forma estrictamente relativa a su propia ubicación en el repositorio:
  * A evidencias visuales: `assets/<imagen>` o `![Alt](assets/<imagen>)`.
  * A documentos hermanos en la misma carpeta: `<archivo>.md` (o `./<archivo>.md`).
  * A flujos del sistema: `../../02_contexto/flujos/<dominio>/<flujo>.md`.
  * A glosarios y reglas: `../../01_glosario/dominios/<dominio>.md`.
- ⚠️ **Distinción Crítica con el Chat:** La directiva de la IA sobre usar enlaces interactivos `file:///` aplica EXCLUSIVAMENTE al mensaje de respuesta en el chat con el usuario, NUNCA al contenido redactado y persistido dentro de los archivos del repositorio.

---

### 5. Guardado, Matrices por Dominio y Notificación
1. **Escritura de Entregables:** Escribe todos los archivos de la suite en `05_historias/<codigo_historia>/` y copia las evidencias a `05_historias/<codigo_historia>/assets/`.
   - **Recordatorio Modo A (Generación Limpia):** todos los archivos `.md` generados (`<codigo>.md`, `<codigo>-funcional.md`, `<codigo>-tecnica.md`) deben nacer con `last_updated: <YYYY-MM-DD>` inyectado con la fecha actual.
2. **Actualización de Matrices (Anti-Conflictos Git):**
   - Registra la historia hija con estado `Generated` en la matriz de su respectivo dominio: `02_contexto/matrices/matriz_<dominio>.csv` (ej. `matriz_fija.csv`, `matriz_usuarios.csv`), vinculándola a su épica o historia madre (`parent_epic`).
   - En el catálogo macro `02_contexto/matriz_procesos_operaciones.csv`, si la historia madre ya cuenta con todas sus hijas refinadas, verifica que su estado figure como `Consolidado en matriz_<dominio>.csv (HU-[DOM]-XXX)`. **Nunca insertar filas intermedias en la matriz maestra para no alterar índices de otros colaboradores**.
3. **Notificación al Usuario:** Notifica al usuario en el chat proporcionando los enlaces directos a los archivos generados (aquí en el diálogo interactivo sí se pueden usar enlaces de navegación del entorno).

---

### 6. Actualización Automática del Índice Local (Cero Tokens de Rastreo)

Como último paso de la generación o actualización (tras guardar los archivos), el agente debe ejecutar automáticamente el script de sincronización utilizando su entorno/herramienta de ejecución de código (Python/Bash):

`python scripts/sincronizar_relacion_historias.py`

Esto garantiza que el archivo `05_historias/relacion_historias_estado.csv` se mantenga actualizado con la existencia de los nuevos archivos y la fecha `last_updated` inyectada en el Frontmatter, sin requerir que el usuario interactúe con la terminal ni con Git.

