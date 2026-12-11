---
title: "Serverless AWS: Configuración DevOps properties — AWS Lambda"
module: "CoE Devops"
source_html: "26.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Serverless AWS: Configuración DevOps properties — AWS Lambda[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

## 1. Propósito[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

El propósito de este documento es guiar en la configuración del archivo `cfg/devops.properties` para las funciones Java 21 que se despliegan en AWS Lambda.

Este documento está dirigido a los LT, arquitectos, developers y operaciones que necesiten desplegar una función serverless sobre AWS.

## 2. Requisitos[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

- Cuenta AWS, rol de despliegue y **función Lambda ya creada** por el equipo de **Ingeniería**
- Repositorios Artifactory del equipo creados
- Proyecto Maven con el módulo adaptador de AWS, que produzca un jar desplegable (ver sección 7)

## 3. Stages a declarar[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

El `flow` de una función Lambda tiene **tres** stages:

| Stage | Qué hace |
| --- | --- |
| `build` | Compila el proyecto y empaqueta el jar |
| `publish` | Publica el jar en Artifactory |
| `delivery` | Actualiza el código de la función en AWS Lambda |

No es necesario declarar los demás stages

Checkout, SecretsSearch, CodeQuality y los dos Promote los ejecuta el pipeline por su cuenta según el ambiente.

Es el mismo pipeline para las dos nubes

La clave `stages.delivery.type` decide el destino: `azure_flex_function` o `aws_lambda`. Todo lo demás —Checkout, Build, CodeQuality— es idéntico en los dos casos, y también es esta clave la que determina en qué agente corre el Delivery.

El Publish no se resuelve solo: hay que cambiarlo a mano

A diferencia del Delivery, el Publish no deduce la nube. Son **dos claves** las que hay que mover en pareja, y dejarlas descoordinadas es el error de configuración más común de este pipeline:

|  | AWS | Azure |
| --- | --- | --- |
| `stages.publish.type` | `maven_aws_lambda` | `maven_azure_function` |
| `stages.delivery.type` | `aws_lambda` | `azure_flex_function` |

## 4. Configuración base[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

```
```

```
```

| 1 2 3 4 5 | language=java pckmgr=maven  codequality=false secretsSearch=false |
| --- | --- |

Los flags solo aplican en dev

- **Dev:** `codequality` y `secretsSearch` se respetan. Lo que se declare aquí es lo que se ejecuta.
- **Cert:** ambos stages son **mandatorios** y se ejecutan siempre, valga lo que valga el flag. Cualquier exoneración se gestiona con el equipo **AD**.
- **Producción:** no aplican.

Consecuencia práctica: si el proyecto aún no tiene tests ni `cfg/sonar.properties`, deja `codequality=false` en dev, pero prepara el archivo antes de encender el job de cert, donde el flag no se respeta y la quality gate es bloqueante.

## 5. El contexto AWS no va en este archivo[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

La cuenta, la región, el rol y el nombre de la función salen de **credenciales de Jenkins nombradas por convención**. No hay que declararlos.

| Dato | Credencial | Si falta |
| --- | --- | --- |
| ID de cuenta | `aws-cta-<célula>-<ambiente>` | El stage falla |
| Región | `aws-region-<célula>-<ambiente>` | Se usa `us-east-1` |
| Nombre del rol | `aws-role-<célula>-<ambiente>` | El stage falla |
| Nombre de la función Lambda | `aws-lambda-<célula>-<key>-<ambiente>` | El stage falla |

Para la célula `mimovistarsuperapp` en dev son `aws-cta-mimovistarsuperapp-dev`, `aws-region-mimovistarsuperapp-dev`, `aws-role-mimovistarsuperapp-dev` y `aws-lambda-mimovistarsuperapp-lambda-dev`.

Las credenciales se crean solas, vacías

No hay que darlas de alta a mano. Tanto GenCLI al generar el job como el pipeline al ejecutar el Delivery las crean vacías si no existen, en el dominio de la célula (`domain/MiMovistarSuperApp/`) cuando ese dominio existe, y en el global si no.

Una credencial que ya existe **no se toca nunca**: ni se sobrescribe ni se mueve.

En el log aparecen listadas:

```
```

```
```

| 1 2 | AWS Lambda Delivery - credenciales por convencion: aws-cta-mimovistarsuperapp-dev, aws-region-..., aws-role-..., aws-lambda-mimovistarsuperapp-lambda-dev AWS: credenciales creadas vacias en el dominio [MiMovistarSuperApp], pendientes de completar: ... |
| --- | --- |

Solo queda entrar a **Manage Jenkins → Credentials** y poner el valor.

La autenticación se resuelve asumiendo el rol con credenciales temporales por sesión: **no se registran claves de AWS de larga duración en Jenkins**.

Aquí la credencial de despliegue no es opcional

