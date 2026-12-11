---
title: "Pipeline copia de secretos entre KeyVault"
module: "CoE Devops"
source_html: "90.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline copia de secretos entre KeyVault[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

Fecha: 22-07-2021 09:44

El propósito de este documento es guiar en el uso del Pipeline para copiar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran copiar secretos de keyyvault entre ambientes

## # CONTROL DE VERSIONES DEL DOCUMENTO[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|22/07/2021|Versión inicial|Alexis Huarac|
​

### # 1. Propósito[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

El propósito de este documento es guiar en la configuración y uso del Pipeline para copiar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran copiar secretos de keyyvault entre ambientes

### 2. Requisitos[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

- [Accesos a bitbucket para la actualización de fuentes](https://ad-tdp.azurewebsites.net/lineamientos/devops/solicitud-de-accesos2)
- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline kv-secrets-copy en los tres ambientes (dev, cert y prod)

**Nota: El pipeline kv-secrets-copy se encuentra en la carpeta tools dentro de las carpetas individuales por ambiente dev, cert y prod  **      

### 3. Alcance de funcionalidad requeridas[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

- [Lineamiento Plataforma: Configuraciones en Keyvault](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

### 3. Flujo del pipeline[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

- Pipeline [team]_dev/Tools/kv-secrets-copy :
Este pipeline solo es informativo

- Pipeline [team]_cert/Tools/kv-secrets-copy :

#### La ejecución del pipeline en el ambiente de certificación copia los secretos(llave y valor) del keyvault de dev hacia cert[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/devopsDiagrams.png)

- Pipeline [team]_prod/Tools/kv-secrets-copy : 

#### La ejecución del pipeline en el ambiente de producción copia los secretos(llave y valor) del keyvault de cert hacia prod[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/devopsDiagrams-KV-cert-prod.png)

Nota:
* [team] : Es el nombre de la carpeta en jenkins que usa la mesa
* La ejecución de este pipeline solo copia los secretos que no se encuentren en el keyvault destino

### 4. Ejecución del pipeline[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

Ubicarse en el pipeline kv-secrets-copy y seleccionar la opción **"Construi ahora"**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/pipelineCopiarSecretos.png)

### 5. Siguiente paso[](90_Pipeline%20copia%20de%20secretos%20entre%20KeyVault.md)

Una vez ejecutado el pipeline se debe de realizar la actualización de los secretos, utlizar el siguiente Modelo Operativo para realizar la actualización de secretos: [Pipeline Actualización de Secretos en Keyvault](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/pipeline-actualizar-secretos-en-keyvault)
