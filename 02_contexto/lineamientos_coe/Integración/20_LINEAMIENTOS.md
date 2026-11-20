---
title: "LINEAMIENTOS"
module: "Integración"
source_html: "20.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# LINEAMIENTOS[](20_LINEAMIENTOS.md)

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de los componentes de integración en los diferentes canales de Telefónica basados en una Arquitectura de Digital. Para ello se han desarrollado diferentes componentes cross o especializados, que permitan una mayor eficiencia en la ejecución de componentes como: auditoria, trazabilidad, errores, openapi, etc.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](20_LINEAMIENTOS.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 2.0 | 22/05/2019 | Versión inicial | Jean Quero |
| 2.1 | 07/10/2019 | Manejo de Versiones | Arnoldo Gásperi |
| 2.2 | 23/01/2020 | Diagrama de componentes del framework y del generador cliente del arquetipo del framework. | Alejandro Condori, Alex Mancilla |
| 2.3 | 21/02/2020 | Se agrega nota de configuración para el CLI. | Arnoldo Gásperi |
| 2.4 | 03/03/2020 | Se agregó la sección de calidad de código | Alejandro Condor |
| 2.5 | 20/03/2020 | Se agregan los lineamientos del Config Server. Se agrega lineamientos para proyectos con gradle, agrega reportes de calidad de código con gradle. Se agrega lineamientos de auditoria y headers | Arnoldo Gásperi, Alex Mancilla, Alejandro Condori |
| 2.6 | 29/04/2020 | Se agregó servicio de KeyVault | Daniel Garay |
| 2.7 | 12/05/2020 | Se agregan escenarios de integración | Ernesto Laura |
| 2.8 | 27/05/2020 | Se agregó como configurar el uso del catálogo de errores | Alejandro Condori |
| 2.9 | 15/06/2020 | Se agregó detalle de la versión monorepo, actualización de datos del TDP CLI, Configuraciones del swagger | Alejandro Condori, Cesar Liroy, Paulo Farro |
| 2.11 | 17/09/2020 | Se agregaron nuevas funcionalidades al catálogo de errores | Alejandro Condori |
| 2.12 | 23/09/2020 | Lineamientos para Serverless | Arnoldo Gásperi |
| 2.13 | 16/11/2020 | Lineamiento de integración a Kafka OnPremise | Ernesto Laura |
| 2.14 | 14/12/2020 | Lineamientos Restful | Arnoldo Gásperi |
| 2.15 | 12/02/2021 | Gestión de tokens onPremise | Ernesto Laura |
| 2.16 | 27/05/2021 | Actualización a la versión del framework Génesis 1.4.1 | Arnoldo Gásperi |
| 2.17 | 04/06/2021 | Se reemplaza el capítulo 13 "Consideraciones de Arquitectura" por "Adecuaciones para DevOps" | Arnoldo Gásperi |
| 2.18 | 23/06//2021 | Se eliminan los capítulos para serverless y Azure Functions | Arnoldo Gásperi |
| 2.19 | 02/07/2021 | Se retira todo el lineamiento para la externalización de propiedades se unifica en este documento separado | Arnoldo Gásperi |
| 2.20 | 12/08/2021 | Se agrega integración con base de datos | Bryan Julca |
| 2.21 | 18/08/2021 | Se actualiza sección de integración con base de datos | Bryan Julca |
| 2.22 | 20/09//2021 | Se eliminan los capítulos representación de recursos y apis restful | Bryan Julca |
| 2.23 | 22/09/2021 | Se retira la sección del manejo del token OnPremise | Arnoldo Gásperi |
| 2.24 | 10/03/2022 | Se retira la sección de auditoría y se actualiza la sección del OpenApi | Arnoldo Gásperi |
| 2.24 | 25/08/2022 | Se añade configuración informativa sobre Hikari Connection Pool | Bryan Julca |
| 2.25 | 11/01/2023 | Se añade herramienta de detección de secretos | Bryan Julca |
| 2.26 | 15/03/2023 | Monitorireo de salud de los microservicios | Arnoldo Gásperi |

## 2. Propósito[](20_LINEAMIENTOS.md)

El propósito de este documento es recopilar las diferentes reglas, lineamientos y descripción de activos de Arquitectura de Integración inmersos en la Arquitectura Digital. Este documento está dirigido a los arquitectos y demás personal técnico que requiera realizar diseños y construcción de soluciones sobre esta plataforma.

## 3. Overview Arquitectura Backend[](20_LINEAMIENTOS.md)

Esta arquitectura se orienta en la definición e implementación de herramientas que permitan implementar un modelo de integración modular, ligero, de fácil crecimiento, y con suficiente flexibilidad para incorporar nuevas tecnologías en el corto y mediano plazo. Para lograr esto, se utilizará una arquitectura orientada a microservicios y serverless, para lo cual se definirá un estándar base de componentes core que incorporan elementos básicos que deben tener estas plataformas, así como también, la nomenclatura y diferentes usos para su adopción.

Esta arquitectura plantea los siguientes componentes:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-1.PNG)

*Figura 1: Componentes de la Arquitectura de Integración – Genesis*

Este modelo de componente de Microservicios muestra una serie de capas básicas, teniendo en cuenta que los microservicios expondrán APIs, como principal mecanismo de comunicación y consumo con otros componentes, internos o externos a la arquitectura. Al utilizar microservicios, existen una serie de capacidades transversales que pueden ser abstraídas en paquetes o dependencias que permitan darle foco a la funcionalidad del negocio.

El uso de APIs plantea la necesidad de definir mecanismos de control para su definición, nomenclatura y uso.

## 4. Componentes de la Arquitectura[](20_LINEAMIENTOS.md)

De acuerdo lo indicado en el overview, se detallan los siguientes componentes de la arquitectura:

**Microservicios:** componente de software desarrollado en Sprint Boot Webflux, encargado de ejecutar tareas de lógica de negocio, transformación de datos, homologación de mensajes, orquestación y coreografía de mensajes, basados en un contrato previamente definido, con atributos de entrada y salida.

**Serverless**: son aplicaciones diseñadas que incorporan servicios de terceras partes "Backend as a Service" (BaaS), y/o que incluye código de ejecución administrado, en contenedores efímeros en una plataforma como "Functions as a Service" (FaaS).

**Auditoría:** se refiere a un componente transversal que permite generar información relevante para la compañía y que podría ser utilizada para validar errores, generar alarmas, evaluar performance de la aplicación, etc.

**Logs:** componente transversal que define un mecanismo estándar de trazabilidad en los microservicios, permitiendo tanto al desarrollador como al operador de la plataforma, obtener información del comportamiento interno del microservicio. 

**OpenApi:** componente que encapsula el estándar del mercado Open Api 3, que permite homologar la documentación de las APIs de los microservicio, de forma que puede ser entendida por cualquier consumidor y sirva de referencia en otros componentes como el API Manager. 

**Seguridad:** componente que encapsula los mecanismos de seguridad que deberán gestionar los microservicio para encriptación de datos, autenticación, autorización gestión de keys, gestión de tokens, etc.

**Starters:** componentes que encapsulan funcionalidades particulares y que aceleran el proceso de desarrollo, como conexiones a Base de Datos, consumos de servicios, conexiones a colas y consumo de cualquier otro componente legacy que requiera de alguna funcionalidad. 

**Gestión de Errores:** componente encargado de la homologación en la gestión de errores dentro del microservicio, estableciendo una estructura estándar para mostrar y registrar diferentes tipos de errores, de acuerdo con la necesidad a desarrollar. 

**Validaciones:** componente encargado de encapsular las validaciones requeridas en los request, response o cualquier atributo que debe ser considerado en cualquier microservicio (Por ejemplo, en los headers). 

*¿Por qué usar esta Arquitectura?*

- Estandarización de los elementos de software y hardware que permiten garantizar su debido uso y con proyección de crecimiento. 
- Ofrece herramientas que abstraen a los equipos de desarrollo, de tareas y decisiones complejas para darle foco a las funcionalidades de negocio, ofreciendo valor lo más pronto posible. 
- En escenarios de crecimiento o decrecimiento, se requiere de un mínimo esfuerzo, por su carácter de flexibilidad. 
- Se adapta de forma simple al proceso de DevOps, mejorando la calidad y recurrencia del delivery de los servicios a ofrecer. 

## 5. Framework Genesis[](20_LINEAMIENTOS.md)

El framework Genesis provee un marco para el desarrollo de microservicios en el entorno actual de Arquitectura Digital. En líneas generales utilizar esta herramienta ofrece: 

**Facilidad de Uso:** Con las herramientas que se han agregado al framework, el equipo de desarrollo puede construir microservicios de forma rápida y sencilla usando conocimientos básicos de desarrollo. Los conocimientos únicos que se deben tener como requisito son Java 8, Spring (Boot, Webflux, Core, Data) y algo de experiencia con programación reactiva. 

**Resilencia:** Gracias a la inclusión de mejores prácticas y patrones de diseño adecuados, los microservicios que se desarrollen usando el framework Génesis tienen respuestas eficientes ante los diferentes fallos que puedan ocurrir. 

**Estandarización en la construcción:** El tiempo de vida de cada uno de los componentes que pertenecen a Genesis está definido y listo para que los desarrolladores piensen en resolver el problema puntual de negocio y se mantengan en una capa de abstracción mayor a nivel de configuración.  

**Desacoplamiento:** Cada uno de nuestros componentes de Microservicios está pensado bajo una organización de gobierno y una colección de herramientas que nos permiten realizar microservicios con bajo grado de acoplamiento. 

