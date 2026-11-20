---
title: "Lineamiento de analitica en azure"
module: "Fast Data"
source_html: "02.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Lineamiento de analitica en azure[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Fecha: 06-09-2024 10:29

# Lineamientos para Construir una Arquitectura Analítica en la Nube de Azure[](02_Lineamiento%20de%20analitica%20en%20azure.md)

## Introducción[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Este documento proporciona una guía para construir una arquitectura de analítica en la nube de Azure, cubriendo los componentes principales y los mejores lineamientos para el diseño, implementación, seguridad y escalabilidad. La arquitectura está optimizada para manejar la ingesta, almacenamiento, procesamiento, análisis y visualización de grandes volúmenes de datos tanto en tiempo real como en lotes.

## 1. Componentes Clave de la Arquitectura[](02_Lineamiento%20de%20analitica%20en%20azure.md)

### 1.1 Ingesta de Datos[](02_Lineamiento%20de%20analitica%20en%20azure.md)

La ingesta de datos es el primer paso en el entorno de analítica. Para datos en tiempo real, se recomienda usar Azure Event Hubs o Azure IoT Hub, dependiendo de las fuentes de datos. Para la ingesta por lotes, Azure Data Factory es la mejor opción, ya que permite mover, transformar y orquestar los datos desde varias fuentes a un entorno centralizado.

### 1.2 Almacenamiento de Datos[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Para almacenar grandes volúmenes de datos, Azure Data Lake Storage (ADLS) es la solución más recomendada. Ofrece un almacenamiento altamente escalable, seguro y optimizado para cargas de trabajo de Big Data. Azure Blob Storage es una alternativa adecuada para almacenar datos no estructurados.

### 1.3 Procesamiento de Datos[](02_Lineamiento%20de%20analitica%20en%20azure.md)

El procesamiento de datos es una etapa crítica en la arquitectura. Para procesamiento distribuido y ETL, Azure Databricks es la opción preferida debido a su escalabilidad y compatibilidad con Apache Spark. Para procesamiento en tiempo real, se debe utilizar Azure Stream Analytics. Si se necesita integración entre análisis en tiempo real y por lotes, Azure Synapse Analytics es una solución todo en uno.

### 1.4 Almacenamiento de Datos Procesados[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Después del procesamiento, los datos estructurados o semiestructurados se almacenan en bases de datos para análisis posteriores. Azure SQL Database es la opción adecuada para datos estructurados, mientras que Azure Cosmos DB es ideal para datos NoSQL distribuidos globalmente.

## 2. Machine Learning e Inteligencia Artificial[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Una vez procesados, los datos pueden utilizarse para entrenar y desplegar modelos de Machine Learning. Azure Machine Learning permite la gestión de todo el ciclo de vida del modelo, desde el entrenamiento hasta la implementación. Los modelos pueden entrenarse utilizando datos almacenados en Azure Databricks o Synapse.

## 3. Visualización y Reporting[](02_Lineamiento%20de%20analitica%20en%20azure.md)

La visualización es clave para interpretar los datos y tomar decisiones. Power BI es la herramienta de visualización recomendada en Azure, ya que permite conectarse fácilmente a fuentes de datos como Azure SQL Database, Synapse y Data Lake Storage. Los dashboards interactivos de Power BI permiten realizar análisis en tiempo real.

## 4. Seguridad y Gobierno de Datos[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Es fundamental garantizar la seguridad y el gobierno de los datos. Azure Active Directory (Azure AD) proporciona una gestión centralizada de usuarios y permisos. Además, se recomienda utilizar Azure Key Vault para la gestión de secretos y certificados. Azure Policy y Monitor deben utilizarse para asegurar el cumplimiento normativo y la supervisión de la infraestructura.

## 5. Redes y Conectividad[](02_Lineamiento%20de%20analitica%20en%20azure.md)

La red es el componente que conecta todos los servicios en la nube. Azure Virtual Network (VNet) es el servicio de red recomendado para aislar y conectar los recursos en Azure. Para garantizar una conexión segura entre la nube y el entorno local, se pueden utilizar servicios como VPN Gateway o ExpressRoute.

## Costos referenciales[](02_Lineamiento%20de%20analitica%20en%20azure.md)

Para estimar los costos referenciales de una arquitectura analítica en la nube de Azure, necesitamos evaluar el uso de los servicios clave mencionados en la arquitectura. Los costos de Azure varían según la región, el uso, la configuración y la demanda, por lo que es importante tener en cuenta que esta es una aproximación basada en supuestos típicos. A continuación se desglosan los costos referenciales para los componentes de la arquitectura, asumiendo un uso moderado para una empresa mediana.

1. 

