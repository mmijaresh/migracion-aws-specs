---
title: "Guía de actualización de Azure Kubernetes Service 1.36 &amp; Ad-Ons"
module: "Plataforma"
source_html: "33.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Guía de actualización de Azure Kubernetes Service 1.36 & Ad-Ons[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Carlos Torres | 14 de setiembre de 2026 | 1.0 |

## Introducción[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Establecer el procedimiento técnico para la actualización de un clúster AKS y sus principales Ad-Ons, asegurando la evaluación de compatibilidad, ejecución controlada mediante IAC y validación posterior de los componentes y servicios dependientes.

## Alertas de riesgo[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

### Fin de soporte para AKS 1.33[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

- **Fecha crítica**: julio de 2026
- **Impacto**: Kubernetes 1.33 finalizó su periodo de soporte Community en AKS, por lo que los clústeres que permanezcan en esta versión dejan de recibir el soporte estándar y las actualizaciones correspondientes.
- **Acción requerida**: Actualizar el clúster a una versión de Kubernetes soportada por AKS. Para este proyecto, se realizó la actualización de AKS 1.33.3 → 1.36.3.
- [Más información sobre la migración](https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions?utm_source=chatgpt.com&tabs=azure-cli)

## Estrategia de actualización de AKS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

- **Situación inicial**: El clúster se encontraba en **Kubernetes 1.33.3**, versión cuyo soporte Community finalizó en julio de 2026. 
- **Objetivo**: Mantener el clúster dentro de una versión soportada por AKS y contar con una base estable para la posterior actualización de los Ad-Ons.
- **Versión objetivo**: **Kubernetes 1.36.3**, definida como versión final para la actualización del clúster. 
- **Estrategia**: Realizar una actualización controlada y secuencial por versiones minor, validando el estado del clúster después de cada actualización antes de continuar con la siguiente. 
- Ruta de actualización: **Kubernetes 1.33.3 → 1.34.10 → 1.35.7 → 1.36.3**.
- **Ejecución**: La actualización se realizó mediante el flujo de **IAC → Jenkins → Ansible → Azure AKS**, evitando modificaciones manuales sobre los recursos del clúster. 
- **Validación**: Después de cada incremento de versión se verificó la versión de Kubernetes, estado de los nodos y operación de los workloads antes de continuar con el siguiente incremento.
- **Resultado**: El clúster quedó finalmente actualizado a **Kubernetes 1.36.3**.                

### Criterio de control:[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

No se realizó un salto directo de Kubernetes 1.33.3 a 1.36.3. El upgrade se ejecutó de forma secuencial, pasando por las versiones minor intermedias 1.34.10 y 1.35.7, y validando la estabilidad del clúster después de cada etapa.

## Proceso de actualización de AKS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

### Kubernetes 1.33.3 → 1.34.10 → 1.35.7 → 1.36.3[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_1.png)

Para cada etapa se siguió el siguiente flujo:

1. Verificación de la versión actual del clúster.
2. Identificación de la siguiente versión minor disponible.
3. Ejecución del upgrade mediante el pipeline de IAC.
4. Aplicación del cambio sobre AKS mediante Ansible.
5. Verificación de la nueva versión del clúster.
6. Validación del estado de los nodos.
7. Validación de los workloads y componentes principales.
8. Continuación hacia la siguiente versión únicamente después de validar la estabilidad del clúster.

### Parametrización del pipeline[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

El pipeline aks-version-upgrade permite seleccionar la versión de Kubernetes mediante el parámetro AKS_VERSION, incluyendo las versiones utilizadas durante la estrategia de actualización.

## Evidencias de actualización de AKS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

### EV-01 – Resultado final de la actualización[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Evidenciar que el clúster AKS alcanzó la versión objetivo definida para el proyecto.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get nodes -o wide |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_2.png)

### EV-02 – Estado operativo de los componentes[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Verificar que los componentes y servicios desplegados en el clúster permanecen operativos después de la actualización.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -A |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_3.png)

### EV-03 – Continuidad operativa de los servicios principales[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que los principales servicios de aplicación permanecen operativos después del upgrade de AKS.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -n arqdig |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_4.png)

