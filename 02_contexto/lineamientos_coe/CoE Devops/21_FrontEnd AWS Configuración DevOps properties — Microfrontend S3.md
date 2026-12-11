---
title: "FrontEnd AWS: Configuración DevOps properties — Microfrontend S3"
module: "CoE Devops"
source_html: "21.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# FrontEnd AWS: Configuración DevOps properties — Microfrontend S3[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

## 1. Propósito[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

El propósito de este documento es guiar en la configuración del archivo `cfg/devops.properties` para los microfrontends que se publican en un bucket S3 y se sirven a través de CloudFront.

Este documento está dirigido a los LT, arquitectos, developers y operaciones que necesiten desplegar un microfrontend sobre AWS.

## 2. Requisitos[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

- Cuenta AWS, rol de despliegue y bucket S3 provistos por el equipo de **Ingeniería**
- Repositorios Artifactory del equipo creados

## 3. Stages a declarar[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

El `flow` de un microfrontend tiene **tres** stages:

| Stage | Qué hace |
| --- | --- |
| `prepare` | Deja el `.npmrc` e instala dependencias |
| `build` | Compila el microfrontend |
| `delivery` | Publica el resultado en S3 e invalida CloudFront |

No es necesario declarar los demás stages

Checkout, SecretsSearch, CodeQuality, DastScan y los dos Promote los ejecuta el pipeline por su cuenta según el ambiente. Tampoco hay stage `publish`: un microfrontend se despliega, no se publica como paquete.

Es el mismo pipeline que el de web sobre Azure

La clave `stages.delivery.type` decide el destino: `azure_blob` o `aws_s3`. Todo lo demás —Checkout, Prepare, CodeQuality, Build— es idéntico en los dos casos, y también es esta clave la que determina en qué agente corre el Delivery.

## 4. Configuración base[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

```
```

```
```

| 1 2 3 4 5 | language=node pckmgr=pnpm  codequality=false secretsSearch=false |
| --- | --- |

Los flags solo aplican en dev

- **Dev:** `codequality` y `secretsSearch` se respetan. Lo que se declare aquí es lo que se ejecuta.
- **Cert:** ambos stages son **mandatorios** y se ejecutan siempre, valga lo que valga el flag. Cualquier exoneración se gestiona con el equipo **AD**.
- **Producción:** no aplican.

Consecuencia práctica: si el proyecto aún no tiene tests ni `cfg/sonar.properties`, deja `codequality=false` en dev, pero prepara el archivo antes de encender el job de cert, donde el flag no se respeta y la quality gate es bloqueante.

## 5. El contexto AWS ya no va en este archivo[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

La cuenta, la región y el rol salen de **credenciales de Jenkins nombradas por convención**. No hay que declararlos.

| Dato | Credencial | Si falta |
| --- | --- | --- |
| ID de cuenta | `aws-cta-<célula>-<ambiente>` | El stage falla |
| Región | `aws-region-<célula>-<ambiente>` | Se usa `us-east-1` |
| Nombre del rol | `aws-role-<célula>-<ambiente>` | El stage falla |
| ID de CloudFront | `aws-s3-<célula>-<key>-<ambiente>` | Se publica en S3 sin invalidar |

Para la célula `mimovistarsuperapp` en dev son `aws-cta-mimovistarsuperapp-dev`, `aws-region-mimovistarsuperapp-dev`, `aws-role-mimovistarsuperapp-dev` y `aws-s3-mimovistarsuperapp-web-dev`.

Las credenciales se crean solas, vacías

No hay que darlas de alta a mano. Tanto GenCLI al generar el job como el pipeline al ejecutar el Delivery las crean vacías si no existen, en el dominio de la célula (`domain/MiMovistarSuperApp/`) cuando ese dominio existe, y en el global si no.

Una credencial que ya existe **no se toca nunca**: ni se sobrescribe ni se mueve.

En el log aparecen listadas:

```
```

```
```

