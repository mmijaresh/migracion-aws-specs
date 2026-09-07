# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Vista General > Visión y Mision
**Ruta original:** `Vista General/Visión y Mision.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/visionymision/

# Visión y Mision

## ***Misión***

El Centro de Excelencia en Observabilidad de Telefónica del Perú (TdP) tiene como misión promover una cultura organizacional donde la observabilidad es parte esencial del ciclo de vida del desarrollo de software. 

- Fomentar la adopción de prácticas desde el inicio del desarrollo 
- Ofrecer soporte y capacitación continua a los equipos 
- Definir y evaluar métricas relevantes 
- Crear alarmas efectivas 
- Construir gráficos para decisiones informadas 

## ***Visión***

Buscamos ser pioneros en la implementación de soluciones innovadoras para el monitoreo y diagnóstico de sistemas. 

- Cultura colaborativa y modelo de responsabilidad compartida 
- Empoderamiento mediante herramientas y conocimientos 
- Automatización y monitoreo innovador 
- Mejora continua de operaciones tecnológicas 
- Gobernanza de la observabilidad 

## ***Propósito***

Proporcionar las bases, lineamientos y prácticas necesarias para implementar la observabilidad en los sistemas de TdP. 

- Garantizar máximo rendimiento y estabilidad 
- Minimizar tiempos de inactividad 
- Prevención y resolución proactiva 
- Cumplimiento de SLAs y KPIs 
- Mejora continua mediante innovación

---

# SECCION: Lineamientos > General
**Ruta original:** `Pildoras/Comparativa de Lineamientos de Observabilidad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-observabilidad/

# **Lineamientos de Observabilidad**

La clasificación de las aplicaciones en Críticas, Importantes y Secundarias fue definida siguiendo un enfoque estratégico basado en estándares internacionales de observabilidad, requisitos regulatorios, y necesidades específicas del negocio. Esta segmentación se fundamenta en las mejores prácticas de la industria, como el marco Site Reliability Engineering (SRE) de Google y los principios de ITIL, los cuales recomiendan priorizar recursos en función del impacto en el negocio, la criticidad operativa y los acuerdos de nivel de servicio (SLA). Asimismo, se consideraron normativas como PCI-DSS y GDPR, que exigen un monitoreo riguroso de aplicaciones que gestionan datos sensibles o transacciones críticas. Internamente, la decisión también se sustenta en el análisis del stack tecnológico existente, donde herramientas como New Relic y Datadog permiten personalizar el monitoreo según las características y el comportamiento de cada tipo de aplicación, maximizando la eficiencia operativa. Además, la adopción de métricas clave como MTTR (Mean Time to Repair), Golden Signals y políticas de retención de logs asegura la trazabilidad completa y una respuesta ágil frente a incidentes. Esta clasificación refleja un balance preciso entre las necesidades operativas y los objetivos estratégicos del negocio, facilitando la priorización de mejoras, la alineación con la estrategia organizacional y el cumplimiento de estándares internacionales de calidad y confiabilidad. 

## Tipos de aplicaciones

| Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- |

| - Alto volumen transaccional  - Impacto directo en negocio  - SLAs estrictos  - Dependencia de procesos internos y externos  - Riesgo de impacto financiero significativo  - Altos costos de recuperación  - Crucial para la experiencia del usuario final  - Regulaciones y cumplimiento (ejemplo: PCI-DSS, GDPR) | - Impacto moderado en procesos internos  - SLAs flexibles  - Dependencia parcial de otros sistemas  - Impacto limitado en el cliente final | - Bajo impacto operativo  - Dependencia baja de otros sistemas  - No impacta al cliente final  - Uso limitado a horarios laborales |
******** ************ ************ | New Relic , Datadog | Grafana, Zabbix, OpenSearch | Grafana, Zabbix, OpenSearch |

## Comparativa de Lineamientos de Observabilidad

