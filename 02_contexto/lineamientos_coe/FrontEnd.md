# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Lineamientos > Buenas practicas pruebas unitarias
**Ruta original:** `Lineamientos/Buenas practicas pruebas unitarias.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/unit-test/

# BUENAS PRACTICAS PRUEBAS UNITARIAS

En el presente documento se describe el las buenas practicas en el desarrollo de las pruebas unitarias. 

## CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 28/09/2022 | Versión inicial | Samuel Ospina |
| 1.1 | 28/09/2022 | Ajustes | Fabio Colan |

## 1. Resumen Ejecutivo

En el presente documento se describen las diferentes prácticas recomendadas para realizar pruebas unitarias para cada uno de los componentes de nuestra arquitectura. 

## 2. Propósito

El propósito de este documento es recopilar los procedimientos para hacer pruebas unitarias en  FrontEnd en Angular o Ionic. Este documento esta dirigido a los arquitectos, desarrolladores, líderes y demás personal técnico que requiera realizar diseños y construcción de soluciones sobre esta plataforma.  

## 3. Pruebas Unitarias

Para desarrollar buenas aplicaciones en Angular o Ionic debemos conocer cómo realizar Pruebas Unitarias con el propósito de evitar que este se pueda romper en el momento de agregar mejoras o más funcionalidad a nuestros componentes y de esta manera romper algo que ya estaba funcionando correctamente. 

Hacer pruebas Ahora Tiempo, al evitar que nuevos bugs puedan salir manteniéndolos controlados con una prueba, y como ya sabemos si se invierte casi el mismo tiempo de hacer un componente y hacer una prueba, pero más costoso seria buscar el Bug. 

Las pruebas Formalizan la documentación de nuestra aplicación, a través de su lectura un programador puede entender el funcionamiento correcto que debería tener un componente para hacer mejoras o agregar nuevos requerimientos. 

Las pruebas aseguran que el código implemente el requerimiento, mostré a los desarrolladores los escenarios de éxitos y escenarios de fallas. El cual permite asegurar que la aplicación función después de los cambios. 

### 3.1. Karma

Para mantener la calidad del código es importante utilizar un IDE que en tiempo de desarrollo nos muestran los errores a medida que se codifique una muestra de este tipo de herramienta es el Visual estudio Code. 

También se debe instalar algunas librerías como TS-Lint que permite activar un conjunto de reglas que verifican la calidad del Código, es bastante útil a la hora de desarrollar de esta manera nos anticipamos que a la hora de compilación no tengamos ningún tipo de error. 

### 3.2. Jamin

Una buena webApp o hibridad es importante que su comprimido pese lo menos posible debido a que la carga desde los navegadores puede Lineamientos para el Estilo de Código  

En la actualidad existe diferentes estilos de códigos para Angular  cada uno con sus particularidades y entre de ellos se destaca el estilo propuesto por Angular la cual se puede encontrar en el siguiente enlace:[https://angular.io/guide/styleguide#angular-coding-style-guide](https://angular.io/guide/styleguide#angular-coding-style-guide). 

## 4. Prueba de Componentes de Arquitectura Digital

Este documento tiene la intención de identificar los componentes importantes que son los que representan la lógica de negocio que en este caso serían los Http Services, UsesCases Services, Preseneters Services y Componentes. 

### 4.1. Http Services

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

### 4.2. Pruebas a UseCases Services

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

### 4.3 Pruebas a los  Presenters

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

### 4.4 Pruebas de los Components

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
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/unit-test/Imagen17.png) [Previous
              
              
                Code Quality](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/codequality/) [Next
              
              
                Actido de adherencia frontend](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/)

---

# SECCION: Lineamientos > Actido de adherencia frontend
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 1. CONTROL DE VERSIONES DEL DOCUMENTO
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 2. Propósito
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 3. Activo de adherencia Frontend
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 3.1. Configuración
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > Azure Keyvault
**Ruta original:** `Lineamientos/Azure Keyvault.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/az-kv/

# AZURE KEY VAULT

En el presente documento se describirán los diferentes aspectos y lineamientos para tener en cuenta en el manejo de valores sensibles dentro de los repositorios código y uso de Azure Key Vault para manejar los valores sensibles. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 31/01/2024 | Documento Inicial | Fabio Colan |

## 2. PROPOSITO

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para el manejo de valores sensibles dentro de los repositorios código y uso de Azure Key Vault para manejar los valores sensibles. 

## 3. CONFIGURACIÓN EN LA APLICACIÓN

En la aplicación frontend angular o react se debe configurar lo siguiente archivos: 

### 3.1 Environments

Dentro del archivo environment según sea el ambiente (dev | cert | prod) agregamos una llave con el valor para cada ambiente de despliegue, considerar que el valor tiene que ser el mismo que el nombre del Azure Key Vault y debe tener la siguiente estructura KV-FRONTEND-{NOMBRE}
Recuerda tener la siguiente estructura de carpetas *src/enviroments/.** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/enviroment.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/enviroment-var.png) 

### 3.2 DevOps Properties

En el archivo cfg/devops.properties agregar el stage setsecrets según sea el ambiente (dev, cert, prod). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/devopspropeties.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/devopspropetiesstage.png) 

En el archivo cfg/devops.properties agregar el siguiente flag {ambiente}.stages.setsecrets.type=from_kv según sea el ambiente (dev, cert, prod). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/devopspropetiesflag.png) 

Esta configuración se ejecutará en tiempo de despliegue por Jenkins, el cual reemplazará la cadena 'KV-FRONTEND-{NOMBRE}' creada en los archivos environment en el paso anterior por el valor que se ha declarado en el Azure key Vault, esto antes de que se inicie el stage "build" del pipeline de despliegue de la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/pipelinesetsecret.png) 

## 4. CREACION DE SECRETOS CON AZURE KEY VAULT

Crear su variable dentro del baúl de Azure Key Valult en el ambiente que requieran de la siguiente manera KV-FRONTEND-{NOMBRE }y setear el valor del secreto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/keyvault.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/keyvaultsecret.png) 

## 5. REFERENCIA

[https://ad-tdp.azurewebsites.net/lineamientos/integracion/seguridad-en-arquitectura-serverless#6-1-referencias-a-key-vault-en-las-configuraciones-de-aplicaciones](https://ad-tdp.azurewebsites.net/lineamientos/integracion/seguridad-en-arquitectura-serverless#6-1-referencias-a-key-vault-en-las-configuraciones-de-aplicaciones) [Previous
              
              
                Actido de adherencia frontend](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/) [Next
              
              
                Update Angular 9v a v18](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/update-angular/)

---

# SECCION: Lineamientos > Update Angular 9v a v18
**Ruta original:** `Lineamientos/Update Angular 9v a v18.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/update-angular/

# Update Angular 9v a v18

En el presente documento se describe el funcionamiento de la migración del framework de Angual desdes su versión 9 hasta la 18. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/10/2020 | Documento inicial | Samuel Ospina |
| 1.1 | 01/10/2021 | Agregando cuado de compatibilidad | Fabio Colan |
| 1.2 | 14/01/2025 | Actualización de Angular 15 a la 18 | Fabio Colan |

## 2. Resumen Ejecutivo

En el presente documento se describen como actualizar las aplicaciones desarrolladas con Angular  una version inferior a un aversion superior. 

## 3. Propósito

El propósito de este documento es que las diferentes mesas de trabajo aprendan como actualiza angular a la ultima versión en este caso seria la versión 13.  En este caso iniciando desde una versión 8. 

## 4. Migración de 8 a 9

Para realizar la migración progresiva desde la versión 8 a la 9 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular 

### 4.1. Pre-Requisitos

- Node 10.13 o Superior. 
- Cambiar Renderer a Renderer2 
- Usar Importaciones dinámicas, cambiar: 

```
1
2
3
4
5
```

```
Const routes: Routes = [{
    path: 'lazy',_
    // The following string syntax for loadChildren is deprecated_
    loadChildren: './lazy/lazy.module#LazyModule',_
  }];

```
|  |  |

Por: 

```
1
2
3
4
5
```

```
const routes: Routes = [{
    path: 'lazy',
    // The new import() syntax 
    loadChildren: () => import('./lazy/lazy.module').then(m => m.LazyModule) 
  }];