| 1 2 | AWS S3 Delivery - credenciales por convencion: aws-cta-mimovistarsuperapp-dev, aws-region-..., aws-role-..., aws-s3-mimovistarsuperapp-web-dev AWS: credenciales creadas vacias en el dominio [MiMovistarSuperApp], pendientes de completar: ... |
| --- | --- |

Solo queda entrar a **Manage Jenkins → Credentials** y poner el valor.

La autenticación se resuelve asumiendo el rol con credenciales temporales por sesión: **no se registran claves de AWS de larga duración en Jenkins**.

Una credencial vacía no es lo mismo que una que falta

Si existe pero no tiene valor, el log lo dice y el stage falla igual:

```
```

```
```

| 1 2 | AWS: la credencial [aws-cta-mimovistarsuperapp-dev] existe pero esta vacia. Completa su valor en Jenkins. AWS configuration is required: aws.accountId |
| --- | --- |

### 5.1. Si necesitas apartarte de la convención[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

Las claves `<ambiente>.aws.accountId`, `.region` y `.roleName` siguen funcionando y **ganan** sobre la credencial. Son para casos excepcionales, como un proyecto que despliega en una cuenta que no es la de su célula.

Un valor con marcador de plantilla (`__FILL_`, `TBD`, `TODO`) cuenta como **no declarado**: se ignora y se busca la credencial.

## 6. El stage Delivery[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

Cuatro claves, y ninguna más:

```
```

```
```

| 1 2 3 4 | dev.stages.delivery.type=aws_s3 dev.stages.delivery.bucket=mi-bucket-dev dev.stages.delivery.sourcePaths=dist/webview dev.stages.delivery.destinationPrefix=paquetes |
| --- | --- |

### 6.1. Detalle de las claves[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

| Clave | Qué hace |
| --- | --- |
| `type=aws_s3` | Fija el destino en S3 y manda el stage al agente con la CLI de AWS. El otro valor posible es `azure_blob` |
| `bucket` | Bucket destino. Debe existir; el pipeline lo verifica antes de sincronizar |
| `sourcePaths` | Carpeta o carpetas a publicar, separadas por coma |
| `destinationPrefix` | Prefijo dentro del bucket |

`type` es la clave que elige el agente

Con `aws_s3` el Delivery corre en `agent-aws`, que tiene la CLI de AWS. Con `azure_blob` corre en el agente de Azure. Si la clave falta o está mal escrita, el stage aterriza en el agente equivocado y falla con:

```
```

```
```

| 1 | Required command is not available on Jenkins agent: aws |
| --- | --- |

En el log del Checkout se imprime el agente elegido: `Agente de Delivery: agent-aws`.

### 6.2. Lo que el pipeline pone por defecto[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

Son valores que casi nunca cambian, así que no hace falta escribirlos:

| Clave | Valor por defecto |
| --- | --- |
| `appendSourceName` | `false` — el contenido va directo bajo el prefijo, sin añadir el nombre de la carpeta origen |
| `deleteRemoved` | `true` — se borra en S3 lo que ya no está en origen |
| `cacheControl` | `no-cache, no-store, must-revalidate` |
| `invalidationPaths` | `/<destinationPrefix>/*` — con `destinationPrefix=paquetes` queda `/paquetes/*` |
| `distributionId` | El valor de la credencial `aws-s3-<célula>-<key>-<ambiente>` |

Todas se pueden declarar explícitamente si un proyecto necesita otra cosa, y lo declarado gana.

`appendSourceName` cambió de valor por defecto

Antes era `true`. Un proyecto que no la declarara publicaba en `s3://bucket/<prefijo>/<carpeta>` y ahora publica en `s3://bucket/<prefijo>`. Si tenías un microfrontend funcionando sin declararla, revisa la ruta destino antes de desplegar.

### 6.3. Cómo se compone el comando[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

Con la configuración de arriba, el despliegue ejecuta:

```
```

```
```

| 1 2 | aws s3 sync dist/webview s3://mi-bucket-dev/paquetes --delete \   --cache-control "no-cache, no-store, must-revalidate" |
| --- | --- |

Con `appendSourceName=true` el destino habría sido `s3://mi-bucket-dev/paquetes/webview`.

