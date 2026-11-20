---
title: "[PLATAFORMA] - [COETI] - Exposición de BackeStage &amp; SonarQue con AppGW Bajo Arquitectura Privada"
module: "Plataforma"
source_html: "34.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# [PLATAFORMA] - [COETI] - Exposición de BackeStage & SonarQue con AppGW Bajo Arquitectura Privada[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

## FEAT-14587 | TEC-4670[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

## 07/10/2024 – Arquitectura Digital | Plataforma[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

# Introducción[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Desafío:**

En esta presentación, exploraremos cómo aprovechar al máximo dos herramientas líderes en el desarrollo de software, Backstage y SonarQube, para crear una plataforma de desarrollo unificada y segura en Azure. Veremos cómo estas herramientas se complementan para mejorar la calidad, la eficiencia y la seguridad de las aplicaciones.

Ambos servidores serán desplegados en una red privada de Azure protegida por un Application Gateway. Veremos cómo esta arquitectura mejora la seguridad, escalabilidad y eficiencia de los procesos de desarrollo de la Organización.

## 2.1 ¿Qué es Backstage?[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Características:**

Backstage es una plataforma de código abierto creada por Spotify para gestionar y organizar servicios, infraestructura, y documentación dentro de una organización, con el objetivo de mejorar la productividad de los desarrolladores. Proporciona un portal unificado que permite a los equipos de desarrollo visualizar y gestionar aplicaciones, servicios, bibliotecas y datos relacionados, todo desde un único lugar.

Entre sus principales características se incluyen:
Service Catalog: Un catálogo centralizado que permite descubrir y documentar los servicios de la organización.
Integración de herramientas: Backstage permite integrar herramientas como Jenkins, Kubernetes, GitHub, entre otros, proporcionando un punto de acceso único para gestionar las aplicaciones y servicios.
Docs-as-code: Genera y organiza documentación automáticamente, lo que facilita su mantenimiento y consulta.
Plugins: Backstage es extensible mediante plugins, lo que permite adaptarlo a las necesidades específicas de cada organización.

[https://backstage.io](https://backstage.io/) 

## 2.2 ¿Qué es SonarQube?[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Características:**

SonarQube es una herramienta de código abierto para la inspección continua de la calidad del código. Su principal objetivo es ayudar a los desarrolladores a detectar y corregir problemas en el código de manera automática. SonarQube analiza el código fuente de un proyecto y proporciona un informe detallado sobre diversos aspectos de calidad, como:

Errores y Bugs: Detecta errores de codificación que podrían causar fallos en la ejecución del software.
Vulnerabilidades: Identifica posibles fallas de seguridad en el código que podrían ser explotadas por atacantes.
Deuda técnica: Evalúa la cantidad de trabajo necesario para mejorar la calidad del código a un nivel aceptable.
Mantenibilidad: Analiza la complejidad del código, la duplicación y otros factores que afectan la capacidad de mantener y evolucionar el software.
Cobertura de pruebas: Evalúa la cobertura de pruebas unitarias, mostrando qué porcentaje del código está siendo testeado.

[https://backstage.io](https://backstage.io/) 

# 3. Arquitectura Propuesta[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Blueprint**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-app-gateway/expose-backstage-sonarq-private-arch/Imagen1.png)

## 3.1 Azure Application Gateway[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Configuración:**

| **Properties** | **Details** |
| --- | --- |
| **Subscription** | Genesis |
| **Resource Group** | RG-genesis-dso |
| **Tier** | Standard V2 |
| **Availability zone** | 1, 2, 3 |
| **Instance count** | 1 |
| **Backend pools** | - vmSonarQubeBackend-00 |
|  | - vmBackStageBackend-00 |
| **Backend settings** | - vmSonarQubeSettings-00 |
|  | - vmBackStageSettings-00 |
| **Listeners** | - SonarQubeListenerHttps |
|  | - BackStageListenerHttps |
| **Rules** | - vmBackStageRule-00 |
|  | - vmSonarQubeRule-00 |

## 3.2 Backstage Virtual Machine[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Configuración:**

| **Properties** | **Details** |
| --- | --- |
| **Subscription** | Genesis |
| **Resource Group** | RG-genesis-dso |
| **Computer** | LNXVMBKSTG00 |
| **Operating system** | Linux (ubuntu 22.04) |
| **Private IP address** | 172.29.79.70 |
| **VM generation** | V2 |
| **VM architecture** | x64 |
| **Size** | Standard D2ds v5 |
| **vCPUs** | 2 |
| **RAM** | 8 GiB |
| **User** | backstageuser |

## 3.3 SonarQue Virtual Machine[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Configuración:**

| **Properties** | **Details** |
| --- | --- |
| **Subscription** | Genesis |
| **Resource Group** | RG-genesis-dso |
| **Computer** | LNXVMSNRQB00 |
| **Operating system** | Linux (ubuntu 24.04) |
| **Private IP address** | 172.29.79.68 |
| **VM generation** | V2 |
| **VM architecture** | x64 |
| **Size** | Standard D4ds v5 |
| **vCPUs** | 4 |
| **RAM** | 16 GiB |
| **User** | sonarqueuser |

# 4. URL[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

## 4.1 Backstage |URL[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Protección:**

El acceso al portal web de Backstage es mediante una URL pública bajo el dominio genesiswebapps.net, y que además cuenta con un certificado SSL/TLS para una comunicación segura  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-app-gateway/expose-backstage-sonarq-private-arch/Imagen2.png)

[https://backstage.genesiswebapps.net](https://backstage.genesiswebapps.net/) 

## 4.2 SonarQue |URL[](34_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20-%20Exposici%C3%B3n%20de%20BackeStage%20%26amp%3B%20SonarQue%20con%20AppGW%20Bajo%20Arquitectura%20Privada.md)

**Protección:**

El acceso al portal web de Backstage es mediante una URL pública bajo el dominio genesiswebapps.net, y que además cuenta con un certificado SSL/TLS para una comunicación segura  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-app-gateway/expose-backstage-sonarq-private-arch/Imagen3.png)

[https://sonarqube.genesiswebapps.net](https://sonarqube.genesiswebapps.net/)
