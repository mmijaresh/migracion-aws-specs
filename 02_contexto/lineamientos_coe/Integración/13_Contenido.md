---
title: "Contenido"
module: "Integración"
source_html: "13.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

| **Fecha** | **Descripción** | **Autor** |
| --- | --- | --- |
| 17-11-2026 | Documento inicial | Eklin Tarazona Andres Ortiz Cogollo |

# Contenido[](13_Contenido.md)

- [1. Objetivo](13_Contenido.md)
- [2. Baseline](13_Contenido.md)
- [3. Requisitos](13_Contenido.md)
- [4. Nuevas funcionalidades y cambios principales](13_Contenido.md)
- [5. Actualización de dependencias](13_Contenido.md)
- [6. Incompatibilidades con 3.4.0](13_Contenido.md)
- [7. Maquetas y CLI](13_Contenido.md)
- [8. Beneficios](13_Contenido.md)
- [9. Referencias](13_Contenido.md)

## 1. Objetivo[](13_Contenido.md)

Comunicar el baseline, los cambios funcionales y la actualización de dependencias de **Genesis 4.0.0**. Los POM y artefactos publicados en Artifactory son la fuente autoritativa de coordenadas y versiones.

Esta versión es un salto mayor respecto a **3.4.0** (Spring Boot 3 / Java 21): no se mezclan artefactos 3.4.0 y 4.0.0 en el mismo microservicio.

## 2. Baseline[](13_Contenido.md)

| Componente | Versión documentada |
| --- | --- |
| Java | 25 |
| Maven | 3.9.9 |
| Spring Boot | 4.1.1 |
| Spring Framework | 7.0.x |
| Spring Cloud | 2025.1.4 |
| Spring Cloud Azure | 7.4.0 |
| Jackson | 3.x (`tools.jackson`) |
| Genesis BOM / Parent Spring | 4.0.0 |
| CLI | ITP CLI (`@itp/itp-cli`, comando `itp`) |

El acceso a Maven requiere un `settings.xml` autorizado para el repositorio corporativo (**genesis-mvn-prod**). El job de Jenkins debe compilar con **JDK 25**.

## 3. Requisitos[](13_Contenido.md)

- JDK **25** en local y en el pipeline.
- `~/.m2/settings.xml` apuntando a Artifactory (**genesis-mvn-prod**).
- Para generar proyectos: ITP CLI instalado (`npm install --global @itp/itp-cli`) con `.npmrc` y scope `@itp`. Ver [ITP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md).
- Parent del microservicio: `parent-spring` **4.0.0**. No fijar a mano versiones de Boot, Cloud, Lombok o Mockito que ya gestiona el BOM.
- Imágenes Docker de microservicios: runtime **Java 25** (por ejemplo `eclipse-temurin:25-jre-alpine`).

## 4. Nuevas funcionalidades y cambios principales[](13_Contenido.md)

- Alineación completa a **Spring Boot 4.1.1** y **Spring Cloud 2025.1.4** (Config Server 5.0.x, Function 5.0.x).
- JSON con **Jackson 3** (`tools.jackson`). Los contratos HTTP de Genesis se mantienen (zona horaria `+00:00`, filtro `?fields=`, cuerpo de error).
- Filtro de campos **sin Squiggly**: implementación propia sobre el árbol Jackson 3 (ADR de Arquitectura). Squiggly y `commons-beanutils` se retiran del BOM.
- Config Server agnóstico de nube: mismo JAR con adaptadores **Azure Key Vault** y **AWS Secrets Manager**; el proveedor se elige en runtime.
- Token on-premise agnóstico: adaptadores **Azure Table Storage** y **AWS DynamoDB**, con prefijo `genesis.oauth.onpremise`, allowlist de hosts destino y selección por `provider`. Ver [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md).
- Token M2M con federación de Kubernetes: el pod presenta su Service Account token proyectado a Keycloak (3Scale) o a Microsoft Entra ID (Azure APIM), desde AKS y EKS, sin Azure Key Vault ni Azure Function JWKS. Incluye caché con renovación en segundo plano, reintentos, circuit breaker y errores tipificados `M2M-001` a `M2M-007`. Reemplaza al esquema de 3.3.1, que se está deprecando y queda solo para soporte. En la línea 3.4.x (Spring Boot 3.3) se publica como `genesis-spring-tokenm2m-starter-boot3` 3.4.1. Ver [Token M2M con federación de Kubernetes](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md).
- Maquetas MVC, hexagonal, serverless y Config Server migradas a 4.0.0 / Java 25; generación con **ITP CLI**.
- SpotBugs activo en las maquetas de microservicio; `maven-dependency-plugin` 3.10.0 para analizar bytecode Java 25.

