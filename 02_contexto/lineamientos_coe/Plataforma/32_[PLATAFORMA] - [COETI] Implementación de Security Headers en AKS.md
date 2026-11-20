---
title: "[PLATAFORMA] - [COETI] Implementación de Security Headers en AKS"
module: "Plataforma"
source_html: "32.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# [PLATAFORMA] - [COETI] Implementación de Security Headers en AKS[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

## FEAT-14587 | TEC-4657[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

## 10/10/2024 – Arquitectura Digital | Plataforma[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

# Alerta: Riesgo de Seguridad[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

Fecha de publicación: 10 de octubre de 2024

# Reporte de Vulnerabilidad basado en Security Headers[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

Las vulnerabilidades en sitios web sin security headers son una de las principales causas de ataques y brechas de seguridad en aplicaciones modernas. Los security headers son directivas que los servidores envían a los navegadores para indicar cómo deben comportarse al manejar recursos como scripts, contenido externo o archivos multimedia. Cuando estas cabeceras de seguridad no están implementadas correctamente, o simplemente faltan, se abren las puertas a una serie de amenazas, como ataques de Cross-Site Scripting (XSS), clickjacking, inyección de código y la exposición de datos sensibles.
La ausencia de configuraciones esenciales, como Content-Security-Policy, X-Frame-Options, y X-Content-Type-Options, deja a los usuarios vulnerables frente a ataques de inyección de contenido, mientras que otros headers, como Strict-Transport-Security (HSTS), aseguran que las comunicaciones se mantengan cifradas. A medida que las aplicaciones web evolucionan y se integran con diversas plataformas, la implementación de estas medidas de seguridad es crucial para proteger tanto los datos de los usuarios como la integridad del sitio.

El sitio analizado [https://aks-wappe-ingress-dev.eastus2.cloudapp.azure.com](https://aks-wappe-ingress-dev.eastus2.cloudapp.azure.com/) obtuvo una calificación de seguridad de “D” en la evaluación de headers de seguridad realizada el 10 de octubre de 2024. Esto indica que varias cabeceras críticas de seguridad no están configuradas, lo cual puede exponer el sitio a vulnerabilidades comunes en aplicaciones web.
Para mitigar las vulnerabilidades derivadas de la ausencia de security headers, es esencial que los administradores del sitio web implementen de manera inmediata las cabeceras de seguridad recomendadas. Esto incluye, pero no se limita a:
Configurar Content-Security-Policy para limitar las fuentes de contenido y prevenir ataques de Cross-Site Scripting (XSS).
Habilitar X-Frame-Options para prevenir ataques de clickjacking.
Añadir X-Content-Type-Options para evitar que los navegadores interpreten incorrectamente los tipos de contenido.
Aplicar Referrer-Policy para controlar la información que se envía cuando los usuarios navegan fuera del sitio.
Implementar Permissions-Policy para deshabilitar características innecesarias del navegador que podrían ser explotadas.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/security-headers-aks-deploy/Imagen1.png)

