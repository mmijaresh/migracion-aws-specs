---
title: "Lineamiento de pipeline de consulta de logs de microservicios en Azure AKS"
module: "CoE Devops"
source_html: "43.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de consulta de logs de microservicios en Azure AKS[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

## 1. Objetivo[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

El pipeline permite consultar y descargar los logs de un microservicio desplegado en Azure Kubernetes Service (AKS) desde Jenkins.

Esta ejecución esta pensada para obtener los logs recientes de los pods del microservicio, sin modificar el despliegue ni el estado del cluster.

## 2. Alcance[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Este procedimiento aplica al:
- Equipo de Desarrollo

**Ambientes soportados**

El pipeline puede ejecutarse para los siguientes ambientes:
- Desarrollo (Dev)
- Certifiación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Usa este pipeline cuando:
- Necesitas revisar los logs recientes de un microservicio en AKS.
- Requieres evidenciar un error o comportamiento inesperado en un ambiente.
- Quieres confirmar si el microservicio tiene pods en ejecución.
- Necesitas descargar los logs de todos los pods asociados al microservicio para análisis o soporte.

## 4. Flujo del proceso[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/process_flow.png)

## 5. Ejecución del pipeline[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Para ejecutar el pipeline:
1. Ingresa el job de Jenkins correspondiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/execution_pipeline_1.png)

1. 

Seleccionar **Build with Parameters**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/execution_pipeline_2.png)

2. 

Completar los parámetros solicitados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/execution_pipeline_3.png)

3. 

Ejecutar el pipeline.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/execution_pipeline_4.png)

4. 

Revisar el resultado mostrado y descargar los archivos de logs generados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

A continuación se muestra un ejemplo de una consulta exitosa.

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/example_execution_1.png)

**Resultado**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/pipeline-ms-get-logs/example_execution_2.png)

## 7. Información solicitada[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Al ejecutar el pipeline, Jenkins solicita tres datos:
- **ENTORNO**: Ambiente donde se encuentra el microservicio.
- **NOMBRE_MICROSERVICIO**: Nombre del microservicio cuyos logs se desean consultar.
- **HORAS_LOGS**: Ventana de tiempo de los logs a consultar.

Los entornos disponibles son:
- Desarrollo
- Certificación
- Producción

Las ventanas de tiempo disponibles son:
- 1 hora
- 7 horas
- 24 horas
- 36 horas
- 72 horas

El equipo se determina automáticamente a partir del nombre del job de Jenkins. El pipeline consulta los pods con la etiqueta **app=[NOMBRE_MICROSERVICIO]** en el namespace del equipo.

## 8. Validaciones del pipeline[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Antes de mostrar el resultado, el pipeline automáticamente las siguientes validaciones:

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Ambiente válido. | Verifica que el ambiente seleccionado corresponda a uno de los ambientes soportados. |
| Nombre del microservicio. | Comprueba que el parámetro **NOMBRE_MICROSERVICIO** no este vacío. |
| Ventana de tiempo valida. | Verifica que el valor de **HORAS_LOGS** corresponda a una de las opciones permitidas. |
| Autenticación en Azure | Inicia sesión con la credencial del equipo y ambiente. |
| Acceso al cluster AKS. | Inicia sesión con la credencial del equipo y ambiente. |
| Existencia de pods. | Busca pods con el nombre del microservicio, en el namespace del equipo. |
| Obtención de logs. | Recupera los logs de cada pod encontrado según la venta de tiempo seleccionada. |
| Archivado de evidencias. | Guarda los archivos *.txt* generados como artefactos del build cuando la consulta es exitosa. |

Si alguna validación falla, el pipeline mostrando el mensaje correspondiente.

## 9. Antes de ejecutar[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Antes de presionar **Ejecución**, valida lo siguiente:
- Seleccionaste el ambiente correcto.
- Estas en el job correcto de Jenkins para el equipo responsable del microservicio.
- El nombre del microservicio corresponde exactamente a la etiqueta *app* de los pods en AKS.
- La ventana de tiempo cubre el periodo en el que ocurrió el incidente.
- La consulta fue solicitada por una necesidad válida de soporte, auditoría o diagnóstico.

## 10. Resultado esperado[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

Si la información es correcta, Jenkins mostrará los pods encontrados y generará un arhivo de logs por cada pod.

Cada archivo se nombra con el formato:
- [nombre-del-pod]-pod-[número].txt

Los archivos quedan disponibles como artefactos del build para su descarga.

La consola permite identificar:
- El entorno seleccionado.
- El nombre del microservicio consultado.
- La ventana de tiempo utilizada.
- El equipo asociado al job.
- Los pods encontrados.
- La generación de los archivos de logs.

**Importante**: El pipeline no modifica el cluster ni el microservicio, únicamente consulta y descarga logs. Si no existen pods con la etiqueta indicada, el build queda en estado **UNSTABLE** y no genera archivos de logs.

## 11. Posibles errores[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUÉ HACER |
| --- | --- | --- |
| El entorno está vacío o no es válido. | No se seleccionó un ambiente permitido. | Selecciona un entorno disponible y ejecuta nuevamente. |
| El nombre del microservicio está vacío. | No se ingresó el nombre del microservicio. | Ingresa un nombre válido y ejecuta nuevamente. |
| La ventana de tiempo no es válida. | El valor de **HORAS_LOGS** no corresponde a una opción permitida. | Selecciona una de las ventanas disponibles y ejecuta nuevamente. |
| No se encontró la aplicación. | No existen pods con la etiqueta **app** igual al nombre ingresado en el namespace del equipo. | Verifica el nombre del microservicio, el ambiente y que el servicio este desplegado. |
| Error de autenticación en Azure. | No se pudo iniciar sesión con la credencial del equipo y ambiente. | Verificar la credencial de Azure utilizada y sus permisos. |
| Error al obtener credenciales de AKS. | No se encontró el cluster o el resource group correspondiente. | Confirma que el cluster exista y que el job corresponda al equipo correcto. |

## 12. Buenas prácticas[](54_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20microservicios%20en%20Azure%20AKS.md)

- Confirma el ambiente antes de ejcutar la consulta.
- Usa el nombre exacto del microservicio.
- Selecciona la menor ventana de tiempo que cubra el incidente para facilitar la revisión.
- Descarga y conserva los archivos de logs solo cuando sean necesarios para soporte o auditoría.
- No compartas los logs de los canales autorizados, especialmente si contienen datos sensibles.