# Validación final de AKS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La validación posterior al upgrade permitió confirmar que el clúster alcanzó la versión objetivo y mantiene operativos sus nodos, componentes de plataforma y principales servicios de aplicación.

### Validaciones realizadas[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

- **Versión de Kubernetes**: 1.36.3.
- **Estado de los nodos: Ready**.
- **Componentes de plataforma**: Operativos.
- **Workloads principales**: Running/Ready.
- **Servicios de aplicación**: Config Server y retrieveproductheader operativos.

# Resultado de la actualización de AKS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Se completó satisfactoriamente la actualización del clúster aks-arqdig-cert, siguiendo una estrategia secuencial de actualización de versiones minor:

**Kubernetes 1.33.3 → 1.34.10 → 1.35.7 → 1.36.3**

La validación final confirmó que el clúster quedó en Kubernetes 1.36.3, con el nodo operativo y los principales componentes de plataforma y servicios de aplicación en funcionamiento.

Con la validación satisfactoria de AKS, se establece la base para continuar con la actualización de los **Ad-Ons**.

### Criterio de control[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La actualización de los Ad-Ons debe iniciarse únicamente después de confirmar la estabilidad del clúster en la versión objetivo **Kubernetes 1.36.3**.

# Cert-Manager[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

## Introducción[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Establecer el procedimiento técnico para la actualización de Cert-Manager en el clúster AKS, asegurando la compatibilidad con los componentes de ingreso, la continuidad del proceso de emisión y renovación de certificados y la validación posterior del mecanismo ACME.

## Estrategia de actualización de Cert-Manager[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

- **Situación inicial**: Cert-Manager se encontraba desplegado en una versión anterior.
- **Objetivo**: Actualizar Cert-Manager manteniendo la emisión y renovación automática de certificados.
- **Versión objetivo**: v1.21.1.
- **Estrategia**: Realizar una actualización controlada mediante: **IAC → Jenkins → Ansible → Helm**, validando el estado de Cert-Manager y el proceso de emisión de certificados.
- **Dependencia crítica**: ingress-nginx, debido a su participación en el mecanismo ACME HTTP-01.
- **Resultado esperado**: Cert-Manager v1.21.1 operativo y emisión/renovación de certificados funcional.

### Criterio de control[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La actualización de Cert-Manager debe considerarse satisfactoria únicamente después de validar el estado de sus componentes, la configuración del ClusterIssuer y la correcta emisión o regeneración de un certificado mediante ACME HTTP-01.

## Hallazgo técnico – Incompatibilidad del solver ACME HTTP-01 con ingress-nginx[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Durante la actualización y validación de Cert-Manager se identificó una incompatibilidad entre el solver ACME HTTP-01 y la validación realizada por ingress-nginx.

- **Componente afectado**: Cert-Manager / ingress-nginx.
- **Proceso afectado**: Emisión y renovación de certificados mediante ACME HTTP-01.
- **Problema identificado**: El solver HTTP-01 de Cert-Manager generaba un Ingress temporal utilizando pathType: Exact.
- **Impacto**: ingress-nginx rechazaba el recurso mediante su webhook de validación.
- **Error observado**: admission webhook "validate.nginx.ingress.kubernetes.io" denied the request.
- **Causa técnica**: El pathType: Exact utilizado por el solver no era aceptado por la validación del Ingress Controller.
- **ecisión técnica**: Mantener la versión de ingress-nginx y ajustar la configuración de Cert-Manager.
- **Solución aplicada**: Configurar el feature gate:

```
```

```
```

| 1 | ACMEHTTP01IngressPathTypeExact=false |
| --- | --- |

### Criterio de control[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La solución se considera validada cuando Cert-Manager puede completar el desafío ACME HTTP-01 sin que ingress-nginx rechace el Ingress temporal y se confirma la generación correcta del certificado.

## Proceso de actualización de Cert-Manager[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La actualización se ejecutó mediante el flujo automatizado de IAC → Jenkins → Ansible → Helm → AKS, incorporando la configuración requerida para garantizar la compatibilidad del proceso ACME HTTP-01 con ingress-nginx.

