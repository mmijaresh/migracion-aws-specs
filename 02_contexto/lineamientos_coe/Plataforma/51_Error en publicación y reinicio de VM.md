---
title: "Error en publicación y reinicio de VM"
module: "Plataforma"
source_html: "51.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Error en publicación y reinicio de VM

## CONTROL DE VERSIONES DEL DOCUMENTO[](51_Error%20en%20publicaci%C3%B3n%20y%20reinicio%20de%20VM.md)

|  |  |
| --- | --- |
| Autor | Carmen Gonzales |
| Version | 1.0 |
| Fecha | 21/01/2025 |

## Solución error en publicación Backstage[](51_Error%20en%20publicaci%C3%B3n%20y%20reinicio%20de%20VM.md)

Descripcion: Cambio de nombre de la carpeta Security a Security-TI y creación de la carpeta Security-Corp.

## Pasos[](51_Error%20en%20publicaci%C3%B3n%20y%20reinicio%20de%20VM.md)

1. Se ingresa al portal Azure

2. Se busca la máquina virtual: **LNXVMBKSTG00**

3. Se ingresa a la máquina virtual: **LNXVMBKSTG00**

- Usuario VM: **bkstguser**

- Password VM: ********** (Solicitar la contraseña al administrador/el area encargada)

4. En caso de necesitar reiniciar la máquina virtual, es necesario reiniciar el Docker que es donde corre la aplicación.

5. Se abre la consola de la máquina virtual (O bastión con el usuario y password)

## Comandos:[](51_Error%20en%20publicaci%C3%B3n%20y%20reinicio%20de%20VM.md)

Primero se verifica si el contenedor está en ejecución:

```
```

```
```

| 1 | docker ps |
| --- | --- |

Si no se encuentra ningún Docker en ejecución, se verifica el listado total:

```
```

```
```

| 1 | docker ps \-a |
| --- | --- |

Obteniéndose asi el ID del docker (Docker activos e inactivos):

```
```

```
```

| 1 2 3 4 5 6 | [stdout] CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES  d53dc3bd0f5b acrgenesis.azurecr.io/tecnologia/genesis/backstage:1\.0\.0\-SNAPSHOT "docker\-entrypoint.s…" 12 days ago Exited (255\) 22 minutes ago 0\.0\.0\.0:7007\-\>7007/tcp, :::7007\-\>7007/tcp backstage\-n5HMv5  \[stderr] |
| --- | --- |

Para iniciar el docker:

```
```

```
```

| 1 | docker start d53dc3bd0f5b |
| --- | --- |

Se verifica nuevamente si está activo:

```
```

```
```

| 1 | docker ps |
| --- | --- |

![Imagen 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/backstage/manage-incidents-errors/error-publish-access-vm/image_1.png)

**IMPORTANTE:** Los proyectos guidelines, iam y resources se encuentran en otra ruta.

1.Para el incidente verificamos la ruta en la cual se encuentran los guidelines.

## Comandos:[](51_Error%20en%20publicaci%C3%B3n%20y%20reinicio%20de%20VM.md)

2.Verificar el listado de archivos:

```
```

```
```

| 1 | ls \-la /mnt/common/backstage\-guidelines |
| --- | --- |

3.Se logra verificar una carpeta temporal que no debería estar ahí

![Imagen 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/backstage/manage-incidents-errors/error-publish-access-vm/image_2.png)

4.Se verifica lo que hay dentro de la carpeta *security-corp@tmp*

```
```

```
```

| 1 | ls \-la /mnt/common/backstage\-guidelines/security\-corp@tmp |
| --- | --- |

5.Para verificar el contenido de catalog-info.yml (que es el archivo índice del publicado backstage), se ejecuta el siguiente comando:

```
```

```
```

| 1 | cat /mnt/common/backstage\-guidelines/catalog\-info.yaml \\| grep security |
| --- | --- |

![Imagen 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/backstage/manage-incidents-errors/error-publish-access-vm/image_3.png)

6.Con esto se verifico que el contenido de catalog-info.yaml era correcto y se procede a eliminar la carpeta security-corp@tmp

```
```

```
```

| 1 | rm \-rf /mnt/common/backstage\-guidelines/security\-corp@tmp |
| --- | --- |

7.Nuevamente se reinicia el docker:

```
```

```
```

| 1 | docker restart backstage\-n5HMv5 |
| --- | --- |

8.y se verifican los cambios en el publicado.

![Imagen 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/backstage/manage-incidents-errors/error-publish-access-vm/image_4.png)
