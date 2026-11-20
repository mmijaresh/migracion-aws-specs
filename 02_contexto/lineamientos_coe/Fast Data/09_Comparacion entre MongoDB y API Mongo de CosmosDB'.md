---
title: "Comparacion entre MongoDB y API Mongo de CosmosDB'"
module: "Fast Data"
source_html: "09.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Comparacion entre MongoDB y API Mongo de CosmosDB'[](09_Comparacion%20entre%20MongoDB%20y%20API%20Mongo%20de%20CosmosDB%27.md)

Fecha: 07-03-2023 19:41

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](09_Comparacion%20entre%20MongoDB%20y%20API%20Mongo%20de%20CosmosDB%27.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 27/02/2023 | creación del lineamiento | Juan Garcia |

# 2. PROPÓSITO[](09_Comparacion%20entre%20MongoDB%20y%20API%20Mongo%20de%20CosmosDB%27.md)

El presente documento tiene como propósito realizar un comparativo entre las caracteristicas de MongoDB y API Mongo de CosmosDB.

# 3. TABLA COMPARATIVA[](09_Comparacion%20entre%20MongoDB%20y%20API%20Mongo%20de%20CosmosDB%27.md)

| Caracteristica | MongoDB | Api MongoDB |
| --- | --- | --- |
| **Elección de proveedores de nube** | **Si** - AWS, Azure y Google Cloud, incluidos clústeres de varias nubes que abarcan las tres plataformas en la nube | **No** |
| **Admite todas las funciones de MongoDB con compatibilidad total con aplicaciones** | **Si** - Corre nativo MongoDB | **No** - Reclama compatibilidad con API v4.2, en realidad más cerca de 3.6.Sin código del lado del servidor MongoDB.Falla en más del 66 % de las pruebas de compatibilidad |
| **Acceso a la última versión de MongoDB** | **Si** - Ejecute la última versión de MongoDB o cualquier versión anterior compatible | **No** - Reclamaciones de compatibilidad con la API v4.2; muchas funciones no son compatibles, algunas con limitaciones significativas |
| **Nivel gratuito** | **Sí** - Almacenamiento: 5 GB; Memoria RAM: Variable | **Limitado** - Solo por las primeras 400 RU/s. Sin espacio aislado, por lo que no hay forma de evitar costos si el uso aumenta más allá del límite de 400RU/s |
| **Migración en vivo** | **Sí** | **Solo para cuentas elegibles** |
| **Elección de la configuración de la instancia** | **Sí** - Clases y tamaños de instancias múltiples | **No** - Configuración basada en el rendimiento aprovisionado. No hay forma de seleccionar de forma independiente las configuraciones de hardware subyacentes |
| **Compatibilidad con transacciones ACID de varios documentos de MongoDB** | **Sí** | **Limitado** - Las transacciones de varios documentos solo se admiten dentro de una única colección no fragmentada; falla en casi todas las pruebas de transacción de MongoDB |
| **Soporte de tipo de datos SON** | **BSON** (JSON binario) **JSON** regular + largos, dobles, flotantes, decimales, fechas y horas | **BSON** Algunos tipos de datos tienen restricciones, incluida la incapacidad de modificarlos una vez establecidos |
| **Tamaño máximo del documento** | 16mb | 2mb |
| **Esquema JSON para controles de gobierno de datos** | **Si** | **No** - Todos los controles de esquema deben estar escritos en el nivel de la aplicación. |
| **Búsqueda de texto integrada y consultas gráficas** | **Sí** - Pipeline de agregación de MongoDB y Atlas Search | Sin búsqueda de texto integrada |
| **Consulta integrada de datos en el almacenamiento de objetos en la nube** | **Sí** - Atlas Data Lake | **No** |
| **Archivo en línea** Nivele automáticamente los datos de la base de datos al almacenamiento de objetos en la nube | **Si** | **No** |
| **Combinar datos con combinaciones y uniones para consultas de análisis** | **Si** | **No** |
| **Recomendaciones automáticas de rendimiento** | **Sí** - Asesor de rendimiento con recomendaciones de esquemas e índices | **No** |
| **Lecturas cubiertas - Consultas enviadas a múltiples réplicas para una latencia baja constante** | **Sí** | **No** |
| **Pausar y reanudar clústeres** | **Sí** | **No** |
| **Explorador de datos** | **Sí** - Directamente en la interfaz de usuario de Atlas o a través de MongoDB Compass | **Si** |
| **Conectividad basada en SQL** | **Sí** - Conector MongoDB para Business Intelligence | **Sí** - Las consultas SQL nativas requieren una instancia separada de Cosmos DB con API SQL; no hay forma de ejecutar consultas SQL directamente en una instancia de Cosmos DB utilizando la API de imitación de MongoDB. Power BI y Qlik Sense permiten consultas de análisis SQL |
| **Visualización de datos nativos sin herramientas de BI de terceros** | **Sí** - Gráficos MongoDB | No |
| **Base de datos compatible con implementaciones locales e híbridas** | **Sí** - MongoDB Enterprise Avanzado | No |
| **Base de datos integrable con sincronización para dispositivos móviles** | **Sí** - Sincronización de dispositivos MongoDB Atlas | No |
