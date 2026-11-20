---
title: "Microservicio hexagonal"
module: "Integración"
source_html: "17.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Microservicio hexagonal

## Alcance[](17_Microservicio%20hexagonal.md)

Plantilla de microservicio Genesis con arquitectura hexagonal y **Java 25**. El acople de guía es un **CRUD de productos** (JPA + SQL nativo sobre H2). Sirve para generar y extender microservicios que respeten el corte de capas: HTTP no entra al dominio y el dominio no sale por HTTP.

Parent: `parent-spring` **4.0.0** (Genesis 4.0.0: Spring Boot 4.1.1, Spring Cloud 2025.1.4, Java 25). Artifact `com.tdp.ms:hexagonal`. Las versiones de Boot, Cloud, Genesis, Lombok y Mockito vienen del parent y de `genesis-bom`; el `pom` no las sobrescribe.

**No es compatible con Genesis 3.4.0** (Boot 3, Jackson 2, Java 21). Un proyecto generado con la maqueta anterior debe migrar a la línea 4.0.0 completa; no se mezclan artefactos 3.4.0 y 4.0.0.

**Web: WebFlux, sin servlet.** La maqueta usa `spring-boot-starter-webflux` (Reactor Netty). No hay `spring-boot-starter-web` ni Tomcat: el web starter y el error starter de Genesis son solo WebFlux (`WebFilter`, codecs y `WebExceptionHandler`), y en servlet no se aplicarían el filtro `?fields=`, el cuerpo de error de Genesis ni la validación.

## Limitaciones[](17_Microservicio%20hexagonal.md)

- El arquetipo usa Java 25. SpotBugs está **activo** en el build (ya no se usa `spotbugs.skip`).
- El `pom` **no lleva URL de Artifactory**. Maven autentica con `~/.m2/settings.xml`.
- H2 en memoria es solo para la maqueta local. En un acople real se sustituye el adapter de persistencia, no el dominio.
- JPA (Hibernate 7) es bloqueante: el adapter de persistencia lo llama de forma directa. Sirve para la plantilla; con carga alta, mover esas llamadas a `Schedulers.boundedElastic()` o usar un driver reactivo.
- `spring-cloud-starter-config` exige `spring.config.import`. Sin esa propiedad la app no arranca (ver [Build y arranque](17_Microservicio%20hexagonal.md)).
- Los headers Unica del parent Genesis son obligatorios en cada llamada HTTP.

## Requisitos[](17_Microservicio%20hexagonal.md)

| Qué | Dónde | Hoy |
| --- | --- | --- |
| Dependencias Maven | `~/.m2/settings.xml` | `genesis-mvn-prod` en Azure |
| Deploy del MS | `cfg/devops.properties` | **AWS**: imagen en ECR (`aws_ecr`) y despliegue en EKS (`aws_eks`) |
| JDK | local y job de Jenkins | Java 25 |
| Maven | wrapper `mvnw` | 3.9.9 |
| Cobertura | JaCoCo | mínimo 90 % |

### Cómo leer este lineamiento[](17_Microservicio%20hexagonal.md)

La maqueta **es** la guía: el CRUD de **Product** es el molde. El resto del documento explica cómo no romper ese corte.

- Si vas a **levantar** el proyecto → [Cómo usar la maqueta](17_Microservicio%20hexagonal.md) y [Build y arranque](17_Microservicio%20hexagonal.md).
- Si vas a **tocar un endpoint** de Product → [Flujo de un endpoint](17_Microservicio%20hexagonal.md) y [Ejemplos del flujo](17_Microservicio%20hexagonal.md).
- Si vas a **crear otro recurso** → [Cómo crear otro endpoint](17_Microservicio%20hexagonal.md), copiando Product.
- Si usas un **asistente de código** → [Guías para agentes y editores](17_Microservicio%20hexagonal.md) (`AGENTS.md` + `docs/` en el repo).
- Si vas a **configurar el despliegue** o la imagen → [Despliegue](17_Microservicio%20hexagonal.md).

---

## 1. Cómo usar la maqueta[](17_Microservicio%20hexagonal.md)

