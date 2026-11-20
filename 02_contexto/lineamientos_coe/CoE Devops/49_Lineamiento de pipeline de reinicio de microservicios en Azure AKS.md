---
title: "Lineamiento de pipeline de reinicio de microservicios en Azure AKS"
module: "CoE Devops"
source_html: "49.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de reinicio de microservicios en Azure AKS[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

## 1. Objetivo[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

El pipeline permite reiniciar desde Jenkins un microservicio desplegado como deployment en Azure Kubernetes Service (AKS) y esperar hasta que vuelva a estar disponible.

## 2. Alcance[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

Este procedimiento aplica a los equipos que operan microservicios en AKS. La ejecución afecta al deployment indicado en el namespace del equipo y en el ambiente asociados al job de Jenkins.

### Equipos involucrados[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

- Equipo de Desarrollo
- Equipo de Testing
- Equipo de Operaciones
- CAB, cuando el proceso de cambio lo requiera

### Ambientes soportados[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

Utiliza el job correspondiente al equipo y al ambiente donde está desplegado el microservicio:
- Desarrollo (Dev)
- Certificación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

Usa este pipeline cuando necesites reiniciar un deployment existente en AKS y comprobar que quede disponible después del reinicio. Por ejemplo, tras una intervención operativa que requiera recrear los pods del microservicio.

El reinicio recrea los pods del deployment. Coordina la ejecución según el proceso de cambios del ambiente, especialmente en producción.

## 4. Flujo del proceso[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/process_flow.png)

## 5. Ejecución del pipeline[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

1. Ingresa al job de Jenkins correspondiente al equipo y al ambiente del microservicio.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/execution_pipeline_1.png)

1. Selecciona **Build with Parameters**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/execution_pipeline_2.png)

1. Escribe el nombre exacto del deployment en **MS_NAME**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/execution_pipeline_3.png)

1. Selecciona **ROLLOUT_TIMEOUT**: 15, 20 o 30 minutos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/execution_pipeline_4.png)

1. Ejecuta el pipeline y revisa **Console Output**. El job muestra primero los parámetros y el contexto detectado; después informa el reinicio y el resultado de la espera.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

Ejemplo ilustrativo para un job del equipo arqdig:

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/example_execution_1.png)

**Resultado**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-reload/example_execution_2.png)

## 7. Información solicitada[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

Jenkins solicita dos parámetros:

| PARÁMETRO | DESCRIPCIÓN |
| --- | --- |
| `MS_NAME` | Nombre obligatorio del deployment de Kubernetes que se reiniciará. Jenkins elimina espacios al inicio y al final. |
| `ROLLOUT_TIMEOUT` | Tiempo máximo de espera del rollout: **15 minutos** (opción inicial), **20 minutos** o **30 minutos**. |

## 8. Reglas para el nombre del microservicio[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

MS_NAME debe coincidir con el nombre del deployment en AKS y cumplir estas condiciones:

- Tener entre 1 y 253 caracteres.
- Contener solo letras minúsculas, números y guiones (-).
- Empezar y terminar con una letra minúscula o un número.
- No contener espacios, puntos ni otros caracteres especiales.

Ejemplos válidos: mi-servicio, api-clientes, servicio2.

## 9. Validaciones del pipeline[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Contexto del job | Comprueba que se puedan determinar el equipo y el ambiente a partir de JOB_NAME. |
| Nombre obligatorio | Comprueba que MS_NAME no esté vacío. |
| Tiempo de espera | Solo acepta 15, 20 o 30 minutos; un valor desconocido detiene la ejecución. |
| Formato de los nombres | Valida el nombre del deployment, el equipo/namespace y el ambiente antes de ejecutar comandos en AKS. |
| Autenticación y acceso | Inicia sesión en Azure con la credencial del equipo y ambiente, y obtiene las credenciales del clúster AKS. |
| Reinicio | Ejecuta el reinicio del deployment en el namespace del equipo. |
| Disponibilidad | Espera a que termine el rollout dentro del tiempo seleccionado. |

Si alguna validación u operación falla, Jenkins detiene el pipeline y muestra el error en la consola. El workspace se limpia al finalizar.

## 10. Antes de ejecutar[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

- Confirma que estás en el job del equipo y ambiente correctos.
- Verifica que MS_NAME sea el nombre exacto de un deployment existente en ese namespace.
- Coordina el reinicio con los responsables del servicio y del cambio cuando corresponda.
- Elige un tiempo de espera acorde con el tiempo habitual de arranque del microservicio.

## 11. Resultado esperado[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

El pipeline solicita el reinicio del deployment y espera a que Kubernetes confirme la disponibilidad del rollout. Una ejecución satisfactoria termina con el mensaje de que el deployment se reinició correctamente y está disponible.

ROLLOUT_TIMEOUT limita la espera del rollout; no representa necesariamente la duración total del job. Si la espera falla, el reinicio puede haber comenzado igualmente. Revisa el estado del deployment en AKS antes de repetir la ejecución. El pipeline no realiza un rollback automático.

## 12. Posibles errores[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUÉ HACER |
| --- | --- | --- |
| No se puede determinar el equipo o ambiente. | El nombre del job no permite resolver el contexto requerido. | Revisa que ejecutaste el job correcto y solicita revisar su configuración. |
| MS_NAME está vacío o tiene un formato inválido. | Falta el nombre o no cumple las reglas de Kubernetes aplicadas por el pipeline. | Ingresa el nombre exacto del deployment con minúsculas, números y guiones. |
| ROLLOUT_TIMEOUT no es válido. | El valor recibido no coincide con las opciones disponibles. | Selecciona 15, 20 o 30 minutos y ejecuta de nuevo. |
| Falla la autenticación en Azure. | La credencial del equipo y ambiente no permite iniciar sesión o acceder a la suscripción. | Solicita revisar la credencial y los permisos del service principal. |
| No se obtienen credenciales de AKS. | No se encuentra el clúster o el grupo de recursos, o faltan permisos de acceso administrativo. | Confirma el equipo y ambiente del job y solicita revisar el acceso al clúster. |
| Falla el reinicio. | El deployment no existe en el namespace o hay un problema de conexión o permisos. | Verifica el nombre, el namespace y el acceso al clúster. |
| El rollout no termina dentro del tiempo indicado. | El deployment no quedó disponible a tiempo o falló la consulta por permisos o conectividad. | Revisa el estado, los eventos y los pods del deployment antes de reintentar. |

## 13. Buenas prácticas[](55_Lineamiento%20de%20pipeline%20de%20reinicio%20de%20microservicios%20en%20Azure%20AKS.md)

- Confirma el equipo, ambiente y nombre del deployment antes de iniciar el reinicio.
- Ejecuta el reinicio durante una ventana apropiada para el servicio.
- Revisa la consola y confirma la disponibilidad del deployment al terminar.
- Si falla la espera, diagnostica el estado del deployment antes de volver a ejecutar el pipeline.
