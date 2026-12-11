---
title: "Creación de estructura de archivos para pipeline de APIM"
module: "Integración"
source_html: "27.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Creación de estructura de archivos para pipeline de APIM[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

El propósito de este documento es guiar en la creación de la estructura de archivos necesaria para el despliegue de un API utilizando el pipeline de APIM.

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que necesite configurar su repositorio para hacer uso del pipeline de APIM

## CONTROL DE VERSIONES DEL DOCUMENTO[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|02/05/2022|Versión inicial|Alex Paredes|
​

### 1. Propósito[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

El propósito de este documento es guiar en la creación de la estructura de archivos necesaria para el despliegue de un API utilizando el pipeline de APIM.

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que necesite configurar su repositorio para hacer uso del pipeline de APIM

### 2. Requisitos[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

- Repositorio en bitbucket con acceso para editar fuentes
- OpenAPI Specification(Archivo de Especificación OpenAPI)
- Politicas de operaciones de API Management - Opcional
- Properties (Named Values) - Opcional

### 3. Estructura de archivos y directorios[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

En el repositorio de archivos se deberia de definir la siguiente estructura de archivos.

![Estructura de archivos para APIM](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/dir.png)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | ├── src   │   ├── v1   │   │   ├── contract   │   │   │   ├── OAS-demodevops.yml   │   │   ├── policies   │   │   │   ├── Policy-allOperations.xml   │   │   │   ├── Policy-specificOperation.xml   │   │   ├── properties   │   │   │   ├── Property-value.yml   │   ├── main.yml   ├── cfg   │   ├── devops.properties   └── .gitignore |
| --- | --- |

- Nota: Los nombres de los directorios y archivos y prefijos de archivos ya se han establecido por convensión y no se deberian de alterar

### Prefijo de archivos[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

- **OAS**: este prefijo se utiliza para los archivos de OpenAPI Specification seguido del nombre del API.
- 

**Policy**: se utiliza para los archivos que contienen la definición de las politicas de API

  - Todas las operaciones **allOperations.xml**: se definen las politicas que afectan a todas las operaciones del API.

![Politica para todas las operaciones](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/o1.png)

  - Operaciones específicas **specificOperation.xml**: se definen las políticas que afectan a una sola operación, el nombre que va seguido del prefijo hace referencia al valor de la propiedad `operationId` de los métodos en los paths del archivo OAS.

![Politica para todas las operaciones](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/o2.png)

- **Property**: se utiliza para archvos que definen secretos(Named Values) del servicio de Azure Api Management(APIM)
  

![Propiedades de APIM](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/p1.png)

### Nombres de directorios[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

- **v1/**: directorio donde se ubican los archivos de la versión major del API por ejemplo v1 hace referencia a 1.x.x
- **contract/**: directorio donde se ubica el archivo de especificación OpenAPI.
- **policies/**: directorio donde se ubican los archivos de la definición de politicas de API.
- **properties/**: directorio donde se ubican los archivos de definición de secretos(Named Values)

### Nombres de archivos[](27_Creaci%C3%B3n%20de%20estructura%20de%20archivos%20para%20pipeline%20de%20APIM.md)

- **main.yml**: archivo que define la versión actual y la versión de rollback que se publicará en el servicio de APIM de azure.

![Archivo main de APIM](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/m1.png)
