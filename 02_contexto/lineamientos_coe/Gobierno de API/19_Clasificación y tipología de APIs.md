---
title: "Clasificación y tipología de APIs"
module: "Gobierno de API"
source_html: "19.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Clasificación y tipología de APIs

Las interfaces de programación de aplicaciones, normalmente conocidas como API, liberan el potencial de los datos y permiten a las empresas conectar sistemas, aplicaciones, dispositivos y conjuntos de datos. Para entender qué tipo de API es el más adecuado para un proyecto, es importante tener en cuenta varios factores: el uso que se le va a dar, qué usuarios accederán a la API y la utilizarán, y los sistemas y conjuntos de datos que habrá que conectar. Para conseguir que el rendimiento y la gestión de las API sean eficaces, es vital determinar el tipo de API óptimo y diseñar y desarrollar su arquitectura de acuerdo con ello.

## Tipos de API según su finalidad[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

No es habitual que una organización decida que necesita una API de la nada; muy a menudo, empiezan con una idea, aplicación, innovación o caso de uso que requiere conectarse a otros sistemas o conjuntos de datos.

Las API entran en juego como un medio de conexión entre los sistemas y los conjuntos de datos que deben integrarse.

Las organizaciones pueden utilizar diferentes API para una amplia variedad de propósitos, desde exponer internamente una funcionalidad del sistema central hasta habilitar una aplicación móvil para los clientes.

Se ha determinado tres categorías de APIs para ésta sección:

### APIs de Soporte:[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Las API de soporte desbloquean datos de los sistemas centrales de registro dentro de una organización. Los sistemas ERP, de clientes y de facturación, así como las bases de datos privadas, son ejemplos de sistemas clave en los que las API pueden desbloquear datos.

### APIs de Negocio:[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Las API de negocio interactúan con los datos y los compilan en un solo sistema o a través de varios. Este tipo de API permite combinar datos y coordinar varias API de sistemas para fines empresariales específicos. Un ejemplo de este proceso es la creación de una vista completa de los clientes, el despacho de pedidos y el estado de los envíos.

### APIs de Experiencia:[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Las API de experiencias proporcionan contexto empresarial para los datos y procesos desbloqueados y establecidos con APIs de soporte y negocio. Las API de experiencias exponen los datos para que pueda utilizarlos la audiencia de destino, como en aplicaciones móviles, portales internos para datos de clientes, etc.

## Tipos de estrategias de gestión de APIs[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Una vez que se ha determinado el caso de uso para las API de una organización, es el momento de determinar qué usuarios podrán acceder a ellas. A menudo, el caso de uso y el usuario deseado van de la mano: por ejemplo, cuando se busca facilitar datos de clientes a los agentes internos de ventas y servicios, la audiencia de destino serán los empleados de la propia empresa. 

A continuación se analizan tres tipos de APIs en función de su gestión y los usuarios que acceden a ellas:

### API externas[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Son accesibles para terceros (desarrolladores, partners, etc.) ajenos a la organización. A menudo, permiten que desarrolladores de todo el mundo que buscan crear aplicaciones e integraciones innovadoras puedan acceder fácilmente a los datos y servicios de una organización mediante el autoservicio.

Un ejemplo de API abierta es la API de Google Maps, que es utilizada por aplicaciones de terceros (como aplicaciones de transporte compartido o entrega de comida) para posicionar y rastrear las ubicaciones.

### API Internas[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Son lo contrario de las API abiertas en el sentido de que son inaccesibles a usuarios externos y solo están a disposición de los desarrolladores internos de una organización. Las API internas pueden dar cabida a iniciativas a nivel empresarial que van desde la adopción de arquitecturas DevOps y de microservicios hasta la modernización de sistemas heredados y la transformación digital. El uso y la reutilización de estas API pueden mejorar la productividad, eficiencia y agilidad de una organización.

Un ejemplo de API interna reutilizable es cuando un centro de llamadas crea una API de información de clientes que se utiliza en una aplicación que da acceso a nombres, datos de contacto, información de cuentas, etc. El equipo encargado de este proceso puede entonces reutilizar la misma API en una aplicación web o móvil destinada a los clientes.

### APIs Partners[](19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md)

Las API de partners son un término medio entre las internas y las externas. Ello se debe a que son accesibles a personas ajenas a la organización, pero solo para aquellas que tienen permisos exclusivos. Normalmente, este acceso especial se concede a determinados terceros para facilitar una colaboración empresarial estratégica. 

Un caso de uso común de las API de partners se produce cuando dos organizaciones desean compartir datos, como por ejemplo, el departamento sanitario de una provincia y un hospital de su jurisdicción. La API de partners se configuraría de forma que cada organización pueda tener acceso a los datos necesarios si cuenta con las debidas credenciales y permisos.
