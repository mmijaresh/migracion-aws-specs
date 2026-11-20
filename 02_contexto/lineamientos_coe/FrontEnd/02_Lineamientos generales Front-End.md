---
title: "Lineamientos generales Front-End"
module: "FrontEnd"
source_html: "02.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# Lineamientos generales Front-End[](02_Lineamientos%20generales%20Front-End.md)

Fecha: 13-02-2021 22:00

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de aplicaciones para los diferentes canales de Telefónica. Estos activos están organizados en componentes web, publicados en una guía que muestra las características del componente, su parametrización y adaptabilidad a los diferentes navegadores y las funcionalidades requeridas. Adicionalmente fueron habilitadas las interfaces de comando para la creación de proyectos base.

## 1. Control de versiones del documento[](02_Lineamientos%20generales%20Front-End.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/05/2019 | Versión inicial | Samuel Ospina |
| 2.1 | 26/08/2019 | Ajustes | Samuel Ospina |
| 2.2 | 20/11/2019 | Nomenclatura de Librería, Componentes, Core y Common | Samuel Ospina |
| 2.3 | 12/12/2019 | Ajustes | Jose Napa |
| 2.4 | 16/01/2020 | Actualización de librería de componentes, Core y Common, Ajustes | Jose Napa |
| 2.5 | 02/03/2020 | Actualización de librería de componente, Actualización de CLI | Jose Napa |
| 2.6 | 18/03/2020 | Solución de errores en la instalación | Samuel Ospina |
| 2.7 | 29/04/2020 | Trazabilidad de aplicaciones y ajustes | Annie Azaña |
| 2.8 | 21/09/2020 | Actualización de componentes y artefactos, se agrega enlaces para el uso de interceptores | Jimy Huacho |
| 2.9 | 12/11/2020 | Se agrega Chrome Headless para el uso de Karma ya que PhantomJS dejo de tener soporte desde el año 2018 y no soporta ECMAScript6 | Jimy Huacho |
| 3.0 | 02/12/2020 | Estrategia Ouath2.0 | Joan Peramás |
| 3.1 | 02/12/2020 | Implementación de Login Azure Active Directory B2C | Annie Azaña |
| 3.2 | 02/12/2020 | Sonar | Joan Peramás |
| 3.3 | 17/02/2021 | Activo de Adherencia y Consideraciones en el desarrollo de aplicaciones web y movil | Jimy Huacho |
| 3.4 | 17/02/2021 | SSO Azure Active Directory B2C | Annie Azaña |
| 3.5 | 05/05/2021 | Archivos y configuraciones necesarias para el funcionamiento con DevOps | Jimy Huacho |
| 3.6 | 05/05/2021 | Eliminación del modulo Web push notification | Jimy Huacho |
| 3.7 | 06/07/2022 | Actualización de repositorios | Fabio Colan |

## 2. Propósito[](02_Lineamientos%20generales%20Front-End.md)

El propósito de este documento es recopilar las diferentes reglas, lineamientos y descripción de los activos de Arquitectura Frontend inmersos en Arquitectura Digital. Este documento está dirigido a los arquitectos y demás personal técnico que requiera realizar diseños y construcción de soluciones.

## 3. Overview Arquitectura Frontend[](02_Lineamientos%20generales%20Front-End.md)

Esta arquitectura se orienta en la definición e implementación de herramientas para la construcción de canales (aplicaciones web, PWA, híbridas y nativas), de forma estándar, aprovechando los habilitadores tecnológicos actuales junto con buenas prácticas del mercado, buscando generar valor a los equipos de desarrollo y al negocio poniéndole a su disposición herramientas para la evolución de los servicios que ofrece.

## 4. Framework Génesis[](02_Lineamientos%20generales%20Front-End.md)

### 4.1. Principios para el uso de la arquitectura[](02_Lineamientos%20generales%20Front-End.md)

El desarrollo y evolución de la arquitectura y el cómo debe ser utilizada, se basa en un enfoque llamado Atomic Design. Este enfoque metodológico busca la generación de sistemas de diseño dinámicos, partiendo de conceptos como el átomo, moléculas y organismos. El átomo (al igual que en los materiales), es la unidad más pequeña para diseñar y al unirse con otros átomos, crean moléculas, que en conjunto crearán organismos que pueden llegar a ser complejos, tal como se muestra en la siguiente figura:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/general-guid/lineamientos-a-1.png)

**Figura 1.** Enfoque metodológico – Atomic Design

Basado en estos principios, para utilizar la arquitectura se deberá:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/general-guid/lineamientos-a-2.PNG)

**Figura 2.** Aplicación del enfoque metodológico – Atomic Design

### 4.2. Definición de la arquitectura[](02_Lineamientos%20generales%20Front-End.md)

Esta arquitectura plantea los siguientes componentes:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/general-guid/lineamientos-a-3.PNG)

**Figura 3.** Componentes de la arquitectura Frontend – Framework Génesis

