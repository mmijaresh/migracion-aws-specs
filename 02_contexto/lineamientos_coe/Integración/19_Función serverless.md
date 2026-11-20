---
title: "Función serverless"
module: "Integración"
source_html: "19.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Función serverless

## Alcance[](19_Funci%C3%B3n%20serverless.md)

Plantilla Genesis 4.0.0 (Java 25) para una **función HTTP portable**. El **core** concentra el negocio con Spring Cloud Function. **adapter-azure** y **adapter-aws** solo traducen el HTTP de cada nube. En el despliegue se publica **core + un solo adapter**: no viaja la librería de la otra nube.

El acople de guía es **ConsultaCliente**: valida `tipoDocumento` y `numeroDocumento` y simula el estado de línea. No hay base de datos ni integraciones externas. Sirve para generar y extender funciones que respeten el corte: ningún HTTP crudo entra al core y ningún tipo de nube sale por JSON.

Parent: `parent-spring` **4.0.0** (Spring Boot 4.1.1, Spring Cloud 2025.1.4 con Spring Cloud Function 5.0.5, Java 25). Proyecto Maven `com.tdp.afn:demo` **0.1.0-SNAPSHOT**, con los módulos `core`, `adapter-azure` y `adapter-aws`. Function App de ejemplo: `FN-genesis-demo`.

Las versiones de Spring, JUnit y Mockito vienen del parent y de `genesis-bom`. El `pom` solo fija las librerías de Azure Functions y AWS Lambda, que el BOM no gestiona. El JSON usa **Jackson 3** (`tools.jackson`) y conserva el orden y los campos de la versión anterior.

**No es compatible con Genesis 3.4.0.** En la nube la función debe correr con **Java 25**: Azure Functions (Flex Consumption) con runtime Java 25 y AWS Lambda con runtime `java25`.

El lineamiento general de arquitectura serverless (triggers, patrones, seguridad) sigue en [Lineamientos para Arquitectura Serverless](23_Lineamientos%20para%20Arquitectura%20Serverless.md) y [Seguridad en Arquitectura Serverless](24_Seguridad%20en%20Arquitectura%20Serverless.md). Este documento es el molde del arquetipo HTTP multi-nube.

## Limitaciones[](19_Funci%C3%B3n%20serverless.md)

- El core no se ejecuta solo. Hace falta un adapter (Azure o AWS).
- El MVP no persiste datos ni llama servicios externos. Cuando exista un backend, cambia el bean del core, no los adapters.
- En local, AWS **no** usa el runtime de Lambda. `LocalAwsHttpServer` llama al mismo `handleRequest` por HTTP en el puerto **3000**. No hay `template.yaml` ni SAM.
- Azure local pide [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) v4 (`func` en el PATH). El aviso `AzureWebJobsStorage` Unhealthy, sin Storage Account, es esperado y no impide llamar la función.
- No se despliega a la nube a mano (`az login`, `azure-functions:deploy`, subir el JAR). Lo publica el pipeline Genesis. En `cfg/devops.properties` Azure está activo y AWS queda comentado como alternativa (ver [Despliegue](19_Funci%C3%B3n%20serverless.md)).
- El body ignora los campos que no son del contrato. En la versión anterior un campo desconocido invalidaba todo el body.
- `mvn install` y `mvn i` son goals del proyecto. No instalan Maven.

## Requisitos[](19_Funci%C3%B3n%20serverless.md)

| Qué | Dónde | Hoy |
| --- | --- | --- |
| JDK | local y job de Jenkins | Java 25 |
| Maven | PATH | 3.9.11 o superior |
| Azure local | `func` | Core Tools v4 |
| Pipeline | `cfg/devops.properties` | Azure: `maven_azure_function` / `azure_flex_function`. AWS (comentado): `maven_aws_lambda` / `aws_lambda` |
| Runtime en la nube | Function App / Lambda | Azure Functions Flex Consumption Java 25 / Lambda `java25` |
| Tests | raíz del repo | `mvn test` (JUnit 6; no levanta host) |

### Cómo leer este lineamiento[](19_Funci%C3%B3n%20serverless.md)

La maqueta **es** la guía: **ConsultaCliente** es el molde. El resto explica cómo no romper el corte core / adapter.

