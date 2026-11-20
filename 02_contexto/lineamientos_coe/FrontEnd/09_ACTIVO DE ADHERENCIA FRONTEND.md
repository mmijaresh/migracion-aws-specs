---
title: "ACTIVO DE ADHERENCIA FRONTEND"
module: "FrontEnd"
source_html: "09.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# ACTIVO DE ADHERENCIA FRONTEND[](09_ACTIVO%20DE%20ADHERENCIA%20FRONTEND.md)

En el presente documento se describirá la configuración de activo de adherencia frontend.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](09_ACTIVO%20DE%20ADHERENCIA%20FRONTEND.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito[](09_ACTIVO%20DE%20ADHERENCIA%20FRONTEND.md)

El propósito de este documento es describir la confgiración del activo de adherencia frontend.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG)

## 3. Activo de adherencia Frontend[](09_ACTIVO%20DE%20ADHERENCIA%20FRONTEND.md)

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto.

### 3.1. Configuración[](09_ACTIVO%20DE%20ADHERENCIA%20FRONTEND.md)

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo:

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**:

```
```

```
```

| 1 | dev.flow=token,prepare,scanstatic,build,delivery |
| --- | --- |

**PASO 2**
Añadir debajo la configuración del paso:

```
```

```
```

| 1 2 3 | # scanstatic dev.stages.scanstatic.type=code dev.stages.scanstatic.command=npm run tdp-scan |
| --- | --- |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente:

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | "scripts": {   ...   "tdp-scan": "tdp-parse scan --project angular" }, ... "dependencies": {   ...   "@tdp/parse": "^1.0.3", } |
| --- | --- |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react"

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)
