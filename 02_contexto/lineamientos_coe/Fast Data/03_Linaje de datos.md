---
title: "Linaje de datos"
module: "Fast Data"
source_html: "03.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Linaje de datos[](03_Linaje%20de%20datos.md)

Fecha: 22-08-2024 19:10

# Uso de Purview para Linaje de datos en Synapse[](03_Linaje%20de%20datos.md)

Microsoft Purview permite catalogar los activos de datos a través de una solución de analítica a fin de rastrear el estado y flujo de los datos. Esto significa que puede monitorear la transferencia de datos de una fuente a otra.

Para aplicar este lineamiento es necesario que usted tenga permisos administrativos sobre la suscripción de Azure.

## Provisión de recursos[](03_Linaje%20de%20datos.md)

En este ejercicio vamos a utilizar Microsoft Purview para rastrear los activos y linaje de datos en un espacio de trabajo de Synapse. Usted puede iniciar ejecutando el script para aprovisionar los recursos en la suscripción de Microsoft Azure.

1. Ingrese al portal de azure 

```
```

```
```

| 1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45  46  47  48  49  50  51  52  53  54  55  56  57  58  59  60  61  62  63  64  65  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80  81  82  83  84  85  86  87  88  89  90  91  92  93  94  95  96  97  98  99 100 101 102 103 104 105 106 107 108 109 110 111 112 | https://portal.azure.com  ````   2. Use el botón > en el lado derecho de la barra de búsqueda para abrir una nueva Cloud Shell en el portal de Azure. Seleccione un PowerShell enviroment y cree un storage., El portal de cloud shell provee de una interfaz de comandos.  ![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/cloud-shell.png)  3. En el panel de Power Shell ejecute el comando  ```sh  rm -r dp-203 -f  git clone https://github.com/MicrosoftLearning/dp-203-azure-data-engineer dp-203  ```    4. Luego de clonar el repositorio ejecute el comando para instalar Synapse  ```sh  cd dp-203/Allfiles/labs/22  ./setup.ps1  ```   Durante el proceso de ejecución le va a pedir que ingrese una contraseña para la base de datos  El proceso de instalación puede tardar aproximadamente unos 15 minutos.  Cuando el proceso haya terminado usted va a encontrar un grupo de recursos llamado dp203-xxxxxxx   ## Explorar su Synapse workspace  El script anterior va a crear un espacio de trabajo de Synapse. Dentro de este workspace se incluye un pool dedicado SQL el cual lo puede detener para no incurrir en gastos.   1. En el portal de Azure vaya a la página del workspace de Synapse en el tab overview.  2. En el portal de Synapse vaya a la opción "manage" en el SQL pool, seleccione el Pool dedicated y detenga el servicio  ![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/resume-sql-pool.png)   ## Crea un Lakebase  Un almacén de tipo Lake Base en el Azure Storage puede construirlo utilizando archivos de parquet, delta o CSV. Los lake database son accesibles en Synapse SQL Serverless, SQL Pool y Apache Spark. Estas herramientas permiten separar el cómputo del storage. La metadata de los lake database permite que los motores de procesamiento se integren con los datos.   1. En azure Synapse Studio vaya a la opción Data y expanda la pestaña SQL Database para ver las bases de datos de su workspace. Esto debe incluir una base llamada sqlxxxxxxx que es un Pool Dedicado, el cual debe encenderlo. 2. En panel Data, seleccione Lake Database, para agregar un nuevo Lake Database al workspace. 3. En panel properties del Lake Database vaya a la ruta  ´´´sh root/files/data ´´´ 4. En el panel de tablas seleccione From data lake, y agregue una nueva tabla con las siguientes propiedades:  - external table: Products - Linked Service:  synapsexxxxxxx-WorkspaceDefaultStorage(datalakexxxxxxx) - Input file or folder: files/data/products.csv  5. Clic en continuar y seleccione New external table, seleccione la opción "infer column names" y clic en create. 6. Seleccione Publish para guardar los cambios 7. En el panel Data expanda Lake Database, y busque la tabla Products, seleccione Create SQL Script => top 100 rows 8. Asegurese de conectar y refrescar las bases  ![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/lakedb-first-external-query.png)  ## Agregar y configurar el servicio de Purview Purview es un portafolio completo de productos dedicados a la gobernanza de datos, información, protección, manejo del riesgo que ayuda a las organizaciones a cubrir las necesidades de la gobernanza de datos.   ### Aprovisionar Purview 1. Ingresa al grupo de recursos dp203-xxxxxxx 2. Usa el botón Create y agrega un nuevo recurso de Purview, con las siguientes características:  * Subscription: Select your subscription * Resource group: dp203-xxxxxxx * Microsoft Purview account name: purviewxxxxxxx (where *xxxxxxx is your unique suffix)* * Location: Select any available region  ### Configure el rol de acceso a Purview Microsoft Purview esta creado para utilizar Manage Identity. En efecto, el catalogo de activos y el resto de componentes necesitan que la cuenta de Manage Identity tenga acceso a Synapse y a la cuenta de almacenamiento.  1. En el grupo de recursos dp203-xxxxx, revise que tenga los siguientes elementos:  * A storage account with a name similar to datalakexxxxxxx. * A Microsoft Purview account with a name similar to purviewxxxxxxx. * A dedicated SQL pool with a name similar to sqlxxxxxxx. * A Synapse workspace with a name similar to synapsexxxxxxx.  2. Abre el storage account en la sección IAM, ve a la sección Role Assigment   ![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/storage-roles.png)  Selecciona Add Role Assigment  3. En la asignación de roles, asigna al rol Storage Blob Data Reader al Manage Identity de Purview  ![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/storage-role-assignment.png)  4. Selecciona el Manage Identity y en la lista selecciona a Purview,   ![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/storage-role-members.png)  Utiliza el botón Review + Assign para asignar los permisos  5. En el portal de AZure, ingresa al grupo de recursos dp203-xxxxx, ingresa a Synapse Workspace en su sección IAM y asigna el rol de Reader al manage identity de purview  ### Configurar los permisos en la base de datos En el espacio de Synapse workspace se incluyen bases de datos de tipo serverless y pool dedicated. A ambos motores es necesario dar acceso al managed identity de purview.  1. Ingresa al Synapse Studio, selecciona el lakedb, selecciona en el menu New SQL Script => Empty Script y ejecuta los comandos  ```sql   CREATE LOGIN [purviewxxxxxxx] FROM EXTERNAL PROVIDER;  GO   CREATE USER [purviewxxxxxxx] FOR LOGIN [purviewxxxxxxx];  GO   ALTER ROLE db_datareader ADD MEMBER [purviewxxxxxxx];  GO |
| --- | --- |

