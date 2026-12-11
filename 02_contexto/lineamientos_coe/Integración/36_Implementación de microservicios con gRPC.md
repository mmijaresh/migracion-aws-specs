---
title: "Implementación de microservicios con gRPC"
module: "Integración"
source_html: "36.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Implementación de microservicios con gRPC[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

gRPC es una implementación de llamadas a procedimiento remoto (RPC) diseñado originalmente por Google, de ahí su nombre: g (Google) + RPC. Se emplea en comunicaciones cliente-servidor distribuidas por su eficiencia gracias a la ingeniería de procesos basada en RPC. Este mecanismo permite la comunicación de una forma tan sencilla como si se tratara de una comunicación local entre procesos de una misma máquina.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/05/2022 | Versión inicial | Byan Julca |

## 2. Introducción[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

En la presente documentación se planteará un ejemplo completo que sirva como base para entender los diferentes tipos de streaming con gRPC, cómo implementarlos en Java con Springboot y probarlos con Postman como Cliente gRPC.

## 3. Tipos de Streaming con gRPC[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

De forma muy simplificada gRPC se basa en HTTP/2 y gracias a ello soporta la multiplexación, es decir, es posible enviar información en Streaming de diferentes formas:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_I.jpg)

- Unaria (1:1): el cliente envía una única solicitud y el servidor devuelve una única respuesta.
- Streaming del servidor (1:N): el cliente envía una única solicitud y el servidor puede retornar múltiples respuestas, es decir, un flujo de respuesta.
- Streaming del cliente (N:1): donde el cliente envía múltiples peticiones y el servidor devuelve una única respuesta.
- Streaming bidireccional (N:M): en la que tanto el cliente como el servidor envían mensajes entre sí de forma simultánea, es decir, sin esperar respuesta del otro lado.

#### 3.1. Ejemplos del Streaming de datos[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

A continuación vamos a ejemplificar los diferentes tipos de streaming data con gRPC mediante los siguientes ejemplos de un e-commerce muy sencillo:

Unaria (1:1) a través de un servicio que retorna un producto por su identificador.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_II.jpg)

Streaming de servicios (1:N) con un servicio que retorna un stream de productos por nombre del artículo.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_III.jpg)

Streaming del cliente (N:1) a través de un servicio que genera un pedido a través de un stream de productos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_IV.jpg)

Streaming bidireccional (N:M) implementando un servicio que actualiza el stock de un producto.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_V.jpg)

## 4. Caso Práctico[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

Los pasos que vamos a seguir para su construcción son los siguientes:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_VI.jpg)

**1. Definición de los servicios (protobuf):**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_VII.jpg)

El primer paso de la construcción de nuestros servicios es la definición del archivo descriptor siguiendo el formato [Protocol Buffers](https://developers.google.com/protocol-buffers/). Este archivo contiene tanto las operaciones disponibles como las estructuras de datos. En las estructuras de datos se establecen los nombres y tipos de campos y componentes los mensajes que se envían y se reciben en las llamadas a función remotas.

En nuestro ejemplo indicamos los 4 servicios que hablamos anteriormente y la estructura de los mensajes. Es importante destacar que en dicha definición aparece la palabra stream del lado cliente o servidor del que queremos hacer la multiplexación.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 | syntax = "proto3";  package store;  import "google/type/date.proto";  option java_multiple_files = true; option java_package = "com.tdp.grpc.streaming"; option java_outer_classname = "StorProviderProto"; option objc_class_prefix = "RTG";  service StoreProvider {    rpc unaryStreamingGetProductById(ProductById) returns (Product);    rpc serverSideStreamingGetProductsByName(ProductsByName) returns (stream Product) {}    rpc clientSideStreamingCreateOrder(stream Product) returns (Order) {}    rpc bidirectionalStreamingUpdateStock(stream Stock) returns (stream StockByProduct) {}  }  message ProductById {    string product_id = 1; }  message ProductsByName {    string product_name = 1; }  message Product {    string product_id = 1;    string product_name = 2;    string product_description = 3;    double product_price = 4; }  message Order {    string order_id = 1;    google.type.Date order_date = 2;    string order_status = 3;    int32 items_number = 4;    double total_amount = 5; }  message Stock {    string product_id = 1;    string stock_operation = 2;    int32 items_number = 3; }  message StockByProduct {    string product_id = 1;    string product_name = 2;    string product_description = 3;    double product_price = 4;    int32 items_number = 5; } |
| --- | --- |

**2. Compilación y generación del código (grpc-maven-plugin):**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_VIII.jpg)