### 6.4. `sourcePaths` hace doble trabajo[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

Esta es la clave más importante del bloque, porque **gobierna dos cosas a la vez**: qué archivos se trasladan desde el agente que compila hasta el que despliega, y qué se sincroniza contra S3.

Por qué es una sola clave y no dos

Evita el fallo clásico de este patrón: empaquetar una carpeta y subir otra, y terminar con un build verde y un bucket vacío.

Tiene que coincidir con la salida del build

Si alguien cambia el `output.path` del bundler y no actualiza esta clave, no se subirá nada **sin que nada falle**.

Comprueba en `rspack.config.*.ts` (o el bundler que uses) dónde escribe el build:

```
```

```
```

| 1 2 3 4 | output: {   path: path.resolve(__dirname, 'dist', 'webview'),   filename: 'paquetes-webview.js', } |
| --- | --- |

### 6.5. CloudFront[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

El ID de la distribución sale de la credencial de despliegue, la misma que GenCLI escribe en el `deploy<ambiente>` del Jenkinsfile:

```
```

```
```

| 1 | deploydev = 'aws-s3-mimovistarsuperapp-web-dev' |
| --- | --- |

Si esa credencial está vacía, el despliegue publica en S3 y **salta la invalidación sin fallar**. Es válido mientras la distribución no esté creada; en el log se ve así:

```
```

```
```

| 1 | AWS: la credencial [aws-s3-mimovistarsuperapp-web-dev] existe pero esta vacia. |
| --- | --- |

Con el valor puesto aparecen las dos líneas que lo confirman:

```
```

```
```

| 1 2 | AWS S3 Delivery - cloudfront: E3CQ61EWF15FSH CloudFront: invalidacion I2XXXXXXXX creada sobre /paquetes/* |
| --- | --- |

El ID se imprime en claro en el log

Jenkins solo enmascara el valor de una credencial dentro del bloque que la enlaza, y esa línea sale después. Para un identificador de distribución no es un problema, pero conviene saberlo.

## 7. El stage Build[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

```
```

```
```

| 1 | dev.stages.build.command=pnpm build:webview:html |
| --- | --- |

Qué debe producir el comando

Exactamente la carpeta declarada en `sourcePaths`. En un microfrontend con WebView, el script suele encadenar el bundle y la generación del HTML:

```
```

```
```

| 1 2 | "build:webview": "rspack build --config rspack.config.webview.ts --mode production", "build:webview:html": "pnpm run build:webview && node scripts/prepareWebviewHtml.mjs" |
| --- | --- |

## 8. Archivo completo de referencia[](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 | ######################################################################## # <nombre-del-mfe> — despliegue a S3 + CloudFront # # Lo que el pipeline resuelve solo y NO va en este archivo: #   aws.accountId      <- credencial  aws-cta-<celula>-<ambiente> #   aws.region         <- credencial  aws-region-<celula>-<ambiente>  (por defecto us-east-1) #   aws.roleName       <- credencial  aws-role-<celula>-<ambiente> #   distributionId     <- credencial  aws-s3-<celula>-<key>-<ambiente> # #   appendSourceName   false #   deleteRemoved      true #   cacheControl       no-cache, no-store, must-revalidate #   invalidationPaths  /<destinationPrefix>/* ########################################################################  language=node pckmgr=pnpm  codequality=false secretsSearch=false  # ####################### DEVELOPMENT ####################### #  dev.flow=prepare,build,delivery  dev.stages.prepare.type=node dev.stages.prepare.repository=mimovistarsuperapp-npm-dev dev.stages.prepare.command=pnpm install --frozen-lockfile  dev.stages.build.command=pnpm build:webview:html  dev.stages.delivery.type=aws_s3 dev.stages.delivery.bucket=<bucket de dev> dev.stages.delivery.sourcePaths=dist/webview dev.stages.delivery.destinationPrefix=paquetes  # ####################### CERTIFICATION ####################### # # Mismo bloque cambiando el bucket y el repositorio npm  # ####################### PRODUCTION ####################### # # Mismo bloque cambiando el bucket y el repositorio npm |
| --- | --- |
