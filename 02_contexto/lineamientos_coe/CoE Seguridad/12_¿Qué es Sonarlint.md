---
title: "¿Qué es Sonarlint?"
module: "CoE Seguridad"
source_html: "12.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

El presente documento tiene como objetivo implementar Sonarlint, herramienta que nos ayudará a detectar y corregir problemas de calidad y seguridad en nuestro código.

# **¿Qué es Sonarlint?**[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

### Clean Code empieza en su IDE[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

Su IDE es el mejor lugar para detectar y solucionar problemas de codificación. Piense en Sonarlint como un corrector automático que te proporciona comentarios en tiempo real y una guía de corrección para que puedas entregar un código limpio (desde el principio).

![../assets/guideline/sonarLint/IDEs.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/IDEs.png)

### Mejora los niveles de programación de tu equipo[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

SonarLint es un gran aliado en la entrega de código sin errores. Gracias a esta herramienta inteligente los miembros de tu equipo podrán ver sus errores en tiempo real, comprenderlos y corregirlos rápidamente, de esta manera seguirán mejorando a lo largo del camino. SonarLint es la herramienta perfecta para ayudar a los desarrolladores de todos los niveles a mejorar y entregar un código limpio y seguro.

### ¿Quieres saber qué lenguajes de programación soporta?[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

Gestiona más de veinte lenguajes de programación (entre otros java, C #, C / C ++, PL / SQL, Cobol, JavaScrip, Groovy, etc). Ahora podrás detectar errores, code smells y vulnerabilidades de seguridad directamente en tu IDE, mientras codificas.

![../assets/guideline/sonarlint/lenguajesdeprogramacion.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/lenguajesdeprogramacion.png)

### ¿Cómo funciona Sonarlint?[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

![../assets/guideline/sonarLint/sonarlintejemplo.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintejemplo.png)

![../assets/guideline/sonarlint/sonarlintejemplo3.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintejemplo3.png)

## ¿Cómo añadir Sonarlint en VS Code?[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

- Abrir VS Code
- Clic en Extensions -> Marketplace
- Escribir Sonarlint (SonarSource)
- Clic en Install

![../assets/guideline/sonarLint/sonarlintvscode.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintvscode.png)

### Enlazar SonarLint con SonarQube[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

- Una vez instalado aparacerá una pestaña en la parte inferior izquierda

![../assets/guideline/sonarLint/sonarlintvscodeconfig.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintvscodeconfig.png)

- Clic en SonarQube -> +
- Clic en Bind project to SonarQube/SonarCloud -> Configure the connection...
- Clic en Settings -> SonarQube connections -> Clic en +

![../assets/guideline/sonarLint/sonarlintvscodeconnection.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintvscodeconnection.png)

- Asegurarse de tener el SonarQube abierto y con la sesion iniciada
- Pegar el URL: [http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/](http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/) **Más detalles en preguntas frecuentes 1**
- Clic en Generate token, se abrirá el navegador y clic en Allow connection
- Copiar el token y pegarlo en el VS Code
- Asignarle un nombre a la conexión
- Clic en Save Connection
- Sonarlint está listo y configurado para usarse

## ¿Cómo añadir Sonarlint en IntelliJ?[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

- Abrir IntelliJ 
- Clic en File -> Settings -> Plugins -> Marketplace
- Escribir Sonarlint (SonarSource)
- Clic en Install

![../assets/guideline/sonarLint/sonarlintintellij.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellij.png)

### Enlazar SonarLint con SonarQube[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

- Una vez instalado aparacerá una pestaña en la parte inferior izquierda

![../assets/guideline/sonarLint/sonarlintintellijconfig.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellijconfig.png)

- Clic en Taint vulnerabilities -> Configure Binding
- Clic en Bind project to SonarQube/SonarCloud -> Configure the connection...
- Clic en Settings -> SonarQube connections -> Clic en +

![../assets/guideline/sonarLint/sonarlintintellijconnection.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellijconnection.png)

- Clic en SonarQube, escoger un nombre para la conexión y pegar el URL: [http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/](http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/) **Más detalles en preguntas frecuentes 1**
- Asegurarse de tener el SonarQube abierto y con la sesion iniciada
- Clic en Create token, se abrirá el navegador y clic en Allow connection
- Copiar el token y pegarlo en el IntelliJ, clic en Next, Next, Create
- Seleccionar la conexión recién creada
- Configurar el Project key: Clic en Search in list... y escoger el nombre del proyecto **Más detalles en preguntas frecuentes 2**
- **Nota: Cada vez que se trabaje con un proyecto nuevo se debe configurar el project key, la conexión solo se crea la primera vez**

![../assets/guideline/sonarLint/sonarlintintellijok.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellijok.png)

- Sonarlint está listo y configurado para usarse

## Preguntas Frecuentes:[](12_%C2%BFQu%C3%A9%20es%20Sonarlint.md)

- ¿Cómo obtengo acceso al SonarQube 9.7?
Envia un correo a [lionard.leyva@telefonica.com](mailto:lionard.leyva@telefonica.com) con copia a tu LT solicitando accesos, indicar nombre, apellidos, correo corporativo y mesa/tren a la que pertenecen.

- No me aparece el nombre del proyecto al momento de configurar el plugin
Solo aparecerán proyectos los cuales sus pipelines de Jenkins han sido ejecutados, no hay problema si no puedes conectarlo, puedes seguir usando SonarLint con normalidad.