```
|  |  |

- Eliminar del angular.json es5BrowserSupport y en el tsconfig.json cambiar target a es2015. 

### 4.2. Iniciando la Actualización

- Aplicar el siguiente comando: `cmd /C "set "NG_DISABLE_VERSION_CHECK=1" && npx @angular/cli@8 update @angular/cli@8 @angular/core@8"` 
- Luego ejecutar el siguiente comando: `cmd /C "set "NG_DISABLE_VERSION_CHECK=1" && npx @angular/cli@9 update @angular/cli@9 @angular/core@9"` 

- Ya tienes instalado *TypeScript 3.8*, en donde el compilador va a verificar mas cosas por el cual te invitamos a revisar el uso de la versión [TypeScript 3.7](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-7.html) a la [TypeScript 3.8](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-8.html). 

- Si tu proyecto depende de librerías especificas de Angular, puedes entrar a este link y verificar como migrarlas; [https://v9.angular.io/guide/updating-to-version-9](https://v9.angular.io/guide/updating-to-version-9) 

- Si utilizar ngForm debes cambiarlo por **ng-form**. 

### 4.3. Después de la actualización

- Angular 9 introduce **$localize()** para utilizarlo utilizar `ng add @angular/localize` 

- Para Pruebas Unitarias utilizar TestBed.get por TestBed.inject 

| | |
|Ver.| Link|
|Migración 9|[https://v9.angular.io/guide/updating-to-version-9](https://v9.angular.io/guide/updating-to-version-9)| 

## 5. Migración de 9 a 10.

Para realizar la migración progresiva desde la versión 9 a la 10 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular 

### 5.1. Pre-Requisitos

- Node 12 o Superior. 
- Si se utiliza entryComponents se deben remover de los Módulos al igual que **ANALYZE_FOR_ENTRY_COMPONENTS**. 

### 5.2. Iniciando la Actualización

- Aplicar el siguiente comando: `npx @angular/cli@10 update @angular/core@10 @angular/cli@10` 
- Cambiar el nombre del archivo **.browserslistrc** por **.browserslist**. 
- Ahora tenemos actualizado TypeScript de la Version3.8 a [TypeScript 3.9](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-9.html). 
- En los Angular Form no se utiliza mas la escucha de eventos para los tipos Number por el cual se debe aplicar [input events](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/input_event). 
- Para las validaciones en los formularios con minLength y maxLength se utilizara length  en los controles del formulario. 

### 5.3. Después de la actualización

No existen consideraciones después de la actualización 

## 6. Migración de 10 a 11

Para realizar la migración progresiva desde la versión 10 a la 11 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular 

### 6.1. Pre-Requisitos

- Node 12 o Superior. 

### 6.2. Iniciando la Actualización

- Corre este comando: `ng update @angular/core@11 @angular/cli@11` 
- Utiliza la version [TypeScript 4.0](https://devblogs.microsoft.com/typescript/announcing-typescript-4-0). 
- Los soporte para  IE9, IE10, y IE en mobile  se ha removido. 
- En la encapsulación de componentes **ViewEncapsulation** Native fue removido. 
- La directivas **@angular/forms** ya no retorna any[] para los validators y asyncValidators, para el cual si se utilizan se debe colocar los types adecuados. 
- **@angular/platform-webworker** y **@angular/platform-webworker-dynamic** se deprecaron en la **version 8** 
- Si utilizas en FormControl los async validators en tiempo de inicializavion de los FormControl, FormGroup y FormArray, el estado previo ya no se emite al completar el validador. 

### 6.3. Después de la actualización

No existes consideraciones después de la actualización 

## 7. Migración de 11 a 12

Para realizar la migración progresiva desde la versión 11 a la 12 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular 

### 7.1. Pre-Requisitos

- Node 12 o Superior. 

### 7.2. Iniciando la Actualización

- Corre este comando: `ng update @angular/core@12 @angular/cli@12` 
- Utiliza la version  [TypeScript 4.2](https://devblogs.microsoft.com/typescript/announcing-typescript-4-2). 
- El soporte a IE11 ha sido descontinuado. Ver mas detalles aqui [RFC for IE11 removal](https://github.com/angular/angular/issues/41840). 
- Para hacer builds para producción utilizar el siguiente comando `ng update @angular/cli@12 --migrate-only production-by-default` 
- Si utilizas min y max en `` ya no dispararan lógica de validacion 

### 7.3. Después de la actualización

No existes consideraciones después de la actualización 

## 8. Migración de 12 a 13

Para realizar la migración progresiva desde la versión 12 a la 13 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 8.1. Pre-Requisitos

- Node 12.20 o Superior. 

### 8.2. Iniciando la Actualización

- Corre este comando: `ng update @angular/core@13 @angular/cli@13` 
- Actualizar a TypeScript 4.4. 
- Se puede desactivar la navegación con routerLink pasando el valorundefined y  null. 
- Ya no es necesario utilizar rutas *lazy-loading* seteando **loadChildren**, se debe utiliza sentencias Dynamic ESM import. 

### 8.3. Después de la actualización

No existes consideraciones después de la actualización 

## 9. Migración de 13 a 14

Para realizar la migración progresiva desde la versión 13 a la 14 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 9.1. Pre-Requisitos

- Nodejs 14.15 o superior. 
- TypeScript 4.6 

### 9.2. Iniciando la Actualización

- Corre este comando: `ng update @angular/core@14 @angular/cli@14` 
- Actualizar a [TypeScript 4.6](https://devblogs.microsoft.com/typescript/announcing-typescript-4-6). 
- Retirar  **aotSummaries** de **TestBed** ya que Angular ya no los necesita en *Ivy*. 

### 9.3. Después de la actualización

No existes consideraciones después de la actualización. 

## 10. Migración de 14 a 15

Para realizar la migración progresiva desde la versión 14 a la 15 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 10.1. Pre-Requisitos

- Nodejs 14.20 o superior. 
- TypeScript 4.8 o superior. 

### 10.2. Iniciando la Actualización

- Actualizar a [TypeScript 4.8](https://devblogs.microsoft.com/typescript/announcing-typescript-4-8). 
- Corre este comando: `ng update @angular/core@15 @angular/cli@15` 
- En el archivo **tsconfig.json** de su aplicación, elimine **enableIvy**. En v15, Ivy es el único motor de renderizado, por lo que no se requiere **enableIvy**. 

### 10.3. Después de la actualización

Después de actualizar su aplicación a v15, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización. 

## 11. Migración de 15 a 16

Para realizar la migración progresiva desde la versión 15 a la 16 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 11.1. Pre-Requisitos

- Nodejs 16 o superior. 
- TypeScript 4.9.3 o superior. 

### 11.2. Iniciando la Actualización

- Actualizar a [TypeScript 4.9](https://devblogs.microsoft.com/typescript/announcing-typescript-4-9). 
- Corre este comando: `ng update @angular/core@16 @angular/cli@16` 

### 11.3. Después de la actualización

Después de actualizar su aplicación a v16, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización. 

## 12. Migración de 16 a 17

Para realizar la migración progresiva desde la versión 16 a la 17 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 12.1. Pre-Requisitos

- Nodejs 18 o superior. 
- TypeScript 5.2 o superior. 

### 12.2. Iniciando la Actualización

- Actualizar a [TypeScript 5.2](https://devblogs.microsoft.com/typescript/announcing-typescript-5-2). 
- Corre este comando: `ng update @angular/core@17 @angular/cli@17` 
- Angular ahora elimina automáticamente los estilos de los componentes destruidos, Para manternerlo cambiar el valor de la propiedad **REMOVE_STYLES_ON_COMPONENT_DESTROY** a **false**. 
- Si deseas que las rutas secundarias de las rutas **loadComponent** hereden datos de su padre, especifica el **paramsInheritanceStrategy** como **always**, ahora se establece en **emptyOnly**. 

### 12.3. Después de la actualización

Después de actualizar su aplicación a v16, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización. 

## 13. Migración de 17 a 18

Para realizar la migración progresiva desde la versión 17 a la 18 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 13.1. Pre-Requisitos

- Nodejs 18 o superior. 
- TypeScript 5.4 o superior. 

### 13.2. Iniciando la Actualización

- Actualizar a [TypeScript 5.4](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4). 
- Corre este comando: `ng update @angular/core@18 @angular/cli@18` 

### 13.3. Después de la actualización

Después de actualizar su aplicación a v16, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización. 

## 14. Cuadro de compatibilidad

**** **** **** **** **** | Angular | Nodejs | TypeScript | RxJS | Soporte |
| --- | --- | --- | --- | --- |
| 18.1.x \|\| 18.2.x | ^18.19.1 \|\| ^20.11.1 \|\| ^22.0.0 | >=5.4.0 <5.6.0 | ^6.5.3 \|\| ^7.4.0 | 19/11/2025 |
| 18.0.x | ^18.19.1 \|\| ^20.11.1 \|\| ^22.0.0 | >=5.4.0 <5.5.0 | ^6.5.3 \|\| ^7.4.0 | 19/11/2025 |
| 17.3.x | ^18.13.0 \|\| ^20.9.0 | >=5.2.0 <5.5.0 | ^6.5.3 \|\| ^7.4.0 | 15/05/2025 |
| 17.1.x \|\| 17.2.x | ^18.13.0 \|\| ^20.9.0 | >=5.2.0 <5.4.0 | ^6.5.3 \|\| ^7.4.0 | 15/05/2025 |
| 17.0.x | ^18.13.0 \|\| ^20.9.0 | >=5.2.0 <5.3.0 | ^6.5.3 \|\| ^7.4.0 | 15/05/2025 |
| 16.1.x \|\| 16.2.x | ^16.14.0 \|\| ^18.10.0 | >=4.9.3 <5.2.0 | ^6.5.3 \|\| ^7.4.0 | 11/11/2024 |
| 16.0.x | ^16.14.0 \|\| ^18.10.0 | >=4.9.3 <5.1.0 | ^6.5.3 \|\| ^7.4.0 | 11/11/2024 |
| 15.1.x \|\| 15.2.x | ^14.20.0 \|\| ^16.13.0 \|\| ^18.10.0 | >=4.8.2 <5.0.0 | ^6.5.3 \|\| ^7.4.0 | 18/05/2024 |
| 15.0.x | ^14.20.0 \|\| ^16.13.0 \|\| ^18.10.0 | ~4.8.2 | ^6.5.3 \|\| ^7.4.0 | 18/05/2024 |
| 14.2.x \|\| 14.3.x | ^14.15.0 \|\| ^16.10.0 | >=4.6.2 <4.9.0 | ^6.5.3 \|\| ^7.4.0 | 18/11/2023 |
| 14.0.x \|\| 14.1.x | ^14.15.0 \|\| ^16.10.0 | >=4.6.2 <4.8.0 | ^6.5.3 \|\| ^7.4.0 | 18/11/2023 |
| 13.3.x \|\| 13.4.x | ^12.20.0 \|\| ^14.15.0 \|\| ^16.10.0 | >=4.4.3 <4.7.0 | ^6.5.3 \|\| ^7.4.0 | 04/05/2023 |
| 13.1.x \|\| 13.2.x | ^12.20.0 \|\| ^14.15.0 \|\| ^16.10.0 | >=4.4.3 <4.6.0 | ^6.5.3 \|\| ^7.4.0 | 04/05/2023 |
| 13.0.x | ^12.20.0 \|\| ^14.15.0 \|\| ^16.10.0 | ~4.4.3 | ^6.5.3 \|\| ^7.4.0 | 04/05/2023 |
| 12.2.x | ^12.14.0 \|\| ^14.15.0 | >=4.2.3 <4.4.0 | ^6.5.3 \|\| ^7.0.0 | 12/11/2022 |
| 12.1.x | ^12.14.0 \|\| ^14.15.0 | >=4.2.3 <4.4.0 | ^6.5.3 | 12/11/2022 |
| 12.0.x | ^12.14.0 \|\| ^14.15.0 | ~4.2.3 | ^6.5.3 | 12/11/2022 |
| 11.2.x | ^10.13.0 \|\| ^12.11.0 | >=4.0.0 <4.2.0 | ^6.5.3 | 11/05/2022 |
| 11.1.x | ^10.13.0 \|\| ^12.11.0 | >=4.0.0 <4.2.0 | ^6.5.3 | 11/05/2022 |
| 11.0.x | ^10.13.0 \|\| ^12.11.0 | ~4.0.0 | ^6.5.3 | 11/05/2022 |
| 10.2.x | ^10.13.0 \|\| ^12.11.0 | >=3.9.0 <4.1.0 | ^6.5.3 | 24/12/2021 |
| 10.1.x | ^10.13.0 \|\| ^12.11.0 | >=3.9.0 <4.1.0 | ^6.5.3 | 24/12/2021 |
| 10.0.x | ^10.13.0 \|\| ^12.11.0 | ~3.9.0 | ^6.5.3 | 24/12/2021 |
| 9.1.x | ^10.13.0 \|\| ^12.11.0 | >=3.6.0 <3.9.0 | ^6.5.3 | 06/08/2021 |
| 9.0.x | ^10.13.0 \|\| ^12.11.0 | >=3.6.0 <3.8.0 | ^6.5.3 | 06/08/2021 |

Fuente: [Angular cuadro de versiones](https://angular.dev/reference/versions) 

Ref. : [https://gist.github.com/LayZeeDK/c822cc812f75bb07b7c55d07ba2719b3](https://gist.github.com/LayZeeDK/c822cc812f75bb07b7c55d07ba2719b3)

---

# SECCION: Lineamientos > Token Oauth 2.0
**Ruta original:** `Lineamientos/Token Oauth 2.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/token-oauth2.0/

