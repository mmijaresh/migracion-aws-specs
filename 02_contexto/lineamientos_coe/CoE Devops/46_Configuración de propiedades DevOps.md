---
title: "Configuración de propiedades DevOps"
module: "CoE Devops"
source_html: "46.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Configuración de propiedades DevOps[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

A continuación presentan todas las combinaciones posibles usando el archivo de configuracion DevOps conocido como "devops.properties" para el despliegue de un microservicio en AKS (Azure Kubernetes Service).

## 1. Integracion con New Relic[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

### 1.1. Propósito[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Guiar en la configuración de un proyecto con la herramienta de New Relic. Dirigido a los LT, arquitecto, desarrolladores, operaciones y demás personal técnico que necesite integrar un microservicio con new relic

### 1.2. Requisitos[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Antes de comenzar con la configuración del proyecto con New Relic, se deben cumplir los siguientes requisitos:

- El microservicio y config server tiene que estar con Java 11 minimo
- Se debe de crear el secreto NEW-RELIC-LICENSE-KEY con el valor de la licencia de new relic ( este valor se debe de coordinar con Observabilidad)

### 1.3. Configuraciones[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

En el configserver y microservicios, se debe de declarar el siguiente flag en el archivo devops.properties, esto varia dependiendo del ambiente que desee monitorear.

### 1.3.1. Declaración del flag en el archivo devops.properties[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

En el archivo devops.properties, se deben declarar los flags necesarios para activar New Relic en el ambiente correspondiente.
Por ejemplo, si se desea activar New Relic en el ambiente de Desarrollo, se debe agregar la siguiente línea en el archivo devops.properties:

```
```

```
```

| 1 2 | #Desarrollo dev.stages.delivery.newrelic=true |
| --- | --- |

De la misma manera, para activar New Relic en los ambientes de Certificación y Producción, se deben agregar las siguientes líneas, respectivamente:

```
```

```
```

| 1 2 3 4 | #Certificación cert.stages.delivery.newrelic=true #Producción prod.stages.delivery.newrelic=true |
| --- | --- |

Es importante coordinar con Observabilidad antes de realizar esta configuración, ya que el valor del flag dependerá del ambiente que se desee monitorear.

### 1.3.2. Version New Relic[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Para la trabajar con una versión especifica del agente de New Relic es necesario contar con el secreto NEW-RELIC-VERSION en cada entorno.

![Manejo de versiones NeW Relic](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/new-relic/NEW-RELIC-VERSION.jfif)

Imagen referencial

### 1.3.3. Agregar información en el Dockerfile[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

En cada microservicio que se va a integrar con New relic se debe de agregar en el dockerfile la siguiente informaciónEn el Dockerfile de cada microservicio que se va a integrar con New Relic, se deben agregar las siguientes líneas de código:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 | # ------------------------------------------------------------------------ # # BEGIN: New Relic # ------------------------------------------------------------------------ #  ARG NEW_RELIC_AGENT_VERSION=8.15.0 RUN apk update \     && apk --no-cache add \     curl \     unzip  RUN curl -q https://download.newrelic.com/newrelic/java-agent/newrelic-agent/${NEW_RELIC_AGENT_VERSION}/newrelic-java.zip --output ./newrelic.zip \     && unzip -q ./newrelic.zip -d /opt \     && rm /opt/newrelic/newrelic.yml \     && rm ./newrelic.zip  # ------------------------------------------------------------------------ # # END: New Relic # ------------------------------------------------------------------------ #  CMD ["sh","-c","java -javaagent:/opt/newrelic/newrelic.jar -jar ${nombreArtefacto}"] |
| --- | --- |

En estas líneas de código, se descarga y descomprime el agente de New Relic y se configura su ejecución al iniciar el microservicio.
Es importante tener en cuenta que estas líneas de código se deben agregar al Dockerfile, sin reemplazar algún valor existente.

Nota: Es necesario que primero se active el flag de new relic en el devops.properties del configserver, antes del despliegue de sus microservicios

