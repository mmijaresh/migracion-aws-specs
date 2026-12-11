---
title: "Modelos de Analítica"
module: "CoE Analitica"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Seguridad Corporativa?](02_%C2%BFQu%C3%A9%20es%20Seguridad%20Corporativa.md)
- [Roadmap](03_Roadmap.md)

---

# **Modelos de Analítica**[](04_Modelos%20de%20Anal%C3%ADtica.md)

- Definir la arquitectura en base a los objetivos, KPIs identificados, tipos de datos, fuentes de datos, almacenamiento y herramientas de procesamiento.

Al definir el alcance se debe considerar.

**Usuarios clave:** Entrevistar a los usuarios finales para comprender las preguntas que desean responder con los datos.

**KPIs:** Identificar los indicadores clave de rendimiento (KPIs) relevantes para el área de negocio.

**Datos relevantes:** Seleccionar las entidades y métricas específicas necesarias para el análisis.

**Granularidad:** Decidir el nivel de detalle de los datos (por ejemplo, diario, semanal, por cliente, por transacción, etc.).

**Dimensiones:** Determinar las dimensiones de análisis, como tiempo, ubicación, productos, clientes, etc.

**Tipos de Datos**: Determina los tipos de datos que manejarás (estructurados, semiestructurados, no estructurados).

**Fuentes de Datos**: Identifica todas las fuentes de datos, como bases de datos, APIs, etc.

**Almacenamiento**: Decide si usarás un Data Mart, Data Warehouse, Data Lake, o una combinación de ambos.

**Herramientas de Procesamiento**: Elige herramientas para el procesamiento de datos en batch y en tiempo real, como Hadoop, Spark, Kafka, etc.

- Elaborar e implementar el modelo de datos incluyendo políticas de seguridad para datos sensibles.

Para diseñar el modelo de datos se debe considerar.

**Modelo estrella:** Una tabla de hechos central rodeada de tablas de dimensiones.

**Modelo copo de nieve:** Tablas de dimensiones más normalizadas para reducir redundancias.

**Modelo lakehouse:** Mezcla de características de data lake y data warehouse.

**Modelo galaxia:** Varias tablas de hechos que comparten dimensiones comunes.

**Modelo dimensional:** Basado en hechos y dimensiones, como el modelo estrella pero más flexible.

**Tablas principales:**

**Hechos:** Datos numéricos y métricas (ventas, ingresos, cantidad, etc.).

**Dimensiones:** Información descriptiva utilizada para filtrar y agrupar los datos (fechas, productos, clientes, regiones, etc.).

- En la implementación del modelo de datos se debe establecer claves primarias y foráneas para garantizar la integridad referencial. Configurar índices y particiones para optimizar el rendimiento de las consultas.

**Plataforma de almacenamiento**

- Bases de datos relacionales (SQL Server, PostgreSQL, MySQL).

- Sistemas de almacenamiento masivo (Amazon Redshift, Snowflake, BigQuery).

**Optimización:** Crear índices, particiones y vistas materializadas para mejorar el rendimiento.

**Validación y pruebas**

**Revisión de datos:** Comparar los datos con las fuentes originales para garantizar precisión.

**Pruebas con usuarios:** Validar que los usuarios finales puedan responder sus preguntas clave con los datos disponibles.

**Rendimiento:** Probar la velocidad de consulta para garantizar tiempos de respuesta adecuados.

- Conectar el modelo de datos a herramientas de análisis y visualización.

**Visualización y análisis**

- Conectar a herramientas de análisis y visualización (Power BI, Tableau, Looker, etc.).

- Crear dashboards y reportes interactivos para facilitar la toma de decisiones.

- Supervisar la carga y uso para detectar problemas de rendimiento o calidad de datos.

**Mantenimiento y evolución**

**Monitoreo:** Supervisar la carga y uso para detectar problemas de rendimiento o calidad de datos.

**Actualizaciones:** Ajustar el modelo según las necesidades cambiantes del negocio.

**Documentación:** Mantener documentación clara sobre el diseño, los procesos ETL y el propósito de la estructura de almacenamiento de datos.
