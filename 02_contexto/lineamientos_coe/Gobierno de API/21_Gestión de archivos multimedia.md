---
title: "Gestión de archivos multimedia"
module: "Gobierno de API"
source_html: "21.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Gestión de archivos multimedia

Para abordar las buenas prácticas para la implementacion de APIs que permitan la carga y descarga de archivos se emplean diferentes Mime-Types.

## Mime Types[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

Un Mime Type (también conocido como Extensiones de correo de Internet multipropósito o tipo MIME) indica la naturaleza y el formato de un documento, archivo o variedad de bytes.

### Composición Request-Multimedia:[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

Form-data: La estrucutura Form-data proporciona una manera fácil de serializar campos de formulario en pares key/value.

Para las APIs multimedia se debe usar estrictamente form-data (key-value) donde el key se refiere al nombre del campo que se requiere enviar y el value hace referencia al valor o tipo de dato del mismo.

Los valores permitidos para value son tipos de datos estándares o primitivos los cuales son soportados por el formato Json (string, integer, entre otros). Para carga de archivos se debe enviar el File bajo estructura form-data key-value, es decir, se debe enviar en nombre el campo identificador (key) y su respectivo archivo correspondiente (JPEG, PNG, etc) como se muestra a continuación en el siguiente test:

![media-file-form-data](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/media-file-form-data.png)

### Mime Types más comúnes para desarrollo de APIs[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

**application/octet-stream**

Valor predeterminado para archivos binarios. Por lo general, será una aplicación o un documento que debe abrirse en una aplicación, como una hoja de cálculo o un procesador de textos.

**text/plain**

Valor predeterminado para los archivos de texto.

**text/html**

Valor predeterminado para los archivos con contenido estándar HTML.

**Image types**

Los archivos cuyo tipo MIME es imagen contienen datos de imagen. El subtipo especifica qué formato de archivo de imagen específico representan los datos.

Los siguientes tipos de imágenes se usan con suficiente frecuencia para que se consideren seguros para su uso en aplicaciones web:

- image/apng: Animated Portable Network Graphics (APNG)
- image/avif : AV1 Image File Format (AVIF)
- image/gif: Graphics Interchange Format (GIF)
- image/jpeg: Joint Photographic Expert Group image (JPEG)
- image/png: Portable Network Graphics (PNG)
- image/svg+xml: Scalable Vector Graphics (SVG)
- image/webp: Web Picture format (WEBP)

## Aplicación[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

Un API puede aceptar y devolver datos en diferentes formatos, siendo los más comunes JSON y XML. Puede utilizar las palabras clave "Consume" y "Produce" para especificar los tipos MIME que contiene el API que será desarrollada. El valor de "Consume" y "Produce" es una matriz de tipos MIME. Los tipos MIME globales se pueden definir en la nivel raíz de una especificación de API y son heredados por todas las operaciones de API. Ejemplo de API usando JSON y XML:

```
```

```
```

| 1 2 3 4 5 6 | consumes:   - application/json   - application/xml produces:   - application/json   - application/xml |
| --- | --- |

Hay que tener en cuenta que "Consume" solo afecta las operaciones con un Request Body como POST, PUT y PATCH. Se ignora para operaciones sin Body como GET. Cuando se usa en el nivel de operación, "Consume" y "Produce" anula (no amplía) las definiciones globales. En el siguiente ejemplo, la operación GET /logo redefine la matriz "Produce" para devolver una imagen:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | paths:   /logo:     get:       summary: Returns the logo image       produces:         - image/png         - image/gif         - image/jpeg       responses:           200:             description: OK             schema:               type: file |
| --- | --- |

Los tipos MIME enumerados en "Consume" y "Produce" deben cumplir con RFC 6838 según OAS (Open API Specification). Por ejemplo, puede usar tipos MIME estándar como:

```
```

```
```

| 1 2 3 4 5 6 7 8 | application/json application/xml application/x-www-form-urlencoded multipart/form-data text/plain; charset=utf-8 text/html application/pdf image/png |
| --- | --- |

Así como tipos MIME específicos del proveedor (indicados por vnd. o mejor conocido como vendors):

```
```

```
```

| 1 2 3 4 5 6 | application/vnd.mycompany.myapp.v2+json application/vnd.ms-excel application/vnd.openstreetmap.data+xml application/vnd.github-issue.text+json application/vnd.github.v3.diff image/vnd.djvu |
| --- | --- |

## Recomendaciones para carga/descarga de archivos[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

**REST API Comúnes**

Para APIs comúnes se estima tener un estandar de capacidad máxima en carga de archivos de 25MB.

**REST API Transaccionales**

Para APIs altamente transaccionales se estima tener un estandar de capacidad máxima en carga de archivos de 2MB, de manera que no sea impactada la latencia de red y cause afectación en el Perfomance de las APIs.

## Seguridad en APIs con archivos adjuntos[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

La importancia de aplicar controles de Seguridad en diferentes puntos de una arquitectura de Servicios radica en la disminución del riesgo que las APIs sean víctimas de un ataque, en este caso, a través de archivos adjuntos maliciosos en los servicios expuestos. Por lo tanto, si el atacante evade algún control, habrá otros detrás que le complicarán el cumplimiento de su objetivo.