Para la actualización se siguieron las siguientes etapas:

1. Verificación de la versión actual de Cert-Manager.
2. Definición de v1.21.1 como versión objetivo.
3. Actualización de la versión en el pipeline de IAC.
4. Incorporación del feature gate ACMEHTTP01IngressPathTypeExact=false.
5. Ejecución del pipeline mediante Jenkins.
6. Ejecución de las tareas Ansible para realizar el upgrade mediante Helm.
7. Verificación de la versión y estado del release de Cert-Manager.
8. Validación del estado de los componentes de Cert-Manager.
9. Validación del ClusterIssuer y del proceso ACME HTTP-01.
10. Ejecución de una prueba controlada de regeneración del certificado TLS.

### Configuración aplicada[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Durante el upgrade se incorporó al despliegue de Cert-Manager la siguiente configuración:

```
```

```
```

| 1 | --set-string "featureGates=ACMEHTTP01IngressPathTypeExact=false" |
| --- | --- |

Esta configuración permite que el solver ACME HTTP-01 utilice un comportamiento compatible con la validación realizada por ingress-nginx.

### Parametrización del pipeline[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

El pipeline de actualización de Cert-Manager permite seleccionar la versión mediante el parámetro correspondiente a la versión del componente.

Para esta actualización se utilizó:

- **Versión objetivo**: v1.21.1
- **Feature gate**: ACMEHTTP01IngressPathTypeExact=false

El cambio fue incorporado en el pipeline IAC y posteriormente ejecutado mediante Jenkins.

## Evidencias de actualización de Cert Manager[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

### EV-01 – Ejecución exitosa del pipeline[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Evidenciar que la actualización fue ejecutada correctamente mediante el flujo automatizado de IAC.

**Flujo ejecutado**: Jenkins → Ansible → Helm → AKS

**Resultado obtenido**: El pipeline finalizó satisfactoriamente, completando las tareas de actualización de Cert-Manager.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_6.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_7.png)

## Evidencias de actualización de Cert-Manager[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

### EV-02 – Versión final de Cert-Manager[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Evidenciar que Cert-Manager alcanzó la versión objetivo definida para la actualización.

**Comando ejecutado**

```
```

```
```

| 1 | helm list -A \| grep cert-manager |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_5.png)

### EV-03 – Feature gate aplicado[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Evidenciar que la configuración requerida para resolver la incompatibilidad del solver ACME HTTP-01 quedó aplicada en Cert-Manager.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get deployment cert-manager -n cert-manager -o yaml \| grep "feature-gates" |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_8.png)

### EV-04 – Estado operativo de los componentes[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Verificar que los componentes de Cert-Manager permanecen operativos después de la actualización.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -n cert-manager |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_9.png)

### EV-05 – Estado del ClusterIssuer[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Verificar que el ClusterIssuer utilizado para la emisión de certificados se encuentra operativo.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get clusterissuer letsencrypt-prod |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_10.png)

### EV-06 – Regeneración del Secret TLS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Validar funcionalmente la capacidad de Cert-Manager para regenerar un certificado TLS.

**Prueba controlada**: Se eliminó el Secret TLS asociado al certificado para provocar su regeneración automática por Cert-Manager.
**Validación**: Verificar que el Secret sea creado nuevamente:

**Comando ejecutado**

```
```

```
```

| 1 | kubectl delete secret ms-arqdig-retrieveproductheader-ingress-secret -n arqdig |
| --- | --- |

**Validación**:

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get secret ms-arqdig-retrieveproductheader-ingress-secret -n arqdig |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_12.png)

### EV-07 – Certificate en estado READY[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que Cert-Manager completó correctamente el proceso de emisión del certificado.

**Validación**:

El Certificate correspondiente se encuentra en estado: **READY=True**, confirmando que el certificado fue emitido correctamente.

**Comando utilizado**

```
```

```
```

| 1 | kubectl get certificate -n arqdig |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_13.png)

### EV-08 – Validación del certificado HTTPS[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que el certificado generado es válido y está siendo utilizado correctamente por el servicio HTTPS.

