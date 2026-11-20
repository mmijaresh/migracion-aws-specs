---
title: "Pipeline AWS Lambda Java 21"
module: "CoE Devops"
source_html: "27.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline AWS Lambda Java 21[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

## 1. Propósito[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

El propósito de este documento es guiar en la creación y ejecución del pipeline que despliega funciones Java 21 en AWS Lambda.

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que requiera desplegar una función serverless sobre AWS.

## 2. Requisitos[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

- Accesos a Bitbucket para la actualización de fuentes
- Accesos a la herramienta DevOps: Jenkins
- Cuenta AWS, rol de despliegue y **función Lambda ya creada** por el equipo de **Ingeniería**

## 3. Alcance de funcionalidades[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

Este pipeline compila un proyecto Maven Java 21, publica el jar en Artifactory y reemplaza el código de una función Lambda existente, opcionalmente publicando una versión nueva y moviendo un alias.

**Es un solo pipeline para las dos nubes.** Lo que cambia el destino es una clave del `devops.properties`:

| `stages.delivery.type` | Destino | Agente que ejecuta el Delivery |
| --- | --- | --- |
| `azure_flex_function` | Azure Function | `genesisDeliveryAzcli` |
| `aws_lambda` | AWS Lambda | `agent-aws` |

El resto del flujo —Checkout, Build, CodeQuality, Publish— es idéntico en los dos casos.

Qué perfil de GenCLI genera qué tipo de job

El eje `PERFIL` de GenCLI elige entre dos tipos de pipeline distintos, no entre dos configuraciones del mismo:

| `PERFIL` | Tipo generado | Pipeline |
| --- | --- | --- |
| `Azure Function` | `AZ_FUNC_JAVA_JDK21` | El de Azure, documentado en Pipeline Azure Function Java 21 |
| `AWS Lambda` | `SERVERLESS_JDK21` | Este |

Un job generado con el perfil `AWS Lambda` puede desplegar a Azure cambiando `stages.delivery.type`, porque el pipeline soporta las dos nubes. Al revés no: el tipo `AZ_FUNC_JAVA_JDK21` es el pipeline anterior y no conoce Lambda.

## 4. Configuraciones previas[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

### 4.1. Infraestructura AWS[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

Coordinar con el equipo de **Ingeniería**:

| Dato | Dónde se carga |
| --- | --- |
| ID de cuenta AWS (12 dígitos) | Credencial `aws-cta-<célula>-<ambiente>` |
| Región | Credencial `aws-region-<célula>-<ambiente>`, o se usa `us-east-1` |
| Nombre del rol de despliegue | Credencial `aws-role-<célula>-<ambiente>` |
| Nombre de la función Lambda | Credencial `aws-lambda-<célula>-<key>-<ambiente>` |

Nada de esto se escribe en el repositorio. Las credenciales las crea el propio pipeline vacías la primera vez; solo hay que entrar a completarlas. Ver **[Configuración DevOps properties — AWS Lambda](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)**, sección 5.

La autenticación se resuelve asumiendo el rol indicado, con credenciales temporales por sesión: **no se registran claves de AWS de larga duración en Jenkins**.

La función tiene que existir antes del primer despliegue

Este pipeline despliega código, no crea infraestructura. El primer comando que ejecuta el Delivery es un `get-function`, precisamente para fallar con un mensaje claro en lugar de intentar crear nada:

```
```

```
```

| 1 | An error occurred (ResourceNotFoundException) when calling the GetFunction operation: Function not found: arn:aws:lambda:us-east-1:<cuenta>:function:<funcion> |
| --- | --- |

Lo mismo aplica al runtime y al handler de la función: los configura Ingeniería al crearla y el pipeline no los modifica.

**Permisos mínimos del rol de despliegue:**

