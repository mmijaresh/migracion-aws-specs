---
title: "Estrategia de despliegue Blue Green para el Frontend"
module: "CoE Devops"
source_html: "10.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Estrategia de despliegue Blue Green para el Frontend[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

## Introducción[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

En el entorno actual de desarrollo de software, donde la entrega continua y la disponibilidad del servicio son críticas, las estrategias de despliegue deben garantizar cero tiempo de inactividad, minimizar riesgos y permitir una reversión inmediata en caso de fallos. La adopción de metodologías DevOps exige no solo velocidad, sino también confiabilidad y estabilidad en cada implementación.

La estrategia Blue-Green emerge como una solución robusta para cumplir estos objetivos priorizando la estabilidad y la continuidad.

---

## 1. ¿Que es la estrategia de implementacion Blue Green?[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

La estrategia Blue-Green es un enfoque de despliegue que utiliza dos entornos idénticos *(llamados Blue y Green)* para garantizar una transición segura y sin interrupciones entre versiones de una aplicación.

Algunas ventajas son:

- Cero downtime: Transición imperceptible para usuarios.

- Validación en entorno real: El ambiente green replica producción, minimizando riesgos.

- Reversión inmediata: Mitigación de incidentes en minutos.

![Diagrama Blue Green](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategy/concept-bluegreen.png)

### 1.1. Prerequisitos[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

Para iniciar con el despliegue bajo la estrategia de Blue Green necesitamos cumplir con las siguientes configuraciones:

1. Recurso Front Door con capa o tier Standard o Premium en los 3 entornos desarrollo, certificación y producción.
2. Haber realizado la configuración en el DevOps.properties del proyecto Frontend. [Configuración DevOps](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

## 2. Escenarios de despliegue con Blue Green[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

### 2.1. Certificacion en ambiente QAN o Green[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

En el entorno de certificación, el QA de mesa será responsable de decidir si despliega los cambios en el entorno QAN mediante un checkbox al ejecutar el pipeline. Si lo selecciona se desplegará los cambios en el entorno QA y QAN, caso contrario solo en el entorno QA o certificación.

Al habilitar la opcion de QAN se hará petición al perfil de Front Door de Producción sobre que Blob Storage esta usando (estos pueden ser blue o green). El blob storage que no este usandose en producción se usará para el entorno QAN. Al finalizar el despliegue del pipeline se generará el release branch tal como se hacia anteriormente.

![Escenario en certificación](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategy/certification-scenary.png)

*Flujo de despliegue de pipelines de Frontend en Certificación*

[Nota importante sobre QA](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

### 2.2. Pase a producción[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

El operador realiza el pase a produccion usando un release branch. El pipeline solo ejecutará el stage de delivery con el cambio de ruta de Green a Blue a nivel de Azure Front Door. Siendo ahora el entorno de Produccion o Blue quien apunte al blob storage que se uso durante las pruebas de QAN.

![Escenario en producción](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategy/production-scenary.png)

*Flujo de despliegue de pipelines de Frontend en Producción*

### 2.3. Rollback[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

El operador realiza el rollback especificando el nombre del pipeline y versión de tag de Git. El pipeline hará una reversion a nivel de fuentes de Git en Bitbucket y además revertira los cambios de Blue, ahora siendo el entorno de Produccion o Blue quien apunte al blob storage que se tenia antes en Producción.

![Escenario de rollback](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategy/rollback-scenary.png)

*Flujo de despliegue de pipelines de Frontend en Producción*

[Ver importante](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

## 3. Actualización del archivo `devops.properties`[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

Para aplicar la estrategia de despliegue de Blue Green deberá realizar los siguientes cambios:

- En el archivo `devops.properties` que se encuentra en la carpeta `cfg` del proyecto Frontend deberá agregar las siguientes líneas dentro del archivo:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | ######################################### # Certification ######################################### # Delivery cert.stages.delivery.identifier=$(identificador) cert.stages.delivery.deploymentstrategy=bluegreen  ######################################### # Production ######################################### # Delivery prod.stages.delivery.identifier=$(identificador) prod.stages.delivery.deploymentstrategy=bluegreen  # Rollback prod.stages.rollbackf.deploymentstrategy=bluegreen |
| --- | --- |

Donde **$(identificador)** forma parte de la nomenclatura del recurso de Endpoint de Azure Front Door o Storage Account. Por ejemplo si mi endpoint de Front Door o Storage Account se llaman scvisorwebcert y siguiendo la nomenclatura es "sc(team)(identifier)(environment)" entonces el identificador es "web".

## 4. Anexos[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

### 4.1. Nota importante[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

#### Nota: El QA de la mesa es responsable de desplegar los cambios en el entorno QAN o Green, esto implica eliminar el contenido estatico de la pagina web que se tenga del anterior pase a producción. En caso se desee recuperar dicha versión deberá recurrir al backup que se tiene en el Blob Storage. [Ver pasos de backup](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

### 4.2. Backup de version anterior de Pase a Produccion[](10_Estrategia%20de%20despliegue%20Blue%20Green%20para%20el%20Frontend.md)

Dentro del Storage Account / Blob Container de producción de la mesa, existe una copia del pase a produccion un blob container que empieza con web-backup-$(timestamp).

Todo el contenido dentro del blob container debe ser reemplazado dentro del contenedor **$web**. Por ultimo se debe hacer un purga a nivel del endpoint para reflejar los cambios.

![Backup de blob container](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategy/portal-container-backup.png)

*Referencia de backup en blob container Portal Azure*
