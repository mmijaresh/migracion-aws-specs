---
title: "Seguridad en Arquitectura Serverless"
module: "Integración"
source_html: "24.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Seguridad en Arquitectura Serverless[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En este documento se presenta los aspectos generales de seguridad a tener en cuenta en una arquitectura que implemente soluciones Serverless, y adicionalmente se presentan las herramientas que podemos usar para  Azure Functions no es menos. Y aunque muchos de estos elementos son implementados por otros equipos como (Infraestructura, plataforma, DevOps, Seguridad IT), es importante estar informado de las prácticas recomendadas por la industria o el proveedor.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 06/09/2021 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |

## 2. Propósito[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En este documento se presenta los aspectos generales de seguridad a tener en cuenta en una arquitectura que implemente soluciones Serverless, y adicionalmente se presentan las herramientas que podemos usar para  Azure Functions no es menos. Y aunque muchos de estos elementos son implementados por otros equipos como (Infraestructura, plataforma, DevOps, Seguridad IT), es importante estar informado de las prácticas recomendadas por la industria o el proveedor.

## 3. Riesgos[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En esta arquitectura, no hay espacio para firewalls, herramientas IDS / IPS o cualquier tipo de agentes de instrumentación o métodos de protección basados en servidor. En lugar de centrarse en la inspección de la red y las listas de control de acceso, el modelo Serverless cambia el enfoque de la seguridad a los permisos, la protección del comportamiento y la fortaleza del código.

Al desarrollar aplicaciones utilizando arquitecturas Serverless, los usuarios se liberan de la abrumadora tarea de aplicar continuamente parches de seguridad para el sistema operativo subyacente y los servidores de aplicaciones. En cambio, estas tareas ahora son responsabilidad del proveedor de arquitectura Serverless. En arquitecturas sin servidor, el proveedor Serverless es responsable de proteger el centro de datos, la red, los servidores, los sistemas operativos y sus configuraciones. Sin embargo, la lógica de la aplicación, el código, los datos y las configuraciones de la capa de aplicación aún deben ser sólidas y resistentes a los ataques. Éstos son responsabilidad de los propietarios de la aplicación.

Si bien la comodidad y la elegancia de las arquitecturas sin servidor son atractivas, no están exentas de inconvenientes. De hecho, las arquitecturas sin servidor introducen un nuevo conjunto de problemas que deben tenerse en cuenta al proteger dichas aplicaciones, incluido el aumento de la superficie de ataque, la complejidad de la superficie de ataque, las pruebas de seguridad inadecuadas y las protecciones de seguridad tradicionales, como los firewalls.

Las aplicaciones sin servidor también corren el riesgo de sufrir las diez principales vulnerabilidades de las aplicaciones de OWASP porque las funciones sin servidor, como Azure Functions, aún ejecutan código. Si el código está escrito de una manera que no sigue las mejores prácticas de seguridad, o si la función usa permisos excesivos, pueden ser vulnerables a una amplia gama de ataques de seguridad.

Para ayudar a tener éxito en la construcción de aplicaciones robustas, seguras y confiables, el Capítulo de Israel de Cloud Security Alliance ha redactado los "12 riesgos más críticos para las aplicaciones sin servidor 2019". Este documento enumera los principales riesgos actuales y específicos de las arquitecturas sin servidor.

Organizado en orden de factor de riesgo, siendo SAS-1 el más crítico, la lista se desglosa de la siguiente manera :

- SAS-1: Inyección de datos por eventos en funciones.
- SAS-2: Autenticación rota.
- SAS-3: Configuración insegura en el despliegue de Serverless.
- SAS-4: Sobreprivilegios en los permisos y roles de funciones.
- SAS-5: Inadecuado monitoreo y registro de la función.
- SAS-6: Dependencias de terceros inseguras.
- SAS-7: Almacenamiento de secretos de aplicaciones inseguras.
- SAS-8: Denegación de servicio y agotamiento de recursos financieros.
- SAS-9: Manipulación de la lógica empresarial sin servidor.
- SAS-10: Inapropiado manejo de excepciones y exceso de mensajes de error.
- SAS-11: Funciones obsoletas, recursos en la nube y activadores de eventos.
- SAS-12: Persistencia de datos de ejecución cruzada.

