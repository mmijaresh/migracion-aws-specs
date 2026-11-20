---
title: "Pipeline de publicación de imágenes .tar en OpenShift"
module: "CoE Devops"
source_html: "98.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline de publicación de imágenes .tar en OpenShift[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

Fecha: 09-11-2026

El siguiente documento tiene como propósito guiar al lector en la configuración y uso del pipeline **OCP Image Tar Publish** (`ocpImageTarPublishPipeline`), que permite publicar en el registry interno de OpenShift (OCP On-premise) una imagen de contenedor entregada como archivo `.tar`. Está dirigido a los Líderes técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de publicar imágenes ya construidas en los clusters de OpenShift.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 09/11/2026 | Versión inicial | CoE DevOps |

## **DESCRIPCIÓN DEL PIPELINE:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

•   El pipeline toma una imagen de contenedor **ya construida** y exportada como archivo `.tar` (`docker save`), la escanea, la almacena en Artifactory y la publica en el registry interno de OpenShift.

•   La imagen se promueve entre ambientes **dev → cert → prod** utilizando Artifactory como repositorio intermedio: cert toma el `.tar` publicado en dev y prod toma el `.tar` publicado en cert.

•   Se debe utilizar cuando un proveedor o equipo entrega una imagen en formato `.tar` en lugar del código fuente, y dicha imagen debe llegar a OCP On-premise.  

**El pipeline NO realiza:**

•   Compilación de código fuente ni construcción de imágenes (no utiliza Dockerfile ni devops.properties).

•   Despliegue del microservicio (no ejecuta `oc apply` ni rollout); únicamente publica la imagen en el registry.

•   Envío de notificaciones (correo / Teams).  

**Flujo por ambiente:**

| AMBIENTE | ORIGEN DEL .TAR | ESCANEOS | CARPETA EN ARTIFACTORY | REGISTRY DESTINO |
| --- | --- | --- | --- | --- |
| dev | Archivo adjunto en el parámetro `FILE_TAR` | Secret Search + Trivy | `<mesa>-generic-dev-local/<namespace>/<microservicio>/<TAG>-dev` | OCP No Productivo |
| cert | Artifactory (carpeta de dev) | Secret Search | `<mesa>-generic-test-local/<namespace>/<microservicio>/<TAG>-beta` | OCP No Productivo |
| prod | Artifactory (carpeta de cert) | Ninguno | `<mesa>-generic-prod-local/<namespace>/<microservicio>/<TAG>` | OCP Productivo Monterrico u OCP Productivo Lince |

## **REQUISITOS:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

•   El archivo de imagen debe generarse con `docker save` indicando **repositorio:tag** (no por ID de imagen) y debe tener extensión `.tar`:

```
```

```
```

| 1 | docker save <repositorio>:<tag> -o <nombre-imagen>.tar |
| --- | --- |

•   La mesa (team) debe estar configurada en el archivo de equipos de la shared library, incluyendo la sección `secretsSearch` y `jenkinsCloud = docker` (el pipeline solo tiene variante docker).

•   El job de Jenkins debe estar ubicado dentro de una carpeta con la nomenclatura `<mesa>_<ambiente>` (ej. `mimesa_dev`, `mimesa_cert`, `mimesa_prod`). El ambiente y la mesa se obtienen del nombre de la carpeta.

•   Deben existir los repositorios de Artifactory: `<mesa>-generic-dev-local`, `<mesa>-generic-test-local` y `<mesa>-generic-prod-local`.

•   El namespace indicado en `NAMESPACE_CLUSTER` debe existir en el cluster destino y **tener el mismo nombre en todos los ambientes**.

•   En el namespace debe existir el ServiceAccount `sa-devops-arq` con permisos para hacer push de imágenes (image-builder), y el usuario OCP del cluster debe poder ejecutar `oc create token` para dicho ServiceAccount (coordinar con operaciones).

•   Los repositorios configurados en `gitUrls` deben tener una rama `main` (Secret Search siempre analiza esa rama).

•   Jenkins debe tener instalado el plugin **File Parameters** (parámetro tipo `stashedFile`).

•   Credenciales registradas en Jenkins:

| ID DE CREDENCIAL | TIPO | USO |
| --- | --- | --- |
| `bitbucket-utk-dso-gitflow` | Usuario / contraseña | Clonado de los repositorios para Secret Search |
| `token-artifactory-devops` | Secret text | Autenticación contra Artifactory (subida y descarga del `.tar`) |
| `ArtifactoryPrivado` | Servidor Artifactory | Obtención de la URL del servidor de Artifactory |
| `ocp-user-cluster-no-prod-lince` | Usuario / contraseña | Login en el cluster OCP No Productivo (dev / cert) |
| `ocp-user-cluster-prod-monterrico` | Usuario / contraseña | Login en el cluster OCP Productivo Monterrico |
| `ocp-user-cluster-prod-lince` | Usuario / contraseña | Login en el cluster OCP Productivo Lince |
| `azure-genesis` | Azure | Carga del reporte de Secret Search en Azure Storage (security-metrics) |

