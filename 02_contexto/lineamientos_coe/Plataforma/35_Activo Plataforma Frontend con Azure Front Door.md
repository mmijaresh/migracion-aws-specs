---
title: "Activo Plataforma Frontend con Azure Front Door"
module: "Plataforma"
source_html: "35.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Activo Plataforma Frontend con Azure Front Door[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Mayron Curay | 25 de septiembre de 2024 | 1.0 |

# Alerta: Riesgo de disponibilidad[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

**Fecha de publicación: 27 de marzo de 2024**

**Azure Front Door (clásico) se retirará el 31 de marzo de 2027** 

- **El 31 de marzo de 2027**, **Azure Front Door (clásico**) se retirará para la nube pública y deberá migrar a Front Door Standard o Premium para esa fecha.
**A partir del 1 de abril de 2025**, ya no podrá crear nuevos recursos de Front Door (clásico) a través de Azure Portal, Terraform ni ninguna herramienta de línea de comandos. Sin embargo, puede seguir realizando modificaciones en los recursos existentes hasta que Front Door (clásico) se retire por completo.

- **Azure Front Door Standard y Premium** combinan las funcionalidades de entrega de contenido estático y dinámico con seguridad llave en mano, experiencias de DevOps mejoradas, precios simplificados y mejores integraciones de Azure. Obtendrá más información sobre lo que se incluye con Front Door Standard y Premium y revise los precios de cada nivel.

**Acción requerida**
Para evitar posibles interrupciones en el servicio, migre a Azure Front Door Standard o Premium antes del 31 de marzo de 2027. Además, se recomienda empezar a crear nuevos recursos en Front Door Standard o Premium, y que use las herramientas de línea de comandos y API Standard o Premium en el flujo de trabajo de DevOps.

**URL:** [Link de referencia](https://azure.microsoft.com/en-us/updates/azure-front-door-classic-will-be-retired-on-31-march-2027)

**Fecha de publicación: 26 de septiembre de 2024**

**Azure CDN Standard de Microsoft (clásico) se retirará el 30 de septiembre de 2027**

- **El 30 de septiembre de 2027**, se retirará Azure CDN Standard de Microsoft (clásico). Para evitar interrupciones del servicio,  deberá migrar a Azure Front Door Standard o Premium antes de esa fecha.
Como resultado de este retiro, ya no podrás crear nuevos recursos de Azure CDN Standard a partir de Microsoft (clásico) a través del portal de Azure, Terraform o herramientas de línea de comandos a partir del 1 de octubre de 2025.  
- **Hasta el 1 de octubre de 2025**, aún podrá realizar modificaciones en sus recursos de Azure CDN Standard desde Microsoft (clásicos). Después de eso, todos los recursos nuevos deberán crearse mediante Azure Front Door Standard o Premium.
Azure Front Door Standard y Premium ofrecen los mismos beneficios que Azure CDN Standard de Microsoft (clásico), además de características adicionales y mejoras de seguridad. 

**Acción requerida**
Para evitar interrupciones del servicio, migre a Azure Front Door Estándar o Premium antes del 30 de septiembre de 2027. 

**URL:** [Link de referencia](https://azure.microsoft.com/en-us/updates/v2/azure-cdn-standard-from-microsoft-classic-will-be-retired-on-30-september-2027)

# 1. Azure Front Door[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

## ¿Qué es?[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Azure Front Door es la nube moderna de Microsoft Content Delivery Network (CDN) que proporciona acceso rápido, confiable y seguro entre los usuarios y el contenido web estático y dinámico de las aplicaciones en todo el mundo. Azure Front Door entrega el contenido mediante la red perimetral global de 

Microsoft con cientos de puntos de presencia globales y locales (POP) distribuidos por todo el mundo cerca de los usuarios finales de empresa y consumidor.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen1.png)

   

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen2.png)

**URL:** [Link de referencia](https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview)

## 1.1 Características y Funcionalidades[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

- Aceleración de aplicaciones y API mediante la implementación de Anycast para optimizar la conectividad a los servicios de aplicaciones de Azure y reducir la latencia para los usuarios finales.

- La descarga de SSL elimina el costoso cálculo de descifrado por parte de los puntos finales y mueve la función a un nivel superior en la pila.

- El equilibrio de carga HTTP global permite a los desarrolladores construir servicios geodistribuidos y permite a Azure determinar la disponibilidad de los puntos de conexión y el enrutamiento inteligente a los puntos de conexión locales y disponibles.

- El firewall de aplicaciones web o WAF en el borde protege contra ataques DDoS o usuarios maliciosos en el borde sin interrumpir los servicios de backend.

