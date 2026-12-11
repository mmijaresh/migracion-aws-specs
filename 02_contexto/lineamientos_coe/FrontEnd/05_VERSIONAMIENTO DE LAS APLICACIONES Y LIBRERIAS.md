---
title: "VERSIONAMIENTO DE LAS APLICACIONES Y LIBRERIAS"
module: "FrontEnd"
source_html: "05.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# VERSIONAMIENTO DE LAS APLICACIONES Y LIBRERIAS[](05_VERSIONAMIENTO%20DE%20LAS%20APLICACIONES%20Y%20LIBRERIAS.md)

Fecha: 05-05-2021 22:00

En el presente documento se describirá el lineamiento del versionamiento de las aplicaciones y librerías.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](05_VERSIONAMIENTO%20DE%20LAS%20APLICACIONES%20Y%20LIBRERIAS.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/05/2019 | Versión inicial | Samuel Ospina |
| 2.1 | 26/08/2019 | Ajustes | Samuel Ospina |
| 2.2 | 20/11/2019 | Nomenclatura de Librería, Componentes, Core y Common | Samuel Ospina |

## 2. VERSIONAMIENTO DE LAS APLICACIONES Y LIBRERIAS[](05_VERSIONAMIENTO%20DE%20LAS%20APLICACIONES%20Y%20LIBRERIAS.md)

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/app-lib-vers/lineamientos-a-5.PNG)

## 6.1. Peridiocidad[](05_VERSIONAMIENTO%20DE%20LAS%20APLICACIONES%20Y%20LIBRERIAS.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/app-lib-vers/lineamientos-a-6.PNG)