En este documento describiremos algunos de estos riesgos.

### 3.1 Inyección de datos por eventos[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En un nivel alto, las fallas de inyección ocurren cuando una entrada que no es de confianza se pasa directamente a un intérprete antes de ser ejecutada o evaluada. Sin embargo, en el contexto de la arquitectura Serverless, las inyecciones de datos de eventos de funciones no se limitan estrictamente a la entrada directa del usuario (como la entrada de una llamada a la API web). La mayoría de las arquitecturas sin servidor proporcionan una multitud de fuentes de eventos que pueden desencadenar la ejecución de una función sin servidor.

Algunos ejemplos de fuentes de eventos incluyen:

- Eventos Cloud storage (e.g., AWS S3®, Azure Blob Storage, Google Cloud Storage)
- Eventos de base de datos SQL NoSQL (Ej., AWS DynamoDB, Azure Cosmos DB®)
- Eventos de base de datos SQL.
- Eventos de procesamiento Stream (Ej., Amazon Kinesis®)
- Cambios de código y commits en nuevos repositorios de código.
- Llamadas  API HTTP API.

Cada entrada de evento puede incluir diferentes formatos de mensaje, y varias partes de estos mensajes de evento pueden contener entradas peligrosas controladas por atacantes. Este rico conjunto de fuentes de eventos aumenta la superficie de ataque potencial e introduce complejidades al intentar proteger las funciones sin servidor contra las inyecciones de datos de eventos. Esto es especialmente cierto porque las arquitecturas Serverless no se entienden tan bien como los entornos web donde los desarrolladores saben qué partes del mensaje no deben ser confiables (por ejemplo, parámetros GET / POST, encabezados HTTP, etc.). 

![Data Injection](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/sec-serverless-arq/Data-Injection.png)

### 3.2 Configuración insegura[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Los proveedores de servicios en la nube ofrecen múltiples configuraciones y funciones. Las configuraciones incorrectas o las configuraciones que se dejan desatendidas pueden resultar en grandes amenazas a la seguridad. Puede actuar como un punto de entrada para ataques contra arquitecturas Serverless.

### 3.3 Permisos de funciones con sobreprivilegios[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

El ecosistema sin servidor tiene muchas funciones independientes, y cada función tiene sus servicios y responsabilidades para una tarea en particular. Por lo tanto, debe asegurarse de que los usuarios no tengan el privilegio de acceder a más de lo que necesitan. Los permisos / derechos de las funciones deben configurarse correctamente. Puede crear una situación en la que las funciones se vuelvan sobreprivilegiadas, provocando así una posible amenaza a la seguridad.

### 3.4 Inadecuado monitoreo y registro de la función[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Dado que los sistemas sin servidor pueden no proporcionar las instalaciones de seguridad adecuadas en las aplicaciones de registro y monitoreo, se pueden pasar por alto las primeras señales de un ataque.

### 3.5 Uso de dependencias de terceros inseguras[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Las aplicaciones sin servidor se ocupan de integraciones de terceros de servicios de bases de datos, servicios de backend en la nube y otras dependencias. Si hay vulnerabilidades presentes en ellos, pueden allanar el camino para la explotación.

Aunque la responsabilidad de proteger todos los componentes de la nube, como el centro de datos, la red, los servidores, los sistemas operativos y sus configuraciones, recae en el proveedor de servicios en la nube, no significa que el rol del desarrollador sea inexistente en la mejora de la seguridad.

Desde el lado de la aplicación, el desarrollador de la aplicación sigue siendo responsable de la lógica de la aplicación, el código, los datos y las configuraciones de la capa de aplicación, por lo que es una responsabilidad de seguridad compartida.

### 3.6 Inapropiado manejo de excepciones y exceso de mensajes de error[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En el caso de una arquitectura sin servidor, los servicios de depuración línea por línea suelen ser limitados. Para facilitar las cosas, algunos desarrolladores pueden elegir mensajes de error detallados y habilitar el modo de depuración.

Los desarrolladores también pueden olvidar limpiar el código mientras mueven las aplicaciones a producción, y los mensajes de error detallados permanecen como están. Esto puede resultar en revelar información sobre las funciones sin servidor y la lógica utilizada.

