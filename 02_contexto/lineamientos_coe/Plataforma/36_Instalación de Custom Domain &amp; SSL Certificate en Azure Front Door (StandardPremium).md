---
title: "Instalación de Custom Domain &amp; SSL Certificate en Azure Front Door (Standard/Premium)"
module: "Plataforma"
source_html: "36.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Instalación de Custom Domain & SSL Certificate en Azure Front Door (Standard/Premium)[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Mayron Curay | 25 de septiembre de 2025 | 1.5 |

La configuración de un **Custom Domain** y un **Certificado SSL** en **Azure Front Door (Standard)** es fundamental para garantizar:

- **Seguridad:** El tráfico entre los clientes y Azure Front Door viaja cifrado mediante **TLS/SSL**, evitando ataques de intermediario (MITM) y robo de datos sensibles.
- **Confianza del usuario:** Los navegadores reconocen el dominio como seguro (candado HTTPS), mejorando la experiencia del usuario final.
- **Cumplimiento normativo:** Muchas regulaciones (ej. GDPR, PCI-DSS) exigen el uso de cifrado en tránsito para proteger la información.
- **Escalabilidad y disponibilidad global:** La terminación TLS en el **Point of Presence (PoP)** más cercano al cliente reduce la latencia y mejora el rendimiento.
- **Automatización de la gestión de certificados:** Mediante **Azure Key Vault**, se centraliza la administración, rotación y renovación de certificados.

---

## Requisitos Previos[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

Antes de realizar la configuración, asegúrese de contar con:

- **Instancia de Azure Front Door (Standard) ya creada**.

- **Valor de URL Endpoint** en la sección manager del Azure Front Door.
   

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_12.png)

- 

**Registro DNS tipo CNAME** en la Zona DNS del Dominio con el valor de la **URL Endpoint de Frontdoor**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_xx.png)

**URL:** [Referencia oficial Microsoft](https://learn.microsoft.com/en-us/azure/frontdoor/custom-domain)

---

## Pasos de Implementación[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

### Importar certificado SSL en Azure Key Vault y Managed Identity en Azure Front Door[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

1. 

Asegurarse de que el certificado contenga:

  - **Clave privada**
  - **Password de importación**

2. 

Importar el certificado **.pfx** al **Azure Key Vault**.
   

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_01.png)

3. 

Validar que la versión del certificado esté activa y disponible para su uso.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_02.png)

4. 

Habilitar Managed Identity en Azure Front Door

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_03.png)

5. 

Asignar permisos de acceso para Secretos y Certificados  en **Azure Key Vault** con acceso a las acciones **Get** y **List** para la Managed Indentity de Azure Front Door.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_00.png)

---

### Importar Certificado en Azure Front Door[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

1. 

Ubicar la opción Secugurar/Secretos y agregar el certificado alojado en Azure Key Vault

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_05.png)

2. 

Verificar que se haya agregado correctamente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_06.png)

---

### Asociar Endpoint con Dominio Personalizado[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

1. Ingresar al **recurso de Azure Front Door**.
2. Ir a **Dominios**.
3. 

Seleccione **+ Agregar Dominio**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_04.png)

4. 

Ingresar el **nombre del dominio personalizado** (ejemplo: `ww2.genesiswebapps.net`).

5. 

Elegir **Traer su propio certificado (BYOC)**.

6. 

Seleccionar el **Key Vault** y la versión del certificado cargado.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_07.png)

7. 

Asociar **Endpoint** con dominio recientemente habiliado asi como la **Ruta** que aparece por defecto.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_08.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_09.png)

8. 

Finalmente, verificar que la asociación se haya realizado correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_10.png)

---

### Validar Implementación[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

- Esperar a que la propagación de la configuración finalice (puede tardar hasta 20 minutos).
- Acceder al dominio personalizado en el navegador (ejemplo: `https://ww2.genesiswebapps.net`).
- 

Verificar:

  - El certificado SSL aparece como **válido y emitido para el dominio**.
  - El tráfico se enruta correctamente a través de **Azure Front Door**.
  - No existen errores de redirección o advertencias de seguridad.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-front-door/ssl-customdomain/ima_afd_ssl_11.png)

---

## Consideraciones de Seguridad[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

- Mantener el **ciclo de vida de certificados** automatizado para evitar vencimientos.
- Usar **Azure Key Vault con rotación automática** cuando sea posible.
- Limitar permisos de acceso en Key Vault estrictamente a **Azure Front Door y administradores autorizados**.

---

## Flujo Arquitectónico[](36_Instalaci%C3%B3n%20de%20Custom%20Domain%20%26amp%3B%20SSL%20Certificate%20en%20Azure%20Front%20Door%20%28StandardPremium%29.md)

- Cliente accede al **dominio personalizado** con HTTPS.  
- La conexión TLS termina en **Azure Front Door** con el **certificado SSL en Key Vault**.  
- Azure Front Door valida y enruta la solicitud hacia el origen correspondiente.  
- La respuesta se devuelve al cliente con **cifrado TLS** activo.  

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 | +-----------------------------+            \|       Cliente (Browser)      \|            \|   https://www.midominio.com  \|            +--------------+---------------+                           \|                           v  (TLS)           +---------------+----------------+           \|    Azure Front Door (AFD)      \|           \|  - Endpoint personalizado      \|           \|  - Certificado SSL (Key Vault) \|           \|  - WAF / Rules Engine          \|           +---------------+----------------+                           \|                (Tráfico seguro y filtrado)                           \|                           v           +---------------+----------------+           \|    Origen (Azure Storage,      \|           \|    App Service, Container App) \|           +--------------------------------+ |
| --- | --- |

---
