---
title: "Service"
module: "Gobierno de API"
source_html: "17.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Service

Representa las funciones, la información y las actividades relacionadas con los siguientes puntos:

- Planificación estratégica, definición, desarrollo y aspectos operativos de los servicios.
- Gestión de estrategias, capacidades, ciclos de vida, catálogos, inventarios, instalaciones, activaciones, problemas, etc. orientados al cliente.

## Sub-dominios[](17_Service.md)

El dominio "Service" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación:

![service-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/service.png)

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs.

### Service Catalog Management[](17_Service.md)

Listado de servicios dentro de un proveedor de servicios e incluyen la capacidad de diseñar, crear, aumentar y asignar nuevas entidades y datos de apoyo.

### Service Inventory Management[](17_Service.md)

Gestiona la información sobre las instancias de servicios en una organización de telecomunicaciones, puede almacenar y gestionar algunas entidades como Customer Facing Service (CFS) y Resource Facing Service (RFS) y sus atributos. También puede almacenar y gestionar relaciones entre servicios como los previamente mencionados además de componentes de servicio como:

- Recursos y gestores de dominio de recursos utilizados para implementar el servicio o bien  
- Servicios y recursos en sistemas de proveedores/socios utilizados para implementar el servicio.

El Inventario de Servicios puede incluir los siguientes tipos de relaciones entre instancias de entidades:

- Realización por Composición 
- Realización por Agregación
- Dependencia

### Service Order Management[](17_Service.md)

Gestiona el ciclo de vida completo de una solicitud de servicio, incluyendo la validación de la disponibilidad del servicio, así como la solicitud de la orden de servicio. Otras funcionalidades incluyen: 

- Emisión de la orden de servicio.
- Descomposición de la orden de servicio y/o producto.
- Seguimiento de la orden de servicio junto con la orquestación de la activación.
- Procesos de prueba
- Puesta en marcha. 

### Service Problem Management[](17_Service.md)

Recepciona los problemas de los clientes que afectan al servicio, así como los problemas/fallos de la red, relacionar los distintos problemas y resolverlos de forma eficaz.

### Service Performance Management[](17_Service.md)

Brinda funcionalidades para supervisar, analizar y elaborar informes sobre el rendimiento de los servicios finales. Esto puede incluir una vista en tiempo real, de extremo a extremo, para garantizar que cada servicio funciona correctamente, así como una vista histórica.

### Service Test Management[](17_Service.md)

Garantiza que los distintos servicios funcionan correctamente, los cuales forman parte tanto del proceso de cumplimiento como del de aseguramiento. En el proceso de cumplimiento, la prueba del servicio es responsable de garantizar que el servicio asignado funcione según lo diseñado, mientras que en el proceso de garantía, las pruebas del servicio son responsables del aislamiento de problemas/problemas del servicio.

### Service Quality Management[](17_Service.md)

Permite a los operadores controlar y gestionar los niveles de servicio que prestan, las mediciones de la calidad del servicio se recogen y comparan con indicadores de calidad establecidos.

### Service Assurance Control[](17_Service.md)

Responsable de la ejecución de actividades proactivas y reactivas basadas en reglas para garantizar que los servicios prestados a los clientes estén continuamente disponibles y funcionen de acuerdo con los valores de rendimiento y calidad establecidos.

### Service Capability Orchestration[](17_Service.md)

Contempla la descomposición automatizada de servicios, la integración de servicios, la coordinación y la gestión en el despliegue de servicios, la activación de servicios o servicios conectados y la actualización de elementos de servicio.