- Si vas a **levantar** el proyecto → [Cómo usar la maqueta](19_Funci%C3%B3n%20serverless.md) y [Build y arranque local](19_Funci%C3%B3n%20serverless.md).
- Si vas a **tocar la consulta** → [Flujo de ConsultaCliente](19_Funci%C3%B3n%20serverless.md) y [Contrato HTTP](19_Funci%C3%B3n%20serverless.md).
- Si vas a **crear otro acople** → [Cómo crear otro acople](19_Funci%C3%B3n%20serverless.md), copiando ConsultaCliente.
- Si usas un **asistente de código** → [Guías para agentes y editores](19_Funci%C3%B3n%20serverless.md).

---

## 1. Cómo usar la maqueta[](19_Funci%C3%B3n%20serverless.md)

1. **Obtenerla.** Ejecuta `itp serverless`, elige la organización y el nombre de la función (solo letras minúsculas, mínimo dos). El CLI clona `cli-genesis-serverless` desde la rama `main` y genera `sless-<organización>-<nombre>`. Instalación: [ITP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md). Credenciales Maven: [Generación de Token Artifactory](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md).

El CLI cambia `FN-genesis-demo` por `FN-<organización>-<nombre>` (Function App), el `artifactId` `demo` por el nombre de la función, el `projectKey` de Sonar por `<organización>-sless-<nombre>` y `genesis` por la organización en `cfg/devops.properties`.
2. **Compilar** desde la raíz (directorio del `pom.xml` padre):
  

```
```

```
```

| 1 | mvn clean package |
| --- | --- |

  Una sola nube (imagen más liviana). `-pl` es el módulo a publicar y `-am` incluye también el `core`:
  

```
```

```
```

| 1 2 | mvn -pl :adapter-azure -am package mvn -pl :adapter-aws -am package |
| --- | --- |

3. **Arrancar en local** el adapter que vayas a probar. Azure en el puerto **7071**, AWS en el **3000**. Pueden correr a la vez. Comandos en [Build y arranque local](19_Funci%C3%B3n%20serverless.md).
4. **Guiarse con ConsultaCliente.** No borres el acople para empezar vacío. Cada función nueva copia el mismo corte: parser, bean, response, JSON y un método en cada adapter.
5. **Qué no tocar** al añadir un acople: las reglas `00` / `01` / `02` viven solo en `consultarCliente()`. El adapter no las reimplementa.

Artefactos:

- Azure: `target/azure-functions/FN-genesis-demo/` (raíz del repo; el publish del pipeline entra ahí). En un proyecto generado es `FN-<organización>-<nombre>`.
- AWS: `src/main/java/com/tdp/adapter/aws/target/adapter-aws-0.1.0-SNAPSHOT.jar` (shade con el core dentro)

---

## 2. Cómo guiarse (dos capas)[](19_Funci%C3%B3n%20serverless.md)

```
```

```
```

| 1 2 3 4 5 6 | HTTP JSON / query   → Adapter (Azure o AWS)              solo traduce; no valida el documento   → ConsultaClienteParser              Request del core   → Bean consultarCliente()            reglas 00 / 01 / 02   → ConsultaClienteResponse   → ConsultaClienteJson + HTTP 200 o 400 |
| --- | --- |

![Flujo HTTP Azure/AWS hacia core](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/serverless-architecture/request-flow.png)

**Regla de oro:** ningún HTTP crudo entra al core. Ningún tipo de nube sale por JSON. El adapter pone el status con `response.isOk()` (200 o 400).

### Prohibido[](19_Funci%C3%B3n%20serverless.md)

- Imports de Azure o AWS en `com.tdp.core`
- Decidir `ACTIVO`, `01` o `02` en el adapter
- Pasar `HttpRequestMessage` o el evento Lambda al bean
- Rellenar el request con reflexión o un `Map` genérico; el parser usa asignaciones explícitas
- Devolver campos que no estén en `ConsultaClienteResponse`
- Meter `azure-functions` en el módulo AWS o `aws-lambda` en Azure
- Devolver el negocio a un `Function.java` único de Azure
- Añadir Funqy u otro runtime portable extra
- Desplegar a la nube a mano

---

