---
title: "GRABADOR DE AUDIO"
module: "FrontEnd"
source_html: "17.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# GRABADOR DE AUDIO[](17_GRABADOR%20DE%20AUDIO.md)

En el presente documento se describe el funcionamiento de la solución para grabar audio.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](17_GRABADOR%20DE%20AUDIO.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/10/2020 | PoC Grabador de audio | Joan Peramas |
| 1.1 | 01/10/2021 | Actualización de repositorio de descarga | Fabio Colan |
| 1.2 | 24/02/2022 | Agregando variables para la conexion al Blog Storage | Fabio Colan |
| 1.3 | 18/07/2022 | Renombrar audio | Fabio Colan |
| 1.4 | 21/10/2022 | Eventos del gabador hacia el socket | Fabio Colan |

## 2. DESCARGA Y EJECUCIÓN[](17_GRABADOR%20DE%20AUDIO.md)

Descargar la aplicación, se encuentra en un archivo zip, en el siguiente enlace.

[https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/Edw-pxsiY3VFpS4v006IrdQBWYxNmS6YTHQwVDYd-qRBoA?e=6LHNVI](https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/Edw-pxsiY3VFpS4v006IrdQBWYxNmS6YTHQwVDYd-qRBoA?e=6LHNVI)

Una vez descargado el archivo zip, al descomprimir, la carpeta tendrá una estructura igual a la de la imagen inferior, donde encontrarán el ejecutable:

**tdp-audio_recorder.exe**

El cual iniciará la aplicación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-1.PNG)

## 3. USO DE LA APLICACIÓN[](17_GRABADOR%20DE%20AUDIO.md)

El activo tiene 3 botones los cuales ejecutan las siguientes acciones:

- **Iniciar grabación**: Inicia la grabación del audio
- **Detener grabación**: Detiene la grabación del audio y alista el audio para el proceso.
- **Procesar y guardar audio**: Procesa el audio en el formato definido en el archivo **config.yml**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-2.PNG)

También la aplicación guardará este audio procesado dentro de la carpeta **/media** la cual se creará en la raíz de la aplicación y usted puede hacer uso de este audio para reproducirlo en cualquier otro reproductor de audio mp3.

Si en el archivo **config.yml** esta definido la propiedad **azureConnectionString** y **azureContainerName** el audio guardado en la carpeta **/media** se subira el audio al Blog Sotorage.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-3.PNG)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-4.PNG)

## 4. COMUNICACIÓN VIA SOCKET[](17_GRABADOR%20DE%20AUDIO.md)

La aplicación de escritorio se puede suscribir a un canal de comunicación vía socket para escuchar y emitir eventos, para de esta manera poder disparar las acciones de la aplicación como **iniciar grabación, detener grabación y procesar y guardar audio** de manera remota por ejemplo desde una web app u otro cliente suscrito al socket.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-5.PNG)

### 4.1 Configuración[](17_GRABADOR%20DE%20AUDIO.md)

Para lo cual se debe crear un archivo llamado **config.yml** en la raíz de la aplicación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-6.PNG)

Dentro del cual se debe agregar las siguientes variables de configuración en el formato **yalm** :

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-7.PNG)

**userId**: Identificador del usuario que utiliza la aplicación de escritorio, por ejemplo puede ser el correo de la persona u otro identificador, debe ser el mismo que el de la aplicación conectada al socket. 

**socket**: URL del socket, a la cual se suscribirá la aplicación de escritorio.

**azureConnectionString**: Cadena de conexión String del blog storage. 

**azureContainerName**: Nombre de la contenedor donde se almacenaran los audios.

**formatAudio**: Extensión del audio, mp3,  wav,...

**nameAudio**: Nombre del audio.

**lengthName**: Parametro para definir la longitud del nombre que se le agregara despues del nombre del audio.

**start**: Inicio del correlativo para el nombre.

### 4.2 Eventos[](17_GRABADOR%20DE%20AUDIO.md)

Los eventos que escucha la aplicación desde el socket son:

**start**: Este evento dispara la acción de **iniciar la grabación**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-btn-start.jpg)

**stop**: Este evento dispara la acción de **detener la grabación**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-btn-stop.jpg)

**proccess**: Este evento dispara la acción de **procesar y guardar audio**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-btn-process-save.jpg)

Los eventos que emite la aplicación al socket atravez del escucha **"response"** son:

**open**: Evento que se dispara cuando se abre la aplicación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-open.jpg)

**start**: Evento que se dispara cuando se inicia la grabación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-start.jpg)

**stop**: Evento que se dispara cuando se detiene la grabación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-stop.jpg)

**save**: Evento que se dispara cuando se guarda la grabación en la carpeta **/media**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-save.jpg)

**size**: Evento que se dispara luego de guardar la grabación en la carpeta **/media**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-size.jpg)

**upload**: Evento que se dispara cuando se sube la el audio al Blog Sotorage en la carpeda **/azureContainerName** definida en el archivo **config.yml**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-upload.jpg)

**error**: Evento que se dispara cuando sucede un error en la aplicación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-error.jpg)

**close**: Evento que se dispara cuando se cierra la aplicación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-event-close.jpg)

## 5. COMUNICACIÓN DESDE UNA WEB APP[](17_GRABADOR%20DE%20AUDIO.md)

Desde una WEB APP podemos enviar eventos a través del socket hacía la aplicación de escritorio, como se vio en el punto 3, la aplicación de escritorio escucha los eventos: **start**, **stop** y **process**.

Lo primero que debemos hacer es suscribirnos al socket desde nuestra web app para poder iniciar la comunicación.

Si nuestra WEB APP esta echa en angular podemos usar **ngx-socket-io**, el cual debemos instalar en nuestro proyecto a través de npm, y quedaría así nuestro **package.json**:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-11.PNG)

Luego configuramos el archivo **app.module.ts**, en el cual definimos la URL y el puerto del socket, que deberá ser el mismo que usamos en la configuración de la aplicación de escritorio (punto 3).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-12.PNG)

Con esto ya tendríamos configurado el socket en nuestra WEB APP, ahora solo quedaría comunicarnos con nuestro grabador de audio a través del socket usando los eventos que escucha el grabador de audio.

Por ejemplo, dentro de nuestra web app tendríamos acciones que ejecutarían métodos como los siguientes:

**Iniciar grabación**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-13.PNG)

**Detener grabación**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-14.PNG)

**Procesar y guardar audio**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-15.PNG)

**Recibir respuesta del grabador**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/audio-record/img-16.PNG)

## 6. Socket local[](17_GRABADOR%20DE%20AUDIO.md)

Para comunicar la WEB con el Grabador de audio es necesario ejecutar el socket local, este se ejecutara en el puerto 3000 para ello descargar la aplicación en el siguiente link

[https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/ET0BGcUEnIlEnYiEVO0kcWABWkUVhaZJ2UUYYY3qwGy-jQ?e=gLat4g](https://telefonicacorp-my.sharepoint.com/:u:/g/personal/fabio_colan_telefonica_com/ET0BGcUEnIlEnYiEVO0kcWABWkUVhaZJ2UUYYY3qwGy-jQ?e=gLat4g)