**Portabilidad:** Por el diseño que se realizó en la arquitectura, se simplifica la migración hacia diferentes proveedores de cloud. Casi todos los componentes de la arquitectura están desacoplados de un proveedor de nube específico. 

## 6. Calidad de código[](20_LINEAMIENTOS.md)

Los lineamientos incluyen reglas y análisis del código desarrollado por todos los proyectos alineados a Arquitectura Digital. El objetivo es fabricar software de calidad y para esto es vital generar código con mayor claridad, más eficientes y adaptados a una futura mejora. 

#### 6.1. Pruebas unitarias[](20_LINEAMIENTOS.md)

Las pruebas unitarias son el cimiento que todo código de calidad debe cumplir, permite aislar partes del código y comprobar que funcionan a la perfección. Esto permitirá ahorra mucho tiempo en correcciones por software mal construido y también descubrir errores ante de que sean desplegados en producción.    

Por lineamientos todo proyecto debe cumplir con una cobertura de código mínima de 50% que será evaluado antes de ser desplegado en el ambiente correspondiente y bloqueándolo en caso no se cumpla la condición. 

###### 6.1.1. Jacoco[](20_LINEAMIENTOS.md)

Para evaluar el nivel de cobertura de las pruebas unitarias se utilizará el plugin de Jacoco el cual no solo permite medir el porcentaje de cobertura de las pruebas sino que pone a nuestra disposición una variedad de métricas diferentes que permite una mejor valoración de los test que se han construido. Además, este reporte es posible integrarlo al SonarQube para tener una visión centralizada de la evolución de la cobertura de código. 

El desarrollador puede visualizar en su ambiente local visualizar el reporte de jacoco con un aspecto similar al siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-2.PNG)

En este reporte es posible encontrar el porcentaje de cobertura de los test en las diferentes clases del proyecto. 

Si el proyecto es parte de Arquitectura Digital es posible aprovechar la integración del reporte de jacoco en el SonarQube y así poder visualizar con más detalle. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-3.PNG)

#### 6.2. Herramientas de análisis de código estático[](20_LINEAMIENTOS.md)

En el framework génesis se ha definido y configurado las siguientes herramientas de análisis de código que permitirán al desarrollador ejecutarlas y poder revisar los reportes para que realicen las mejoras y se logre obtener código de calidad. 

La ventaja de usar el framework es que el desarrollador ya no se debe preocupar en configurarlas en cada microservicio, solo debe preocuparse por cumplir las buenas prácticas de desarrollo de software. 

Para logra esto utilizaremos formateadores de estilo de código como CheckStyle, analizadores de código como PMD, analizadores de código en su ByteCode como SpotBugs, generador de reportes sobre cobertura de pruebas unitarias como Jacoco y utilizaremos SonarQube como herramienta centralizada para medir y visualizar los indicadores de calidad de código. 

###### 6.2.1 PMD[](20_LINEAMIENTOS.md)

PMD es el primer analizador de código listado en este lineamiento y en general nos permite detectar un amplio rango de bugs potencial, código no seguro o no optimizado así como también código muerto, expresiones demasiado complicadas y código duplicado. Al momento de elaborar el presente documento las reglas de PMD para Java las podemos encontrar en el siguiente enlace: [https://pmd.github.io/pmd-6.20.0/pmd_rules_java.html](https://pmd.github.io/pmd-6.20.0/pmd_rules_java.html). 

La amplitud de las reglas que abarca PMD encontramos los siguientes temas: 

- Buenas prácticas: Reglas de codificación en Java que generalmente son aceptadas como de buenas prácticas. 
- Estilo de código. 
- Diseño: Reglas que ayudan a descubrir issues de diseño. 
- Documentación: Reglas relacionadas a la documentación de código. 
- Propensión al error: Reglas para detectar construcciones que están rotas, extremadamente confusas o propensas a errores en tiempo de ejecución. 
- Multithreading: Reglas que marcan problemas cuando se trabaja con múltiples hilos de ejecución. 
- Rendimiento: Reglas que marcan códigos suboptimizados. 
- Seguridad: Reglas que señalan posibles fallas de seguridad. 

El uso del PMD permite generar dos diferentes reportes: 

- CPD: Detección de código duplicado. 
- PMD: Verificación de las reglas de codificación. 

###### 6.2.2. SpotBug[](20_LINEAMIENTOS.md)

El siguiente analizador de código a ser utilizado es el SpotBugs y aunque también hace una búsqueda de bugs potenciales esto se hace evaluando el bytecode que se genera luego de la compilación del proyecto y por lo tanto los casos que evalúa varían un poco de los encontrados por PMD. Para evaluar cuáles son las reglas que existen en SpotBubs podemos ir al siguiente enlace: [https://spotbugs.readthedocs.io/en/latest/bugDescriptions.html](https://spotbugs.readthedocs.io/en/latest/bugDescriptions.html). 

La amplitud de las reglas que abarca SpotBugs encontramos los siguientes temas: 

- Malas prácticas: Violaciones de recomendaciones y prácticas de código esenciales. 
- Exactitud: Error probable – un aparente error de codificación que resulta en un código que probablemente no era lo que el desarrollador pretendía. 
- Internacionalización: Fallas de código que tienen que ver con la internacionalización y la localización. 
- Vulnerabilidades ante código malicioso. 
- Exactitud multihilos: Fallas de código que involucran hilos, bloqueos y volátiles. 
- Rendimiento: Código que no es necesariamente incorrecta pero puede ser ineficiente. 
- Seguridad: Un uso de datas de entrada no confiable que pueden crear una vulnerabilidad de seguridad explotable de forma remota. 
- Código Dodgy: Código que es confuso, anómalo o escrito de una forma puede conllevar a errores. 

###### 6.2.3. CheckStyle[](20_LINEAMIENTOS.md)

Este plugin permite realizar un análisis del código estatico buscando que se cumpla un estándar de codificación según las reglas que establesca en la herramienta. 

En la actualidad existe diferentes estilos de códigos para Java cada uno con sus particularidades y entre de ellos se destaca el estilo de Google para código Java la cual se puede encontrar en el siguiente enlace: [https://google.github.io/styleguide/javaguide.html](https://google.github.io/styleguide/javaguide.html)

Este estándar abarca una gran variedad de tópicos, ellos son: 

- Archivos fuentes 

  - Nombre de los archivos 
  - Encoding de los archivos: UTF-8 
  - Caracteres especiales 

- Estructura de los archivos fuentes 

  - Licencias o información de copyright, si corresponde 
  - Sentencia Package 
  - Sentencia Import 
  - Declaración de Clases 

- Formato 

  - Llaves 
  - Indentación: +2 spacios 
  - Una sentencia por línea 
  - Límite de columnas en una línea: 100 
  - División de líneas 
  - Espacios en blanco 
  - Agrupación de paréntesis: recomendaciones 
  - Constructores específicos 

- Nombres 

  - Reglas communes para todos los identificadores 
  - Reglas por tipo de identificador: packages, clases, métodos, etc. 
  - Uso de mayúsculas 

- Prácticas de programación 

  - @Override: usar siempre 
  - Capturar excepciones: no ignorar 
  - Miembros estáticos: usar con su clase calificada 
  - Finalizers: no usar 

- Javadoc 

  - Formato 
  - El fragmento de resumen 
  - Dónde es usado el Javadoc 

Otro importante estilo de código java, y más antiguas, son las convenciones Sun y que pueden ser consultadas en el siguiente enlace: [https://checkstyle.org/styleguides/sun-code-conventions-19990420/CodeConvTOC.doc.html](https://checkstyle.org/styleguides/sun-code-conventions-19990420/CodeConvTOC.doc.html) 

En este estándar podremos encontrar otras reglas adicionales como las siguientes: 

- Comentarios 

  - Implementación de un formato de comentarios 

    - Bloques de comentarios  
    - Comentarios por línea  
    - Comentarios de finales de línea 
    - Comentarios de fin de línea 

- Declaraciones 

  - Números por línea 
  - Inicialización 
  - Asignación 
  - Declaración de clases e interfaces 

- Sentencias 

  - Sencillas  
  - Compuestas  
  - return 
  - if, if-else, if else-if else  
  - for 
  - while 
  - do-while 
  - switch 
  - try-catch 

Motivado a la gran aceptación y probada utilidad de ambos estándares para el estilo de codificación en Java es importante promover como lineamiento el uso de estos estándares y el uso de herramientas que garanticen su cumplimiento. 

La herramienta recomendada para garantizar el cumplimiento del estilo de código es CheckStyle ya que maneja ambos estándares y a su vez es altamente configurable y existen diferentes plugings tanto para Maven, Gradle así como para diferentes IDEs. 

Otra ventaja que se puede tener del uso de CheckStyle, tal como vimos en la sección 3.1,  es que el reporte que genera puede hacerse disponible para que herramientas como SonarQube permita el seguimiento de la aplicación del estilo entre los diferentes desarrollo. 

En el caso de los microservicios creados para Arquitectura Digital utilizando el CLI, se agregan nuevas reglas al Checkstyle con el uso del archivo `checkstyle.xml` o se suprimen reglas con el archivo `checkstyle-suppressions.xml` 

Un ejemplo de regla agregada es la que corresponde al namespace de la paquetería que debe comenzar con com.tdp.ms para los microservicios. Ej.: 

```
```

```
```

| 1 2 3 4 | <module name="PackageName">        <property name="format"                  value="com\.tdp\.ms\.*(\.[a-z][a-zA-Z0-9]+)*$"/>      </module> |
| --- | --- |

Y una de excepción de regla es no evaluar el código de los test: 

```
```

```
```

| 1 2 3 4 | <suppressions>    <suppress checks="."              files="[\\/]test[\\/]"/>  </suppressions> |
| --- | --- |

#### 6.3. Herramientas de detección de secretos y vulnerabilidades[](20_LINEAMIENTOS.md)

Para la detección de anomalias dentro del código fuente se están empleando herramientas que permiten tener un mejor control sobre los entregables que se realizan. Se logrará mejorar tanto la calidad de los entregables como mantener buenas practicas con las siguientes herramientas:

###### 6.3.1 Gitleaks[](20_LINEAMIENTOS.md)

Herramienta para detectar y prevenir secretos como contraseñas, API keys y tokens en el código fuente. Esta herramienta se activirá de manera automatica durante cada commit que realicen, es fundamental que se tenga instalado Python y Go como se indica en la instalación del [TdP CLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-gitleaks-1.PNG)

#### 6.4. Uso de herramientas[](20_LINEAMIENTOS.md)

###### 6.4.1. Usando Maven como gestor de dependencias[](20_LINEAMIENTOS.md)

Para poder ejecutar el análisis de código localmente debe ejecutar los siguientes comandos: 

```
```

```
```

| 1 | >> mvn compile test site |
| --- | --- |

Esto generará los siguientes reportes dentro de la carpeta target: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-4.PNG)

*Figura 2: Reportes del análisis de código*

Al abrir el index se podrán revisar todos los reportes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-5.PNG)

*Figura 3: Revisión del reporte*

###### 6.4.2. Usando Gradle como gestor de dependencias.[](20_LINEAMIENTOS.md)

Para poder ejecutar el análisis de código localmente debe ejecutar los siguientes comandos: 

```
```

```
```

| 1 | >> gradle check |
| --- | --- |

Esto generará los siguientes reportes dentro de la carpeta build/reports: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-6.PNG)

*Figura 4: Reportes en gradle*

a- Reporte del checkstyle

Los reportes se muestran seccionados por código fuente principal (main) y los test (test), asu vez según se puede visualizar en formato html o xml. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-7.PNG)