| Permiso | Para qué |
| --- | --- |
| `lambda:GetFunction` | Verificar que la función existe antes de desplegar |
| `lambda:GetFunctionConfiguration` | Esperar a que la función quede lista tras la actualización |
| `lambda:UpdateFunctionCode` | Subir el jar |
| `lambda:GetAlias`, `lambda:CreateAlias`, `lambda:UpdateAlias` | Solo si se declara `stages.delivery.alias` |

### 4.2. Archivo `cfg/devops.properties`[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

Ver **[Configuración DevOps properties — AWS Lambda](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)**.

## 5. Creación del job[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

El job se crea desde GenCLI. Selecciona:

| Parámetro | Valor |
| --- | --- |
| `TIPO` | `Function` |
| `TECNOLOGIA` | `Java 21` |
| `PERFIL` | `AWS Lambda` |
| `REPOSITORIO` | URL del repositorio en Bitbucket |
| `NOMBRE` | Se autocompleta desde la URL |
| `KEY` | `lambda` |

En AWS el KEY no es decorativo

`KEY` compone el nombre de la credencial que guarda el nombre de la función:

```
```

```
```

| 1 | aws-lambda-<célula>-<KEY>-<ambiente>   ->   aws-lambda-mimovistarsuperapp-lambda-dev |
| --- | --- |

Usa `lambda`, que es el valor con el que viene precargado el campo, salvo que te indiquen otro. Si pones cualquier otra cosa, el pipeline buscará una credencial que no existe y el Delivery fallará con `AWS configuration is required: stages.delivery.functionName`.

El perfil solo aparece en Java 21

`Java 21` es la única tecnología de `Function` con dos nubes de destino, así que es la única que abre el parámetro `PERFIL`. Para `Java`, `Java 17` y `NetCore` el campo no se dibuja, y tampoco se pide `KEY`: una Azure Function no usa credencial de despliegue.

El Jenkinsfile generado queda así:

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | @Library('shared-library-genesis-bitbucket') _  deliveryPipeline {     type = 'SERVERLESS_JDK21'     project = 'cli-genesis-serverless'     gitUrl = 'https://bitbucket.org/integratelperu/cli-genesis-serverless.git'     credentials = 'bitbucket-utk-dso-gitflow'     deploydev = 'aws-lambda-mimovistarsuperapp-lambda-dev' } |
| --- | --- |

Al generar, GenCLI deja listas las credenciales

En la misma corrida crea vacías las cuatro credenciales de AWS del ambiente, en el dominio de la célula. En el log:

```
```

```
```

| 1 2 | Credenciales creadas vacias en el dominio [MiMovistarSuperApp], pendientes de completar:   aws-cta-mimovistarsuperapp-dev, aws-region-..., aws-role-..., aws-lambda-mimovistarsuperapp-lambda-dev |
| --- | --- |

GenCLI no sobreescribe un job que ya existe

Si el job ya está creado, la generación **aborta** y no continúa con los demás ambientes. Para regenerarlo hay que borrarlo antes en las tres carpetas (`<célula>_dev`, `_cert` y `_prod`). Borrar el job no borra las credenciales.

## 6. Ejecución del pipeline[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

El job queda en la carpeta `Backend` de la célula. Para ejecutarlo basta con **Build with Parameters**.

### 6.1. Stages[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

| # | Stage | Agente | Qué hace |
| --- | --- | --- | --- |
| 1 | Checkout | `genesisBackJdk21` | Descarga fuentes, elige el agente de Delivery y determina qué artefacto se desplegará |
| 2 | SecretsSearch | `genesisSecrets` | Escaneo de secretos |
| 3 | Build | `genesisBackJdk21` | Compila y empaqueta el jar |
| 4 | CodeQuality | `genesisBackJdk21` | Tests y análisis SonarQube |
| 5 | Publish | `genesisBackJdk21` | Publica el jar en Artifactory |
| 6 | Delivery | `agent-aws` | Actualiza el código de la función en Lambda |
| 7 | Promote Release / Production | `genesisBackJdk21` | Según el ambiente y el gitflow |