# TOKEN OAUTH 2.0

En el presente documento se describe el flujo de la estrategia Oauth 2.0. 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/03/2020 | Diagrama del proceso | Joan Peramas |

# 2. DIAGRAMA

En el diagrama de proceso siguiente se describen las actividades involucradas en el flujo del token oauth 2.0 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/token-oauth2.0/oauth20.PNG) 

# 3. CONSIDERACIONES

El equipo de desarrollo debe considerar los siguientes lineamientos:
* Coordinar previamente con el equipo de Ingeniería la generación y actualización del Service Principal de tipo OAuth en Jenkins.
* El token semilla se genera y renueva automáticamente en cada ejecución del pipeline de despliegue de la aplicación web.
* El token semilla tiene un período de vigencia de un (1) año.
* En caso de que el Service Principal de tipo OAuth caduque, será necesario renovar el valor del token semilla.
* Cuando se requiera la renovación del token semilla, se deberá gestionar un PaP, solicitando el despliegue de la última versión estable de la aplicación web, sin realizar cambios a nivel de código. 

# 4. CONFIGURAR APLICACIÓN FRONTEND

En la aplicación frontend angular o react se debe configurar lo siguiente: 

## 4.1. ENVIRONMENTS

Dentro del archivo **environment.(dev|cert|prod).ts** agregamos una llave llamada APPLICATION_TOKEN con el valor **TOKEN DE TELEFONICA** para cada ambiente de despliegue. Recuerda tener la siguiente estructura de carpetas **src/enviroments/*.** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/token-oauth2.0/env.png) 

```
1
2
3
4
5
```

```
export const enviroment = {
  ...
  APPLICATION_TOKEN: "TOKEN DE TELEFONICA",
  ...
}

```
|  |  |

## 4.2. DEVOPS PROPERTIES

Agrega el stage **token** en el archivo **cfg/devops.properties** por cada environment (**dev|cert|prod**) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/token-oauth2.0/cfg.png) 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
```

```
# Ejemplo
dev.flow=token,prepare,unittest,scan,build,delivery
cert.flow=token,prepare,unittest,scan,build,delivery
prod.flow=token,prepare,build,delivery

....
# Token
dev.stages.token.type=tokeno
...
# Token
cert.stages.token.type=tokeno
...
# Token
prod.stages.token.type=tokeno
...

```
|  |  |

Esta configuración se ejecutará en tiempo de despliegue por Jenkins, el cual reemplazará la cadena 'TOKEN DE TELEFONICA' creada en el paso anterior por el **id token**, esto antes de que se inicie el stage "build" del pipeline de despliegue de la aplicación. 

```
1
2
3
4
5
```

```
export const enviroment = {
  ...
  APPLICATION_TOKEN: "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE2MDI2MzA2NTMsImV4cCI6MTYzNDE2NjY1MywiYXVkIjoiaHR0cHM6Ly9hcGltbmdyLWdlbmVzaXMtZGV2LmF6dXJlLWrwaS5uZXQiLCJzdWIiOiJqcm9ja2V0QGV4YW1wbGUuY29tIiwiY2xpZW50X2lkIjoiMjMwZGJiOWEtZjhjMC00NTY2LWJiYWUtMmZmZTE5MmVlYmJjIiwidGVuYW50IjoiOTI5NjE2ZmYtODE4Yy00NTQxLWIwNzEtMmJkNmFiOTEyZTg4Iiwic2VjcmV0X2lkIjoibjQuNl92ZXlpcUdRLjFkfjB3NXMzM1l5bn5mbFpfUUZlUSJ9.wHubZFSdjsGeVjv-VKr-F_chsW0fp9ZZ81rlQ43LX04",
  ...
}

```
|  |  |

Obtenido el id token, la aplicación frontend podrá consultar a la url de autenticación para validar el **token id** y obtener el **access token** para consultar las APIs, para esto se recomienda utilizar **interceptores** para gestionar todo el flujo de API REST. 

**Interceptores HTTP** 

[Angular](https://angular.io/guide/http#write-an-interceptor) 

[React](https://github.com/axios/axios#interceptors) 

# 5. CASOS DE USO

- Aplicaciones alineadas al flujo de devops de arquitectura digital sobre Azure. 
- Aplicaciones que no usen autenticación B2C. 
- Aplicaciones que no usen login a través del cual verifican la identificación de usuario. 

# 6. RECURSOS

**Workshop sobre Oauth 2.0** [https://ad-tdp.azurewebsites.net/ad-pi5-sp3-w20200924-1600](https://ad-tdp.azurewebsites.net/ad-pi5-sp3-w20200924-1600)

---

# SECCION: Lineamientos > MicroFrontend con Module Federation
**Ruta original:** `Lineamientos/MicroFrontend con Module Federation.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/microfrontend-mod-fed/

# MicroFrontend con Module Federation

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de MicroFrontEnd en multirrepositorio 

## 1. Control de versiones del documento

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 19/11/2024 | Versión inicial | Fabio Colan |

## 2. Resumen Ejecutivo

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de MicroFrontEnd con Module Federation con Webpack 5 que permite la carga dinamica de los módulos en tiempo de ejecución, esta permite el trabsjo en entorno multirrepositorio. 

## 3. Propósito

El propósito es poder crear Aplicaciones web dinámicas, escalables, flexibles y reutilizables haciendo uso de los MicroFrontEnd a traves de Module Federation haciendose independientes cada aplicación y su desplegue sin dependecias. 

## 4. Enfoque

Los equipos dispuestos verticalmente en la parte inferior son el núcleo de esta arquitectura. Cada uno de ellos produce funciones en forma de páginas o fragmentos web para integrarlos en una página ensamblada que llegue al cliente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-mod-fed/EnfoqueMF.png) 

## 5. Diagrama de implementación

Los microfronend esta compuesto por 

HOST : Es la aplicación principal donde obtenemos todas las aplicaciones remotas y configuramos el enrutamiento para ellas.
REMOTE: Son las aplicaciones que se expondran para ser alojadas en el HOST 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-mod-fed/architectureMF.png) 

## 6. Implementación

### 6.1. Creación del proyecto

Generamos nuestros proyectos webapp mediante nuestro acelerador de apliciones **TDP-CLI**, si no lo tienes instalado pudes seguir los pasos indicados en [aqui](https://ad-tdp.azurewebsites.net/lineamientos/frontend/lineamiento) 

### 6.2. Instalación de dependencias

Instalamos la dependencia de module federation en cada proyecto generado con el siguiente comando 

npm i -D @angular-architects/module-federation 

### 6.3. Definición la aplicación host

Nos ubicamos en nuestra aplicación que sera nuestro host y le definimos con el siguiente comando 

ng add @angular-architects/module-federation --project {nombre del proyecto} --port 4200 --type host 

### 6.4. Definición la aplición Remote

Nos ubicamos en nuestra aplicación que sera nuestro remota y le definimos con el siguiente comando 

ng add @angular-architects/module-federation --project {nombre del proyecto} --port 4201 --type remote 

### 6.5 Configuración de archivo webpack

Ahora debemos exponer los módulos de las aplicaciones remotas en el archivo de webpack.config.js 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-mod-fed/remote1.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-mod-fed/remote2.png) 

Luego capturamos los módulos expuestos en la aplicación host en su archivo webpack.config.js 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-mod-fed/host.png) 

### 6.6 Configuración de rutas

Ahora configure el route en la aplicación host 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-mod-fed/host-route.png) [Previous
              
              
                Token Oauth 2.0](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/token-oauth2.0/) [Next
              
              
                MicroFrontEnd Single-SPA](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/microfrontend-single-spa/)

---

# SECCION: Lineamientos > MicroFrontEnd Single-SPA
**Ruta original:** `Lineamientos/MicroFrontEnd Single-SPA.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/microfrontend-single-spa/

# MicroFrontEnd Single-SPA

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de MicroFrontEnd 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/05/2019 | Versión inicial | Jimy Huacho Dolores |

## 2. Resumen Ejecutivo

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de MicroFrontEnd 

## 3. Propósito

El propósito es poder crear Aplicaciones web haciendo uso de los MicroFrontEnd a traves del framework Single-SPA, **puede descargar el demo en:** `[DEMO SINGLE SPA](https://bitbucket.org/telefonica-peru/mf-demo-singlespa.git)` 

## 4. Uso

Cabe destacar que documentación de Single SPA es muy detallada y su comunidad es muy activa por lo que solo nos enfocaremos en como usarlo. 

Descargue el repositorio de ejemplo:  `[DEMO SINGLE SPA](https://bitbucket.org/telefonica-peru/mf-demo-singlespa.git)` 

**Recuerde que todo lo que se mencionará aca esta en la propia documentación de `[SINGLE SPA](https://single-spa.js.org/)`** 

### roo-config

Single SPA recomienda usar un proyecto simple donde registraremos nuestras aplicaciones (MicroFrontEnd), para ello es mejor usar la 
 [CLI de SingleSPA](https://single-spa.js.org/docs/create-single-spa) 

Para crear un proyecto root debemos ejecutar el comando:

```
1
```

```
 create-single-spa --moduleType root-config

```
|  |  |

este comando creará un proyecto con las configuraciónes necesarias para iniciar nuestra root-container. Una vez creado el proyecto procedemos a registrar nuestras aplicaciones (revise el archivo **telefonica-root-config.ts** del proyecto ):

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
```

```
import { registerApplication, start } from "single-spa";
import * as isActive from "./activity-functions";

registerApplication({
  name: "@telefonica/login",
  app: () => System.import("@telefonica/login"),
  activeWhen: (location) => isActive.login(location),
});

registerApplication({
  name: "@telefonica/home",
  app: () => System.import("@telefonica/home"),
  activeWhen: (location) => isActive.home(location),
});

start({ urlRerouteOnly: true });

```
|  |  |

Una vez registrada las aplicaciones, debe crear unos archivos JSON donde indicaremos en que site estan nuestros microfrontend, revise la carpeta **import-map.dev.json :** 

```
1
2
3
4
5
6
7
8
9
```

```
{
  "imports": {
    "react": "https://cdn.jsdelivr.net/npm/react@16.13.0/umd/react.production.min.js",
    "react-dom": "https://cdn.jsdelivr.net/npm/react-dom@16.13.0/umd/react-dom.production.min.js",
    "@telefonica/root-config": "//localhost:9000/index.js",
    "@telefonica/login": "//localhost:4200/main.js",
    "@telefonica/home": "//localhost:8500/telefonica-home.js"
  }
}

```
|  |  |

En este ejemplo registramos los identificadores de cada uno de nuestros microfrontEnd e indicamos donde se encuentran, ademas puede que necesite compartir ciertas librería, por ejemplo **"react y reac-dom"**.

luego de ello debe cargar el archivo root-config(en este caso se llama asi) dentro de su index.ejs a traves de su identificador: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
```

```
 <body>
    <script>
      System.import("@telefonica/root-config");
    script>
  body>
  ```
## configuración webpack
Para poder registrar nuestro proyecto como root-config debemos configurar el archivo  **webpack.config.js**, ademas de ello configuramos la carga de nuestra carpeta **"import-maps"** y cargaremos el archivo json según el entorno que necesitemos.

```javascript
const webpackMerge = require("webpack-merge");
const singleSpaDefaults = require("webpack-config-single-spa-ts");
const HtmlWebpackPlugin = require("html-webpack-plugin");
const CopyWebpackPlugin = require("copy-webpack-plugin");
const path = require("path");

module.exports = (webpackConfigEnv) => {
  const defaultConfig = singleSpaDefaults({
    orgName: "telefonica",
    projectName: "root-config",
    webpackConfigEnv,
  });

  return webpackMerge.smart(defaultConfig, {
    // modify the webpack config however you'd like to by adding to this object
    devServer: {
      historyApiFallback: true,
    },
    entry: {
      index: path.resolve(__dirname, "src") + "/telefonica-root-config.ts",
    },
    output: {
      path: path.resolve(__dirname, "./dist"),
      filename: "[name].js",
    },
    plugins: [
      new HtmlWebpackPlugin({
        inject: false,
        template: "src/index.ejs",
        templateParameters: {
          isLocal: webpackConfigEnv && webpackConfigEnv.isLocal === "true",
        },
      }),
      new CopyWebpackPlugin({
        patterns: [
          {
            from:
              "src/import-maps/import-map." +
              webpackConfigEnv.importMap +
              ".json",
            to: "import-map.json",
          },
          {
            from:
              "src/web.config",
            to: "web.config",
          },
          {
            from: "src/assets",
            to: "assets",
          },
        ],
      }),
    ],
  });
};

```
|  |  |

Para correr nuestro proyecto **root-container**  ejecutamos el comando: 

```
1
```

```
npm run start

```
|  |  |

Si queremos correr todo los microfrontend y el root-container use el comando **npm run init**, revise todos los proyecto para que entienda mejor como funciona Single-SPA. 

```
1
```

```
npm run init

```
|  |  |

# Creación de MicroFront

Para crear un proyecto MicroFront desde cero debe ejecutar el comando:

```
1
```

```
npm init single-spa --framework 

```
|  |  |

Single-SPA maneja todos los framework y librerías de JavaScript si quiere conocer vaya a [Ecosistema SingleSPA](https://single-spa.js.org/docs/ecosystem) 

Si ustede desea convertir un proyecto existente a MicroFront solo tiene que usar la CLI de Single-SPA y ejecutar los comandos según el proyecto que desee convertir, ese comando agregara todas las configuraciones por usted, por ejemplo: 

### Angular

```
1
```

```
ng add single-spa-angular

```
|  |  |

### React

```
1
```

```
npm install --save single-spa-react

```
|  |  |

De todas maneras no olvide revisar la documentación de Single-SPA para mayor información.

---

# SECCION: Lineamientos > Azure Active Directory B2C
**Ruta original:** `Lineamientos/Azure Active Directory B2C.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/az-active-dir/

# AZURE ACTIVE DIRECTORY B2C

En el presente documento se describirá la solución de Azure Active Directory B2C. 

## Control de versiones del documento

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 08/04/2021 | Respuesta política según tipo de usuario | Annie Azaña |
| 1.1 | 12/05/2021 | Actualización sección SSO | Annie Azaña |

## Implementación de Login utilizando Azure Active Directory B2C

Repositorio con un proyecto base en:

- Angular: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c) 

El protocolo OAuth admite varios tipos diferentes de autenticación y autorización, el que se implementa a continuación será el flujo por token implícito que implementa la configuración del lado cliente. A continuación, el diagrama secuencial:  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-12.PNG) 

**Figura 1.** Diagrama secuencial del flujo token implícito  

El flujo implícito funciona a través del navegador y su configuración se realizará a través de una aplicación de lado cliente, se debe contar con la política B2C creada previamente; asimismo, necesitaremos de otros datos los cuales se detallan a continuación: 

- **ClientID** , es el ID de la aplicación registrada en el portal de Azure. 
- **b2cScopes** , es el scope registrado en el portal de Azure. 
- **webApi** , es la URL de la aplicación, registrada en el portal de Azure. 
- **redirectUri** , URL con redirect uri que se asignó en el portal de Azure. 
- **Authority** , está conformado por el nombre de la política y tenant. Tiene la siguiente estructura:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
```

```
 https://\nombre-del-tenant\---
title: 'AZURE ACTIVE DIRECTORY B2C'
published: true
date: '13-05-2021 16:35'
body_classes: 'header-dark header-transparent'
hero_classes: 'text-light title-h1h2 overlay-dark-gradient hero-large parallax'
hero_image: ad_frontend_banner.png
blog_url: /lineamiento-frontend
feed:
    limit: 10
access:
    site.login: true
subtitle: 'Version 1.1'
visibility_requires_access: true

```
|  |  |

En el presente documento se describirá la solución de Azure Active Directory B2C. 

## Control de versiones del documento

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 08/04/2021 | Respuesta política según tipo de usuario | Annie Azaña |
| 1.1 | 12/05/2021 | Actualización sección SSO | Annie Azaña |

# Implementación de Login utilizando Azure Active Directory B2C

Repositorio con un proyecto base en:

- Angular: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c) 

El protocolo OAuth admite varios tipos diferentes de autenticación y autorización, el que se implementa a continuación será el flujo por token implícito que implementa la configuración del lado cliente. A continuación, el diagrama secuencial:  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-12.PNG) 

**Figura 1.** Diagrama secuencial del flujo token implícito  

El flujo implícito funciona a través del navegador y su configuración se realizará a través de una aplicación de lado cliente, se debe contar con la política B2C creada previamente; asimismo, necesitaremos de otros datos los cuales se detallan a continuación: 

- **ClientID** , es el ID de la aplicación registrada en el portal de Azure. 
- **b2cScopes** , es el scope registrado en el portal de Azure. 
- **webApi** , es la URL de la aplicación, registrada en el portal de Azure. 
- **redirectUri** , URL con redirect uri que se asignó en el portal de Azure. 
- **Authority** , está conformado por el nombre de la política y tenant. Tiene la siguiente estructura: `https://\nombre-del-tenant\.b2clogin.com/\nombre-del-tenant\.onmicrosoft.com/\nombre-de-la-politica\` 

La configuración de cache será en **LocalStorage** , facilitando el Single Sign-On (SSO). La configuración de la aplicación utilizará la librería Microsoft Authentication Library for JavaScript (msal.js). En el caso de angular, se utiliza **msal-angular**.  

## 1. Parámetros de configuración en el archivo Environment:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
export const environment: Environment = {
  production: false,
  environment: 'local',
  b2cConfig: {
    policy: {
      policyName: 'B2C_1A_signup_signin',
      b2cScopes: [
        'https://tdppocb2c.onmicrosoft.com/telefonica/user_impersonation'
      ],
      webApi: 'http://localhost:4200',
      authority: 'https://tdppocb2c.b2clogin.com/tdppocb2c.onmicrosoft.com/B2C_1A_signup_signin',
      clientId: 'b4126890-d998-40a3-81fd-e11b61d159d4',
      redirectUri: 'http://localhost:4200/',
      postLogoutRedirectUri: 'http://localhost:4200/login'
    }
  }
};

```
|  |  |

Recordar que, para un entorno de desarrollo en localhost es necesario registrar la URL del localhost en el portal de Azure, esto permitirá visualizar la política en el entorno local y continuar con el flujo de la aplicación. Asimismo, se debe considerar que culminada la etapa de desarrollo se debe informar al área que corresponda la eliminación de la URL de localhost del portal de Azure.  

## 2. Configuración de MSAL en la aplicación

Se modificará el archivo **app-config.ts** , como se muestra a continuación. Se recomienda revisar el repositorio del proyecto base para obtener mayor alcance de las modificaciones en tu aplicación. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
```

```
import { Configuration } from 'msal';
import { MsalAngularConfiguration } from '@azure/msal-angular';
import { environment } from 'src/environments/environment';

export const isIE = window.navigator.userAgent.indexOf('MSIE ') > -1 || window.navigator.userAgent.indexOf('Trident/') > -1;

export const b2cPolicies = environment.b2cConfig.policy;

export const msalConfig: Configuration = {
    auth: {
        clientId: b2cPolicies.clientId,
        authority: b2cPolicies.authority,
        redirectUri: b2cPolicies.redirectUri,
        postLogoutRedirectUri: b2cPolicies.postLogoutRedirectUri,
        navigateToLoginRequestUrl: true,
        validateAuthority: false,
      },
    cache: {
        cacheLocation: 'localStorage',
        storeAuthStateInCookie: isIE,
    },
};

export const apiConfig: {
  b2cScopes: string[],
  webApi: string
} = {
    b2cScopes: b2cPolicies.b2cScopes,
    webApi: b2cPolicies.webApi
};

export const loginRequest: {scopes: string[]} = {
    scopes: [
        'openid',
        'profile'
    ],
};

export const tokenRequest: {scopes: string[]} = {
    scopes: apiConfig.b2cScopes
};

export const protectedResourceMap: [string, string[]][] = [
    [
        apiConfig.webApi,
        apiConfig.b2cScopes
    ]
];

export const msalAngularConfig: MsalAngularConfiguration = {
    popUp: !isIE,
    consentScopes: [
        ...loginRequest.scopes,
        ...tokenRequest.scopes,
    ],
    unprotectedResources: [],
    protectedResourceMap,
    extraQueryParameters: {
        prompt: 'none'
    }
};

```
|  |  |

Para facilitar el Single Sign On, se ingresará _ **none** _ en el parámetro **prompt**.  

## 3. Ejecución del proyecto

Tras la configuración de los parámetros realizados previamente, se ejecutará el proyecto donde ante el clic en el botón **login** obtendremos la política. Estando en la política, se ingresará las credenciales del usuario.  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-13.PNG) 

**Figura 2.** Visualización política según tipo de usuario: AD Interno - Externo 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/politica-cliente-externo-2.png) 

**Figura 3.** Visualización política según tipo de usuario: cliente externo  

Adicionalmente, la política se puede visualizar de dos maneras: como un popup o como una redirección en toda la página. Esto dependerá de la configuración en la aplicación: 

```
1
2
3
```

```
this.authService.loginRedirect();  //  Para la visualización en una nueva página

this.authService.loginPopup();  //  Para la visualización como popup

```
|  |  |

## 4. Analizando la data luego del login satisfactorio

Luego de ingresar el usuario y contraseña, la política será quien validará la información ingresada contra el API Management OnPremise. Si las credenciales son correctas, obtendremos la siguiente información:  

### 4.1. Según tipo de usuario: AD Interno - Externo

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
```

```
{ uniqueId : 'test', tenantId : '31b58651-cd3d-40d3-b943-3f7758f3dfb0', tokenType : 'id_token', idToken : IdToken, idTokenClaims : {…}, …}
  accessToken: null
  account: Account
  accountIdentifier: 'test'
  environment: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'
  homeAccountIdentifier:'dGVzdA==.MzFiNTg2NTEtY2QzZC00MGQzLWI5NDMtM2Y3NzU4ZjNkZmIw'
  idToken:
    access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'
  aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'
  auth_time: 1599687772
  exp: 1599688132
  expires_in: 3600
  iat: 1599687772
  iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'
  'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'
  nbf: 1599687772
  nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'
  procedencia_usuario: 'usuario_externo'
  refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'
  sub: 'test'
  tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'
  username: 'rolivaresd'
  ver: '1.0'
  __proto__: Object
idTokenClaims:
  access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'
  aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'
  auth_time: 1599687772
  exp: 1599688132
  expires_in: 3600
  iat: 1599687772
  iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'
  'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'
  nbf: 1599687772
  nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'
  procedencia_usuario: 'usuario_externo'
  refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'
  sub: 'test'
  tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'
  username: 'rolivaresd'
  ver: '1.0'
  __proto__: Object
name: undefined
sid: undefined
userName: undefined
__proto__: Object
accountState: 'eyJpZCI6ImRlYTI5ZDFjLTU5NzQtNGE0Yi1iMTljLWEzN2NmNTQwODY4YSIsInRzIjoxNTk5Njg3NzY2LCJtZXRob2QiOiJyZWRpcmVjdEludGVyYWN0aW9uIn0='
expiresOn: Wed Sep 09 2020 16:48:52 GMT-0500 (Peru Standard Time)
__proto__: Object
fromCache: false
scopes: Array(0)
lastIndex: (...)
lastItem: (...)
length: 0
__proto__: Array(0)
tenantId: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'
tokenType: 'id_token'
uniqueId: 'test'
__proto__: Object

```
|  |  |

En adelante, se tomarán los valores de acuerdo a las necesidades del negocio. A continuación, se muestra a detalle el campo **metadata**. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
'metadata': 'm:
  accountName=rolivaresd;
  nombres=rolivaresd;
  apellidos=null;
  correo=joset.manihuari@telefonica.com;
  direccion=null;
  ubigeo=null;
  grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;
  tipoDocumento=null;
  numeroDocumento=null;
  nombreEmpresa=null
'

```
|  |  |

Análisis de la data que trae **metadata** : 

**** **** **** | Campo | Descripción | Ejemplo |
| --- | --- | --- |
| accountName | Nombre de la cuenta del usuario en el AD | rolivaresd |
| nombres | Nombres del usuario | Rolando |
| apellidos | Apellidos del usuario | Olivares Diaz |
[joset.manihuari@telefonica.com](mailto:joset.manihuari@telefonica.com) | correo | Correo asociado del usuario |  |
| direccion | Dirección del usuario | Lima |
| ubigeo | Ubigeo de la dirección del usuario | 150120 |
| grupos | Conjunto de perfiles que tiene el usuario sobre las aplicaciones a las que tiene permiso | B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR |
| tipoDocumento | Tipo de documento del usuario | DNI |
| numeroDocumento | Número de documento del usuario | 10203040 |
| nombreEmpresa | Nombre de la empresa asociada al usuario | Telefonica |

Adicionalmente, citaremos la obtención del token, utilizado en llamadas API. 

```
1
```

```
localStorage.getItem('msal.idtoken');

```
|  |  |

Asimismo, si se desea decodificar el token y hacer uso de la información, se utilizaría una librería de decodificación como **jwt-decode** , para utilizarlo se ejecutará en la consola de comandos el siguiente comando: **npm install jwt-decode.**

```
1
2
3
4
5
```

```
      const token = localStorage.getItem('msal.idtoken');
      console.log('Token: ' + token);

      const tokenDecoded = decode(token);
      console.log('Token decoded: ' + tokenDecoded['username']);

```
|  |  |

Como resultado, en consola del navegador obtendremos lo siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-14.PNG) 

**Figura 4.** Token B2C 

### 4.2. Según tipo de usuario: Cliente externo

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
```

```
Object
    accessToken: null
    account: Account {accountIdentifier: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", homeAccountIdentifier: "MjI2YzVlNWEtNjA1Mi00ZWE1LWIwYzItYjdjMGJmNzBkZTI2.MDMwNjNhOTUtNGUwYS00NzAyLWEzZmMtNGE4YjE5ZjZjMzU0", userName: undefined, name: "cimmuffyhuqa-9276@yopmail.com", idToken: {…}, …}
    accountState: "eyJpZCI6IjdkZjM4YTFhLWM3YTctNGEyZi1hOGVkLTRiM2MwZGQ3YmE3MCIsInRzIjoxNjE3OTIyNTA4LCJtZXRob2QiOiJwb3B1cEludGVyYWN0aW9uIn0="
    expiresOn: Thu Apr 08 2021 18:24:47 GMT-0500 (Peru Standard Time) {}
    fromCache: false
    idToken: IdToken {rawIdToken: "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6IkhXNW…nnyrXqgQJUJ2Ltvu7yvogcMggjRuhhZXRE35t9nBwS0GOLOPg", claims: {…}, issuer: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/", subject: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354", …}
    idTokenClaims:
        aud: "a5ca0791-f5fd-4841-9c19-2aa3901d3e4c"
        auth_time: 1617923987
        authenticationFlow: "document"
        documentNumber: "70867224"
        documentType: "dni"
        exp: 1617924287
        iat: 1617923987
        iss: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/"
        name: "cimmuffyhuqa-9276@yopmail.com"
        nbf: 1617923987
        nonce: "9ad2354b-0f86-4575-bab4-c41482689cf9"
        sub: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"
        tid: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"
        ver: "1.0"
        __proto__: Object
    scopes: []
    tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"
    tokenType: "id_token"
    uniqueId: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"
    __proto__: Object

```
|  |  |

## 5. Inicio de sesión único (Single Sign On - SSO)

La implementación de Azure Active Directory B2C (Azure AD B2C) en una aplicación facilita el inicio de sesión único (SSO). Con el inicio de sesión único, los usuarios inician sesión una vez con una sola cuenta y obtienen acceso a varias aplicaciones. La aplicación puede ser una aplicación web, móvil o de una sola página, independientemente de la plataforma o el nombre de dominio. 

Para la configuración de SSO, las aplicaciones están registradas en el tenant de B2C y utilizan la misma política, permitiendo mantener una sesión de usuario entre las aplicaciones. Por ejemplo, si el usuario ingresa sus credenciales en la aplicación A y comparten una política entre múltiples aplicativos, siendo la aplicación B una de ellas, el usuario podrá acceder a la aplicación B sin la necesidad de ingresar nuevamente sus credenciales.   

### Flujo SSO mediante AAD B2C

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso-diagrama.png) 

**Figura 5.** Diagrama de flujo SSO Azure Active Directory B2C  

Considerando que el usuario ingresó sus credenciales en la aplicación A y accedió de manera satisfactoria. Ahora intenta acceder a la aplicación B. 

1. El flujo inicia cuando el usuario hace clic para iniciar sesión en la aplicación B, realizando una solicitud de autenticación de OpenID Connect, que incluye su ID de política B2C en la URL. 
2. 

El motor de políticas valida la solicitud de conexión de OpenID comparando sus parámetros con el registro de la aplicación almacenado. 
3. 

El motor de políticas ejecuta la política y evalúa la política especificada en la URL en la memoria y ejecuta sus pasos secuencialmente. 
4. 

El motor de políticas examina las cookies de sesión que se establecieron a partir de cualquier autenticación anterior. Encontrará los configurados durante el inicio de sesión en la aplicación A y lo usará para el inicio de sesión único en esta solicitud de autenticación en la aplicación B. 
5. 

Suponiendo que la cookie no ha caducado y está dentro del alcance del inicio de sesión único, el motor de políticas evaluará que no es necesario volver a ingresar las credenciales. El motor de políticas completa el recorrido del usuario y emite un token de Azure AD B2C a la aplicación B, y el usuario ha iniciado sesión. 

### Del lado de la aplicación:

El propósito de la siguiente se basa en dos requerimientos: De un lado, que para el ingreso de la segunda aplicación sea mediante la ejecución del evento posterior a la carga de la página y de otro lado, que esta segunda aplicación reciba parámetros en la URL como query parameter, pudiendo ser un token o datos explícitos. 

Para la demo se considera como primera aplicación al puerto 6420, desde el cual se realiza una redirección a la segunda aplicación en el puerto 4200. Posterior a la carga de la segunda aplicación se ejecuta el login y extrae los parámetros enviados mediante la redirección entre una y otra aplicación. 

Demo SSO: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso) 

Configuración cacheLocation 

```
1
```

```
cacheLocation: ‘LocalStorage’

```
|  |  |

Para esta PoC, se tiene los valores insertados en el proyecto, dependerá de la mesa en la implementación de SSO el uso de funciones apropiadas y que se adapten al flujo de su desarrollo. A continuación, lo que se verá en la demo en el proyecto del puerto 4200: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
    window.onload = function () {
      if (location.href.match(/dni/)) {  
        let login = document.getElementById("login")
        login.click();
      }
    }

    const queryString = window.location.search;
    console.log(queryString);

    const urlParams = new URLSearchParams(queryString);

    const dni = urlParams.get('dni');
    console.log(dni);

    const correo = urlParams.get('correo');
    console.log(correo);

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso.png) 

**Figura 6.** Diagrama de flujo SSO Azure Active Directory B2C  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso2.png) 

**Figura 7.** Ejecución de demo en puertos 6420 y 4200 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso3.png) 

**Figura 8.** Prueba SSO accediendo al puerto 4200 

### Soporte:

Comunicarte con Alberto Arenas al correo: [alberto.arenas@telefonica.com](mailto:alberto.arenas@telefonica.com) 

### Enlaces de referencia:

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy](https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy) 

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows](https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows) 

b2clogin.com/\nombre-del-tenant.onmicrosoft.com/\nombre-de-la-politica  

La configuración de cache será en **LocalStorage** , facilitando el Single Sign-On (SSO). La configuración de la aplicación utilizará la librería Microsoft Authentication Library for JavaScript (msal.js). En el caso de angular, se utiliza **msal-angular**.  

## 1. Parámetros de configuración en el archivo Environment:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
export const environment: Environment = {
  production: false,
  environment: 'local',
  b2cConfig: {
    policy: {
      policyName: 'B2C_1A_signup_signin',
      b2cScopes: [
        'https://tdppocb2c.onmicrosoft.com/telefonica/user_impersonation'
      ],
      webApi: 'http://localhost:4200',
      authority: 'https://tdppocb2c.b2clogin.com/tdppocb2c.onmicrosoft.com/B2C_1A_signup_signin',
      clientId: 'b4126890-d998-40a3-81fd-e11b61d159d4',
      redirectUri: 'http://localhost:4200/',
      postLogoutRedirectUri: 'http://localhost:4200/login'
    }
  }
};

```
|  |  |

Recordar que, para un entorno de desarrollo en localhost es necesario registrar la URL del localhost en el portal de Azure, esto permitirá visualizar la política en el entorno local y continuar con el flujo de la aplicación. Asimismo, se debe considerar que culminada la etapa de desarrollo se debe informar al área que corresponda la eliminación de la URL de localhost del portal de Azure.  

## 2. Configuración de MSAL en la aplicación

Se modificará el archivo **app-config.ts** , como se muestra a continuación. Se recomienda revisar el repositorio del proyecto base para obtener mayor alcance de las modificaciones en tu aplicación. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
```

```
import { Configuration } from 'msal';
import { MsalAngularConfiguration } from '@azure/msal-angular';
import { environment } from 'src/environments/environment';

export const isIE = window.navigator.userAgent.indexOf('MSIE ') > -1 || window.navigator.userAgent.indexOf('Trident/') > -1;

export const b2cPolicies = environment.b2cConfig.policy;

export const msalConfig: Configuration = {
    auth: {
        clientId: b2cPolicies.clientId,
        authority: b2cPolicies.authority,
        redirectUri: b2cPolicies.redirectUri,
        postLogoutRedirectUri: b2cPolicies.postLogoutRedirectUri,
        navigateToLoginRequestUrl: true,
        validateAuthority: false,
      },
    cache: {
        cacheLocation: 'localStorage',
        storeAuthStateInCookie: isIE,
    },
};

export const apiConfig: {
  b2cScopes: string[],
  webApi: string
} = {
    b2cScopes: b2cPolicies.b2cScopes,
    webApi: b2cPolicies.webApi
};

export const loginRequest: {scopes: string[]} = {
    scopes: [
        'openid',
        'profile'
    ],
};

export const tokenRequest: {scopes: string[]} = {
    scopes: apiConfig.b2cScopes
};

export const protectedResourceMap: [string, string[]][] = [
    [
        apiConfig.webApi,
        apiConfig.b2cScopes
    ]
];

export const msalAngularConfig: MsalAngularConfiguration = {
    popUp: !isIE,
    consentScopes: [
        ...loginRequest.scopes,
        ...tokenRequest.scopes,
    ],
    unprotectedResources: [],
    protectedResourceMap,
    extraQueryParameters: {
        prompt: 'none'
    }
};

```
|  |  |

Para facilitar el Single Sign On, se ingresará _ **'none'** _ en el parámetro **prompt**.  

## 3. Ejecución del proyecto

Tras la configuración de los parámetros realizados previamente, se ejecutará el proyecto donde ante el clic en el botón **login** obtendremos la política. Estando en la política, se ingresará las credenciales del usuario.  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-13.PNG) 

**Figura 2.** Visualización política según tipo de usuario: AD Interno - Externo 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/politica-cliente-externo-2.png) 

**Figura 3.** Visualización política según tipo de usuario: cliente externo  

Adicionalmente, la política se puede visualizar de dos maneras: como un popup o como una redirección en toda la página. Esto dependerá de la configuración en la aplicación: 

```
1
2
3
```

```
this.authService.loginRedirect();  //  Para la visualización en una nueva página

this.authService.loginPopup();  //  Para la visualización como popup

```
|  |  |

## 4. Analizando la data luego del login satisfactorio

Luego de ingresar el usuario y contraseña, la política será quien validará la información ingresada contra el API Management OnPremise. Si las credenciales son correctas, obtendremos la siguiente información:  

### 4.1. Según tipo de usuario: AD Interno - Externo

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
```

```
{ uniqueId : 'test', tenantId : '31b58651-cd3d-40d3-b943-3f7758f3dfb0', tokenType : 'id_token', idToken : IdToken, idTokenClaims : {…}, …}
  accessToken: null
  account: Account
  accountIdentifier: 'test'
  environment: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'
  homeAccountIdentifier:'dGVzdA==.MzFiNTg2NTEtY2QzZC00MGQzLWI5NDMtM2Y3NzU4ZjNkZmIw'
  idToken:
    access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'
  aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'
  auth_time: 1599687772
  exp: 1599688132
  expires_in: 3600
  iat: 1599687772
  iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'
  'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'
  nbf: 1599687772
  nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'
  procedencia_usuario: 'usuario_externo'
  refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'
  sub: 'test'
  tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'
  username: 'rolivaresd'
  ver: '1.0'
  __proto__: Object
idTokenClaims:
  access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'
  aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'
  auth_time: 1599687772
  exp: 1599688132
  expires_in: 3600
  iat: 1599687772
  iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'
  'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'
  nbf: 1599687772
  nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'
  procedencia_usuario: 'usuario_externo'
  refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'
  sub: 'test'
  tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'
  username: 'rolivaresd'
  ver: '1.0'
  __proto__: Object
name: undefined
sid: undefined
userName: undefined
__proto__: Object
accountState: 'eyJpZCI6ImRlYTI5ZDFjLTU5NzQtNGE0Yi1iMTljLWEzN2NmNTQwODY4YSIsInRzIjoxNTk5Njg3NzY2LCJtZXRob2QiOiJyZWRpcmVjdEludGVyYWN0aW9uIn0='
expiresOn: Wed Sep 09 2020 16:48:52 GMT-0500 (Peru Standard Time)
__proto__: Object
fromCache: false
scopes: Array(0)
lastIndex: (...)
lastItem: (...)
length: 0
__proto__: Array(0)
tenantId: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'
tokenType: 'id_token'
uniqueId: 'test'
__proto__: Object

```
|  |  |

En adelante, se tomarán los valores de acuerdo a las necesidades del negocio. A continuación, se muestra a detalle el campo **metadata**. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
'metadata': 'm:
  accountName=rolivaresd;
  nombres=rolivaresd;
  apellidos=null;
  correo=joset.manihuari@telefonica.com;
  direccion=null;
  ubigeo=null;
  grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;
  tipoDocumento=null;
  numeroDocumento=null;
  nombreEmpresa=null
'

```
|  |  |

Análisis de la data que trae **metadata** : 

**** **** **** | Campo | Descripción | Ejemplo |
| --- | --- | --- |
| accountName | Nombre de la cuenta del usuario en el AD | rolivaresd |
| nombres | Nombres del usuario | Rolando |
| apellidos | Apellidos del usuario | Olivares Diaz |
[joset.manihuari@telefonica.com](mailto:joset.manihuari@telefonica.com) | correo | Correo asociado del usuario |  |
| direccion | Dirección del usuario | Lima |
| ubigeo | Ubigeo de la dirección del usuario | 150120 |
| grupos | Conjunto de perfiles que tiene el usuario sobre las aplicaciones a las que tiene permiso | B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR |
| tipoDocumento | Tipo de documento del usuario | DNI |
| numeroDocumento | Número de documento del usuario | 10203040 |
| nombreEmpresa | Nombre de la empresa asociada al usuario | Telefonica |

Adicionalmente, citaremos la obtención del token, utilizado en llamadas API. 

```
1
```

```
localStorage.getItem('msal.idtoken');

```
|  |  |

Asimismo, si se desea decodificar el token y hacer uso de la información, se utilizaría una librería de decodificación como **jwt-decode** , para utilizarlo se ejecutará en la consola de comandos el siguiente comando: **npm install jwt-decode.** 

```
1
2
3
4
5
```

```
      const token = localStorage.getItem('msal.idtoken');
      console.log('Token: ' + token);

      const tokenDecoded = decode(token);
      console.log('Token decoded: ' + tokenDecoded['username']);

```
|  |  |

Como resultado, en consola del navegador obtendremos lo siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-14.PNG) 

**Figura 4.** Token B2C 

### 4.2. Según tipo de usuario: Cliente externo

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
```

```
Object
    accessToken: null
    account: Account {accountIdentifier: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", homeAccountIdentifier: "MjI2YzVlNWEtNjA1Mi00ZWE1LWIwYzItYjdjMGJmNzBkZTI2.MDMwNjNhOTUtNGUwYS00NzAyLWEzZmMtNGE4YjE5ZjZjMzU0", userName: undefined, name: "cimmuffyhuqa-9276@yopmail.com", idToken: {…}, …}
    accountState: "eyJpZCI6IjdkZjM4YTFhLWM3YTctNGEyZi1hOGVkLTRiM2MwZGQ3YmE3MCIsInRzIjoxNjE3OTIyNTA4LCJtZXRob2QiOiJwb3B1cEludGVyYWN0aW9uIn0="
    expiresOn: Thu Apr 08 2021 18:24:47 GMT-0500 (Peru Standard Time) {}
    fromCache: false
    idToken: IdToken {rawIdToken: "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6IkhXNW…nnyrXqgQJUJ2Ltvu7yvogcMggjRuhhZXRE35t9nBwS0GOLOPg", claims: {…}, issuer: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/", subject: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354", …}
    idTokenClaims:
        aud: "a5ca0791-f5fd-4841-9c19-2aa3901d3e4c"
        auth_time: 1617923987
        authenticationFlow: "document"
        documentNumber: "70867224"
        documentType: "dni"
        exp: 1617924287
        iat: 1617923987
        iss: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/"
        name: "cimmuffyhuqa-9276@yopmail.com"
        nbf: 1617923987
        nonce: "9ad2354b-0f86-4575-bab4-c41482689cf9"
        sub: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"
        tid: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"
        ver: "1.0"
        __proto__: Object
    scopes: []
    tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"
    tokenType: "id_token"
    uniqueId: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"
    __proto__: Object

```
|  |  |

## 5. Inicio de sesión único (Single Sign On - SSO)

La implementación de Azure Active Directory B2C (Azure AD B2C) en una aplicación facilita el inicio de sesión único (SSO). Con el inicio de sesión único, los usuarios inician sesión una vez con una sola cuenta y obtienen acceso a varias aplicaciones. La aplicación puede ser una aplicación web, móvil o de una sola página, independientemente de la plataforma o el nombre de dominio. 

Para la configuración de SSO, las aplicaciones están registradas en el tenant de B2C y utilizan la misma política, permitiendo mantener una sesión de usuario entre las aplicaciones. Por ejemplo, si el usuario ingresa sus credenciales en la aplicación A y comparten una política entre múltiples aplicativos, siendo la aplicación B una de ellas, el usuario podrá acceder a la aplicación B sin la necesidad de ingresar nuevamente sus credenciales.   

### Flujo SSO mediante AAD B2C

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso-diagrama.png) 

**Figura 5.** Diagrama de flujo SSO Azure Active Directory B2C  

Considerando que el usuario ingresó sus credenciales en la aplicación A y accedió de manera satisfactoria. Ahora intenta acceder a la aplicación B. 

1. El flujo inicia cuando el usuario hace clic para iniciar sesión en la aplicación B, realizando una solicitud de autenticación de OpenID Connect, que incluye su ID de política B2C en la URL. 
2. 

El motor de políticas valida la solicitud de conexión de OpenID comparando sus parámetros con el registro de la aplicación almacenado. 
3. 

El motor de políticas ejecuta la política y evalúa la política especificada en la URL en la memoria y ejecuta sus pasos secuencialmente. 
4. 

El motor de políticas examina las cookies de sesión que se establecieron a partir de cualquier autenticación anterior. Encontrará los configurados durante el inicio de sesión en la aplicación A y lo usará para el inicio de sesión único en esta solicitud de autenticación en la aplicación B. 
5. 

Suponiendo que la cookie no ha caducado y está dentro del alcance del inicio de sesión único, el motor de políticas evaluará que no es necesario volver a ingresar las credenciales. El motor de políticas completa el recorrido del usuario y emite un token de Azure AD B2C a la aplicación B, y el usuario ha iniciado sesión. 

### Del lado de la aplicación:

El propósito de la siguiente se basa en dos requerimientos: De un lado, que para el ingreso de la segunda aplicación sea mediante la ejecución del evento posterior a la carga de la página y de otro lado, que esta segunda aplicación reciba parámetros en la URL como query parameter, pudiendo ser un token o datos explícitos. 

Para la demo se considera como primera aplicación al puerto 6420, desde el cual se realiza una redirección a la segunda aplicación en el puerto 4200. Posterior a la carga de la segunda aplicación se ejecuta el login y extrae los parámetros enviados mediante la redirección entre una y otra aplicación. 

Demo SSO: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso) 

Configuración cacheLocation 

```
1
```

```
cacheLocation: ‘LocalStorage’

```
|  |  |

Para esta PoC, se tiene los valores insertados en el proyecto, dependerá de la mesa en la implementación de SSO el uso de funciones apropiadas y que se adapten al flujo de su desarrollo. A continuación, lo que se verá en la demo en el proyecto del puerto 4200: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
    window.onload = function () {
      if (location.href.match(/dni/)) {  
        let login = document.getElementById("login")
        login.click();
      }
    }

    const queryString = window.location.search;
    console.log(queryString);

    const urlParams = new URLSearchParams(queryString);

    const dni = urlParams.get('dni');
    console.log(dni);

    const correo = urlParams.get('correo');
    console.log(correo);

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso.png) 

**Figura 6.** Diagrama de flujo SSO Azure Active Directory B2C  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso2.png) 

**Figura 7.** Ejecución de demo en puertos 6420 y 4200 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso3.png) 

**Figura 8.** Prueba SSO accediendo al puerto 4200 

### Soporte:

Comunicarte con Alberto Arenas al correo: [alberto.arenas@telefonica.com](mailto:alberto.arenas@telefonica.com) 

### Enlaces de referencia:

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy](https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy) 

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows](https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows) 
[Previous
              
              
                MicroFrontEnd Single-SPA](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/microfrontend-single-spa/) [Next
              
              
                Azure Signal R](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/az-signal-r/)

---

# SECCION: Lineamientos > Azure Signal R
**Ruta original:** `Lineamientos/Azure Signal R.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/az-signal-r/

# AZURE SIGNAL R

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para la implementación de Signal-R 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
**** | 1.0 | 23/06/2021 | Proyecto de ejemplo para el uso de @microsoft/signalr | Jimy Huacho Dolores |
| # ChatUi |  |  |  |

Este proyecto tiene la finalidad de demostrar el uso de la librería **@microsoft/signalr**.
Link del repositorio
[https://bitbucket.org/telefonica-peru/ng-genesis-example-signar](https://bitbucket.org/telefonica-peru/ng-genesis-example-signar) 

🚧🛑🛑🛑🛑🛑🛑🛑 

**OJO**! 

Al momento de realizar este proyecto se uso Angular 10 ya que la versión 11 y 12 tenian problemas con la librería **@microsoft/signalr** y la versión de webpack 5. 

🛑🛑🛑🛑🛑🛑 

## Configuración de proxy en Angular

Debido a que los navegadores tienen la política de CORS y además estamos intentando golpear un servicio desde un dominio diferente, tenemos que crear un proxy para poder tunear la petición y de esa manera realizar nuestras pruebas en local, OJO esto solo es para la etapa de desarrollo, no se debe de usar en un despliegue a producción . 

### Archivo proxy.conf.json

```
1
2
3
4
5
6
7
8
```

```
{
  "/genesis/api/v1/notifications/*": {
    "target": "https://aks-genesis-ingress-dev.eastus2.cloudapp.azure.com",
    "secure": false,
    "logLevel": "debug",
    "changeOrigin": true
  }
}

```
|  |  |

### Agregar el archivo proxy dentro del angular.json

Debe de agregar la ruta en el atributo **proxyConfig** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
      "serve": {
          "builder": "@angular-devkit/build-angular:dev-server",
          "options": {
            "browserTarget": "chat-ui:build",
            "proxyConfig": "proxy.conf.json"
          },
          "configurations": {
            "production": {
              "browserTarget": "chat-ui:build:production"
            }
          }
        },

```
|  |  |

## Metodo Connect

Este metodo init se encargara de iniciar la conexión con el Hub del SignalR, se debe de pasar un identificador para que pueda ser registrado en el Hub y con esto poder enviar mensajes a usuarios especificos, en este ejemplo lo ponemos de manera obligatoria para cumplir con los fines demostrativos, pero debe tener en cuenta que es opcional a nivel de API, es decir lo deben de controlar desde un API Rest, para más información lean [https://github.com/Azure/azure-signalr/blob/dev/docs/rest-api.md](https://github.com/Azure/azure-signalr/blob/dev/docs/rest-api.md) 

```
1
2
3
```

```
  public connect = (idUser: string) => {
    this.startConnection(idUser);
  };

```
|  |  |

Dentro del metodo se invocara a la función **getConnection** donde se prepara el builder haciendo uso de la librería **@microsoft/signalr**. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
   private getConnection(idUser: string): HubConnection {
    const url = this.connectionUrlHub + idUser;
    return new HubConnectionBuilder()
      .withUrl(url)
      .configureLogging(LogLevel.Debug)
      .build();
  }

  private startConnection(idUser: string) {
    this.hubConnection = this.getConnection(idUser);

    this.hubConnection
      .start()
      .then(() => console.log('connection started: '))
      .catch((err) =>
        console.log('error while establishing signalr connection: ' + err)
      );
  }

```
|  |  |

Algo que deben tener en cuenta dentro de la función **getConnection** es que al retornar un **HubConnectionBuilder** pasamos una URL en el método **withUrl**, esa URL debe ser la que inicie el **"negotiate"** con SignalR, a nivel de Java el código se ve asi: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
   @PostMapping("/signalr/negotiate")
   @ApiOperation(produces = MediaType.APPLICATION_JSON_VALUE,
            value = "Crea una session SignalR",
            notes = "se crea una session por salesId",
            response = SignalrResponse.class)
    @ApiResponses(value = {
    @ApiResponse(code = 200, message = "Conexion realizada correctamente", response = SignalrResponse.class),
    @ApiResponse(code = 500, message = "Error inesperado del sistema revisar CORS o anotaciones del nginx")})
    public SignalrResponse negotiate(@RequestParam(value = "id", required = false) String id) {
        String hubUrl = signalRServiceBaseEndpoint + "/client/?hub=" + hubName;
        String accessKey = generateJwt(hubUrl, id);
        return new SignalrResponse(hubUrl, accessKey);
    }

```
|  |  |

El endpoint **/signalr/negotiate** lo tenemos definido en la variable **connectionUrlHub** 

