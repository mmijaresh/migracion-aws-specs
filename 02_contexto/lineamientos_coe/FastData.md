# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Lineamiento > Acceso a Azure Cosmos DB desde redes virtuales
**Ruta original:** `Lineamiento/Acceso a Azure Cosmos DB desde redes virtuales.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/fast-data/guideline/db-from-vnet/

# Acceso a Azure Cosmos DB desde redes virtuales

Fecha: 12-08-2024 14:50 

# Configuración de Acceso a Azure Cosmos DB desde Redes Virtuales (VNet)

**** **** **** **** | VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
**** **** **** **** | 1.0 | 12/08/2024 | Creación del documento | Mayron Curay |

# 1. Descripción General

Azure Cosmos DB es una base de datos NoSQL distribuida globalmente que permite alta disponibilidad y baja latencia. Para mejorar la seguridad, se puede restringir el acceso a tu instancia de Cosmos DB para que solo las instancias dentro de redes virtuales específicas (VNet) puedan conectarse a ella. Esto se logra configurando las opciones de red y, opcionalmente, usando endpoints privados para proporcionar una capa adicional de seguridad. 

# 2. Proposito

Puede configurar las cuentas de Azure Cosmos DB para permitir el acceso solo desde una subred específica de una red virtual de Azure. Para limitar el acceso a una cuenta de Azure Cosmos DB con conexiones desde una subred de una red virtual: 

- Habilite el punto de conexión de servicio para Azure Cosmos DB para enviar la identidad de la subred y de la red virtual a Azure Cosmos DB. 

- Agregue una regla en la cuenta de Azure Cosmos DB para especificar la subred como origen desde el cual se puede tener acceso a la cuenta.

---

# SECCION: Lineamiento > Optimizacion de Table Storage
**Ruta original:** `Lineamiento/Optimizacion de Table Storage.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/fast-data/guideline/table-storage-opt/

# Optimización de Table Storage

Fecha: 14-05-2024 16:45 

# Lineamientos para Optimizar Azure Table Storage.

Autor: Agustin Martinez
Frente: Fast Data - COETI 

# Marco teórico.

Azure table storage es una solución NOSQL de almacenamiento, que hace uso de tablas tipo clave/valor. Cada item es representado por una fila que contiene columnas para los campos de la data. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/table-storage-opt/Image1.jpg) 

Sin embargo, no se deje engañar pensando que Azure Table storage es similar a una tabla relacional en una base de datos. Azure table permite almacenar data semi-estructurada. Todos los registros de la tabla tienen una clave primaria compuesta de una (partition key and row key). Cuando usted modifica la data en la tabla existe una columna de tipo timestamp la cual almacena la fecha y hora de cuando se modificó el dato. Azure table storage no maneja el concepto de claves foráneas, relaciones, procedimientos almacenados, vistas u otros objetos que usted maneja normalmente en una base de datos relacional.
Para asegurar el rápido acceso, Azure Table storage, particiona la data. El particionamiento es un mecanismo para agrupar registros relacionados, basandose en una propiedad o partition key. Las filas que comparten el mismo partition key, son almacenadas juntas. El particionamiento no solo ayuda a organizar la data, sino que tambien ayuda a mejorar la escalabilidad y el rendimiento mediante ciertos métodos:
    *    Las particiones son independientes unas de otras, y pueden crecer o reducirse según las filas agregadas o eliminadas. Una tabla puede tener varias particiones.
    *    Cuando usted busca datos, usted puede incluir el campo Partition Key en los criterios de búsqueda. Esto ayuda a reducir el volumen de datos examinados para mejorar el rendimiento y reducir la cantidad de registros I/O necesarios para encontrar los datos. 

La clave en Azure Table Storage compromete 2 elementos. La partition Key que identifica a que grupo de registros pertenece la fila y el Row Key, el cual es único por cada fila en la misma partición. Si una aplicación agrega una nueva fila a la tabla, Azure asegura que la fila está ubicada en la posición correcta en la tabla. Este esquema permite a las aplicaciones rápidamente optimizar las consultas que identifican a cada registro. 

# Optimización de datos transaccionales para una tabla de Azure Table Storage.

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

# Requisitos

Crear un grupo de recursos con los siguientes componentes:
* Azure Table Storage
* Azure Storage Account (Habilitado Hierchical Namespace)
* Azure Data Factory
* Azure Databricks workspace 

# Procedimiento.

## Creación de linked service en Data Factory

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

