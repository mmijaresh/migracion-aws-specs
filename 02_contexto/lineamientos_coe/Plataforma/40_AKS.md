---
title: "AKS"
module: "Plataforma"
source_html: "40.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

## **[PLATAFORMA] - [COETI] Características específicas plataformas de contenerización - AKS**[](40_AKS.md)

**part of TEC-4885**

Repositorio:  [https://bitbucket.org/telefonica-peru/genesis-iac/src/master/aks-deployment/](https://bitbucket.org/telefonica-peru/genesis-iac/src/master/aks-deployment/)

Rama: master

# **AKS**[](40_AKS.md)

## **Detalle Técnico**[](40_AKS.md)

### **1. Herramientas y Frameworks**[](40_AKS.md)

| **Herramienta** | **Propósito** | **Ejemplo de Uso** |
| --- | --- | --- |
| **Azure CLI (az)** | Gestión de recursos en Azure y configuración de AKS. | `bash<br>az aks create --resource-group RG-genesis-dev --name aks-genesis-dev --node-count 2 --network-plugin azure --enable-rbac` |
| **Kubernetes CLI (kubectl)** | Gestión de clústeres AKS y recursos. | `bash<br>kubectl create namespace ingress-controller` |
| **Helm** | Instalación y gestión de paquetes en Kubernetes. | `bash<br>helm install cert-manager jetstack/cert-manager --namespace cert-manager --create-namespace --version v1.10.0` |
| **Ansible** | Automatización de tareas complejas. | Uso para validar recursos y configurar AKS. |

---

### **2. Recursos en Azure**[](40_AKS.md)

| **Recurso** | **Propósito** | **Configuración** |
| --- | --- | --- |
| **Resource Group** | Agrupar y organizar recursos relacionados. | Estructura de nombre: `RG-<TEAM>-<ENVIRONMENT>` (e.g., RG-genesis-dev). |
| **Virtual Network** | Crear una red para la comunicación entre recursos. | CIDR: `172.19.46.0/24`. |
| **Subnets** | Segmentar el tráfico dentro de la red. | CIDR: `172.19.46.0/28`. |
| **AKS** | Servicio para ejecutar aplicaciones contenerizadas. | Tamaño de nodos: `Standard_D2ds_v5`.   Escalabilidad predeterminada: 2 nodos con soporte para KEDA y HPA.  Seguridad: RBAC habilitado. |

---

### **3. Seguridad**[](40_AKS.md)

| **Aspecto** | **Propósito** | **Configuración** |
| --- | --- | --- |
| **Security Context** | Configuración estándar para asegurar contenedores. | `yaml<br>securityContext:<br>runAsNonRoot: true<br>allowPrivilegeEscalation: false<br>readOnlyRootFilesystem: true` |
| **Azure Key Vault** | Gestión de secretos sensibles en Azure. | Uso del **CSI Secrets Store** para inyección dinámica de secretos en contenedores. |

---

### **4. Cert-Manager y certificados**[](40_AKS.md)

| **Aspecto** | **Propósito** | **Configuración** |
| --- | --- | --- |
| **ClusterIssuer** | Emitir certificados automáticamente. | Dev y Cert: letsencrypt-staging. Prod: letsencrypt-prod. |
| **Ingress TLS** | Proveer seguridad HTTPS. | `cert-manager.io/cluster-issuer: letsencrypt-prod` |

---

### **5. WAF (Web Application Firewall)**[](40_AKS.md)

| **Aspecto** | **Propósito** | **Configuración** |
| --- | --- | --- |
| **ModSecurity** | Inspeccionar y proteger tráfico HTTP/S. | `yaml<br>SecRuleEngine On<br>SecRequestBodyAccess On<br>SecAuditLogRelevantStatus "^(?:5\|4(?!04))"` |
| **Listas Blancas** | Permitir tráfico de IPs específicas. | Dev: `13.91.254.72, 40.84.48.216`. Prod: `13.77.68.108`. |

---

### **6. Escalabilidad**[](40_AKS.md)

#### **6.1. Horizontal Pod Autoscaler (HPA)**[](40_AKS.md)

**Propósito:** Ajustar el número de pods en función de métricas.

**Configuración:**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | apiVersion: autoscaling/v2 kind: HorizontalPodAutoscaler metadata:   name: example-hpa spec:   scaleTargetRef:     apiVersion: apps/v1     kind: Deployment     name: example-deployment   minReplicas: 1   maxReplicas: 10   metrics:   - type: Resource     resource:       name: cpu       targetAverageUtilization: 70 |
| --- | --- |

#### **6.2. KEDA**[](40_AKS.md)

**Propósito:** Escalar en función de eventos.

**Configuración:**

```
```

```
```

| 1 2 3 4 5 6 7 | apiVersion: keda.sh/v1alpha1 kind: TriggerAuthentication metadata:   name: azure-servicebus-trigger spec:   podIdentity:     provider: azure |
| --- | --- |

### **7. Monitoreo y Observabilidad**[](40_AKS.md)

| **Aspecto** | **Propósito** | **Configuración** |
| --- | --- | --- |
| **Probes** | Verificar salud de servicios. | `yaml<br>livenessProbe:<br>httpGet:<br>path: /healthz<br>port: 8080` |
| **New Relic** | Monitorear clúster y métricas clave. | - Integrado con KEDA. - Migrar Java 8 a 11 para compatibilidad. |
| **Prometheus y Grafana** | Visualizar métricas en tiempo real. | - Alertas personalizadas según necesidades. |

#### **Otros (No habilitados)**[](40_AKS.md)

| **Aspecto** | **Detalles** |
| --- | --- |
| **Configuración** | Configurados opcionalmente según los requisitos del entorno. |

---

### **8. Ingress y Certificados**[](40_AKS.md)

#### **8.1. Configuración de Ingress**[](40_AKS.md)

**Propósito:** Gestionar tráfico externo hacia los servicios.

Ejemplo:

```
```

```
```

| 1 2 3 | annotations:   nginx.ingress.kubernetes.io/proxy-body-size: 1m   nginx.ingress.kubernetes.io/enable-cors: "true" |
| --- | --- |

### **9. ConfigMaps**[](40_AKS.md)

| **ConfigMap** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **kube-root-ca.crt** | Almacenar el certificado raíz del API Server. | - Formato correcto del contenido del certificado. |
|  |  | - Anotaciones relevantes como `kubernetes.io/description`. |
| **genesis-ingress-nginx-controller** | Configurar la seguridad y comportamiento del controlador NGINX. | - ModSecurity habilitado (`enable-modsecurity: "true"`). |
|  |  | - Protocolos SSL definidos adecuadamente (`ssl-protocols`, `ssl-ciphers`). |
| **cluster-autoscaler-status** | Monitorear el estado del autoscaler del clúster. | - Estado saludable reportado. |
| **CoreDNS ConfigMap** | Configuración de DNS interno. | - Plantillas personalizadas como NXDOMAIN para consultas internas. |

---

### **10. DaemonSets**[](40_AKS.md)

| **DaemonSet** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **csi-secrets-store-provider-azure** | Acceso a secretos desde Azure Key Vault. | - Uso de recursos eficiente (`cpu: 50m`, `memory: 100Mi`). |
|  |  | - Privilegios restringidos (`allowPrivilegeEscalation: false`). |
| **kube-proxy** | Balancear tráfico dentro del clúster. | - Imágenes actualizadas (`v1.29.2-hotfix.20240411`). |
|  |  | - Configuración de conntrack sólida. |
| **csi-azurefile-node y csi-azuredisk-node** | Gestión de almacenamiento en Azure. | - Imágenes actualizadas (`v1.30.6` y `v1.29.10`). |
|  |  | - Configuraciones de seguridad robustas. |

---

### **11. Deployments**[](40_AKS.md)

| **Deployment** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **Cert-Manager Controller** | Gestionar certificados TLS. | - Seguridad reforzada (`allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`). |
|  |  | - Probes configurados correctamente. |
| **Cainjector** | Inyectar certificados en recursos. | - Configuración de seguridad adecuada. |
| **ms-genesis Deployments** | Microservicios en AKS. | - Uso adecuado de `imagePullSecrets`. |
|  |  | - Faltan `securityContext` en algunos microservicios. |

---

### **12. Servicios Críticos**[](40_AKS.md)

| **Servicio** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **CoreDNS** | Resolver nombres dentro del clúster. | - Recursos utilizados eficientemente (`cpu: 100m`, `memory: 70Mi`). |
| **Metrics Server** | Proveer métricas de recursos. | - TLS moderno (`TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384`). |

---

### **13. Secrets**[](40_AKS.md)

| **Tipo de Secret** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **Certificados TLS** | Proveer seguridad en la comunicación HTTPS. | - Asociaciones correctas con `secretName` en recursos Ingress. |
| **Opaque Secrets** | Almacenar datos sensibles personalizados. | - Validaciones automatizadas para evitar errores en el manejo de secretos. |

---

### **14. RBAC (Roles y RoleBindings)**[](40_AKS.md)

#### **14.1. Roles Definidos**[](40_AKS.md)

| **Rol** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **cert-manager-webhook:dynamic-serving** | Gestión dinámica de certificados mediante secrets. | - Verbs como `get`, `list`, `watch` bien definidos. |
| **genesis-ingress-nginx** | Controlar recursos del Ingress Controller. | - Amplios permisos (`get`, `list`, `watch`) necesarios para la funcionalidad. |
| **system:metrics-server** | Proveer acceso a métricas del clúster. | - Mantener reglas actualizadas para nuevos tipos de recursos. |

---

#### **14.2. RoleBindings**[](40_AKS.md)

| **RoleBinding** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **cert-manager-webhook:dynamic-serving** | Asociar roles de cert-manager con cuentas de servicio específicas. | - Limitado al namespace `cert-manager`. |
| **genesis-ingress-nginx** | Gestionar permisos del Ingress Controller. | - Permisos adecuados para la gestión de recursos Ingress. |

---

#### **14.3. ClusterRoleBindings**[](40_AKS.md)

| **ClusterRoleBinding** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **aks-cluster-admin-binding** | Asignar permisos administrativos a usuarios clave. | - Permisos amplios (`cluster-admin`) otorgados solo a usuarios confiables. |

---

### **15. Configuración de Pods**[](40_AKS.md)

#### **15.1. Security Context**[](40_AKS.md)

**Proposito:** Mejorar la seguridad de los contenedores.    

Ejemplo:

```
```

```
```

| 1 2 3 4 | securityContext:  runAsNonRoot: true  allowPrivilegeEscalation: false  readOnlyRootFilesystem: true |
| --- | --- |

#### **15.2. Probes**[](40_AKS.md)

**Proposito:** Verificar la salud y disponibilidad de los pods. 

| **Probe** | **Observaciones** |
| --- | --- |
| **StartupProbe** | Recomendado para aplicaciones con tiempos de arranque largos. |
| **Liveness y Readiness** | Configuraciones ajustadas para evitar falsos positivos. |

Ejemplo:

```
```

```
```

| 1 2 3 4 5 6 7 8 | livenessProbe: httpGet: path: /healthz  port: 8080 readinessProbe:     httpGet:     path: /readyz     port: 8080 |
| --- | --- |

#### **15.3. StartupProbe**[](40_AKS.md)

**Proposito:** Detectar servicios con tiempo de inicio elevado. 

Ejemplo:

```
```

```
```

| 1 2 3 4 5 6 | startupProbe:     httpGet:     path: /actuator/health     port: 8080     initialDelaySeconds: 60      periodSeconds: 10 |
| --- | --- |

### **16. Recursos Persistentes y StatefulSets**[](40_AKS.md)

| **Aspecto** | **Propósito** | **Observaciones** |
| --- | --- | --- |
| **StatefulSets Vacíos** | Confirmar si hay configuraciones activas. | No se detectaron configuraciones activas en el momento del análisis. |

---

### **17. Nodos**[](40_AKS.md)

| **Atributo** | **Detalles** |
| --- | --- |
| **Etiquetas Clave** | `kubernetes.io/os`: Linux, `topology.kubernetes.io/region`: eastus2. |
| **Capacidad** | CPU: 2 vCPUs, Memoria: ~14 GiB, Hasta 30 pods por nodo. |
| **Imágenes Almacenadas (ejemplo)** | `ms-genesis-mavenbase-jdk17`, `kube-proxy`. |
| **Versiones de Software** | Kubernetes: v1.29.2, Kernel: 5.15.0-1061-azure. |

---

### **18. Namespaces**[](40_AKS.md)

| **Namespace** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **cert-manager** | Gestión de certificados. | Confirmar segmentación adecuada de recursos. |
| **genesis** | Alojamiento de microservicios principales. | Verificar organización de recursos y microservicios. |
| **ingress-controller** | Control de tráfico HTTP/S. | Validar recursos relacionados con controladores Ingress. |

---

### **19. Afinidad y Tolerancias**[](40_AKS.md)

#### **19.1. Afinidad de Pods**[](40_AKS.md)

| **Aspecto** | **Detalles** |
| --- | --- |
| **nodeAffinity** | Asegurar que los Pods se ejecuten en nodos específicos. |
| **podAntiAffinity** | Evitar que múltiples Pods críticos estén en el mismo nodo. |

#### **19.2. Tolerancias**[](40_AKS.md)

| **Aspecto** | **Detalles** |
| --- | --- |
| **Tolerancias Configuradas** | Tolerancia para nodos no saludables (`node.kubernetes.io/unreachable`). |

---

### **20. Recursos y Uso**[](40_AKS.md)

#### **20.1. Configuración de Recursos**[](40_AKS.md)

| **Componente** | **Configuración/Validaciones** |
| --- | --- |
| **Cert-Manager y Controladores** | Configuraciones sin límites definidos. |
| **Microservicios** | `yaml<br>resources:<br>  requests:<br>    cpu: 100m<br>    memory: 256Mi<br>  limits:<br>    cpu: 200m<br>    memory: 512Mi<br>` |

#### **20.2. Optimización de Imágenes**[](40_AKS.md)

| **Aspecto** | **Observaciones** |
| --- | --- |
| **Tamaño de Imágenes** | Algunas imágenes son grandes (~450-470 MB) y pueden ser optimizadas. |

---

### **21. Servicios**[](40_AKS.md)

#### **21.1. Tipos de Servicios**[](40_AKS.md)

| **Tipo de Servicio** | **Uso** |
| --- | --- |
| **ClusterIP** | Uso interno para la comunicación entre Pods. |
| **LoadBalancer** | Exposición de servicios críticos al tráfico externo. |

#### **21.2. Servicios Críticos**[](40_AKS.md)

| **Servicio** | **Propósito** | **Validaciones** |
| --- | --- | --- |
| **cert-manager-webhook (ClusterIP)** | Proporciona validación de recursos TLS. | - Asociación adecuada con recursos Ingress. |
| **genesis-ingress-nginx-controller (LoadBalancer)** | Controlador Ingress con IP pública. | - Configuración correcta para manejar tráfico HTTP/S. |

#### **21.3. Observaciones**[](40_AKS.md)

| **Aspecto** | **Observaciones** |
| --- | --- |
| **TLS y Seguridad** | Configuración adecuada para servicios expuestos. |
| **Balanceo de Carga** | Uso de finalizadores para limpieza de recursos asociados. |

---

### **22. Conclusión**[](40_AKS.md)

El despliegue del clúster AKS en Genesis es robusto, pero requiere optimizaciones continuas en seguridad, monitoreo y manejo de recursos para mantener su rendimiento y confiabilidad.
