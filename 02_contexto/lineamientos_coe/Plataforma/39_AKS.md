---
title: "AKS"
module: "Plataforma"
source_html: "39.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

## **[PLATAFORMA] - [COETI] Características específicas plataformas de contenerización**[](39_AKS.md)

**TEC-4885**

Repositorio:  [https://bitbucket.org/telefonica-peru/genesis-iac/src/master/aks-deployment/](https://bitbucket.org/telefonica-peru/genesis-iac/src/master/aks-deployment/)

Rama: master

# **AKS**[](39_AKS.md)

## **Configuración detallada AKS (desplegado en Genesis)**[](39_AKS.md)

Se realizo un analisis exhaustivo del AKS desplegado en el ambiente de desarrollo y produccion, detallandose las principales caracteristicas en el siguiente enlace:
[Documentación AKS Detallada](40_AKS.md)

## **En resumen, se obtiene el flujo completo del despliegue**[](39_AKS.md)

### **1. Validaciones Previas**[](39_AKS.md)

- Verificar binarios necesarios (`kubectl`, `helm`, `az`).
- Registrar proveedores necesarios en la suscripción de Azure.

### **2. Creación de Recursos Base**[](39_AKS.md)

- Crear `Resource Group`, VNet y Subnet para el AKS.
- Configurar las credenciales y secretos iniciales en Key Vault.

### **3. Configuración del Clúster AKS**[](39_AKS.md)

- Crear un nuevo clúster AKS con los parámetros definidos.
- Configurar el acceso administrativo usando Azure CLI.

### **4. Instalación de Recursos en Kubernetes**[](39_AKS.md)

- Instalar Cert-Manager y configurar ClusterIssuer.
- Desplegar Ingress Controller con soporte para WAF y DNS público.
- Configurar namespaces y secretos personalizados.

### **5. Integraciones Adicionales**[](39_AKS.md)

- Validar integración con New Relic.

### **6. Escalabilidad Dinámica**[](39_AKS.md)

- Habilitar HPA o KEDA según los parámetros definidos.

---

## **Y como resultado final del clúster AKS**[](39_AKS.md)

**Clúster AKS:**
- Nodos: 2 nodos `Standard_D2ds_v5`.
- Región: `eastus2`.
- Escalabilidad dinámica con HPA/KEDA.

**Seguridad:**
- ModSecurity con WAF.
- Listas blancas de IP dinámicas.
- Gestión centralizada de secretos con Key Vault.

**Certificados:**
- Certificados TLS automáticos y renovables en el controlador Ingress.

**Monitoreo:**
- Integración completa con LogDNA (no habilitado), Humio (no habilitado) y New Relic.

**Resiliencia:**
- Soporte para alta disponibilidad con HPA.
- Escalabilidad basada en métricas y eventos.

---

# **Desarrollo por Criterios de Aceptación**[](39_AKS.md)

En esta seccion, nos avocaremos mas al detalle de lo solicito en los CA.

## **CA1: Esfuerzo de Administración de AKS**[](39_AKS.md)

### **1. Instalación**[](39_AKS.md)

#### **Esfuerzo Requerido**[](39_AKS.md)

**Pre-requisitos**
- Registro de proveedores necesarios en Azure (Network, Compute, etc.).
- Configuración del entorno local con herramientas como `az`, `kubectl`, y `helm`.

**Automatización**
- Utilización de herramientas como **Ansible** para validar y crear recursos base como:
   - Resource Groups.
   - Redes virtuales (VNet/Subnets).
   - Clúster AKS con parámetros específicos.

Ejemplo de comando Azure CLI:

```
```

```
```

| 1 | az aks create --resource-group RG-genesis-dev --name aks-genesis-dev --node-count 2 --network-plugin azure --service-cidr 10.100.0.0/16 --dns-service-ip 10.100.0.10 --enable-rbac |
| --- | --- |

**Tiempo Estimado**
- Configuración inicial automatizada: ~10-20 minutos.
- Manual (sin scripts): ~1 hora o más, dependiendo de la complejidad.

#### **Comparación con ACA (Azure Container Apps)**[](39_AKS.md)

- **ACA** es más simple en instalación, ya que no requiere configurar nodos ni redes complejas. Solo necesitas aprovisionar la aplicación directamente mediante el portal o CLI.

- **AKS**, al ser un clúster completo de Kubernetes, requiere más pasos, pero ofrece mayor control y flexibilidad.

---

### **2. Configuración**[](39_AKS.md)

#### **Esfuerzo Requerido**[](39_AKS.md)

**Controladores y Add-Ons**
- Configuración de Cert-Manager:
   - Requiere instalar CRDs (CustomResourceDefinitions) y configurar un `ClusterIssuer`.
   - Tiempo estimado: ~5-10 minutos.
   - Configuración de Ingress Controller (NGINX):
   - ModSecurity para WAF.
   - Configuración de listas blancas de IP dinámicas desde Azure Key Vault.
   - Tiempo estimado: ~10-15 minutos.

**Integraciones**:
- Integrar Azure Key Vault para secretos mediante CSI Secrets Store.
- Configurar herramientas de monitoreo como **LogDNA** o **New Relic**:
- Tiempo estimado: ~15-20 minutos.

**Namespaces**:
- Requiere segmentación lógica para diferentes entornos y aplicaciones:

```
```

```
```

| 1 2 | kubectl create namespace dev     kubectl create namespace cert |
| --- | --- |

#### **Comparación con ACA**:[](39_AKS.md)

- **ACA** ofrece configuraciones simplificadas mediante parámetros directos en el despliegue.
- En **AKS**, la configuración es más compleja pero permite personalización avanzada, como configuración granular de networking y acceso.

---

### **3. Mantenimiento**[](39_AKS.md)

#### **Esfuerzo Requerido**[](39_AKS.md)

**Actualizaciones del Clúster**: Se requiere mantener actualizada la versión de Kubernetes:

```
```

```
```

| 1 2 | az aks upgrade --resource-group RG-genesis-dev      --name aks-genesis-dev --kubernetes-version 1.27.2 |
| --- | --- |

- **Tiempo estimado**: ~30-60 minutos (depende del número de nodos y del tamaño del clúster).

- **Automatización**: Se pueden habilitar canales de auto-upgrade, pero conlleva riesgos en entornos sensibles.

**Rotación de Certificados**: Los certificados internos del clúster deben rotarse periódicamente:

```
```

```
```

| 1 | az aks rotate-certs --resource-group RG-genesis-dev --name aks-genesis-dev |
| --- | --- |

- **Tiempo estimado:** ~15-20 minutos.

**Monitoreo**:
- Configurar herramientas como New Relic o LogDNA para rastrear eventos críticos.
- Implica mantenimiento continuo de dashboards y alertas.

**Networking**:
- Actualización de listas blancas en WAF o reglas en NSGs:
- Tiempo estimado: ~10-15 minutos por cambio.

#### **Comparación con ACA**[](39_AKS.md)

- ACA reduce significativamente el esfuerzo de mantenimiento, ya que Azure administra automáticamente las actualizaciones y el escalado de la infraestructura subyacente.
- En AKS, el usuario tiene control total sobre el mantenimiento, lo que implica más esfuerzo, pero también más capacidad para personalización y optimización.

---

### **4. Escalabilidad Automática**[](39_AKS.md)

#### **Esfuerzo Requerido**[](39_AKS.md)

- **Horizontal Pod Autoscaler (HPA)**:

  - Configurar el escalado automático de pods en función de métricas como CPU y memoria:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | apiVersion: autoscaling/v2     kind: HorizontalPodAutoscaler     metadata:       name: example-hpa     spec:       scaleTargetRef:         apiVersion: apps/v1         kind: Deployment         name: example-deployment       minReplicas: 1       maxReplicas: 10       metrics:       - type: Resource         resource:           name: cpu           targetAverageUtilization: 70 |
| --- | --- |

   - Tiempo estimado: ~10 minutos.

- **KEDA (Kubernetes Event-Driven Autoscaler)**:

  - Escalado basado en eventos (e.g., consumo de colas en Azure Service Bus).
  - Requiere instalar KEDA con Helm y definir TriggerAuthentication:

```
```

```
```

| 1 2 3 4 5 6 7 | apiVersion: keda.sh/v1alpha1     kind: TriggerAuthentication     metadata:       name: azure-servicebus-trigger     spec:       podIdentity:         provider: azure |
| --- | --- |

- Tiempo estimado: ~20-30 minutos.

#### **Comparación con ACA**:[](39_AKS.md)

- **ACA** tiene escalado automático integrado y simplificado, basado en las métricas de las aplicaciones.
- En **AKS**, el escalado es más flexible y personalizable, pero requiere configuración manual.

---

### **Resumen Comparativo**[](39_AKS.md)

| Aspecto | **AKS** | **ACA** |
| --- | --- | --- |
| **Instalación** | Más compleja; requiere configuración manual de red y nodos. | Simplificada; aprovisionamiento directo. |
| **Configuración** | Alta personalización: Ingress, Cert-Manager, Key Vault, WAF. | Configuración básica para aplicaciones simples. |
| **Mantenimiento** | Mayor esfuerzo: actualizaciones manuales, rotación de certificados, monitoreo granular. | Azure administra la infraestructura subyacente. |
| **Escalabilidad** | HPA y KEDA para escalado dinámico basado en métricas y eventos. | Escalado automático integrado, pero menos flexible. |

---

## **CA2: Capacidad de Implementar Políticas de Seguridad y Controles de Acceso en AKS y ACA**[](39_AKS.md)

En este caso de uso, se evalua cómo implementar políticas de seguridad y controles de acceso en **AKS** y **ACA**, utilizando herramientas como **NSGs**, **Azure Policy**, e integración con **Azure Key Vault**. Se comparan ambas plataformas considerando su enfoque hacia la seguridad, configuraciones disponibles y nivel de esfuerzo.

---

### **1. Políticas de Seguridad y Control de Acceso en AKS**[](39_AKS.md)

#### **a. Network Security Groups (NSGs)**[](39_AKS.md)

**Función en AKS**:
- Controlan el tráfico de red hacia/desde las subnets asociadas al clúster.
- Permiten definir reglas explícitas para tráfico entrante/saliente.

**Configuración**:
- Las subnets asociadas a la red virtual del clúster AKS deben tener un NSG configurado:

```
```

```
```

| 1 2 3 | az network nsg create --resource-group RG-genesis-dev --name nsg-aks-genesis-dev      az network nsg rule create --resource-group RG-genesis-dev --nsg-name nsg-aks-genesis-dev --name AllowInboundHTTP --priority 100 --source-address-prefixes Internet --destination-port-ranges 80 --access Allow |
| --- | --- |

**Ventajas**:
- Control detallado del tráfico.
- Puede combinarse con reglas de Application Security Groups (ASGs) para segmentación lógica.

**Limitaciones**:
- La gestión manual de reglas puede ser compleja para clústeres grandes.

---

#### **b. Azure Policy**[](39_AKS.md)

**Función en AKS**:
- Permite aplicar políticas para garantizar que los recursos cumplen requisitos específicos (e.g., imágenes permitidas, tamaño de nodos).

**Configuración**:
- Activar la extensión de Azure Policy para AKS:

```
```

```
```

| 1 | az aks enable-addons --resource-group RG-genesis-dev --name aks-genesis-dev --addons azure-policy |
| --- | --- |

Ejemplo de política para restringir imágenes de contenedores:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | {       "properties": {         "displayName": "Only allow images from approved registries",         "policyRule": {           "if": {             "field": "Microsoft.ContainerService/managedClusters/workloadPolicies/imageRegistry",             "notIn": [               "myregistry.azurecr.io",               "docker.io"             ]           },           "then": {             "effect": "deny"           }         }       }     } |
| --- | --- |

**Ventajas**:
- Compatible con Kubernetes-native constraints (Gatekeeper).
- Automáticamente bloquea configuraciones no deseadas.

**Limitaciones**:
- Puede impactar el rendimiento del clúster si se aplican demasiadas políticas.

---

#### **c. Integración con Azure Key Vault**[](39_AKS.md)

**Función en AKS**:
- Gestiona secretos como contraseñas, certificados y claves API.
- Utiliza el CSI Secrets Store para montarlos directamente en los pods.

**Configuración**:
- Instalar CSI Secrets Store:

```
```

```
```

| 1 2 | helm repo add csi-secrets-store-provider-azure https://azure.github.io/secrets-store-csi-driver-provider-azure/charts     helm install csi-secrets-store csi-secrets-store-provider-azure/csi-secrets-store |
| --- | --- |

- Crear un `SecretProviderClass`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 | apiVersion: secrets-store.csi.x-k8s.io/v1     kind: SecretProviderClass     metadata:       name: azure-keyvault     spec:       provider: azure       secretObjects:         - secretName: my-secret           type: Opaque           data:             - objectName: my-secret-key               key: my-secret-key       parameters:         keyvaultName: myKeyVault         objects: \|           array:             - \|               objectName: my-secret-key               objectType: secret |
| --- | --- |

- Montar secretos en pods mediante volumenes.

**Ventajas**:
- Los secretos nunca se almacenan en el clúster.
- Control granular de accesos mediante roles de Azure (RBAC).

**Limitaciones**:
- Requiere configuraciones adicionales para cada tipo de secreto.

---

### **2. Políticas de Seguridad y Control de Acceso en ACA**[](39_AKS.md)

#### **a. Network Security Groups (NSGs)**[](39_AKS.md)

**Función en ACA**:
- Aplican reglas de seguridad a los entornos donde se ejecutan las aplicaciones.

**Configuración**:
- Al ser ACA parte de la infraestructura PaaS, se configura a nivel de la red del entorno:

```
```

```
```

| 1 2 3 | az network nsg create --resource-group RG-genesis-dev --name nsg-aca-genesis-dev     az network nsg rule create --resource-group RG-genesis-dev --nsg-name nsg-aca-genesis-dev --name AllowHTTP --priority 100 --source-address-prefixes Internet --destination-port-ranges 80 --access Allow |
| --- | --- |

**Ventajas**:
- Menor esfuerzo de configuración debido a la naturaleza PaaS.

**Limitaciones**:
- Control limitado sobre las reglas de tráfico específicas para aplicaciones.

---

#### **b. Azure Policy**[](39_AKS.md)

**Función en ACA**:
- Similar a AKS, permite validar configuraciones de aplicaciones y entornos.

**Configuración**:
- Aplicar políticas de cumplimiento al entorno ACA:

```
```

```
```

| 1 | az policy assignment create --policy-definition-name 'Deny-Public-IP' --scope '/subscriptions/<subscription-id>/resourceGroups/RG-genesis-dev' |
| --- | --- |

**Ventajas**:
- Simplificación en la validación de configuraciones estándar.

**Limitaciones**:
- Menor flexibilidad en políticas avanzadas comparado con AKS.

---

#### **c. Integración con Azure Key Vault**[](39_AKS.md)

**Función en ACA**:
- Similar a AKS, se usa Key Vault para secretos.

**Configuración**:
- Referenciar directamente Key Vault en la definición del entorno:

```
```

```
```

| 1 2 3 4 | properties:       secrets:         - name: mySecret           keyVaultUri: "https://myvault.vault.azure.net/" |
| --- | --- |

**Ventajas**:
- Sin necesidad de instalar controladores adicionales.

**Limitaciones**:
- Menor capacidad de integración directa con aplicaciones complejas.

---

### **Comparación Resumida**[](39_AKS.md)

| **Aspecto** | **AKS** | **ACA** |
| --- | --- | --- |
| **NSGs** | Control granular por subnets y nodos, pero requiere gestión manual. | Control simplificado a nivel de entornos. |
| **Azure Policy** | Compatible con Gatekeeper, permite políticas avanzadas para aplicaciones. | Menor personalización, enfoque en cumplimiento básico. |
| **Azure Key Vault** | CSI Secrets Store permite integración nativa con pods, pero requiere configuración adicional. | Más directo, configurado a nivel de entorno. |

---

El esfuerzo adicional en **AKS** se justifica en entornos con alta criticidad y personalización, mientras que **ACA** prioriza la facilidad de uso y despliegue.