## 4. Protegiendo Aplicaciones Serverless[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

La seguridad sin servidor eficaz se centra en garantizar la integridad del código, los permisos estrictos y el análisis del comportamiento.

- Acceso y permisos: cifre todos los datos y utilice un almacenamiento seguro para las credenciales. Cifre todos los datos y utilice un almacenamiento seguro para las credenciales. Mantenga el acceso con privilegios mínimos para funciones sin servidor y otros servicios. Por ejemplo, si un Azure Function necesita acceder a una tabla de CosmosDB, asegúrese de que solo pueda realizar la acción específica que requiere la lógica empresarial.
- Escaneo de vulnerabilidades: asegure la integridad del código y la integridad de las planillas de infraestructura como código mediante el escaneo regular en busca de dependencias de terceros vulnerables, errores de configuración y roles excesivamente permisivos. Se recomienda eliminar las dependencias innecesarias. Monitorear y actualizar continuamente las versiones del framework, las bibliotecas y otras dependencias junto con la creación de parches de seguridad para las versiones anteriores de las dependencias debe ser una prioridad.
- Protección en tiempo de ejecución: utilice la protección en tiempo de ejecución para detectar entradas de eventos maliciosos y comportamientos anómalos de funciones, y limite según sea necesario la capacidad de cada función para acceder a archivos, hosts, Internet y generar procesos secundarios.
- Integrar un plan de respuesta a incidentes: para detectar los primeros signos de un ataque es fundamental implementar un plan de respuesta a incidentes. Esto ayuda a identificar problemas antes y resolverlos en consecuencia. Esto mantiene la aplicación segura.
- Implemente un registro de seguridad adecuado: el registro de seguridad y el monitoreo adecuados tienen un papel importante para mantener segura su aplicación. Los proveedores de la nube tienen sus propias recomendaciones para abordar este problema.

## 5. Buenas prácticas de seguridad en aplicaciones Serverless[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Se necesita abordar la naturaleza de las funciones de manera diferente. Porque las funciones sin servidor operan de manera diferente a las plataformas de aplicaciones tradicionales. Solo están vivos unos minutos, si no segundos. En el caso de las Azure Functions, la duración de timeout que puede ejecutar una función es de solo 5 minutos. Las funciones sin servidor se pueden activar desde varias fuentes. Pueden ser invocados por otra función, un evento o incluso por un simple mensaje SMS. Eso lo cambia todo. Para una aplicación monolítica tradicional típica, el único punto de entrada es a través de las API expuestas, por lo que la superficie de ataque es predecible. No ocurre lo mismo con las funciones sin servidor.

Estas son algunas de las mejores prácticas para proteger sus funciones Serverless.

### 5.1 La práctica de "Un rol por función"[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Trate siempre de adoptar la práctica de un rol por función, ya que no debe dedicar un solo rol a múltiples funciones. Idealmente, una sola función debería tener una relación 1: 1 con un rol en el administrador de identidades. Al crear políticas de identidad, hágalo siempre de acuerdo con el principio de privilegio mínimo. Por ejemplo, si se supone que una función solo debe leer elementos en la tabla de CosmoDB, solo debería tener acceso de lectura y nada más. Los permisos excesivos son una de las configuraciones erróneas más críticas que un atacante podría aprovechar y aprovechar al máximo.

### 5.2 Asegure sus credeciales privilegiadas[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Intente siempre utilizar roles de ejecución para funciones para interactuar y acceder a otros servicios de Azure. Y NUNCA debe incrustar ninguna credencial privilegiada en el código fuente de su función en texto sin formato. Si realmente debe usar credenciales privilegiadas, como contraseñas para la base de datos o tokens de acceso de terceros, por ejemplo, deben asegurarse en tránsito o en reposo. Si realmente necesita incluir credenciales privilegiadas en el código fuente por cualquier motivo, utilice siempre Azure Key Vault.