Nota: Para la integración del config server con new relic no es necesario realizar modificación alguna a nivel del dockerfile que se encuentra dentro del cfg

### 1.4. Funcionamiento[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Una vez realizadas las configuraciones necesarias, el microservicio estará integrado con New Relic y se podrá monitorear su rendimiento y comportamiento en tiempo real.
Al ingresar al panel de New Relic, se podrán ver las métricas y estadísticas del microservicio, como por ejemplo: uso de CPU, uso de memoria, tiempos de respuesta, errores, entre otros.

Además, se debe tener en cuenta que el valor de **NEW_RELIC_AGENT_VERSION** en el Dockerfile debe ser actualizado a la última versión disponible de New Relic.

Una vez que el microservicio ha sido configurado con el agente de New Relic, se pueden visualizar los datos de monitoreo en la plataforma de New Relic. Para esto, se debe acceder a la plataforma de New Relic y navegar a la sección de APM (Application Performance Monitoring).
Es importante mencionar que antes de implementar la configuración descrita en este documento en un ambiente de producción, se debe realizar pruebas exhaustivas en un ambiente de pre-producción y asegurarse de que la configuración es correcta y no causa problemas en la aplicación.

## 2. Escalamiento de Pods (Manual)[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

### 2.1. Propósito[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Guiar en la configuración de las dimensiones de los pods a nivel de CPU y memoria. Dirigido a los LT, arquitecto, desarrolladores , operaciones y demás personal técnico que requira dimensionar la construcción de los pods

Se debe de tener en cuenta que los contenedores no pueden utilizar más CPU y memoria que el límite configurado.

### 2.2. Requisitos[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Accesos a bitbucket para la actualización de fuentes
Accesos a la Heramienta Devops: Jenkins

### 2.3. Dimensiones de POD predeterminada[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

A continuación se detallan los valores por defecto con lo que se dimensionan los pods.

- requestCpu = 100m
- limitCpu=1000m
- requestMemory=256Mi
- limitMemory=512Mi

Nota:
Las dimensiones se miden con la siguiente categoria:

- m = milicpu = milicores

- Mi = Mebibyte

### 2.4. Procedimiento[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

1. Utilizar el gencli para la creación de su pipeline backend(Micro servicio y Config Server) en caso no se tuviera.
2. Registrar o Actualizar el archivo devops.properties con los siguientes datos

Nota: El pipeline asignará automaticamente las propiedades con los valores predeterminados para los tres ambientes en caso que no se le indique en el archivo devops.properties como se indica en el punto 3

Nota: La propiedad requestCpu no puede ser mayor a limitCpu y requestMemory no puede ser mayor a limitMemory.

#### 2.4.1 Propiedades para Desarrollo[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Propiedad para especificar una request y limit de CPU para un contenedor

```
```

```
```

| 1 2 | dev.stages.delivery.requestCpu=100     dev.stages.delivery.limitCpu=1000 |
| --- | --- |

Propiedad para especificar una request y limit de memoria para un contenedor

```
```

```
```

| 1 2 | dev.stages.delivery.requestMemory=256     dev.stages.delivery.limitMemory=512 |
| --- | --- |

#### 2.4.2. Propiedades para Certificación[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Propiedad para especificar una request y limit de CPU para un contenedor

```
```

```
```

| 1 2 | cert.stages.delivery.requestCpu=100     cert.stages.delivery.limitCpu=1000 |
| --- | --- |

Propiedad para especificar una request y limit de memoria para un contenedor

```
```

```
```

| 1 2 | cert.stages.delivery.requestMemory=256     cert.stages.delivery.limitMemory=512 |
| --- | --- |

#### 2.4.3. Propiedades para Producción[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Propiedad para especificar una request y limit de CPU para un contenedor

```
```

```
```

| 1 2 | prod.stages.delivery.requestCpu=100     prod.stages.delivery.limitCpu=1000 |
| --- | --- |

Propiedad para especificar una request y limit de memoria para un contenedor

```
```

