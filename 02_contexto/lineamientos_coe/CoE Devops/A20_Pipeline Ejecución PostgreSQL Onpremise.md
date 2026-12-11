---
title: "Pipeline Ejecución PostgreSQL Onpremise"
module: "CoE Devops"
source_html: "A20.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Ejecución PostgreSQL Onpremise[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

Pipeline para aplicar cambios de Liquibase sobre una base de datos **PostgreSQL en
servidores onpremise**. A diferencia del escenario cloud, la ejecución ocurre en
**agentes fijos onpremise** (no en un Pod de AKS), y las credenciales se resuelven desde la
**bóveda de Jenkins** (no desde Key Vault).

Antes de empezar, revisa [Requisitos y estructura del repositorio](A15_Requisitos%20y%20estructura%20del%20repositorio.md) y
[Registro de credenciales](A16_Registro%20de%20credenciales.md).

## Agentes de ejecución[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

El pipeline corre en los **agentes onpremise** etiquetados como `agent-onpremise`. Jenkins
selecciona automáticamente el que esté disponible entre ellos (balanceo por etiqueta).

Estos agentes ya cuentan con:

- **Liquibase** instalado en `/opt/liquibase`.
- **Driver de PostgreSQL** disponible en la instalación de Liquibase.
- **Java**.

No requieren instalación adicional para PostgreSQL.

## Prerequisito de red: habilitar el firewall[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

Como los agentes onpremise ejecutan Liquibase contra la base de datos del equipo, **cada
equipo debe solicitar la habilitación del firewall** para permitir la conexión desde los
agentes onpremise hacia su base de datos (puerto de PostgreSQL, típicamente 5432).

Sin esta habilitación, el pipeline fallará al intentar conectarse a la base de datos.

## Configuración del repositorio[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

`cfg/liquibase.properties`:

```
```

```
```

| 1 2 3 4 5 6 | liquibase.hub.mode=off changeLogFile=cfg/db.changelog-root.xml username=secret:LIQUIBASE-<EQUIPO>-<APP>-USERNAME password=secret:LIQUIBASE-<EQUIPO>-<APP>-PASSWORD url=secret:LIQUIBASE-<EQUIPO>-<APP>-URL driver=org.postgresql.Driver |
| --- | --- |

La estructura del repositorio y el formato de los scripts `.sql` son **idénticos al
escenario PostgreSQL Azure** (ver [Pipeline PostgreSQL Azure](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)).
La diferencia está en el agente de ejecución y en el origen de las credenciales.

`cfg/devops.properties` — el `type` de los stages selecciona la ejecución onpremise:

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | version=1.0 dev.flow=update,rollback  dev.stages.update.type=liquibase_op dev.stages.rollback.type=liquibase_op cert.stages.update.type=liquibase_op cert.stages.rollback.type=liquibase_op prod.stages.update.type=liquibase_op prod.stages.rollback.type=liquibase_op |
| --- | --- |

**Importante:** el `type` debe ir alineado con el `type` del `deliveryPipeline` del job en
Jenkins. Onpremise usa `LIQUIBASE_OP` (en el job) + `liquibase_op` (en `devops.properties`);
cloud usa `LIQUIBASE` + `liquibase`. Si quedan desalineados, el pipeline corre la
implementación equivocada (en onpremise, típicamente intenta usar Azure Key Vault y falla
con `az: command not found`).

## Credenciales (bóveda de Jenkins)[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

Los secretos referenciados en el `liquibase.properties` se crean como credenciales tipo
**Secret text** en la bóveda de Jenkins, con el mismo nombre. Ver
[Registro de credenciales](A16_Registro%20de%20credenciales.md).

## Flujo del pipeline[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

El pipeline onpremise sigue el mismo flujo que el escenario cloud, incluyendo la validación
automática de scripts:

**Dev / Cert:** `Checkout → Validate SQL → Update → [Promote release (solo cert)]`

**Prod:** `Checkout → Update → Promote production`

El stage **Validate SQL** ejecuta el [Query Safety Validator](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md) sobre
los scripts `.sql` antes de aplicarlos (en dev y cert; se omite en prod). Si el resultado es
`BLOCK`, el pipeline se detiene antes de tocar la base de datos.

## Ejecución del pipeline (Update)[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

El pipeline se declara con tipo `LIQUIBASE_OP` (onpremise) y se genera con Gencli. Los
parámetros por ambiente son los mismos del flujo estándar:

- **Desarrollo**: rama `feature/*` (marcando `FEATURE_BRANCH` e indicando el nombre en
  `FEATURE_BRANCH_NAME`) o `develop` por defecto.
- **Certificación**: rama `develop`, o `hotfix/*` con el parámetro correspondiente.
- **Producción**: rama de release indicada como parámetro.

## Rollback[](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md)

El rollback onpremise se ejecuta desde su job correspondiente (tipo `ROLLBACK_LIQUIBASE_OP`),
por **tag/versión**, de forma análoga al escenario cloud:

- **dev**: parámetro de rama (`BRANCH_NAME`).
- **cert**: rama de release (`RELEASE_NAME`).
- **prod**: etiqueta/versión (`TAG_NAME`).

**Nota:** el soporte de rollback onpremise está en proceso de estabilización. Para reversiones
en este escenario, coordinar con el equipo de Arquitectura Digital (ArqDig) antes de ejecutar.
