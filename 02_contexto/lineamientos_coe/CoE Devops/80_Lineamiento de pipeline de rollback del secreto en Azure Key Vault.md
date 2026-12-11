---
title: "Lineamiento de pipeline de rollback del secreto en Azure Key Vault"
module: "CoE Devops"
source_html: "80.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de rollback del secreto en Azure Key Vault[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

## 1. Objetivo[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

El pipeline permite restaurar un secreto de Azure Key Vault a una versión anterior desde Jenkins.
Esta ejecución está diseñada para recuperar el valor de un secreto cuando una actualización reciente no debe mantenerse y es necesario volver a una versión previamente registrada.

## 2. Alcance[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Este procedimiento aplica a los equipos responsables de administrar los secretos utilizados por las aplicaciones y servicios desplegados en la plataforma.

**Equipos involucrados**
- Equipo de Desarrollo
- Equipo de Testing
- Equipo de Operaciones
- CAB (cuando el proceso de cambio así lo requiera)

**Ambientes soportados**

El pipeline puede ejecutarse para los siguientes ambientes, utilizando siempre el job correspondiente:
- Desarrollo (Dev)
- Certificación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Utiliza este pipeline cuando:
- El valor actual del secreto debe regresar a una versión anterior.
- Ya identificaste la versión a la que se debe restaurar el secreto.
- Existe una solicitud válida de soporte, contingencia o recuperación.
- El equipo responsable confirmó que el rollback es necesario.

**Nota**: Este pipeline no elimina versiones del secreto. Toma el valor de la versión seleccionada y genera una versión vigente con ese mismo contenido.

## 4. Flujo del proceso[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/process_flow.png)

## 5. Ejecución del pipeline[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Para ejecutar el pipeline:
1. Ingresar al job de Jenkins correspondiente al equipo y ambiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/execution_pipeline_1.png)

1. 

Seleccionar **Build with Parameters**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/execution_pipeline_2.png)

2. 

Completar los parámetros solicitados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/execution_pipeline_3.png)

3. 

Ejecutar el pipeline.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/execution_pipeline_4.png)

4. 

Revisar el resultado mostrado en la consola.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

A continuación se muestra un ejemplo de una ejecución satisfactoria.

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/example_execution_1.png)

**Resultado en consola**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/rollback-secret-keyvault/example_execution_2.png)

## 7. Información solicitada[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Durante la ejecución del pipeline se solicitan los siguientes parámetros:
- **CLAVE**: Nombre del secreto sobre el cual se realizará el rollback.
- **VERSION**: Identificador de la versión que será restaurada como nueva versión vigente.

**Nota**: El identificador de la versión puede obtenerse utilizando el pipeline de Listado de Versiones del Secreto

## 8. Reglas para la clave[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

La **CLAVE** debe cumplir las siguientes condiciones:
- Tener entre 1 y 127 caracteres.
- Contener únicamente:
    - Letras (A-Z, a-z)
    - Números (0-9)
    - Guiones (-)
- No estar vacía.
- Existir previamente en el Azure Key Vault correspondiente al ambiente.

**Ejemplos validos**:
- api-token
- database-password
- client-secret-prod

## 9. Reglas para la versión[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

La **VERSION** debe cumplir las siguientes condiciones:

- Tener exactamente 32 caracteres.
- Contener únicamente números (0-9) y letras hexadecimal (A-F o a-f).
- No incluir guiones.
- Corresponder a una versión existente del secreto.
- No ser la versión actualmente vigente.