**Validación**: Se verificó el endpoint HTTPS asociado al servicio y el certificado emitido por ZeroSSL.

Resultado esperado

**Resultados esperados**
- Conexión HHTPS exitosa
- Certificado válido.
- Certificado emitido por ZeroSSL.
- Sin error de cadena de confianza.

**Resultado obtenidos**
- La conexión HTTPS fue exitosa. El servicio presentó un certificado válido emitido por ZeroSSL, sin errores relacionados con la cadena de confianza.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_14.png)

# CSI-Storage[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

## Introducción[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Establecer el procedimiento técnico para la actualización de CSI Storage en el clúster AKS, asegurando la compatibilidad con la versión de Kubernetes, la correcta integración con Azure Key Vault, el montaje de secretos y la continuidad operativa de los servicios que consumen dichos secretos.

## Estrategia de actualización de CSI-Storage[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

- **Situación inicial**: CSI Storage se encontraba desplegado mediante Helm en la versión 1.5.2.
- **Objetivo**: Actualizar CSI Storage manteniendo el correcto montaje y gestión de secretos utilizados por los servicios de la plataforma.
- **Versión objetivo**: 1.8.2.
- **Estrategia**: Realizar una actualización controlada mediante: IAC → Jenkins → Ansible → Helm, validando el estado de CSI Storage y su integración con Azure Key Vault.
- **Dependencia crítica**: Azure Key Vault, debido a que CSI Storage utiliza el proveedor Azure para obtener y montar los secretos requeridos por los servicios.
- **Resultado esperado**: CSI Storage 1.8.2 operativo, con la rotación de secretos y sincronización de Secrets habilitadas, y acceso funcional a los secretos almacenados en Azure Key Vault.

### Criterio de control[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La actualización de CSI Storage debe considerarse satisfactoria únicamente después de validar la versión del componente, el estado de sus Pods, la configuración de rotación y sincronización de secretos, la integración con Azure Key Vault y el correcto montaje de los secretos en el servicio consumidor.

## Proceso de actualización de CSI Storage[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

La actualización se ejecutó mediante el flujo automatizado de IAC → Jenkins → Ansible → Helm → AKS, manteniendo habilitadas las funcionalidades requeridas para la integración con Azure Key Vault.

Para la actualización se siguieron las siguientes etapas:

1. Verificación de la versión actual de CSI Storage.
2. Definición de 1.8.2 como versión objetivo.
3. Actualización de la versión en el pipeline de IAC.
4. Ejecución del pipeline mediante Jenkins.
5. Ejecución de las tareas Ansible para realizar el upgrade mediante Helm.
6. Verificación de la versión y estado del release csi-secrets.
7. Validación de los componentes desplegados de CSI Storage.
8. Verificación de Secret Rotation y Sync Secret.
9. Validación de la integración con Azure Key Vault mediante SecretProviderClass.
10. Validación del montaje de secretos en Config Server.
11. Validación de la sincronización de los secretos en Kubernetes.
12. Validación del estado operativo de los servicios dependientes.

### Configuración aplicada[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Durante el upgrade se mantuvieron habilitadas las siguientes configuraciones:

```
```

```
```

| 1 2 3 4 | secrets-store-csi-driver:   enableSecretRotation: true   syncSecret:     enabled: true |
| --- | --- |

Estas configuraciones no fueron modificadas como parte del upgrade. Posteriormente se verificó que permanecieran habilitadas, garantizando la continuidad de la rotación automática y sincronización de secretos.

## Parametrización del pipeline[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

El pipeline de actualización de CSI Storage permite seleccionar la versión del componente mediante el parámetro correspondiente.

Para esta actualización se utilizó:

- **Acción**: upgrade
- **Versión objetivo**: 1.8.2

El cambio de versión fue incorporado en el pipeline de IAC y posteriormente ejecutado mediante Jenkins.

## Evidencias de actualización de CSI-Storage[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

### EV-01 – Ejecución exitosa del pipeline[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

Objetivo: Evidenciar que la actualización de CSI Storage fue ejecutada correctamente mediante el flujo automatizado de IAC.

