---
title: "Framework Genesis"
module: "Integración"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Framework Genesis[](04_Framework%20Genesis.md)

Genesis es un marco corporativo para estandarizar la construcción de servicios Java con Spring. Reúne gestión de dependencias, módulos reutilizables, starters, arquetipos y criterios comunes de configuración, calidad y operación.

El framework acelera la implementación de capacidades transversales, pero no reemplaza el diseño del dominio, las pruebas, la gestión de configuración ni los controles de seguridad del microservicio.

## 1. Arquitectura[](04_Framework%20Genesis.md)

La relación entre BOM, Parent Spring, módulos, arquetipos, Config Server y servicios transversales se describe en [Arquitectura del framework Genesis](05_Arquitectura%20del%20framework%20Genesis.md).

![Componentes generales del framework Genesis](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/documentation/framework-genesis.png)

## 2. Componentes[](04_Framework%20Genesis.md)

| Componente | Función |
| --- | --- |
| Microservicio | Implementa lógica de negocio y contratos de entrada/salida mediante Spring Boot, con MVC o WebFlux según el arquetipo y versión. |
| BOM y parent | Gobiernan versiones compatibles, plugins y reglas de construcción. |
| Core | Proporciona contratos y utilidades compartidas por otros módulos. |
| Audit | Estandariza capacidades de auditoría, sujeto a políticas de PII, retención y observabilidad. |
| Starters | Autoconfiguran capacidades como errores, auditoría, Web, WebClient, token on-premise y autenticación M2M. |
| Gestión de errores | Normaliza `GenesisException` y puede integrarse con el catálogo de errores mediante gRPC. |
| Config Server | Externaliza propiedades desde las fuentes soportadas, incluidos repositorios Git y Azure Key Vault cuando aplica. |
| Web Service | Abstrae configuración técnica para clientes SOAP. |
| Jacoco Aggregator | Agrega reportes de cobertura de pruebas. |
| Arquetipos | Definen la estructura inicial que materializa ITP CLI (antes TDP CLI). |

Las coordenadas y módulos efectivos deben verificarse en el BOM y los POM de la versión consumida.

## 3. Starters[](04_Framework%20Genesis.md)

- **Audit (`genesis-spring-audit-starter`):** autoconfiguración para auditoría de servicios.
- **Error (`genesis-spring-error-starter`):** gestión de errores e integración con el catálogo correspondiente.
- **TokenOnPremise (`genesis-spring-tokenonpremise-starter`):** propagación de tokens para APIs publicadas en el entorno on-premise. Desde 4.0.0 es agnóstico de nube (Azure Table Storage o AWS DynamoDB). Ver [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md).
- **Web (`genesis-spring-web-starter`):** convenciones de validación, tratamiento de peticiones y mensajes de error.
- **WebClient (`genesis-spring-webclient-starter`):** filtros y configuración común para clientes reactivos.
- **TokenM2M (`genesis-spring-tokenm2m-starter`):** autenticación máquina a máquina sin secretos, con el Service Account token proyectado del pod federado en Keycloak (3Scale) o Microsoft Entra ID (Azure APIM), desde AKS y EKS. Ver [Token M2M con federación de Kubernetes](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md). La versión de 3.3.1 (client assertions firmadas en Azure Key Vault con Azure Function JWKS) se está deprecando y sigue disponible solo para soporte: [Autenticación M2M con Client Assertions](52_Contenido.md).

`genesis-spring-openapi-starter` fue retirado en Genesis 3.3.0. La documentación OpenAPI debe gestionarse con la solución definida para la versión y arquetipo del consumidor.

## 4. Herramientas de calidad[](04_Framework%20Genesis.md)

| Herramienta | Función |
| --- | --- |
| PMD | Detectar defectos potenciales, código no seguro, complejidad y código sin uso. |
| SpotBugs | Analizar el bytecode para identificar defectos potenciales. |
| Checkstyle | Verificar convenciones de codificación. |
| Jacoco | Medir cobertura y producir métricas para evaluar las pruebas. |

La presencia de una herramienta en el framework no demuestra que el proyecto cumpla sus umbrales. El pipeline y los reportes constituyen la evidencia.

## 5. Baseline tecnológico[](04_Framework%20Genesis.md)

Los requisitos cambian por versión:

| Versión | Baseline documentado |
| --- | --- |
| 3.0.x–3.2.x | Consultar la ficha y POM publicados de la versión correspondiente. |
| 3.3.0 | Java 21, Spring Boot 3.3.12 y Maven 3.9.9. |
| 3.3.1 | Consultar la ficha y POM publicados; incorpora el starter de autenticación M2M (esquema con client assertions, en deprecación). |
| 4.0.0 | Java 25, Spring Boot 4.1.1, Spring Cloud 2025.1.4, Spring Cloud Azure 7.4.0, Jackson 3 y Maven 3.9.9. |

No se debe presentar Java 17, Java 21 o una versión de Spring como requisito universal de todo Genesis.

## 6. Beneficios y límites[](04_Framework%20Genesis.md)

- **Estandarización:** dependencias y capacidades transversales comunes.
- **Aceleración:** estructura inicial y autoconfiguración mediante arquetipos y starters.
- **Mantenibilidad:** gestión centralizada de versiones y separación por módulos.
- **Trazabilidad:** integración con herramientas de calidad y observabilidad cuando están habilitadas.
- **Desacoplamiento:** separación entre lógica de negocio y capacidades no funcionales.

La resiliencia, seguridad y portabilidad deben comprobarse por aplicación. Componentes como Azure Key Vault, Managed Identity, AKS y Table Storage requieren adaptación en otra nube o plataforma.

## 7. Ciclo de vida[](04_Framework%20Genesis.md)

Los responsables del producto actualizan BOM, módulos y arquetipos mediante el [procedimiento de mantenimiento y liberación](46_Mantenimiento%20y%20liberaci%C3%B3n%20del%20framework%20Genesis.md). Los equipos consumidores adoptan una versión mediante una migración controlada y validan su microservicio antes del despliegue.

## 8. Referencias[](04_Framework%20Genesis.md)

- [Arquitectura del framework Genesis](05_Arquitectura%20del%20framework%20Genesis.md)
- [Genesis Framework 3.3.0](11_Genesis%20Framework%203.3.0.md)
- [Genesis Framework 3.3.1](12_Contenido.md)
- [Genesis Framework 4.0.0](13_Contenido.md)
- [Actualización de dependencias Genesis 3.3.0](45_Actualizacion%20de%20dependencias%20multiframework%20Genesis%203.3.0.md)
- [Mantenimiento y liberación](46_Mantenimiento%20y%20liberaci%C3%B3n%20del%20framework%20Genesis.md)
- [Catálogo de errores](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)
- [Token M2M con federación de Kubernetes](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md)
- [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
- [Autenticación M2M con Client Assertions (versión anterior, en deprecación)](52_Contenido.md)
