---
title: "Nomenclatura Credenciales Jenkins"
module: "CoE Devops"
source_html: "28.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Nomenclatura Credenciales Jenkins[](28_Nomenclatura%20Credenciales%20Jenkins.md)

Fecha: 22-08-2023 17:25

En el siguiente documento se detalla la nomenclatura establecida para el registro de credenciales en Jenkins, el cual esta dirigido a Líderes Técnicos, equipo de Ingenieria y Operaciones. 

# Nomenclatura ID de credenciales en Jenkins[](28_Nomenclatura%20Credenciales%20Jenkins.md)

Para registrar credenciales en Jenkins, se debe seguir el siguiente estandar por tipo de credencial:
|Tipo de credencial|Nomenclatura ID credencial|Leyenda|Descripción|
|-|-|-|-|
|Azure Service Principal|azure-oauth-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Service Principal para la generación del TOKEN para el consumo por Oauth de las API|
|Azure Service Principal|azure-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Service Principal para el despliegue en la suscripción de Azure|
|Azure Service Principal|azure-kv-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Service Principal para el despliegue de Config Server y manejo de credenciales (lectura/escritura) en Key Vault|
|Username with Password|azure-webapps-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Usuario y contraseña para despliegue de aplicación front en Service Principal *(Deprecado)*|
|Secret Test|azure-blob-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Credencial del tipo texto para despliegue de aplicación front en Blob Storage + CDN|
