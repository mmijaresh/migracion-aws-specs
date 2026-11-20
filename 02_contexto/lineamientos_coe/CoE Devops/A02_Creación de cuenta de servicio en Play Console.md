---
title: "Creación de cuenta de servicio en Play Console"
module: "CoE Devops"
source_html: "A02.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Creación de cuenta de servicio en Play Console[](A02_Creaci%C3%B3n%20de%20cuenta%20de%20servicio%20en%20Play%20Console.md)

Fecha: 25-11-2022 19:04

El proposito de este documento es guiar en la creación de cuenta de servicio en la consola Google Play para publicar una aplicación Android.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A02_Creaci%C3%B3n%20de%20cuenta%20de%20servicio%20en%20Play%20Console.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|25/11/2022|Versión inicial|Hans Farro|
​

## 1. Propósito[](A02_Creaci%C3%B3n%20de%20cuenta%20de%20servicio%20en%20Play%20Console.md)

El proposito de este documento es guiar en la creación de cuenta de servicio en la consola Google Play para publicar una aplicación Android.

## 2. Requisitos[](A02_Creaci%C3%B3n%20de%20cuenta%20de%20servicio%20en%20Play%20Console.md)

- Cuenta creada en la consola Google Play

## 3. Pasos para crear una cuenta de servicio[](A02_Creaci%C3%B3n%20de%20cuenta%20de%20servicio%20en%20Play%20Console.md)

1. Ir a la console de Google Play ([https://play.google.com/console](https://play.google.com/console)) e iniciar sesion.

![Step 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step1.png)

1. Clic en Acceso a la API.

![Step 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step2.png)

1. Luego en Credenciales nos ubicaremos en Cuentas de servicio, clic en **Aprender a crear cuentas de servicio**.

![Step 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step3.png)

1. Clic en Google Cloud Platform

![Step 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step4.png)

1. Detalles de la cuenta de servicio

![Step 5](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step5.png)

1. Otorgar roles a la cuenta de servicio

![Step 6](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step6.png)

1. Otorgar a usuarios, colocar como usuario a el correo de la cuenta de servicio

![Step 7](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step7.png)

1. Ubicar las claves de la cuenta de servicio y crea una clave nueva.

![Step 8](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step8.png)

1. Elegir JSON y clic en CREAR, luego se nos descargar un archivo JSON el cual guardaremos y utilizaremos para la credencial de Jenkins que permite el despliegue de la aplicacion en tienda.

![Step 9](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step9.png)

Nota: Para la credencial de Jenkins **${team}-serviceaccount-email** es necesario colocar el correo electronico de la cuenta de servicio creada, donde ${team} es el nombre de la mesa.

![Correo electronico cuenta de servicio](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/correoelectronicocuentadeservicio.png)

1. Administracion de permisos de la cuenta de servicio.

![Step 10](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step10.png)

1. Conceder permisos de administrador a la cuenta de servicio.

![Step 11](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step11.png)

1. Enviar la invitacion al correo electronico de la cuenta de servicio

![Step 12](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step12.png)

1. Agregar permisos de la aplicacion.

![Step 13](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step13.png)
