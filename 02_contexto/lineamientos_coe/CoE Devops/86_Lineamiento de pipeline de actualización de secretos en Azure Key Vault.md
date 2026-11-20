---
title: "Lineamiento de pipeline de actualización de secretos en Azure Key Vault"
module: "CoE Devops"
source_html: "86.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de actualización de secretos en Azure Key Vault[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

## 1. Objetivo[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

El pipeline permite actualizar el valor de un secreto existente en Azure Key Vault desde Jenkins.

Esta ejecución esta pensada para cambiar un valor sensile cuando ya existe un secreto creado y se requiere registrar un nuevo valor vigente.

## 2. Alcance[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Este procedimiento aplica a los equipos responsables de administrar los secretos utilizados por las aplicaciones y servicio desplegados en la plataforma.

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

## 3. ¿Cuándo usarlo?[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Usa este pipeline cuando:
- El secreto ya existe en el Key Vault del equipo y ambiente correspondiente.
- Se necesita reemplazar el valor actual por uno nuevo.
- El nuevo valor ya fue confirmado por el equipo responsable.
- Existe una solicitud valida de soporte, rotación, integración o mantenimiento.

No uses este pipeline para crear un secreto nuevo. En ese caso se debe usar el flujo correspondiente para creación de secretos.

## 4. Flujo del proceso[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/process_flow.png)

## 5. Ejecución del pipeline[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Para ejecutar el pipeline:
1. Ingresar al job de Jenkins correspondiente al equipo y ambiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/execution_pipeline_1.png)

1. 

Seleccionar **Build with Parameters**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/execution_pipeline_2.png)

2. 

Completar los parámetros solicitados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/execution_pipeline_3.png)

3. 

Ejecutar el pipeline.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/execution_pipeline_4.png)

4. 

Revisar el resultado mostrado en la consola.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

A continuación se muestra un ejemplo de una ejecución satisfactoria.

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/example_execution_1.png)

**Resultado en consola**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secret-keyvault/example_execution_2.png)

## 7. Información solicitada[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Al ejecutar el pipeline, Jenkins solicita dos datos:
- **CLAVE**: Nombre del secreto que se va a actualizar.
- **VALOR**: Nuevo valor que quedará guardado en Azure Key Vault.

**Nota**: El parámetro **VALOR** se muestra como un campo protegido (Password Parameter) en Jenkins para evitar que su contenido sea visible durante la ejecución.

## 8. Reglas para la CLAVE[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

La **CLAVE** debe cumplir estas condiciones:
- Debe tener entre 1 y 127 caracteres.
- Solo puede contener letras, números y guiones.
- No debe estar vacía.
- Debe existir previamente en el Key Vault.

Ejemplos válidos:
- api-token
- database-password
- client-secret-prod

## 9. Reglas para el valor[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

El **VALOR** debe cumplir estas condiciones:
- No debe estar vacío.
- Debe corresponder al valor final que quedará vigente.
- Debe ser validado por el equipo responsable antes de ejecutar el pipeline.

## 10. Validaciones del pipeline[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Antes de actualizar el secreto, el pipeline realiza automáticamente las siguientes validaciones:

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Clave obligatoria. | Verifica que el parámetro CLAVE haya sido ingresado. |
| Valor obligatorio. | Verifica que el parámetro VALOR haya sido ingresado. |
| Formato de la clave. | Comprueba que la clave cumpla las reglas de longitud y caracteres permitidos. |
| Existencia del secreto. | Consulta Azure Key Vault para confirmar que el secreto exista antes de intentar actualizarlo. |
| Actualización del secreto. | Verifica que Azure Key Vault haya actualizado correctamente el valor del secreto antes de finalizar el pipeline. |

Si alguna validación falla, el pipeline detiene la ejecución y muestra el mensaje correspondiente.

## 11. Antes de ejecutar[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Antes de presionar **Ejecución**, valida lo siguiente:
- Estas en el job correcto de Jenkins para el equipo y ambiente donde se debe actualizar el secreto.
- El secreto ya existe.
- El nuevo valor fue revisado y aprobado.
- La aplicación o integración que usa el secreto esta preparada para recibir el cambio.
- Se conoce el impacto esperado de la actualización.

## 12. Resultado esperado[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Si todas las validaciones son satisfactorias, el pipeline actualizará el valor del secreto existente en el Azure Key Vault correspondiente al equipo y ambiente.

Al finalizar correctamente, Jenkins mostrará un mensaje indicando que el secreto fue actualizado exitosamente.

Posteriormente, la actualización puede verificarse utilizando el **pipeline de listado de credenciales**, donde será posible confirmar la existencia del secreto y validar la versión correspondiente.

## 13. Posibles errores[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUE HACER |
| --- | --- | --- |
| La clave esta vacía. | No se ingreso el nombre del secreto. | Ingresa una clave valida y ejecuta nuevamente. |
| La clave tiene caracteres no permitidos. | El nombre contiene espacios, símbolos u otros caracteres no aceptados. | Usa solo letras, números y guiones. |
| El valor esta vacío. | No se ingreso el contenido del secreto. | Ingresa el valor que debe quedar almacenado. |
| El secreto ya existe. | Ya hay un secreto con esa clave en el Key Vault. | Revisa si corresponde actualizarlo o usar otro nombre. |

## 14. Buenas prácticas[](86_Lineamiento%20de%20pipeline%20de%20actualizaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

- No compartas el valor del secreto por chat, correo o documentos.
- Usa nombres claros y consistentes con la aplicación o integración que lo consumirá.
- Evita nombres genéricos como `password` o `secret`.
- Confirma el ambiente antes de ejecutar, especialmente si el secreto aplica para producción.
- Guarda solo valores necesarios y vigentes.
