---
title: "Implementación de Functions App integrados con NewRelic"
module: "Integración"
source_html: "39.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Implementación de Functions App integrados con NewRelic[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

New Relic proporciona a los clientes información sobre el rendimiento de su infraestructura, recursos en la nube, contenedores y aplicaciones mediante la incorporación de datos de telemetría en un solo lugar y la entrega de datos procesables a los clientes en tiempo real.

# 1. Lineamientos para establecer Integración[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

Se requiere la adopción de New Relic en Functions como herramienta de observabilidad de rendimiento y monitoreo de los recursos utilizados en la implementación de componentes Backend.

## 1.1. Function App TDP-CLI[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

Dentro del arquetipo de Function App generado por el TDP-CLI se deben incluir ciertas dependencias y modificaciones en el código fuente del template creado para integrar el Function con New Relic.

## 1.2. Inclusión nuevas dependencias en archivo de configuración pom.xml (maven) para New Relic:[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | <dependency>         <groupId>com.newrelic.agent.java</groupId>         <artifactId>newrelic-agent</artifactId>         <version>8.6.0</version>         <scope>compile</scope>     </dependency>      <dependency>         <groupId>com.newrelic.agent.java</groupId>         <artifactId>newrelic-api</artifactId>         <version>8.6.0</version>         <scope>compile</scope>     </dependency> |
| --- | --- |

## 1.3. Importación de paquetes:[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

Se debe importar paquete “com.newrelic.api.agent.Trace” en la cabecera de la clase Function Principal.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/int-newrelic-functionapp/Import_Packages.jpg)

## 1.3. Inclusión etiqueta @Trace en Clase Function Principal:[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

Se debe incluir Anotación @Trace en el método Principal de la clase Function.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/int-newrelic-functionapp/TraceTag_NewRelic.jpg)

# 2. URL Proyecto Base Function Repositorio Bitbucket.[](39_Implementaci%C3%B3n%20de%20Functions%20App%20integrados%20con%20NewRelic.md)

Para mayor detalle sobre la información especificada consultar la siguiente dirección del repositorio Base de Function asociado al proyecto "afn-genesis-javabase".

[URL Proyecto Base Bitbucket branch "new-relic-integration"](https://bitbucket.org/integratelperu/afn-genesis-javabase/src/new-relic-integration/)