| Características | Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- | --- |
| Disponibilidad Objetivo | 99.99% (52.56 min/año) | 99.9% (8.76 horas/año) | 99.5% (43.8 horas/año) |
| Cobertura de Monitoreo | 24x7x365 con NOC dedicado | 24x7 con monitoreo automatizado | 8x5 (horario laboral) |

| Retención de Datos | Métricas: 13 meses  Registros: 90 días  Trazabilidad: 30 días  Eventos: 12 meses | Métricas: 6 meses  Registros: 45 días  Trazabilidad: 15 días  Eventos: 6 meses | Métricas: 3 meses  Registros: 30 días  Trazabilidad: 7 días  Eventos: 3 meses |

| Herramientas Sugeridas | - New Relic (APM + Infra)  - Dynatrace  - Datadog  - Grafana Cloud Pro  - ThousandEyes | - New Relic  - Grafana Cloud Pro  - Prometheus  - Elastic Stack | - Grafana OSS  - Prometheus  - OpenSearch  - FluentBit |

| Tiempo de Respuesta | P1: ≤ 5 minutos  P2: ≤ 15 minutos  P3: ≤ 30 minutos | P1: ≤ 15 minutos  P2: ≤ 30 minutos  P3: ≤ 60 minutos | P1: ≤ 2 horas  P2: ≤ 4 horas  P3: Siguiente día hábil |

| Sistema de Alertas | - Alertas predictivas  - Detección de anomalías con IA  - Auto-remediación  - Alertas multicanal  - Correlación de alertas | - Alertas por umbrales  - Detección básica de anomalías  - Alertas por correo y SMS | - Alertas básicas por umbrales  - Notificaciones por correo |

[Previous
              
              
                Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/) [Next
              
              
                Logging](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-de-logging-para-observabilidad/)

---