```
1
```

```
 private connectionUrlHub = 'genesis/api/v1/notifications/signalr/?id=';

```
|  |  |

Pero notaran que no tiene el **"/negotiate"**, esto es porque la librería **@microsoft/signalr** es quien lo agrega, nosotros solo agregamos el parámetro, tengan en cuenta eso. 

## Recepción y envió de mensajes

El método **sendMessageToApi** se encargara de enviar los datos al endpoint **genesis/api/v1/notifications/messages*. 

```
1
2
3
4
5
6
7
```

```
  sendMessageToApi(message: chatMesage) {
    return this.http
      .post(this.apiUrl, message)
      .pipe(
        tap((_) => console.log('message sucessfully sent to api controller'))
      );
  }

```
|  |  |

La función **newMessages** se encargara de recepcionar los mensajes enviados, para ello usamos el metodo **"on"** del **hubConnection** 

```
1
2
3
4
5
```

```
newMessages = new Observable<chatMesage>((observer) => {
  this.hubConnection.on("newMessage", (data: chatMesage) => {
    observer.next(data);
  });
});

```
|  |  |

Dentro del método **"on"** deben de colocar el nombre del método que este definido en el backEnd para este ejemplo se llama **newMessages**. 

Aqui se deja un extracto del código Java, dentro de **.body** definimos el método. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
```

```
    @PostMapping("/messages")
    @ApiOperation(produces = MediaType.APPLICATION_JSON_VALUE,
            value = "Endpoint que recibe los mensajes de cualquier subcriptor a la session creada",
            notes = "se identifica a la session por salesId")
    public void sendMessage(@RequestBody SignalrRequest message) {
        String userId = message.getToId();
        String hubUrl = signalRServiceBaseEndpoint + "/api/v1/hubs/" + hubName + (userId != null ? "/users/" + userId : "");
        String accessKey = generateJwt(hubUrl, userId);

        Unirest.post(hubUrl)
                .header("Content-Type", "application/json")
                .header("Authorization", "Bearer " + accessKey)
                .body(new SignalRMessage("newMessage", new Object[]{message}))
                .asEmpty();
    }

