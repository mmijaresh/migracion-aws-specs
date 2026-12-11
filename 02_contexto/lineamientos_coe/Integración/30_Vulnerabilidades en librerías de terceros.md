---
title: "Vulnerabilidades en librerías de terceros"
module: "Integración"
source_html: "30.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Vulnerabilidades en librerías de terceros[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

En la actualidad la construcción de software empresarial moderno se apoya en una gran cantidad de frameworks, librerías y paquetes de terceros que en ocasiones puede presentar vulnerabilidades conocidas. Esto conlleva a tener que activar una serie de acciones ya sea actualizar la versión de la librería o reemplazarla por otra. Todo en marco de un proceso que se presenta en este documento.

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 02/06/2022 | Versión inicial | Arnoldo Gasperi |
|  |  |  |  |

# 2. Propósito[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

En la actualidad la construcción de software empresarial moderno se apoya en una gran cantidad de frameworks, librerías y paquetes de terceros que en ocasiones puede presentar vulnerabilidades conocidas. Esto conlleva a tener que activar una serie de acciones ya sea actualizar la versión de la librería o reemplazarla por otra. Todo en marco de un proceso que se presenta en este documento.

# 3. Sustitución o eliminación de librerías de terceros con observaciones de seguridad.[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

En la actualidad la construcción de software empresarial moderno se apoya en una gran cantidad de frameworks, librerías y paquetes de terceros que en ocasiones puede presentar vulnerabilidades conocidas. Esto conlleva a tener que activar una serie de acciones ya sea actualizar la versión de la librería o reemplazarla por otra. Todo en marco de un proceso que se presenta en este documento.

# 4. Revisión de las Dependencias.[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

Todo comienza con la disponibilidad de contar con una herramienta que permite identificar los componentes vulnerables conocidos en Java y otros lenguajes. Realizando para ello un análisis de composición del software mediante la recolección de información a partir de sus archivos (nombre de archivos, archivos POM, archivos ZIP, librerías nativas, .NET Assemblies, nombre de paquetes, etc.).

Adicional a este tipo de herramientas mucha de las vulnerabilidades de gran impacto suele ser llegar a ser bien conocido y somos alertados de la necesidad de tomar acciones para reducir el riesgo que presenta el utilizar alguna de estas librerías con las vulnerabilidades detectadas.

# 5. Flujo para retirar la librería vulnerable[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

El proceso para retirar la librería marcada con una vulnerabilidad va a estar marcada por el framework o la metodología de trabajo que cada mesa o equipo de desarrollo estén llevando. De todas formas, se puede definir un marco general que se puede adecuar a las dinámicas de los equipos, y podemos visualizarlo en el siguiente gráfico:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/vul-lib-third/VulnerabilidadesTercero.png)

En el proceso mostrado se puede destacar como punto inicial relevante es identificar la vulnerabilidad ya sea usando una herramienta o por una notificación proveniente de otras áreas. A continuación, y antes de elaborar una planificación de actividades se debe tener bien especificado las medidas correctivas o contramedidas para reducir o eliminar la vulnerabilidad, así como el impacto que puede tener en la solución. Finalmente, ya sea el plan que se siga para la aplicación de la contramedida es importante el proceso se complete y notifique convenientemente.

# 6. Contramedidas[](30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md)

La gama de posibilidades para enfrentar una vulnerabilidad en una librería de terceros es muy extensa y prácticamente es única por cada tipo de amenaza. Éstas acciones pueden involucrar alguno de los siguientes cambios:

- **Configuración** , en ocasiones la vulnerabilidad podría estar relacionado a la activación o definición de ciertos valores que pueden ser ajustados en las propiedades del microservicio o el Function. Para que esto sea un proceso de bajo impacto es importante que las configuraciones se encuentren correctamente externalizadas.
- **Upgrade de la librería** , una solución frecuente es que una vez identificada la falla se produzca una nueva versión de la librería afectada con la aplicación del fix o parche requerido. Aunque un cambio de versiones pueda ser sencillo esto se puede complicar en aquellos desarrollos que no manejan una actualización frecuente de las librerías causando que se tenga que aplicar cambios en el código fuente de la solución.
- **Reemplazo de la librería** , en ocasiones nos vamos a encontrar con librerías que ya no están recibiendo actualizaciones o soporte ya sea que fueron abandonadas por la comunidad o el fabricante. En estos casos solemos tener la alternativa de utilizar otra librería que atienda la misma funcionalidad, el principal inconveniente es que este cambio suele impactar el código del servicio y por lo tanto requerirá un mayor esfuerzo del equipo.

Aunque aquí resumimos brevemente las posibles acciones a tomar, la realidad es más compleja y será necesario aplicar estrategias que involucren una mezcla de estas acciones y otras no listadas aquí.