## 3. Estructura de paquetes[](19_Funci%C3%B3n%20serverless.md)

Paquetes con punto, no con guion: `com.tdp.adapter.azure`, `com.tdp.adapter.aws`. El `sourceDirectory` es compartido; cada `pom` limita `includes` a su paquete.

![Estructura de paquetes del arquetipo serverless](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/serverless-architecture/package-structure.png)

| Qué | Dónde |
| --- | --- |
| Negocio, request/response, parser, JSON | `src/main/java/com/tdp/core/` |
| Trigger Azure `@FunctionName("ConsultaCliente")` | `SpringAzureAdapter` |
| Handler Lambda `handleRequest` | `SpringAwsAdapter` |
| HTTP local AWS (no es el runtime Lambda) | `LocalAwsHttpServer` |
| Tests | `src/test/java/com/tdp/{core,adapter/azure,adapter/aws}/` |

### Qué hace / qué no hace[](19_Funci%C3%B3n%20serverless.md)

| Clase | Qué hace |
| --- | --- |
| `SpringCloudHttpFunction` | Bean `consultarCliente()`: `Function<Request, Response>` |
| `ConsultaClienteRequest` | Entrada: `tipoDocumento`, `numeroDocumento` |
| `ConsultaClienteResponse` | Salida: `codigo`, `mensaje`, datos del cliente, `estadoLinea` |
| `ConsultaClienteParser` | Arma el request desde body JSON, body plano o query |
| `ConsultaClienteJson` | Serializa la respuesta para el adapter |
| `SpringAzureAdapter` | HTTP Azure. GET y POST, `ANONYMOUS`. Delega al bean |
| `SpringAwsAdapter` | Handler Lambda (evento API Gateway). Mismo contrato |
| `LocalAwsHttpServer` | Host local del puerto 3000. No se usa en la nube |

| Módulo | Rol | Librerías de nube |
| --- | --- | --- |
| `core` | Validación y respuesta | Ninguna |
| `adapter-azure` | `@FunctionName("ConsultaCliente")` | Solo Azure Functions |
| `adapter-aws` | `SpringAwsAdapter::handleRequest` | Solo AWS Lambda |

---

## 4. Flujo de ConsultaCliente[](19_Funci%C3%B3n%20serverless.md)

1. Llega GET o POST a **ConsultaCliente**.
2. El adapter arma un `ConsultaClienteRequest` con `ConsultaClienteParser` (body JSON, body plano o query). No valida el documento.
3. Llama al bean `consultarCliente()` del core.
4. El core valida y responde un `ConsultaClienteResponse`.
5. El adapter serializa con `ConsultaClienteJson` y pone el HTTP: 200 si `response.isOk()`, 400 si no.

Azure lo hace en `SpringAzureAdapter.run`. AWS lo hace en `SpringAwsAdapter.handleRequest`. El negocio no se copia.

### Reglas de `consultarCliente`[](19_Funci%C3%B3n%20serverless.md)

1. Si no hay `numeroDocumento` → código `01`.
2. Si no es numérico de 8 a 15 dígitos → código `02`.
3. Si no llega `tipoDocumento` → se asume `DNI` (se normaliza a mayúsculas).
4. Último dígito **par** → `estadoLinea = ACTIVO`; **impar** → `SUSPENDIDO`.
5. Éxito → código `00`, mensaje `Cliente encontrado`.

Eso es el MVP. Cuando exista un backend, solo cambia este bean.

---

## 5. Contrato HTTP[](19_Funci%C3%B3n%20serverless.md)

Entrada (query o JSON):

```
```

```
```

| 1 2 3 4 | {   "tipoDocumento": "DNI",   "numeroDocumento": "12345678" } |
| --- | --- |

Salida 200 (`codigo` 00):

```
```

```
```

| 1 2 3 4 5 6 7 | {   "codigo": "00",   "mensaje": "Cliente encontrado",   "tipoDocumento": "DNI",   "numeroDocumento": "12345678",   "estadoLinea": "ACTIVO" } |
| --- | --- |

| codigo | HTTP (lo pone el adapter) | Significado |
| --- | --- | --- |
| `00` | 200 | Consulta válida |
| `01` | 400 | Falta `numeroDocumento` |
| `02` | 400 | No es numérico de 8 a 15 dígitos |