```
|  |  |

---

# SECCION: Lineamientos > Tracking con Google Analytics
**Ruta original:** `Lineamientos/Tracking con Google Analytics.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/tracking-google-analytics/

# TRACKING CON GOOGLE ANALYTICS

En el presente documento se describirán los lineamientos para hacer el tracking a los request y response de los servicios utilizados en las diferentes mesas. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/08/2021 | Versión inicial | Samuel Ospina |
| 2.1 | 31/08/2021 | Ajustes | Richard Pantoja |

## 2. PROPÓSITO

En el presente documento se describirán los lineamientos para hacer el tracking a los request y response de los servicios utilizados en las diferentes mesas que Arquitectura de Digital soporta. 

## 3. OBJETIVOS

Poner el práctica las métricas desarrolladas en el ambiente de producción para medir la cantidad de errores que están ocurriendo en producción. Cuáles son los módulos mas defectuosos y los que menos caídas reportan para tomar decisiones correctivas y estratégicas. 

## 4. VERSIONAMIENTO DE LAS APLICACIONES Y LIBRERIAS

En el proyecto el nombramiento de las aplicaciones paquetes de Front se estableció con la siguiente estructura **lg-nombre-versionamiento.** 

- **lg:** es para identificar el lenguaje de desarrollo de la librería Angular (ng), React(rt), JavaScript (va).
  - **nombre:** es el nombre único de la librería.
  - **versionamiento:** este se trata a continuación. 

