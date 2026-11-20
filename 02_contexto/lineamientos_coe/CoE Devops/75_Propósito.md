---
title: "Propósito"
module: "CoE Devops"
source_html: "75.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

**El siguiente documento tiene como propósito guiar al lector en la ejecución del Pipeline de eliminación de versión de APIM en los ambientes de cert y prod.**

**Está dirigido a los Lideres Técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de eliminar una versión en concreto del APIM en Certificación o Producción.**

| Versión | Fecha | Autor |
| --- | --- | --- |
| 1.0 | 03/03/2025 | Daniel Márquez |

# Propósito[](75_Prop%C3%B3sito.md)

Para garantizar un buen manejo de versiones en las Apis del APIM, se establece el proceso de 'delete' para las versiones desplegadas ya deprecadas en el Azure Api Mangment.

El job de delete de Apis necesita una serie de parámetros necesarios para su ejecución, mostrados en este documento.

# Introducción[](75_Prop%C3%B3sito.md)

![Jenkins-Pipeline-DeleteApiDeployment-Flujo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/flujo-pipeline-apim-delete.png)

*Figura 1 - Flujo del Pipeline de Delete APIM*

El pipeline de Delete APIM es un activo de DevOps que pretende realizar la eliminación de una versión en específico en el APIM de algún api que ya no esté en uso, sin la necesidad de ejecutar un Rollback.

En este documento se describe los pasos a seguir configurar y ejecutar el pipeline Delete de APIM.

# Alcance[](75_Prop%C3%B3sito.md)

- El pipeline solo realiza la eliminación de versión a proyectos publicados desde el pipeline de APIM.
- El pipeline realiza la eliminación de la versión utilizando las fuentes en las ramas 'develop' (para el ambiente de certificación) y 'main' (para el ambiente de producción) de Bitbucket. Esto es necesario para que el pipeline tome algunos valores de la configuración, como el API ID, API Name, etc...
- El pipeline elimina la versión que se especifica en el parámetro VERSION_TO_DELETE.

# Limitaciones[](75_Prop%C3%B3sito.md)

- Solo se soporta proyectos de API que tengan la estructura del proyecto recomendada.

# Requisitos[](75_Prop%C3%B3sito.md)

- URL del repositorio de Bitbucket del proyecto de API.
- Permisos para ejecutar el pipeline de rollback.
- Número de la versión que se requiere eliminar.

# Primer paso:[](75_Prop%C3%B3sito.md)

Ubicar el pipeline en la siguiente ruta: `integracion_[entorno]/Tools/DeleteApiDeployment`, tenga encuenta que solo está disponible para los entornos de cert y prod.

![Jenkins-Pipeline-DeleteApiDeployment-Ubicacion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/ubicacion-pipeline-apim-delete.png)

# Segundo paso:[](75_Prop%C3%B3sito.md)

Hacer click en el boton de 'Build with Parameters' o 'Construir con parámetros'.

![Jenkins-Pipeline-DeleteApiDeployment-Ubicacion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/build-pipeline-apim-delete.png)

# Tercer paso:[](75_Prop%C3%B3sito.md)

Llenar los parámetros requeridos por el pipeline, en este caso solicitará:

- **GIT_URL**: Debe colocar la url del repositorio del api que desea eliminar su versión, es importante que mantenga el siguiente formato: "[https://bitbucket.org/proyecto/aplicacion-ejemplo.git](https://bitbucket.org/proyecto/aplicacion-ejemplo.git)"

- **VERSION_TO_DELETE**: Debe de validar el nombre de la api a eliminar en Azure y tomar la version al final del nombre, por ejemplo:
    - Si en Azure el nombre del api es: 'api-ne-service-nombreservicio-oc-v1', solo se va a colocar '1'.
    - Si en Azure el nombre del api es: 'api-ne-customer-accountmanagement-oc-v1-pmx2', solo se va a colocar '1-pmx2'.

![Jenkins-Pipeline-DeleteApiDeployment](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/pipeline-apim-delete-params.png)