En el microfrontend sobre S3, una credencial de despliegue vacía solo se salta la invalidación de CloudFront y el despliegue termina bien. Aquí esa credencial guarda el **nombre de la función**, que es el destino mismo: sin valor no hay nada que actualizar y el stage falla.

```
```

```
```

| 1 | AWS configuration is required: stages.delivery.functionName |
| --- | --- |

Una credencial vacía no es lo mismo que una que falta

Si existe pero no tiene valor, el log lo dice y el stage falla igual:

```
```

```
```

| 1 2 | AWS: la credencial [aws-cta-mimovistarsuperapp-dev] existe pero esta vacia. Completa su valor en Jenkins. AWS configuration is required: aws.accountId |
| --- | --- |

### 5.1. Si necesitas apartarte de la convención[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

Hay dos formas, y las dos **ganan** sobre la credencial:

```
```

```
```

| 1 2 3 4 5 6 7 8 | # A nivel de ambiente, para todos los stages dev.aws.accountId=123456789012 dev.aws.region=us-east-1 dev.aws.roleName=mi-rol-de-despliegue  # Solo para el Delivery dev.stages.delivery.awsAccountId=123456789012 dev.stages.delivery.awsRoleArn=arn:aws:iam::123456789012:role/mi-rol-de-despliegue |
| --- | --- |

Son para casos excepcionales, como un proyecto que despliega en una cuenta que no es la de su célula. Un valor con marcador de plantilla (`__FILL_`, `<PENDIENTE`, `TBD`, `TODO`) cuenta como **no declarado**: se ignora y se busca la credencial.

La cuenta y el rol se declaran juntos o no se declaran

El pipeline comprueba que el rol pertenezca a la cuenta configurada. Si se declara el ARN del rol de otra cuenta y se deja que la cuenta siga saliendo de la credencial, el build falla:

```
```

```
```

| 1 | AWS role/account mismatch: role account [630702530090] != configured target account [787308166009] |
| --- | --- |

No es un estorbo: es la guarda que evita desplegar en la cuenta equivocada por un override a medias.

## 6. El stage Delivery[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

Dos claves obligatorias y dos opcionales:

```
```

```
```

| 1 2 3 4 | dev.stages.delivery.type=aws_lambda dev.stages.delivery.artifactPath=src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0-SNAPSHOT.jar dev.stages.delivery.publishVersion=true dev.stages.delivery.alias=dev |
| --- | --- |

### 6.1. Detalle de las claves[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

| Clave | Qué hace |
| --- | --- |
| `type=aws_lambda` | Fija el destino en Lambda y manda el stage al agente con la CLI de AWS. El otro valor posible es `azure_flex_function` |
| `artifactPath` | Ruta del jar a desplegar, relativa a la raíz del repositorio. Obligatoria |
| `publishVersion` | `true` publica una versión nueva e inmutable de la función; `false` solo actualiza `$LATEST` |
| `alias` | Alias que se mueve a la versión recién publicada. Si se omite, no se toca ningún alias |

`type` es la clave que elige el agente

Con `aws_lambda` el Delivery corre en `agent-aws`, que tiene la CLI de AWS. Con `azure_flex_function` corre en el agente de Azure. Si la clave falta o está mal escrita, el stage aterriza en el agente equivocado y falla con:

```
```

```
```

| 1 | Required command is not available on Jenkins agent: aws |
| --- | --- |

En el log del Checkout se imprime el agente elegido: `Agente de Delivery: agent-aws`.

### 6.2. Lo que el pipeline pone por defecto[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

Son valores que casi nunca cambian, así que no hace falta escribirlos:

| Clave | Valor por defecto |
| --- | --- |
| `functionName` | El valor de la credencial `aws-lambda-<célula>-<key>-<ambiente>` |
| `publishVersion` | `true` |
| `alias` | Vacío — no se crea ni se mueve ningún alias |
| `timeoutSeconds` | `300` |
| `awsRoleSessionName` | `jenkins-genesis-lambda` — es el nombre con el que la sesión aparece en CloudTrail |

Todas se pueden declarar explícitamente si un proyecto necesita otra cosa, y lo declarado gana.

### 6.3. Cómo se compone el comando[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

Con la configuración de arriba, el despliegue ejecuta, en este orden:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | # 1. La funcion tiene que existir: este pipeline despliega codigo, no crea infraestructura aws lambda get-function --function-name <funcion> --query 'Configuration.FunctionArn' --output text  # 2. Se sube el jar y se publica una version nueva aws lambda update-function-code --function-name <funcion> \   --zip-file fileb://src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0-SNAPSHOT.jar \   --publish --query 'Version' --output text  # 3. update-function-code devuelve antes de que la funcion quede lista aws lambda wait function-updated --function-name <funcion>  # 4. Solo si se declaro alias aws lambda update-alias --function-name <funcion> --name dev --function-version <N> |
| --- | --- |

