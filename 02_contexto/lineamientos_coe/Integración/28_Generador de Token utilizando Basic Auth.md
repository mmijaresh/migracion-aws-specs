---
title: "Generador de Token utilizando Basic Auth"
module: "Integración"
source_html: "28.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Generador de Token utilizando Basic Auth[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

En este documento se presenta los aspectos generales de seguridad a tener en cuenta al invocar el API generador de token a travez de una autenticación "Basic Auth".

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 13/01/2022 | Versión inicial | Bryan Fabian Julca/Alex Mancilla |
|  |  |  |  |

# 2. Propósito[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

En este documento se presenta los aspectos generales de seguridad a tener en cuenta al momento de utilizar el client_id y el secret_id de una aplicación invocando el generador de Token utilizando "Basic Auth".

# 3. Encriptado secret_id[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

El estándar de cifrado avanzado (AES) es un algoritmo de cifrado simétrico, El motor AES requiere un texto sin formato y una clave secreta para el cifrado y la misma clave secreta se usa nuevamente para descifrarlo.

## 3.1 Utilizar Secret Key y Initialization Vector previamente registrado en APIMNGR y cuyos valores estan resguardados en Azure Key Vault Encriptar el secret_id[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

Utilizando alguna pagina como [https://www.javainuse.com/aesgenerator](https://www.javainuse.com/aesgenerator) ingresando el valor  "Initialization Vector" y "Secret Key" utilizado en el APIMNGR se encriptara el secret_id, la cadena encriptada es el que se utilizara desde las aplicaciones.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-gen-using-basic-aut/AES_TOOLS_ENCRYPT.JPG)

## 3.2 Invocar al Generador Token Usando Basic Auth[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

Los proveedores de servicios en la nube ofrecen múltiples configuraciones y funciones. Las configuraciones incorrectas o las configuraciones que se dejan desatendidas pueden resultar en grandes amenazas a la seguridad. Puede actuar como un punto de entrada para ataques contra arquitecturas Serverless.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-gen-using-basic-aut/AES_POSTMAN.JPG)

## 3.3 El generador de token desencriptará el secret_id internamente[](28_Generador%20de%20Token%20utilizando%20Basic%20Auth.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-gen-using-basic-aut/AES_APIMNGR_POLICIES.JPG)
