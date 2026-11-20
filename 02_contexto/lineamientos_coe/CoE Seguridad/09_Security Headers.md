---
title: "Security Headers"
module: "CoE Seguridad"
source_html: "09.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# Security Headers

Son configuraciones que se añaden en las cabeceras HTTP de las respuestas de una API para aumentar la seguridad y proteger la interacción entre el cliente y el servidor. Estos encabezados ayudan a mitigar ciertos tipos de ataques como el Cross-Site Scripting (XSS), Cross-Site Request Forgery (CSRF), Clickjacking, y otros tipos de amenazas comunes en aplicaciones web y APIs.

Las configuraciones de seguridad que se pueden aplicar en las APIs son:

## HTTP Strict Transport Security (HSTS)[](09_Security%20Headers.md)

El encabezado Strict-Transport-Security obliga al navegador a comunicarse con HTTPS en lugar de HTTP. HTTPS es la versión cifrada del protocolo HTTP. El uso estricto de HTTPS puede prevenir la mayoría de los ataques de intermediarios y de secuestro de sesiones. Este encabezado debe configurarse en todas las páginas del sitio para obligar a los navegadores a usar HTTPS.

Strict-Transport-Security: max-age=31536000; includeSubDomains; preload

![api-security-header-hsts](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-hsts.png)

## Content-Security-Policy (CSP)[](09_Security%20Headers.md)

El encabezado Content-Security-Policy controla qué recurso puede cargar el navegador para la página. Por ejemplo, los servidores pueden restringir los scripts que usan los navegadores a unos pocos orígenes de confianza. Esto previene algunos ataques de secuencias de comandos entre sitios que cargan secuencias de comandos desde un dominio malicioso.
Content-Security-Policy: default-src 'self’

![api-security-header-csp](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-csp.png)

## X-XSS-Protection[](09_Security%20Headers.md)

El encabezado X-XSS-Protection evita los ataques de inserción de java script maliciosos.

X-XSS-Protection: 1; mode=block

![api-security-header-x-xss](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-x-xss.png)

## X-Frame-Options[](09_Security%20Headers.md)

El encabezado X-Frame-Options evita los ataques de clickjacking. El secuestro de clics es un ataque en el que los atacantes enmarcan el sitio de la víctima como una capa transparente en una página maliciosa para engañar a los usuarios para que ejecuten acciones no deseadas.

X-Frame-Options: sameorigin

![api-security-header-x-frame](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-x-frame.png)

## X-Content-Type-Options[](09_Security%20Headers.md)

Este encabezado evita la detección de MIME. MIME-sniffing es cuando los navegadores intentan determinar el tipo de archivo del documento examinando su contenido y haciendo caso omiso de las instrucciones del servidor establecidas en el encabezado Content-Type.

MIME-sniffing es una función útil, pero puede generar vulnerabilidades. Por ejemplo, un atacante puede cargar un archivo JavaScript con la extensión de un archivo de imagen. Cuando otros intentan ver la imagen, sus navegadores detectan que el archivo es un archivo JavaScript y lo ejecutan en lugar de representarlo como una imagen. 

X-Content-Type-Options: nosniff

![api-security-header-x-content-type](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-x-content-type.png)

## Permissions-Policy[](09_Security%20Headers.md)

El encabezado Permissions-Policy le permite habilitar y deshabilitar las funciones del navegador. Por ejemplo, puede controlar si la página actual y las páginas que incrusta tienen acceso a la cámara, el micrófono y el altavoz del usuario. Esto permite a los desarrolladores crear sitios que protejan la privacidad y la seguridad de los usuarios.

Permissions-Policy: microphone=(), camera=(), geolocation=()

![api-security-header-permissions-policy](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-permissions-policy.png)

## Referrer-Policy[](09_Security%20Headers.md)

El encabezado HTTP Referrer-Policy controla la cantidad de información del remitente (enviada a través del encabezado Referrer) que se debe incluir con las solicitudes.

Referrer-Policy: no-referrer

![api-security-header-referrer-policy](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-referrer-policy.png)

## Rate Limit[](09_Security%20Headers.md)

El encabezado Rate Limit evita denegación de servicios poniendo un limite de solicitudes de conexión al servicio.

![api-security-header-rate-limit](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-rate-limit.png)
