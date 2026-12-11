---
title: "Contenido"
module: "Integración"
source_html: "12.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

| **Fecha** | **Descripción** | **Autor** |
| --- | --- | --- |
| 02-09-2026 | Documento inicial | Eklin Tarazona |

**Versión en deprecación.** El starter `genesis-spring-tokenm2m-starter` de esta versión (client assertions firmadas en Azure Key Vault y Azure Function JWKS) se está deprecando. Sigue disponible solo para soporte. Los desarrollos nuevos deben usar el esquema con federación de Kubernetes: [Token M2M con federación de Kubernetes](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md).

# Contenido[](12_Contenido.md)

[1. Objetivo](12_Contenido.md) \
[2. Requisitos](12_Contenido.md)\
[3. Nuevas Funcionalidades](12_Contenido.md)\
[4. Corrección de bugs](12_Contenido.md)\
[5. Nuevas dependencias](12_Contenido.md)\
[6. Actualización de dependencias](12_Contenido.md)\
[7. Beneficios](12_Contenido.md)

## 1. []()Objetivo[](12_Contenido.md)

El objetivo del presente documento es comunicar e informar a los equipos de los cambios que trae
esta nueva versión del framework de Genesis. La versión **3.3.1** incorpora el nuevo starter de
autenticación **máquina a máquina (M2M)** mediante **client assertions** con Keycloak, para el
consumo de APIs expuestas en 3Scale.

## 2. []()Requisitos[](12_Contenido.md)

- Tener instalado Java 21.
- Tener configurado el archivo `~/.m2/settings.xml` con el repositorio de Artifactory:
  **genesis-mvn-prod**.
- Para el uso del nuevo starter M2M:

  - Un Azure Key Vault con una llave asimétrica (RSA) con permisos `sign` y `verify`.
  - Una Managed Identity de usuario (UAMI) asociada al microservicio en AKS con permiso `sign`
  sobre la llave.
  - Un cliente registrado en Keycloak con autenticación por client assertion y una
  aplicación/producto en 3Scale.

## 3. []()Nuevas Funcionalidades[](12_Contenido.md)

- Nuevo starter del framework: **`genesis-spring-tokenm2m-starter`**. Encapsula la autenticación
  M2M con client assertions: construye el JWT, delega la firma **RS256** a Azure Key Vault, obtiene
  el `access_token` de Keycloak (grant `client_credentials` + `client_assertion` jwt-bearer), lo
  cachea y lo inyecta automáticamente en las llamadas salientes mediante un filtro de `WebClient`
  (`M2mExchangeFilterFunction`).
- Nuevo activo complementario: la Azure Function **`afn-[team]-jwks`** (Node.js / TypeScript) que
  expone la llave pública en formato **JWKS** desde Azure Key Vault, para que Keycloak valide la
  firma de las client assertions.
- El detalle de uso, configuración y despliegue se documenta en la guía
  [Autenticación M2M con Client Assertions (Token M2M)](52_Contenido.md).

## 4. []()Nuevas dependencias[](12_Contenido.md)

Incorporadas por el starter `genesis-spring-tokenm2m-starter`:

- spring-cloud-azure-starter-keyvault – 5.14.0
- azure-security-keyvault-keys – 4.8.2

## 5. []()Actualización de dependencias[](12_Contenido.md)

No se han realizado actualizaciones sobre las dependencias existentes que usa el framework durante
la versión liberada.

## 6. []()Beneficios[](12_Contenido.md)

1. Autenticación M2M sin secretos compartidos: la llave privada nunca sale de Azure Key Vault.
2. Identidad gestionada con Managed Identity, sin credenciales en configuración.
3. Client assertions de corta duración y `access_token` cacheado y refrescado automáticamente.
4. Componente reutilizable (starter + Azure Function + pipeline) entregable a los equipos.