b- Reporte del jacoco 

Los reportes se pueden visualizar en formato html (index.html) o xml (jacoco.xml). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-8.PNG)

c- Reporte del pmd 

Los reportes se pueden visualizar en formato html y se muestran seccionados por código fuente principal (main) y los test (test). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-9.PNG)

d- Reporte del spotbugs 

Los reportes se pueden visualizar en formato html y se muestran seccionados por código fuente principal (main) y los test (test). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-10.PNG)

e- Reporte de la ejecución de Test 

Al abrir el index.html se podrán visualizar el resultado de la ejecución    del test unitario. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-11.PNG)

## 7. Programación Funcional Reactiva[](20_LINEAMIENTOS.md)

Más allá del concepto general que conseguimos en las diferentes fuentes de información, en Genesis nos parece más conveniente hablar de Programación Reactiva más como "Programación Funcional Reactiva". Esto se define de esta forma porque la programación reactiva puede hacerse sin programación funcional, pero se estaría incurriendo en casos muy complejos de programación con hilos. Con el escenario funcional a la mano y las operaciones Stream API (flatmap, zip, map, filter) que se pueden aplicar sobre streams de Java 8 podemos definir "Programación Funcional Reactiva" de la siguiente forma: "Una modalidad de programación asíncrona que trabaja sobre flujos de datos (Data Streams)". 

#### 7.1. Principales Consideraciones[](20_LINEAMIENTOS.md)

Para hacer programación funcional reactiva estamos usando el patrón reactor. Con fines más específicos, estamos usando el framework Reactor en su versión 3.x. En este marco de trabajo se definen los siguientes componentes reactivos: 

**Flux:** es una secuencia asíncrona de cero o más elementos emitidos, que puede finalizar por una señal de finalización o un error. De esta forma, los valores posibles aceptados por esta componente son un valor, una señal de finalización o un error. Estos tres estados se reflejan en tres métodos: onNext, onComplete y onError.  

**Mono:** Este componente emite a lo sumo un elemento y termina con una señal onComplete u onError. 

Como lo mencionamos en la definición de programación funcional reactiva, usaremos el framework Reactive para implementar los microservicios. Adicional a esto, se utiliza Resilient como implementación del patron Circuit Breaker. 

#### 7.2. Estructura de Carpetas en el proyecto[](20_LINEAMIENTOS.md)

Para los componentes de microservicio la paquetería recomendada está basada en las mejores prácticas que se manejan en el desarrollo de microservicios con Java. Los paquetes que definimos son los siguientes:

**business:** Contiene las fuentes necesarias para proveer lógica de negocios. Aquí se podrán encontrar las interfaces de servicio y las implementaciones necesarias para el desarrollo de cada componente de microservicio.

**config:** En este paquete se pueden encontrar las clases de configuración requeridas para el desarrollo del componente de microservicio en cuestión.

**exception:** En caso de necesitar algún dominio particular de excepciones, las clases correspondientes deben ir en este paquete.

**expose:** En este paquete se deben colocar las clases controladoras que sean requeridas para el manejo de peticiones y respuestas hacia los consumidores.

**repository:** En este paquete se deben colocar las clases que representan operaciones con fuentes de datos externas. Se encuentran las interfaces asociadas y las implementaciones correspondientes.

**model:** El paquete model contiene todas las clases de dominio necesarias para modelar los datos que se requieren para el negocio.

## 8. Manejo de Excepciones y Respuestas de Error[](20_LINEAMIENTOS.md)

En una arquitectura de microservicios es de vital importancia el proceso de definición del ciclo de vida de excepciones, ya que nos conviene que las excepciones viajen como objetos de error por razones de estandarización de protocolo de mensajería entre microservicios. Así mismo, si las excepciones se encuentran bien definidas es más probable que esquivemos problemas de tracking de fallas en nuestros distintos componentes.  

En el diagrama se puede observar claramente el manejo de excepciones en cada uno de los microservicios que pertenecen a la arquitectura Genesis. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-12.PNG)

Cuando se dispara una excepción desde alguna de las capas de cada microservicio, se debe lanzar (throw) hacia la capa superior. Cuando esta excepción llega a la capa controlador es capturada por el ErrorControllerAdvice. Dentro de este, existen diferentes clases que implementan la interfaz ExceptionHandler, y cada uno de estas clases corresponde al tipo de excepción a capturar y cómo reaccionar ante este evento. Posterior a este paso, se debe consultar en el catálogo de errores según un código de excepción, si se encuentra se retorna el mensaje especifico. En caso contrario, se expone como un error genérico. 

#### 8.1. Tipos de Excepciones[](20_LINEAMIENTOS.md)

Una buena práctica a la hora de modelar una arquitectura es segmentar las excepciones y darle el tratamiento adecuado. Por tal motivo dentro del framework Génesis se busca manejar una adecuada gama de excepciones con sus propios handlers. 

Las excepciones que actualmente tiene su propio handler en el framework son: 

- com.tdp.genesis.core.exception.GenesisCircuitBreakerException 
- com.tdp.genesis.core.exception.GenesisException 
- com.tdp.genesis.core.exception.impl.FieldValidationException 
- io.github.resilience4j.circuitbreaker.CallNotPermittedException 
- org.springframework.web.bind.support.WebExchangeBindException 
- org.springframework.web.server.ResponseStatusException. 
- org.springframework.web.server.ServerWebInputException 

De esta lista el uso de las excepciones GenesisCircuitBreakerException y CallNotPermittedException serán deprecadas ya que la implementación del patrón Circuit Braker será proporcionado por la plataforma. 

En caso que la excepción lanzada no corresponda a ninguna de estas excepciones, el framework implementa un handler genérico de forma que todas las excepciones tengan un tratamiento estándar y único dentro de los microservicios. 

#### 8.2. Estructura para las excepciones personalizadas[](20_LINEAMIENTOS.md)

Con la finalidad de proporcionar un manejo estandarizado y simplificado para el manejo de excepciones personalizadas, el framework proporciona un modelo que se resume en el uso de una única clase de excepciones llamada GenesisException y una herramienta que facilite la creación de instancias de esta clase el cual recae en la clase GenesisExceptionBuilder. En el siguiente diagrama podemos ver la relación que existe entre las clases más importantes cuando queremos lanzar excepciones personalizadas. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-13.PNG)

Los aspectos más relevantes a observar en este diagrama es el hecho que solo la clase GenesisException hereda de la clase RuntimeException, a su vez puede contener varios detalles para la excepción en instancias de GenesisExceptionDetail. 

Ahora bien, para poder personalizar nuestras excepciones contamos con el enumerado ErrorCategory el cual nos va a permitir asociar nuestra excepción a un código HTTP de error adecuado según el criterio aplicado, ya sean errores 400 o 500. 

Finalmente para contruir correctamente nuestras excepciones tenemos la clase GenesisExceptionBuilder y para los detalles la clase GenesisExceptionDetailBuilder. Estas clases nos ofrecen las operaciones con las cuales se pueden crear excepciones con toda la información y detalles necesarios para poder retornar un mensaje de error estandarizado según los lineamientos existentes en Telefónica del Perú. 

El detalle de estas clases pueden ser vista en el siguiente diagrama: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-14.PNG)

Los aspectos más relevantes que se observan en el diagrama son: 