## 5. Actualización de dependencias[](13_Contenido.md)

| Dependencia / plataforma | 3.4.0 | 4.0.0 |
| --- | --- | --- |
| Java | 21 | **25** |
| Spring Boot | 3.3.12 | **4.1.1** |
| Spring Framework | 6.1.x | **7.0.x** |
| Spring Cloud | 2023.0.x | **2025.1.4** |
| Spring Cloud Azure | 5.x | **7.4.0** |
| Jackson | 2.x | **3.x** (`tools.jackson`) |
| JUnit | 5 | **6** (vía Boot 4) |
| `genesis-bom` / `parent-spring` | 3.4.0 | **4.0.0** |

Retiros relevantes del BOM / línea 4.0.0:

- `squiggly-filter-jackson` (sin soporte Jackson 3).
- Dependencias o pines locales de Boot/Cloud que el parent ya gestiona.

Notas técnicas:

- En Spring Framework 7, `HttpHeaders` ya no se trata como `Map`.
- El límite efectivo de cuerpo en memoria sigue siendo el de Spring (`spring.http.codecs.max-in-memory-size`, por defecto 256 KB). Un body mayor puede mapearse a error 500 `SVR1000` vía el error starter.
- OpenSAML llega por la cadena SOAP/WSS4J; debe estar disponible en Artifactory para builds que usen ese módulo.

## 6. Incompatibilidades con 3.4.0[](13_Contenido.md)

- **No mezclar** artefactos Genesis 3.4.0 y 4.0.0 en el mismo proyecto.
- Un microservicio en 3.4.0 (Java 21 / Boot 3 / Jackson 2) debe migrar de forma completa a la línea 4.0.0.
- Las maquetas y el CLI de 4.0.0 generan proyectos solo para esta línea.
- El Config Server y los microservicios usan `spring.config.import` (ya no bootstrap como mecanismo principal en las maquetas 4.0.0).

## 7. Maquetas y CLI[](13_Contenido.md)

| Pieza | Repositorio / paquete | Uso |
| --- | --- | --- |
| Microservicio MVC | `cli-genesis-generico` | `itp microservice` → MVC |
| Microservicio hexagonal | `cli-genesis-hexagonal` | `itp microservice` → Hexagonal |
| Función serverless | `cli-genesis-serverless` | `itp serverless` |
| Config Server | `cli-genesis-config-server` | `itp configserver` |
| CLI | `@itp/itp-cli` | Comando `itp` |

Lineamientos:

- [Arquetipo MVC](18_Microservicio%20MVC.md)
- [Arquetipo hexagonal](17_Microservicio%20hexagonal.md)
- [Arquetipo serverless](19_Funci%C3%B3n%20serverless.md)
- [Config Server](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)
- [ITP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md)

## 8. Beneficios[](13_Contenido.md)

1. Baseline alineado a Spring Boot 4 y Java 25, con versiones gobernadas por el BOM.
2. JSON y filtro de campos sin depender de Squiggly ni de Jackson 2.
3. Config Server y token on-premise preparados para Azure y AWS en el mismo modelo de artefactos.
4. Maquetas y CLI coherentes con la línea 4.0.0 para acelerar nuevos microservicios.

## 9. Referencias[](13_Contenido.md)

- [Vista general del framework Genesis](04_Framework%20Genesis.md)
- [Arquitectura del framework Genesis](05_Arquitectura%20del%20framework%20Genesis.md)
- [Genesis Framework 3.3.1](12_Contenido.md)
- [Mantenimiento y liberación](46_Mantenimiento%20y%20liberaci%C3%B3n%20del%20framework%20Genesis.md)
- [Catálogo de errores](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)
- [Token M2M con federación de Kubernetes](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md)
- [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
- [Integración de starters en las maquetas](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)
