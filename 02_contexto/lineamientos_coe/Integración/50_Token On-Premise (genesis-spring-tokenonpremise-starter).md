---
title: "Token On-Premise (genesis-spring-tokenonpremise-starter)"
module: "Integración"
source_html: "50.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Token On-Premise (`genesis-spring-tokenonpremise-starter`)[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

Guía para LT y desarrolladores que reciben una maqueta Genesis (MVC o hexagonal) y necesitan propagar un **token on-premise** en sus llamadas salientes con `WebClient`.

El starter es **agnóstico de nube**: un único jar con un núcleo común y dos adaptadores de almacenamiento (Azure Table Storage y AWS DynamoDB). La nube se elige por configuración, sin recompilar. Aplica a la línea **Genesis 4.0.0**.

Esta guía reemplaza, para Genesis 4.0.0, el esquema descrito en [Token de Acceso OnPremise](25_Token%20de%20Acceso%20OnPremise.md), que estaba acoplado a Azure (`azure.storage.*`). La sección [3](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md) indica cómo migrar las properties.

# Contenido[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

1. [Qué hace el starter](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
2. [Pasos para habilitarlo](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
3. [Mapeo de properties: esquema anterior → nuevo](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
4. [Cómo se elige Azure o AWS](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
5. [Uso en el código](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)
6. [Checklist](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

---

## 1. Qué hace el starter[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

- Lee de un almacén (Table Storage o DynamoDB) el **token cifrado** de cada `client-id`.
- Lo mantiene en memoria y lo **refresca** periódicamente.
- Expone un filtro de `WebClient` que **descifra** el token y lo adjunta como `Authorization: Bearer <token>` solo hacia destinos permitidos.

Los valores de cifrado (`genesis.oauth.cipher.*`) y la connection string del almacén llegan al starter **ya resueltos en claro**, normalmente desde el Config Server. El starter **no** consulta Key Vault ni Secrets Manager. Ver [Config Server y secretos](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md).

## 2. Pasos para habilitarlo[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

Son tres pasos: declarar la dependencia en el `pom`, poner el SDK de la nube en el classpath, y habilitar y elegir el `provider` en la configuración.

### Pasos 1 y 2: `pom.xml` con el starter y el SDK de la nube[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

El starter declara ambos SDK como `optional`, por lo que **no se propagan transitivamente**. Cada microservicio añade explícitamente el SDK de la nube que use.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 | <!-- El starter (versión administrada por el BOM del parent) --> <dependency>   <groupId>com.tdp.genesis</groupId>   <artifactId>genesis-spring-tokenonpremise-starter</artifactId> </dependency>  <!-- SOLO el SDK de la nube objetivo -->  <!-- Opción A: Azure Table Storage --> <dependency>   <groupId>com.azure</groupId>   <artifactId>azure-data-tables</artifactId> </dependency>  <!-- Opción B: AWS DynamoDB --> <dependency>   <groupId>software.amazon.awssdk</groupId>   <artifactId>dynamodb</artifactId> </dependency> |
| --- | --- |

El SDK en el classpath es lo que evalúa `@ConditionalOnClass`. Si no está, el adaptador correspondiente no se activa aunque el `provider` lo pida.

Si el gate de build usa `maven-dependency-plugin` y reporta el starter como "declarado pero no usado" (la maqueta no referencia sus clases directamente, solo lo consume por autoconfiguración), se agrega a `ignoredUnusedDeclaredDependencies`.

### Paso 3: `application.yml` con `enabled` y `provider`[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

El prefijo es `genesis.oauth.onpremise` y el almacén se elige con `provider`.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 | genesis:   oauth:     cipher:       # Recibidos ya resueltos (normalmente desde el Config Server).       password: ${TOKEN_CIPHER_PASSWORD}       salt: ${TOKEN_CIPHER_SALT}     onpremise:       enabled: true       provider: azure            # azure \| aws  (OBLIGATORIO cuando enabled=true)       client-ids:         - offer-client       refresh-interval: 1h       # reemplaza al antiguo expire-in (segundos)       fail-fast: true       security:         allow-any-host: false         allow-insecure-http: false         allowed-hosts:           offer-client:             - service.internal        # Adaptador Azure (provider: azure)       azure:         table-storage:           connection-string: ${AZURE_STORAGE_CONNECTION_STRING}           table: token           # partition-key: PartitionKey   # opcional (default)           # token-attribute: AccessToken  # opcional (default)        # Adaptador AWS (provider: aws)       # aws:       #   dynamodb:       #     table: token-table       #     region: us-east-1       #     # partition-key: clientId      # opcional (default)       #     # token-attribute: accessToken # opcional (default) |
| --- | --- |

En producción este bloque vive normalmente en el **Config Server**, no en el `application.yml` local. Spring carga esas properties en el `Environment` durante el arranque, antes de evaluar las autoconfiguraciones. Por eso `enabled` y `provider` funcionan igual aunque lleguen del Config Server.

## 3. Mapeo de properties: esquema anterior → nuevo[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

| Antes (acoplado a Azure) | Ahora (agnóstico) |
| --- | --- |
| No existía | `genesis.oauth.onpremise.enabled: true` |
| No existía | `genesis.oauth.onpremise.provider: azure \\| aws` |
| `genesis.oauth.onpremise.clientIds` (CSV) | `genesis.oauth.onpremise.client-ids` (lista) |
| `genesis.oauth.onpremise.expireIn` (segundos) | `genesis.oauth.onpremise.refresh-interval` (Duration, por ejemplo `1h`) |
| `azure.storage.connection-string` | `genesis.oauth.onpremise.azure.table-storage.connection-string` |
| `azure.storage.catalog-table` | `genesis.oauth.onpremise.azure.table-storage.table` |
| `genesis.oauth.cipher.password` / `salt` | Igual (sin cambios) |
| No había allowlist | `genesis.oauth.onpremise.security.allowed-hosts.<clientId>` |

## 4. Cómo se elige Azure o AWS[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

La selección combina **dos condiciones que se cumplen a la vez**:

1. `@ConditionalOnClass(<SDK>)`: el SDK de la nube debe estar en el classpath (paso 2).
2. `@ConditionalOnProperty(provider=...)`: desempata cuando el SDK está presente.

| `provider` | SDK requerido en el classpath | Adaptador activo |
| --- | --- | --- |
| `azure` | `com.azure:azure-data-tables` | `TableStorageTokenRepository` |
| `aws` | `software.amazon.awssdk:dynamodb` | `DynamoDbTokenRepository` |

Casos de error útiles:

- `enabled: true` sin `provider`: falla al validar con un mensaje claro.
- `provider: aws` sin el SDK de DynamoDB en el classpath: el adaptador no se registra y el arranque falla al construir el refresco de tokens. Es la señal de que falta el SDK.

`provider` se evalúa una sola vez al arrancar el contexto. Cambiar de nube requiere redeploy.

## 5. Uso en el código[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

El starter publica un `TokenHeaderExchangeFactory`. Se crea un filtro por `client-id` y se adjunta al `WebClient`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | @Configuration public class DownstreamClientConfig {    @Bean   WebClient offerWebClient(WebClient.Builder builder,                            TokenHeaderExchangeFactory tokenFactory) {     return builder         .baseUrl("https://service.internal")         .filter(tokenFactory.forClient("offer-client"))         .build();   } } |
| --- | --- |

El filtro verifica el destino contra `security.allowed-hosts`, descifra el token en memoria y adjunta el header `Authorization`. Si el `client-id` no tiene credencial cargada o el destino no está permitido, la llamada falla de forma controlada.

## 6. Checklist[](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)

-  Añadí `genesis-spring-tokenonpremise-starter` al `pom`.
-  Añadí **solo** el SDK de mi nube (`azure-data-tables` **o** `dynamodb`).
-  Ajusté `ignoredUnusedDeclaredDependencies` si el build lo exige.
-  Configuré `genesis.oauth.onpremise.enabled: true` y el `provider` correcto.
-  Migré los nombres de properties del esquema viejo al nuevo (sección 3).
-  Definí `client-ids` y `allowed-hosts` por cada client-id.
-  Confirmé que `cipher.*` y la connection string llegan ya resueltos (Config Server).
-  Creé el `WebClient` con `tokenFactory.forClient(<client-id>)`.
