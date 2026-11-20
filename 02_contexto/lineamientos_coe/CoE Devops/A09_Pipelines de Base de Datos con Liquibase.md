---
title: "Pipelines de Base de Datos con Liquibase"
module: "CoE Devops"
source_html: "A09.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipelines de Base de Datos con Liquibase[](A14_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)

Este lineamiento describe la arquitectura, los requisitos y el uso de los pipelines de
gestión de cambios de base de datos con **Liquibase** dentro del flujo CI/CD de Genesis.

## ¿Qué es Liquibase?[](A14_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)

Liquibase es una herramienta de control de versiones para bases de datos. Permite versionar
los cambios de esquema/datos como *changesets*, aplicarlos de forma ordenada y reversible, y
llevar un histórico de lo ejecutado en una tabla/colección de control (`DATABASECHANGELOG`).
Integrado en Jenkins, garantiza que los cambios de base de datos sigan el mismo flujo
controlado que el resto del CI/CD.

## Motores y entornos soportados[](A14_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)

Los pipelines soportan tres escenarios. Cada uno tiene su propia página de uso:

| Escenario | Motor | Dónde se ejecuta | Página |
| --- | --- | --- | --- |
| **PostgreSQL Azure (cloud)** | PostgreSQL relacional | Pod en AKS (Kubernetes) | Pipeline PostgreSQL Azure |
| **PostgreSQL Onpremise** | PostgreSQL relacional | Agentes onpremise (slaves fijos) | Pipeline PostgreSQL Onpremise |
| **Cosmos DB (Azure)** | Cosmos DB NoSQL (API Core/SQL) | Pod en AKS (Kubernetes) | Pipeline Cosmos Azure |

Adicionalmente existe el pipeline de [MongoDB](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md).

## Arquitectura general[](A14_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)

El flujo es común a todos los escenarios; solo cambian el motor, el agente de ejecución y
el origen de las credenciales:

```
```

```
```

| 1 2 3 | Repositorio de BD          Pipeline Jenkins        Validación scripts SQL      Agente de           Base de (Bitbucket)          ──▶   (Gencli)          ──▶   (Agente IA, solo .sql) ──▶  ejecución     ──▶   datos                                                                                (AKS / slaves) |
| --- | --- |

1. **Repositorio de BD**: cada equipo tiene un repo con la estructura del arquetipo
   (`cfg/`, `src/scripts/<version>/`). Ver [Estructura del repositorio](A15_Requisitos%20y%20estructura%20del%20repositorio.md).
2. **Pipeline Jenkins**: se genera con Gencli. Orquesta los stages Checkout, Validación,
   Update y Promoción.
3. **Validación de scripts (Agente IA)**: los scripts `.sql` pasan por el
   [Query Safety Validator](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md) antes de aplicarse. Los changelogs
   NoSQL (Cosmos, en JSON) no pasan por esta validación.
4. **Agente de ejecución**: define dónde corre Liquibase. En cloud es un Pod efímero en AKS;
   en onpremise son agentes fijos (slaves). El motor y sus drivers viven en ese agente.
5. **Base de datos**: PostgreSQL (relacional) o Cosmos DB (NoSQL) según el escenario.

## Cómo elegir el escenario[](A14_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)

- Si la base de datos está en **Azure PostgreSQL** → [PostgreSQL Azure](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md).
- Si la base de datos es **PostgreSQL en servidores onpremise** → [PostgreSQL Onpremise](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md).
- Si la base de datos es **Cosmos DB con API NoSQL** → [Cosmos Azure](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md).

## Antes de empezar[](A14_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)

Revisa los [Requisitos y estructura del repositorio](A15_Requisitos%20y%20estructura%20del%20repositorio.md), que aplican a todos
los escenarios.