**Flujo ejecutado**: Jenkins → Ansible → Helm → AKS

**Parámetros utilizados**:

- **Acción**: upgrade
- **CHART_VERSION**: 1.8.2

**Resultado obtenido**: El pipeline finalizó satisfactoriamente, completando las tareas de actualización de CSI Storage a la versión objetivo **1.8.2**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_15.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_16.png)

### EV-02 – Versión final de CSI-Storage[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Evidenciar que CSI Storage alcanzó la versión objetivo definida para la actualización.

**Comando ejecutado**

```
```

```
```

| 1 | helm list -n csi-storage |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_17.png)

### EV-03 – Configuración de Secret Rotation y Sync Secret[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Evidenciar que las funcionalidades requeridas para la gestión de secretos permanecen habilitadas después de la actualización.

**Comando ejecutado**

```
```

```
```

| 1 | helm get values csi-secrets -n csi-storage |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_18.png)

### EV-04 – Estado operativo de los componentes[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Verificar que los componentes de CSI Storage permanecen operativos después de la actualización.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -n csi-storage |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_19.png)

### EV-05 – Versiones de los componentes CSI Storage[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que los componentes internos de CSI Storage fueron actualizados a las versiones correspondientes al upgrade.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -n csi-storage -o jsonpath="{range .items[*]}{.metadata.name}{'\n'}{range .spec.containers[*]}  {.name}: {.image}{'\n'}{end}{'\n'}{end}" |
| --- | --- |

**Resultado obtenido**: Los componentes desplegados corresponden a las versiones esperadas para CSI Storage 1.8.2.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_20.png)

### EV-06 – Integración con Azure Key Vault[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que CSI Storage mantiene correctamente configurada la integración con Azure Key Vault.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get secretproviderclass ms-arqdig-config-server-azure-keyvault -n arqdig -o yaml |
| --- | --- |

**Resultado obtenido**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_21.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_22.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_23.png)

### EV-07 – Montaje de secretos desde Azure Key Vault[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que CSI Storage obtiene y monta correctamente los secretos de Azure Key Vault dentro del Pod consumidor.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get secretproviderclasspodstatus -n arqdig |
| --- | --- |

**Resultado obtenido**

Se verificó el SecretProviderClassPodStatus asociado al Pod de Config Server, confirmando el montaje de los objetos configurados desde Azure Key Vault mediante CSI Storage.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_24.png)

### EV-08 – Sincronización de secretos en Kubernetes[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que CSI Storage sincroniza correctamente los secretos obtenidos desde Azure Key Vault con un Secret de Kubernetes.

**Validación**: Se verificó la existencia del Secret sincronizado y la cantidad de datos disponibles.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get secretproviderclasspodstatus -n arqdig |
| --- | --- |

**Resultado obtenido**

El Secret ms-arqdig-config-server-keyvault-secrets se encuentra disponible en el namespace arqdig y contiene 7 datos, confirmando la creación del Secret sincronizado en Kubernetes.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_25.png)

### EV-09 – Validación funcional de Config Server[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que Config Server puede utilizar correctamente los secretos proporcionados mediante CSI Storage.

**Validación**: Se verificó el estado del Pod de Config Server y la disponibilidad de los secretos montados.

Comando ejecutado

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -n arqdig |
| --- | --- |

**Resultado obtenido**

Config Server se encuentra operativo después de la actualización de CSI Storage.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_28.png)

### EV-10 – Validación del servicio dependiente[](33_Gu%C3%ADa%20de%20actualizaci%C3%B3n%20de%20Azure%20Kubernetes%20Service%201.36%20%26amp%3B%20Ad-Ons.md)

**Objetivo**: Confirmar que el servicio dependiente de Config Server continúa operativo después de la actualización de CSI Storage.

**Validación**: Se verificó el estado del microservicio retrieveproductheader.

**Comando ejecutado**

```
```

```
```

| 1 | kubectl get pods -n arqdig |
| --- | --- |

**Resultado obtenido**

El microservicio retrieveproductheader se encuentra operativo después de la actualización, confirmando la continuidad del servicio.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/aks/azure-aks-update-1.36/img_27.png)
