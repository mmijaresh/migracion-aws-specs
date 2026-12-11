---
title: "Lineamientos para Arquitectura Serverless"
module: "Integración"
source_html: "23.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamientos para Arquitectura Serverless[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de una Arquitectura Serveless orientada a los diferentes canales de Telefónica basados en Arquitectura de Digital.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/06/2021 | Versión inicial | Arnoldo Gásperi |
| 1.1 | 23/08/2021 | Se agrega los lineamientos para .Net Core. La versión de Java es 11. Se implementa el uso del tdp-cli para generar los functions con Java 11. | Arnoldo Gásperi |
| 1.2 | 06/09/2021 | Se retira la sección de Seguridad que ahora es tratado en documento separado | Arnoldo Gásperi |

## 2. Propósito[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de una Arquitectura Serveless orientada a los diferentes canales de Telefónica basados en Arquitectura de Digital.

## 3. Arquitectura Serverless[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

La Arquitectura Serverless consiste en el diseño de aplicaciones que incorporan servicios de terceros como "Backend as a Sevice" (BaaS), y/o que incluya código personalizado que se ejecuta de forma administrada en contenedores efímeros en una plataforma "Function as a Service" (FaaS). 

Con una arquitectura Serverless con Arquitectura Digital las soluciones van a tener un diseño similar al siguiente diagrama:

![Serverless Architecture](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/guide-serverless-arq/ArquitecturaServerless.PNG)

En esta vista simplificada podremos identificar diferentes características de esta arquitectura:

- Azure Functions con diferentes tipos de disparadores (HTTP, Time, BD, etc.) implementados con Java.
- Publicación de funciones que responde a peticiones HTTP a través del API Manager de Azure.
- Un Azure Function puede realizar peticiones HTTP a otra API y en el caso que sea un API en TdP construida con AD esta solicitud será a través del API Management.
- Para la configuración de valores sensibles se deberá utilizar secretos almacenados en Azure Key Vault, y para este acceso se requiere tener disponible un Azure AD Managed Identities.
- En el caso que se desee devolver una respuesta asíncrona o de tiempo real se puede usar un Azure Function que envíe el mensaje a través de un servicio como Azure SignalR.

### 3.1. Consideraciones de diseño[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Una de las principales características en la arquitectura con Serverless es que no existe un elemento centralizador o arbitro por lo que se debe dar preferencias a las coreografías en vez de las orquestaciones. Adicionalmente, las aplicaciones deberán orientarse al manejo de mensajes en procesos asíncronos.

El diseño busca ofrecer las Funciones como Servicio, es decir:

- Las ejecuciones en backend no requieren administración del sistema del servidor. 
- No se requiere la codificación con un framework o librería en específico. 
- El despliegue consiste en subir el código al proveedor del servicio FaaS. Con Azure Functions ya no se permite la edición de las aplicaciones por lo que la edición y generación del artefacto se desarrolla localmente y luego se despliega en Azure Functions.
- El escalamiento horizontal deberá ser automático, elástico y administrado por el proveedor. 
- Las funciones en FaaS son típicamente disparadas por eventos definidos por el proveedor. En Azure Functions estos eventos son gestionados a través de disparadores (triggers) o uniones (bindings).

## 4.  Azure Functions[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Para las implementaciones Serverless en Arquitectura Digital se va a utilizar el proveedor conocido como Microsoft Azure Function, para los que se establecen las siguiente recomendaciones y lineamientos.

![Azure functions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/azure_functions.jpg)

### 4.1. Lenguajes de Programación[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Inicialmente los Azure Function serán construido con Java o C# según las recomendaciones indicadas por el proveedor:

- Java 11.
- JDK 11 (En azure el JDK a utilizar para los Functions es OpenJDK) .
- Apache Maven versión 3.8.0 o superior.
- SDK de .NET Core 3.1

