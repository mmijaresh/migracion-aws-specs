---
title: "Azure API Management con Azure Application Gateway y Protección de Cloudflare"
module: "Plataforma"
source_html: "41.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Azure  API Management con Azure Application Gateway y Protección de Cloudflare[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

---

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Mayron Curay | 25 de noviembre de 2024 | 1.0 |

## 1. Introducción[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Este documento describe la implementación de una solución de API Management (APIM) utilizando Azure Application Gateway, combinado con la protección proporcionada por [Cloudflare](https://www.cloudflare.com/). La solución tiene como objetivo mejorar la seguridad, la gestión de tráfico, y el control de acceso a las APIs dentro de un entorno en la nube de Azure. 

Asimismo, se dejarán de utilizar los dominios públicos de Azure y se implementarán dominios corporativos bajo el dominio **telefonica.com.pe**, garantizando una identidad digital consistente y profesional para los servicios expuestos.

## 2. Objetivos del Proyecto[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- Actualizar **Azure API Management (APIM)** en los diferentes entornos (Desarrollo, Certificación y Producción) integrando **Azure Private Endpoin** para su conexion privada.
- Configurar un **Application Gateway** para gestionar y dirigir el tráfico a las instancias de **Azure API Management (APIM)**.
- Utilizar **Cloudflare** para proteger los subdominios de las APIs mediante **WAF (Firewall de Aplicaciones Web)** y reglas de seguridad.
- Garantizar la **alta disponibilidad**, **escalabilidad** y **seguridad** de las APIs a través de **redes privadas** y **subredes protegidas**.

## 3. Componentes y Recursos de Azure[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

#### **Arquitectura de Solución:**[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-ima.png)

### 3.1 Azure API Management (APIM)[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Azure API Management es un servicio integral para crear, gestionar y proteger APIs, proporcionando control sobre el acceso, analítica y la implementación de políticas de seguridad. Cada entorno de APIM tendrá una instancia de este servicio configurada de acuerdo con las necesidades del proyecto.

**Funcionalidad**:
- Publicación y exposición de API internas o externas.
- Control de acceso mediante políticas de seguridad.
- Registro y monitoreo del tráfico de las API.

