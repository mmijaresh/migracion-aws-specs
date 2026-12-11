---
title: "Customer"
module: "Gobierno de API"
source_html: "12.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Customer

Representa las funciones, la información y las actividades relacionadas con los siguientes puntos:

- Gestión de contacto con los cliente.
- Gestión del ciclo de vida del cliente.
- Gestión de la relación con el cliente.

La gestión de los datos del cliente aborda varios aspectos, tales como información, privacidad, interacción, comunicación, pedidos, cuentas, saldos, acuerdos de nivel de servicios, problemas, casos, facturas, pagos, disputas, cobros, lealtad, etc.

## Sub-dominios[](12_Customer.md)

El dominio "Customer" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación:

![customer-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/customer.png)

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs.

### Customer Information Management[](12_Customer.md)

La gestión de la información del cliente asegura la entrega de una visión precisa y completa del cliente hacia los puntos de contacto operativos y analíticos de toda la empresa proveedora de servicios, logrando de tal manera la optimización de los procesos empresariales clave y el aprovechamiento de nuevas oportunidades de ingresos.

### Transactional Document Production[](12_Customer.md)

Relacionado a las actividades de telecomunicaciones que requieren la creación de recibos, facturas, cartas y extractos para los abonados. Así mismo pueden procesar contenidos numéricos, de texto e imágenes en flujos listos para impresión y para la web que pueden reproducirse utilizando una plantilla predefinida en diversos soportes.

### Customer Order Management[](12_Customer.md)

Se refiere a la gestión del ciclo de vida de las solicitudes de productos de los clientes, en donde se aborda:

- Establecimiento del pedido
- Publicación del pedido
- Orquestación del pedido
- Gestión de pedidos

Adicionalmente reempaquetar las ofertas adquiridas en ofertas de productos alternativos así brindar los servicios a los puntos de contacto del cliente (call center, comercios minoristas, autoservicios, distribuidores, etc).

### Customer Self Management[](12_Customer.md)

Permite al cliente realizar actividades de autogestión, en donde se le proporciona un servicio totalmente automatizado o asistido a través de diversos puntos de contacto con el cliente. De tal manera los servicios de autogestión aumentan la rentabilidad en toda la organización optimizando la experiencia del cliente y maximizando la eficiencia de las operaciones comerciales mediante:

- Mecanismo rápido de pedido a activación en toda la cartera de servicios
- Habilitación de servicios de telecomunicaciones como productos básicos
- Plataforma universal compatible con múltiples usuarios (consumidores, empresas y distribuidores) y múltiples LOB (línea fija, inalámbrica e IPTV) a través de un único punto de contacto. 
- Reducción de costes gracias a la eficiencia operativa.

### Customer Insight Management[](12_Customer.md)

Brinda a los proveedores de servicios información sobre el cliente obtenida de las transacciones, interacciones y actividades del cliente con el proveedor de servicios para tratar al cliente de forma personalizada y ofrecerle una experiencia única. La información sobre el cliente obtenida puede aplicarse a muchos ámbitos:

- Experiencia del cliente
- Servicio de atención al cliente
- Ventas cruzadas, etc.

### Customer Service Representative Toolbox[](12_Customer.md)

Brinda a los proveedores de servicios información sobre el cliente obtenida de las transacciones, interacciones y actividades del cliente con el proveedor de servicios para tratar al cliente de forma personalizada y ofrecerle una experiencia única. La información sobre el cliente obtenida puede aplicarse a muchos ámbitos:

- Experiencia del cliente
- Servicio de atención al cliente
- Ventas cruzadas, etc.

### Customer Problem Management[](12_Customer.md)

Gestiona los problemas notificados por los clientes, resolviéndolos de forma satisfactoria para el cliente y proporcionándole información significativa sobre el problema según sea necesario. Los problemas de los clientes pueden ser  

- Preguntas generales sobre los productos adquiridos y utilizados .
- Problemas con productos ya adquiridos y utilizados, ya sea por falta de formación o por problemas con el servicio o la red.
- Problemas con una compra de material al proveedor de servicios.
- Consultas generales, quejas y elogios.

### Receivables Management[](12_Customer.md)

Gestiona y automatiza el procesamiento de las transacciones financieras que afectan a la cuenta financiera del cliente. Este proceso tiene como objetivo cotejar las transacciones con los servicios/facturas prestados a los clientes.

### Billing Inquiry, Dispute & Adjustment Management[](12_Customer.md)

Gestiona  consultas, disputas y ajustes de facturación, las consultas sobre facturación se realizan mediante el cálculo de facturas. Los casos de disputa abiertos pueden ser gestionados por sistemas como "Case Management"  o internamente así como las actividades financieras son realizadas por "Receivables Management".

### Bill Format/Render[](12_Customer.md)

