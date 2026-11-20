---
title: "Migración al multiframework Genesis 3.3.0"
module: "Integración"
source_html: "44.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Migración al multiframework Genesis 3.3.0[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

## 1. Objetivo[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

Migrar un microservicio consumidor desde Genesis 3.1.0 o 3.2.0 hacia 3.3.0 mediante una comparación controlada con el arquetipo objetivo, sin sobrescribir indiscriminadamente código, configuración ni archivos DevOps.

## 2. Prerrequisitos[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

- Java 21 y Maven 3.9.9 disponibles para el proyecto objetivo;
- `settings.xml` autorizado para resolver artefactos Genesis;
- versión aprobada de TDP CLI y arquetipo 3.3.0 identificados;
- rama protegida y estrategia de pull request definidas;
- build y pruebas de la versión actual en estado exitoso;
- inventario de Config Server, catálogo de errores e integraciones;
- plan de rollback y ventana de cambio.

La versión 1.2.0 de TDP CLI es una referencia histórica asociada a esta migración. La versión efectiva debe obtenerse del inventario aprobado. No instalar `@latest` sin validar qué artefacto representa.

## 3. Preparación[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

1. registrar commit, versión Genesis, Java, Maven e imagen base actuales;
2. crear una rama de migración desde una base actualizada;
3. conservar evidencia del build y las pruebas antes del cambio;
4. generar un proyecto de referencia en un directorio separado;
5. registrar la versión del CLI y el tag o commit del arquetipo.

Instalar la versión autorizada de TDP CLI:

```
```

```
```

| 1 | npm install --global @tdp/tdp-cli@<version-aprobada> |
| --- | --- |

Validar la instalación:

```
```

```
```

| 1 2 | tdp npm list --global --depth=0 |
| --- | --- |

No publicar `.npmrc`, tokens ni salida que muestre configuración autenticada.

## 4. Generación del proyecto de referencia[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

1. ejecutar el comando de microservicio disponible en TDP CLI;
2. seleccionar la arquitectura equivalente al consumidor, por ejemplo MVC o WebFlux;
3. seleccionar Genesis como organización o aplicación cuando corresponda;
4. utilizar un nombre temporal que no colisione con recursos existentes;
5. confirmar en el POM generado Genesis 3.3.0 y su baseline;
6. compilar el proyecto de referencia antes de utilizarlo para la comparación.

El proyecto generado es una referencia estructural. No debe copiarse completo sobre el repositorio existente.

## 5. Comparación y merge controlado[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

Comparar por categorías:

| Categoría | Revisión |
| --- | --- |
| POM | Parent, BOM, módulos, plugins, repositorios y dependencias retiradas. |
| Código | Cambios de paquetes, APIs, anotaciones y tipos incompatibles. |
| Configuración | Propiedades renombradas, defaults, Config Server y catálogo. |
| DevOps | Dockerfile, `devops.properties`, análisis y pipeline. |
| Pruebas | Configuración de contexto, mocks y dependencias de test. |
| Documentación | README, versión, ejecución local y rollback. |

Aplicar únicamente cambios comprendidos y revisados. No reemplazar archivos de negocio, configuración por ambiente ni secretos.

Antes de preparar el commit:

```
```

```
```

| 1 2 3 | git status --short git diff --stat git diff |
| --- | --- |

Agregar archivos explícitos después de revisar el diff:

```
```

```
```

| 1 2 3 | git add pom.xml Dockerfile README.md git status --short git diff --cached |
| --- | --- |

La lista es ilustrativa; se deben agregar solo los archivos modificados y aprobados. Evitar `git add .` en una migración de framework porque puede incluir artefactos locales, credenciales o cambios no relacionados.

## 6. Validaciones técnicas[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

Ejecutar como mínimo:

```
```

```
```

| 1 | mvn --batch-mode clean verify |
| --- | --- |

Además se debe validar:

- árbol de dependencias y ausencia de versiones duplicadas;
- compatibilidad con Java 21 y Spring Boot 3.3.12;
- carga de contexto para los perfiles utilizados;
- pruebas unitarias e integración;
- análisis de vulnerabilidades, licencias y secretos;
- construcción y arranque de la imagen;
- probes y endpoints operativos;
- configuración de Config Server y Key Vault;
- `GenesisException` y catálogo gRPC cuando estén habilitados;
- auditoría, headers, WebClient, SOAP, persistencia y tokens aplicables.

Un resultado exitoso de compilación no acredita por sí solo compatibilidad funcional u operativa.

## 7. Catálogo de errores[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

Los consumidores que utilicen `genesis-spring-error-starter` deben revisar:

- disponibilidad del catálogo en el ambiente;
- endpoint, timeouts, keep-alive, retry y balanceo externalizados;
- versión compatible del contrato gRPC;
- mocks para pruebas sin dependencia de red;
- comportamiento ante código inexistente, timeout e indisponibilidad.

Consultar [Habilitación del catálogo de errores](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md) y [Operación y gobierno](43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md).

La implementación histórica de Genesis 1.4.1 no debe reutilizarse como referencia de clases o mocks para 3.3.0.

## 8. Pull request y despliegue[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

El pull request debe incluir:

- versión origen y destino;
- versión de TDP CLI y arquetipo de referencia;
- resumen del diff y decisiones de merge;
- dependencias agregadas, retiradas o reemplazadas;
- evidencias de build, pruebas y seguridad;
- cambios de configuración e infraestructura;
- plan de despliegue y rollback.

Después de las aprobaciones, desplegar progresivamente según el proceso de cambio. Validar salud, logs, métricas, catálogo, configuración y pruebas funcionales antes de promover al siguiente ambiente.

## 9. Rollback[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

El rollback debe restaurar conjuntamente:

- POM y versión Genesis anterior;
- propiedades compatibles;
- imagen y configuración del despliegue anterior;
- versión de Config Server o CFG requerida;
- cualquier cambio coordinado de contrato.

No eliminar artefactos o imágenes de la versión anterior mientras exista una ventana de recuperación activa.

## 10. Criterios de cierre[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

- pull request aprobado y trazable;
- build y pruebas exitosos;
- análisis de seguridad revisado;
- configuración sin secretos y validada por ambiente;
- despliegue estable con observabilidad;
- catálogo e integraciones aplicables verificados;
- inventario y documentación actualizados;
- rollback probado o técnicamente viable.

## 11. Referencias[](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md)

- [Genesis Framework 3.3.0](11_Genesis%20Framework%203.3.0.md)
- [Arquitectura del framework Genesis](05_Arquitectura%20del%20framework%20Genesis.md)
- [Actualización de dependencias Genesis 3.3.0](45_Actualizacion%20de%20dependencias%20multiframework%20Genesis%203.3.0.md)
- [TDP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md)
