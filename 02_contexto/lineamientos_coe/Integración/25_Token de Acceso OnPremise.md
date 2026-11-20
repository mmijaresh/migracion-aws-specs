---
title: "Token de Acceso OnPremise"
module: "Integración"
source_html: "25.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Token de Acceso OnPremise[](25_Token%20de%20Acceso%20OnPremise.md)

**Nota Genesis 4.0.0.** El starter `genesis-spring-tokenonpremise-starter` es ahora agnóstico de nube (Azure Table Storage o AWS DynamoDB) y usa el prefijo `genesis.oauth.onpremise`. La configuración vigente está en [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md). Este documento describe el esquema anterior.

En el presente documento se describirá el lineamientos para el manejo del Token OnPremise y los activos de arquitectura existentes o por crear para simplificar el manejo de este token en los microservicios cuando se invoca un API OnPremise.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](25_Token%20de%20Acceso%20OnPremise.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/09/2021 | Versión inicial | Arnoldo Gásperi |
| 1.1 | 14/10/2021 | Se amplia la información de la tabla | Arnoldo Gásperi |
| 1.2 | 02/11/2021 | Se agrega el proceso de generación de usuario de servicio | Arnoldo Gásperi |
| 1.3 | 21/03/2022 | Correcciones menores del lineamiento | Arnoldo Gásperi |
|  |  |  |  |

## 2. Propósito[](25_Token%20de%20Acceso%20OnPremise.md)

En el presente documento se describirá el lineamientos para el manejo del Token OnPremise y los activos de arquitectura existentes o por crear para simplificar el manejo de este token en los microservicios cuando se invoca un API OnPremise.

## 3. Gestión de tokens de acceso OnPremise[](25_Token%20de%20Acceso%20OnPremise.md)

El acceso a servicios OnPremise se hace mediante el API Management de la DMZ, y este tiene configurada la seguridad mediante Oauth 2.0 basada en el flujo “Resource Owner Password Credentials Grant”, por lo cual la aplicación deben gestionar el token para uso entre los diferentes microservicios que forman parte de la solución.

### 3.1. Componentes[](25_Token%20de%20Acceso%20OnPremise.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/ComponentesTokenOnPremise.png)

- **Microservice**: Capa de servicio que va a consumir las APIs OnPremise.
- **genesis-starter-tokenonpremise**: Componente del framework Génesis que agrega un filtro que gestiona la lectura del access token para el consumo de las APIs OnPremise.
- **Azure KeyVault**: Servicio para almacenar secretos con los valores de configuración sensibles.
- **API Managemente OnPremise**: Punto de acceso de las APIs OnPremise a ser consumidas.
- **API Security**: Agrupación de APIs que se utilizan para la autenticación y autorización usando Oauth2.
- **Azure (TableStorage - TableCosmos)**: Es una tabla semiestruturada del tipo Key-Properties  en la que almacenamos los datos que requerimos persistir para el manejo del token.

  - Esta tabla puede estar en una "Table" ya sea en Azure Storage Account o en una Azure Cosmos DB, y su elección dependerá de la arquitectura y costo de la solución. Como recomendación inicial se puede usar el Table de Storage Account en aquellas soluciones que aún no usa Cosmos DB y usar un Table de Cosmos DB para soluciones que ya contempla el uso de esta tecnología. Adicionalmente se debe tener en cuenta la carga que podría presentar la tabla ya que un Table de Cosmo DB tiene mejor rendimiento y manejo de índices secundarios que un Table de Storage Account, aunque los costos son mayores.
  - La forma de esta tabla semi-estructurada del tipo Key-Properties  se resume de la siguiente manera:
  - Key (partitionKey y rowKey): corresponde al valor uuid del clientId utilizado para identificar cliente al que pertenece los tokens y se repite en ambos campos claves.
  - Properties:  Las propiedades son AccessToken y RefreshToken cuyos valores se encriptan y se almacenan utilizando los Azure Function construidos para ello.
  - El nombre del table corresponderá al equipo de diseño de la solución y deberá documentarse adecuadamente y aplicar los procedimientos de seguridad requeridos.

- **LoginRefreshToken**: Un Azure Function de tipo Time Trigger que genera un refresh token y access token realizando un inicio de sesión con un usuario de servicio. Estos token son almacenado en la tabla en Azure.
- **RefreshToken**: Un Azure Function de tipo Time Trigger que actualiza el refresh token y access token utilizando para ello el refresh token almacenado en la tabla de Azure.
- **InitRefreshToken**: Un Azure Function de tipo HTTP Trigger que actualiza el refresh token y access token utilizando para ello un refresh token pasado por la petición HTTP. 

### 3.2. Flujo del proceso de generación de token con inicio de sesión[](25_Token%20de%20Acceso%20OnPremise.md)

Este Azure Function se ejecutará periódicamente el cual consiste en iniciar sesión con un usuario de servicio de manera de obtener un nuevo access token y refresh token.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/LoginRefreshToken.png)

1. Con los datos de sesión se invoca el API de seguridad para realizar una sesión y obtener un nuevo refresh token y access token.
2. El nuevo refresh token y access token se persiste encriptado en la tabla en Azure.

La creación del usuario de servicio deberá ser gestionado según lineamientos que se están revisando con el equipo de operaciones y seguridad.

### 3.3. Flujo del proceso de refresco de token[](25_Token%20de%20Acceso%20OnPremise.md)

Este proceso se ejecutará periódicamente para refrescar los tokens de acceso válidos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/RefreshToken.png)