Este modelo en su primera versión no incluye una capa superior de experiencia y comunicación hacia el usuario final, estructurado como sistema. Sin embargo, esta arquitectura ofrecerá unas bases sólidas para este sistema, evolucionando y homologando la experiencia del cliente.

### 4.3. Componentes de la arquitectura[](02_Lineamientos%20generales%20Front-End.md)

De acuerdo con la definición de la arquitectura, se detallan los siguientes componentes:

- **Frameworks y librerías** se refiere a las herramientas más usadas y potentes del mercado, que permiten el desarrollo de las vistas, formularios, componentes web y cualquier elemento requerido por esta capa. En específico: Angular, Stencil, React, Ionic, Native Script, entre otros, son las tecnologías ubicadas en este bloque.

- **Componentes comunes (commons):** aquí se implementará los componentes del core con el propósito de ser implementado en cada framework de desarrollo, es decir que cada framework de desarrollo amerita tener su propio commons, una para Angular, React y Vue. Tambien puede incluir componentes propios desarrollados por el framework.

- **Componentes web:** se refiere a una guía de componentes webs, como botones, campos de texto, modales, avatars, entre otros. Los componentes soportan los diferentes browsers y dispositivos donde se pueda ejecutar la aplicación. El componente puede ser importado al proyecto de desarrollo y combinarse con otros componentes para construir una funcionalidad completa.

- **Core:** se refiere a las capacidades que deben ser estandarizadas dentro de la arquitectura para optimizar el uso de los recursos como los son: Storage Manager, State Manager, Debug, Auditorías, Autenticación, Autorización, Analíticas, etc. Al tener estos componentes disponibles, los equipos de desarrollo se enfoquen en capacidades de negocio generándolas con mayor rapidez.

**¿Por qué usar esta Arquitectura?**
- Estandarización de los elementos de software y hardware que permiten garantizar su debido uso y con proyección de crecimiento.
- Ofrece herramientas que abstraen a los equipos de desarrollo, de tareas y decisiones complejas para darle foco a las funcionalidades de negocio, ofreciendo valor lo más pronto posible.
- Garantiza una experiencia de usuario homologada entre las diferentes aplicaciones.
- El mantenimiento de las aplicaciones es más simple dado que los componentes son atómicos y funciones específicas.

### 4.4. Detallando la arquitectura[](02_Lineamientos%20generales%20Front-End.md)

#### 4.4.1. Framework[](02_Lineamientos%20generales%20Front-End.md)

Basado en las herramientas actuales del mercado con proyección a largo plazo, es posible tomar en consideración las siguientes tecnologías:

1. 

**Node.Js**. Esta herramienta se ha convertido en la base para el desarrollo de aplicaciones por su extensa cantidad de paquetes listos para usar en tus aplicaciones web, webApp, híbridas y también nativas.

2. 

**Angular**. Es un framework completo para desarrollar aplicaciones SPA (Single Page Applications) con patrones de diseños implícitos como inyección de dependencias, rutas, lazy loading, eventos, entre otros. También nos presenta un entorno para generar los distribuibles de forma óptima para producción.

3. 

**Ionic**. Es un framework de desarrollo basado en angular con componentes listos para desarrollar interfaces de usuarios responsive como también aplicaciones híbridas. También puede generar distribuibles por plataforma móvil (Android y iOS).

4. 

**Stencil**. Es una librería para desarrollar webComponents que a su vez son compilados a webElements lo cual permite que estos componentes sean reutilizados en cualquier framework (Angular, Ionic, Vue, etc.) o sin framework.

Se debe tomar en consideración que la selección del framework debe utilizar como lenguaje de desarrollo TypeScript debido a que el tipado de datos nos permite definir los contratos de comunicación entre componentes. Y que además semánticamente es más fácil de entender lo que el programador desea hacer.

El IDE de desarrollo, puede ser de libre elección, pero debe tener soporte para TypeScript; por lo cual, se recomienda utilizar Visual Studio Code ya que posee plugins de verificación activa de sintaxis. En el caso que sea *Visual Studio Code* utilizar los siguientes plugins: Tslint, Codemetrics, opcional GitLens.

#### 4.4.2. Componentes comunes[](02_Lineamientos%20generales%20Front-End.md)

Una vez iniciada una nueva aplicación con el CLI se deben seguir las siguientes prácticas, las cuales deben ser comunes en los equipos y proyectos de desarrollo.

1. **Nomenclatura de artefactos de programación**
Para incrementar la eficiencia y la lectura de elementos que conforman la aplicación, esta debe tener una nomenclatura de nombres estándar, para mantener la consistencia entre equipos de desarrollos y empresas proveedoras.

Además, permitirá ubicar los archivos de manera rápida para su mantenimiento y a continuación se establecerán las reglas básicas para nombrar los archivos y el contenido de estos.

- **Regla 1:** Los nombres de archivos deben tener dos partes, el nombre y el tipo de artefacto que este representa o contiene dentro, separado por un punto .
 Ejem. payment.service.ts

