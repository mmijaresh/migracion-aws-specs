---
title: "BUENAS PRACTICAS PRUEBAS UNITARIAS"
module: "FrontEnd"
source_html: "08.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# BUENAS PRACTICAS PRUEBAS UNITARIAS[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

En el presente documento se describe el las buenas practicas en el desarrollo de las pruebas unitarias.

## CONTROL DE VERSIONES DEL DOCUMENTO[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 28/09/2022 | Versión inicial | Samuel Ospina |
| 1.1 | 28/09/2022 | Ajustes | Fabio Colan |

## 1. Resumen Ejecutivo[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

En el presente documento se describen las diferentes prácticas recomendadas para realizar pruebas unitarias para cada uno de los componentes de nuestra arquitectura. 

## 2. Propósito[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

El propósito de este documento es recopilar los procedimientos para hacer pruebas unitarias en  FrontEnd en Angular o Ionic. Este documento esta dirigido a los arquitectos, desarrolladores, líderes y demás personal técnico que requiera realizar diseños y construcción de soluciones sobre esta plataforma.  

## 3. Pruebas Unitarias[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Para desarrollar buenas aplicaciones en Angular o Ionic debemos conocer cómo realizar Pruebas Unitarias con el propósito de evitar que este se pueda romper en el momento de agregar mejoras o más funcionalidad a nuestros componentes y de esta manera romper algo que ya estaba funcionando correctamente. 

Hacer pruebas Ahora Tiempo, al evitar que nuevos bugs puedan salir manteniéndolos controlados con una prueba, y como ya sabemos si se invierte casi el mismo tiempo de hacer un componente y hacer una prueba, pero más costoso seria buscar el Bug. 

Las pruebas Formalizan la documentación de nuestra aplicación, a través de su lectura un programador puede entender el funcionamiento correcto que debería tener un componente para hacer mejoras o agregar nuevos requerimientos. 

Las pruebas aseguran que el código implemente el requerimiento, mostré a los desarrolladores los escenarios de éxitos y escenarios de fallas. El cual permite asegurar que la aplicación función después de los cambios. 

### 3.1. Karma[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Para mantener la calidad del código es importante utilizar un IDE que en tiempo de desarrollo nos muestran los errores a medida que se codifique una muestra de este tipo de herramienta es el Visual estudio Code. 

También se debe instalar algunas librerías como TS-Lint que permite activar un conjunto de reglas que verifican la calidad del Código, es bastante útil a la hora de desarrollar de esta manera nos anticipamos que a la hora de compilación no tengamos ningún tipo de error. 

### 3.2. Jamin[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Una buena webApp o hibridad es importante que su comprimido pese lo menos posible debido a que la carga desde los navegadores puede Lineamientos para el Estilo de Código  

En la actualidad existe diferentes estilos de códigos para Angular  cada uno con sus particularidades y entre de ellos se destaca el estilo propuesto por Angular la cual se puede encontrar en el siguiente enlace:[https://angular.io/guide/styleguide#angular-coding-style-guide](https://angular.io/guide/styleguide#angular-coding-style-guide).

## 4. Prueba de Componentes de Arquitectura Digital[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Este documento tiene la intención de identificar los componentes importantes que son los que representan la lógica de negocio que en este caso serían los Http Services, UsesCases Services, Preseneters Services y Componentes. 

### 4.1. Http Services[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

En esta sesión tenemos como objetivo hacer las pruebas unitarias de un servicio que hace peticiones http que consiste en hacer los mock a cada una de las llamadas de respuestas satisfactorias representado por los errores (200-299), errores de clientes (400-499) y errores del servidor (500-599). 

Ahora tomemos los siguientes servicios y hablemos de su estructura:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen1.png)

Este código tiene 04 características que son las que le debemos hacer pruebas:
* Los Headers, (línea 13).
* El contrato de entrada, representado por el payload (Linea 9).
* El contrato de salida, representado por la Interfaz ProductOutDTO (Linea 22)
* La URL, que representa la llamada del api (Linea 22)

Ahora a continuación iniciamos con la estructura básica para hacer las pruebas unitarias que consiste en configurar el módulo de pruebas Importando el ***HttpClientTestingModule***, y el servicio al el cual se le van a hacer pruebas que en este caso es ***GetProductQueryApiService***.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen2.png)

Nuestro primer paso ser hacer el Test de las Cabeceras, y se realiza de la siguiente forma:
* Se crea un Objeto HttpHraders que indica las cabeceras para hacer el Request. (ln. 2).
* Luego se ejecuta el método del servicio que hacer la petición del Reques. (ln 12).
* Se crea la variable req que es una llamada mock del objeto *HttpTestingController*. (ln 13).
* Luego se pasa a realizar los expect para comprobar que se envían los headers respectivos y no sufren ninguna modificación.  (ln 14-18).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen3.png)

