---
title: "New Relic License Key"
module: "Plataforma"
source_html: "63.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# New Relic License Key

El siguiente documento tiene como propósito guiar al lector en la configuración de los ms que se desplegarian usando HELM y que usan NEW RELIC LICENSE KEY (obetendio de KeyVault), donde los ENV en el deployment son los definidos por DITO.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](63_New%20Relic%20License%20Key.md)

​

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 09/01/2023 | Versión inicial | Joseph San Román |
| ​ |  |  |  |

##### **Motivo y alcance**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_1.png)

##### **Repositorios afectados**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_2.png)

##### **Shared-libraries**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_3.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_4.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_5.png)

##### **Java-microsrvice-Helm-chart**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_6.png)

##### **Values-helm**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_7.png)

##### **Diferencias entre Dockerfile usando como ahora vs New Relic Agent (Java 8)**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_8.png)

##### **Dockerfile con New relic Agent (Java 11)**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_9.png)

##### **Deployment creada con Helm chart despliegue los pods con estos ENV (ejemplo)**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_10.png)

##### **Nueva HU para despliegues de MS con new relic**[](63_New%20Relic%20License%20Key.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/new-relic-license-key/Screenshot_11.png)
