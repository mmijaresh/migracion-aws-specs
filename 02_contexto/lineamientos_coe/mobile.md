# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Vista General > Roadmap
**Ruta original:** `Vista General/Roadmap.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/overview/roadmap/

# Roadmap

Roadmap 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/roadpmap.jpeg)

---

# SECCION: Lineamiento > Lineamientos Generales
**Ruta original:** `Lineamiento/Lineamientos Generales.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/guide-general/

# Lineamientos

Fecha: 18-11-2024 21:23 

## 1. Sonar

### 1.1 Sonar como herramienta de revisión de código

Sonar se debe usar como herramienta de revisión automática de código typescript o javascript para detectar bugs, vulnerabilidades y code smells, logrando así calidad en el código. 

El uso de Sonar ya viene definido e integrado en el flujo de los lineamientos de DevOps. Angular y React, ambos se analizan como typescript o javascript no se maneja una configuración especial para alguno de ellos. 

### 1.2 Definiciones relacionadas

- 

Quality Gate: Umbral de calidad del código. Establecido en 75%. Puede tener 2 valores: 

  - Passed: Aprobado, paso la puerta de calidad. Para esto se logra la cobertura de test unitarios. 

  - Failed Fallido, no cumple con la puerta de calidad. 

- Bugs: Errores de codificación, deben ser superados. 

- Code Smell: Posible error en el código, debe analizarse el nivel de severidad del posible error en el fragmento de código para poder superarlo. 

## 2. Consideraciones en el desarrollo de aplicaciones web y móvil

### 2.1. Políticas de privacidad Google

En mayo de 2019, Chrome anunció su plan para desarrollar un modelo seguro por defecto para el manejo de cookies. Esta iniciativa destaca la promesa de Chrome de una experiencia de navegación más segura y rápida. El objetivo de Chrome es aumentar la transparencia, la elección y el control. Los usuarios deben saber cómo se les rastrea, quién los está rastreando y las formas de controlar la información compartida. Con la afluencia de preocupaciones de privacidad y posibles ataques entre sitios, Chrome está tomando medidas para proteger a sus usuarios. Estos cambios afectarán drásticamente a los anunciantes, editores o cualquier empresa que dependa de las cookies para dirigirse a su audiencia. Asegúrese de prepararse con anticipación para que sus usuarios no experimenten interrupciones. 

A partir del 4 de febrero de 2020, Google Chrome dejo de enviar cookies de terceros en solicitudes entre sitios a menos que las cookies estén protegidas y marcadas mediante un estándar IETF llamado SameSite. 

Nuestros amigos de Heroku realizaron un informe genial respecto a este cambio: 