Brinda formato a la factura y/o el estado de cuenta basándose en las opciones especificadas, y luego lo hace disponible en los tipos de medios apropiados. Algunos ejemplos de salida pueden ser en papel, formato electrónico, DVD, etc.

### Privacy Dashboard[](12_Customer.md)

Gestiona todos los aspectos de la privacidad de los usuarios finales, desde la creación de tipos de perfiles de privacidad y la visualización de los perfiles de privacidad, proporcionan funcionalidades para su modificación y evolución. El gestor de privacidad proporciona funcionalidades en función de la autorización y, en consecuencia, de los roles de los usuarios:

- Administradores: Están a cargo de la definición de la política de privacidad y, en consecuencia, la creación del tipo de perfil de privacidad, el mantenimiento, la evolución, en función de la capacidad de los componentes subyacentes que maneja la información de identificación personal (PII).  
- Soporte al cliente: Se encarga de realizar algunas operaciones sobre el perfil de privacidad en nombre del usuario final.
- Usuario final: Puede ver su perfil de privacidad, el valor de los atributos del perfil de privacidad y gestionarlo.

### Billing Account Management[](12_Customer.md)

Proporciona funcionalidades necesarias para establecer y modificar la cuenta de facturación de un cliente, la configuración de la cuenta y la gestión de las asociaciones de cuentas.

### Collection Management[](12_Customer.md)

Brinda funcionalidades necesarias para gestionar las cuentas de clientes en las que existe un saldo pendiente, logrando de tal manera gestionar cada cuenta individualmente, basándose en el valor del cliente y en el historial financiero mediante políticas configurables. Así mismo da soporte a las actividades del ciclo de vida del cobro, entre las que se incluyen:

- Toma de decisiones de cobro.
- Selección de la política de cobro.
- Ejecución del cobro.
- Supervisión del proceso de cobro. 
- Negociación de la liquidación del cobro. 

Mantiene un seguimiento del estado y el historial de los cobros, logrando así realizar una serie de actividades, como la emisión de avisos de tratamiento y cartas de cobro.

### Bill Calculation[](12_Customer.md)

Procesa todos los cargos de una cuenta durante los ciclos de facturación además realiza la facturación de facturas, ocupándose de la compilación de cargos, abonos, pagos, ajustes, tasas e impuestos a varios niveles, como el nivel de producto y/o cuenta, que se han generado desde la última ejecución para esa cuenta.

### Case Management[](12_Customer.md)

Pueden aplicarse a cualquier área de garantía, facturación o cumplimiento, pero presumiblemente residen en la capa del cliente. La gestión de casos podría aplicarse a :

- Problemas de los clientes (que afecten al servicio o no).
- Consultas sobre facturas.
- Disputas o áreas de pedidos

De tal modo debe existir un medio para definir y configurar diferentes tipos de casos junto con el flujo de trabajo para ejecutar diversos tipos de casos así mismo la capacidad de analizar y correlacionar casos, tales como de informar sobre los distintos casos abiertos en un momento dado, y archivar los casos una vez cerrados.

### Customer SLA Management[](12_Customer.md)

Brindan funcionalidades necesarias para garantizar el cumplimiento de los acuerdos de SLA entre operadores y clientes (socios y proveedores externos). Esto incluye el procesamiento de mediciones realizadas en otros lugares, la comprobación de las mediciones y la adopción de las medidas oportunas cuando no se cumplan los acuerdos especificados.

### Charge Calculation and Balance Management[](12_Customer.md)

Encargado de calcular los cargos y descuentos específicos de los clientes y de gestionar los saldos, se permite funcionar tanto en tiempo real como por lotes.

### Billing Events Management[](12_Customer.md)

Proporciona las funciones necesarias para recopilar eventos que son relevantes para los procesos de facturación, relacionarlos con la oferta de producto o cuenta de cliente adecuada y dirigir los eventos a las subfunciones de facturación apropiadas. Los eventos de facturación incluyen

- Eventos que indican la necesidad de facturación periódica de un cargo recurrente por producto (a partir de pedidos de clientes).
- Registros que indican la necesidad de facturar un cargo no recurrente (de pedidos de clientes).
- Registros producidos por elementos de la red (procedentes de la gestión del uso). 

### Customer Loyalty Management[](12_Customer.md)

Gestiona los programas de fidelización de clientes. Esto incluye la administración del programa general, la gestión de premios, incluida la gestión de socios de premios, así como la gestión del saldo de fidelización.

### Customer & Network Care[](12_Customer.md)

Engloba todas las herramientas, tecnología y servicios que permiten a un proveedor de servicios y a las organizaciones afiliadas de atención al cliente atender las consultas y peticiones de los clientes. Por otra parte soporta todas las herramientas operativas utilizadas por la comunidad de servicio al cliente/centro de trabajo, incluidos los escritorios y las interfaces de usuario asociadas así como las operaciones de back-office.