- El enumerado ErrorCategory define categorías de error para ser manejados con los estados http: 400, 401, 403, 404, 409, 412, 500, 501 y 503. 
- La clase GenesisException posee un método estático llamado builder para poder usar una instancia de la clase GenesisExceptionBuilder. 
- Es posible tomar una instancia de la clase Genesis Exception y retornarla como un Mono. 
- Se puede tener cero o más agregaciones de la clase GenesisExceptionDetail dentro de una instancia de GenesisException. 
- El diseño de las clases carecen de métodos getter y setter para sus propiedades. Esto motivado al uso de métodos de operación para facilitar su uso con la programación funcional. 
- La clase GenesisExceptionBuilder posee todas las operaciones necesarias para asignar los valores a una instancia de la clase GénesisException. 
- La clase GenesisExceptionDetailBuilder posee todas las operaciones necesarias para asignar los valores a una instancia de la clase GénesisExceptionDetail. 
- Para crear un detalle de excepción usamos el operador addDetail y para agregarla a la excepción se debe usar el operador push. 

Una instancia de GenesisExceptionBuilder retorna una instancia de GenesisException al invocar el método build(), y en caso de programación reactiva podemos usar los métodos buildAsMono() o buildAsFlux(). 

###### 8.2.1. Uso de excepciones personalizadas[](20_LINEAMIENTOS.md)

A continuación se describe los pasos y elementos necesarios para poder utilizar el framework Génesis para manejar excepciones personalizadas con GenesisException y la respuesta de error estándar definida en el framework. 

Al momento de la elaboración del presente documento la versión del framework utilizada es la versión 1.4.1 y el microservicio de pruebas es el creado con el generador de código TDP-CLI en su versión 1.1.32 

Las dependencias relacionadas con el manejo de excepción y los mensajes de response de error son las siguientes: 

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | <dependency>      <groupId>com.tdp.genesis.core</groupId>      <artifactId>genesis-core</artifactId>  </dependency>   <dependency>      <groupId>com.tdp.genesis.starter.web</groupId>      <artifactId>genesis-starter-web</artifactId>  </dependency> |
| --- | --- |

En el artefacto génesis-core vamos a encontrar la estructura de clases de excepciones que hemos visto en este documento y el génesis-starter-web encontramos el ErrorControllerAdvice y los diferentes elementos involucrados en el armado del response de error. 

Un uso completo de cómo lanzar una excepción del tipo GenesisException lo podemos ver en el siguiente ejemplo 1: 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | // 1. Se crea una instancia de GenesisExceptionBuilder,  // Que servirá para contruir adecuadamente nuestra excepción   GenesisExceptionBuilder builder = GenesisException.builder();   // 2. Le asignamos el código del error    throw builder.exceptionId(“$ERROR_CODE”)   // 3. Se crea y retorna la excepción según lo definido previamente  .build(); |
| --- | --- |

Ejemplo 2: Uso de wildcards 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | // 1. Se crea una instancia de GenesisExceptionBuilder,  // Que servirá para contruir adecuadamente nuestra excepción   GenesisExceptionBuilder builder = GenesisException.builder();   // 2. Le asignamos el código del error    throw builder.exceptionId(“$ERROR_CODE”).wildcards(new String[]{“wildcard1”, “wildcard2”})   // 3. Se crea y retorna la excepción según lo definido previamente  .build(); |
| --- | --- |

Un ejemplo del response de error utilizando el código anterior lo podemos ver en la siguiente imagen: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-15.PNG)

De esta imagen podemos resaltar los siguientes aspectos: 

1. 

El estatus HTTP de respuesta es el 500 acorde al enumerado utilizado en la definición de la excepció. 

2. 

El json de respuesta tiene un formato estandarizado que es alimentado desde la fuente de datos del catálogo de errores y en caso sea un error no controlado es construido desde el mismo framework con los errores genéricos. 

3. 

En los headers se agregan los campos error-code y error-type que son tomados de las propiedades systemCode y errorType de la clase GenesisException. Adicionalmente podemos ver el header “HeaderException” y su valor “Exception value header” el cual agregamos en el código de error de ejemplo 

#### 8.3. Catálogo de errores[](20_LINEAMIENTOS.md)

En el catálogo de errores se definen las directrices para diseñar, desarrollar y nutrir con información a una entidad centralizada con todos los errores que interactúan en la arquitectura, los cuales deben ser recopilados para luego ser utilizados por todos los elementos del sistema que lo requieran de manera de tener una organización de los errores posibles en la arquitectura y así facilitar la realización de las posibles soluciones de una manera más rápida y eficiente. 

Dentro de los elementos que abarca tenemos: 

- Nomenclatura del código de los errores. 

  - Prefijos 
  - Numeración 

- Tipos de errores. 
- Códigos de error. 
- Mensajes de error. 
- Estatus HTTP de respuesta. 

Dentro del framework, el artefacto genesis-starter-web  es el responsable de gestionar la llamada al componente de catálogo de errores y este a su vez es un microservicio que gestiona el catalogo desde una fuente externa que inicialmente será un Table Storage en Azure. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-16.PNG)

## 8.3.1. Nomenclatura del código de los errores[](20_LINEAMIENTOS.md)

En el catálogo de errores se definen las directrices para diseñar, desarrollar y nutrir con información a una entidad centralizada con todos los errores que interactúan en la arquitectura, los cuales deben ser recopilados para luego ser utilizados por todos los elementos del sistema que lo requieran, de esta manera poder tener una organización de los posibles errores en la arquitectura y así facilitar la realización de las soluciones de una manera más rápida y eficiente. 

Nomenclatura del código de los errores: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-17.PNG)

Prefijo Tipo Error: Representa las abreviaturas para la clasificación de los tipos de error. Estos pueden ser: 

- POL: Politica 
- SVC: Cliente 
- SEC: Seguridad 
- SVR: Servidor. 

Numeración: Código numérico progresivo para identificar a los errores. 

**Ejemplo:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-18.PNG)

Prefijo Tipo Error: Error de Servidor. 

Numeración: Error número 001 de ese tipo. 

###### 8.3.2. Formato del mensaje de respuesta[](20_LINEAMIENTOS.md)

Siguiendo el estándar TOpen-APIS de TdP el cuerpo del response body para reportar el Fault, o fallo durante la operación, con un microservicio deberá respetar el siguiente formato Json: 

- ExceptionType 

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| EXCEPTIONID | String | Sí | Identificador de la excepción. Es la concatenación de la clasificación del error del cliente más un valor entero que identifica de manera única el error dentro de cada categoría. |
| EXCEPTIONTEXT | String | Sí | Descripción del error asociado que puede incluir algunas variables específicas. |
| MOREINFO | String | No | Información adicional sobre el error y preferiblemente una URI donde se puede encontrar información más completa sobre el error. |
| USERMESSAGE | String | No | Mensaje destinado a ser mostrado al usuario de la aplicación que implementa la llamada del API. |
| HTTPSTATUS | Integer | SI | Código de respuesta http, devuelva en el response y también como status del request http. Importante: El código debe estar configurado en el catálogo de errores para que puede ser leído por el framework |

- ExceptionDetailsType

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| COMPONENT | String | Sí | Componente en el que ocurre el error |
| DESCRIPTION | String | No | Descripción del detalle del error |

- Wildcard

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| VALUE | String[] | No | Comodines proporcionados en el request, si no se envía en el builder de la excepción no será tomado en cuenta |

Un ejemplo del mensaje en Json es el siguiente: 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | {      "exceptionId": "SVR1003",      "userMessage": "There was a problem in the Service Providers network that prevented carry out the request",      "exceptionText": "Not Implemented Operation",      "moreInfo": "Sin descripcion configurada.",      "httpStatus": 405,      "exceptionDetails": [{          "component": "testcatalogo"      }]  } |
| --- | --- |

###### 8.3.3. Tabla de errores[](20_LINEAMIENTOS.md)

