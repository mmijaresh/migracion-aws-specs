---
title: "Limite de recursos con Kubernetes en OCP"
module: "Integración"
source_html: "37.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Limite de recursos con Kubernetes en OCP[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

En el presente documento se tiene como finalidad indicar como limitar el consumo de recursos de las aplicaciones utilizando Kubernetes.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 15/09/2021 | Versión inicial | Bryan Julca |

## 2. Propósito[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

En el presente documento se tiene como finalidad indicar como limitar el consumo de recursos de las aplicaciones utilizando Kubernetes.

## 3. Problemática[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

Kubernetes es un orquestador de aplicaciones. En su mayor parte, orquesta aplicaciones de microservicios. Por ello las aplicaciones que se despliegan en un cluster Kubernetes consumen memoría ram y cpu.

El problema de no limitar el consumo de recursos radica en que las aplicaciones pueden utilizar más memoria de la que necesitan, es por ello que se utilizan los siguientes objetos de Kuberentes:

- ResourceQuota
- LimitRange
- Deployment

## 4. ResourceQuota[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

Proporciona restricciones que limitan el consumo agregado de recursos por namespace. Puede limitar la cantidad de objetos que pueden crearse en un namespace por tipo, así como la cantidad total de recursos de cálculo que pueden consumir los recursos.

Las propiedades que se utilizan para limitar los recursos son las siguientes:

| Propiedad | Descripción |
| --- | --- |
| persistentvolumeclaims | El número total de recursos de tipo `PersistentVolumeClaims`, que pueden existir a nivel de namespace. |
| configmaps | El número total de recursos de tipo `ConfigMaps`, que pueden existir a nivel de namespace. |
| secrets | El número total de recursos de tipo `Secrets`, que pueden existir a nivel de namespace. |
| services | El número total de recursos de tipo `Services`, que pueden existir a nivel de namespace. |
| pods | El número total de recursos de tipo `Pods`, que pueden existir a nivel de namespace. Los pods pueden estar en estado `Failed` o `Succeeded`. |
| limits.cpu | La suma de los límites de CPU no puede exceder este valor. |
| limits.memory | La suma de los límites de memoria no puede exceder este valor. |
| requests.cpu | La suma de solicitudes de CPU no puede superar este valor. |
| requests.memory | La suma de solicitudes de memoria no puede exceder este valor. |

Existen más propiedades para realizar la configuración de límite de recursos, pero se han listado las más comunes. Este objeto se define de la siguiente manera:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | apiVersion: v1 kind: ResourceQuota metadata:   name: rq-kb-development   namespace: development spec:   hard:     persistentvolumeclaims: "10"      configmaps: "10"      secrets: "10"      services: "10"     pods: "20"           limits.cpu: 2000m     requests.cpu: 1000m              limits.memory: 4Gi     requests.memory: 2Gi |
| --- | --- |

## 4. LimitRange[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

Proporciona restricciones que limitan el consumo de recursos a nivel de `Pod` y `Container` dentro del namespace. Este objeto se define de la siguiente manera:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 | apiVersion: v1 kind: LimitRange metadata:   name: lr-kb-development   namespace: development spec:   limits:   - type: Pod     max:       cpu: 1       memory: 512Mi     min:       cpu: 100m       memory: 256Mi    - type: Container     max:       cpu: 1        memory: 512Mi     min:       cpu: 100m       memory: 256Mi |
| --- | --- |

Se puede emplear propiedades por default para que los `Pods` puedan heredar de manera automática dicha configuración utilizando las propiedades `default` y `defaultRequest`, los cuales deben tener los valores de `cpu` y `memory` entre los valores asignados a las propiedades sus correlativos dentro de las propiedades `max` y `min`.

## 5. Deployment[](37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)

Una opción adicional es añadirlo a nivel del recurso `Deployment` con la finalidad de que cuando el `Pod` se genere tome estos valores en consideración. La estructura es siguiente manera:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 | apiVersion: apps/v1 kind: Deployment metadata:   name: ms-genesis-test   namespace: test spec:   replicas: 1   strategy:     type: Recreate   template:     metadata:       labels:         app: ms-genesis-test     spec:       containers:         - name: ms-genesis-test           image: acrgenesis.azurecr.io/ms-genesis-test:latest           imagePullPolicy: Always           resources:             limits:               cpu: 1               memory: 512Mi             requests:               cpu: 100m               memory: 256Mi           ports:             - containerPort: 8080       imagePullSecrets:         - name: acr-registry |
| --- | --- |