# SECCION: Lineamientos > Tipos de aplicaciones
**Ruta original:** `Pildoras/Comparativa de Lineamientos de Observabilidad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-observabilidad/

# **Lineamientos de Observabilidad**

La clasificación de las aplicaciones en Críticas, Importantes y Secundarias fue definida siguiendo un enfoque estratégico basado en estándares internacionales de observabilidad, requisitos regulatorios, y necesidades específicas del negocio. Esta segmentación se fundamenta en las mejores prácticas de la industria, como el marco Site Reliability Engineering (SRE) de Google y los principios de ITIL, los cuales recomiendan priorizar recursos en función del impacto en el negocio, la criticidad operativa y los acuerdos de nivel de servicio (SLA). Asimismo, se consideraron normativas como PCI-DSS y GDPR, que exigen un monitoreo riguroso de aplicaciones que gestionan datos sensibles o transacciones críticas. Internamente, la decisión también se sustenta en el análisis del stack tecnológico existente, donde herramientas como New Relic y Datadog permiten personalizar el monitoreo según las características y el comportamiento de cada tipo de aplicación, maximizando la eficiencia operativa. Además, la adopción de métricas clave como MTTR (Mean Time to Repair), Golden Signals y políticas de retención de logs asegura la trazabilidad completa y una respuesta ágil frente a incidentes. Esta clasificación refleja un balance preciso entre las necesidades operativas y los objetivos estratégicos del negocio, facilitando la priorización de mejoras, la alineación con la estrategia organizacional y el cumplimiento de estándares internacionales de calidad y confiabilidad. 

## Tipos de aplicaciones

| Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- |

| - Alto volumen transaccional  - Impacto directo en negocio  - SLAs estrictos  - Dependencia de procesos internos y externos  - Riesgo de impacto financiero significativo  - Altos costos de recuperación  - Crucial para la experiencia del usuario final  - Regulaciones y cumplimiento (ejemplo: PCI-DSS, GDPR) | - Impacto moderado en procesos internos  - SLAs flexibles  - Dependencia parcial de otros sistemas  - Impacto limitado en el cliente final | - Bajo impacto operativo  - Dependencia baja de otros sistemas  - No impacta al cliente final  - Uso limitado a horarios laborales |
******** ************ ************ | New Relic , Datadog | Grafana, Zabbix, OpenSearch | Grafana, Zabbix, OpenSearch |

## Comparativa de Lineamientos de Observabilidad

| Características | Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- | --- |
| Disponibilidad Objetivo | 99.99% (52.56 min/año) | 99.9% (8.76 horas/año) | 99.5% (43.8 horas/año) |
| Cobertura de Monitoreo | 24x7x365 con NOC dedicado | 24x7 con monitoreo automatizado | 8x5 (horario laboral) |

| Retención de Datos | Métricas: 13 meses  Registros: 90 días  Trazabilidad: 30 días  Eventos: 12 meses | Métricas: 6 meses  Registros: 45 días  Trazabilidad: 15 días  Eventos: 6 meses | Métricas: 3 meses  Registros: 30 días  Trazabilidad: 7 días  Eventos: 3 meses |

| Herramientas Sugeridas | - New Relic (APM + Infra)  - Dynatrace  - Datadog  - Grafana Cloud Pro  - ThousandEyes | - New Relic  - Grafana Cloud Pro  - Prometheus  - Elastic Stack | - Grafana OSS  - Prometheus  - OpenSearch  - FluentBit |

| Tiempo de Respuesta | P1: ≤ 5 minutos  P2: ≤ 15 minutos  P3: ≤ 30 minutos | P1: ≤ 15 minutos  P2: ≤ 30 minutos  P3: ≤ 60 minutos | P1: ≤ 2 horas  P2: ≤ 4 horas  P3: Siguiente día hábil |

| Sistema de Alertas | - Alertas predictivas  - Detección de anomalías con IA  - Auto-remediación  - Alertas multicanal  - Correlación de alertas | - Alertas por umbrales  - Detección básica de anomalías  - Alertas por correo y SMS | - Alertas básicas por umbrales  - Notificaciones por correo |

[Previous
              
              
                Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/) [Next
              
              
                Logging](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-de-logging-para-observabilidad/)

---

# SECCION: Lineamientos > Comparativa de Lineamientos de Observabilidad
**Ruta original:** `Pildoras/Comparativa de Lineamientos de Observabilidad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-observabilidad/

# **Lineamientos de Observabilidad**

La clasificación de las aplicaciones en Críticas, Importantes y Secundarias fue definida siguiendo un enfoque estratégico basado en estándares internacionales de observabilidad, requisitos regulatorios, y necesidades específicas del negocio. Esta segmentación se fundamenta en las mejores prácticas de la industria, como el marco Site Reliability Engineering (SRE) de Google y los principios de ITIL, los cuales recomiendan priorizar recursos en función del impacto en el negocio, la criticidad operativa y los acuerdos de nivel de servicio (SLA). Asimismo, se consideraron normativas como PCI-DSS y GDPR, que exigen un monitoreo riguroso de aplicaciones que gestionan datos sensibles o transacciones críticas. Internamente, la decisión también se sustenta en el análisis del stack tecnológico existente, donde herramientas como New Relic y Datadog permiten personalizar el monitoreo según las características y el comportamiento de cada tipo de aplicación, maximizando la eficiencia operativa. Además, la adopción de métricas clave como MTTR (Mean Time to Repair), Golden Signals y políticas de retención de logs asegura la trazabilidad completa y una respuesta ágil frente a incidentes. Esta clasificación refleja un balance preciso entre las necesidades operativas y los objetivos estratégicos del negocio, facilitando la priorización de mejoras, la alineación con la estrategia organizacional y el cumplimiento de estándares internacionales de calidad y confiabilidad. 

## Tipos de aplicaciones

| Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- |