- **Regla 2:** Si el nombre del archivo es un poco más grande debe estar separado con un guión -. Ejem. payment-type.service.ts

- **Regla 3:** Dentro del archivo colocar el símbolo o el nombre del artefacto seguido del tipo de artefacto que se colocó en el archivo. Ejem.

```
```

```
```

| 1 2 3 | @Component({ ... }) export class PaymentService { }  @Component({ ... }) export class PaymentTypeService { } |
| --- | --- |

- **Regla 4.** No utilizar sufijo para nombrar los artefactos. Ejemplos de acuerdo con los artefactos a utilizar:

| Artefacto | Símbolo + tipo camelCase | Archivo | Selector |
|-|-|-|
| Módulos | `@NgModule({ ... }) export class AppModule`| app.module.ts | |
| Módulos | `@NgModule({ ... }) export class CredictCardModule` | creditcard.module.ts | |
| Componentes | `@Component({ ... }) export class AppComponent { }` | app.component.ts | app-component |
| Componentes | `@Component({ ... }) export class AddCreditCardComponent { }` | add-credit-card.component.ts | add-credit-card |
| Directivas | `@Directive({selector: 'validateCreditCard' }}) export class ValidateCreditCardDirective { }` | validate-credit-card.component.ts | validateCreditCard |
| Pipes | `@Pipe({ name: 'formatCreditCard'}) export class FormatCreditCardPipe implements PipeTransform { }` | format-credit-card.pipe.ts | formatCreditCard |
| Service | `@Injectable() export class CredictCardService{ }` | creditcard.service.ts ||

1. **Nomenclatura de artefactos de programación**

- **Regla 1:** Las clases deben ser nombradas con formato PascalCase; es decir, la primera letra en mayúscula.

- **Regla 2:** Las interfaces deben ser nombradas con formato PascalCase; es decir, la primera letra en mayúscula y después camelCase. Colocar una I al inicio de la palabra.

- **Regla 3:** Las constantes deben ser nombradas con formato camelCase, comenzando con la palabra const en minúscula.

| Ejemplos | Bien | Mal |
| --- | --- | --- |
| Clases | `export class ExceptionService { constructor(){ } }` | `export class exceptionService { constructor() { } }` |
| Interfaces | `export class ICreateCreditCard { constructor(){ } }` | `export class createCreditCard { constructor() { } }` |
| Constantes | `const amountMax = 5000;` | `const AmountMax = 5000;` |
| Constantes | `const creditCardType = 'VISA'` | `const CreditCardType = 'VISA'` |

1. **Estructura de carpetas para proyecto**

La estructura de las carpetas es realizada por Modulo de Negocio y no por características, esto permite identificar que Módulos de negocio tiene la aplicación y que los archivos que contiene son los correspondientes a ese Módulo.

La siguiente estructura es un estándar(independientemente de las demas carpetas que te puede generar el framework o librería de javascript), consecuencia de las experiencias de los diferentes proyectos que se ha tenido:

|  |  |  |
| --- | --- | --- |
| **commons** | → | En esta carpeta estarán todos los artefactos que serán utilizados en los diferentes módulos de negocio de la aplicación |
| **components** | → | Componentes globales reutilizables, deben estar modularizados |
| **directives** | → | Directivas globales |
| **pipes** | → | Pipes globales |
| **services** | → | Servicios globales |
| **http** | → | Servicios globales que realizan o tiene que ver solo con consumo de APIS HTTP, esta carpeta esta dentro de **"services"** |
| **local** | → | Servicios globales que realizan para logica interna de la aplicación, esta carpeta esta dentro de **"services"** |
| **guards** | → | Guards globales de las rutas |
| **validators** | → | Validadores globales de formularios reactivos |
| **models** | → | Modelos globales de los contratos de comunicación entre componentes |
| **constants** | → | Constantes globales para todos los componentes |
| **enums** | → | Enum globales utilizados en los componentes |
| **statics** | → | Archivos que exponen variables, métodos o funciones estáticas, su valor nunca cambiara. |
| **business** | → | En esta carpeta organizará todos los módulos de negocio que contenga nuestra aplicación. |
| **-flow** | → | Esta carpeta hace referencia a nuestros flujos de negocio,no olvide que debe ir la palabra **-flow**. |
| **commons** | → | Carpeta que contendrá diferentes artefactos comunes al módulo de negocio |
| **directives** | → | Directivas del módulo |
| **pipes** | → | Pipes del módulo |
| **services** | → | Servicios del módulo |
| **guards** | → | Guards del módulo |
| **validators** | → | Validadores del módulo |
| **models** | → | Modelos del módulo |
| **constants** | → | Constantes del módulo |
| **enums** | → | Enum del módulo |
| **views** | → | Carpeta que contendrá todas las páginas navegables de nuestro módulo |
| **mock** | → | Carpeta que contendrá todas los archivos mockup |

