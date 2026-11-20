---
title: "Pipelines validacion Azure SP"
module: "CoE Devops"
source_html: "94.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipelines validacion Azure SP[](94_Pipelines%20validacion%20Azure%20SP.md)

## Introducción[](94_Pipelines%20validacion%20Azure%20SP.md)

La siguiente página tiene como objetivo definir e instruir el uso de los pipelines de validación de Credenciales de Azure Service Principal. 

A través de este pipeline se puede validar por dominios (equipos) las credenciales que esten registradas en Jenkins y que tengan azure en su nombre, este pipeline permite loguearse con cada una de esas credenciales para validar su estado y posteriormente almacenarlas en un Table Storage.

---

## Ubicación del Pipeline[](94_Pipelines%20validacion%20Azure%20SP.md)

El pipeline se encuentra ubicado en las siguiente rutas:
    - Pipeline para validar y actualizar en el table storage todas las credenciales: Genesis_dev/Tools/validate-credentials.
    - Pipeline para validar el estado actual de las credenciales: {team}_dev/Tools/validate-azure-credentials

### Pipeline para validar y actualizar en el table storage todas las credenciales[](94_Pipelines%20validacion%20Azure%20SP.md)

![Pipeline de actualización](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/serviceprincipal/pipeline-de-actualizacion.png)

El pipeline de validación/actualización de Credenciales nace como una solución para el equipo de Devops ante los errores de pipelines que suelen surgir por credenciales expiradas.

La función de este pipeline es realizar una (1) prueba de todas las credenciales de Azure registradas en Jenkins y validar cuales son las credenciales que están OK, EXPIRADAS o con ERROR. Al finalizar la ejecución guardará el estatus de todas estas credenciales en una tabla de Table Storage para poder consultarse.

Este pipeline está programado para ejecutarse 3 veces a la semana de manera automática (Lunes, Miércoles y Viernes a las 8 am aprox.) y se encuentra en /Genesis_dev/Tools/validate-credentials.

El pipeline también permite la opción de recibir como parametro consultar y actualizar en el table storage de un equipo en específico.

### Pipeline para validar el estado actual de las credenciales[](94_Pipelines%20validacion%20Azure%20SP.md)

![Pipeline de validación por equipo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/serviceprincipal/pipeline-de-consulta.png)

El pipeline de validación de Credenciales, en este caso, para las mesas, nace como una solución para los equipos puedan autogestionarse en el conocimiento del estatus de las credenciales de Azure de sus mesas.

La función de este pipeline es realizar una consulta a la tabla de Table Storage en donde están todas las credenciales registradas para poder consultar el estatus, el pipeline automáticamente validará el equipo que está consultando para regresarle los resultados de sus credenciales.

![Resultado de consulta](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/serviceprincipal/validacion-pipeline-credenciales.png)