```
```

| 1 2 | prod.stages.delivery.requestMemory=256     prod.stages.delivery.limitMemory=512 |
| --- | --- |

Nota:
- Ingresar solo valores númericos para las propiedades de dimensiones del pod, el pipeline le asignará la medida automaticamente.
- La dimensión del CPU se mide en miliCPU y la dimensión de memoria en Mebibytes.

## 3. Salud y preparacion de Pods (Health Probes)[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

### 3.1. Proposito[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Configuración de los Health Probes (estado de salud) en los microservicios dentro de un clúster de kubernetes. Dirigido a los desarrolladores, lideres técnicos, operaciones y demás personas que requieran implementar los Health probes en los microservicios

### 3.2 Alcance[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

- Microservicios basado en los lineamientos de AD
- Spring Boot 2.4 o superior

### 3.3. Configuraciones Previas[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

- Habilitar los Health probes en el CFG de cada microservicio

![Configuración de Health Probes en microservicio](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/health-probes/healtprobes_cfg.png)

Imagen referencial

### 3.4. Activación en Devops properties[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

En el repositorio del microservicio es necesario adicionar los flags por cada ambiente en el archiv cfg/devops.properties

```
```

```
```

| 1 2 3 4 | # Health Probes  {ambiente}.stages.delivery.healthProbes=true  {ambiente}.stages.delivery.startupInitialDelay=120  {ambiente}.stages.delivery.startupTimeout=100 |
| --- | --- |

Nota: los valores seteados en los flag son referenciales, estos valores deben de ser seteados por la mesa de acuerdo a la disponibilidad de cada microservicio

#### 3.4.1. Detalle de los parámetros[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

**startupInitialDelay**(initialDelaySeconds): Este parámetro define el tiempo de espera inicial antes de que Kubernetes comience a verificar el estado del contenedor utilizando la sonda de inicio. Es útil cuando se necesita dar tiempo a los componentes del contenedor para que se inicien correctamente antes de realizar la verificación.**

Ejemplo: Supongamos que tienes una aplicación en contenedores que tarda unos segundos en inicializarse adecuadamente después de que se inicia. Puedes establecer initialDelaySeconds en 50 segundos para dar suficiente tiempo a la aplicación para que se inicie antes de que la sonda de inicio comience a verificar su estado.

**timeoutSeconds**(startupTimeout): Este parámetro indica el tiempo máximo permitido para que la sonda de inicio complete una verificación. Si el tiempo de espera se agota y la sonda de inicio no ha proporcionado una respuesta, Kubernetes considerará que la sonda ha fallado.

Ejemplo: Supongamos que tienes una aplicación en contenedores cuya inicialización debe completarse en un tiempo máximo de 5 segundos. Puedes establecer timeoutSeconds en 5 segundos para asegurarte de que la sonda de inicio no espere más tiempo del necesario.

#### 3.4.2. Parametros por defecto[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | # Valores por defecto    readiness:     initialDelaySeconds: 60     periodSeconds: 30     timeoutSeconds: 120   liveness:     initialDelaySeconds: 60     periodSeconds: 30     timeoutSeconds: 120   startup:     initialDelaySeconds: {{ startupInitialDelay }} -- Valor parametrizado     periodSeconds: 30     timeoutSeconds: {{ startupTimeout }}  -- Valor parametrizado |
| --- | --- |

### 3.5. Ejemplo completo[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

![Detalle de health probes en microservicios](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/health-probes/healthprobesDetail.png)

1. El contenedor se inicia en el Pod.
2. Pasan los primeros 10 segundos para dar tiempo al contenedor para que se inicialice completamente.
3. Después de 10 segundos, la sonda de inicio comienza a verificar el estado del contenedor.
4. La sonda de inicio envía una solicitud al contenedor para verificar si está listo.
5. Si el contenedor responde dentro del tiempo límite de 3 segundos, se considera que ha pasado la sonda de inicio.
6. Si el contenedor pasa la sonda de inicio al menos una vez consecutiva (según el valor de successThreshold), se marca como listo para recibir tráfico.
7. Si el contenedor no pasa la sonda de inicio en al menos una ocasión consecutiva, se considera que ha fallado la sonda de inicio.
8. Si el contenedor falla la sonda de inicio tres veces consecutivas (según el valor de failureThreshold), se tomarán medidas, como reiniciar el contenedor.