###### ## 8.3.3.1. Errores de Cliente[](20_LINEAMIENTOS.md)

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SVC0001 | Generic Client Error | API Generic wildcard fault response | “Generic Client Error: %1”, %1 - additional info | 400 BAD REQUEST |
| SVC0003 | Invalid Input Value with a list of valid values | API Request with an element or attribute value not conforming to Swagger definitions or to a list of allowed Query Parameter values, because the element or attribute value belongs to an enumerated list of possible values. API Request with an element or attribute value not conforming to Swagger definitions or to a list of allowed Query Parameter values, because the element or attribute value belongs to an enumerated list of possible values. | “Invalid parameter value: %1. Possible values are: %2”, %1 Element/Attribute name, %2 - List of valid values | 400 BAD REQUEST |
| SVC0004 | Invalid Request URI | Requested API port or resource does not exist. | Invalid Request URI | 404 NOT FOUND |
| SVC0005 | Duplicated correlator | Correlator specified in a request message is invalid because it already exists. | “Correlator %1 specified in field %2 is a duplicate”, %1 Correlator, %2 - Field | 409 CONFLICT |
| SVC1000 | Missing Mandatory Parameter | API Request without mandatory field. | “Missing mandatory parameter: %1”, %1 Element/Attribute name | 400 BAD REQUEST |
| SVC1001 | Invalid Parameter | API Request with an element not conforming to Swagger definitions or to a list of allowed Query Parameters. | “Invalid parameter: %1”, %1 Element/Attribute name | 400 BAD REQUEST |
| SVC1003 | Invalid Requested Operation | Requested Operation does not exist | Requested HTTP Method Operation does not exist | 405 METHOD NOT ALLOWED |
| SVC1004 | Deprecated API version | API error response for requests over a deprecated version of the API. | “Requested version of API is deprecated. Use %1”, %1 - Supported versions of API | 400 BAD REQUEST |
| SVC1006 | Non Existent Resource ID | Reference to a resource identifier which does not exist in the collection/repository referred (e.g.: invalid Id) | “Resource %1 does not exist”, %1 Resource Identifier | 404 NOT FOUND |
| SVC1011 | Invalid parameter length | Request is indicating a parameter which overcomes length limit established by the service. | “Invalid %1 length. Length should be less than %2 characters”, %1 - Parameter %2 Parameter Maximum | 400 BAD REQUEST |
| SVC1013 | Non Allowed Operation | Operation syntax is right, but it does not fulfil the conditions (permissions,...) of the scenario or service. | “%1 Operation is not allowed: %2”, %1 Operation, %2 - Details | 403 FORBIDDEN |
| SVC1020 | Expected parameter missing | API error response for requests with the absence of some expected parameter. I.e.: a parameter that is needed in certain use case, even when the parameter is optional in Swagger | “Needed parameter was not found. %1”, %1 element/attribute name | 400 BAD REQUEST |
| SVC1021 | Wrong or unsupported parameter value | API Request with an element or attribute value in the body which is not valid in the body (not supported by the service logic, out of range, etc.). The value is valid according to Swagger but service logic does not support/allow it. | “Invalid parameter value: %1. Supported values are %2”, %1 Element/Attribute name, %2 - Supported values (inclusion of this information is optional) | 400 BAD REQUEST |
| SVC1023 | Content not well formed | The body of a REST request is not correctly formed, i.e.: the JSON body is not well formed | Parser Error: JSON content not well formed | 400 BAD REQUEST |
| SVC1024 | Repeated query parameter | API Request with a repeated query parameter | “Repeated query parameter: %1”, %1 name of the repeated query parameter | 400 BAD REQUEST |
| SVC3700 | Restart device request failed | The restart request failed and it was not possible to signal a restart command to the device | Restart device request failed when attempting it: %1.%1- additional info | 400 BAD REQUEST |
| SVC10653 | Unknown status in request | Indicated value for status in query parameter is not known for the application | “Status value set invalid %1. Possible values are: %2”, %1 status in query parameter %2 ? List of valid values | 400 BAD REQUEST |
| SVC10654 | Invalid date definition in request | Indicated value for endOrderDate and startOrderDate or endCompletionDate and startCompletionDate or other start/end date pairs is not valid (start must be prior to end) | Indicated combination for endDate and startDate is not valid | 400 BAD REQUEST |
| SVC10655 | Unknown substatus in request | Indicated value for substatus in query parameter is not known for the application | “subStatus value set invalid %1. Possible values are: %2”, %1 status in query parameter, %2 ? List of valid values | 400 BAD REQUEST |

###### 8.3.3.2. Errores de Servidor[](20_LINEAMIENTOS.md)

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SVR1000 | Generic Server Fault | There was a problem in the Service Providers network that prevented to carry out the request. | 'Generic Server Error: %1', %1 - Details | 500 INTERNAL SERVER ERROR |
| SVR1003 | Not Implemented Operation | There was a problem in the Service Providers network that prevented to carry out the request. | 'Requested Operation is not implemented: %1', %1 - HTTP method | 501 NOT IMPLEMENTED |
| SVR1006 | Service Unavailable | There was a problem in Server side, unable to handle the request due to a temporary overloading or maintenance of the server. | Service temporarily unavailable: system overloaded | 503 SERVICE UNAVAILABLE |
| SVR1008 | Timeout processing request | There was a timeout in the server side while processing the request. | 'Timeout processing request[:%s]', [:%s] is optional %s - a string with more details about the timeout cause | 504 GATEWAY TIMEOUT |

###### 8.3.3.3. Errores de Seguridad[](20_LINEAMIENTOS.md)

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SEC1001 | This response means "unauthenticated" | Although the HTTP standard specifies "unauthorized", semantically this response means "unauthenticated". That is, the client must authenticate itself to get the requested response. | The client must authenticate itself to get the requested response | 401 Unauthorized |
| SEC1008 | Invalid Security Header | Request has invalid security parameters present in message header. | “Invalid Security Header: %1”, %1- details | 401 Unauthorized |

###### 8.3.4. Manejo de los estatus HTTP[](20_LINEAMIENTOS.md)

Para el manejo de los estatus HTTP que responden los microservicios, estos deberán respetar el estándar establecido por lo establecido por el IANA. En este documento haremos una breve descripción de los más relevantes para su uso en el manejo de errores y respuestas satisfactorias de parte de los microservicios. 

###### 8.3.5. Clases de estatus HTTP[](20_LINEAMIENTOS.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 2xx* | Success | Esta clase de código de estado indica que la solicitud del cliente fue recibida, entendida y aceptada satisfactoriamente. |
| 4xx* | Client Error | El código de estado de la clase 4xx está destinado a los casos en los que el cliente parece haber cometido un error. Estos códigos de estado son aplicables a cualquier método de solicitud. |
| 5xx* | Server Error | Los códigos de estado de respuesta que comienzan con el dígito "5" indican casos en los que el servidor sabe que se ha equivocado o que no puede realizar la solicitud. |

- xx se refiere a los números comprendidos del 1 al 99. 

###### 8.3.6. 2xx Success[](20_LINEAMIENTOS.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 200 | OK | Respuesta estándar para solicitudes HTTP exitosas. La respuesta real dependerá del método de solicitud utilizado. |
| 201 | Created | La solicitud se ha cumplido y dio como resultado la creación de un nuevo recurso. |
| 204 | No Content | El servidor procesó correctamente la solicitud, pero no devuelve ningún contenido. |

###### 8.3.7. 4xx Client errors[](20_LINEAMIENTOS.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 400 | Bad Request | La solicitud no pudo ser entendida por el servidor debido a una sintaxis mal formada. El cliente no debe repetir la solicitud sin modificaciones. |
| 401 | Unauthorized | Código de respuesta para un token de autenticación inválido o perdido. |
| 403 | Forbidden | La solicitud fue una solicitud legal, pero el servidor se niega a responder. Código de error para el usuario no autorizado para realizar la operación o el recurso no está disponible por algún motivo. |
| 404 | Not Found | El servidor no ha encontrado nada que coincida con el URI de solicitud. No se indica si la condición es temporal o permanente. Se usa cuando no se encuentra el recurso solicitado, si no existe o si hubo un 401 o un 403 que, por razones de seguridad, el servicio desea enmascarar. |
| 409 | Conflict | La solicitud no pudo completarse debido a un conflicto con el estado actual del recurso. Este código solo se permite en situaciones en las que se espera que el usuario pueda resolver el conflicto y volver a enviar la solicitud. |

###### 8.3.8. 5xx Server errors[](20_LINEAMIENTOS.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 500 | Internal Server Error | El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. |
| 503 | Service Unavailable | El servidor actualmente no puede manejar la solicitud debido a una sobrecarga temporal o mantenimiento del servidor. La implicación es que esta es una condición temporal que se aliviará después de un poco de retraso. |

#### 8.4. Configuración del microservicio[](20_LINEAMIENTOS.md)

Todos los microservicios que deban usar el catálogo de errores deben hacer las siguientes configuraciones: 

#### 8.4.1. Properties[](20_LINEAMIENTOS.md)

En el archivo `application.yml` se debe agregar las siguientes configuraciones: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-19.PNG)

La cual indica: 

- url: Endpoint del api manager 
- suscription-key: Código de subscripción 
- connect timeout (opcional): Tiempo que espera el microservicio para la conexión (configurable).
- read timeout (opcional): Tiempo que espera el microservicio para la lectura (configurable).
- write timeout (opcional): Tiempo que espera el microservicio para la escritura (configurable) .

#### 8.4.2. Dependencia[](20_LINEAMIENTOS.md)

Para que el microservicio pueda usar el catálogo de errores se debe usar una versión 1.3.7  o superior del framework Génesis. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-20.PNG)

## 9. Detallando la Arquitectura[](20_LINEAMIENTOS.md)

#### 9.1. Gestión de Logs[](20_LINEAMIENTOS.md)

En todo proyecto de desarrollo de software debe existir un componente que se encargue de recolectar los eventos que se van ejecutando en las distintas instancias de aplicación. Estos componentes se denominan logs (Bitácoras), y almacenan las trazas generadas por cada componente de arquitectura. 

Dentro del Framework Genesis es utilizada la librería SLF4J (The Simple Logging Facade for [4] Java) que permite utilizar otros frameworks como logback, log4j, etc). Por cuestiones de simplicidad de código se utilizará la anotación @slf4j provista por Lombok. 

#### 9.2. Persistencia de Logs[](20_LINEAMIENTOS.md)

Con la finalidad de tener un manejo centralizado y debido a que los ambientes de ejecución de los microservicios son efímeros, el proceso de persistencia consistirá en mantener el estándar de salida de las trazas que es la consola y la plataforma mediante un agente de LogDNA serán enviados a este sistema centralizado de gestión de Logs. 

#### 9.3. Niveles de Severidad[](20_LINEAMIENTOS.md)

Las herramientas de logging nos permiten segmentar los logs que se van a emitir con niveles de severidad predeterminados. En el caso de SLF4J provee 5 niveles determinados que son: ERROR, WARN, INFO y DEBUG. 

**ERROR:** Este nivel nos provee segmentación orientada a los errores que se disparan en cada componente de software. La audiencia principal de este nivel de severidad son los sistemas de monitoreo y los operadores de sistema. Los escenarios en los que se puede considerar esta segmentación son los siguientes: 

- Inconsistencia de algún estado interno que es incorregible. En estos casos se loguean este tipo de condiciones, se debe forzar la finalización del proceso en cuestión.
  - Inconsistencia de un estado interno. En estos casos se escribe el evento y su contexto en el log, pero el proceso sigue su proceso de funcionamiento después de disparar alguna acción correctora.
  - Errores a nivel de inconsistencia de datos sobre las peticiones que se realicen sobre un proceso determinado. 