# Creación de notebook en Databricks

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

## Crear los DataSets en Azure Data Factory.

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

## Crear el flujo de datos.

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
1
```

```
* Settings => Notebook path: [path a su notebook]

```
|  |  |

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

## Ejecute el pipeline.

Ejecute el flujo de datos desde Data Factory, debe generarse en Azure table storage 2 nuevas tablas llamadas VOMTicketValidateH (historico) y VOMTicketValidateT (transaccional). 

En la tabla transaccional tendrá los datos actuales y en la otra tabla tendrá los datos históricos. [Previous
              
              
                Rutina web scraping para multimedia](https://backstage.genesiswebapps.net/docs/default/component/fast-data/guideline/web-scrapping-rout/) [Next
              
              
                Herramienta de Migracion](https://backstage.genesiswebapps.net/docs/default/component/fast-data/guideline/migration-tool/)

---

# SECCION: Lineamiento > Herramienta de Migracion
**Ruta original:** `Lineamiento/Herramienta de Migracion.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/fast-data/guideline/migration-tool/

# Migration Tool

Fecha: 20-03-2023 19:49 

## Arquitectura

La Herramienta de migracion esta construida sobre Scio, el cual es una simplificacion de Apache Beaw, ademas de incluir otras fuentes que no estan soportadas directamente sobre Apache Beam como Azure Table Storage y Azure CosmosDB Core SQL API. 

Esta herramienta esta diseñada para correr sobre diferentes motores, como **Flink**, Spark, **Google Dataflow (serverless)**,  Amazon EMR, etc. Pero para el caso de especifico de Telefonica se ah decidido correrlo sobre **Flink**, debido a que es un motor moderno preparado para correr procesas batch y streaming, ademas de ser nativo de nube por lo que correrlo sobre Kubernetes (**AKS**) es relativamente sencillo, ademas de ya tener toda la expertice ganada en kubernetes por ser el estandar de cloud. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/migration-tool/MigrationTool-Arquitectura.png) 

## Kubernetes

Para poder correrlo sobre nube solo se necesita 2 cosas:
1. Operador de Flink Kubernetes, se hace 1 única vez
2. Crear 2 descriptores de Kubernetes:
    1. Un secreto con la difinicion del `FlinkDeployment`, la cadena de conexion, y el script para ejecutar. 
    2. Un `CronJob` que sera el encargado de desplegar el `FlinkDeployment` usando el script de ejecución a la hora definida dentro del `CronJob` 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/migration-tool/MigrationTool-k8s.png) 

# Entradas y destinos soportados

Entradas:
1. MongoDB
2. Azure CosmosDB Core SQL API
3. Azure Table Storage
4. Google BigTable 

## Destinos

1. MongoDB 
2. Postgresql 
3. JSon en Azure Blob Storage 

### Estandares de formato de salida en el Blob Storage

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
```

```
azfs://[tu_storage_accaunt]/[carpetas]/[YYYY-MM-DD_HHMMSS]/[NOMBRE_DE_TABLA]/part-[NOMBRE_DE_TABLA]_YYYY-MM-DD_HHMMSS_00000-of-00006.json  

azfs://[tu_storage_accaunt]/[carpetas]/[YYYY-MM-DD_HHMMSS]/[NOMBRE_DE_TABLA]/part-[NOMBRE_DE_TABLA]_YYYY-MM-DD_HHMMSS_00001-of-00006.json  

azfs://[tu_storage_accaunt]/[carpetas]/[YYYY-MM-DD_HHMMSS]/[NOMBRE_DE_TABLA]/part-[NOMBRE_DE_TABLA]_YYYY-MM-DD_HHMMSS_00002-of-00006.json  

azfs://[tu_storage_accaunt]/[carpetas]/[YYYY-MM-DD_HHMMSS]/[NOMBRE_DE_TABLA]/part-[NOMBRE_DE_TABLA]_YYYY-MM-DD_HHMMSS_00003-of-00006.json  

azfs://[tu_storage_accaunt]/[carpetas]/[YYYY-MM-DD_HHMMSS]/[NOMBRE_DE_TABLA]/part-[NOMBRE_DE_TABLA]_YYYY-MM-DD_HHMMSS_00004-of-00006.json  

azfs://[tu_storage_accaunt]/[carpetas]/[YYYY-MM-DD_HHMMSS]/[NOMBRE_DE_TABLA]/part-[NOMBRE_DE_TABLA]_YYYY-MM-DD_HHMMSS_00005-of-00006.json

