---
title: "Monitoreo de Tokens en Azure OpenAI"
module: "Inteligencia Artificial"
source_html: "07.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es la Inteligencia artificial"](https://backstage.genesiswebapps.net/docs/default/component/artificial-intelligence/overview/artificial-intelligence/)

---

# **Monitoreo de Tokens en Azure OpenAI**[](07_Monitoreo%20de%20Tokens%20en%20Azure%20OpenAI.md)

| **Versión** | **Fecha** | **Autor** |
| --- | --- | --- |
| 1.0 | 12/02/2025 | Christian Garcia Reyes |

1. 

# **Introducción**[](07_Monitoreo%20de%20Tokens%20en%20Azure%20OpenAI.md)

  - **Propósito:** Definir la arquitectura de monitoreo del uso de tokens en Azure OpenAI, para garantizar el control, optimización y gobernanza en el consumo de los modelos LLM.
  - **Alcance:** Definir la arquitectura de monitoreo del uso de tokens en Azure OpenAI para control, optimización y gobernanza. Se monitoreará el consumo de tokens por usuario, aplicación y modelo, además de costos y tendencias. Se integrarán herramientas como Azure Monitor y Log Analytics para análisis y alertas.
  - **Justificación:** El monitoreo de tokens en Azure OpenAI es clave para controlar costos y mejorar eficiencia. Permite detectar anomalías, optimizar recursos y garantizar cumplimiento de políticas. Facilita la toma de decisiones basada en datos y mejora la gobernanza del uso de IA en TDP.

2. 

# **Directrices Técnicas**[](07_Monitoreo%20de%20Tokens%20en%20Azure%20OpenAI.md)

Descripción de los lineamientos técnicos de la arquitectura como métricas, monitoreo, alertas y automatización.

| **Área** | **Lineamientos** |
| --- | --- |
| **Métricas Claves Definidas** | **Consumo de tokens por recurso:** Identificar el uso de tokens por cada instancia de Azure OpenAI.**Consumo de tokens por modelo:** Determinar qué modelos (GPT- 4, GPT-3.5, Codex, etc.) generan mayor demanda.**Usuarios y aplicaciones con mayor consumo:** Identificar los principales consumidores de tokens.**Tendencias de uso:** Análisis temporal del consumo de tokens para detectar patrones anómalos o ineficiencias.**Costo asociado al consumo:** Relacionar el uso de tokens con la facturación para una mejor gestión financiera. |
| **Alertas y Dashboard** | **Configuración de Alertas:****Consumo de tokens** excede umbral definido (ej. 100,000 tokens por hora).**Uso anómalo por usuario o aplicación** (ej. incremento inusual en un periodo corto de tiempo).**Costo acumulado** supera el presupuesto mensual.**Las alertas serán enviadas a:****Administradores de costos y gobernanza.** |

| **Área** | **Lineamientos** |
| --- | --- |
|  | **Equipos de desarrollo y operaciones.****Sistemas de respuesta automática** (Azure Logic Apps, Functions).**Dashboards de Monitoreo:****Se crearán dashboards** en New Relic para visualizar:**Consumo de tokens** por modelo y aplicación. **Comparativa de uso** entre diferentes periodos. **Costos asociados** al uso de OpenAI.**Alertas activas y recomendaciones** de optimización. |
| **Automatización y Reporting** | **Automatización:****Azure Logic Apps:** Enviar alertas automáticas y recomendaciones de optimización.**Azure Functions:** Generar reportes programados y aplicaracciones correctivas (ej. limitar acceso a usuarios que excedan el uso esperado).**Integración con New Relic:** Visualización avanzada de tendencias y patrones de consumo.**Reportes y Notificaciones:****Tendencias de consumo** semanal/mensual.**Análisis de costos** por aplicación y usuario.**Eficiencia en el uso de tokens** y recomendaciones de optimización.**Notificaciones de sobreuso** y recomendaciones de ajuste en configuraciones. |

1. 

# **Monitoreo**[](07_Monitoreo%20de%20Tokens%20en%20Azure%20OpenAI.md)

Para capturar y analizar estas métricas, se integrarán las siguientes herramientas nativas de Azure:
2. 

# **Herramientas Seleccionadas:**[](07_Monitoreo%20de%20Tokens%20en%20Azure%20OpenAI.md)

  1. **Azure Monitor**: Recolecta métricas y logs sobre el uso de tokens en los modelos de Azure OpenAI.
  2. **Application Insights**: Permite la instrumentación de aplicaciones para rastrear el uso de tokens en tiempo real.
  3. **Azure Log Analytics**: Almacena y procesa logs de consumo, permitiendo consultas avanzadas con Kusto Query Language (KQL).

3. 

**Azure Cost Management + Billing**: Proporciona informes detallados sobre costos y presupuestos asociados al uso de tokens.

4. 

# **Integración de Monitoreo:**[](07_Monitoreo%20de%20Tokens%20en%20Azure%20OpenAI.md)

  1. **Habilitar diagnósticos en Azure OpenAI** para capturar logs de uso.
  2. **Configurar Log Analytics** como repositorio central de datos.
  3. **Implementar consultas KQL** para extraer insights sobre consumo de tokens.
  4. **Visualizar métricas en dashboards** de Azure Monitor y New Relic.

5. 

**Conclusión**

La arquitectura propuesta permitirá un monitoreo detallado y automatizado del uso de tokens en Azure OpenAI, asegurando optimización de costos, gobernanza y control sobre los modelos LLM en uso. Su implementación permitirá a la organización evitar costos innecesarios y garantizar la sostenibilidad de las soluciones de IA Generativa.
