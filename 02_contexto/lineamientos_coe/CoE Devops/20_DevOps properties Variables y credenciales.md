---
title: "DevOps properties: Variables y credenciales"
module: "CoE Devops"
source_html: "20.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# DevOps properties: Variables y credenciales[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

## 1. Propósito[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

El propósito de este documento es explicar cómo usar variables `${VARIABLE}` dentro del archivo `cfg/devops.properties`, y cómo hacer que su valor salga de una credencial de Jenkins en vez de quedar escrito en el repositorio.

Este documento está dirigido a los LT, arquitectos, developers y operaciones que configuren cualquier pipeline de la plataforma.

Aplica a todos los pipelines

El reemplazo ocurre al cargar el `devops.properties`, sea cual sea el tipo de pipeline. No es exclusivo de Frontend ni de AWS.

Para los microfrontends sobre AWS ya no hace falta

Los ejemplos de este documento usan el contexto AWS porque ilustran bien el mecanismo, pero ese caso concreto **ya está resuelto sin variables**: la cuenta, la región, el rol y el ID de CloudFront salen de credenciales nombradas por convención, y el pipeline las crea vacías si no existen.

Ver **[Configuración DevOps properties — Microfrontend S3](21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md)**, sección 5. Usa `${VARIABLE}` para lo que no tenga una convención propia.

## 2. Requisitos[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

- Accesos a la herramienta DevOps: Jenkins
- Permiso para crear credenciales en la carpeta del equipo, o apoyo del equipo de **Ingeniería**

## 3. Cómo funciona[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

Cualquier valor del `devops.properties` puede contener una o varias `${VARIABLE}`. El reemplazo ocurre **al cargar el archivo, antes de que arranque cualquier stage**, así que los steps reciben siempre el valor ya resuelto.

El valor se busca en este orden:

1. Las credenciales declaradas en el bloque `credentials` del propio archivo
2. Las variables de entorno de Jenkins (globales, del job o del agente)

```
```

```
```

| 1 2 3 | dev.credentials.AWS_ACCOUNT_ID=aws-cta-mimovistarsuperapp-dev  dev.aws.accountId=${AWS_ACCOUNT_ID} |
| --- | --- |

En el log del stage Checkout verás qué se está resolviendo y de dónde:

```
```

```
```

| 1 2 | devops.properties: resolviendo 3 variable(s) desde credenciales de Jenkins   ${AWS_ACCOUNT_ID} <- credencial [aws-cta-mimovistarsuperapp-dev]  (dev.credentials.AWS_ACCOUNT_ID) |
| --- | --- |

### 3.1. Sintaxis[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

| Forma | Resultado |
| --- | --- |
| `${NOMBRE}` | Se reemplaza por el valor |
| `prefijo-${NOMBRE}-sufijo` | Reemplazo parcial dentro del valor |
| `${NOMBRE}` sin resolver | **Se deja tal cual** y se registra un aviso |

El nombre acepta letras, dígitos y guion bajo, y no puede empezar por un dígito.

Una variable sin resolver no detiene la carga

Es deliberado: el valor literal `${NOMBRE}` llega al step, y es la validación del step la que falla con su propio mensaje. Es preferible a desplegar con un valor vacío.

En el log aparece:

```
```

```
```

| 1 | devops.properties: la variable ${NOMBRE} no se pudo resolver y se deja sin reemplazar |
| --- | --- |

## 4. El bloque `credentials`[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

Declara qué credencial de Jenkins alimenta cada variable. **Lo que se escribe aquí es el ID de la credencial, nunca el valor.**

```
```

```
```

| 1 2 | dev.credentials.AWS_ACCOUNT_ID=aws-cta-mimovistarsuperapp-dev dev.credentials.AWS_ROLE_NAME=aws-role-mimovistarsuperapp-dev |
| --- | --- |

### 4.1. Se declara por ambiente[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

El `devops.properties` se parsea **entero** en cada ejecución, incluidos los bloques de los ambientes que no se están desplegando. Por eso el bloque `credentials` se declara con el prefijo del ambiente: así un job de dev **no necesita** que existan las credenciales de cert ni de prod.

Como efecto secundario útil, el mismo nombre de variable puede apuntar a credenciales distintas en cada ambiente:

```
```

```
```

| 1 2 3 4 5 6 7 | dev.credentials.AWS_ROLE_NAME=aws-role-mimovistarsuperapp-dev cert.credentials.AWS_ROLE_NAME=aws-role-mimovistarsuperapp-cert prod.credentials.AWS_ROLE_NAME=aws-role-mimovistarsuperapp-prod  dev.aws.roleName=${AWS_ROLE_NAME} cert.aws.roleName=${AWS_ROLE_NAME} prod.aws.roleName=${AWS_ROLE_NAME} |
| --- | --- |

También se admite un bloque global `credentials.<VARIABLE>=<id>` sin prefijo, para valores comunes a los tres ambientes. Si una variable aparece en los dos sitios, gana la del ambiente.

El bloque se elimina del árbol de propiedades antes de pasarlo a los steps: ninguna clase lo recibe.

## 5. Creación de la credencial en Jenkins[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