**Ejemplo:**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 | ├── mock │   ├── mock-user.json ├── cfg │   ├── devops.properties   │   └── sonar.properties ├── src │   ├── commons │   │   ├── components │   │   ├── directives │   │   ├── pipes │   │   ├── services │   │   │    ├── http │   │   │    ├── local  │   │   ├── guards │   │   ├── validators │   │   ├── models │   │   ├── constants │   │   ├── enums │   │   └── static │   ├── business │   │   │── sales-flow │   │   │    ├── commons  │   │   │    ├── sales  │   │   │    ├── purchase-order │   │   │    ├── views │   │   │    │   ├──sales-page │   │   │── production-flow │   │   │    ├── commons  │   │   │    ├── selection  │   │   │    └── transformation |
| --- | --- |

Tenga en cuenta que cuando creen las carpetas de los flujos de negocio, cada flujo puede tener sus cosas **“comunes”** para cada flujo entonces debe existir la carpeta **“commons”**, y asi con los demás componentes, si al momento de crear un componente se necesitan otros archivos y configuraciones y son únicos para ese componente entonces también debe agregarse todo eso en su carpeta **“commons”**.

1. **Aceleradores de aplicaciones CLI (Common Line Interface)**

El TDP-CLI es una aplicación desarrollada en NODE.js, tiene varios propósitos tales como: levantar un Mock Server, crear proyectos, (microservicios, web app en angular, custom elements en angular), con su scaffold ya optimizado.

Para instalar éste CLI se debe tener los siguientes prerrequisitos: **node.js (14.x.x LTS) + NPM**

Luego, se debe solicitar a la mesa de Arquitectura Digital el usuario para configurar el. npmrc para poder tener acceso al artifactory.

Una vez obtenido el usuario, abrir la consola de comando y ejecutar:

- **npm config edit open**

Una vez dentro del editor de texto, pegar el contenido entregado por la mesa de Arquitectura Digital, guardar y cerrar.

Luego colocar:

- **npm install -g @tdp/tdp-cli@latest**

En caso de detectar algún error en la ejecución de la instalación del CLI (dependencia nodegit) revisar la instalación de los módulos Python y VsBuildTools ejecutando el comando:

- **npm install --global --production windows-build-tools**

También puedes instalarlo por separado. Python 3.8, `vs\_BuildTools`.

En caso de presentar un error de instalación con el código de UNNEXPECTED END OF JSON, ejecutar el comando:

- **npm cache clean --f**

Para correr el CLI:

- **tdp <comando>**

Luego aparece la siguiente consola, en donde podemos ejecutar las opciones que deseemos:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/general-guid/lineamientos-a-4.png)

**Figura 4.** TDP – CLI 1.1.56

#### 4.4.3. Componentes web[](02_Lineamientos%20generales%20Front-End.md)

Este activo fue desarrollado con Stencil, un compilador de componentes web a elementos web para que estos puedan ser utilizados dentro de cualquier Framework, llámese Angular, React y Vue.

Para instalar esta app se debe tener los siguientes prerrequisitos: _ **node.js + NPM** _

Asimismo, se cuenta con dos librerías disponibles. Se pone a disposición dos webs donde encontrarán la información sobre instalación y uso de los componentes web de las librerías disponibles.

