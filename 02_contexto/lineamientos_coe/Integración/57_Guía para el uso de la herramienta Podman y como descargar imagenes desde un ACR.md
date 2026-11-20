---
title: "Guía para el uso de la herramienta Podman y como descargar imagenes desde un ACR"
module: "Integración"
source_html: "57.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Guía para el uso de la herramienta Podman y como descargar imagenes desde un ACR

## Requisitos[](56_Gu%C3%ADa%20para%20el%20uso%20de%20la%20herramienta%20Podman%20y%20como%20descargar%20imagenes%20desde%20un%20ACR.md)

1. 

Instalar podman desde la ruta:
    [https://podman-desktop.io/downloads](https://podman-desktop.io/downloads)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen1.png)

2. 

Instalar wsl:
    

```
```

```
```

| 1 | wsl --install |
| --- | --- |

3. 

Reiniciar la pc o laptop para tomar los cambios.

4. 

Iniciar podman en cmd:
    

```
```

```
```

| 1 2 | podman init podman start |
| --- | --- |

5. Loguearse correctamente con az login:
    

```
```

```
```

| 1 | az login |
| --- | --- |

### Pasos para descargar la imagen:[](56_Gu%C3%ADa%20para%20el%20uso%20de%20la%20herramienta%20Podman%20y%20como%20descargar%20imagenes%20desde%20un%20ACR.md)

1. 

Seleccionar la suscripción de la cual se obtendrá la imagen. Para el ejemplo se selecciona Audiokeeper:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen2.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen3.png)

2. 

🔍 Tomar los datos de la imagen a descargar (Para el ejemplo se tomara la imagen img-audiokeeper-masivo:v1):

* **Registry**: `acraudiokeeperdev.azurecr.io`

* **Imagen**: `img-audiokeeper-masivo`

* **Tag**: `v1`

3. 

Se debe obtener las credenciales del acr, para ello ejecutar el siguiente comando:
    

```
```

```
```

| 1 | az acr credential show --name acraudiokeeperdev |
| --- | --- |

4. 

Se obtiene un listado similar a:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen4.png)

5. 

Loguearse al acr, según el password obtenido, para ello ejecutar el siguiente comando:
    

```
```

```
```

| 1 | podman login acraudiokeeperdev.azurecr.io -u acraudiokeeperdev -p [aquí debe reemplazar el valor del password, obtenido líneas anteriores, sin las comillas] |
| --- | --- |

6. 

Una vez logueado, realizar un pull de la imagen a descargar:
    

```
```

```
```

| 1 | podman pull acraudiokeeperdev.azurecr.io/img-audiokeeper-masivo:v1 |
| --- | --- |

7. 

Guardar la imagen de manera local:
    

```
```

```
```

| 1 | podman save --output img-audiokeeper.tar acraudiokeeperdev.azurecr.io/img-audiokeeper-masivo:v1 |
| --- | --- |

8. 

Extraer los archivos:
    

```
```

```
```

| 1 | tar -xvf img-audiokeeper.tar |
| --- | --- |

9. 

Buscar en la imagen el app.jar (Si se trata de una aplicación y se quieren verificar algunos archivos como el application.yaml, las clases entre otros)
    

```
```

```
```

| 1 | dir /s app.jar |
| --- | --- |

10. 

Si no arroja ningún resultado, buscar manualmente en las carpetas, tratando de ubicar una ruta application/app.jar:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen5.png)

Para este ejemplo, se ubico en la ruta C:\Users\ldygo\AppData\Local\Temp\d4a15eaf-ab73-4143-aa1f-4c767418272c_aca-audiokeeper.tar.aca-audiokeeper.tar\3a1e0b2c0dd74ee7f2dc6103e545ad1fdbad88ff8a338639d7c6dd1149a5187b.tar\application

11. 

Una vez ubicado el jar, extraerlo y pasarlo a formato zip (Solo cambiar la extensión de jar a zip):

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen6.png)

12. 

Extraer el app.zip y ubicar lo requerido en la carpeta app. Para nuestro ejemplo, se buscaba el application.properties, que se ubico en la ruta ..\application\app\BOOT-INF\classes:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen7.png)

*Cualquier consulta o informacion adicional, no dude en contactarse con el area de AD. Gracias!*
