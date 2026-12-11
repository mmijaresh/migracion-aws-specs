---
title: "Lineamiento de pipeline de eliminación de microservicios en Azure AKS"
module: "CoE Devops"
source_html: "37.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de eliminación de microservicios en Azure AKS[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

## 1. Objetivo[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

El pipeline permite eliminar desde Jenkins un release de Helm asociado a un microservicio en Azure Kubernetes Service (AKS).

## 2. Alcance[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

Este procedimiento aplica a los equipos responsables de retirar microservicios desplegados mediante Helm en AKS. La eliminación afecta al release seleccionado y a los recursos que Helm administra para él en el namespace del equipo. El pipeline no ejecuta comandos para eliminar el clúster, el grupo de recursos ni el namespace.

### Equipos involucrados[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

- Equipo de Desarrollo
- Equipo de Testing
- Equipo de Operaciones
- CAB, cuando el proceso de cambio lo requiera

### Ambientes soportados[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

Utiliza el job correspondiente al equipo y al ambiente donde está desplegado el microservicio:

- Desarrollo (Dev)
- Certificación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

Usa este pipeline cuando se haya decidido retirar un release de Helm de un ambiente y se haya confirmado que ya no debe atender tráfico ni ser utilizado por otros componentes.

La eliminación puede interrumpir el servicio. Antes de ejecutarla, confirma el alcance y sigue el proceso de cambios y aprobaciones aplicable al ambiente.

## 4. Flujo del proceso[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/process_flow.png)

## 5. Ejecución del pipeline[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

1. Ingresa al job de Jenkins correspondiente al equipo y al ambiente del release que se eliminará.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/execution_pipeline_1.png)

1. Selecciona **Build with Parameters**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/execution_pipeline_2.png)

1. Escribe en **MS_NAME** el nombre exacto del release de Helm.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/execution_pipeline_3.png)

1. Ejecuta el pipeline y revisa **Console Output**. La consola muestra el equipo, el ambiente, el clúster y el release objetivo antes de la eliminación, y luego informa si el comando terminó correctamente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/execution_pipeline_4.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/execution_pipeline_5.png)

## 6. Ejemplo de ejecución[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

Ejemplo ilustrativo:

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/example_execution_1.png)

**Resultado**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-remove/example_execution_2.png)

## 7. Información solicitada[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

Jenkins solicita un parámetro:

| PARÁMETRO | DESCRIPCIÓN |
| --- | --- |
| `MS_NAME` | Nombre obligatorio del release de Helm que se eliminará. Jenkins elimina los espacios al inicio y al final. |

El equipo y el ambiente se obtienen del nombre del job.

## 8. Reglas para el nombre del release[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

`MS_NAME` debe coincidir exactamente con el nombre del release de Helm en el namespace del equipo y cumplir las validaciones del pipeline:

- Tener entre 1 y 253 caracteres.
- Empezar con una letra o un número.
- Contener después solo letras, números, puntos (`.`) o guiones (`-`).
- No contener espacios, barras, guiones bajos ni otros caracteres.

Ejemplos que cumplen la validación del pipeline: `api-clientes`, `servicio2`, `api.clientes`. Usa siempre el nombre real del release, respetando mayúsculas y minúsculas.

## 9. Validaciones del pipeline[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Carpeta raíz del job | Comprueba el formato `<equipo>_<entorno>` y que el entorno sea `dev`, `cert` o `prod`. |
| Contexto del job | Obtiene el equipo y el ambiente del nombre del job y rechaza diferencias con los valores ya presentes en el contexto de la librería. |
| Equipo/namespace | Comprueba que el equipo comience con una letra minúscula o un número y que solo contenga minúsculas, números y guiones. |
| Nombre obligatorio y formato | Comprueba que `MS_NAME` no esté vacío y cumpla el formato de release admitido. |
| Acceso a Azure y AKS | Inicia sesión con la credencial del equipo y ambiente, y obtiene las credenciales administrativas del clúster AKS. |
| Resultado de Helm | Comprueba el código de salida de `helm uninstall` y falla si el comando devuelve un valor distinto de cero. |

El pipeline limpia el workspace al iniciar y al finalizar. También elimina los archivos temporales de autenticación al terminar el paso, incluso si falla o se interrumpe.

## 10. Antes de ejecutar[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

- Confirma que el job corresponde al equipo y ambiente donde se encuentra el release.
- Verifica el nombre exacto del release de Helm y su namespace. `MS_NAME` identifica un release, no necesariamente un deployment con el mismo nombre.
- Revisa qué recursos administra ese release y qué servicios dependen de ellos.
- Confirma que la eliminación fue autorizada y que existe un procedimiento de recuperación o nuevo despliegue si se necesita restaurar el servicio.
- Comunica la ventana de intervención a los responsables del servicio, especialmente en producción.

## 11. Resultado esperado[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

La salida termina con código de salida cero, Jenkins informa: «Release eliminado correctamente». El pipeline no espera a que desaparezcan todos los recursos ni verifica después su estado en Kubernetes.

Confirma en AKS y Helm que el release y los recursos esperados quedaron retirados. El pipeline no ejecuta un rollback ni reinstala el release automáticamente.

## 12. Posibles errores[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUÉ HACER |
| --- | --- | --- |
| La carpeta raíz del job no cumple el formato esperado. | No sigue `<equipo>_<entorno>` o usa un entorno distinto de los admitidos. | Selecciona el job correcto o solicita revisar su configuración. |
| El contexto de la librería no coincide con el job. | El equipo o ambiente configurado difiere del derivado de la carpeta del job. | Detén la operación y solicita corregir la configuración antes de reintentar. |
| `MS_NAME` está vacío o tiene un formato inválido. | Falta el nombre del release o contiene caracteres no admitidos. | Consulta el nombre exacto del release e ingrésalo según las reglas indicadas. |
| No se puede autenticar o conectar a AKS. | La credencial, la suscripción, el clúster, el grupo de recursos o los permisos no permiten acceder. | Confirma el contexto del job y solicita revisar la credencial y el acceso administrativo al clúster. |
| `helm uninstall` devuelve un error. | No se pudo eliminar el release; podría no existir en el namespace o haber otro problema con Helm o el clúster. | Revisa el mensaje y el código de salida en la consola; verifica el release y el namespace antes de reintentar. |
| La ejecución se interrumpe. | El job fue detenido durante la operación. | Comprueba el estado real del release y sus recursos antes de iniciar otra ejecución. |

## 13. Buenas prácticas[](56_Lineamiento%20de%20pipeline%20de%20eliminaci%C3%B3n%20de%20microservicios%20en%20Azure%20AKS.md)

- Usa el nombre del release obtenido de Helm en el ambiente y namespace correctos.
- Revisa el impacto en dependencias y tráfico antes de eliminar un microservicio.
- Conserva la referencia a la versión y configuración necesarias para reinstalar el servicio si corresponde.
- Verifica el resultado en el clúster después de que Jenkins termine.
- Si el job falla o se interrumpe, comprueba primero el estado del release; evita repetir la eliminación sin diagnóstico.
