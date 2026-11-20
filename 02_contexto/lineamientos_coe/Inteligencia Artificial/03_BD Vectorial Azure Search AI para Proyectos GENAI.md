---
title: "BD Vectorial Azure Search AI para Proyectos GENAI"
module: "Inteligencia Artificial"
source_html: "03.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es la Inteligencia artificial"](https://backstage.genesiswebapps.net/docs/default/component/artificial-intelligence/overview/artificial-intelligence/)

---

# **BD Vectorial Azure Search AI para Proyectos GENAI**[](03_BD%20Vectorial%20Azure%20Search%20AI%20para%20Proyectos%20GENAI.md)

**Versión 1.0 - Fecha: 12/02/2025 - Autor: Christian Garcia Reyes**

**1. Introducción**

**Propósito**

Lineamientos técnicos para la implementación y gestión de la base de datos vectorial **Azure AI Search**, estableciéndola como la BD por defecto recomendada por el **Centro de Excelencia (COE) en Inteligencia Artificial** para proyectos de **IA Generativa**.

**Alcance**

Aplicable a proyectos de IA Generativa que implementen:

- **Chatbots con RAG** (Retrieval-Augmented Generation)
- **Sistemas de recomendación o análisis de sentimientos**
- **Procesamiento de lenguaje natural (NLP)**
- **Búsqueda semántica y documentales**
- **Visión artificial y aplicaciones con embeddings de imagen**

**Justificación**

Azure AI Search es la solución recomendada por su capacidad de:

- Soportar búsquedas vectoriales y semánticas optimizadas.
- Integrarse con modelos de IA y Azure OpenAI.
- Gestionar datos no estructurados de manera eficiente.
- Escalar según la demanda con un control avanzado de costos y rendimiento.

**2. Lineamientos Técnicos**

**a. Selección de SKU por Ambiente**

| **Ambiente** | **SKU Recomendado** | **Características** |
| --- | --- | --- |
| No Producción (Desarrollo y Pruebas) | Basic | 15GB, hasta 1M de documentos, 15 unidades de índice, 25MB/s |
| Producción (Uso Moderado) | Basic o Standard S1 | 15GB, hasta 2M de documentos, 50 unidades de índice, 100MB/s |
| Producción (Alta Carga o Crítico) | Standard S1 | 15GB, hasta 2M de documentos, 50 unidades de índice, 100MB/s |

**b. Escalabilidad**

- Habilitar **escalamiento automático** según uso de CPU y volumen de consultas.
- Definir **número de réplicas** según concurrencia esperada (mínimo 2 en producción para alta disponibilidad).

**c. Optimización**

- Optimizar en la creación de columnas en los indices
- Antes de seleccionar una configuración, utilizar la [**Calculadora de Precios de Azure**](https://azure.microsoft.com/en-us/pricing/calculator/).

**3. Monitoreo**

- Contactar al equipo de **Operaciones** para el monitoreo, configuración de alertas y dashboards.

**4. Seguridad**

**Redes Seguras**

- La comunicación con la BD vectorial debe de realizarse por medio de **Private Endpoints** para conexiones seguras con servicios internos.
- **Cifrado de Datos**: Azure AI Search usa cifrado **AES-256** y soporta **TLS 1.2/1.3** por defecto.

**Control de Acceso**

- Gestionar permisos con el equipo de **Operaciones**.
- Uso de **User Managed Identities** para integración con otros servicios cloud, y definir un flujo de renovación de tokens.

**5. Disponibilización y Pipeline**

**Para garantizar una implementación eficiente y controlada, la disponibilización de la Base de Datos Vectorial en Azure AI Search se gestiona a través de pipelines automatizados en los siguientes entornos:**

| Ambiente | Enlace |
| --- | --- |
| Productivo | https://devopstdp.eastus2.cloudapp.azure.com/job/gestioniac_prod/job/bd-searchai/ |
| No Productivo | https://devopstdp.eastus2.cloudapp.azure.com/job/gestioniac_cert/job/bd-searchai/ |

**Responsabilidades**

- **Producción: Responsabilidad del equipo de Operaciones**
- **No Productivo: Responsabilidad del equipo de ingenieria**  

**6. Conclusión**

Este documento establece a **Azure AI Search** como la **base de datos vectorial por defecto** para proyectos de IA Generativa dentro del COE de Inteligencia Artificial. La aplicación de estos lineamientos garantiza una implementación segura, escalable y eficiente, facilitando la creación de soluciones avanzadas con búsqueda semántica y vectorial.
