---
title: "Lineamiento de pipeline de listado de versiones del secreto en Azure Key Vault"
module: "CoE Devops"
source_html: "79.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de listado de versiones del secreto en Azure Key Vault[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

## 1. Objetivo[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

El pipeline permite consultar las versiones disponibles de un secreto en Azure Key Vault desde Jenkins.

Esta ejecución esta pensada para revisar el historial habilitado de un secreto sin modificar su valor actual.

## 2. Alcance[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Este procedimiento aplica al:
- Equipo de desarrollo

**Ambientes soportados**

El pipeline puede ejecutarse para los siguientes ambientes:
- Desarrollo (Dev)
- Certificación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Usa este pipeline cuando:

- Necesitas identificar la version mas reciente de un secreto.
- Necesitas revisar versiones anteriores disponibles para una posible recuperación.
- Quieres confirmar si un secreto existe en un ambiente especifico.
- Necesitas conocer la fecha de creación o actualización de las versiones habilitadas.

**Nota**: Este pipeline es solo de consulta. No crea, actualiza ni elimina secretos.

## 4. Flujo del proceso[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/process_flow.png)

## 5. Ejecución del pipeline[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Para ejecutar el pipeline:
1. Ingresar el job de Jenkins correspondiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/execution_pipeline_1.png)

1. 

Seleccionar **Build with Parameters**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/execution_pipeline_2.png)

2. 

Completar los parámetros solicitados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/execution_pipeline_3.png)

3. 

Ejecutar el pipeline.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/execution_pipeline_4.png)

4. 

Revisar el resultado mostrado en la consola.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

A continuación, se muestra un ejemplo de una consulta exitosa.

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/example_execution_1.png)

**Resultado en consola**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/versions-list-secret-keyvault/example_execution_2.png)

## 7. Información solicitada[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Al ejecutar el pipeline, Jenkins solicita dos datos:
- **ENTORNO**: Ambiente donde se consultara el secreto.
- **CLAVE**: Nombre del secreto que desea consultar.

Los entornos disponibles son:
- desarrollo
- certificación
- producción

## 8. Validaciones del pipeline[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Antes de mostrar el resultado, el pipeline realiza automáticamente las siguientes validaciones:

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Ambiente válido. | Verifica que el ambiente seleccionado corresponda a uno de los ambientes soportados. |
| Existencia del secreto. | Comprueba que el secreto exista en el Azure Key Vault del ambiente seleccionado. |
| Estado del secreto. | Verifica que el secreto se encuentre habilitado para su consulta. |
| Versiones habilitadas. | Obtiene únicamente las versiones habilitadas del secreto. |
| Información de versiones. | Recupera el indentificador, la fecha de creación y la fecha de última actualización de cada versión habilitada. |
| Identificación de la versión vigente. | Determina cuál es la verión más reciente (vigente) y cuáles corresponden a versiones anteriores. |

Si alguna validación falla, el pipeline finalizará mostrando el mensaje correspondiente.

## 9. Antes de ejecutar[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Antes de presionar **Ejecución**, valida lo siguiente:
- Seleccionaste el ambiente correcto.
- Estas en el job correcto de Jenkins para el equipo responsable del secreto.
- El nombre del secreto corresponde exactamente al que se desea consultar.
- La consulta fue solicitada por una necesidad valida de soporte, auditoria o recuperación.

## 10. Resultado esperado[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Si la información es correcta, Jenkins mostrara las versiones habilitadas del secreto en una tabla.

La tabla permite identificar:
- La version marcada como ULTIMA.
- Las versiones marcadas como ANTERIOR.
- El identificador de cada version.
- La fecha de creación.
- La fecha de ultima actualización.

**Importante**: El pipeline nunca muestra el valor almacenado del secreto; únicamente presenta información descriptiva de las veriones disponibles.

## 11. Posibles errores[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUE HACER |
| --- | --- | --- |
| El entorno esta vacío o no es válido. | No se selecciono un ambiente permitido. | Selecciona un entorno disponible y ejecuta nuevamente. |
| La clave esta vacía. | No se ingreso el nombre del secreto. | Ingresa una clave valida y ejecuta nuevamente. |
| La clave tiene caracteres no permitidos. | El nombre contiene espacios, símbolos u otros caracteres no aceptados. | Usa solo letras, números y guiones. |
| El secreto no existe. | No se encontró un secreto con esa clave en el ambiente seleccionado. | Verifica el nombre del secreto y el ambiente. |
| No hay versiones habilitadas. | El secreto no tiene versiones disponibles para listar. | Revisa el estado del secreto con el equipo responsable. |

## 12. Buenas prácticas[](87_Lineamiento%20de%20pipeline%20de%20listado%20de%20versiones%20del%20secreto%20en%20Azure%20Key%20Vault.md)

- Confirma el ambiente antes de ejecutar la consulta.
- Usa la version marcada como **ULTIMA** para identificar el estado vigente del secreto.
- Conserva el identificador de version solo cuando sea necesario para soporte o rollback.
- No compartas información de versiones fuera de los canales autorizados.
- Si necesitas cambiar el valor de un secreto, usa el pipeline correspondiente de actualización.
