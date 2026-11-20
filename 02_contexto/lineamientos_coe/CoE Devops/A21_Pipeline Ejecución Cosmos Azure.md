---
title: "Pipeline Ejecución Cosmos Azure"
module: "CoE Devops"
source_html: "A21.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Ejecución Cosmos Azure[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

Pipeline para aplicar cambios de Liquibase sobre **Azure Cosmos DB con API NoSQL (Core/SQL)**.
La ejecución ocurre en un **Pod efímero en AKS** (Kubernetes), usando la imagen del agente
que incluye la extensión de Cosmos.

Antes de empezar, revisa [Requisitos y estructura del repositorio](A15_Requisitos%20y%20estructura%20del%20repositorio.md) y
[Registro de credenciales](A16_Registro%20de%20credenciales.md).

## Cómo funciona[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

Cosmos DB NoSQL usa la extensión `liquibase-cosmosdb`, incluida en la imagen del agente
(`agente-liquibase:1.3.1+`, basada en Liquibase 4.31.1). El changelog se escribe en **JSON**
y describe operaciones sobre contenedores y documentos (no tablas SQL).

## Configuración del repositorio[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

`cfg/liquibase.properties`:

```
```

```
```

| 1 2 3 4 5 6 | liquibase.hub.mode=off changeLogFile=src/scripts/$VERSION/1_mi_cambio.json username=secret:LIQUIBASE-COSMOS-USERNAME password=secret:LIQUIBASE-COSMOS-PASSWORD url=secret:LIQUIBASE-COSMOS-URL logLevel=info |
| --- | --- |

- **Sin `driver`**: la extensión se auto-detecta por el prefijo `cosmosdb://` de la URL.
- La autenticación viaja completa dentro de la URL. Formato del secreto `LIQUIBASE-COSMOS-URL`
  (una sola línea):

```
```

```
```

| 1 | cosmosdb://{"accountEndpoint":"https://<cuenta>.documents.azure.com:443/","accountKey":"<key>","databaseName":"<db>","connectionMode":"gateway"} |
| --- | --- |

- `username`/`password` no los usa la extensión, pero el pipeline valida que existan: se
  almacenan valores de relleno en el Key Vault.

## Reglas obligatorias para Cosmos NoSQL[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

Estas reglas son críticas; incumplirlas provoca errores de ejecución (`ClassCastException`):

1. **Liquibase 4.31.1** (imagen `agente-liquibase:1.3.1+`). Versiones anteriores de la
   extensión son incompatibles con el core.
2. **El `changeLogFile` debe apuntar DIRECTO al archivo JSON de changesets.** No usar
   `include`/`includeAll` anidados: el parser genérico rompe la selección del executor NoSQL.
3. **El changelog NO puede ser `.sql`.** Debe ser JSON (o XML NoSQL). Un `.sql` lo interpreta
   el executor relacional, que no aplica a Cosmos.
4. **No declarar `driver`**: se activa por el prefijo `cosmosdb://` de la URL.
5. **Cosmos y Mongo no conviven**: la imagen incluye solo `liquibase-cosmosdb`. No agregar
   `liquibase-mongodb` (ambas colisionan en el classpath).

## Contenido del changelog (JSON)[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

Los changesets se escriben en JSON, en `src/scripts/<version>/`. Operaciones soportadas:

- `createContainer` / `deleteContainer`
- `createItem` / `updateEachItem` / `deleteEachItem`
- Cada `changeSet` puede incluir su bloque `rollback`.

Ejemplo:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 | {   "databaseChangeLog": [     {       "changeSet": {         "id": "ejemplo-001-create",         "author": "autor",         "changes": [           {             "createContainer": {               "containerId": "MiContainer",               "skipExisting": true,               "containerProperties": "{ \"partitionKey\": { \"paths\": [\"/miClave\"], \"kind\": \"Hash\" } }"             }           }         ],         "rollback": [           { "deleteContainer": { "containerId": "MiContainer", "skipMissing": true } }         ]       }     }   ] } |
| --- | --- |

**Nota sobre `updateEachItem`:** reemplaza (MERGE) el campo indicado, NO hace *append* como
el `$push` de mongosh. Si se necesita agregar elementos a un array existente, hay que
modelar el update en consecuencia.

## Validación por Agente IA[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

Los changelogs de Cosmos son JSON, por lo que **no pasan por el
[Query Safety Validator](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)** (que solo analiza `.sql`). Su revisión
queda a cargo del PR.

## Ejecución y Rollback[](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)

La ejecución (Update) y el Rollback siguen el mismo esquema que el escenario cloud de
PostgreSQL. El rollback es por tag/versión y ejecuta los bloques `rollback` de cada changeset
en orden inverso.
