---
title: "Modelos Azure OpenAi"
module: "Inteligencia Artificial"
source_html: "06.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es la Inteligencia artificial"](https://backstage.genesiswebapps.net/docs/default/component/artificial-intelligence/overview/artificial-intelligence/)

---

# Modelos Azure OpenAi

**Criterios para la Selección de Modelos de GenAI Comercial**

**VERSIÓN DEL DOCUMENTO
*Versión 1.0 - Fecha: 10/02/2025 – Autor: John Garro León***

**1. Introducción**

Este documento establece los criterios clave para la selección del modelo de Inteligencia Artificial Generativa(Gen IA) adecuado según el caso, usando la nube de azure y openai

- **Propósito:** Establecer los criterios para tener en cuenta al momento de seleccionar el modelo a utilizar*.*
- **Alcance:** *Aplicable a los proyectos de IA Generativa.*
- **Justificación:** Es importante que se defina la actividad a realizar con IA Generativa y en base a ello considerar el modelo y otros criterios*.*

---

**2. Directrices Técnicas**

Este apartado describe los lineamientos técnicos para la selección del modelo, incluyendo SKU, escalabilidad y optimización. Los modelos recomendados provienen del Centro de Excelencia (CoE) de IA.

**Tabla de Modelos y Casos de Uso**

| **Categoría** | **Caso de Uso** | **Modelo Recomendado** | **Razón** |
| --- | --- | --- | --- |
| Generación de texto | Contenidos largos, informes | O1 / O3 | Alta precisión con capa de razonamiento |
| Generación de texto | Generar, respuestas rápidas | GPT-4o / GPT-4 | Alta precisión |
| Generación de imágenes | Creación de imágenes creativas | DALL-E 3 | Imágenes realistas y creativas |
| Conversaciones y chatbots | Interacción natural | GPT-4o | Equilibrio entre velocidad y calidad |
| Análisis y clasificación de texto | Procesamiento de documentos | GPT-4 | Bajo costo y alta velocidad |
| Text Embedding | Vectorización | Text-embedding-3-large | Eficiencia en textos largos |

---

**3. Monitoreo**

*Se recomienda utilizar **Azure Monitor** para acceder y visualizar datos históricos de uso de tokens y rendimiento.* 

*Este monitoreo estará a cargo del equipo de Operaciones de TI.*

---

**4. Criterios al momento de elegir un modelo**

- Rendimiento y Latencia
- Evaluar la capacidad de solicitudes por minuto (TPM) y la cantidad de tokens procesables.
- Considerar la latencia en la respuesta del modelo, especialmente en aplicaciones en tiempo real como chatbots o IVRs.
- Costo
- Pago por uso: Modelo flexible que permite pagar solo por los recursos consumidos, ideal para cargas de trabajo variables. Los costos se calculan según tokens de entrada y salida.
- Unidades de rendimiento aprovisionadas (TPU): Permiten reservar capacidad específica con costos predecibles. Las reservas pueden ser mensuales o anuales.
- Se recomienda utilizar la [Calculadora de precios de Microsoft Azure](https://azure.microsoft.com/en-us/pricing/calculator/) para estimar los costos antes de la implementación.
- Disponibilidad
- Se recomienda la región EAST_US_2 por baja latencia.
- En caso de falta de disponibilidad, optar por una zona con baja latencia hacia Perú.
- Integración
- Implementar Identity Management o gestión de tokens, definiendo tiempos de renovación según el caso de uso.

---

**6. Conclusión**

La selección del modelo en **Azure OpenAI** debe estar alineada con los objetivos específicos de cada caso de uso, priorizando un equilibrio entre precisión, eficiencia y costos.