1. **Obtenerla.** Ejecuta `itp microservice`, elige la plataforma **Cloud** y la arquitectura **Hexagonal**, la organización y el nombre del microservicio (solo letras minúsculas, mínimo dos). El CLI clona `cli-genesis-hexagonal` desde la rama `master` y genera `ms-<organización>-<nombre>`. Instalación: [ITP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md). Credenciales Maven/npm: [Generación de Token Artifactory](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md).

El CLI renombra `HexagonalApplication`, `HexagonalApplicationTests` y `HexagonalArchitectureTest` con el nombre del microservicio, reemplaza `hexagonal` en el `pom`, el `application.yml`, el controller y el README, y deja el `projectKey` de Sonar como `<organización>-ms-<nombre>`. El paquete base sigue siendo `com.tdp.ms`.
2. **Configurar Maven.** El `pom` no trae URL de Artifactory. Autentica con `~/.m2/settings.xml` apuntando a `genesis-mvn-prod`. JDK 25.
3. **Arrancar.** Desde la raíz del proyecto:

```
```

```
```

| 1 2 | .\mvnw.cmd clean install .\mvnw.cmd spring-boot:run "-Dspring-boot.run.arguments=--spring.config.import=optional:configserver:" |
| --- | --- |

Comprueba `GET /hexagonal/v1/products` con los headers Unica. Detalle de curls: [Build y arranque](17_Microservicio%20hexagonal.md).
4. **Guiarse con Product.** No borres el CRUD para “empezar vacío”. Cada pieza nueva copia ese corte (controller, mapper, use case, puerto, adapter, tests).
5. **Qué no tocar** al añadir un acople: `HexagonalApplication` (scan de `com.tdp.ms` y JPA), `GlobalExceptionHandler` / `ApiError` (compartidos; sí añade handlers si hay excepción nueva) y los headers Unica.
6. **Cuando ya corre.** Sustituye H2 por el adapter de persistencia real. El dominio no cambia.

---

## 2. Cómo guiarse (hexágono)[](17_Microservicio%20hexagonal.md)

```
```

```
```

| 1 2 3 4 5 6 7 | HTTP  →  adapter/in/rest   (Request → Product)       →  ProductUseCase    (puerto de entrada)       →  ProductUseCaseImpl       →  ProductRepository (puerto de salida, en domain)       →  adapter/out/persistence  (Product → Entity → SQL)       →  vuelve Product       →  adapter/in/rest   (Product → Response) |
| --- | --- |

**Regla de oro:** ningún dato crudo entra al caso de uso. Ningún tipo interno sale por HTTP.

Para un acople nuevo (`Order`): copiar este mismo corte. Anotar el use case (`@Service`) y el adapter (`@Repository`). No crear `*Service` en infrastructure ni devolver `*Response` desde application.

### Prohibido[](17_Microservicio%20hexagonal.md)

- Devolver `*Response`, `*Entity`, `JsonNode` o `Map` desde `application` o `domain`
- Recibir `*Request`, `ServerHttpRequest` o `ServerWebExchange` en `application` o `domain`
- Crear `*Service` en `infrastructure`
- Poner SQL, JPA o status HTTP en el use case
- Saltar `@Valid` y mapear el body “como venga”
- Exponer en la respuesta campos que no pertenezcan al contrato

---

## 3. Estructura de paquetes[](17_Microservicio%20hexagonal.md)

El corte de referencia es **Product**. Al crear un acople, sustituye `Product` / `product` por el recurso nuevo.

![Corte Product: paquetes y dirección de dependencias](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/hexagonal-arquitecture/package-structure.png)

`HexagonalApplication` está en `com.tdp.ms.infrastructure` con:

- `@SpringBootApplication(scanBasePackages = "com.tdp.ms")`
- `@EntityScan` → `com.tdp.ms.infrastructure.adapter.out.persistence.jpa`
- `@EnableJpaRepositories` → el mismo paquete

Un acople nuevo **debe** poner Entity y JpaRepository en ese paquete (o ampliar el scan en el mismo cambio).

### Qué hace / qué no hace[](17_Microservicio%20hexagonal.md)

