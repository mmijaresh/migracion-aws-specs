---
title: "Pipeline Actualizar secretos en KeyVault"
module: "CoE Devops"
source_html: "89.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Actualizar secretos en KeyVault[](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

Fecha: 23-07-2021 16:03

El propósito de este documento es guiar en el uso del Pipeline para actualizar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran actualizar secretos de azure keyyvault.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|22/07/2021|Versión inicial|Alexis Huarac|
​

### # 1. Propósito[](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

El propósito de este documento es guiar en el uso del Pipeline para actualizar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran actualizar secretos de azure keyyvault.

### 2. Requisitos[](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

- [Accesos a bitbucket para la actualización de fuentes](https://ad-tdp.azurewebsites.net/lineamientos/devops/solicitud-de-accesos2)

- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline kv-secrets-update en los tres ambientes (dev, cert y prod)

**Nota: El pipeline kv-secrets-update se encuentra en la carpeta tools dentro de las carpetas individuales por ambiente dev, cert y prod  **      

### 3. Alcance de funcionalidad requeridas[](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

- [Lineamiento Plataforma: Configuraciones en Keyvault](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

### 3. Flujo del pipeline[](89_Pipeline%20Actualizar%20secretos%20en%20KeyVault.md)

1. Ingresar al pipeline kv-secrets-update que se encuentra en la carpeta tols dentro de cada carpeta individual ([team]_dev/Tools/kv-secrets-update)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secrets-keyvault/UpdateSecret.png)

1. Ingresar al log de la ejecución y posicionarse hasta la sección "**Descargar archivo de secretos**" y hacer click para descargar el archivo properties con todas las keys del Keyvault por ambiente seleccionado
2. Abrir el archivo properties descargado y actualizar las keys con los valores correctos como se muestra en la siguiente imagen
3. Una vez finalizado la actualización del archivo, dirigirse nuevamente en el log de la ejecución y seleccionar en la opción Input como se muestra en la siguiente imagen
4. Una vez finalizado la ejecución del job, los valores de los secretos ya se encuentran actualizados

Nota:
El archivo properties lista todas las keys activas de los secretos del Keyvault por ambiente
Solo actualizar las key que necesiten por cada pase
No ingresar salto de lineas en el archivo properties

Nota:
* [team] : Es el nombre de la carpeta en jenkins que usa la mesa
* La ejecución de este pipeline solo copia los secretos que no se encuentren en el keyvault destino
