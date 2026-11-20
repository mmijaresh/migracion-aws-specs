---
title: "Estructura de proyectos"
module: "Gobierno de API"
source_html: "06.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Estructura de proyectos

Para manejar un estándar de la documentación de las APIS, se ha planteado una estructura con la que se puede identificar y versionar de manera eficiente los diversos cambios que presentan un API a lo largo de su ciclo de vida:  

![documentation-project-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/project-structure.png)

### Estructura de carpetas[](06_Estructura%20de%20proyectos.md)

### `/version`[](06_Estructura%20de%20proyectos.md)

Carpeta donde se aloja el código fuente de las versiones de las APIs

#### `/flows`[](06_Estructura%20de%20proyectos.md)

Artefactos asociados a diagramas de secuencia que están asociados a los flujos funcionales de las operaciones, denominado como [Secuencia Técnica](32_Secuencia%20T%C3%A9cnica.md).

#### `/mapping`[](06_Estructura%20de%20proyectos.md)

Artefactos asociados al mapeo de los servicios (integración entre diversos sistemas) conocidos también como [Especificación Técnica](33_Especificaci%C3%B3n%20T%C3%A9cnica.md).

#### `/oas`[](06_Estructura%20de%20proyectos.md)

Artefactos donde se plasma las funcionalidades del servicio que son es entendible tanto por maquinas como humanos [OpenAPI Specification](03_OpenAPI%20Specification.md).

#### `/spec`[](06_Estructura%20de%20proyectos.md)

Artefactos donde se definen los requisitos del servicio a nivel funcional, tomando el nombre de [Perfil Funcional](30_Perfil%20Funcional.md).

En el siguiente enlace se puede encontrar el arquetipo referencial donde se cargan todos los cambios por parte de la documentación del Gobierno de API: [Documentación Referencial](https://bitbucket.org/telefonica-peru/api-ne-customer-customermanagement-oc-workshop)

## Terminología[](06_Estructura%20de%20proyectos.md)

Los proyectos están basados en la metodología **API First Design**, en donde se requiere crear la documentación de todo servicio antes de implementarlo. Se emplean los siguientes terminos para el entendimiento de la documentación:

- OpenAPI Specification: Define un estandar para la interfaz del servicio, el cual es agnostico al lenguaje de programación. Esto permite tanto humanos como personas descubrir y entender las capacidades de un servicio sin necesidad  de acceder al código fuente
- PlantUML: Herramienta que permite generar diagramas en base a código, facilita la documentación de los proyectos.
- Markdown: Herramienta que facilita la generación de página HTML empleando texto plano fácil de leer y escribir
- YAML: Archivo que mantiene un formato para estructurar datos.