| - Alto volumen transaccional  - Impacto directo en negocio  - SLAs estrictos  - Dependencia de procesos internos y externos  - Riesgo de impacto financiero significativo  - Altos costos de recuperación  - Crucial para la experiencia del usuario final  - Regulaciones y cumplimiento (ejemplo: PCI-DSS, GDPR) | - Impacto moderado en procesos internos  - SLAs flexibles  - Dependencia parcial de otros sistemas  - Impacto limitado en el cliente final | - Bajo impacto operativo  - Dependencia baja de otros sistemas  - No impacta al cliente final  - Uso limitado a horarios laborales |
******** ************ ************ | New Relic , Datadog | Grafana, Zabbix, OpenSearch | Grafana, Zabbix, OpenSearch |

## Comparativa de Lineamientos de Observabilidad

| Características | Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- | --- |
| Disponibilidad Objetivo | 99.99% (52.56 min/año) | 99.9% (8.76 horas/año) | 99.5% (43.8 horas/año) |
| Cobertura de Monitoreo | 24x7x365 con NOC dedicado | 24x7 con monitoreo automatizado | 8x5 (horario laboral) |

| Retención de Datos | Métricas: 13 meses  Registros: 90 días  Trazabilidad: 30 días  Eventos: 12 meses | Métricas: 6 meses  Registros: 45 días  Trazabilidad: 15 días  Eventos: 6 meses | Métricas: 3 meses  Registros: 30 días  Trazabilidad: 7 días  Eventos: 3 meses |

| Herramientas Sugeridas | - New Relic (APM + Infra)  - Dynatrace  - Datadog  - Grafana Cloud Pro  - ThousandEyes | - New Relic  - Grafana Cloud Pro  - Prometheus  - Elastic Stack | - Grafana OSS  - Prometheus  - OpenSearch  - FluentBit |

| Tiempo de Respuesta | P1: ≤ 5 minutos  P2: ≤ 15 minutos  P3: ≤ 30 minutos | P1: ≤ 15 minutos  P2: ≤ 30 minutos  P3: ≤ 60 minutos | P1: ≤ 2 horas  P2: ≤ 4 horas  P3: Siguiente día hábil |

| Sistema de Alertas | - Alertas predictivas  - Detección de anomalías con IA  - Auto-remediación  - Alertas multicanal  - Correlación de alertas | - Alertas por umbrales  - Detección básica de anomalías  - Alertas por correo y SMS | - Alertas básicas por umbrales  - Notificaciones por correo |

[Previous
              
              
                Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/) [Next
              
              
                Logging](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-de-logging-para-observabilidad/)

---