**WARN:** Este nivel de severidad se usa para eventos que indican comportamientos irregulares de los que ya se tiene bien establecido un mecanismo de recuperación que no influye en el funcionamiento del sistema. La audiencia para estos eventos son sistemas automatizados, operadores y administradores de sistema. 

**INFO:** El nivel INFO es útil para eventos que constituyen cambios de estado frecuentes. Entre estos cambios se pueden mencionar: inicialización/finalización de estados, transformaciones a nivel de datos, entre otros. La audiencia para este tipo de severidad son sistemas de extracción de data, operadores y administradores de sistema. 

**DEBUG:** Este nivel de severidad se usa para tarea de depuración. Se presentan cambios de estado relevantes para el ciclo de desarrollo de la funcionalidad objetivo. Se pueden utilizar estas trazas en los siguientes casos: 

- A la hora de conseguir algún error en la aplicación, las tramas de debug pueden ser vitales ya que nos permiten visualizar los cambios de estado irregulares de nuestra aplicación.
  - En el ciclo de desarrollo se deben colocar estas trazas en puntos donde los cambios de estado representan alta prioridad. De esta manera, es posible verificar que las transformaciones de estado se ejecutan de manera correcta.
  - Para medir tiempos de respuesta en procesos determinados. Se puede colocar momento de inicio y finalización junto con el tiempo transcurrido.
  - La audiencia para este tipo de severidad son desarrolladores que requieren hacer depuración de código o hacer mediciones de performance. 

#### 9.4. Headers[](20_LINEAMIENTOS.md)

Los headers son parte importante de los request y response de una API, en tal sentido el framework génesis contempla los headers que han sido recomendados por el equipo de Arquitectura de TDP de acuerdo a su análisis del TOPEN API. 

###### 9.4.1. Request[](20_LINEAMIENTOS.md)

- UNICA-ServiceId:
    El valor de este elemento debe ser un identificador único de cada ejecución dentro del contexto de la aplicación consumidora. En cada petición la aplicación consumidora debe generar e informar este valor que deberá ser devuelto en la respuesta con el fin de correlacionar los mensajes de petición y respuesta. A diferencia del elemento PID, donde su valor puede ser compartido entre distintas ejecuciones, el valor de este elemento no pude ser compartido entre ejecuciones, aunque se trate de peticiones al mismo servicio.
    Patrón: "[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}"
    **Obligatorio**
- UNICA-Application:
    Identificación del sistema que origina la petición.
    **Obligatorio**
- UNICA-PID:
    El valor de este elemento debe ser un identificador único del flujo de ejecución para cubrir funcionalmente las interacciones que se puedan necesitar para completar un proceso o subproceso de negocio, permitiendo al consumidor asociar ejecuciones a varios servicios dentro de la misma unidad funcional. El valor de este elemento deberá ser retornado en la respuesta con el fin de correlacionar los mensajes de petición y respuesta asociados a determinado nivel de agrupación. Por ejemplo, si para realizar alguna tramitación es necesario ejecutar varias operaciones, la aplicación consumidora generara un identificador único que mantendrá vivo en su contexto y que será común en las invocaciones a los servicios implicados.
    Patrón: "[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}"
    **Obligatorio**
- UNICA-User:
    Identificador del usuario del sistema y/o subsistema que inicia la petición.
    **Obligatorio**
- Content-type:
    Esta cabecera es usada para indicar el "media type" original del recurso. En las peticiones (como POST, PUT o PATCH), se manejará contenido en formato JSON por lo tanto sus valores sería el siguiente:
    - application/json

###### 9.4.2. Response[](20_LINEAMIENTOS.md)

- UNICA-ServiceId:
    El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes a nivel de ejecución.
- UNICA-PID:
    El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes.

#### 9.5. Especificación OpenApi 3[](20_LINEAMIENTOS.md)

En la Arquitectura Digital el uso de la especificación OpenApi 3 permite tener una documentación estándar de las APIs de los microservicios y facilitar la portabilidad entre APIs Management. De igual manera es una especificación abierta para definir API REST, definiendo una serie de reglas, especificaciones y herramientas que ayudan a documentar las APIs. Un documento OpenApi 3 es el equivalente de API REST de un documento WSDL para un servicio web basado en SOAP. 

Aunque existen otras plataformas que ofrecen frameworks diferentes, OpenApi 3 es la más utilizada y aceptada en el mercado dado que la documentación que genera puede utilizarse directamente para automatizar procesos dependientes de APIs, además que se puede encontrar integrado en las herramientas en los principales API Management del mercado. 

Es importante destacar que la definición de los atributos y valores, proviene de los acuerdos previos con Telefónica Global, o con el equipo interno de TI, los cuales van a generar el OpenApi 3 correspondiente para iniciar los desarrollos.

Las rutas para obtener la información de la documentación y especificación de los servicios expuestos por las aplicaciones desarrolladas con el framework son las siguientes: 

