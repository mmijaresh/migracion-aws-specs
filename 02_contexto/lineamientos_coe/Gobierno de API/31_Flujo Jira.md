---
title: "Flujo Jira"
module: "Gobierno de API"
source_html: "31.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Flujo Jira

El flujo Jira nace con al finalidad de centralizar, controlar y coordinar la documentación del proceso de creación de un API.

![jira-project-gapi](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/jira-project-gapi.png)

Se manejan diferentes estados que van alineados a las actividades que realizan los equipos involucrados en el proceso de Gobierno de API.

### Estados[](31_Flujo%20Jira.md)

| **Estado** | **Descripción** |
| --- | --- |
| Registrado | Se registra el ticket jira para que se proceda a revisar la documentación de Perfil Funcional (es) adjuntos. |
| Validación PF | Se validan los documentos de Perfil Funcional generados por los Arquitectos de Sistemas. |
| Especificación Técnica | Se realiza la carga de documentos realizados por parte del equipo de Sunqu/Integración. |
| Validación ET | Se validan los documentos de Especificación Técnica generados por Sunqu/Integración. |
| API | Se construyen los artefactos OpenAPI bajo los lineamientos estipulados. |

#### Flujo atención Perfil Funcional[](31_Flujo%20Jira.md)

![process-spec-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/spec-flow-diagram.png)

#### Flujo atención Especificación Técnica[](31_Flujo%20Jira.md)

![process-mapping-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/mapping-flow-diagram.png)

#### Flujo atención API[](31_Flujo%20Jira.md)

![process-api-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/api-flow-diagram.png)

#### Flujo atención Secuencia Técnica[](31_Flujo%20Jira.md)

![process-technical-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-flow-diagram.png)

#### Creación ticket GAPI[](31_Flujo%20Jira.md)

1. 

Ingresar al proyecto Jira
[GAPI](https://telefonicaperu.atlassian.net/jira/software/c/projects/GAPI/boards/849)

2. 

Dar clic en "Create"

![process-create-ticket-jira](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/create-ticket-jira.png)

3. 

Rellenar o validar los campos enumerados según los siguientes puntos:
- Se debe llenar bajo la siguiente nomenclatura: **FEAT-XXXX – <Nombre API> - <Plataforma>**
- Añadir comentarios adicional a tomar en cuenta para que el equipo de Gobierno o Sunqu lo considere durante su atención
- Seleccionar si la petición es generada por un proyecto **local** o **hispam**
- Seleccionar el dominio del Framework TAM al cuál el API esta asociado
- Asociar la HU que están relacionadas a la generación de documentos del Gobierno de API
- Nivel de prioridad de atención para que el equipo de Gobierno procesa a atenderlo según criticidad.
- PI en el que se genera el ticket.
- Plataforma de donde se implementará el API.
- Indicar al Líder Técnico con quien se verá esta petición.
- Indicar al Arquitecto de Sistemas con quien se verá esta petición.
- Indicar al Arquitecto de Dominio con quien se verá esta petición.
- Crear ticket.