| Pieza | Hace | No hace |
| --- | --- | --- |
| `*Controller` | HTTP, `@Valid`, status, headers de contrato | SQL, invariantes, `new` del use case |
| `*Request` | Contrato de entrada, Bean Validation, trim | Lógica de negocio |
| `*HttpMapper` | Request ↔ Domain ↔ Response | Persistencia, reglas |
| `*UseCase` | Contrato de casos de uso en dominio | Saber de JSON o JPA |
| `*UseCaseImpl` | Orquestar puertos, reglas de caso de uso | Status HTTP, Entity |
| `*Repository` (port) | Persistencia que el dominio necesita | Implementación |
| `*PersistenceAdapter` | Implementar el port con JPA/SQL | HTTP, DTOs |
| `*Entity` / `*JpaRepository` | Tabla y queries | Dominio |
| `GlobalExceptionHandler` | Excepción de dominio → `ApiError` + status | Lógica de negocio |

### Cableado[](17_Microservicio%20hexagonal.md)

- `*UseCaseImpl` → `@Service`
- `*PersistenceAdapter` → `@Repository`
- Controller, HttpMapper, PersistenceMapper → `@RestController` / `@Component`
- `*JpaRepository` → Spring Data
- `GlobalExceptionHandler` → `@RestControllerAdvice`

---

## 4. Flujo de un endpoint[](17_Microservicio%20hexagonal.md)

Copia este checklist y márcalo al crear o tocar un endpoint:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | Endpoint Progress: - [ ] 1. Contrato de entrada (Request / path / query) validado y sanitizado - [ ] 2. Controller con @Valid, status HTTP y mapper; sin reglas ni SQL - [ ] 3. HttpMapper: Request → Domain (nunca pasa el DTO al use case) - [ ] 4. Domain factory: trim + invariantes; rechaza basura - [ ] 5. UseCase: orquesta; no JSON, no JPA, no status - [ ] 6. Puerto de salida en domain; adapter JPA en infrastructure/out - [ ] 7. PersistenceMapper: Domain ↔ Entity - [ ] 8. HttpMapper: Domain → Response (solo campos públicos) - [ ] 9. Errores → GlobalExceptionHandler → ApiError - [ ] 10. Tests espejo (controller / use case / domain / adapter) |
| --- | --- |

**Aviso:** el corte de capas lo valida **ArchUnit** (`HexagonalArchitectureTest`). Si mezclas DTO en el use case, JPA en application o `@RequestBody` sin `@Valid`, falla `mvn test` y el pre-push bloquea el push. Un `import` del DTO **sin usarlo** no cuenta: ArchUnit lee el bytecode.

Probar solo esas reglas:

```
```

```
```

| 1 | .\mvnw.cmd test -Dtest=HexagonalArchitectureTest |
| --- | --- |

Pre-push / cobertura ≥ 90 %:

```
```

```
```

| 1 | .\mvnw.cmd clean verify |
| --- | --- |

### 4.1 Entrada: tres puertas[](17_Microservicio%20hexagonal.md)

Si una puerta falla, no hay persistencia ni regla de negocio.

**Puerta A — DTO de request (adapter in)**

- Un record por operación de escritura: `CreateXRequest`, `UpdateXRequest`
- Bean Validation en cada campo que el API acepte
- Compact constructor: `trim()` de strings
- El controller usa `@Valid @RequestBody`
- El DTO **nunca** llega a `application` ni a `domain`

| Necesidad | Anotación |
| --- | --- |
| Texto obligatorio | `@NotBlank` |
| Largo | `@Size(max = …)` alineado a la columna SQL |
| Número obligatorio | `@NotNull` |
| Mínimo / no negativo | `@DecimalMin` / `@Min` |
| Formato | `@Pattern` / `@Email` solo si el contrato lo pide |

**Puerta B — path y query (controller)**

- Path id: no procesar blank; limitar tamaño (`@Size` / `@Pattern` si aplica)
- Query opcional: blank se trata como ausente; `trim()` antes de buscar
- Nunca concatenar query params en SQL a mano; solo bind (`:name`)

**Puerta C — fábrica de dominio**

- Crear el agregado con `X.of(...)`, no con setters públicos
- Volver a normalizar (`trim`) y exigir invariantes de negocio
- Si el dato no es del negocio: `IllegalArgumentException` (el handler lo vuelve 400)
- Si el dato es válido HTTP pero viola una regla de caso de uso: excepción de dominio

No “limpiar” en el controller a mano si ya lo hace el DTO y la fábrica.

### 4.2 Controller (driving adapter)[](17_Microservicio%20hexagonal.md)

Solo HTTP:

