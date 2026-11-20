---
title: "Lineamiento de pipeline de consulta de logs de Azure Functions"
module: "CoE Devops"
source_html: "68.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento de pipeline de consulta de logs de Azure Functions[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

## 1. Objetivo[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

El pipeline permite consultar y descargar los logs de una Azure Function desde Jenkins, usando Application Insights.

Esta ejecución esta pensada para obtener los registros recientes de traces, excepciones y requests de la Function App, sin modificar su configuración ni su estado de despliegue.

## 2. Alcance[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Este procedimiento aplica al:
- Equipo de desarrollo

**Ambientes soportados**

El pipeline puede ejecutarse para los siguientes ambientes:
- Desarrollo(Dev)
- Certificación (Cert)
- Producción (Prod)

## 3. ¿Cuándo usarlo?[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Usa este pipeline cuando:

- Necesitas revisar los logs recientes de una Azure Function.
- Requieres evidenciar un error, excepción o request fallido en un ambiente específico.
- Quieres confirmar si la Function App existe y esta emitiendo telemtría.
- Necesitas descargar traces, excepciones y requests para análisis o soporte.

**Nota**: Este pipeline es solo de consulta. No reinicia la Function App, no modifica configuraciones y no altera el despliegue.

## 4. Flujo del proceso[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/process_flow.png)

## 5. Ejecución del pipeline[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Para ejecutar el pipeline:
1. Ingresar el job de Jenkins correspondiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/execution_pipeline_1.png)

1. 

Seleccionar **Build with parameters**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/execution_pipeline_2.png)

2. 

Completar los parámetros solicitados.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/execution_pipeline_3.png)

3. 

Ejecutar el pipeline

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/execution_pipeline_4.png)

4. 

Revisar el resultado mostrado y descargar el archivo de logs generado.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/execution_pipeline_5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/execution_pipeline_6.png)

## 6. Ejemplo de ejecución[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

A continucación se muestra un ejemplo de una consulta exitosa.

**Parámetros**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/example_execution_1.png)

**Resultado**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-get-logs/example_execution_2.png)

## 7. Información solicitada[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Al ejecutar el pipeline, Jenkins solicita tres datos:
- **ENTORNO**: Ambiente donde se encuentra el microservicio.
- **NOMBRE_FUNCION**: Nombre de la función cuyos logs se desean consultar.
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

El equipo se determina automaticamente a partir del nombre del job de Jenkins. El pipeline consulta la Function App y obtiene la telemetría desde **Application Insights** asociado.

## 8. Validaciones del pipeline[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Antes de mostrar el resultado, el pipeline realiza automáticamente las siguientes validaciones:

| VALIDACIÓN | DESCRIPCIÓN |
| --- | --- |
| Ambiente válido | Verifica que el ambiente seleccionado corresponda a uno de los ambientes soportados. |
| Nombre de la función | Comprueba que el parámetro **NOMBRE_FUNCION** no este vacío. |
| Ventana de tiempo valida | Verifica que el valor de **HORAS_LOGS** corresponda a una de las opciones permitidas. |
| Autenticación en Azure | Inicia sesión con la credencial del equipo y ambiente. |
| Existencia de la Function App | Comprueba que exista el servicio de Azure Functión en el grupo de recursos correspondiente. |
| Existencia de Application Insights | Verifica que exista el recurso de Application Insights en el mismo grupo de recursos. |
| Obtención de logs | Consulta traces, excepciones y requests de la Function App en la ventana de tiempo seleccionada. |
| Archivado de evidencias | Guarda el archivo *.txt* generado como artefacto del build cuando la consulta es exitosa. |

Si alguna validación falla, el pipeline finalizará mostrando el mensaje correspondiente.

## 9. Antes de ejecutar[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Antes de presionar **Ejecución**, valida lo siguiente:
- Seleccionaste el ambiente correcto.
- Estas en el job correcto de Jenkins para el equipo responsable de la función.
- El nombre de la función corresponde exactamente al segmento usado en ***FN-[equipo]-[NOMBRE_FUNCION]>-[ambiente]***.
- La ventana de tiempo cubre el periodo en el que ocurrió el incidente.
- La consulta fue solicitada por una necesidad valida de soporte, auditoria o diagnostico.

## 10. Resultado esperado[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

Si la información es correcta, Jenkins generará un archivo de logs con la telemetría de Application Insights.

El archivo se nombra con el formato:
- FN-[equipo]-[NOMBRE_FUNCION]-[ambiente]-logs.txt

El archivo queda disponible como artefacto del build para su descarga.

Cada línea de log usa el formato:
- timestamp | tipo | nivel | operación | mensaje

Los tipos de registro incluidos son:
- **TRACE**: mensajes emitidos por la función.
- **EXCEPTION**: excepciones capturadas.
- **REQUEST**: solicitudes procesadas, con código de resultado y duración.

La consola permite identificar:
- El entorno seleccionado.
- El nombre de la función consultada.
- La ventana de tiempo utilizada.
- El equipo asociado al job.
- La Function App y el Application Insights encontrados.
- La cantidad de registros guardados.

**Importante**: El pipeline no modifica la Function App ni Application Insights; únicamente consulta y descarga logs. La consulta esta limitada a 50.000 registros. Si no existe la Function App, no existe Application Insights o no hay logs en la venta seleccionada, se detiene la ejecución mostrando un mensaje de advertencia o error y no genera el archivo de logs.

## 11. Posibles errores[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

| SITUACIÓN | QUÉ SIGNIFICA | QUÉ HACER |
| --- | --- | --- |
| El entorno está vacío o no es válido. | No se seleccionó un ambiente permitido. | Selecciona un entorno disponible y ejecuta nuevamente. |
| El nombre de la función está vacío. | No se ingreso el nombre de la función. | Ingresa un nombre válido y ejecuta nuevamente. |
| La ventana de tiempo no es válida. | El valor de **HORAS_LOGS** no corresponde a una opción permitida. | Selecciona una de las ventanas disponibles y ejecuta nuevamente. |
| No se encontró la Function App. | No existe la Function App en el grupo de recursos dle ambiente seleccionado. | Verifica el nombre de la función, el ambiente y que el recurso este desplegado. |
| No se encontró Application Insights. | No existe el recurso de Application Insights correspondiente. | Confirma que Application Insights este provisionado para el equipo y ambiente. |
| No se obtuvieron logs. | La Function App no tiene traces, excepciones ni requests en la ventana consultada. | Amplia la ventana de tiempo o verifica que la función este emitiendo telemetría. |
| Error de autenticación en Azure. | No se pudo iniciar sesión con la credencial del equipo y ambiente. | Verificar la credencial de Azure utilizada y sus permisos. |

## 12. Buenas prácticas[](68_Lineamiento%20de%20pipeline%20de%20consulta%20de%20logs%20de%20Azure%20Functions.md)

- Confirma el ambiente antes de ejecutar la consulta.
- Usa el nombre exacto de la función.
- Selecciona la menor ventana de tiempo que cubra el incidente para facilitar la revisión.
- Descarga y conserva el archivo de logs solo cuando sea necesario para soporte o auditoría.
- No compartas los logs fuera de los canales autorizados, especialmente si contienen datos sensibles.
