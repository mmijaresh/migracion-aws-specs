---
title: "Actualización Dependencias Framework"
module: "CoE Devops"
source_html: "A29.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Actualización Dependencias Framework[](A29_Actualizaci%C3%B3n%20Dependencias%20Framework.md)

Fecha: 16-04-2024 14:09

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-upd-dependencies/dependencias.png)

En el presente documento se detalla las actualizaciones de las dependencias de los frameworks web y mobile

# CONTROL DE VERSIONES DEL DOCUMENTO[](A29_Actualizaci%C3%B3n%20Dependencias%20Framework.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 16/04/2024 | Versión inicial | Katherine Gamboa |
| 1.1 | 11/07/2024 | Modificación del soporte de Java | Katherine Gamboa |

# 1. Actualización dependencias Web:[](A29_Actualizaci%C3%B3n%20Dependencias%20Framework.md)

- Actualización de Selenium a la versión 4.18.1
- Actualización de Cucumber a la versión 7.16.0
- Actualización de Spring Boot a la versión 3.2.4
- Actualización de log4j a la versión 2.23.1
- Actualización de lombok a la versión 1.18.32
- Actualización de Rest assured a la versión 5.4.0
- Actualización de Extentreports a la versión 1.14.0
- Actualización de Apache POI 5.2.5
- Actualización de Apache Maven a la versión 3.13.0
- Actualización de Maven a la versión 3.2.5
- Actualización de Maven Cucumber a la versión 5.8.1

# 2. Actualización dependencias Mobile:[](A29_Actualizaci%C3%B3n%20Dependencias%20Framework.md)

- Actualización de Appium a la versión 9.2.2
- Actualización de Cucumber a la versión 7.16.0
- Actualización de Spring Boot a la versión 3.2.4
- Actualización de Spring Framework a la versión 6.1.5
- Actualización de lombok a la versión 1.18.32
- Actualización de Rest assured a la versión 5.4.0
- Actualización de Extentreports a la versión 1.14.0
- Actualización de Apache POI 5.2.5
- Actualización de Apache Maven a la versión 3.13.0
- Actualización de Maven a la versión 3.2.5
- Actualización de Maven Cucumber a la versión 5.8.1
- Actualización de Apache Maven Source plugin a la versión 3.3.1
- Actualización de Apache Maven Java doc plugin a la versión 3.6.3
- Actualización de Postgresql a la versión 42.7.3

# 3. Soporte de Java 11 en los framework:[](A29_Actualizaci%C3%B3n%20Dependencias%20Framework.md)

Los frameworks web y mobile que actualmente usan la versión de Java 11, pasarán a migrar a Java 17, la cual solo estará disponible el soporte hasta el 15 de noviembre. A partir del 18 de noviembre se iniciará con el uso de Java 17 en los frameworks.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/testing-continuo/fr-upd-dependencies/soporte_java.jpg)
