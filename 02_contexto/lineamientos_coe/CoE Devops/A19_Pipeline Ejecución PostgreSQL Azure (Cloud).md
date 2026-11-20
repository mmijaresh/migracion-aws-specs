---
title: "Pipeline Ejecución PostgreSQL Azure (Cloud)"
module: "CoE Devops"
source_html: "A19.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Ejecución PostgreSQL Azure (Cloud)[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Pipeline para ejecutar scripts SQL de forma controlada y versionada con **Liquibase** sobre
una base de datos **PostgreSQL en Azure**, en los ambientes dev, cert y prod. La ejecución
ocurre en un **Pod efímero en AKS**.

Antes de empezar, revisa [Requisitos y estructura del repositorio](A15_Requisitos%20y%20estructura%20del%20repositorio.md) y
[Registro de credenciales](A16_Registro%20de%20credenciales.md).

## 1. ¿Cuándo usarlo?[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

**Usa este pipeline cuando:**

- Se necesita crear, modificar o eliminar tablas, columnas, índices u otros objetos de BD.
- Se requiere insertar, actualizar o eliminar datos controlados (catálogos, configuraciones).
- Se necesita versionar los cambios de base de datos junto con el código de la aplicación.
- Se requiere trazabilidad de qué se ejecutó, cuándo y en qué ambiente.

**No usar este pipeline para:**

- Consultas SELECT ad-hoc o reportes.
- Operaciones masivas de carga de datos (ETL). Para eso, herramientas especializadas.
- Cambios de emergencia sin revisión (todo pasa por validación automática).

## 2. Requisitos previos[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

### 2.1 Infraestructura[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

- Base de datos PostgreSQL (u otro motor soportado) desplegada en Azure.
- Conectividad entre el AKS del equipo y la base de datos (deben comunicarse por red).
- Azure Key Vault del equipo por ambiente (`KV-<equipo>-dev`, `-cert`, `-prod`).
- Credenciales de Azure en Jenkins (Service Principals para AKS y Key Vault por equipo/ambiente).

### 2.2 Secretos en Key Vault[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Deben existir en el Key Vault del equipo, por cada ambiente:

| Secreto | Descripción | Ejemplo |
| --- | --- | --- |
| `LIQUIBASE-<EQUIPO>-USERNAME` | Usuario de conexión a la BD | `pgadmin` |
| `LIQUIBASE-<EQUIPO>-PASSWORD` | Contraseña de conexión | `MiP@ss123` |
| `LIQUIBASE-<EQUIPO>-URL` | URL JDBC completa | `jdbc:postgresql://pg-miequipo-dev.postgres.database.azure.com:5432/midb` |

Para crearlos, usar el pipeline de creación de secretos en Azure Key Vault.

### 2.3 Repositorio[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

- Repositorio creado en Bitbucket bajo el workspace del equipo.
- Generado a partir del arquetipo base con **TDP CLI**.
- Estructura de carpetas correcta (ver [Requisitos y estructura](A15_Requisitos%20y%20estructura%20del%20repositorio.md)).
- Rama `develop` como rama principal de desarrollo.

## 3. Archivos de configuración[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

### 3.1 `cfg/devops.properties`[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Define la versión activa y los flujos por ambiente.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | version=1.0 dev.flow=update,rollback cert.flow=update,rollback prod.flow=update,rollback  dev.stages.update.type=liquibase dev.stages.rollback.type=liquibase cert.stages.update.type=liquibase cert.stages.rollback.type=liquibase prod.stages.update.type=liquibase prod.stages.rollback.type=liquibase |
| --- | --- |

**Importante:** al crear una nueva versión de scripts, actualizar `version` para que apunte
a la nueva carpeta.

### 3.2 `cfg/liquibase.properties`[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Configuración de conexión. Las credenciales se obtienen desde Azure Key Vault en ejecución
(prefijo `secret:`).

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | liquibase.hub.mode=off changeLogFile=cfg/db.changelog-root.xml  username=secret:LIQUIBASE-GENESIS-USERNAME password=secret:LIQUIBASE-GENESIS-PASSWORD url=secret:LIQUIBASE-GENESIS-URL  driver=org.postgresql.Driver logLevel=finest |
| --- | --- |

Drivers soportados:

| Motor | Driver |
| --- | --- |
| PostgreSQL | `org.postgresql.Driver` |
| Oracle | `oracle.jdbc.OracleDriver` |
| MySQL | `com.mysql.cj.jdbc.Driver` |
| SQL Server | `com.microsoft.sqlserver.jdbc.SQLServerDriver` |