## **JENKINSFILE:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

Crear el archivo `Jenkinsfile` indicando el tipo de pipeline `OCP_IMAGE_TAR_PUBLISH` y los repositorios que serán analizados por Secret Search:

```
```

```
```

| 1 2 3 4 5 6 7 | @Library('shared-library-genesis-bitbucket') _ deliveryPipeline {     type    = 'OCP_IMAGE_TAR_PUBLISH'     project = 'ocp-image-tar-publish'     gitUrls = ['https://bitbucket.org/integratelperu/<repositorio>.git']     credentials = 'bitbucket-utk-dso-gitflow' } |
| --- | --- |

•   `gitUrls` es **obligatorio** para dev y cert. Si está vacío, Secret Search lo reporta como hallazgo y el pipeline falla.

•   Las URLs deben tener el formato `https://bitbucket.org/integratelperu/<repositorio>(.git)`, ya que el nombre del repositorio se obtiene de dicha ruta.

•   Validar el nombre de la librería en `@Library` contra un Jenkinsfile existente de su mesa.  

## **PARÁMETROS DEL PIPELINE:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

| PARÁMETRO | TIPO | AMBIENTE | OBLIGATORIO | DESCRIPCIÓN |
| --- | --- | --- | --- | --- |
| `NAME_MICROSERVICE` | String | dev / cert / prod | Sí | Nombre del microservicio / imagen. |
| `TAG_IMAGE` | String | dev / cert / prod | Sí | Tag de la imagen. Se publica en el registry tal cual (sin sufijos). |
| `NAMESPACE_CLUSTER` | String | dev / cert / prod | Sí | Namespace de OCP donde se publicará la imagen. Se usa tal cual, sin sufijo por ambiente. |
| `FILE_TAR` | Archivo (stashedFile) | Solo dev | Sí | Archivo `.tar` de la imagen. |
| `SERVER_CLUSTER` | Choice | Solo prod | Sí | Cluster productivo destino: `OCP Productivo Monterrico` (por defecto) u `OCP Productivo Lince`. |

**Nota:** Los parámetros son dinámicos y se registran durante la ejecución. Por ello, la **primera ejecución** del job (o la primera después de un cambio de parámetros) solo registra los parámetros; a partir de la segunda ejecución se mostrará la opción *Build with Parameters*.

## **CLUSTERS DE OPENSHIFT:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

| CLUSTER | AMBIENTES | REGISTRY | API |
| --- | --- | --- | --- |
| OCP No Productivo | dev / cert | `default-route-openshift-image-registry.apps.ocpnprod7.gp.inet` | `https://api.openshift.apps.ocpnprod7.gp.inet:6443` |
| OCP Productivo Monterrico | prod | `default-route-openshift-image-registry.apps.ocpprod7.gp.inet` | `https://api.openshift.apps.ocpprod7.gp.inet:6443` |
| OCP Productivo Lince | prod | `default-route-openshift-image-registry.apps.ocpprod7lin.gp.inet` | `https://api.openshift.apps.ocpprod7lin.gp.inet:6443` |

## **ETAPAS DEL PIPELINE:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

**1. Checkout**

•   Limpia el workspace y valida que los parámetros `NAME_MICROSERVICE`, `TAG_IMAGE` y `NAMESPACE_CLUSTER` no estén vacíos.

•   Resuelve el cluster destino: dev y cert usan **OCP No Productivo**; prod usa el cluster seleccionado en `SERVER_CLUSTER`.

•   **Solo en dev:** recibe el archivo adjunto en `FILE_TAR`, valida que tenga extensión `.tar` y que no esté vacío. Los caracteres del nombre fuera de `[A-Za-z0-9._-]` se reemplazan por `_`.  

**2. Scan Image**

Ejecuta tres validaciones en paralelo. Todas finalizan aunque alguna encuentre hallazgos y, al terminar, si existe algún hallazgo el pipeline se detiene con un mensaje consolidado (secciones `[SECRET SEARCH]` y/o `[TRIVY]`, cada una con su "Acción:") **antes de publicar nada** en Artifactory o en el registry.

•   **Secret Search (dev y cert):** clona la rama `main` de cada repositorio de `gitUrls` y lo analiza con gitleaks, whispers y detect-secrets. El reporte se sube a Azure Storage. Si encuentra datos sensibles, el pipeline falla; si el job está configurado en `secretsSearch.jobNameWarning` de la mesa, solo se muestra una advertencia.

