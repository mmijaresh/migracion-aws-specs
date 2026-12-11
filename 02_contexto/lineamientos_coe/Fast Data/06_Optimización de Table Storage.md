---
title: "Optimización de Table Storage"
module: "Fast Data"
source_html: "06.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Optimización de Table Storage[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Fecha: 14-05-2024 16:45

# Lineamientos para Optimizar Azure Table Storage.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Autor: Agustin Martinez
Frente: Fast Data - COETI

# Marco teórico.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Azure table storage es una solución NOSQL de almacenamiento, que hace uso de tablas tipo clave/valor. Cada item es representado por una fila que contiene columnas para los campos de la data.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image1.jpg)

Sin embargo, no se deje engañar pensando que Azure Table storage es similar a una tabla relacional en una base de datos. Azure table permite almacenar data semi-estructurada. Todos los registros de la tabla tienen una clave primaria compuesta de una (partition key and row key). Cuando usted modifica la data en la tabla existe una columna de tipo timestamp la cual almacena la fecha y hora de cuando se modificó el dato. Azure table storage no maneja el concepto de claves foráneas, relaciones, procedimientos almacenados, vistas u otros objetos que usted maneja normalmente en una base de datos relacional.
Para asegurar el rápido acceso, Azure Table storage, particiona la data. El particionamiento es un mecanismo para agrupar registros relacionados, basandose en una propiedad o partition key. Las filas que comparten el mismo partition key, son almacenadas juntas. El particionamiento no solo ayuda a organizar la data, sino que tambien ayuda a mejorar la escalabilidad y el rendimiento mediante ciertos métodos:
    *    Las particiones son independientes unas de otras, y pueden crecer o reducirse según las filas agregadas o eliminadas. Una tabla puede tener varias particiones.
    *    Cuando usted busca datos, usted puede incluir el campo Partition Key en los criterios de búsqueda. Esto ayuda a reducir el volumen de datos examinados para mejorar el rendimiento y reducir la cantidad de registros I/O necesarios para encontrar los datos.

La clave en Azure Table Storage compromete 2 elementos. La partition Key que identifica a que grupo de registros pertenece la fila y el Row Key, el cual es único por cada fila en la misma partición. Si una aplicación agrega una nueva fila a la tabla, Azure asegura que la fila está ubicada en la posición correcta en la tabla. Este esquema permite a las aplicaciones rápidamente optimizar las consultas que identifican a cada registro.

# Optimización de datos transaccionales para una tabla de Azure Table Storage.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

La **gestión del ciclo de vida de los datos**, conocida también como Database Lifecycle Management (DLM), consiste en la realización y/o mejora de una base de datos y todo lo que ésta abarca desde un enfoque técnico y empresarial, de forma que se puedan **tratar y
gestionar** los datos de una determinada forma, dándoles así un **valor y utilidad** que pueda ser aplicado en empresas y organizaciones.

En ese sentido, el objetivo de una tabla transaccional es almacenar los datos más utilizados tanto en lectura como en escritura. Mientras que los datos cuyo es uso es esporádico y corresponden a tiempos históricos, es recomendable almacenarlos en una tabla cuyo objetivo sea el almacenamiento histórico.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image2.jpg)

En el caso de table storage es necesario definir una regla que defina los datos que son transaccionales (datos actuales) de los datos que van a ser almacenados en una tabla histórica.
Por ejemplo, un criterio puede ser que basado en la fecha de creación del registros, todas las filascreadas en el año en curso pertenecen a la tabla transaccional y los registros creados en años pasados deberán moverse a la tabla histórica.

Una vez que contamos con el criterio de segregación de datos es necesario cumplir con un flujo de 4 fases:

1. Utilizando Data Factory, exportar todos los datos de Azure Table Storage a una cuenta de almacenamiento de Azure Storage (ADLG2) en formato parquet.
2. Utilizando databricks, tomar el archivo parquet completo y particionar los datos en conjuntos de datos históricos y transaccionales.
3. Utilizando Data Factory, leer los archivos parquet históricos y cargarlos a una tabla histórica en Azure Table Storage.
4. Utilizando Data Factory, leer los archivos parquet transaccionales y cargarlos a una tabla transaccional en Azure Table Storage.

En un flujo de datos debe verse algo similar a esto:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image3.jpg)

# Requisitos[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Crear un grupo de recursos con los siguientes componentes:
* Azure Table Storage
* Azure Storage Account (Habilitado Hierchical Namespace)
* Azure Data Factory
* Azure Databricks workspace

# Procedimiento.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

## Creación de linked service en Data Factory[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

- Linked Service a Azure Table Storage.
        * Name: AzureTableStorage_VOMTicketValidate
        * Connect via integration runtime: AutoresolveIntegrationRuntime
        * Authentication method: Account Key
        * Storage account name: [Nombre de su cuenta de almacenamiento]
        * Storage account Key: [Key 1 generado en Access Key del Storage Account]
        * Endpoint sucix: core.windows.net+

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image4.jpg)

- Linked Service a Azure Storage Data Lake Gen 2
        * Name: AzureDataLakeStorage_bronze
        * Connect via Integration Runtime: AutoResolveIntegrationRuntime
        * AuthenticationType: Account key
        * Azure subscription: [Seleccione su suscripción de Azure]
        * Storage account name: [Seleccione su cuenta de almacenamiento que tenga un contenedor Azure Data Lake Gen 2]

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image5.jpg)

