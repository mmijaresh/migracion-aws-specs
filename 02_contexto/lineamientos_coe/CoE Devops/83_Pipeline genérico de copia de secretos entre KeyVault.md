---
title: "Pipeline genérico de copia de secretos entre KeyVault"
module: "CoE Devops"
source_html: "83.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline genérico de copia de secretos entre KeyVault[](91_Pipeline%20gen%C3%A9rico%20de%20copia%20de%20secretos%20entre%20KeyVault.md)

Fecha: 05-01-2023 11:24

El propósito de este documento es guiar en el uso del pipeline genérico para copiar los secretos registrados en Key vault. Este documento está dirigido a los LT, Certificador y Operaciones que requieran copiar secretos entre Key vaults sin importar el ambiente, ni el nombre del recurso Key Vault.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](91_Pipeline%20gen%C3%A9rico%20de%20copia%20de%20secretos%20entre%20KeyVault.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|05/01/2023|Versión inicial|Hans Farro|
​

## 1. Propósito[](91_Pipeline%20gen%C3%A9rico%20de%20copia%20de%20secretos%20entre%20KeyVault.md)

El propósito de este documento es guiar en el uso del pipeline genérico para copiar los secretos registrados en Key vault. Este documento está dirigido a los LT, Certificador y Operaciones que requieran copiar secretos entre Key vaults sin importar el ambiente, ni el nombre del recurso Key Vault.

## 2. Requisitos[](91_Pipeline%20gen%C3%A9rico%20de%20copia%20de%20secretos%20entre%20KeyVault.md)

- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline kv-secrets-copy-generic en los tres ambientes (dev, cert y prod)

**Nota: El pipeline kv-secrets-copy-generic se encuentra en la carpeta tools dentro de las carpetas individuales por ambiente dev, cert y prod **

- Los recursos Keyvaults ya sea el de origen (donde se extraera todos los secretos) y destino (donde se copiara todos los secretos) deben existir bajo la misma subscripción y grupo de recursos.

## 3. Flujo del pipeline genérico de secretos[](91_Pipeline%20gen%C3%A9rico%20de%20copia%20de%20secretos%20entre%20KeyVault.md)

El flujo de pipeline genérico de copia de secretos valida que tanto Key Vault de origen como destino se encuentren bajo el mismo grupo de recursos y la subscripcion de Azure, el pipeline copiará todos los secretos del recurso de Azure Key Vault de origen al de destino, además se asegurar de que Jenkins tenga los permiso para copiar los secretos de un lado a otro. A continuacion, se muestra el flujo de referencia.

![Flujo de copia de secretos](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/Flujodecopiadesecretosgenerico.png)

```
```

```
```

| 1 2 3 4 5 | Nota: * Subscripcion A: Es la subscripcion de Azure al cual pertenece la mesa. * [equipo] : Es el nombre de la carpeta solo el prefijo en jenkins que usa la mesa. Por ejemplo: la carpeta integracion_dev, de aqui podemos sacar el prefijo **integracion**. * [ambiente] : Es el nombre de la carpeta solo el sufijo en Jenkins, donde dev hace referencia al entorno de desarrollo, cert a certificacion y prod a produccion * La ejecución de este pipeline solo copia los secretos que no se encuentren en el keyvault destino. |
| --- | --- |

## 4. Ejecución del pipeline[](91_Pipeline%20gen%C3%A9rico%20de%20copia%20de%20secretos%20entre%20KeyVault.md)

1. 

Ubicarse en el pipeline kv-secrets-copy-generic y seleccionar la opción "Construir con parametros"
 

![Build with parameters](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/secretscopygenercBuildwithparameters.png)

2. 

Completar los campos con 1. el nombre del recurso Key Vault de origen y 2. el nombre del recurso Key Vault de destino (donde se copiarán los secretos)

![Input parameters](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/ParametersJenkins.png)

3. 

Clic en "Construir o Build" y validar en los logs de la ejecución que se haya terminado con exito.

![Log copy secrets](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/logscopysecretsgeneric.png)
