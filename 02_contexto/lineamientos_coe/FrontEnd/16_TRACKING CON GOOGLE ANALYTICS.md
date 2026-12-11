---
title: "TRACKING CON GOOGLE ANALYTICS"
module: "FrontEnd"
source_html: "16.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# TRACKING CON GOOGLE ANALYTICS[](16_TRACKING%20CON%20GOOGLE%20ANALYTICS.md)

En el presente documento se describirán los lineamientos para hacer el tracking a los request y response de los servicios utilizados en las diferentes mesas.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](16_TRACKING%20CON%20GOOGLE%20ANALYTICS.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/08/2021 | Versión inicial | Samuel Ospina |
| 2.1 | 31/08/2021 | Ajustes | Richard Pantoja |

## 2. PROPÓSITO[](16_TRACKING%20CON%20GOOGLE%20ANALYTICS.md)

En el presente documento se describirán los lineamientos para hacer el tracking a los request y response de los servicios utilizados en las diferentes mesas que Arquitectura de Digital soporta.

## 3. OBJETIVOS[](16_TRACKING%20CON%20GOOGLE%20ANALYTICS.md)

Poner el práctica las métricas desarrolladas en el ambiente de producción para medir la cantidad de errores que están ocurriendo en producción. Cuáles son los módulos mas defectuosos y los que menos caídas reportan para tomar decisiones correctivas y estratégicas.

## 4. VERSIONAMIENTO DE LAS APLICACIONES Y LIBRERIAS[](16_TRACKING%20CON%20GOOGLE%20ANALYTICS.md)

En el proyecto el nombramiento de las aplicaciones paquetes de Front se estableció con la siguiente estructura **lg-nombre-versionamiento.**

- **lg:** es para identificar el lenguaje de desarrollo de la librería Angular (ng), React(rt), JavaScript (va).
  - **nombre:** es el nombre único de la librería.
  - **versionamiento:** este se trata a continuación.

Para el nombramiento de las nuevas versiones de cada aplicativo o librería se utilizará el versionamiento semántico propuesto por SemVer en su versión 2.0.0 ( **[https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)** ).

**SemVer** propone utilizar **X.Y.Z** para el versionamiento de la siguiente forma:

- **X: Versión major.** Utilizado cuando se introducen cambios que no son compatibles con versiones anteriores.
- **Y: Versión minor.** Utilizado cuando se añaden nuevas funcionalidades y no se rompe la compatibilidad.
- **Z: Versión patch.** Corrección de errores compatible con versiones anteriores.

Lista de cambios que pueden implicar **versionamiento nivel 1** , cambios no retro compatibles:

- Eliminar operaciones o acciones sobre un recurso.
- Añadir nuevos parámetros de entrada o salida obligatorios.
- Modificar parámetros de entrada o salida de opcional a obligatorio.
- Modificar parámetros en operaciones (verbos sobre recursos) ya existentes.

Lista de cambios que pueden implicar **versionamiento nivel 2** , cambios retro compatibles:

- Añadir nuevas operaciones al servicio. Es decir, nuevas acciones sobre el recurso (PATCH, POST).
- Añadir parámetros de entrada o salida opcionales a peticiones sobre recursos ya existentes.
- Modificar parámetros de entrada o salida de obligatorios a opcionales.
- Añadir nuevas propiedades en la representación de un recurso que nos devuelve el servidor.

Lista de cambios que pueden implicar **versionamiento nivel3** , corrección de errores:

- Corrección de bugs.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/tracking-google-analytics/lineamientos-a-5.PNG)

### 4.1. Peridiocidad[](16_TRACKING%20CON%20GOOGLE%20ANALYTICS.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/tracking-google-analytics/lineamientos-a-6.PNG)
