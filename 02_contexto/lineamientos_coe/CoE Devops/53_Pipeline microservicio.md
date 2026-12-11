---
title: "Pipeline microservicio"
module: "CoE Devops"
source_html: "53.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline microservicio[](53_Pipeline%20microservicio.md)

## 1. Propósito[](53_Pipeline%20microservicio.md)

El propósito de este documento es guiar en el uso del pipeline de microservicios
Este documento está dirigido a los LT, arquitecto, desarrolladores, operaciones y demás personal técnico que necesite hacer uso del pipeline de microservicios

## 2. Requisitos[](53_Pipeline%20microservicio.md)

- Accesos a bitbucket para la actualización de fuentes
- Accesos a la Heramienta Devops: Jenkins

## 3. Validar nombre de ConfigServer del Inventario[](53_Pipeline%20microservicio.md)

Validar que el nombre de su config server sea lo correcto, el pipeline evaluará automáticamente el nombre de configserver que le corresponde por cada carpeta en jenkins, leyendo el siguiente inventario:

- berserkers: ms-fesimple-configserver
- frontendb2b: ms-fesimple-configserver
- genesis: ms-genesis-config-server
- integracion: ms-integracion-config-server
- mimovistar: ms-ne-mimovistar-config-server
- mta: ms-mta-configserver
- qallarix: ms-qallarix-config-server
- stark: ms-stark-config-server
- trazabilidad: ms-trazabilidad-config-server
- visor: ms-visor-omnicanal-config-server
- wappe: ms-wappe-config-server
- webfija: ms-webfija-configserver

Nota: Es muy importante que se valide si el nombre de su config server es correcto, en caso contrario para realizar la actualización por favor comunicarse con el equipo de AD.

## 4. Ejecución de pipeline[](53_Pipeline%20microservicio.md)

1. Utilizar el pipeline de **Gencli** para la creación de su pipeline de Config Server en caso no se tuviera y del microservicio.
2. Ingresar al pipeline del microservicio que genero el **Gencli**.
3. Hacer click en el boton de **Ejecución con parametros**

![Ejecución del pipeline de microservicio](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/ms-pipeline/Microservicio_Pipeline.png)

Imagen referencial