Salida permitida: `codigo`, `mensaje`, `tipoDocumento`, `numeroDocumento`, `estadoLinea`.

| Dónde | Base |
| --- | --- |
| Azure local | `http://localhost:7071/api/ConsultaCliente` |
| AWS local | `http://localhost:3000/api/ConsultaCliente` |

El navegador solo hace GET. Los datos van en la query. El POST (JSON en el body) se prueba con `curl` o un cliente HTTP.

---

## 6. Ejemplos del flujo[](19_Funci%C3%B3n%20serverless.md)

### POST (JSON)[](19_Funci%C3%B3n%20serverless.md)

Entrada: `{ "tipoDocumento": "dni", "numeroDocumento": "12345678" }`.

1. El adapter lee el body y no valida el documento.
2. El parser arma `ConsultaClienteRequest`. Si el body no es JSON, trata el texto como `numeroDocumento`.
3. `consultarCliente().apply(request)`.
4. Sin tipo, o en blanco, se asume `DNI` y se normaliza a mayúsculas.
5. `12345678` tiene 8 dígitos; el último es par → `ACTIVO`.
6. Código `00`, mensaje `Cliente encontrado`.
7. `isOk()` → HTTP **200**. `ConsultaClienteJson` escribe solo el contrato público.

### GET con query[](19_Funci%C3%B3n%20serverless.md)

- `?tipoDocumento=DNI&numeroDocumento=12345678` → `00`, `ACTIVO`, HTTP 200
- `?numeroDocumento=12345679` → sin tipo → `DNI`; último dígito impar → `SUSPENDIDO`
- `?tipoDocumento=DNI` → falta número → `01` → HTTP **400**
- `?numeroDocumento=abc` → formato inválido → `02` → HTTP **400**

La query y el JSON alimentan el mismo `ConsultaClienteRequest`. En el error `01` y `02`, `tipoDocumento`, `numeroDocumento` y `estadoLinea` van en null. El adapter no decide `01` frente a `02`.

```
```

```
```

| 1 | http://localhost:7071/api/ConsultaCliente?tipoDocumento=DNI&numeroDocumento=12345678 |
| --- | --- |

En AWS local cambia **7071** por **3000**. El JSON es el mismo.

---

## 7. Cómo crear otro acople[](19_Funci%C3%B3n%20serverless.md)

Orden de implementación. No empieces por un adapter vacío.

1. **Contrato de entrada.** JSON o query, parseado a un `*Request` del core.
2. **Adapter sin reglas de negocio.** Solo traduce.
3. **Bean del core** con las invariantes (`@Bean` en `SpringCloudHttpFunction`, o una clase del core).
4. `*Response` **+** `*Json`**.** Contrato público. Sin campos de más.
5. **HTTP 200 o 400** según `isOk()`.
6. **El mismo contrato** en Azure y en AWS.
7. **Tests** en el core y en cada adapter que lo exponga.

### Mismo acople (otro verbo o query sobre el cliente)[](19_Funci%C3%B3n%20serverless.md)

1. Si el contrato sigue siendo el documento, reutiliza `ConsultaClienteRequest` y el parser.
2. Si sobran o faltan campos de salida, crea otro response en `com.tdp.core.model`. No reutilices `ConsultaClienteResponse` ni un `Map`.
3. Nuevo `@Bean`, o reutiliza `consultarCliente` y mapea en el adapter. Si reutilizas el bean, no toques las reglas `00` / `01` / `02`.
4. Azure: otro método `@FunctionName`, o el mismo si la ruta no cambia. AWS: el mismo `handleRequest` o un handler espejo.
5. Test en `SpringCloudHttpFunctionTest` y, si el HTTP cambia, en cada adapter.

### Acople nuevo (otro recurso)[](19_Funci%C3%B3n%20serverless.md)

1. Contrato HTTP: verbo, query o JSON, status y lista de `codigo`.
2. `*Request` en `com.tdp.core.model` y parser con asignaciones explícitas.
3. `@Bean` `Function<Request, Response>` en el core. Las invariantes solo aquí.
4. `*Response` y `*Json` en el core.
5. Azure: `@FunctionName`, GET/POST, parser + bean + JSON.
6. AWS: `handleRequest` con el mismo contrato (evento API Gateway).
7. Tests espejo: reglas en el core; 200 y 400 en cada adapter.
8. Documenta las URLs de los puertos 7071 y 3000.

