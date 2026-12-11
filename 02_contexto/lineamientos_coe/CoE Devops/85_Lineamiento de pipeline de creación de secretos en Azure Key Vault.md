---
title: "Lineamiento de pipeline de creación de secretos en Azure Key Vault"
module: "CoE Devops"
source_html: "85.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de creación de secretos en Azure Key Vault[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

## 1. Objetivo[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

El pipeline permite crear un nuevo secreto en Azure Key Vault desde Jenkins.
Esta ejecución esta pensada para registrar valores sensibles que una aplicación o proceso necesita usar.

## 2. Alcance[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Este procedimiento aplica a los equipos responsables de administrar secretos utilizados por las aplicaciones y servicios desplegados en la plataforma.

### Equipos involucrados[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

- Equipo de Desarrollo
- Equipo de Testing
- Equipo de Operaciones
- CAB (cuando el proceso de cambio así lo requiera)

### Ambientes soportados[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

El pipeline puede ejecutarse para los siguientes ambientes, siempre utilizando el job correspondiente:
- Desarrollo (Dev)
- Certificación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Usa este pipeline cuando:
- El secreto todavía no existe en el Key Vault del equipo y ambiente correspondiente.
- Se necesita guardar un valor sensible de forma controlada.
- El equipo ya definió el nombre que tendrá el secreto.
- El valor del secreto esta confirmado y listo para ser registrado.

No uses este pipeline para cambiar el valor de un secreto existente. En ese caso se debe usar el flujo correspondiente para actualización de secretos.

## 4. Diagrama de flujo[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/process_flow.png)

## 5. Ejecución del pipeline[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Para ejecutar el pipeline:
1. Ingresar al job de Jenkins correspondiente al equipo y ambiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/execution_pipeline_1.png)

1. 

Seleccionar **Build with Parameters**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/execution_pipeline_2.png)

2. 

Completar los parámetros solicitados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/execution_pipeline_3.png)

3. 

Ejecutar el pipeline.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/execution_pipeline_4.png)

4. 

Revisar el resultado mostrado en la consola.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

A continuación se muestra un ejemplo de una ejecución satisfactoria.

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/example_execution_1.png)

**Resultado en consola**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/create-secret-keyvault/example_execution_2.png)

## 7. Información solicitada[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Al ejecutar el pipeline, Jenkins solicita dos datos:
- **CLAVE**: Nombre del secreto que se va a crear.
- **VALOR**: Valor sensible que quedara guardado en Azure Key Vault.

## 8. Reglas para la clave[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

La **CLAVE** debe cumplir estas condiciones:
- Debe tener entre 1 y 127 caracteres.
- Solo puede contener letras, números y guiones.
- No debe estar vacía.
- No debe existir previamente en el Key Vault.

Ejemplos válidos:
- api-token
- database-password
- cliente-secret-prod

## 9. Validaciones del pipeline[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Antes, de crear el secreto, el pipeline realiza automáticamente las siguientes validaciones:

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Clave obligatoria | Verifica que el parámetro CLAVE haya sido ingresado. |
| Valor obligatorio | Verifica que el parámetro VALOR haya sido ingresado |
| Formato de la clave | Comprueba que la clave cumpla las reglas de longitud y caracteres permitidos. |
| Existencia del secreto | Consulta Azure Key Vault para confirmar que el secreto no exista previamente. |
| Resultado de la operación | Verifica que Azure Key Vault haya creado correctamente el secreto antes de finalizar el pipeline. |

Si alguna validación falla, el pipeline detiene la ejecución y muestra el mensaje correspondiente.

## 10. Antes de ejecutar[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Antes de presionar **Ejecución**, valida lo siguiente:
- Estas en el job correcto de Jenkins para el equipo y ambiente donde se debe crear el secreto.
- El nombre del secreto fue revisado y aprobado por el equipo responsable.
- El valor ingresado corresponde al valor final que debe quedar almacenado.
- No estas intentando reemplazar un secreto ya existente.

## 11. Resultado esperado[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

Si la información es correcta, el pipeline crea el secreto en el Key Vault asociado al equipo y ambiente del job.
Al finalizar correctamente, Jenkins mostrará un mensaje indicando que el secreto fue creado.
Posteriormente, la creación del secreto puede verificarse utilizando el pipeline de listado de credenciales correspondiente.

## 12. Posibles errores[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUÉ HACER |
| --- | --- | --- |
| La clave esta vacía | No se ingreso el nombre del secreto. | Ingresa una clave válida y ejecuta nuevamente. |
| La clave tiene caracteres no permitidos. | El nombre contiene espacios, símbolos u otros caracteres no aceptados. | Usa solo letras, números y guiones. |
| El valor está vacío. | No se ingreso el contenido del secreto. | Ingresa el valor que debe quedar almacenado. |
| El secreto ya existe. | Ya hay un secreto con esa clave en el Key Vault. | Revisa si corresponde actualizarlo o usar otro nombre. |

## 13. Buenas prácticas[](85_Lineamiento%20de%20pipeline%20de%20creaci%C3%B3n%20de%20secretos%20en%20Azure%20Key%20Vault.md)

- No compartas el valor del secreto por chat, correo o documentos.
- Usa nombres claros y consistentes con la aplicación o integración que lo consumirá.
- Evita nombres genéricos como `password` o `secret`.
- Confirma el ambiente antes de ejecutar, especialmente si el secreto aplica para producción.
- Guarda solo valores necesarios y vigentes.