![Stages del pipeline y agentes en los que corre cada uno](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/aws/serverless/lambda/pipeline-lambda-aws-java21/diagrama-stages.png)

El Publish corre en el mismo nodo que el Build, a propósito

El deployer de Artifactory publica a partir del registro que dejó el Build y se niega a hacerlo desde otro agente. Por eso el Publish no declara agente propio. No es configurable desde el `devops.properties`.

### 6.2. Qué verás en el log[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

**En el Checkout**, el agente elegido y el artefacto que se va a desplegar:

```
```

```
```

| 1 2 | Agente de Delivery: agent-aws Artefacto a desplegar: src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0-SNAPSHOT.jar |
| --- | --- |

**En el Delivery**, la identidad con la que se está desplegando y los comandos contra AWS:

```
```

```
```

| 1 2 3 4 5 6 7 8 | + aws sts get-caller-identity --output json {     "UserId": "...",     "Account": "<cuenta>",     "Arn": "arn:aws:sts::<cuenta>:assumed-role/<rol-de-despliegue>/jenkins-genesis-lambda" } + aws lambda get-function --function-name <funcion> --query 'Configuration.FunctionArn' --output text + aws lambda update-function-code --function-name <funcion> --zip-file fileb://<ruta> --publish --query 'Version' --output text |
| --- | --- |

El `get-caller-identity` sale **después** de asumir el rol, así que la cuenta y el rol que imprime son los del destino real del despliegue. Es la línea con la que se confirma que se está desplegando donde se cree.

### 6.3. Validaciones antes de desplegar[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

El pipeline comprueba, en este orden:

1. Que el agente tenga la CLI de AWS.
2. Que la cuenta, la región y el rol estén configurados y no sean placeholders.
3. Que el rol pertenezca a la cuenta configurada.
4. Que el nombre de la función sea un nombre válido de Lambda.
5. Que el jar de `artifactPath` exista en el workspace.
6. Que la función exista en AWS.

Si falla la quinta, el mensaje apunta al stage correcto:

```
```

```
```

| 1 | No existe el artefacto a desplegar: src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0-SNAPSHOT.jar. Revisa el stage de Build |
| --- | --- |

## 7. Verificación[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

Tras una ejecución correcta, en el log del Delivery:

```
```

```
```

| 1 2 3 4 5 6 | AWS Lambda Delivery - account: <cuenta> AWS Lambda Delivery - region: us-east-1 AWS Lambda Delivery - function: <funcion> AWS Lambda Delivery - artifact: <ruta del jar> AWS Lambda Delivery - version publicada: 7 AWS Lambda Delivery completado sobre <funcion> |
| --- | --- |

Con alias declarado aparece además la línea que confirma el movimiento:

```
```

```
```

| 1 | AWS Lambda Delivery - alias dev -> version 7 |
| --- | --- |

Para contrastarlo contra AWS:

```
```

```
```

| 1 2 | aws lambda get-function --function-name <funcion> --region us-east-1 \   --query 'Configuration.[FunctionName,Version,LastModified]' --output text |
| --- | --- |

![Stage View del job en Jenkins tras varias ejecuciones](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/aws/serverless/lambda/pipeline-lambda-aws-java21/stage-view-jenkins.png)

## 8. Errores frecuentes[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

