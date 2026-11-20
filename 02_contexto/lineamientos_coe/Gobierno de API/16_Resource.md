---
title: "Resource"
module: "Gobierno de API"
source_html: "16.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Resource

Representa las funciones, la información y las actividades relacionadas con los siguientes puntos:

- Planificación estratégica.
- Gestión de estrategias. 
- Capacidades.
- Ciclos de vida.
- Catálogos
- Inventarios.
- Topologías.
- Instalaciones.
- Activaciones. 
- Alarmas. 
- Problemas.
- Rendimiento. 
- Mediación.
- Estadísticas de uso.
- Soporte

Representan la infraestructura de una empresa que se utilizan para realizar servicios.

## Sub-dominios[](16_Resource.md)

El dominio "Resource" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación:

![resource-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/resource.png)

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs.

### Resource Lifecycle Management[](16_Resource.md)

Enfocado en añadir, agitar y eliminar capacidad de red y TI. Cuando se añade capacidad, se pone a disposición de la posterior gestión de utilización, calidad y contabilidad. La gestión del ciclo de vida presta apoyo tanto a las areas operativas como a las de estrategia, infraestructura y producto del marco de procesos empresariales.

A continuación se proponen ocho aplicaciones especializadas en el desarrollo y la gestión de recursos, siguiendo su secuencia normal.

- Planificación estratégica
- Especificación de capacidades
- Planificación táctica
- Especificación de recursos
- Planificación de la ejecución
- Automatización del diseño de la planificación
- Inventario de repuestos y almacén
- Puesta en servicio y configuración de recursos

Se aplican a toda la ingeniería de redes para aplicaciones fijas, móviles, por cable e informáticas.

### Resource Inventory Management[](16_Resource.md)

Gestiona la información de todos los recursos utilizados para implementar servicios y productos, esta área de aplicación suele estar vinculada a varios sistemas de gestión de elementos y sistemas de bases de datos de inventario de recursos que pueden o no estar combinados con aplicaciones o bases de datos de inventario de servicios.  Adicionalmente permite gestionar las piezas de repuesto y recursos pasivos, incluidos los pares de cables y los equipos de planta externa y pasivos de las instalaciones del cliente.

### Service Order Management[](16_Resource.md)

Gestiona el ciclo de vida completo de una solicitud de servicio, incluyendo la validación de la disponibilidad del servicio, así como la solicitud de la orden de servicio. Otras funcionalidades incluyen: 

- Emisión de la orden de servicio.
- Descomposición de la orden de servicio y/o producto.
- Seguimiento de la orden de servicio junto con la orquestación de la activación.
- Procesos de prueba
- Puesta en marcha. 

### Resource Order Management[](16_Resource.md)

Gestiona el ciclo de vida completo de una solicitud de pedido de recursos, incluye la validación de la disponibilidad de recursos, así como la solicitud de pedido de recursos. Incluye la emisión de pedidos de recursos, la descomposición de pedidos de recursos y servicios y el seguimiento de pedidos de recursos, junto con la orquestación de los procesos de activación, prueba y puesta en marcha.

**Las notificaciones se emitirán por medio del dominio "Service" (por ejemplo Service Order Management) durante el proceso de orquestación de órdenes de recursos. La gestión de órdenes de recursos también proporciona funciones de diseño y asignación de redes.**

### Resource Domain Management[](16_Resource.md)

Proporciona servicios de recursos expuestos que están disponibles para todas las demás áreas, incluidas las de la capa de gestión de recursos. La función principal de este sub-dominio es ocultar las complejidades de la red y sus componentes, liberándolo para que sea ágil y neutral con respecto a la tecnología y al proveedor. 

### Resource Process Management (Workflow / Integration)[](16_Resource.md)

Involucra la planificación del flujo de trabajo y la integración entre la provisión de recursos y los procesos de cambio. Los componente vitales son la coordinación logística y gestión de riesgos; los retrasos y las perturbaciones logísticas pueden tener un enorme impacto negativo en los proyectos de recursos.

### Voucher Management[](16_Resource.md)

Gestiona todos los aspectos de los vales de recarga prepago, los vales pueden ser considerados como:

- Electrónicos
- Físicos

Los clientes pueden utilizar los vales para recargar sus saldos por varios métodos, como ponerse en contacto con el centro de atención telefónica o a través del sistema de autoservicio. La gestión de vales también debe proporcionar encriptación, seguimiento de vales, así como abordar el fraude y gestionar varios canales de distribución.

### Resource Performance Management[](16_Resource.md)

Supervisa, analiza e informa sobre el rendimiento de los recursos del proveedor de servicios.

### Fault Management[](16_Resource.md)

Brinda funcionalidades necesarias para gestionar los fallos asociados a recursos específicos. Esto incluye la detección, el aislamiento, la resolución y la notificación de diversos fallos.

### Resource Test Management[](16_Resource.md)

Garantiza que los distintos recursos funcionan correctamente, forman parte tanto del proceso de cumplimiento como del de aseguramiento. 

- Proceso de cumplimiento: La prueba de recursos es responsable de garantizar que el servicio asignado funcione según lo diseñado
- Proceso de garantía: Las aplicaciones de prueba de recursos son responsables del aislamiento de fallos.

Las aplicaciones asociadas a este sub-dominio también interactúan con el proceso de resolución de problemas, que puede activar una prueba automática.

### Workforce Management[](16_Resource.md)

Gestiona el personal y otros recursos, como los vehículo, se utilizan para programar recursos, proporcionar un mapa de competencias y ofrecer funciones de previsión y equilibrio de la carga. Puede ser utilizado para gestionar recursos internos y externos en áreas de garantía de servicio, aprovisionamiento, trabajo rutinario y mantenimiento preventivo.

### Network Number Management[](16_Resource.md)

Proporciona funcionalidades necesaria para la gestión del inventario de números y la portabilidad de números.

### Usage Management[](16_Resource.md)

Gestiona diversos tipos y formatos de uso, contamos con: 

- Funciones generadoras de eventos como redes, aplicaciones, infraestructuras, gestión y control, etc. 
- Procesos como facturación, cumplimiento legal y garantía de servicio. 

Entre otros procesos más además os registros de eventos de uso se recogen/procesan, editan, correlacionan, enriquecen, formatean y distribuyen a sistemas anteriores. Admite varios tipos de tarifas para sesiones y eventos, por ejemplo, instancia de aplicación, uso máximo/mínimo basado en intervalos de tiempo flexibles o usuarios activos de la aplicación tanto por lotes como en tiempo real.

### Location Management[](16_Resource.md)

Proporciona funcionalidades necesaria para gestionar los atributos físicos y lógicos de los datos de localización, puede incluir direcciones e información geoespacial. Este inventario de localización puede incluir tanto datos de localización de clientes como datos de localización de proveedores de servicios.

### Resource Capability Orchestration[](16_Resource.md)

Gestiona la descomposición automatizada de elementos de tareas de recursos, la integración de uno o más recursos, la coordinación y la gestión en el despliegue de recursos, la instanciación de recursos y la actualización de elementos de recursos.

### Resource Catalog Management[](16_Resource.md)

Gestiona una lista de recursos dentro de un proveedor de servicios e incluye la capacidad de diseñar, crear, aumentar y asignar nuevas entidades y datos de apoyo.  Para los recursos de diferentes tipos, como números de directorio, direcciones, cables y dispositivos de red, la gestión de catálogos puede realizarse normalmente en una aplicación independiente de la gestión de catálogos.

**Se basa en el  sub-dominio Catalog Management del dominio "Common" para su gestión como tal.**
