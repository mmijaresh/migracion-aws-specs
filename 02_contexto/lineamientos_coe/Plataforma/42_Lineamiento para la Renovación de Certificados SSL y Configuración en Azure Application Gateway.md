---
title: "Lineamiento para la Renovación de Certificados SSL y Configuración en Azure Application Gateway"
module: "Plataforma"
source_html: "42.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Lineamiento para la Renovación de Certificados SSL y Configuración en Azure Application Gateway[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

---

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Mayron Curay | 25 de noviembre de 2024 | 1.0 |

Este lineamiento detalla el proceso para generar, configurar y gestionar certificados SSL individuales para los dominios en **Azure Application Gateway** y protengen las APIs en **Azure API Management:**

- apim-dev.telefonica.com.pe
- apim-cert.telefonica.com.pe
- apim.telefonica.com.pe

Los certificados se aplicarán en los siguientes Application Gateways dentro de la suscripción Genesis:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main.jpg)

## 1. Requisitos Previos[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

Antes de comenzar con el proceso de renovación del certificado, asegúrese de tener las siguientes herramientas y configuraciones listas:

- **OpenSSL:** Instala OpenSSL para generar claves privadas, CSR, y archivos .pfx.

- **Azure CLI:** Instala, configura y autentica al usuario con permisos de propietario o colaborador en la suscripción de Azure "Genesis". 

## - **Contraseñas Seguras:** Define contraseñas seguras para proteger las claves privadas y archivos `.pfx`.[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

## 2. Generación del CSR y Archivo PFX[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

### 2.1. Generación del CSR (Certificado de Solicitud)[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

Asegúrese de tener las claves privadas correspondientes para cada dominio.

1. 

Abra una terminal o consola y ejecute el siguiente comando para generar el archivo CSR:

```
```

```
```

| 1 | openssl req -new -newkey rsa:2048 -nodes -keyout <dominio>.key -out <dominio>.csr |
| --- | --- |

2. 

Reemplace `<dominio>` con el nombre del dominio correspondiente (por ejemplo, `apim-dev.telefonica.com.pe`). Se le solicitarán varios datos como el nombre de la organización, la unidad organizacional, la ubicación, etc. Asegúrese de ingresar los siguientes detalles específicos:

- **Common Name (CN)**: El nombre del dominio, por ejemplo, `apim-dev.telefonica.com.pe`.
  - **Organization (O)**: `Telefónica del Perú S.A.A.`
  - **Organizational Unit (OU)**: (Dejar en blanco o especificar unidad si aplica).
  - **Locality (L)**: `Lima`.
  - **Country (C)**: `PE` (Perú).

### 2.2. Obtención del Certificado de la Autoridad Certificadora[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

1. Se envía el archivo `.csr` generado a la Autoridad Certificadora para que emitan el certificado SSL renovado.
2. Se recine el certificado principal para cada dominio (apim-dev.crt, apim-cert.crt, apim.crt).
3. Se recibe la cadena de certificados intermedios (intermediate.crt).

### 2.3. Generación del Archivo .PFX[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

1. 

Para combinar el certificado `.cer` con la clave privada y generar un archivo `.pfx` (necesario para la configuración en Azure), ejecute el siguiente comando:

```
```

```
```

| 1 | openssl pkcs12 -export -out <dominio>.pfx -inkey <dominio>.key -in <dominio>.cer -certfile intermediate.crt -password pass:<contraseña-segura> |
| --- | --- |

2. 

Reemplace `<dominio>` con el nombre del dominio correspondiente y `<contraseña-segura>` con una contraseña segura que protegerá el archivo `.pfx`.

Este comando generará el archivo `.pfx` que combina la clave privada, el certificado y el certificado intermedio (`intermediate.crt`), y estará protegido por la contraseña que se especifique.

---

## 3. Importación del Certificado PFX en Azure Application Gateway[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

### 3.1. Ingreso a Azure Portal[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

- Inicie sesión en el **Azure Portal**.
- Navegar en cada **Azure Application Gateway** correspondiente (por ejemplo, `APPGW-genesis-apim-dev`, `APPGW-genesis-apim-cert`, o `APPGW-genesis-apim-prod`).

### 3.2. Actualización del Certificado PFX[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

