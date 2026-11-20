---
title: "Lineamiento Ejecución con Parámetro"
module: "CoE Devops"
source_html: "A32.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento Ejecución con Parámetro[](A32_Lineamiento%20Ejecuci%C3%B3n%20con%20Par%C3%A1metro.md)

Fecha: 30-01-2024 11:26

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/build.jpg)

En el presente documento se detalla los lineamientos actuales para el uso de la ejecución con parámetros.

# CONTROL DE VERSIONES DEL DOCUMENTO[](A32_Lineamiento%20Ejecuci%C3%B3n%20con%20Par%C3%A1metro.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 30/01/2024 | Versión inicial | Katherine Gamboa |
| 1.1 | 11/03/2024 | Mejoras de ejecución con diferentes operadores | Katherine Gamboa |

**Puntos a considerar para el uso del campo Build With Parameters**
1. En el archivo devops.properties, se debe eliminar la línea **-Dcucumber.filter.tags="tag"**, ya que al mandar el tag a ejecutar no será necesario mantenerlo.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/linea.jpeg)

1. Se debe eliminar la siguiente línea:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/tag.jpg)

1. Para el uso de operadores se están considerando **OR** y **NOT**:
Se debe colocar de las siguientes formas:

**OR**

- **@TEC-1121 or @Regresion**

**NOT** Para esta expresión utilizamos el operador de negación ***(~)***

- **~@TEC-1121 or @Regresion**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/punto3_tag.jpg)

4.En caso de no enviar ningún tag, la ejecución se va realizar por defecto de todos los casos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/mensaje_tag.jpg)

1. Al ejecutar los tag en jenkins, se debe validar mediante el Escenario de prueba y el reporte:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/reporte_tag.jpg)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/guideline-exec-param/reporte_jenkins.jpg)
