---
title: "Registro de credenciales"
module: "CoE Devops"
source_html: "A11.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Registro de credenciales[](A16_Registro%20de%20credenciales.md)

Las credenciales de conexión a la base de datos nunca se escriben en texto plano en el
repositorio. En `cfg/liquibase.properties` se referencian con el prefijo `secret:` y el
pipeline las resuelve en tiempo de ejecución. El **origen** del secreto depende del
escenario.

## Nomenclatura común[](A16_Registro%20de%20credenciales.md)

En todos los escenarios se usa la misma nomenclatura de nombres:

```
```

```
```

| 1 2 3 | LIQUIBASE-<EQUIPO>-<APP>-USERNAME LIQUIBASE-<EQUIPO>-<APP>-PASSWORD LIQUIBASE-<EQUIPO>-<APP>-URL |
| --- | --- |

Y en el `liquibase.properties`:

```
```

```
```

| 1 2 3 | username=secret:LIQUIBASE-<EQUIPO>-<APP>-USERNAME password=secret:LIQUIBASE-<EQUIPO>-<APP>-PASSWORD url=secret:LIQUIBASE-<EQUIPO>-<APP>-URL |
| --- | --- |

## Cloud (Azure Key Vault)[](A16_Registro%20de%20credenciales.md)

Para los pipelines cloud (PostgreSQL Azure y Cosmos), los secretos se almacenan en el
**Azure Key Vault del equipo** (`KV-<equipo>-<ambiente>`). El pipeline los resuelve con
`az keyvault secret show`.

- `USERNAME`, `PASSWORD`, `URL` se crean como **secretos** en el Key Vault.
- Para Cosmos, la autenticación viaja completa dentro de la URL (ver
  [Pipeline Cosmos Azure](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md)); `username`/`password` pueden ser
  valores de relleno, pero deben existir.

## Onpremise (bóveda de Jenkins)[](A16_Registro%20de%20credenciales.md)

Para el pipeline onpremise, los secretos se almacenan en la **bóveda de credenciales de
Jenkins** (Jenkins Credentials Store), no en Key Vault. Se mantiene la **misma nomenclatura**
que en cloud, pero cada nombre es el **ID de una credencial en Jenkins**.

Se crean como credenciales tipo **Secret text**, una por cada valor:

| Tipo | ID de la credencial | Contenido |
| --- | --- | --- |
| Secret text | `LIQUIBASE-<EQUIPO>-<APP>-USERNAME` | Usuario de la BD |
| Secret text | `LIQUIBASE-<EQUIPO>-<APP>-PASSWORD` | Contraseña de la BD |
| Secret text | `LIQUIBASE-<EQUIPO>-<APP>-URL` | Cadena de conexión JDBC (`jdbc:postgresql://host:puerto/bd`) |

El equipo crea estas credenciales en la bóveda de Jenkins con un ID exactamente igual al
nombre referenciado en su `liquibase.properties`. El pipeline las lee con `withCredentials`.

De esta forma **cloud y onpremise usan el mismo formato** en el `liquibase.properties`.
Lo único que cambia es dónde vive el secreto: Key Vault (cloud) o bóveda de Jenkins
(onpremise).