### 4.2. Requerimientos[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Como Azure Function no permite la edición de las aplicaciones desde el portal sus desarrollos se deben construir y probar localmente antes del respectivo despliegue en Azure, por lo tanto se necesitará disponer de algunos componentes de software que listamos a continuación

- Azure CLI versión 2.4 o superior ([https://docs.microsoft.com/en-us/cli/azure/installineamientos-azure-cli?view=azure-cli-latest](https://docs.microsoft.com/en-us/cli/azure/installineamientos-azure-cli?view=azure-cli-latest))
- .NET Core 3.1 o superior 
- Node.JS 12 LTS con NPM, para la instalación de Azure Functions Core Tools:

```
```

```
```

| 1 | npm install -g azure-functions-core-tools@3 --unsafe-perm true |
| --- | --- |

- Azure Function Core Tools ([https://docs.microsoft.com/en-us/azure/azure-functions/functions-run-local?tabs=windows%2Ccsharp%2Cbash#v2](https://docs.microsoft.com/en-us/azure/azure-functions/functions-run-local?tabs=windows%2Ccsharp%2Cbash#v2))

### 4.3. Arquetipo[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

#### 4.3.1. Estándares de configuración para el arquetipo[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

La creación de los proyectos para Azure Functions requieren de algunos valores de configuración que son necesarios estandarizar. Entre esos campos y valores tenemos:

- GroupId: com.tdp.afn 
- ArtifacId: Nombre que inicia con una letra seguido de caracteres alfanuméricos o los caracteres `'_', '-' o '.'. Es decir, ajustado a la expresión regular [A-Za-z0-9_\-\.]+`
- Version: 0.0.1-SNAPSHOT 
- package: com.tdp.afn 
- Sistema operativo: Linux

#### 4.3.2. Creación del arquetipo[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Para la creación del arquetipo para Java o C# están diferenciadas y a continuación se describe el proceso para ambos casos:

##### 4.3.2.1. .NET Core con C[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Compruebe los requisitos previos, que dependen de si usa la CLI de Azure o Azure PowerShell para crear recursos de Azure. Por los momentos con C# .Net Core no se tiene activos de parte de arquitectura digital para la generación de Azure Functions.

###### 4.3.2.1.1. CLI de Azure[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

- En una ventana de terminal o de comandos, ejecute func --version para comprobar que la versión de Azure Functions Core Tools es la 3.x.

- Ejecute az --version para comprobar que la versión de la CLI de Azure es la 2.4 o posterior.

- Ejecute az login para iniciar sesión en Azure y comprobar una suscripción activa.

- Ejecute dotnet --list-sdks para comprobar que SDK de .NET Core versión 3.1.x está instalado

###### 4.3.2.1.2. Azure PowerShell[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

- En una ventana de terminal o de comandos, ejecute func --version para comprobar que la versión de Azure Functions Core Tools es la 3.x.

- Ejecute (Get-Module -ListAvailable Az).Version y compruebe que es la versión 5.0 o posterior.

- Ejecute Connect-AzAccount para iniciar sesión en Azure y comprobar una suscripción activa.

- Ejecute dotnet --list-sdks para comprobar que SDK de .NET Core versión 3.1.x está instalado

###### 4.3.2.1.3. Creación de un proyecto de función local[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

En esta sección, se crea un proyecto de función que contiene una sola función.

Ejecute el comando func init para crear un proyecto de funciones en una carpeta con el nombre que defina. Ej.:

```
```

```
```

| 1 | func init LocalFunctionProj --dotnet |
| --- | --- |

Vaya a la carpeta del proyecto. Ej.:

```
```

```
```

| 1 | cd LocalFunctionProj |
| --- | --- |

Agregue una función al proyecto mediante el comando siguiente, donde el argumento --name es el nombre único de la función (HttpExample).

```
```

```
```

| 1 | func new --name HttpExample |
| --- | --- |

Procedemos a seleccionar el tipo de trigger a desarrollar (Ej: HttpTrigger):

![HttpTrigger](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/HttpTrigger.png)

En el ejemplo con func new se ha creado un archivo de código HttpExample.cs.

##### 4.3.2.2. Java 11[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

En Arquitectura digital ya se disponen de activos para la generación de Azure Functions con Java 11. 

##### 4.3.2.2.1. TDP-CLI[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Para la generación del arquetipo base contamos con el TDP-CLI en sus versión 1.1.37 o superior.

Primero verificamos que tenemos la versión más reciente del TDP-CLI:

```
```

```
```

| 1 | npm install -g @tdp/tdp-cli@latest |
| --- | --- |

Ejecutamos el comando tdp pasando como parámetro la palabra function:

```
```

```
```

| 1 | tdp function |
| --- | --- |

Seleccionamos la organización a la que pertenece nuestro proyecto:

![tdp-cli-organizacion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/tdp-cli-organizacion.png)

Escribimos el nombre de la organización o proyecto marco en la cual va estará desplegado el Azure Function:

![tdp-cli-proyecto](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/tdp-cli-proyecto.png)

Finalmente colocamos el nombre que le queremos dar a nuestra función:

![tdp-cli-nombre](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/tdp-cli-nombre.png)

###### 4.3.2.2.2. Otros Triggers[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

El proyecto inicialmente tiene una función del tipo Http Trigger y para agregar una nueva función se puede usar el siguiente comando: 

```
```

```
```

| 1 | mvn azure-functions:add -Dfunctions.package=com.tdp.afn -Dfunctions.name=NewFunction |
| --- | --- |

Durante la ejecución del comando se mostrarán las diferentes opciones de plantilla a elegir: 

![Triggers](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/triggers.png)

Posteriormente y según el tipo de trigger seleccionado se realizará preguntas que deberán ser respondidas según las necesidad de configuración que requiera la plantilla.

### 4.4. Visual Studio Code[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

El editor recomendado para el manejo de Azure Functions es Visual Studio Code. Pero para eso es importante instalar las extensiones necesarias para trabajar apropiadamente con él. Estas son:
- Primeramente se debe tener instalada la extensión para Azure Functions ([https://go.microsoft.com/fwlink/?linkid=2016800](https://go.microsoft.com/fwlink/?linkid=2016800))
- Una vez instalada la extensión, haga clic en el logotipo de Azure, en la barra de actividades. En Azure: Functions, haga clic en Iniciar sesión en Azure... y siga las instrucciones que aparecerán en pantalla.
- Si queremos crear un C# .NET Core y usando la extensión se puede proceder a la creación del proyecto y a la primera función usando la plantilla correspondiente. 

### 4.5. Azure Function Maven Plugin Configuration[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Para poder utilizar las herramientas de despliegues en Java, entre otras funcionalidades, se utiliza un plugin (azure-functions-maven-plugin) que debe estar correctamente configurado en el pom.xml, que deberán ajustarse al ambiente de despliegue al que se destinará el Function.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | <plugin>      <groupId>com.microsoft.azure</groupId>      <artifactId>azure-functions-maven-plugin</artifactId>      ...      <configuration>      ...          <resourceGroup>java-functions-group</resourceGroup>          <appServicePlanName>java-functions-app-service-plan</appServicePlanName>          <region>westus</region>          ...          <runtime>          ...              <os>windows</os>          ...          </runtime>      </configuration>      ...  </plugin> |
| --- | --- |

### 4.6. Gestión de fuentes y versionamiento[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Todos los proyectos Azure Functions deberán cumplir con los lineamientos ya establecidos por DevOps para la gestión de las versiones, repositorios, ramas y los archivos fuentes. 

Para identificar los repositorios con proyectos Azure Functions se requiere cumplir con la siguiente estructura en el nombre del repositorio:

- afn-{mesa}-{nombre_funcion} 

  - afn -> Abreviatura de Azure Function 
  - {mesa} -> Nombre de la mesa, Ej. fesimple, wappe, stark 
  - {nombre_funcion} -> Un nombre de función que cumpla la siguente expresión regular: (^[a-z][a-z]+)$ 

### 4.7. Recursos auxiliares de Azure para la función[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Antes de poder implementar el código de la función en Azure, debe se debe disponer de los recursos siguientes:

- Un grupo de recursos, que es un contenedor lógico de recursos relacionados.
- Una cuenta de almacenamiento, que se usa para mantener el estado y otra información sobre sus funciones.

Estos recurso ya poseen activos de parte de Arquitectura Digital para su respectiva implementación bajo el proceso que se haya definido para ello.

### 4.8 Implementación del proyecto de función en Azure[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

#### 4.8.1 Implementación con .NET Core[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Crearemos una aplicación de funciones, que proporciona el entorno para ejecutar el código de función. Una aplicación de funciones se asigna al proyecto de funciones y le permite agrupar funciones como una unidad lógica para facilitar la administración, la implementación y el uso compartido de recursos.

CLI de Azure

```
```

```
```

| 1 | az functionapp create --resource-group AzureFunctionsQuickstart-rg --consumption-plan-location westeurope --runtime dotnet --functions-version 3 --name <APP_NAME> --storage-account <STORAGE_NAME> |
| --- | --- |

Azure PowerShell

```
```

```
```

| 1 | New-AzFunctionApp -Name <APP_NAME> -ResourceGroupName AzureFunctionsQuickstart-rg -StorageAccount <STORAGE_NAME> -Runtime dotnet -FunctionsVersion 3 -Location 'West Europe' |
| --- | --- |

En el ejemplo anterior, reemplace `<STORAGE_NAME>` por el nombre del storage definido y reemplace `<APP_NAME>` por un nombre único global que le resulte adecuado. `<APP_NAME>` también es el dominio DNS predeterminado de la aplicación de función.

Después de haber creado correctamente su aplicación de funciones en Azure, estará listo para implementar el proyecto de funciones local mediante el comando func azure functionapp publish.

En el ejemplo siguiente, reemplace  por el nombre de su aplicación.

```
```

```
```

| 1 | func azure functionapp publish <APP_NAME> |
| --- | --- |

El comando de publicación muestra un resultado similar a lo que se muestra a continuación (se ha truncado para que resulte más simple):

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | ...  Getting site publishing info... Creating archive for current directory... Performing remote build for functions project.  ...  Deployment successful. Remote build succeeded! Syncing triggers... Functions in msdocs-azurefunctions-qs:     HttpExample - [httpTrigger]         Invoke url: https://msdocs-azurefunctions-qs.azurewebsites.net/api/httpexample |
| --- | --- |

#### 4.8.2 Implementación con Java[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Para la correcta ejecución de los despliegues se debe cumplir las siguientes condiciones.

- Los valores de configuración del plugin de Azure Functions en el pom.xml deben estar ajustados al ambiente en donde se espera realizar el despliegue. Estos parámetros son: 

  - resourceGroup 
  - appServicePlanName 
  - region 

- Se debe compilar el proyecto.

```
```

```
```

| 1 | mvn clean package |
| --- | --- |

- El ejecutante del despliegue debe tener acceso a la subscripción de Azure para el ambiente requerido y previamente deberá haber iniciado sesión con el Azure CLI.

```
```

```
```

| 1 | az login |
| --- | --- |

- Una vez conectado con el Azure CLI se procede a ejecutar el despliegue con el siguiente comando.

```
```

```
```

| 1 | mvn azure-functions:deploy |
| --- | --- |

Es poco práctico desplegar manualmente un Azure Function desde comando o Visual Studio Code, debería automatizarse usando GitHub Actions o Azure Pipelines. En el futuro el equipo de arquitectura establecerá un proceso para facilitar este tipo de despliegue.

![Build Pipeline](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/Build_Pipeline.png)

En el diagrama podemos encontrar los paso generales a tener en cuenta para lograr nuestro despliegue con despliegue continuo.

## 5. Patrones e implementaciones[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

### 5.1. Patrón Saga[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Saga es un patrón adecuado para la gestión de transacciones distribuidas, comúnmente aplicado a servicios financieros o transaccionales. Este patrón permite operaciones en ambientes con aplicaciones y bases de datos distribuidas el cual requiere una nueva arquitectura y diseño de implementación que asegure la consistencia de las transacciones.

El acercamiento tradicional a las transacciones con las propiedades ACID (*atomicity, consistency, isolation, y durability*) no se ajustan a este escenario. Es por ello que las operaciones y los datos se extienden en bases de datos aisladas. Guiándonos por un patrón saga para la coordinación del flujo a través de una secuencia guiada por mensajes de transacciones local se podrá asegurar la consistencia de los datos.

![Saga Pattern with Serverless](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/guide-serverless-arq/orchestration-based-saga-serverless-arch.PNG)

Existe una extensión de Azure Functions llamada Durable Functions el cual facilita un flujo de orquestamiento de funciones, pero que en la actualidad no soporta a Java como lenguaje. Por lo tanto, este escenario de orquestamiento con Durable Functions permanece fuera de los lineamientos de AD hasta la incorporación de Java o se manejen despliegues en AD con alguno de los lenguajes soportados.

### 5.2. Dependency Injection[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

En el caso de Azure Functions ya existe soporte para el patrón de diseño de software Inyección de Dependencia. Este patrón es usado para crear código de módulos poco acoplados.

![Dependency Injection Pattern](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/Dependency_Injection.png)

Por ahora, con Java se puede usar Spring Cloud Function solo para solicitudes HTTP (no los bindings). Un ejemplo lo podemos encontrar en el siguiente enlace:

[Hello Spring Function Azure](https://docs.microsoft.com/en-us/samples/azure-samples/hello-spring-function-azure/hello-spring-function-azure/)

## 6. Practicas recomendadas con Azure Functions[](23_Lineamientos%20para%20Arquitectura%20Serverless.md)

Azure Functions posee una gran cantidad de ventajas pero que solo usándolo sabiamente se puede sacar provecho de estas ventajas.

- Priorice siempre el uso de Bindings / Triggers sobre las peticiones HTTP. Una de las mejores características de Azure Functions es que es rica y extensa en Bindings y Triggers disponibles para su uso.
- Mantenga la implementación de las funciones lo más pequeña posible. Así que básicamente dejaremos que una función haga solo un proceso. Si las responsabilidades de las funciones no están claramente definidas, incluso el despliegue será difícil. 
- Diseñe la función para ser re-ejecutable. Al implementar una función como una característica única, es más fácil lidiar con los reintentos porque hay menos en qué pensar. También facilita asegurar la idempotencia. Una de las implementaciones a evitar es el caso en el que una sola función escribe en varios dispositivos de almacenamiento. En tal caso, use Event Grid para Blobs para detectar escrituras guiadas por eventos en Blobs y realizar escrituras posteriores. 
- Escriba código para soportar Graceful shutdown. Para aplicaciones serverless como Azure Functions, Grateful shutdown es un proceso importante para mantener la integridad de la aplicación.
- Separar el proyecto de Function App por feature. Para ser preciso, es correcto dividir los proyectos de Function App por las unidades de escalamiento y despliegue. Algunas veces se pueden implementar un gran número de funciones en un solo Function App, pero si la razón para agruparlos en una Function App es costosa, es mejor reconsiderarla. Es importante tener en cuenta que el escalamiento del App Service / Azure Functions solo puede ser ejecutado por App Service Plan.
- Configura un pipeline de CI/CD desde el principio.
