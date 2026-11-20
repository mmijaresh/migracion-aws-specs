---
title: "Encabezado nivel 1"
module: "Gobierno de API"
source_html: "07.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

Markdown es una herramienta de conversión de texto a HTML, permite escribir utilizando un formato de texto plano fácil de leer y escribir. La sintaxis que se utiliza es la siguiente:

## Encabezado[](07_Encabezado%20nivel%201.md)

Para crear títulos o encabezados dentro del documento se utiliza el signo numérico (#) delante de una palabra o frase, el número de signos numéricos que se utilice equivale al nivel del encabezado.

# 

## 

### 

#### 

##### 

###### 

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `# Encabezado nivel 1` | `<h1>Encabezado nivel 1</h1>` | Encabezado nivel 1 |
| `## Encabezado nivel 2` | `<h2>Encabezado nivel 2</h2>` | Encabezado nivel 2 |
| `### Encabezado nivel 3` | `<h3>Encabezado nivel 1</h3>` | Encabezado nivel 3 |
| `#### Encabezado nivel 4` | `<h4>Encabezado nivel 4</h4>` | Encabezado nivel 4 |
| `##### Encabezado nivel 5` | `<h5>Encabezado nivel 5</h5>` | Encabezado nivel 5 |
| `###### Encabezado nivel 6` | `<h6>Encabezado nivel 6</h6>` | Encabezado nivel 6 |

Es recomendable separar con espacio en blanco las palabras u oraciones después de los signos numéricos que se utilicen, así como tener espacios en blanco antes y después de los encabezados a utilizar. Por ejemplo:

```
```

```
```

| 1 2 3 4 5 | Lorem ipsum  # Encabezado 1  Lorem ipsum |
| --- | --- |

## Párrafo[](07_Encabezado%20nivel%201.md)

Para crear párrafos se debe de utilizar una línea en blanco para separar una o varias líneas de texto.

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `Lorem ipsum dolor sit amet, consectetur adipiscing elit.  Donec sagittis felis ac dolor ornare, eget dictum elit commodo.  Aliquam erat volutpat.` | `<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>  <p>Donec sagittis felis ac dolor ornare, eget dictum elit commodo.</p>  <p>Aliquam erat volutpat.</p>` | Lorem ipsum dolor sit amet, consectetur adipiscing elit.Donec sagittis felis ac dolor ornare, eget dictum elit commodo.Aliquam erat volutpat. |

A no ser que el párrafo esté en una lista, no se debe sangrar con espacios o tabulaciones. Este es un ejemplo de lo que no se debe de hacer.

```
```

```
```

| 1 2 3 4 5 | Lorem ipsum dolor sit amet, consectetur adipiscing elit.  Donec sagittis felis ac dolor ornare, eget dictum elit commodo.      Aliquam erat volutpat. |
| --- | --- |

## Cursiva[](07_Encabezado%20nivel%201.md)

Para crear textos en cursiva se puede añadir un asterisco antes y después de una palabra o frase.

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `Lorem ipsum dolor sit amet, *consectetur adipiscing elit*.` | `Lorem ipsum dolor sit amet, <em>consectetur adipiscing elit</em>.` | Lorem ipsum dolor sit amet, *consectetur adipiscing elit.* |

## Negrita[](07_Encabezado%20nivel%201.md)

Para crear textos en negrita se puede añadir doble asterisco antes y después de una palabra o frase.

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `Lorem ipsum dolor sit amet, **consectetur adipiscing elit**.` | `Lorem ipsum dolor sit amet, <strong>consectetur adipiscing elit</strong>.` | Lorem ipsum dolor sit amet, **consectetur adipiscing elit.** |

## Citas[](07_Encabezado%20nivel%201.md)

Para crear citas se utiliza el signo mayor (>) delante del párrafo.

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `> Lorem ipsum dolor sit amet.` | <blockquote><p>Lorem ipsum dolor sit amet.</p></blockquote>. | Lorem ipsum dolor sit amet. |

Así mismo se pueden trabajar diferentes elementos dentro de las citas, tales como encabezados, listas, tablas, cursiva, negrita, entre otros.

## Listas[](07_Encabezado%20nivel%201.md)

Para organizar elementos se tiene los siguientes tipos de listas:

### Desordenada[](07_Encabezado%20nivel%201.md)

Se crear una lista desordenada se pueden utilizar guiones (-), asteristicos (*) o signo positivo (+) para crear la lista. Es importante utilizar el mismo delimitador para la lista.

- 
- 
- 
- 
  - 

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `           - Primer elemento            - Segundo elemento            - Tercer elemento            - Cuarto elemento              - Primer sub-elemento         ` | `           <ul>              <li>Primer elemento</li>              <li>Segundo elemento</li>              <li>Tercer elemento</li>               <li>Cuarto elemento               <ul>                    <li>Primer elemento</li>                </ul>             </li>           </ul>         ` | Primer elemento           Segundo elemento           Tercer elemento           Cuarto elemento                            Primer sub-elemento |

### Ordenada[](07_Encabezado%20nivel%201.md)

Para crear una lista ordenada se debe de utilizar números seguidos de puntos. No es necesario que los números estén en orden numérico, pero la lista debe empezar por el número uno.

1. 
2. 
3. 
4. 
  1. 

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `           1. Primer elemento            2. Segundo elemento            3. Tercer elemento            4. Cuarto elemento                1. Primer sub-elemento         ` | `           <ol>              <li>Primer elemento</li>              <li>Segundo elemento</li>              <li>Tercer elemento</li>              <li>Cuarto elemento               <ol>                    <li>Primer elemento</li>                </ol>             </li>           </ol>         ` | Primer elemento           Segundo elemento           Tercer elemento           Cuarto elemento                            Primer sub-elemento |

En ambos casos de necesitar crear listas anidadas se debe de utilizar **identación**.

## Hipervínculo[](07_Encabezado%20nivel%201.md)

Para crear un hipervínculo o enlace se debe de encerrar el texto del enlace entre paréntesis y luego siga inmediatamente con la URL entre paréntesis.

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `Este vínculo te redirigira a [Google](https://google.com).` | `<p>Este vínculo te redirigira a <a href="https://google.com">Google</a></p>.` | Este vínculo te redirigira a Google. |

## Imágenes[](07_Encabezado%20nivel%201.md)

Para añadir una imagen se debe de añadir un signo de exclamación (!), seguido de un texto alternativo entre paréntesis, y la ruta o URL del activo de imagen entre paréntesis.

![imagen](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/markdown-logo.png)

| Markdown | HTML | Resultado |
| --- | --- | --- |
| `![Markdown Logo](./images/markdown-logo.png)` | `<img src="./images/markdown-logo.png">` |  |

## Tablas[](07_Encabezado%20nivel%201.md)

Para crear tablas se utilizan pipes (|) para delimitar las columnas y filas:

```
```

```
```

| 1 2 3 4 | \| Campo \| Requerido \| Descripción \| \|:---:\|:---:\|---\| \| name \| No \| Nombre del cliente \| \| email \| No \| Correo electrónico del cliente \| |
| --- | --- |

- La primera fila hace referencia al encabezado
- La segunda fila indica el tipo de orientación que se utilizará utilizando dos puntos (:). La alineación es la siguiente:
    - Dos puntos solo en el lado izquierdo (`|:---|`) orientación a la izquierda
    - Dos puntos solo en el lado derecho (`|---:|`) orientación a la derecha
    - Dos puntos en el lado izquierdo y derecho (`|:---:|`) orientación al centro
- Las siguientes filas están relacionadas a los valores.

En HTML se plasmaría de la siguiente manera:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 | <table>   <thead>     <tr>       <th>Campo</th>       <th>Requerido</th>       <th>Descripción</th>     </tr>   </thead>   <tbody>     <tr>       <td>name</td>       <td>No</td>       <td>Nombre del cliente</td>     </tr>     <tr>       <td>email</td>       <td>No</td>       <td>Correo electrónico del cliente</td>     </tr>   </tbody> </table> |
| --- | --- |

Y el resultado final sería el siguiente:

| Campo | Requerido | Descripción |
| --- | --- | --- |
| name | No | Nombre del cliente |
| email | No | Correo electrónico del cliente |

Existen casos en donde la tabla a utilizar es compleja por lo que se debe de utilizar etiquetas HTML propias para generar la tabla, por ejemplo.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 | <table>   <thead>     <tr>     <th colspan="5"><strong>API</strong></th>       <th colspan="2"><strong>BACKEND</strong></th>     </tr>   </thead>   <tbody>     <tr>       <td rowspan="2">exceptionId</td>       <td rowspan="2">exceptionText</td>       <td rowspan="2">moreInfo</td>       <td rowspan="2">userMessage</td>       <td rowspan="2">ResponseHTTP</td>       <td colspan="2">Backend X</td>     </tr>     <tr>       <td>Código de error</td>       <td>Mensaje de error</td>     </tr>     <tr>       <td rowspan="2">SVC0001</td>       <td rowspan="2">"Generic Client Error: %1" %1 - additional info</td>       <td rowspan="2">API Generic wildcard fault response</td>       <td rowspan="2">Generic Client Error</td>       <td rowspan="2">400 BAD REQUEST</td>       <td>1: Error 1</td>       <td>Error 1.</td>     </tr>     <tr>       <td>2: Error 2</td>       <td>Error 2.</td>     </tr>     <tr>       <td>SVR1000</td>       <td>"Generic Server Error: %1" %1 - Details</td>       <td>There was a problem in the Service Providers network that prevented to carry out the request</td>       <td>Generic Server Fault</td>       <td>500 INTERNAL SERVER ERROR</td>       <td>3: Error 3</td>       <td>Error 3..</td>     </tr>   </tbody> </table> |
| --- | --- |

El resultado de la tabla es el siguiente:

| **API** | **BACKEND** |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| exceptionId | exceptionText | moreInfo | userMessage | ResponseHTTP | SMS |  |
| Código de error | Mensaje de error |  |  |  |  |  |
| SVC0001 | "Generic Client Error: %1" %1 - additional info | API Generic wildcard fault response | Generic Client Error | 400 BAD REQUEST | 1: Error 1 | Error 1. |
| 2: Error 2 | Error 2. |  |  |  |  |  |
| SVR1000 | "Generic Server Error: %1" %1 - Details | There was a problem in the Service Providers network that prevented to carry out the request | Generic Server Fault | 500 INTERNAL SERVER ERROR | 3: Error 3 | Error 3.  Problema con el servidor. |

Las etiquetas que se utilizan para generar tablas con formato HTML son:

| Etiqueta | Descripción |
| --- | --- |
| table | Se utiliza para indicar que se generará una tabla |
| thead | Sección del encabezado de la tabla |
| tbody | Sección del cuerpo de la tabla |
| tr | Se utiliza para definir filas dentro de la etiqueta `thead` y `tbody` |
| th | Se utiliza para definir filas dentro de la etiqueta `tr` en la sección del encabezado |
| td | Se utiliza para definir filas dentro de la etiqueta `tr` en la sección del cuerpo |
| br | Se utiliza para realizar saltos de línea |
| strong | Se utiliza para generar textos en negrita |

Adicionalmente se utilizan atributos que permiten unificar filas o columnas, la etiqueta donde se añaden es `td`.

| Atributo | Descripción |
| --- | --- |
| rowspan | Se utiliza para agrupar filas |
| colspan | Se utiliza para agrupar columnas |

En caso que se necesiten añadir espacios en blanco dentro de un texto se debe de utilizar ` ` para que la pagina HTML lo considere, de lo contrario no se visualizarán.