### 5.3 Siempre tenga en cuenta las dependencias que está utilizando[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Porque las dependencias tienden a tener vulnerabilidades. De hecho, es uno de los problemas de seguridad más graves para las aplicaciones sin servidor según el informe de los 10 principales riesgos Serverless de OWASP. Las dependencias vulnerables pueden permitir que los atacantes aprovechen y utilicen su aplicación e infraestructura en la nube. El escaneo del código fuente y las dependencias en busca de vulnerabilidades debe realizarse en la etapa de desarrollo, así como en la etapa previa a la compilación o compilación en la canalización de CICD. Siempre debe automatizar la evaluación de vulnerabilidades cada vez que haya un cambio de código o dependencia en la función. 

### 5.4 Usar variables de ambientes para almacenar configuraciones[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En determinadas situaciones, debe utilizar variables de entorno para almacenar configuraciones como nombres de host. Estos no solo serían fáciles de cambiar entre implementaciones sin cambiar el código fuente, sino que también minimizarían el riesgo de exposición de datos confidenciales en caso de que el código fuente de Azure Function se vea comprometido. Un caso de uso es si está desarrollando un bot Serverless que busca publicaciones en redes sociales con ciertos hashtags y los vuelve a publicar con pequeños cambios, y necesita almacenar los tokens de acceso necesarios para firmar solicitudes, considere almacenarlos en variables de entorno.

### 5.5 Reforzar el control de acceso y las configuraciones[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Debe evaluar las configuraciones de Azure Function y asegurarse que elementos como eventos y desencadenadores se definan correctamente de acuerdo con los requisitos. Si su función solo necesita ser invocada por un evento de publicación a un Blob Storage, considere eliminar los servicios innecesarios de la lista de activadores. Cuando se implementa en una VM, considere la posibilidad de emplear controles estrictos de acceso a la red mediante grupos de seguridad y ACL. Si la puerta de enlace de API se utiliza como fuente de eventos para sus funciones de Azure, utilice la autorización de API específica de la función siempre que pueda. La puerta de enlace API tiene la capacidad de proporcionar múltiples mecanismos de autenticación y autorización para los clientes API, por lo que definitivamente debería aprovecharlos.

### 5.6 Automatice los chequeos de seguridad en pipelines de CICD[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Piense en DevSecOps. Al desarrollar una aplicación Serverless en un pipeline de CICD, debe implementar actividades de mitigación de riesgos en todo el pipeline, incluido el cumplimiento y la gobernanza. Estas actividades deben incluir verificar el plano de control de las funciones de Azure en busca de configuraciones incorrectas, escanear el código fuente y las dependencias en busca de vulnerabilidades, buscar roles excesivos y evaluar la función con los marcos estándar de la industria (o las políticas específicas de su propia organización). La palabra clave aquí es "automatización". Porque no queremos que los procesos de DevOps se detengan para realizar un control de seguridad.

### 5.7 Usar un producto para mejorar la protección de aplicaciones Serverless[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Seguir las mejores prácticas definitivamente fortalecerá su seguridad en las aplicaciones Serverless. Pero nunca puede ser demasiado cuidadoso con sus aplicaciones nativas en la nube, especialmente cuando hay muchas amenazas nuevas en aumento. Por ejemplo, cuando la aplicación está en tiempo de ejecución y un atacante invoca la función utilizando cargas útiles maliciosas como la inyección de comandos, querrá que su aplicación rechace estos ataques. Por lo tanto, si desea dar un paso más para reforzar su seguridad nativa en la nube y agregar capas adicionales de mecanismo de defensa a su aplicación sin servidor, debe considerar implementar un producto de seguridad comercial.

## 6. Seguridad simplificada para aplicaciones Serverless con Azure Functions.[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

En Azure existen herramientas de seguridad que reducen la cantidad de código que necesita para trabajar con identidades y secretos administrados. Éstos incluyen:

- Referencias a Key Vault en las configuraciones de aplicaciones.
- Identidades administradas asignadas por el usuario.
- Datos de enlace de ClaimsPrincipal para Azure Functions.

También se dispone de Azure Security Center como centro principal de seguridad en todos los recursos de Azure, ya que ofrece una buena manera para detectar y resolver vulnerabilidades de configuración, limitar su exposición a amenazas o detectar ataques para que pueda responder a ellos.

