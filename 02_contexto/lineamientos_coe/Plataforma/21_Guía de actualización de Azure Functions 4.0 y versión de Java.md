---
title: "Guía de actualización de Azure Functions 4.0 y versión de Java"
module: "Plataforma"
source_html: "21.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Guía de actualización de Azure Functions 4.0 y versión de Java[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Mayron Curay | 21 de agosto de 2024 | 1.0 |
| Mayron Curay | 05 de marzo de 2025 | 1.5 |

## Introducción[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Microsoft ha anunciado el fin de soporte para Azure Functions versión 3.x, con fecha límite del 13 de diciembre de 2022. Adicionalmente, la extensión de Azure Cosmos DB v3.x será retirada el 31 de agosto de 2024. Es imperativo actualizar todas las aplicaciones de funciones al entorno de ejecución 4.x para garantizar el soporte continuo y aprovechar las mejoras de rendimiento y seguridad.

Este documento proporciona una guía paso a paso para realizar la migración de Azure Functions 3.x a 4.x, así como la actualización correspondiente de la versión de Java.

## Alertas de riesgo[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

### Fin de soporte para Azure Functions 3.x[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

- **Fecha crítica**: 13 de diciembre de 2022
- **Impacto**: Microsoft no brindará soporte a los clientes que se ejecuten en versiones 2.x y 3.x
- **Acción requerida**: Migración inmediata a Azure Functions 4.x
- [Más información sobre la migración](https://learn.microsoft.com/en-us/azure/azure-functions/migrate-version-3-version-4)

### Retiro de la extensión Azure Cosmos DB v3.x[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

- **Fecha crítica**: 31 de agosto de 2024
- **Impacto**: Azure Cosmos DB dejará de proporcionar mantenimiento y soporte técnico para esta extensión
- **Acción requerida**: Migrar a la versión 4.x de la extensión
- [Guía de migración Cosmos DB v3.x a v4.x](https://learn.microsoft.com/es-es/azure/azure-functions/migrate-cosmos-db-version-3-version-4?tabs=isolated-process&pivots=programming-language-java)

### Cambios en configuración de CosmosDB[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Si su función utiliza Azure Cosmos DB, debe actualizar los atributos de enlace según la siguiente tabla:

| Atributo v3 | Atributo v4 | Descripción |
| --- | --- | --- |
| connectionStringSetting | connection | Configuración para conexión a la cuenta de Azure Cosmos DB |
| collectionName | containerName | Nombre del contenedor supervisado |
| leaseConnectionStringSetting | leaseConnection | Configuración para conexión al contenedor de concesión |

## Nuevas características[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Azure Functions 4.0 ofrece significativas mejoras:

| Característica | Descripción |
| --- | --- |
| Runtime moderno | Soporte para .NET 6, Node.js 16, Java 11/17, Python 3.7-3.9 |
| Rendimiento optimizado | Mayor velocidad de inicio y mejor throughput |
| Configuración simplificada | Mejoras en los archivos host.json y local.settings.json |
| Monitorización avanzada | Integración mejorada con Application Insights |
| Seguridad reforzada | Implementación de las últimas prácticas de seguridad |
| Extensiones actualizadas | Nuevas versiones de todas las extensiones de binding |
|  |  |

## Requisitos Previos[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

### Compatibilidad del entorno[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

- **Java**: Versión 11 o 17
- **Azure Functions Core Tools**: Versión 4.x
- **Azure CLI**: Última versión disponible

### Archivos a modificar[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

- **host.json**: Actualizar extensionBundle
- **pom.xml**: Actualizar dependencias y plugins
- **RELEASE.md**: Documentar la actualización

## Proceso de actualización[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

### Paso 1: Modificacion del código[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Se deberán modificar 3 archivos del proyecto desplegado en el ambiente respectivo con los valores de runtime 4.*

- host.json
- pom.xml
- RELEASE.md

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen1.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen2.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen3.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen4.png)

### Paso 2: Actualización del Runtime & Java[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Se ha construido el pipeline "**afn-version-upgrade**" en Jenkins que facilita la manera en que los líderes técnicos (LTs) y desarrolladores pueden actualizar sus Funciones de Azure y también regresar a una versión previa sin la necesidad de tener privilegios avanzados.

La ruta de acceso del Pipeline es el siguiente:

![Acceso a Jenkins](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen5.png)

*Solo para el ejemplo se ha usado el team “**Genesis**”.
Cada responsable deberá localizar su respectivo ""**Team**"", directorio de ambiente "**_dev**" y sub-directorio "**Tools**"*

#### Configuración de Parámetros[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Este paso es obligatorio antes de ejecutar el pipeline.

![Configuración de parámetros](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen6.png)

Se deben proporcionar los siguientes parámetros:

- **TEAM**: Nombre del equipo/proyecto. Automaticamente será pre-cargado.

- **ACTION**: Acción a realizar. “Listar” obtiene las versiones de Runtime y Java en la función. “Upgrade” se encarga de actualizar la función a la versión deseada. Puede usar la misma opción para volver a una versión anterior.

- **AFN_NAME**: Complente unicamente el nombre del contexto del la Azure Function. No considerar el prefijo “FN”, el nombre del “team” ni el sufijo “env”.
    Ejemplo: **FN-genesis-security-dev** -> tomar el nombre "**security**"

- **AFN_RUNTIME_VERSION**: Nueva versión del runtime de Azure Functions. Elegir entre las opciones disponibles. 

- **AFN_JAVA_VERSION**: Nueva versión de Java para la función de Azure. Elegir entre las opciones disponibles

#### Ejecutar el Pipeline[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

##### El resultado de la ejecución del pipeline "afn-version-upgrade"[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

- Hacer clic en "Build"
- Esperar a que finalice la ejecución
- Verificar resultado exitoso en la salida del pipeline

![Resultado de ejecución](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen7.png)

### Paso 3: Validación de cambios[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Una vez completada la ejecución, se puede validar desde el portal de Azure que la Azure Function fue actualizada de manera exitosa a las versiones de Runtime y Java seleccionadas 

![Resultado Runtime Version 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen8.png)

![Resultado Java Version 17](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen9.png)

### Paso 4: Redesplegar la Azure Function[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

- Acceder al pipeline específico de la función
- Ejecutar el despliegue siguiendo el proceso estándar

![Pipeline de despliegue](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen10.png)

### Paso 5: Verificación post-actualización[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Después de la actualización, verifique en el portal de Azure:

1. Que la versión de runtime sea ~4
2. Que la versión de Java sea la seleccionada (11 o 17)
3. Que la función esté en estado "Running"
4. Ejecutar la función

## Actualización utilizando AZ CLI (opcional)[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

### Actualización de Azure Function Runtime[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

A continuación, un guía paso a paso de cómo utilizar los comandos proporcionados para actualizar una Azure Function a la versión 4.0, asegurando la configuración correcta y estableciendo la versión de Java adecuada. 

**Nota**: Este método requiere permisos RBAC a nivel de Grupo de Recursos.

### Verificar la configuración actual[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

```
```

```
```

| 1 2 3 4 5 | # Mostrar configuración básica az functionapp config appsettings list --name {{afn_name}} --resource-group {{resource_group}} --output table  # Mostrar configuración detallada az functionapp config show --name {{afn_name}} --resource-group {{resource_group}} |
| --- | --- |

#### Actualizar versión del runtime[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

```
```

```
```

| 1 | az functionapp config appsettings set --settings FUNCTIONS_EXTENSION_VERSION=~4 --name {{afn_name}} --resource-group {{resource_group}} |
| --- | --- |

#### Actualizar versión de Java[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

```
```

```
```

| 1 | az functionapp config set --linux-fx-version "JAVA\|17" --name {{afn_name}} --resource-group {{resource_group}} |
| --- | --- |

#### Reiniciar la función[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

```
```

```
```

| 1 | az functionapp restart --name {{afn_name}} --resource-group {{resource_group}} |
| --- | --- |

## Solución de problemas[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

### Error común: AZFD0005[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

El error AZFD0005 aparece cuando la configuración de Azure Functions no está alineada correctamente con el entorno de ejecución o hay incompatibilidades entre las versiones.

Según ha confirmado Microsoft, el error AZFD0005 puede seguir apareciendo en el portal incluso después de haber resuelto el problema subyacente. Esto se debe a que Azure almacena el historial de errores en una tabla de la cuenta de almacenamiento asociada.

![Error AZFD0005](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/imagen12.png)

**Solución**:

1. Se puede corregir accediendo a la cuenta de almacenamiento que está asociada a la aplicación de función y borrando la tabla

**Nota**: "AzureFunctionsDiagnosticEventsDATEHERE"

### Error común: Extensiones incompatibles[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

Si recibe un error relacionado con extensiones incompatibles:

![Error de extensiones](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/update-azure-function-4.0-java/Imagen11.png)

**Solución**:
1. Revisar el archivo `host.json` y actualizar la versión de extensionBundle:

```
```

```
```

| 1 2 3 4 5 6 7 | {   "version": "2.0",   "extensionBundle": {     "id": "Microsoft.Azure.Functions.ExtensionBundle",     "version": "[4.*, 5.0.0)"   } } |
| --- | --- |

1. 

Actualizar las dependencias en `pom.xml`:

```
```

```
```

| 1 2 3 4 5 | <dependency>     <groupId>com.microsoft.azure.functions</groupId>     <artifactId>azure-functions-java-library</artifactId>     <version>3.0.0</version> </dependency> |
| --- | --- |

2. 

Redesplegar la función

## Preguntas frecuentes[](21_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Functions%204.0%20y%20versi%C3%B3n%20de%20Java.md)

**¿Puedo volver a la versión anterior si hay problemas?**
- Sí, utilizando el mismo pipeline de Jenkins con los valores originales.

**¿La actualización causa tiempo de inactividad?**
- Sí, durante el reinicio de la función. Planifique la actualización en horarios de baja carga.

**¿Necesito cambios en el código además de la configuración?**
- Posiblemente, especialmente si utiliza extensiones de CosmosDB u otras extensiones que hayan cambiado entre versiones.

**¿Qué versión de Java es recomendada?**
- Java 17 es recomendada para aprovechar las últimas mejoras en rendimiento y seguridad.

**¿Cómo puedo diagnosticar problemas si la función no se inicia después de la actualización?**
- Revise los logs de la aplicación en el portal de Azure o use el comando `az functionapp logs tail` para diagnosticar problemas específicos.

**¿El error AZFD0005 siempre está relacionado con versiones incompatibles?**
- No siempre. También puede deberse a problemas de configuración de red, permisos insuficientes o problemas temporales con el host de Azure Functions.

**¿Por qué el error AZFD0005 persiste en el portal aunque la función esté funcionando correctamente?**
- Azure almacena el historial de errores en tablas de la cuenta de almacenamiento. Incluso después de resolver el problema, la última entrada de error puede seguir mostrándose hasta que se elimine la tabla de diagnóstico correspondiente.

**¿Eliminar la tabla de diagnóstico afecta el funcionamiento de la función?**
- No. Eliminar la tabla de diagnóstico solo borra el historial de errores. La tabla se recreará automáticamente, pero sin los errores históricos.