Una vez escrita la definición del servicio hay que generar las clases que sirven como base para realizar la implementación, gRPC ofrece un plugin para maven sin necesidad de instalar ninguna herramienta adicional en el sistema.

- Creamos nuestro arquetipo Backend en Spring Boot
- Añadimos las dependencias al pom.xml

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 | <dependency>            <groupId>io.grpc</groupId>            <artifactId>grpc-netty-shaded</artifactId>            <scope>runtime</scope>            <version>${io.grpc.version}</version>        </dependency>        <dependency>            <groupId>io.grpc</groupId>            <artifactId>grpc-protobuf</artifactId>            <version>${io.grpc.version}</version>        </dependency>        <dependency>            <groupId>io.grpc</groupId>            <artifactId>grpc-stub</artifactId>            <version>${io.grpc.version}</version>        </dependency>        <dependency>            <groupId>io.grpc</groupId>            <artifactId>grpc-testing</artifactId>            <version>${io.grpc.version}</version>            <scope>test</scope>        </dependency> |
| --- | --- |

- Copiamos los ficheros .proto a la ruta /src/main/proto.
- Por último, generamos las fuentes ejecutando mvn clean install. Esto nos creará los stubs y las funciones a utilizar por nuestro servicio en la carpeta target.

**3. Implementación de los servicios (java):**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_IX.jpg)

Una vez generados los artefactos, hay que realizar la implementación del servidor, donde vamos a crear la lógica de negocio de nuestro componente e-commerce.

- Por una parte, la creación del servidor gRPC que indica el puerto y servicios a levantar.
- Por otra parte, la implementación de nuestros servicios con la lógica necesaria.

Es importante entender que en dicha implementación se utilizan las clases generadas en el paso anterior y la utilización de los métodos:

- onNext() para concatenar mensajes en el stream correspondiente.
- onComplete() para terminar la llamada HTTP.

Por último, levantamos nuestro servidor ejecutando:

`mvn exec:java -Dexec.mainClass=com.paradigma.grpc.streaming.StoreServer`

## 4. Probando servicios con Postman[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_X.jpg)

En este caso, en lugar de implementar un cliente que invoque a nuestros servicios vamos a hacer uso de Postman el cual  soporta gRPC y tiene previsto mejorar sus funcionalidades en las siguientes versiones.

Si importamos en postman nuestro fichero .proto siguiendo el ejemplo podemos probar nuestros servicios:

*** Unaria (1:1)**

A través de un servicio que retorna un producto por su identificador. En este caso se envía un mensaje con el identificador de producto y se retorna un único mensaje con el producto, no hay streaming.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XI.png)

***  Streaming del servidor (1:N)**

En este ejemplo se busca un producto por su nombre y se retorna una única petición HTTP con 5 mensajes, esto lo determina la lógica de negocio que hemos implementado en nuestro servidor gRPC.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XII.png)

*** Streaming del cliente (N:1)**

A través de un servicio que genera un pedido a partir de un stream de productos. Para hacerlo en este caso desde Postman se inicia la petición HTTP a través del botón invoke:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XIII.png)

Una vez iniciada la comunicación, se van incluyendo los mensajes de cada producto con el botón send, es análogo a lo que por nuestra parte en el servidor hacíamos con el método java onNext().

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XIV.png)

Se envían la cantidad de productos que queramos enviando cada uno con el botón next y se termina de enviar la petición HTTP con el botón End Streaming, es análogo a lo que hacíamos en nuestro código del servidor con el método onComplete().

Siguiendo la lógica de negocio de nuestro servidor, se retorna un único mensaje con el importe total de los productos que se han enviado en los N mensajes de entrada, el total de artículos y la fecha.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XV.png)

*** Streaming bidireccional (N:M)**

Implementando un servicio que actualiza el stock de un producto. En nuestra implementación por cada mensaje de streaming de entrada se retorna un mensaje en el streaming de salida con el stock actualizado de un producto.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XVI.png)

## 5. URL Repositorio de ejemplo:[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

[URL Repositorio Bitbucket Implementación gRPC Base](https://bitbucket.org/telefonica-peru/ms-genesis-mavenbase-grpc/src/master/)

## 6. Conclusiones[](36_Implementaci%C3%B3n%20de%20microservicios%20con%20gRPC.md)

En el presente Lineamiento de ejemplo hemos visto cómo implementar servicios de streaming en gRPC a través de ejemplos de forma comprensible.

El streaming es una potente característica que permite a clientes y servidores comunicarse enviando múltiples mensajes a través de una única conexión. Además, los mensajes se reciben en el mismo orden en que fueron enviados, pero cualquiera de las partes puede leer o escribir los mensajes en el orden que desee.