[https://securityheaders.com/?q=+https%3A%2F%2Faks-wappe-ingress-dev.eastus2.cloudapp.azure.com&followRedirects=on](https://securityheaders.com/?q=+https%3A%2F%2Faks-wappe-ingress-dev.eastus2.cloudapp.azure.com&followRedirects=on)

# 1. Introducción | Ingress-Controller & ConfigMaps[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

## Conceptos Generales[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

Ingress-Controller es una implementación específica de Kubernetes que gestiona los recursos de tipo Ingress. Estos recursos definen cómo el tráfico externo debe ser redirigido a los diferentes servicios dentro del clúster, permitiendo exponer múltiples servicios bajo una sola IP pública mediante rutas específicas.
ConfigMaps en el contexto de un Ingress Controller, es un objeto de configuración utilizado en Kubernetes para almacenar pares clave-valor que permiten ajustar o personalizar el comportamiento del Ingress Controller sin necesidad de modificar su código o la configuración general del clúster. El Ingress Controller es responsable de gestionar el tráfico externo que llega al clúster, y el ConfigMap le permite aplicar configuraciones específicas para manejar aspectos como el balanceo de carga, las políticas de seguridad, las reglas de reescritura de URLs, entre otros.
El ConfigMap de un Ingress Controller permite configurar opciones avanzadas de forma dinámica, sin tener que modificar directamente los manifiestos del Ingress o del controlador en sí. Estas configuraciones pueden variar según el tipo de controlador de Ingress que estés usando, como NGINX, HAProxy o Traefik.

[https://kubernetes.github.io/ingress-nginx/user-guide/nginx-configuration](https://kubernetes.github.io/ingress-nginx/user-guide/nginx-configuration) 

# 2. Implementación de Security Headers[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

Para implementar Security Headers en un Ingress Controller ya existente en AKS utilizando un ConfigMap, sigue estos pasos. Nos basaremos en el controlador de NGINX Ingress y configuraremos los headers necesarios en el archivo de ConfigMap asociado al controlador.

## Pre requisitos:[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

Antes de empezar, asegúrate de que tienes instalados y configurados los siguientes elementos:
Azure CLI (az) para interactuar con los recursos de AKS.
kubectl para gestionar el clúster de Kubernetes.
Helm para instalar o actualizar el Ingress Controller.
Helm Chart Version 4.9.1(*)
Descargar archivo nginx-modsecurity.yml

(*) La implementación solo aplica para la versión indicada, cualquier versión superior presentará fallas en el despliegue

## 2.1 Conectarse al clúster de AKS con Azure CLI[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

1. 

Autenticarse en Azure CLI: Iniciar sesión en Azure CLI, se ejecuta el siguiente comando:

```
```

```
```

| 1 | az login |
| --- | --- |

2. 

Seleccionar la suscripción correcta: Si existen varias suscripciones de Azure, asegurarse de seleccionar la correcta:

```
```

```
```

| 1 | $az account set --subscription {id_suscripcion} |
| --- | --- |

3. 

Obtener las credenciales del clúster de AKS: Usar el siguiente comando para conectarse al clúster de AKS. Esto descargará las credenciales y configurará el contexto para kubectl.

```
```

```
```

| 1 | $az aks get-credentials --resource-group {nombre_rg} --name {nombre_aks} |
| --- | --- |

4. 

Verificar la conexión al clúster: Una vez que se obtenga las credenciales, se puede verificar la conexión al clúster correctamente ejecutando:

```
```

```
```

| 1 | $kubectl get nodes |
| --- | --- |

## 2.2 Establecer el contexto del clúster (opcional)[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

Listar todos los contextos disponibles:

```
```

```
```

| 1 | $kubectl config get-contexts |
| --- | --- |

Si tienes varios clústeres configurados, asegúrate de que el contexto actual sea el correcto:

```
```

```
```

| 1 | $kubectl config use-context {nombre_contexto} |
| --- | --- |

Puedes ver los contextos disponibles con::

```
```

```
```

| 1 | $kubectl config get-contexts |
| --- | --- |

## 2.3 Extracción de Backup[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

Listar Namespaces: Verificar que el namespace ingress-controller está activo en el clúster:

```
```

```
```

| 1 | $kubectl get namespaces |
| --- | --- |

Listar ConfigMaps en el Namespace: Listar los ConfigMaps dentro del namespace ingress-controller

```
```

```
```

| 1 | $kubectl get configmaps -n ingress-controller |
| --- | --- |

Backup del ConfigMap: Exportar el ConfigMap $MESA-ingress-nginx-controller a un archivo YAML llamado nginx-modsecurity_backup.yaml:

```
```

```
```

| 1 | $kubectl get configmaps $MESA-ingress-nginx-controller -n ingress-controller -o yaml > nginx-modsecurity_backup.yaml |
| --- | --- |

## 2.4 Ejecutar la secuencia de Helm[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

Una vez conectado al clúster, se puede proceder con la instalación o actualización del Ingress Controller con los Security Headers siguiendo la secuencia de ejecución:
Exportar variables de entorno

```
```

```
```

| 1 2 | $export MESA=<nombre_de_la_mesa> # (ejemplo: export MESA=genesis) $export NUMNODOS=<número_de_nodos>  # (ejemplo: export NUMNODOS=2) |
| --- | --- |

Agregar el repositorio de Ingress NGINX

```
```

```
```

| 1 | $helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx |
| --- | --- |

Actualizar repositorios de Helm

```
```

```
```

| 1 | $helm repo update |
| --- | --- |

Verificar que el repositorio se haya agregado correctamente

```
```

```
```

| 1 | $helm repo list |
| --- | --- |

Exportar variables de entorno

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | $helm upgrade "$MESA" \     ingress-nginx/ingress-nginx \     --namespace ingress-controller \     -f nginx-modsecurity.yml \     --version 4.9.1 \     --set controller.replicaCount="$NUMNODOS" \     --set controller.nodeSelector."kubernetes\.io/os"=linux \     --set defaultBackend.nodeSelector."kubernetes\.io/os"=linux \     --set controller.admissionWebhooks.patch.nodeSelector."kubernetes\.io/os"=linux \     --set controller.service.externalTrafficPolicy=Local \     --set rbac.create=true |
| --- | --- |

# 3. Validaciones[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/security-headers-aks-deploy/Imagen2.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/security-headers-aks-deploy/Imagen3.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/security-headers-aks-deploy/Imagen4.png)

# 4. Ejecución de Rollback (Opcional)[](32_%5BPLATAFORMA%5D%20-%20%5BCOETI%5D%20Implementaci%C3%B3n%20de%20Security%20Headers%20en%20AKS.md)

**En AKS existentes**

En caso se presente algún fallo o bloqueo luego de habilitar los security headers en el ConfigMaps del AKS, se deberá ejecutar la siguiente tarea de Rollback a fin de restablecer la configuración inicial del clúster:

Modificar el archivo nginx-modsecurity.yaml eliminando la sección http-snippet y guardar. 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | #to enable Security Headers config     http-snippet: \|       more_set_headers "server: hide"; more_set_headers "charset=UTF-8";         more_set_headers "X-Content-Type-Options: nosniff";       more_set_headers "X-Frame-Options: SAMEORIGIN";  more_set_headers       "X-Xss-Protection: 1; mode=block";  more_set_headers       "Strict-Transport-Security: max-age=31536000; includeSubDomains";       more_set_headers "Content-Security-Policy: default-src 'self'";       more_set_headers "Cross-Origin-Resource-Policy: same-site"; more_set_headers       "Permissions-Policy: camera=(), microphone=()"; more_set_headers       "Referrer-Policy: no-referrer"; |
| --- | --- |

Ejecutar nuevamente el comando:
Exportar variables de entorno

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | $helm upgrade "$MESA" \     ingress-nginx/ingress-nginx \     --namespace ingress-controller \     -f nginx-modsecurity.yml \     --version 4.9.1 \     --set controller.replicaCount="$NUMNODOS" \     --set controller.nodeSelector."kubernetes\.io/os"=linux \     --set defaultBackend.nodeSelector."kubernetes\.io/os"=linux \     --set controller.admissionWebhooks.patch.nodeSelector."kubernetes\.io/os"=linux \     --set controller.service.externalTrafficPolicy=Local \     --set rbac.create=true |
| --- | --- |

Validar la comunicación y accesos de los consumidores sin restricciones.