## 10. Validaciones del pipeline[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Antes de realizar el rollback, el pipeline ejecuta automáticamente las siguientes validaciones:

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Clave obligatoria | Verifica que el parámetro CLAVE haya sido ingresado. |
| Versión obligatoria | Verifica que el parámetro VERSION haya sido ingresado. |
| Formato de la clave | Comprueba que la clave cumpla las reglas de longitud y caracteres. |
| Formato de la versión | Verifica que el identificador de la versión tenga el formato esperado. |
| Existencia del secreto | Comprueba que el secreto exista en el Azure Key Vault correspondiente. |
| Existencia de la versión | Verifica que la versión indicada pertenezca al secreto seleccionado. |
| Versión vigente | Comprueba que la versión seleccionada no corresponda a la versión actualmente vigente. |
| Rollback | Verifica que Azure Key Vault haya generado correctamente la nueva versión del secreto utilizando el contenido de la versión seleccionada. |

Si alguna validación falla, el pipeline detiene la ejecución y muestra el mensaje correspondiente.

## 11. Antes de ejecutar[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Antes de iniciar la ejecución, verifica lo siguiente:
- Estás utilizando el job de Jenkins correspondiente al equipo y ambiente donde se realizará el rollback.
- Consultaste previamente las versiones disponibles del secreto.
- Copiaste el identificador de la versión correcta.
- Confirmaste que la versión seleccionada es anterior a la versión vigente.
- El equipo responsable aprobó la restauración.

**Referencia**: Las versiones disponibles del secreto pueden consultarse utilizando el **pipeline de Listado de Versiones del Secreto**.

## 12. Resultado esperado[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

Si todas las validaciones son satisfactorias, el pipeline restaurará el valor correspondiente a la versión seleccionada y generará una nueva versión vigente del secreto en Azure Key Vault.

Al finalizar correctamente, Jenkins mostrará un mensaje indicando que el rollback se realizó exitosamente.

El pipeline nunca muestra el valor del secreto durante la ejecución.

Posteriormente, el resultado puede verificarse utilizando el pipeline de **Listado de Versiones del Secreto**, donde será posible confirmar que se ha generado una nueva versión vigente.

## 13. Posibles errores[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUÉ HACER |
| --- | --- | --- |
| La clave está vacía | No se ingresó el nombre del secreto. | Ingresar una clave válida y ejecutar nuevamente. |
| La clave tiene caracteres no permitidos. | El nombre contiene espacios, símbolos u otros caracteres no aceptados. | Utilizar únicamente letras, números y guiones. |
| La versión está vacía. | No se ingresó el identificador de la versión. | Consultar las versiones del secreto e ingresar una versión valida. |
| La versión tiene formato inválido. | El identificador no cumple el formato esperado. | Copiar nuevamente el identificador desde el listado de versiones del secreto. |
| El secreto no existe | No se encontró el secreto en el Azure Key Vault correspondiente. | Verificar el nombre del secreto y el ambiente utilizado. |
| La versión no existe | La versión indicada no pertenece al secreto o no puede consultarse. | Verificar el identificador de la versión antes de ejecutar nuevamente. |
| La versión ya es la vigente. | Se intentó restaurar una versión que ya se encuentra activa. | Seleccionar una versión anterior si realmente se requiere realizar un rollback. |
| Error durante el rollback. | Azure Key Vault no pudo completar la restauración del secreto. | Revisar el detalle mostrado en la consola de Jenkins y volver a ejecutar cuando la causa haya sido corregida. |

## 14. Buenas prácticas[](88_Lineamiento%20de%20pipeline%20de%20rollback%20del%20secreto%20en%20Azure%20Key%20Vault.md)

- Utiliza siempre el **pipeline de Listado de Versiones del Secreto** antes de ejecutar un rollback.
- Copia el identificador de la versión directamente desde Jenkins para evitar errores de digitación.
- Confirma que el ambiente seleccionado sea el correcto, especialmente en Producción.
- Registra el motivo del rollback en la herramienta o canal de seguimiento definido por el equipo.
- Después del rollback, verifica que las aplicaciones o integraciones funcionen correctamente con la nueva versión vigente.
- Ejecuta un rollback únicamente cuando haya sido previamente validado y aprobado por el equipo responsable.
