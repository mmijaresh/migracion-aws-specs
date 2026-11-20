---
title: "Generación de Credenciales Artifactory"
module: "Integración"
source_html: "16.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Generación de Credenciales Artifactory[](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)

# 1. Configuración NPM (.npmrc)[](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)

Para poder instalar y descargar cualquier dependencias o librerias, primero es necesario realizar configuraciones en el archivo en el archivo .npmrc, en este paso se muestra como generar el token necesario para realizar la conexion, para configurar el archivo .npmrc se debe visualizar en los pasos **3 para Windows** o **4 para Linux**

1. 

En el Artifactory (Jfrog) debemos buscar el repositorio que necesitamos tener acceso, lo seleccionaremos y en la parte superior derecha haremos click en "**Set me up**":
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_repo_artifactory_node.png)

2. 

Al hacer click en "**Set me up**" debemos asegurarnos que el repositorio sea el que elegimos e introducimos nuestra contraseña de usuario, hacemos click en insert.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_config_npmrc_node.png)

  

3. 

Al hacer click en Insert, bajamos un poco mas en la configuración y en la sección de "**Using basic authentication**" podemos visualizar el token en *_auth* que necesitaremos para configurar en los pasos posteriores.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/download_settings_node.png)

# 2. Configuración Maven (settings.xml)[](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)

Esta configuración aplica para todos los nuevos equipos que trabajarán bajo los arquetipos basados en maven, para obtener el settings.xml.

1. 

En el Artifactory (Jfrog) debemos buscar el repositorio que necesitamos tener acceso, lo seleccionaremos y en la parte superior derecha haremos click en "**Set me up**":
 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_repo_artifactory.png)

2. 

Al hacer click en "**Set me up**" debemos asegurarnos que el repositorio sea el que elegimos, introducimos nuestra contraseña de usuario, hacemos click en insert y luego hacemos click en Generate Settings, esto generará de manera automática el token para configurar en el archivo .npmrc

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_config_npmrc.png)

  

3. 

Al generar los settings hacemos click en el boton de "**Download Snippet**" para descargar el archivo de settings.xml en el cual ya estara configurado con el usuario y la contraseña encriptada para poder acceder al artifactory.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/download_settings.png)

4. 

Archivo settings.xml al descargar el snippet:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/settings_xml.png)

# 3. Windows[](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)

1. 

Ubicar la carpeta de usuario del ordenador:
  cd %userprofile%

2. 

Crear el archivo ".npmrc":
  .-".npmrc"

3. 

Modificar archivo ".npmrc":
  notepad ".npmrc"

4. 

Agregar el siguiente valor y guardar los cambios en el archivo. El contenido se obtiene de Artifactory (**Set me up**); son las credenciales de acceso al repositorio NPM:

```
```

```
```

| 1 2 3 4 5 | @itp:registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/ //artifactory.genesiswebapps.net/artifactory/api/npm/{mesa}-npm-dev/:_auth="{token}" always-auth=true email=team.email@domain.com registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/ |
| --- | --- |

- Recordar que las variables "{token}", "{mesa}" y "{[team-email@domain.com](mailto:team-email@domain.com)}" debe ser reemplazada por el valor proporcionado a la mesa para acceder a Artifactory.
- El scope del CLI es **`@itp`**. Si el snippet de Artifactory o un `.npmrc` anterior trae `@tdp:registry=...`, cámbialo a `@itp:registry=...`. Sin ese cambio, `npm install -g @itp/itp-cli` no encuentra el paquete.

# 4. Linux[](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)

1. 

Ubicar la carpeta de usuario del ordenador:

  cd ~

2. 

Crear el archivo ".npmrc":

  touch ".npmrc"

3. 

Modificar archivo ".npmrc":

  vim .npmrc

4. 

Agregar el siguiente valor en el archivo. El contenido se obtiene de Artifactory (**Set me up**); son las credenciales de acceso al repositorio NPM:

```
```

```
```

| 1 2 3 4 5 | @itp:registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/ //artifactory.genesiswebapps.net/artifactory/api/npm/{mesa}-npm-dev/:_auth="{token}" always-auth=true email=team.email@domain.com registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/ |
| --- | --- |

- Recordar que las variables "{token}", "{mesa}" y "{[team-email@domain.com](mailto:team-email@domain.com)}" debe ser reemplazada por el valor proporcionado a la mesa para acceder a Artifactory.
- El scope del CLI es **`@itp`**. Si el snippet de Artifactory o un `.npmrc` anterior trae `@tdp:registry=...`, cámbialo a `@itp:registry=...`. Sin ese cambio, `npm install -g @itp/itp-cli` no encuentra el paquete.

1. Guardar el archivo presionando la tecla ESC y escribiendo ":wq".