1. Declara `consumes` / `produces` JSON cuando hay body
2. `@Valid` en el body
3. Mapper a dominio
4. Llama al **puerto** `XUseCase` (nunca a la impl)
5. Mapper a `XResponse`
6. Status: `201` create, `200` get/put, `204` delete

```
```

```
```

| 1 2 3 4 5 | @ResponseStatus(HttpStatus.CREATED) @PostMapping(consumes = MediaType.APPLICATION_JSON_VALUE, produces = MediaType.APPLICATION_JSON_VALUE) public ProductResponse post(@Valid @RequestBody CreateProductRequest request) {     return mapper.toResponse(productUseCase.create(mapper.toDomain(request))); } |
| --- | --- |

Base path del ejemplo: `/hexagonal/v1/<recurso>`. El CLI reemplaza `hexagonal` por el nombre del microservicio.

### 4.3 Salida: solo el contrato público[](17_Microservicio%20hexagonal.md)

La respuesta se diseña **antes** de implementar. Pregunta: ¿qué puede ver el cliente?

- Record `XResponse` con los campos del contrato. Ni uno más.
- No serializar `ProductEntity`, el agregado completo “por comodidad”, passwords, internals ni stacktraces
- Listas: `List<XResponse>`; nunca `null` (lista vacía)
- Delete: cuerpo vacío + `204`
- Errores: únicamente `ApiError` (`timestamp`, `status`, `error`, `details`)

### 4.4 Application, domain y persistencia[](17_Microservicio%20hexagonal.md)

- `XUseCase`: puerto de entrada. Firmas con tipos de **dominio**
- `XUseCaseImpl`: casos de uso; depende de `XRepository` (puerto en domain)
- Persistencia: el use case no decide SQL nativo vs JPA; llama al puerto
- `XPersistenceAdapter` implementa `XRepository`
- `XEntity` + `XJpaRepository` + `XPersistenceMapper` viven en infrastructure/out
- Entity no sale del adapter; el puerto habla dominio
- SQL nativo con parámetros nombrados, nunca interpolación de strings

---

## 5. Contrato HTTP del acople Product[](17_Microservicio%20hexagonal.md)

| Método | Ruta | Request | Status |
| --- | --- | --- | --- |
| `GET` | `/hexagonal/v1/products` | query opcional `name` | 200 |
| `GET` | `/hexagonal/v1/products?name=mou` | query nativa | 200 |
| `GET` | `/hexagonal/v1/products/{id}` | path | 200 / 404 |
| `POST` | `/hexagonal/v1/products` | `CreateProductRequest` | 201 / 400 / 409 |
| `PUT` | `/hexagonal/v1/products/{id}` | `UpdateProductRequest` | 200 / 400 / 404 |
| `DELETE` | `/hexagonal/v1/products/{id}` | — | 204 / 404 |

Seed local: Laptop, Mouse, Teclado.

### Alineación request / dominio / columna[](17_Microservicio%20hexagonal.md)

Scripts: `src/main/resources/schema.sql` y `data.sql`. JPA `ddl-auto: none`.

| Campo Product | Request | Domain | Columna |
| --- | --- | --- | --- |
| `id` | `@Size(max = 64)`, trim, opcional en create | trim; null → lo genera el adapter | `VARCHAR(64)` PK |
| `name` | `@NotBlank` `@Size(max = 255)` trim | trim, no empty | `VARCHAR(255)` NOT NULL |
| `price` | `@NotNull` `@DecimalMin("0.00")` | not null, `signum() >= 0` | `DECIMAL(12,2)` NOT NULL |

JPA: `findAll`, `findById`, `save`, `existsById`, `deleteById`. Nativo: `searchByNameNative`.

### Headers Unica[](17_Microservicio%20hexagonal.md)

El parent Genesis exige estos headers. Un endpoint nuevo no cambia eso:

- `unica-serviceid`
- `unica-application`
- `unica-pid`
- `unica-user`

---

## 6. Errores[](17_Microservicio%20hexagonal.md)

El dominio **no** pone status HTTP. `GlobalExceptionHandler` traduce:

| Origen | HTTP | `error` |
| --- | --- | --- |
| Bean Validation (`@Valid`) | 400 | Validation Error |
| `IllegalArgumentException` | 400 | Bad Request |
| `*NotFoundException` | 404 | Not Found |
| `Duplicate*Exception` | 409 | Conflict |
| `DataIntegrityViolationException` | 409 | Data Integrity Violation |

