---
title: "EFICIENCIA Y USO OPTIMO DE AZURE POSTGRESQL FLEXIBLE SERVER"
module: "Fast Data"
source_html: "08.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# EFICIENCIA Y USO OPTIMO DE AZURE POSTGRESQL FLEXIBLE SERVER[](08_EFICIENCIA%20Y%20USO%20OPTIMO%20DE%20AZURE%20POSTGRESQL%20FLEXIBLE%20SERVER.md)

Fecha: 02-09-2021 17:00

Azure PostgreSQL Flexible Server es un servicio de base de datos totalmente administrado, diseñado para proporcionar un control más granular, una mayor flexibilidad sobre las funciones de administración de bases de datos y las opciones de configuración. En general, el servicio proporciona mayor flexibilidad y personalizaciones de la configuración del servidor en función de los requisitos del usuario. Para más información por favor visitar el sitio oficial de Microsoft pulsando [aquí](https://docs.microsoft.com/es-es/azure/postgresql/flexible-server/overview) 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](08_EFICIENCIA%20Y%20USO%20OPTIMO%20DE%20AZURE%20POSTGRESQL%20FLEXIBLE%20SERVER.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 14/01/2022 | creación del lineamiento | Juan Garcia |

# 2. PROPÓSITO[](08_EFICIENCIA%20Y%20USO%20OPTIMO%20DE%20AZURE%20POSTGRESQL%20FLEXIBLE%20SERVER.md)

El presente documento tiene como propósito identificar escenarios en los cuales se podría implementar Azure PostgreSQL Flexible Server así como su uso optimo.

# 3. CONSIDERACIONES[](08_EFICIENCIA%20Y%20USO%20OPTIMO%20DE%20AZURE%20POSTGRESQL%20FLEXIBLE%20SERVER.md)

Para elegir Azure PostgreSQL Flexible Server se debe considerar lo siguiente:

- Tomar en cuenta que aplica solo para un sistema de administración de bases de datos del tipo relacional (RDBMS) con las siguientes consideraciones:

* Si la base de datos tiene un tamaño mayor o igual que 32 GB, ya que este sistema está diseñado para ambientes de alto volumen.
  * Si la base de datos es netamente transaccional.
  * Si la base de datos es de tipo Single Server y tiene un tamaño actual o proyectado de 32 GB o más. En el sitio oficial de Microsoft podemos ver un cuadro comparativo donde se pueden ver las mejoras de Flexible Server pulsando [aquí](https://docs.microsoft.com/es-es/azure/postgresql/flexible-server/concepts-compare-single-server-flexible-server). A continuación mencionaremos algunas mejoras para considerar migrar de Single a Flexible Server:

```
```

```
```

| 1 2 3 4 5 6 7 | * Trabaja con las versiones 11, 12, 13.   * Sistema operativo subyacente Linux.   * Detener/Iniciar el servidor para ahorro de costos.   * Selección de zona de disponibilidad para la coubicación de aplicaciones.   * Alta disponibilidad con redundancia de zona.   * Compatibilidad de zona de DNS privado.   * Métricas adicionales para el rendimiento. |
| --- | --- |

- Para la creación del recurso en Azure:

* Para un tipo de carga de trabajo de desarrollo seleccionaremos lo siguiente:
      * 1 vcore, 2 GB de RAM y 32 GB de almacenamiento de forma predeterminada.
      * Para zona de disponibilidad, implementar la instancia en varias zonas para alta disponibilidad o redundancia.
      * Versión de PostgreSQL: 13.
      * Accesibilidad de base de datos: acceso público.

* Para un tipo de carga de trabajo regular (producción regular desde aplicaciones de pequeña a mediana escala) seleccionaremos lo siguiente:
      * Utilizar el siguiente nivel de uso general que admite de 2 a 64 núcleos virtuales.
      * Para zona de disponibilidad, se debe implementar la instancia en varias zonas para alta disponibilidad o redundancia.
      * Versión de PostgreSQL: 13.
      * Accesibilidad de base de datos: acceso privado.

* Cuando el tipo de entorno de producción pasa a una escala masiva:
      * Emplear un nivel de computación optimizado para memoria, que permite la misma cantidad de vcores pero proporciona una mayor proporción de memoria a CPU.
      * Para zona de disponibilidad, implementar la instancia en varias zonas para alta disponibilidad o redundancia.
      * Versión de PostgreSQL: 13.
      * Accesibilidad de base de datos: acceso privado.

Muchas características importantes y granulares se pueden ajustar para optimizar los costos. Consulte la calculadora de precios pulsando [aquí](https://azure.microsoft.com/en-us/pricing/details/postgresql/flexible-server/)