Ingesta de Datos
    •   Azure Event Hubs / IoT Hub:
    •   Event Hubs: Precio basado en el volumen de datos ingeridos.
    •   Costo aproximado: $0.028 por millón de eventos.
    •   Suposición: 10 millones de eventos por mes.
    •   Costo mensual: $0.028 × 10 = $0.28/mes.
    •   Azure Data Factory:
    •   Costo por movimiento de datos: Aproximadamente $1 por 1,000 ejecuciones de pipeline.
    •   Suposición: 30 ejecuciones diarias (900 ejecuciones al mes).
    •   Costo mensual: $0.90/mes.
    •   Total de Ingesta de Datos: $1.18/mes.

2. 

Almacenamiento de Datos

•   Azure Data Lake Storage (ADLS):
  •   Precio basado en la cantidad de datos almacenados y las transacciones.
  •   Costo aproximado de almacenamiento: $0.0184 por GB al mes.
  •   Suposición: 1 TB de datos almacenados.
  •   Costo mensual: $18.4/mes.
  •   Azure Blob Storage (para almacenamiento adicional):
  •   Costo aproximado: $0.0184 por GB al mes.
  •   Suposición: 500 GB de datos.
  •   Costo mensual: $9.2/mes.
  •   Total de Almacenamiento de Datos: $27.6/mes.

3. 

Procesamiento de Datos

•   Azure Databricks:
  •   Precio depende del tipo de clúster y las horas de ejecución. El uso general está basado en clústeres Standard y horas de procesamiento.
  •   Costo aproximado: $0.60 por DBU (Databricks Unit) para clúster estándar.
  •   Suposición: 10 horas al día en un clúster estándar de 4 nodos.
  •   Costo mensual: 10 horas × 30 días × 4 nodos × $0.60 = $720/mes.
  •   Azure Synapse Analytics:
  •   Costo de almacenamiento: $122.88 por TB al mes.
  •   Costo de procesamiento: $5 por hora por unidad de cómputo (DWU).
  •   Suposición: Uso de 100 DWUs durante 100 horas al mes.
  •   Costo mensual: $500 + $122.88 = $622.88/mes.
  •   Azure Stream Analytics (procesamiento en tiempo real):
  •   Costo aproximado: $0.11 por streaming unit por hora.
  •   Suposición: 2 streaming units, 24/7.
  •   Costo mensual: 2 × 730 horas × $0.11 = $160.60/mes.
  •   Total de Procesamiento de Datos: $1503.48/mes.

4. 

Almacenamiento Procesado (Warehouse)
    •   Azure SQL Database:
    •   Costo aproximado: $15 por DTU (Database Transaction Unit) en una base de datos estándar.
    •   Suposición: 200 DTUs.
    •   Costo mensual: 200 × $15 = $300/mes.
    •   Azure Cosmos DB:
    •   Costo aproximado: $0.008 por RU/s (Request Unit per second) por hora.
    •   Suposición: 10,000 RU/s para una base de datos NoSQL distribuida globalmente, 730 horas al mes.
    •   Costo mensual: 10,000 RU/s × 730 × $0.008 = $58.40/mes.
    •   Total de Almacenamiento Procesado: $358.40/mes.

5. 

Machine Learning e Inteligencia Artificial

•   Azure Machine Learning:
  •   Costo aproximado: $1.50 por hora de entrenamiento en una instancia de GPU.
  •   Suposición: 20 horas de entrenamiento al mes.
  •   Costo mensual: 20 × $1.50 = $30/mes.
  •   Total de Machine Learning: $30/mes.

6. 

Visualización y Reporting

•   Power BI:
  •   Power BI Pro: $9.99 por usuario/mes.
  •   Suposición: 10 usuarios.
  •   Costo mensual: 10 × $9.99 = $99.90/mes.
  •   Total de Visualización y Reporting: $99.90/mes.

7. 

Redes y Conectividad

•   Azure Virtual Network (VNet): Generalmente sin costo, pero el tráfico de salida se cobra.
  •   VPN Gateway:
  •   Costo aproximado: $140/mes por una conexión de VPN Gateway.
  •   Suposición: 1 conexión activa.
  •   Costo mensual: $140/mes.
  •   Total de Redes y Conectividad: $140/mes.

## Conclusión[](02_Lineamiento%20de%20analitica%20en%20azure.md)

La construcción de una arquitectura analítica en Azure proporciona una solución escalable y flexible para gestionar grandes volúmenes de datos. Siguiendo los lineamientos descritos en este documento, se puede diseñar una arquitectura robusta y segura que permite la ingesta, almacenamiento, procesamiento y análisis de datos en tiempo real y por lotes, con capacidades de machine learning y visualización avanzada.
