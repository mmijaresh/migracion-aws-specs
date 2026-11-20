---
title: "Configuración Alertas New Relic"
module: "CoE Observabilidad"
source_html: "08.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Observabilidad'?](02_Observabilidad.md)
- [Visión y Mision](03_Visi%C3%B3n%20y%20Mision.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/)

---

# **Configuración Alertas New Relic**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

## 1. **Crear Política de Alerta**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

Ingresamos al modulo de alertas, luego la opción “**Alert Policies**”, seleccionamos la cuenta de la aplicación y finalmente clic en “**New Alert Policy**”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/01.png)

Se abre una interfaz en donde se coloca el nombre de la política, luego seleccionar el tipo de incidente por política y finalmente habilitar el análisis de incidencias para que la misma plataforma pueda agruparlas según el tipo de problemas y luego clic en el botón “Create & Close” o “Set up notifications”

1. Problema por política. Es cuando se tiene diferentes condiciones implementadas y la primera que genera un issue es la que va a notificarse y las otras se agregaran al issue en la plataforma pero no se notificará sino que lo relacionará al incidente que se tiene abierto.
2. Problema por condición. Es cuando cada condición al momento de generar el issue se notifica y lo trabaja de forma independiente mientras esta condición se cierre luego de solucionarse.
3. Problema por condición y señal. Es cuando cada condición y evento genera una notificación sin que la condición inicial no se encuentre cerrada.

Nota: Es posible cambiar la forma de trabajo de las políticas y condiciones luego de crearse, pero es necesario validar el flujo actual de los equipos de monitoreo para seleccionar la mejor opción.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/02.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/03.png)

## 2. **Creación de Destinos.**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

La creación de destinos nos permite poder configurar por ejemplo los grupos de correos en la que se notificaran las alertas o una integración con jira, service now, webhook, Microsoft teams, slack, etc. Con la finalidad de asociar la política, condición, workflow y notificación en todo el flujo del alertamiento en new Relic.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/04.png)

Se crea un destino de correo electrónico, para ello, seleccionamos el icono de “email”, luego en la nueva interfaz agregar los correos y un nombre que agrupará a los correos, finalmente clic en el botón “Save Destination”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/05.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/06.png)

Se han configurado estos destinos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/07.png)

## 3. **Creación de Workflow**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

Ingresamos a la opción “Workflow”, si es la primera vez, clic en el botón “Create your first Workflow” o en el botón “+Add Destinations”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/08.png)

### 3.1. **Workflow WebHook - Jenkins**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

Se activa una nueva interfaz y en ella agregar el nombre del workflow, asociar el destino y nivel, así como indicar el tipo de workflow, en este caso seria webhook.

![Interfaz de usuario gráfica, Texto, Aplicación

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/09.png)

Se crea el canal, se asocia el destino y finalmente los parámetros de entrada que tiene el webhook configurado y finalmente clic “Save Message”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/10.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/11.png)

![Interfaz de usuario gráfica, Texto, Aplicación

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/12.png)

### 3.2. **Workflow Email Notification**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/13.png)

Se activa una nueva interfaz en la que podríamos asociar un destino de correo, el asunto y un detalle que se enviará como correo a los usuarios que son miembro del destino.

![Interfaz de usuario gráfica, Aplicación, Teams

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/14.png)

Se valida el tipo de notificación que ejecutará el workflow, en este caso que siempre notifique y finalmente se activa el workflow.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/15.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/16.png)

## 4. **Creación de Condiciones**[](08_Configuraci%C3%B3n%20Alertas%20New%20Relic.md)

Para la creación de las condiciones se tiene que tener definido los indicadores que se van a alertar en los diferentes componentes, servicios, apis o aplicaciones. Para ello es necesario realizarlo mediante 2 opciones las cuales se detalla a continuación.

Acceder mediante una política creada, para ello clic en alert, alert policies y finalmente seleccionar la policita en la cual se hará la creación de las condiciones.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/17.png)

Finalmente, clic en el botón “+ add condition”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/18.png)

Otra forma de ingresar es clic en Alert, luego Alert Condition y finalmente clic en el botón “New Alert Condition”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/19.png)

En ambos escenarios se levanta una nueva interfaz, en la cual la plataforma tiene 3 maneras de crear una condición de alerta, en nuestro caso vamos a elegir la opción por query NRQL.

![Interfaz de usuario gráfica, Texto, Aplicación

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/20.png)

Al seleccionar la opción “Write your own query”, se muestra una nueva interfaz en la que se ingresa el query, en este caso estamos considerando la métrica de “Uso de CPU”, se ejecuta el query, se muestran los resultados y finalmente clic en el botón “Next”.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/21.png)

En la siguiente interfaz se configura las condiciones de la alerta, en este caso seria las configuraciones según lo indicado en la imagen.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/22.png)

Se agrega el nombre de la condición y se especifica un tiempo para el apagado automático, se está considerando 5 minutos y finalmente clic en el botón “Save”.

![Interfaz de usuario gráfica, Aplicación

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/23.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/24.png)