```
|  |  |

Ejemplo:
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/migration-tool/Pastedimage20230320194333.png)

---

# SECCION: Lineamiento > Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicacion On-Premises
**Ruta original:** `Lineamiento/Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicacion On-Premises.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/fast-data/guideline/guideline-blob-onpremise/

# Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicacion On-Premises

**Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicación On-Premises** 

**🔍 Descripción** 

Este lineamiento describe el proceso para poder subir archivos desde una aplicación on-premises hacia un blob storage en Azure. 

1. **REQUISITOS DE CONECTIVIDAD** 

🧱 **Componentes Clave** 

1. 

VPN (Site-to-Site o Point-to-Site). 
2. 

Azure Virtual Network (VNet) con subred dedicada para los private endpoints. 
3. 

Private Endpoint para Blob Storage. 
4. 

Azure Blob Storage (Privado). 

🛠️ **Solicitudes de Implementación requeridas** 

1. Segmento de red en caso el Proyecto no tenga asignado alguno. Responsable: Area de Operaciones/Networking 
2. Establecimiento de peering connection o emparejamiento de subredes entre virtual networks (del Proyecto y de la VPN). Responsable: Area de Ingeniería. 
3. Reglas de firewall (segmento de red origen hacia destino IP y Puerto). Responsable: Gerencia de Seguridad/Seguridad Perimetral 
4. Enrutamiento de red virtual origen a subnet o red LAN origen hacia la red destino (Cloud). Responsable: Area de Operaciones/Networking 
5. Permisos en el firewall del servidor de Daas para obtener comunicacion con el dominio [https://login.microsoftonline.com/](https://urldefense.com/v3/__https:/login.microsoftonline.com/__;!!EJ3n55FBLexp1rhr!7v-e64YdMw1PtAqB3wVXgK2OOUXnBinKsJTgI0DtKYGE4GqkGjW2utTaelS4VWIZhcdKzrfLqEOHW4GcAeW2FAPk-yTkPxi0L29C0xkD-g$). Responsable: Gerencia de Seguridad/Seguridad Perimetral 
6. Validaciones. Responsable: Area de Ingenieria 

💡 **Notas** 

Es el Líder Técnico quien deberá realizar las solicitudes especificadas a los responsables de cada área. Una vez completado los requisitos de conectividad, el entregable por los responsables deberá ser la dirección IP privada del blob storage con el nombre para realizar las respectivas pruebas. Cabe señalar que el punto 5 ya se encuentra habilitado permamentemente pero en caso se tuviera problemas de conectividad validarlo nuevamente. 

1. **AUTENTICACION POR SERVICE PRINCIPAL** 

**🔑 Prerrequisitos** 

1. Tener un **Azure Blob Storage** creado. 
2. Crear un **Service Principal (Aplicación de Azure AD)** en el directorio deseado. 

**📂 Creación del Service Principal** 

**✅ 1. Crear el Service Principal (App Registration)** 

1. Ir al portal de Azure: [portal.azure.com](https://portal.azure.com/). 
2. Dirigirse a **Azure Active Directory** > **Registros de aplicaciones (App registrations)** > **Nuevo registro (New registration)**. 
3. La nomenclatura a considerar sería la siguiente ->  **SP-{aplicación}-to-blobstorage-{entorno}**. Ejemplo: **SP-daas-to-blobstorage-dev**. 
4. Dejar el tipo de cuenta como **Cuentas en este directorio organizacional solamente (Single tenant)** si no se necesita acceso fuera del tenant. 
5. Dar click en **Registrar**. 

**✅ 2. Obtener credenciales del Service Principal** 

1. Ir a la aplicación recién creada y navega a **Certificados y secretos (Certificates & secrets)**. 
2. Hacer clic en **Nuevo secreto de cliente (New client secret)**. 
3. Asignar una descripción y una duración. Luego, dar clic en **Agregar**. 
4. **Copiar el valor del secreto** inmediatamente, ya que no se podrá ver nuevamente. 

**✅ 3. Asignar permisos al Blob Storage con el rol Storage Blob Data Contributor** 

1. Ir al recurso de tu **Blob Storage** en el portal de Azure. 
2. Elegir un contenedor específico para el permiso. 
3. Dirigirse a **Control de acceso (IAM)** > **Agregar asignación de roles (Add role assignment)**. 
4. 

Elegir el rol: 

- Storage Blob Data Contributor. 
5. 

Hacer clic en **Siguiente** y luego en **Seleccionar miembros (Select members)**. 
6. Buscar el nombre del **Service Principal** (el nombre según la nomenclatura especificada) y seleccionar. 
7. En la pestaña **Condiciones**, hacer clic en **Agregar condición**. 
8. Hacer clic en **Agregar acción** y luego seleccionar todas excepto Eliminar un blob. Finalmente, dar clic en Seleccionar. 
9. 

Hacer clic en **Compilar expresión**, seleccionar lo siguiente: 

- Origen de atributo: **Recurso**. 

- Atributo: **Nombre del Contenedor**. 

- Operador: **StringEquals**. 

- Seleccionar opción: **Valor**. 

- Valor: **Nombre del Blob**. 
10. 

Clic en Guardar. 

**📐 Arquitectura General** 

(![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/guideline-blob-onpremise/Imagen1.jpg)) 

**📂 Proceso de renovación y actualización del Client Secret** 

**✅ 1. Definición** 

Procedimiento estándar para la renovación y actualización del Client Secret de un Service Principal en Azure, para asegurar la continuidad operativa y el cumplimiento de las políticas de seguridad. 

**✅ 2. Alcance** 

Este proceso aplica a todos los Service Principals de aplicaciones on-premise que desean autenticarse y autorizarse en un blob storage de Azure. 

**✅ 3. Funciones y Responsabilidades** 

1. Generar y renovar el Client Secret según las políticas de seguridad establecidas, teniendo como responsables: 

- Desarrollo y Certificación: **Ingeniería** 
- Producción: **Operaciones (Cloud)** 

1. Hay que asegurar que los Client Secret expirados sean revocados y eliminados (duración del Service principal de un año). 

**✅ 4. Procedimiento de Renovación** 

**4.1 Generación del Nuevo Client Secret** 

1. Iniciar sesión en **Azure Portal** o **Azure CLI**. 
2. Identificar el Service Principal que requiere renovación. 
3. Generar un nuevo Client Secret con una vigencia según las políticas internas: 

```
1
```

```
az ad sp credential reset --name "service-principal-name" --end-date "YYYY-MM-DD"

```
|  |  |

**4.2 Comunicación y Distribución** 

1. Notificar a los equipos responsables sobre la renovación. 

- Desarrollo y Certificación: **Owner de la Aplicación (Project Leader)**. Ejemplo: Project Leader de DAAS para el caso de DAAS Streaming**.** 
- Producción: **Operaciones (Cloud)** 

1. Instrucciones para transferir el nuevo Client Secret.
    1. Envío al responsable por correo electrónico el archivo con el Client Secret comprimido con contraseña segura.
    2. Envío al responsable a través de la mensajería de Microsoft Teams la contraseña del archivo comprimido. 

**4.3 Actualización en Aplicaciones** 

1. Modificar la configuración de las aplicaciones o pipelines afectados para utilizar el nuevo Client Secret. La modificación se debe realizar en un solo archivo de configuración para todos los proyectos para un mejor tiempo de ejecución del cambio de secreto. 
2. Desplegar y validar la actualización en entornos de prueba antes de producción. 
3. Confirmar la correcta autenticación en todos los servicios dependientes. 

**4.4 Revocación del Client Secret Anterior** 

1. Hay que confirmar que todas las aplicaciones han sido actualizadas con el nuevo Client Secret. 
2. Revocar y eliminar el Client Secret anterior: 

```
1
```

```
az ad sp credential delete --id "credential-id" --name "service-principal-name"

```
|  |  |

1. **DEPURACIÓN DEL BLOB STORAGE** 

**🔑** Para realizar un auto borrado de archivos en un Blob Storage de Azure, lo más sencillo y recomendado es usar Azure Lifecycle Management. 

**📂 Pasos para la depuración de archivos** 

1. Ir al Storage Account en Azure. 
2. En el panel izquierdo, selecciona "Data Management" > "Lifecycle Management". 
3. Haz clic en "Add a rule". 
4. Configurar la regla de esta manera:
    - Scope: "Limit blobs with filters" (si se quiere limitar a un contenedor o prefijo).
    - Blob Type: Block blobs (generalmente).
    - Rule actions:
        - Delete blob si el blob tiene más de X días desde su última modificación.
        - Ingresar la cantidad de días establecidos según lo requiera el proyecto. Responsable: Líder Técnico. 
5. Guardar la regla.