Estos permisos le otorgan el rol de db_datareader en el lakedb

1. Ahora, ingresa al Pool Dedicated, abre un script vacio y ejecuta los comandos

```
```

```
```

| 1 2 3 4 5 | CREATE USER [purviewxxxxxxx] FROM EXTERNAL PROVIDER;  GO   EXEC sp_addrolemember 'db_datareader', [purviewxxxxxxx];  GO |
| --- | --- |

### Usar a Purview para escanear los recursos[](03_Linaje%20de%20datos.md)

Ahora que tenemos configurados los permisos adecuados para Purview, podemos escanear los recursos desplegados en Synapse para registrarlos en el catálogo de Purview.

#### Registrar las fuentes en Purview[](03_Linaje%20de%20datos.md)

Con Microsoft Purview usted puede catalogar los activos de datos incluyendo las fuentes de datos de Synapse. 

1. Abra el portal de Purview en la sección Overview => Microsoft Purview Governance Portal.
2. Vaya a la opción Data Map => Data Source y seleccione Register.

![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/purview-register.png)

1. Clic en register sources => Selecciona Azure Synapse Analytics, con los siguientes parametros:

- Name: Synapse_data
- Azure subscription: Select your Azure subscription
- Workspace name: Select your synapsexxxxxxx workspace
- Dedicated SQL endpoint: sqlxxxxxxx.sql.azuresynapse.net
- Serverless SQL endpoint: sqlxxxxxxx-ondemand.sql.azuresynapse.net
- Select a collection: Root (purviewxxxxxxx)

1. Luego vamos a escanear la cuenta de almacenamiento, Selecciona Azure Data Lake Storage Gen 2 con los siguientes parametros:

- Name: Data_lake
- Azure subscription: Select your Azure subscription
- Workspace name: Select your datalakexxxxxxx storage account
- Endpoint: https:/ /datalakexxxxxxx.dfs.core.windows.net/
- Select a collection: Root (purviewxxxxxxx)
- Data use management: Disabled

1. En el mapeo selecciona Synapse_data => View Details y clic en New scan

- Name: Scan-Synapse
- Connect to integration runtime: Azure AutoresolveIntegrationRuntime
- Type: SQL Database
- Credential: Microsoft Purview MSI (system)
- SQL Database: Select both the sqlxxxxxxx dedicated database and the lakedb serverless database.
- Select a collection: Root (purviewxxxxxxx)

![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/purview-scan.png)

1. En la sección de Data Catalog, selecciona la colección de purview, y podrá ver todos los activos

![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/purview-collection.png)

#### Integrar a Purview con Synapse[](03_Linaje%20de%20datos.md)

1. 

Ingresa al Synapse Studio en la sección Manage => Selecciona Purview y clic en Connect to a Purview account 

2. 

Despues de conectar a Synapse con Purview vas a poder verificar el linaje de los datos contenidos en los pipelines.

![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/synapse-purview.png)

3.- Ahora puedes buscar los activos en la barra de busqueda de Synapse 

![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/synapse-search-purview.png)

4.- Al seleccionar un elemento podrás ver el linaje

![](https://microsoftlearning.github.io/dp-203-azure-data-engineer/Instructions/Labs/images/purview-lineage.png)