Para el nombramiento de las nuevas versiones de cada aplicativo o librería se utilizará el versionamiento semántico propuesto por SemVer en su versión 2.0.0 ( **[https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)** ). 

**SemVer** propone utilizar **X.Y.Z** para el versionamiento de la siguiente forma: 

- **X: Versión major.** Utilizado cuando se introducen cambios que no son compatibles con versiones anteriores. 
- **Y: Versión minor.** Utilizado cuando se añaden nuevas funcionalidades y no se rompe la compatibilidad. 
- **Z: Versión patch.** Corrección de errores compatible con versiones anteriores. 

Lista de cambios que pueden implicar **versionamiento nivel 1** , cambios no retro compatibles: 

- Eliminar operaciones o acciones sobre un recurso. 
- Añadir nuevos parámetros de entrada o salida obligatorios. 
- Modificar parámetros de entrada o salida de opcional a obligatorio. 
- Modificar parámetros en operaciones (verbos sobre recursos) ya existentes. 

Lista de cambios que pueden implicar **versionamiento nivel 2** , cambios retro compatibles: 

- Añadir nuevas operaciones al servicio. Es decir, nuevas acciones sobre el recurso (PATCH, POST). 
- Añadir parámetros de entrada o salida opcionales a peticiones sobre recursos ya existentes. 
- Modificar parámetros de entrada o salida de obligatorios a opcionales. 
- Añadir nuevas propiedades en la representación de un recurso que nos devuelve el servidor. 

