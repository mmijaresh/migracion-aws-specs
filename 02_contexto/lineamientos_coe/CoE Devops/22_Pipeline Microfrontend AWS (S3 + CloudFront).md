---
title: "Pipeline Microfrontend AWS (S3 + CloudFront)"
module: "CoE Devops"
source_html: "22.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Microfrontend AWS (S3 + CloudFront)[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

## 1. Propósito[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

El propósito de este documento es guiar en la creación y ejecución del pipeline que despliega microfrontends en un bucket S3 y refresca la distribución CloudFront que los sirve.

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que requiera desplegar un microfrontend sobre AWS.

## 2. Requisitos[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

- Accesos a Bitbucket para la actualización de fuentes
- Accesos a la herramienta DevOps: Jenkins
- Cuenta AWS, rol de despliegue y bucket S3 provistos por el equipo de **Ingeniería**

## 3. Alcance de funcionalidades[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

Este pipeline publica artefactos estáticos de un microfrontend —el HTML y el bundle JavaScript— en S3, y opcionalmente invalida la caché de CloudFront.

**Es el mismo pipeline que despliega las webs sobre Azure.** Lo que cambia el destino es una clave del `devops.properties`:

| `stages.delivery.type` | Destino | Agente que ejecuta el Delivery |
| --- | --- | --- |
| `azure_blob` | Blob Storage + Front Door | `genesisDeployLTS` |
| `aws_s3` | Bucket S3 + CloudFront | `agent-aws` |

El resto del flujo —Checkout, Prepare, CodeQuality, Build— es idéntico en los dos casos y corre en el mismo agente.

## 4. Configuraciones previas[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

### 4.1. Infraestructura AWS[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

Coordinar con el equipo de **Ingeniería**:

| Dato | Dónde se carga |
| --- | --- |
| ID de cuenta AWS (12 dígitos) | Credencial `aws-cta-<célula>-<ambiente>` |
| Región | Credencial `aws-region-<célula>-<ambiente>`, o se usa `us-east-1` |
| Nombre del rol de despliegue | Credencial `aws-role-<célula>-<ambiente>` |
| ID de la distribución CloudFront | Credencial `aws-s3-<célula>-<key>-<ambiente>` |
| Nombre del bucket S3 | `stages.delivery.bucket` del `devops.properties` |

Salvo el bucket, nada de esto se escribe en el repositorio. Las credenciales las crea el propio pipeline vacías la primera vez; solo hay que entrar a completarlas. Ver **[Configuración DevOps properties — Microfrontend S3](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)**, sección 5.

La autenticación se resuelve asumiendo el rol indicado, con credenciales temporales por sesión: **no se registran claves de AWS de larga duración en Jenkins**.

### 4.2. Archivo `cfg/devops.properties`[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

Ver **[Configuración DevOps properties — Microfrontend S3](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)**.

## 5. Creación del job[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

El job se crea desde GenCLI. Selecciona:

| Parámetro | Valor |
| --- | --- |
| `TIPO` | `Frontend` |
| `TECNOLOGIA` | `NODE24` |
| `PERFIL` | `Web AWS` |
| `REPOSITORIO` | URL del repositorio en Bitbucket |
| `NOMBRE` | Se autocompleta desde la URL |
| `KEY` | `web` |

En AWS el KEY no es decorativo

`KEY` compone el nombre de la credencial que guarda el ID de CloudFront:

```
```

```
```

| 1 | aws-s3-<célula>-<KEY>-<ambiente>   ->   aws-s3-mimovistarsuperapp-web-dev |
| --- | --- |

Usa `web`, que es el valor con el que viene precargado el campo, salvo que te indiquen otro. Si pones cualquier otra cosa, el pipeline buscará una credencial que no existe y se saltará la invalidación de CloudFront sin avisar.

El perfil Web está desdoblado por nube

`Web Azure` genera un job que despliega a Blob Storage y `Web AWS` uno que despliega a S3. Es lo único que GenCLI no puede deducir de los demás parámetros, y de ello depende el formato del `deploy<ambiente>` del Jenkinsfile.

Esta versión de GenCLI corresponde a la HU **TIADIG-2752 — [AD] [DevOps] Actualización del GenCLI**.

El Jenkinsfile generado queda así:

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | @Library('shared-library-genesis-bitbucket') _  deliveryPipeline {     type = 'FRONTEND_MFE_AWS'     project = 'ng-mf-mimovistar-paquetes-fork'     gitUrl = 'https://bitbucket.org/integratelperu/ng-mf-mimovistar-paquetes-fork.git'     credentials = 'bitbucket-utk-dso-gitflow'     deploydev = 'aws-s3-mimovistarsuperapp-web-dev' } |
| --- | --- |

