---
title: "Integración de starters en las maquetas de microservicio"
module: "Integración"
source_html: "49.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Integración de starters en las maquetas de microservicio[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

Guía para LT y desarrolladores que reciben una maqueta Genesis 4.0.0 y necesitan integrar **Config Server**, **Token M2M** y **Token On-Premise**. La estructura de código de cada arquetipo está en sus lineamientos:

- [Arquetipo MVC](18_Microservicio%20MVC.md) (`cli-genesis-generico`)
- [Arquetipo hexagonal](17_Microservicio%20hexagonal.md) (`cli-genesis-hexagonal`)

Ambas maquetas tienen el mismo stack y las mismas integraciones. Solo cambia la organización interna del código.

| Maqueta | Arquetipo | `spring.application.name` inicial |
| --- | --- | --- |
| `cli-genesis-generico` | MVC por capas | `demo` |
| `cli-genesis-hexagonal` | Hexagonal (puertos y adaptadores) | `hexagonal` |

# Contenido[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

1. [Qué trae la maqueta de fábrica](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)
2. [Arranque local y Config Server](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)
3. [Integrar Token M2M](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)
4. [Integrar Token On-Premise](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)
5. [Cuál usar: M2M u On-Premise](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)
6. [Checklist para arrancar un microservicio desde la maqueta](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

---

## 1. Qué trae la maqueta de fábrica[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

El `pom.xml` usa `parent-spring` **4.0.0** (Java 25, Spring Boot 4.1.1) y declara estas dependencias de Genesis:

| Dependencia | Para qué |
| --- | --- |
| `com.tdp.genesis:genesis-core` | Catálogo de errores tipificados y utilidades base |
| `com.tdp.genesis:genesis-spring-core` | Autoconfiguración común de Spring |
| `com.tdp.genesis:genesis-spring-web-starter` | Capa web (controllers, serialización) |
| `com.tdp.genesis:genesis-spring-error-starter` | Manejo uniforme de errores y respuestas |
| `org.springframework.cloud:spring-cloud-starter-config` | Cliente del Config Server |

Las integraciones de **token** (M2M y on-premise) **no vienen incluidas**. Se agregan cuando el microservicio las necesita.

## 2. Arranque local y Config Server[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

La maqueta trae una base H2 en memoria y la importación del Config Server **comentada** en `src/main/resources/application.yml`:

```
```

```
```

| 1 2 3 4 5 | spring:   application:     name: demo        # o 'hexagonal'   # config:   #   import: optional:configserver:http://localhost:8888/ |
| --- | --- |

- **Local sin Config Server:** se arranca tal cual, con H2 embebida.
- **Con Config Server:** se descomenta `spring.config.import`. Las properties, incluidas las de token, se sirven desde el repositorio del Config Server, y los secretos marcados con `{secret}` llegan **ya resueltos**. Ver [Config Server y secretos](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md).

Las properties del Config Server se cargan en el `Environment` durante el arranque, antes de evaluar las autoconfiguraciones. Por eso `enabled` y `provider` de los starters de token funcionan igual aunque vengan del Config Server.

## 3. Integrar Token M2M[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

Se usa cuando el microservicio **consume** una API protegida con token máquina a máquina, sin secretos: la identidad del workload es el Service Account token proyectado del pod.

Dependencia (`pom.xml`):

```
```

```
```

| 1 2 3 4 | <dependency>   <groupId>com.tdp.genesis</groupId>   <artifactId>genesis-spring-tokenm2m-starter</artifactId> </dependency> |
| --- | --- |

El starter requiere `spring-webflux` para disponer de `WebClient.Builder`.

Configuración mínima contra 3Scale (Keycloak):

```
```

```
```

| 1 2 3 4 5 6 7 8 | genesis:   token-m2m:     enabled: true     identity-provider: keycloak        # o entra-id para Azure APIM     auth:       token-endpoint: https://<host>/realms/<realm>/protocol/openid-connect/token     subject-token:       path: /var/run/secrets/tokens/m2m-token |
| --- | --- |

Uso en el código:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | @Configuration public class ApiClientConfig {    @Bean   WebClient backendWebClient(WebClient.Builder builder,                              M2mExchangeFilterFunction m2mFilter) {     return builder         .baseUrl("https://backend.example")         .filter(m2mFilter)   // agrega Bearer M2M y reintenta una vez ante 401         .build();   } } |
| --- | --- |

Con varios proveedores (mapa `genesis.token-m2m.clients.<nombre>`), el filtro se obtiene con `M2mClientRegistry.filter("<nombre>")`.

La federación en Keycloak o Entra ID, la proyección del token en el pod (AKS y EKS), los errores `M2M-001` a `M2M-007` y la migración desde la versión anterior están en [Token M2M con federación de Kubernetes](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md). La versión de 3.3.1 se está deprecando y queda solo para soporte.

## 4. Integrar Token On-Premise[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

Se usa cuando el microservicio debe adjuntar un **token on-premise** (almacenado cifrado en Azure Table Storage o AWS DynamoDB) a sus llamadas `WebClient`.

Dependencia y SDK de la nube (`pom.xml`). Solo se agrega el SDK de la nube objetivo:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | <dependency>   <groupId>com.tdp.genesis</groupId>   <artifactId>genesis-spring-tokenonpremise-starter</artifactId> </dependency>  <!-- Azure --> <dependency>   <groupId>com.azure</groupId>   <artifactId>azure-data-tables</artifactId> </dependency> <!-- o AWS --> <dependency>   <groupId>software.amazon.awssdk</groupId>   <artifactId>dynamodb</artifactId> </dependency> |
| --- | --- |

Configuración mínima:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | genesis:   oauth:     cipher:       password: ${TOKEN_CIPHER_PASSWORD}   # ya resuelto (Config Server)       salt: ${TOKEN_CIPHER_SALT}     onpremise:       enabled: true       provider: azure                       # azure \| aws       client-ids:         - offer-client       security:         allowed-hosts:           offer-client:             - service.internal       azure:         table-storage:           connection-string: ${AZURE_STORAGE_CONNECTION_STRING}           table: token |
| --- | --- |

Uso en el código:

```
```

```
```

| 1 2 3 4 5 6 7 8 | @Bean WebClient offerWebClient(WebClient.Builder builder,                          TokenHeaderExchangeFactory tokenFactory) {   return builder       .baseUrl("https://service.internal")       .filter(tokenFactory.forClient("offer-client"))       .build(); } |
| --- | --- |

El detalle de properties, la migración del esquema anterior y la condición de selección Azure/AWS están en [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md).

## 5. Cuál usar: M2M u On-Premise[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

| Escenario | Integración |
| --- | --- |
| Consumir una API protegida por un IdP (Keycloak o Entra ID) con la identidad del workload | **Token M2M** |
| Adjuntar un token on-premise pre-aprovisionado y cifrado en un almacén (Table Storage o DynamoDB) | **Token On-Premise** |

Ambos se exponen como filtros de `WebClient` y pueden convivir en el mismo microservicio, cada uno en el `WebClient` del backend que corresponda.

## 6. Checklist para arrancar un microservicio desde la maqueta[](49_Integraci%C3%B3n%20de%20starters%20en%20las%20maquetas%20de%20microservicio.md)

-  Renombré `spring.application.name` y el paquete base a mi dominio de negocio.
-  Decidí la persistencia: H2 local o datasource real vía Config Server.
-  Configuré `spring.config.import` si uso Config Server.
-  Respeté las reglas de capas del arquetipo y dejé en verde el test de arquitectura.
-  Si consumo APIs con un IdP, agregué **token-m2m** (sección 3).
-  Si propago un token on-premise, agregué **token-onpremise** y el SDK de la nube (sección 4).
-  Verifiqué que los secretos llegan resueltos desde el Config Server y no están en el repositorio del microservicio.