Si el endpoint nuevo introduce una excepción de dominio, **añade** el `@ExceptionHandler` en `GlobalExceptionHandler` en el mismo cambio.

---

## 7. Ejemplos del flujo[](17_Microservicio%20hexagonal.md)

### Product POST[](17_Microservicio%20hexagonal.md)

Entrada cruda:

```
```

```
```

| 1 | { "id": "  p-9  ", "name": "  Monitor  ", "price": 800 } |
| --- | --- |

1. `CreateProductRequest` compact constructor recorta `id` y `name`
2. Bean Validation: name no blank, price >= 0, id ≤ 64, name ≤ 255
3. Si falla → 400 `Validation Error` **sin** llamar al use case
4. `ProductHttpMapper.toDomain` → `Product.of("p-9", "Monitor", 800)`
5. `Product.of` vuelve a recortar y exige invariantes
6. `ProductUseCaseImpl.create` → `repository.insert`
7. Adapter: si el id existe → `DuplicateProductException` → 409
8. Si id venía null → `p-` + UUID corto
9. `toResponse` → `{ "id": "p-9", "name": "Monitor", "price": 800 }`
10. HTTP **201**

Salida permitida: solo `id`, `name`, `price`. Nada de Entity, timestamps internos ni el request original.

### Product GET con query[](17_Microservicio%20hexagonal.md)

- `GET /products` → `findAll(null)` → `repository.findAll()`
- `GET /products?name=` → blank → se trata como ausente (no buscar `"   "`)
- `GET /products?name=mou` → `trim` → `repository.searchByName("mou")` (SQL nativo con `:name`)

La query nativa **nunca** concatena el string del cliente en el SQL.

### Product PUT / DELETE[](17_Microservicio%20hexagonal.md)

- PUT: id **solo** del path; el body no trae id. Request: name + price validados
- Si no existe → `ProductNotFoundException` → 404 **antes** de persistir
- DELETE: 204 sin body; 404 si no existe

---

## 8. Cómo crear otro endpoint[](17_Microservicio%20hexagonal.md)

### Mismo acople (otro verbo / filtro sobre Product)[](17_Microservicio%20hexagonal.md)

Ejemplo: `GET /hexagonal/v1/products/{id}/price`

1. ¿La entrada es nueva? → Request DTO + validación + sanitización (path `id`: validar tamaño/blank)
2. ¿La salida cambia? → si el contrato es solo el precio, crea `ProductPriceResponse(BigDecimal price)`. No reutilices `ProductResponse` si sobran campos, ni inventes un `Map`
3. Método en controller → mapper → método en `XUseCase` / impl
4. Si hay I/O nuevo → método en `XRepository` + adapter
5. Handler si hay error nuevo
6. Tests en las mismas capas que tocaste

No abras un controller paralelo para el mismo recurso.

### Acople nuevo (otro recurso, ej. Order)[](17_Microservicio%20hexagonal.md)

Copia el **mismo corte** de Product. No improvises paquetes. Orden de implementación (no empieces por el controller vacío):

1. **Contrato HTTP** — verbos, status, JSON de entrada/salida, errores 400/404/409
2. **Entrada** — `CreateOrderRequest` / `UpdateOrderRequest` con `@NotBlank`, `@Size`, `@NotNull`, trim
3. **Dominio** — `Order.of(...)` con invariantes; excepciones `OrderNotFoundException`, etc.
4. **Puertos** — `OrderUseCase` (application) y `OrderRepository` (domain)
5. **Application** — `OrderUseCaseImpl` con `@Service`
6. **Salida HTTP** — `OrderResponse` solo con campos públicos, `OrderHttpMapper`, `OrderController` con `@Valid`
7. **Persistencia** — `schema.sql` / entity / jpa repo / mapper / adapter
8. **Cableado** — `@Service` en el use case y `@Repository` en el adapter
9. **Errores** — handlers nuevos en `GlobalExceptionHandler` si hace falta
10. **Tests espejo** en las cinco capas

```
```

```
```

