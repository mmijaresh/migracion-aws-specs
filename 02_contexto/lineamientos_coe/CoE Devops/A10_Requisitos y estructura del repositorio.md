---
title: "Requisitos y estructura del repositorio"
module: "CoE Devops"
source_html: "A10.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Requisitos y estructura del repositorio[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

Aplica a todos los escenarios (PostgreSQL Azure, PostgreSQL Onpremise y Cosmos DB).

## Prerequisitos generales[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

- Acceso a **Bitbucket** para la actualización de fuentes.
- Acceso a **Jenkins**.
- Tener instalado el **TDP CLI** (para generar el arquetipo y los pipelines vía Gencli).
- Repositorio de base de datos creado con la nomenclatura estándar (ver abajo).
- Credenciales de conexión registradas según el escenario:
    - **Cloud**: secretos en el **Azure Key Vault** del equipo. Ver [Registro de credenciales](A16_Registro%20de%20credenciales.md).
    - **Onpremise**: credenciales en la **bóveda de Jenkins**. Ver [Registro de credenciales](A16_Registro%20de%20credenciales.md).

## Prerequisitos adicionales por escenario[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

- **PostgreSQL Azure**: base de datos PostgreSQL en Azure accesible desde el AKS del equipo.
- **PostgreSQL Onpremise**: base de datos PostgreSQL alcanzable por red desde los agentes
  onpremise. **El equipo debe solicitar la habilitación del firewall** desde los agentes
  hacia su base de datos. Ver detalle en [Pipeline PostgreSQL Onpremise](A20_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Onpremise.md).
- **Cosmos DB**: cuenta de Cosmos DB con **API NoSQL (Core/SQL)** y su cadena de conexión.

## Nomenclatura del repositorio[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

Los repositorios de base de datos deben seguir la nomenclatura:

```
```

```
```

| 1 | db-[team]-[bd]-[motor] |
| --- | --- |

Ejemplo: `db-genesis-general-postgresql`.

## Estructura del repositorio (arquetipo)[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

El repositorio se genera a partir del arquetipo base y debe respetar esta estructura:

```
```

```
```

| 1 2 3 4 5 6 7 8 | cfg/   db.changelog-root.xml     # Changelog raíz (NO modificar). Referencia src/scripts/$VERSION   devops.properties         # Versión activa + flujos por ambiente (update/rollback)   liquibase.properties      # Conexión a BD (referencias a secretos) src/   scripts/     <version>/              # Scripts del cambio, por versión (ej. 1.0/) README.md |
| --- | --- |

### `cfg/db.changelog-root.xml`[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

Changelog raíz. Define el orden de aplicación de los scripts. **No modificar la palabra
`$VERSION`**: el pipeline la reemplaza por la versión de `devops.properties` para ubicar la
carpeta de scripts a aplicar.

En **Cosmos DB** el `changeLogFile` NO es este XML; apunta directo a un archivo JSON.
Ver [Pipeline Cosmos Azure](A21_Pipeline%20Ejecuci%C3%B3n%20Cosmos%20Azure.md).

### `cfg/devops.properties`[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

Define la **versión** a desplegar (debe coincidir con la carpeta dentro de `src/scripts/`) y
los flujos habilitados por ambiente (`update`, `rollback`).

```
```

```
```

| 1 2 3 4 | version=1.0 dev.flow=update,rollback cert.flow=update,rollback prod.flow=update,rollback |
| --- | --- |

### `cfg/liquibase.properties`[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

Define la conexión a la base de datos. Las credenciales no se escriben en texto: se
referencian con el prefijo `secret:` seguido del nombre del secreto/credencial.

```
```

```
```

| 1 2 3 | username=secret:LIQUIBASE-<EQUIPO>-<APP>-USERNAME password=secret:LIQUIBASE-<EQUIPO>-<APP>-PASSWORD url=secret:LIQUIBASE-<EQUIPO>-<APP>-URL |
| --- | --- |

El origen del secreto depende del escenario:

- **Cloud**: se resuelve desde el **Azure Key Vault** del equipo.
- **Onpremise**: se resuelve desde la **bóveda de Jenkins** (mismo formato de nombre).

Ver [Registro de credenciales](A16_Registro%20de%20credenciales.md).

### `src/scripts/<version>/`[](A15_Requisitos%20y%20estructura%20del%20repositorio.md)

Contiene los scripts del cambio, organizados por versión. Para PostgreSQL son archivos
`.sql`; para Cosmos son `.json`. Ver el detalle de formato en la página de cada escenario.