•   **Trivy (solo dev):** escanea las vulnerabilidades del `.tar` (`trivy image --scanners vuln --input <tar>`). El reporte `trivy-report.json` se archiva como artefacto del build. Si existen vulnerabilidades **CRITICAL** o **HIGH**, el pipeline falla indicando el conteo.

•   **Validations (dev y cert):** reservado para validaciones futuras; actualmente no realiza validaciones.  

En prod no se ejecutan escaneos, ya que se publica el mismo `.tar` escaneado en los ambientes anteriores.

**3. Promote Artifactory**

•   Almacena el `.tar` en Artifactory, en la carpeta:

```
```

```
```

| 1 | <mesa>-generic-<dev\|test\|prod>-local/<NAMESPACE_CLUSTER>/<NAME_MICROSERVICE>/<TAG_IMAGE><-dev\|-beta\|>/<nombre-original>.tar |
| --- | --- |

| AMBIENTE | REPOSITORIO | SUFIJO DE CARPETA | ORIGEN DEL .TAR |
| --- | --- | --- | --- |
| dev | `<mesa>-generic-dev-local` | `<TAG>-dev` | Parámetro `FILE_TAR` |
| cert | `<mesa>-generic-test-local` | `<TAG>-beta` | Carpeta de dev en Artifactory |
| prod | `<mesa>-generic-prod-local` | `<TAG>` | Carpeta de cert en Artifactory |

•   En cert y prod, la carpeta del ambiente anterior debe contener **exactamente un** archivo `.tar`; si no hay ninguno o hay más de uno, el pipeline falla.

•   Si el archivo ya existe en Artifactory, se sobrescribe.  

**4. Push registry**

•   Carga la imagen (`docker load`) y la etiqueta con el nombre destino:

```
```

```
```

| 1 | <registry-del-cluster>/<NAMESPACE_CLUSTER>/<NAME_MICROSERVICE>:<TAG_IMAGE> |
| --- | --- |

•   Inicia sesión en el cluster (`oc login`) con la credencial correspondiente y genera un token temporal (1 hora) para el ServiceAccount `sa-devops-arq` del namespace.

•   Publica la imagen en el registry mediante podman (`quay.io/podman/stable:v5.2`) y valida que se haya obtenido el digest. Al finalizar muestra en el log: `Imagen publicada en el registry: <imagen> (<digest>)`.

•   El tag publicado en el registry es el valor de `TAG_IMAGE` **sin** sufijos `-dev` / `-beta`.  

**5. Limpieza**

•   Al finalizar (con éxito o error) se eliminan las imágenes locales y los archivos temporales del workspace.  

## **Uso:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

### Ambiente Desarrollo[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

1. Ingresar a **Build with Parameters**, completar `NAME_MICROSERVICE`, `TAG_IMAGE` y `NAMESPACE_CLUSTER`, y adjuntar el archivo `.tar` en `FILE_TAR`. Luego dar clic en **Ejecución**.

![Parámetros del pipeline en desarrollo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/pipeline-ocp-image-tar-publish/01-parametros-dev.png)

1. El pipeline ejecutará los stages Checkout, Scan Image (Secret Search, Trivy y Validations), Promote Artifactory y Push registry.

![Stages del pipeline en desarrollo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/pipeline-ocp-image-tar-publish/02-stages-dev.png)

1. Revisar el reporte de vulnerabilidades `trivy-report.json`, disponible en los artefactos del build.

![Reporte de Trivy en los artefactos del build](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/pipeline-ocp-image-tar-publish/03-reporte-trivy.png)

1. Validar en el log del stage **Push registry** el mensaje `Imagen publicada en el registry: <imagen> (<digest>)`.

![Log de publicación en el registry](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/pipeline-ocp-image-tar-publish/04-log-push.png)

1. 

Verificar que el archivo `.tar` se encuentre en Artifactory, en la ruta `<mesa>-generic-dev-local/<namespace>/<microservicio>/<TAG>-dev/`.

2. 

Verificar en la consola de OpenShift que el ImageStream `<NAME_MICROSERVICE>` con el tag `<TAG_IMAGE>` se encuentre en el namespace.

### Ambiente Certificación[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

1. Ejecutar el job ubicado en la carpeta `<mesa>_cert` con **los mismos valores** de `NAME_MICROSERVICE`, `TAG_IMAGE` y `NAMESPACE_CLUSTER` usados en dev. En este ambiente no se adjunta archivo: el `.tar` se obtiene de Artifactory.

![Parámetros del pipeline en certificación](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/pipeline-ocp-image-tar-publish/07-parametros-cert.png)

