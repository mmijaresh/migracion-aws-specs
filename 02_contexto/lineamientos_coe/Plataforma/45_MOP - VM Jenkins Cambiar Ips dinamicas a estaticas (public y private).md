---
title: "MOP - VM Jenkins / Cambiar Ips dinamicas a estaticas (public y private)"
module: "Plataforma"
source_html: "45.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# MOP - VM Jenkins / Cambiar Ips dinamicas a estaticas (public y private)

El siguiente documento tiene como propósito demostrar la configuración del cambio de IPs (publicas/privadas) de dinámicas a estáticas. Está dirigido a todo personal TI que necesite implementar cambiar los parámetros de red TCP/IP.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](45_MOP%20-%20VM%20Jenkins%20Cambiar%20Ips%20dinamicas%20a%20estaticas%20%28public%20y%20private%29.md)

​

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 19/11/2022 | Versión inicial | Joseph San Román |
| ​ |  |  |  |

##### **Prerequisitos**[](45_MOP%20-%20VM%20Jenkins%20Cambiar%20Ips%20dinamicas%20a%20estaticas%20%28public%20y%20private%29.md)

**a.    login y password de la VM para ingresar por ssh (usar putty, mabaexterm como apps de acceso o cualquiera que prefiera).**

**b.    az cli ( ultima version)**

**c.    Que la VM tenga configurado la opcion de Backup y exista al menos un backup/snapshot de la vm por los ultimos 7 dias.**

**d.    El backup de la VM deberá ser puesto en STOP el día de la ejecución de esta MOP.**

**e.    No es necesario reiniciar la VM, las IPs no cambiaran.**

##### **Notas:**[](45_MOP%20-%20VM%20Jenkins%20Cambiar%20Ips%20dinamicas%20a%20estaticas%20%28public%20y%20private%29.md)

**-  Tiempo Necesario para el trabajo: 1 hora aprox.**

**-  No habrá interrupción de Servicio.**

##### **Procedimiento de la configuración**[](45_MOP%20-%20VM%20Jenkins%20Cambiar%20Ips%20dinamicas%20a%20estaticas%20%28public%20y%20private%29.md)

**1.    Usando el Portal de Azure se verifica las actuales IPs de la VM (VM-genesis-devops-prod).**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-17-02.png)

**2.    Se ingresa al objeto de la IP publica y escoger Configuration.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-48-05.png)

**3.    Cambiar a Static y grabar.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-26-15.png)

**4.    Si la IP Privada también se requiere que sea estática entonces, ir al NIC de la VM.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-27-37.png)

**5.    Luego en IP Confiurations como se muestran en las figuras abajo.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-28-14.png)

**6.    Hacer click en “ipconfig1” que es la IP Privada (es Dynamic por ahora)**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-28-30.png)

**7.    Cambiar la IP de Dynamic a Static y hacer Save.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/jenkins/change-dynamic-ip-public-private/2022-11-1909-29-08.png)

**8.    Fin del Procedimiento. Ahora haremos las validaciones para verificar si los containers siguen funcionando (no es necesario reiniciar nada). **