- **Api-Swagger: CONTEXT_PATH/v3/api-docs**, muestra la información de las API-REST de la aplicación en formato JSON. Esta información se puede llevar a un editor para su mejor visualización (ejm: [https://editor.swagger.io/)](https://editor.swagger.io/)). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-21.PNG)

- **Swagger UI: CONTEXT_PATH/swagger-ui/index.html**, muestra de forma visual e interactiva la información de las API-REST de la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-22.PNG)

Para deshabilitar los endpoint del OpenApi se require utilizar una versión de Génesis 1.5.4 o superior con la finalidad de poder utilizar la propiedad springfox.documentation.enabled con el valor de false.

## 10. Comunicación entre Microservicios[](20_LINEAMIENTOS.md)

La comunicación entre microservicios tiene que ser eficiente y sólida. Con una gran cantidad de pequeños servicios interactuando para realizar una sola transacción. 

Existen dos patrones de mensajería básicos que los microservicios pueden usar para comunicarse entre ellos: 

- **Comunicación sincrónica.** En este patrón, un servicio llama a una API REST que otro servicio expone mediante un protocolo como HTTP/HTTPS. Esta opción es un patrón de mensajería sincrónico porque el autor de la llamada espera a la respuesta del receptor. 
- **Paso de mensajes asincrónicos.** En este patrón, un servicio envía el mensaje sin esperar por la respuesta, y uno o más servicios procesan el mensaje de forma asincrónica. 

Para el proyecto de Arquitectura Digital, se define que la comunicación dentro de la capa de contenedores se realiza de manera síncrona y reactiva con el uso del patrón Reactor, que permite manejar flujos de eventos de las operaciones realizadas entre los microservicios. Mientras que las conexiones entre los microservicios hacia la capa de legados y Core se realizará de manera síncrona.  

Para consumir microservicios se exponen APIs a través de un API Management con el protocolo HTTPS,y se considera el estándar REST para obtener datos y realizar operaciones sobre ellos sin estructuras de datos complejas.  

## 11. Activos de Arquitectura[](20_LINEAMIENTOS.md)

Los activos de Arquitectura de Integración, están orientados a componentes de software que encapsulan funcionalidades Cross, que deben ser consideradas bajo una arquitectura de microservicios y que deben estar homologados para ofrecer el nivel de servicio adecuado.

#### 11.1. Componente CORE del framework[](20_LINEAMIENTOS.md)

Genesis es el framework backend el cual está basado en spring boot, la nueva versión del framework 1.4.x utiliza gradle como gestor de dependencias y está construido bajo una estructura monorepo.

1. 

**fr-genesis-framework**: el framework se encuentra ubicado en [fr-genesis-framework](https://bitbucket.org/telefonica-peru/fr-genesis-framework) y  consta de los siguientes componentes

1.1. **fr-genesis-core**:Componente core que posee las clases bases del proyecto TdP Framework Génesis; como excepciones, models, decorators, constants, annotations. El componente se encuentra ubicado en: [genesis-core](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-support)

1.2. **fr-genesis-core-support**: Componente core que posee las clases bases del proyecto TdP Framework Génesis; como interceptors, audits, sender. El componente se encuentra ubicado en: [genesis-support](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-support)

1.3. **fr-genesis-starters**:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | 1.3.1. **genesis-starter-web:**: Starter medular del Framework TDP, posee los handler para validación de campos, formato de mensajes de error, estatus http, auditoría en la llamadas y respuestas de los endpoints para reportarlos a la herramienta de monitoreo, anotaciones para validación de campos, carga de configuraciones (yml, properties), realiza la ejecución del microservicio, utilitario para Excepciones y llamadas a HTTP, configuración de swagger. El componente se encuentra ubicado en: [genesis-starter-web](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-web)  1.3.2. **genesis-core-starter-ws**: Starter que permite, La abstracción de la configuración que se debe hacer cuando se desarrolla un cliente web service soap para desacoplando de la capa Business la lógica no funcional relacionada a la conexión y parseo de la comunicación web service SOAP. El componente se encuentra ubicado en: [genesis-starter-ws](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-ws)  1.3.3. **genesis-starter-tablestorage**: Stater que permite abstraer la lógica de inserción, actualizaciones, eliminaciones de información almacenada en el Table Storage de Azure. El componente se encuentra ubicado en: [genesis-starter-tablestorage](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-tablestorage)  1.3.4. **genesis-starter-cosmosdb**: Stater que permite la conexión y manejo de datos utilizando un Azure CosmosDB: [genesis-starter-cosmosdb](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-cosmosdb)  1.3.5. **genesis-starter-notification**: Stater que gestiona el envío de mensajes de forma asíncrona al proceso de notificación hacia APIs Externas: [genesis-starter-notification](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-notification)  1.3.6. **genesis-starter-tokenonpremise**: Stater que obtiene el access_token requerido para utilizar las APIs ubicadas en el API Management OnPremise: [genesis-starter-tokenonpremise](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-tokenonpremise)  1.3.7. **genesis-starter-webclient**: Stater con una variedad de filtros que se pueden agregar al cliente Web de Webflux (WebClient) para facilitar la trazabilidad de las peticiones: [genesis-starter-webclient](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-webclient) |
| --- | --- |

2. 

**fr-genesis-dependencies:** Componente en maven, que gestiona las dependencias comunes para los proyectos de microservicios que usen el framework Génesis. El componente se encuentra ubicado en [https://bitbucket.org/telefonica-peru/fr-genesis-dependencies](https://bitbucket.org/telefonica-peru/fr-genesis-dependencies)

3. **fr-genesis-dependencies-plugin:** Plugin en gradle, que gestiona las dependencias comunes para los proyectos de microservicios que usen el framework Génesis. El componente se encuentra ubicado en [https://bitbucket.org/telefonica-peru/fr-genesis-dependencies-plugin](https://bitbucket.org/telefonica-peru/fr-genesis-dependencies-plugin)
4. **cfg-genesis-dependencies:** Contiene las diferentes versiones del archivo libraries.gradle, libraries-1.0.gradle, etc. Su ubicación se encuentra en [https://bitbucket.org/telefonica-peru/cfg-genesis-dependencies](https://bitbucket.org/telefonica-peru/cfg-genesis-dependencies)
5. **cli-genesis-generico:** Arquetipo base, para generar un proyecto en microservicios utilizando el framework génesis se encuentra ubicado en [https://bitbucket.org/telefonica-peru/cli-genesis-generico](https://bitbucket.org/telefonica-peru/cli-genesis-generico)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-23.PNG)

#### 11.1. Componentes de soporte del framework[](20_LINEAMIENTOS.md)

a- **Auditoria**
    El componente de auditoria el cual es altamente desacoplado, embebido, asíncrono, seguro y de alto rendimiento usado para la gestión de auditoria. Este componente está principalmente administrado por la plataforma quien a través de un agente enviará las trazas generadas a una herramienta centralizada.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-24.PNG)

b- **Catálogo de errores**
    Elementos del framework ubicados en el genesis-starterweb, es el responsable de gestionar el componente de catálogo de errores, el cual a través de un microservicio gestiona el catalogo desde una fuente externa. Este componente está detallado extensamente en la sección correspondiente. 

c- **OpenApi 3**
    Componente que encapsula el estándar del mercado OpenApi3, que permite homologar la descripción del microservicio y su API. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-25.PNG)

d- **Bean Validate**
    Componente encargado de encapsular las validaciones requeridas en los request, response o cualquier atributo que debe ser considerado en cualquier microservicio (Por ejemplo en los headers). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-27.PNG)

e- **Gestor de dependencias Gradle**
    Componente encargado de encapsular las las dependencias del framework génesis y las librerías que necesita el framework, abstrae la configuración de dependencias, plugins de verificación de calidad de código y otras configuraciones generales.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-28.PNG)

*Diagrama de componentes del gesto de dependencias génesis-dependencies-plugin.jar*

#### 11.2. Arquetipos base del framework[](20_LINEAMIENTOS.md)

Los activos de Arquitectura de Integración incluyen un proyecto desarrollado en node.js (nd-genesis-tdp-cli) para la creación de los arquetipos base para la creación de microservicios. A continuación se muestra el diagrama de componentes para la generación del arquetipo base de microservicios. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-29.PNG)

*Diagrama de componentes generación del arquetipo base de microservicios*

## 12. Uso de Componentes[](20_LINEAMIENTOS.md)

#### 12.1. Uso de los componentes del framework[](20_LINEAMIENTOS.md)

Para utilizar estas dependencias la configuración principal es en el archivo POM del microservicio, agregando: 

```
```

```
```

| 1 2 3 4 5 | <dependency>      <groupId>com.tdp.genesis</groupId>         <artifactId>{nombre_dependencia}</artifactId>         <version>${genesis.version}</version>   </dependency> |
| --- | --- |

Para el escenario del microservicio GVS, se realizaron los siguientes ajustes (para mayor detalle este componente está ubicado en: [https://bitbucket.org/telefonica-peru/ms-genesis-gvs](https://bitbucket.org/telefonica-peru/ms-genesis-gvs)): 

Se debe incluir dentro de la configuración del contexto lo siguiente:

a- Configuración del Bean:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-30.PNG)

b- Valores de Configuración. Los atributos configurados deben ser los siguientes: 

| Atributo | Obligatorio | Descripción |
| --- | --- | --- |
| DefaultUri | Si | La Uri que corresponde al cliente Web Service. |
| Interceptors | No | En caso que el Web Service requiera autenticación a través de un usuario y contraseña. |
| Marshaller | Si | Nombre del paquete donde está el ObjectFactory de Jaxb. |
| UmMarshaller | Si | Nombre del paquete donde está el ObjectFactory de Jaxb. |

c- Trazabilidad.  En caso que se quiera visualizar el request y el response en el log de forma asincrónica se debe configurar la siguiente propiedad en el archivo logback_spring.xml:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-31.PNG)

d- Invocación. El cliente provee dos métodos muy útiles: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-32.PNG)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-33.PNG)

Este método es utilizado para hacer una llamada al webservice y obtener un objeto Single. Este método es equivalente al del mismo nombre del WebServiceTemplate. Ejemplo de Uso: 

La otra forma de invocarlo es a través de un **nonBlock**. 

Este método se puede usar para hacer una llamada usando otro método del WebServiceTemplate. Como el cliente provisto hereda de la clase WebServiceGatewaySupport, se puede obtener el template y entregarle al método una llamada bloqueante y éste la encapsularía en un Single. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-34.PNG)

Este método se puede usar para hacer una llamada usando otro método del WebServiceTemplate. Como el cliente provisto hereda de la clase WebServiceGatewaySupport, se puede obtener el template y entregarle al método una llamada bloqueante y éste la encapsularía en un Single. 

#### 12.2. Uso de cliente generador del arquetipo del framework[](20_LINEAMIENTOS.md)

Como paso previo a la instalación del CLI es importante que los archivos de configuración para Node ($HOME/.npmrc) adicionalmente en caso se seleccione el gestor de dependencia Maven ($HOME/.m2/settings.xml) tengan los parámetros establecidos en el documento de lineamientos de DevOps para ambas configuraciones.  

En caso se selecccione el gestor de depdencias gradle deberá comprobar antes estén activos los repositorios gradle necesarios para lo cual deberá coodinar con el grupo Devops. 

Para su primera instalación: 

```
```

```
```

| 1 | npm install -g @tdp/tdp-cli |
| --- | --- |

Para su actualización: 

```
```

```
```

| 1 | npm install -g @tdp/tdp-cli --force |
| --- | --- |

Para su desinstalación: 

```
```

```
```

| 1 | npm uninstall -g @tdp/tdp-cli |
| --- | --- |

Para la ejecución del TdP-CLI ejecutamos el siguiente comando: 

```
```

```
```

| 1 | tdp |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-35.PNG)

```
```

```
```

| 1 | tdp microservice |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-36.PNG)

## 13. Adecuaciones para DevOps[](20_LINEAMIENTOS.md)

En esta sección se detallan como ajustar los desarrollos de microservicios a lineamientos o definiciones que se tienen que cumplir para DevOps.

#### 13.1. Restricción para el @RequestMapping[](20_LINEAMIENTOS.md)

El basePath del endpoint a ser expuesto por el microservicio deberá estar presente exclusivamente en la anotación @RequestMapping de cada clase controladora con el mismo valor en todas ellas, de la siguiente manera:

```
```

```
```

| 1 | @RequestMapping("/basepath/to/endpoint") |
| --- | --- |

Adicionalmente, la anotación no deberá dentro de ningún bloque de comentarios o estar en una línea comentada de ninguna clase controladora. Por ejemplo:

```
```

```
```

| 1 | // @RequestMapping("/basepath/to/endpoint") |
| --- | --- |

ó

```
```

```
```

| 1 2 3 | /* @RequestMapping("/basepath/to/endpoint") */ |
| --- | --- |

Es importante resaltar que el valor del path en la anotación @RequestMapping deberá tener el mismo valor en todas las clases controladoras del microservicio. El siguiente ejemplo es un caso a evitar:

```
```

```
```

| 1 2 3 4 | @RequestMapping("/basepath/v1/endpoint") public class ControladorA { ... } |
| --- | --- |

```
```

```
```

| 1 2 3 4 | @RequestMapping("/basepath/v2/endpoint") public class ControladorB { ... } |
| --- | --- |

En este caso tenemos dos controladores que tienen una definición diferente de la ruta base, lo cual se debe evitar.

De igual manera, tampoco se deberá definir el basePath como valor del property context-path en el archivo application.yml y conservar el valor que ya trae por defecto el microservicio cuando se genera con el TDP-CLI. Por ejemplo:

```
```

```
```

| 1 2 3 | server:     servlet:       context-path: /custom-path |
| --- | --- |

- **Por recomendación se debe de manejar todo dentro de un solo Controller.**

## 14. Capa de Negocio[](20_LINEAMIENTOS.md)

- La información de negocio residen en los sistemas Onpremise. 
- De las aplicaciones frontend, su capa de backend (nube) debe de tener sólo lógicas de orquestación, comportamiento para el frontend (BFF).
- El manejo del token (Oauth 2.0) de consumo de las APIs deberá ser gestionado por la capa de integración de microservicio para el acceso a las APIs de otras redes.

## 15. Escenarios de integración[](20_LINEAMIENTOS.md)

Se especifican las conexiones que hay entre los componentes en los diferentes entornos de la nube y OnPremise: 