1. Se obtiene de la tabla el refresh token que estará encriptado en esta BD.
2. Se invocal el API de Seguridad para renovar el refresh token y el access token.
3. El nuevo refresh token y access token se persiste encriptado en la tabla en Azure.

**IMPORTANTE**: La programación de Refresh Token y el Login Refresh Token se deben hacer en tiempos separados para evitar la concurrencia sobre los datos ya que la implementación actual no maneja ese escenario.

### 3.4. Flujo del proceso de inicialización de token[](25_Token%20de%20Acceso%20OnPremise.md)

Este proceso se invoca mendiante una petición HTTP para refrescar los tokens de acceso válidos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/InitRefreshTrigger.png)

1. Con los datos del refresh token pasado en la petición HTTP se invoca el API de seguridad para renovar el refresh token y access token.
2. El nuevo refresh token y access token se persiste encriptado en la tabla en Azure.

### 3.5. Flujo del proceso de uso de token[](25_Token%20de%20Acceso%20OnPremise.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/UsoTokenOnPremise.png)

1. El microservicio al usar el starter de Génesis para el Token On Premise, éste tiene un componente que funciona como programador (Scheduler) que se encarga de buscar periódicamente en la tabla el access_token por IdSecret.
2. El valor obtenido de access_token luego se pasa a la instancia del filtro TokenHeaderExchange.
3. La instancia de TokenHeaderExchange debe agregarse a los filtros de la instancia WebFilter que se utilizará para llamar al API OnPremise.
4. Cuando la instancia de WebFilter hace la petición, este llama al filtro del TokenHeaderExchange para que agregue la cabecera de Authorization con el access_token que se obtuvo del Scheduler.

## 4. Gestión de contraseñas[](25_Token%20de%20Acceso%20OnPremise.md)

El proceso de encriptación de valores mediante funcionalidades del framework Genesis requiere de 2 valores autogenerados "password" y "salt", los cuales deben de mantener de manera obligatoria las siguientes caracteristicas:

| Propiedad | Requisitos |
| --- | --- |
| Caracteres permitidos | - Caracteres en mayúsculas (A - Z) - Caracteres en minúsculas (a - z) - Números (0 - 9) - Símbolos: @ # $ % ^ & * - _ ! + = [ ] { } \|  : ' , . ? / ` ~ " ( ) ; <-> - Espacio en blanco |
| Caracteres no permitidos | Caracteres Unicode |
| Longitud de la contraseña | Las contraseñas requieren lo siguiente una longitud mínima de 8 caracteres o 256 caracteres como maximo. |
| Complejidad de la contraseña | Las contraseñas requieren tres de las cuatro categorías siguientes: - Caracteres en mayúsculas - Caracteres en minúsculas - Números - Símbolos |
| Contraseña no usada recientemente | Cuando se cambia o restablece los valores, no puede repetirse ni ser consecutivo al actual u otras usadas recientemente. |

- NOTA: Se recomienda que el password y salt cumpla como mínimo de 30 y 8 caracteres de longitud respectivamente.

El Líder Técnico debe de garantizar que el proceso de generación de "password" y "salt" este debidamente documentado en el manual de instalación para que durante los pases a certificación y producción se ejecuten y almacenen como secretos en Azure Key Vault. A forma de ejemplo se planteará el siguiente comando para demostrar una de las maneras en las que se puede de generar los valores, en este caso con un shellscript para ambos datos que requerimos:

**Password**

```
```

```
```

| 1 2 | foo@bar:~$ tr -cd "[:graph:]" < /dev/urandom \| head -c 30 \| xargs -0 oS%#j_2Rm:3$KJPC?C\|TcRZO9uYs |
| --- | --- |

**Salt**

```
```

```
```

| 1 2 | foo@bar:~$ tr -cd "[:graph:]" < /dev/urandom \| head -c 9 \| xargs -0 R1.$cZdeA |
| --- | --- |

-> NOTA: Estos comando son solo a forma de ejemplo, el Líder Técnico de la mesa debe de realizar un proceso según su propio criterio.

## 5. Proceso de Generación de Usuario de Servicio[](25_Token%20de%20Acceso%20OnPremise.md)

Como se explicó en la sección del flujo del proceso de generación de token con inicio de sesión se requiere de las credenciales para poder hacer login. La generación de este usuario lleva un proceso de cinco fases que se resume a continuación:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/gestion_usuario_servicio.png)

Fase I. Llenar Formato Solicitud Creación usuario.

- Responsable: Líder Técnico.
- Llenar formato de confidencialidad (1 por usuario). [Formato.](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/Formato_Confidencialidad_Cuenta_Servicio.docx)

- Firma de usuario solicitante y su gerente.

Fase II. Crear ticket en Remedy.

- Responsable: Líder Técnico.

- Llenar formulario de requerimiento para el área de seguridad. [Generación Requerimiento Cloud Remedy.](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/Requerimiento_Remedy.pdf)

- Adjuntar documento formato solicitud creación usuario. [Manual.](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/Manual.pdf)

- Un (1) requerimiento por usuario solicitado.

Fase III. Ejecutar requerimiento y Crear usuario

- Responsable: Seguridad.
- Seguridad ejecuta el requerimiento según sus validaciones y flujo establecido.
- Enviar correo al usuario solicitante con las credenciales.

Fase IV. Validación de usuario - Generación token

- Responsables: Líder Técnico y Operaciones Cloud.
- El Líder Técnico genera el ticket de requerimiento a Operaciones Cloud.
- Operaciones Cloud ejecuta y envía resultados de validaciones.

Fase V. Implementar solución con Azure Functions

- Responsable: Líder Técnico.
- Utilizar usuario en el proceso de refresh token con Azure Functions.