| 1 2 3 4 5 6 7 | domain/model/Order domain/exception/... domain/port/OrderRepository application/port/OrderUseCase application/OrderUseCaseImpl infrastructure/adapter/in/rest/...Order... infrastructure/adapter/out/persistence/...Order... |
| --- | --- |

`HexagonalApplication` escanea `com.tdp.ms`.

Señal de que el flujo se rompió:

- El use case importa un DTO o `MediaType`
- El controller llama a `OrderJpaRepository`
- El response se arma con `entity.getX()`
- El body se pasa al use case sin `@Valid`
- Falta `@Service` / `@Repository` y el contexto no levanta el bean

---

## 9. Tests (espejo de main)[](17_Microservicio%20hexagonal.md)

Cada capa de `main` tiene su test. No se testea todo desde el controller.

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | domain/model/ProductTest application/ProductUseCaseImplTest                         mock ProductRepository architecture/HexagonalArchitectureTest                     ArchUnit: reglas del hexágono + prueba de que rechazan violaciones infrastructure/HexagonalApplicationTests infrastructure/adapter/in/rest/controller/ProductControllerTest infrastructure/adapter/in/rest/exception/GlobalExceptionHandlerTest infrastructure/adapter/out/persistence/ProductPersistenceAdapterTest  @DataJpaTest sobre H2 infrastructure/contract/ProductHttpContractTest            contrato HTTP: JSON, fields, validación y errores infrastructure/config/ConfigClientTest                     lectura de propiedades desde un Config Server |
| --- | --- |

| Capa | Test | Mockea |
| --- | --- | --- |
| domain | `XTest` | nada |
| application | `XUseCaseImplTest` | `XRepository` |
| controller | `XControllerTest` | `XUseCase`; mapper **real** |
| persistence | `XPersistenceAdapterTest` `@DataJpaTest` | nada (H2) |
| contrato HTTP | `XHttpContractTest` | catálogo de errores gRPC en memoria (`CatalogStubConfiguration`), sin red |
| arquitectura | `HexagonalArchitectureTest` | nada (lee bytecode) |

Las reglas de ArchUnit se prueban contra clases de ejemplo que las rompen a propósito (paquetes `archfixture` en `src/test`). Así se comprueba que una violación real hace fallar el build.

En Spring Boot 4, `@DataJpaTest` viene de `spring-boot-starter-data-jpa-test` y `@EntityScan` de `spring-boot-persistence`.

### Git pre-push[](17_Microservicio%20hexagonal.md)

Cualquier `mvn` (`compile`, `test`, `install`…) copia `.githooks/pre-push` a `.git/hooks/pre-push`. El siguiente `git push` corre `mvn clean verify` y **bloquea** si los tests fallan o JaCoCo < 90 %. No hace falta instalar el hook a mano.

---

## 10. Checkstyle / estilo[](17_Microservicio%20hexagonal.md)

- Google Java Style, línea ≤ 120
- Javadoc en métodos `public` (excepto `@Override` / `@Test`)
- Paquete `com.tdp.ms...`
- Autor: `Integratel del Peru`
- Sin star-imports

---

## 11. Build y arranque[](17_Microservicio%20hexagonal.md)

```
```

```
```

| 1 2 | .\mvnw.cmd clean install .\mvnw.cmd spring-boot:run "-Dspring-boot.run.arguments=--spring.config.import=optional:configserver:" |
| --- | --- |

`spring-cloud-starter-config` exige `spring.config.import`: sin ese argumento la app no arranca (`No spring.config.import property has been defined`). Con `optional:` arranca aunque no haya Config Server. Con el JAR:

```
```

```
```

| 1 | java -jar target\hexagonal-0.2.0-SNAPSHOT.jar --spring.config.import=optional:configserver: |
| --- | --- |

Base H2 en memoria: `jdbc:h2:mem:hexagonal`. La consola web de H2 (`/h2-console`) es solo para aplicaciones servlet, así que con WebFlux no está disponible.

```
```

```
```

| 1 | curl.exe -H "unica-serviceid: 550e8400-e29b-41d4-a716-446655440000" -H "unica-application:genesis" -H "unica-pid:550e8400-e29b-41d4-a716-446655440000" -H "unica-user:genesis" http://localhost:8080/hexagonal/v1/products |
| --- | --- |

```
```

```
```