Lista de cambios que pueden implicar **versionamiento nivel3** , corrección de errores: 

- Corrección de bugs. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/tracking-google-analytics/lineamientos-a-5.PNG) 

### 4.1. Peridiocidad

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/tracking-google-analytics/lineamientos-a-6.PNG)

---

# SECCION: Lineamientos > Grabador de audio
**Ruta original:** `Lineamientos/Grabador de audio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/audio-record/

# GRABADOR DE AUDIO

En el presente documento se describe el funcionamiento de la solución para grabar audio. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/10/2020 | PoC Grabador de audio | Joan Peramas |
| 1.1 | 01/10/2021 | Actualización de repositorio de descarga | Fabio Colan |
| 1.2 | 24/02/2022 | Agregando variables para la conexion al Blog Storage | Fabio Colan |
| 1.3 | 18/07/2022 | Renombrar audio | Fabio Colan |
| 1.4 | 21/10/2022 | Eventos del gabador hacia el socket | Fabio Colan |

## 2. DESCARGA Y EJECUCIÓN

Descargar la aplicación, se encuentra en un archivo zip, en el siguiente enlace. 

[https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/Edw-pxsiY3VFpS4v006IrdQBWYxNmS6YTHQwVDYd-qRBoA?e=6LHNVI](https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/Edw-pxsiY3VFpS4v006IrdQBWYxNmS6YTHQwVDYd-qRBoA?e=6LHNVI) 

Una vez descargado el archivo zip, al descomprimir, la carpeta tendrá una estructura igual a la de la imagen inferior, donde encontrarán el ejecutable: 

**tdp-audio_recorder.exe** 

El cual iniciará la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-1.PNG) 

## 3. USO DE LA APLICACIÓN

El activo tiene 3 botones los cuales ejecutan las siguientes acciones: 

- **Iniciar grabación**: Inicia la grabación del audio 
- **Detener grabación**: Detiene la grabación del audio y alista el audio para el proceso. 
- **Procesar y guardar audio**: Procesa el audio en el formato definido en el archivo **config.yml**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-2.PNG) 

También la aplicación guardará este audio procesado dentro de la carpeta **/media** la cual se creará en la raíz de la aplicación y usted puede hacer uso de este audio para reproducirlo en cualquier otro reproductor de audio mp3. 

Si en el archivo **config.yml** esta definido la propiedad **azureConnectionString** y **azureContainerName** el audio guardado en la carpeta **/media** se subira el audio al Blog Sotorage. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-3.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-4.PNG) 

## 4. COMUNICACIÓN VIA SOCKET

La aplicación de escritorio se puede suscribir a un canal de comunicación vía socket para escuchar y emitir eventos, para de esta manera poder disparar las acciones de la aplicación como **iniciar grabación, detener grabación y procesar y guardar audio** de manera remota por ejemplo desde una web app u otro cliente suscrito al socket. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-5.PNG) 

### 4.1 Configuración

Para lo cual se debe crear un archivo llamado **config.yml** en la raíz de la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-6.PNG) 

Dentro del cual se debe agregar las siguientes variables de configuración en el formato **yalm** : 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-7.PNG) 

**userId**: Identificador del usuario que utiliza la aplicación de escritorio, por ejemplo puede ser el correo de la persona u otro identificador, debe ser el mismo que el de la aplicación conectada al socket. 

**socket**: URL del socket, a la cual se suscribirá la aplicación de escritorio. 

**azureConnectionString**: Cadena de conexión String del blog storage. 

**azureContainerName**: Nombre de la contenedor donde se almacenaran los audios. 

**formatAudio**: Extensión del audio, mp3,  wav,... 

**nameAudio**: Nombre del audio. 

**lengthName**: Parametro para definir la longitud del nombre que se le agregara despues del nombre del audio. 

**start**: Inicio del correlativo para el nombre. 

### 4.2 Eventos

Los eventos que escucha la aplicación desde el socket son: 

**start**: Este evento dispara la acción de **iniciar la grabación**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-btn-start.jpg) 

**stop**: Este evento dispara la acción de **detener la grabación**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-btn-stop.jpg) 

**proccess**: Este evento dispara la acción de **procesar y guardar audio**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-btn-process-save.jpg) 

Los eventos que emite la aplicación al socket atravez del escucha **"response"** son: 

**open**: Evento que se dispara cuando se abre la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-open.jpg) 

**start**: Evento que se dispara cuando se inicia la grabación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-start.jpg) 

**stop**: Evento que se dispara cuando se detiene la grabación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-stop.jpg) 

**save**: Evento que se dispara cuando se guarda la grabación en la carpeta **/media**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-save.jpg) 

**size**: Evento que se dispara luego de guardar la grabación en la carpeta **/media**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-size.jpg) 

**upload**: Evento que se dispara cuando se sube la el audio al Blog Sotorage en la carpeda **/azureContainerName** definida en el archivo **config.yml**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-upload.jpg) 

**error**: Evento que se dispara cuando sucede un error en la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-error.jpg) 

**close**: Evento que se dispara cuando se cierra la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-close.jpg) 

## 5. COMUNICACIÓN DESDE UNA WEB APP

Desde una WEB APP podemos enviar eventos a través del socket hacía la aplicación de escritorio, como se vio en el punto 3, la aplicación de escritorio escucha los eventos: **start**, **stop** y **process**. 

Lo primero que debemos hacer es suscribirnos al socket desde nuestra web app para poder iniciar la comunicación. 

Si nuestra WEB APP esta echa en angular podemos usar **ngx-socket-io**, el cual debemos instalar en nuestro proyecto a través de npm, y quedaría así nuestro **package.json**: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-11.PNG) 

Luego configuramos el archivo **app.module.ts**, en el cual definimos la URL y el puerto del socket, que deberá ser el mismo que usamos en la configuración de la aplicación de escritorio (punto 3). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-12.PNG) 

Con esto ya tendríamos configurado el socket en nuestra WEB APP, ahora solo quedaría comunicarnos con nuestro grabador de audio a través del socket usando los eventos que escucha el grabador de audio. 

Por ejemplo, dentro de nuestra web app tendríamos acciones que ejecutarían métodos como los siguientes: 

**Iniciar grabación** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-13.PNG) 

**Detener grabación** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-14.PNG) 

**Procesar y guardar audio** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-15.PNG) 

**Recibir respuesta del grabador** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-16.PNG) 

## 6. Socket local

Para comunicar la WEB con el Grabador de audio es necesario ejecutar el socket local, este se ejecutara en el puerto 3000 para ello descargar la aplicación en el siguiente link 

[https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/ET0BGcUEnIlEnYiEVO0kcWABWkUVhaZJ2UUYYY3qwGy-jQ?e=gLat4g](https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/ET0BGcUEnIlEnYiEVO0kcWABWkUVhaZJ2UUYYY3qwGy-jQ?e=gLat4g) [Previous
              
              
                Tracking con Google Analytics](https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/tracking-google-analytics/)

---

# SECCION: Lineamientos > 1. CONTROL DE VERSIONES DEL DOCUMENTO
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 2. Propósito
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 3. Activo de adherencia Frontend
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)

---

# SECCION: Lineamientos > 3.1. Configuración
**Ruta original:** `Lineamientos/3.1. Configuración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/frontend/guideline/adherency/