## 4. Replicas de contenedores (Pod)[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

### 4.1. Alcance[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

- Solo para microservicios que despliegan en AKS (Azure)

### 4.2. ¿Qué es POD replicas?[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

- Modifica el manifiesto “**deployment.yaml**” para que se despliegue con el **número** de replicas que se le indique.

NOTA: No colocar un número mayor de 10

### 4.3. Como y donde se configura esta opción?[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

En el archivo  **“cfg/devops.properties**” del repositorio del Microservicio que quiera esta caracteristica, tal como se ve en esta figura:

![Archivo devops.properties con configuración de réplicas](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/how-to-config-pod-replica/devops.properties.png)

### 4.4. Y como se ve en el cluster de AKS?[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

![Despliegue en AKS mostrando deployment](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/how-to-config-pod-replica/deployment-aks.png)

![Listado de pods en AKS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/how-to-config-pod-replica/pods-aks.png)

## 5. Autoescalamiento de Pods[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

### 5.1. Proposito[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

El autoescalamiento horizontal es una funcionalidad que ajusta automáticamente el número de pods basándose en métricas como cpu, memoria u otras personalizadas.

### 5.2. Alcance[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

La estrategia de escalamiento horizontal la identificara el **LT** según los recursos disponibles con los que cuente además podrá asesorarse con el equipo **Operaciones** en base al monitoreo de la aplicación en el entorno productivo para designar el mejor de los casos, los escenarios son:

- HPA: Cuando la aplicación requiera escalar mediante métricas sencillos como **cpu** o **memoria**.
- KEDA: Cuando la aplicación reuqiera escalar mediante métricas más elaboradas como **apiCall** entre otros más.

Se debe considerar la capacidad disponible del cluster para escalar de manera automatica.

### 5.3. Limitaciones[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

- Solo cuando se emplee KEDA para escalar los pods, se requiere el que AKS cuente con la versión 1.29.x y utilizar NewRelic para el monitoreo de los servicios en AKS.

### 5.4. Configuración[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

#### 5.4.1. KEDA[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Es un componente que permite escalar mediante diferentes métricas así como el incremento de pods mediante eventos para aplicarlo se debe considerar lo siguiente:

##### 5.4.1.1. AKS[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

1. Solicitar al equipo de **Ingeniería** (entorno no productivo) y **Operaciones** (entorno productivo) la ejecución de los pipelines con la intención de instalar el componente en el AKS.