La carga de archivos es esencial para la productividad de los usuarios y para muchos servicios y aplicaciones empresariales. Por ejemplo, la carga de archivos es una función importante para los sistemas de administración de contenido, los Portales Web, los sitios de seguros y las aplicaciones de mensajería. A medida que las organizaciones se mudan a espacios de trabajo remotos y distanciados, se vuelve cada vez más crítico implementar medidas para garantizar la seguridad de las cargas de archivos, ya que dejar las cargas de archivos sin restricciones crea un vector de ataque para los ciberataques.

### Riesgos más comúnes para carga de archivos[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

1. 

Ataques a la infraestructura: 

- Sobrescribir un archivo existente: Si se carga un archivo con el mismo nombre y extensión que un archivo existente en el servidor, esto podría sobrescribir el archivo existente. Si el archivo que se sobrescribió es un archivo crítico (por ejemplo, reemplazar el archivo htaccess), el nuevo archivo puede usarse potencialmente para lanzar un ataque del lado del servidor. Esto podría hacer que las APIs se vean afectadas en su funcionamiento, o podría comprometer la configuración de seguridad para permitir que los atacantes carguen archivos maliciosos adicionales y lo exploten para obtener so objetivo.

- Contenido malicioso: Si el archivo cargado contiene un exploit o malware que puede aprovechar una vulnerabilidad en el manejo de archivos del lado del servidor, el archivo podría usarse para obtener el control del servidor, causando graves consecuencias comerciales y daños a la reputación de la Empresa.

2. 

Ataques hacia data sencible de Usuarios: 

- Contenido malicioso: Si el archivo cargado contiene un exploit, malware, script malicioso o macro, el archivo podría usarse para obtener el control de las instancias donde residen de los usuarios infectados.

3. 

Interrupción del servicio: 

- Si se carga un archivo extremadamente grande, esto podría resultar en un alto consumo de recursos de los servidores e interrumpir el servicio para los usuarios.

### Cómo prevenir ataques en la carga de archivos[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

Para evitar ataques en carga de archivos, se recomiendan las siguientes buenas prácticas:

- Solo permitir tipos de archivos específicos: Al limitar la lista de tipos de archivos permitidos, se puede evitar que se carguen ejecutables, scripts y otro contenido potencialmente malicioso a través de las APIs.

- Verificar los tipos de archivos: Además de restringir los tipos de archivos, es importante asegurarse de que ningún archivo se 'enmascare' como tipos de archivos permitidos. Por ejemplo, si un atacante cambiara el nombre de un .exe a .docx, y su solución se basa completamente en la extensión del archivo, pasaría por alto su verificación como un documento de Word que, de hecho, no lo es. Por lo tanto, es importante verificar los tipos de archivos antes de permitir que se carguen a un API.

- Evitar Carga de empaquetado de Archivos: Al delimitar estrictamente los tipos de archivos permitidos en las APIs se debe evitar la carga de empaquetados tales como .zip, .rar, entre otros, que posiblemente tengan amenazas incrustadas con algún script malicioso.

- Autenticar usuarios: Para aumentar la seguridad, es una buena práctica solicitar a los usuarios que se autentiquen antes de cargar un archivo como recurso.

- Establezcer una longitud máxima de nombre y un tamaño máximo de archivo: Asegúrese de establecer una longitud de nombre de archivo máxima (si es posible, restrinja los caracteres permitidos) y un tamaño de archivo para evitar una posible interrupción del servicio.

- Mecanismo de Validación aleatoria en los nombres de los archivos cargados: Al emitirse una carga de archivo en las APIs se puede alterar el nombre de los mismos añadiendo un identificador único, como por ejemplo un ID o UUID para que los atacantes no puedan intentar acceder al archivo con el nombre original con el cual hicieron la carga.

- Almacenar los archivos cargados fuera de la carpeta raíz del Directorio destino: El directorio en el que se cargan los archivos debe estar fuera del directorio público del API para que los atacantes no puedan ejecutar el archivo a través de la URL de la ruta asignada.

- Usar mensajes de error simples: Cuando muestre errores de carga de archivos, no incluya rutas de directorio, ajustes de configuración de servidor u otra información que los atacantes podrían usar para obtener acceso más interno en las APIs.

### Extensiones maliciosas de archivos más comúnes[](21_Gesti%C3%B3n%20de%20archivos%20multimedia.md)

Cualquier archivo ejecutable con extensiones tales como: .exe, .bat, .vbs, .cab, .scr, .ps1, .js, .sh

En la Capa donde residen los servicios una sola medida de seguridad es insuficiente. Si queremos minimizar los riesgos de que las APIs sean víctima de algún tipo de ciberataque, es necesario implementar controles en diferentes capas de la infraestructura, incluido los componentes de Software tales como Aplicaciones, Servicios Web, entre otros. De esta manera, se puede lograr contener los intentos de infección a través de archivos adjuntos maliciosos enviados a través de las APIs.