| 1 | curl.exe -X POST http://localhost:8080/hexagonal/v1/products -H "Content-Type: application/json" -H "unica-serviceid: 550e8400-e29b-41d4-a716-446655440000" -H "unica-application:genesis" -H "unica-pid:550e8400-e29b-41d4-a716-446655440000" -H "unica-user:genesis" -d "{\"name\":\"Monitor\",\"price\":800}" |
| --- | --- |

---

## 12. Despliegue[](17_Microservicio%20hexagonal.md)

El arquetipo es **AWS**. En `cfg/devops.properties` (dev, cert y prod) se elige **una** opción de package y **una** de delivery. La activa queda sin comentar; la otra queda comentada en el mismo archivo.

| Etapa | AWS (activo) | Azure (comentado) |
| --- | --- | --- |
| `package` | `aws_ecr` | `maven_docker` + `repository` |
| `delivery` | `aws_eks` + `configServerEnabled` | `azure_aks` |

- `aws_ecr`: sube la imagen a ECR. El host se arma en el job desde el secreto de Jenkins `aws-cta-{team}-{env}` (cuenta) más `dkr.ecr.{region}.amazonaws.com`, y el repositorio ECR toma el nombre del job. En el archivo no se escribe cuenta, región ni repositorio.
- `aws_eks`: despliega con Helm en EKS. El chart (repo, subpath y rama) está fijo en la shared library.
- `configServerEnabled`: solo aplica a `aws_eks`; indica si el despliegue en EKS conecta el microservicio al Config Server. Hoy está en `true` en dev, cert y prod. En `azure_aks` no tiene efecto.
- `maven_docker` (Azure) necesita `stages.package.repository` con el repo Docker de Artifactory: `genesis-mvn-dev-local`, `genesis-mvn-cert-local` o `genesis-mvn-prod-local`.

**Cambiar a Azure** (en los tres ambientes): en `package`, comentar `aws_ecr` y descomentar `maven_docker` y su `repository`; en `delivery`, comentar `aws_eks` y descomentar `azure_aks`.

Build y publish no cambian con la nube: siempre son Maven contra Artifactory (`genesis-mvn-*`), y prod promueve el artefacto de cert. El job de Jenkins debe compilar con **JDK 25**; el tipo de job lo define DevOps, `devops.properties` no elige el JDK.

`cfg/Dockerfile`:

- Imagen base `eclipse-temurin:25-jre-alpine`.
- Usuario no-root `app` (UID 10001, GID 20001), zona horaria `America/Lima`.
- Arranque con `java --enable-native-access=ALL-UNNAMED $JAVA_OPTS -jar app.jar`.
- `HEALTHCHECK` contra `/actuator/health`.
- New Relic opcional y comentado: se descomenta solo en ambientes con suscripción.

Las vulnerabilidades del sistema operativo de la imagen (OpenSSL, libexpat, etc.) no se corrigen en el `pom` ni en el BOM Genesis: vienen de la imagen base. Si el scanner las reporta con `isGenesisDependency: false`, vuelve a construir la imagen para tomar la versión más reciente de `eclipse-temurin:25-jre-alpine`.

---

## 13. Guías para agentes y editores (skills del repo)[](17_Microservicio%20hexagonal.md)

La maqueta incluye documentación **portable** (no depende de un IDE concreto). Cualquier asistente (Cursor, Copilot, JetBrains AI, Continue, etc.) y cualquier desarrollador debe usarla al tocar endpoints o capas.

| Archivo / carpeta | Rol |
| --- | --- |
| `AGENTS.md` (raíz del repo) | Resumen: reglas rápidas + enlaces |
| `docs/architecture/hexagonal-endpoint-flow/guide.md` | Flujo HTTP → adapter in → use case → adapter out |
| `docs/architecture/hexagonal-endpoint-flow/layers.md` | Paquetes y responsabilidades |
| `docs/architecture/hexagonal-endpoint-flow/examples.md` | Ejemplos Product / Order |

### Cómo acceder[](17_Microservicio%20hexagonal.md)

1. Abre el repo `cli-genesis-hexagonal`.
2. Lee `AGENTS.md` en la raíz (punto de entrada).
3. Sigue los enlaces a `docs/architecture/hexagonal-endpoint-flow/`.
4. Le pasas la ruta a tu agente editor de codigo, para entender como se crea un endpoint.
