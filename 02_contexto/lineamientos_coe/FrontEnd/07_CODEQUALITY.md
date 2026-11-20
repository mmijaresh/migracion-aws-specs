---
title: "CODEQUALITY"
module: "FrontEnd"
source_html: "07.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# CODEQUALITY[](07_CODEQUALITY.md)

Fecha: 03-12-2024 14:19

En el presente documento se describirá la metricas que la aplicaión del SonarQube valida para un proyecto de calidad.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](07_CODEQUALITY.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 05/10/2024 | Documentación inicial | Fabio Colan |
| 1.1 | 03/12/2024 | Actualización de métricas | Fabio Colan |

## 2. Propósito[](07_CODEQUALITY.md)

En el presente documento se describirá la configuración que se requiere para pasar por el stage de CodeQuality durante el despliegue de la aplicación y metricas que necesitan medir para conocer si nuestro proyecto esta desarrollado utilizando las mejores practicas y evitar caer en Deuda Técnica

## 3. Objetivo[](07_CODEQUALITY.md)

Poner el práctica las métricas desarrolladas en los ambientes de desarrollo y certificación para medir la calidad de código que tiene nuestro proyecto. Cuáles son los módulos, componentes y pages mas afectados para tomar decisiones correctivas y estratégicas y asi entregar a producción un producto de calidad.

## 4. Configuración[](07_CODEQUALITY.md)

Abrir el archivo **cfg/devops.properties** y configurar lo siguiente solo para el ambiente de desarrollo y certificación:

**PASO 1**

Añadir el paso de **codequality**:

```
```

```
```

| 1 | codequality=true |
| --- | --- |

**PASO 2**

Desplegar el proyecto frontend en jenkis en el ambiente de desarrollo o certificación y validar que el paso de **codequality** paso correctamente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/codequality/Jenkins.png)

## 5. Metricas de SonarQube[](07_CODEQUALITY.md)

Las metricas principales que la aplición del Sonarqube va a medir y que la aplicación debe superar es:

| Metricas | New Code | Overall Code |
| --- | --- | --- |
| Coverage | 100% | 90% |
| Critical Issues | 30 | 120 |
| Blocker Issues | 0 | 0 |
| Vulnerabilidades | 0 | 0 |
| Bug | 100 | 150 |
| Code Smells | 100 | 500 |
| Security Rating | A | A |
| Duplicated Blocks | 30 | 50 |
| Cyclomatic Complexity | 0 | 2000 |
| Cognitive Complexity | 0 | 2000 |
