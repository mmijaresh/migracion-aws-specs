---
title: "PlantUML"
module: "Gobierno de API"
source_html: "08.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# PlantUML

Es una herramienta de código abierto que permite a los usuarios crear diagramas a partir de un lenguaje de texto sin formato, algunos de los diagramas que soporta son: 

- Secuencia
- Clase
- Objeto
- Componentes
- Estados
- Casos de uso
- Actividad

Adicionalmente admite varios otros formatos relacionados con el desarrollo de software, así como la visualización de archivos JSON, YAML, etc.

## Diagrama de secuencia[](08_PlantUML.md)

Se utiliza para dibujar un mensaje entre dos o más participantes.

### Participantes[](08_PlantUML.md)

Un participante es quien emite un mensaje, para declararlo se debe de utilizar la palabra clave  `participant`, su uso mejora el control sobre los flujos del diagrama.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | @startuml participant participant as Foo actor actor as Foo1 boundary boundary as Foo2 control control as Foo3 entity entity as Foo4 database database as Foo5 collections collections as Foo6 queue queue as Foo7  Foo -> Foo1 : To actor Foo -> Foo2 : To boundary Foo -> Foo3 : To control Foo -> Foo4 : To entity Foo -> Foo5 : To database Foo -> Foo6 : To collections Foo -> Foo7: To queue @enduml |
| --- | --- |

![documentation-plantuml-participants](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-participants.png)

A los participantes se le pueden asociar alias mediante la palabra clave `as` adicionalmente el orden de declaración será el orden de visualización.

### Dirección de mensajes[](08_PlantUML.md)

Para representar el envío y recepción de mensajes sincronos como asícronos se maneja de la siguiente manera:

- Se emplea `>` ara indicar mensajes síncronos, en el diagrama se representa como lineas sólidas.
- Se emplea `>>` para indicar mensajes asíncronos, en el diagrama se representa como lineas punteadas.

Adicionalmente para identificar si la acción a realizar es una petición o respuesta se debe de emplear lo siguiente:

- Se debe de utilizar `-` para indicar que se realizará alguna acción (petición) sobre el siguiente participante (dirección de izquierda a derecha).
- Se debe de utilizar `--` para indicar que respuesta retornara el participante (dirección de derecha a izquierda).

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | @startuml participant Consumer as consumer participant "Cloud Provider" as cloudProvider  consumer -> cloudProvider: AuthenticationCall cloudProvider --> consumer: AuthenticationResponse  consumer ->> cloudProvider: MessageCall cloudProvider -->> consumer: MessageCallAckResponse @enduml |
| --- | --- |

![documentation-plantuml-message-direction](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-message-direction.png)

### Agrupación de mensajes[](08_PlantUML.md)

Los mensajes puede agruparse utilizando las siguientes palabras claves:

- alt: Muestra 1 o más alternativas que pueden suceder.
- else: Muestra el evento que puede suceder si ningúna altenativa anterior se cumple.
- opt: Muestra escenarios opcionales.
- loop: Muestra el bucle de acciones o eventos a realizar.
- par: Muestra actividades que se realizan en paralelo.
- group: Muestra un conjunto de actividades. 

Para finalizar la agrupación se utiliza `end`

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | @startuml participant Consumer as consumer participant "OAuth Server" as oauthServer  consumer -> oauthServer: Authentication Request alt successful case     oauthServer -> consumer: Authentication Accepted else some kind of failure     oauthServer -> consumer: Authentication Failure     opt Validate failter         consumer -> log: Request log         log --> consumer: Response log     end     group Attack flow         consumer -> Log : Log attack start         loop 1000 times             consumer -> oauthServer: DNS Attack         end         consumer -> Log : Log attack end     end     else Another type of failure     oauthServer -> consumer: Please repeat end @enduml |
| --- | --- |

![documentation-plantuml-message-grouping](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-message-grouping.png)

### Activación y desactivación de línea de vida[](08_PlantUML.md)

Permite activar y desactivar una línea que hace referencia a las actividades de los participantes.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | @startuml participant User as user participant "System A" as systemA participant "System B" as systemB  user -> systemA: DoWork activate systemA  systemA -> systemB: << createRequest >> activate systemB  systemB --> systemA: RequestCreated deactivate systemB  systemA -> user: Done deactivate systemA @enduml |
| --- | --- |

![documentation-plantuml-life-line-activation-deactivation](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-life-line-activation-deactivation.png)

### Notas[](08_PlantUML.md)

Para añadir detalles adicionales en el flujo se debe de utilizar las siguientes palabras claves:

- `note left`
- `note right`

Se deben de aplicar después de un mensaje.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | @startuml participant User as user participant "System A" as systemA  user -> systemA : hello note left: this is a first note systemA -> user : ok note right: this is another note note left a note can also be defined on several lines end note @enduml |
| --- | --- |

![documentation-plantuml-notes](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-notes.png)