- **Línea gráfica actual basada en el CoE Experiencia Cliente:**  [https://scgenesisdesignsystemdevendpointcdn.azureedge.net/home](https://scgenesisdesignsystemdevendpointcdn.azureedge.net/home)

#### 4.4.4. Componentes del core[](02_Lineamientos%20generales%20Front-End.md)

En la siguiente librería tenemos las siguientes clases:

- **Logger:** Clase del core cuyo objetivo es activar y desactivar logs del navegador en determinado momento con el propósito de verificar el comportamiento de intercambio de información. En el siguiente link encontrarán los métodos disponibles y un ejemplo de uso en Angular 2+ y React. [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/logger](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/logger)

- 

**Storage:** Clase del core cuyo objetivo es administrar los recursos de almacenamiento del explorador como LocalSorage, SessionStorage, IndexedDB y Web Sql.

  - **LocalStorage:** [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/localstorage](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/localstorage)

  - **SessionStorage:** [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/sessionstorage](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/sessionstorage)

  - **AsyncStorage:** [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/asyncstorage](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/asyncstorage) 

- **Autenticación:** Clase del core cuyo objetivo es recibir el token de autenticación de tipo JWT y verificar su información. En el siguiente link encontrarán los métodos disponibles y un ejemplo de uso en Angular 2+ y React. [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/authentication](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/authentication)

- **Autorización:** Clase del core cuyo objetivo es verificar según el role del usuario con qué recursos de la interfaz puede interactuar en términos de ver, modificar, actualizar, y eliminar. En el siguiente link encontrarán los métodos disponibles y un ejemplo de uso en Angular 2+ y React. [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/authorization](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/authorization)

- **Analytics:** Clase del core cuyo objetivo es generar una conexión con Google Analytics para poder enviar métricas, eventos, y tracking de páginas. En el siguiente link encontrarán los métodos de Google Analytics y un ejemplo de uso en Angular 2+ y React. [https://scgenesiscpguidedevendpointcdn.azureedge.netprincipal/componentescore/analytics](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/analytics)

- **Cache Storage:** Clase del core cuyo objetivo es almacenar en session storage un cache configurado por tiempo; adicionalmente, lleva un cifrado tipo AES-CBC de 128 y debe ser configurado proporcionando al servicio una llave pública en formato string. En el siguiente link encontrarán los métodos disponibles y un ejemplo de uso en Angular 2+ y React. [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/cachestorage](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/cachestorage)

- **Azure Application Insights:** Clase del core cuyo objetivo es conocer el rendimiento y el uso de su página web. En el siguiente link encontrarán los métodos disponibles y un ejemplo de uso en Angular 2+ y React. [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/azureinsights](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/azureinsights)

- **UUID:** Función que retorna un id UUID, necesario para la trazabilidad de aplicaciones. [https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/uuid](https://scgenesiscpguidedevendpointcdn.azureedge.net/principal/componentescore/uuid)

#### 4.4.5. Componentes Commons[](02_Lineamientos%20generales%20Front-End.md)

La siguiente librería es una extensión de la librería core con el propósito de abstraer el comportamiento a una sola capa para las aplicaciones de Angular y React y mejorar la compatibilidad con las mismas.

| En **Angular** | `npm install @tdp/ng-commons` |
| --- | --- |
| En **React** | `npm install @tdp/rt-commons` |

### 4.5. Consideraciones y lineamientos detallando la arquitectura[](02_Lineamientos%20generales%20Front-End.md)

- Al finalizar cada sprint se deberán haber creados artefactos como:

  - Carpeta del Feature: Cumpliendo la jerarquía, nombre de carpetas y archivos.
  - Artefactos: Correctamente identificados, con una complejidad ciclomática por función no mayor a 13 puntos.
  - Componente: Comunicación entre componente solo padre-hijo-nieto.
  - Unit Test: Cobertura de min 75%.
  - Commits: Realizar commits atómicos.

- 

Se debe hacer uso de la mayor cantidad de componentes web reutilizables, según la funcionalidad a desarrollar. 

  - **Línea gráfica actual basada en el CoE Experiencia Cliente:**  [https://scgenesisdesignsystemdevendpointcdn.azureedge.net/home](https://scgenesisdesignsystemdevendpointcdn.azureedge.net/home)

Con estos componentes es posible crear aplicaciones con un estilo estándar, con diseño responsivo y optimizado en su renderizado, útil para ser usado para las diferentes aplicaciones.

#### 4.5.1 Consideraciones en la estructura del proyecto para el correcto funcionamiento al momento de realizar el despliegue en Jenkis[](02_Lineamientos%20generales%20Front-End.md)

Teniendo en cuenta la **estructura de carpetas para proyecto**, cada proyecto tiene que tener una carpeta de **"enviroments"** y dentro tener los archivos **environment** por cada ambiente de despliegue:

1. environment.dev.ts
2. environment.cert.ts
3. environment.prod.ts

En la sección de scripts del package.json deben tener los siguientes "name scripts" (son obligatorios):

**Ejemplo React:**

```
```

```
```

| 1 2 3 4 5 6 7 | "scripts": {     "start": "env-cmd -f src/environments/environment.dev.ts craco start",     "build:dev": "env-cmd -f src/environments/environment.dev.ts craco build",     "build:prod": "env-cmd -f src/environments/.env.prod craco build",     "build:cert": "env-cmd -f src/environments/environment.cert.ts craco build",     "tdp-scan": "tdp-parse scan --project react"   }, |
| --- | --- |

**Ejemplo Angular:**
Recuerden que la opción **--configuration** toma el nombre que ustedes hayan configurado en su **angular.json** en eset ejemplo es **certification**

```
```

```
```

| 1 2 3 4 5 6 | "scripts": {     "build:dev": "ng build --configuration=development",     "build:prod": "ng build --prod",     "build:cert": "ng build --configuration certification ",     "tdp-scan": "tdp-parse scan --project angular"   }, |
| --- | --- |

### Compilacion en Angular[](02_Lineamientos%20generales%20Front-End.md)

Por lineamientos de DevOps se debe realizar la compilación en una carpeta dist, para ello asegurense que la propiedad **"outputPath"** de su angular.json tenga como valor **"dist"**

***Ejemplo angular.json**

```
```

```
```

| 1 2 3 4 5 | "architect": {                 "build": {                     "builder": "@angular-devkit/build-angular:browser",                     "options": {                         "outputPath": "dist", |
| --- | --- |

No olviden revisar los lineamientos de
 [DevOps](https://ad-tdp.azurewebsites.net/lineamientos/devops) 

#### 4.5.2 Code Quality[](02_Lineamientos%20generales%20Front-End.md)

Es importante mantener una buena calidad de código, por lo cual todos los proyectos deben contar con las siguientes librerías en sus proyectos:
1. Prettier
2. ESLint
3. Husky
4. Lint-staged

Pueden descargar un proyecto base desde el TDP-CLI y ver las configuraciones realizadas, tiene que revisar el **package.json**

##### 4.5.2.1 Prettier[](02_Lineamientos%20generales%20Front-End.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/general-guid/logo_prettier.png)

Prettier es una herramienta que se usa para dar formato a tu código, siendo una de las mejores opciones cuando quieres obtener un estilo de programación consistente tanto en el caso de que trabajes con un equipo como en el caso de que trabajes solo en un proyecto. Además, Prettier soporta una gran cantidad de lenguajes de programación, por lo que es una herramienta todo terreno.

##### 4.5.2.2 ESLint[](02_Lineamientos%20generales%20Front-End.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/general-guid/logo_eslint.png)

ESLint es una herramienta de código abierto enfocada en el proceso de "lintig" para javascript (o más correctamente para ECMAScript). ESLint es la herramienta predominante para la tarea de "limpiar" código javascript tanto en el servidor (node.js) como en el navegador.

Si están usando TSLint, deben saber que está deprecado y no tiene soporte: [https://github.com/palantir/tslint](https://github.com/palantir/tslint). Deben realizar la migración a ESLint.

##### 4.5.2.3 Husky y Git Hooks[](02_Lineamientos%20generales%20Front-End.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/general-guid/logo_husky.png)

**¿Qué son los Git hooks?**

Los Git hooks son scripts que Git ejecutará antes o después de algunas acciones que puedes realizar en tu repositorio, como crear un nuevo commit o subir código a un repositorio.

Para ejecutar estos Hooks se debe usar **Husky** y **lint-staged**,ahora cada vez que hagas un nuevo commit (por ejemplo), podrás ver rápidamente si el código está libre de problemas de linting, errores y si pasa las pruebas unitarias o de integración. Al introducir estas herramientas en tus proyectos, puedes tener mucha más confianza en el código que publicas porque puedes ver más rápido si tiene algún problema que pueda afectar al repositorio sin tener que esperar a que las herramientas de CI te informen de los problemas.

### 4.6. Karma[](02_Lineamientos%20generales%20Front-End.md)

En las versiones anteriores de la base de Angular que se manejaba se hacía uso de PhantomJS, PhantomJS es un navegador web sin cabeza que se puede programar con JavaScript. Se ejecuta en Windows, macOS, Linux y FreeBSD; esta librería ya no tiene soporte desde 2018 además de que no soporta las nuevas versiones de ECMAScript, se deja el enlace para que lo puedan revisar:
[https://github.com/ariya/phantomjs/issues/15344](https://github.com/ariya/phantomjs/issues/15344)

Debido a esto se recomienda el uso de Chrome Headless, en la nueva base de angular ya se encuentra configurado el archivo de Karma para hacer uso de esta librería; recuerden que deben de tener instalado el plugin **karma-chrome-launcher,** se deja el ejemplo:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 | module.exports = function (config) {     config.set({         basePath: '',         frameworks: ['jasmine', '@angular-devkit/build-angular'],         plugins: [             require('karma-jasmine'),             require('karma-chrome-launcher'),             require('karma-jasmine-html-reporter'),             require('karma-coverage-istanbul-reporter'),             require('karma-junit-reporter'),             require('@angular-devkit/build-angular/plugins/karma')         ],         client: {             clearContext: false // leave Jasmine Spec Runner output visible in browser         },         coverageIstanbulReporter: {             dir: require('path').join(__dirname, 'coverage'),             reports: ['html', 'lcovonly', 'text-summary'],             fixWebpackSourcePaths: true         },         junitReporter: {             outputDir: 'coverage',             outputFile: 'sonar-reporter.xml',             useBrowserName: false,             xmlVersion: '1'         },         reporters: ['progress', 'kjhtml', 'junit'],         port: 9876,         colors: true,         logLevel: config.LOG_INFO,         autoWatch: true,         browsers: ['ChromeHeadlessCustom'],         customLaunchers: {             ChromeHeadlessCustom: {                 base: 'ChromeHeadless',                 flags: ['--no-sandbox']             }         },         singleRun: true,         failOnEmptyTestSuite: false,         captureTimeout: 210000,         browserDisconnectTolerance: 3,         browserDisconnectTimeout: 210000,         browserNoActivityTimeout: 210000     }); }; |
| --- | --- |

### 4.7. Sonar[](02_Lineamientos%20generales%20Front-End.md)

#### 4.7.1 Sonar como herramienta de revisión de código[](02_Lineamientos%20generales%20Front-End.md)

Sonar se debe usar como herramienta de revisión automática de código typescript o javascript para detectar bugs, vulnerabilidades y code smells, logrando así calidad en el código. 

El uso de Sonar ya viene definido e integrado en el flujo de los lineamientos de DevOps. Angular y React, ambos se analizan como typescript o javascript no se maneja una configuración especial para alguno de ellos. 

#### 4.7.2 Definiciones relacionadas[](02_Lineamientos%20generales%20Front-End.md)

- 

Quality Gate: Umbral de calidad del código. Establecido en 75%. Puede tener 2 valores: 

  - Passed: Aprobado, paso la puerta de calidad. Para esto se logra la cobertura de test unitarios. 

  - Failed Fallido, no cumple con la puerta de calidad. 

- Bugs: Errores de codificación, deben ser superados. 

- Code Smell: Posible error en el código, debe analizarse el nivel de severidad del posible error en el fragmento de código para poder superarlo. 

#### 4.7.3 Proyectos no alineados al flujo de arquitectura digital[](02_Lineamientos%20generales%20Front-End.md)

Los proyectos que no se encuentren alineados al flujo de DevOps de arquitectura digital, se sugiere instalen sonar en local y contactar a arquitectura digital para poder configurar y alinear las reglas de calidad. 

### 4.8. Activo de Adherencia[](02_Lineamientos%20generales%20Front-End.md)

Se creo una nueva libreria que se encargara de leer los archivo de su aplicación con la finalidad de obtener metricas respecto a los activos de FrontEnd que se usan en el. La configuración la puedes encontrar en el siguiente hipervínculo:

[https://ad-tdp.azurewebsites.net/lineamientos/frontend/adherencia](https://ad-tdp.azurewebsites.net/lineamientos/frontend/adherencia)

### 4.9. Consideraciones en el desarrollo de aplicaciones web y móvil[](02_Lineamientos%20generales%20Front-End.md)

#### 4.9.1. Políticas de privacidad Google[](02_Lineamientos%20generales%20Front-End.md)

En mayo de 2019, Chrome anunció su plan para desarrollar un modelo seguro por defecto para el manejo de cookies. Esta iniciativa destaca la promesa de Chrome de una experiencia de navegación más segura y rápida. El objetivo de Chrome es aumentar la transparencia, la elección y el control. Los usuarios deben saber cómo se les rastrea, quién los está rastreando y las formas de controlar la información compartida. Con la afluencia de preocupaciones de privacidad y posibles ataques entre sitios, Chrome está tomando medidas para proteger a sus usuarios. Estos cambios afectarán drásticamente a los anunciantes, editores o cualquier empresa que dependa de las cookies para dirigirse a su audiencia. Asegúrese de prepararse con anticipación para que sus usuarios no experimenten interrupciones.

A partir del 4 de febrero de 2020, Google Chrome dejo de enviar cookies de terceros en solicitudes entre sitios a menos que las cookies estén protegidas y marcadas mediante un estándar IETF llamado SameSite.

Nuestros amigos de Heroku realizaron un informe genial respecto a este cambio:

[Chrome Changes SameSite Cookie](https://blog.heroku.com/chrome-changes-samesite-cookie) 

**Última actualización:**

8 de enero de 2021:  El comportamiento moderno de SameSite ( SameSite = Lax de forma predeterminada, SameSite = None requiere Secure y  Schemeful Same-Site ) se habilitará de forma predeterminada para Android WebView en aplicaciones destinadas a Android S y versiones posteriores. Las aplicaciones existentes no se verán afectadas hasta que decidan actualizarse para apuntar a Android S. Android S aún no se ha lanzado. Las aplicaciones existentes se pueden probar con el nuevo comportamiento moderno de SameSite alternando el indicador webview-enable-modern-cookie-same-site en la interfaz de usuario del desarrollador .

más información en
 [](https://www.chromium.org/updates/same-site)[https://www.chromium.org/updates/same-site](https://www.chromium.org/updates/same-site) 

#### 4.9.2. Protocolos Ionic[](02_Lineamientos%20generales%20Front-End.md)

En las aplicaciones hibridas de Ionic se puede obtener un error de CORS al intentar loguearse con una API de Azure, cuando eso suceda deberan de verificar si el dominio por defecto de ionic este agregado dentro del proyecto de azure, esta configuración la tiene que hacer desde el portal de Azure, cabe resaltar que este problema ya lo tiene mapeado el equipo de Microsoft, pueden ver el seguimiento de la incidencia en: 

[Support for Ionic chema in cors policy](https://feedback.azure.com/forums/248703-api-management/suggestions/37557523-add-support-for-ionic-scheme-in-cors-policy) 

[Preflight respinse is not successful in capacitor ios platform](https://forum.ionicframework.com/t/preflight-response-is-not-successful-in-capacitor-ios-platform/168433/11) 

## 5. Versionamiento de las aplicaciones y librerías[](02_Lineamientos%20generales%20Front-End.md)

Dirígete al siguiente hipervínculo donde se detalla la manera de realizar el versionamiento de las aplicaciones y librerías.

[https://ad-tdp.azurewebsites.net/lineamientos/frontend/versionamiento-de-las-aplicaciones-y-librerias](https://ad-tdp.azurewebsites.net/lineamientos/frontend/versionamiento-de-las-aplicaciones-y-librerias)

## 6. Trazabilidad en las aplicaciones[](02_Lineamientos%20generales%20Front-End.md)

### 6.1. Generación de un ID correlacional para trazabilidad de logs[](02_Lineamientos%20generales%20Front-End.md)

La generación de un ID correlacional como trazabilidad de logs ayudará al seguimiento de una transacción a lo largo del flujo del proceso. Para esto, se manejan 2 ID de trazabilidad:

- **UNICA-PID** : Identificador que se genera para un proceso de negocio y el cual se utilizará para todas las invocaciones a backends que haya para dicho proceso.
- **UNICA-ServiceId** : Identificador que se genera por cada invocación a un backend.

Adicionalmente, se tiene dos headers obligatorios:

- **UNICA-User** , tomará el valor del usuario tras iniciar sesión.
- **UNICA-Application** , tomará el valor del identificador de tu aplicación.

Si la aplicación no contara con un inicio de sesión, se establecerá un valor por defecto en el archivo de configuración de tu proyecto Frontend.

A continuación, se detallan los headers que se utilizarán en el **request** al invocar a los backend:

**Request**

| Header | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| **UNICA-ServiceId** | string | Si | El valor de este elemento debe ser un identificador único de cada ejecución dentro del contexto de la aplicación consumidora. En cada petición la aplicación consumidora debe generar e informar este valor que deberá ser devuelto en la respuesta con el fin de correlacionar los mensajes de petición y respuesta. A diferencia del elemento PID, donde su valor puede ser compartido entre distintas ejecuciones, el valor de este elemento no pude ser compartido entre ejecuciones, aunque se trate de peticiones al mismo servicio.Patrón:`'[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}'` |
| **UNICA-Application** | string | Si | Identificación del sistema que origina la petición. |
| **UNICA-PID** | string | Si | El valor de este elemento debe ser un identificador único del flujo de ejecución para cubrir funcionalmente las interacciones que se puedan necesitar para completar un proceso o subproceso de negocio, permitiendo al consumidor asociar ejecuciones a varios servicios dentro de la misma unidad funcional. El valor de este elemento deberá ser retornado en la respuesta con el fin de correlacionar los mensajes de petición y respuesta asociados a determinado nivel de agrupación. Por ejemplo, si para realizar alguna tramitación es necesario ejecutar varias operaciones, la aplicación consumidora generará un identificador único que mantendrá vivo en su contexto y que será común en las invocaciones a los servicios implicados.Patrón: `'[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}'` |
| **UNICA-User** | string | Si | Identificador del usuario del sistema y/o subsistema que inicia la petición. |
| **UNICA-ServiceId** | string | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes a nivel de ejecución |
| **UNICA-PID** | string | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes. |

**Interceptores HTTP**

- Angular: [https://angular.io/guide/http#write-an-interceptor](https://angular.io/guide/http#write-an-interceptor)
- React: [https://github.com/axios/axios#interceptors](https://github.com/axios/axios#interceptors)

## 7. Estrategia OAuth 2.0[](02_Lineamientos%20generales%20Front-End.md)

En el siguiente hipervínculo se describe el flujo de la estrategia Oauth 2.0.
[https://ad-tdp.azurewebsites.net/lineamientos/frontend/token-oauth-20](https://ad-tdp.azurewebsites.net/lineamientos/frontend/token-oauth-20)

## 8. Implementación de Login utilizando Azure Active Directory B2C[](02_Lineamientos%20generales%20Front-End.md)

En el siguiente hipervínculo encontrará repositorios de referencia para la configuración, los parámetros que deben provisionarle y el funcionamiento de un inicio de sesión único - SSO.
[https://ad-tdp.azurewebsites.net/lineamientos/frontend/azure-active-directory-b2c](https://ad-tdp.azurewebsites.net/lineamientos/frontend/azure-active-directory-b2c)

## 9. Anexos[](02_Lineamientos%20generales%20Front-End.md)

| NOMBRE | UBICACIÓN |
| --- | --- |
| Azure Active Directory B2C | https://ad-tdp.azurewebsites.net/../azure-active-directory-b2c |
| Versionamiento de aplicaciones y librerías | https://ad-tdp.azurewebsites.net/../versionamiento-de-las-aplicaciones-y-librerias |
| Activo de adherencia frontend | https://ad-tdp.azurewebsites.net/../adherencia |
| Componente grabador de audio | https://ad-tdp.azurewebsites.net/../grabador-de-audio |
| Guía de components web alineado al CoE Experiencia cliente | https://scgenesisdesignsystemdevendpointcdn.azureedge.net |
