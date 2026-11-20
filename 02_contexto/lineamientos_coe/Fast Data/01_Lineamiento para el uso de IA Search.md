---
title: "Lineamiento para el uso de IA Search"
module: "Fast Data"
source_html: "01.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Lineamiento para el uso de IA Search[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

Fecha: 03-09-2024 13:14

Todas las organizaciones dependen de la información para tomar decisiones, responder preguntas y funcionar con eficacia. El problema para la mayoría de las organizaciones no es la falta de información, sino el reto de encontrar y extraer la información del enorme conjunto de documentos, bases de datos y otras fuentes en las que se almacena la información.

Por ejemplo, supongamos que una agencia de viajes especializada en organizar viajes a ciudades de todo el mundo. Con el tiempo, la empresa ha acumulado una enorme cantidad de información en documentos como folletos, así como reseñas de hoteles enviadas por los clientes. Estos datos son una valiosa fuente de información para las agencias de viajes y los clientes a la hora de planificar sus viajes, pero el enorme volumen de datos puede dificultar la búsqueda de información relevante para responder a una pregunta concreta de un cliente.

Para hacer frente a este desafío, la agencia de viajes puede utilizar Azure AI Search para implementar una solución en la que los documentos se indexan y enriquecen mediante el uso de habilidades de IA para facilitar la búsqueda.

## Carga batch[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

La carga batch de AI Search permite leer gran cantidad de documentos almacenados en una cuenta de almacenamiento de Azure y esos datos no estructurados indexarlos en AI Search para las posteriores búsquedas.
La solución requiere los siguientes recursos en su suscripción Azure:
•   Azure AI Search, que gestionará la indexación y las consultas.
•   Azure AI Services, que proporciona servicios de IA para habilidades que su solución de búsqueda puede utilizar para enriquecer los datos de la fuente de datos con conocimientos generados por IA.
•   Una cuenta de almacenamiento con un contenedor blob en el que se almacenan los documentos que se van a buscar.

### Crear el recurso de AI Search.[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