| Mensaje | Causa | Solución |
| --- | --- | --- |
| `No enum constant com.genesis.enums.PipelineTypeEnum.SERVERLESS_JDK21` | El job carga la shared library de `master` y el tipo todavía no está publicado ahí | Esperar el merge a `master`, o fijar la rama en el Jenkinsfile: `@Library('shared-library-genesis-bitbucket@<rama>') _` |
| `Required command is not available on Jenkins agent: aws` | El Delivery corrió en el agente equivocado porque `stages.delivery.type` no es `aws_lambda` | Revisar la clave y la línea `Agente de Delivery` del log del Checkout |
| `AWS configuration is required: aws.accountId` | La credencial `aws-cta-<célula>-<ambiente>` no existe o está vacía | Completarla en Manage Jenkins → Credentials |
| `AWS configuration is required: stages.delivery.functionName` | La credencial `aws-lambda-<célula>-<key>-<ambiente>` está vacía, o el `KEY` del job no es el que se usó al crearla | Completarla, o regenerar el job con el `KEY` correcto |
| `la credencial [...] existe pero esta vacia` | La credencial se creó sola pero nadie le puso valor | Completarla |
| `AWS role/account mismatch` | El rol pertenece a otra cuenta | Verificar que `roleName` y `accountId` sean del mismo ambiente. Si se está apuntando a otra cuenta a propósito, declarar **las dos** claves |
| `Nombre de funcion Lambda invalido [...]` | La credencial de despliegue guarda un ARN, una URL o un nombre con espacios | Dejar solo el nombre de la función, como aparece en la consola de AWS |
| `Function not found: arn:aws:lambda:...` | La función no existe en esa cuenta y región | Pedir a Ingeniería que la cree, o revisar la región configurada |
| `No existe el artefacto a desplegar` | `artifactPath` no coincide con la salida del Build, normalmente por la versión del pom | Comparar con el `target/` del módulo tras el Build |
| `stages.delivery.artifactPath es obligatorio cuando delivery.type=aws_lambda` | Falta la clave | Declararla en el bloque de Delivery del ambiente |
| `En el ambiente DEV la versión de su proyecto (...) debe tener el formato: X.X.X-SNAPSHOT` | La versión del pom no cumple el formato del ambiente | Corregir la versión y, con ella, el `artifactPath` |
| `No such saved stash 'serverless-lambda-artifact'` | El `flow` del ambiente no incluye `build`, así que no hay jar que trasladar al agente de AWS | Añadir `build` al `flow` del ambiente |
| `Cannot deploy the files from agent X since they were built on agent Y` | El Publish corrió en un nodo distinto al del Build | No es configurable: reportar al equipo DevOps. Corregido en las versiones en las que el Publish no declara agente propio |
| `Job <nombre> already exists` | GenCLI no sobreescribe jobs | Borrar el job en las tres carpetas y volver a generar |
| Despliegue en verde y la función falla al invocarse | El jar no lleva las dependencias dentro, o el handler apunta a una clase que ya no existe | Revisar el `maven-shade-plugin` del módulo y el handler configurado en la función |

## 9. Limitaciones conocidas[](27_Pipeline%20AWS%20Lambda%20Java%2021.md)

- **No hay stage de rollback para AWS.** El equivalente de `rollbackazf` todavía no existe. Mientras tanto, el retroceso se hace moviendo el alias a la versión anterior, o volviendo a desplegar la rama anterior.

- **Todos los ambientes necesitan el stage `build`.** El jar llega al agente de AWS empaquetado desde el nodo que compila, y quien lo empaqueta es el Build. Un `flow=publish,delivery` deja al Delivery sin artefacto: hoy el pipeline no descarga el jar desde Artifactory.

- **No hay promoción del artefacto hacia Lambda entre ambientes.** Cada ambiente despliega el jar que produjo su propio Build; no se mueve el mismo binario de cert a producción. En Artifactory sí hay promoción, con `publish.type=maven_promote`.

- **El `artifactPath` lleva escrita la versión del pom**, y el formato de esa versión cambia por ambiente. Al subir la versión del proyecto hay que actualizar la clave en los tres bloques.

- **El job que genera GenCLI no fija la rama de la shared library.** Apunta a `master`, así que cualquier tipo de pipeline nuevo tiene que estar mergeado ahí antes de que el job generado funcione.

- **La sesión de AWS dura una hora.** Es el máximo por encadenamiento de roles. Alcanza de sobra para un despliegue, pero un Delivery que se quedara esperando más tiempo perdería las credenciales.
