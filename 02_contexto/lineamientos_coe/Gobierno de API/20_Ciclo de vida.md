---
title: "Ciclo de vida"
module: "Gobierno de API"
source_html: "20.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Ciclo de vida

Uno de los desafíos en el mundo de las APIs es cómo lograr agilidad e independencia entre equipos a la vez que se desarrollan productos con calidad. El API Governance propone una serie de lineamientos que ayudan a agregar valor a dicho objetivo desde antes que se comience a desarrollar los productos, por medio de buenas prácticas que permiten búsqueda, reutilización simple y procesos optimizados a lo largo de todo el ciclo de vida de las APIs, por esa razón es de vital importancia cumplir con las mejores prácticas en el Ciclo de Vida de las APIs para garantizar activos de Calidad.

## Ciclo de Vida de las APIs[](20_Ciclo%20de%20vida.md)

En términos generales el Ciclo de Vida de APIs utiliza cinco fases clásicas: Pla  nificación, Desarrollo, Pruebas, Implementación y Retiro.

![api-lifecycle](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/api-lifecycle.png)

### Planificación:[](20_Ciclo%20de%20vida.md)

Cualquier proyecto de desarrollo de API debe comenzar con la planificación y el diseño. Los miembros del equipo de negocios deben identificar qué servicios y capacidades debe exponer una API. Se deben documentar las necesidades comerciales específicas y refinar los objetivos iniciales de la API en un conjunto integral de requisitos funcionales y no funcionales.

Una vez que se establecen los requisitos de la API, los equipos de desarrollo pueden tomar decisiones de diseño informadas sobre convenciones de nomenclatura, modelos arquitectónicos y los protocolos específicos a utilizar. La planificación y el diseño deben dar como resultado una especificación de API que describa los métodos y operaciones admitidos por la interfaz, así como también cualquier restricción técnica.

### Desarrollo:[](20_Ciclo%20de%20vida.md)

La codificación y las pruebas pueden requerir numerosas iteraciones, pero los equipos de desarrollo no deben publicar una API a producción antes de que sea estable. En última instancia, el desarrollo de API necesita excelentes habilidades de planificación, codificación y prueba, junto con la disciplina necesaria para minimizar los cambios de la API orientada al cliente.

El desarrollo de API puede ser realizado por un solo desarrollador, pero es manejado con mayor frecuencia por un equipo de desarrollo de API separado y dedicado. Un enfoque de equipo permite que múltiples desarrolladores accedan, creen y mantengan el portafolio de APIs de la organización de una manera cuidadosamente controlada. Además, varios desarrolladores facilitan la creación de la documentación, los casos de prueba e incluso algunos de los materiales de marketing que se necesitarían para que las APIs públicas sean exitosas para el negocio.

Dado que es un esfuerzo de equipo, múltiples desarrolladores necesitarán acceder y mantener cooperativamente sus APIs. Todo el equipo API debería poder ver e interactuar con el código API, la documentación y los archivos de prueba. Esto también hace que sea importante implementar controles integrales de búsqueda y control de versiones, lo que ayuda a los desarrolladores autorizados a ubicar las API por criterios, como proyecto y versión.

La planificación del desarrollo de API siempre debe rodear estas tres consideraciones:

•   Cómo rastreará el uso, el rendimiento, los errores y otras métricas importantes de la API.
•   Componentes de seguridad, en particular la autorización OAuth 2.0 y la validación de API Key.
•   Problemas de rendimiento y accesibilidad, para garantizar un acceso adecuado de la API.

### Prueba:[](20_Ciclo%20de%20vida.md)

Los desarrolladores deben probar a fondo cada iteración de la API para la funcionalidad, el rendimiento y la aceptación del usuario. Los evaluadores pueden enviar resultados insatisfactorios a los desarrolladores para construir y refinar aún más el código de la API.

Las pruebas funcionales validan que cada característica o función opere según lo previsto. Se pueden utilizar plantillas y versiones de prueba para evaluar la funcionalidad de la API en comparación con su especificación. Las pruebas funcionales también enfatizan el enfoque en las capacidades de seguridad y manejo de errores que aseguran que la API esté protegida contra fallas o ataques.

Las pruebas de rendimiento evalúan el rendimiento de la API bajo carga. Muchas API están sujetas a tráfico errático y condiciones de carga impredecibles. Las métricas de pruebas de rendimiento miden qué tan bien funciona la API bajo cargas pesadas, como el tiempo que lleva responder a una determinada solicitud de aplicación.

La prueba de aceptación rastrea el uso de la API y determina si cumple con el propósito comercial previsto. Las pruebas de aceptación pueden revelar cualquier requisito nuevo que pueda surgir de un cambio en el proceso comercial o en la API misma. Puede ayudar a identificar posibles cambios en las funciones existentes que podrían hacer que la API sea más útil. Por ejemplo, en los casos en que los datos pueden pasarse hacia o desde la API, las pruebas de aceptación pueden revelar la necesidad de pasar más o diferentes datos como argumento de parámetro.

### Implementación:[](20_Ciclo%20de%20vida.md)

Una vez que una API es estable y segura, está lista para la producción. Sin embargo, al igual que con muchos productos de software, la versión inicial de una API puede actuar como una segunda etapa de pruebas de rendimiento y validación.

Por ejemplo, los desarrolladores pueden lanzar una nueva API en un entorno de implementación tipo espejo, donde los desarrolladores prueban la versión de API más nueva con el software sin afectar la versión en vivo. Idealmente, cuando los desarrolladores hayan preparado su última versión, la API está lista para el entorno de producción completo. Una parte clave de este proceso es recopilar métricas que rastrean el rendimiento de la API, como la cantidad de errores que experimenta.

Los desarrolladores deben minimizar las interrupciones causadas por una nueva versión de API. Una API bien escrita debe incluir una función de llamada de versión que pueda recuperar una versión válida conocida para ponerla en producción en caso de que la nueva resulte inadecuada.

Los cambios de API que corrigen errores o mejoran el rendimiento generalmente no afectarán las llamadas y respuestas de API. Sin embargo, los nuevos parámetros y argumentos para la autenticación, u otros cambios de diseño fundamentales, pueden obligar a los usuarios a realizar actualizaciones de software antes de que puedan acceder a la nueva versión de API.

### Retiro:[](20_Ciclo%20de%20vida.md)

Los desarrolladores pueden ampliar y actualizar las API a lo largo del tiempo para mejorar el valor comercial, pero cada API acumula costos de infraestructura y soporte a medida que pasa el tiempo. Finalmente, los equipos de software retiran las APIs antiguas y las versiones antiguas de las mismas para no desperdiciar los recursos que las respaldan.

La entidad empresarial necesita planificar diligentemente la ruta de migración de una versión de API a otra y aprender a mantener varias versiones de API a la vez mientras refina nuevas versiones. Los equipos de software necesitan un plan de fin de vida para suspender las API sin afectar drásticamente las operaciones diarias.

El monitoreo es una gran parte de este proceso de retiro, especialmente cuando se trata de rastrear la antigüedad y el historial de una API. Por ejemplo, una empresa puede descubrir que algunas API han quedado prácticamente sin usar en 90 a 120 días. Sin embargo, todavía están alojadas en la infraestructura, consumen recursos y crean costos. Es por eso que el rastreo de estas API es una parte tan esencial de un plan de retiro de API eficaz y equilibrado.