El alias se crea si no existe

El primer despliegue no exige prepararlo a mano: si `get-alias` no lo encuentra, el pipeline hace `create-alias`. Los despliegues siguientes lo mueven con `update-alias`.

Esto exige tres permisos más en el rol: `lambda:GetAlias`, `lambda:CreateAlias` y `lambda:UpdateAlias`. Si no se declara `alias`, no se necesitan.

El jar se envía tal cual, sin comprimirlo

`--zip-file fileb://` acepta un jar directamente, porque un jar ya es un zip. No hay que empaquetar nada aparte, pero sí hay que asegurarse de que ese jar lleve dentro sus dependencias (ver sección 7.3).

### 6.4. `artifactPath` hace doble trabajo[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

Esta es la clave más importante del bloque, porque **gobierna dos cosas a la vez**: qué archivo se traslada desde el agente que compila hasta el que despliega, y qué archivo se sube a Lambda.

Por qué es una sola clave y no dos

El Build corre en el agente de Java 21 y el Delivery en el agente de AWS, que son contenedores distintos y no comparten disco. El jar viaja entre los dos empaquetado con esta misma ruta. Evita el fallo clásico de este patrón: empaquetar un archivo y desplegar otro, y terminar con un build verde y una función sin actualizar.

Si no se declara, el pipeline corta en el Checkout:

```
```

```
```

| 1 | stages.delivery.artifactPath es obligatorio cuando delivery.type=aws_lambda |
| --- | --- |

Y si se declara mal, el Delivery corta antes de llamar a AWS:

```
```

```
```

| 1 | No existe el artefacto a desplegar: <ruta>. Revisa el stage de Build |
| --- | --- |

La ruta lleva escrita la versión del pom

`adapter-aws-0.1.0-SNAPSHOT.jar` deja de existir en cuanto alguien sube la versión del proyecto. Al cambiar la versión hay que **actualizar esta línea en los tres ambientes**.

Y ojo con el sufijo: el formato de versión cambia por ambiente (ver sección 7.4), así que la ruta de dev termina en `-SNAPSHOT.jar` y las de cert y producción no.

### 6.5. El nombre de la función[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

Sale de la credencial de despliegue, la misma que GenCLI escribe en el `deploy<ambiente>` del Jenkinsfile:

```
```

```
```

| 1 | deploydev = 'aws-lambda-mimovistarsuperapp-lambda-dev' |
| --- | --- |

El valor de esa credencial es el **nombre de la función tal como aparece en la consola de AWS**, no un ARN ni un secreto. Se valida contra `[A-Za-z0-9-_]{1,64}`:

```
```

```
```

| 1 | Nombre de funcion Lambda invalido [fn mi funcion] |
| --- | --- |

Se puede declarar en el properties, pero no es lo recomendado

`stages.delivery.functionName` gana sobre la credencial. Sirve para una prueba puntual, pero deja el nombre de un recurso de infraestructura versionado en el repositorio, y con él la ruta para desplegar por error desde una rama. Para el día a día, la credencial.

## 7. Los stages Build y Publish[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

### 7.1. Build[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

```
```

```
```

| 1 2 3 4 | dev.stages.build.type=maven_lib_artifactory dev.stages.build.releaseRepo=genesis-mvn-prod dev.stages.build.snapshotRepo=genesis-mvn-dev dev.stages.build.commandParams=clean package -DskipTests=true |
| --- | --- |

`commandParams` tiene que llegar hasta `package`: es la fase que produce el jar que el Delivery va a subir. Con `compile` el build pasa y el Delivery falla por artefacto inexistente.

### 7.2. Publish[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

```
```

```
```

| 1 2 | dev.stages.publish.type=maven_aws_lambda dev.stages.publish.releaseRepo=genesis-mvn-dev-local |
| --- | --- |

El Publish y el Delivery son dos cosas distintas

El Publish deja el jar en Artifactory, con su trazabilidad y su build info, igual que cualquier librería Maven. El Delivery lo sube a AWS. El primero es el registro de lo que se construyó; el segundo, el despliegue. Un `flow` sin `publish` despliega igual, pero no queda rastro del artefacto.

En producción el patrón es promover lo que ya pasó por certificación, sin recompilar:

```
```

```
```

| 1 2 3 | prod.stages.publish.type=maven_promote prod.stages.publish.sourceRepo=genesis-mvn-cert-local prod.stages.publish.targetRepo=genesis-mvn-prod-local |
| --- | --- |

### 7.3. Qué debe producir el módulo[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

