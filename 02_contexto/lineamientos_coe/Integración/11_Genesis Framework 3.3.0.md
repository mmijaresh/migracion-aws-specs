---
title: "Genesis Framework 3.3.0"
module: "Integración"
source_html: "11.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Genesis Framework 3.3.0[](11_Genesis%20Framework%203.3.0.md)

| Fecha | Descripción |
| --- | --- |
| 06/02/2025 | Documento inicial. |
| 03/09/2026 | Aclaración de compatibilidad para proyectos que utilizan MongoDB. |
| 10/09/2026 | Normalización del baseline, dependencias y referencias. |

## 1. Objetivo[](11_Genesis%20Framework%203.3.0.md)

Documentar el baseline, cambios funcionales y consideraciones de adopción de Genesis 3.3.0. Los POM y artefactos publicados constituyen la fuente autoritativa de coordenadas y versiones.

## 2. Baseline[](11_Genesis%20Framework%203.3.0.md)

| Componente | Versión documentada |
| --- | --- |
| Java | 21 |
| Maven | 3.9.9 |
| Spring Boot | 3.3.12 |
| Genesis BOM | 3.3.0 |

El acceso a Maven requiere un `settings.xml` autorizado para el repositorio corporativo. Los proyectos que utilicen MongoDB deben validar la versión soportada por su arquetipo y drivers. La referencia vigente establece MongoDB 4.2 o superior para esos proyectos debido a la compatibilidad de la librería actualizada con Java 21; no constituye un requisito para servicios que no utilizan MongoDB.

## 3. Cambios principales[](11_Genesis%20Framework%203.3.0.md)

- retiro de `genesis-spring-openapi-starter`, alineado con el enfoque API First en el que la especificación se define antes de construir el microservicio;
- eliminación de anotaciones OpenAPI de los códigos de `GenesisException`;
- evolución del módulo de auditoría hacia `genesis-audit`, sujeta a las coordenadas del BOM publicado;
- retiro de dependencias sin uso o administradas desde otras capas;
- incorporación documentada de `beanio` 2.1.0 y `squiggly-filter-jackson` 1.3.18;
- integración con el catálogo de errores mediante gRPC;
- alineamiento con Java 21 y Spring Boot 3.3.12.

El detalle de dependencias directas, transitivas y plugins se mantiene en [Actualización de dependencias Genesis 3.3.0](45_Actualizacion%20de%20dependencias%20multiframework%20Genesis%203.3.0.md). Si una tabla documental contradice al POM publicado, prevalece el POM y debe corregirse la documentación.

## 4. Dependencias retiradas[](11_Genesis%20Framework%203.3.0.md)

La revisión de 3.3.0 registra el retiro o cambio de gestión de dependencias asociadas a Swagger/OpenAPI, Retrofit/OkHttp, Jackson, SOAP, Resilience4j, Reactor, validación, utilidades y pruebas.

“Retirada del framework” puede significar que la dependencia dejó de declararse directamente, pasó a ser transitiva o quedó bajo el BOM. Los consumidores deben comparar su árbol de dependencias antes de eliminar una declaración utilizada por su código.

## 5. Correcciones y seguridad[](11_Genesis%20Framework%203.3.0.md)

No se registraron correcciones funcionales específicas en la ficha original. La actualización de librerías y reducción de superficie de dependencias forman parte del trabajo de mantenimiento, pero no deben describirse como ausencia absoluta de vulnerabilidades.

Toda afirmación de seguridad debe incluir:

- artefactos y transitivas analizados;
- herramienta y base de vulnerabilidades;
- fecha del análisis;
- severidad aceptada y excepciones;
- SBOM o evidencia reproducible.

## 6. Catálogo de errores[](11_Genesis%20Framework%203.3.0.md)

Genesis 3.3.0 mantiene la integración documentada desde 3.2.0 mediante el error starter y un servicio gRPC desplegado en AKS.

- [Habilitación del catálogo de errores](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)
- [Operación y gobierno del catálogo de errores](43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md)

La guía histórica basada en Genesis 1.4.1 no describe este contrato gRPC y no debe utilizarse para implementar pruebas de 3.3.0.

## 7. Adopción[](11_Genesis%20Framework%203.3.0.md)

La actualización de un consumidor debe realizarse mediante la [guía de migración 3.3.0](44_Migraci%C3%B3n%20al%20multiframework%20Genesis%203.3.0.md). Como mínimo se requiere:

1. registrar versión actual y objetivo;
2. generar o identificar el arquetipo 3.3.0;
3. comparar cambios de estructura y configuración;
4. actualizar dependencias de forma controlada;
5. compilar y ejecutar pruebas;
6. analizar vulnerabilidades y secretos;
7. validar Config Server, catálogo e integraciones aplicables;
8. desplegar con plan de rollback.

## 8. Beneficios esperados[](11_Genesis%20Framework%203.3.0.md)

- baseline actualizado para Java y Spring Boot;
- menor superficie de dependencias no utilizadas;
- gestión centralizada mediante BOM;
- integración gRPC con el catálogo de errores;
- arquetipos y módulos con compatibilidad definida.

Los beneficios deben validarse en cada consumidor mediante build, pruebas, imagen, métricas y comportamiento operativo.

## 9. Datos pendientes de verificación[](11_Genesis%20Framework%203.3.0.md)

- coordenada definitiva del módulo de auditoría en el BOM publicado;
- duplicados o versiones divergentes en las tablas de dependencias;
- matriz completa de compatibilidad por arquetipo;
- SBOM y resultado canónico del análisis de seguridad;
- política de soporte y fecha de retiro de 3.3.0.