- **RCO:** Red Corporativa 
- **RSE:** Red de servicios 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/escenarios_integracion.png)

a- Desde RCO a RSE:
    La conexión se pasará a través del Datapower interno del RCO hacia el ESB del RSE. 

b- Desde RSE a RCO:
    La conexión de los componentes irá hacia el Datapower interno del RCO. 

Cuadro de decisiones para la integración de entornos: 

|  | Api Management (On Premise) | API Management (Azure) | API Connect (IBM Cloud) | Third Party Integration |
| --- | --- | --- | --- | --- |
| App Service (Azure) | No aplica No aplica | 1. Debe de manejar Token de sesión generada por Azure AD B2C para aplicaciones con autenticación o el APP token para aplicaciones sin autenticación. 2. Consumo hacía MicroServicios AKS | No aplica | 1. Consumo usando el API Management de Azure. 2. Se solicitará crear una red privada hacía los proveedores del servicio usando VPN de API Management. 3. HTTP Headers |
| AKS (Azure) | 1. Debe de manejar Token de sesión de usuario interno/Aplicación (Oauth 2.0 + ClienteId+ SecretId) 2. Consumos hacía T-Open, para realizar composiciones. 3. Orientado a mensaje SID. | No Aplica | 1. Debe de manejar Token de aplicación generada por el API Connect (Oauth 2.0 + ClienteId+ SecretId) 2. Consumo hacía servicios expuestos en cloud foundry, para realizar orquestaciones de información. | 1. Consumo usando el API Management de Azure. 2. Se solicitará crear una red privada hacía los proveedores del servicio usando VPN de API Management. 3. HTTP Headers |
| Cloud Foundry (IBM Cloud) | 1. Debe de manejar Token de sesión de usuario interno/Aplicación (Oauth 2.0 + ClienteId+ SecretId) 2. Consumos hacía T-Open. | 1. Debe de manejar Token de aplicación generada por el API Management de Azure (Oauth 2.0 + ClienteId+ SecretId) 2. Consumo para orquestas otros microservicios reutilizables (ejem. Ms utilitarios). | 1. Debe de manejar Token de aplicación generada por el API Connect (Oauth 2.0 + ClienteId+ SecretId) 2. Consumo entre servicios expuestos en la nube de IBM. | 1. Consumo usando el API Connect de IBM Cloud. 2. Se solicitará un bloqueo de volumetría en el proveedor de servicios. 3. Se solicitará HTTP Headers. |
| Aplicación OnPremise (RCO) | No aplica | 1. A través del Data Power Externo con el componente de MPG. 2. Se internalizará a través del BUS de RCO y será consumido desde ahí. | No aplica | 1. A través del Data Power Externo con el componente de MPG. 2. Establecer una VPN con el proveedor de servicios. 3. Se internalizará a través del BUS de RCO y será consumido desde ahí. |
| Aplicación OnPremise (RSE) | No aplica | No aplica | No aplica | 1. A través del Data Power Externo con el componente de MPG. 2. Establecer una VPN con el proveedor de servicios. 3. Se internalizará a través del BUS de RCO y será consumido desde ahí, usando el Data Power Interno. |

#### 15.1. Integración entre Azure y RCO para el uso de Kafka[](20_LINEAMIENTOS.md)

###### 15.1.1 Publicador (Cloud) – Suscriptor (OnPremise)[](20_LINEAMIENTOS.md)

En este escenario, el flujo de eventos se da desde la nube, y son procesados por componentes OnPremise. 

a- **Publicación de eventos:**  Se realiza invocando el API Management OnPremise que expone el servicio que realiza la función de enviar la trama al tópico de Kafka. Esta publicación se hará mediante un servicio con múltiples operaciones por cada tópico de Kafka.

b- **Suscripción de eventos:** Se realiza suscribiendo de manera local al tópico correspondiente. Cada suscriptor tendrá un Group ID de suscripción independiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/Cloud_OnPremise.png)

###### 15.1.2 Publicador (OnPremise) – Suscriptor (Cloud)[](20_LINEAMIENTOS.md)

En este escenario, el flujo de eventos se da desde onPremise, y son procesados por componentes en la nube.

c- **Publicación de eventos:**  Se realiza enviando de manera local los eventos al tópico de Kafka. 

d- **Suscripción de eventos:** Se realiza suscribiendo los componentes de la nube al tópico de Kafka a través de una VPN. Cada suscriptor tendrá un Gropu ID de suscripción independiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/OnPremise_Cloud.png)

Para el consumo de los mensajes en tópicos de Kafka, se hará uso de las bibliotecas de Kafka de Spring.

**Configuración de la conexión**

La configuración de la conexión se hará a través de una clase KafkaConfig, la cual tendrá el objeto con los parámetros de conexión a los brokers y el GroupId del consumidor que se esté creando:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-43.PNG)

También contendrá la implementación de métodos para la creación de los objetos de conexión:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-44.PNG)

Los valores de los parámetros usados anteriormente se deben obtener del config-server, al cual se referenciarán desde una clase de Property:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-45.PNG)

**Consumo de mensajes**

El consumo de los mensajes se realizará implementando un método que tenga el tag @KafkaListener, el cual tendrá como parámetro el nombre del tópico a consumir.

Este es un ejemplo del método que implementa el consumo del tópico mencionado anteriormente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-46.PNG)

#### 15.2 Integración con base de datos relacionales[](20_LINEAMIENTOS.md)

Para realizar la integración con base de datos se recomienda utilizar frameworks que están orientado a ello, por ejemplo, como etapa inicial se puede emplear Spring Data tanto para las integraciones a nivel Cloud como On Premise.

**En los escenarios donde se integre con base de datos legadas y ya cuenten con Stored Procedure, se puede mantener el uso de los frameworks para hacer llamado a estos componentes.**

Las integraciones nuevas que se realicen con base de datos deben de considerar los siguientes puntos:
* Patrones de microservicios:
    * Base de datos por servicio:

     Se debe de mantener los datos persistentes de cada microservicio privados para ese servicio y accesibles solo a través de su API.
      

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/DBPerMS.PNG)

```
```

```
```

| 1 2 | **En caso de que se necesite realizar un query complejo se recomienda utilizar el patrón "API Composition" a nivel de microservicios que no se encuentran bajo una arquitectura orientada a eventos.**  </br> |
| --- | --- |

- Buenas prácticas de JPA:
    * Definir clases JPA para almacenar los datos de la entidad.
    * Obtener solo los datos que se necesitan mediante paginación o columnas especificas.
    * Utilizar constantes para las consultas, parámetros y atributos.

**Es importante tener en cuenta que para tener tiempo de respuesta bajos el DBA en conjunto con el responsable de la solución debe de optimizar la base de datos, por ejemplo: Manejo de indices**

###### 15.2.1 Hikari Connection Pool[](20_LINEAMIENTOS.md)

Al utilizar Spring Boot 2.x.x para la creación de aplicaciones se utiliza Hikari CP por defecto como gestor de pool de conexiones a las bases de datos. Las configuraciones que se utilizan son las siguientes:

| Parámetro | Valor por defecto | Descripción |
| --- | --- | --- |
| spring.datasource.hikari.minimumIdle | 10 | Número mínimo de conexiones inactivas que se puede mantener en el pool de conexiones. |
| spring.datasource.hikari.maximumPoolSize | 10 | Indica el tamaño máximo que vamos a tener en el pool de conexiones. |
| spring.datasource.hikari.connectionTimeout | 30000 | Indica el número máximo de milisegundos que el servicio puede esperar a obtener una conexión. |
| spring.datasource.hikari.idleTimeout | 600000 | Tiempo máximo que vamos a permitir que una conexión este inactiva en el grupo de conexiones. |
| spring.datasource.hikari.autoCommit | true | Establece confirmación automática de las conexiones que son devueltas al Pool de conexiones. |
| spring.datasource.hikari.maxLifetime | 1800000 | Tiempo en milisegundos de vida útil después que se cierra una conexión. No se debe de definir tiempos altos. |
| spring.datasource.hikari.keepaliveTime | 0 | Controla la frecuencia con la que se intentará mantener activa una conexión para evitar que la base de datos o la infraestructura de red agoten el tiempo de espera. Este valor debe ser menor que el valor maxLifetime y solo ocurrirá en una conexión inactiva. |

## 16. Monitorireo de salud de los microservicios[](20_LINEAMIENTOS.md)

Con el motivo de facilitar el monitoreo de los microservicios se usa el patron Health Check utilizando la dependencia de Spring Boot Actuator. Si el microservicio fue construido con el TDP-CLI ya se encuentra incorporado en el pom.xml:

```
```

```
```

| 1 2 3 4 | <dependency>     <groupId>org.springframework.boot</groupId>     <artifactId>spring-boot-starter-actuator</artifactId> </dependency> |
| --- | --- |

Actuator define un modelo como plug and play y extensible sin depender de MVC para esto. Por lo tanto, se puede aprovechar tanto MVC y WebFlux como tecnología web subyacente. Además, en el futuro otras tecnologías se podrían agregar al actuator (como prometheus) implementando los adaptadores correctos.

El uso del actuator viene definido según su valores por defecto y por lo tanto solo se exponen /actuator/info y /actuator/health. Para mayor información sobre la activación o restricción de algún endpoint o funcionalidad de Spring Boot Actuator por favor acudir a su [documentación](https://bit.ly/3diaTY3)

## 17. Anexos[](20_LINEAMIENTOS.md)

| Nombre | Ubicación |
| --- | --- |
| Buenas prácticas Java | https://bit.ly/3diaTY3 |
| Buenas prácticas Integración | https://bit.ly/2SCmc5C |