# SECCION: Lineamientos > New Relic > Creación alertas en New Relic
**Ruta original:** `Lineamientos/New Relic/Creación alertas en New Relic.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/new-relic/creacion-alertas-NewRelic/

# **Configuración Alertas New Relic**

## 1. **Crear Política de Alerta**

Ingresamos al modulo de alertas, luego la opción “**Alert Policies**”, seleccionamos la cuenta de la aplicación y finalmente clic en “**New Alert Policy**” 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/01.png) 

Se abre una interfaz en donde se coloca el nombre de la política, luego seleccionar el tipo de incidente por política y finalmente habilitar el análisis de incidencias para que la misma plataforma pueda agruparlas según el tipo de problemas y luego clic en el botón “Create & Close” o “Set up notifications” 

1. Problema por política. Es cuando se tiene diferentes condiciones implementadas y la primera que genera un issue es la que va a notificarse y las otras se agregaran al issue en la plataforma pero no se notificará sino que lo relacionará al incidente que se tiene abierto. 
2. Problema por condición. Es cuando cada condición al momento de generar el issue se notifica y lo trabaja de forma independiente mientras esta condición se cierre luego de solucionarse. 
3. Problema por condición y señal. Es cuando cada condición y evento genera una notificación sin que la condición inicial no se encuentre cerrada. 

Nota: Es posible cambiar la forma de trabajo de las políticas y condiciones luego de crearse, pero es necesario validar el flujo actual de los equipos de monitoreo para seleccionar la mejor opción. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/02.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/03.png) 

## 2. **Creación de Destinos.**

La creación de destinos nos permite poder configurar por ejemplo los grupos de correos en la que se notificaran las alertas o una integración con jira, service now, webhook, Microsoft teams, slack, etc. Con la finalidad de asociar la política, condición, workflow y notificación en todo el flujo del alertamiento en new Relic. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/04.png) 

Se crea un destino de correo electrónico, para ello, seleccionamos el icono de “email”, luego en la nueva interfaz agregar los correos y un nombre que agrupará a los correos, finalmente clic en el botón “Save Destination” 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/05.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/06.png) 

Se han configurado estos destinos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/07.png) 

## 3. **Creación de Workflow**

Ingresamos a la opción “Workflow”, si es la primera vez, clic en el botón “Create your first Workflow” o en el botón “+Add Destinations” 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/08.png) 

### 3.1. **Workflow WebHook - Jenkins**

Se activa una nueva interfaz y en ella agregar el nombre del workflow, asociar el destino y nivel, así como indicar el tipo de workflow, en este caso seria webhook. 

![Interfaz de usuario gráfica, Texto, Aplicación 

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/09.png) 

Se crea el canal, se asocia el destino y finalmente los parámetros de entrada que tiene el webhook configurado y finalmente clic “Save Message” 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/10.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/11.png) 

![Interfaz de usuario gráfica, Texto, Aplicación 

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/12.png) 

### 3.2. **Workflow Email Notification**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/13.png) 

Se activa una nueva interfaz en la que podríamos asociar un destino de correo, el asunto y un detalle que se enviará como correo a los usuarios que son miembro del destino. 

![Interfaz de usuario gráfica, Aplicación, Teams 

El contenido generado por IA puede ser incorrecto.](../../assets/new-relic/creacion-alertas-new-relic/14.png) 

Se valida el tipo de notificación que ejecutará el workflow, en este caso que siempre notifique y finalmente se activa el workflow. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/15.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/16.png) 

## 4. **Creación de Condiciones**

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-alertas-new-relic/24.png) [Previous
              
              
                Creación cuenta en New Relic](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/new-relic/creacion-cuenta-NewRelic/) [Next
              
              
                Observabilidad más allá del monitoreo](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/quick-tips/primera-pildora/)

---

# SECCION: Pildoras > Observabilidad más allá del monitoreo
**Ruta original:** `Pildoras/Observabilidad más allá del monitoreo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/quick-tips/primera-pildora/

# Observabilidad más allá del monitoreo

![Mas allá del monitoreo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/pildoras/1ra-Pildora.png)

---

# SECCION: Pildoras > Observabilidad ¿Es lo mismo que Monitoreo?
**Ruta original:** `Pildoras/Observabilidad ¿Es lo mismo que Monitoreo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/quick-tips/segunda-pildora/

# Observabilidad ¿Es lo mismo que Monitoreo?

![¿Es lo mismo que Monitoreo?](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/pildoras/2da-Pildora.png)

---

# SECCION: Pildoras > Tipos de aplicaciones
**Ruta original:** `Pildoras/Comparativa de Lineamientos de Observabilidad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-observabilidad/

# **Lineamientos de Observabilidad**