**URL:** [Link de referencia](https://learn.microsoft.com/es-es/azure/frontdoor/front-door-cdn-comparison)

## 1.2 SKU’s[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

- Los siguientes SKU de unidades de mantenimiento de stock de Azure Front Door están disponibles:

- Azure Front Door Standard: entrega de contenido optimizada

- Azure Front Door Premium: seguridad optimizada

- La decisión depende de si se requieren las otras características ofrecidas por Azure Front Door Standard y Azure Front Door Premium.

| **Criterios** | **Análisis** |
| --- | --- |
| **Escalabilidad** | Las empresas que alojan contenido escalable se beneficiarán más del uso de Azure Front Door. |
| **Precios** | Revise las consideraciones de precios en función de cargos mensuales, facturación por hora o cargos adicionales por reglas personalizadas. |
| **Entrega de contenido** | Azure Front Door Standard es una buena opción cuando se trata de optimización de contenido sin amplias capacidades de seguridad. |
| **Seguridad** | Azure Front Door Premium es la mejor opción para requisitos de seguridad mejorados. |

**URL:** [Link de referencia](https://learn.microsoft.com/es-es/azure/frontdoor/understanding-pricing)

## 1.3 Precios[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Azure Front Door proporciona un amplio conjunto de características para las cargas de trabajo accesibles desde Internet. Front Door le ayuda a acelerar el rendimiento de la aplicación, mejora la seguridad y proporciona herramientas para inspeccionar y modificar el tráfico HTTP.

El modelo de facturación de Front Door incluye varios componentes. **Front Door cobra un precio base (*) por cada perfil que implemente. También se le cobra por las solicitudes y la transferencia de datos en función del uso**. Los medidores de facturación recopilan información sobre el uso de Front Door. La factura mensual de Azure agrega la información de facturación durante el mes y aplica los precios para determinar la cantidad a pagar.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen3.png)

**URL:** [Link de referencia](https://learn.microsoft.com/es-es/azure/frontdoor/billing)

## 1.4  Evaluación de costos[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

**Azure Front Door Estándar y Premium** tienen un coste total de propiedad menor que Azure Front Door (clásico). Si tiene una carga de trabajo intensiva de solicitudes, se recomienda calcular el impacto del medidor de solicitudes de los nuevos niveles. Si tiene varias instancias de Azure Front Door, se recomienda calcular el impacto del precio base de los nuevos niveles.

| **Medidor de Azure Front Door Estándar/Premium** | **Dimensiones de precios** |
| --- | --- |
| **Precio base** | Si necesita reglas administradas de WAF (Firewall de aplicaciones web), protección contra bots o Private Link: **330$/mes** |
|  | Si solo necesita reglas personalizadas de WAF: **35$/mes** |
| **Requests** | Solicitudes entrantes del cliente a la ubicación perimetral de Front Door (por 10,000 solicitudes) |
| **Salida desde el perímetro de Azure Front Door al cliente** | Transferencia de datos salientes desde la ubicación perimetral al cliente (por GB). Varía en 8 zonas |
| **Entrada desde el perímetro de Azure Front Door al origen** | Transferencia de datos salientes desde el perímetro al origen (por GB). Varía en 8 zonas |

**URL:** [Link de referencia](https://learn.microsoft.com/es-es/azure/frontdoor/understanding-pricing)

### Arquitectura[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

En esta arquitectura de referencia, implementará dos cuentas de almacenamiento y un perfil de Front Door con dos orígenes.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen4.png)

## 1.5  Web Application Firewall (WAF)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Azure Web Application Firewall está integrado de forma nativa con **Azure Front Door Premium** con todas las funciones. En el caso de **Azure Front Door Standard**, solo se admiten reglas personalizadas .

**El Firewall de aplicaciones web de Azure protege lo siguiente:**

- Aplicaciones web contra vulnerabilidades y ataques web sin modificaciones al código back-end.

- Aplicaciones web de bots maliciosos con el conjunto de reglas de reputación de IP.

- Aplicaciones contra ataques DDoS. Para obtener más información, consulte [Protección de aplicaciones contra ataques DDoS](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/shared/application-ddos-protection.md).

**Puede configurar una política WAF y asociarla a uno o más dominios de Azure Front Door para su protección. Una política WAF consta de dos tipos de reglas de seguridad:**

- Reglas personalizadas que creó el cliente.

- Conjuntos de reglas administrados que son una colección de conjuntos de reglas preconfigurados administrados por Azure.

**URL:** [Link de referencia](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/afds/afds-overview.md)

### 1.5.1 Modos WAF:[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Puede configurar una política WAF para que se ejecute en dos modos:

- **Detección:** cuando un WAF se ejecuta en modo de detección, solo supervisa y registra la solicitud y la regla WAF correspondiente en los registros WAF. No realiza ninguna otra acción. Puede activar los diagnósticos de registro para Azure Front Door. Cuando use el portal, vaya a la sección Diagnósticos.

- **Prevención:** en el modo de prevención, un WAF toma la acción especificada si una solicitud coincide con una regla. Si se encuentra una coincidencia, no se evalúan más reglas con menor prioridad. Las solicitudes coincidentes también se registran en los registros del WAF.

**URL:** [Link de referencia](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/afds/afds-overview.md)

### 1.5.2 Acciones del WAF:[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Los clientes de WAF pueden elegir ejecutar una de las acciones cuando una solicitud coincide con las condiciones de una regla:

- **Permitir :** la solicitud pasa por el WAF y se reenvía al origen. Ninguna otra regla de menor prioridad puede bloquear esta solicitud.

- **Bloquear :** la solicitud se bloquea y el WAF envía una respuesta al cliente sin reenviar la solicitud al origen.

- **Registro :** la solicitud se registra en los registros de WAF y el WAF continúa evaluando reglas de menor prioridad.

- **Redirigir :** el WAF redirige la solicitud a la URI especificada. La URI especificada es una configuración de nivel de política. Después de la configuración, todas las solicitudes que coinciden con la acción **Redirigir** se envían a esa URI.

- **Puntuación de anomalía :** la puntuación de anomalía total aumenta de forma incremental cuando se cumple una regla con esta acción. Esta acción predeterminada es para el conjunto de reglas predeterminado 2.0 o posterior. No es aplicable para el conjunto de reglas Bot Manager.

**URL:** [Link de referencia](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/afds/afds-overview.md)

### 1.5.3 Reglas de WAF: Personalizadas (Standard)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Creadas por el cliente y conjuntos de reglas administrados 

- Lista de direcciones IP permitidas y bloqueadas 

- Control de acceso basado en ubicación geográfica

- Control de acceso basado en parámetros HTTP

- Control de acceso basado en el método de solicitud

- Restricción de tamaño

- Reglas de limitación de velocidad

**URL:** [Link de referencia](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/afds/afds-overview.md)

### 1.5.4 Reglas de WAF: Administradas (Standard & Premium)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Conjuntos de reglas preconfigurados administrados por Azure

Los conjuntos de reglas administrados por Azure proporcionan una manera sencilla de implementar protección contra un conjunto común de amenazas de seguridad. Debido a que Azure administra estos conjuntos de reglas, las reglas se actualizan según sea necesario para brindar protección contra nuevas firmas de ataques. El conjunto de reglas predeterminado administrado por Azure incluye reglas contra las siguientes categorías de amenazas

|  |  |
| --- | --- |
| - Scripting entre sitios | - Inclusión remota de archivos |
| - Ataques de Java | - Fijación de sesión |
| - Inclusión de archivos locales | - Protección contra inyección SQL |
| - Ataques de inyección de PHP | - Atacantes de protocolo |
| - Ejecución de comandos remoto |  |

**URL:** [Link de referencia](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/afds/afds-overview.md)

### 1.5.6 **Reglas de WAF:** Protección contra bots (Premium)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Puede habilitar un conjunto de reglas de protección de bots administrados para realizar acciones personalizadas en solicitudes de todas las categorías de bots.

La plataforma WAF clasifica los bots en tres categorías y actualiza sus firmas dinámicamente:

- Malos: Bots con direcciones IP maliciosas o identidades falsificadas. Incluyen IPs maliciosas de fuentes de inteligencia de amenazas de alta confianza y bots que se hacen pasar por buenos, pero no son legítimos.

- Buenos: Bots confiables, como motores de búsqueda verificados (Googlebot, Bingbot), bots de redes sociales (Facebookbot, LinkedInBot), y otros bots validados.

- Desconocidos: Bots sin validación adicional, incluyendo IPs maliciosas de confianza media.

**URL:** [Link de referencia](https://github.com/MicrosoftDocs/azure-docs/blob/main/articles/web-application-firewall/afds/afds-overview.md)

# 2. Arquitectura[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

En esta arquitectura de referencia, implementará dos cuentas de almacenamiento y un perfil de Front Door con dos orígenes.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen5.png)

**En esta arquitectura ToBe:**

- Un Perfil de ADF

- Dos Puntos finales 

- Multi Origines

- Security Policy

- Integración con WAF 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen6.png)

**URL:** [Link de referencia](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/front-door)

## 2.1 Arquitectura – Flujo de Datos[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

Los datos fluyen por el escenario de la siguiente manera:

- El cliente se conecta a Azure Front Door con un dominio personalizado y un certificado TLS. **La conexión termina en un PoP cercano.**

- El WAF de Front Door examina la solicitud y, si es de alto riesgo, **la bloquea con un error HTTP 403.**

- Si la memoria caché del PoP tiene una respuesta válida, **la devuelve de inmediato.**

- Si no, el PoP envía la solicitud a la cuenta de almacenamiento de origen 

- La cuenta de almacenamiento envía una respuesta al PoP.

- El PoP almacena la respuesta en caché para futuras solicitudes.

- El PoP devuelve la respuesta al cliente.

- Las solicitudes directas a la cuenta de almacenamiento a través de Internet son **bloqueadas por el firewall de Azure Storage.**

**URL:** [Link de referencia](https://learn.microsoft.com/es-es/azure/frontdoor/scenario-storage-blobs)

## 2.2 Arquitectura – Enrutamiento[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

El enrutamiento del tráfico de Azure Front Door se lleva a cabo en varias etapas. En primer lugar, el tráfico se enruta desde el cliente hasta Front Door. A continuación, Front Door usa la configuración para determinar el origen al que enviar el tráfico. El firewall de la aplicación web de Front Door, las reglas de enrutamiento, el motor de reglas y la configuración de almacenamiento en caché pueden afectar el proceso de enrutamiento.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen7.png)

**URL:** [Link de referencia](https://learn.microsoft.com/es-es/azure/frontdoor/front-door-routing-architecture?pivots=front-door-standard-premium)

# 3. Activos de Plataforma AD[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

**¿Qué es un Activo Digital de Plataforma?**

Un activo digital de plataforma es un recurso o componente que reside en la nube y que se utiliza para construir, desplegar y gestionar aplicaciones y servicios digitales. Estos activos pueden incluir:

- **Servicios en la Nube:** Como bases de datos, almacenamiento, y servicios de cómputo.

- **Herramientas de Automatización:** Scripts y configuraciones que facilitan la gestión y el despliegue de recursos.

- **APIs y Microservicios:** Componentes reutilizables que permiten la integración y comunicación entre diferentes sistemas.

- **Infraestructura como Código (IaC):** Plantillas y scripts que definen y gestionan la infraestructura de manera programática.

El objetivo de estos activos es proporcionar una base sólida y escalable para el desarrollo y operación de soluciones tecnológicas, aprovechando las ventajas de la computación en la nube, como la flexibilidad, la escalabilidad y la eficiencia en costos.

## 3.1 Activo Digital para Frontend[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

**Proceso de Adopción Tecnológica**

- **Construcción del Activo:** Se ha desarrollado un nuevo activo de Plataforma/AD para la creación de perfiles de Azure Front Door y sus recursos subyacentes.

- **Automatización con Ansible:** El proceso utiliza scripts de Ansible para automatizar la configuración y gestión de los recursos.

- **Despliegue con Jenkins:** La implementación se realiza mediante pipelines de Jenkins, asegurando un flujo de trabajo continuo y eficiente.

- **Objetivo:** Facilitar que los diferentes equipos puedan alojar sus aplicaciones Frontend utilizando la última tecnología de Microsoft Azure.

Este enfoque no solo mejora la eficiencia, sino que también asegura que las aplicaciones estén utilizando las mejores prácticas y tecnologías disponibles.

## 3.2 Pipeline Jenkins (Génesis IaC)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

**Vía portal web:**
**Owners:** Arquitectura Digital – Plataforma
**Ejecución:** Ingeniería – Operaciones (Cloud)

[https://devopstdp.eastus2.cloudapp.azure.com/view/Platform/job/platform_dev/job/deploy-frontdoor-webpage](https://devopstdp.eastus2.cloudapp.azure.com/view/Platform/job/platform_dev/job/deploy-frontdoor-webpage) 

**TEAM:** Nombre de la Mesa
**IDENTIFIER:** Nombre único microfront (Endpoint)
**AFD_OPTION:** Nivel de Azure Front Door
**AFD_WAF:** Incluye Política de WAF
**AFD_WAF_SKU:** Nivel de Política

**AZ_LOCATION:** Región de Azure
**FEATURE:** Feature de Trabajo
**SUBSCRIPTION:** Nombre de la Suscripción
**PROJECT:** Nombre del Proyecto
**PARTNER:** Telefónica o Partner Tecnológico
**LTREQUEST:** Líder Técnico solicitante
**BUDGET:** Gestor de Control económico

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen8.png)

## 3.3 Pipeline Jenkins (Azure Front Door)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen9.png)

## 3.4 Pipeline Jenkins (Azure Storage)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen10.png)

## 3.5 Pipeline Jenkins (Azure Storage)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen11.png)

## 3.6 Pipeline Jenkins (Azure Portal)[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen12.png)

# 4. Security Hearders Proof[](35_Activo%20Plataforma%20Frontend%20con%20Azure%20Front%20Door.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/create-resource-azure-frontdoor/Imagen13.png)