Señal de que el flujo se rompió:

- El core importa Azure Functions o `aws-lambda`
- El adapter valida dígitos, `ACTIVO` o los códigos `01` / `02`
- El response se arma con el evento HTTP crudo
- Un adapter tiene la regla y el otro no
- El parser rellena campos por reflexión o `Map`

---

## 8. Tests[](19_Funci%C3%B3n%20serverless.md)

JUnit 6. No levantan `func` ni el HTTP de AWS. Se lanzan desde la raíz:

```
```

```
```

| 1 | mvn test |
| --- | --- |

El log cierra con `BUILD SUCCESS`. `mvn package` ya ejecuta esos tests (Surefire) antes de armar el JAR. Mockito se carga como agente de la JVM en las pruebas (Java 25 desaconseja que un agente se cargue solo en tiempo de ejecución) y SpotBugs corre en el build.

| Módulo | Clase | Qué prueba |
| --- | --- | --- |
| `core` | `SpringCloudHttpFunctionTest` | `00` ACTIVO, `00` SUSPENDIDO, `01` sin documento o request nulo, `02` formato inválido, tipo por defecto `DNI` |
| `core` | `ConsultaClienteParserTest` | JSON gana sobre query, body plano, solo query, JSON inválido, campo desconocido ignorado, sin datos |
| `core` | `ConsultaClienteJsonTest` | JSON de éxito y de error, y que el contrato sea igual al de la versión anterior (orden y campos) |
| `adapter-azure` | `AzureAdapterTest` | HTTP 200 con query, HTTP 400 sin documento |
| `adapter-aws` | `AwsAdapterTest` | 200 con JSON, 400 sin documento, 200 por query |

Un solo módulo (`-am` también corre el `core` si el adapter lo necesita):

```
```

```
```

| 1 2 3 | mvn -pl :core test mvn -pl :adapter-azure -am test mvn -pl :adapter-aws -am test |
| --- | --- |

---

## 9. Checkstyle / estilo[](19_Funci%C3%B3n%20serverless.md)

- Google Java Style, línea ≤ 120
- Javadoc en métodos `public` (se permite omitir `@param` / `@return`; `@Override` y `@Test` no lo exigen)
- Paquetes `com.tdp.*`. GroupId `com.tdp.afn`
- Autor: Integratel del Peru (no Telefonica)
- Comentarios y strings de código: español sin tildes. El Markdown de este lineamiento y del README sí lleva tildes
- Checkstyle y `mvn test` en verde antes de dar por cerrado un cambio

---

## 10. Build y arranque local[](19_Funci%C3%B3n%20serverless.md)

Primero Azure (`7071`), después AWS (`3000`). El mismo adapter y core que usaría el pipeline (Azure) o el JAR de Lambda. Si `mvn` no está en el PATH, el zip de Apache 3.9.11 va en `%USERPROFILE%\Tools\apache-maven-3.9.11\bin`. El detalle de PATH y de `func` está en el README del repo.

### Azure Functions[](19_Funci%C3%B3n%20serverless.md)

El plugin `azure-functions` solo está en el módulo azure. Desde la raíz Maven no resuelve el prefijo.

**1. Empaquetar** desde la raíz:

```
```

```
```

| 1 | mvn -pl :adapter-azure -am package |
| --- | --- |

**2. Arrancar** dentro del módulo:

```
```

```
```

| 1 2 | cd src\main\java\com\tdp\adapter\azure mvn azure-functions:run |
| --- | --- |

El host queda listo cuando imprime:

```
```

```
```

| 1 | ConsultaCliente: [GET,POST] http://localhost:7071/api/ConsultaCliente |
| --- | --- |

Si ya empaquetaste, también vale `func start` desde la raíz, dentro de `target\azure-functions\FN-genesis-demo`.

**3. Probar:**

```
```

```
```

| 1 | curl "http://localhost:7071/api/ConsultaCliente?tipoDocumento=DNI&numeroDocumento=12345678" |
| --- | --- |