- [aks-keda-dev](https://devopstdp.eastus2.cloudapp.azure.com/view/gestioniac/job/gestioniac_dev/job/aks-keda/)

- [aks-keda-cert](https://devopstdp.eastus2.cloudapp.azure.com/view/gestioniac/job/gestioniac_cert/job/aks-keda/)

- [aks-keda-prod](https://devopstdp.eastus2.cloudapp.azure.com/view/gestioniac/job/gestioniac_prod/job/aks-keda/)

IMPORTANTE: Considerar que para la instalación de KEDA en entorno no productivo se requiere tener previamente instalado New Relic y una HU por parte de Ingeniería para la ejecución del pipeline.**

1. Solicitar la validación del componente instalado en el cluster

![KedaValidationK8S](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/autoscale-pod-aks/KedaValidationK8S.png)

  

##### 5.4.1.2. Key Vault[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

1. Se deben de registrar 2 secretos que permiten autenticar el servicio de KEDA con New Relic:

- NEW-RELIC-ACCOUNT
- NEW-RELIC-USER-KEY

Ambos datos deben ser solicitados por ticket al equipo de **Operaciones**. Considerar de manera imperativa que el valor del secreto **NEW-RELIC-USER-KEY** no puede ser el mismo que se utiliza con **NEW-RELIC-LICENSE-KEY**, ya que tienen diferente alcance.

IMPORTANTE: Si no se ingresa el correcto formato para el secreto NEW-RELIC-USER-KEY se emitirá un error en el despliegue del pipeline que impedirá su despliegue

##### 5.4.1.3. Microservicios[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

###### Config Server[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

1. En el repositorio del microservicio es necesario adicionar los flags en cfg/devops.properties.

```
```

```
```

| 1 | {ambiente}.stages.delivery.keda=true |
| --- | --- |

1. Redesplegar a nivel del pipeline de Jenkins

Considerar que si no se han añadido los secretos indicados en el punto 4.1.1 no se podrá desplegar la solución

###### Aplicación[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

1. En el repositorio del microservicio es necesario adicionar los flags en cfg/devops.properties.

```
```

```
```

| 1 2 3 4 5 6 | {ambiente}.stages.delivery.keda=true {ambiente}.stages.delivery.maxReplicaCount={cantidadMaximaPods} {ambiente}.stages.delivery.minReplicaCount={cantidadMinimaPods} {ambiente}.stages.delivery.apiCallThreshold={cantidadRequestsAlMicroservicioPorMinuto} {ambiente}.stages.delivery.cpuThreshold={porcentajeCpuParaHabilitarEscalamiento} {ambiente}.stages.delivery.memoryThreshold={porcentajeMemoriaParaHabilitarEscalamiento} |
| --- | --- |

1. Redesplegar a nivel del pipeline de Jenkins

### 5.6. HPA[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Componente que permite escalar los pods de los servicios instalados en Kubernetes de manera nativa, se debe considerar lo siguiente:

#### 5.6.1. Microservicios[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

1. En el repositorio del microservicio es necesario adicionar los flags en cfg/devops.properties.

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | {ambiente}.stages.delivery.hpa=true {ambiente}.stages.delivery.requestMemory=(Cantidad mínima de memoria RAM garantizada que el clúster reserva para el pod) {ambiente}.stages.delivery.limitMemory=(Límite máximo de memoria RAM permitido antes de que el pod sea reiniciado por OOMKill) {ambiente}.stages.delivery.requestCpu=(Capacidad de CPU garantizada y base sobre la cual el HPA calcula el porcentaje de uso para escalar) {ambiente}.stages.delivery.limitCpu=(Límite máximo de ciclos de CPU permitidos antes de que se aplique estrangulamiento o throttling) {ambiente}.stages.delivery.minReplicaCount=(Cantidad mínima de instancias en ejecución para garantizar alta disponibilidad) {ambiente}.stages.delivery.maxReplicaCount=(Límite máximo de instancias que el HPA puede desplegar ante picos de carga) {ambiente}.stages.delivery.cpuThreshold=(Porcentaje de uso de CPU promedio que dispara la creación de nuevos pods) {ambiente}.stages.delivery.memoryThreshold=(Porcentaje de uso de memoria promedio que dispara la creación de nuevos pods) |
| --- | --- |

1. Ejemplo Práctico (Entorno: Producción)

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | prod.stages.delivery.hpa=true prod.stages.delivery.requestMemory=256Mi prod.stages.delivery.limitMemory=512Mi prod.stages.delivery.requestCpu=250m prod.stages.delivery.limitCpu=500m prod.stages.delivery.minReplicaCount=2 prod.stages.delivery.maxReplicaCount=10 prod.stages.delivery.cpuThreshold=70 prod.stages.delivery.memoryThreshold=80 |
| --- | --- |

1. Redesplegar a nivel del Pipeline de Jenkins

### 5.7. Consideraciones[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Tener en consideración las siguientes consideraciones que aplica tanto para HPA como KEDA con respecto a las propiedades que se incorporan en el archivo **devops.properties**:
- **maxReplicaCount**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 4 por defecto**. Tener en consideración que si se usa el lineamiento de [configuración de replicas](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/pod-replicas-como-configurar), la propiedad **maxReplicaCount** tomará mayor privilegio.
- **minReplicaCount**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 1 para entorno no productivo y 2 para entorno productivo por defecto**.
- **cpuThreshold**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 70  por defecto**, considerar que este valor al interno de las herramientas de escalamiento se expresa como porcentaje (%).
- **memoryThreshold**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 70  por defecto para el escenario de KEDA**, considerar que este valor al interno de las herramientas de escalamiento se expresa como porcentaje(%). **Por otra parte en el caso de HPA se setea el valor de 400**, considerar que este valor al procesarlo de manera interna es expresado con Mi (valor númerico asociado a la ram o memoria).
- **apiCallThreshold**: Propiedad expresada en números enteros, **si no se declara, no se configura ningún valor por defecto**.

## 6. Configuracion del tamaño de solicitudes[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

### 6.1. Proposito[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

Guiar en la configuración del tamaño de solicitudes en los microservicios. Dirigido a Lideres Técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de incrementar el tamaño de la solicitudes por defecto que tienen los microservicios para que acepte solicitudes más pesadas.

### 6.2. Prerequisitos[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

- Tener alineada la arquitectura del microservicio al flujo agíl.
- Acceso a las fuentes del microservicio en las ramas develop, release/certification y master o main.

### 6.3. AS-IS y TO-BE de Ingress de los microservicios[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

AS-IS:

- Manifiesto (Archivo YAML) de Ingress de los microservicios.
- Tamaño del cuerpo de la solicitud por defecto será 1 MB.

![Ingress AS-IS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/ingressAS-IS.png)

TO-BE:

- Se habilita la propiedad de tamaño del mensaje para incrementar el valor por defecto de 1MB hasta 25MB.
- Modificación en el Ingress del microservicio con la anotación nginx.ingress.kubernetes.io/proxy-body-size. Al agregar esta anotacion usted modificará el tamaño del cuerpo de la solicitud hasta 25 MB.
- Configuración a través de las propiedades de DevOps, sin editar el ingress. (Ver punto 4.Configuración de propiedades DevOps)

![Ingress TO-BE](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/ingressTO-BE.png)

Nota:
En las imagenes presentadas del AS-IS y TO-BE los valores se representan por lo siguiente:

- MS-SERVICE-NAME : Nombre del microservicio.
- TEAM : Nombre del equipo o mesa ágil.
- ENV : Identificador de ambiente o entorno de trabajo (dev, cert y prod).
- PATH : Ruta del microservicio del Request Mapping. Ejemplo: /mavenbase/v1/greeting

### 6.4. Configuración de propiedades DevOps[](52_Configuraci%C3%B3n%20de%20propiedades%20DevOps.md)

A nivel de configuración de propiedades de DevOps, se debe indicar el flag sizeRequestBody seguido del valor en entero, indicando el tamaño de la solicitud en MB.

Valor maximo: 25 MB
El valor maximo permitido es 25 MB si es que supera este número se le advertira que no puede exceder del limite 25 MB.

![Valor maximo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/valor-ingress-maximo.png)

Valor por defecto: 1MB

Si no especifica ninguna valor en la configuracion de las propiedades de DevOps, se asignara 1MB.

![Valor por defecto](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/valor-ingress-pordefecto.png)

Ejemplo de configuración en el archivo cfg/devops.properties

```
```

```
```

| 1 2 3 4 5 6 | # Development dev.stages.delivery.sizeRequestBody=10 # Certification cert.stages.delivery.sizeRequestBody=20 # Production prod.stages.delivery.sizeRequestBody=25 |
| --- | --- |

A tener en cuenta de la propiedad Size Request Body:

- Debe agregarse la linea dev.stages.delivery.sizeRequestBody=`valor`
- El `valor` debe ser entero.
- No debe ser 0 ni negativo y no puede exceder de 25.
- La unidad que se maneja en MB.
- Si esta linea no existe, por defecto se asignará el valor de 1.
