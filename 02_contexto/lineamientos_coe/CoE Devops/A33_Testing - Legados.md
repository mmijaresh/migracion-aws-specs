---
title: "Testing - Legados"
module: "CoE Devops"
source_html: "A33.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Testing - Legados[](A33_Testing%20-%20Legados.md)

Fecha: 03-07-2023 09:21

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/legados.png)

Iniciativa del Equipo de Testing a nivel de aplicaciones de escritorio.

# CONTROL DE VERSIONES DEL DOCUMENTO[](A33_Testing%20-%20Legados.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 30/06/2023 | Versión inicial | Katherine Gamboa |

# Propósito[](A33_Testing%20-%20Legados.md)

En el presente documento se detalla la documentación de los activos de Testing Data Management que a partir de 2023 se viene presentado en comité de transformación.

## **1.Testing Data Management**[](A33_Testing%20-%20Legados.md)

Estrategia para la gestión de data en entornos pre-productivos basada en la automatización Devops. Facilita la creación de un software de calidad simplificando procesos de prueba de manera eficaz y ágil.

**Contexto:**
 Durante el proceso de control de calidad la preparación de data es un habilitador importante actualmente la elaboración de data de prueba se realiza de forma manual lo cual incurre un excedente de jornadas en los proyectos y extensiones en la duración de las pruebas.

Dentro de la estrategia Devops la preparación de data forma parte de la cadena de valor.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/testing-continuo/legacy-test/c1.png)

**Arquitectura:**

Modelo de solución de TDM.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/arqui.png)

.

**Objetivo:**

El objetivo principal de TDM es reducir el costo operativo y la dependencia manual de creación de data.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/objetivo.png)

.

**Objetivo propuesto:**

El objetivo propuesto es la reduccion de tiempo por flujo de negocio(fija,movil y Movistar total).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/objetivo1.png)

.

**Resultados:**

Actualmente se tienen los siguientes resultados:

```
```

```
```

| 1 2 | - Reduccion de tiempo en 75% para generacion  de data. - Disponibilidad del Dato al inicio de las pruebas. |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/objetivo2.png)

.

**Consumo de Capacidad aplicandoTDM-PI14 Proyectos Cascada, Incidencias y DROP:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/capacidad.png)

.

**Consumo de Capacidad aplicandoTDM-PI15-SPRINT4 Proyectos Cascada, Incidencias y DROP:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/capacidad1.png)

.

**LOGROS DE TDM en las mesas PI15:**

```
```

```
```

| 1 | 1. Usabilidad: La usabilidad para los proyectos UCI se evidencia una reducción de esfuerzo 3.9(Disney) y 1.7(Movistar Play) en generar y usar parque de datos ayudando hasta el cierre de los proyectos. |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/logros.png)

.

**Diagrama de costos TDM:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/costos.png)

.

## **2. Scripts UFT - Regresión de Pruebas**[](A33_Testing%20-%20Legados.md)

**Objetivo:**

Disponer de activos de automatización con UFT One para realizar pruebas de regresión (Drop / Catálogos / Incidencias)..

**Futuro Esquema QAN:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/esquemaQAN.png)

.

**Repositorio de Bitbucket:**

1. [telefonica-peru/test-simple-uft](https://bitbucket.org/telefonica-peru/test-simple-uft/src/master/)

**Activos:**

Se tienen 15 scripts en UFT que tienen cobertura de 65 escenarios.

- Cantidad de Escenario por Flujo:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/escenario1.png)

.

- Cantidad de Escenario por Flujo:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/legacy-test/escenario2.png)

.

**Guía de Automatización con UFT:**
1.  [Instalación de UFT](https://telefonicaperu.atlassian.net/wiki/download/attachments/2588672002/Delaware_%20Transferencia%20QA%20Automation%20v1%5B1967%5D.docx?api=v2)
2.  [Matriz-Scripts de UFT](https://telefonicaperu.atlassian.net/wiki/download/attachments/2588672002/Matriz%20-%20SCRIPTS%20DE%20UFT.xlsx?api=v2)