- En el **Azure Portal**, seleccione **"Listeners"** en el menú de la izquierda dentro de su Application Gateway.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-ssl-1.jpg)

- Se dirige a la pestaña **Listener TLS certificates** para listar los certificados en el Azure Application Gateway

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-ssl-2.jpg)

- Ubica el bonton con tres puntes en el nombre del certifcado actual y se le abrirá una nueva ventana.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-ssl-3.jpg)

- Seleccion el tipo de certificado para importar: **Upload a certificate** y elige la ruta del archivo `.pfx`. En la caja de texto ingresa la clave segura utilizado para generar el certifcado en formato `.pfx`. 

- Haga clic en **"Save"** para guardar los cambios.

---

## 4. Envío de los Archivos al Equipo de Seguridad Corporativa para Configuración en Cloudflare[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

### 4.1. Preparación de los Archivos para Enviar a Seguridad Corporativa[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

Después de renovar el certificado, prepare los siguientes archivos para su envío al equipo de **Seguridad Corporativa**:

- **Archivo .cer** (certificado renovado).
- **Archivo .pfx** (certificado con clave privada renovado).

### 4.2. Envío de los Archivos a Seguridad Corporativa[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

Envíe los archivos al equipo de **Seguridad Corporativa** para que los configuren en **Cloudflare**.

### 4.3. Verificación en Cloudflare[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

El equipo de **Seguridad Corporativa** debe confirmar que los certificados están activos en **Cloudflare** y que el tráfico **HTTPS** se maneja correctamente.

- Acceda al **Dashboard de Cloudflare**.
- Verifique que los certificados SSL estén activos para los dominios correspondientes.
- Asegúrese de que las configuraciones de **SSL/TLS** estén configuradas para manejar el tráfico HTTPS correctamente.
- Realice una prueba de acceso a los dominios asegurándose de que el tráfico se redirija de forma segura (https://).
- Revise los registros de tráfico en **Cloudflare** para asegurar que el tráfico cifrado esté pasando correctamente sin errores.

La verificación garantiza que los certificados estén funcionando correctamente y que el tráfico esté protegido.

---

## 5. Mantenimiento Continuo y Renovación de Certificados[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

### 5.1. Monitoreo de Expiración[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

1. Configure **alertas** en **Azure** y **Cloudflare** para ser notificado con **30 días de antelación** antes de la expiración de los certificados.

  - En **Azure**, puede utilizar **Azure Monitor** o **Azure Security Center** para crear alertas basadas en la expiración de los certificados.
  - En **Cloudflare**, puede configurar **alertas** en la sección de SSL/TLS para recibir notificaciones de expiración de los certificados.

### 5.2. Documentación[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

1. Mantenga un registro detallado de las **fechas de renovación y expiración** de los certificados, así como de las **configuraciones asociadas**.

  - El registro debe incluir la **fecha de renovación**, **fecha de expiración**, el **nombre del certificado**, la **autoridad certificadora** y cualquier cambio realizado en las configuraciones de Azure o Cloudflare.
  - Guarde la documentación en un lugar accesible para el equipo de seguridad y administración.

---

## 6. Resumen del Proceso Completo[](42_Lineamiento%20para%20la%20Renovaci%C3%B3n%20de%20Certificados%20SSL%20y%20Configuraci%C3%B3n%20en%20Azure%20Application%20Gateway.md)

1. **Generación del CSR** para la renovación del certificado SSL.
2. **Obtención del certificado renovado** de la Autoridad Certificadora.
3. **Generación del archivo PFX** para Azure.
4. **Importación del certificado** en Azure Application Gateway y configuración del listener HTTPS.
5. **Envío de archivos .cer y .pfx** al equipo de Seguridad Corporativa para su configuración en Cloudflare.
6. **Configuración de los certificados** en Cloudflare.
7. **Pruebas de validación** para garantizar el funcionamiento correcto del certificado renovado.
8. **Mantenimiento continuo y monitoreo** para la renovación futura de certificados.

Este proceso garantiza que los certificados SSL renovados estén configurados de manera segura tanto en **Azure Application Gateway** como en **Cloudflare**, manteniendo la seguridad y confiabilidad de los servicios.