Al generar, GenCLI deja listas las credenciales

En la misma corrida crea vacías las cuatro credenciales de AWS del ambiente, en el dominio de la célula. En el log:

```
```

```
```

| 1 2 | Credenciales creadas vacias en el dominio [MiMovistarSuperApp], pendientes de completar:   aws-cta-mimovistarsuperapp-dev, aws-region-..., aws-role-..., aws-s3-mimovistarsuperapp-web-dev |
| --- | --- |

GenCLI no sobreescribe un job que ya existe

Si el job ya está creado, la generación **aborta** y no continúa con los demás ambientes. Para regenerarlo hay que borrarlo antes en las tres carpetas (`<célula>_dev`, `_cert` y `_prod`). Borrar el job no borra las credenciales.

## 6. Ejecución del pipeline[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

### 6.1. Stages[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

| # | Stage | Qué hace |
| --- | --- | --- |
| 1 | Checkout | Descarga fuentes, elige el agente de Delivery y determina qué se publicará |
| 2 | SecretsSearch | Escaneo de secretos |
| 3 | Prepare | Deja el `.npmrc` y ejecuta `pnpm install` |
| 4 | CodeQuality | Tests y análisis SonarQube |
| 5 | Build | Compila el microfrontend |
| 6 | Delivery | Publica en S3 e invalida CloudFront |
| 7 | DastScan | Escaneo dinámico |
| 8 | Promote Release / Production | Según el ambiente y el gitflow |

(((Diagrama de los stages en una fila, destacando con color distinto el stage Delivery. Mismo formato que los diagramas de los pipelines de Azure)))

### 6.2. Qué verás en el log[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

**En el Checkout**, el agente elegido y la carpeta que se va a publicar:

```
```

```
```

| 1 2 | Agente de Delivery: agent-aws Artefactos a publicar: dist/webview/** |
| --- | --- |

**En el Delivery**, la sincronización contra S3:

```
```

```
```

| 1 | + aws s3 sync dist/webview s3://<bucket>/<prefix> --delete |
| --- | --- |

### 6.3. Validaciones antes de desplegar[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

El pipeline comprueba, en este orden:

1. Que la cuenta, la región y el rol estén configurados y no sean placeholders.
2. Que el rol pertenezca a la cuenta configurada.
3. Que el bucket exista.
4. Que la carpeta de `sourcePaths` exista en el workspace.

Si falla la última, el mensaje apunta al stage correcto:

```
```

```
```

| 1 | No existe la carpeta a publicar: dist/webview. Revisa el stage de Build |
| --- | --- |

## 7. Verificación[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

Tras una ejecución correcta, en el log del Delivery:

```
```

```
```

| 1 2 3 4 5 | AWS S3 Delivery - account: <cuenta> AWS S3 Delivery - region: us-east-1 AWS S3 Delivery - bucket: <bucket> AWS S3 Delivery - sources: dist/webview AWS S3 Delivery - prefix: <prefijo> |
| --- | --- |

Y en la consola de AWS, los archivos bajo el prefijo configurado.

(((Captura del bucket S3 tras un despliegue correcto, mostrando index.html y el bundle .js con su fecha de modificación. Es la confirmación de que el pipeline llegó hasta el final)))

## 8. Errores frecuentes[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

| Mensaje | Causa | Solución |
| --- | --- | --- |
| `Required command is not available on Jenkins agent: aws` | El Delivery corrió en el agente equivocado porque `stages.delivery.type` no es `aws_s3` | Revisar la clave y la línea `Agente de Delivery` del log del Checkout |
| `AWS configuration is required: aws.accountId` | La credencial `aws-cta-<célula>-<ambiente>` no existe o está vacía | Completarla en Manage Jenkins → Credentials |
| `la credencial [...] existe pero esta vacia` | La credencial se creó sola pero nadie le puso valor | Completarla. Si es la de `aws-s3-...`, el despliegue igual funciona pero sin invalidar CloudFront |
| `Job <nombre> already exists` | GenCLI no sobreescribe jobs | Borrar el job en las tres carpetas y volver a generar |
| `AWS role/account mismatch` | El rol pertenece a otra cuenta | Verificar que `roleName` y `accountId` sean del mismo ambiente |
| `No existe la carpeta a publicar` | `sourcePaths` no coincide con la salida del build | Comparar con el `output.path` del bundler |
| Build verde, bucket vacío | No se trasladó ningún archivo | Revisar la línea `Artefactos a publicar` del Checkout |

## 9. Limitaciones conocidas[](22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)

- **No hay promoción de artefacto entre ambientes.** Cada ambiente reconstruye y vuelve a sincronizar: no se mueve el mismo bundle de cert a prod.