La clasificación de las aplicaciones en Críticas, Importantes y Secundarias fue definida siguiendo un enfoque estratégico basado en estándares internacionales de observabilidad, requisitos regulatorios, y necesidades específicas del negocio. Esta segmentación se fundamenta en las mejores prácticas de la industria, como el marco Site Reliability Engineering (SRE) de Google y los principios de ITIL, los cuales recomiendan priorizar recursos en función del impacto en el negocio, la criticidad operativa y los acuerdos de nivel de servicio (SLA). Asimismo, se consideraron normativas como PCI-DSS y GDPR, que exigen un monitoreo riguroso de aplicaciones que gestionan datos sensibles o transacciones críticas. Internamente, la decisión también se sustenta en el análisis del stack tecnológico existente, donde herramientas como New Relic y Datadog permiten personalizar el monitoreo según las características y el comportamiento de cada tipo de aplicación, maximizando la eficiencia operativa. Además, la adopción de métricas clave como MTTR (Mean Time to Repair), Golden Signals y políticas de retención de logs asegura la trazabilidad completa y una respuesta ágil frente a incidentes. Esta clasificación refleja un balance preciso entre las necesidades operativas y los objetivos estratégicos del negocio, facilitando la priorización de mejoras, la alineación con la estrategia organizacional y el cumplimiento de estándares internacionales de calidad y confiabilidad. 

## Tipos de aplicaciones

| Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- |

| - Alto volumen transaccional  - Impacto directo en negocio  - SLAs estrictos  - Dependencia de procesos internos y externos  - Riesgo de impacto financiero significativo  - Altos costos de recuperación  - Crucial para la experiencia del usuario final  - Regulaciones y cumplimiento (ejemplo: PCI-DSS, GDPR) | - Impacto moderado en procesos internos  - SLAs flexibles  - Dependencia parcial de otros sistemas  - Impacto limitado en el cliente final | - Bajo impacto operativo  - Dependencia baja de otros sistemas  - No impacta al cliente final  - Uso limitado a horarios laborales |
******** ************ ************ | New Relic , Datadog | Grafana, Zabbix, OpenSearch | Grafana, Zabbix, OpenSearch |

## Comparativa de Lineamientos de Observabilidad

| Características | Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- | --- |
| Disponibilidad Objetivo | 99.99% (52.56 min/año) | 99.9% (8.76 horas/año) | 99.5% (43.8 horas/año) |
| Cobertura de Monitoreo | 24x7x365 con NOC dedicado | 24x7 con monitoreo automatizado | 8x5 (horario laboral) |

| Retención de Datos | Métricas: 13 meses  Registros: 90 días  Trazabilidad: 30 días  Eventos: 12 meses | Métricas: 6 meses  Registros: 45 días  Trazabilidad: 15 días  Eventos: 6 meses | Métricas: 3 meses  Registros: 30 días  Trazabilidad: 7 días  Eventos: 3 meses |

| Herramientas Sugeridas | - New Relic (APM + Infra)  - Dynatrace  - Datadog  - Grafana Cloud Pro  - ThousandEyes | - New Relic  - Grafana Cloud Pro  - Prometheus  - Elastic Stack | - Grafana OSS  - Prometheus  - OpenSearch  - FluentBit |

| Tiempo de Respuesta | P1: ≤ 5 minutos  P2: ≤ 15 minutos  P3: ≤ 30 minutos | P1: ≤ 15 minutos  P2: ≤ 30 minutos  P3: ≤ 60 minutos | P1: ≤ 2 horas  P2: ≤ 4 horas  P3: Siguiente día hábil |

| Sistema de Alertas | - Alertas predictivas  - Detección de anomalías con IA  - Auto-remediación  - Alertas multicanal  - Correlación de alertas | - Alertas por umbrales  - Detección básica de anomalías  - Alertas por correo y SMS | - Alertas básicas por umbrales  - Notificaciones por correo |

[Previous
              
              
                Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/) [Next
              
              
                Logging](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-de-logging-para-observabilidad/)

---