Como segundo paso vamos a realizar el test de la llamada Satisfactoria, el cual consiste en lo siguiente:
* Realizar la llamada a través del Métodos que se quiere probar ***getProduts()***, haciendo la respectiva suscripción, esta suscripción solo se va a ejecutar cuando el método req.flush(*GET_PRODUCT_RESPONSE*) sea llamado en la  (ln 23) pasando como respuesta mock el contrato ***GET_PRODUCT_RESPONSE*** que está en las líneas (ln 2-11).
* Dentro de la suscripción existen 02 expect para verificar que el contrato mock que se envía en el flush() es el mismo y  que se recibe sin ningún cambio en su información.
* Por último, se comprueba la URL sea la misma que se llama dentro del servicio (ln 21). Como también el Método de la llamada del servicio sea igual a un GET.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen4.png)

Como tercer paso vamos a realizar el test de la llamada de Erro, el cual consiste en lo siguiente:
* Definir en la llamada a GetProducts el observer con el manejo de error. (ln 17)
* Luego se valida la API que sea igual a la misma que se llama como también que sea el método Get. (ln 23 y 24)
* Ahora debemos hacer que el el método flush envie un response de error 400. (ln 27 y 30)
* Y por último se valida a través de los expects que error, el status y el statusText son los mismo que responden al recibir un mensaje de error.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen5.png)

### 4.2. Pruebas a UseCases Services[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Estos tipos de servicios tiene las características de unir las llamadas Http con el servicios presenters, con el objetivo de preparar la información para será consumida por el presenter.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen6.png)

Ahora haremos las pruebas del UsesCases para verificar que la data entregada por servicios Http sea transformada y entregue el resultado esperado.

Ahora a continuación iniciamos con la estructura básica para hacer las pruebas unitarias que consiste en configurar el módulo de pruebas Importando el **HttpClientTestingModule**, y el servicio al el cual se le van a hacer pruebas que en este caso es **GetProductQueryApiService** y también añadiremos el servicio **ProductCardListUsesCases** cuyo valor es el mock del servicio a probar. (ln 18)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen7.png)

Ahora procederemos hacer la prueba de este servicio concerniente a sus responsabilidad, y se demostrara a continuacion:
* Los primero es llamar al método ***getProducCardList*** del servicio Mock el cual retornara un arreglo, en este caso no se usa un método flush por que no es un servicio http que se prueba.
* Dentro de la llamada solo validamos con un expect el caso satisfactorio porque en el test del servicio ya se pruebas los casos de errores.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen8.png)

Con este test es suficiente para verificar y dar a entender que este servicio transforma la respuesta de un servicio http para ser entregada a una capa posterior.

### 4.3 Pruebas a los  Presenters[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Estos tipos de servicios tiene las características de unir las transformaciones de los casos de usos y prepararlos para ser enviados a la interfaz de usuario. Además también son los encargados de tener la lógica de presentación de los componentes ya sean formularios, listas y demás componentes para mostrar y capturan información.
En el presenter que se muestra a continuación se puede observar el método **getProductCardList** al cual le estaremos haciendo la prueba para saber si retorna la información de manera adecuada.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen9.png)

Se procederá a realizar el test de este presenter de la siguiente forma, primero configuremos el módulo de la prueba de la siguiente forma:
* Se hace el Import del ***HttpClienTestingModule*** y también se inyecta el servicio ***ProductCardListPresenterService*** cuyo valor contiene un servicio fake con un método que retorna la lista de productos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen10.png)

La primera prueba es revisar que el método retorne la lista sin ningún cambio en la lista como se demuestra a continuación:
* Se hace la llamada del método ***getProductCardList()*** el cual retorna la lista de productos y se hace un expect en donde se verifica que después de la ejecución del método se obtengan la información deseada.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen11.png)

Este tipo de servicios son más fácil de probar debido a que la complejidad es baja.

### 4.4 Pruebas de los Components[](08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)

Según los lineamientos de Arquitectura Digital los componentes para mostrar y capturar datos deben estar asociados a un presenter porque son estos que administran su lógica. Esto permite que los componentes sean más fáciles de probar.
Las pruebas a los componentes se realizan para saber si al ocurrir un cierto evento conjunto de elementos que existen en DOM se modifican de forma satisfactoria y luego de hacer el test se válida para asegurar que el comportamiento del componente sea correcto.

Entonces para el siguiente componente vamos a desarrollar su Test.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen12.png)

Y su código html es:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen13.png)

La definición básica del módulo de prueba para componentes es la siguiente:
* En un beforeEach que representa una instrucción de código que se va a ejecutar cada prueba, se inserta el componente a nivel de declarations. (ln 5)
* * Luego se procesa a inyectar el servicio de **ProducCardListPresenterService** con el valor de un fake service.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen14.png)

EL fake service presenter tiene esta forma con sus variables y métodos para interactuar en conjunto con el componente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen15.png)

Una vez que tenemos la configuración inicial procedemos a realizar nuestra primera prueba que consiste en validar que una vez llamado el servicio fakeServicePresenter modifique el DOM insertando la lista de elementos, y eso se hace de la siguiente forma:
* Primera se llama el evento que llena la lista. (ln 2)
* Luego se asigna la lista al presenter las lista debido a que este que este valor es el que esta bindeado a este componente.
* Importante llamar a ***detectChanges()*** porque es este el que reconstruye el componente con la data de los productos.
* Y por último se hace un expect para comprobar que se hayan creado en el DOM 02 elementos con la clase ***.item—row***. (ln 9).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen16.png)

Lista de Productos:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen17.png)