### AWS Lambda[](19_Funci%C3%B3n%20serverless.md)

`SpringAwsAdapter.handleRequest` es el handler de Lambda. En local no corre el runtime de AWS.

**1. Empaquetar** desde la raíz:

```
```

```
```

| 1 | mvn -pl :adapter-aws -am package |
| --- | --- |

**2. Arrancar.** El `cd` y el `java` van en líneas distintas:

```
```

```
```

| 1 2 | cd src\main\java\com\tdp\adapter\aws java -cp target\adapter-aws-0.1.0-SNAPSHOT.jar com.tdp.adapter.aws.LocalAwsHttpServer |
| --- | --- |

El host queda listo cuando imprime:

```
```

```
```

| 1 | AWS adapter local: http://localhost:3000/api/ConsultaCliente |
| --- | --- |

No uses `mvn exec:java` dentro de `adapter-aws` después de un `package` suelto. Maven busca `com.tdp.afn:core:0.1.0-SNAPSHOT` en Artifactory y falla si ese SNAPSHOT no está publicado. El `package` desde la raíz sí ve el `core` porque van juntos en el reactor. Si quieres Maven:

```
```

```
```

| 1 2 3 | mvn -pl :adapter-aws -am install cd src\main\java\com\tdp\adapter\aws mvn exec:java |
| --- | --- |

Ese `install` deja el `core` en el `.m2` local. El arranque directo sigue siendo el `java -cp`.

---

## 11. Despliegue[](19_Funci%C3%B3n%20serverless.md)

No se publica a mano en Azure ni en AWS. Quien no tenga acceso a la nube prueba en local el mismo adapter.

`cfg/devops.properties`:

| Ambiente | Flujo | Publish (Azure activo / AWS comentado) | Delivery (Azure activo / AWS comentado) | Rollback |
| --- | --- | --- | --- | --- |
| dev | build, unittest, scan, publish, delivery | `maven_azure_function` / `maven_aws_lambda` | `azure_flex_function` / `aws_lambda` | — |
| cert | build, unittest, scan, publish, delivery | `maven_azure_function` / `maven_aws_lambda` | `azure_flex_function` / `aws_lambda` | — |
| prod | publish, delivery, rollback | `maven_promote` | `azure_flex_function` / `aws_lambda` | `rollbackazf` / `rollbackaws` |

Build: `clean package -DskipTests=true`. Unit test: `test`. Scan: Sonar con `cfg/sonar.properties`.

**Cambiar a AWS** (en los tres ambientes): comentar las líneas de Azure (`maven_azure_function`, `azure_flex_function`, `rollbackazf`) y descomentar las de AWS (`maven_aws_lambda`, `aws_lambda`, `rollbackaws`).

La Function App (Flex Consumption) o la Lambda de destino debe tener el runtime **Java 25**; con un runtime Java 21 la función no carga, porque el código está compilado para Java 25. El runtime lo configura Plataforma, no este repositorio.

---

## 12. Guías para agentes y editores (skills del repo)[](19_Funci%C3%B3n%20serverless.md)

La maqueta incluye documentación portable. No vive en `.cursor`. Cualquier asistente (Cursor, VS Code, Claude, Copilot, Windsurf) debe leerla antes de tocar Java, `pom.xml` o el README.

| Archivo | Rol |
| --- | --- |
| `AGENTS.md` (raíz) | Puerta de entrada |
| `skills/genesis-http-function/SKILL.md` | Arquitectura, flujo y convenciones (incluye usar Jackson 3, `tools.jackson`) |
| `skills/genesis-http-function/examples.md` | POST, GET, errores y receta de acople nuevo |
| `skills/genesis-http-function/layout.md` | Rutas Maven, Azure 7071, AWS 3000 |
| `README.md` | Manual para personas (mismo contenido, con PATH y curls) |

### Cómo acceder[](19_Funci%C3%B3n%20serverless.md)

1. Abre el repo `cli-genesis-serverless`.
2. Lee `AGENTS.md` en la raíz.
3. Sigue los enlaces a `skills/genesis-http-function/`.
4. Pasa esa ruta al agente antes de crear o cambiar un acople.