AWS Lambda recibe el jar tal cual y lo ejecuta: **no resuelve dependencias**. El módulo tiene que producir un jar con todo dentro, lo que en Maven se consigue con `maven-shade-plugin` en la fase `package`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | <plugin>     <groupId>org.apache.maven.plugins</groupId>     <artifactId>maven-shade-plugin</artifactId>     <executions>         <execution>             <phase>package</phase>             <goals>                 <goal>shade</goal>             </goals>         </execution>     </executions> </plugin> |
| --- | --- |

Un jar sin dependencias despliega bien y falla al invocar

El pipeline no puede detectarlo: sube el archivo, AWS lo acepta y el despliegue termina en verde. El error aparece en la primera invocación, como un `ClassNotFoundException` en CloudWatch. Si el despliegue es correcto y la función no responde, es lo primero que hay que descartar.

El handler no se configura en el pipeline

La clase que AWS invoca —la que implementa `RequestHandler`— se declara en el recurso Lambda, no en el `devops.properties`. El pipeline solo reemplaza el código; si el handler apunta a una clase que ya no existe, la función falla al invocarse aunque el despliegue haya salido bien.

### 7.4. La versión del pom se valida por ambiente[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

El Publish verifica el formato de la versión antes de publicar, y el formato **no es el mismo en los tres ambientes**:

| Ambiente | Formato exigido | Ejemplo |
| --- | --- | --- |
| dev | `X.X.X-SNAPSHOT` | `0.1.0-SNAPSHOT` |
| cert | `X.X.X` | `0.1.0` |
| prod | `X.X.X` | `0.1.0` |

```
```

```
```

| 1 | En el ambiente DEV la versión de su proyecto (0.1.0) debe tener el formato: X.X.X-SNAPSHOT |
| --- | --- |

Esto arrastra al `artifactPath`

Como el nombre del jar lleva la versión, la ruta del Delivery cambia con el ambiente. Un `artifactPath` copiado de dev a cert apunta a un `-SNAPSHOT.jar` que en cert no se genera, y el Delivery falla con `No existe el artefacto a desplegar`.

## 8. Archivo completo de referencia[](26_Serverless%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20AWS%20Lambda.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 | ######################################################################## # <nombre-de-la-funcion> — despliegue a AWS Lambda # # Lo que el pipeline resuelve solo y NO va en este archivo: #   aws.accountId   <- credencial  aws-cta-<celula>-<ambiente> #   aws.region      <- credencial  aws-region-<celula>-<ambiente>  (por defecto us-east-1) #   aws.roleName    <- credencial  aws-role-<celula>-<ambiente> #   functionName    <- credencial  aws-lambda-<celula>-<key>-<ambiente> # #   publishVersion     true #   alias              (vacio: no se mueve ningun alias) #   timeoutSeconds     300 # # Para desplegar a Azure en lugar de AWS, se mueven DOS claves por ambiente: #   publish.type=maven_azure_function   y   delivery.type=azure_flex_function ########################################################################  language=java pckmgr=maven  codequality=false secretsSearch=false  # ####################### DEVELOPMENT ####################### #  dev.flow=build,publish,delivery  dev.stages.build.type=maven_lib_artifactory dev.stages.build.releaseRepo=genesis-mvn-prod dev.stages.build.snapshotRepo=genesis-mvn-dev dev.stages.build.commandParams=clean package -DskipTests=true  dev.stages.publish.type=maven_aws_lambda dev.stages.publish.releaseRepo=genesis-mvn-dev-local  dev.stages.delivery.type=aws_lambda dev.stages.delivery.artifactPath=src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0-SNAPSHOT.jar dev.stages.delivery.publishVersion=true  # ####################### CERTIFICATION ####################### # # Mismo bloque cambiando el repositorio Artifactory y, en el artifactPath, # la version sin el sufijo -SNAPSHOT  cert.flow=build,publish,delivery  cert.stages.build.type=maven_lib_artifactory cert.stages.build.releaseRepo=genesis-mvn-cert cert.stages.build.commandParams=clean package -DskipTests=true  cert.stages.publish.type=maven_aws_lambda cert.stages.publish.releaseRepo=genesis-mvn-cert-local  cert.stages.delivery.type=aws_lambda cert.stages.delivery.artifactPath=src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0.jar cert.stages.delivery.publishVersion=true  # ####################### PRODUCTION ####################### # # El stage build es necesario: el jar que se despliega lo produce el Build, # no se descarga de Artifactory  prod.flow=build,publish,delivery  prod.stages.build.type=maven_lib_artifactory prod.stages.build.releaseRepo=genesis-mvn-prod prod.stages.build.commandParams=clean package -DskipTests=true  prod.stages.publish.type=maven_promote prod.stages.publish.sourceRepo=genesis-mvn-cert-local prod.stages.publish.targetRepo=genesis-mvn-prod-local  prod.stages.delivery.type=aws_lambda prod.stages.delivery.artifactPath=src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0.jar prod.stages.delivery.publishVersion=true |
| --- | --- |