**URL:** [Azure API Management](https://azure.microsoft.com/en-us/services/api-management/)

#### 3.1.1 Detalles de los Componentes de APIM[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| Nombre del Recurso | Estado | Nivel | Versión de Plataforma | Tipo | Ubicación | Grupo de Recursos | Suscripción | Capacidad |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| APIMNGR-genesis-cert | Online | Developer | stv2 | API Management Service | East US 2 | RG-genesis-cert | Genesis | 1 |
| APIMNGR-genesis-dev | Online | Developer | stv2 | API Management Service | East US 2 | RG-genesis-dev | Genesis | 1 |
| APIMNGR-genesis-prod | Online | Premium | stv2 | API Management Service | East US 2 | RG-genesis-prod | Genesis | 2 |

### 3.2 Azure Application Gateway[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Azure Application Gateway es un servicio de balanceo de carga para aplicaciones web, que permite distribuir tráfico a diferentes recursos de backend, como Azure API Management, con la capacidad de manejar configuraciones avanzadas como SSL offloading y WAF.

**Funcionalidad**:
- Enrutamiento basado en URL para solicitudes HTTP/HTTPS.
- Integración con Web Application Firewall (WAF) para proteger contra amenazas comunes.

**URL:** [Azure Application Gateway](https://azure.microsoft.com/en-us/services/application-gateway/)

#### 3.2.1 Detalles del Application Gateway[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Nombre** | **IP Pública** | **IP Privada** | **Grupo de Recursos** | **Ubicación** | **Suscripción** | **Tipo de Recurso** |
| --- | --- | --- | --- | --- | --- | --- |
| APPGW-genesis-apim-dev | 20.7.107.61 | 172.29.76.10 | RG-genesis-dev | East US 2 | Genesis | Application Gateway |
| APPGW-genesis-apim-cert | 4.153.159.109 | 172.29.77.10 | RG-genesis-cert | East US 2 | Genesis | Application Gateway |
| APPGW-genesis-apim-prod | 20.10.76.13 | 172.29.78.10 | RG-genesis-prod | East US 2 | Genesis | Application Gateway |

### 3.3 Private Link y Private Endpoints[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Azure Private Link permite acceder de forma segura a servicios de Azure desde una red virtual utilizando conexiones privadas evitando la exposición pública de los servicios. Los Private Endpoints son interfaces de red dentro de una VNet que conectan directamente con el servicio mediante Private Link.

A través de esta configuración, se asegura que el tráfico entre **Azure API Management** y otros recursos de backend como **Application Gateway**.

**Funcionalidad**:
- **Private Endpoint**: Conecta APIM de manera privada a la VNet, eliminando la exposición pública del servicio.
- **Private Link**: Asegura que las comunicaciones entre APIM y otros servicios en Azure sean completamente privadas y seguras.

**URL:** [Azure Private Link](https://learn.microsoft.com/en-en/azure/private-link/private-link-overview)

#### 3.3.1 Detalles del Private Link y Private Endpoints[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Nombre** | **IP Privada** | **Recurso** | **Subrecurso de Destino** | **Subnet** | **Estado de Conexión** | **Tipo** |
| --- | --- | --- | --- | --- | --- | --- |
| PE-genesis-apim-cert | 172.29.77.68 | APIMNGR-genesis-cert | Gateway | VNET-genesis-spoke-cert/SNET-genesis-spoke-plnkep | Aprobado | Endpoint privado |
| PE-genesis-apim-dev | 172.29.76.68 | APIMNGR-genesis-dev | Gateway | VNET-genesis-spoke-dev/SNET-genesis-spoke-plnkep | Aprobado | Endpoint privado |
| PE-genesis-apim-prod | 172.29.78.68 | APIMNGR-genesis-prod | Gateway | VNET-genesis-spoke-prod/SNET-genesis-spoke-plnkep | Aprobado | Endpoint privado |

### 3.5 Network Security Group[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Un NSG es un conjunto de reglas de seguridad que permiten o deniegan el tráfico entrante y saliente para recursos específicos en una VNet o subnet.

**Funcionalidad**:
- Controla el tráfico entrante y saliente en recursos de red específicos.
- Reglas de seguridad personalizables para filtrar tráfico basado en IP, puertos o protocolos.
- Protege la red donde se encuentran APIM y Application Gateway, permitiendo únicamente tráfico autorizado desde direcciones IP y puertos específicos.

**URL:** [Azure Network Security group](https://learn.microsoft.com/en-en/azure/virtual-network/network-security-groups-overview)

#### 3.5.1 Detalles de Network Security Group[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Nombre** | **Grupo de Recursos** | **Ubicación** | **Suscripción** | **Tipo** |
| --- | --- | --- | --- | --- |
| NSG-genesis-spoke-apim-cert | RG-genesis-cert | East US 2 | Genesis | Grupo de seguridad de red |
| NSG-genesis-spoke-apim-dev | RG-genesis-dev | East US 2 | Genesis | Grupo de seguridad de red |
| NSG-genesis-spoke-apim-prod | RG-genesis-prod | East US 2 | Genesis | Grupo de seguridad de red |

### 3.6 Virtual Network (VNet)[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Una VNet en Azure es una red privada que permite la conexión de máquinas virtuales, servicios y recursos dentro de la misma red. Es el componente clave para aislar y conectar los servicios en la nube.

**Funcionalidad**:
- Infraestructura de red que conecta y segmenta los recursos de Azure, asegurando comunicaciones privadas y controladas.
- Aloja los servicios APIM y Application Gateway en subredes separadas, asegurando conectividad interna segura y controlada.

**URL:** [Azure Virtual Network](https://azure.microsoft.com/en-us/services/virtual-network/)

#### 3.6.1 Detalles de Azure Virtual Network[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Nombre** | **Grupo de Recursos** | **Ubicación** | **Suscripción** | **Rango de Direcciones** |
| --- | --- | --- | --- | --- |
| VNET-genesis-spoke-prod | RG-genesis-prod | East US 2 | Genesis | 172.29.78.0/24 |
| VNET-genesis-spoke-dev | RG-genesis-dev | East US 2 | Genesis | 172.29.76.0/24 |
| VNET-genesis-spoke-cert | RG-genesis-cert | East US 2 | Genesis | 172.29.77.0/24 |

#### 3.6.2 Detalles de Azure Virtual Network - Subredes[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Nombre** | **IPv4** | **IPs Disponibles** | **Grupo de Seguridad** |
| --- | --- | --- | --- |
| SNET-genesis-spoke-internal | 172.29.76.32/27 | 27 | NSG-genesis-spoke-internal-dev |
| SNET-genesis-spoke-plnkep | 172.29.76.64/27 | 24 | NSG-genesis-spoke-plnkep-dev |
| SNET-genesis-spoke-appgw | 172.29.76.0/27 | Dependiente de uso dinámico | NSG-genesis-spoke-apim-dev |

### 3.7 IP Pública[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Las direcciones IP públicas en Azure son direcciones accesibles desde Internet. Estas direcciones son necesarias para exponer servicios como Application Gateway y otros recursos públicos.

**Funcionalidad**:
- Conexión directa para recursos de Azure, necesaria para Application Gateway.

**URL:** [Azure Public IP](https://azure.microsoft.com/en-us/services/load-balancer/#overview/)

#### 3.7.1 Detalles de Azure Public IP[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Nombre** | **Dirección IPv4 Pública** | **Grupo de Recursos** | **Ubicación** | **Suscripción** | **Tipo** |
| --- | --- | --- | --- | --- | --- |
| APPGW-genesis-apim-cert | 4.153.159.109 | RG-genesis-cert | East US 2 | Genesis | Public IP |
| APPGW-genesis-apim-dev | 20.7.107.61 | RG-genesis-dev | East US 2 | Genesis | Public IP |
| APPGW-genesis-apim-prod | 20.10.76.13 | RG-genesis-prod | East US 2 | Genesis | Public IP |

### 3.8 Certificados SSL[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Los certificados SSL aseguran que las comunicaciones entre el cliente y el servidor estén encriptadas, proporcionando confidencialidad e integridad de los datos.

#### Plataformas Utilizadas[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

#### 3.8.1 Cloudflare:[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- Los certificados SSL se cargaron en Cloudflare para proteger las conexiones entrantes y mejorar el rendimiento mediante su red global.
   - Funcionalidades clave:
     - Encriptación del tráfico entre los clientes y Cloudflare.
     - Protección contra ataques DDoS y filtrado de tráfico malicioso.
     - Gestión de DNS y enrutamiento seguro hacia Azure Application Gateway.

#### 3.8.1 Azure Application Gateway:[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- Los certificados SSL también se cargaron en Azure Application Gateway para garantizar la seguridad en las comunicaciones internas dentro de Azure.
   - Funcionalidades clave:
     - Terminación SSL para desencriptar el tráfico en el nivel del gateway y reenviarlo a los servicios backend.
     - Balanceo de carga a nivel de aplicación y enrutamiento basado en URL hacia las APIs en APIM.

**URL:** [Introducción a la terminación TLS](https://learn.microsoft.com/es-es/azure/application-gateway/ssl-overview)

#### 3.7.1 Detalles de Dominios y Certificados SSL[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

| **Dominio Azure** | **Dominio Telefónica** | **Dirección IP** | **Servidor** | **Emisor del Certificado** | **Válido Desde** | **Válido Hasta** | **Organización** | **Ubicación** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| https://apimngr-genesis-prod.azure-api.net | https://apim.telefonica.com.pe | 110.238.87.173 | CloudWAF | GlobalSign RSA OV SSL CA 2018 | 17/07/2024 | 18/08/2025 | Telefónica del Perú S.A.A. | Lima, PE |
| https://apimngr-genesis-cert.azure-api.net | https://apim-cert.telefonica.com.pe | 104.18.19.90 | Cloudflare | GlobalSign RSA OV SSL CA 2018 | 17/07/2024 | 18/08/2025 | Telefónica del Perú S.A.A. | Lima, PE |
| https://apimngr-genesis-dev.azure-api.net | https://apim-dev.telefonica.com.pe | 110.238.87.203 | CloudWAF | GlobalSign RSA OV SSL CA 2018 | 17/07/2024 | 18/08/2025 | Telefónica del Perú S.A.A. | Lima, PE |

### 3.9 Cloudflare[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

**Descripción:**

Cloudflare actúa como un servicio de protección contra amenazas y optimización de tráfico, proporcionando capacidades de **Firewall de Aplicaciones Web (WAF)**, mitigación de DDoS y aceleración de contenido. Su integración con Azure API Management y Application Gateway protege la infraestructura y los recursos backend contra ataques.

**URL:** [Cloudflare](https://www.cloudflare.com/)

## 4. Configuración y Arquitectura[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

### 4.1 Configuración de Redes Privadas y Subredes[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Para mejorar la seguridad, los servicios backend de la infraestructura, como las instancias de **Azure API Management** y **Azure Application Gateway**, estarán desplegados dentro de una red privada. Esto asegura que todo el tráfico entre los servicios esté protegido y no sea accesible directamente desde Internet.

- **VNET-genesis-spoke-dev** (Subred para Desarrollo)
- **VNET-genesis-spoke-cert** (Subred para Certificación)
- **VNET-genesis-spoke-prod** (Subred para Producción)

Estas redes virtuales tienen segmentación para diferentes entornos, lo que permite un control más detallado sobre el tráfico de red y el acceso a los recursos.

## 5. Implementación[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

### 5.1. Configuración de la IP Pública[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Se asigna una IP pública a cada **Application Gateway** para habilitar el acceso al tráfico externo, lo que es necesario para la interacción con los clientes y servicios externos.

### 5.2. Configuración de SSL[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Se configura **SSL Termination** en el **Application Gateway** para manejar la encriptación del tráfico HTTPS. Los certificados SSL deben ser proporcionados y almacenados en **Azure Key Vault** o directamente en el **Application Gateway**.

### 5.3. Configuración del API Management (APIM)[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Se configura el servicio de **API Management** con conectividad privada a través de **Private Endpoints**. Esto garantiza que el tráfico entre **APIM** y el **Application Gateway** se mantenga dentro de la red privada.

### 5.4. Seguridad con Network Security Group (NSG)[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Se configuran reglas en los **Network Security Groups (NSG)** para controlar el tráfico de entrada y salida desde el **Application Gateway** y **API Management**, asegurando que solo el tráfico permitido pase a través de las subredes.

## 6. Flujo de Protección[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

El tráfico de los usuarios se dirigirá a los subdominios corporativos protegidos por Cloudflare, que actuará como un proxy inverso. Una vez que el tráfico es inspeccionado y filtrado en Cloudflare, se redirigirá a la dirección IP pública del Application Gateway correspondiente (según el entorno de desarrollo, certificación o producción).

Luego, se aplicará una lista blanca en el Network Security Group (NSG) de Azure para permitir únicamente las solicitudes que provienen de Cloudflare, bloqueando cualquier otro tráfico no autorizado.

### 6.1 Paso 1: Filtrado en Cloudflare[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- El cliente realiza una solicitud a uno de los subdominios corporativos y se redirige a **Cloudflare**, donde se aplica un **proxy inverso** para filtrar solicitudes maliciosas.

- [https://apim-dev.telefonica.com.pe](https://apim-dev.telefonica.com.pe/) (Entorno de desarrollo)
- [https://apim-cert.telefonica.com.pe](https://apim-cert.telefonica.com.pe/) (Entorno de certificación)
- [https://apim.telefonica.com.pe](https://apim.telefonica.com.pe/) (Entorno de producción)

- **Cloudflare** verifica el tráfico y bloquea posibles ataques DDoS y otros tipos de amenazas. Solo el tráfico limpio llega a los servicios backend.
- **Mitigación de ataques DDoS** Cloudflare analiza el tráfico para prevenir ataques distribuidos de denegación de servicio (DDoS).
- **SSL/TLS** Cloudflare termina las conexiones SSL/TLS para garantizar la seguridad en la transmisión de datos.
- **Firewall de Aplicaciones Web (WAF)** Cloudflare puede aplicar reglas para bloquear solicitudes maliciosas.

### 6.2 Paso 2: Enrutamiento a Application Gateway[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- El tráfico aprobado por **Cloudflare** se redirige al **Azure Application Gateway** (AGW) correspondiente: 

- **Application Gateway para DEV:** 20.7.107.61
- **Application Gateway para CERT:** 4.153.159.109
- **Application Gateway para PROD:** 20.10.76.13

Cloudflare actúa como el proxy inverso y redirige las solicitudes al Application Gateway usando las direcciones IP públicas de cada entorno **(DEV, CERT, PROD)**.

- **Application Gateway** distribuye el tráfico hacia los servicios backend de manera eficiente y segura.
- **SSL Offloading:** El AGW termina la conexión SSL, reduciendo la carga en los servicios backend.

### 6.3 Paso 3: Aplicación de Seguridad con NSG (Network Security Group)[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Una vez que el tráfico llega al **Application Gateway**, se realiza una validación de seguridad a través de las reglas configuradas en los **Network Security Groups (NSGs)**. Estas reglas están diseñadas para permitir únicamente las solicitudes provenientes de las direcciones IP de **Cloudflare**. Este proceso garantiza que solo el tráfico autorizado llegue a los servicios backend.

Las configuraciones de los **NSGs** de cada entorno (DEV, CERT, PROD) incluyen reglas que permiten tráfico desde las direcciones IP de **Cloudflare**, bloqueando cualquier otra fuente de tráfico que no esté incluida en la lista blanca.

Cada Network Security Group (NSG) asociado con los Application Gateways deberá tener una regla configurada para permitir el tráfico solo desde las direcciones IP de Cloudflare. Esto puede lograrse configurando las siguientes reglas:

#### Reglas de Seguridad[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- **Dirección IP de Origen**: Direcciones IP de Cloudflare.
- **Dirección IP de Destino**: Dirección IP privada del Application Gateway.
- **Puerto de Destino**: 80 (HTTP), 443 (HTTPS).
- **Acción**: Permitir (Allow).
- **Prioridad**: 100 (o cualquier prioridad que no interfiera con otras reglas de seguridad).

### 6.4 Paso 4: Acceso Controlado a Azure API Management[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- El tráfico se dirige a **Azure API Management (APIM)**, donde se valida mediante las **políticas de seguridad** configuradas.
- Las APIs están protegidas mediante **autenticación de clave API** y **OAuth2**. Solo las solicitudes válidas tienen acceso a los servicios backend.
- Políticas adicionales pueden incluir **limitación de tasa**, **control de acceso IP** y **validación de contenido**.

### 6.5 Paso 5: Seguridad en la Capa de Backend[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

- Los recursos backend, como **Azure Kubernetes Services y Azure Functions**, reciben el tráfico de **APIM**.
- Las conexiones entre **APIM** y los servicios backend están protegidas mediante **HTTPS**.

## 7. Resumen[](41_Azure%20API%20Management%20con%20Azure%20Application%20Gateway%20y%20Protecci%C3%B3n%20de%20Cloudflare.md)

Este documento describe la implementación de una solución para la gestión y protección de APIs utilizando **Azure API Management (APIM)**, **Azure Application Gateway (AGW)** y **Cloudflare**. El objetivo es asegurar y optimizar el tráfico hacia las APIs, garantizando su disponibilidad y seguridad. 

**Cloudflare** actúa como un proxy inverso para proteger las APIs contra ataques DDoS y otras amenazas, y termina las conexiones SSL/TLS. El tráfico filtrado es redirigido al **Application Gateway**, que distribuye eficientemente las solicitudes a los servicios backend y realiza el **SSL offloading**.

Se configuran **Network Security Groups (NSGs)** para permitir únicamente el tráfico desde las direcciones IP de **Cloudflare**. Además, las APIs se protegen mediante autenticación y políticas de seguridad, asegurando la conexión entre **APIM** y los servicios backend a través de **HTTPS**.

Esta arquitectura ofrece una solución escalable, segura y eficiente para la gestión de APIs en Azure.
