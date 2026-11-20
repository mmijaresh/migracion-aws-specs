---
title: "Seguridad en Java"
module: "Integración"
source_html: "29.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Seguridad en Java[](29_Seguridad%20en%20Java.md)

Este documento está destinado a ayudar a los desarrolladores a crear software seguro, para minimizar la probabilidad de vulnerabilidades de seguridad causadas por un error del programador, los desarrolladores de Java deben cumplir con las pautas de codificación recomendadas. Pero no se centran específicamente en el software que implementa características de seguridad. Por lo tanto, temas como la criptografía no se tratan en este documento.

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](29_Seguridad%20en%20Java.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/05/2022 | Versión inicial | Arnoldo Gásperi |

# 2. Propósito[](29_Seguridad%20en%20Java.md)

Este documento está destinado a ayudar a los desarrolladores a crear software seguro, para minimizar la probabilidad de vulnerabilidades de seguridad causadas por un error del programador, los desarrolladores de Java deben cumplir con las pautas de codificación recomendadas. Pero no se centran específicamente en el software que implementa características de seguridad. Por lo tanto, temas como la criptografía no se tratan en este documento.

# 3. Introducción[](29_Seguridad%20en%20Java.md)

La arquitectura y los componentes de Java incluyen mecanismos de seguridad que pueden ayudar a proteger contra códigos hostiles, comportamientos extraños o que no son seguros. Sin embargo, sigue siendo necesario seguir las mejores prácticas de codificación segura para evitar errores que podrían debilitar la seguridad e incluso abrir inadvertidamente los mismos agujeros contra los que las funciones de seguridad de Java estaban destinadas a proteger. Estos errores podrían usarse potencialmente para robar datos confidenciales de la máquina y la intranet, hacer un uso indebido de los recursos del sistema, evitar el funcionamiento útil de la máquina, ayudar a futuros ataques y muchas otras actividades maliciosas.

Para minimizar la probabilidad de vulnerabilidades de seguridad causadas por un error del programador, los desarrolladores de Java deben cumplir con las pautas de codificación recomendadas. Estas pautas son de interés para todos los desarrolladores de Java, ya sea que creen aplicaciones confiables para el usuario final, implementen las partes internas de un componente de seguridad o desarrollen bibliotecas de clases de Java compartidas que realizan tareas de programación comunes. Cualquier error de implementación puede tener serias ramificaciones de seguridad y podría aparecer en cualquier capa tecnológica de la solución.

Muchas de estas pautas también se pueden aplicar a interacciones con código de otras clases, paquetes, módulos o bibliotecas. Por ejemplo, puede ser necesario limitar la visibilidad de las clases o miembros al código externo por razones de seguridad, o para validar la entrada pasada por el código externo antes de usarla. Incluso si el código externo en sí es de confianza, puede interactuar con usuarios o datos que no sean de confianza, lo que podría hacer necesarias precauciones y validaciones adicionales. Los desarrolladores deben analizar las interacciones que ocurren a través de los límites de confianza de una aplicación e identificar los tipos de datos involucrados para determinar qué pautas son relevantes para su código. Realizar modelos de amenazas y establecer límites de confianza puede ayudar a lograr esto.

Esta guía está destinada a ayudar a los desarrolladores a crear software seguro, pero no se centran específicamente en el software que implementa características de seguridad. Por lo tanto, temas como la criptografía no se tratan en este documento.

# 4. Seguridad del lenguaje Java y verificación del Bytecode[](29_Seguridad%20en%20Java.md)

El lenguaje Java está diseñado para ser de tipo seguro y fácil de usar. Proporciona administración de memoria automática, recolección de elementos no utilizados y verificación de rango en arreglos. Esto reduce la carga de programación general que recae sobre los desarrolladores, lo que genera menos errores de programación sutiles y un código más seguro y sólido.

Un compilador traduce los programas Java a una representación de bytecode independiente de la máquina. Se invoca un verificador de código de bytes para garantizar que solo se ejecuten códigos de bytes legítimos en el tiempo de ejecución de Java. Comprueba que los códigos de bytes se ajusten a la especificación del lenguaje Java y no infrinjan las reglas del lenguaje Java ni las restricciones del espacio de nombres. El verificador también verifica las violaciones de la gestión de la memoria, los desbordamientos o subdesbordamientos de la pila y los tipos de datos ilegales. Una vez que se han verificado los bytecodes, el tiempo de ejecución de Java los prepara para su ejecución.

Además, el lenguaje Java define diferentes modificadores de acceso que se pueden asignar a las clases, métodos y campos de Java, lo que permite a los desarrolladores restringir el acceso a las implementaciones de sus clases según corresponda.

# 5. Fundamentos[](29_Seguridad%20en%20Java.md)

Los siguientes principios generales se aplican en toda la seguridad de Java.

- Preferir en no tener fallas obvias en lugar de no tener fallas obvias

Crear un código seguro no es necesariamente fácil. A pesar de la naturaleza inusualmente robusta de Java, las fallas pueden pasar desapercibidas con sorprendente facilidad. Diseñe y escriba código que no requiera una lógica inteligente para asegurarse de que sea seguro.

- Diseñar API para evitar problemas de seguridad

Es mejor diseñar las API teniendo en cuenta la seguridad. Intentar adaptar la seguridad a una API existente es más difícil y propenso a errores. Por ejemplo, hacer que una clase sea final evita que una subclase malintencionada agregue finalizadores, clone y anule métodos aleatorios.

- Evite la duplicación

La duplicación de código y datos causa muchos problemas. Tanto el código como los datos tienden a no ser tratados de manera consistente cuando se duplican, por ejemplo, es posible que los cambios no se apliquen a todas las copias.

- Restringir privilegios

A pesar de los mejores esfuerzos, no se eliminarán todas las fallas de codificación, incluso en un código bien revisado. Sin embargo, si el código está operando con privilegios reducidos, es probable que se frustre la explotación de cualquier falla. La forma más extrema de esto se conoce como el principio de privilegio mínimo, donde el código se ejecuta con los privilegios mínimos necesarios para funcionar.

- Establecer límites de confianza

Los datos que cruzan estos límites deben sanitizarse y validarse antes de su uso. Los límites de confianza también son necesarios para permitir que las auditorías de seguridad se realicen de manera eficiente. El código que garantiza la integridad de los límites de confianza debe cargarse de tal manera que se asegure su propia integridad.

- Minimice la cantidad de verificaciones de permisos

Java es principalmente un lenguaje de capacidad de objetos. Realice controles de seguridad en algunos puntos definidos y devuelva un objeto (una capacidad) que el código del cliente retiene para que no se requieran más controles de permisos.

- Encapsular

Asigne comportamientos y proporcione interfaces sucintas. Los campos de los objetos deben ser privados y deben evitarse los accesores. La interfaz de un método, clase, paquete y módulo debe formar un conjunto coherente de comportamientos, y nada más.

- Documente la información relacionada con la seguridad

La documentación de la API debe cubrir la información relacionada con la seguridad, como los permisos requeridos, las excepciones relacionadas con la seguridad, llamadas sensibles y cualquier condición previa o posterior que sea relevante para la seguridad.

- Código seguro de terceros

Las bibliotecas, los frameworks y otro software de terceros pueden presentar vulnerabilidades y debilidades de seguridad, especialmente si no se mantienen actualizados. Las actualizaciones de seguridad publicadas por el autor pueden tardar en llegar a las aplicaciones empaquetadas, las bibliotecas dependientes o las actualizaciones de administración de paquetes del sistema operativo. Por lo tanto, es importante realizar un seguimiento de las actualizaciones de seguridad para cualquier código de terceros que se utilice y asegurarse de que las actualizaciones se apliquen de manera oportuna. Esto incluye frameworks y librerías utilizados por una aplicación, así como cualquier dependencia de esas bibliotecas/frameworks.

# 6. Denegación de servicio[](29_Seguridad%20en%20Java.md)

La entrada en un sistema debe verificarse para que no cause un consumo excesivo de recursos desproporcionado al utilizado para solicitar el servicio. Los recursos comúnmente afectados son los ciclos de CPU, la memoria, el espacio en disco y los descriptores de archivos.

- DOS-1: cuidado con las actividades que pueden utilizar recursos desproporcionados
- DOS-2: Liberar recursos en todos los casos
- DOS-3: las comprobaciones de límite de recursos no deberían sufrir un desbordamiento de enteros
- DOS-4: implementar un manejo sólido de errores/excepciones para servicios

# 7. Información confidencial[](29_Seguridad%20en%20Java.md)

- Los datos confidenciales deben ser legibles solo dentro de un contexto limitado. Los datos en los que se debe confiar no deben estar expuestos a la manipulación. El código privilegiado no debe ser ejecutable a través de las interfaces previstas.
- CONFIDENTIAL-1: Purgar la información confidencial de las excepciones
- CONFIDENTIAL-2: No registrar información altamente sensible
- CONFIDENTIAL-3: considere eliminar la información altamente confidencial de la memoria después de su uso

# 8. Inyección e Inclusión[](29_Seguridad%20en%20Java.md)

Una forma muy común de ataque consiste en hacer que un programa en particular interprete datos elaborados de tal manera que provoque un cambio de control inesperado. Por lo general, pero no siempre, esto implica formatos de texto.

- INJECT -1: Generar validaciones de formatos
- INJECT-2: Evitar SQL dinámico
- INJECT-3: La generación de XML y HTML requiere cuidado
- INJECT-4: Evite cualquier dato no confiable en la línea de comando
- INJECT-5: Restringir la inclusión de XML
- INJECT-6: Cuidado con archivos BMP
- INJECT-7: Deshabilitar la visualización de HTML en los componentes de Swing
- INJECT-8: Tenga cuidado al interpretar el código que no es de confianza
- INJECT-9: Evitar la inyección de valores excepcionales de punto flotante

# 9. Accesibilidad y Extensibilidad[](29_Seguridad%20en%20Java.md)

- EXTEND-1: Limita la accesibilidad de clases, interfaces, métodos y campos
- EXTEND-2: Usar módulos para ocultar paquetes internos
- EXTEND-3: Aislar código no relacionado
- EXTEND-4: Limitar la exposición de las instancias de ClassLoader
- EXTEND-5: Limitar la extensibilidad de clases y métodos
- EXTEND-6: Comprender cómo una superclase puede afectar el comportamiento de la subclase

# 10. Validación de entrada[](29_Seguridad%20en%20Java.md)

Una característica de la cultura de Java es que se utiliza una verificación rigurosa de los parámetros del método para mejorar la solidez. En términos más generales, la validación de entradas externas es una parte importante de la seguridad.

- INPUT-1: Validar entradas
- INPUT-2: Validar la salida de objetos que no son de confianza como entrada
- INPUT-3: Definir contenedores alrededor de métodos nativos

# 11. Mutabilidad[](29_Seguridad%20en%20Java.md)

La mutabilidad, aunque parece inocua, puede causar una sorprendente variedad de problemas de seguridad.

- MUTABLE-1: Preferir inmutabilidad para tipos de valor
- MUTABLE-2: Crear copias de valores de salida mutables
- MUTABLE-3: Cree copias seguras de valores de entrada mutables y subclasificables
- MUTABLE-4: Admite la funcionalidad de copia para una clase mutable
- MUTABLE-5: No confíe en la igualdad de identidad cuando se sobreescriba en objetos de referencia de entrada
- MUTABLE-6: Tratar la entrada de paso a un objeto que no es de confianza como salida
- MUTABLE-7: Tratar la salida de un objeto que no es de confianza como entrada
- MUTABLE-8: Definir métodos de contenedor en torno al estado interno modificable
- MUTABLE-9: Hacer que los campos estáticos públicos sean final
- MUTABLE-10: Asegúrese de que los valores de campo finales estáticos públicos sean constantes
- MUTABLE-11: No exponer estáticos modificables
- MUTABLE-12: No exponer colecciones modificables

# 12. Construcción de objetos[](29_Seguridad%20en%20Java.md)

- OBJECT-1: Evite exponer constructores de clases sensibles
- OBJECT-2: Evitar la construcción no autorizada de clases sensibles
- OBJECT-3: Defensa contra instancias parcialmente inicializadas de clases no finales
- OBJECT-4: Impedir que los constructores llamen a métodos que se pueden sobreescribir
- OBJECT-5: Defensa contra la clonación de clases no finales

# 13. Serialización y deserialización[](29_Seguridad%20en%20Java.md)

Java Serialization proporciona una interfaz para las clases que elude los mecanismos de control de acceso a campos del lenguaje Java. Como resultado, se debe tener cuidado al realizar la serialización y la deserialización. Además, la deserialización de datos que no son de confianza se debe evitar siempre que sea posible y se debe realizar con cuidado cuando no se pueda evitar.

- SERIAL-1: Evite la serialización para clases sensibles a la seguridad
- SERIAL-2: Protege los datos confidenciales durante la serialización
- SERIAL-3: Ver la deserialización igual que la construcción de objetos
- SERIAL-4: Duplicar las comprobaciones relacionadas con la seguridad realizadas en una clase durante la serialización y deserialización
- SERIAL-5: Comprender los permisos de seguridad otorgados a la serialización y deserialización
- SERIAL-6: Filtrar datos seriales no confiables

# 14. Control de acceso[](29_Seguridad%20en%20Java.md)

Aunque Java es en gran medida un lenguaje de capacidad de objetos, se utiliza un mecanismo de control de acceso basado en pilas para proporcionar API más convencionales de forma segura.

- ACCESS-1: Comprender cómo se verifican los permisos
- ACCESS-2: Cuidado con los métodos de devolución de llamada
- ACCESS-3: invocar de forma segura java.security.AccessController.doPrivileged
- ACCESS-4: Saber cómo restringir privilegios a través de doPrivileged
- ACCESS-5: Tenga cuidado al almacenar en caché los resultados de operaciones potencialmente privilegiadas
- ACCESS-6: Comprender cómo transferir contexto
- ACCESS-7: Comprender cómo la construcción de subprocesos transfiere el contexto
- ACCESS-8: Invoque de forma segura las API estándar que omiten las comprobaciones de SecurityManager según el cargador de clases de la persona que llama inmediatamente
- ACCESS-9: Invoque de forma segura las API estándar que realizan tareas utilizando la instancia del cargador de clases de la persona que llama inmediatamente
- ACCESS-10: Tenga en cuenta las API estándar que realizan comprobaciones de acceso al lenguaje Java con la llamada inmediata.
- ACCESS-11: Tenga en cuenta que java.lang.reflect.Method.invoke se ignora para verificar la llamada inmediata
- ACCESS-12: Evite el uso de nombres de métodos sensibles a las llamadas en las interfaces de clases.
- ACCESS-13: Evite devolver los resultados de operaciones privilegiadas
- ACCESS-14: Invoque de forma segura las API estándar que realizan tareas utilizando el módulo de llamada inmediata
- ACCESS-15: Diseñe y use InvocationHandlers de forma conservadora
- ACCESS-16: Limite la accesibilidad del paquete con package.access

# 15. Uso de herramientas para intercambios de archivos y códigos seguros[](29_Seguridad%20en%20Java.md)

## 15.1. Seguridad de códigos y documentos[](29_Seguridad%20en%20Java.md)

Si envía electrónicamente a alguien un documento importante (o documentos), o un subprograma o una aplicación para ejecutar, el destinatario necesita una forma de verificar que el documento o código provino de usted y no fue modificado en tránsito (por ejemplo, por un usuario malintencionado interceptándolo). Las firmas digitales, los certificados y los almacenes de claves ayudan a garantizar la seguridad de los archivos que envía.

## 15.2. Firmas digitales[](29_Seguridad%20en%20Java.md)

La idea básica en el uso de firmas digitales es la siguiente.

1. Usted "firma" el documento o el código usando una de sus claves privadas, que puede generar usando keytool o métodos API de seguridad. Es decir, generas una firma digital para el documento o código, utilizando la herramienta jarsigner o los métodos de la API de seguridad.
2. Envías tu documento firmado a tu destinatario.
3. También proporciona a su destinatario su clave pública. Esta clave pública corresponde a la clave privada que usó originalmente para generar la firma.
4. Su destinatario usa su clave pública para verificar que su documento provino de usted y no se modificó antes de llegar a él / ella.

Un destinatario debe asegurarse de que su clave pública sea auténtica antes de que pueda usarla para verificar que su firma es auténtica. Por lo tanto, normalmente proporcionará un certificado que contenga su clave pública junto con la clave de una autoridad de certificación que pueda garantizar la autenticidad de su clave.

## 15.2. Certificados[](29_Seguridad%20en%20Java.md)

Un certificado contiene:

- Una clave pública.
- La información del "nombre distinguido" de la entidad (persona, empresa, etc.) al que pertenece el certificado. Esta entidad se denomina sujeto del certificado o propietario. La información del nombre distinguido incluye los siguientes atributos (o un subconjunto): el nombre de la entidad, la unidad organizativa, la organización, la ciudad o localidad, el estado o provincia y el código de país.
- Una firma digital. Un certificado está firmado por una entidad, el emisor, para garantizar el hecho de que la clave pública adjunta es la clave pública real de otra entidad, el propietario.
- La información del nombre distinguido del firmante (emisor).

Una forma de que un destinatario verifique si un certificado es válido es verificando su firma digital, utilizando la clave pública de su emisor (firmante). Esa clave puede almacenarse dentro de otro certificado cuya firma también puede verificarse utilizando la clave pública del emisor del siguiente certificado, y esa clave también puede almacenarse en otro certificado más, y así sucesivamente. Puede dejar de verificar cuando llegue a una clave pública en la que ya confía y usarla para verificar la firma en el certificado correspondiente.

## 15.3. Keystore[](29_Seguridad%20en%20Java.md)

Las claves privadas y sus certificados de clave pública asociados se almacenan en bases de datos protegidas con contraseña denominadas almacenes de claves. Un almacén de claves puede contener dos tipos de entradas: las entradas de certificados confiables que se analizaron anteriormente y las entradas de clave/certificado, cada una de las cuales contiene una clave privada y el certificado de clave pública correspondiente. Cada entrada en un almacén de claves se identifica mediante un alias.

La herramienta keytool se puede utilizar para

- Crear claves privadas y sus certificados de clave pública asociados
- Emitir solicitudes de certificado, que se envían a la autoridad de certificación correspondiente
- Importar las respuestas del certificado, obtenidas de la autoridad de certificación con la que se comunicó.
- Importar certificados de clave pública pertenecientes a otras partes como certificados de confianza
- Administrar su almacén de claves

Los métodos API también se pueden utilizar para acceder y modificar un almacén de claves.

# 16. Conclusión[](29_Seguridad%20en%20Java.md)

La plataforma Java proporciona una base sólida para sistemas seguros a través de funciones como la seguridad de la memoria. Sin embargo, la plataforma por sí sola no puede evitar que se introduzcan fallas. Este documento detallo muchas de las trampas comunes. El enfoque más efectivo para minimizar las vulnerabilidades es no tener fallas obvias en lugar de no tener fallas obvias.