# ACTIVO DE ADHERENCIA FRONTEND

En el presente documento se describirá la configuración de activo de adherencia frontend. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 17/02/2021 | Activo de adherencia Frontend | Jimy Huacho |
| 1.1 | 06/04/2021 | Añadido al portal de AD | Joan Peramas |

## 2. Propósito

El propósito de este documento es describir la confgiración del activo de adherencia frontend. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/adherency/oauth20.PNG) 

## 3. Activo de adherencia Frontend

El activo de adherencia frontend es una libreria que se encarga de leer los archivo de su aplicación frontend (angular o react) con la finalidad de obtener metricas respecto a los activos de frontend de arquitectura digital que se usan en el proyecto. 

### 3.1. Configuración

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo: 

**PASO 1**
Añadir al dev.flow el paso de **scanstatic**: 

```
1
```

```
dev.flow=token,prepare,scanstatic,build,delivery

```
|  |  |

**PASO 2**
Añadir debajo la configuración del paso: 

```
1
2
3
```

```
# scanstatic
dev.stages.scanstatic.type=code
dev.stages.scanstatic.command=npm run tdp-scan

```
|  |  |

**PASO 3**
Abrir el archivo **package.json** e instalar la libreria **@tdp/parse** y en la seccion de script debe tener lo siguiente: 

```
1
2
3
4
5
6
7
8
9
```

```
"scripts": {
  ...
  "tdp-scan": "tdp-parse scan --project angular"
},
...
"dependencies": {
  ...
  "@tdp/parse": "^1.0.3",
}

```
|  |  |

El flag **--project** indica el framework o libreria de javascript que esta usando su proyecto, por ahora solo son "angular o react" 

**PASO 4**
Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo y validar que el paso de **scanstatic** paso correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/adherency/scanstatic-1.png)