1. Mediante un navegador web, ingrese a la página [https://portal.azure.com](https://portal.azure.com/) con sus credenciales de Azure.
2. Ingrese a un grupo de recursos y presione el botón +Create resource , en la barra de búsqueda escriba, Azure AI Search.  Y configure los parámetros:
a.  Subscription: Seleccione la suscripción
b.  Resource grupo: Seleccione el grupo de recursos al que va a pertenecer.
c.  Service name: Ingrese un nombre del servicio.
d.  Location: Seleccione una ubicación. Note que los recursos de AI Search y Azure AI Services deben estar en la misma ubicación.
e.  Pricing tier: Basic
3. Revise el overview del recurso creado.

### Crear el recurso de Azure AI Services.[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

Azure AI Services utilizará a este recurso para enriquecer los datos del almacén de datos con información generada por IA.

1. En el mismo grupo de recursos donde se creo AI Search, se debe agregar el recurso de AI Services con los siguientes parámetros:
a.  Resource grupo: Seleccione el grupo de recursos al que va a pertenecer.
b.  Service name: Ingrese un nombre del servicio.
c.  Region: Seleccione una ubicación. Note que los recursos de AI Search y Azure AI Services deben estar en la misma ubicación.
d.  Name: Un nombre único
e.  Pricing tier: Standard S0

### Crear el recurso de Storage Account.[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

1. En el mismo grupo de recursos donde se creo AI Search, se debe agregar el recurso de Storage Account con los siguientes parámetros:
a.  Subscription: Seleccione la suscripción
b.  Resource grupo: Seleccione el grupo de recursos al que va a pertenecer.
c.  Storage account name: Nombre único
d.  Region: Elige una region disponible
e.  Performance: Standard
f.  Replication: LRS
g.  Advanced: Allow enabling anonymous access on individual containers.

### Prepare el app en Visual Studio Code[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

Desarrollarás tu aplicación de búsqueda utilizando Visual Studio Code. Los archivos de código para su aplicación se han proporcionado en un repositorio de GitHub.
1.  Inicia Visual Studio Code
2.  Clona el repositorio [https://github.com/MicrosoftLearning/mslearn-knowledge-mining](https://github.com/MicrosoftLearning/mslearn-knowledge-mining)

### Carga de documentos a Azure Storage[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

Ahora que dispone de los recursos necesarios, puede cargar algunos documentos en su cuenta Azure Storage.
1.  En Visual Studio Code, en el panel Explorador, expanda la carpeta Labfiles\01-azure-search y seleccione UploadDocs.cmd.

Crea un contenedor

```
```

```
```

| 1 2 3 4 5 6 7 | az storage container create \ --account-name $AZURE_STORAGE_ACCOUNT \ --subscription $AZURE_SUBSCRIPTION \ --name margies \ --auth-mode key \ --account-key $AZURE_STORAGE_KEY \ --public-access blob |
| --- | --- |

Carga los PDF

```
```

```
```

| 1 2 3 4 5 6 | az storage blob upload-batch \ -d margies \ -s data \ --account-name $AZURE_STORAGE_ACCOUNT \ --auth-mode key \ --account-key $AZURE_STORAGE_KEY |
| --- | --- |

### Indexa los documentos[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

Ahora que los documentos se encuentran cargados en una cuenta de almacenamiento, podemos crear una solución de búsqueda.
1.  En el portal de azure, ingresa al recurso de AI Search en la página de Overview y selecciona Import data.
2.  En la opción Connect to your data, en la lista de fuentes selecciona Azure Blob Storage y completa los valores de:
* a.    Data Source: Azure Blob Storage
* b.    Data source name: margies-data
* c.    Data to extract: Content and metadata
* d.    Parsing mode: Default
* e.    Connection string: Selecciona la conexión existente con el contenedor creado
* f.    Managed identity authentication: None
* g.    Container name: margies
* h.    Blob folder: Dejalo en blanco
* i.    Description: Brochures and revistas en Margie’s Travel web site.
3.  Nex => Add cognitive skills
4.  En la sección Attach Azure AI Service, selecciona el recurso AI Services resource
5.  5.  En la sección Add enrichments
•   Cambia Skillset name a margies-skillset
•   Selecciona Enable OCR and merge all text into merged_content field.
•   Asegúrate que Source data field esta configurado como merged_content
•   Deja Enrichment granularity level as Source field
•   Select the following enriched fields
o   Extract location names=location
o   Extract key phrases= keyphrases
o   Detect language = languaje
o   Generate tags from images= imageTags
o   Generate captions from images = imageCaption
•   Cambie el nombre de indice a margies-index
•   Asegúrate que Key este configurado como metadata_storage_path y deja el campo Suggester name en blanco y el campo Search mode como default.
•   Configura los campos según la tabla
6.  Cambie el Indexer name a margies-indexer.
7.  Deje el Scheduler configurado como Once
8.  Expande la pestaña Advanced y asegúrate que Base-64 encode keys
9.  Selecciona Submit para crear el data source, skillset, index, and indexer, el indexer se ejecuta automáticamente el cual:
a.  Extrae la metadata de los documentos
b.  Ejecuta el conjunto de habilidades cognitivas para generar campos enriquecidos adicionales.
c.  Asigna los campos extraídos al índice.
10. En el lado izquierdo, vea la página Indexadores, que debería mostrar el recién creado margies-indexer. Espere unos minutos.

### Busca los documentos.[](01_Lineamiento%20para%20el%20uso%20de%20IA%20Search.md)

Ahora que tenemos el índice, podemos buscar datos dentro de él.
1.  En la opción Overview selecciona Search Explorer
2.  Ingresa a Query String e ingresa * y selecciona Search

Esta consulta recupera todos los documentos del índice en formato JSON. Examine los resultados y observe los campos de cada documento, que contienen el contenido del documento, metadatos y datos enriquecidos extraídos por las habilidades cognitivas que haya seleccionado.
3.  En el menú selecciona JSON view y modifícalo para obtener el número de documentos obtenidos

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 | {    "search": "*",    "count": true  }  {    "search": "*",    "count": true,    "select": "metadata_storage_name,metadata_author,locations"  }  {    "search": "New York",    "count": true,    "select": "metadata_storage_name,keyphrases"  }  {    "search": "New York",    "count": true,    "select": "metadata_storage_name",    "filter": "metadata_author eq 'Reviewer'"  } |
| --- | --- |