# SECCION: Pildoras > Comparativa de Lineamientos de Observabilidad
**Ruta original:** `Pildoras/Comparativa de Lineamientos de Observabilidad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-observabilidad/

# **Lineamientos de Observabilidad**

La clasificación de las aplicaciones en Críticas, Importantes y Secundarias fue definida siguiendo un enfoque estratégico basado en estándares internacionales de observabilidad, requisitos regulatorios, y necesidades específicas del negocio. Esta segmentación se fundamenta en las mejores prácticas de la industria, como el marco Site Reliability Engineering (SRE) de Google y los principios de ITIL, los cuales recomiendan priorizar recursos en función del impacto en el negocio, la criticidad operativa y los acuerdos de nivel de servicio (SLA). Asimismo, se consideraron normativas como PCI-DSS y GDPR, que exigen un monitoreo riguroso de aplicaciones que gestionan datos sensibles o transacciones críticas. Internamente, la decisión también se sustenta en el análisis del stack tecnológico existente, donde herramientas como New Relic y Datadog permiten personalizar el monitoreo según las características y el comportamiento de cada tipo de aplicación, maximizando la eficiencia operativa. Además, la adopción de métricas clave como MTTR (Mean Time to Repair), Golden Signals y políticas de retención de logs asegura la trazabilidad completa y una respuesta ágil frente a incidentes. Esta clasificación refleja un balance preciso entre las necesidades operativas y los objetivos estratégicos del negocio, facilitando la priorización de mejoras, la alineación con la estrategia organizacional y el cumplimiento de estándares internacionales de calidad y confiabilidad. 

## Tipos de aplicaciones

| Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- |

| - Alto volumen transaccional  - Impacto directo en negocio  - SLAs estrictos  - Dependencia de procesos internos y externos  - Riesgo de impacto financiero significativo  - Altos costos de recuperación  - Crucial para la experiencia del usuario final  - Regulaciones y cumplimiento (ejemplo: PCI-DSS, GDPR) | - Impacto moderado en procesos internos  - SLAs flexibles  - Dependencia parcial de otros sistemas  - Impacto limitado en el cliente final | - Bajo impacto operativo  - Dependencia baja de otros sistemas  - No impacta al cliente final  - Uso limitado a horarios laborales |
******** ************ ************ | New Relic , Datadog | Grafana, Zabbix, OpenSearch | Grafana, Zabbix, OpenSearch |

## Comparativa de Lineamientos de Observabilidad

| Características | Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- | --- |
| Disponibilidad Objetivo | 99.99% (52.56 min/año) | 99.9% (8.76 horas/año) | 99.5% (43.8 horas/año) |
| Cobertura de Monitoreo | 24x7x365 con NOC dedicado | 24x7 con monitoreo automatizado | 8x5 (horario laboral) |

| Retención de Datos | Métricas: 13 meses  Registros: 90 días  Trazabilidad: 30 días  Eventos: 12 meses | Métricas: 6 meses  Registros: 45 días  Trazabilidad: 15 días  Eventos: 6 meses | Métricas: 3 meses  Registros: 30 días  Trazabilidad: 7 días  Eventos: 3 meses |

| Herramientas Sugeridas | - New Relic (APM + Infra)  - Dynatrace  - Datadog  - Grafana Cloud Pro  - ThousandEyes | - New Relic  - Grafana Cloud Pro  - Prometheus  - Elastic Stack | - Grafana OSS  - Prometheus  - OpenSearch  - FluentBit |

| Tiempo de Respuesta | P1: ≤ 5 minutos  P2: ≤ 15 minutos  P3: ≤ 30 minutos | P1: ≤ 15 minutos  P2: ≤ 30 minutos  P3: ≤ 60 minutos | P1: ≤ 2 horas  P2: ≤ 4 horas  P3: Siguiente día hábil |

| Sistema de Alertas | - Alertas predictivas  - Detección de anomalías con IA  - Auto-remediación  - Alertas multicanal  - Correlación de alertas | - Alertas por umbrales  - Detección básica de anomalías  - Alertas por correo y SMS | - Alertas básicas por umbrales  - Notificaciones por correo |

[Previous
              
              
                Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/) [Next
              
              
                Logging](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/guideline/lineamiento-de-logging-para-observabilidad/)