[https://blog.heroku.com/chrome-changes-samesite-cookie](https://blog.heroku.com/chrome-changes-samesite-cookie) 

**Última actualización:** 

8 de enero de 2021:  El comportamiento moderno de SameSite ( SameSite = Lax de forma predeterminada, SameSite = None requiere Secure y  Schemeful Same-Site ) se habilitará de forma predeterminada para Android WebView en aplicaciones destinadas a Android S y versiones posteriores. Las aplicaciones existentes no se verán afectadas hasta que decidan actualizarse para apuntar a Android S. Android S aún no se ha lanzado. Las aplicaciones existentes se pueden probar con el nuevo comportamiento moderno de SameSite alternando el indicador webview-enable-modern-cookie-same-site en la interfaz de usuario del desarrollador . 

más información en
[https://www.chromium.org/updates/same-site](https://www.chromium.org/updates/same-site) 

### 2.2. Protocolos Ionic

En las aplicaciones hibridas de Ionic se puede obtener un error de CORS al intentar loguearse con una API de Azure, cuando eso suceda deberan de verificar si el dominio por defecto de ionic este agregado dentro del proyecto de azure, esta configuración la tiene que hacer desde el portal de Azure, cabe resaltar que este problema ya lo tiene mapeado el equipo de Microsoft, pueden ver el seguimiento de la incidencia en: 

[https://feedback.azure.com/forums/248703-api-management/suggestions](https://feedback.azure.com/forums/248703-api-management/suggestions) 37557523-add-support-for-ionic-scheme-in-cors-policy 

[https://forum.ionicframework.com/t/preflight-response-is-not-successful-in-capacitor-ios-platform/168433/11](https://forum.ionicframework.com/t/preflight-response-is-not-successful-in-capacitor-ios-platform/168433/11) 

## 3. Versionamiento de las aplicaciones y librerías

Dirígete al siguiente hipervínculo donde se detalla la manera de realizar el versionamiento de las aplicaciones y librerías. 

[https://ad-tdp.azurewebsites.net/lineamientos/frontend/versionamiento-de-las-aplicaciones-y-librerias](https://ad-tdp.azurewebsites.net/lineamientos/frontend/versionamiento-de-las-aplicaciones-y-librerias) 

## 4. Estrategia OAuth 2.0

En el siguiente hipervínculo se describe el flujo de la estrategia Oauth 2.0.
[https://ad-tdp.azurewebsites.net/lineamientos/frontend/token-oauth-20](https://ad-tdp.azurewebsites.net/lineamientos/frontend/token-oauth-20) 

## 5. Anexos

| NOMBRE | UBICACIÓN |
| --- | --- |
[https://ad-tdp.azurewebsites.net/../azure-active-directory-b2c](https://ad-tdp.azurewebsites.net/lineamientos/frontend/azure-active-directory-b2c) | Azure Active Directory B2C |  |
[https://ad-tdp.azurewebsites.net/../versionamiento-de-las-aplicaciones-y-librerias](https://ad-tdp.azurewebsites.net/lineamientos/frontend/versionamiento-de-las-aplicaciones-y-librerias) | Versionamiento de aplicaciones y librerías |  |
[https://ad-tdp.azurewebsites.net/../adherencia](https://ad-tdp.azurewebsites.net/lineamientos/frontend/adherencia) | Activo de adherencia frontend |  |
[https://ad-tdp.azurewebsites.net/../grabador-de-audio](https://ad-tdp.azurewebsites.net/lineamientos/frontend/grabador-de-audio) | Componente grabador de audio |  |
[https://scgenesisdesignsystemdevendpointcdn.azureedge.net](https://scgenesisdesignsystemdevendpointcdn.azureedge.net/) | Guía de components web alineado al CoE Experiencia cliente |  |

---

# SECCION: Lineamiento > Aceleradores de aplicaciones CLI
**Ruta original:** `Lineamiento/1. Aceleradores de aplicaciones CLI (Common Line Interface).md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/acc-app-cli/

# Aceleradores de aplicaciones CLI

Fecha: 18-11-2024 21:15 

## 1. **Aceleradores de aplicaciones CLI (Common Line Interface)**

El TDP-CLI es una aplicación desarrollada en NODE.js, tiene varios propósitos tales como: levantar un Mock Server, crear proyectos, (microservicios, web app en angular, custom elements en angular), entre otros, con su scaffold ya optimizado. 

Para instalar éste CLI se debe tener los siguientes prerrequisitos: ***node.js (14.x.x LTS) + NPM*** 

Luego, se debe solicitar a la mesa de Arquitectura Digital el usuario para configurar el. npmrc para poder tener acceso al artifactory. 

Una vez obtenido el usuario, abrir la consola de comando y ejecutar: 

- **npm config edit open** 

Una vez dentro del editor de texto, pegar el contenido entregado por la mesa de Arquitectura Digital, guardar y cerrar. 

Luego colocar: 

- **npm install -g @tdp/tdp-cli@latest** 

En caso de detectar algún error en la ejecución de la instalación del CLI (dependencia nodegit) revisar la instalación de los módulos Python y VsBuildTools ejecutando el comando: 

- **npm install --global --production windows-build-tools** 

También puedes instalarlo por separado. Python 3.8, vs_BuildTools. 

En caso de presentar un error de instalación con el código de UNNEXPECTED END OF JSON, ejecutar el comando: 

- **npm cache clean --f** 

Para correr el CLI: 

- `tdp ` 

Luego aparece la siguiente consola, en donde podemos ejecutar las opciones que deseemos. 

**Figura 4.** TDP – CLI 1.1.56

---

# SECCION: Lineamiento > 1. Aceleradores de aplicaciones CLI (Common Line Interface)
**Ruta original:** `Lineamiento/1. Aceleradores de aplicaciones CLI (Common Line Interface).md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/acc-app-cli/

# Aceleradores de aplicaciones CLI

Fecha: 18-11-2024 21:15 

## 1. **Aceleradores de aplicaciones CLI (Common Line Interface)**

El TDP-CLI es una aplicación desarrollada en NODE.js, tiene varios propósitos tales como: levantar un Mock Server, crear proyectos, (microservicios, web app en angular, custom elements en angular), entre otros, con su scaffold ya optimizado. 

Para instalar éste CLI se debe tener los siguientes prerrequisitos: ***node.js (14.x.x LTS) + NPM*** 

Luego, se debe solicitar a la mesa de Arquitectura Digital el usuario para configurar el. npmrc para poder tener acceso al artifactory. 

Una vez obtenido el usuario, abrir la consola de comando y ejecutar: 

- **npm config edit open** 

Una vez dentro del editor de texto, pegar el contenido entregado por la mesa de Arquitectura Digital, guardar y cerrar. 

Luego colocar: 

- **npm install -g @tdp/tdp-cli@latest** 

En caso de detectar algún error en la ejecución de la instalación del CLI (dependencia nodegit) revisar la instalación de los módulos Python y VsBuildTools ejecutando el comando: 

- **npm install --global --production windows-build-tools** 

También puedes instalarlo por separado. Python 3.8, vs_BuildTools. 

En caso de presentar un error de instalación con el código de UNNEXPECTED END OF JSON, ejecutar el comando: 

- **npm cache clean --f** 

Para correr el CLI: 

- `tdp ` 

Luego aparece la siguiente consola, en donde podemos ejecutar las opciones que deseemos. 

**Figura 4.** TDP – CLI 1.1.56

---

# SECCION: Lineamiento > Arquitectura React Native
**Ruta original:** `Lineamiento/Arquitectura React Native.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/react-native-arq/

# Arquitectura React Native

Fecha: 15-11-2024 18:37 

## 1. Detalle de la Arquitectura

## 1.1. Stack tecnológico

- **1. Expo**
    Framework y plataforma para desarrollar aplicaciones móviles con **ReactNative**. Simplifica el proceso de desarrollo al ofrecer herramientas, librerías y servicios preconfigurados para construir aplicaciones móviles en **iOS**, **Android**, y la **web** de manera eficiente. 

- **2. Typescript** 
    Lenguaje de programación de código abierto que se basa en **JavaScript**, pero añade características como el **tipado estático** y herramientas avanzadas para mejorar la productividad y la escalabilidad en proyectos. Es conocido como un **superset** de JavaScript, ya que cualquier código válido de JavaScript también lo es en TypeScript. 

## 2.1. Estructura de carpetas

La estructura de carpetas sigue la organización basada en arquitectura limpia y cuenta con una separación entre capas.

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
├── src
│   ├── domain                 # Lógica de negocio (Capa de dominio)
│   │   ├── entities           # Entidades principales
│   │   ├── repositories       # Interfaces de repositorios
│   │   └── usecases           # Casos de uso
│   ├── data                   # Capa de datos
│   │   ├── models             # Modelos de datos
│   │   ├── sources            # Fuentes de datos (API, base de datos local)
│   │   ├── repositories       # Implementación de repositorios
│   └── app                    # Capa de presentación
│       ├── components         # Componentes reutilizables
│       ├── screens            # Pantallas de la aplicación
│       └── viewmodels         # Lógica de presentación (hooks, contextos)

```
|  |  |

---

# SECCION: Lineamiento > Trazabilidad
**Ruta original:** `Lineamiento/Trazabilidad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/trazability/

# Trazabilidad

Fecha: 18-11-2024 21:10 

## 1. Trazabilidad en las aplicaciones

### 1.1. Generación de un ID correlacional para trazabilidad de logs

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
**** `` | UNICA-ServiceId | string | Si | El valor de este elemento debe ser un identificador único de cada ejecución dentro del contexto de la aplicación consumidora. En cada petición la aplicación consumidora debe generar e informar este valor que deberá ser devuelto en la respuesta con el fin de correlacionar los mensajes de petición y respuesta. A diferencia del elemento PID, donde su valor puede ser compartido entre distintas ejecuciones, el valor de este elemento no pude ser compartido entre ejecuciones, aunque se trate de peticiones al mismo servicio.Patrón:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12} |
**** | UNICA-Application | string | Si | Identificación del sistema que origina la petición. |
**** `` | UNICA-PID | string | Si | El valor de este elemento debe ser un identificador único del flujo de ejecución para cubrir funcionalmente las interacciones que se puedan necesitar para completar un proceso o subproceso de negocio, permitiendo al consumidor asociar ejecuciones a varios servicios dentro de la misma unidad funcional. El valor de este elemento deberá ser retornado en la respuesta con el fin de correlacionar los mensajes de petición y respuesta asociados a determinado nivel de agrupación. Por ejemplo, si para realizar alguna tramitación es necesario ejecutar varias operaciones, la aplicación consumidora generará un identificador único que mantendrá vivo en su contexto y que será común en las invocaciones a los servicios implicados.Patrón: '[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}' |
**** | UNICA-User | string | Si | Identificador del usuario del sistema y/o subsistema que inicia la petición. |
**** | UNICA-ServiceId | string | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes a nivel de ejecución |
**** | UNICA-PID | string | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes. |

**Interceptores HTTP** 

- Angular: [https://angular.io/guide/http#write-an-interceptor](https://angular.io/guide/http#write-an-interceptor) 
- React: [https://github.com/axios/axios#interceptors](https://github.com/axios/axios#interceptors)

---

# SECCION: Lineamiento > Componentes UI
**Ruta original:** `Lineamiento/Componentes UI.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/ui-component/

# Componentes UI

Fecha: 21-06-2023 12:38 

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de aplicaciones para los diferentes canales de Telefónica. Estos activos están organizados en componentes moviles, publicados en una guía que muestra las características del componente, su parametrización y adaptabilidad a los diferentes navegadores y las funcionalidades requeridas. Adicionalmente fueron habilitadas las interfaces de comando para la creación de proyectos base. 

## 1. Control de versiones del documento

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/06/2023 | Versión inicial | Lander Saavedra Herrera |

## 2. Propósito

El propósito de este documento es recopilar las diferentes reglas, lineamientos y descripción de los activos de Arquitectura mobile inmersos en Arquitectura Digital. Este documento está dirigido a los arquitectos y demás personal técnico que requiera realizar diseños y construcción de soluciones. 

## 3. Overview Arquitectura Movil

Esta arquitectura se orienta en la definición e implementación de herramientas para la construcción de canales (aplicaciones mobiles, Kotlin, IOs e hibridas), de forma estándar, aprovechando los habilitadores tecnológicos actuales junto con buenas prácticas del mercado, buscando generar valor a los equipos de desarrollo y al negocio poniéndole a su disposición herramientas para la evolución de los servicios que ofrece. 

## 4. Componentes

#### 4.1. tdp-button

###### 4.1.1. Implentación

La clase "TdButton" es una clase personalizada que extiende la funcionalidad de un botón estándar en Android. Proporciona un conjunto de características y estilos específicos que se ajustan a los requisitos de diseño de las aplicaciones de Telefónica.
La implementación del componente "TdpButton" incluye los siguientes aspectos:
Definición de la clase y herencia: La clase "TdButton" se define mediante la palabra clave "class" en Kotlin y hereda de la clase base "Button" proporcionada por el framework de Android. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton.png) 

Estilos y apariencia: El componente "TdpButton" puede definir estilos de apariencia predefinidos que se aplican automáticamente al botón cuando se utiliza. Estos estilos pueden ser configurados en función de los requisitos de diseño de las aplicaciones de Telefónica. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton2.png) 

###### 4.1.2. Propiedades

**Texto (text)**: Esta propiedad representa el texto que se mostrará en el botón. Puede ser utilizado para establecer un texto descriptivo o una etiqueta en el botón. Por ejemplo: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton3.png) 

**Color de fondo (backgroundColor)**: Esta propiedad define el color de fondo del botón. Puede ser utilizado para personalizar la apariencia del botón según los requisitos de diseño. Por ejemplo 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton4.png) 

**Tamaño de fuente (textSize):** Esta propiedad define el tamaño de la fuente del texto del botón. Puede ser utilizado para ajustar el tamaño del texto en función de los requisitos de diseño y legibilidad. Por ejemplo: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton5.png) 

###### 4.1.3. Eventos

**Clic (Click):** El evento de clic se activa cuando el botón es presionado y luego soltado por el usuario. Puedes utilizar este evento para capturar la interacción del usuario con el botón y realizar acciones específicas en respuesta al clic. Por ejemplo: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton6.png) 

**Toque largo (Long Click):** El evento de toque largo se activa cuando el botón es presionado y se mantiene presionado durante un período de tiempo específico. Puedes utilizar este evento para realizar acciones especiales cuando el usuario mantiene presionado el botón durante un tiempo prolongado. Por ejemplo: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton7.png) 

**Estado cambiado (State Changed):** El evento de cambio de estado se activa cuando el estado del botón cambia, por ejemplo, de habilitado a deshabilitado o viceversa. Puedes utilizar este evento para detectar cambios en el estado del botón y tomar acciones en consecuencia. Por ejemplo: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton8.png) 

#### 4.2. tdp-CardView

###### 4.2.1. Implentación

La librería TDPCardView es una herramienta utilizada en el desarrollo de aplicaciones para proporcionar una apariencia visual atractiva y consistente para las mesas de Teléfonica en otras aplicaciones. Esta librería se basa en el concepto de "CardView", que es un componente de interfaz de usuario utilizado comúnmente para mostrar información en forma de tarjetas o paneles. 

La implementación de la librería TDPCardView en otras aplicaciones sigue los siguientes pasos: 

Configuración del entorno de desarrollo: Para comenzar, es necesario tener un entorno de desarrollo adecuado para el desarrollo de aplicaciones Android, como Android Studio. Asegúrate de tener la última versión de Android Studio instalada y configurada correctamente. 

Descarga de la librería TDPCardView: La librería TDPCardView debe estar disponible para su descarga desde un repositorio centralizado o desde una ubicación específica. Puedes obtenerla del repositorio de dependencias de tu proyecto o descargarla desde la página oficial de la librería dentro del artifactory. 

Integración de la librería en el proyecto: Una vez que hayas descargado la librería TDPCardView, debes integrarla en tu proyecto. Esto implica agregar la dependencia de la librería al archivo de configuración de compilación (build.gradle) de tu aplicación. Asegúrate de especificar la versión correcta de la librería en la sección de dependencias. 

Sincronización y actualización del proyecto: Después de agregar la dependencia de la librería en el archivo build.gradle, sincroniza tu proyecto para que las dependencias se descarguen e integren correctamente. Esto se puede hacer utilizando la opción **"Sync Project with Gradle Files" en Android Studio**. 

Uso de TDPCardView en las actividades o fragmentos: Una vez que la librería TDPCardView está correctamente integrada en el proyecto, puedes utilizarla en las actividades o fragmentos de tu aplicación. Para ello, debes agregar el elemento TDPCardView en el diseño XML de tu interfaz de usuario y personalizarlo según tus necesidades. 

Configuración de atributos y estilo: La librería TDPCardView ofrece una serie de atributos y estilos que puedes utilizar para personalizar la apariencia de las tarjetas. Estos atributos incluyen opciones para establecer el fondo, el color de fondo, el margen, la elevación y otros aspectos visuales de la tarjeta. Puedes ajustar estos atributos según el diseño y los requisitos de tu aplicación. 

Implementación de la funcionalidad: Además de proporcionar una apariencia visual atractiva, la librería TDPCardView puede contener otros elementos interactivos, como botones, imágenes o texto. Debes implementar la funcionalidad necesaria en tu código Java, Kotlin e Ionics para responder a las interacciones del usuario con estos elementos. 

Prueba y depuración: Una vez que hayas implementado la librería TDPCardView en tu aplicación, es importante realizar pruebas exhaustivas para asegurarte de que funcione correctamente en diferentes situaciones y dispositivos. Además, debes realizar cualquier depuración necesaria para corregir posibles errores o problemas de rendimiento. 

###### 4.2.2. Propiedades

El TDPCardView es un componente de interfaz de usuario que proporciona una serie de propiedades que se pueden utilizar para personalizar su apariencia y comportamiento. A continuación, se describen algunas de las propiedades más comunes del TDPCardView: 

**android:background**: Esta propiedad permite establecer el fondo del TDPCardView. Puedes utilizar un color sólido (##RRGGBB), un recurso de color o una imagen como fondo. 

**app:cardCornerRadius:** Define el radio de las esquinas del TDPCardView. Puedes establecer un valor numérico en píxeles o utilizar la palabra clave "dp" para especificar el tamaño en unidades de densidad independientes. 

**app:cardElevation:** Esta propiedad establece la elevación del TDPCardView, lo que afecta su sombra. Cuanto mayor sea el valor, mayor será la elevación y más pronunciada será la sombra. 

**app:cardUseCompatPadding:** Si se establece en "true", agrega un relleno interno adicional para garantizar que el contenido del TDPCardView no se recorte por la sombra. Si se establece en "false", el contenido puede superponerse a la sombra. 

**app:cardMaxElevation:** Establece la elevación máxima del TDPCardView. Esto puede ser útil cuando deseas definir una elevación específica para una tarjeta seleccionada o enfocada. 

**app:contentPadding**: Define el relleno interno del TDPCardView. Puedes establecer valores diferentes para el relleno superior, derecho, inferior e izquierdo utilizando la sintaxis "left|top|right|bottom" o establecer un valor único para aplicarlo a todos los lados. 

###### 4.2.3. Eventos

**OnClickListener:** Este evento se activa cuando el usuario hace clic en el TDPCardView. Puedes implementar este evento para realizar acciones específicas cuando se selecciona la tarjeta. 

**OnLongClickListener:** Se activa cuando el usuario mantiene presionado el TDPCardView durante un período prolongado. Puedes utilizar este evento para mostrar opciones adicionales o realizar acciones específicas cuando se mantiene presionada la tarjeta. 

**OnTouchListener:** Permite detectar diferentes acciones táctiles, como toques, movimientos o liberaciones, en el TDPCardView. Esto puede ser útil para implementar interacciones personalizadas o gestos en la tarjeta. 

**OnFocusChangeListener:** Se activa cuando el TDPCardView obtiene o pierde el foco. Puedes utilizar este evento para realizar acciones cuando la tarjeta recibe o pierde el enfoque, por ejemplo, cambiar su apariencia o mostrar información adicional. 

#### 4.3. tdp-CheckBox

###### 4.3.1. Implentación

Instalación: 

Asegúrate de tener Kotlin y Android Studio configurados en tu entorno de desarrollo. 

Abre tu archivo build.gradle del módulo de la aplicación. 

Agrega la dependencia de la biblioteca tdpCheckBox al bloque dependencies: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton9.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton10.png) 

###### 4.3.2. Propiedades

**text**: Esta propiedad permite establecer el texto que se mostrará junto al CheckBox. Puedes asignarle un valor de tipo String para personalizar el texto. 

**isChecked:** Esta propiedad indica si el CheckBox está seleccionado o no. Puedes asignarle un valor booleano (true o false) para establecer su estado. 

**isEnabled:** Esta propiedad determina si el CheckBox está habilitado o deshabilitado. Puedes asignarle un valor booleano para controlar su disponibilidad. 

**textColor:** Esta propiedad permite establecer el color del texto del CheckBox. Puedes asignarle un valor de tipo Int que represente un color. 

###### 4.3.3. Eventos

**onCheckedChangeListener**: Esta propiedad te permite agregar un Listener para detectar cambios en el estado del CheckBox. Puedes asignarle una implementación de la interfaz CompoundButton.OnCheckedChangeListener. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/ui-component/implementaciontdpbutton11.png) 

#### 4.4. tdp-DropDown

###### 4.4.1. Implentación

Dentro del proyecto de la librería, crea una clase llamada "TdpDropdown" que herede de la clase "Spinner". Esta clase contendrá la implementación personalizada del dropdown.
Dentro de la clase "TdpDropdown", agrega una variable privada llamada "dropDown" del tipo "DropDown". Esta variable se utilizará para manejar la lógica del dropdown personalizado proveniente de la librería "com.telefonica.legacy.dropdown".
Implementa los constructores necesarios para la clase "TdpDropdown". Asegúrate de llamar al método "initializeDropDown()" en cada constructor para configurar el dropdown personalizado.
Implementa el método "initializeDropDown()", donde crearás y configurarás el objeto "DropDown". Aquí es donde puedes personalizar el dropdown según tus necesidades.
Dentro del método "initializeDropDown()", también debes establecer un "OnTouchListener" en el componente para capturar el evento táctil del usuario y mostrar el dropdown.
Implementa el método "showDropDown()", que mostrará el dropdown utilizando el método "showAsDropDown()".
Agrega un método "setAdapter()" para que otras aplicaciones puedan establecer el adaptador del dropdown.
Configura el proyecto de la librería para que se compile y genere el archivo de salida de la librería (.aar).
Publica la librería en un repositorio de dependencias o proporciónala a las aplicaciones que deseen utilizarla.
En la aplicación que desee utilizar la librería, agrega la dependencia de la librería en el archivo Gradle (build.gradle) del módulo de la aplicación.
Utiliza la clase "TdpDropdown" en tu aplicación de la misma manera que lo harías con cualquier otro componente de la interfaz de usuario. 

###### 4.4.2. Propiedades

**dropDown:** Es una propiedad privada de tipo "DropDown". Representa el objeto del dropdown personalizado proveniente de la librería "com.telefonica.legacy.dropdown". Esta propiedad se utiliza para manejar la lógica y la interacción del dropdown. 

**Adapter:** Es una propiedad pública que permite establecer el adaptador del dropdown. A través de esta propiedad, se pueden proporcionar los datos que se mostrarán en la lista desplegable del dropdown. Puedes utilizar un adaptador personalizado o uno de los adaptadores predefinidos como "**ArrayAdapter**" o "**CursorAdapter**". 

###### 4.4.3. Eventos

**onTouchEvent()**: Este evento se utiliza para capturar el evento táctil del usuario en el componente. En la implementación, se verifica si el evento es MotionEvent.ACTION_UP, lo que significa que el usuario ha soltado el dedo sobre el componente. En ese caso, se muestra el dropdown llamando al método showDropDown(). 

**showDropDown():** Este método se encarga de mostrar el dropdown en la interfaz de usuario. Verifica si el dropdown no se está mostrando actualmente y, de ser así, utiliza el método showAsDropDown() para mostrarlo en la posición adecuada según la configuración del dropdown. 

#### 4.5. tdp-RadioButton

###### 4.5.1. Implentación

Crea un nuevo proyecto de biblioteca en tu IDE de preferencia y configúralo como una biblioteca de Android. 

Dentro del proyecto de la biblioteca, crea una clase llamada "TdpRadioButton" que extienda de la clase "RadioButton". Esta clase contendrá la implementación personalizada del RadioButton. 

Agrega el paquete correspondiente a la clase "TdpRadioButton" utilizando el nombre de paquete "com.telefonica.legacy.radiobutton". 

Dentro de la clase "TdpRadioButton", puedes agregar propiedades adicionales y métodos personalizados según tus necesidades. Por ejemplo, podrías agregar métodos para personalizar la apariencia, configurar comportamientos específicos, etc. 

Implementa los constructores necesarios para la clase "TdpRadioButton". Asegúrate de llamar al constructor de la clase padre, "RadioButton", utilizando la palabra clave "super" para inicializar correctamente el RadioButton. 

Configura el proyecto de la biblioteca para compilar y generar el archivo de salida de la biblioteca (.aar). 

Publica la biblioteca en un repositorio de dependencias o proporciónala a otras aplicaciones que deseen utilizarla. 

En la aplicación que desee utilizar la biblioteca, agrega la dependencia de la biblioteca en el archivo Gradle (build.gradle) del módulo de la aplicación. 

Utiliza la clase "TdpRadioButton" en tu aplicación de la misma manera que lo harías con cualquier otro componente RadioButton estándar. 

###### 4.5.2. Propiedades

**Texto (text)**: Es una propiedad heredada de la clase "RadioButton" que representa el texto que se muestra junto al botón de opción. Puedes establecer este texto utilizando el método "setText()" o acceder a él utilizando el método "getText()". 

**Estado seleccionado (isChecked)**: Es una propiedad heredada de la clase "RadioButton" que indica si el botón de opción está seleccionado o no. Puedes establecer este estado utilizando el método "setChecked()" o verificar su estado utilizando el método "isChecked()". 

###### 4.5.3. Eventos

**OnClickListener:** Este evento se dispara cuando el usuario hace clic en el botón de opción. Puedes configurar un OnClickListener utilizando el método "setOnClickListener()". Dentro del OnClickListener, puedes realizar acciones específicas según las necesidades de tu aplicación cuando se haga clic en el botón de opción. 

**OnCheckedChangeListener:** Este evento se dispara cuando el estado del botón de opción cambia, es decir, cuando se selecciona o deselecciona. Puedes configurar un OnCheckedChangeListener utilizando el método "setOnCheckedChangeListener()". Dentro del OnCheckedChangeListener, puedes realizar acciones específicas según el estado del botón de opción. 

#### 4.6. tdp-TextField

###### 4.6.1. Implentación

Crea un nuevo proyecto en tu IDE preferido y configúralo como una biblioteca de Android. 

Dentro del proyecto de la biblioteca, crea una clase llamada "TdpTextField" que extienda de una clase base, como "EditText" o "TextInputEditText". Esta clase contendrá la implementación personalizada del campo de texto. 

Agrega el paquete correspondiente a la clase "TdpTextField". Por ejemplo, podrías utilizar el paquete "com.telefonica.library.tdptextfield". 

Dentro de la clase "TdpTextField", puedes agregar propiedades y métodos personalizados según tus necesidades. Por ejemplo, podrías agregar métodos para validar la entrada de texto, establecer estilos personalizados, entre otros. 

Implementa los constructores necesarios para la clase "TdpTextField". Asegúrate de llamar al constructor de la clase base utilizando la palabra clave "super" para inicializar correctamente el campo de texto. 

Configura el proyecto de la biblioteca para compilar y generar el archivo de salida de la biblioteca desde artifactory 

Publica la biblioteca en un repositorio de dependencias o proporciónala a otros desarrolladores que deseen utilizarla. 

Documenta claramente cómo los otros desarrolladores pueden agregar la dependencia de la biblioteca en sus proyectos utilizando el sistema de gestión de dependencias, como Gradle o Maven. 

###### 4.6.2. Propiedades

**Texto (text):** Es una propiedad heredada de la clase base (por ejemplo, EditText o TextInputEditText) que representa el texto actual del campo de texto. Puedes establecer este texto utilizando el método "setText()" o acceder a él utilizando el método "getText()". 

**Hint (hint)**: Es una propiedad heredada de la clase base que representa el texto de sugerencia o guía que se muestra cuando el campo de texto está vacío. Puedes establecer este texto utilizando el método "setHint()" o acceder a él utilizando el método "getHint()". 

**Habilitado (enabled)**: Es una propiedad heredada de la clase base que indica si el campo de texto está habilitado o deshabilitado para interacciones del usuario. Puedes establecer esta propiedad utilizando el método "setEnabled()" o verificar su estado utilizando el método "isEnabled()". 

**Visibilidad (visibility):** Es una propiedad heredada de la clase base que indica si el campo de texto es visible o no en la interfaz de usuario. Puedes establecer esta propiedad utilizando el método "setVisibility()" o verificar su estado utilizando el método "getVisibility()". 

###### 4.6.3. Eventos

**TextChangedListener:** Este evento se dispara cuando el texto dentro del campo de texto cambia. Puedes agregar un TextChangedListener utilizando el método "addTextChangedListener()". Dentro del TextChangedListener, puedes realizar acciones específicas según los cambios en el texto, como validar la entrada o actualizar otros elementos de la interfaz de usuario. 

**FocusChangeListener:** Este evento se dispara cuando el campo de texto gana o pierde el foco. Puedes agregar un FocusChangeListener utilizando el método "setOnFocusChangeListener()". Dentro del FocusChangeListener, puedes realizar acciones específicas cuando el campo de texto obtiene o pierde el foco, como mostrar u ocultar elementos adicionales en la interfaz de usuario. 

**OnClickListener:** Este evento se dispara cuando el campo de texto es clicado por el usuario. Puedes agregar un OnClickListener utilizando el método "setOnClickListener()". Dentro del OnClickListener, puedes realizar acciones específicas cuando el campo de texto es clicado, como abrir un selector de fecha o mostrar opciones adicionales. [Previous
              
              
                Trazabilidad](https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/trazability/) [Next
              
              
                Componentes Core](https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/core-component/)

---

# SECCION: Lineamiento > Uso de filterTouchesWhenObscure
**Ruta original:** `Lineamiento/Uso de filterTouchesWhenObscure.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/filtertoucher/

# c

Fecha: 07-05-2024 10:24 

La propiedad *filterTouchesWhenObscured* en Android determina si las entradas táctiles (toques en la pantalla) deben filtrarse cuando la vista está obstruida por otra vista en la jerarquía de vistas. Cuando se establece en *true*, se filtran los eventos táctiles cuando la vista está cubierta, lo que ayuda a prevenir ataques de superposición táctil o "tapjacking". Por otro lado, cuando se establece en *false* o no se configura, los eventos táctiles pueden ser capturados incluso cuando la vista está oculta, lo que podría conducir a una manipulación no autorizada de la aplicación. 

Riesgos del No Uso de *filterTouchesWhenObscured*: 

- Exposición a ataques de superposición táctil (tapjacking). 
- Posibilidad de captura de eventos táctiles por aplicaciones maliciosas superpuestas. 

Beneficios del Uso de *filterTouchesWhenObscured*: 

- Mejora la seguridad al prevenir ataques de superposición táctil. 
- Protege la integridad de la interfaz de usuario al filtrar eventos táctiles no deseados. 

Al seguir los lineamientos proporcionados para establecer *filterTouchesWhenObscured* de manera consistente en todas las actividades de la aplicación, se puede mejorar la seguridad y la experiencia del usuario al mitigar los riesgos asociados con los ataques de superposición táctil. 

**1. Implementación Programática:** 

- Para establecer *filterTouchesWhenObscured* programáticamente en una actividad específica, puedes hacerlo en el método *onCreate* de la actividad de la siguiente manera: 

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
 override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    setContentView(R.layout.activity_main)

    // Establecer filterTouchesWhenObscured en true
    window.decorView.filterTouchesWhenObscured = true
}

```
|  |  |

**2. Implementación por Atributo XML:** 

- Define un estilo en tu archivo *styles.xml* con *android:windowFilterTouchesWhenObscured* establecido en *true*: 

```
1
2
```

```
 name="AppTheme" parent="Theme.AppCompat.Light.DarkActionBar"> 
     name="android:windowFilterTouchesWhenObscured">true 

```
|  |  |

---

# SECCION: Lineamiento > Configuración del agente Android para uso de New Relic
**Ruta original:** `Lineamiento/Configuración del agente Android para uso de New Relic.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/config-agent-android-newrelic/

# Configuración del agente Android para uso de New Relic

Fecha: 28-05-2024 12:31 

Para la configuración del agente se debe obtener previamente el Token de aplicación que autentica cada app que se quiere monitorear. 

Estos son los pasos a seguir para la configuración del agente: 

1. Se agrega las siguientes lineas de código  a los archivos *build.gradle*. Se debe agregar al *build.gradle* del proyecto y a cada sub-modulo que se desea monitorear. 

**Archivo build.gradle a nivel de proyecto** 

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
buildscript {
  repositories {
    mavenCentral()
  }

  dependencies {
    classpath "com.newrelic.agent.android:agent-gradle-plugin:AGENT_VERSION"
  }
}

```
|  |  |

**Archivo build.gradle a nivel de app** 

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
```

```
repositories {
  mavenCentral()
}

apply plugin: 'android'
apply plugin: 'newrelic'

dependencies {
  implementation 'com.newrelic.agent.android:android-agent:AGENT_VERSION'
}

```
|  |  |

1. Se debe asegurar que la aplicación solicite los permisos de *INTERNET* y *ACCESS_NETWORK_STATE* agregando las siguientes lineas al archivo *AndroidManifest.xml*. 

```
1
2
```

```
 android:name="android.permission.INTERNET" />
 android:name="android.permission.ACCESS_NETWORK_STATE" />

```
|  |  |

1. Inicializar el android agente. En la Activity por defecto se debe importar la clase *NewRelic*. 

```
1
```

```
import com.newrelic.agent.android.NewRelic;

```
|  |  |

1. Luego de la importación de la clase *NewRelic*, Se necesita agregar la siguiente linea de código en el método *onCreate()*, el cual incluye el token de aplicación. 

```
1
```

```
NewRelic.withApplicationToken("GENERATED_TOKEN").start(this.getApplicationContext());

```
|  |  |

1. Se recomienda agregar el archivo *newrelic.properties* en el directorio a nivel del app. 

```
1
```

```
com.newrelic.application_token=GENERATED_TOKEN

```
|  |  |

[Previous
              
              
                Uso de filterTouchesWhenObscure](https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/filtertoucher/) [Next
              
              
                Google Play Integrity](https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/google-play-inte/)

---

# SECCION: Lineamiento > Pruebas Unitarias Android
**Ruta original:** `Lineamiento/Pruebas Unitarias Android.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/unit-test-android/

# Pruebas Unitarias Android

Fecha: 18-07-2024 08:23 

## Tipos de Pruebas

### Small Tests

- **Descripción**: Los “small tests” son pruebas unitarias (Unit Tests) que se ejecutan sin necesidad de utilizar un emulador o un dispositivo físico. Los “small tests” se enfocan normalmente en componentes específicos y sus dependencias son probadas aparte o se crean “mocks” para emitir ciertos comportamientos.

Estas pruebas se ejecutan rápido ya que no necesitan de un emulador o dispositivo, sin embargo sirven solo para realizar testing solo de ciertas porciones de la aplicación.
-   **Ejemplo**: estos tests están orientados a probar cosas como: Que se haga bien el parsing de una fecha, que la función devuelva un objeto con ciertos valores cuándo recibe cierto parámetro, que haga bien el calculo de una operación (como una suma), etc. 

### Medium Tests

- **Descripción**: Los “medium tests” son tests de integración (Integration Tests), estos permiten probar como interactúa nuestro código con las partes del Android Framework. Estos tests se realizan normalmente después de haber terminado los “small tests”. Estos tests si requieren un emulador o dispositivo físico ya que se enfocan en probar cosas con el Android Framework, sin embargo una de las herramientas mas comunes para hacer estos tests es [Roboelectric](http://robolectric.org/), donde Roboelectric se ejecuta adentro de un sandbox y no necesita ningún emulador o dispositivo para hacer estas pruebas. 

- **Ejemplo**: Verificar que un repositorio interactúa correctamente con un servicio API y una base de datos local. 

### Large Tests

- **Descripción**: Los “large tests” son **Integration Tests + UI Tests**. Estos simulan el comportamiento del usuario y buscan resultados esperados para estos comportamientos o inputs del usuario. 

- **Ejemplo**: Probar el flujo completo de inicio de sesión y navegación dentro de la aplicación. 

Google recomienda la siguiente regla:
-   Hacer 70 % de “Small Tests”
-   Hacer 20 % de “Medium Tests”
-   Hacer 10 % de “Large Tests” 

//imagen 

Ejemplo de prueba unitaria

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
67
68
69
70
```

```
// Small Test
@RunWith(MockitoJUnitRunner::class)
class UserRepositoryTest {

    @Mock
    private lateinit var apiService: ApiService

    private lateinit var userRepository: UserRepository

    @Before
    fun setup() {
        MockitoAnnotations.initMocks(this)
        userRepository = UserRepository(apiService)
    }

    @Test
    fun `getUser_validUser_returnsUser`() = runBlocking {
        val mockUser = User("John Doe")
        Mockito.`when`(apiService.getUser()).thenReturn(mockUser)

        val result = userRepository.getUser()

        assertEquals(mockUser, result)
    }
}

// Medium Test
@RunWith(AndroidJUnit4::class)
class UserRepositoryIntegrationTest {

    @get:Rule
    val instantTaskExecutorRule = InstantTaskExecutorRule()

    @Mock
    private lateinit var apiService: ApiService

    private lateinit var userRepository: UserRepository

    @Before
    fun setup() {
        MockitoAnnotations.initMocks(this)
        userRepository = UserRepository(apiService)
    }

    @Test
    fun `getUser_validUser_savesToDatabase`() = runBlocking {
        val mockUser = User("John Doe")
        Mockito.`when`(apiService.getUser()).thenReturn(mockUser)

        userRepository.getUser()

        // Verify that the user is saved to the database
    }
}

// Large Test
@RunWith(AndroidJUnit4::class)
class UserLoginUITest {

    @Test
    fun userCanLoginSuccessfully() {
        // Espresso code to test the login functionality
        onView(withId(R.id.username)).perform(typeText("testuser"))
        onView(withId(R.id.password)).perform(typeText("password"), closeSoftKeyboard())
        onView(withId(R.id.login_button)).perform(click())

        // Verify that the login was successful
        onView(withId(R.id.welcome_message)).check(matches(isDisplayed()))
    }
}

```
|  |  |

## Nomenclatura

### Clases de Test

- **Convención**: Usa *CamelCase* y añade *Test* al final del nombre de la clase que estás probando. 
- **Ejemplo**: Si la clase es *UserRepository*, la clase de prueba será *UserRepositoryTest*. 

### Métodos de Test

- **Convención**: Usa *snake_case* para separar las palabras y describe claramente el comportamiento esperado. 
- **Estructura**: *nombreDelMetodo_condicion_resultadoEsperado*. 
- **Ejemplo**: *validateEmail_validEmail_returnsTrue*. 

## Organización de los Tests

### Estructura de Carpetas

1. **src/test/java**: Para pruebas unitarias que no requieren el entorno Android. 
2. **src/androidTest/java**: Para pruebas instrumentadas que requieren el contexto Android. 

### Paquetes y Clases

- **Paralelismo**: Organiza los tests en paquetes paralelos a la estructura del código fuente. 
- **Correspondencia**: Cada clase de test debe corresponder a una clase del código fuente. 

### Ejemplo de Estructura

plaintext 

Copiar código 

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
```

```
`src/
├── main/
│   ├── java/
│   │   └── com/
│   │       └── example/
│   │           └── repository/
│   │               └── UserRepository.kt
│   └── res/
├── test/
│   ├── java/
│   │   └── com/
│   │       └── example/
│   │           └── repository/
│   │               └── UserRepositoryTest.kt
└── androidTest/
    ├── java/
    │   └── com/
    │       └── example/
    │           └── repository/
    │               └── UserRepositoryAndroidTest.kt

```
|  |  |

## Cobertura de Código

- **Objetivo**: Apuntar a una cobertura de código del 70-80%. 
- **Clases Clave**: Priorizar la cobertura de las clases y métodos críticos para el negocio y aquellos con alta complejidad ciclomatica. 

## Mejores Prácticas

### Pruebas Aisladas

- **Independencia**: Asegúrate de que cada prueba sea independiente de las demás. 
- **Mocking**: Usa frameworks como **Mockito** o **MockK** para crear mocks y stubs. 

### Configuración de Pruebas

- **Setup y Teardown**: Utiliza anotaciones como *@Before* y *@After* para configurar y limpiar el entorno de prueba. 
- **Configuración Global**: Usa *@BeforeClass* y *@AfterClass* para configuraciones globales. 

### Principio FIRST

- **Fast**: Las pruebas deben ejecutarse rápidamente. 
- **Independent**: Las pruebas deben ser independientes. 
- **Repeatable**: Las pruebas deben ser repetibles con los mismos resultados en cualquier entorno. 
- **Self-validating**: Las pruebas deben validar automáticamente sus resultados. 
- **Timely**: Las pruebas deben ser escritas tan pronto como sea posible

---

# SECCION: Lineamiento > Reporte porcentaje de cobertura de pruebas unitarias para sonarqube
**Ruta original:** `Lineamiento/Reporte porcentaje de cobertura de pruebas unitarias para sonarqube.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/rerport-code/

# Reporte porcentaje de cobertura de pruebas unitarias para sonarqube

Fecha: 05-09-2024 19:14 

### Configuración

- **Plugins:**  Se deben agregar dentro del archivo build.gradle del modulo, los plugins de Jacoco y Sonarqube, que se encargaran de generar el reporte y publicar el reporte en el servidor sonarqube respectivamente. 

```
1
2
3
4
```

```
plugins {  
    id("org.sonarqube") version("5.1.0.4882")  
    id("jacoco")  
}

```
|  |  |

- **sonarqube:** la configuración adicional para sonarqube implica proporcionar información acerca del servidor al que se conectara el proyecto. 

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
android {
    ...
    sonarqube {  
          properties {  
              property("sonar.projectKey", "poc-sonarqube-android")  // Reemplaza con tu clave de proyecto  
              property("sonar.host.url", "http://localhost:9000")  // URL del servidor SonarQube  
              property("sonar.login", "sqp_725eca5c20f7166f9277e71ddd50acfc13220dbe")  // Reemplaza con tu token de autenticación o usuario  
              property("sonar.sources", "src/main/java")  
              property("sonar.language", "kotlin")  
              property("sonar.tests", "src/test/java")  
              property("sonar.test.inclusions", "**/*Test.kt,**/*Spec.kt")  // Solo incluye archivos de test  
              property("sonar.junit.reportPaths", "build/test-results/test")  
              property("sonar.coverage.jacoco.xmlReportPaths", "build/reports/jacoco/jacocoTestReport/jacocoTestReport.xml")  
          }  
    }
}

```
|  |  |

- **Jacoco:** la configuración adicional para Jacoco implica la configuración de la version a usar, la activación de los formatos del reporte, y la creación de una tarea para la ejecución de los tests y generación de los reportes. 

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
```

```
android {
    ...
    testCoverage {  
      jacocoVersion = "0.8.8"  
    }  

    tasks.register<JacocoReport>("jacocoTestReport") {  
      dependsOn(tasks.named("testDebugUnitTest"))  

        reports {  
          xml.required.set(true)  
          html.required.set(true)  
        }  

        val fileFilter = listOf("**/R.class", "**/R\$*.class", "**/BuildConfig.*", "**/Manifest*.*", "**/*Test*.*", "android/**/*.*")  
        val debugTree = fileTree(layout.buildDirectory.dir("tmp/kotlin-classes/debug")) {  
          exclude(fileFilter)  
        }  

        sourceDirectories.setFrom(layout.projectDirectory.dir("src/main/java"))  
        classDirectories.setFrom(debugTree)  
        executionData.setFrom(files(  
            fileTree(layout.buildDirectory) { include(listOf("**/*.exec", "**/*.ec")) }  
      ))  
    }
}

...
tasks.withType(Test::class) {  
  configure<JacocoTaskExtension> {  
     isIncludeNoLocationClasses = true  
     excludes = listOf("jdk.internal.*")  
  }  
}

```
|  |  |

### Ejecución

- **Generacion de reporte:** el siguiente comando ejecutara los tests unitarios dentro del proyecto y generara una carpeta conteniendo el reporte de cobertura. 

```
1
```

```
./gradlew jacocoTestReport

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/mobile/assets/guideline/rerport-code/img.png) 

- **Visualizacion de reporte:** para la visualizacion del reporte en el servidor sonarqube, primero debe sincronizarse el resultado del scan mediante el siguiente comando

```
1
```

```
./gradlew sonar

```
|  |  |

---

# SECCION: Lineamiento > 1. Aceleradores de aplicaciones CLI (Common Line Interface)
**Ruta original:** `Lineamiento/1. Aceleradores de aplicaciones CLI (Common Line Interface).md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/mobile/guideline/acc-app-cli/

# Aceleradores de aplicaciones CLI

Fecha: 18-11-2024 21:15 

## 1. **Aceleradores de aplicaciones CLI (Common Line Interface)**

El TDP-CLI es una aplicación desarrollada en NODE.js, tiene varios propósitos tales como: levantar un Mock Server, crear proyectos, (microservicios, web app en angular, custom elements en angular), entre otros, con su scaffold ya optimizado. 

Para instalar éste CLI se debe tener los siguientes prerrequisitos: ***node.js (14.x.x LTS) + NPM*** 

Luego, se debe solicitar a la mesa de Arquitectura Digital el usuario para configurar el. npmrc para poder tener acceso al artifactory. 

Una vez obtenido el usuario, abrir la consola de comando y ejecutar: 

- **npm config edit open** 

Una vez dentro del editor de texto, pegar el contenido entregado por la mesa de Arquitectura Digital, guardar y cerrar. 

Luego colocar: 

- **npm install -g @tdp/tdp-cli@latest** 

En caso de detectar algún error en la ejecución de la instalación del CLI (dependencia nodegit) revisar la instalación de los módulos Python y VsBuildTools ejecutando el comando: 

- **npm install --global --production windows-build-tools** 

También puedes instalarlo por separado. Python 3.8, vs_BuildTools. 

En caso de presentar un error de instalación con el código de UNNEXPECTED END OF JSON, ejecutar el comando: 

- **npm cache clean --f** 

Para correr el CLI: 

- `tdp ` 

Luego aparece la siguiente consola, en donde podemos ejecutar las opciones que deseemos. 

**Figura 4.** TDP – CLI 1.1.56