### 3.3 `cfg/db.changelog-root.xml`[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Changelog raíz. **No requiere modificación.** Carga automáticamente todos los `.sql` de la
carpeta correspondiente a la versión configurada en `devops.properties`.

## 4. Escribir scripts SQL[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Los scripts van en `src/scripts/<version>/` con formato Liquibase:

```
```

```
```

| 1 2 3 4 5 6 7 8 | --liquibase formatted sql  --changeset autor:id-unico tag:version CREATE TABLE mi_tabla (     id SERIAL PRIMARY KEY,     nombre VARCHAR(100) NOT NULL ); --rollback DROP TABLE mi_tabla; |
| --- | --- |

### 4.1 Reglas obligatorias[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

- Cada archivo comienza con `--liquibase formatted sql` en la primera línea.
- Cada changeset necesita un **ID único** en todo el proyecto.
- Siempre incluir `--rollback` para permitir reversiones.
- Un changeset = una operación lógica.
- Los archivos se ejecutan en orden alfabético → usar prefijo numérico (`1_`, `2_`, ...).
- El `tag` debe coincidir con la versión de la carpeta.

Los scripts se validan automáticamente contra un conjunto de reglas de seguridad. Ver
[Agente IA - Validación de scripts](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md).

### 4.2 Ejemplo completo[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | --liquibase formatted sql  --changeset dtest:001-crear-tabla-clientes tag:1.0 CREATE TABLE clientes (     id SERIAL PRIMARY KEY,     nombre VARCHAR(200) NOT NULL,     email VARCHAR(150),     fecha_creacion TIMESTAMP DEFAULT NOW() ); --rollback DROP TABLE clientes;  --changeset dtest:002-agregar-indice-email tag:1.0 CREATE INDEX idx_clientes_email ON clientes(email); --rollback DROP INDEX idx_clientes_email; |
| --- | --- |

## 5. Generar el pipeline con Gencli[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

El job del pipeline se crea con **Gencli**.

**Paso 1 — Acceder al job Gencli** del equipo en Jenkins (`Panel de Control > <equipo>_dev > Tools > Gencli`).

![Ubicación del job Gencli](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/1.png)

**Paso 2 — Ejecutar Gencli con parámetros.** Ir a "Build with Parameters" y completar:

| Campo | Valor |
| --- | --- |
| Tipo de proyecto | El tipo correspondiente al proyecto |
| Tecnología | Liquibase - Base de datos |
| Repositorio | URL HTTPS del repositorio en Bitbucket |
| Nombre | Nombre corto del proyecto (sin espacios) |

Luego presionar **Ejecución**.

![Formulario de Gencli](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/2.png)

**Paso 3 — Confirmar.** Gencli crea los jobs para los 3 ambientes:

- `<equipo>_dev/FastData/<nombre-proyecto>`

![Job creado en dev](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/3.1.png)

- `<equipo>_cert/FastData/<nombre-proyecto>`

![Job creado en cert](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/3.2.png)

- `<equipo>_prod/FastData/<nombre-proyecto>`

![Job creado en prod](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/3.3.png)

**Paso 4 — Verificar** que los jobs existen con la configuración correcta. En la configuración
del job (`Configurar`) debe verse el script del pipeline con la shared library
(`shared-library-genesis-bitbucket`) y los datos del repositorio (`gitUrl`, `project`,
`credentials`).

![Configuración del job](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/4.png)

## 6. Ejecución del pipeline[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

### 6.1 Desarrollo (dev)[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Automático al hacer push a `develop`, o manual:

1. Ir al job de dev: `<equipo>_dev/FastData/<proyecto>`
2. "Build with Parameters".
3. (Opcional) Marcar `FEATURE_BRANCH` e indicar el nombre de la rama (`FEATURE_BRANCH_NAME`,
   ej. `feature/*`) para ejecutar desde una rama feature. Si no se marca, se usa `develop`.
4. Presionar "Ejecución".

![Ejecución en dev](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/5.png)

### 6.2 Certificación (cert)[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Manual:

1. Ir al job de cert: `<equipo>_cert/FastData/<proyecto>`
2. "Build with Parameters". Por defecto toma `develop`.
3. (Opcional) Marcar `HOTFIX_BRANCH` e indicar el nombre de la rama (`HOTFIX_BRANCH_NAME`,
   ej. `hotfix/*`) para ejecutar desde un hotfix.
4. Presionar "Ejecución".

Al finalizar exitosamente, crea automáticamente la rama `release/<version>`.

![Ejecución en cert](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/5.1.png)

### 6.3 Producción (prod)[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Manual. Requiere una rama release creada por cert:

1. Ir al job de prod: `<equipo>_prod/FastData/<proyecto>`
2. "Build with Parameters".
3. Ingresar en `RELEASE_BRANCH` la rama release a promover (ej. `release/1.0` o `ejemplo/1-rc.1`).
4. Presionar "Ejecución".

![Ejecución en prod](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/5.2.png)

## 7. Flujo del pipeline[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

**Dev / Cert:** `Checkout → Validate SQL → Update → [Promote release (solo cert)]`

**Prod:** `Checkout → Update → Promote production`

![Stage View del pipeline](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/6.png)

| Etapa | Ambiente | Descripción |
| --- | --- | --- |
| Checkout | Todos | Descarga el código fuente del repositorio |
| Validate SQL | Dev, Cert | Validación automática de seguridad con IA |
| Update | Todos | Ejecuta los scripts SQL contra la BD en un Pod de AKS |
| Promote release | Cert | Crea la rama `release/<version>` |
| Promote production | Prod | Merge de release a `main` |

Cuando el validador detecta una operación peligrosa, la etapa **Validate SQL** falla con
decisión `BLOCK` y el pipeline se detiene antes de tocar la base de datos. Ver
[Agente IA - Validación de scripts](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md).

![Ejemplo de ejecución bloqueada por el validador](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/7.png)

## 8. Versionamiento[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Para una nueva versión de scripts:

1. Crear la carpeta `src/scripts/<nueva-version>/` (ej. `src/scripts/1.1/`).
2. Agregar los nuevos scripts SQL.
3. Actualizar `version=<nueva-version>` en `cfg/devops.properties`.
4. Commit y push a `develop`.

Los scripts de versiones anteriores **NO deben modificarse ni eliminarse**. Liquibase
guarda el histórico en `DATABASECHANGELOG`; si se modifica un script ya ejecutado, detecta
el cambio de checksum y falla.

## 9. Rollback[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Para revertir cambios:

1. Ejecutar el pipeline de rollback del equipo en Jenkins.
2. Ingresar el `TAG_NAME` de la versión a la que revertir.
3. Liquibase deshace los cambios usando los `--rollback` definidos.

Solo funciona si los scripts tienen `--rollback` correctamente definido.

## 10. Flujo GitFlow para base de datos[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

```
```

```
```

| 1 | develop  ──→  cert (release/<version>)  ──→  prod (merge a main) |
| --- | --- |

| Acción | Rama | Pipeline |
| --- | --- | --- |
| Desarrollar scripts SQL | `develop` | Ejecutar en dev |
| Promover a certificación | `develop` | Ejecutar en cert → crea `release/<version>` |
| Desplegar a producción | `release/<version>` | Ejecutar en prod → merge a `main` |
| Hotfix | `hotfix/<nombre>` | Ejecutar en cert con parámetro `HOTFIX_BRANCH` |

## 11. Errores comunes[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

| Error | Causa | Solución |
| --- | --- | --- |
| `Changeset already executed` | El changeset ID ya fue ejecutado | Usar un ID único diferente |
| `BLOCK - DELETE sin WHERE` | El validador detectó operación peligrosa | Agregar cláusula WHERE |
| `Changeset sin --rollback` | Falta la instrucción de rollback | Agregar `--rollback` con la operación inversa |
| `Secret not found in Key Vault` | El secreto no existe en el KV del ambiente | Crear el secreto con el pipeline de Key Vault |
| `Connection refused` | BD no accesible | Verificar firewall y URL de conexión |
| `Validation failed: ID not unique` | ID de changeset duplicado | Cambiar el ID |
| `debe aumentar la versión` | El tag de la versión ya existe | Subir la versión y crear nueva carpeta |
| `ImagePullBackOff` | El Pod no puede descargar la imagen | Verificar que el secreto `acr-registry` existe en el namespace |

## 12. Checklist para primera ejecución[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

-  Repositorio creado en Bitbucket con la estructura correcta
-  `cfg/devops.properties` con la versión configurada
-  `cfg/liquibase.properties` con los nombres de secretos del Key Vault
-  Secretos creados en Key Vault (username, password, url) por ambiente
-  Pipeline generado en Jenkins vía Gencli
-  Base de datos creada y accesible desde Azure
-  Firewall de BD configurado (acceso desde servicios Azure habilitado)
-  Scripts SQL con formato Liquibase válido y rollback definido
-  Al menos un changeset con ID único en la carpeta de la versión

## 13. Contacto[](A19_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)

Para soporte o dudas, contactar al equipo de Arquitectura Digital (ArqDig).
