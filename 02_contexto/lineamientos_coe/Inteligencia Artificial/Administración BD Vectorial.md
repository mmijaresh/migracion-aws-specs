---
title: "Administración BD Vectorial"
module: "Inteligencia Artificial"
source_html: "05-1.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es la Inteligencia artificial"](https://backstage.genesiswebapps.net/docs/default/component/artificial-intelligence/overview/artificial-intelligence/)

---

# Administración BD Vectorial

**Lineamiento de Workflow para BD Vectorial (Azure AI Search)**

| **Versión** | **Fecha** | **Autor** |
| --- | --- | --- |
| 1.0 | 03/03/2025 | Hans Farro |

**1. Introducción**

**Propósito**

Establecer estándares técnicos y operativos para el workflow de backup y recuperación de componentes como indexer, index y data source de Azure AI Search.

**Alcance**

Aplicable a proyectos de Inteligencia Artificial que implementen:

- Chatbots con RAG
- Sistemas de recomendación o análisis de sentimientos
- Análisis de texto y NLP
- Aplicaciones de imágenes con visión artificial

**Justificación**

El workflow propuesto garantiza que todos los recursos aprovisionados en el Portal de Azure (Web) o mediante Azure CLI (Línea de comandos) estén correctamente documentados en archivos JSON. Estos archivos serán versionados y utilizados para recuperación en otros recursos o suscripciones.

---

**2. Directrices Técnicas**

**Nomenclaturas**

| **Componente** | **Formato de Nomenclatura** |
| --- | --- |
| Index | idx-{team}-{entity} |
| Indexer | idxr-{team}-{entity} |
| Data Source | ds-{team}-{data_source} |
| Skillset | skl-{team}-{type} |
| Repositorio Bitbucket No Productivo | ais-team-nonprod |
| Repositorio Bitbucket Productivo | ais-teams-prod |

**Leyenda:**

- team → Nombre de la mesa, tren o proyecto.
- entity → Tipo de datos almacenados (productos, clientes, tickets, etc.).
- data_source → Fuente de datos: Blob Storage (blob), Table Storage (tbs), CosmosDB (cdb), etc.
- type → Tipo de habilidad aplicada: Split, Sentiment, etc.

**Mantenimiento**

Los archivos de configuración de los componentes de Azure AI Search (Data Source, Indexer, Index y Skillset) serán gestionados en Bitbucket en formato JSON.

---

**3. Estructura de Trabajo con Azure AI Search en Bitbucket**

Para organizar cada componente del servicio dentro de los repositorios de Bitbucket, se sigue la siguiente estructura:

📂 config/ (Configuraciones para Azure AI Search)

│── 📂 datasource/   # Definición de la fuente de datos para la indexación

│── 📂 index/        # Definición del esquema del índice de búsqueda

│── 📂 indexer/      # Configuración del indexador

│── 📂 skillset/     # Habilidades de AI aplicadas en la indexación

📂 scripts/          # Automatización de procesos

📂 src/app/          # Código de la aplicación que consulta el servicio de búsqueda

---

**4. Workflow para Gestionar la BD Vectorial en Azure AI Search**

Este diagrama describe el flujo de trabajo para la implementación de una BD Vectorial en Azure AI Search, asegurando la gestión adecuada de cada componente:

![Workflo-admin-search-ai](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/artificial-intelligence/data/adminBDVectorial/assets/guideline/data/workflowAdminSearchAI.png)

1. **Fuente de Datos (Data Source)**

  1. **Función:** Proporciona los datos no estructurados que serán indexados y enriquecidos.
  2. **Ejemplo de Datos:** JSON, PDF, DOCX, imágenes con texto (OCR), etc.

2. **Autenticación**

  1. **Función:** Permite acceso seguro a Azure sin credenciales explícitas.
  2. **Configuración:** Se asigna una identidad administrada (Managed Identity) al servicio.
  3. **Pasos clave:**
    1. Habilitar Managed Identity en Azure AI Search.
    1. Asignar permisos adecuados (Blob Storage, CosmosDB, etc.).
    1. Usar identidad administrada en el código para autenticarse.

3. **Indexador (Indexer)**

  1. **Función:** Extrae datos desde la fuente y los transforma en documentos indexables.

4. **Índice (Index)**

  1. **Función:** Define la estructura de los datos indexados para consultas eficientes.

5. **Backup & Restore**

  1. **Función:** Realiza copias de seguridad y restauraciones mediante JSON almacenados en Bitbucket.
  2. **Automatización:** Uso de Jenkins para gestionar solicitudes del repositorio.

6. **Skillsets**

  1. **Función:** Aplica enriquecimiento de datos (ej. extracción de entidades, OCR, traducción).

7. **Programa Python Orquestador**

  1. **Función:** Automatiza la ejecución de procesos mediante Azure SDK para Python.

8. **Integración con Aplicaciones o Servicios AI**

  1. **Función:** Conectar Azure AI Search con soluciones como Azure OpenAI o Web Apps.

---

**5. Conclusión**

Este workflow cubre todos los aspectos clave de la gestión de una BD Vectorial en Azure AI Search, desde la ingesta de datos hasta su consulta enriquecida e integración con IA, asegurando escalabilidad, mantenimiento y recuperación eficiente.