1. **Manage Jenkins → Credentials**
2. Elige el almacén y el dominio. Preferible **el dominio de la célula** (`domain/MiMovistarSuperApp/`, por ejemplo) antes que `(global)`, para tenerlas agrupadas. Un dominio sin especificaciones es visible para todos los jobs igual que el global
3. Elige el almacén y el dominio. Preferible **el dominio de la célula** (`domain/MiMovistarSuperApp/`, por ejemplo) antes que `(global)`, para tenerlas agrupadas. Un dominio sin especificaciones es visible para todos los jobs igual que el global
4. Elige el almacén y el dominio. Preferible **el dominio de la célula** (`domain/MiMovistarSuperApp/`, por ejemplo) antes que `(global)`, para tenerlas agrupadas. Un dominio sin especificaciones es visible para todos los jobs igual que el global
5. **Add Credentials**

| Campo | Valor |
| --- | --- |
| **Kind** | **Secret text** |
| **Scope** | **Global (Jenkins, nodes, items, all child items)** |
| Secret | El valor real |
| ID | El mismo que pusiste en el bloque `credentials` |

1. **Create**

(((Captura de la pantalla "New credentials" de Jenkins con Kind=Secret text, Scope=Global y el campo ID visible. Son los tres campos donde se concentran los errores)))

Los tres errores que dan el mismo mensaje

Si el pipeline falla con `Could not find credentials entry with ID '...'`, **no significa que la credencial no exista**. Significa que Jenkins no encontró ninguna que cumpla a la vez: ese ID, del tipo correcto y visible para el job.

| Causa | Cómo se ve | Arreglo |
| --- | --- | --- |
| **Scope = System** | La credencial existe en la lista | Editarla y ponerla en **Global**. `System` la reserva para Jenkins, no para los jobs |
| **Kind ≠ Secret text** | La credencial existe con otro icono | Recrearla como **Secret text**: el binding solo acepta ese tipo |
| **Dominio con especificaciones** | Está bajo un dominio que filtra por URL o host | Moverla a un dominio sin especificaciones, como el de la célula o el **(global)** |
| **Dominio con especificaciones** | Está bajo un dominio que filtra por URL o host | Moverla a un dominio sin especificaciones, como el de la célula o el **(global)** |
| **Dominio con especificaciones** | Está bajo un dominio que filtra por URL o host | Moverla a un dominio sin especificaciones, como el de la célula o el **(global)** |

Sin espacios ni saltos de línea al final

Un valor pegado como `787308166009␊` pasa el binding pero falla la validación del step, y el mensaje no menciona el carácter invisible.

## 6. Variables de entorno, sin credenciales[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

Si el valor no es sensible, puedes saltarte la credencial y usar una variable de entorno de Jenkins. Basta con **no declararla** en el bloque `credentials`:

```
```

```
```

| 1 | dev.aws.region=${AWS_REGION} |
| --- | --- |

Se configura en **Manage Jenkins → System → Global properties → Environment variables**.

Las variables globales son las mismas para todo Jenkins

No puedes tener un valor distinto por equipo ni por ambiente. Para eso está el bloque `credentials`, que sí es por ambiente.

Se pueden mezclar: lo sensible en credenciales, el resto en variables de entorno.

## 7. Qué valores conviene parametrizar[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

No todo lo que parece sensible lo es. Antes de crear una credencial, conviene distinguir:

| Valor | ¿Credencial? |
| --- | --- |
| Tokens, contraseñas, claves de API | **Sí**, siempre |
| Nombres de bucket, rutas, prefijos | Opcional. Son nombres de recurso, no credenciales |
| ID de cuenta AWS, nombre de rol IAM | Opcional. Aparecen en cada ARN y en los logs |
| Región, nombre de cluster | Normalmente no hace falta |

La credencial de verdad de los pipelines AWS no está en el `devops.properties`: el agente asume el rol con `sts assume-role` y trabaja con credenciales temporales por sesión. **No hay claves de larga duración en ninguna parte.**

El log ya no vuelca el archivo, pero ten cuidado igual

Hasta hace poco el pipeline imprimía el `devops.properties` completo en la consola. Ahora solo lista las claves de primer nivel, nunca los valores.

Aun así, Jenkins solo enmascara los valores de credenciales **dentro del bloque que las enlaza**. Si un step imprime el valor más adelante, aparecerá en claro.

## 8. Ejemplo completo[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | # ####################### DEVELOPMENT ####################### #  # Credenciales de Jenkins (Secret text) de las que salen las ${VARIABLE}. # Aqui va el ID de la credencial, nunca el valor. dev.credentials.AWS_ACCOUNT_ID=aws-cta-mimovistarsuperapp-dev dev.credentials.AWS_ROLE_NAME=aws-role-mimovistarsuperapp-dev  dev.aws.accountId=${AWS_ACCOUNT_ID} dev.aws.region=us-east-1 dev.aws.roleName=${AWS_ROLE_NAME}  dev.stages.delivery.bucket=mi-bucket-dev |
| --- | --- |

## 9. Errores frecuentes[](20_DevOps%20properties%20Variables%20y%20credenciales.md)

| Mensaje | Causa | Solución |
| --- | --- | --- |
| `Could not find credentials entry with ID '...'` | Scope `System`, tipo distinto de Secret text, o dominio restringido | Ver la tabla de la sección 5 |
| `la variable ${X} no se pudo resolver` | No está en el bloque `credentials` ni en el entorno | Declararla o crear la variable de entorno |
| El step falla con el literal `${X}` en el mensaje | La variable no se resolvió y llegó tal cual | Mismo caso que el anterior |
| `Invalid AWS account id [787308166009 ]` | El valor de la credencial trae un espacio o salto de línea | Volver a pegar el valor sin caracteres sobrantes |