1. El pipeline ejecutará Secret Search, copiará el `.tar` a `<mesa>-generic-test-local/.../<TAG>-beta/` y publicará la imagen en el registry No Productivo.

### Ambiente Producción[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

1. Ejecutar el job ubicado en la carpeta `<mesa>_prod` con **los mismos valores** usados en cert y seleccionar el cluster destino en `SERVER_CLUSTER` (`OCP Productivo Monterrico` u `OCP Productivo Lince`).

![Parámetros del pipeline en producción](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/pipeline-ocp-image-tar-publish/09-parametros-prod.png)

1. El pipeline copiará el `.tar` de cert a `<mesa>-generic-prod-local/.../<TAG>/` y publicará la imagen en el registry del cluster productivo seleccionado.

## **RESULTADOS:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

•   **Artifactory:** `<mesa>-generic-{dev|test|prod}-local/<namespace>/<microservicio>/<TAG>{-dev|-beta|}/<nombre-original>.tar`

•   **Registry de OpenShift:** `<registry>/<namespace>/<microservicio>:<TAG>`. El push crea o actualiza el ImageStream en el namespace.

•   dev y cert publican en el registry **No Productivo** con el mismo tag; prod publica en el cluster productivo seleccionado.

•   **Reporte de Trivy:** `trivy-report.json` como artefacto del build (solo dev).

•   **Reporte de Secret Search:** cargado en Azure Storage (security-metrics).  

## **CONSIDERACIONES:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

•   **La promoción es estricta:** cert y prod buscan el `.tar` usando los mismos `NAME_MICROSERVICE`, `TAG_IMAGE` y `NAMESPACE_CLUSTER`. Se deben usar los mismos valores en todos los ambientes y ejecutar los ambientes en orden (dev → cert → prod).

•   **No existe rollback:** si el stage Push registry falla luego de Promote Artifactory, el `.tar` permanece en Artifactory; al volver a ejecutar se sobrescribe. Publicar un tag existente sobrescribe la imagen en el registry.

•   Secret Search siempre analiza la rama `main` de los repositorios, independientemente del ambiente.

•   cert no ejecuta Trivy y prod no ejecuta escaneos; prod confía en el escaneo realizado en dev sobre el mismo archivo promovido.

•   El pipeline solo publica la imagen; el despliegue del microservicio debe realizarse por separado.

•   Si la ejecución se aborta manualmente o por timeout durante Secret Search, no se considera un hallazgo; el pipeline se detiene.  

## **ERRORES COMUNES:**[](99_Pipeline%20de%20publicaci%C3%B3n%20de%20im%C3%A1genes%20.tar%20en%20OpenShift.md)

| ERROR | CAUSA | SOLUCIÓN |
| --- | --- | --- |
| `El parámetro SERVER_CLUSTER es inválido` | Valor de cluster no reconocido en prod. | Seleccionar `OCP Productivo Monterrico` u `OCP Productivo Lince`. |
| Falla en Checkout por extensión o tamaño del archivo | El archivo adjunto no termina en `.tar` o está vacío. | Volver a generar el archivo con `docker save ... -o <nombre>.tar` y adjuntarlo nuevamente. |
| `No se encontró ningún archivo .tar en ...` | No se ejecutó el ambiente anterior o se usaron valores distintos de microservicio, tag o namespace. | Ejecutar primero el ambiente anterior y usar exactamente los mismos valores. |
| Más de un `.tar` en la carpeta de Artifactory | La carpeta del ambiente anterior contiene varios archivos `.tar`. | Dejar un único `.tar` en la carpeta (coordinar con el administrador de Artifactory). |
| `No se pudo obtener el nombre de la imagen cargada` | La imagen fue exportada por ID (`docker load` muestra `Loaded image ID:`). | Exportar con `docker save <repositorio>:<tag> -o <nombre>.tar`. |
| `La imagen ... no se subió correctamente al registry` | El push no devolvió digest (permisos, conectividad o namespace inexistente). | Validar que exista el namespace y el ServiceAccount `sa-devops-arq` con permisos de push (coordinar con operaciones). |
| Error de Secret Search por `datos sensibles` | Se detectaron secretos en los repositorios de `gitUrls`. | Eliminar los secretos de la rama `main` y volver a ejecutar. |
| `No se configuraron repositorios en 'gitUrls'...` | El Jenkinsfile no define `gitUrls`. | Agregar los repositorios en `gitUrls` del Jenkinsfile. |
| Error de Trivy con `CRITICAL: n, HIGH: m` | La imagen tiene vulnerabilidades CRITICAL o HIGH. | Revisar `trivy-report.json`, corregir las vulnerabilidades en la imagen y generar un nuevo `.tar`. |