### 6.1 Referencias a Key Vault en las configuraciones de aplicaciones[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Azure Key Vault le ofrece una fuente confiable para los secretos, con control total sobre las políticas de acceso y el historial de auditoría. Si bien la característica de configuración de la aplicación existente de App Service y Azure Functions se considera segura con secretos cifrados en reposo, esto no proporciona estas capacidades de administración que puede necesitar. 

La función de referencias de Key Vault hace que su aplicación pueda funcionar como si estuviera usando la configuración de la aplicación, lo que significa que no se requieren cambios de código.

Esta función requiere una identidad administrada asignada por el sistema para su aplicación.

Luego, deberá configurar una política de acceso en su Key Vault que le otorgue a su aplicación el permiso GET para los secretos.

Por último, establezca el valor de cualquier configuración de la aplicación en una referencia. Una referencia de Key Vault tiene el formato @Microsoft.KeyVault ({referenceString}), donde {referenceString} se reemplaza por una de las siguientes opciones:

| String de Referencia | Descripción |
| --- | --- |
| SecretUri=*secretUri* | **SecretUri** debe ser el URI de datos plano completo de un secreto en Key Vault, opcionalmente incluyendo una versión, por ejemplo, `https://myvault.vault.azure.net/secrets/mysecret/` o `https://myvault.vault.azure.net/secrets/mysecret/ec96f02080254f109c51a1f14cdb1931` |
| VaultName=*vaultName*;SecretName=*secretName*;SecretVersion=*secretVersion* | El **VaultName** es obligatorio y debe ser el nombre de su recurso de Key Vault. **SecretName** es obligatorio y debe ser el nombre del secreto de destino. **SecretVersion** es opcional, pero si está presente indica la versión del secreto que se debe usar. |

Por ejemplo, una referencia completa se vería así:

```
```

```
```

| 1 | @Microsoft.KeyVault(SecretUri=https://myvault.vault.azure.net/secrets/mysecret/) |
| --- | --- |

Alternativamente:

```
```

```
```

| 1 | @Microsoft.KeyVault(VaultName=myvault;SecretName=mysecret) |
| --- | --- |

¡Eso es todo! ¡No se requieren cambios en el código!

### 6.2 Identidades administradas asignadas por el usuario[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

La idea es que la plataforma cree la identidad para una aplicación específica y esté vinculada al ciclo de vida de la aplicación. Si elimina la aplicación, la identidad se elimina de Azure Active Directory inmediatamente.

Las identidades asignadas por el usuario se crean como su propio recurso de Azure y luego se asignan a una aplicación determinada. Una identidad asignada por el usuario también se puede asignar a varias aplicaciones, y una aplicación puede tener varias identidades asignadas por el usuario.

Una vez que haya creado la identidad, puede asignarla a su aplicación actualizando la configuración de su aplicación con un puntero a esa identidad.

Consejo rápido: aunque puede usar una identidad para varios recursos, tenga cuidado de no compartir en exceso identidades y filtrar permisos a recursos que no los necesitan. Tenga siempre en cuenta el principio de privilegio mínimo y, de forma predeterminada, cree identidades independientes para cada componente de su aplicación. Comparta solo si es realmente necesario.ry.

### 6.3 Datos de enlace ClaimsPrincipal para Azure Functions[](24_Seguridad%20en%20Arquitectura%20Serverless.md)

Con Azure Functions también es posible utilizar la autenticación / autorización de App Service para limitar el acceso a sus aplicaciones de funciones y aprovechar las identidades entrantes de su código de función. 

Para .NET, esto se expone como un objeto ClaimsPrincipal, similar a lo que vería en ASP.NET. El objeto se inyectará automáticamente si agrega un objeto ClaimsPrincipal a la firma de su función, similar a cómo se inyecta ILogger.

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | using System.Net; using Microsoft.AspNetCore.Mvc; using System.Security.Claims;  public static IActionResult Run(HttpRequest req, ClaimsPrincipal principal, ILogger log) {      // ...      return new OkResult(); } |
| --- | --- |

Otros lenguajes podrán acceder al mismo a través del objeto de contexto en una próximas actualizaciónes. Hasta entonces, esta es una opción solo de .NET.

Esto limpia las funciones dependientes de la identidad. Esta función, en combinación con el enlace de token, elimina un buen fragmento de código que no es fundamental para la lógica de negocio.