- Linked Service a Azure Databricks.
        * Name: AzureDatabricks
        * Connect via Integration Runtime: AutoResolveIntegrationRuntime
        * Azure subscription: [Seleccione su suscripción de Azure]
        * Databricks workspace: [Seleccione el nombre de su workspace de Databricks]
        * Select cluster: New Job cluster
            * Authentication Type: Access token
            * Access Token: [Genere un token desde su perfil personal de databricks en la opción Developer]
            * Cluster versión: 10.4 LTS (Spark 3.2.1, Scala 2.12)
            * Cluster node type: Standard_DS3_v2
            * Python version: 3
            * Worker options: Autoscaling min 1 max 5

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image6.jpg)

# Creación de notebook en Databricks[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Ingrese a la consola de Databricks y en su carpeta home cree un notebook llamado “filter_table”

En dicho notebook configure el lenguaje de programación como Python

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image7.jpg)

Y coloque en siguiente código:

Reemplace los valores de:
    * Storage_account_name: Nombre de su cuenta de almacenamiento donde tiene el contenedor de Azure Data Lake Gen 2
    * Storage_account_key: Key 1 de su cuenta de almacenamiento
    * Storage_container_name: Nombre de su contenedor de tipo Azure Data Lake Gen 2

from pyspark.sql.functions import min,max

storage_account_name="@your_account_name"

storage_account_key="@your_account_key"

storage_container_name="@your_container_name"

date_filter='2024-05-01'

spark.conf.set("fs.azure.account.key.{}.dfs.core.windows.net".format(storage_account_name),storage_account_key)

file_location = "abfss://{}@{}.dfs.core.windows.net/".format(storage_container_name,storage_account_name)

df = spark.read.parquet(file_location + "/complete")

df_history = df.where("DateRegister<'{}'".format(date_filter))

df_transactional = df.where("DateRegister>='{}'".format(date_filter))

df_history.write.mode("overwrite").format("parquet").save(file_location + "/history")

df_transactional.write.mode("overwrite").format("parquet").save(file_location + "/transactional")

El Código de referencia filtra los datos a partir de una fecha de corte. En este caso los datos cuyo valor del campo DateRegister sea menor a la fecha de filtro, se almacenarán en la historia y los datos con valor en el campo DateRegister mayor a la fecha de filtro se almacenarán en la tabla transaccional.

## Crear los DataSets en Azure Data Factory.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

- storageaccount_parquet: Dataset de tipo parquet
    * Linked Service: AzureDataLakeStorage_bronze
    * File path: bronze/@dataset().folder/@dataset().filename
    * Compression type: snappy
    * Parametros: folder (string), filename (string)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image8.jpg)

- storageaccount_table: Dataset de tipo Azure Table Storage
    * Linked service: Azure Table Storage_VOMTicketValidate
        * Table: @dataset().table_name
        * Parametros: table_name (String)

## Crear el flujo de datos.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Para crear el flujo de datos es necesario crear 3 objetos de tipo CopyData y un objeto de tipo Databricks Notebook.

- **TableStorage2Parquet:** Lee la tabla de table storage y guarda los datos en formato parquet dentro del contenedor de Azure Data Lake Storage Gen 2
    * General => Name: TableStorage2Parquet
    * Source => source dataset: storageaccount_table
        * Table_name: VOMTicketValidate
        * Use query: Table

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image9.jpg)

- Sink => Sink dataset: storageaccount_parquet
        * Folder: complete
        * Filename: vomticketvalidate.parquet

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image10.jpg)

- **FilterData:** Ejecuta el notebook de databricks para partir la data en histórico y transaccional.
    * **General => Name:** FilterData
        * **Azure Databricks**=> Databricks linked service: AzureDatabricks

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image11.jpg)

```
```

```
```

| 1 | * Settings => Notebook path: [path a su notebook] |
| --- | --- |

- **Parquet2HistoryAzureTableStorage:**
    * **Source** => source dataset: storageaccount_parquet
        * **Folder:** history
        * **Filename:** *.parquet
        * **File path type:** Wildcard file path
        * **Wildcard paths:** bronze/history/*.parquet

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image12.jpg)

- Sink => storageaccount_table.
            * Table_name: VOMTicketValidateH
            * Insert type: Replace
            * Partition key value selection: Use sink column
            * Partition key column: PartitionKey
            * Row key value selection: Use sink column
            * Row key column: RowKey

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image13.jpg)

- **Parquet2TransactionalAzureTableStorage:**
    * **Source** => source dataset: storageaccount_parquet
        * **Folder:** transactional
        * **Filename:** *.parquet
        * **File path type:** Wildcard file path
        * **Wildcard paths:** bronze/ transactional/*.parquet

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image14.jpg)

- Sink => storageaccount_table.
            * Table_name: VOMTicketValidateT
            * Insert type: Replace
            * Partition key value selection: Use sink column
            * Partition key column: PartitionKey
            * Row key value selection: Use sink column
            * Row key column: RowKey

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image15.jpg)

## Ejecute el pipeline.[](06_Optimizaci%C3%B3n%20de%20Table%20Storage.md)

Ejecute el flujo de datos desde Data Factory, debe generarse en Azure table storage 2 nuevas tablas llamadas VOMTicketValidateH (historico) y VOMTicketValidateT (transaccional).

En la tabla transaccional tendrá los datos actuales y en la otra tabla tendrá los datos históricos.
